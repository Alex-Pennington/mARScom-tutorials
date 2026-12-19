# Caption tracks

Two files: the full editorial track of cut `cb93f52d` and a three-minute sample of it. The track is the
one to use. Both are WebVTT, sanitized, and derived by a script from the cut's own transcript and the
recorded run's logs. Nothing in them is typed in by hand except the stage sentences in the script.

## cb93f52d-editorial-track.vtt

The whole cut, t + 00:15.9 to t + 59:08.2 (the cut is 59:08.216 long): 619 cues.

| Cues | Count | What they are |
|---|---|---|
| Stage | 30 | A heading and one plain-words sentence, at the true start of each leg (the cut had 19 stage cues). A stage with no footage for a station carries a "No footage" line. |
| Transcript | 444 | The cut's own lines, copied word for word, with their own times. |
| Capture gap | 34 | One per station and gap over 30 s: Gangleri 19, Har 15. Each says what is missing, the age of the picture the panel keeps, and the stages it covers. |
| Held picture | 111 | Gangleri 43, Har 68. A picture held 10 s or longer, outside a capture gap, with its age rising from the first to the last second of the cue. |

### How each finding is handled

1. **Chatter ([finding 1](../reviews/cb93f52d-findings.md)).** The 102 "kiosk: the test walk is ..."
   notices (52 "not attached", 50 "attached again") are not cues. A NOTE at the top counts them. The
   event record, `frames/frames.jsonl` in the run, is not touched, and the gap and held cues below are
   built from it.
2. **Capture gaps (finding 2).** Every gap over 30 s gets a "NO CAPTURE" cue for its station, from the
   last frame to the next one (the same 19 and 15 gaps as the review's tables). A stage of 5 s or more in
   which a station has at most one captured frame carries "No footage: ..." in its stage cue. This is how
   Setup (one frame per station in all of it), T2 (one frame each) and the bench-key leg (none) are
   flagged.
3. **Bench-key heading (finding 3).** The bench-key leg has its own heading at t + 48:51.1 and the
   controller-only leg at t + 48:49.8. The station-prefixed headers in `leg.log` are matched with the
   prefix removed. The radio front-end leg (t + 10:04.1) has a heading too. The link-quality ALE call
   (t + 49:01.9) is worded differently from the two earlier ALE calls ("ALE call again" for the second).
4. **T2 heading (finding 4).** T2 starts at t + 09:48.9, not the cut's t + 09:40.5 (8.45 s early). The
   8.45 s between, t + 09:40.5 to t + 09:48.9, is the WWV hold on Har and has its own stage. "--fresh har"
   starts at t + 05:17.2, not the cut's t + 05:09.3 (8.0 s early); the 8.0 s between is the WWV hold on
   Gangleri, also its own stage.
5. **Held pictures (finding 5).** The track marks a picture from the moment its age reaches 10 s, until
   a different picture replaces it. "HELD" means a frame arrived in the last 12 s but the picture did not
   change; "NO CAPTURE" means none did. The cue says the picture's own time and its age at the start and
   end of the cue. The review's numbers hold: 51 Gangleri and 72 Har pictures are held 10 s or longer.
   The cues for the long gaps replace the held cues during the gap, so one span is never captioned twice.

These are caption cues, not a burned-in badge: the badge on the panel is the builder's change (change
request 5 in the review). The track says in words what the badge would show.

### True leg starts

The menu prints a step's report when the step ends, but echoes a few headers when the step begins. Lines
stamped within 0.05 s of each other are one burst of output. A header that is the last line of its burst
was echoed at the start of the leg: the leg starts at its own stamp. A header with lines after it in its
burst came with the leg's report: the leg started where the output before it stopped. This is the rule
the builder's own `parse_leg` docstring states, applied to both cases; the builder applies only the
second. A leg's heading ends where the next one starts.

### Provenance

| Item | Value |
|---|---|
| Source run | choice 6 run `cb93f52d`, started 2026-12-18 20:20:23 UTC, 3545.2 s long (`meta.json`) |
| Cut | the third cut, 3548.216 s, made with the builder below; its `t6-transcript.vtt` and `frames-*.ffconcat` are the inputs |
| Builder revision (the cut's) | greybeard-ale-public main `76d5c2b9`, `tools/t6_video.py` (the run's `meta.json` records the same head) |
| Derivation tool | [`../tools/derive_editorial_track.py`](../tools/derive_editorial_track.py), git blob `d6dc7139` (the commit that adds it is the branch commit); test: [`../tools/test_derive_editorial_track.py`](../tools/test_derive_editorial_track.py) |
| Review | [`../reviews/cb93f52d-findings.md`](../reviews/cb93f52d-findings.md) |

A new render of the cut does not change this record: record a new render's builder revision separately.

### What it holds and does not

The track holds the station names Gangleri and Har, stage and message-state words, key-down lengths and
times. It holds no call sign, ALE address, frequency, channel identifier, serial, host path, frame or
recording. The stage sentences restate the menu's own step names and `leg.log` lines; they add no rule
or step. The scrub check (a pattern search over this file, the tool and the test) was run before the
commit.

### Rerun

```
python3 -I demos/tools/derive_editorial_track.py <cut folder> <run folder> demos/captions/cb93f52d-editorial-track.vtt
python3 -I demos/tools/test_derive_editorial_track.py
```

The cut folder and the run folder are not in this repository (they hold the recordings and frames). The
output is a function of their files alone, so a second run is byte-identical. Run it twice and `cmp` the
files to check.

## cb93f52d-editorial-sample.vtt

A sanitized editorial sample of cut `cb93f52d`: three minutes (t + 09:30 to t + 12:30) around the
start of the T2 check. It shows what the cut's transcript reads like once the capture chatter is
removed and each stage carries a plain-words explanation. It is a sample for review, not the full
transcript.

### How it was derived

Input: the cut's `t6-transcript.vtt` (565 cues). Script: [`../tools/derive_editorial_sample.py`](../tools/derive_editorial_sample.py).

1. **Window.** Keep transcript lines whose start falls in t + 09:30 to t + 12:30. The sample has 28
   lines, copied word for word from the cut.
2. **Chatter removed.** The 10 lines in the window that begin "kiosk: the test walk is ..." (attached
   again, not attached) are not shown as cues. Each is kept as a `NOTE` block, which a player does not
   display, so the sample still says what was dropped. Rule and counts: see
   [finding 1](../reviews/cb93f52d-findings.md).
3. **Stage cues replaced.** The cut's own stage cues are dropped from the window and replaced by six
   cues, each a heading plus one explanatory sentence. The sentences restate what the menu's own step
   names and `leg.log` lines say each stage does; they add no rule or step.
4. **Stage times corrected where measured.** T2 starts at t + 09:48.9, not the cut's t + 09:40.5
   ([finding 4](../reviews/cb93f52d-findings.md)). The 8.4 s between is shown as its own cue, the WWV
   hold step, with the builder's own start rule. The radio front-end step (t + 10:04.1 to 10:06.0) has
   a cue, which the cut lacks ([finding 3](../reviews/cb93f52d-findings.md)). All other times are the
   cut's.
5. **Scrub.** The sample holds only the station names Gangleri and Har, stage and message-state words,
   and key-down lengths. It holds no call sign, ALE address, frequency, channel identifier, serial, host
   path or recording. The scrub grep for the commit was run over this file.

### Rerun

```
python3 -I demos/tools/derive_editorial_sample.py <cut's t6-transcript.vtt> demos/captions/cb93f52d-editorial-sample.vtt
```

The cut's transcript is not in this repository (it sits next to the video, which is not published).
