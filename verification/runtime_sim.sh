#!/bin/sh
# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2). Rebuilds everything in .t/ and exits 0 only when
# the embedded, locally overridden and fallback cases render as expected through the real core and the Web client.
#
#   sh verification/runtime_sim.sh            rebuild the cores, the Web client and the evidence; keep downloaded clones,
#                                              npm's cache and the browser between runs
#   RT_CLEAN=1 sh verification/runtime_sim.sh also remove those, so everything is fetched and built again
#
# Needs network (git clones, npm, the Playwright Chromium download), git, node 20+, npm, cmake 3.20+, a C++17 compiler,
# SQLite, OpenSSL 3, Expat and zlib development files. Writes only under .t/ and verification/evidence/runtime-sim.md.
# It runs two cores as a zero-airtime loopback pair on 127.0.0.1 ports 4101, 4102, 4110 and 4111 and never touches a station.
# This is not part of `sh verification/verify.sh`, which needs no network and no browser.
set -eu
cd "$(dirname "$0")/.."
ROOT=$(pwd)
case "$ROOT" in /tmp/*|/var/tmp/*|/dev/shm/*) echo "runtime_sim: run from a worktree, not under a temp path" >&2; exit 2;; esac

# Pins that tutorial/sources.json does not hold. Network: the suite pin in mARScom station-pins.txt at 47f581d0 (Apps' README
# names its ancestor 666586f). The STE core: the revision tutorial/cards/README.md names for the STE cards.
NETWORK_REV=7fc4008890a1d983450c3761a83bff8e629d77d1
PHOENIX_BRANCH=codex/tutorials-core-ste-sync3
PHOENIX_REV=38081e6c09e413f548237949362e90c3d99c65fc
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

step "sources: the pinned Web, Apps and Contracts"
python3 -I tools/fetch_sources.py
WEB="$T/src/mARScom-web"; APPS="$T/src/mARScom-apps"; CONTRACTS="$T/src/mARScom-contracts"

step "sources: Network at $NETWORK_REV and the STE core at $PHOENIX_REV"
[ -d "$T/src/mARScom-network" ] || git clone -q "$GH/mARScom-network.git" "$T/src/mARScom-network"
git -C "$T/src/mARScom-network" cat-file -e "$NETWORK_REV" 2>/dev/null || git -C "$T/src/mARScom-network" fetch -q origin "$NETWORK_REV"
git -C "$T/src/mARScom-network" checkout -q "$NETWORK_REV"
[ -d "$T/src/phoenix" ] || git clone -q --depth 1 --branch "$PHOENIX_BRANCH" "$GH/phoenix_nest_mars.git" "$T/src/phoenix"
[ "$(git -C "$T/src/phoenix" rev-parse HEAD)" = "$PHOENIX_REV" ] || { echo "runtime_sim: $T/src/phoenix is not at $PHOENIX_REV; delete it and run again" >&2; exit 2; }

step "pin core: a copy of Apps, cards from generate-cards, assembled, built"
cp -r "$APPS" "$RT/apps-copy"
python3 -I tools/tutorials.py generate-cards --apps-copy "$RT/apps-copy" | tail -1
python3 -I tools/tutorials.py generate-cards --apps-copy "$RT/apps-copy" --check | tail -1   # a second run changes nothing
# The only difference from the Apps checkout is the generated guide/ste folder: Apps' English cards are byte for byte the sources.
[ "$(diff -rq -x .git "$APPS" "$RT/apps-copy")" = "Only in $RT/apps-copy/guide: ste" ] || { echo "runtime_sim: the Apps copy differs from Apps beyond guide/ste" >&2; exit 1; }
python3 -B "$RT/apps-copy/assemble.py" "$T/src/mARScom-network" "$CONTRACTS" "$RT/apps-source"
cmake -S "$RT/apps-source" -B "$RT/apps-build" -DCMAKE_BUILD_TYPE=Release > "$RT/pin-cmake.log" 2>&1
cmake --build "$RT/apps-build" -j4 --target appliance-core > "$RT/pin-build.log" 2>&1 || { tail -20 "$RT/pin-build.log"; exit 1; }

step "STE core: a read-only copy, cards from generate-cards over its guide/, the Out Box STE card removed"
cp -r "$T/src/phoenix/src/appliance-core" "$RT/ste-core"
python3 -I tools/tutorials.py generate-cards --apps-copy "$RT/ste-core" | tail -1
python3 -I tools/tutorials.py generate-cards --apps-copy "$RT/ste-core" --check | tail -1
# Core code is unchanged: only the guide/ folder differs from the clone.
[ -z "$(diff -rq -x guide "$T/src/phoenix/src/appliance-core" "$RT/ste-core")" ] || { echo "runtime_sim: the STE core copy differs outside guide/" >&2; exit 1; }
/bin/rm -f "$RT/ste-core/guide/ste/MSG-OUTBOX.page"
cmake -S "$RT/ste-core" -B "$RT/ste-build" -DCMAKE_BUILD_TYPE=Release > "$RT/ste-cmake.log" 2>&1
cmake --build "$RT/ste-build" -j4 --target appliance-core > "$RT/ste-build.log" 2>&1 || { tail -20 "$RT/ste-build.log"; exit 1; }

step "Web client: a copy of the pinned Web, production build, Chromium under .t/"
mkdir "$RT/web-copy"
git -C "$WEB" archive HEAD | tar -x -C "$RT/web-copy"
( cd "$RT/web-copy" && npm ci > "$RT/npm-ci.log" 2>&1 && npx playwright install chromium > "$RT/playwright.log" 2>&1 && npm run build > "$RT/web-build.log" 2>&1 ) \
  || { echo "runtime_sim: the Web build failed; see .t/rt/*.log" >&2; exit 1; }

step "run the cases"
python3 -I - "$RT" "$WEB" "$APPS" "$T/src/mARScom-network" "$T/src/phoenix" "$(node -v)" > "$RT/versions.json" <<'PY'
import json, subprocess, sys
rt, web, apps, net, phx, node = sys.argv[1:]
rev = lambda d: subprocess.check_output(["git", "-C", d, "rev-parse", "--short=12", "HEAD"], text=True).strip()
print(json.dumps({
    "Web (gale-web)": [rev(web), f"copy, `npm ci`, `npm run build`, Playwright Chromium, node {node}"],
    "Apps core (pin)": [rev(apps), f"copy, `generate-cards`, `assemble.py` with Network {rev(net)} and the pinned Contracts, cmake Release, target appliance-core"],
    "STE core (second configuration)": [rev(phx), "phoenix_nest_mars codex/tutorials-core-ste-sync3, copy of src/appliance-core, core code unchanged, `generate-cards` over guide/, cmake Release"],
}))
PY
python3 -I verification/runtime_sim/run.py
