# Guide verification at the suite pins

This continues [draft #7](https://github.com/Alex-Pennington/mARScom-tutorials/pull/7) at `014d0f1b41f2d140de90019b3a0de2523c2655d5`.
That branch holds the authored text matching both consumers. The earlier merged Tutorials branch differed in 74 language rows.
No prose approval changed in this update. The historical [inventory](inventory.md), [migration plan](move-plan.md) and
[Contracts proposal](contracts-guide-fields-proposal.md) retain the original decisions.

## Inputs and ownership

[The suite index](https://github.com/Alex-Pennington/mARScom/blob/56583c125dac3bb50f4d99367e8ebb6f2f1b0a26/station-pins.txt)
supplies the revisions in [sources.json](../tutorial/sources.json).

| Owner and revision | Authoritative input | Consumer |
|---|---|---|
| Tutorials, `014d0f1` | `tutorial/cards/{en,ste}/<ID>.page` and `tutorial/lessons/T*.{en,ste}.md` | `generate-cards` renders Apps and Web worktrees. `build` renders lesson records and Markdown |
| [Contracts #8](https://github.com/Alex-Pennington/mARScom-contracts/pull/8), `839d7be813326afcd843313451bbc2e283789def` | `v1/core-api.json`, `v1/guide.md`, `v1/guide-vectors.json` | Optional language input and optional language, fallback and stale output. Apps executes the vectors |
| [Apps #20](https://github.com/Alex-Pennington/mARScom-apps/pull/20), `97694d325dc38e0a39f3555e7667eb41755f9560` | `guide/`, `guide/ste/`, `appliance/src/guide.cpp` | The appliance embeds both sets. Local edits take precedence. A missing or stale translation leaves English accessible |
| [Web #16](https://github.com/Alex-Pennington/mARScom-web/pull/16) and [#19](https://github.com/Alex-Pennington/mARScom-web/pull/19), `232565e9250b303d8c341c697c8feeaef0577d2d` | `src/screens.ts`, `src/guide-features.json`, `sheets/new`, `lang/{en,ste}/new`, `docs/ui-review/walk-tasks.new.json` | The guide renders core text and sheet keys. `src/core/core-guide` is a generated mirror |
| Network, `ccc11aef503289857c965a5a5ce7aeb74b7234be` | Host sources selected by `verification/files.txt` | Runtime build only, assembled by Apps |

The old inventory established that Web `c791693434a04320957c19cc3e083bd161b7c56a` matched the archived screen pin
`84f54fba` in screens, sheets and language files. Comparing those trees to current Web with `git diff --shortstat` found
84 changed files under `src/screens`, 12 under `sheets` (6 in `new`) and 18 under `lang` (12 in the two new-layout rows).
The named walk JSON also differs. All 22 records were rebuilt. The T11 topic key now displays as **Left**.

Read the rendered T07 [English](../tutorial/build/new-en/T07.md) and [STE](../tutorial/build/new-ste/T07.md) lessons.
The verifier compares their five named steps with Web task `e`, including screen, action, binding, display key and English
label. The walk specs retain their original import provenance. Tasks a–h are present in pinned Web. First start, training and
Ask have their own specs outside that task file. The [binding ledger](../tutorial/binding-reviews.json) indexes the actions and
screen aliases for every card. Station keeps deployment and harness wiring. Player relocation remains Alex’s decision.

## What to run

1. Follow the [README](../README.md) to place the pinned inputs. Run `sh verification/verify.sh`.
2. Run `sh verification/make_evidence.sh` to reproduce the [sample report](../verification/evidence/stale-report-demo.md).
   Its clones retain their real Git heads. The copied sheet key, prose, missing translation and explicit demonstration review
   are discarded afterwards. The script checks the exact failing rows and the second generation.
3. Run `sh verification/runtime_sim.sh` in an isolated build checkout. Use Python 3.12+, Node 22+, npm, Chromium, CMake,
   GNU Make, a C++17 compiler, SQLite, OpenSSL 3, Expat and zlib development files. The Web bundle requires its fixed
   localhost port. Ports 4101, 4102, 4110 and 4111 must be free.
4. For an offline run place the pinned Network checkout beside the other three under `.t/src`. Use the populated npm cache
   and set `RT_OFFLINE=1 GALE_CHROME=/absolute/path/to/chromium`. The cloud proof used `RT_BUILD_TYPE=Debug RT_JOBS=3`,
   Chromium 158.0.8127.0, a locally bootstrapped CMake 3.28 and the system SQLite library. The browser driver is Playwright.
   Only the production Web bundle and the core’s own WebSocket serve the UI.

The [runtime report](../verification/evidence/runtime-sim.md) identifies both binaries. The complete build checks 53 IDs and
aliases in both languages, including the MSG-SENDING topic by ID. Web also tests the Keys block for every page. Browser cases
cover MAIN, In Box, Out Box and Tuner, with local override, reset, language notices and return navigation. Only the second
build omits the STE Out Box and gives the STE In Box an outdated marker. No executable, service or checkout of Tutorials
is needed by the operator. The core runs locally with no radio. No live station test or transmission is part of this work.

### Refresh T11 captures

The runtime script writes the English and STE `T11.open-guide.new-*.png` guide panes to `.t/rt`. Review both after a successful
run, then copy them to `tutorial/captures/`. The crop excludes the station header and status strip. For each filename run
`python3 -I tools/tutorials.py sidecar FILENAME` and rerun strict verification. The [English](../tutorial/captures/T11.open-guide.new-en.png)
and [STE](../tutorial/captures/T11.open-guide.new-ste.png) panes carry the image and step digests and Web revision in adjacent JSON.
The pictures document one step. Other steps were not captured here.

### Review boundaries

The ledger counts 27 lesson blocks reviewed by a person and 89 agent-only entries across cards and lesson blocks. The binding
review records the Web comparison only. There is no new human translation approval or independent dictionary certification.
The checks exercise a local CI worker. No workflow was deployed to a hosted runner or a station.

## Reproduced checks

The local CI exercise starts one worker in a temporary checkout, waits for each result and stops it after recovery.
`python3 -I verification/prove_ci.py` returned 0. Each job ran the same strict verifier with 45 tests.

| Automatic trigger | Exit | Observed result |
|---|---:|---|
| Initial checkout | 0 | All 94 card rows and 69 lesson blocks current |
| Edit the English TUNER source before copying | 1 | English copies differ and the STE review is stale |
| Restore TUNER and change the Web pin | 1 | Verification refuses the wrong Web checkout |
| Restore the pin | 0 | Clean again with no waivers |

After generation, the separate [edit proof](../verification/evidence/stale-report-demo.md) isolates the STE row. The guide key
change affects six rows across MAIN, GUIDE and GUIDE-ASK, the T11 pictures and generated lessons. Eighty-eight rows stay current.
The standalone missing STE case reports 93 current, one missing and one fallback.

The [runtime run](../verification/evidence/runtime-sim.md) passed 10 cases with 172 assertions, including 106 bilingual mapping
checks. Both captured images were byte-identical on a repeat. The standard Apps guide tests passed, including 19 language vectors.
Web passed both API and guide mirror checks, the four guide rendering tests and the offline asset check on six files.
