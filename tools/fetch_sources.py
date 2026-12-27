#!/usr/bin/env python3
"""Clone Web, Apps and Contracts under .t/ (read only inputs).

Run as `python3 -I tools/fetch_sources.py` for the pinned revisions, in .t/src. With `--main` it checks out the head of
each repository's default branch, in .t/main. Needs git and network access to the public repos.
Set TUT_WEB, TUT_APPS or TUT_CONTRACTS to use a checkout elsewhere instead.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tutlib import ROOT, config  # noqa: E402

main = sys.argv[1:] == ["--main"]
if sys.argv[1:] not in ([], ["--main"]):
    sys.exit("usage: fetch_sources.py [--main]")
cfg = config()
dest = ROOT / ".t" / ("main" if main else "src")
dest.mkdir(parents=True, exist_ok=True)
for r in cfg["repos"].values():
    d = dest / r["repo"]
    if not d.is_dir():
        subprocess.run(["git", "clone", "-q", f"https://github.com/Alex-Pennington/{r['repo']}.git", str(d)], check=True)
    rev = r["rev"]
    if main:
        subprocess.run(["git", "-C", str(d), "fetch", "-q", "origin"], check=True)
        rev = "origin/HEAD"
    elif subprocess.run(["git", "-C", str(d), "cat-file", "-e", rev]).returncode != 0:
        subprocess.run(["git", "-C", str(d), "fetch", "-q", "origin", rev], check=True)
    subprocess.run(["git", "-C", str(d), "checkout", "-q", "--detach", rev], check=True)
    head = subprocess.check_output(["git", "-C", str(d), "rev-parse", "--short=12", "HEAD"], text=True).strip()
    print(f"{r['repo']} at {head}")
