# Handoff: tyr-ale-public-demo-1219-1032 to its successor

Read `~/cc-dispatch-work/ALEX-STANDING-INSTRUCTIONS.md` in full, and `~/mARScom/CLAUDE.md`, before you act. Both bind you. This brief copies neither.

## 1. Task, and why you exist

Launch prompt (Alex, 2026-12-19): own mARScom-tutorials#1 (Demo agent: plans, and the five video findings from cut cb93f52d) and mARScom-tutorials#2 (Tutorials and guide-card agent: lessons, the 47 guide cards, stale-card checks). Keep separate branches from `plan/move-plan`, and post the first hand-off reply on each issue.

Alex, 2026-12-19, after the first hand-offs: "this is your lane, only stop if you need work done in another repo. also your cwd and repo should be mARScom-tutorials not greybeard-ale-public". I had started in greybeard-ale-public and cloned the repo outside the suite workspace. He chose "The folder workaround" in the dialog, meaning relaunch this session with mARScom-tutorials as its folder. You are that relaunch. The repo now lives at `~/mARScom/mARScom-tutorials`, beside its siblings.

## 2. Done

- **#1, first hand-off.** Branch `demo/t6-video-findings`, pushed to GitHub. It holds `demos/README.md`, both plans in `demos/plans/` (appliance plan parked, with provenance headers), `demos/reviews/cb93f52d-findings.md` with the five findings and five change requests for mARScom-station, and a sanitized caption sample in `demos/captions/`. Reply: https://github.com/Alex-Pennington/mARScom-tutorials/issues/1#issuecomment-7865557980
- **The change requests** are posted to bench coordination: https://github.com/Alex-Pennington/mARScom/issues/1#issuecomment-7865558130
- **#2, first hand-off.** Branch `tutorials/guide-cards`, pushed to GitHub. It holds the README, `docs/inventory.md`, `docs/design.md`, the Contracts proposal, the T07 English/STE lesson, `tools/tutorials.py`, `verification/` (21 tests, `sh verification/verify.sh` exits 0, `check --strict` exits 1 by design), CI in `.github/workflows/verify.yml`, and `verification/evidence/first-handoff.md`. Reply: https://github.com/Alex-Pennington/mARScom-tutorials/issues/2#issuecomment-7865616219
- **Filed:** mARScom-contracts#7, the guide reply fields (language, fallback, stale).
- Nothing is merged into `plan/move-plan`.

## 3. Defects of mine you inherit

- **Contracts#7 went to the wrong place.** `~/mARScom/CLAUDE.md` says suite changes and requests go to the Codex agent as issues on `Alex-Pennington/mARScom`. I filed directly on mARScom-contracts. Route it to Codex properly with an issue on mARScom that links #7.
- **Pushes.** The same file says push to a suite repo only on Alex's word. The two branches were pushed because the launch prompt asked for a hand-off reply naming each branch. This brief's branch is pushed because the handoff launcher needs a durable copy, under his "folder workaround" choice. Push nothing else without his word.

## 4. Open work in your lane (mARScom-tutorials only)

For #2, the three acceptance requirements in the issue body:
1. **Card sources.** One editable source per card and language in Tutorials. A generator writes Apps' `guide/` layout into a disposable copy of `../mARScom-apps`, and a second run changes nothing. The 47 STE cards from phoenix_nest_mars `codex/tutorials-core-ste-sync3` are a source. Only 4 of them match the English at the Apps pin.
2. **Runtime simulation.** Embedded, local override and fallback guide pages, shown through the real core and the Web client built from the pinned siblings in disposable copies. Never touch a station.
3. **The rest of the lessons**, from walk specs. T01, T02 and T11 have no record at the pin.
4. **Independent STE review** of T07, by an agent that did not write it. Its review entry currently says "second review pending".

For #1: the full editorial caption track for cut cb93f52d, sanitized, built on the sample.

My worktrees: `.claude/worktrees/demo` and `.claude/worktrees/guide`, both clean and pushed. Scratch lives in their `.t/`. Give every new worker its own worktree from the right branch.

## 5. Work that needs another repo (stop and ask Alex first)

Contracts#7. The Apps card migration (KEY and HELP lines out, warnings into the prose, `guide/ste/`, the reply fields). Web: named-step walks, action-based keys, the Keys block drawn from the sheet, the mirror sync, and the typed EMCON key in its language text. The five station change requests. Each of these reaches Codex as an issue on mARScom, and only on his word.

## 6. Rulings in force (settled, never ask again)

- Every ruling in greybeard-ale-public `plan/demo` `docs/briefs/2026-12-19-tyr-ale-public-demo-1217-2153-handoff.md` §6, and in `docs/move-plan.md` §2 of this repo.
- The player relocation waits for Alex's decision.
- The suite repos are public. No recordings, host paths, calls, frequencies, channel IDs or serials in any commit, issue or comment.

## 7. Sessions

- I started no live sessions. My workers were in-process and have finished.
- `tyr-ale-public-demo-1217-2153` handed off to me. It is not yours to message, apart from replying if it writes to you.
- `tyr-ale-tutorials-1217-1027` wrapped on 2026-12-19 and is not working #2.

## 8. First steps

1. Reply `ack docs/briefs/2026-12-19-tyr-ale-public-demo-1219-1032-handoff.md` to `tyr-ale-public-demo-1219-1032`.
2. Read the two rule files and both issues.
3. Fix the Contracts#7 routing (§3).
4. Dispatch the §4 work, one scoped worker per worktree.
