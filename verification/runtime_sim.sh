#!/bin/sh
# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2). Rebuilds everything in .t/ and exits 0 only when
# the embedded, locally overridden and fallback cases render as expected through the real core and the Web client.
#
#   sh verification/runtime_sim.sh            rebuild the core, the Web client and the evidence; keep downloaded clones,
#                                              npm's cache and the browser between runs
#   RT_CLEAN=1 sh verification/runtime_sim.sh also remove those, so everything is fetched and built again
#
# Needs network (git clones, npm, the Playwright Chromium download), git, node 20+, npm, cmake 3.20+, a C++17 compiler,
# SQLite, OpenSSL 3, Expat and zlib development files. Writes only under .t/ and verification/evidence/runtime-sim.md.
# It runs the core as a zero-airtime loopback pair on 127.0.0.1 ports 4101, 4102, 4110 and 4111 and never touches a station.
# This is not part of `sh verification/verify.sh`, which needs no network and no browser.
set -eu
cd "$(dirname "$0")/.."
ROOT=$(pwd)
case "$ROOT" in /tmp/*|/var/tmp/*|/dev/shm/*) echo "runtime_sim: run from a worktree, not under a temp path" >&2; exit 2;; esac

# Network has no pin in tutorial/sources.json: the revision is the suite pin of mARScom station-pins.txt.
NETWORK_REV=cf9ad4d15701dcb37414045cf1403d68d3545c25
GH=https://github.com/Alex-Pennington

for tool in git node npm cmake g++ python3; do
  command -v "$tool" >/dev/null || { echo "runtime_sim: $tool is not installed" >&2; exit 2; }
done

T="$ROOT/.t"
RT="$T/rt"
export TMPDIR="$T/tmp" PLAYWRIGHT_BROWSERS_PATH="$T/browsers" npm_config_cache="$T/npm-cache"
if [ "${RT_CLEAN:-}" = 1 ]; then rm -rf "$T/src" "$T/browsers" "$T/npm-cache"; fi
rm -rf "$RT"
mkdir -p "$TMPDIR" "$RT" "$T/src"
step() { echo; echo "== $*"; }

step "sources: the pinned Web, Apps and Contracts, and Network at $NETWORK_REV"
python3 -I tools/fetch_sources.py
WEB="$T/src/mARScom-web"; APPS="$T/src/mARScom-apps"; CONTRACTS="$T/src/mARScom-contracts"
[ -d "$T/src/mARScom-network" ] || git clone -q "$GH/mARScom-network.git" "$T/src/mARScom-network"
git -C "$T/src/mARScom-network" cat-file -e "$NETWORK_REV" 2>/dev/null || git -C "$T/src/mARScom-network" fetch -q origin "$NETWORK_REV"
git -C "$T/src/mARScom-network" checkout -q "$NETWORK_REV"

step "core: a copy of Apps, cards from generate-cards, assembled, built"
git -C "$APPS" archive --prefix=apps-copy/ HEAD | tar -x -C "$RT"
# The cards are what the sources give: generation into the copy changes nothing.
python3 -I tools/tutorials.py generate-cards --apps "$RT/apps-copy" --check | tail -1
python3 -B "$RT/apps-copy/assemble.py" "$T/src/mARScom-network" "$CONTRACTS" "$RT/apps-source"
# This disposable build only: one screen without an STE card, one whose STE card names other English.
/bin/rm "$RT/apps-source/guide/ste/MSG-OUTBOX.page"
sed -i "1s/.*/; EN_SHA256 $(printf '0%.0s' $(seq 64))/" "$RT/apps-source/guide/ste/MSG-INBOX.page"
cmake -S "$RT/apps-source" -B "$RT/apps-build" -DCMAKE_BUILD_TYPE=Release > "$RT/cmake.log" 2>&1
cmake --build "$RT/apps-build" -j6 --target appliance-core > "$RT/build.log" 2>&1 || { tail -20 "$RT/build.log"; exit 1; }

step "Web client: a copy of the pinned Web, production build, Chromium under .t/"
mkdir "$RT/web-copy"
git -C "$WEB" archive HEAD | tar -x -C "$RT/web-copy"
( cd "$RT/web-copy" && npm ci > "$RT/npm-ci.log" 2>&1 && npx playwright install chromium > "$RT/playwright.log" 2>&1 && npm run build > "$RT/web-build.log" 2>&1 ) \
  || { echo "runtime_sim: the Web build failed; see .t/rt/*.log" >&2; exit 1; }

step "run the cases"
python3 -I - "$WEB" "$APPS" "$T/src/mARScom-network" "$CONTRACTS" "$(node -v)" > "$RT/versions.json" <<'PY'
import json, subprocess, sys
web, apps, net, con, node = sys.argv[1:]
rev = lambda d: subprocess.check_output(["git", "-C", d, "rev-parse", "--short=12", "HEAD"], text=True).strip()
print(json.dumps({
    "Web (gale-web)": [rev(web), f"copy, `npm ci`, `npm run build`, Playwright Chromium, node {node}"],
    "Apps core": [rev(apps), f"copy, `assemble.py` with Network {rev(net)} and Contracts {rev(con)}, cmake Release, target appliance-core"],
}))
PY
python3 -I verification/runtime_sim/run.py
