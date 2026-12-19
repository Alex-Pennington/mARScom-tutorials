# Handoff log: tutorials-from-code, from the stood-down Tyr session

Copied from the `PROGRESS.md` of the archived private `greybeard-ale` (branch `design/tutorials-from-code` on saga), because that repo no longer takes pushes. The branches it names are on saga. See `docs/move-plan.md` for the plan.

## 2026-12-19 — wrap of tyr-ale-tutorials-1217-1027 (job e70b9f3d)

The session ran 2026-12-17 to 2026-12-19. It ran in the archived private `greybeard-ale` by mistake and stood down on Alex's word. This entry closes it.

**What changed.**
- Design of a tutorials-and-guide-cards system built from the code: `docs/tutorials-from-code-design.md` on `design/tutorials-from-code`, with Alex's rulings of 2026-12-17.
- Merged into that branch: step 1 (recorded walks by action), step 2 (renderer and lint), step 3a (verdicts for the disputed guide-card keys, #262).
- Built on Codex branches and not merged: steps 3, 3b, 4, 5 (code only), 6 and 7 (bundle), chain tip `codex/tutorials-regen`. The step-0 gate check is on `codex/tutorials-p0-gate`.
- Core guide cards (phoenix_nest_mars, saga): one branch, `codex/tutorials-core-ste-sync3`. Its guide tree is byte-identical to the chain tip's copy.
- The chain, with five of seven gate reds fixed, is ported onto greybeard-ale-public as `codex/tutorials-port`.
- The saga bare `/opt/repos/greybeard-ale.git` refuses all pushes (`hooks/pre-receive`, Alex 2026-12-18). The checkout's `CLAUDE.md` opens with an archived notice, committed in `.ai-rules` on `project/greybeard-ale`.
- The move plan to the mARScom repos is `~/msc-handoff/tutorials-move-plan.md`, pushed to `mARScom-tutorials` as `docs/move-plan.md` on `plan/move-plan`. `mARScom-tutorials` issue #2 now carries the brief for the next agent.

**What was verified.**
- Step 1 gate, `harness.py run` on 18 selected targets: `harness: exit 0 in 4392 s`.
- Step 2 gate, `harness.py run t0 unit:* t1`: `harness: exit 0 in 7333 s`.
- Tip gate (`harness.py gate --unit-workers 1`): stopped partway by Alex's stand-down. T0 failed, with no unit or T1 result.
- `python3 -I tests/test_tutorial_render.py`: 11 tests, OK.
- Core and gale-web guide trees on the chain tip: identical (`git rev-parse` of both trees).
- Archive lock: a probe push to `/opt/repos/greybeard-ale.git` returns `pre-receive hook declined`.
- Wrap check, 2026-12-19: no Codex job or tree left on munin; no harness process of this session running.

**What is open.**
- The tip's T0 reds: stale `testid.gen.ts`, the type error at `e2e-roundtrip/screenshots.ts:45`, four vitest failures, the 240 s timeout over the harness cap, the missing `tutorial_check` in the station deploy maps, stale ui-audit outputs, and the stub webServer exit 2. The port fixed five; the TypeScript build and the stub webServer are unverified. No issue is filed: the archived repo takes none. The carry-over list is in section 7 of the move plan.
- `t0:core-guide` stays red until the core branch reaches `feat/appliance-core`. Alex chose "Hold for the lead".
- Where the key-line warnings go was never ruled. The design puts them in the card text.
- Player location (gale-web-tutorials or mARScom-tutorials): Alex's decision.
- Issues: greybeard-ale #197 (tutorials), #262 (card keys and Cancel text), #263 (help switch); greybeard-ale-public #91 (classic layout); gale-web-tutorials #8 (reader feedback); mARScom-tutorials #2 (the migration and drift checks).
- Authority: Alex ruled that this session performs no blocking tests and no main merges.

**Sessions started.** All finished or stopped; nothing to stop.

| Name | Job id | State |
|---|---|---|
| design worker (fable) | abe50815bae242400 | finished |
| gate worker, step 1 | ad19387ccc209e58a | finished |
| gate worker, step 2 | ac23146a055fc5f4c | finished |
| gate worker, steps 4 and 6 | ac4017ef95f7f2481 | stopped, stood down |
| gate worker, chain tip | a4fef131646929bdd | stopped by SIGINT |
| Codex jobs on munin (22) | none | finished, trees removed |

**Tokens.** From `weekly-tokens.py 2026-12-17T10:27:00Z`. The script exits 1 at its offload summary (`AttributeError`, `ou.month_spend`); the JSON had already been written.
- Session: 209 requests, 32,402,028 tokens, peak context 269,095, 0 compactions.
- Workers, by requests: 86 requests, 18,083,028 tokens, peak 366,647, 1 compaction; 77 requests, 3,892,180, peak 69,311; 72 requests, 3,465,041, peak 64,465; 43 requests, 1,672,011, peak 46,059; 18 requests, 715,281, peak 45,923.
- Codex jobs are not in these figures.
