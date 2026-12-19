#!/usr/bin/env python3
"""Clone the pinned Web, Apps and Contracts checkouts under .t/src (read only inputs).

Run as `python3 -I tools/fetch_sources.py`. Needs git and network access to the public repos.
Set TUT_WEB, TUT_APPS or TUT_CONTRACTS to use a checkout elsewhere instead (it must be at the pin).
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tutlib import ROOT, config  # noqa: E402

cfg = config()
dest = ROOT / ".t" / "src"
dest.mkdir(parents=True, exist_ok=True)
for r in cfg["repos"].values():
    d = dest / r["repo"]
    if not d.is_dir():
        subprocess.run(["git", "clone", "-q", f"https://github.com/Alex-Pennington/{r['repo']}.git", str(d)], check=True)
    if subprocess.run(["git", "-C", str(d), "cat-file", "-e", r["rev"]]).returncode != 0:
        subprocess.run(["git", "-C", str(d), "fetch", "-q", "origin", r["rev"]], check=True)
    subprocess.run(["git", "-C", str(d), "checkout", "-q", r["rev"]], check=True)
    print(f"{r['repo']} at {r['rev'][:12]}")
