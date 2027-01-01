# mARScom Tutorials

The tutorial lessons and guide-card checks for mARScom, built from the code they describe. A lesson is a walk with words on it.
The walk names each step by the action it takes, and the key comes from Web's sheet, so a key change changes the record and the
rendered lesson with no prose edit. Lesson prose and guide cards use placeholders and never type a key. A check fails when
anything is stale, missing or typed by hand.

This repository teaches. It holds no deployment maps and no station test wiring. The plan for moving this work here is
[docs/move-plan.md](docs/move-plan.md). The design is [docs/design.md](docs/design.md).

## Layout

| Folder | Holds | Written by |
|---|---|---|
| `docs/` | The move plan, the design, the [inventory](docs/inventory.md) of mixed material, the [proposal for Contracts](docs/contracts-guide-fields-proposal.md) | hand |
| `tutorial/cards/` | One editable file per guide card and language: `en/<ID>.page` and `ste/<ID>.page` (47 each). Apps' `guide/` and Web's mirror are generated from them. See [tutorial/cards/README.md](tutorial/cards/README.md) | hand, `tools/tutorials.py review card` writes the STE marker |
| `tutorial/lessons/` | One English and one Simplified Technical English (STE) file per lesson: `T07.en.md`, `T07.ste.md`. One `## step-name` block per walk step | hand |
| `tutorial/walks/` | The walk of each lesson: named steps, the key action of each, the words read by tag. Imported once from Web's walk record. Web owns walks and should adopt this form | `tools/tutorials.py import-walk`, then hand |
| `tutorial/records/` | The walk record of each walk and row (`new:en`, `new:ste`): keys, labels and words resolved, with the SHA-256 of every Web file used | generated |
| `tutorial/build/` | The rendered lessons for each row | generated |
| `tutorial/captures/` | Pictures and their provenance files (`<lesson>.<step>.<row>.png` and `.json`) | Web's screenshot tool, then `tools/tutorials.py sidecar` |
| `tutorial/unsheeted-keys.json` | The keys a card names that no sheet binds, each with the Web file that shows it | hand |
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

    sh verification/verify.sh          # at the pinned revisions
    sh verification/verify.sh main     # fetches the heads of Web, Apps and Contracts, then reports against them

It runs the tests of the tools, then `tools/tutorials.py check`. The check does these in order:

1. Each pinned checkout is at its pinned revision (not with `main`).
2. Lesson prose is linted: a typed key, a step the walk lacks and a missing tag each fail with the file and step.
3. Every record and rendered lesson equals a fresh generation from the sheets, language files and prose. A hand-edited or out-of-date
   file fails and names the Web files that changed.
4. Each picture has a provenance file whose digest equals the current record of its step.
5. The stale-card report: one row per card and language with its screen, status (current, stale or missing), whether the guide would
   answer an STE request with English (fallback), the changed dependency, the owner and the step that corrects it. A card is stale when
   it types a key, names a key no sheet has, differs from what Apps' `guide/` or Web's mirror holds, or when its STE text has no review
   of the text now rendered. The report counts reviews by a person and by an agent apart.

The report is written to `verification/out/report.txt` and `report.json`. Exit 0: nothing stale or missing. Exit 1: something is, and
the report names it. Exit 2: an input is missing, so nothing was verified. `verification/known-gaps.json` can waive a named gap; an
unused waiver fails, and `check --strict` ignores the file. No GitHub job runs any of this: run the command after a change in Web, Apps
or here.

## Runtime simulation

    sh verification/runtime_sim.sh

Builds the pinned Apps core and Web client from disposable copies under `.t/`. It then asks the core for an embedded, a locally overridden and a fallback guide page, and presses `?` on the screen in
the Web client under headless Chromium, and compares the keys Web draws with the sheet's. It exits 0 only when all cases render as expected, and writes
[verification/evidence/runtime-sim.md](verification/evidence/runtime-sim.md). `sh verification/make_evidence.sh` writes
[verification/evidence/stale-report-demo.md](verification/evidence/stale-report-demo.md): a changed key and an English edit flag their
dependencies, and a review clears them.

The simulation needs network, node, cmake and a C++ compiler, so it is not part of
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

The editable source of each card is a file here: `tutorial/cards/en/<ID>.page` and `tutorial/cards/ste/<ID>.page`. A card never types a
key. It writes what Web's language files write, and the sheet fills it:

    Press {key:msg-outbox.release} to release the message.

A key that no sheet binds is `{press:Enter}`, listed for that card in `tutorial/unsheeted-keys.json` with the Web file that shows it.
The check refuses a typed key, a `KEY` or `HELP` line, a key the sheets lack, a table that is not of the card's screens or "See" list,
and an unlisted `{press:}`. The lint catches the usual shapes (F keys, Ctrl+, Enter, Esc, arrows, "press x", a lone letter); it cannot
tell every lone "a" from the article, so read a new sentence that names that key.

An STE file's first line is `; EN_SHA256 <digest of the rendered English card>`. The review command writes it. A key change in a sheet
changes the rendered English, so the STE card is stale until a person reviews it again, and the station shows English meanwhile.

Generate into Apps and Web worktrees. A second run writes nothing, and `--check` writes nothing and fails on a difference:

    python3 -I tools/tutorials.py generate-cards --apps <Apps worktree> --web <Web worktree>

Web can take the same files from Apps with `npm run core-guide:sync`. The command never deletes a file.

## Preview

Open any file in `tutorial/build/new-en/` or `tutorial/build/new-ste/` in a Markdown viewer. These are the texts an operator reads.

The [T02 animated prototype](prototypes/T02/) includes an offline interactive player and a captioned video.
It uses the English training walk and runs independently of a station.

The [mARScom tutorials](prototypes/videos/) show the test version on candidate 11 screens. Practice uses no radio and no delivery is expected.

[Watch the tutorial playlist](https://alex-pennington.github.io/mARScom-tutorials/) or [preview the responsive iframe](https://alex-pennington.github.io/mARScom-tutorials/embed.html).
The [integration guide](EMBED.md) covers the GitHub Pages build, iframe markup and chapter links.
Add future videos to [the catalog](player/videos.json). Each MP4 supplies its own chapter timing.

## Add a lesson

1. Import or write the walk: `python3 -I tools/tutorials.py import-walk <task> --ids <names>` (names one step each; `--hint N=table.action` settles a key bound twice).
2. Write `tutorial/lessons/Tnn.en.md` and `Tnn.ste.md` with one block per step. Placeholders: `{{key}}`, `{{label}}`, `{{screen}}`, `{{text:TAG}}`, `{{read:WHERE}}`.
   A step may also carry `typed` (what the operator types, described; never the text itself), `press` with a `source` (a key no sheet
   binds, such as Tab between form fields; the pinned file that shows it is named, and the record flags the step `unsheeted`), and
   `reads` with `slots` (fills `{n}`-style slots in the words; an open slot fails the build). A walk lists what the pinned sources
   cannot settle in `notDeterminable`; write none of it into a lesson.
3. `python3 -I tools/tutorials.py build`, review the rendered file, `review lesson`, then `sh verification/verify.sh`.

Evidence: [the stale report demonstration](verification/evidence/stale-report-demo.md) and [the runtime simulation](verification/evidence/runtime-sim.md).
