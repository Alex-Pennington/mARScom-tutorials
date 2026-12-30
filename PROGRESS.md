# Progress

## 2026-12-30 — review against candidate 8 (code-mARScom-tutorials-1230-0837-cloud)

- The pins are now the fifth freeze of candidate 8: Web d42e1249, Apps 798c1df3, Contracts f2351d35.
- Apps' own changes to EMCON, KEYS, MSG-VIEW and START are taken into the card sources.
- All eleven lessons and six cards are corrected against the candidate 8 code, in English and STE.
- The findings, the owners' discrepancies and the instructions that are still missing: `docs/review-c8/README.md`.
- `sh verification/verify.sh` exits 0 with 14 card rows waived by name.
- 2026-12-30: sources moved to candidate 10 (Web `1d57279`, Apps `4564117`, Contracts `6bd6223`). START, GW-STEPS and TRAINING take the Apps text. No waiver is left; `check --strict` exits 0. The lessons are not reviewed again against candidate 10.
- Alex approved the 42 changed items on 2026-12-30. The check now counts 32 STE lesson blocks as reviewed by a person.
- Source-only. No lesson is walked on a station.

## 2026-12-27 — the framework for the tutorials (ROADMAP step 2 item 7)

- Cards take their keys from Web's sheets; the check refuses a typed or wrong key. The rendered cards equal Apps and Web byte for byte.
- `verify.sh main` reports against the heads of Web, Apps and Contracts. The GitHub workflow is removed.
- MSG-COMPOSE tells the operator not to write a frequency; an agent reviewed its STE text. The pins are the heads of the Apps and Web pull requests that carry it.
- No person has reviewed an STE card or lesson block.

## 2026-12-19 — tyr-ale-public-demo-1219-1054

Took mARScom-tutorials#1 and #2 from the handoff of tyr-ale-public-demo-1219-1032.

**What changed**
- `tutorials/guide-cards` (#2): independent ASD-STE100 review of all eleven lessons; 47 card sources per language under `tutorial/cards/` with `generate-cards` for Apps' `guide/` layout; lessons T01-T06 and T08-T11 from walk specs in `tutorial/walks/`; the runtime simulation `verification/runtime_sim.sh` with `verification/evidence/runtime-sim.md`.
- `demo/t6-video-findings` (#1): full editorial caption track `demos/captions/cb93f52d-editorial-track.vtt` and `demos/tools/derive_editorial_track.py`.
- Filed on the owning repos: mARScom-station#36-#40, mARScom-apps#13, mARScom-web#12. Index: mARScom#2. Comment on mARScom-contracts#7.

**Verified**
- `sh verification/verify.sh` on `tutorials/guide-cards`: exit 0, 35 tests, 69 of 69 lesson blocks current, stale cards waived in `verification/known-gaps.json`.
- `RT_CLEAN=1 sh verification/runtime_sim.sh`: exit 0, nine PASS lines.
- `python3 -I demos/tools/test_derive_editorial_track.py` on `demo/t6-video-findings`: ok; two runs of the tool are byte-identical.

**Next**
- #2 stays open until fallback shows at the pinned Apps core: mARScom-apps#13 and mARScom-contracts#7.
- Web work: mARScom-web#12.
- Open STE findings (English wording, six words for a dictionary check): `tutorial/reviews/`.
- Station change requests: mARScom-station#36-#40. The recorder request (#37) needs the bench lead.
- Neither branch is merged into `plan/move-plan`.

**Sessions started:** six in-process workers (card sources, lessons, runtime simulation, caption track, two STE reviews). All finished. None is running.

**Tokens** (weekly-tokens.py exited 1 but wrote its JSON): 51 requests, peak context 151263, no compaction; input 120, cache creation 448673, cache read 5602721, output 32683; 6 workers.
