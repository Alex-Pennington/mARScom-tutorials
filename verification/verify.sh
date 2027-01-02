#!/bin/sh
# The one verification command. Tests for the tools, then the check of pins, lint, records, lessons, pictures and the
# stale-card report. Writes verification/out/report.txt and report.json. Run it on the build host, not on a station.
#
#   sh verification/verify.sh          against the pinned checkouts (python3 -I tools/fetch_sources.py)
#   sh verification/verify.sh main     fetch the heads of Web, Apps and Contracts and report what is stale against them
#
# Exit 0: nothing stale or missing. 1: something is, and the report names it. 2: an input is missing; nothing was verified.
set -e
cd "$(dirname "$0")/.."
case "${1:-}" in
  main)
    shift
    python3 -I tools/fetch_sources.py --main || exit 2
    export TUT_WEB="$PWD/.t/main/mARScom-web" TUT_APPS="$PWD/.t/main/mARScom-apps" TUT_CONTRACTS="$PWD/.t/main/mARScom-contracts"
    set -- --no-pin-check "$@" ;;
esac
python3 -I -m unittest discover -s verification -p 'test_*.py'
python3 -I tools/tutorials.py check --strict --report verification/out/report.txt "$@"
python3 -I verification/guide_inputs.py
