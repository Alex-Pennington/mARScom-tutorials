# Where the extra words of the KEY lines went

The guide cards no longer have `KEY` or `HELP` lines. Section 9.2 of [design.md](design.md) lists 26 `KEY` lines that said
something the screen's own key list does not say. This table gives the fate of each one. "Old line" uses the words of the
card before the change.

| # | Card | Old KEY line | Now in the card text | Or dropped, and why |
|---|---|---|---|---|
| 1 | MSG-OUTBOX | `c` Cancels one that hasn't gone yet. One handed to the station controller may still key: check the log. | "Cancel stops a message from going. It works on one that is waiting, held, waiting for the key, sent, without a frame ACK or failed, but not while it is on the air. One handed to the station controller may still key: check the log before you send it again." | The old line was too narrow: cancel also works on sent, unacknowledged and failed messages. |
| 2 | MSG-OUTBOX | `r` Retries one that failed. Not one handed to the station controller: wait for its result. | "Send again retries one that failed. Not one handed to the station controller: wait for its result." | The old key was wrong: `r` releases a held message. The card now names the action. |
| 3 | MSG-VIEW | `T` Sends it on (asks first, No by default): keys the radio. | "Send again sends the message on. It names the route and asks first. The default is No. On a station that sends over the radio, your Yes keys the radio." | The old key was wrong. The radio keys only when the station's route keys. |
| 4 | MSG-VIEW | `t` Adds your own tag to it, a note only this station sees. | "A tag is a note only this station sees." | |
| 5 | BBS-ROUTES | `+` Moves it up. The first rule that matches wins. | "The first rule that matches wins." | "Moves it up" was wrong: `+` moves a rule down. The screen's key list shows the direction. |
| 6 | MSG-VIEW | Left/Right Moves between the tabs: TEXT, DECODED, EVENTS, PROPS. | | The screen shows the tabs, and the card text already names all four. |
| 7 | MSG-COMPOSE | `?` Shows this page and the page for the message type you picked. | "The guide for this screen also shows the page for the message type you picked." | |
| 8 | MSG-REPORTS | `1` Station log for the dates you picked. | "The station log is for the dates you picked." | |
| 9 | MSG-REPORTS | `3` COMTRAFICSUM: a period summary, opened as a draft to send. | | Already there: "A summary opens in Compose as a draft: check it, then send it like any message." |
| 10 | GUIDE-ASK | Left Goes to the topic before. From the first topic it lands on Ask. | | Already there: "Press ? or F1 on any screen, then Left from the first topic." |
| 11 | CAPTURES | `A` Plays the selected closed recording when its audio is available. | "You can play only a closed recording, and only when its audio is available." | |
| 12 | RX-LOG | `A` Plays the recording if audio is available. | "You can play it only if audio is available." | |
| 13 | MSG-COMPOSE | Ctrl+Enter Opens the send question if the message has no errors. | | Already there: "A message is sent only when it has no errors left." |
| 14 | FKEYS | F4 Opens Pending in Station setup. | "Pending, Search, Activity and the routing rules open in Station setup." | One sentence covers rows 14 to 17. |
| 15 | FKEYS | F6 Opens Search in Station setup. | The same sentence. | |
| 16 | FKEYS | F7 Opens Activity in Station setup. | The same sentence. | |
| 17 | FKEYS | F9 Opens routing rules in Station setup. | The same sentence. | |
| 18 | MSG-PENDING | `d` Discards a message with format errors (errors list only). | | The screen's help for this action says "the selected format error". |
| 19 | GUIDE | 1-9 Opens a numbered related page. | | A key, not card text. Web offers it on the page (`screens/guide/Guide.tsx`). The card text does not say it. |
| 20 | GUIDE-ASK | Enter Asks the question you typed. Outside the box: back to the box. | | Already there: "Type your question and press Enter" and "Enter, outside the box, goes back to the box". |
| 21 | GUIDE-ASK | Esc Leaves the box. Then Left and Right change topic. | | A key, not card text. The CISA-FOG card says it. The GUIDE-ASK card does not. |
| 22 | GUIDE-ASK | 1-9 Picks a numbered choice the help offers. | | Already there: "Press 1 to 9 to pick one." |
| 23 | MSG-COMPOSE | Tab Moves to the next box. | | A key, not card text. It is in no Web key table, and the card text does not say it. |
| 24 | MONTHLY | Enter Reads the report from the month field. | | Already there: "Press Enter in the field. Read the report below it." |
| 25 | START | Enter Opens the form for the next step still to do. | | A key, not card text. The card text does not say it. |
| 26 | START | `t` Turns training on, to practice with sample traffic first. | | Already there: "Turn on training." |

## One other sentence that changed

MSG-VIEW said: "T is the only key on this screen that transmits. It names the route and asks first." This was wrong. Two actions on the
screen can transmit: Send again, and Got it + receipt. The card now says so.
