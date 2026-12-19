# Caption samples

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
