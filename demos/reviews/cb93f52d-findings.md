# Cut cb93f52d: the five findings, measured offline

Review of the third cut of the recorded choice 6 run, made for mARScom-tutorials#1. No new run was
made and nothing on a station was touched. Every number below was measured from a read-only copy of
the files named in "Inputs". Times are video time (`t + MM:SS`, seconds from the run's start) unless
marked UTC. Statements marked **Inference** are readings of the data, not measurements.

## Inputs

| Name used below | What it is |
|---|---|
| the cut | The output folder of cut `cb93f52d`: `t6-gangleri-har.mp4` (59:08.2, 2392x1150), `t6-transcript.vtt`, `video.ass`, `frames-gangleri.ffconcat`, `frames-har.ffconcat`, `flip-report.json` |
| the run | The recorded run folder, started 2026-12-18 20:20:23.104 UTC: `leg.log` (970 lines), `meta.json`, `state-gangleri.jsonl` (724), `state-har.jsonl` (831), `frames/frames.jsonl` (3274 records) |
| the builder | `tools/t6_video.py`, greybeard-ale-public main `76d5c2b9` (772 lines). The station builder at mARScom-station `6ab5d31b` is byte-identical to it (compared with `cmp`), so every line number below holds for both. |

Source run ids: `cb93f52d` (this cut) and `96aae277` (the earlier green run, not measured here).
The run's end is 3545.2 s after its start (`meta.json`), the cut is 3548.2 s long, and the clock offsets
the builder applied to station-side times were 0.11 s (Gangleri) and 0.13 s (Har), `meta.json`
`clock_before` and `clock_after`. Frame times and `leg.log` stamps are on the recorder host's clock and
need no offset (builder lines 463-470, `parse_leg` line 176).

Not measured: the video pixels themselves. No frame was decoded or viewed for this review.

## Summary

| # | Finding | Result |
|---|---|---|
| 1 | Attach/detach chatter | 102 of 546 transcript lines (18.7 %): 52 "not attached" and 50 "attached again". The strip is 8 of 8 chatter from t+00:37.8 to t+10:18.4 and again from t+42:45.6 to t+43:31.1. |
| 2 | Capture gaps | Gangleri 19 gaps over 30 s (2107 s, 59 % of the cut). Har 15 (1305 s, 37 %), 14 without the closing gap. One frame per station during all of Setup, one per station during T2. |
| 3 | Bench-key heading | The leg ran 48:51.1 to 49:01.9 (10.7 s). Its only headers carry a station prefix, which the builder drops (lines 204-205 and 322). The rule at line 300 cannot fire. Four more rules are dead the same way. |
| 4 | T2 heading | Heading at t+09:40.5, true start t+09:48.9: 8.45 s early (reported "about 10 s"). |
| 5 | Held frames | 51 Gangleri and 72 Har pictures are held 10 s or longer. Longest hold 673.1 s (Gangleri) and 564.0 s (Har). Longest while capture was live: 67.0 s (Gangleri) and 62.0 s (Har). |

## 1. Attach/detach chatter

Measured from `t6-transcript.vtt`: 565 cues, of which 19 are STAGE cues and 546 are transcript lines.
102 of the 546 lines are kiosk capture notices (Gangleri 53, Har 49):

| Line text | Count |
|---|---|
| "kiosk: the test walk is not attached, the picture stays as it was" | 51 |
| "kiosk: the test walk is not attached yet" (Har, t+00:00.0 only) | 1 |
| "kiosk: the test walk is attached again" | 50 |

The 8-line strip under the panels shows the last `STRIP_LINES` = 8 lines regardless of their age
(builder lines 383 and 412). Measured over the cut:

- t+05:00: all eight lines are chatter (t+00:00.0, 00:14.4, 00:18.7, 00:22.1, 00:24.4, 00:27.8, 00:32.1,
  00:37.8). It stays 8 of 8 from t+00:37.8 to t+10:18.4 (9 min 40 s), because no state line exists in
  Setup, and again from t+42:45.6 to t+43:31.1.
- Averaged over the cut, 2.68 of the 8 strip lines are chatter.

Video times of the 102 lines (G = Gangleri, H = Har, `-` not attached, `+` attached again): 00:00.0 H-,
00:14.4 H+, 00:18.7 G-, 00:22.1 G+, 00:24.4 H-, 00:27.8 H+, 00:32.1 G-, 00:37.8 H-, 05:03.5 G+, 05:13.5 G-,
09:38.4 H+, 09:48.4 H-, 09:56.1 G+, 09:56.6 H+, 10:06.1 G-, 10:06.6 H-, 11:14.6 H+, 11:21.8 G+, 11:39.8 G-,
12:07.8 G+, 13:14.1 G-, 13:31.6 G+, 13:45.7 G-, 14:14.5 G+, 16:50.5 G-, 17:13.5 G+, 17:27.6 G-, 17:55.9 G+,
19:11.9 G-, 19:29.4 G+, 19:42.5 G-, 20:24.5 G+, 20:36.8 H-, 21:05.5 H+, 23:16.5 H-, 23:38.0 H+, 24:38.8 G-,
25:08.0 H-, 25:24.5 G+, 25:50.2 H+, 26:06.2 H-, 26:43.2 G-, 26:44.1 H+, 27:10.6 G+, 27:20.2 H-, 29:11.7 H+,
29:20.1 G-, 30:50.4 H-, 31:01.0 H+, 31:24.0 H-, 31:38.0 G+, 31:57.1 H+, 33:01.2 H-, 33:21.4 G-, 33:38.4 G+,
33:54.6 H+, 34:03.4 G-, 34:15.5 G+, 35:20.5 G-, 35:42.3 H-, 36:13.4 G+, 36:19.3 H+, 36:24.4 G-, 36:29.3 H-,
36:51.2 G+, 36:51.2 H+, 37:48.1 G-, 37:48.2 H-, 38:26.2 G+, 38:26.4 H+, 39:23.2 H-, 39:23.6 G-, 39:32.7 H+,
39:40.1 G+, 39:43.7 H-, 39:47.6 H+, 40:40.9 G-, 40:44.1 H-, 40:44.6 G+, 41:39.1 H+, 41:42.1 G-, 42:34.1 H-,
42:37.1 H+, 42:45.6 G+, 42:55.1 H-, 43:08.3 H+, 43:17.1 G-, 44:05.9 G+, 45:46.4 H-, 45:51.6 H+, 45:59.6 G-,
48:59.2 H-, 49:11.5 H+, 49:19.4 G+, 49:35.4 G-, 56:53.9 H-, 57:00.2 G+, 57:37.1 H+, 57:46.1 G-, 58:37.5 G+,
58:45.8 H-, 59:03.0 G-.

**Where the lines come from.** They are not in the event log. `state-gangleri.jsonl` and
`state-har.jsonl` hold 0 lines containing "attach". `transcript_lines()` writes them from the capture
gaps (builder lines 347-353): a "not attached" line 10 s (`GAP_S`, line 44) after the last frame of any
interval longer than 12 s, and an "attached again" line at the next frame unless it falls within 5 s of
the end. 52 gaps give 52 "not attached" lines, and 50 "attached again" lines because two gaps end at
the cut's end. So the event log for these lines is `frames/frames.jsonl`, the record of when each frame
was taken.

**Rule that drops them from the editorial transcript and keeps the event log.** Any transcript line
whose text begins "kiosk:" is a capture notice. Capture notices go to a separate event file, not to the
editorial `t6-transcript.vtt` and not to the strip. `frames/frames.jsonl` stays untouched. The notice is
shown by the held-frame indicator on the panel (finding 5). Change request 1 below.

## 2. Capture-gap inventory

A gap is the time between two consecutive captured frames of one station (`frames/frames.jsonl`,
field `at`, minus the run's start). "Last frame" is the capture that opens the gap. The builder marks the
gap 10 s later (line 598). Leg names are the headings in the cut; the middle "ALE call" is the cut's
second heading of that name. Normal capture cadence is one frame a second: the median interval between
frames closer than 5 s is 1.0 s (Har, 1994 intervals).

Gangleri has 1248 captured frames, the first at t+00:08.7 and the last at t+58:53.0. Har has 2025, the
first at t+00:14.4 and the last at t+58:35.8. Before their first frames the panels show black for 8.7 s
and 14.4 s (under the 30 s line, so not in the tables).

### Gangleri: 19 gaps over 30 s, 2107 s in total (59 % of the cut)

| # | Last frame | UTC | Gap (s) | Next frame | Leg at start | Leg at end |
|--|--|--|--|--|--|--|
| 1 | 00:22.1 | 20:20:45 | 281.4 | 05:03.5 | Start (stations read) | Setup: Gangleri update |
| 2 | 05:03.5 | 20:25:26 | 292.6 | 09:56.1 | Setup: Gangleri update | Setup: T2 heading |
| 3 | 09:56.1 | 20:30:19 | 85.7 | 11:21.8 | Setup: T2 heading | ALE call (first) |
| 4 | 11:29.8 | 20:31:52 | 38.1 | 12:07.8 | ALE call (first) | same |
| 5 | 13:35.7 | 20:33:58 | 38.8 | 14:14.5 | ALE call (first) | same |
| 6 | 16:40.5 | 20:37:03 | 33.0 | 17:13.5 | ALE call (first) | same |
| 7 | 17:17.6 | 20:37:40 | 38.3 | 17:55.9 | ALE call (first) | same |
| 8 | 19:32.5 | 20:39:55 | 51.9 | 20:24.5 | ALE call (first) | same |
| 9 | 24:28.8 | 20:44:51 | 55.7 | 25:24.5 | ALE call (first) | Stage 5 |
| 10 | 26:33.2 | 20:46:56 | 37.5 | 27:10.6 | Stage 5 | same |
| 11 | 29:10.1 | 20:49:33 | 147.9 | 31:38.0 | EMCON | Stage 6 |
| 12 | 35:10.5 | 20:55:33 | 62.9 | 36:13.4 | Stage 6 | same |
| 13 | 36:14.4 | 20:56:37 | 36.8 | 36:51.2 | Stage 6 | same |
| 14 | 37:38.1 | 20:58:01 | 48.1 | 38:26.2 | Stage 6 | same |
| 15 | 41:32.1 | 21:01:55 | 73.4 | 42:45.6 | Services leave and rejoin | Payload modes |
| 16 | 43:07.1 | 21:03:30 | 58.7 | 44:05.9 | Payload modes | same |
| 17 | 45:49.6 | 21:06:12 | 209.8 | 49:19.4 | ALE call (second), holds the bench-key leg | ALE call (third) |
| 18 | 49:25.4 | 21:09:48 | 454.8 | 57:00.2 | ALE call (third) | End: link quality |
| 19 | 57:36.1 | 21:17:59 | 61.5 | 58:37.5 | End: link quality | same |

### Har: 15 gaps over 30 s, 1305 s in total (37 % of the cut); 14 without gap 15

| # | Last frame | UTC | Gap (s) | Next frame | Leg at start | Leg at end |
|--|--|--|--|--|--|--|
| 1 | 00:27.8 | 20:20:50 | 550.6 | 09:38.4 | Start (stations read) | Setup: Har update |
| 2 | 09:56.6 | 20:30:19 | 78.0 | 11:14.6 | Setup: T2 heading | ALE call (first) |
| 3 | 20:26.8 | 20:40:49 | 38.7 | 21:05.5 | ALE call (first) | same |
| 4 | 23:06.5 | 20:43:29 | 31.4 | 23:38.0 | ALE call (first) | same |
| 5 | 24:58.0 | 20:45:21 | 52.2 | 25:50.2 | Stage 5 | same |
| 6 | 25:56.2 | 20:46:19 | 48.0 | 26:44.1 | Stage 5 | same |
| 7 | 27:10.2 | 20:47:33 | 121.5 | 29:11.7 | Stage 5 | EMCON |
| 8 | 31:14.0 | 20:51:37 | 43.1 | 31:57.1 | Stage 6 | same |
| 9 | 32:51.2 | 20:53:14 | 63.5 | 33:54.6 | Stage 6 | same |
| 10 | 35:32.3 | 20:55:55 | 47.0 | 36:19.3 | Stage 6 | same |
| 11 | 36:19.3 | 20:56:42 | 31.9 | 36:51.2 | Stage 6 | same |
| 12 | 37:38.2 | 20:58:01 | 48.2 | 38:26.4 | Stage 6 | same |
| 13 | 40:34.1 | 21:00:57 | 65.0 | 41:39.1 | Stage 7 | Services leave and rejoin |
| 14 | 56:43.9 | 21:17:06 | 53.2 | 57:37.1 | ALE call (third) | End: link quality |
| 15 | 58:35.8 | 21:18:58 | 32.4 | 59:08.2 | End: link quality | End: WWV (to the cut's end) |

The builder's own count (intervals over 12 s, the ones it marks) is 27 for Gangleri and 25 for Har.

### Setup and T2

- **Setup, t+00:30.9 to t+09:40.5 (the cut's Setup headings).** Gangleri has 1 captured frame (t+05:03.5).
  Har has 1 (t+09:38.4). Gangleri's gaps 1 and 2 (281.4 s and 292.6 s) and Har's gap 1 (550.6 s) cover
  almost all of it. The panels show the first picture of the run for these 9 min 10 s.
- **T2, true span t+09:48.9 to t+10:04.1 (finding 4).** Gangleri has 1 frame (t+09:56.1) and Har has 1
  (t+09:56.6). The nearest frames outside it are Gangleri t+05:03.5 and t+11:21.8, Har t+09:38.4 and
  t+11:14.6. Both stations fall in gaps over 78 s that straddle T2 (Gangleri gap 3, Har gap 2).
- **Bench-key leg (finding 3), t+48:51.1 to t+49:01.9.** No Gangleri frame (inside gap 17, 209.8 s) and
  no Har frame (Har's last frame before is t+48:49.2 and the next t+49:11.5 in `frames/frames.jsonl`;
  nothing between).
- **Inference.** The only frames inside Setup arrive at the end of each leg (Gangleri t+05:03.5, within
  6 s of the end of its update leg at t+05:09.3; Har t+09:38.4, within 2.1 s of the end of its update leg
  at t+09:40.5). The T2 frames at t+09:56 may come from the kiosk check inside T2's preflight (the
  `leg.log` text "the relay answered in 0.1 s"). That is consistent with the Python-walk frame hook
  firing only while a walk is attached, and not during Setup or T2. The offline data cannot confirm the
  cause. Change request 2 asks the recorder owner.

## 3. The missing bench-key heading

**What the leg log says.** The bench-key step is `leg.log` lines 850 to 871. The menu prints a step's
report when the step ends, so the step began where the output before it stopped (builder
`parse_leg` docstring, lines 176-186):

| Item | `leg.log` stamp | Video time | UTC |
|---|---|---|---|
| Previous step ends ("the controller-only step: exit 0", line 849) | 1797628154.244 | 48:51.1 | 21:09:14.2 |
| Bench-key report printed (lines 850 to 871) | 1797628164.958 | 49:01.9 | 21:09:25.0 |

So the bench-key leg ran from t+48:51.1 to t+49:01.9, 10.7 s (Gangleri reports "5.485 s keyed", line 857).
The step before it (the key service refusing an order not from the station controller, lines 842-849) ran
t+48:49.8 to t+48:51.1.

**What the cut shows.** The headings are:

| Heading | Starts | Ends |
|---|---|---|
| ALE call: Har calls Gangleri, which is scanning (second of this name) | 45:40.5 | 49:01.9 |
| ALE call: Har calls Gangleri, which is scanning (third of this name) | 49:01.9 | 56:52.9 |

The bench-key leg and the controller-only leg (12.1 s in all) sit inside the second ALE heading.
Per `leg.log` the ALE leg itself ran t+45:40.5 to t+48:49.8 (header line 834). The third heading is a
different test, the ALE call by link-quality ranking (`leg.log` line 872 onward), but takes the same
words, because `STAGE_PLAIN` line 290 matches both headers (`^the ALE leg: har calls gangleri`).

**Why the bench-key rule did not fire.** The builder has the rule, `STAGE_PLAIN` line 300:
`(r'^the bench key', 'Check: bench key, PTT line and first on-air step, into the dummy load')`. It
cannot match this run, for two reasons that both come from the same code:

1. The headers in `leg.log` are `== gangleri: the bench key, ...` (line 850) and `== har: the bench key, ...`
   (line 868). No header without a station prefix exists for this step. `parse_leg` splits a header with
   `who = re.match(r'(gangleri|har): (.*)', body)` (line 204) and files it as that station's own line
   (line 205 onward).
2. `stage_timeline()` keeps only headers with no station (`if who is None`, line 322), so the station
   headers never reach `plain_stage()`. Even without that filter the pattern is anchored with `^the bench
   key`, which would not match text that begins "gangleri: " (line 300).

**Same defect elsewhere (measured from the same code and log).** These `STAGE_PLAIN` entries also match
only run-wide headers, and `leg.log` prints those steps with station prefixes only, so they are dead in
this run too:

- line 288 `^the radio front end` (log lines 390 and 392; this leg ran t+10:04.1 to t+10:06.0, so the cut has
  no heading for it either),
- line 296 `^received ALE word rows` (log lines 796 and 798),
- line 298 `^opcodes ` (lines 826 and 831),
- line 299 `^gale-key refuses` (lines 842 and 847),
- line 300 `^the bench key` (lines 850 and 868).

The cut has 19 STAGE cues and none of these five. **Inference:** `STAGE_PLAIN` was written against a log
format where these steps printed one run-wide header. The estate's `leg.log` now prints them per station.
Change request 3.

## 4. T2 heading against the true leg start

| Item | Source | Video time | UTC |
|---|---|---|---|
| Heading in the cut (STAGE cue 5, "Setup: both stations check themselves together (T2)") | `t6-transcript.vtt`, cue "t + 09:40", start 00:09:40.469 | 09:40.5 | 20:30:03.573 |
| True start of T2: the header the menu echoed, "== T2 on both stations" | `leg.log` line 295, stamp 1797625812.027 | 09:48.9 | 20:30:12.027 |
| First log line of T2's own work | `leg.log` line 296, stamp 1797625812.104 | 09:49.0 | 20:30:12.104 |
| T2 ends ("T2 on both stations: exit 0") | `leg.log` line 389, stamp 1797625827.209 | 10:04.1 | 20:30:27.209 |

**Offset: the heading is 8.45 s early** (812.027 minus 803.573). The reported "about 10 s" is not
reproduced; 8.45 s is the measured value. Measured the same way, the heading for "--fresh har" is 8.0 s
early (stamp at 05:17.2, heading at 05:09.3).

**Why.** The builder says a header the menu echoed at the leg's start lands within a second of its own
stamp (`parse_leg` docstring, lines 183-185), but the code treats every header the same: the time is the
stamp of the last line before the header's burst (lines 191-193, 199). Before T2's header the menu printed
the "WWV hold har" step's single line at stamp 812.027 (`leg.log` line 294), in the same burst as the header.
The last line before that burst is the end of the "--fresh har" step at stamp 803.573 (line 293). The 8.45 s
between them is the WWV hold step's own work (Har's WWV is held off and its scanner restarts), which the
builder gives to the T2 heading. "--fresh har" is early by the same mechanism: the "WWV hold gangleri" line (`leg.log` line 172) shares
its stamp with the "== --fresh har" header (line 173), and the step's own work (about 8 s) is given to
the heading.

The true T2 leg (9:48.9 to 10:04.1) is 15.2 s long. The cut shows T2's heading for 25.5 s, so 8.45 s of it
(33 %) belongs to the WWV hold step, which has no heading. The cut's captures in T2's true span: Gangleri 1,
Har 1 (finding 2). Change request 4.

## 5. Held frames

A picture in the cut is held from its capture until the next real change: the builder zeroes the title
bar's clock before comparing (`signatures()`, line 469, and `CHANGE_PX`, line 436), and shows a picture
only when its screen is new or its content changed (`shown_pictures()`, lines 548-550). So the kiosk's
clock in a held picture is the clock at the time of capture. **Age** below is the video time minus the
capture time of the picture on screen, which is the age of the clock in the picture (**inference:** this
assumes the kiosk's title-bar clock reads the capture time within the 0.11 to 0.13 s clock offset in
`meta.json`; no picture was decoded).

Measured from `frames-gangleri.ffconcat` (414 pictures) and `frames-har.ffconcat` (640 pictures), with
capture times from `frames/frames.jsonl`:

| Measure | Gangleri | Har |
|---|---|---|
| Pictures held 10 s or longer | 51 | 72 |
| Held 30 s or longer | 26 | 27 |
| Held 60 s or longer | 10 | 7 |
| Longest hold (age at its end) | 673.1 s (picture from t+00:08.7) | 564.0 s (picture from t+00:14.4) |
| Of the holds of 10 s or more, held while captures kept arriving | 28 | 49 |
| Longest hold while captures kept arriving | 67.0 s (shown from t+22:00.4, 67 captures) | 62.0 s (shown from t+47:13.5, 62 captures) |

The handoff's "up to about 44 s behind" is not reproduced. The measured maximum under live capture is
67.0 s (Gangleri) and 62.0 s (Har); with the capture gaps it is 673.1 s and 564.0 s. **Inference:** the
44 s may come from a different definition (for example the longest hold of one kind of panel stretch).

### The held stretches

Longest holds first (age s, shown from, picture captured at the same time unless noted):

| Station | Age (s) | Shown from | Captures during hold |
|---|---|---|---|
| Gangleri | 673.1 | 00:08.7 | 4 |
| Gangleri | 454.8 | 49:25.4 | 1 |
| Gangleri | 209.8 | 45:49.6 | 1 |
| Gangleri | 147.9 | 29:10.1 | 1 |
| Gangleri | 74.5 | 41:31.1 | 2 |
| Gangleri | 67.9 | 35:06.5 | 6 |
| Gangleri | 67.0 | 22:00.4 | 67 |
| Gangleri | 64.7 | 24:19.8 | 10 |
| Gangleri | 62.1 | 37:24.1 | 15 |
| Gangleri | 61.5 | 57:36.1 | 1 |
| Har | 564.0 | 00:14.4 | 2 |
| Har | 121.5 | 27:10.2 | 1 |
| Har | 96.2 | 09:38.4 | 2 |
| Har | 66.1 | 40:33.0 | 2 |
| Har | 65.5 | 32:49.1 | 3 |
| Har | 62.0 | 47:13.5 | 62 |
| Har | 60.2 | 37:26.2 | 13 |
| Har | 55.3 | 56:41.8 | 3 |
| Har | 52.2 | 24:58.0 | 1 |
| Har | 52.0 | 17:57.8 | 52 |

Two kinds exist and need different words on the panel:

- **No capture** (the capture gaps of finding 2): the kiosk was not being recorded, the picture stays.
  The clock in it grows old.
- **Capture live, picture unchanged** (28 Gangleri and 49 Har holds of 10 s or more): frames kept arriving
  but changed nothing except the title-bar clock, which the builder ignores. The clock in the held picture
  is old while the kiosk is live. A viewer reads the old clock as the time now. This is the case the
  finding describes.

The walk-flip stretches in `flip-report.json` also drop frames: Gangleri t+34:52.5 to 36:13.4 (20 frames,
3 dropped), Har t+14:14.5 to 16:41.5 (148, 21), t+21:53.5 to 23:06.5 (74, 8) and t+32:33.1 to 32:51.2
(19, 2). They are ordinary holds from the viewer's side.

### Indicator the builder should draw

This is a proposal for the builder's owner, derived from the numbers above. It is not code.

- **When:** from the moment a panel's age reaches 10 s (the builder's own `GAP_S`, line 44, whose comment
  already says a kiosk with no new picture for this long "is marked on its panel", though the code only
  writes transcript lines, lines 347-353) until a different picture replaces it.
- **Where:** on that panel's own header band (`HEAD_H` = 60 px, line 37), right-aligned, so it never
  covers the kiosk picture. Not in the transcript strip.
- **What it says:** two states, redrawn every second like the cut's clock (line 399):
  - No capture in the last 12 s: `NO CAPTURE  last picture 05:12 old` (red).
  - Capture live, picture unchanged: `HELD  picture 01:07 old` (amber).
  Ages are `MM:SS`, `H:MM:SS` past an hour. Add the picture's own time: `picture from t + 05:03`.
- **Age:** video time at that second minus the capture time of the picture on screen, from the same
  `frames/frames.jsonl` field that builds the `.ffconcat` files. The indicator ends the second a new
  picture is shown.
- **Expected load on this cut:** it would appear on 51 Gangleri and 72 Har pictures (holds of 10 s or more).

## Change requests for mARScom-station

Each is written to be filed as its own issue on mARScom-station. Builder means `tools/t6_video.py`;
the recorder and the capture hook are named by role because their files were not part of this review.

### CR 1. Builder: capture notices out of the editorial transcript, into an event file

- **Problem:** 102 of 546 transcript lines in cut `cb93f52d` are "kiosk: the test walk is ..." notices,
  and the 8-line strip is all notices from t+00:37.8 to t+10:18.4.
- **Change:** `transcript_lines()` (lines 342-353) stops adding the notices to the editorial list.
  `subs()` (line 421), `write_vtt()` (line 372) and `write_ass()` (line 387) get the editorial list only.
  The notices are written to a separate event file in the output folder, one record per notice with
  video time, UTC, station and kind (not attached, attached again, not attached yet). The capture record
  `frames/frames.jsonl` is not changed.
- **Check:** the editorial `t6-transcript.vtt` has 444 transcript lines and 19 STAGE cues for this input;
  the event file has 102 records; the strip never shows a notice.

### CR 2. Recorder and capture hook: frames in every leg, and gaps recorded as events

- **Problem:** Gangleri has one frame in all of Setup (9 min 10 s), Har one; each has one frame in T2's
  15.2 s; 19 and 15 gaps over 30 s (finding 2). The nearest cause named in the data is the walk's frame
  hook firing only while a walk is attached (**inference**).
- **Change (recorder owner to decide how):** capture one frame a second (the cadence the recorder keeps
  in live legs) for each station in every leg, including the `--fresh` update legs, T2, the
  controller-only and bench-key legs, and write an explicit record when the capture stops and starts,
  with the reason, so the builder reads gaps from the record and does not infer them from missing frames.
- **Check:** on the next recorded run, no gap over 30 s inside Setup or T2 for either station, and every
  gap the recorder cannot avoid has a reason in its record. Any capture request goes through the bench
  coordination issue, mARScom#1, which the bench lead alone answers.

### CR 3. Builder: station-prefixed step headers become headings

- **Problem:** the bench-key leg (t+48:51.1 to 49:01.9) has no heading and sits under "ALE call". Five
  `STAGE_PLAIN` rules (lines 288, 296, 298, 299, 300) are dead in this run because `leg.log` prints those
  steps only as `== gangleri: ...` and `== har: ...` (log lines 390/392, 796/798, 826/831, 842/847, 850/868).
- **Change:** `parse_leg()` (lines 204-206) and `stage_timeline()` (line 322): when a station-prefixed
  header's text, with the prefix removed, matches a `STAGE_PLAIN` pattern, it is a stage. The two stations'
  headers printed at the same instant are one stage. Keep dropping station-prefixed headers that match no
  pattern (the Setup detail lines).
- **Also:** give the link-quality-ranked ALE call (log line 872) its own heading in `STAGE_PLAIN`, so two
  consecutive headings do not read the same ("ALE call: Har calls Gangleri, which is scanning" at both
  t+45:40.5 and t+49:01.9).
- **Check:** this run gives headings at t+48:49.8 (key service refuses a foreign order), t+48:51.1 (bench
  key) and t+10:04.1 (radio front end), and the third ALE heading reads differently from the second.

### CR 4. Builder: a header echoed at the leg's start takes its own stamp

- **Problem:** T2's heading is 8.45 s early (t+09:40.5 against the true t+09:48.9), "--fresh har"'s is
  8.0 s early. `parse_leg()` gives a header the stamp of the last line before its burst (lines 191-199),
  which gives the previous step's own work to the next heading when that step printed a single line.
- **Change:** for headers the menu echoes at a leg's start, use the header's own stamp, and keep the
  previous-burst rule for legs that print their report at the end. The data shows the difference: T2's
  first log line follows its header by 0.077 s (`leg.log` lines 295 and 296), where an end-printed
  report has its header and body in one burst. The builder's owner picks the test.
- **Check:** this run's T2 heading at t+09:48.9, "--fresh har" at t+05:17.2, and the WWV hold step (t+09:40.5
  to t+09:48.9) shown as its own stage or as part of Setup, by the owner's choice.

### CR 5. Builder: held-picture indicator and age on the panel

- **Problem:** pictures are held up to 673.1 s (Gangleri) and 564.0 s (Har), and up to 67.0 s and 62.0 s
  while capture was live, with an old kiosk clock in them.
- **Change:** draw the indicator specified in "Indicator the builder should draw" above: panel header band,
  right-aligned, two states (NO CAPTURE and HELD), threshold `GAP_S` = 10 s, age in `MM:SS` from the
  capture time of the picture on screen, redrawn each second.
- **Check:** on this input the indicator appears on 51 Gangleri and 72 Har pictures, shows 673.1 s at the
  end of Gangleri's first picture, and is absent while a panel's picture is under 10 s old.

## Missing inputs

- The station builder and the greybeard-ale-public builder at `76d5c2b9` are byte-identical, so the
  comparison "station builder against the original" shows no difference.
- No frame was decoded, so the clock text inside held pictures was not read. The age is derived from
  capture times (stated as inference above).
- The cut's `video.ass` was not parsed; strip contents were derived from `t6-transcript.vtt` with the
  builder's rule (last 8 lines by start time).
- Run `96aae277` (the earlier green run) was not measured.
- The recorder and the capture hook source were not provided, so change request 2 names no file or line.
