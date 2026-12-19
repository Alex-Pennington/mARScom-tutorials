# Inventory of the mixed tutorial material

Read-only sources, read with `git show`/`git archive`. Nothing was written to any source. Owner is who keeps the file after the move
(Tutorials, Web, Apps, Contracts, or Station for deployment and harness wiring). "Not carried" means left behind on purpose.

Pinned inputs (suite pins at mARScom `47f581d05e16`): mARScom-web `c791693434a0`, mARScom-apps `e352b6995d94`, mARScom-contracts `498c5256d43d`.

## Headline numbers

| Item | Number |
|---|---|
| Guide cards at the Apps pin (`guide/*.page`) | 47 |
| Cards with at least one KEY line / KEY lines in all / cards with a HELP line | 38 / 174 / 43 |
| STE cards at the Apps pin | 0 |
| Card sources in this repository (`tutorial/cards/`) | 47 English (the Apps pin, byte for byte) and 47 STE (the migration branch, byte for byte) |
| STE cards on the migration branch (marker present on every card) | 47 |
| Branch STE cards whose marker matches the English at the Apps pin | 4 of 47 (the other 43 were written against the migrated English, which Apps does not have yet) |
| Report at the committed pins (`verification/verify.sh`) | cards current 45, stale 49, missing 0, fallback 43 of 94 rows; the 2 stale English and the 47 stale STE (43 against changed English, 4 unreviewed) are waived in `verification/known-gaps.json` with their reasons |
| Pinned Web `src/screens`, `sheets`, `lang` against the old screen pin (tag `tutorials/screens-pin`, 84f54fba) | 0 differences in all three folders |
| Pinned Web walk records `docs/ui-review/walk-tasks.{new,classic}.json` against the old pin | `new`: identical |
| Pinned Web `src/core/core-guide` mirror against the old pin's copy | 3 files differ: BBS-SETUP, MAIN, RESENDS (Web has taken later card text) |
| Pinned Web `e2e/task-walk.ts` against the old pin | differs in three output-path lines only (folder layout) |

## Can the old records be reused?

Yes, with one condition. The old pin and the pinned Web have byte-identical screens, sheets and language files, so a screen or a key
did not move between them. The 22 old records in `codex/tutorials-regen` (`tutorial/records/*.new:en|ste.json`) were written by a walk that
named steps. Pinned Web's walk does not. Its record (`docs/ui-review/walk-tasks.new.json`) has no step names, tables or actions. So the old
records are not copied. This repository regenerates a record from a walk spec by resolving each key from the sheet and each word from
the language file, and records the Web revision and the SHA-256 of every file it used. `tools/tutorials.py import-walk` builds the
spec once from Web's pinned record by looking each key up in the sheet. The first hand-off does this for walk `e` only (`tutorial/walks/e.json`).
Records for the other walks (a, b, c, d, f, g, h, and T01, T02, T11 which have no record at the pin) need the same import and
step names. That is listed under what remains.

## Material by source path

| Source (repository, revision) | Path | Destination | Owner | State |
|---|---|---|---|---|
| greybeard-ale `design/tutorials-from-code` 57824fe2 | `docs/tutorials-from-code-design.md` | `docs/design.md` | Tutorials | Carried, paths updated |
| same | `PROGRESS.md` | not carried (stand-down notes) | n/a | Read only |
| greybeard-ale `codex/tutorials-regen` 9ba719d0 | `tutorial/lessons/T01..T11.en.md` and `.ste.md` (22 files), `_template.md`, `README.md` | `tutorial/lessons/` | Tutorials | T07 carried and rewritten for the new placeholders. T01-T06, T08-T11 remain |
| same | `tutorial/lessons/T01-first-start.md` ... `T11-ask-for-help.md` (11 older hand lessons) | not carried | n/a | Superseded by the `.en/.ste` pairs |
| same | `tutorial/records/*.new:{en,ste}.json` (22) | regenerated into `tutorial/records/` | Tutorials (generated), Web (walks) | One walk regenerated; see above |
| same | `tutorial/build/**` (24) | regenerated into `tutorial/build/` | Tutorials (generated) | T07 only |
| same | `tutorial/captures/*.png` and `.json` (69 files) | `tutorial/captures/` | Tutorials | Not carried: each picture needs a retake from the pinned Web by Web's screenshot tool, and a sidecar. Names are masked stub screens |
| same | `tutorial/storyboards/ground-zero.json`, `tutorial/viewer.html` | player repository (gale-web-tutorials) | player owner | Pending Alex's decision; left alone |
| same | `tools/tutorial_render.py`, `tools/tutorial_check.py`, `tools/tutorial_leg.py` | replaced by `tools/tutorials.py`, `tools/tutlib.py`, `tools/cardlib.py` | Tutorials | Ideas mined, code not copied. `tutorial_leg.py` (real-core and kiosk legs) not carried: Station |
| same | `tools/ste_check.py`, `tools/ste/*.txt`, `tests/test_ste_check.py` | not carried yet | Tutorials | Remains (STE word check, warnings only) |
| same | `tests/test_tutorial_*.py` | replaced by `verification/test_tutorials.py` | Tutorials | Rewritten |
| same | `apps/gale-web/e2e/task-walk.ts`, `lesson-walks.ts`, `walk.spec.ts` | Web `e2e/` | Web | Not carried. Named steps, `act(table, action)`, reads by tag and a `StationUI` interface are proposals for Web. `lesson-walks.ts` is not in the pinned Web |
| same | `tools/harness_targets.json` rows, agent_walk tiers, deploy maps | none | Station | Left out on purpose |
| greybeard-ale `codex/tutorials-p0-gate` 3cb0348d | step 0 gate check (guide copy compared with the core) | none | Station / Web | Web already has `core-guide:check`. Gate wiring not carried |
| greybeard-ale tag `tutorials/screens-pin` (84f54fba) | `apps/gale-web/src/screens`, `sheets`, `lang`, `e2e`, `docs/ui-review` | compared with pinned Web | Web | See the comparison above |
| phoenix_nest_mars `codex/tutorials-core-ste-sync3` 38081e6 | `src/appliance-core/guide/*.page` (47 English, KEY and HELP lines removed, warnings moved into the text, 15 added cards) | Apps `guide/` | Apps | Not carried. Needs reconciling with the Apps pin: 43 of 47 cards differ. The Apps pin English is the English card source here |
| same | `src/appliance-core/guide/ste/*.page` (47, each with `; EN_SHA256`) | `tutorial/cards/ste/` here, generated into Apps `guide/ste/` | Tutorials | Carried byte for byte as the STE card source. 43 are stale against the Apps pin English (reported, not rewritten) |
| same | `src/guide.cpp` (`select_ste`), `src/api_guide.cpp` (the reply members), `tests/test_guide.cpp` | Apps host code | Apps | Not carried. Its behaviour is the contract in `docs/contracts-guide-fields-proposal.md` |
| greybeard-ale-public `codex/tutorials-port` 3cca2d8 | whole chain ported to the public repository | none | n/a | Source only (351 files changed against its main); superseded by the mARScom repositories |
| mARScom-web `c791693434a0` | `src/screens`, `sheets/new`, `lang/{en,ste}/new` | read at the pin | Web | Input |
| same | `docs/ui-review/walk-tasks.new.json` | input of `import-walk` | Web | Input |
| same | `operator/tests/guide_features.txt`, `guide_pending.json` | input: screen to key tables | Web | Input. `guide_pending.json` is empty |
| same | `src/core/core-guide/*.page` (47) | compared with Apps | Web | Input |
| same | `operator/tools/tutorial_check.py`, `tutorial_walks.py`, `kiosk_screenshots.sh`; `operator/tutorial/captures/15-guide.png` | none | Web | Old starting point, left alone |
| mARScom-apps `e352b6995d94` | `guide/*.page` (47) | read at the pin | Apps | Input |
| mARScom-contracts `498c5256d43d` | `v1/core-api.json`, `v1/guide.sha256` | input | Contracts | Guide commands carry a class only. No language, fallback or stale members: see the proposal |

## What the comparison found about the cards

- Of the 174 KEY lines, the key check (`tutorials.py cards`) finds a single-character key that the screen's sheet tables
  do not bind in two cards: CAPTURES (`S`) and MSG-VIEW (`E`, `T`). This agrees with the verdicts in the design (section 9.5).
  The check tests whether a key is bound on the screen. It cannot tell a key bound to another action, so it misses wrong keys that
  happen to be bound elsewhere (MSG-OUTBOX `c` and `r`, BBS-ROUTES `+` and `-`, and others in design section 9.3).
  It is a floor, not a full audit. The full correction is the Apps card migration.
- `?` is treated as the global guide key and is not flagged.
- The Web mirror and the Apps cards are byte-identical at the pins (no mirror mismatch).
- The 47 STE cards on the migration branch were written against English that Apps does not hold yet. They are the STE sources in
  `tutorial/cards/ste/`, and the report marks the 43 whose marker differs as stale. Until Apps takes that English, they are served as fallback.

## Cards (47)

"STE on branch" is the migration branch. "Marker matches" means the branch card's `EN_SHA256` equals the digest of the Apps English at the pin.

| Card | Screens | English | KEY lines | HELP line | STE at Apps pin | STE on branch | Branch STE marker matches Apps English |
|---|---|---|---|---|---|---|---|
| BBS-GUARD | BBS-GUARD | yes | 4 | yes | no | yes | no |
| BBS-ROUTES | BBS-ROUTES | yes | 6 | yes | no | yes | no |
| BBS-SETUP | BBS-SETUP | yes | 1 | yes | no | yes | no |
| CALLS | CALLS | yes | 1 | yes | no | yes | no |
| CAPTURES | CAPTURES | yes | 3 | yes | no | yes | no |
| CHAT | CHAT | yes | 2 | yes | no | yes | no |
| CISA-FOG | CISA-FOG | yes | 3 | yes | no | yes | no |
| CONFIRM | CONFIRM | yes | 2 | yes | no | yes | no |
| DETAILS | DETAILS | yes | 0 | yes | no | yes | no |
| DUTY | DUTY | yes | 5 | yes | no | yes | no |
| EMCON | EMCON | yes | 0 | no | no | yes | yes |
| FIRST-RUN | FIRST-RUN | yes | 2 | yes | no | yes | no |
| FKEYS | FKEYS | yes | 12 | yes | no | yes | no |
| FORMS | FORMS | yes | 5 | yes | no | yes | no |
| GUIDE | GUIDE | yes | 6 | yes | no | yes | no |
| GUIDE-ASK | GUIDE-ASK | yes | 5 | yes | no | yes | no |
| GW-BOOK | GW-BOOK BOOK | yes | 5 | yes | no | yes | no |
| GW-CHANNELS | GW-CHANNELS CHANNELS | yes | 5 | yes | no | yes | no |
| GW-FORM-EDIT | GW-FORM-EDIT FORM-EDIT | yes | 2 | yes | no | yes | no |
| GW-SCHEDULE | GW-SCHEDULE SCHEDULE | yes | 4 | yes | no | yes | no |
| GW-STATION | GW-STATION STATION | yes | 0 | yes | no | yes | no |
| GW-STEPS | GW-STEPS STEPS | yes | 0 | yes | no | yes | no |
| HEALTH | HEALTH | yes | 0 | yes | no | yes | no |
| HEARD | HEARD | yes | 0 | yes | no | yes | no |
| HELP | HELP | yes | 2 | yes | no | yes | no |
| KEYS | KEYS | yes | 0 | no | no | yes | yes |
| MAIN | MAIN | yes | 15 | yes | no | yes | no |
| MONTHLY | MONTHLY | yes | 3 | yes | no | yes | no |
| MSG-ACTIVITY | MSG-ACTIVITY | yes | 2 | yes | no | yes | no |
| MSG-COMPOSE | MSG-COMPOSE | yes | 8 | yes | no | yes | no |
| MSG-INBOX | MSG-INBOX | yes | 8 | yes | no | yes | no |
| MSG-LIST | MSG-LIST | yes | 7 | yes | no | yes | no |
| MSG-OUTBOX | MSG-OUTBOX | yes | 3 | yes | no | yes | no |
| MSG-PENDING | MSG-PENDING | yes | 5 | yes | no | yes | no |
| MSG-REPORTS | MSG-REPORTS | yes | 4 | yes | no | yes | no |
| MSG-SEARCH | MSG-SEARCH | yes | 1 | yes | no | yes | no |
| MSG-SENDING | MSG-SENDING | yes | 0 | no | no | yes | yes |
| MSG-VIEW | MSG-VIEW | yes | 10 | yes | no | yes | no |
| NET | NET | yes | 10 | yes | no | yes | no |
| NO-DATA | NO-DATA | yes | 2 | yes | no | yes | no |
| RADIO | RADIO | yes | 5 | yes | no | yes | no |
| RESENDS | RESENDS | yes | 4 | yes | no | yes | no |
| RX-LOG | RX-LOG | yes | 6 | yes | no | yes | no |
| SETTINGS | SETTINGS | yes | 2 | yes | no | yes | no |
| START | START | yes | 2 | yes | no | yes | no |
| TRAINING | TRAINING | yes | 2 | yes | no | yes | no |
| TUNER | TUNER | yes | 0 | no | no | yes | yes |

## Missing sources

- Named walks for every task and lesson. Web's pinned walk has no step names, tables or actions. Only walk `e` was imported. T01, T02 and T11 have no walk record at the pin.
- A browser to retake pictures. No Playwright browser is installed where this was built, and the screenshot tool belongs to Web. No picture is committed. The picture check is tested with a stand-in file.
- STE cards in Apps and the STE-aware reply in the Apps core at the pin. Both exist only on the migration branch.
- `lesson-walks.ts` and the shared interface (`StationUI`) in the pinned Web.
- Real-core and simulation runs of the reply (embedded, locally overridden and fallback pages through the real core and the Web client). Not run in this hand-off.
- The standards library the design cites for the card prose (the STE dictionary check was not available to the earlier reviewer either).
