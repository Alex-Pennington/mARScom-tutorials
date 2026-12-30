# Accuracy review: lessons T01 to T06 (English) against Candidate 8

Code of record: `/home/user/marscom-tutorials/.t/c8/mARScom-web` (d42e124) and `/home/user/marscom-tutorials/.t/c8/mARScom-apps` (798c1df).
All paths below are relative to those two checkouts: `web/` = `.t/c8/mARScom-web/`, `apps/` = `.t/c8/mARScom-apps/`.
Read-only review. Nothing under `/home/user/marscom-tutorials` was changed.

## Rendered words and keys: old pin against C8

The rendered lessons in `tutorial/build/new-en` were built from Web cf58a29. I resolved every tag, slot, screen label, key, shown key and key label in the six records (`first-start`, `training`, `a`, `b`, `c`, `d`, row `new:en`) against C8's `lang/en/new/*.json` and `sheets/new/*.json`.
Result: **no difference**. Every quoted screen word and every key in T01 to T06 is the same in C8. A rebuild at C8 changes only the revision in the header comment.
What changed in C8 is behaviour the lessons do not quote: the station starts in radio silence at each start, the EMCON-off question, the TX indicator, the published-key notice in COMPOSE. Those are in the findings below.

Severity words: **wrong** (the lesson says something the code does not do), **incomplete** (true in one case, not in others the operator will meet), **missing-instruction** (the code can refuse or fail here and the lesson does not say how to see it or recover), **minor**.

In proposed wording, `{{key}}`, `{{read:…}}` and `{key:table.action}` are placeholders. No proposal types a literal key.

---

## T01 Start a new box (walk first-start, 5 steps)

Steps checked and found correct in what they state: 4 of 5 (start, type-call, set-call, confirm-call). Screen, key, quoted words, "Enter in the field does the same", STATION opening by itself, and the last key going to MAIN all match (`web/src/screens/Setup.tsx:166,189-194`, `web/src/screens/Station.tsx:126-131`, `web/src/state/frame.ts:206-210`).

### T01-1 · step `done` · incomplete (EMCON)
- Lesson: "Press {{key}} when you have the fingerprint. The box shows **{{screen}}**."
- Code: every start of the core is in radio silence, a new installation included. `apps/appliance/src/emcon.h:1-3,36` ("on at each start of the program"), `apps/appliance/docs/api.md:2839-2843`. The status strip on MAIN then reads "radio silence ON (EMCON): station restarted": `web/src/frame/parts.tsx:356`, `web/lang/en/new/frame.json:561`. Nothing is sent until the operator turns it off (`apps/appliance/docs/api.md:2835-2837`).
- The lesson ends on MAIN and does not say that the new station is in radio silence.
- Proposed: add to step `done`: "The status strip shows that radio silence (EMCON) is on. A box turns radio silence on each time it starts. The box sends nothing while radio silence is on."

### T01-2 · step `set-call` · missing-instruction
- Lesson: "Press {{key}} to set the call sign. The box asks a question."
- Code: the form is checked first. If the call sign is not valid, no question opens. The help line reads "call sign not set: {field}: {problem}" and the problem shows under the field: `web/src/screens/Setup.tsx:132-141,196`, `web/lang/en/new/settings.json:561`. The core takes letters A-Z, digits and "-", at most 16, and not ALL: `apps/appliance/src/first_start.cpp:84-85`. With the core not connected the key is refused: "the core is down: nothing can be changed until it is back" (`web/src/frame/guards.ts:28`, `web/lang/en/new/frame.json:322`).
- Proposed: "If no question comes, read the help line. It starts with 'call sign not set' and gives the cause. Correct the call sign and press {{key}} again. The key placeholder stays."

### T01-3 · step `confirm-call` · missing-instruction
- Lesson: "If the call sign is right, press {{key}}."
- Code: only a keyboard y says yes. Any other key (Enter and Esc included) says no, and the help line reads "No: nothing was done": `web/src/confirm/protected.ts:42-52`, `web/src/confirm/controller.ts:950-956`, `web/lang/en/new/frame.json:164`. A y sooner than 0.3 s after the question shows is dropped: "that y came before the question: press y again" (`protected.ts:19,49`, `web/src/confirm/ConfirmPanel.tsx:48`). A click on Yes does nothing (`protected.ts:56-58`).
- The lesson does not say what to do when the call sign is wrong, or how to recover from a no.
- Proposed: "If the call sign is wrong, press {{key:confirm.no}}. The box changes nothing. Correct the call sign and set it again. Only the keyboard answers yes. If the box says that the answer came before the question, press the yes key again." (Use the `confirm.no` key placeholder; do not type the key.)

### T01-4 · step `confirm-call` · missing-instruction
- Lesson: "The box makes the keys of your station. It shows **{{screen}}**."
- Code: if the reply is lost while the core restarts, the help line reads "unknown: the core restarted before it answered; the title bar shows the call sign once it is set" (`web/src/screens/Setup.tsx:51-53`, `settings.json:572`). In that case `firstStart` is not recorded (`Setup.tsx:116-120`), so the box opens MAIN, not STATION (`web/src/state/frame.ts:210`). A refusal reads "call sign not set: {why}" (`Setup.tsx:55-57`).
- Proposed: "If the box shows the start screen and not **{{screen}}**, look at the title bar. If it shows your call sign, the call sign is set. Open This station from the start screen to read the fingerprint." (Key by placeholder for `screens.STATION`.)

### T01-5 · step `confirm-call` · missing-instruction
- Lesson: "Find the fingerprint."
- Code: the fingerprint cell shows "?" when neither `station_card` nor the setup reply gave one, and an error line "can't read this station's card: {err}" can show: `web/src/screens/Station.tsx:67-70,147,161`, `settings.json:584`.
- Proposed: "If the fingerprint shows a question mark, do not read it to the keymaster. Tell the station technician."

---

## T02 Practice with sample traffic (walk training, 7 steps)

Steps checked and found correct in what they state: 6 of 7 (start, station-setup, open-training, turn-on, turn-off, confirm-off). Layer badge words, the screen key working only in the Station layer, the one key for on and off, both questions and titles, the ON/OFF row, the TRAINING badge on every screen and the last help line all match (`web/src/frame/parts.tsx:79,90`, `web/src/screens.ts:66,137-139`, `web/src/screens/training/Training.tsx:50,68`, `web/src/screens/training/acts.ts:57-86`).

### T02-1 · step `confirm-on` · incomplete (training, EMCON, transmission)
- Lesson task line: "see that nothing goes on the air". Step text: "The title bar shows **{{read:training}}** on every screen while practice traffic is on."
- Code, three things the lesson does not say:
  1. In practice every send is refused. The question's own second line says so ("every send is refused", `settings.json:665`) and the traffic gate refuses any send while the core says training (`web/src/confirm/gate.ts:29,45`). The lesson has no step that shows a refused send, so the operator does not "see" it.
  2. The status strip's radio-silence item is the practice copy's while practice is on ("practice EMCON off" / "practice radio silence ON (EMCON)"), and the EMCON key acts on the practice copy only: `web/src/frame/parts.tsx:356`, `web/src/core/emcon.ts:15-18`, `settings.json:404-415`, `apps/appliance/docs/api.md:2873-2877`. It does not silence the real station.
  3. A draft or a question that is open is dropped when practice goes on or off (`settings.json:666,661`, `web/src/state/frame.ts:174-187`).
- Proposed: add to `confirm-on`: "While practice traffic is on, the box refuses each send. The radio-silence words on the status strip are for the practice copy only. They do not silence your station. To silence your station, turn practice traffic off first. A message that you write is dropped when practice traffic goes on or off."

### T02-2 · step `open-training` · missing-instruction
- Lesson: "The row reads **{{read:training-on}}**".
- Code: before the first read the screen shows "reading…"; no row yet. A core without practice shows "Practice traffic is not available from this core" and the on/off key is not offered at all (`web/src/screens/training/Training.tsx:46-52,62-64`, `settings.json:676`). A failed read shows "Practice traffic can't be read: {err}" (`settings.json:699`).
- Proposed: "If the row does not show, read the red line. Press {{key:training.reread}} to read again. If the box says that practice traffic is not available, stop this lesson and tell the station technician."

### T02-3 · steps `confirm-on` and `confirm-off` · missing-instruction
- Lesson: "Press {{key}}."
- Code: any key but y is a no: "No: nothing was done" (`web/src/confirm/controller.ts:956`). Refusals and failures say so on the help line: "Practice traffic is already on", "Practice traffic not turned on: {why}", "Practice traffic not turned on: the core still says Practice traffic is off", and after a lost reply "unknown: Practice traffic may have been turned on (…): the title bar shows TRAINING while it is on" (`web/src/screens/training/acts.ts:62-84`, `settings.json:655-674`).
- Proposed: "Look at the title bar. If it shows **{{read:training}}**, practice traffic is on. If it does not, practice traffic is off, and the help line says why. Press the key again to try again."

### T02-4 · step `confirm-off` · minor (missing-instruction)
- Lesson ends on TRAINING in the Station setup layer.
- Code: the same F-key goes back to the operate keys (`web/sheets/new/frame.json` `fkeys.layer-operate`, `web/src/state/frame.ts:236-250`). The screen letters used by T03 and T05 work only on the start screen (`web/src/keys.ts:113-118`).
- Proposed: add a last line: "Press {{key:fkeys.layer-operate}} to go back to the operate keys. The box shows the start screen."

---

## T03 Read a received message (walk a, 4 steps)

Steps checked and found correct in what they state: 3 of 4 (start, open-inbox, open-message). The Received panel title, the screen key, the help lines, the read key and "Opening a message marks it as read" match (`web/src/screens/Main.tsx:212`, `web/src/screens/msg/Inbox.tsx:102`, `web/src/screens/msg/View.tsx:44-46,200`).

### T03-1 · step `pick-row` · incomplete
- Lesson: "The box picks no row until you do."
- Code: true on the first visit only. The pick is kept in a module-level memory for the session (`web/src/screens/msg/Inbox.tsx:42`, `web/src/screens/msg/MsgList.tsx:146-155`), so on a later visit the row picked before is still picked. With no pick, the first press picks the first (newest) row, in either direction (`web/src/screens/msg/common.ts:19-23`).
- Proposed: "Press {{key}} to pick a row. The first time, no row is picked, and the first press picks the newest message. Later, the box keeps the row that you picked last."

### T03-2 · step `start` · missing-instruction
- Lesson: "It shows the newest messages, one line each."
- Code: the panel holds at most 8 messages from the in box, mixed with short messages (AMD) and modem decodes (`web/src/screens/Main.tsx:151`, `web/src/screens/main/panels.ts:195-232`). With none it reads "nothing yet, from the word log (AMD) or the in box" (`Main.tsx:213`, `web/lang/en/new/compose.json:275`).
- Proposed: "If the list says that there is nothing yet, no message came in. You can do this lesson with practice traffic (lesson T02)."

### T03-3 · step `open-inbox` · missing-instruction
- Code: the screen letter opens a screen only from the start screen (`web/src/keys.ts:113-118`). An empty list reads "no messages received"; a failed read shows "can't read Received: {error}"; a kept filter with no match reads "no message holds that: / and empty it to see all" (`web/src/screens/msg/Inbox.tsx:58,143-146`, `web/lang/en/new/msg.json:158-159,189`). While reading it shows "reading…".
- Proposed: "If the list says that no messages were received, there is nothing to read. If a red line says that the box cannot read the list, look at the right end of the status strip to see if the box is connected."

### T03-4 · step `open-message` · missing-instruction
- Code: the read key with no row picked does nothing but say "pick a message first: Up and Down move, a click selects" (`Inbox.tsx:94,102`, `msg.json:196`). A message that cannot be opened shows "no message {id}" or "can't open {id}: {error}" (`web/src/screens/msg/View.tsx:205`).
- Proposed: "If the help line says to pick a message first, pick a row and press {{key}} again."

---

## T04 Send a routine message to one station (walk b, 9 steps)

Steps checked and found correct in what they state: 5 of 9 (start, open-compose, type-to, type-subject, go-text). The compose F-key, the help line, the cursor starting in To (`web/src/screens/Compose.tsx:321-325`), Tab as an unsheeted key between fields, the send key and the date-time group row (`Compose.tsx:978`, in view without opening "more") match.

### T04-1 · step `send` · wrong
- Lesson: "The box asks: **{{read:confirm}}**" which renders as "The box asks: Queue on the station's outbox as audio (WAV); the radio is not keyed."
- Code: the question is "Send it?" (`web/src/screens/Compose.tsx:573`, `web/src/screens/msg/text.ts:7`, `web/lang/en/new/msg.json:337`). The quoted words are the first *line* above the question, and only when the core's route is the gale-tx WAV route (`web/src/confirm/gate.ts:65-66`, `Compose.tsx:565-566`). On the station controller's route that line is instead "On your y the station sends it over STANAG 5066 SIS and the keying service keys the radio (radio silence (EMCON) and your approvals still apply). Nothing is keyed before the y." (`gate.ts:67`, `web/lang/en/new/frame.json:256`); on loopback "Loopback practice; nothing goes on the air." (`gate.ts:68`).
- The walk reads one tag (`gate.wav-queued`) as "confirm". It should read `send-question` for the question, and the route line should not be quoted as a fixed fact.
- Proposed: "Press {{key}} to send. The box shows what it will do and asks: **{{read:send-question}}** Read the lines above the question. They say how the message goes on this station and on which channel." (Walk change: read tag `send-question`; drop `gate.wav-queued`, or read it as a line that depends on the station.)

### T04-2 · steps `send` and `confirm-send` · wrong (radio transmission)
- Lesson: "…the radio is not keyed." then "Press {{key}}. … The message waits in the outbox."
- Code: the order is write, then question, then key.
  1. Before the question, `compose_send` runs and the form is emptied: `web/src/confirm/controller.ts:402-445` (comment at 37-43: "the write … no y"), `Compose.tsx:576-602`. The message is already in the outbox as "Waiting for the key" when the question shows. The panel says so: "Ready to send: {ids} (in Waiting to send (OUTBOX), waiting for your y; nothing is on the air yet)" (`frame.json:221`), "Keys {msg}: service …, on channel …" (`frame.json:155`), "Station ID: … Answer within {s} s." (`controller.ts:1022-1044`).
  2. The y is the key step. `key_confirm` goes to the core (`controller.ts:732`, `824`), and the core claims the burst and asks the keyer to key it (`apps/appliance/src/api_key.cpp:198-290`, `gk->key(h)` at 269; note at 288-289 "the message stays written until … keyed (sent) or refused (failed)"). The help line then reads "Queued {id} to {to}: it is in Waiting to send (OUTBOX). It goes when the transmitter keys it; Waiting to send (OUTBOX) shows it sent" (`controller.ts:749,852`, `frame.json:140`, `web/lang/en/new/compose.json:73`).
- So the yes answer is the operator's order to transmit. The lesson tells the operator the radio is not keyed and that the message only waits.
- C8 also shows a TX indicator in the title bar and on MAIN ("TX ORDER ON" / "TX ORDER OFF" / "TX ORDER ?"): `web/src/frame/parts.tsx:48-57,85`, `frame.json:630-636`.
- Proposed for `confirm-send`: "Your yes is the order to transmit. Press {{key}} only if the message must go now. The box then tells the transmitter to send the message. The help line says that the message goes when the transmitter keys it. Radio silence (EMCON) stops it."

### T04-3 · step `confirm-send` · missing-instruction (a no, a timeout)
- Code: a no (any key but y) does **not** remove the message. It was written before the question. The help line reads "No: not keyed; {id} stays ready in Waiting to send (OUTBOX), waiting for your y (ask for it again there, cancel it, or Send again)" (`web/src/confirm/controller.ts:950-957,920-922`, `frame.json:163,214`). The form is already empty (`Compose.tsx:594-600`). In OUTBOX the row reads "Waiting for the key" (`msg.json:223`); the cancel key stops it and the send-again key asks the y again (`web/src/screens/msg/Outbox.tsx:124-125`).
- The question has a time limit: the panel says "Answer within {s} s." (`controller.ts:1031`). A late y is refused: "not keyed: that y dialog has expired (gale-key's token lasts 120 s): open it again", and the message stays in OUTBOX (`controller.ts:824-828,995-999`).
- A lost connection closes the question: "connection lost, open it again; {id} stays ready in Waiting to send (OUTBOX)…" (`controller.ts:889-898`).
- Proposed: "If you answer no, or answer too late, the message is not sent. It is not deleted. It stays in Waiting to send (OUTBOX) and waits for your yes. To send it, open OUTBOX, pick it and press {key:msg-outbox.sendAgain}. To stop it, pick it and press {key:msg-outbox.cancel}."

### T04-4 · step `confirm-send` · incomplete
- Lesson: "The status strip shows **{{read:st-queued}}**" (renders "waiting 1").
- Code: the item counts queued plus written messages (`web/src/frame/parts.tsx:350`, help at `frame.json:627`). So it reads "waiting 1" already while the question is open, before the y; it counts every waiting message, not this one; and it falls again when the transmitter has keyed the message (state sent). After the y the thing to read is the help line (T04-2).
- Proposed: "While the question is open, the status strip counts the message as waiting. After your yes, read the help line. When the message is sent, the count goes down."

### T04-5 · lesson as a whole · incomplete (EMCON)
- Code: in C8 the station is in radio silence after every start (`apps/appliance/src/emcon.h:1-3`, `apps/appliance/docs/api.md:2839-2843`), and nothing is sent while it is on (`api.md:2835-2837`). OUTBOX then shows "Radio silence is on (EMCON): nothing goes until it is off." (`web/src/screens/msg/Outbox.tsx:140`, `msg.json:228`) and the strip "radio silence ON (EMCON): station restarted" (`parts.tsx:356`).
- A new operator who does T01 then T04 sends into radio silence. The lesson does not tell the operator to look at the strip first.
- Not determinable: whether, with radio silence on, the core still writes the message so that the question shows, or keeps it queued. The core's queue code is not in the checkout (`apps/appliance/src/core.cpp.in:726-739` holds only `@network` markers). Web's side is known: while the core reports the message `queued`, Web waits with no time limit and says "waiting for the core to write {ids}: the question comes once it is written" (`web/src/confirm/controller.ts:574-603`, `frame.json:220`).
- Proposed: add to step `start`: "Look at the status strip. If it shows that radio silence (EMCON) is on, the box sends nothing. Do not turn radio silence off unless net control says so."

### T04-6 · lesson as a whole · missing-instruction (training)
- Code: with practice traffic on, the send is refused before any question: "not sent: Practice traffic is on: nothing is queued for the air in Practice traffic" (`web/src/confirm/gate.ts:29`, `web/src/confirm/controller.ts:334-339`, `frame.json:262`). COMPOSE also shows a row "Practice traffic is on: this does not go on the air" (`Compose.tsx:1008`).
- T02 comes before T04; an operator who left practice on gets no question.
- Proposed: add to step `start`: "If the title bar shows TRAINING, practice traffic is on and the box refuses each send. Turn practice traffic off first (lesson T02)."

### T04-7 · step `go-subject` · incomplete
- Lesson: "Press {{key}} to go to the Subject box."
- Code: when the call in To is not in the Station book and more than one service can send, a "Service of {to}" pick appears between To and Subject (`web/src/screens/Compose.tsx:764-781`, field order in `web/sheets/new/compose.json` layout `compose-fields`: to, service, subject, text). The next-field key then goes to that pick, not to Subject. Without a pick the send is refused: "not sent: …: pick its service under To first" (`Compose.tsx:523-525`, `compose.json:92`).
- Proposed: "Press {{key}} to go to the Subject box. If the box shows a Service pick below To, the station is not in the Station book. Pick the service, then press {{key}} again."

### T04-8 · step `send` · missing-instruction (refusals before the question)
- Code: no question opens, and the help line starts with "not sent", when: the form is still loading (`Compose.tsx:513-515`, `compose.json:81`); To is not a valid address (`Compose.tsx:517-519`); To names stations of two services (522); the core's check finds an error, in which case the cursor moves to the field with the error and the error shows under it (`Compose.tsx:549-564`); the core is not connected ("not sent: the core is down, and nothing changes while it is down", `controller.ts:280-282`); the route is not one Web sends on (`gate.ts:32-33`); the keying service cannot be reached (`controller.ts:377-385`, `frame.json:161,175`); the keying service does not get the message ready (`controller.ts:448-453`, in which case the message stays in OUTBOX waiting for the y).
- Proposed: "If no question comes, read the help line. If it starts with 'not sent', it gives the cause. The cursor goes to the box that has the error. Correct it and press {{key}} again. If the help line says that the message stays in Waiting to send (OUTBOX), do not write it again. Open OUTBOX."

### T04-9 · step `type-text` · minor
- Lesson: "The urgency reads **{{read:f-prec}}** unless you change it." (renders "Routine")
- Code: the row and the pick read "Routine (PRECEDENCE R)" (`Compose.tsx:165`, `compose.json:417`). "Routine" is part of it. The default is the form's own (`Compose.tsx:347`: the template's default, else R), so a station whose usual template has another default shows another word.
- Proposed: "The urgency row starts with **{{read:f-prec}}** unless the form or you set another."

### T04-10 · any step · minor (missing-instruction; C8 additions)
- Leaving: the back key with text typed asks "Leave and drop what is typed?"; yes leaves and the message is not kept (`Compose.tsx:710-724`, `compose.json:67-68`).
- New in C8: COMPOSE can show "The key of this service is published. The message is not secret." (`Compose.tsx:1016`, `compose.json:78`). The lesson does not prepare the operator for it.
- Proposed: "If the box says that the key of the service is published, the message is not secret. Do not put secret text in it."

---

## T05 Check that a sent message arrived (walk c, 4 steps)

Steps checked and found correct in what they state: 2 of 4 (pick-row, open-message). The outbox key and help line, the "Arrived?" group with its three marks kept apart, the read key, and the "Arrived?" block with the "Station receipt (QSL)" line in MSG-VIEW match (`web/src/screens/msg/Outbox.tsx:93-96,121`, `web/src/screens/msg/View.tsx:408-412`).

### T05-1 · step `start` · incomplete
- Lesson: "Look at the status strip… It counts the receipts that came back."
- Code: the strip shows "receipted {n}" only when n is more than 0 (`web/src/frame/parts.tsx:220`). With no receipt there is no such word on the strip to find.
- Proposed: "Look at the status strip. When a receipt has come back, it shows the word 'receipted' and a count. With no receipt it does not show that word."

### T05-2 · step `open-outbox` · minor
- Lesson: "The last mark names the station you sent the message to."
- Code: the mark is "{by} at {when}": the station that sent the receipt, and the time (`web/src/screens/msg/rows.ts:158-163,192-194`, `msg.json:272`). Step `open-message` says it correctly ("the station that sent a receipt"). With no receipt the list shows a dash.
- Proposed: "The last mark names the station that sent a receipt, and the time."

### T05-3 · steps `open-outbox` and `open-message` · missing-instruction (what "not arrived" looks like, and what to do)
- Code: Frame ACK reads yes, no, or a dash for any other state (`rows.ts:181-184`). Station receipt reads a dash in the list (`rows.ts:192-194`) and "none yet" in MSG-VIEW (`View.tsx:412`, `msg.json:419`). A row with no frame ACK has state "No frame ACK", and picking it shows "went out and no frame ACK came back: it stays here until you send it again" (`Outbox.tsx:149`, `msg.json:217,222`). A row left by a no in T04 reads "Waiting for the key" (`msg.json:218,223`). The send-again key is offered on those rows; it asks first and it transmits (`Outbox.tsx:125`, sheet `msg-outbox.sendAgain`).
- The lesson shows where the marks are but not how to read "no" or what to do.
- Proposed: "A dash means that the box has no answer yet. 'no' under Frame ACK means that the message went out and the far station's equipment did not answer. 'none yet' on the receipt line means that the far operator sent no receipt. Pick the row and read the line above the list. It says what you can do. Do not send again unless net control says so: {key:msg-outbox.sendAgain} transmits."

### T05-4 · steps `open-outbox`, `pick-row`, `open-message` · missing-instruction
- Code: an empty list reads "nothing sent or waiting"; a failed read shows "can't read Waiting to send: {error}" (`Outbox.tsx:56,148,152`, `msg.json:230-231`). The pick is kept for the session, as in T03 (`Outbox.tsx:38`). The read key with no pick says "pick a message first: Up and Down move, a click selects" (`Outbox.tsx:111,121`). With radio silence on, the screen shows "Radio silence is on (EMCON): nothing goes until it is off." (`Outbox.tsx:140`). The screen letter works from the start screen only (`web/src/keys.ts:113-118`); T04 ends on COMPOSE, and step `start` does not say how to get to the start screen.
- Proposed: for `start`: "Press {{key:fkeys.main}} to go to the start screen." For `open-outbox`: "If the list says that nothing was sent or waits, send a message first (lesson T04). If the screen says that radio silence is on, your messages wait and no receipt can come."

---

## T06 See whether the station is linked (walk d, 2 steps)

Steps checked and found correct in what they state: 0 of 2. The quoted words ("no link", "Last call: none") are right; the claims around them are not.

### T06-1 · step `look-last-call` · wrong
- Lesson: "Look at the Call panel. It shows the last call, not the link now. … Do not use this line to see if the station is linked."
- Code: the Call panel's lines are `callRows`, which starts with `linkRows`: one line for each link that is up now ("ALE link up: {peer} ({role}) on {channel} ({service}) since {time}") and one for each call being placed ("ALE calling …"), then the last call (`web/src/screens/main/link.ts:42-52,76-92`, `web/src/screens/Main.tsx:119-122,162-164`, `web/lang/en/new/compose.json:206-214`). While a call is being placed, the last-call line is not shown at all (`link.ts:79`). So the panel does show the link now.
- Proposed: "Look at the Call panel. When the station is linked, the panel has a line that starts with 'ALE link up' and names the other station. When the station is calling, it has a line that starts with 'ALE calling'. The line **{{read:main-last-call}}** is about the last call that ended. That line does not tell you if the station is linked now."

### T06-2 · step `look-strip` · wrong
- Lesson: "It is the one place that tells you if the station is linked."
- Code: the strip's link item and the Call panel's "ALE link up" line both come from the same read, `ale_calls` (`web/src/frame/parts.tsx:318-334`, `web/src/screens/Main.tsx:162-164`). There are two places. The strip is the one that is on every screen.
- Proposed: "Look at the status strip. It is on every screen and it tells you if the station is linked. With no link it reads **{{read:st-link}}** With a link it reads 'linked' and the name of the other station."

### T06-3 · step `look-strip` · missing-instruction
- Code: before the first good read the item reads "link not read", never "no link"; when a later read fails, the last good answer stays on screen (`parts.tsx:318-334`, comment at 333; `frame.json:589`). The Call panel shows "Last call: {why}" when the read fails and "Last call: none (no ALE link control: {why})" when the station has no link control (`link.ts:77,91`, `compose.json:257,259`). The lesson gives only the "no link" case.
- Proposed: "If the strip reads 'link not read', the box does not know. Do not read that as 'no link'. Wait a few seconds and look again."
- Not determinable (as the walk already notes): whether the strip and the scanner's own state can disagree on a real station with a scanner running.

---

## Things checked that apply to every lesson

- **Answering a question.** Only a keyboard y is yes; every other key is no; a click is never yes; a y inside 0.3 s is dropped (`web/src/confirm/protected.ts:19,42-58`). T01, T02 and T04 each say "Press {{key}}" and none says what a no does. In T01 and T02 a no changes nothing. In T04 a no leaves the message in the outbox (T04-3). One shared sentence per lesson is enough.
- **One question at a time; core not connected.** A second ask is refused ("…: one question at a time: answer the one asked first"), and nothing that changes anything opens while the core is down (`web/src/confirm/controller.ts:276-283`). The right end of the status strip reads "NO CONNECTION" then (`web/src/frame/parts.tsx`, `frame.json:547`). No lesson says where to look.
- **Screen letters.** The letters that open INBOX, OUTBOX and TRAINING work only on the start screen (`web/src/keys.ts:113-118`); the F-keys work on any screen (`web/src/frame/guards.ts:47-60`). T03 and T05 start "on the start screen" but T04 and T02 end elsewhere and do not say how to get back.

## Counts by severity

| Lesson | wrong | incomplete | missing-instruction | minor | steps correct |
|---|---|---|---|---|---|
| T01 | 0 | 1 | 4 | 0 | 4 of 5 |
| T02 | 0 | 1 | 2 | 1 | 6 of 7 |
| T03 | 0 | 1 | 3 | 0 | 3 of 4 |
| T04 | 2 | 3 | 3 | 2 | 5 of 9 |
| T05 | 0 | 1 | 2 | 1 | 2 of 4 |
| T06 | 2 | 0 | 1 | 0 | 0 of 2 |
