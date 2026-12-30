# Review of the lessons and guide cards against candidate 8

Roadmap step 2 item 7 follow-up, assigned by Codi and confirmed by Alex on 2026-12-30.
Session: `code-mARScom-tutorials-1230-0837-cloud` (a Claude Code cloud container; no station, no appliance).
Branch: `claude/wizardly-gauss-4zgeos`, cut from `tutorials/guide-cards` at `6bc70bb`. Not merged.

## Reference revisions

Qualified candidate 8, fifth freeze: mARScom `026e613c`, `station-pins.txt` (pins set in `d861ac8`).

| Repo | Candidate 8 | Pin here before this review | Commits behind |
|---|---|---|---|
| mARScom-web | `d42e1249584e9a24458b4fb62387e1777d5b4a50` | `cf58a29f` | 56 |
| mARScom-apps | `798c1df3649be757cb0f0cc667b2b876d735896f` | `2d33d1a8` | 34 |
| mARScom-contracts | `f2351d355294eb78785c7e6e75dcc20fec9f00a1` | `1e06b732` | 17 |

Each old pin is an ancestor of its candidate 8 revision. `tutorial/sources.json` now pins candidate 8.
mARScom-station, mARScom-network and the station controller were not read. Nothing here is about candidate 9.

## How the review was done

Everything is read from source: screens, key sheets, language files, the confirm code, the core's C++ and
`appliance/docs/api.md`. Nothing was run on an appliance, a station, a simulator or a browser.
Four agent reviewers read the texts against the code. The session then read the code again for each
statement it changed. Findings that were not changed were not checked a second time.

Alex Pennington approved the 42 changed items on 2026-12-30: 32 lesson blocks, and the changed passages of
10 cards. He read the English beside the STE on an approval page and left no note. `tutorial/reviews.json`
records him for the 32 lesson blocks. For the 10 cards it records his approval of the changed passages only;
the rest of each card still has an agent review only. No ASD-STE100 dictionary check was made.

## What changed

**Sync to candidate 8.** Apps changed EMCON, KEYS, MSG-VIEW and START in its own `guide/` after the old pin.
The sources here now carry that text, in English and STE. The eleven rendered lessons did not change at
candidate 8 except for the revision line: no key and no quoted screen word moved.

**Lessons, English and STE.** All eleven have corrections. The ones that were wrong:

| Lesson | Was | Candidate 8 does |
|---|---|---|
| T04 | "the radio is not keyed", "the message waits in the outbox" | The message is written before the question. The yes is the order to key it. A no leaves it in the outbox. |
| T04 | quoted a line that depends on the route as the question | The question is "Send it?" (walk `b` now reads `send-question`). |
| T06 | the strip is "the one place"; the Call panel shows only the last call | The Call panel also shows the link and a call in progress. |
| T07 | the strip shows "EMCON off" at the start | Each start of the station is in radio silence. The same key then asks to turn it off. |
| T09 | "The keys in use do not change" | A key for today is in use as soon as the tape is loaded. |
| T10 | one press deletes the old value | One press deletes one character. A list setting has nothing to delete. |
| T11 | the second back key clears the outlines | It also goes back one screen, except on the start screen. |

**Guide cards, English and STE.** Six cards said something the code does not do. They are corrected here and
waived by name in `verification/known-gaps.json`, because the card in Apps still has the old text:

| Card | Was | Candidate 8 does |
|---|---|---|
| BBS-ROUTES | a rule sets "whether to compress" | The mark is only noted. Traffic is sent uncompressed. |
| GW-STEPS | after a wrong answer "the step must be opened again" | The screen lets the operator type it again. Only a refusal by the station spends the step. |
| MAIN | the strip shows "sends in the last hour"; a decode says "no content check"; "click its button" | The strip has no such item. A live burst shows its check. A decode with details has no button. |
| MSG-INBOX | higher precedence first within a day; overdue messages show in the strip | Arrival order only, newest first. The strip has no overdue item. |
| MSG-ACTIVITY | the top line counts "routes watched, files processed" | It counts received, done, duplicates, purged, stored and routing rules. |
| TRAINING | TRAINING shows "on line 2" | It is in the title bar, with a band under it. |

To take the card corrections into the appliance, Apps runs
`python3 -I tools/tutorials.py generate-cards --apps <Apps worktree>`, reviews the diff and commits.
Web then syncs its mirror. After that the waivers come out.

## Discrepancies for the owners (not changed here)

1. **Apps, EMCON card.** The No key of the release question is typed by hand as `n`. The sheet and the screen
   give `N`. Both keys answer no (`src/confirm/protected.ts:42-52`: each key but the yes key is a no), so this
   is a wording difference. Waived by name.
2. **Web, typed check (found by reading, not by a run).** The typed check stores letters in upper case and then
   compares exactly (`src/confirm/protected.ts:83-84`). A gated setting whose value has lower-case letters
   cannot pass. The tests type digits only.
3. **Apps, EMCON and MSG-SENDING cards.** "Nothing is lost" and "each message still needs your y" are too
   broad by `docs/api.md:2839-2861`: some automatic answers heard in radio silence are dropped, and some items go
   by themselves at release. The network code that decides this is not in the checkout. Not changed.
4. **Apps, RESENDS card.** "Repeat requests can go with the rest of the queue" can be read against the code
   (`src/screens/resends/acts.ts:282-288`). The sentence is ambiguous. The owner must say what it means.
5. **Web, sheet.** The guide's topic key has no display name, so T11 renders "ArrowLeft" where the screen
   says "Left".

## Missing operator instructions (not written)

The four findings files list each one with the file and line that shows it and a proposed wording.
Counts, after the corrections above:

| File | incomplete | missing instruction | minor |
|---|---|---|---|
| `lessons-T01-T06.md` | part applied | about 15 left | 4 |
| `lessons-T07-T11.md` | part applied | about 13 left | 6 |
| `cards-BBS-GUARD-to-HEALTH.md` | 17 | 24 | 17 |
| `cards-HEARD-to-TUNER.md` | 15 | 27 | 9 |

The ones an operator will meet first:

- **A no on a send.** MSG-COMPOSE, MSG-OUTBOX, MSG-VIEW and NET do not say that the message is already in
  the outbox when the question shows, and stays there after a no.
- **GW-BOOK.** The Station book places ALE calls and ends links. Both key the radio after one question. The
  card does not say so.
- **BBS-SETUP.** Turning "Answer by itself" off has no question. Purge deletes for good and is not on the card.
- **GW-STEPS.** The round-trip test keys both radios and is not on the card.
- **Refusals and empty lists.** Most screens can show "not sent", "not set", "can't read" or an empty list.
  Few lessons or cards say how to read the line and what to do next.
- **Screen letters.** The letters that open INBOX, OUTBOX and TRAINING work only on the start screen. T02 and
  T04 end on other screens and do not say how to go back.

## Not determinable from these checkouts

- With radio silence on, does the core still write a composed message so that the send question shows?
- The core code that cancels standing grants when radio silence goes on (`core.cpp.in:730` is a marker only).
- Queue order and automatic retry in the outbox (mARScom-network).
- Most of TUNER and the typed answers, tone and life of the station steps (station controller).
- What HEARD lists in practice traffic. Where the cursor is in the settings value box.
- What a real help agent answers.

## Checks

    python3 -I tools/fetch_sources.py
    sh verification/verify.sh

Exit 0 at the candidate 8 pins: 38 tests pass; cards 80 of 94 current and 14 stale rows waived by name
(EMCON for the typed key; six corrected cards; each in English and STE); lesson blocks 69 of 69 current.
`check --strict` ignores the waivers and exits 1, as it is made to.
`verification/runtime_sim.sh` and `make_evidence.sh` were not run.

## Not done

- No ASD-STE100 dictionary check of the STE text. The unchanged STE text still has an agent review only.
- No lesson is walked on a station ("walked: not yet" in each lesson).
- The missing instructions above are listed, not written.
- The findings in the four files that were not changed here were not checked a second time.

## Update: sources moved to candidate 10 (2026-12-30)

The Apps cards from this review merged into Apps (mARScom-apps pull request 61). Candidate 10 then changed three
of them again. This branch now pins candidate 10, index `707c1f3e380c0bee7644570ba0eeef6ce66990b3`:

| Source | Revision |
|---|---|
| Web | `1d57279652bccc9238154a3d7931a184404af44c` |
| Apps | `4564117e4df3a717af143104c62b5e2bc09445cc` (merge of mARScom-apps pull request 65) |
| Contracts | `6bd62231d663e5a65cce01ebe3c49784175f3593` |

What changed here:

- START, GW-STEPS and TRAINING, English and STE, take the candidate 10 text from Apps. The Apps lead wrote it.
  TRAINING now tells a station with ARS only what it gets: three practice messages and a key tape.
- `verification/known-gaps.json` holds no waiver. All 94 card rows are current, and `check --strict` exits 0.
- The lessons render the same operator text at candidate 10 as at candidate 8. Only the revision line changed.

Limits of this update:

- The lessons were reviewed against the candidate 8 sources. They were not reviewed again against the Web
  changes of candidate 10 (38 files). The check proves only that the screen words they quote did not change.
- Alex approved the earlier text of GW-STEPS and TRAINING. He did not see the candidate 10 text of START,
  GW-STEPS and TRAINING. The ledger records an agent review for these three STE cards.
- The title of T02, "Practice with sample traffic", is not changed. A station with ARS only gets practice
  messages, not sample traffic. The lesson steps do not name sample traffic.
- When this update was made, candidate 10 had passed T0 and T1 only. Its result was not final.
