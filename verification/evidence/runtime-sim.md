# Runtime simulation of guide cards (mARScom-tutorials#2, requirement 2)

Written by `verification/runtime_sim.sh`. Do not edit by hand.

## What ran

| Part | Revision | How |
|---|---|---|
| Suite | 56583c125dac3bb50f4d99367e8ebb6f2f1b0a26 | station-pins.txt |
| Web | 232565e9250b303d8c341c697c8feeaef0577d2d | npm ci, npm run build, Playwright Chromium, Node v24.24.0 |
| Apps | 97694d325dc38e0a39f3555e7667eb41755f9560 | assemble.py, CMake Debug, target appliance-core |
| Network | ccc11aef503289857c965a5a5ce7aeb74b7234be | host sources |
| Contracts | 839d7be813326afcd843313451bbc2e283789def | guide API and vectors |
| complete binary SHA-256 | a48aea5b272e25baf6143433aecf5ee86b868e96ca21c7702292ece740ca1b38 | local build |
| faults binary SHA-256 | 587505a328606db447c05f7415f2e3519ce367ea3c7fd7ad7829f7dfdd8f3c2e | local build |

The core runs as a zero-airtime loopback pair (no link, no radio, no station). The Web client is the production build served
by the core's own web port and driven by headless Chromium. The mapping sweep uses the line API. Browser cases also press `?`
on the screen. Only in the second build (fault injection), the Out Box has no STE card and the In Box STE card has a zeroed mark, so that
the two fallbacks can be seen.

## Source lines

- Apps, override lookup: a page written on the box wins over the built-in page: `mARScom-apps appliance/src/guide.cpp:440`
- Apps, STE is served only when the card's EN_SHA256 names the English served: `mARScom-apps appliance/src/guide.cpp:202`
- Apps, the reply's `language`, `fallback` and `stale` fields: `mARScom-apps appliance/src/guide.cpp:401`
- Web, the Keys block is drawn from the screen's sheet: `mARScom-web src/guide-page.mjs:9`

## Limits of this run

- The override is written with `guide_page_put` on the line API; Web's own editor for the same call is not driven here.
- Guide excerpts stop before any worked example to keep identifiers out of the report.
- Web's `?` sends no language. Under STE the core chooses from its `screen-profile` row, set on the disposable core.

## Results

| Case | Configuration | Result |
|---|---|---|
| map: all embedded cards and aliases | complete | pass |
| main-en: T11 open-guide on MAIN | complete | pass |
| main-ste: T11 open-guide on MAIN | complete | pass |
| unknown: unknown screen still receives MAIN | complete | pass |
| a: an embedded page: ? on the In Box | faults | pass |
| b: a locally overridden page: guide_page_put, then ? on the In Box | faults | pass |
| c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served | faults | pass |
| c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is removed from this disposable build) | faults | pass |
| c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's mark is zeroed in this disposable build) | faults | pass |
| c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste | faults | pass |

## map: all embedded cards and aliases

Configuration: complete.

Checks:

- pass: 47 English and STE pairs, with unique mappings for every screen
- pass: BBS-GUARD → BBS-GUARD (en), built in, text, lines, no fallback or stale flag
- pass: BBS-ROUTES → BBS-ROUTES (en), built in, text, lines, no fallback or stale flag
- pass: BBS-SETUP → BBS-SETUP (en), built in, text, lines, no fallback or stale flag
- pass: CALLS → CALLS (en), built in, text, lines, no fallback or stale flag
- pass: CAPTURES → CAPTURES (en), built in, text, lines, no fallback or stale flag
- pass: CHAT → CHAT (en), built in, text, lines, no fallback or stale flag
- pass: CISA-FOG → CISA-FOG (en), built in, text, lines, no fallback or stale flag
- pass: CONFIRM → CONFIRM (en), built in, text, lines, no fallback or stale flag
- pass: DETAILS → DETAILS (en), built in, text, lines, no fallback or stale flag
- pass: DUTY → DUTY (en), built in, text, lines, no fallback or stale flag
- pass: EMCON → EMCON (en), built in, text, lines, no fallback or stale flag
- pass: FIRST-RUN → FIRST-RUN (en), built in, text, lines, no fallback or stale flag
- pass: FKEYS → FKEYS (en), built in, text, lines, no fallback or stale flag
- pass: FORMS → FORMS (en), built in, text, lines, no fallback or stale flag
- pass: GUIDE → GUIDE (en), built in, text, lines, no fallback or stale flag
- pass: GUIDE-ASK → GUIDE-ASK (en), built in, text, lines, no fallback or stale flag
- pass: GW-BOOK → GW-BOOK (en), built in, text, lines, no fallback or stale flag
- pass: BOOK → GW-BOOK (en), built in, text, lines, no fallback or stale flag
- pass: GW-CHANNELS → GW-CHANNELS (en), built in, text, lines, no fallback or stale flag
- pass: CHANNELS → GW-CHANNELS (en), built in, text, lines, no fallback or stale flag
- pass: GW-FORM-EDIT → GW-FORM-EDIT (en), built in, text, lines, no fallback or stale flag
- pass: FORM-EDIT → GW-FORM-EDIT (en), built in, text, lines, no fallback or stale flag
- pass: GW-SCHEDULE → GW-SCHEDULE (en), built in, text, lines, no fallback or stale flag
- pass: SCHEDULE → GW-SCHEDULE (en), built in, text, lines, no fallback or stale flag
- pass: GW-STATION → GW-STATION (en), built in, text, lines, no fallback or stale flag
- pass: STATION → GW-STATION (en), built in, text, lines, no fallback or stale flag
- pass: GW-STEPS → GW-STEPS (en), built in, text, lines, no fallback or stale flag
- pass: STEPS → GW-STEPS (en), built in, text, lines, no fallback or stale flag
- pass: HEALTH → HEALTH (en), built in, text, lines, no fallback or stale flag
- pass: HEARD → HEARD (en), built in, text, lines, no fallback or stale flag
- pass: HELP → HELP (en), built in, text, lines, no fallback or stale flag
- pass: KEYS → KEYS (en), built in, text, lines, no fallback or stale flag
- pass: MAIN → MAIN (en), built in, text, lines, no fallback or stale flag
- pass: MONTHLY → MONTHLY (en), built in, text, lines, no fallback or stale flag
- pass: MSG-ACTIVITY → MSG-ACTIVITY (en), built in, text, lines, no fallback or stale flag
- pass: MSG-COMPOSE → MSG-COMPOSE (en), built in, text, lines, no fallback or stale flag
- pass: MSG-INBOX → MSG-INBOX (en), built in, text, lines, no fallback or stale flag
- pass: MSG-LIST → MSG-LIST (en), built in, text, lines, no fallback or stale flag
- pass: MSG-OUTBOX → MSG-OUTBOX (en), built in, text, lines, no fallback or stale flag
- pass: MSG-PENDING → MSG-PENDING (en), built in, text, lines, no fallback or stale flag
- pass: MSG-REPORTS → MSG-REPORTS (en), built in, text, lines, no fallback or stale flag
- pass: MSG-SEARCH → MSG-SEARCH (en), built in, text, lines, no fallback or stale flag
- pass: MSG-SENDING → MSG-SENDING (en), built in, text, lines, no fallback or stale flag
- pass: MSG-VIEW → MSG-VIEW (en), built in, text, lines, no fallback or stale flag
- pass: NET → NET (en), built in, text, lines, no fallback or stale flag
- pass: NO-DATA → NO-DATA (en), built in, text, lines, no fallback or stale flag
- pass: RADIO → RADIO (en), built in, text, lines, no fallback or stale flag
- pass: RESENDS → RESENDS (en), built in, text, lines, no fallback or stale flag
- pass: RX-LOG → RX-LOG (en), built in, text, lines, no fallback or stale flag
- pass: SETTINGS → SETTINGS (en), built in, text, lines, no fallback or stale flag
- pass: START → START (en), built in, text, lines, no fallback or stale flag
- pass: TRAINING → TRAINING (en), built in, text, lines, no fallback or stale flag
- pass: TUNER → TUNER (en), built in, text, lines, no fallback or stale flag
- pass: BBS-GUARD → BBS-GUARD (ste), built in, text, lines, no fallback or stale flag
- pass: BBS-ROUTES → BBS-ROUTES (ste), built in, text, lines, no fallback or stale flag
- pass: BBS-SETUP → BBS-SETUP (ste), built in, text, lines, no fallback or stale flag
- pass: CALLS → CALLS (ste), built in, text, lines, no fallback or stale flag
- pass: CAPTURES → CAPTURES (ste), built in, text, lines, no fallback or stale flag
- pass: CHAT → CHAT (ste), built in, text, lines, no fallback or stale flag
- pass: CISA-FOG → CISA-FOG (ste), built in, text, lines, no fallback or stale flag
- pass: CONFIRM → CONFIRM (ste), built in, text, lines, no fallback or stale flag
- pass: DETAILS → DETAILS (ste), built in, text, lines, no fallback or stale flag
- pass: DUTY → DUTY (ste), built in, text, lines, no fallback or stale flag
- pass: EMCON → EMCON (ste), built in, text, lines, no fallback or stale flag
- pass: FIRST-RUN → FIRST-RUN (ste), built in, text, lines, no fallback or stale flag
- pass: FKEYS → FKEYS (ste), built in, text, lines, no fallback or stale flag
- pass: FORMS → FORMS (ste), built in, text, lines, no fallback or stale flag
- pass: GUIDE → GUIDE (ste), built in, text, lines, no fallback or stale flag
- pass: GUIDE-ASK → GUIDE-ASK (ste), built in, text, lines, no fallback or stale flag
- pass: GW-BOOK → GW-BOOK (ste), built in, text, lines, no fallback or stale flag
- pass: BOOK → GW-BOOK (ste), built in, text, lines, no fallback or stale flag
- pass: GW-CHANNELS → GW-CHANNELS (ste), built in, text, lines, no fallback or stale flag
- pass: CHANNELS → GW-CHANNELS (ste), built in, text, lines, no fallback or stale flag
- pass: GW-FORM-EDIT → GW-FORM-EDIT (ste), built in, text, lines, no fallback or stale flag
- pass: FORM-EDIT → GW-FORM-EDIT (ste), built in, text, lines, no fallback or stale flag
- pass: GW-SCHEDULE → GW-SCHEDULE (ste), built in, text, lines, no fallback or stale flag
- pass: SCHEDULE → GW-SCHEDULE (ste), built in, text, lines, no fallback or stale flag
- pass: GW-STATION → GW-STATION (ste), built in, text, lines, no fallback or stale flag
- pass: STATION → GW-STATION (ste), built in, text, lines, no fallback or stale flag
- pass: GW-STEPS → GW-STEPS (ste), built in, text, lines, no fallback or stale flag
- pass: STEPS → GW-STEPS (ste), built in, text, lines, no fallback or stale flag
- pass: HEALTH → HEALTH (ste), built in, text, lines, no fallback or stale flag
- pass: HEARD → HEARD (ste), built in, text, lines, no fallback or stale flag
- pass: HELP → HELP (ste), built in, text, lines, no fallback or stale flag
- pass: KEYS → KEYS (ste), built in, text, lines, no fallback or stale flag
- pass: MAIN → MAIN (ste), built in, text, lines, no fallback or stale flag
- pass: MONTHLY → MONTHLY (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-ACTIVITY → MSG-ACTIVITY (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-COMPOSE → MSG-COMPOSE (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-INBOX → MSG-INBOX (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-LIST → MSG-LIST (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-OUTBOX → MSG-OUTBOX (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-PENDING → MSG-PENDING (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-REPORTS → MSG-REPORTS (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-SEARCH → MSG-SEARCH (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-SENDING → MSG-SENDING (ste), built in, text, lines, no fallback or stale flag
- pass: MSG-VIEW → MSG-VIEW (ste), built in, text, lines, no fallback or stale flag
- pass: NET → NET (ste), built in, text, lines, no fallback or stale flag
- pass: NO-DATA → NO-DATA (ste), built in, text, lines, no fallback or stale flag
- pass: RADIO → RADIO (ste), built in, text, lines, no fallback or stale flag
- pass: RESENDS → RESENDS (ste), built in, text, lines, no fallback or stale flag
- pass: RX-LOG → RX-LOG (ste), built in, text, lines, no fallback or stale flag
- pass: SETTINGS → SETTINGS (ste), built in, text, lines, no fallback or stale flag
- pass: START → START (ste), built in, text, lines, no fallback or stale flag
- pass: TRAINING → TRAINING (ste), built in, text, lines, no fallback or stale flag
- pass: TUNER → TUNER (ste), built in, text, lines, no fallback or stale flag


## main-en: T11 open-guide on MAIN

Configuration: complete.

Request:

```
{"cmd": "guide_help", "screen": "MAIN"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MAIN",
 "training": false,
 "language": "en",
 "fallback": false,
 "stale": false,
 "store_mode": "real",
 "page": {
  "id": "MAIN",
  "title": "Main screen",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MAIN"
  ],
  "help": "",
  "see": [
   "START",
   "TRAINING",
   "EMCON"
  ],
  "lines": "<37 core lines; browser output below for UI cases>"
 }
}
```

Web draws, `?` on MAIN (Guide page `MAIN`):

```
Main screen
===========

The main screen shows the station at a glance: your call and the UTC clock
on the top line, the help line at the bottom, and below it the status
strip shows queued messages, transmissions, failures, link state, EMCON,
the services and counts of messages received and sent.

Received lists recent messages and modem decodes. A decode's line shows
its content check when the station made one. A line with no check says no
content check: nothing compared it with what was sent.

The new screens go further. A decode's line gives the time, the waveform
that decoded it (110A, for one), the channel label it was heard on and its
size. Click a Received row, or press Up and Down, to pick it. Enter (or a
double click) on a decode opens its details: modem and waveform, channel,
service and radio, when it was heard, how many bytes and whether they are
text, and the content check. Enter in the details opens it in Message View.
Esc closes them. Enter on a message opens it in Message View.

The new screens keep the link in one place, the status strip: "linked"
and the call of each station you are linked to, or "no link". The strip
reads it from the station controller, the part of the station that makes
and answers the calls. The Call panel then shows the last call: who it
was with, which way it went (this station called, or it called this
station), the channel and service, when it ended and why, or "Last call:
none". A call being placed shows as calling until it links or fails.

The new screens draw the rail of screens on this screen only. Every other
screen's action bar ends in q Start, which comes back here, and its title
bar gives the screen's code first, then its plain name.

Forms (setup, cards, keymasters, channels, schedules, tapes and bundles)
and training are on the main menu. Getting started (START) walks you
through the first steps in order.

Keys:
  q        Start — The start screen (MAIN).
  Escape   Close — Close the decode's details.
  Enter    Open in MSG-VIEW — Open this decode in MSG-VIEW.
  ?        Guide — The guide page for this screen.
  Up/Down  Pick a Received row — Pick the next row of the Received panel.
  Enter    Details — Open the picked Received row: a decode's details, a message in MSG-VIEW.
  Up       Previous Received row — Pick the previous row of the Received panel.
  Alt+t    Trim off
  Alt+t    Trim the scan
  g        Calls we deliver for (GUARD LIST) — The guard list and the RI alias map.
  u        Pass traffic on (ROUTING) — Routing rules: which received traffic is sent on, where, and how.
  b        Answer by itself (MACHINE MODE) — Machine mode (BBS) settings: whether other stations can pull traffic from you.
  k        Calls heard (CALLS) — Every ALE call the radio decoded, newest first; a call to this station shows at the top as INCOMING.
  v        Recordings (CAPTURES) — The recordings the radio made, newest first. A plays the picked recording in the browser, t stops it.
  2        Plain chat (CHAT) — Read chat and send a plain line to another station.
  n        Details (DETAILS) — The scanner at a glance: the clock, GPS and health, the newest calls, the stations heard best, and what this box runs with.
  0        Duty and station log (DUTY) — Take duty, leave a turnover, or write in the station log.
  f        Forms (FORMS) — Every form the core has: cards, book, channels, schedules, bundles, tapes, backups. Enter opens one.
  h        Station health (HEALTH) — The scanner's health: the clock (WWV, GPS), the health check, the decoder and the scanner log.
  w        Stations heard (HEARD) — Every station heard, the most recent first, with your favourites starred.
  j        Keymasters and cards (KEYS) — Whose key tapes this box takes, and the cards it holds: accept, refuse, check a card by voice.
  1        Monthly station report (MONTHLY) — Read the monthly station report for a month in UTC.
  a        What happened (ACTIVITY) — Every message in and out, the core log and per-message events, live.
  c        New message (COMPOSE) — Write a message: fill in To, Subject and Text; the rest is filled in for you.
  m        Received (INBOX) — Messages that came in, newest first.
  o        Waiting to send (OUTBOX) — Messages waiting to go, on the air, sent or failed.
  p        Needs action (PENDING) — Received messages not yet processed, and messages with format errors.
  r        Reports (REPORTS) — Station log, COMTRAFSTAT and COMTRAFICSUM for a date range.
  s        Find a message (SEARCH) — Search the store by sender, serial, DTG, recipient and type.
  z        Run a net (NET) — Open a net, take check-ins, see who is missing, send a call-up or close the net.
  d        The scanner (RADIO) — What the scanner is doing now: scanning, holding, recording or a WWV reading. Hold, release, record.
  e        Parts asked for again (RESENDS) — Parts asked for again (RESENDS): parts of long tapes and bundles other stations asked for.
  y        Modem receive log (RX LOG) — Every receive stream, live: what each modem heard, decoded or lost, its quality and result, and why. Enter opens a burst.
  x        Settings (SETTINGS) — The station's settings: operator ones changed with Enter, locked ones shown. / finds one by its label.
  i        This station (STATION) — This station's call and fingerprint, to read to your keymaster; its settings, and each service's own calls (LISTEN ONLY until set).
  t        Practice traffic (TRAINING) — Practice traffic: turn it on or off, or start the practice over. Nothing that you do in practice goes on the air. If the real station is not in radio silence (EMCON), it can still transmit by itself.
  l        Antenna tuner (TUNER) — The LDG AT-200PC antenna tuner, through the core: its relays, its meter, and a tune (a transmit).

See also: START, TRAINING, EMCON
```

Checks:

- pass: profile chooses the requested language
- pass: Web opened MAIN and drew the Guide screen for page MAIN
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: related page START opens and Escape returns to MAIN help
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MAIN sheet table, with its en label


## main-ste: T11 open-guide on MAIN

Configuration: complete.

Request:

```
{"cmd": "guide_help", "screen": "MAIN"}
```

Reply:

```
{
 "ok": true,
 "found": true,
 "asked": "MAIN",
 "training": false,
 "language": "ste",
 "fallback": false,
 "stale": false,
 "store_mode": "real",
 "page": {
  "id": "MAIN",
  "title": "Main screen",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MAIN"
  ],
  "help": "",
  "see": [
   "START",
   "TRAINING",
   "EMCON"
  ],
  "lines": "<42 core lines; browser output below for UI cases>"
 }
}
```

Web draws, `?` on MAIN (Guide page `MAIN`):

```
Main screen
===========

The top line shows your call and the UTC clock. The help line is near the
bottom. Below it, the status strip shows queued messages, transmissions,
failures, link state, EMCON, the services and counts of messages received
and sent.

Received lists recent messages and modem decodes. The line for a decode
shows its content check if the station made one. If there was no check, the
line shows "no content check". Then no comparison with the original
transmission occurred.

On the new screens, the line also gives the time, waveform (for example
110A), channel label and size. You can select a Received row with a click
or with Up and Down. To open the details of a decode, press Enter.
A double click also opens the details.

The details show the modem, waveform, channel, service, radio and reception
time. They include the byte count, whether the bytes are text and the
content check. Press Enter in the details to open Message View. Press Esc
to close the details. On a message, press Enter to open Message View
directly.

On the new screens, only the status strip shows the link. It shows "linked"
with each connected station call or "no link". The station controller makes
and answers calls. It supplies the link status.

The Call panel shows the last station, which station called, the channel,
the service, the end time and the reason the call ended. If there was no
call, it shows "Last call: none". A new call shows as calling until it
connects or fails.

On the new screens, only the main screen has the screen rail. Each other
screen shows its code before its name in the title bar. Its action bar ends
with q Start. Press q to return here.

The main menu includes training and forms for setup, cards, keymasters,
channels, schedules, tapes and bundles. Getting started (START) gives the
first steps in sequence.

Keys:
  q        Start — The start screen (MAIN).
  Escape   Close — Close the decode's details.
  Enter    Open in MSG-VIEW — Open this decode in MSG-VIEW.
  ?        Guide — The guide page for this screen.
  Up/Down  Pick a Received row — Pick the next row of the Received panel.
  Enter    Details — Open the picked Received row: a decode's details, a message in MSG-VIEW.
  Up       Previous Received row — Pick the previous row of the Received panel.
  Alt+t    Trim off
  Alt+t    Trim the scan
  g        Calls we deliver for (GUARD LIST) — The guard list and the RI alias map.
  u        Pass traffic on (ROUTING) — Routing rules: which received traffic the core sends on, where, and how.
  b        Answer by itself (MACHINE MODE) — Machine mode (BBS) settings: whether other stations can pull traffic from you.
  k        Calls heard (CALLS) — Every ALE call that the radio decoded, newest first. A call to this station is at the top as INCOMING.
  v        Recordings (CAPTURES) — The recordings that the radio made, newest first. Press A to play the picked recording in the browser. Press t to stop.
  2        Plain chat (CHAT) — Read chat. You can send a plain line to another station.
  n        Details (DETAILS) — The scanner at a glance: the clock, GPS and health, the newest calls, the stations heard best, and what this box runs with.
  0        Duty and station log (DUTY) — On this screen you can take duty, leave a turnover or write in the station log.
  f        Forms (FORMS) — Every form the core has: cards, book, channels, schedules, bundles, tapes, backups. Enter opens one.
  h        Station health (HEALTH) — The scanner's health: the clock (WWV, GPS), the health check, the decoder and the scanner log.
  w        Stations heard (HEARD) — Every station heard, the most recent first, with your favourites starred.
  j        Keymasters and cards (KEYS) — Whose key tapes this box takes, and the cards it holds. Accept, refuse, or check a card by voice.
  1        Monthly station report (MONTHLY) — Read the monthly station report for a month in UTC.
  a        What happened (ACTIVITY) — Every message in and out, the core log and per-message events, live.
  c        New message (COMPOSE) — Write a message. Fill in To, Subject and Text. The core fills in the rest.
  m        Received (INBOX) — Messages that came in, newest first.
  o        Messages to send (OUTBOX) — Messages that go, messages on the air, and messages that the core sent or that failed.
  p        Needs action (PENDING) — Received messages not yet processed, and messages with format errors.
  r        Reports (REPORTS) — Station log, COMTRAFSTAT and COMTRAFICSUM for a date range.
  s        Find a message (SEARCH) — Search the store. Use the sender, serial, DTG, recipient and type.
  z        Run a net (NET) — On this screen you can open a net, take check-ins, see who is missing, send a call-up and close the net.
  d        The scanner (RADIO) — What the scanner does now. It scans, holds, records or reads WWV. You can hold, release and record.
  e        Parts asked for again (RESENDS) — Parts asked for again (RESENDS): parts of long tapes and bundles other stations asked for.
  y        Modem receive log (RX LOG) — Every receive stream, live: what each modem heard, decoded or lost, its quality and result, and why. Enter opens a burst.
  x        Settings (SETTINGS) — The station's settings: operator ones changed with Enter, locked ones shown. / finds one by its label.
  i        This station (STATION) — The call and fingerprint of this station, to read to your keymaster. Its settings, and the own calls of each service (LISTEN ONLY until set).
  t        Practice traffic (TRAINING) — Practice traffic: turn it on or off, or start the practice again. What you do in practice does not go on the air. If the real station is not in radio silence (EMCON), it can still transmit by itself.
  l        Antenna tuner (TUNER) — The LDG AT-200PC antenna tuner, through the core: its relays, its meter, and a tune (a transmit).

See also: START, TRAINING, EMCON
```

Checks:

- pass: profile chooses the requested language
- pass: Web opened MAIN and drew the Guide screen for page MAIN
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: related page START opens and Escape returns to MAIN help
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MAIN sheet table, with its ste label


## unknown: unknown screen still receives MAIN

Configuration: complete.

Request:

```
{"cmd": "guide_help", "screen": "NO-SUCH-SCREEN"}
```

Reply:

```
{
 "ok": true,
 "found": false,
 "asked": "NO-SUCH-SCREEN",
 "training": false,
 "language": "en",
 "fallback": false,
 "stale": false,
 "store_mode": "real",
 "page": {
  "id": "MAIN",
  "title": "Main screen",
  "kind": "screen",
  "origin": "built in",
  "screens": [
   "MAIN"
  ],
  "help": "",
  "see": [
   "START",
   "TRAINING",
   "EMCON"
  ],
  "lines": "<37 core lines; browser output below for UI cases>"
 }
}
```

Checks:

- pass: found false and MAIN returned


## a: an embedded page: ? on the In Box

Configuration: faults.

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
  "lines": "<28 core lines; browser output below for UI cases>"
 }
}
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column shows its content check when the station made
one. With no check it says no content check: nothing compared it with what
was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (marked here, or receipted by a
station), PROC (processed), DISC (discarded). A row can show Next hop
receipted (the next station sent a receipt) or Queued for forwarding (the
message waits to go on) instead.

The list is in the order of arrival, newest first. Precedence does not
change the order: read the precedence column. The precedences, highest
first, are FLASH (Z), IMMEDIATE (O), PRIORITY (P), ROUTINE (R).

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

- pass: found, origin 'built in'
- pass: title and text are the card tutorial/cards/en/MSG-INBOX.page, as generate-cards wrote it into the build
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label


## b: a locally overridden page: guide_page_put, then ? on the In Box

Configuration: faults.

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
  "lines": "<5 core lines; browser output below for UI cases>"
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
  "lines": "<28 core lines; browser output below for UI cases>"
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
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label
- pass: guide_page_reset removes the local page and the built-in page answers again


## c0: control: ? on the Tuner with screen-profile new:ste; the STE card matches its English, so STE is served

Configuration: faults.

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
  "lines": "<50 core lines; browser output below for UI cases>"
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

Press 1 or 2 to select a
port manually. If that port is not the RX port for the channel, the next
channel change selects the RX port again. Press s to
store the relay settings in the tuner memory for the channel. The station asks
first. The new settings replace the old settings. Nothing goes on the air.
Practice traffic refuses a store.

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
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the TUNER sheet table, with its ste label


## c1: fallback, no STE page: ? on the Out Box with screen-profile new:ste (the STE card is removed from this disposable build)

Configuration: faults.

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
  "lines": "<48 core lines; browser output below for UI cases>"
 }
}
```

Web language notice

```
This page is not available in Simplified Technical English. This is the English page.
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

a sends again one that failed, got no frame ACK, was
cancelled, expired or is held. A failed one may have gone on the air: check
the log first. Not one handed to the station controller: wait for its result.
On one that is ready and waits for your y, it only asks for
that y again.

a and r put the message back
in the queue before they ask. If you answer N, nothing is sent
and the message is not deleted: it stays here, ready, and waits for your
y. One that was held is held again. To stop it, cancel it.
If a standing grant is on, a message that an automatic mode sent can go
before your y. The question says so.

h holds a queued message at once, with no question. If the
station could not release it now, h does not hold it, and says why.
r puts a held one back in the queue, then asks.

While radio silence (EMCON) is on, the screen says so and nothing goes.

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
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-OUTBOX sheet table, with its en label


## c2: fallback, stale STE page: ? on the In Box with screen-profile new:ste (the STE card's mark is zeroed in this disposable build)

Configuration: faults.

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
  "lines": "<28 core lines; browser output below for UI cases>"
 }
}
```

Web language notice

```
The English page is newer than the Simplified Technical English text. This is the English page.
```

Web draws, `?` on MSG-INBOX (Guide page `MSG-INBOX`):

```
In Box
======

Every message that came in, newest first. Columns: number, date-time
group, precedence, from, to, message id and state.

A modem decode's id column shows its content check when the station made
one. With no check it says no content check: nothing compared it with what
was sent. The new screens add the waveform that decoded it, the channel
label it was heard on and its size. Open it to see the available reception
details.

States: NEW (not opened), READ, QSL (marked here, or receipted by a
station), PROC (processed), DISC (discarded). A row can show Next hop
receipted (the next station sent a receipt) or Queued for forwarding (the
message waits to go on) instead.

The list is in the order of arrival, newest first. Precedence does not
change the order: read the precedence column. The precedences, highest
first, are FLASH (Z), IMMEDIATE (O), PRIORITY (P), ROUTINE (R).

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

- pass: language 'en', fallback true, stale true
- pass: the page is the English card
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label


## c3: fallback under a local override: the In Box page written on this box, with screen-profile new:ste

Configuration: faults.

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
  "lines": "<5 core lines; browser output below for UI cases>"
 }
}
```

Web language notice

```
The English page is newer than the Simplified Technical English text. This is the English page.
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

- pass: origin 'edited here', English fallback, stale
- pass: Web opened MSG-INBOX and drew the Guide screen for page MSG-INBOX
- pass: Web sent guide_help for the active screen with no language field
- pass: Escape returned to the original screen
- pass: Web shows the expected language notice
- pass: Web draws the reply's title and text
- pass: the Keys block names every key of the MSG-INBOX sheet table, with its en label

