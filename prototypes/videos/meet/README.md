# Meet mARScom

Test version · candidate 11 screens. No-radio practice · No delivery expected. The movie is 81 seconds, 1920 × 1080 at 24 fps. It shows selected checks from the practice card. The installation, restart and network-disconnect exercises are outside this cut. No radio, delivery or performance test is implied.

The English screen captures are from a disposable local build of the candidate 11 Web client and application core, with a test ARS service table, TEST-A, a disconnected station controller, no transmitter and radio silence on. Practice mode refused the invented message locally. The opening uses a typing effect on the captured form. The component diagram and report panel are editorial graphics. The technician, fonts and visual layout come from the T02 prototype at mARScom-tutorials 074785e. The synthesized Sound narration uses the T02 voice with edited timing and levels.

## References

- [Candidate 11 documents, including the practice card](https://github.com/Alex-Pennington/mARScom/tree/5b73a8dbc774f4482cda103e92ecf7fe79d4e730/docs) and [PR1 guide](https://github.com/Alex-Pennington/mARScom/blob/pr1/docs/pr1/05-guide.md)
- Web 9f5f4ab70bd72145d74307f30b395896a2922229, Apps 35b6d11e3b077dcd24086b456fde0bea35d19c67, Network 751057bb5b2affac3ab8ace6a4fb6baab4914005 and Contracts e827eb22e550e5020cc55d764e9a0b571bc02595.

## Rebuild from the captured frames

From this folder, serve its parent on loopback only with `python3 -m http.server 4244 --bind 127.0.0.1 --directory ..`. In a second terminal here, run `python3 captions.py`, `python3 render.py` and `bash final.sh`. Use Python Playwright, NumPy, Chromium in /usr/bin and FFmpeg with libx264. Run `python3 verify.py` with the same local server to test chapter navigation and the English track. The browser review page lives under review/.
