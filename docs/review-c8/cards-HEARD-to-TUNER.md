# Accuracy review, cards B (24 cards) against candidate 8

Code of record:

- W = `.t/c8/mARScom-web` (rev d42e1249)
- A = `.t/c8/mARScom-apps/appliance` (rev 798c1df3)
- Card text checked: `.t/c8/mARScom-apps/guide/<ID>.page`

Notes that apply to the whole file:

- Read-only review. Nothing under `/home/user/marscom-tutorials` was changed. Nothing was run on a station: every statement was checked by reading code, sheets, strings and `A/docs/api.md`.
- `docs/card-corrections.md` was read first. Corrections listed there are not reported again.
- KEYS, MSG-VIEW and START: the Tutorials sources `tutorial/cards/en/{KEYS,MSG-VIEW,START}.page` now hold the same text as the C8 cards (commit ed7bb0d, "Pin the sources to candidate 8 and take in Apps' four card changes"). All 24 sources have the same word count as their C8 card. No source lags C8.
- The queue, EMCON and delivery logic of the core is in mARScom-network (`// @network ...` regions). That code is not in the C8 checkouts. Where a statement depends on it, the evidence is `A/docs/api.md`, or the item is marked "not determinable".
- Proposed wording uses placeholders. An action id followed by `?` was not confirmed in the key sheets: confirm the id before use.
- Counts by severity: wrong 9, incomplete 15, missing-instruction 27, minor 9. Total 60.

---

## MAIN

**MAIN-1 (wrong).** Card: "the status strip shows queued messages, transmissions, failures, link state, EMCON, and sends in the last hour. The count includes keys the controller reports."
Code: the strip has no item for sends in the last hour. Its items are: waiting, on air, FAILED, link, EMCON, keying, services, counts (in, acked, no frame ACK, receipted, written), net, scanner, clock and health parts, tuner, core connection. The words "Sent in the last hour" are only on the BBS screen.
Evidence: `W/src/frame/parts.tsx:350-379`; `W/lang/en/new/frame.json:550-556`; `W/lang/en/new/bbs.json:129`.
Proposed: "The status strip shows messages that wait, the message on the air, failures, the link, radio silence (EMCON), the services, and counts of messages received and sent." Delete the sentence about the last hour.

**MAIN-2 (wrong, for a live burst).** Card: "A decode's line says no content check: nothing compared it with what was sent."
Code: C8 checks the content of a live burst. Such a line shows the result of the check and does not say "no content check". Only a decode without a check says "no content check".
Evidence: `W/lang/en/new/compose.json:270-271`; `W/src/screens/Main.tsx:222`; `W/lang/en/new/frame.json:108`.
Proposed: "A decode's line shows the content check when the station made one. A good check does not find a few wrong bits. A line with no check says no content check."

**MAIN-3 (wrong).** Card: "Click its button to read it in Message View."
Code: a decode line that has reception details has no button. The button is drawn only for a decode with no reception details. The operator opens the details with Enter or a double click, then opens Message View from the details.
Evidence: `W/src/screens/Main.tsx:222-240`.
Proposed: delete the sentence. The next paragraph of the card already gives the correct steps.

**MAIN-4 (incomplete).** Card: "Forms (...) and training are on the main menu."
Code: FORMS and TRAINING are Station setup screens. In Operate their letters only show the note "... is under Station setup: press F8 first".
Evidence: `W/src/screens.ts:66` and `:96`; `W/lang/en/new/frame.json:290`.
Proposed: "Forms and training are under Station setup. Press {key:fkeys.station?} first."

**MAIN-5 (missing-instruction).** The title bar and the Incoming panel show TX ORDER ON, TX ORDER OFF or TX ORDER ?. The card does not explain them.
Evidence: `W/src/screens/Main.tsx:205`; `W/lang/en/new/frame.json:631-637`.
Proposed: "TX ORDER ON: the station's order to key is active. TX ORDER OFF: no order to key is active. TX ORDER ?: the state is not known. Do not take it as off. The hand microphone and the radio's own controls are not shown."

Statements checked 17, found correct 12.

## MSG-INBOX

**MSG-INBOX-1 (wrong).** Card: "Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O), PRIORITY (P), ROUTINE (R)."
Code: the list is in the order the messages came in, newest first. There is no sort by precedence.
Evidence: `A/src/api_inbox.cpp:313` (`ORDER BY rowid DESC`; no other sort of the list).
Proposed: "The list is in the order of arrival, newest first. Precedence does not change the order. Read the precedence column."

**MSG-INBOX-2 (wrong).** Card: "Each has a time to handle it in; a message past its time shows in the status strip."
Code: the strip has no item for a received message past its time. No Web screen calls the core's `overdue`.
Evidence: `W/src/frame/parts.tsx:350-379`; `overdue` is found in `W/src` only in `core/core-api.gen.ts`; `A/src/api_server.cpp:3292`.
Proposed: delete the sentence.

**MSG-INBOX-3 (wrong, for a live burst).** Card: "A modem decode's id column says no content check".
Code: a live-burst row shows the waveform, channel and size, then a check mark. It does not say "no content check". The list shows a legend line when a row has a check.
Evidence: `W/lang/en/new/msg.json:181-182`; `W/src/screens/msg/MsgList.tsx:19-23`; `W/lang/en/new/frame.json:108`.
Proposed: "A modem decode's id column shows the waveform, the channel label and the size. A live burst also shows its content check mark. The line under the list explains the marks. A decode with no check says no content check."

**MSG-INBOX-4 (minor).** Card: "A row can show Next hop receipted (...) or Queued for forwarding (...) instead." and the state names NEW, READ, QSL, PROC, DISC.
Code: the State column shows the state word and the delivery word together ("{workflow} · {delivery}"), not one in place of the other. The words on screen are New, Read, Got it, Done and Discarded, each with the code.
Evidence: `W/src/screens/msg/rows.ts:134-135`; `W/lang/en/new/msg.json:152-157`.
Proposed: "States: New (NEW), Read (READ), Got it (QSL), Done (PROC), Discarded (DISC). A row can also show Next hop receipted or Queued for forwarding after the state."

**MSG-INBOX-5 (missing-instruction).** Not explained: the receipt action is not offered on a modem decode; the core can refuse a receipt and gives the reason (for example "a receipt for it was already sent", "only ACP 127 traffic takes a QSL receipt"); the empty list says "no messages received"; "more: Down on the last row reads them".
Evidence: `A/src/api_inbox.cpp:1054-1187`; `W/lang/en/new/msg.json:158` and `:190`.
Proposed: "A modem decode takes no receipt. If the station refuses a receipt, the screen gives the reason. When the list says more, press Down on the last row to read the next rows."

Statements checked 11, found correct 7.

## MSG-ACTIVITY

**MSG-ACTIVITY-1 (wrong).** Card: "The top line counts routes watched, files processed, messages stored, and duplicates and purges this session."
Code: the line is "Since the core started: received N, done N, duplicates N, purged N. Stored N. Routing rules N (routing on or off)." There is no count of files. "done" is messages marked done. "Routing rules" is the number of rules.
Evidence: `W/lang/en/new/msg.json:10`; `A/src/api_inbox.cpp:1633`.
Proposed: "The top line counts, since the core started: messages received, messages marked done, duplicates and purges. It also shows the messages stored and the number of routing rules."

**MSG-ACTIVITY-2 (missing-instruction).** The clear action clears the view only. It deletes nothing from the log.
Evidence: `W/src/screens/msg/Activity.tsx:21` and the clear action in the same file.
Proposed: "{key:msg-activity.clear?} clears the lines on the screen. The log itself does not change."

Statements checked 4, found correct 3.

## MSG-OUTBOX

**MSG-OUTBOX-1 (incomplete).** Card: "a retries one that failed."
Code: Send again is offered for failed, no frame ACK (unacked), cancelled, expired, held and written. For a written message it only asks for the y again.
Evidence: `W/src/core/outbox-states.ts:8`; `W/src/screens/msg/Outbox.tsx:125`.
Proposed: "{key:msg-outbox.sendAgain} sends again a message that failed, got no frame ACK, was cancelled, expired or is held. On a message that is ready and waits for your {key:confirm.yes}, it asks for that {key:confirm.yes} again."

**MSG-OUTBOX-2 (missing-instruction).** What the answers do for Send again and Release. The station puts the message back in the queue before it asks. {key:confirm.no} does not cancel it: it stays ready in Waiting to send (OUTBOX) and waits for the y. Only a message that was held is held again.
Evidence: `W/src/screens/msg/acts.ts:189-206` and `:233-252`; `W/src/confirm/controller.ts:402-408`; `W/lang/en/new/frame.json:208` and `:214`; `W/lang/en/new/msg.json:72` and `:79`.
Proposed: "After {key:msg-outbox.sendAgain} or {key:msg-outbox.release}, the answer {key:confirm.no} sends nothing. The message stays in Waiting to send (OUTBOX) and waits for your {key:confirm.yes}. A message that was held is held again. To stop it, cancel it."

**MSG-OUTBOX-3 (missing-instruction).** Hold and Release are not described. Hold is offered only on a queued message and does not ask. Release asks. Hold is refused when a release would be refused, for example in Practice traffic.
Evidence: `W/src/core/outbox-states.ts:5-6`; `W/src/screens/msg/direct.ts:163`; `W/lang/en/new/msg.json:118-120`.
Proposed: "{key:msg-outbox.hold} holds a queued message at once. {key:msg-outbox.release} asks, then puts it back in the queue. If the station cannot release a message now, it does not hold it, and it gives the reason."

**MSG-OUTBOX-4 (missing-instruction).** Not explained: the line "Radio silence is on (EMCON): nothing goes until it is off."; the question "Cancel it?"; the empty list "nothing sent or waiting".
Evidence: `W/lang/en/new/msg.json:35`, `:228`, `:230`; `W/src/screens/msg/Outbox.tsx:140`.
Proposed: "While radio silence (EMCON) is on, the screen says so and nothing goes."

Not determinable: "A message goes when the radio is free, in precedence order, and is tried again if no acknowledgement comes." The dispatch code is not in the C8 checkouts.

Statements checked 14, found correct 11. Not determinable 3.

## MSG-LIST

**MSG-LIST-1 (incomplete).** Card: "Where the list offers Undo, press u once to reverse the change."
Code: Undo holds only the last change of done, discard, tag or corrected copy. A QSL mark or an export made after it clears the undo, and neither can be undone.
Evidence: `W/src/screens/msg/Inbox.tsx:52`, `:103`, `:108`; `W/src/screens/msg/direct.ts:61` and `:94`; `W/src/screens/msg/common.ts:66`.
Proposed: "Undo reverses only your last change: done, discard, tag or corrected copy. A QSL mark or an export cannot be undone, and it clears the undo."

Statements checked 4, found correct 4 (1 incomplete).

## MSG-PENDING

**MSG-PENDING-1 (missing-instruction).** Not explained: the bottom list also holds bursts "heard damaged: the frame check failed"; mark-all asks and names the messages; one question marks at most 1000 ("mark them in parts"); the empty states "nothing needs action" and "no format errors".
Evidence: `A/src/api_inbox.cpp:997`; `W/src/screens/msg/acts.ts:39` and `:65`; `W/lang/en/new/msg.json:62`, `:244-245`.
Proposed: "The bottom list also shows a burst that was heard damaged. To mark all of a list, the station asks first and names the messages. It marks at most 1000 with one question."

Statements checked 4, found correct 4.

## MSG-REPORTS

**MSG-REPORTS-1 (incomplete).** Card: "COMTRAFSTAT lists outgoing traffic not yet delivered, with messages written to the outbox that still wait for the key (WRITTEN)."
Code: COMTRAFSTAT also lists PENDING ACTION (received messages not yet done) and the number of FORMATTING ERRORS. It is the status now: it does not use the days.
Evidence: `A/src/api_inbox.cpp:1717`, `:1724`, `:1739`; `W/lang/en/new/msg.json:293`.
Proposed: "COMTRAFSTAT is the status now. It does not use the days. It lists received messages that need action, outgoing traffic not yet delivered, and the number of messages with format errors."

**MSG-REPORTS-2 (missing-instruction).** Not explained: lines per page must be 10 to 200 (default 60); the export action; "no report to export: 1, 2 or 3 first"; the input errors for the days.
Evidence: `W/src/screens/msg/Reports.tsx:33-34` and `:117`; `A/src/api_inbox.cpp:1684-1685`; `W/lang/en/new/msg.json:296`.
Proposed: "Lines per page is 10 to 200. Make a report before you export it."

**MSG-REPORTS-3 (minor).** The card names the action for the station log and for COMTRAFICSUM, but not the action that makes COMTRAFSTAT.
Proposed: add "{key:msg-reports.comtrafstat} gives COMTRAFSTAT."

Statements checked 8, found correct 7.

## MSG-SEARCH

**MSG-SEARCH-1 (missing-instruction).** Not explained: with no Show box ticked, discarded messages are left out; a search shows at most 200 rows ("more match: narrow the search"); a filter the core cannot read gives "not searched: ..." with the place of the error.
Evidence: `W/lang/en/new/msg.json:329`, `:330`, `:333`; `W/src/screens/msg/Search.tsx:24`; `A/src/api_inbox.cpp:1487-1560`.
Proposed: "A search leaves out discarded messages unless you tick a Show box. It shows at most 200 messages: if more match, narrow the search. If the filter has an error, the screen shows where."

Statements checked 4, found correct 4.

## MONTHLY

**MONTHLY-1 (missing-instruction).** Not explained: the month is UTC; the messages "The core is unavailable.", "The core did not return a report." and "The core returned no report text.".
Evidence: `W/lang/en/new/msg.json:163`, `:165`, `:167`, `:171`.
Proposed: "The month is in UTC. If the screen says that the core is unavailable or returned no report, press {key:msg-monthly.read} again later."

Not determinable: what the core answers for a month such as 2026-13 (the Web check accepts it; the core's report_monthly handler was not found in the files read).

Statements checked 5, found correct 5.

## HELP

**HELP-1 (missing-instruction).** When the list was not opened from a screen, it shows the hint "press Shift+F1 on a screen to list its own keys here".
Evidence: `W/lang/en/new/radio.json:165`.
Proposed: no change needed, or add "Open this list from the screen whose keys you need."

Statements checked 4, found correct 4.

## NO-DATA

**NO-DATA-1 (missing-instruction).** Not explained: the NO DATA band stays on every screen until the drive is back; when the drive is back the screen says "The store drive is mounted again (or no store drive is set): there is data."
Evidence: `W/lang/en/new/frame.json:92`; `W/lang/en/new/radio.json:184`.
Proposed: "The NO DATA band stays on each screen until the drive is back. When the drive is back, this screen says that there is data."

Statements checked 6, found correct 6.

## HEARD

**HEARD-1 (incomplete).** Card lists the columns up to "its best SINAD".
Code: there is one more column, "Best 141B".
Evidence: `W/src/screens/radio/Heard.tsx:91`; `W/lang/en/new/radio.json:145`.
Proposed: add "The last column, Best 141B, is the best signal score from the recent calls."

**HEARD-2 (missing-instruction).** Not explained: the favourites-only action; Enter opens CALLS on the selected station; "no station heard yet"; "no favourites on this box"; "no favourites file on this box (favourites.txt): no station is starred".
Evidence: `W/src/screens/radio/Heard.tsx:64-73`; `W/lang/en/new/radio.json:143-144`, `:155`.
Proposed: "{key:radio-HEARD.fav} shows only the favourites. {key:radio-HEARD.open} opens the calls of the selected station."

Statements checked 8, found correct 8 (1 incomplete).

## NET

**NET-1 (missing-instruction).** A call-up is a send. The station writes the call-up to Waiting to send (OUTBOX) before it asks "Send the net call-up to ALL?". It is refused in Practice traffic. Open, check-in, check-out and close each ask a question first.
Evidence: `W/src/screens/net/acts.ts:72-85` (gate `traffic`, `write`); `W/src/confirm/controller.ts:402-408`; `W/lang/en/new/compose.json:298-301`.
Proposed: "A call-up is a transmission to all stations. It needs your {key:confirm.yes}. If you answer {key:confirm.no}, the call-up stays in Waiting to send (OUTBOX): cancel it there. Practice traffic refuses a call-up."

**NET-2 (missing-instruction).** Not explained: the check-out and close actions; "No roster stations are missing. Use C to call the full roster."; a station that the radio hears on the net's channel is checked in by itself ("By radio"); a note or remark is at most 80 characters and must not hold a frequency; "Pick an open net first."
Evidence: `W/src/screens/net/Net.tsx:163-177`, `:193-196`, `:208-217`; `W/lang/en/new/compose.json:368-371`, `:384-385`; `A/docs/api.md:1189-1205`.
Proposed: "After you select a station, {key:net.check-out} checks it out. {key:net.close} closes the net. The station checks in a station that it hears on the net's channel: the Check-in column says By radio. Do not write a frequency in a note or a remark."

**NET-3 (minor).** Card: "A call-up needs a service."
Code: the message is "The net needs a channel with a service for a call-up."
Evidence: `W/lang/en/new/compose.json:367`; `W/src/screens/net/Net.tsx:194`.
Proposed: "A call-up needs a net with a channel, and the channel must have a service."

Statements checked 11, found correct 11.

## RADIO

**RADIO-1 (incomplete).** Card: "When the scanner isn't answering, the screen keeps what it last said, in grey, and orders can't be given."
Code: the order actions stay on the screen. An order is then refused, or the screen says "unknown: the order may have reached the scanner".
Evidence: `W/src/screens/radio/Radio.tsx:159-172`; `W/lang/en/new/radio.json:298-299`, `:313`.
Proposed: "When the scanner does not answer, the screen keeps what it last said, in grey. An order is then refused. If the screen says unknown, the order may have reached the scanner: read the screen again before you repeat it."

**RADIO-2 (missing-instruction).** Record asks a question first, and while it records the scanner does not hear calls on other windows. A hold with no time lasts 600 seconds. Hold and release do not ask.
Evidence: `W/lang/en/new/radio.json:309-311`, `:315`; `W/src/screens/radio/direct.ts:99-100`; `W/src/screens/radio/acts.ts:50-76`.
Proposed: "{key:radio-RADIO.hold} holds the window shown for 10 minutes. {key:radio-RADIO.record} asks first. During a hold or a recording, the scanner does not hear calls on the other windows."

**RADIO-3 (missing-instruction).** Not explained: a station with no scanner ("... nothing here scans, holds or records a window"); "not held: the scanner has not said which window it is on"; in Practice traffic the scanner shown is the real one and its orders are refused.
Evidence: `W/lang/en/new/radio.json:212`, `:285`; `A/docs/api.md:262-267`.
Proposed: "A station with no scanner shows only the radio table. In Practice traffic the orders are refused."

**RADIO-4 (minor).** Card: "The radio table shows name, role, keying, channel, service, mode, state and claim".
Code: the table also has Since and Why.
Evidence: `W/src/screens/radio/RadioRows.tsx:33-45`; `W/lang/en/new/radio.json:218-226`.

Statements checked 12, found correct 11.

## RX-LOG

**RX-LOG-1 (missing-instruction).** Not explained: the stream filter and the result filter actions; the check-mark legend under the list; "pick a line first"; "not played: no recording is named for this burst"; "playback is not available yet"; the list keeps at most 500 lines.
Evidence: `W/src/screens/rxlog/RxLog.tsx:42-43`, `:219-221`, `:256`; `W/lang/en/new/radio.json:439`, `:456-458`.
Proposed: "{key:radio-RX-LOG.stream} changes the stream filter and {key:radio-RX-LOG.result} the result filter. The line under the list explains the check marks."

Statements checked 9, found correct 9.

## RESENDS

**RESENDS-1 (wrong).** Card: "Repeat requests can go with the rest of the queue."
Code: a request that a station made again after two resends is FLAGGED ("Asked again: your call"). Send all does not send it. The operator sends each with the send action for one row.
Evidence: `W/src/screens/resends/acts.ts:282-288`; `W/lang/en/new/bbs.json:582`, `:585`, `:631`, `:694`.
Proposed: "A station that asks again after two resends shows as Asked again (FLAGGED). {key:resends.send-all} does not send it. Select the row and press {key:resends.send} to send it once more."

**RESENDS-2 (incomplete).** Card explains WAIT, HELD-EMCON, HELD-NET and SENT.
Code: there are two more states, FLAGGED and DROPPED.
Evidence: `W/src/screens/resends/Resends.tsx:33`; `W/lang/en/new/bbs.json:693-694`.
Proposed: add "DROPPED: you dropped the request and its parts are not sent again."

**RESENDS-3 (missing-instruction).** Not explained: with radio silence (EMCON) on, a send now is refused before any question, and the when action selects the next net slot, which holds the send; the drop action asks and the parts are never resent; a station that is not in the Station book needs a service picked first; Practice traffic refuses a send.
Evidence: `W/src/screens/resends/Resends.tsx:113`, `:146`, `:152`; `W/lang/en/new/bbs.json:599-602`, `:607`, `:685`; `W/src/screens/resends/acts.ts:145`, `:156`.
Proposed: "While radio silence (EMCON) is on, a send now is refused. Press {key:resends.when-now} to send at the next net slot: the parts are then held in Waiting to send (OUTBOX). {key:resends.drop} asks, then drops the request: its parts are not sent again."

**RESENDS-4 (minor).** Example: Press A: "7 sends. Send? y".
Code: the question is "7 send(s) go now, for these N request(s), and only these: ..." then "Send exactly these?".
Evidence: `W/lang/en/new/bbs.json:583`, `:588`, `:592`.
Proposed: "Press {key:resends.send-all}. The question names the requests and says that 7 sends go now. Answer {key:confirm.yes}."

Not determinable: the pooling rule ("A part several members missed goes once, to the whole net; a part one member missed goes to that member"). The core code that pools was not read.

Statements checked 8, found correct 6. Not determinable 3.

## SETTINGS

**SETTINGS-1 (incomplete).** Card: "e turns radio silence (EMCON) on or off ... Each asks first."
Code: to turn radio silence off is two steps in C8. The station first shows what waits and which automatic modes are on, then asks "Continue, and turn radio silence (EMCON) OFF?". If the facts change before the answer, it asks again and radio silence stays on.
Evidence: `W/src/screens/settings/acts.ts:547-571`; `W/src/core/emcon.ts:43-57`; `W/lang/en/new/settings.json:76-91`; `A/docs/api.md:2846-2870`.
Proposed: "Before radio silence goes off, the question shows the messages that wait and the automatic modes that are on. Read them. If they change before you answer, the station asks again and radio silence stays on."

**SETTINGS-2 (incomplete).** Card: "a turns ALE answers on or off."
Code: the action is offered only when a service that the station works lists ALE answers; otherwise it says "ALE answers: no service worked here lists them in its table". To turn them on is a standing grant: it is refused in Practice traffic. They go off when radio silence goes on or the keying service restarts.
Evidence: `W/src/screens/parity/Settings.tsx:263-267`; `W/src/screens/settings/acts.ts:583-598`; `W/lang/en/new/radio.json:539`; `W/lang/en/new/settings.json:22-24`.
Proposed: "ALE answers stay on until you turn them off, radio silence (EMCON) goes on, or the keying service restarts. Then turn them on again."

**SETTINGS-3 (incomplete).** Card: "r drops your value, and the default stands again." and "Every setting is yours to change".
Code: a change and a reset each ask first. Some rows need a typed word, then Enter, then the y. A row with no value of yours says "... has no value of yours to drop".
Evidence: `W/src/screens/settings/acts.ts:76-121`; `W/lang/en/new/settings.json:171-179`, `:197`.
Proposed: "A change and a reset each ask first. For some settings you must type the word that the question shows, press {press:Enter}, then answer {key:confirm.yes}."

**SETTINGS-4 (missing-instruction).** Each start of the station puts radio silence ON. The screen then says "Radio silence is ON because the station started again. Messages and settings did not change."
Evidence: `W/src/screens/parity/Settings.tsx:322`; `W/lang/en/new/radio.json:519`; `W/src/core/emcon.ts:21-22`; `A/docs/api.md:2839-2844`.
Proposed: "After each start of the station, radio silence (EMCON) is on. Nothing is sent until you turn it off."

Statements checked 11, found correct 11 (3 incomplete).

## TRAINING

**TRAINING-1 (wrong).** Card: "TRAINING shows on line 2 of every screen."
Code: the word TRAINING is in the title bar, the first line. A band under the title bar says "Practice traffic (TRAINING): nothing that you do here goes on the air. ...".
Evidence: `W/src/frame/parts.tsx:90`; `W/src/App.tsx:472`; `W/lang/en/new/frame.json:93-94`; `W/lang/en/new/settings.json:673`.
Proposed: "TRAINING shows in the title bar of every screen, with a band under it."

**TRAINING-2 (missing-instruction).** Not explained: on and off each ask first; a draft or a question that is open is dropped when training goes on or off; the start-over action empties the practice store and loses all that was done in it.
Evidence: `W/src/screens/training/acts.ts:47-74` and `:77-110`; `W/lang/en/new/settings.json:661`, `:666`, `:691-693`.
Proposed: "{key:training.enter?} turns training on and {key:training.leave?} turns it off. Each asks first. A message that you are writing is dropped at that time: send it or finish it first. {key:training.again?} starts the practice over: all that you did in the practice store is lost."

**TRAINING-3 (minor).** Example: "one sent enciphered in a practice key that the box already holds".
Code: when the practice service has a published key, the third message uses the published key, not a practice key. The third message is sent only when a key is found.
Evidence: `A/src/training.cpp:257-265`.
Proposed: "... and one sent enciphered, which the box can read."

Checked and correct: about eighty samples (86 sample files, `A/CMakeLists.txt:157-159`); three messages from TRAIN-NCS (`A/src/training.cpp:232-265`); practice key tape (`:201`); the real-station counts (`A/docs/api.md:257-260`); the other-screen rule (`A/docs/api.md:12-19`, `W/lang/en/new/frame.json:532-533`).

Statements checked 14, found correct 13.

## TUNER

**TUNER-1 (missing-instruction).** Not explained: a port action that is not the channel's RX port is undone at the next channel change; the store action asks "Store them?" and replaces the memory for the channel; store is refused in Practice traffic.
Evidence: `W/lang/en/new/radio.json:557`, `:633-643`; `W/src/screens/tuner/acts.ts:11-42`.
Proposed: "If you select a port that is not the channel's RX port, the next channel change puts the RX port back. {key:radio-TUNER.store} asks first. It replaces the tuner memory for the channel."

Not determinable from the C8 Web and Apps code: the port sequence before and after a transmit, the dummy-load rule, CAT or PTT keying, and "it refuses each tune" (the Web refuses a tune when TX is locked, when the tuner is absent and in Practice traffic: `W/src/screens/tuner/common.ts:49-54`, `W/src/screens/tuner/acts.ts:45-67`; the rest is station-controller behaviour, see `docs/card-corrections.md` row TUNER).

Checked and correct: "no tuner is fitted" (`W/lang/en/new/frame.json:251`, `W/lang/en/new/radio.json:553`); no keys but Back (`W/src/screens/tuner/Tuner.tsx:172`); opened with the TUNER letter (`W/sheets/new/frame.json:213-215`); EMCON refuses a tune (`A/docs/api.md:1492-1495`).

Statements checked 4, found correct 4. Not determinable about 12.

## KEYS

Source and C8 card are the same. The C8 ARS paragraph agrees with the code: `A/docs/api.md:2550` (zeroize of a published key is refused), `:2553-2568`; `W/src/screens/keys/Keys.tsx:185-187`; `W/lang/en/new/bbs.json:511-512`, `:518`.

**KEYS-1 (missing-instruction).** Not explained: load, open and zeroize each ask first; a key can show "not usable"; a zeroize of the published key is refused.
Evidence: `W/src/screens/keys/Keys.tsx:150-155`, `:182`; `W/lang/en/new/bbs.json:519-525`.
Proposed: "Load, open and zeroize each ask first. A key marked not usable cannot be used to send."

**KEYS-2 (minor).** Card: "KEYS shows it apart from your tape keys".
Code: the line shows only on a station that works a service with a published key.
Evidence: `A/docs/api.md:2565-2568`; `W/src/screens/keys/Keys.tsx:185`.
Proposed: "On a station that works ARS, KEYS shows it apart from your tape keys."

Checked and correct: sealed copies stay written until the y, and no standing mode keys a tape (`A/docs/api.md:2770-2774`).

Statements checked 12, found correct 12. Not determinable 3 (sealed to the card, parts held until complete, PARTS_ASK).

## MSG-VIEW

Source and C8 card are the same. The C8 ARS sentence agrees with the code: `W/src/screens/msg/View.tsx:405`; `W/lang/en/new/msg.json:417`.

**MSG-VIEW-1 (incomplete).** Card: "a sends the message on."
Code: the action opens a panel with To (filled with the sender) and From. When the message has a corrected copy, the station sends the corrected copy, not the message as received.
Evidence: `W/src/screens/msg/View.tsx:305`, `:442`; `W/src/screens/msg/acts.ts:132-136`.
Proposed: "{key:msg-view.sendAgain} opens a panel. Check To, then press {key:msg-view.sendItAgain}. If the message has a corrected copy, the station sends the corrected copy."

**MSG-VIEW-2 (incomplete).** Card: "While EMCON is on, nothing goes out."
Code: with radio silence on, the copy is still queued in Waiting to send (OUTBOX), marked "held: radio silence, EMCON". It can go after radio silence is turned off.
Evidence: `W/lang/en/new/msg.json:91`; `A/src/api_inbox.cpp:1054-1187` (receipt: "EMCON is on: the receipt waits in the outbox").
Proposed: "While EMCON is on, nothing goes out. The message or the receipt waits in Waiting to send (OUTBOX). It can go when EMCON is turned off: cancel it there if it must not go."

**MSG-VIEW-3 (missing-instruction).** What {key:confirm.no} does. For the receipt: the receipt is cancelled and the QSL mark is cleared. For Send again: the copy stays in Waiting to send (OUTBOX) and waits for the y.
Evidence: `W/src/screens/msg/acts.ts:107`, `:163`; `W/lang/en/new/frame.json:208`, `:214`.
Proposed: "If you answer {key:confirm.no} to the receipt, the receipt is cancelled and the QSL mark is cleared. If you answer {key:confirm.no} to a send, the copy stays in Waiting to send (OUTBOX): cancel it there."

**MSG-VIEW-4 (missing-instruction).** Not explained: the receipt action is not offered on a modem decode; a reply can be refused with a reason (a decode, no service, a service that is off); the tag is one line of at most 80 characters, on a received message only; Practice traffic refuses both sends.
Evidence: `W/src/screens/msg/reply.ts:43-55`; `W/src/screens/msg/View.tsx:421`; `W/lang/en/new/frame.json:262`.
Proposed: "A modem decode takes no receipt and no reply. A tag is at most 80 characters."

**MSG-VIEW-5 (minor).** Card: "PROPS lists precedence, key name (...), source, destination, ALE address, data rate and checksum."
Code: PROPS also lists compressed, enciphered, interleave and a note, and a block "How it was heard".
Evidence: `W/src/screens/msg/rows.ts:281`.

Statements checked 16, found correct 14.

## MSG-COMPOSE

**MSG-COMPOSE-1 (incomplete).** Card: "Serial numbers are taken only when it is sent, so a message you drop leaves no gap."
Code: when the send action finds no errors, the station takes the serial and writes the message to Waiting to send (OUTBOX) before it asks for the y. If the operator answers No, the message stays there with its serial and waits for the y. A draft that the operator leaves takes no serial.
Evidence: `W/src/screens/Compose.tsx:576-577`; `W/src/confirm/controller.ts:402-408`; `A/docs/api.md:931-935`; `W/lang/en/new/frame.json:214`, `:221`.
Proposed: "The station takes the serial number when you press {key:compose.send} and the message has no errors. The message is then in Waiting to send (OUTBOX), before your {key:confirm.yes}. If you answer {key:confirm.no}, it stays there: send it or cancel it there. A message that you leave before that takes no serial number."

**MSG-COMPOSE-2 (missing-instruction).** Not explained: a message that you leave is not kept (there are no drafts); the leave question ("Leave and drop what is typed?"); the "not sent: ..." refusals (form still loading, To names stations of two services, pick the service under To, the service does not take the procedure or the kind of message); the published-key notice; Practice traffic refuses the send.
Evidence: `W/lang/en/new/compose.json:67-68`, `:78`, `:81-98`; `W/src/screens/Compose.tsx:542`, `:710-713`.
Proposed: "A message that you leave is not kept. If To names a station that is not in the Station book, pick its service under To. Send one message for each service."

Checked and correct: no check for frequencies (`A/docs/api.md:929`); UNCLAS at the start (`A/src/compose.cpp:192-195`); the "more, filled in" line and its action (`W/lang/en/new/compose.json:414`, `W/sheets/new/compose.json:33-37`); no send while an error stands (`W/src/screens/Compose.tsx:551-563`).

Statements checked 10, found correct 9. Not determinable 2 (which pages the guide key shows; the list of checks made while typing).

## MSG-SENDING

**MSG-SENDING-1 (incomplete).** Card: "unknown: The controller does not say whether it was keyed. The message is marked failed."
Code (API description): while the controller reports unknown, the message waits and stays written. It becomes failed, "result unknown: check the log before resending", when the controller no longer lists it or after 270 seconds. A late answer can still change it.
Evidence: `A/docs/api.md:3522-3525`, `:3543-3549`, `:3551-3560`.
Proposed: "unknown: the controller does not say whether it was keyed. The message can stay written for some minutes. Then it is marked failed. It may have gone on the air: check the log first."

**MSG-SENDING-2 (incomplete).** Card: "Under EMCON nothing is handed to the controller. After you turn it off, each message still needs your y."
Code (API description): at the release of EMCON, ACKs and orderwire answers that wait, held messages for a net slot and the automatic modes that are on send with no further y. C8 shows these in the question before EMCON goes off. Each start of the station is in EMCON.
Evidence: `A/docs/api.md:2839-2861`; `W/lang/en/new/settings.json:76-91`.
Proposed: "Under EMCON nothing is handed to the controller. A message of yours that is written still needs your {key:confirm.yes} after EMCON is off. ACKs, answers and held net-slot sends that wait can go without it: the question before EMCON goes off lists them. Each start of the station puts EMCON on."

Checked and correct (API description): written until keyed (`A/docs/api.md:3505-3518`); refused gives failed with the reason (`:3519-3521`); requeue refused with "has been handed to the station controller; wait for its result" (`:2889-2893`); cancel is allowed and cannot stop a key under way (`:2894-2897`); too long for one burst, refused before the y, size from the controller, not always 2048, never split (`:3617-3622`); a send to all gets no acknowledgement (`:1143`).

Not determinable: "or as plain text, gets none"; "You see the channel on the y question".

Statements checked 14, found correct 12. Not determinable 2.

## START

Source and C8 card are the same. The seven steps and their names agree with `A/src/guide.cpp:351-377`.

**START-1 (missing-instruction).** Card: "Turn on training." It does not say where. TRAINING is a Station setup screen, and the guide's training action says it is unavailable from the guide.
Evidence: `W/src/screens.ts:66`; `W/lang/en/new/frame.json:290`.
Proposed: "To turn on training, open Station setup, then TRAINING."

**START-2 (minor).** Card: "The box ticks each one off as it sees it done".
Code: step 2 is ticked when this station has checked a card of another station or accepted a keymaster, not when you show your card. Step 6 is ticked with no tape only when each service of the station has a published key. Step 7 is ticked when a message of yours is in Waiting to send (OUTBOX) and not cancelled, keyed or not.
Evidence: `A/src/api_guide.cpp:50-79`.
Proposed: "The box cannot see you show your card. It ticks step 2 when you check your keymaster's card or accept the keymaster."

Statements checked 10, found correct 10.

---

## One line per card

| Card | Checked | Correct | Not determinable | Findings |
| --- | --- | --- | --- | --- |
| HEARD | 8 | 8 | 0 | 1 incomplete, 1 missing-instruction |
| HELP | 4 | 4 | 0 | 1 missing-instruction |
| KEYS | 12 | 12 | 3 | 1 missing-instruction, 1 minor |
| MAIN | 17 | 12 | 0 | 3 wrong, 1 incomplete, 1 missing-instruction |
| MONTHLY | 5 | 5 | 1 | 1 missing-instruction |
| MSG-ACTIVITY | 4 | 3 | 0 | 1 wrong, 1 missing-instruction |
| MSG-COMPOSE | 10 | 9 | 2 | 1 incomplete, 1 missing-instruction |
| MSG-INBOX | 11 | 7 | 0 | 3 wrong, 1 minor, 1 missing-instruction |
| MSG-LIST | 4 | 4 | 0 | 1 incomplete |
| MSG-OUTBOX | 14 | 11 | 3 | 1 incomplete, 3 missing-instruction |
| MSG-PENDING | 4 | 4 | 0 | 1 missing-instruction |
| MSG-REPORTS | 8 | 7 | 0 | 1 incomplete, 1 missing-instruction, 1 minor |
| MSG-SEARCH | 4 | 4 | 0 | 1 missing-instruction |
| MSG-SENDING | 14 | 12 | 2 | 2 incomplete |
| MSG-VIEW | 16 | 14 | 0 | 2 incomplete, 2 missing-instruction, 1 minor |
| NET | 11 | 11 | 0 | 2 missing-instruction, 1 minor |
| NO-DATA | 6 | 6 | 0 | 1 missing-instruction |
| RADIO | 12 | 11 | 0 | 1 incomplete, 2 missing-instruction, 1 minor |
| RESENDS | 8 | 6 | 3 | 1 wrong, 1 incomplete, 1 missing-instruction, 1 minor |
| RX-LOG | 9 | 9 | 0 | 1 missing-instruction |
| SETTINGS | 11 | 11 | 0 | 3 incomplete, 1 missing-instruction |
| START | 10 | 10 | 0 | 1 missing-instruction, 1 minor |
| TRAINING | 14 | 13 | 0 | 1 wrong, 1 missing-instruction, 1 minor |
| TUNER | 4 | 4 | about 12 | 1 missing-instruction |

"Correct" counts a statement that is true but incomplete as correct; the incomplete part is its own finding.
