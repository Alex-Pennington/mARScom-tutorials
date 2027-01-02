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
| `tutorial/walks/` | The walk of each lesson: named steps, the key action of each, the words read by tag. Web owns named walks. T07 is checked step by step against task e. Other lessons retain their editorial step names | `tools/tutorials.py import-walk`, then hand |
| `tutorial/records/` | The walk record of each walk and row (`new:en`, `new:ste`): keys, labels and words resolved, with the SHA-256 of every Web file used | generated |
| `tutorial/build/` | The rendered lessons for each row | generated |
| `tutorial/captures/` | Pictures and their provenance files (`<lesson>.<step>.<row>.png` and `.json`) | Playwright on the pinned Web build, then `tools/tutorials.py sidecar` |
| `tutorial/unsheeted-keys.json` | The keys a card names that no sheet binds, each with the Web file that shows it | hand |
| `tutorial/sources.json` | The pinned Web, Apps and Contracts revisions and where the cards live | hand, after review |
| `tutorial/binding-reviews.json` | Each card’s reviewed screen aliases and key, label and help digests in both languages at a specific Web revision | `review bindings` after checking Web |
| `tutorial/reviews.json` | The review ledger: the digests a reviewer approved for each STE card and STE lesson block | `tools/tutorials.py review` only |
| `tools/` | `tutorials.py` (the command, including `generate-cards`), `tutlib.py`, `cardlib.py`, `bindings.py`, `fetch_sources.py`, `card_table.py` | hand |
| `verification/` | `verify.sh` (the one command), the tests, `known-gaps.json`, `evidence/` | hand |
| `demos/` | Recorded and appliance demos. Owned by the demo agent. See the [demo README](https://github.com/Alex-Pennington/mARScom-tutorials/blob/d4a54361c70d628817be9072833cf13eee5bcb97/demos/README.md) | demo agent |

Never edit a generated file. The check compares each one with a fresh generation and fails on any difference.

## Setup

Python 3.10+ and Git for the offline checks. See the [pinned inventory and handoff](docs/guide-proof.md) for the runtime build. The tools use only the standard library.

Place the pinned checkouts. Either run

    python3 -I tools/fetch_sources.py

which clones mARScom-web, mARScom-apps and mARScom-contracts from GitHub into `.t/src` and checks out the revisions in
`tutorial/sources.json`, or put your own checkouts beside this one (`../mARScom-web` and so on), or point `TUT_WEB`, `TUT_APPS` and
`TUT_CONTRACTS` at them. A checkout that is not at its pin fails the check and names the `git checkout` that fixes it.
These checkouts are inputs and are only read.

## Verify (the one command)

    sh verification/verify.sh          # strict checks at the pinned revisions
    sh verification/verify.sh main     # fetches the heads of Web, Apps and Contracts, then reports against them

It runs the tests of the tools, then `tools/tutorials.py check`. The check does these in order:

1. Each pinned checkout is at its pinned revision (not with `main`).
2. Lesson prose is linted: a typed key, a step the walk lacks and a missing tag each fail with the file and step.
3. Every record and rendered lesson equals a fresh generation from the sheets, language files and prose. A hand-edited or out-of-date
   file fails and names the Web files that changed.
4. Each required picture and its sidecar exist. The image bytes, Web revision, step name and resolved step digest must match.
5. The stale-card report: one row per card and language with its screen, status (current, stale or missing), whether the guide would
   answer an STE request with English (fallback), the changed dependency, the owner and the step that corrects it. A card is stale when
   it types a key, names a key no sheet has, differs from what Apps' `guide/` or Web's mirror holds, or when its STE text has no review
   of the text now rendered. Each language is also checked against the reviewed Web revision, aliases, actions, keys, labels and help.
   The report counts reviews by a person and by an agent apart.
6. The guide fields remain optional in Contracts. T07 matches the named Web walk in both languages and the 47 pairs have unique mappings.

The report is written to `verification/out/report.txt` and `report.json`. Exit 0: nothing stale or missing. Exit 1: something is, and
the report names it. Exit 2 indicates an unavailable input. The verification command always runs the strict check.
The lower-level checker retains legacy waiver support only for examining old snapshots.

### Local CI

    python3 -I verification/ci.py --watch
    python3 -I verification/prove_ci.py

The first command runs `sh verification/verify.sh` on startup and again when local inputs change. Keep it running in a dedicated CI
checkout that receives source updates. It watches the Tutorials sources, pins, tools and tests, Web screens, sheets, words, walks
and mirror, Apps guide and loader, Contracts API and vectors, and the three Git heads. No network polling or credentials are needed.
`verification/out/ci.json` records the latest trigger, input digest and exit code. Omit `--watch` for one CI job that exits with the
verification status. The second command proves automatic triggering and recovery in a disposable tree. No hosted workflow is installed.

### Binding and prose review

A changed Web binding requires reading the affected card and its Keys block in both languages. Correct the sheet or record the review
with `python3 -I tools/tutorials.py review bindings GUIDE --reviewer NAME`. This updates only the binding evidence. A sheet change
that also changes rendered English still requires the separate STE review below. Neither `build` nor `generate-cards` writes reviews.

## Runtime simulation

    sh verification/runtime_sim.sh
    sh verification/make_evidence.sh

The first command builds the pinned Apps and Web sources in `.t/rt` and checks the two languages through a disposable loopback pair.
It checks the complete set before building the missing and stale STE examples. It also runs the Apps guide tests, Contracts vectors
and Web rendering checks. A real Chromium drives `?`, related-page navigation and Escape. See the
[runtime evidence](verification/evidence/runtime-sim.md) and the [setup, offline option and capture instructions](docs/guide-proof.md).
The second command verifies the [negative and recovery cases](verification/evidence/stale-report-demo.md) in temporary clones.
Both scripts fail on unexpected results. Neither requires a station.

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
The player is not here; where it lives is Alex's decision.

## Add a lesson

1. Import or write the walk: `python3 -I tools/tutorials.py import-walk <task> --ids <names>` (names one step each; `--hint N=table.action` settles a key bound twice).
2. Write `tutorial/lessons/Tnn.en.md` and `Tnn.ste.md` with one block per step. Placeholders: `{{key}}`, `{{label}}`, `{{screen}}`, `{{text:TAG}}`, `{{read:WHERE}}`.
   A step may also carry `typed` (what the operator types, described; never the text itself), `press` with a `source` (a key no sheet
   binds, such as Tab between form fields; the pinned file that shows it is named, and the record flags the step `unsheeted`), and
   `reads` with `slots` (fills `{n}`-style slots in the words; an open slot fails the build). A walk lists what the pinned sources
   cannot settle in `notDeterminable`; write none of it into a lesson.
3. `python3 -I tools/tutorials.py build`, review the rendered file, `review lesson`, then `sh verification/verify.sh`.

Evidence: [the stale report demonstration](verification/evidence/stale-report-demo.md) and [the runtime simulation](verification/evidence/runtime-sim.md).
