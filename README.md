# mARScom Tutorials

The tutorial lessons and guide-card checks for mARScom, built from the code they describe. A lesson is a walk with words on it.
The walk names each step by the action it takes, and the key comes from Web's sheet, so a key change changes the record and the
rendered lesson with no prose edit. Lesson prose uses placeholders and never types a key or a screen word. A check fails when
anything is stale, missing or typed by hand.

This repository teaches. It holds no deployment maps and no station test wiring. The plan for moving this work here is
[docs/move-plan.md](docs/move-plan.md). The design is [docs/design.md](docs/design.md).

## Layout

| Folder | Holds | Written by |
|---|---|---|
| `docs/` | The move plan, the design, the [inventory](docs/inventory.md) of mixed material, the [proposal for Contracts](docs/contracts-guide-fields-proposal.md) | hand |
| `tutorial/cards/` | One editable file per guide card and language: `en/<ID>.page` and `ste/<ID>.page` (47 each). Apps' `guide/` layout is generated from them. See [tutorial/cards/README.md](tutorial/cards/README.md) | hand, `tools/tutorials.py review card` writes the STE marker |
| `tutorial/lessons/` | One English and one Simplified Technical English (STE) file per lesson: `T07.en.md`, `T07.ste.md`. One `## step-name` block per walk step | hand |
| `tutorial/walks/` | The walk of each lesson: named steps, the key action of each, the words read by tag. Imported once from Web's walk record. Web owns walks and should adopt this form | `tools/tutorials.py import-walk`, then hand |
| `tutorial/records/` | The walk record of each walk and row (`new:en`, `new:ste`): keys, labels and words resolved, with the SHA-256 of every Web file used | generated |
| `tutorial/build/` | The rendered lessons for each row | generated |
| `tutorial/captures/` | Pictures and their provenance files (`<lesson>.<step>.<row>.png` and `.json`) | Web's screenshot tool, then `tools/tutorials.py sidecar` |
| `tutorial/sources.json` | The pinned Web, Apps and Contracts revisions and where the cards live | hand, after review |
| `tutorial/reviews.json` | The review ledger: the digests a reviewer approved for each STE card and STE lesson block | `tools/tutorials.py review` only |
| `tools/` | `tutorials.py` (the command, including `generate-cards`), `tutlib.py`, `cardlib.py`, `fetch_sources.py`, `card_table.py` | hand |
| `verification/` | `verify.sh` (the one command), the tests, `known-gaps.json`, `evidence/` | hand |
| `demos/` | Recorded and appliance demos. Owned by the demo agent. See `demos/README.md` once it lands | demo agent |

Never edit a generated file. The check compares each one with a fresh generation and fails on any difference.

## Setup

Python 3 and git. No other dependency. The tools use only the standard library.

Place the pinned checkouts. Either run

    python3 -I tools/fetch_sources.py

which clones mARScom-web, mARScom-apps and mARScom-contracts from GitHub into `.t/src` and checks out the revisions in
`tutorial/sources.json`, or put your own checkouts beside this one (`../mARScom-web` and so on), or point `TUT_WEB`, `TUT_APPS` and
`TUT_CONTRACTS` at them. A checkout that is not at its pin fails the check and names the `git checkout` that fixes it.
These checkouts are inputs and are only read.

## Verify (the one command)

    sh verification/verify.sh

It runs the tests of the tools, then `python3 -I tools/tutorials.py check`. The check does these in order:

1. Each pinned checkout is at its pinned revision.
2. Lesson prose is linted: a typed key, a step the walk lacks and a missing tag each fail with the file and step.
3. Every record and rendered lesson equals a fresh generation from the sheets, language files and prose. A hand-edited or out-of-date file fails
   and names the Web files that changed.
4. Each picture has a provenance file whose digest equals the current record of its step. A stale picture fails and names the retake step.
5. The stale-card report: one row per card source and language with its screen, status (current, stale or missing), whether the guide would answer an
   STE request with English (fallback), the changed dependency, the owning file and the exact step to correct it. Totals follow.
   Lesson blocks are reported the same way.

The report is written to `verification/out/report.txt` and `report.json`. The command exits 0 when nothing required is stale or missing, 1 when
something is, and 2 when an input is missing so verification cannot run. `verification/known-gaps.json` waives exactly the gaps that exist at the
pins today (the 47 STE cards are stale against their English or unreviewed, and 2 English cards name keys the sheet does not bind). An unused waiver fails. `check --strict` ignores the waivers.

CI runs the same command (`.github/workflows/verify.yml`) when this repository's sources or pins change, on a `sources-changed` dispatch from an
owning repository, and weekly.

## Runtime simulation

    sh verification/runtime_sim.sh

Builds the pinned Apps core, a read-only copy of the STE-aware core and the pinned Web client from disposable copies under `.t/`, with the cards
written by `generate-cards`. It then asks each core for an embedded, a locally overridden and a fallback guide page, and presses `?` on the screen in
the Web client under headless Chromium. It exits 0 only when all cases render as expected, and writes
[verification/evidence/runtime-sim.md](verification/evidence/runtime-sim.md). It needs network, node, cmake and a C++ compiler, so it is not part of
`verify.sh`. `RT_CLEAN=1` also removes the downloaded clones, npm cache and browser first.

## Generate

    python3 -I tools/tutorials.py build            # writes tutorial/records and tutorial/build
    python3 -I tools/tutorials.py build --check    # writes nothing; fails on any difference

A second `build` writes nothing. To change a key, change Web's sheet and rebuild: the record and the lesson follow. To change wording,
edit the English block in `tutorial/lessons/T07.en.md`, then rebuild.

## Keep an STE translation current

An English edit makes the STE pair stale until a person reviews it. Regeneration never clears it, and neither does editing the marker by hand.

    python3 -I tools/tutorials.py review lesson T07 --step emcon-on --reviewer NAME
    python3 -I tools/tutorials.py review card MAIN --reviewer NAME

Read the STE text against the English first. The command records the digests you approved in `tutorial/reviews.json` and writes the marker.
An STE edit after a review makes the pair stale again.

## Guide cards

The editable source of each card is a file here: `tutorial/cards/en/<ID>.page` and `tutorial/cards/ste/<ID>.page`. An STE file's first line is
`; EN_SHA256 <digest of the English file>`. The stale-card report reads these files and Web's mirror (`src/core/core-guide/<ID>.page`, synced with
Web's `core-guide:sync`). It also prints how far Apps' `guide/` is from the sources, for information only.

Write Apps' `guide/` layout into a disposable copy of Apps. A second run changes nothing, and `--check` writes nothing and fails on a difference:

    cp -r <Apps checkout> .t/apps-copy
    python3 -I tools/tutorials.py generate-cards --apps-copy .t/apps-copy

This repository never writes into Apps. How Apps takes the generated files in its card migration is open; see the move plan and
[tutorial/cards/README.md](tutorial/cards/README.md).

## Preview

Open any file in `tutorial/build/new-en/` or `tutorial/build/new-ste/` in a Markdown viewer. These are the texts an operator reads.
The player is not here; where it lives is Alex's decision.

## Add a lesson

1. Import or write the walk: `python3 -I tools/tutorials.py import-walk <task> --ids <names>` (names one step each; `--hint N=table.action` settles a key bound twice).
2. Write `tutorial/lessons/Tnn.en.md` and `Tnn.ste.md` with one block per step. Placeholders: `{{key}}`, `{{label}}`, `{{screen}}`, `{{text:TAG}}`, `{{read:WHERE}}`.
   A step may also carry `typed` (what the operator types, described; never the text itself), `press` with a `source` (a key no sheet
   binds, such as Tab between form fields; the pinned file that shows it is named, and the record flags the step `unsheeted`), and
   `reads` with `slots` (fills `{n}`-style slots in the words; an open slot fails the build). A walk lists what the pinned sources
   cannot settle in `notDeterminable`; write none of it into a lesson.
3. `python3 -I tools/tutorials.py build`, review the rendered file, `review lesson`, then `sh verification/verify.sh`.

Evidence of the first hand-off: [verification/evidence/first-handoff.md](verification/evidence/first-handoff.md).
