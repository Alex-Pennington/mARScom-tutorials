#!/usr/bin/env python3
"""Print the card inventory table (markdown) for the pinned inputs.

Columns: card, screens, English at the Apps pin, KEY lines, HELP line, STE at the Apps pin, STE on the
migration branch (a directory given with --branch-ste), and whether that STE card's marker matches the Apps English.
Run: python3 -I tools/card_table.py [--branch-ste DIR --branch-en DIR]
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cardlib import HDR, parse_card, read_cards  # noqa: E402
from tutlib import config, expand, sha  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--branch-en")
ap.add_argument("--branch-ste")
a = ap.parse_args()
cfg = config()
en, ste = read_cards(expand(cfg, cfg["cards"]["en"])), read_cards(expand(cfg, cfg["cards"]["ste"]))
ben = read_cards(a.branch_en) if a.branch_en else {}
bste = read_cards(a.branch_ste) if a.branch_ste else {}
print("| Card | Screens | English | KEY lines | HELP line | STE at Apps pin | STE on branch | Branch STE marker matches Apps English |")
print("|---|---|---|---|---|---|---|---|")
for cid in sorted(en):
    t = en[cid].decode()
    c = parse_card(en[cid])
    m = re.match(re.escape(HDR) + r"([0-9a-f]{64})", bste[cid].decode()) if cid in bste else None
    print(f"| {cid} | {' '.join(c['screens']) or cid} | yes | {len(c['keys'])} | {'yes' if re.search(r'^HELP ', t, re.M) else 'no'} | "
          f"{'yes' if cid in ste else 'no'} | {'yes' if cid in bste else 'no'} | "
          f"{('yes' if m and m.group(1) == sha(en[cid]) else 'no') if cid in bste else '-'} |")
