# Demos

Demo material for the mARScom tutorials: a recorded, annotated T6 run of Gangleri and Har, and the
plans behind it. The top-level owner of the tutorials is the [tutorials README](../README.md); this
folder is the demo agent's part (mARScom-tutorials#1).

## What is here

| Path | Holds |
|---|---|
| [`plans/demo-video-plan.md`](plans/demo-video-plan.md) | The plan for the recorded and annotated T6 video: Alex's rulings and the research notes on the kiosk relay, audio sources, subtitle sources, encoding and serving. |
| [`plans/demo-appliance-plan.md`](plans/demo-appliance-plan.md) | The interactive live demo plan. **Parked.** Alex answered "Plan only for now". No droplet exists. |
| [`reviews/cb93f52d-findings.md`](reviews/cb93f52d-findings.md) | The five open findings on the latest cut, measured offline, with a change request for each owner. |
| [`captions/`](captions/README.md) | The full sanitized editorial caption track of cut `cb93f52d`, a three-minute sample of it, and how both were derived. |
| [`tools/derive_editorial_track.py`](tools/derive_editorial_track.py) | Derives the full track from the cut's transcript and the run's logs. Its test is `tools/test_derive_editorial_track.py`. |
| [`tools/derive_editorial_sample.py`](tools/derive_editorial_sample.py) | The small script that derives the sample. |

Each plan opens with a provenance header: source repo, branch, commit, path and what was scrubbed.

## No recordings here

This repository is public. It holds no audio, video, frames or recordings, no host paths, no call signs
or station ALE addresses, no frequencies or channel identifiers and no serials. The cut and the run it
came from stay on the development host. Stations are named Gangleri and Har only.

## The source runs and the builder

| Item | Value |
|---|---|
| Run behind the third and latest cut | choice 6 run `cb93f52d` (started 2026-12-18 20:20 UTC, 59:08 cut, 2392x1150) |
| Run behind the second cut | choice 6 run `96aae277`, the green recorded run |
| Builder revision the cut was made with | greybeard-ale-public main `76d5c2b9`, `tools/t6_video.py` |
| Station builder now | mARScom-station `6ab5d31b`, `tools/t6_video.py` (byte-identical to the one above when compared for the review) |
| Superseded | branch `feat/t6-video` (tip `b87ea1b8`): the station lead merged its own recorder into public main (PRs #128 and #129). Use main. |

A new render does not change this record: record a new render's builder revision separately from the
source run.

## Layout rule

The layout follows Alex's direction of 2026-12-17/18 (summarized, not quoted, in mARScom-tutorials#1):

- Both station panels are visible all the time: Gangleri's audio on the left, Har's on the right. The
  video does not flip between them.
- The synchronized transcript sits under both panels.
- Subtitles explain each stage: what the appliance is doing and what stage it is in.

## Status

- **Recorded video:** the current path. Five findings on the cut `cb93f52d` are reviewed in
  [`reviews/cb93f52d-findings.md`](reviews/cb93f52d-findings.md). The recorder, builder and capture-hook
  changes belong to mARScom-station; the review ends in a change request for each. Capture requests go
  through the bench coordination issue, mARScom#1. The bench lead alone controls the station lock,
  recording and T6.
- **Interactive live demo:** parked. See [`plans/demo-appliance-plan.md`](plans/demo-appliance-plan.md).
