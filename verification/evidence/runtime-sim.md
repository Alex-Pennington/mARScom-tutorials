# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2)

Written by `verification/runtime_sim.sh`. Do not edit by hand: the script rebuilds the cores and the Web client from
the pinned sources in a disposable folder, runs the cases and rewrites this file.

## What ran

| Part | Revision | How |
|---|---|---|
| Web (gale-web) | c791693434a0 | copy, `npm ci`, `npm run build`, Playwright Chromium, node v20.20.2 |
| Apps core (pin) | e352b6995d94 | copy, `generate-cards`, `assemble.py` with Network 7fc4008890a1 and the pinned Contracts, cmake Release, target appliance-core |
| STE core (second configuration) | 38081e6c09e4 | phoenix_nest_mars codex/tutorials-core-ste-sync3, copy of src/appliance-core, core code unchanged, `generate-cards` over guide/, cmake Release |

Both cores run as a zero-airtime loopback pair (no link, no radio, no station). The Web client is the production build
(`npm run build`) served by the core's own web port and driven by headless Chromium. Each case asks the core on its line API
and then presses `?` on the screen in the Web client. A check passes only when the Web client's drawn text equals the reply's
`lines` joined by newlines, which is how the Web pin's own real-core spec compares them.

## Configurations

- **pin**: the Apps core at the pin, cards from `generate-cards`. Cases a and b are shown. Case c cannot be shown at this pin: the core has no language selection (citations below). The case shows what the pin does when STE is asked for.
- **ste (second configuration)**: the STE-aware core from phoenix_nest_mars `codex/tutorials-core-ste-sync3`, a read-only copy built unmodified, with the same cards written over its `guide/` by `generate-cards`. In this copy the Out Box's STE card is deleted so that one screen has no STE page. This is not the Apps pin. It shows how the cards behave in a core that selects a language.

## Source lines

- Apps pin, override lookup: a page written on the box wins over the built-in page: `mARScom-apps appliance/src/guide.cpp:407`
- Apps pin, `guide_page_put` writes DB_DIR/CALL.guide/<ID>.page: `mARScom-apps appliance/src/guide.cpp:206 and appliance/src/api_guide.cpp:30`
- Apps pin, a page is marked edited when it differs from the built-in text: `mARScom-apps appliance/src/guide.cpp:190`
- Apps pin, built-in pages are the top-level guide/*.page only (no language folder): `mARScom-apps appliance/CMakeLists.txt:29 and assemble.py:23`
- Apps pin, no language selection: matches of 'lang' in guide.cpp, guide.h and api_guide.cpp: `mARScom-apps appliance/src/guide.cpp, guide.h, api_guide.cpp: 0 matches`
- STE core, the request's language or the screen-profile row selects STE: `phoenix_nest_mars@38081e6 src/appliance-core/src/guide.cpp:386`
- STE core, English is shown (fallback) unless the STE page's EN_SHA256 equals the English page's SHA-256: `phoenix_nest_mars@38081e6 src/appliance-core/src/guide.cpp:204 and src/appliance-core/src/guide.cpp:218`
- STE core, the reply's `language`, `fallback` and `stale` fields: `phoenix_nest_mars@38081e6 src/appliance-core/src/guide.cpp:390`
- STE core, guide/ste/*.page is embedded: `phoenix_nest_mars@38081e6 src/appliance-core/CMakeLists.txt:29`
- Web pin, `?` sends `guide_help {screen, type?}` and no language: `mARScom-web src/core/api.ts:271`
- Web pin, Guide draws the reply's `lines`: `mARScom-web src/screens/guide/Guide.tsx:62`

## Limits of this run

- The override is written with `guide_page_put` on the line API. Web's own editor for the same call (Station layer, `E`) is `mARScom-web src/screens/guide/acts.ts:67`; it is not driven here.
- Web's `?` sends no language. Under STE the core chooses from its `screen-profile` row, which the script sets with `settings_set` on the disposable core before the page loads. The pin's Web does not send the request field `language` that the STE core also reads.
- The Web README asks for Node 24 and npm 11. This run used the Node and npm named in the table at the top and the build and the check of offline files passed.
- `tutorial/sources.json` holds no Network pin. The build used the Network revision in the table, the suite pin; Apps' README names its ancestor `666586f`. The guide pages do not depend on Network.

## Results

| Case | Configuration | Result |
|---|---|---|
| pin-a: an embedded page: ? on the In Box | pin | pass |
| pin-b: a locally overridden page: guide_page_put, then ? on the In Box | pin | pass |
| pin-c: a fallback page: NOT SHOWN AT THE PIN (the core has no language selection); English only | pin | pass |
| ste-a: an embedded page: ? on the In Box | ste | pass |
| ste-b: a locally overridden page: guide_page_put, then ? on the In Box | ste | pass |
| ste-c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served | ste | pass |
| ste-c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is absent from this disposable copy) | ste | pass |
| ste-c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's EN_SHA256 is not the English's) | ste | pass |
| ste-c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste | ste | pass |

## pin-a: an embedded page: ? on the In Box

Configuration: pin.

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "Enter open  k QSL  x processed  e export  M D P filters  ? guide",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<35 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column says no content check: nothing compared it with
what was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (receipt sent), PROC (processed),
DISC (discarded), DELIV (delivered on to its addressee).

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Keys:
  Enter  Opens the message.
  k      QSL it: tells the sender you have it.
  x      Marks it processed: you have acted on it.
  e      Exports it to the export folder.
  M      Shows only messages for this station.
  D      Hides delivered messages.
  P      Shows processed messages too.
  /      Filters the list as you type.

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k sends the QSL and the state becomes QSL. When you
have done what it asks, x marks it processed and it leaves the default
view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: found, origin 'built in'
- pass: title and text are the card tutorial/cards/en/MSG-INBOX.page, as generate-cards wrote it into the build
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## pin-b: a locally overridden page: guide_page_put, then ? on the In Box

Configuration: pin.

Request:

```
{"cmd": "guide_page_put", "text": "PAGE MSG-INBOX\nTITLE In Box, written on this box\nKIND screen\nSCREENS MSG-INBOX\nHELP Enter open  ? guide\nBEGIN_TEXT\nThis page was written on this box. It answers ? on the In Box ahead of the\nbuilt-in page, until it is reset.\nEND\n"}
```

Reply:

```
{
 "ok": true,
 "id": "MSG-INBOX",
 "result": "replaced",
 "store_mode": "real"
}
```

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box, written on this box",
  "kind": "screen",
  "origin": "edited here",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "Enter open  ? guide",
  "see": [],
  "lines": "<5 lines, shown in full under 'Web draws'>"
 }
}
```

Request:

```
{"cmd": "guide_page_reset", "id": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "id": "MSG-INBOX",
 "reset": true,
 "store_mode": "real"
}
```

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "Enter open  k QSL  x processed  e export  M D P filters  ? guide",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<35 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box, written on this box
===========================

This page was written on this box. It answers ? on the In Box ahead of the
built-in page, until it is reset.
```

Checks:

- pass: guide_page_put accepted the page ('added' or 'replaced')
- pass: found, origin 'edited here', the written title and text
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines
- pass: guide_page_reset removes the local page and the built-in page answers again


## pin-c: a fallback page: NOT SHOWN AT THE PIN (the core has no language selection); English only

Configuration: pin.

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX", "language": "ste"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "Enter open  k QSL  x processed  e export  M D P filters  ? guide",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<35 lines, shown in full under 'Web draws'>"
 }
}
```

Request:

```
{"cmd": "settings_set", "key": "screen-profile", "value": "new:ste"}
```

Reply:

```
ok; then the Web client's own guide_help {screen} follows
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column says no content check: nothing compared it with
what was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (receipt sent), PROC (processed),
DISC (discarded), DELIV (delivered on to its addressee).

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Keys:
  Enter  Opens the message.
  k      QSL it: tells the sender you have it.
  x      Marks it processed: you have acted on it.
  e      Exports it to the export folder.
  M      Shows only messages for this station.
  D      Hides delivered messages.
  P      Shows processed messages too.
  /      Filters the list as you type.

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k sends the QSL and the state becomes QSL. When you
have done what it asks, x marks it processed and it leaves the default
view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: the reply names no language, fallback or stale field (the pin does not know them)
- pass: the page is the English card although STE was asked for twice (request field and screen-profile new:ste)
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## ste-a: an embedded page: ? on the In Box

Configuration: ste.

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<25 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column says no content check: nothing compared it with
what was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (receipt sent), PROC (processed),
DISC (discarded), DELIV (delivered on to its addressee).

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k sends the QSL and the state becomes QSL. When you
have done what it asks, x marks it processed and it leaves the default
view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: found, origin 'built in'
- pass: title and text are the card tutorial/cards/en/MSG-INBOX.page, as generate-cards wrote it into the build
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## ste-b: a locally overridden page: guide_page_put, then ? on the In Box

Configuration: ste.

Request:

```
{"cmd": "guide_page_put", "text": "PAGE MSG-INBOX\nTITLE In Box, written on this box\nKIND screen\nSCREENS MSG-INBOX\nHELP Enter open  ? guide\nBEGIN_TEXT\nThis page was written on this box. It answers ? on the In Box ahead of the\nbuilt-in page, until it is reset.\nEND\n"}
```

Reply:

```
{
 "ok": true,
 "id": "MSG-INBOX",
 "result": "replaced",
 "store_mode": "real"
}
```

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box, written on this box",
  "kind": "screen",
  "origin": "edited here",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "",
  "see": [],
  "lines": "<5 lines, shown in full under 'Web draws'>"
 }
}
```

Request:

```
{"cmd": "guide_page_reset", "id": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "id": "MSG-INBOX",
 "reset": true,
 "store_mode": "real"
}
```

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<25 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box, written on this box
===========================

This page was written on this box. It answers ? on the In Box ahead of the
built-in page, until it is reset.
```

Checks:

- pass: guide_page_put accepted the page ('added' or 'replaced')
- pass: found, origin 'edited here', the written title and text
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines
- pass: guide_page_reset removes the local page and the built-in page answers again


## ste-c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served

Configuration: ste.

Request:

```
{"cmd": "guide_help", "screen": "TUNER"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "TUNER",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "TUNER",
  "title": "The antenna tuner",
  "kind": "topic",
  "origin": "built in",
  "screens": [
   "TUNER"
  ],
  "help": "",
  "see": [
   "FORM-CHANNEL",
   "EMCON"
  ],
  "lines": "<39 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on TUNER (Guide page `TUNER`):

```
The antenna tuner
=================

The LDG tuner has two antenna ports, 1 and 2. On the CHANNEL form, each
channel specifies a receive port (RX antenna) and a transmit port (TX
antenna). If you specify no ports, the channel uses port 1 for both.

You can use one port for both functions. You can also receive on a quiet
antenna and transmit on the other antenna.

The tuner never switches ports with RF on. When you change channels, the
tuner selects the RX port for the new channel. It recalls the tuner memory
for that channel.

Before each transmission, the tuner selects the TX port with RF off. The
radio keys only after the tuner confirms the TX port. After transmission,
the tuner waits until the radio stops keying and the keying program stops.
Then it returns to the RX port. If the switch fails, the receiver can stay
on the TX antenna. The log reports this condition.

CAUTION
A tune transmits a steady carrier of 25 W or less on the TX port. The tuner
tunes the antenna and stores the result in the channel memory. The unit
limits power to 25 W. The tuner rejects higher power. You must answer Y for
each tune.

A tune is a transmission. The station currently restricts transmission to
recorded files. It rejects a tune while this restriction applies. EMCON
also prevents a tune.

Only CAT or the radio PTT line can key the radio. The station never uses
VOX.

Without a tuner connection, the unit sends as it does without a tuner. If
the station has no tuner, the rail has no TUNER screen. Press l to open the
screen. It shows "no tuner is fitted" and has no action keys. This is
normal for this configuration.

See also: FORM-CHANNEL, EMCON
```

Checks:

- pass: language 'ste', fallback false, stale false
- pass: the text is the STE card tutorial/cards/ste/TUNER.page and not the English
- pass: Web opened TUNER and drew the Guide screen for page TUNER
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## ste-c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is absent from this disposable copy)

Configuration: ste.

Request:

```
{"cmd": "guide_help", "screen": "MSG-OUTBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-OUTBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-OUTBOX",
  "title": "Out Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-OUTBOX"
  ],
  "help": "",
  "see": [
   "MSG-COMPOSE",
   "MSG-SENDING",
   "EMCON",
   "RESENDS"
  ],
  "lines": "<24 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-OUTBOX (Guide page `MSG-OUTBOX`):

```
Out Box
=======

Every message waiting to go, on the air now, waiting for its
acknowledgement, or failed. A message goes when the radio is free, in
precedence order, and is tried again if no acknowledgement comes.

With a station controller, every send of yours needs your y, so a message
of yours with no acknowledgement is not tried again by itself: it shows as
UNACKED, and you requeue it to send it again.

Held messages wait for something: a link to their station, a net slot
(as resent parts do), or the end of EMCON.

Arrived? keeps three facts apart, each from its own field of the message.
Frame ACK is the link's acknowledgement from the next station (STANAG 5066
node to node): yes, no (none came back), or - when the message is not at
that point yet. Delivery is what the core knows of delivery beyond that
link: Delivered, Queued for forwarding, Next hop receipted or Unconfirmed.
Station receipt (QSL) is the receipt the far station sent back (ACP 131):
who sent it and when, or - while none has come. A frame ACK is not a
receipt, and a receipt can come with no frame ACK.

See also: MSG-COMPOSE, MSG-SENDING, EMCON, RESENDS
```

Checks:

- pass: language 'en', fallback true, stale false
- pass: the page is the English card
- pass: Web opened MSG-OUTBOX and drew the Guide screen for page MSG-OUTBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## ste-c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's EN_SHA256 is not the English's)

Configuration: ste.

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "",
  "see": [
   "MSG-VIEW",
   "MSG-PENDING",
   "MSG-SEARCH"
  ],
  "lines": "<25 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column says no content check: nothing compared it with
what was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (receipt sent), PROC (processed),
DISC (discarded), DELIV (delivered on to its addressee).

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k sends the QSL and the state becomes QSL. When you
have done what it asks, x marks it processed and it leaves the default
view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: language 'en', fallback true, stale true
- pass: the page is the English card
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines


## ste-c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste

Configuration: ste.

Request:

```
{"cmd": "guide_help", "screen": "MSG-INBOX"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MSG-INBOX",
 "training": false,
 "store_mode": "real",
 "page": {
  "id": "MSG-INBOX",
  "title": "In Box, written on this box",
  "kind": "screen",
  "origin": "edited here",
  "screens": [
   "MSG-INBOX"
  ],
  "help": "",
  "see": [],
  "lines": "<5 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box, written on this box
===========================

This page was written on this box. It answers ? on the In Box ahead of the
built-in page, until it is reset.
```

Checks:

- pass: origin 'edited here', language 'en', fallback true
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: the Web client sent guide_help for this screen and no language field
- pass: what Web draws is exactly the reply's `lines` joined by newlines

