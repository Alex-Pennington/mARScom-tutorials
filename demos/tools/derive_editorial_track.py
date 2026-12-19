#!/usr/bin/env python3
"""Derive the whole-cut editorial caption track for a recorded choice 6 run.

usage: derive_editorial_track.py CUT_DIR RUN_DIR OUT.vtt

CUT_DIR  the cut's output folder: t6-transcript.vtt, frames-gangleri.ffconcat, frames-har.ffconcat
RUN_DIR  the recorded run folder: leg.log, meta.json, frames/frames.jsonl
OUT.vtt  the editorial WebVTT (the only file written)

Both inputs are read only. The output is a function of their contents alone: no clock, no host path and no
random value reaches it, so a second run gives byte-identical output.

What it does (mARScom-tutorials#1, review demos/reviews/cb93f52d-findings.md):

1. The cut's transcript lines are copied word for word, except the kiosk capture notices ("kiosk: the test
   walk is ..."), which are dropped from the track and only counted in a NOTE. The event record
   (frames/frames.jsonl) is not touched. Finding 1.
2. The cut's own stage cues are replaced by stage cues placed at the true leg starts measured from leg.log,
   each with a plain-words explanation. Findings 3 and 4 (see "true start" below).
3. A "no footage" line is added to a stage cue for a station that has at most one captured frame in a stage
   of 5 s or more. Finding 2.
4. One cue per capture gap over 30 s per station (finding 2), and one cue per held stretch of a picture, with
   the picture's age (finding 5), outside those gaps.

True start of a leg. The menu prints a step's report when the step ends, but echoes a few headers when the
step begins. Lines stamped within BURST_S of each other are one burst of the menu's output.
  * A header that is the last line of its burst was echoed at the leg's start: the leg started at the
    header's own stamp.
  * A header (or step report line) with more lines after it in its burst was printed with the leg's report:
    the leg started where the output before it stopped, the last stamp of the previous burst.
A station-prefixed header ("== gangleri: ...") is matched with its prefix removed.
"""
import bisect
import json
import re
import sys

BURST_S = 0.05          # leg.log lines stamped this close are one burst (the builder's own value)
GAP_S = 30.0            # a capture gap is reported from this length (finding 2)
HELD_S = 10.0           # a held picture is flagged from this age (the builder's GAP_S, finding 5)
LIVE_S = 12.0           # no capture in this long is "NO CAPTURE"; otherwise capture is live (finding 5)
MIN_STAGE_S = 5.0       # a stage shorter than this gets no "no footage" line
STATIONS = ('gangleri', 'har')

# (key, kind, pattern, [(heading, explanation), ...]).  kind 'h': a header line ("== ..."), station prefix removed;
# 'l': a step's report line. A rule that matches in more than one place takes the entries in order
# (the last entry repeats). The sentences restate the menu's own step names and leg.log lines; they add no rule.
RULES = [
    ('t0t1', 'h', r'^T0 and T1 not run',
     [('Start: the menu begins', 'The menu runs only the station part of choice 6. Its T0 and T1 steps are not run.')]),
    ('prekey', 'h', r'^both stations checked before',
     [('Start: both stations are checked before any setup',
       'Each station is read only: its line API, its address tables and a T2 check on that station alone. Nothing is changed or sent.')]),
    ('read', 'h', r'^the stations, read before',
     [('Start: both stations are read before the run',
       'The menu reads the state each station is in before it changes anything: no take-over, no round trip running, services active.')]),
    ('cleanup', 'h', r'^a test service left',
     [('Setup: leftover test service cleared',
       'A test service left by an earlier scan step would be taken out. Neither station had one left.')]),
    ('fresh-g', 'h', r'^--fresh gangleri',
     [('Setup: Gangleri is updated and checks itself',
       'Gangleri gets the test software from the master, then runs its own T2 check before any radio step.')]),
    ('wwv-g', 'l', r'^WWV hold gangleri:',
     [('Setup: WWV blocks held off on Gangleri for this run',
       'Gangleri holds off its WWV time-signal blocks for this run and its scanner is restarted.')]),
    ('fresh-h', 'h', r'^--fresh har',
     [('Setup: Har is updated and checks itself',
       'Har gets the test software from the master, then runs its own T2 check before any radio step.')]),
    ('wwv-h', 'l', r'^WWV hold har:',
     [('Setup: WWV blocks held off on Har for this run',
       'Har holds off its WWV time-signal blocks for this run and its scanner is restarted.')]),
    ('t2', 'h', r'^T2 on both stations',
     [('Setup: both stations check themselves together (T2)',
       'Each station checks its software, display, core, address tables, dummy load and clock before any radio step.')]),
    ('frontend', 'h', r'^the radio front end',
     [('Setup: radio front ends read and set',
       'Each station reads its radio front-end settings, sets them, and reads them again to confirm.')]),
    ('t3', 'h', r'^T3: gale-roundtrip',
     [('Round trip: Har calls Gangleri, then messages and receipts both ways, from both kiosks',
       'A message is sent from one kiosk to the other station and receipted, then back the other way.')]),
    ('ale', 'h', r'^the ALE leg: har calls gangleri, which scans',
     [('ALE call: Har calls Gangleri, which is scanning',
       'Gangleri scans its channels. Har calls it. When Gangleri answers and Har acknowledges, the link is up.'),
      ('ALE call again: Har calls Gangleri, which is scanning',
       'The same call, repeated after the payload-mode and transmit-read checks and walked on both kiosks.')]),
    ('stage5', 'h', r'^Stage 5',
     [('Stage 5: each station answers and receipts by itself',
       'Machine mode and auto-QSL are granted. Gangleri sends to Har and Har receipts by itself, then the other way, and the grants are restored.')]),
    ('emcon', 'h', r'^EMCON revokes',
     [('EMCON: radio silence, every grant revoked, Gangleri then Har',
       'Each station in turn is put into radio silence (EMCON); every grant is revoked, then each station is restored.')]),
    ('stage6', 'h', r'^Stage 6',
     [('Stage 6: fixed-channel RLSU call and 5066 ARQ message',
       'Gangleri calls Har, then Har calls Gangleri, by RLSU on a fixed channel, with a message sent by ARQ. Each station then goes back to 2G ALE.')]),
    ('followon', 'l', r'^ALE follow-on: PASS',
     [('ALE follow-on: the call moves both stations to a data channel',
       'A call carries a follow-on request. Both links move to the data channel, a message and its receipt cross, and the link is released. Gangleri calls Har, then Har calls Gangleri.')]),
    ('stage7', 'h', r'^Stage 7',
     [('Stage 7: voice, Gangleri to Har and back',
       'A source clip is encoded with Codec2 700C and sent each way, through both kiosks. The MELPe modes are skipped: MELPe is not installed on this host.')]),
    ('rejoin', 'h', r'^services leave and rejoin',
     [('Services leave and rejoin the scan, Gangleri then Har',
       'Each station\'s test service is switched off and on again, and the scan follows it. Nothing is keyed.')]),
    ('wordlabel', 'h', r'^received ALE word rows',
     [('Check: received ALE words carry their channel label',
       'Each station\'s received ALE word rows are read to check that each carries its channel\'s label. Read only.')]),
    ('payload', 'h', r'^payload modes on the air',
     [('Payload modes: each mode keyed over the air, Gangleri to Har and back',
       'Each payload mode is keyed into the dummy loads and decoded, and its content is checked, one direction then the other.')]),
    ('opcodes', 'h', r'^opcodes ',
     [('Check: the radio\'s transmit state read on receive',
       'The radio\'s TX state and meters are read on receive through gale-rx (opcodes 10, F7 and BD). Read only. Har\'s radio offers no TX read.')]),
    ('refuses', 'h', r'^gale-key refuses',
     [('Check: the key service refuses an order not from the station controller',
       'An order from a process outside the controller\'s unit must be refused, and the radio must stay unkeyed. Nothing is keyed.')]),
    ('bench', 'h', r'^the bench key',
     [('Check: bench key, PTT line and first on-air step, into the dummy load',
       'Gangleri keys the bench key, the PTT line and the first on-air step into the dummy load. The steps do not apply to Har.')]),
    ('ale-lqa', 'h', r'^the ALE leg: har calls gangleri, walked',
     [('ALE call by link quality: Har calls Gangleri on the channel its ranking puts first',
       'Link quality is polled across the scan channels, and the call goes out on the channel the ranking puts best.')]),
    ('lqa', 'h', r'^LQA by service',
     [('End of run: link quality kept and reported per service',
       'Each station keeps and reports link quality per service, Gangleri then Har.')]),
    ('emcon-off', 'h', r'^EMCON off',
     [('End of run: EMCON off', 'EMCON is turned off on both stations, so neither is left in radio silence.')]),
    ('ans-off', 'h', r'^ALE answers off',
     [('End of run: ALE answers off', 'ALE answers are turned off on both stations, so neither is left answering calls.')]),
    ('grants-off', 'h', r'^standing grants off',
     [('End of run: standing grants off', 'Machine mode, auto-QSL and routing grants are turned off on both stations.')]),
    ('wwv-back', 'h', r'^WWV blocks back on',
     [('End of run: WWV blocks back on', 'The WWV time-signal blocks are given back to both stations and their scanners restarted.')]),
]


# ---- small helpers --------------------------------------------------------------------------------------------

def vtt_time(x):
    ms = int(round(x * 1000))
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000:03d}'


def clock(x):
    s = int(x)
    return f't + {s // 60:02d}:{s % 60:02d}'


def age(x):
    s = int(round(x))
    return f'{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60:02d}:{s % 60:02d}'


# ---- inputs ---------------------------------------------------------------------------------------------------

def load_run(run):
    meta = json.load(open(f'{run}/meta.json'))
    start = meta['start']
    total = round(meta['end'] - start + 3.0, 3)       # the builder's cut length: the run's length and 3 s
    cap = {st: [] for st in STATIONS}
    for line in open(f'{run}/frames/frames.jsonl'):
        r = json.loads(line)
        if 'file' in r and r.get('station') in cap:
            cap[r['station']].append(r['at'] / 1000 - start)
    for st in cap:
        cap[st].sort()
    return meta, start, total, cap


def parse_bursts(run, start):
    """[[(rel_s, text), ...], ...]: leg.log's stamped lines grouped into bursts."""
    bursts, last = [], None
    for line in open(f'{run}/leg.log', errors='replace'):
        m = re.match(r'(\d+\.\d+) (.*)', line.rstrip('\n'))
        if not m:
            continue
        stamp = float(m.group(1))
        if last is None or stamp - last > BURST_S:
            bursts.append([])
        last = stamp
        bursts[-1].append((round(stamp - start, 3), m.group(2)))
    return bursts


def leg_starts(bursts):
    """[(start_s, key)]: the true start of each leg a RULES entry names, in time order."""
    seen = {}
    found = []
    for bi, burst in enumerate(bursts):
        before = bursts[bi - 1][-1][0] if bi else None
        taken = set()
        for li, (t, text) in enumerate(burst):
            h = re.match(r'== (.*)', text)
            body = None
            if h:
                body = re.sub(r'\s*\([^)]*\)\s*$', '', h.group(1)).strip()
                body = re.sub(r'^(gangleri|har): ', '', body)
            for key, kind, pat, _ in RULES:
                if key in taken:
                    continue
                if kind == 'h' and body is not None and re.search(pat, body):
                    pass
                elif kind == 'l' and h is None and re.search(pat, text):
                    pass
                else:
                    continue
                taken.add(key)
                echoed = h is not None and li == len(burst) - 1
                t0 = t if (echoed or before is None) else before
                found.append((t0, key, seen.get(key, 0)))
                seen[key] = seen.get(key, 0) + 1
    found.sort(key=lambda e: (e[0], [r[0] for r in RULES].index(e[1])))
    return found


def read_cut(cut):
    """(transcript lines [(start, end, text)], the cut's own stage cue count, dropped notices [(t, station, text)])."""
    lines, stages, dropped = [], 0, []
    for blk in open(f'{cut}/t6-transcript.vtt').read().split('\n\n')[1:]:
        ln = blk.strip('\n').split('\n')
        m = re.match(r'(\d+):(\d\d):(\d\d\.\d+) --> (\d+):(\d\d):(\d\d\.\d+)', ln[1]) if len(ln) >= 3 else None
        if not m:
            continue
        a = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
        b = int(m[4]) * 3600 + int(m[5]) * 60 + float(m[6])
        text = ' '.join(ln[2:])
        if '  STAGE  ' in text:
            stages += 1
        elif 'kiosk: the test walk is' in text:
            dropped.append((a, text.split('  ', 1)[1]))
        else:
            lines.append((a, b, text))
    return lines, stages, dropped


def read_ffconcat(cut, st, start):
    """[(shown_from, duration, captured_at or None)] for the pictures of one panel (None: the black first picture)."""
    rows, t = [], 0.0
    ents = re.findall(r"file '([^']*)'\nduration ([\d.]+)", open(f'{cut}/frames-{st}.ffconcat').read())
    for path, dur in ents:
        name = path.rsplit('/', 1)[-1]
        ct = int(name.split('.')[0]) / 1000 - start if re.fullmatch(r'\d+\.jpg', name) else None
        rows.append((t, float(dur), ct))
        t += float(dur)
    return rows


# ---- the findings ---------------------------------------------------------------------------------------------

def shown_capture(pics, t):
    """Capture time of the picture on a panel just after t (None: the black picture, or nothing shown yet)."""
    cur = None
    for t0, d, ct in pics:
        if t0 <= t + 0.001:
            cur = ct
    return cur


def capture_gaps(ts, total):
    pts = [0.0] + ts + [total]
    return [(a, b) for a, b in zip(pts, pts[1:]) if b - a > GAP_S]


def held_runs(pics, ts, total, gaps):
    """[(from_s, to_s, kind, captured_at, age_from, age_to)] for pictures held HELD_S or longer, outside the gaps."""
    out = []
    for t0, d, ct in pics:
        if ct is None or d < HELD_S:
            continue
        a, b = max(t0, ct + HELD_S), min(t0 + d, total)
        if b - a <= 0:
            continue
        i0, i1 = bisect.bisect_right(ts, a), bisect.bisect_left(ts, b)
        cuts = sorted({a, b} | {c for c in ts[i0:i1] if a < c < b}
                      | {c + LIVE_S for c in ts[max(i0 - 1, 0):i1] if a < c + LIVE_S < b})
        segs = []
        for x, y in zip(cuts, cuts[1:]):
            mid = (x + y) / 2
            k = bisect.bisect_right(ts, mid) - 1
            kind = 'HELD' if k >= 0 and mid - ts[k] <= LIVE_S else 'NO CAPTURE'
            if segs and segs[-1][2] == kind:
                segs[-1] = (segs[-1][0], y, kind)
            else:
                segs.append((x, y, kind))
        for x, y, kind in segs:
            for gx, gy in [(x, y)] if not gaps else cut_out((x, y), gaps):
                if gy - gx >= 1.0:
                    out.append((gx, gy, kind, ct, gx - ct, gy - ct))
    return out


def cut_out(seg, gaps):
    """seg without the spans in gaps."""
    parts, x = [], seg[0]
    for ga, gb in sorted(gaps):
        if gb <= x or ga >= seg[1]:
            continue
        if ga > x:
            parts.append((x, ga))
        x = max(x, gb)
    if x < seg[1]:
        parts.append((x, seg[1]))
    return parts


# ---- the track ------------------------------------------------------------------------------------------------

def build(cut, run):
    meta, start, total, cap = load_run(run)
    bursts = parse_bursts(run, start)
    starts = leg_starts(bursts)
    lines, cut_stage_cues, dropped = read_cut(cut)
    rule = {r[0]: r for r in RULES}
    stages = []
    for i, (t0, key, nth) in enumerate(starts):
        ents = rule[key][3]
        head, expl = ents[min(nth, len(ents) - 1)]
        end = starts[i + 1][0] if i + 1 < len(starts) else total
        stages.append((t0, end, head, expl))

    cues = []        # (start, end, order, text)
    for t0, end, head, expl in stages:
        notes = []
        for st in STATIONS:
            n = bisect.bisect_left(cap[st], end) - bisect.bisect_left(cap[st], t0)
            if end - t0 >= MIN_STAGE_S and n <= 1:
                notes.append(f'{st.capitalize()} ' + ('no frames' if n == 0 else 'one frame only'))
        text = f'{clock(t0)}  STAGE  {head}\n{expl}'
        if notes:
            text += '\nNo footage: ' + '; '.join(notes) + f' in this stage ({round(end - t0)} s long); the panel keeps an earlier picture.'
        cues.append((t0, end, 0, text))

    def stages_over(a, b):
        return [h for s, e, h, _ in stages if s < b and e > a]

    ngap = {}
    for st in STATIONS:
        gaps = capture_gaps(cap[st], total)
        ngap[st] = gaps
        pics = read_ffconcat(cut, st, start)
        for a, b in gaps:
            over = stages_over(a, b)
            span = ('It covers ' + '; '.join(over) + '.') if len(over) <= 3 else (
                f'It covers {len(over)} stages, from "{over[0]}" to "{over[-1]}".')
            ct = shown_capture(pics, a)
            held = (f'The panel keeps the picture captured at {clock(ct)}; its kiosk clock is not the time now '
                    f'(age {age(a - ct)} rising to {age(b - ct)}).') if ct is not None else 'The panel is black.'
            cues.append((a, b, 1, f'{st.capitalize()} panel: NO CAPTURE for {round(b - a)} s, {clock(a)} to {clock(b)}. '
                                  f'Footage is missing here. {held} {span}'))
        for a, b, kind, ct, a0, a1 in held_runs(pics, cap[st], total, gaps):
            why = ('capture is live (a frame within 12 s) but the picture has not changed' if kind == 'HELD'
                   else 'no frame has arrived for 12 s or more')
            text = (f'{st.capitalize()} panel: {kind}, {why}. Picture from {clock(ct)}, age {age(a0)} rising to '
                    f'{age(a1)}. The kiosk clock in it is not the time now.')
            cues.append((a, b, 2, text))
    for a, b, text in lines:
        cues.append((a, b, 3, text))
    cues.sort(key=lambda c: (round(c[0], 3), c[2], c[3]))

    kinds = {'attached again': 0, 'not attached': 0}
    for _, text in dropped:
        kinds['attached again' if 'attached again' in text else 'not attached'] += 1
    out = ['WEBVTT', '',
           'NOTE', 'Editorial caption track for the whole of cut cb93f52d (choice 6 run cb93f52d).',
           'Derived by demos/tools/derive_editorial_track.py; see demos/captions/README.md for provenance.', '',
           'NOTE',
           f'{len(dropped)} kiosk capture notices are not shown ({kinds["not attached"]} "not attached" and '
           f'{kinds["attached again"]} "attached again"); they stay in the event record.',
           f'{len(lines)} transcript lines are copied word for word from the cut. The cut\'s {cut_stage_cues} stage cues '
           f'are replaced by {len(stages)} stage cues at the true leg starts.', '']
    for i, (a, b, _, text) in enumerate(cues, 1):
        out += [str(i), f'{vtt_time(a)} --> {vtt_time(max(b, a + 1.0))}', text.replace('-->', '->'), '']
    stats = {'cues': len(cues), 'stages': len(stages), 'lines': len(lines), 'dropped': len(dropped),
             'gaps': {st: len(ngap[st]) for st in STATIONS}, 'total': total,
             'held': {st: sum(1 for c in cues if c[2] == 2 and c[3].startswith(st.capitalize())) for st in STATIONS},
             'cut_stage_cues': cut_stage_cues}
    return '\n'.join(out), stats


def main(cut, run, dst):
    text, stats = build(cut, run)
    with open(dst, 'w') as f:
        f.write(text)
    print(json.dumps(stats, sort_keys=True))


if __name__ == '__main__':
    main(*sys.argv[1:4])
