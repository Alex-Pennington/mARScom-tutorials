# Cards batch A (BBS-GUARD to HEALTH): review findings applied

Source of findings: docs/review-c8/cards-BBS-GUARD-to-HEALTH.md. Verified against candidate 10:
W = .t/src/mARScom-web, L = W/lang/en/new, A = .t/src/mARScom-apps/appliance.
Both `tutorial/cards/en/<ID>.page` and `tutorial/cards/ste/<ID>.page` changed for every card below.
Nothing committed. STE `; EN_SHA256` first lines untouched (need restamp).
`generate-cards` ran clean (rc 0, no errors); no generated line of these cards exceeds 78 columns.

## EXCEPTION CANDIDATES

None. No card in this batch had text that could lead an operator to cause a transmission or lose a
message without the screen asking first. Nearest cases (all behind a question, so not exceptions):
DUTY said the off-duty key "leaves a note" (it ends the shift); FORMS and GUIDE did not say Put back
removes a form/page that is not built in; GW-STATION said the screen shows the card (it never does).

## Changed

| Card | What was added | Finding | Candidate 10 evidence |
|---|---|---|---|
| BBS-GUARD | Add/change/remove/tab keys, one question each; no -CM; duplicate refused; "list changed" shows new list, redo; empty list = own call only | G1 | W/src/screens/bbs/BbsGuard.tsx:87-88, 113-116; W/src/screens/bbs/acts.ts:269-287; L/bbs.json:28, 189, 193, 195 |
| CALLS | Own addresses = box address plus each service's call; service call set on This station | C1 | A/src/station_view.cpp:726-745; W/src/screens/Station.tsx:139 |
| CALLS | "No own address" line: calls to this station cannot be marked; tell station manager | C2 | L/radio.json:52 |
| CAPTURES | Open = still written or cut off; cannot be played | P1 | L/radio.json:83, 101; W/src/screens/radio/Captures.tsx:196 |
| CAPTURES | Stop key; play at most 15 minutes; newest 50 listed (also rewrapped the over-long play line) | P2 | W/src/screens/radio/Captures.tsx:36, 175, 206, 222; W/src/screens/radio/player.ts:23; L/radio.json:91 |
| CHAT | Not-plain link: line is not sent | H1 | L/compose.json:21; W/src/screens/chat/acts.ts:8-23 |
| CHAT | In training a chat line is not sent; destination max 16 letters/digits/hyphens, not ALL | H2 | W/src/screens/chat/acts.ts:16 (gate traffic); W/src/confirm/gate.ts:29, 43-48; W/src/confirm/controller.ts:242-246, 335-338; L/frame.json:262; W/src/screens/chat/Chat.tsx:16, 53 |
| CONFIRM | Only the yes key answers Yes; any other letter or digit key answers No | N1 | W/src/confirm/protected.ts:41-52 (judgeKey) |
| CONFIRM | Answer within shown time; screen change drops the question; "came before the question" press yes again; one question at a time | N2 | L/frame.json:138, 147, 179, 201; W/src/confirm/ConfirmPanel.tsx:48; W/src/confirm/controller.ts:212-213, 1031 |
| DUTY | Off-duty key takes operator off duty; note optional | U1 | L/compose.json:131, 163-164; W/src/screens/duty/Duty.tsx:91 |
| DUTY | Each save asks one question | U2 | L/compose.json:138, 163, 168; W/src/screens/duty/acts.ts:17-52 |
| DUTY | No frequency (use designator); one operator at a time; unknown result: read log again; latest 200 entries, Reports for earlier | U3 | L/compose.json:153, 173, 174, 179; W/src/screens/duty/Duty.tsx:83-86 |
| FIRST-RUN | Call rule (16 letters/digits/hyphens, not ALL); unknown result: wait, title bar shows the call | T1 | A/src/first_start.cpp:67, 86-87; L/settings.json:572 |
| FORMS | Changed template takes effect at once for everyone here; changed form needs its ID typed; Put back key restores or removes a not-built-in form, asks first | O1 | L/bbs.json:361, 378, 387, 390; W/src/screens/forms/gates.ts:309, 322-331, 389, 405; W/sheets/new/bbs.json:250-254 |
| GW-FORM-EDIT | One service per form; traffic form refused in training; first Back checks and leaves field, second goes back | M1 | W/src/screens/forms/FormEdit.tsx:121; L/bbs.json:287; W/src/screens/forms/gates.ts:343-345 (gate traffic) with W/src/confirm/gate.ts:29; W/sheets/new/bbs.json:195-196 |
| GUIDE | Topic prev/next keys change the topic | Q1 | W/src/screens/guide/Guide.tsx:351-352 |
| GUIDE | Number opens a See also page; Put back removes a page with no built-in text; a page changed in training changes the real station | Q2 | W/src/screens/guide/Guide.tsx:369; W/sheets/new/bbs.json (guide.related); L/bbs.json:427, 436; W/src/screens/guide/acts.ts:34, 91 |
| GUIDE-ASK | Error line starting "not asked" or naming a setting is a station fault; retry does not help; tell station manager | A1 | A/src/api_help.cpp:84, 106, 111; A/src/help_ask.cpp:120; W/src/screens/guide/Guide.tsx:438 |
| GW-CHANNELS | Add/change/remove keys, one question each; new channel: type designator; designator rule; service needed; duplicate refused; reload asks one question (also rewrapped two over-long existing lines) | L1 | W/src/screens/channels/Channels.tsx:4-6, 130-140, 192-195; W/src/screens/settings/acts.ts:173-181; L/frame.json:359; L/settings.json:160, 361, 362 |
| GW-SCHEDULE | Add/change/remove keys, one question each; 5 to 1440 minutes (60 if empty); start HHMM UTC; designator not frequency, none in note; new net opens by hand; removing does not close an open net | J2 | W/src/screens/settings/Schedule.tsx:92-96, 98-99, 105-107, 138, 144-146; W/src/screens/settings/acts.ts:128-155; L/settings.json:192, 463, 464, 468, 470 |
| GW-STATION | Screen does not show the card; lists settings, change key, own question each, call sign typed; locked setting says why | X1 | W/src/screens/Station.tsx:1-9, 97-118, 138; L/settings.json:328 |
| GW-STATION | LISTEN ONLY = service has no call, never keys in it; set with service-call key | X2 | L/settings.json:102, 606; W/src/screens/Station.tsx:139, 159; A/src/api_server.cpp:416-417 |
| HEALTH | "decodes on the engine or here" shown only with engineering readouts on | Y1 | W/src/screens/radio/Health.tsx:111-112, 121; L/radio.json:269, 342 |
| HEALTH | STALE and NOT CONNECTED explained; tell station manager | Y2 | L/radio.json:268, 271, 272, 281; A/src/station_view.cpp:50-51, 1250 |

Findings applied: 24 (G1, C1, C2, P1, P2, H1, H2, N1, N2, U1, U2, U3, T1, O1, M1, Q1, Q2, A1, L1, J2,
X1, X2, Y1, Y2). Cards changed: 15.

Wording notes (deviations from "Proposed:" after checking the code):
- CONFIRM N1: "Any other letter or digit key answers No", not "every other key": judgeKey ignores
  Tab, modifiers and Ctrl/Alt/Meta chords (protected.ts:43-45).
- CONFIRM N2: "If the question shows a time": the time shows only where the core gives expires_s
  (controller.ts:1031).
- GUIDE-ASK A1: "An error line", not "A red line": the colour is a theme class (css.errorText).
- HEALTH Y1: the engine/here statement was moved under the engineering condition, since the
  scanner-log line that says it is engineering-only (Health.tsx:121).
- GW-SCHEDULE J2: "does not close an open net" is stated for remove only; the line is shown on the
  remove question only (settings/acts.ts:155), not on a change.
- GW-SCHEDULE J2: frequency ban stated for the channel and the note only (the two checked fields).

## Not applied

| Finding | Reason |
|---|---|
| GW-SCHEDULE J1 | api.md only; review marks it "not determinable in code (network module)"; no check-in code in A/src |
| BBS-GUARD G1, part "an alias cannot stand for itself" | left out to keep the addition short (confirmed A/src/bbs.cpp.in:488) |
| CHAT H1, part "where a link is set to plain" | review marks it not determinable |
| GW-FORM-EDIT M1, part "{dest} is not in the Station book: pick the service" | left out: the card already says "Select a service if the form asks for one" |
| GW-FORM-EDIT "typed values kept / warning on leave" | review marks it not determinable |
| GW-CHANNELS L1, parts "use: up to 40" and "in the table of record ... r reloads it" | left out to keep the addition short (both confirmed at L/settings.json:365, 374-375) |
| GW-STATION X2, part "identity file: {error}" | left out to keep the addition short (confirmed L/settings.json:403) |
| HEALTH Y2, parts "no scanner socket", "health can't be read" | left out to keep the addition short |
| C3, C4, P3, P4, P5, F1 (CISA-FOG), D1 (DETAILS), U4, K1, K2 (FKEYS), A2, L2, J3, Y3, Y4 | minor |
| R1 (BBS-ROUTES, the only "wrong" outside GW-STEPS) and all BBS-SETUP, GW-BOOK, GW-STEPS, BBS-ROUTES, EMCON findings | excluded cards (already handled) |

Cards with no change: CISA-FOG, DETAILS, FKEYS (minor findings only).
