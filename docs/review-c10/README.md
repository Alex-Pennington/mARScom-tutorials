# Lessons against candidate 10

Reference: candidate 10, index `707c1f3e380c0bee7644570ba0eeef6ce66990b3`. Web `1d57279652bccc9238154a3d7931a184404af44c`,
Apps `4564117e4df3a717af143104c62b5e2bc09445cc`, Contracts `6bd62231d663e5a65cce01ebe3c49784175f3593`.

Method: source reading only. The Web changes from candidate 8 (`d42e1249`) to candidate 10 were read, 38 files, and
each was compared with lessons T01 to T11. Nothing was run on a station. No person reviewed this text.

## What candidate 10 changed in Web

| Change | Where | Lesson that it touches |
|---|---|---|
| A new call sign has 3 to 12 characters, with a letter, and no hyphen first or last. The field takes 12, not 16. | `src/screens/Setup.tsx`, `src/core/stub-optable.ts`, `lang/*/new/settings.json` (`setup-call-only.help`) | T01 |
| The STEPS words speak to the operator. They name Station Setup, not an engineering kiosk or an agent. | `lang/*/new/frame.json`, `lang/*/new/settings.json` (`steps-hint`) | none: no lesson walks STEPS |
| The guide pages of the core follow the Apps cards. | `src/core/core-guide/` | none: the cards are checked by `generate-cards` |
| Tests, text reports and the stub follow the above. | `e2e-real/`, `operator/docs/ui-review/`, `src/core/stub.ts` | none |

## What changed in the lessons

- **T01, step 2.** The lesson now gives the rule for a call sign. A call sign that breaks the rule is the common
  error at this step.
- **T02, title.** "Practice with sample traffic" is now "Use practice traffic". A station with ARS only gets
  practice messages and no sample traffic.

## What was compared and needs no change

- **T02 and practice mode.** The lesson says that the box refuses every send while practice traffic is on. Web says
  "every send is refused" (`training-ask.on.l2`), and the Apps practice messages say that the screen checks a reply
  and does not send it. These agree.
- **T03 to T11.** No screen word that these lessons quote changed. The rebuilt lessons differ from candidate 8 in
  the revision line only.

## Limits

- The Apps and Contracts changes of candidate 10 were not read line by line for behaviour. Only the Web changes and
  the Apps guide cards and practice text were read.
- The STE text of T01 step 2 has an agent review only.

## Missing instructions written, first batch (lessons T01 to T04)

These come from `docs/review-c8/lessons-T01-T06.md`. Each finding there names the file and line that shows it.

| Lesson, step | Instruction added | Finding |
|---|---|---|
| T01, confirm-call | The box shows the start screen after a yes: read the title bar, then open This station. | T01-4 |
| T01, confirm-call | A fingerprint that shows a question mark is not read to the keymaster. | T01-5 |
| T02, open-training | Practice traffic is not available: stop and tell the station technician. | T02-2 |
| T02, confirm-off | How to go back to the start screen, and that the screen letters work only there. | T02-4 |
| T03, open-inbox | An empty list, and a list that the box cannot read. | T03-3 |
| T03, open-message | "Pick a message first". | T03-4 |
| T04, type-text | The key of the service is published: the message is not secret. | T04-10 |

## Missing instructions written, second batch (lessons T05 to T11)

From `docs/review-c8/lessons-T01-T06.md` and `lessons-T07-T11.md`.

| Lesson, step | Instruction added | Finding |
|---|---|---|
| T05, start | The lesson starts on the start screen; the screen letters work only there. | T05-4 |
| T05, open-outbox | Radio silence is on: messages wait and no receipt can come. | T05-4 |
| T05, open-message | "None yet", a message with no answer, and that sending again transmits. | T05-3 |
| T07, station-setup | The layer name, and that a second press goes back. | T07-6 |
| T08, open-heard | Favourites only, no station heard, and a list that cannot be read. | T08-2 |
| T09, type-word | The word is typed; a paste types nothing. | T09-4 |
| T09, go-on | "Not what is asked for". | T09-4 |
| T10, type-find | The words match at any place; an empty list. | T10-10 |
| T10, change | A locked setting, and "pick a setting first". | T10-9 |
| T11, open-guide | The key is typed when the cursor is in a text box. | T11-6 |

The lessons cannot name a key that is not the key of the step. Where a finding proposed a second key, the text
names what to do and not the key.

Five of the new lines were checked again in the candidate 10 Web source (`src/keys.ts`, `lang/en/new/msg.json`,
`radio.json`, `frame.json`, `src/screens/radio/Heard.tsx`). The others rest on the lines that the findings cite.

## Missing instructions written, first card batch

From `docs/review-c8/cards-BBS-GUARD-to-HEALTH.md`. English and STE. Each was read again in the candidate 10
source.

| Card | Instruction added | Finding | Read again in |
|---|---|---|---|
| BBS-SETUP | Machine mode off takes effect at once; on asks first; machine mode and automatic QSL go on in two saves. | S1, S3 | Web `src/screens/bbs/BbsSetup.tsx:81-84` |
| BBS-SETUP | Purge: what it deletes, that it counts and asks, that it cannot be undone. | S2 | Web `lang/en/new/bbs.json:55-64`, sheet `bbs-setup.purge` |
| GW-BOOK | The screen places ALE calls and ends links; both key the radio; not under EMCON or in training. | B1 | Web sheet `book.ale-call`, `book.end-link`; Apps `src/api_ale.cpp:185`, `src/api_ale.h:55` |
| GW-STEPS | The round-trip test: one question, keys both radios into dummy loads, needs the dummy load confirmed. | W2 | Web `lang/en/new/settings.json:427-432`, sheet `steps.run-test` |

These three cards differ from Apps until Apps takes the text, so six rows are waived by name in
`verification/known-gaps.json`, and `check --strict` exits 1 until then.

## Missing instructions written, second card batch (34 cards)

Two reviewer agents of this session took the remaining cards. Each finding was read again in the candidate 10
source before text was written. The tables, with the file and line for each, are in `cards-batch-A.md` (15 cards,
24 findings applied) and `cards-batch-B.md` (17 cards, 31 findings applied). Findings that rest on
`docs/api.md` only, minor findings, and findings that the review marked as not determinable were not applied;
the two files list them.

### A correction that can matter on the air: EMCON and MSG-SENDING

Both cards said: "After you turn it off, each message still needs your y." The question that Web shows before
radio silence goes off says otherwise (`lang/en/new/settings.json`, `act.emcon.off.l1`, `.answers`, `.timed`,
`.waiting`): what waits in the outbox goes, "each as it was asked"; ACKs and orderwire answers that wait are
counted; held messages go by themselves at their net time; and messages "written and not sent yet" are counted
apart. So a message that had its y before radio silence goes out at release with no new y. The cards now say
so and tell the operator to read the question. The screen does ask first and lists what waits. The network code
that does the release is not in these checkouts, so this rests on the Web words.

### Left for the owner

- **RESENDS.** "Repeat requests can go with the rest of the queue" is unchanged. A new paragraph beside it says
  that send-all leaves a FLAGGED request. The two read as a contradiction until the owner settles the old sentence.
- **TUNER.** The card says that this screen refuses each tune. Web at candidate 10 asks "Start a ... tune?" and
  sends it after a y, unless TX is locked, no tuner is there or practice traffic is on
  (`src/screens/tuner/acts.ts:59-75`). `docs/card-corrections.md` records the card words as a Station decision.
  Not changed.
- **MSG-SENDING.** "Nothing is lost" is unchanged.

All 37 changed cards differ from Apps until Apps takes the text, so their rows are waived by name, and
`check --strict` exits 1 until then.

Five blocks in the two batches held text that Alex approved on 2026-12-30 (T01 confirm-call, T04 type-text, T05
open-outbox, T07 station-setup, T08 open-heard). They changed, so the check counts 27 STE lesson blocks by a
person, down from 32, until he reads the new text.

## Approval state, 12-31

Alex has not read the 55 rows of the approval page (37 card rows, 18 lesson rows). He said on 12-31 to record
them as not read yet and to go on. No decision is saved for any of them. The ledger (`tutorial/reviews.json`)
keeps these rows as agent reviews only. The work does not wait for the page; a merge is still his decision.
