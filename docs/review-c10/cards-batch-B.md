# Cards batch B: findings applied against candidate 10

Code of record read: `.t/src/mARScom-web` (rev 1d57279) = W, `.t/src/mARScom-apps/appliance` (rev 4564117) = A.
Files changed: `tutorial/cards/en/<ID>.page` and `tutorial/cards/ste/<ID>.page` for 17 cards (34 files). No header line and no `; EN_SHA256` line was changed. Nothing committed.
`generate-cards` ran with no error for these cards; no generated line of these cards is over 78 columns.

## EXCEPTION CANDIDATES

1. **MSG-SENDING (NOT changed, owner decision).** Current text: "Under EMCON nothing is handed to the controller. After you turn it off, each message still needs your y." The Web strings at candidate 10 say otherwise for the release of radio silence: `W/lang/en/new/settings.json:80` "Sends go out again: what is waiting in Waiting to send (OUTBOX) goes, each as it was asked."; `:76` "ACKs and orderwire answers that wait"; `:89` "Held messages that go by themselves at their net time"; `:91` counts queued and written messages; question built in `W/src/core/emcon.ts:43-57`. An operator who trusts the card can turn radio silence off and expect no transmission without a further y. The screen does list what waits in the question before radio silence goes off. The deciding core code is not in the checkout, so the card was left as instructed. The SETTINGS card now tells the operator to read that question.
2. **MSG-COMPOSE (fixed).** Old text: "Serial numbers are taken only when it is sent, so a message you drop leaves no gap." False for a No at the send question: the message is already written to Waiting to send (OUTBOX) with its serial and stays there ready (`W/src/confirm/controller.ts:402-445`, `W/lang/en/new/frame.json:214`, `:221`; `A/src/api_server.cpp:654-723`). An operator could believe that the message was dropped while it still waits to go.
3. **MSG-VIEW (fixed in part).** Old text: "While EMCON is on, nothing goes out." True, but the copy or the receipt is still queued, marked held (`W/lang/en/new/msg.json:70`, `:91`), and the card did not say that a No on Send again leaves the copy in OUTBOX. The card now says both, and tells the operator to cancel it there. What happens to it at the release of radio silence is not stated (see item 1).
4. **Note, not changed: TUNER.** Card: "This screen cannot tune a real tuner: it refuses each tune." The Web at candidate 10 asks "Start a memory/full tune?" and, after a y, sends the tune with confirm Y unless TX is locked, the tuner is absent, or Practice traffic is on (`W/src/screens/tuner/acts.ts:60-75`, `W/src/screens/tuner/common.ts:49-54`). The screen asks first and says that a tune is a transmit. `docs/card-corrections.md` row TUNER records the card wording as a decision from the Station side, so it was left. Owner should confirm it still holds at candidate 10.

## Applied

| Card | What was added (EN and STE) | Finding | Confirmed at candidate 10 |
| --- | --- | --- | --- |
| MSG-OUTBOX | Send again covers failed, no frame ACK, cancelled, expired, held; on a ready message it asks for the y again | MSG-OUTBOX-1 | `W/src/core/outbox-states.ts:8`; `W/src/screens/msg/Outbox.tsx:125` |
| MSG-OUTBOX | Send again and Release requeue before they ask; after No nothing is sent, the message is not deleted, it stays ready; a held one is held again | MSG-OUTBOX-2 | `W/src/screens/msg/acts.ts:189-206`, `:233-252`; `W/src/confirm/controller.ts:402-408`, `:920-923`; `W/lang/en/new/frame.json:208`, `:214` |
| MSG-OUTBOX | Hold acts at once with no question; Release asks; no hold when a release would be refused | MSG-OUTBOX-3 | `W/src/core/outbox-states.ts:5-6`; `W/src/screens/msg/direct.ts:163-173`; `W/lang/en/new/msg.json:120` |
| MSG-OUTBOX | While radio silence is on, the screen says so and nothing goes | MSG-OUTBOX-4 | `W/lang/en/new/msg.json:228`; `W/src/screens/msg/Outbox.tsx:140` |
| MSG-LIST | Undo holds only the last done, discard, tag or corrected copy; a QSL mark or export cannot be undone and clears it | MSG-LIST-1 | `W/src/screens/msg/Inbox.tsx:52`, `:103`, `:108`; `W/src/screens/msg/direct.ts:61-66`, `:94-99` |
| MSG-PENDING | Damaged burst in the bottom list; mark-all and discard-all ask and name the messages; 1000 at most per question | MSG-PENDING-1 | `A/src/api_inbox.cpp:997`; `W/src/screens/msg/acts.ts:39`, `:54-75`; `W/lang/en/new/msg.json:48`, `:62`; `W/src/screens/msg/Pending.tsx:96-99` |
| MSG-REPORTS | COMTRAFSTAT is the status now, lists received messages that need action and the number of format errors | MSG-REPORTS-1 | `A/src/api_inbox.cpp:1716-1739`; `W/lang/en/new/msg.json:293` |
| MSG-REPORTS | Lines per page 10 to 200; export needs a report first | MSG-REPORTS-2 | `W/src/screens/msg/Reports.tsx:33-34`, `:117`; `A/src/api_inbox.cpp:1684-1685`; `W/lang/en/new/msg.json:296` |
| MSG-SEARCH | Discarded left out with no Show box ticked; 200 rows at most; "not searched" with the reason | MSG-SEARCH-1 | `W/lang/en/new/msg.json:329`, `:330`, `:333`; `W/src/screens/msg/Search.tsx:24`; `A/src/api_inbox.cpp:1541-1546` |
| MONTHLY | Month is UTC; read again later when the core is unavailable or returns no report | MONTHLY-1 | `W/lang/en/new/msg.json:163-171`; `W/src/screens/msg/MonthlyReport.tsx:44-66` |
| HELP | If the list shows no keys of a screen, open it from that screen | HELP-1 | `W/lang/en/new/radio.json:165`; `W/src/screens/parity/Help.tsx:39` |
| NO-DATA | The band stays on each screen until the drive is back; then the screen says there is data | NO-DATA-1 | `W/src/App.tsx:473-475`; `W/lang/en/new/frame.json:92`; `W/lang/en/new/radio.json:184`; `W/src/screens/parity/NoData.tsx:38` |
| HEARD | Last column Best 141B is the best signal score | HEARD-1 | `W/src/screens/radio/Heard.tsx:91`; `W/lang/en/new/radio.json:145` |
| HEARD | Favourites-only key; open key goes to the calls of the selected station | HEARD-2 | `W/src/screens/radio/Heard.tsx:64-73` |
| NET | Call-up is a transmission, written to Waiting to send (OUTBOX) before the question; after No it is not deleted and waits; Practice traffic refuses it | NET-1 | `W/src/screens/net/acts.ts:72-85`; `W/src/confirm/controller.ts:402-408`; `W/src/confirm/gate.ts:29`; `W/lang/en/new/compose.json:298-301` |
| NET | Check-out and close keys; open, check-in, check-out, close each ask; note and remark 80 characters, no frequency; with none missing use the full-roster call-up | NET-2 (part) | `W/src/screens/net/acts.ts:7-70`; `W/src/screens/net/Net.tsx:177`, `:187`, `:195`, `:211-216`; `W/lang/en/new/compose.json:368-371` |
| RADIO | When the scanner does not answer an order can be refused; "unknown" means it may have reached the scanner, read again first (replaces "orders can't be given") | RADIO-1 | `W/src/screens/radio/Radio.tsx:159-166`; `W/src/screens/radio/direct.ts:28-32`; `W/lang/en/new/radio.json:298-299` |
| RADIO | Hold is 600 seconds for the window shown; hold and release do not ask; record asks; while recording, calls on other windows are not heard | RADIO-2 | `W/src/screens/radio/direct.ts:23`, `:35-48`; `W/src/screens/radio/acts.ts:50-76`; `W/lang/en/new/radio.json:311`, `:315` |
| RADIO | A station with no scanner shows only the radio table | RADIO-3 (part) | `W/src/screens/radio/Radio.tsx:161`, `:203`; `W/lang/en/new/radio.json:212` |
| RX-LOG | Stream and result filter keys; legend line; 500 lines kept | RX-LOG-1 | `W/src/screens/rxlog/RxLog.tsx:43`, `:219-220`, `:256`; `W/lang/en/new/radio.json:439` |
| RESENDS | FLAGGED: send-all leaves it, send on the row sends it once more; DROPPED; drop asks and the parts are not resent | RESENDS-2 (with the facts of RESENDS-1) | `W/src/screens/resends/acts.ts:170`, `:206-237`, `:282-288`; `W/lang/en/new/bbs.json:582`, `:585`, `:599-602`, `:631`, `:693-694` |
| RESENDS | Send now refused under radio silence; the when key picks the net slot, parts held in the outbox; service pick for a station not in the book; Practice traffic refuses | RESENDS-3 | `W/src/screens/resends/acts.ts:149`, `:156`, `:280`; `W/lang/en/new/bbs.json:607`, `:653`, `:660`, `:685`; `W/src/confirm/gate.ts:29` |
| SETTINGS | Before radio silence goes off the question shows what waits and the automatic modes; if they change it asks again and silence stays on | SETTINGS-1 | `W/src/screens/settings/acts.ts:547-570`; `W/src/core/emcon.ts:1-4`, `:43-57`; `W/lang/en/new/settings.json:76-91` |
| SETTINGS | ALE answers stay on until turned off, radio silence goes on, or the keying service restarts; screen says when no service lists them | SETTINGS-2 | `W/lang/en/new/settings.json:24`; `W/src/screens/parity/Settings.tsx:263-267`; `W/lang/en/new/radio.json:539` |
| SETTINGS | A change and a reset each ask; some need a typed word, Enter, then the yes | SETTINGS-3 | `W/src/screens/settings/acts.ts:76-121`; `W/lang/en/new/settings.json:179` |
| SETTINGS | After each start radio silence is on and nothing is sent until it is turned off | SETTINGS-4 | `W/src/core/emcon.ts:1`, `:21-22`; `W/src/screens/parity/Settings.tsx:322`; `W/lang/en/new/radio.json:519-521` |
| TUNER | Port keys are an override until the next channel change; store asks, replaces the memory for the channel, sends nothing; Practice traffic refuses a store | TUNER-1 | `W/lang/en/new/radio.json:557`, `:613`, `:633-644`; `W/src/screens/tuner/acts.ts:24-46`; `W/src/screens/tuner/Tuner.tsx:184-186` |
| MSG-VIEW | Send again opens a panel (check To, then the send key); a corrected copy is what goes | MSG-VIEW-1 | `W/src/screens/msg/View.tsx:305`, `:442`; `W/src/screens/msg/acts.ts:129-132` |
| MSG-VIEW | Under EMCON the copy or receipt waits in Waiting to send (OUTBOX), marked held; cancel it there | MSG-VIEW-2 (part) | `W/lang/en/new/msg.json:70`, `:91` |
| MSG-VIEW | Written to OUTBOX before the question; No on a send leaves the copy there waiting; No on the receipt cancels it and clears the QSL mark; Practice traffic refuses both | MSG-VIEW-3 | `W/src/screens/msg/acts.ts:107`, `:109`, `:163`; `W/src/confirm/controller.ts:402-408`, `:920-923`, `:1015`; `W/lang/en/new/frame.json:209`, `:214`; `W/src/confirm/gate.ts:29` |
| MSG-VIEW | Tag is one line of 80 characters on a received message; a modem decode takes no receipt and no reply | MSG-VIEW-4 | `W/src/screens/msg/View.tsx:313`, `:321-325`, `:421`; `W/src/screens/msg/reply.ts:53` |
| MSG-COMPOSE | Serial taken at the send key when there are no errors; message written to Waiting to send (OUTBOX) before the question; after No it is not deleted and waits there | MSG-COMPOSE-1 | `W/src/screens/Compose.tsx:576-577`; `W/src/confirm/controller.ts:402-445`; `W/lang/en/new/frame.json:214`, `:221`; `A/src/api_server.cpp:654-723` |
| MSG-COMPOSE | A message that is left is not kept and the station asks first; pick the service under To; one message per service; Practice traffic refuses the send | MSG-COMPOSE-2 | `W/src/screens/Compose.tsx:702-713`; `W/lang/en/new/compose.json:67-68`, `:85`, `:92`; `W/src/confirm/gate.ts:29` |

All key placeholders used were checked in `W/sheets/new/{msg,compose,radio,bbs,frame}.json`: msg-outbox.{sendAgain,release,hold}, confirm.{yes,no}, msg-pending.{allDone,discardAll}, msg-reports.export, msg-monthly.read, radio-HELP-frame.help, radio-HEARD.{fav,open}, net.{check-out,close,call-roster}, radio-RADIO.{hold,release,record,again-scanner}, radio-RX-LOG.{stream,result}, resends.{send-all,send,drop,when-now}, radio-TUNER.{antenna-1,antenna-2,store}, msg-view.sendItAgain, compose.send.

## Not applied

| Finding | Reason |
| --- | --- |
| RESENDS-1, sentence "Repeat requests can go with the rest of the queue" | Owner decision. Sentence left as it is in EN and STE. Note: the new FLAGGED paragraph next to it says that send-all leaves a FLAGGED request; the owner should make the old sentence agree or remove it. |
| MSG-SENDING-1 (unknown result: stays written, then failed) | api.md only; the core code is not in the checkout. Card not changed. |
| MSG-SENDING-2 ("each message still needs your y" after EMCON) | Owner decision, as instructed. See EXCEPTION CANDIDATES item 1. Card not changed. |
| MSG-SENDING "nothing is lost" statements | Owner decision, as instructed. Not changed. |
| MSG-VIEW-2, part "It can go when EMCON is turned off" | Not determinable (what EMCON release does to queued items). Only the held state and the cancel were written. |
| NET-2, part "a station heard on the net's channel is checked in by itself (By radio)" | api.md only; the net code is in the network regions, not in the checkout. Only the column label exists in the Web (`compose.json:316`). |
| RADIO-3, part "in Practice traffic the scanner orders are refused" | Not confirmed: api.md only; no refusal words for it in the Web code. |
| MSG-OUTBOX, "goes when the radio is free, in precedence order, and is tried again" | Review marks it not determinable. Not changed. |
| MONTHLY, answer for a month such as 2026-13 | Review marks it not determinable. |
| RESENDS pooling rule | Review marks it not determinable. Not changed. |
| TUNER port sequence, dummy-load rule, CAT/PTT, "refuses each tune" | Review marks it not determinable (station controller). Not changed; see EXCEPTION CANDIDATES item 4. |
| MSG-REPORTS-3, NET-3, RADIO-4, RESENDS-4, MSG-VIEW-5 | Minor. Skipped as instructed. |
| "Wrong" findings in scope already fixed in the source | None found: RESENDS-1 is the only "wrong" finding in scope and it is not fixed (owner decision). |
