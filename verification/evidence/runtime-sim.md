# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2)

Written by `verification/runtime_sim.sh`. Do not edit by hand.

## What ran

| Part | Revision | How |
|---|---|---|
| Web (gale-web) | cf58a29f5381 | copy, `npm ci`, `npm run build`, Playwright Chromium, node v20.20.2 |
| Apps core | 2d33d1a8bae9 | copy, `assemble.py` with Network cf9ad4d15701 and Contracts 1e06b732645a, cmake Release, target appliance-core |

The core runs as a zero-airtime loopback pair (no link, no radio, no station). The Web client is the production build served
by the core's own web port and driven by headless Chromium. Each case asks the core on its line API and then presses `?`
on the screen. In the disposable build only, the Out Box has no STE card and the In Box STE card has a zeroed mark, so that
the two fallbacks can be seen.

## Source lines

- Apps, override lookup: a page written on the box wins over the built-in page: `mARScom-apps appliance/src/guide.cpp:440`
- Apps, STE is served only when the card's EN_SHA256 names the English served: `mARScom-apps appliance/src/guide.cpp:202`
- Apps, the reply's `language`, `fallback` and `stale` fields: `mARScom-apps appliance/src/guide.cpp:401`
- Web, the Keys block is drawn from the screen's sheet: `mARScom-web src/guide-page.mjs:9`

## Limits of this run

- The override is written with `guide_page_put` on the line API; Web's own editor for the same call is not driven here.
- Web's `?` sends no language. Under STE the core chooses from its `screen-profile` row, set on the disposable core.

## Results

| Case | Configuration | Result |
|---|---|---|
| a: an embedded page: ? on the In Box | core | pass |
| b: a locally overridden page: guide_page_put, then ? on the In Box | core | pass |
| c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served | core | pass |
| c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is removed from this disposable build) | core | pass |
| c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's mark is zeroed in this disposable build) | core | pass |
| c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste | core | pass |

## a: an embedded page: ? on the In Box

Configuration: core.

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
 "language": "en",
 "fallback": false,
 "stale": false,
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
  "lines": "<27 lines, shown in full under 'Web draws'>"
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

States: NEW (not opened), READ, QSL (marked here, or receipted by a
station), PROC (processed), DISC (discarded). A row can show Next hop
receipted (the next station sent a receipt) or Queued for forwarding (the
message waits to go on) instead.

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Keys:
  Esc        Back — Back one screen.
  x          Done (PROCESSED) — Mark it dealt with, at once: it leaves this list (P shows it again; u puts it back).
  e          Export — The core writes it to the station's export folder, at once.
  /          Find — Show only the rows holding what you type. Esc leaves the box. Filters with no button: M mine only, D hide confirmed delivery, P show done.
  k          Got it (QSL) — Mark it received by this station (QSL), at once. Nothing is sent.
  K          Got it + receipt — QSL, and queue the receipt to the sender: traffic, asks first (press y).
  D          Hide confirmed delivery — Hide messages confirmed received by the addressee (D).
  M          Mine only — Show only messages for this station (M).
  n          New — A new message (MSG-COMPOSE).
  Enter      Read — Open the selected message (MSG-VIEW). Opening it marks it read.
  r          Reply — A reply to its sender, in New message (COMPOSE): To, Subject and Urgency (PRECEDENCE) filled in for you.
  P          Show done — Show messages already marked processed or discarded (P).
  u          Undo — Undo the last change made here (nothing to undo yet).
  Up/Down    Pick — Down
  End        Last
  Home       First
  Page Down  Page down
  Page Up    Page up
  Up         Up

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k marks it QSL and sends nothing; K sends the
receipt, after your y. When you have done what it asks, x marks it
processed and it leaves the default view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: found, origin 'built in'
- pass: title and text are the card tutorial/cards/en/MSG-INBOX.page, as generate-cards wrote it into the build
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label


## b: a locally overridden page: guide_page_put, then ? on the In Box

Configuration: core.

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
 "language": "en",
 "fallback": false,
 "stale": false,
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
 "language": "en",
 "fallback": false,
 "stale": false,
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
  "lines": "<27 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box, written on this box
===========================

This page was written on this box. It answers ? on the In Box ahead of the
built-in page, until it is reset.

Keys:
  Esc        Back — Back one screen.
  x          Done (PROCESSED) — Mark it dealt with, at once: it leaves this list (P shows it again; u puts it back).
  e          Export — The core writes it to the station's export folder, at once.
  /          Find — Show only the rows holding what you type. Esc leaves the box. Filters with no button: M mine only, D hide confirmed delivery, P show done.
  k          Got it (QSL) — Mark it received by this station (QSL), at once. Nothing is sent.
  K          Got it + receipt — QSL, and queue the receipt to the sender: traffic, asks first (press y).
  D          Hide confirmed delivery — Hide messages confirmed received by the addressee (D).
  M          Mine only — Show only messages for this station (M).
  n          New — A new message (MSG-COMPOSE).
  Enter      Read — Open the selected message (MSG-VIEW). Opening it marks it read.
  r          Reply — A reply to its sender, in New message (COMPOSE): To, Subject and Urgency (PRECEDENCE) filled in for you.
  P          Show done — Show messages already marked processed or discarded (P).
  u          Undo — Undo the last change made here (nothing to undo yet).
  Up/Down    Pick — Down
  End        Last
  Home       First
  Page Down  Page down
  Page Up    Page up
  Up         Up
```

Checks:

- pass: guide_page_put accepted the page ('added' or 'replaced')
- pass: found, origin 'edited here', the written title and text
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label
- pass: guide_page_reset removes the local page and the built-in page answers again


## c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served

Configuration: core.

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
 "language": "ste",
 "fallback": false,
 "stale": false,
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
  "lines": "<43 lines, shown in full under 'Web draws'>"
 }
}
```

Web draws, `?` on TUNER (Guide page `TUNER`):

```
The antenna tuner
=================

The LDG tuner has two antenna ports, 1 and 2. The station channel table
gives each channel a receive port (RX antenna) and a transmit port (TX
antenna). If the table gives no port, the port is 1.

The table can give one port for both functions. It can also give a quiet
antenna for reception only.

The CHANNEL form and the CHANNELS screen show the ports. You cannot change
them there. They show "not known" if the controller does not answer or has
no table. They also show it if the table does not have the channel.

The tuner never switches ports with RF on. When you change channels, the
tuner selects the RX port for the new channel. It recalls the tuner memory
for that channel.

Before each transmission, the tuner selects the TX port with RF off. The
radio keys only after the tuner confirms the TX port. After transmission,
the tuner waits until the radio stops keying and the keying program stops.
Then it returns to the RX port. If the tuner cannot return to the RX port,
the receiver can stay on the TX antenna. The log reports this condition.

CAUTION
A tune is a transmission. This screen cannot tune a real tuner. It rejects
each tune. Do a tune only as an engineering step. That step uses a steady
carrier of 25 W or less into the dummy load. EMCON also prevents a tune from
this screen.

Only CAT or the radio PTT line can key the radio. The station never uses
VOX.

If the tuner does not answer, the station does not key the radio. This also
applies if you disconnect the tuner while its program runs. It applies to
channels that use one port for both functions. The result of the send gives
the reason.

If the station has no tuner, the rail has no TUNER screen. Press l to open the
screen. It shows "no tuner is fitted" and has no action keys. This is
normal for this configuration.

Keys:
  g    Read again — Ask the core for the tuner's status again.
  1    Antenna 1 — Antenna port 1 (no RF). The tuner refuses while the radio is keyed. Under a channel, this is an override. The next channel change puts ant_rx back.
  2    Antenna 2 — Antenna port 2 (no RF). The tuner refuses while the radio is keyed. Under a channel, this is an override. The next channel change puts ant_rx back.
  g    Ask again — Ask the core for the tuner's status again.
  Esc  Back — Back one screen.
  b    Bypass — Bypass the tuner (no RF). The tuner refuses while the radio is keyed.
  Esc  Close — No tune. The core does nothing.
  f    Full tune — A full tune (up to about 20 s): a transmit, one question, keyboard y only.
  m    Memory tune — A memory tune (up to about 6 s): a transmit, one question, keyboard y only.
  r    Recall — Recall the relays that the tuner holds for the channel of the radio (no RF). gale-web does not hold the value for that channel. It recalls nothing and says why. It names the transmit radio and its label when the core gives them.
  s    Store — Store the relays in the tuner's memory for its channel: one question.
  t    Tune (a transmit) — A tune puts RF on the antenna. Pick memory or full. Then answer one question. Press y on the keyboard. The core refuses while TX is locked and in Practice traffic.

See also: FORM-CHANNEL, EMCON
```

Checks:

- pass: language 'ste', fallback false, stale false
- pass: the text is the STE card tutorial/cards/ste/TUNER.page and not the English
- pass: Web opened TUNER and drew the Guide screen for page TUNER
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the TUNER sheet table, with its ste label


## c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is removed from this disposable build)

Configuration: core.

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
 "language": "en",
 "fallback": true,
 "stale": false,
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
  "lines": "<33 lines, shown in full under 'Web draws'>"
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

x asks to cancel one that hasn't gone yet, one already handed off, or one
sent, unacknowledged or failed. One on the air now cannot be cancelled.
One handed to the station controller may still key: check the log
before using a to send again.

a retries one that failed. A failed one may have gone on the air: check
the log first. Not one handed to the station controller: wait for its
result.

Held messages are ones you held, or ones waiting for a net slot (as
resent parts do).

Arrived? keeps three facts apart, each from its own field of the message.
Frame ACK is the link's acknowledgement from the next station (STANAG 5066
node to node): yes, no (none came back), or - when the message is not at
that point yet. Delivery is what the core knows of delivery beyond that
link: Delivered, Queued for forwarding, Next hop receipted or Unconfirmed.
Station receipt (QSL) is the receipt the far station sent back (ACP 131):
who sent it and when, or - while none has come. A frame ACK is not a
receipt, and a receipt can come with no frame ACK.

Keys:
  Up/Down    Pick — Down
  End        Last
  Home       First
  Page Down  Page down
  Page Up    Page up
  Up         Up
  Esc        Back — Back one screen.
  x          Cancel — Stop it (CANCEL). The core asks first.
  e          Export — The core writes it to the station's export folder, at once.
  /          Find — Show only the rows that hold what you type. Press Esc to leave the box.
  h          Hold — Hold a queued message at once (HOLD). It does not go until you release it. Press r to release it.
  n          New — A new message (MSG-COMPOSE).
  Enter      Read — Open the selected message (MSG-VIEW).
  r          Release — Let a held message go (RELEASE): traffic, asks first (press y).
  a          Send again — Send it again (REQUEUE). This puts a message back in Messages to send (OUTBOX). The message got no frame ACK, it failed, you cancelled it, it expired, or you hold it. It can also be ready and not on the air. It goes on the air, so the core asks first. Press y.

See also: MSG-COMPOSE, MSG-SENDING, EMCON, RESENDS
```

Checks:

- pass: language 'en', fallback true, stale false
- pass: the page is the English card
- pass: Web opened MSG-OUTBOX and drew the Guide screen for page MSG-OUTBOX
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-OUTBOX sheet table, with its en label


## c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's mark is zeroed in this disposable build)

Configuration: core.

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
 "language": "en",
 "fallback": true,
 "stale": true,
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
  "lines": "<27 lines, shown in full under 'Web draws'>"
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

States: NEW (not opened), READ, QSL (marked here, or receipted by a
station), PROC (processed), DISC (discarded). A row can show Next hop
receipted (the next station sent a receipt) or Queued for forwarding (the
message waits to go on) instead.

Higher precedence comes first within a day: FLASH (Z), IMMEDIATE (O),
PRIORITY (P), ROUTINE (R). Each has a time to handle it in; a message
past its time shows in the status strip.

Keys:
  Esc        Back — Back one screen.
  x          Done (PROCESSED) — Mark it as dealt with, at once. It leaves this list. Press P to show it again. Press u to put it back.
  e          Export — The core writes it to the station's export folder, at once.
  /          Find — Show only the rows that hold what you type. Press Esc to leave the box. Keys with no button: M mine only, D hide confirmed delivery, P show done.
  k          Got it (QSL) — Mark it as received by this station (QSL), at once. The core sends nothing.
  K          Got it + receipt — QSL, and queue the receipt to the sender: traffic, asks first (press y).
  D          Hide confirmed delivery — Hide messages confirmed received by the addressee (D).
  M          Mine only — Show only messages for this station (M).
  n          New — A new message (MSG-COMPOSE).
  Enter      Read — Open the selected message (MSG-VIEW). This marks it as read.
  r          Reply — A reply to its sender, in New message (COMPOSE): To, Subject and Urgency (PRECEDENCE) filled in for you.
  P          Show done — Show messages already marked processed or discarded (P).
  u          Undo — Undo the last change made here (nothing to undo yet).
  Up/Down    Pick — Down
  End        Last
  Home       First
  Page Down  Page down
  Page Up    Page up
  Up         Up

Example:
A PRIORITY message from NCS-A arrives at 1412Z. It shows at the top as
NEW. Enter opens it; k marks it QSL and sends nothing; K sends the
receipt, after your y. When you have done what it asks, x marks it
processed and it leaves the default view (P shows it again).

See also: MSG-VIEW, MSG-PENDING, MSG-SEARCH
```

Checks:

- pass: language 'en', fallback true, stale true
- pass: the page is the English card
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label


## c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste

Configuration: core.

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
 "language": "en",
 "fallback": true,
 "stale": true,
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

Keys:
  Esc        Back — Back one screen.
  x          Done (PROCESSED) — Mark it as dealt with, at once. It leaves this list. Press P to show it again. Press u to put it back.
  e          Export — The core writes it to the station's export folder, at once.
  /          Find — Show only the rows that hold what you type. Press Esc to leave the box. Keys with no button: M mine only, D hide confirmed delivery, P show done.
  k          Got it (QSL) — Mark it as received by this station (QSL), at once. The core sends nothing.
  K          Got it + receipt — QSL, and queue the receipt to the sender: traffic, asks first (press y).
  D          Hide confirmed delivery — Hide messages confirmed received by the addressee (D).
  M          Mine only — Show only messages for this station (M).
  n          New — A new message (MSG-COMPOSE).
  Enter      Read — Open the selected message (MSG-VIEW). This marks it as read.
  r          Reply — A reply to its sender, in New message (COMPOSE): To, Subject and Urgency (PRECEDENCE) filled in for you.
  P          Show done — Show messages already marked processed or discarded (P).
  u          Undo — Undo the last change made here (nothing to undo yet).
  Up/Down    Pick — Down
  End        Last
  Home       First
  Page Down  Page down
  Page Up    Page up
  Up         Up
```

Checks:

- pass: origin 'edited here', language 'en', fallback true
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label

