# Progress

## 2026-12-19 — tyr-ale-public-demo-1219-1032

**What changed**
- `demo/t6-video-findings`: `demos/` README, both demo plans with provenance headers (appliance plan parked), the five-finding review of cut cb93f52d with five change requests for mARScom-station, a sanitized caption sample and its derivation script. First hand-off posted on mARScom-tutorials#1; the change requests are on mARScom#1.
- `tutorials/guide-cards`: top-level README, inventory, design, Contracts proposal, T07 English/STE lesson, `tools/tutorials.py`, `verification/`, CI workflow and evidence. First hand-off posted on mARScom-tutorials#2. Contracts proposal filed as mARScom-contracts#7.
- `handoff/tyr-ale-public-demo-1219-1032`: the successor brief.
- The clone moved to `~/mARScom/mARScom-tutorials`. `~/mARScom` and each repo folder under it are marked trusted in `~/.claude.json` (Alex's choice; backup beside it).
- Nothing is merged into `plan/move-plan`. No change in greybeard-ale-public.

**Verified**
- `TMPDIR=$PWD/.t/tmp sh verification/verify.sh` in the guide worktree: exit 0, 21 tests OK.
- `python3 -I tools/tutorials.py check --strict` in the guide worktree: exit 1, by design (waivers ignored).
- Diff scrub grep over both branches against `d4abec4`: no host path, call sign, frequency or channel ID.
- Demo review spot-checks: 102 `kiosk:` lines in the cut's `t6-transcript.vtt`; the T2 start in the run's `leg.log`.
- Each worktree: clean status, 0 commits ahead of its origin branch.

**Sessions started**
- `tyr-ale-public-demo-1219-1054`, job caea9c86, running. Stop: `claude stop caea9c86`.
- Two in-process workers (guide, demo), both finished.

**Tokens** (`weekly-tokens.py`; its offload step then failed with an AttributeError on `ou.month_spend`, after writing the JSON)
- Session: 44 reqs, 5,157,933 tokens, peak context 145,060, 0 compactions.
- Guide worker: 63 reqs, 8,653,629 tokens, peak 214,642, 0 compactions.
- Demo worker: 36 reqs, 3,494,708 tokens, peak 147,361, 0 compactions.

**Next** (all with the successor; see the brief)
- Route Contracts#7 to Codex as an issue on mARScom. It was filed directly on mARScom-contracts against the workspace rule.
- Card source generator, runtime simulation, remaining lessons and the independent STE review for #2. Full editorial captions for #1.
- Work in Apps, Web and Station goes to Alex first.
