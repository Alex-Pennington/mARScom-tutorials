# Corrections to the finished guide cards

Each row is a sentence that the code does not bear out, or a missing caution. The STE card carries the same facts.

Code checked: mARScom-web `3ed9acc` (`web:`), mARScom-apps `4e995bf` (`apps:`, under `appliance/`), mARScom-network
`2305dfa` (`net:`), mARScom-station `036764b` (`station:`).

| Card | Old sentence | New sentence | Reason |
|---|---|---|---|
| TUNER | A tune needs your Y; it is refused while transmit is pinned to recorded files. | This screen cannot tune a real tuner. A tune is an engineering step into the dummy load. | `station:tools/ldg_tuner.py:1069`, `station:docs/station-controller.md:2082` |
| GW-STEPS | The screen shows the four steps. | The screen shows dummy load, first on air and ALE answer. Bench and PTT line are engineering steps. | `web:src/core/steps.ts:33` |
| GW-STEPS | A dummy-load step holds at most an hour, only on the day it was made. | It holds until you clear it or the antenna setup changes. | `station:tools/gale_key.py:483` |
| GW-STEPS | A station whose radio keys itself takes no step. | It still makes the dummy-load step, and ALE answer where supported. | `station:docs/station-controller.md:1191` |
| MSG-VIEW | a is the only key that transmits. | a and K are the only keys that transmit; the default answer is No. | `web:sheets/new/msg.json:396`, `web:src/screens/msg/View.tsx:292`, `web:src/confirm/protected.ts:13` |
| MSG-INBOX | k sends the QSL. | k marks it QSL and sends nothing; K sends the receipt. | `web:src/screens/msg/direct.ts:61` |
| MSG-INBOX | QSL (receipt sent); DELIV. | QSL (marked here, or receipted by a station); Next hop receipted; Queued for forwarding. | `apps:src/api_inbox.cpp:421`, `apps:src/api_inbox.cpp:436`, `web:src/screens/msg/rows.ts:125` |
| MSG-OUTBOX | x cancels one not gone or handed off. | Also sent, unacknowledged and failed ones; not one on the air. | `web:src/core/outbox-states.ts:7`, `net:host/delivery.inc:18` |
| MSG-OUTBOX | a retries one that failed. | A failed one may have gone on the air: check the log. | `net:host/controller.inc:396` |
| MSG-OUTBOX | Held messages wait for a link, a net slot or the end of EMCON. | Held ones are ones you held, or ones waiting for a net slot. | `net:host/admission.inc:111`, `net:host/delivery.inc:40` |
| MSG-REPORTS | COMTRAFSTAT lists traffic not yet delivered. | Added: it does not list messages with no frame ACK. | `apps:src/api_inbox.cpp:1657` |
| MSG-SENDING | A keyed message waits for its acknowledgement. | A send to all stations, or as plain text, gets none. | `net:host/controller.inc:387` |
| MSG-SENDING | The result is keyed or refused. | Added: unknown; the message is failed and may have gone on the air. | `net:host/controller.inc:396` |
| MSG-SENDING | EMCON keeps everything written; turn it off to let the queue go. | Nothing is handed to the controller; each message still needs your y. | `net:host/controller.inc:69`, `net:host/dispatch.inc:124` |
| EMCON | Anything that asks to send now is refused; turn it off and the queue goes. | Messages wait; calls, tunes, steps and send-now resends are refused; each message needs your y; automatic modes are turned on again. | `apps:src/api_ale.cpp:185`, `apps:src/api_steps.cpp:211`, `apps:src/api_server.cpp:1745`, `net:host/emcon.inc:13` |
| EMCON, FKEYS | (nothing about F11) | F11 turns radio silence on at once; it asks before it turns it off. | `web:sheets/new/frame.json:50`, `web:src/confirm/controller.ts:312` |
| BBS-SETUP | The box keys without you only for those answers. | Without a new y, only under your grants: answers, automatic QSL receipts and routed traffic. | `apps:src/bbs.cpp.in:753`, `net:host/forwarding.inc:320` |
| TRAINING | You can reply and send; a practice station acknowledges. | This screen refuses every send and resend in Practice traffic. | `web:src/confirm/gate.ts:29`, `web:docs/upstream.md:568` |
| RESENDS | After it goes, every row shows SENT. | SENT means the part is in the outbox, not that it went on the air. | `apps:src/api_server.cpp:1768` |
| CAPTURES | Marked UNVERIFIED. | Marked no content check. | `web:src/screens/check.ts:2`, `web:lang/en/new/msg.json:184` |
| GUIDE-ASK | Ask sees the screen's text and part ids. | It also sees your question and facts about the station. Do not type traffic, keys, frequencies or calls. | `apps:src/api_help.cpp:74`, `apps:src/help_ask.cpp:140` |
| GW-BOOK | The book is written to and read from a file. | It is shown as CSV text and read back from text. | `web:src/screens/settings/Book.tsx:310`, `web:src/screens/settings/Book.tsx:360` |
| GW-CHANNELS | Nets take check-ins when the tuner sets the channel. | Nets take check-ins from stations heard on their channel. | `apps:src/core.cpp.in:643`, `net:host/delivery.inc:200` |
| MSG-COMPOSE, GW-FORM-EDIT, START | Press ? for help. | Press F1. In a box, ? types a character. | `web:src/keys.ts:99` |
| EMCON | Station steps are refused. | Steps that key the radio and the ALE answer step are refused; the dummy-load and PTT-line steps are not. | `apps:src/api_steps.cpp:37`, `apps:src/api_steps.cpp:211` |
| EMCON, TRAINING | (nothing about training) | In training, EMCON and F11 act on the practice copy only. | `apps:src/api_server.cpp:2867` (a call in training goes to the practice core), `web:src/confirm/controller.ts:312` |
| TRAINING | Nothing goes on the air, and nothing is sent. | Nothing you do in training goes on the air; the real station still works and can transmit under your grants. | `apps:src/training.h:17`, `apps:docs/guide.md:124` |
| BBS-SETUP | (grants: answers, QSL receipts, routed traffic) | Added: ALE answers. Every message it sends, not everything, shows in the Out Box and Activity. | `station:tools/services.py:44`, `station:tools/gale_rx.py:6257` |

STE only, to say the same as the English: KEYS ("in use or not"), GW-STATION ("not to the practice station"),
MSG-ACTIVITY ("this session" on duplicates and purges only), MSG-COMPOSE ("not asked"), MSG-OUTBOX (which
cancelled message may still key), GW-STEPS (on a radio that keys itself you make the dummy-load step; the
station does not make it by itself), GUIDE-ASK (the text of the question), GW-CHANNELS (an example of why the
table is not shown), RESENDS (Out Box).

The TUNER card's account of the port switch is the finished set's. It is true only with the Station change on
branch `fix/tuner-tx-port`, which switches the tuner to the TX port before each key and back after it. The
card ships with that change.

Left as written: MSG-OUTBOX "shows as UNACKED". The screen shows `No frame ACK (UNACKED)`
(`web:lang/en/new/msg.json:201`, `web:src/screens/msg/rows.ts:213`).
