# Plan: move the tutorials-from-code work into the mARScom repos

For the coordinating agent. Written 2026-12-18 by tyr-ale-tutorials-1217-1027, which Alex stood down.
Every ruling quoted here is Alex's own word, given in that session's question dialog.

## 1. What this work is

It is a system that builds the operator tutorials and the guide cards from the code they describe,
so they cannot drift from the screens. Alex's task (2026-12-17): "design a system ... where the
tutorials are created from the code they are offering".

The core idea is that a tutorial is a walk script with words added. The walk presses keys by
action name, which it looks up in the screen's key sheet, and reads the screen by sheet tag. The
lesson text uses placeholders for keys and screen words, and never types them. A screen change
then changes the walk record, and the generated lesson no longer matches, so a check fails until
the lesson is regenerated.

## 2. Alex's rulings (in force)

- The screens are done. The tutorials are built against a pinned commit: "i think the screens are
  done, pin the commit you're building against."
- New key layout only: "there should only be new". The classic layout goes (greybeard-ale-public #91).
- Tutorials are shown on the public site only.
- Tutorials cover every screen and feature.
- The Ground Zero storyboard stays in the player, marked as a sketch.
- Wording: an agent reviews it, and readers give feedback: "the gale web tutorial should allow
  users to give feedback and suggest clearer or alternative texts" (gale-web-tutorials #8).
- Guide cards come in English and Simplified Technical English (STE).
- The KEY and HELP lines come out of the guide card files ("Delete them"). The key list is drawn
  from the screen's sheet.
- No help clutter: "help shouldn't clutter the screen or be involved in day to day operations
  unless enabled". He chose "Yes, switch them": the help-line sentences and MAIN's hint lines go
  behind a switch, off by default (filed as greybeard-ale #263, in the archived repo).
- Where the key-line warnings go (the outbox Cancel and Retry air warnings, and "keys the radio"
  on Send-on) was never ruled on. The design puts them in the card's written text. That is the only
  home left once warnings are kept off the working screen.
- Codex builds. A Claude worker gates once. Codex runs only the unit tests of the files it
  touches (2026-12-15). Codex cleans up after itself: "codex needs to clean up its work after".
- The stood-down Tyr was not allowed blocking tests or merges into main: "you are not authorized
  to perform blocking testing. you do not merge to main". The coordinator should confirm its own
  authority with Alex before gating or merging.
- "there is only one greybeard-ale repo", and the private greybeard-ale is archived.

## 3. Where the work is now (all readable, nothing in any main)

| What | Where |
|---|---|
| Design doc, rulings, help review, #262 verdicts | `docs/tutorials-from-code-design.md` on saga `/opt/repos/greybeard-ale.git` (archived, push-locked), branch `design/tutorials-from-code` 57824fe2. Its `PROGRESS.md` holds the stand-down state. |
| Full chain, steps 1-7 | same repo, branch `codex/tutorials-regen` 9ba719d0 |
| Step 0 gate check | same repo, branch `codex/tutorials-p0-gate` 3cb0348d |
| Core guide cards: the 15 added cards, no KEY or HELP lines, warnings moved into the text, 47 STE cards, the language loader | saga `/opt/repos/phoenix_nest_mars.git`, branch `codex/tutorials-core-ste-sync3` 38081e6 |
| The whole chain ported onto greybeard-ale-public, with five gate reds fixed | saga `/opt/repos/greybeard-ale-public.git`, branch `codex/tutorials-port` 3cca2d8. Probably superseded by the mARScom repos; use it only as a source. |
| The screen pin | tag `tutorials/screens-pin` (saga main 84f54fba) in the archived repo |

The screens these were built against are the same as the screens in mARScom-web: Web says it was
"derived from the Phase 6 assembled Greybeard web tree". Check that the pinned screens and Web's
`src/screens` and `sheets` match before reusing any record.

## 4. What the mARScom repos hold today (read at their latest commits, 2026-12-18)

- **mARScom-web** owns the screens, sheets, kiosk and stub browser tests. It holds the old starting
  point and none of this work: 47 guide cards still with KEY lines, the old task walk (no named
  steps), `operator/tools/kiosk_screenshots.sh`, the old `tutorial_check.py` and `tutorial_walks.py`,
  and one picture. Its `operator/` folder is a "compatibility overlay", not a home for new code.
- **mARScom-apps** owns the 47 guide cards (`guide/`), built into the host. They still have KEY
  lines and there is no STE set. Card changes are "coordinated with the contract digests and the
  Web client".
- **mARScom-contracts** owns the command schema.
- **mARScom-tutorials** is empty.
- **gale-web-tutorials** holds the player and the Ground Zero storyboard only.
- No other mARScom repo holds tutorial work.
- Only mARScom-alpha-testers has a saga bare. The others are on GitHub only, so the Codex
  `codex-job` lane (which fetches from saga) cannot reach them as it stands. Decide the transport
  first: add saga bares, or brief Codex through GitHub.

## 5. The split

| Part | Home | Why |
|---|---|---|
| Design doc and rulings; lesson text (en, ste); renderer, placeholder lint, bundle generator; bundles; pictures and their sidecars; drift check | **mARScom-tutorials** | Tutorial content has no other owner. It checks itself against a mARScom-web checkout placed beside it, as Web does against Apps. |
| Walks with named steps, keys by action, reads by tag, and the shared StationUI interface; the walk records; off-bar sheet entries for the 8 unlisted keys; the GUIDE screen drawing its Keys block from the sheet; the screen-to-tables map; the screenshot tool reading the marked lesson steps | **mARScom-web** | Web owns the screens, sheets, stub tests and the guide mirror. |
| Guide card text: KEY and HELP lines removed, warnings moved into the card text with the correct keys (design 9.2 and 9.5), the 47 STE cards, the language loader with English fallback and stale hashes | **mARScom-apps** | Apps owns and embeds the cards. |
| The guide reply's language and fallback fields | **mARScom-contracts** | Contracts owns the schema. Apps and Web regenerate from it. |
| Help switch (#263) | **mARScom-web** | Screen behaviour. A separate job, not part of the tutorial chain. |
| Player reads the bundle, check mode, tips moved into the lesson text, reader feedback (#8) | **gale-web-tutorials**, or fold it into mARScom-tutorials | Alex to say whether the player moves. |

Do not carry over the greybeard harness wiring: `tools/harness_targets.json` rows, the `agent_walk`
tiers, `t0:*`, `t1:tutorial`, `st:tutorial`, and the gangleri and har deploy maps. Fit each check
into the target repo's own verification (its `verification/` folder and README commands) instead.

## 6. Order of work (each step: Codex on a branch, one gate by a worker, no main)

1. **mARScom-tutorials, the text:** the design doc (update its paths to mARScom), the lesson text
   in en and ste (`tutorial/lessons/T*.en.md` and `T*.ste.md` from `codex/tutorials-regen`), and a
   README.
   *Done when* the repo holds them and the README says how they relate to Web.
2. **mARScom-contracts:** the guide reply fields (language, fallback, stale).
   *Done when* the schema and its vectors carry them and the Contracts checks pass.
3. **mARScom-apps:** the card changes from `codex/tutorials-core-ste-sync3`, fitted to `guide/`
   and the Apps loader.
   *Done when* there are no KEY or HELP lines, all 47 STE cards exist with no stale card and no
   fallback, the warnings are in the card text, and the Apps guide tests pass.
4. **mARScom-web:**
   - the walk changes, records, off-bar entries, the GUIDE Keys block from the sheet, and the
     screenshot tool;
   - the copy synced with `core-guide:sync -- ../mARScom-apps`;
   - the fixes from the stopped gate carried over: stale test IDs, the screenshot type error,
     the 4 vitest failures, the timeout cap, the stub webServer that would not start.

   *Done when* Web's README checks pass (`core-api:check`, `core-guide:check`, `gen-testids check`,
   `build`, `npm test`, `GALE_TASK_WALK_CHECK=1 test:e2e`), and a key changed in a copy of the sheet
   changes the record with no walk edit.
5. **mARScom-tutorials, the machinery:** the renderer, the lint, the bundle, the pictures and the
   drift check, reading records from `../mARScom-web`.
   *Done when* a typed key, an unknown step or a missing tag fails the check; a stale picture fails
   and names the retake command; an English edit marks its STE block stale; and a hand-edited
   bundle fails.
6. **Player** (once Alex decides where it lives): it reads the bundle, has a check mode, shows the
   source commit and marks Ground Zero as a sketch.
7. **Live runs:** the lessons on the real host and on each kiosk, text only, kiosk brought home and
   restored after. These wait for Alex's word and for the stations to be free.
8. **Lesson text for every screen and feature** (Alex: "Every screen+feature"), agent-reviewed,
   with reader feedback through the player.

## 7. Open findings to carry over

- **Wrong keys in the cards** (archived greybeard-ale #262; verdicts in design section 9.5): for
  every disputed key the sheet is right and the card is wrong. The Cancel question's "is not sent"
  is incomplete, because a message already handed to the station controller may still key. The
  Cancel question also names the wrong key for requeue. Fix it in mARScom-web's sheet text.
- **STE review:** an independent agent reviewed the STE text. It found 21 corrections and 37 passes.
  A full ASD-STE100 dictionary check was not available.
- **Reds from the stopped gate** on the chain that the port did not settle: the TypeScript build
  and the stub e2e webServer. They are unverified.

## 8. Do not

- Do not use the retired test address Alex named on 2026-12-17 (his old call; the stood-down session has his words).
- Do not run a gate that takes saga's shared test slot while the lead's sequence runs.
- Do not push to `/opt/repos/greybeard-ale.git`. It is archived and refuses pushes.
- Do not copy the greybeard harness wiring.
- Name no frequency, channel ID or call sign.
