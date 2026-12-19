#!/bin/sh
# The one verification command. Tests for the tools, then the check of pins, lint, records,
# lessons, pictures and the stale-card report. Writes verification/out/report.txt and report.json.
# Needs the pinned checkouts: python3 -I tools/fetch_sources.py (or TUT_WEB, TUT_APPS, TUT_CONTRACTS).
set -e
cd "$(dirname "$0")/.."
python3 -I -m unittest discover -s verification -p 'test_*.py'
python3 -I tools/tutorials.py check --report verification/out/report.txt "$@"
