#!/bin/sh
# Every positive and negative assertion is fatal on an unexpected result.
set -eu
cd "$(dirname "$0")/.."
exec python3 -I verification/make_evidence.py
