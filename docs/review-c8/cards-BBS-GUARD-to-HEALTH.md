# Accuracy review, cards A (BBS-GUARD to HEALTH), against candidate 8

Code of record:
- W = .t/c8/mARScom-web (rev d42e1249)
- A = .t/c8/mARScom-apps/appliance (rev 798c1df3)
- Card text checked: .t/c8/mARScom-apps/guide/<ID>.page (the C8 rendered card).
- L = W/lang/en/new (screen strings).

Read-only review. Nothing under /home/user/marscom-tutorials was changed. Items already in
docs/card-corrections.md are not repeated.

Limits of this review (not determinable from the two checkouts):
- The network module (forwarding, delivery, nets, the EMCON queue) and the station controller
  (gale-key, steps, table of record) are not in either checkout. For them the only evidence is
  A/docs/api.md. Each such item is marked "not determinable in code".
- Proposed wording uses {key:table.action} placeholders. Where I was not sure of the action name in
  the key sheet, the action is named in words.

Severity counts: wrong 2, incomplete 17, missing-instruction 24, minor 17. Total 60.

## One line per card (statements checked / found correct)

| Card | Checked | Correct | Notes |
|---|---|---|---|
| BBS-GUARD | 2 | 2 | card gives no instructions |
| BBS-ROUTES | 6 | 5 | routing run itself not determinable in code |
| BBS-SETUP | 8 | 8 | |
| CALLS | 9 | 7 | |
| CAPTURES | 8 | 6 | |
| CHAT | 8 | 8 | |
| CISA-FOG | 4 | 4 | |
| CONFIRM | 8 | 8 | |
| DETAILS | 6 | 6 | |
| DUTY | 8 | 6 | |
| EMCON | 14 | 11 | 3 incomplete; queue after release not determinable in code |
| FIRST-RUN | 8 | 8 | |
| FKEYS | 9 | 9 | |
| FORMS | 6 | 6 | |
| GUIDE-ASK | 16 | 15 | |
| GUIDE | 9 | 9 | |
| GW-BOOK | 6 | 6 | "goes to every call it holds": api.md only |
| GW-CHANNELS | 17 | 17 | reload rules: api.md and screen strings only |
| GW-FORM-EDIT | 8 | 8 | |
| GW-SCHEDULE | 10 | 9 | check-in rules: api.md only |
| GW-STATION | 6 | 5 | |
| GW-STEPS | 18 | 16 | typed answers and 120 s: api.md only; 1 wrong on screen |
| HEALTH | 10 | 8 | "every few minutes" not determinable |

## EMCON: the three-way comparison

1. Tutorials source against the C8 card. At the end of this review
   tutorial/cards/en/EMCON.page has the same text as
   .t/c8/mARScom-apps/guide/EMCON.page. The only differences are the key placeholders
   ({key:confirm.yes}, {key:confirm.no}, {key:fkeys.emcon}) against the rendered y, n and F11.
   Earlier in this review the source lacked the paragraph "Each start of the station is in EMCON"
   and the long {key:fkeys.emcon} paragraph. Commit ed7bb0d ("take in Apps' four card changes")
   added them. Result: the source does not lag the C8 card now.
2. C8 card against C8 code. Verified true: on at every start (A/src/emcon.cpp:15-18, 36;
   A/docs/api.md:2833-2836); calls refused (A/src/api_ale.cpp:185, 287); steps that key and the ALE
   answer step refused (A/src/api_steps.cpp:37, 211-212, 295); send-now resends refused
   (A/src/api_server.cpp:1942-1943); the EMCON key turns it on at once and asks before off
   (W/src/App.tsx:318-332); the answer No keeps it on (A/src/api_station.cpp:219-241); it asks again
   when facts changed (A/src/emcon.cpp:39-44); automatic modes go off (A/docs/api.md:3878-3879);
   practice copy only in training (A/src/training.cpp:168-172). Three statements are incomplete:
   E1, E2, E3 below.

## Findings

### BBS-GUARD

- G1. missing-instruction. Card: (whole card; it states what the list is and gives no actions).
  Code: the screen adds, changes and removes entries, each with one question
  (W/src/screens/bbs/BbsGuard.tsx:85-88, 113). It refuses a call with -CM
  (L/bbs.json:195), a call already on the list (L/bbs.json:189), and a save when the list changed
  on another screen (L/bbs.json:28; W/src/screens/bbs/acts.ts:270-319). An empty list shows
  "none: this station delivers for its own call sign only" (L/bbs.json:193). An alias cannot stand
  for itself (A/src/bbs.cpp.in:488).
  Proposed: "Add, change or remove an entry. Each change asks one question. Type the call sign
  without -CM. If the screen says the list changed, it shows the new list: make your change again.
  With an empty list, this station delivers only for its own call sign."

### BBS-ROUTES

- R1. wrong. Card: "whether to compress". Code: the rule's compress choice is only noted. The
  screen says "yes (noted; sent uncompressed)" (L/bbs.json:100; W/src/screens/bbs/acts.ts:354).
  Proposed: "A rule can record that traffic is to be compressed. This release sends it
  uncompressed."
- R2. incomplete. Card: the list of what a rule holds. Code: a rule must name its service; a save
  without one is refused, "not saved: a routing rule needs its service" (L/bbs.json:105;
  A/src/bbs.cpp.in:569). A rule also has "Mark routed as processed" (L/bbs.json:574). A service with
  a published key takes only that key (A/src/bbs.cpp.in:577-580), and the screen warns "{key} is a
  published key. Mail sent with it is not secret." (L/bbs.json:213).
  Proposed: "Each rule belongs to one service. A rule can also mark routed traffic as processed.
  A published key gives no secrecy."
- R3. missing-instruction. Code: turning routing OFF happens at once, with no question; turning it
  ON asks (W/src/screens/bbs/BbsRoutes.tsx:197; W/src/screens/bbs/direct.ts doRoutingOff;
  W/src/screens/bbs/acts.ts:143-169).
  Proposed: "The routing action turns routing off at once. To turn it on, the station asks first."
- R4. missing-instruction. Code: the re-run action makes a dry run, shows how many held messages
  match, then asks "Route them?". "Each one routed may go on the air, on its rule's route, obeying
  radio silence (EMCON)." (L/bbs.json:75, 81-83; W/src/screens/bbs/acts.ts:390-421).
  Proposed: "Re-run counts the held messages the rules match and asks before it routes them. Routed
  messages can go on the air."
- R5. missing-instruction. Refusals not explained: "none of its ALE addresses is in the Station
  book (BOOK)" (L/bbs.json:235), "its ALE addresses are of two services" (L/bbs.json:230), "key
  {key}: not one of this station's cipher keys" (L/bbs.json:214), "the rules are not read: routing
  is not changed" (L/bbs.json:236).
  Proposed: "A rule's ALE addresses must be in the Station book and be of one service. Its key must
  be one of this station's keys."
- Not determinable in code: what a routing run sends and when (network module). The gate is in
  code: routed traffic keys only with machine mode on, routing on and EMCON off
  (A/src/bbs.cpp.in:757-759).

### BBS-SETUP

- S1. missing-instruction. Code: the change action on the Machine mode row, while it is ON, turns
  it OFF at once with no question (W/src/screens/bbs/BbsSetup.tsx:83). Turning it ON asks.
  Proposed: "Changing Answer by itself to off takes effect at once. Turning it on asks first."
- S2. missing-instruction. Code: the Purge action deletes messages processed or discarded more than
  N days ago, after a count and the question "Delete them?" with "This cannot be undone."
  (W/src/screens/bbs/BbsSetup.tsx:126, 155-159; L/bbs.json:56, 64, 571). Default 30 days
  (A/src/bbs.h:81). The card does not mention it.
  Proposed: "Purge deletes old processed and discarded messages. It counts them first and asks.
  A purge cannot be undone."
- S3. missing-instruction. Refusals not explained: "not saved: turning Answer by itself (MACHINE
  MODE) on and auto-QSL on are two standing grants; save one, then the other" (L/bbs.json:124;
  W/src/screens/bbs/acts.ts:89-92) and "not saved: changed elsewhere since this screen read them"
  (L/bbs.json:117).
  Proposed: "Turn on Answer by itself and automatic QSL in two separate saves. If the settings
  changed elsewhere, read them again and repeat your change."
- S4. incomplete. Card: "obeys EMCON". Code: under EMCON a machine answer is not queued for later.
  It is dropped with an Activity line "BBS: not answering ... EMCON is on"
  (A/src/bbs.cpp.in:759, 789, 796).
  Proposed: "Under EMCON the station does not answer a command, and it does not answer it later."
- S5. minor. Card: "Machine mode". Screen name: "Answer by itself (MACHINE MODE)" (L/bbs.json:124).
  Proposed: use the screen's name "Answer by itself".

### CALLS

- C1. incomplete. Card: "Your own address comes with the box (own_address.txt); it isn't typed
  here". Code: the own addresses are the station's file plus each service's identity file
  (A/src/station_view.cpp:729-745). A service's calls are typed on This station
  (W/src/screens/Station.tsx:139; A/docs/api.md:565-567).
  Proposed: "The station's own addresses are the box address and each service's call. Set a
  service's call on This station."
- C2. missing-instruction. Screen line: "no own address on this box (own_address.txt): a call to
  this station can't be told apart" (L/radio.json:52). Also "the calls can't be read: {why}"
  (L/radio.json:34).
  Proposed: "If the screen says there is no own address, it cannot mark calls to this station.
  Tell the station manager."
- C3. minor. Card: "Every ALE transmission". Code: the newest 200 words of the word log only
  (W/src/screens/radio/Calls.tsx:24, 64).
  Proposed: "The list is made from the newest 200 words heard."
- C4. minor. The kind "call (part heard)" is shown and not explained (L/radio.json:58;
  A/src/station_view.cpp:3136-3140).
  Proposed: "'call (part heard)' means only part of the call was decoded."

### CAPTURES

- P1. incomplete. Card: OPEN means still being written. Code: an open file is also one that was cut
  off; play is refused, "not played: it is still being written, or was cut off"
  (L/radio.json:101; W/src/screens/radio/Captures.tsx:197-222).
  Proposed: "OPEN means the recording is still being written, or it was cut off. It cannot be
  played."
- P2. missing-instruction. Code: only the newest 50 recordings are listed, "{total} recording(s),
  the newest {shown} shown." (W/src/screens/radio/Captures.tsx:36; L/radio.json:91). Play stops
  after 900 s (W/src/screens/radio/player.ts:23). The card names no stop action
  ({key:radio-CAPTURES.stop}).
  Proposed: "The list shows the newest 50 recordings. {key:radio-CAPTURES.stop} stops the sound.
  Play ends after 15 minutes."
- P3. minor. Triggers: the card's list lacks "voice" (L/radio.json:82, 105).
  Proposed: add "voice" to the trigger list.
- P4. minor (several cards: CAPTURES, BBS-SETUP, CHAT, FKEYS). Cards say In Box, Out Box and
  Activity. The screens are titled "Received (INBOX)", "Waiting to send (OUTBOX)" and "What
  happened (ACTIVITY)" (L/msg.json:162, 236, 25).
  Proposed: use the screen titles.
- P5. minor. The card says the play sentence twice. (Verified once in code; no second behaviour.)

### CHAT

- H1. missing-instruction. Screen refusal "Link to {to} is not set to plain." (L/compose.json:21;
  checked before and after the yes in W/src/screens/chat/acts.ts). The card does not say what to do.
  Where a link is set to plain was not traced: not determinable in this review.
  Proposed: "Chat goes only on a plain link. If the screen says the link is not set to plain, the
  line is not sent."
- H2. missing-instruction. In training the send is refused: "Practice traffic is on: nothing is
  queued for the air in Practice traffic" (L/frame.json:262; W/src/confirm/gate.ts:29). Also
  "Choose a service with a station address." (L/compose.json:28) and the address rule: up to 16
  letters, digits or -, never ALL (W/src/screens/chat/Chat.tsx:16).
  Proposed: "In practice a chat line is not sent. The address has at most 16 letters, digits or
  hyphens."

### CISA-FOG

- F1. minor. The card does not say how to close the document. Code: the back action closes it
  (W/src/screens/guide/Guide.tsx:359-362, 385).
  Proposed: "The back action closes the document and returns to the guide."

### CONFIRM

- N1. incomplete. Card: the no key answers No. Code: every key other than a valid yes answers No
  (W/src/confirm/protected.ts judgeKey, 112-123); a click on No and a right-click also answer No
  (W/src/confirm/ConfirmPanel.tsx).
  Proposed: "Only {key:confirm.yes} answers Yes. Every other key answers No."
- N2. missing-instruction. Messages not explained: "that y came before the question: press y again"
  (L/frame.json:201; a yes within 300 ms is ignored, W/src/confirm/protected.ts:89); "Answer within
  {s} s." (L/frame.json:138; 120 s, W/src/confirm/controller.ts:996-997); "question dropped: the
  screen changed while it was being asked" (L/frame.json:147); "one question at a time: answer the
  one asked first" (L/frame.json:179).
  Proposed: "Answer within the time shown. If the screen changes, the question is dropped and
  nothing is done: start again. If the station says the answer came too soon, press
  {key:confirm.yes} again."

### DETAILS

- D1. minor. The keys to the full Health, Calls and Stations screens work only in Station setup
  (W/src/screens/parity/Details.tsx:4, 36). In Operate the station answers "that key belongs to
  Station setup: press F8 first" (L/frame.json:324).
  Proposed: "The full screens are under Station setup. Go to Station setup first."

### DUTY

- U1. incomplete. Card: "press {key:duty.off} to leave a note". Code: this action ends the shift.
  The question is "Take {operator} off duty?"; the note is optional (L/compose.json:163;
  W/src/screens/duty/acts.ts).
  Proposed: "{key:duty.off} takes the operator off duty. You can add a note."
- U2. incomplete. The card does not say that each save asks a question: "Put {operator} on duty?",
  "Take {operator} off duty?", "Add this entry to the station log?" (L/compose.json:168, 163).
  Proposed: "Each save asks one question. Answer {key:confirm.yes} to write it."
- U3. missing-instruction. Refusals: "Use a channel designator in the station log." for text that
  looks like a frequency (L/compose.json:174; W/src/screens/duty/Duty.tsx:76-95); "An operator is
  already on duty." (L/compose.json:179); "There is no confirmed shift to end." (L/compose.json:178);
  "Duty changed or could not be checked. Review the current shift and try again."
  (L/compose.json:161); "Outcome unknown. Read the station log again." (L/compose.json:173). The log
  shows the latest 200 entries only (L/compose.json:153).
  Proposed: "Do not type a frequency: name the channel. Only one operator is on duty at a time. If
  the result is unknown, read the log again before you repeat the entry. The screen shows the
  latest 200 entries; Reports has earlier ones."
- U4. minor. Card: "operator name". Code: a sign or call of at most 20 characters
  (W/src/screens/duty/Duty.tsx:76-95).
  Proposed: "the operator's sign or call (at most 20 characters)".

### EMCON

- E1. incomplete. Card: "Messages stay queued and held ones stay held; nothing is lost." Code:
  under EMCON a machine-mode answer to a command is not queued; it is dropped with an Activity line
  (A/src/bbs.cpp.in:759, 789, 796). ACKs are not sent during EMCON; they wait and are shown in the
  release question (A/src/emcon.h:23-27; A/docs/api.md:2852-2858; L/settings.json:95).
  Proposed: "No message is lost. Answers the station would give by itself are not sent, and they
  are not sent later."
- E2. incomplete. Card: "After you turn it off, each message still needs your y". Code: the release
  question lists items that go without a further yes: waiting ACKs and orderwire answers, and held
  messages timed for a net (A/src/emcon.h:23-27; A/docs/api.md:2852-2858; L/settings.json:76, 89).
  Whether each queued operator message needs a new yes after release is not determinable in code
  (network module); A/docs/api.md:2817-2819 is the only source.
  Proposed: "Before EMCON goes off, the question shows what will go by itself: receipts that wait
  and messages timed for a net. Read it before you answer."
- E3. incomplete. Card: "{key:fkeys.emcon} turns radio silence on at once." True for that key
  (W/src/App.tsx:318-332). The EMCON row on Settings asks before it turns EMCON on
  (W/src/screens/settings/acts.ts:547-571). The card does not name that path.
  Proposed: "EMCON can also be set on Settings. There the station asks before each change."
- E4. minor. Card: "you must turn automatic modes on again". Also true after a restart: standing
  grants do not survive a start (A/docs/api.md:2833-2877). The card's start paragraph says
  "settings stay as they were", which a reader can take to include automatic modes.
  Proposed: "After a start, automatic modes are off. Turn them on again."

### FIRST-RUN

- T1. missing-instruction. Result line not explained: "unknown: the core restarted before it
  answered; the title bar shows the call sign once it is set" (L/settings.json:572). The call rule:
  letters, digits and -, at most 16, never ALL (A/src/first_start.cpp:70-85).
  Proposed: "If the result is unknown, wait. The title bar shows the call sign when it is set. A
  call sign has at most 16 letters, digits or hyphens."

### FKEYS

- K1. minor. The card names Pending, Search, Activity and routing rules. The key bar says "Needs
  action", "Find a message", "What happened" and "Pass traffic on" (W/sheets/new/frame.json, fkeys).
  Proposed: use the key bar's words.
- K2. minor. Not described: the keys for New message, Received, Waiting to send and Start; and that
  no function key works while a question is open (W/src/frame/guards.ts:47-60).
  Proposed: "While the station asks a question, the function keys do nothing. Answer first."

### FORMS

- O1. missing-instruction. Code: the put-back action removes a form that is not built in
  (L/bbs.json:378). A changed template "takes effect at once, for every member who fills it in here"
  (L/bbs.json:361). A changed form then counts as of unknown origin: "Type {form}, Enter, then y to
  run it." (L/bbs.json:387, 390). "not changed: the template is empty" is refused.
  Proposed: "A changed form takes effect at once for everyone at this station. After a change the
  station asks you to type the form's name before it runs. Put back restores a built-in form and
  removes one that is not built in."

### GW-FORM-EDIT

- M1. missing-instruction. Refusals: a traffic form in training (L/frame.json:262;
  W/src/confirm/gate.ts:29; W/src/screens/forms/gates.ts:326-343); "the form names stations of two
  services: send each service its own" and "{dest} is not in the Station book: pick the service to
  send in first" (W/src/screens/forms/FormEdit.tsx:116-142; L/bbs.json:280-325). The first press of
  the back action checks the form and leaves the field; the second goes back.
  Proposed: "A form that sends traffic is not sent in practice. All stations on one form must be of
  one service. The back action first leaves the field, then leaves the form."
- Not determinable: whether typed values are kept or a warning shows when you leave the form.

### GUIDE

- Q1. incomplete. The card lists the topics and does not say how to change topic. Code:
  {key:guide.topic-prev} and {key:guide.topic-next} (W/src/screens/guide/Guide.tsx:351-352).
  Proposed: "{key:guide.topic-prev} and {key:guide.topic-next} change the topic."
- Q2. missing-instruction. Not explained: See-also numbers 1 to 9 open a page
  (W/src/screens/guide/Guide.tsx:369); "(no guide page for {core} yet: the core gives its MAIN
  page)"; edit and put back work only in Station setup, and "A page with no built-in text is
  removed" (L/bbs.json:427; Guide.tsx:371-374); a page changed in training also changes outside
  practice (L/bbs.json:436).
  Proposed: "Press a number to open a See-also page. A page changed in practice is changed for the
  real station too. Put back removes a page that has no built-in text."

### GUIDE-ASK

- A1. missing-instruction. Card: "Help cannot be reached ... means the station has no network or
  the help is down. Try again later." Code: the same line shows after the core's wait ends (330 s by
  default) and for any bad reply (A/src/api_help.cpp:89, 114; A/src/help_ask.cpp:255-263). A
  different, red line shows for a station fault, for example "help-unit is not set: ..." or "not
  asked: the screen is too large" (A/src/api_help.cpp:83-84; A/src/help_ask.cpp:120;
  W/src/screens/guide/Guide.tsx:438). Trying again does not fix these.
  Proposed: "A red line that starts 'not asked' or names a setting is a station fault. Tell the
  station manager."
- A2. minor. Card: "What it sees". The core also sends the build id, the screen profile and the
  receivers (A/src/api_help.cpp:28-34, 50-63). A question is cut at 2000 bytes with no notice
  (A/src/help_ask.cpp:24, 140).
  Proposed: "Keep a question short. Text after about 2000 characters is not sent."
- Verified: last topic and wrap (Guide.tsx:351-352); waiting text (L/frame.json:275); choices 1 to 9
  (A/src/api_help.cpp:106); ask more and new conversation (L/frame.json:268; Guide.tsx:243-250);
  conversation not kept (state lives in the screen, Guide.tsx:170-173); marks and two back presses
  (L/frame.json:267); both quoted messages (L/frame.json:269, 273); screen text limits
  (W/src/frame/screen-snapshot.ts:29-67); training reads the real station
  (A/src/api_server.cpp:3067-3068 passes the real core).

### GW-BOOK

- B1. incomplete. The card does not say that this screen places ALE calls. Code:
  {key:book.ale-call} opens a channel pick, then asks "Place an ALE call to {to}?". "It keys the
  radio: the call, then the acknowledgment when it answers." (W/src/screens/settings/Book.tsx:269-292;
  L/settings.json:245-246). {key:book.end-link} ends the link: "The station keys its TWAS"
  (L/settings.json:255-259). Refused under EMCON, "EMCON is on: no ALE call is placed until it is
  off; nothing sent" (A/src/api_ale.cpp:185, 287), and in training, "training: no ALE call is placed
  in practice" (A/src/api_ale.h:55; A/src/api_server.cpp:3074).
  Proposed: "{key:book.ale-call} places an ALE call to the picked station. You pick the channel,
  then the station asks. A yes keys the radio. {key:book.end-link} ends the link; this keys the
  radio too. No call is placed under EMCON or in practice."
- B2. missing-instruction. Not explained: add, change and remove each ask one question; an entry
  moved to another service must be typed by name first (W/src/screens/settings/acts.ts:263-274);
  {key:book.add-heard} turns "Add calls heard to the book" on or off, default off
  (A/src/settings.cpp:158; L/settings.json:280-281); refusals "not saved: {name} is in the book
  already" (L/settings.json:327), "not imported: type or paste the CSV first" (L/settings.json:326),
  "ALE call to {to}: not placed: {name} has no service; pick one" (L/settings.json:247), "no ALE call
  placed here is up: nothing to end" (L/settings.json:329). Import adds or replaces entries and
  lists refused lines (L/settings.json:113-119).
  Proposed: "Each change asks one question. To move an entry to another service, type its name when
  asked. Import adds entries and replaces entries with the same name. The station can add the
  stations it hears to the book; this is off until you turn it on."
- Verified from A/docs/api.md only: a name resolves to its calls (1130); crossing refused (608).

### GW-CHANNELS

- L1. missing-instruction. The card names only the reload action. Not explained: add, change and
  remove each ask one question; for a new channel you type the designator, then answer yes
  (W/src/screens/channels/Channels.tsx:5-6, 172-186); the reload asks "Reload it?"
  (L/settings.json:160). Refusals: "designator: 1 to 12 letters, digits or -, with a letter"
  (L/frame.json:359); "{name} is in the plan already" (L/settings.json:361); "service: pick the
  service this channel belongs to" (362); "use: up to 40 letters and digits" (365); "{name} is in
  the table of record and not in the core's plan yet: r reloads it" (374).
  Proposed: "Add, change and remove each ask one question. For a new channel, type its designator
  when asked. A designator has 1 to 12 letters, digits or hyphens, with at least one letter. Each
  channel needs a service."
- L2. minor. After you change the label or use of a table channel, its Source reads "table of
  record, edited by hand" (L/settings.json:380; A/docs/api.md:1409-1412). Not explained.
  Proposed: "A table channel you change shows 'edited by hand'."
- Verified in code: columns (Channels.tsx:109-118); source and record lines (65-83); remove refused
  for a table channel (169); service change refused (136); "not known" (L/settings.json:384); W1C2
  naming (W/src/core/scanner.ts:69, 87); training refusal (A/src/api_server.cpp:3092). Reload
  refusal reasons, "kept, and named" and "a port it leaves out is 1": A/docs/api.md:1373-1398 only
  (station controller not in the checkouts).

### GW-SCHEDULE

- J1. incomplete. Card: "While it is open, a station heard on that channel is checked in by
  itself." A/docs/api.md:1193-1201: this holds for a net that names a channel. A net with no channel
  takes stations only while it is the one net open. A station that checked out is not put back by
  radio. Not determinable in code (network module).
  Proposed: "A net with no channel checks stations in by itself only while it is the one net open.
  A station that checked out is not checked in again by itself."
- J2. missing-instruction. Field rules not explained: minutes 5 to 1440, 60 when empty
  (W/src/screens/settings/Schedule.tsx:94-96; L/settings.json:464); start as HHMM in UTC (470); the
  channel is a designator, never a frequency (463); the note takes no frequency (468); "not saved:
  {name} is in the schedule already" (472). A new net starts as "by hand" (Schedule.tsx:144). Each
  save and remove asks one question; "A net already open stays open." (L/settings.json:192). The
  fields Exercise and Note are not named on the card.
  Proposed: "A net runs 5 to 1440 minutes. Type the start as four digits in UTC. Do not type a
  frequency in any field. A new net opens by hand until you change it. A change does not close a net
  that is open."
- J3. minor. Card: "By itself", "By hand", "due". Screen: field "Opens" with "by itself" and "by
  hand"; state "DUE: not opened" (L/settings.json:433-434, 458, 476).
  Proposed: use the screen's words.
- Verified in code: day words (W/src/core/records.ts:41-59); automatic opening
  (A/src/ops.cpp.in:659); Now column (Schedule.tsx:48-55).

### GW-STATION

- X1. incomplete. Card: "Your station's call and fingerprint, and the card that carries them."
  Code: the screen never shows the card (W/src/screens/Station.tsx:1-4). It also lists the station
  settings (call sign, modem mode, cipher), each changed with its own question, the call sign typed
  (Station.tsx:98-118), and the keying file's values (37-48). The card names none of these.
  Proposed: "The screen shows the call and the fingerprint. It does not show the card. It also
  lists this station's settings. To change the call sign, type it when asked."
- X2. missing-instruction. A service with no call shows "none: LISTEN ONLY" (L/settings.json:606).
  A send in that service is refused: "the S service has no address of its own"
  (A/docs/api.md:572-575). A file fault shows "{name} identity file: {error}" (L/settings.json:403).
  A locked row answers "{label} is locked: {why}" (L/settings.json:328).
  Proposed: "LISTEN ONLY means the service has no call. The station cannot send in that service
  until you set one with {key:station.service-call}."
- Verified: service calls set here (Station.tsx:139; A/src/station_view.cpp:3685); training checks
  only (A/src/api_server.cpp:3082); fingerprint hint (L/settings.json:585).

### GW-STEPS

- W1. wrong (on this screen). Card: "A wrong answer is refused: nothing is keyed or written, and the
  step must be opened again." Code: the screen checks the typed answer itself. A wrong answer
  flashes "not what is asked for: type it exactly, then Enter" and the question stays open, so you
  can type again (W/src/confirm/protected.ts:77-86; L/frame.json:171). The core's "step is spent"
  rule (A/src/api_steps.cpp:303-307) is reached only by a caller that skips the screen.
  Proposed: "If you type a wrong answer, the screen says so and waits. Type the answer exactly,
  within the question's time."
- W2. incomplete. The card does not mention the round-trip test on this screen. Code:
  {key:steps.run-test} asks "Start the round-trip test? It keys both radios into their dummy
  loads." (L/settings.json:429; W/src/screens/steps/Steps.tsx:41-46, 180). It does not start when
  the dummy load is not confirmed (L/settings.json:416), when one runs already (417), or in training
  (418; A/docs/api.md:281-284).
  Proposed: "{key:steps.run-test} starts the round-trip test after one question. It keys both
  radios into their dummy loads. Confirm the dummy load on this screen first. It does not run in
  practice."
- W3. incomplete. Card: "holds until you clear it". The card does not say how, or what clearing
  does. Code: {key:steps.clear} asks with its own typed answer (W/src/screens/steps/Steps.tsx:21-25).
  After a clear "The bench key and the round-trip test are refused until the dummy load is confirmed
  again. On-air keying does not need this approval" (L/settings.json:646). On a radio that keys
  itself the clear "closes the 857Draws unit's transmit gate ... the unit keys nothing"
  (L/settings.json:647).
  Proposed: "{key:steps.clear} clears the dummy-load step. Type the answer it asks for. After a
  clear, the bench key and the round-trip test are refused. On a radio that keys itself, nothing
  keys until you confirm the dummy load again."
- W4. missing-instruction. Not explained: {key:steps.service} picks the service for steps that key
  (L/settings.json:631, 642); "this station sends in no service, so no step that keys can be made"
  (639); "no service of this station lists ALE answers (ale) in its table" (637); rows marked "for
  bench work only" once the station is on air (623, 625).
  Proposed: "{key:steps.service} picks the service a keying step is made in. After the first key on
  air, the dummy-load and bench rows are for bench work only."
- Verified in code: EMCON refusals (A/src/api_steps.cpp:37, 211-212, 295-298); training
  (A/src/api_server.cpp:3070; L/settings.json:643); held line (L/settings.json:621); cancel on any
  other close (W/src/confirm/controller.ts:903-906). From A/docs/api.md only (controller not in the
  checkouts): typed answers (3958-3965), 5 s tone (4013), 120 s life (4030).

### HEALTH

- Y1. incomplete. Card: "whether it decodes on the engine or here". Code: the "decoded here"
  readouts show only when the engineering readouts setting is on
  (W/src/screens/radio/Health.tsx:111-112, 121; L/radio.json:269).
  Proposed: "With engineering readouts on, the screen also shows how much was decoded here."
- Y2. missing-instruction. Marks not explained: "(STALE: over 15 min)" on the health check
  (L/radio.json:281; A/src/station_view.cpp:50), "(STALE: over 60 s)" on the engine (271), "NOT
  CONNECTED to the radio" (268), "the GPS receiver is NOT CONNECTED" (272), "no scanner socket"
  (314), "the station health can't be read: {why}" (129).
  Proposed: "STALE means the reading is old: the part did not report in time. NOT CONNECTED means
  the part does not answer. Tell the station manager."
- Y3. minor. Card: "checks itself every few minutes". Not determinable: the code only marks the
  check stale after 15 minutes (A/src/station_view.cpp:50). Clock limit of 8 hours verified
  (A/src/station_view.cpp:48, 1146).
  Proposed: "A health check older than 15 minutes is marked STALE."
- Y4. minor. With more than one radio the Radio row is a "Radios" table (L/radio.json:134). Not
  mentioned.
