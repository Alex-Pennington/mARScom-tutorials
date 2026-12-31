# T02 · Practice with sample traffic

[Offline player](public/index.html) · [1080p video](public/T02-Practice-traffic.mp4) · [English captions](source/english.srt) · [Lesson text](../../tutorial/build/new-en/T02.md)

Download `public/index.html` with GitHub's **Download raw file** button and open it in a browser. The single file contains all seven screens, the technician artwork, narration and the Training guide card.

![T02 showing the simulator and the technician on the first step](preview.png)

Choose **Play lesson** for a 65-second narrated walkthrough. Choose **Try it** for guided keyboard practice. On touch screens, tap the dark button below the instructions. The prototype follows the successful path, ignores unrelated keys and cannot contact a station.

**Guide card** displays the Training page. **Lesson text** gives the full seven steps. The technician's prompts and voice condense the lesson for pacing. F11 in training affects the practice copy only. In the captured example, the station itself happens to be in radio silence already. Turn training off before using the station's own radio silence controls.

The player starts paused. Select a step while paused to see its result. Select a step during playback to hear it from the beginning. **Enlarge** displays the full underlying capture. Automatic zoom starts off if the device requests reduced motion.

## Sources

- `mARScom-tutorials` at `bbea594e42cd0301621478c5e33ae781aa4199ee`, using `tutorial/records/training.new-en.json` and `tutorial/build/new-en/T02.md`.
- `mARScom-web` at the lesson's pinned revision `1d57279652bccc9238154a3d7931a184404af44c`. The seven full-size captures follow the actual keys in the English Web simulator. The display uses the green theme on a 1280 × 720 viewport. The Training guide is from `src/core/core-guide/TRAINING.page`. Zoom targets use the simulator's element positions. The player does not redraw the terminal.
- `gale-web-tutorials` at `43a9a96a2f0ea5c5357699b3033194d0d54fb166`. The two original JPEGs in `src/assets/images` are `pose_point_screen_1795881430976.jpg` and `pose_thumbs_up_1795881431640.jpg`. The pointing pose faces the station on desktop.
- Original English narration synthesized with Sound in three sections, joined and raised by 8 dB, then encoded as a mono MP3. The video includes selectable English captions. No existing recording was spliced into this lesson.
- Barlow, IBM Plex Sans and IBM Plex Mono are bundled locally. License text is included in the player and under `source/type/`.

## Rebuild and check

Run `python3 build.py` from this directory to verify the captured screen hashes and generate the complete HTML player in `public/index.html`. The build uses only Python's standard library. No server or external assets are required for the resulting player.

Use `python3 check.py` for offline playback, input and layout checks with Python Playwright and Chromium at `/usr/bin/chromium`. A URL argument tests a hosted copy. For the MP4, run `python3 -m http.server 3000 --bind 127.0.0.1 --directory public` here, then run `python3 film.py` in a second terminal in the same directory with FFmpeg available. This renders a new copy in `public/T02-Practice-traffic.mp4`.

This prototype uses a snapshot of the simulator. Playwright followed the [training record](../../tutorial/records/training.new-en.json) with `?stub=1&profile=new&lang=en` and checked the screen labels and confirmation prompts. The sample identifiers are simulated. The images, narration and timings stay fixed when the lesson changes. See [the capture design](../../docs/design.md#56-captures) for the separate process for maintained lesson pictures.
