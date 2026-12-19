#!/usr/bin/env python3
"""Derive the editorial caption sample from a cut's t6-transcript.vtt.

usage: derive_editorial_sample.py CUT_TRANSCRIPT.vtt OUT.vtt

Keeps the cut's own transcript lines inside the window, drops the kiosk capture notices
("kiosk: the test walk is ..."), and replaces the cut's stage cues with STAGES below, each with a
plain-words explanation. Stage starts come from leg.log stamps (see captions/README.md).
"""
import re
import sys

WINDOW = (570.0, 750.0)     # t + 09:30 to t + 12:30, seconds from the run's start

# (start, end, heading, explanation). Times are seconds from the run's start.
STAGES = [
    (570.0, 580.469, 'Setup: Har is updated and checks itself',
     'Har gets the test software and checks itself before anything is sent.'),
    (580.469, 588.923, 'Setup: WWV blocks held off on Har for this run',
     'Har holds off its WWV time-signal blocks for this run and restarts its scanner.'),
    (588.923, 604.105, 'Setup: both stations check themselves together (T2)',
     'Each station checks its software, display, core, address tables, dummy load and clock before any radio step.'),
    (604.105, 606.008, 'Setup: radio front ends read and set',
     'Each station reads its radio front-end settings, sets them, and reads them again to confirm.'),
    (606.008, 673.398, 'Round trip: Har calls Gangleri, then messages and receipts both ways, from both kiosks',
     'A message is sent from one kiosk to the other station and receipted, then back the other way.'),
    (673.398, 750.0, 'ALE call: Har calls Gangleri, which is scanning',
     'Gangleri scans its channels. Har calls it. When Gangleri answers and Har acknowledges, the link is up.'),
]


def t(s):
    h, m, x = s.split(':')
    return int(h) * 3600 + int(m) * 60 + float(x)


def fmt(x):
    ms = int(round(x * 1000))
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000:03d}'


def main(src, dst):
    cues = []
    for blk in open(src).read().split('\n\n')[1:]:
        ln = blk.strip().split('\n')
        m = re.match(r'([\d:.]+) --> ([\d:.]+)', ln[1]) if len(ln) >= 3 else None
        if m:
            cues.append((t(m[1]), t(m[2]), ' '.join(ln[2:])))
    kept, dropped = [], []
    for a, b, text in cues:
        if not WINDOW[0] <= a < WINDOW[1] or '  STAGE  ' in text:
            continue
        (dropped if 'kiosk: the test walk is' in text else kept).append((a, b, text))
    out = ['WEBVTT', '',
           'NOTE', 'Editorial sample of cut cb93f52d, t + 09:30 to t + 12:30.',
           f'{len(dropped)} kiosk capture notices in this window are not shown; they stay in the event record.', '']
    for a, b, text in dropped:
        out += ['NOTE', f'dropped at {fmt(a)}: {text.split("  ", 1)[1]}', '']
    rows = [(a, b, f't + {int(a) // 60:02d}:{int(a) % 60:02d}  STAGE  {h}\n{e}') for a, b, h, e in STAGES]
    rows += kept
    rows.sort(key=lambda r: (r[0], 'STAGE' not in r[2]))
    for i, (a, b, text) in enumerate(rows, 1):
        out += [str(i), f'{fmt(a)} --> {fmt(max(b, a + 1.0))}', text, '']
    open(dst, 'w').write('\n'.join(out))
    print(len(kept), 'lines kept,', len(dropped), 'notices dropped,', len(STAGES), 'stage cues')


main(*sys.argv[1:3])
