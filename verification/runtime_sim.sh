#!/bin/sh
# Build full and fault-injected versions of the same real core and exercise both over loopback.
# RT_OFFLINE=1 uses existing source checkouts and npm cache. GALE_CHROME may name an installed Chromium.
set -eu
cd "$(dirname "$0")/.."
ROOT=$(pwd)
case "$ROOT" in /tmp/*|/var/tmp/*|/dev/shm/*) echo "runtime_sim: run from a worktree, not under a temp path" >&2; exit 2;; esac
T="$ROOT/.t"; RT="$T/rt"
WEB="$T/src/mARScom-web"; APPS="$T/src/mARScom-apps"; CONTRACTS="$T/src/mARScom-contracts"; NET="$T/src/mARScom-network"
export TUT_WEB="$WEB" TUT_APPS="$APPS" TUT_CONTRACTS="$CONTRACTS"
export TMPDIR="$T/tmp" PLAYWRIGHT_BROWSERS_PATH="$T/browsers"
NETWORK_REV=$(python3 -I -c 'import json; print(json.load(open("tutorial/sources.json"))["network"])')
if [ "${RT_CLEAN:-}" = 1 ]; then
  [ "${RT_OFFLINE:-}" != 1 ] || { echo 'RT_CLEAN and RT_OFFLINE are incompatible' >&2; exit 2; }
  rm -rf "$T/src" "$T/browsers" "$T/npm-cache"
fi
if [ "${RT_OFFLINE:-}" = 1 ]; then
  export npm_config_offline=true
else
  export npm_config_cache="$T/npm-cache"
  python3 -I tools/fetch_sources.py
  [ -d "$NET" ] || git clone -q https://github.com/Alex-Pennington/mARScom-network.git "$NET"
  git -C "$NET" cat-file -e "$NETWORK_REV" 2>/dev/null || git -C "$NET" fetch -q origin "$NETWORK_REV"
  git -C "$NET" checkout -q --detach "$NETWORK_REV"
fi
test "$(git -C "$NET" rev-parse HEAD)" = "$NETWORK_REV" || { echo "need Network $NETWORK_REV" >&2; exit 2; }
for src in "$WEB" "$APPS" "$NET" "$CONTRACTS"; do
  test -z "$(git -C "$src" status --porcelain)" || { echo "runtime_sim: dirty checkout $src" >&2; exit 2; }
done
python3 -I tools/tutorials.py check --strict

rm -rf "$RT"
mkdir -p "$TMPDIR" "$RT/web-copy"
git -C "$APPS" archive --prefix=apps-copy/ HEAD | tar -x -C "$RT"
git -C "$WEB" archive HEAD | tar -x -C "$RT/web-copy"
python3 -I tools/tutorials.py generate-cards --apps "$RT/apps-copy" --web "$RT/web-copy" --check
python3 -I "$RT/apps-copy/assemble.py" "$NET" "$CONTRACTS" "$RT/apps-source"
configure() {
  cmake -G 'Unix Makefiles' -S "$RT/apps-source" -B "$RT/apps-build" -DCMAKE_BUILD_TYPE="${RT_BUILD_TYPE:-Release}" \
    -DCMAKE_CXX_FLAGS_DEBUG=-O0 >>"$RT/cmake.log" 2>&1 || { tail -20 "$RT/cmake.log"; exit 1; }
}
compile() {
  make -C "$RT/apps-build" -j"${RT_JOBS:-4}" "$@" >>"$RT/build.log" 2>&1 || { tail -20 "$RT/build.log"; exit 1; }
}
configure
compile appliance-core test_guide test_guide_language
( cd "$RT/apps-build"; ./test_guide; ./test_guide_language )
cp "$RT/apps-build/appliance-core" "$RT/complete-core"

# Only in the second build, omit one translation and give another an outdated source marker.
rm "$RT/apps-source/guide/ste/MSG-OUTBOX.page"
sed -i "1s/.*/; EN_SHA256 $(printf '0%.0s' $(seq 64))/" "$RT/apps-source/guide/ste/MSG-INBOX.page"
configure
compile appliance-core

(
  cd "$RT/web-copy"
  npm ci --no-audit --no-fund >"$RT/npm-ci.log" 2>&1
  if [ -z "${GALE_CHROME:-}" ] && [ "${RT_OFFLINE:-}" != 1 ]; then
    ./node_modules/.bin/playwright install chromium >"$RT/playwright.log" 2>&1
  fi
  npm run core-guide:check -- "$APPS"
  npm run core-api:check -- "$CONTRACTS"
  node --test scripts/guide-page.test.mjs
  npm run build >"$RT/web-build.log" 2>&1
)

python3 -I - "$(node -v)" "${RT_BUILD_TYPE:-Release}" >"$RT/versions.json" <<'PY'
import json, sys
p = json.load(open("tutorial/sources.json"))
r = p["repos"]
print(json.dumps({
    "Suite": [p["suite"], "station-pins.txt"],
    "Web": [r["web"]["rev"], f"npm ci, npm run build, Playwright Chromium, Node {sys.argv[1]}"],
    "Apps": [r["apps"]["rev"], f"assemble.py, CMake {sys.argv[2]}, target appliance-core"],
    "Network": [p["network"], "host sources"],
    "Contracts": [r["contracts"]["rev"], "guide API and vectors"],
}))
PY
python3 -I verification/runtime_sim/run.py
