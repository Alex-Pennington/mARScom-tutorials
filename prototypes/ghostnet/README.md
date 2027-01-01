# No-radio technical preview

Internal review drafts for the independent GhostNet evaluation. These films show the operator's view of mARScom. They carry no endorsement or claim about an over-the-air link. Use the written candidate 11 evaluation materials for the actual checks. Wait for an invitation before testing.

| Film | Length | Review files |
|---|---|---|
| [Meet mARScom](meet/) | 1:21 | [MP4](meet/review/Meet-mARScom.mp4) · [English captions](meet/english.srt) |
| [Your First Five Minutes](first-five/) | 2:00 | [MP4](first-five/review/Your-First-Five-Minutes.mp4) · [English captions](first-five/english.srt) |
| [Become an Alpha Tester](alpha/) | 1:30 | [MP4](alpha/review/Become-an-Alpha-Tester.mp4) · [English captions](alpha/english.srt) |

For a single player with all three videos, see the [tutorial player and iframe guide](../../EMBED.md).

Download the MP4 using **Download raw file** on GitHub. Alternatively, from this folder run `python3 -m http.server 4244 --bind 127.0.0.1` and open [the Meet mARScom player](http://127.0.0.1:4244/meet/review/), [the practice walkthrough](http://127.0.0.1:4244/first-five/review/) or [the tester orientation](http://127.0.0.1:4244/alpha/review/). The video, narration, chapters and captions need no connection to a station.

These cuts stay separate from the [T02 prototype](../T02/), which shows candidate 10. No footage or audio from a live station is used.

## Rebuild the follow-up films

Start the loopback server above from this folder. In a second terminal here, use Python 3 with Playwright and NumPy, Chromium at /usr/bin/chromium and FFmpeg with libx264 and ffprobe. The renderer reads the captured frames and narration locally. It uses the technician art, fonts, stylesheet and review player template in meet/.

```sh
python3 common/render.py first-five
python3 common/final.py first-five
python3 common/verify.py first-five
```

Replace `first-five` with `alpha` in all three commands to build the tester orientation. For a quick still-frame check, use `python3 common/render.py first-five --proof 10 35 68 92`. Verification checks framing, video decoding, duration, English caption loading, chapter metadata and seeking across desktop, tablet and phone widths.
