#!/usr/bin/env python3
"""Small test for derive_editorial_track.py, on a synthetic run (no recording, no station data).

usage: python3 -I demos/tools/test_derive_editorial_track.py

Scratch goes under the repository's .t/ folder (gitignored), never under /tmp.
"""
import importlib.util
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRATCH = os.path.join(HERE, '..', '..', '.t')
spec = importlib.util.spec_from_file_location('d', os.path.join(HERE, 'derive_editorial_track.py'))
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)

START = 1000000.0


def lg(t, text):
    return f'{START + t:.3f} {text}\n'


def make(root):
    run, cut = os.path.join(root, 'run'), os.path.join(root, 'cut')
    os.makedirs(os.path.join(run, 'frames'))
    os.makedirs(cut)
    json.dump({'start': START, 'end': START + 197.0}, open(f'{run}/meta.json', 'w'))
    log = [
        # a header echoed at the leg's start (last line of its burst): the leg starts at the header's own stamp
        lg(10.0, '== T2 on both stations'), lg(10.1, 'T2 on both stations: addresses from the master'),
        lg(25.0, 'T2 on both stations: exit 0'),
        # a report printed at the leg's end, header first: the leg starts where the output before it stopped
        lg(40.0, '== gangleri: the bench key, the PTT line and the first on-air step'),
        lg(40.0, 'gangleri: bench-steps: exit 0'), lg(40.0, 'the bench key and first on-air step: exit 0'),
        lg(60.0, '== LQA by service: gangleri, then har'), lg(60.0, 'the LQA by service step: exit 0'),
    ]
    open(f'{run}/leg.log', 'w').writelines(log)
    frames = []
    # Gangleri: a frame a second to t = 20, then a 100 s gap, then to the end. Har: no frames from t = 20.
    for t in list(range(1, 21)) + list(range(120, 190)):
        frames.append({'station': 'gangleri', 'at': int((START + t) * 1000), 'file': f'gangleri/{int((START + t) * 1000)}.jpg'})
    for t in range(1, 21):
        frames.append({'station': 'har', 'at': int((START + t) * 1000), 'file': f'har/{int((START + t) * 1000)}.jpg'})
    open(f'{run}/frames/frames.jsonl', 'w').writelines(json.dumps(r) + '\n' for r in frames)
    for st in d.STATIONS:
        mine = [r for r in frames if r['station'] == st]
        shown = [mine[0]['at'], mine[-1]['at']]            # two pictures: the first, held to the last, then the last
        with open(f'{cut}/frames-{st}.ffconcat', 'w') as f:
            f.write('ffconcat version 1.0\n' + "file 'black-x.jpg'\nduration 1.000\n")
            f.write(f"file 'frames/{st}/{shown[0]}.jpg'\nduration {(shown[1] - shown[0]) / 1000:.3f}\n")
            f.write(f"file 'frames/{st}/{shown[1]}.jpg'\nduration {200.0 - (shown[1] - START * 1000) / 1000:.3f}\n")
            f.write(f"file 'frames/{st}/{shown[1]}.jpg'\n")
    cues = [('00:00:00.000 --> 00:00:01.000', 't + 00:00  Har: kiosk: the test walk is not attached yet'),
            ('00:00:12.000 --> 00:00:18.000', 't + 00:12  Gangleri: transmitting: key down 2.0 s'),
            ('00:00:20.000 --> 00:00:26.000', 't + 00:20  Har: kiosk: the test walk is attached again'),
            ('00:00:05.000 --> 00:00:30.000', 't + 00:05  STAGE  the cut\'s own heading')]
    open(f'{cut}/t6-transcript.vtt', 'w').write(
        'WEBVTT\n\n' + ''.join(f'{i}\n{a}\n{t}\n\n' for i, (a, t) in enumerate(cues, 1)))
    return cut, run


def main():
    os.makedirs(SCRATCH, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=SCRATCH) as root:
        cut, run = make(root)
        out1, stats = d.build(cut, run)
        out2, _ = d.build(cut, run)
        assert out1 == out2, 'a second run must be byte-identical'
        assert stats['dropped'] == 2 and stats['lines'] == 1 and stats['cut_stage_cues'] == 1, stats
        assert 'kiosk: the test walk' not in out1.split('\n\n', 3)[-1].replace('NOTE', ''), 'chatter must not be a cue'
        assert 't + 00:12  Gangleri: transmitting: key down 2.0 s' in out1, 'transcript lines are copied'
        assert "the cut's own heading" not in out1, "the cut's own stage cues are replaced"
        # the echoed T2 header starts at its own stamp (t = 10.0), the report-at-the-end bench key at the end of
        # the previous burst (t = 25.0)
        assert '00:00:10.000 --> 00:00:25.000\nt + 00:10  STAGE  Setup: both stations check themselves together' in out1
        assert '00:00:25.000 --> 00:00:40.000\nt + 00:25  STAGE  Check: bench key' in out1
        # the capture gap: Gangleri 20 s to 120 s; Har from 20 s to the end of the cut (200 s: run 197 s and 3 s)
        assert 'Gangleri panel: NO CAPTURE for 100 s, t + 00:20 to t + 02:00' in out1, out1
        assert 'Har panel: NO CAPTURE for 180 s, t + 00:20 to t + 03:20' in out1
        assert stats['gaps'] == {'gangleri': 1, 'har': 1}, stats
        # a stage with at most one frame for a station carries the explicit line
        assert re.search(r'Check: bench key[^\n]*\n[^\n]*\nNo footage: Gangleri no frames; Har no frames', out1)
        # a held picture shows its age
        assert 'age 00:10 rising to' in out1
        assert d.age(3725) == '1:02:05' and d.age(67) == '01:07'
    print('ok')


if __name__ == '__main__':
    sys.exit(main())
