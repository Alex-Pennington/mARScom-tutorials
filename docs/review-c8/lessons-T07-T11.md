# Accuracy review: lessons T07 to T11 (English) against candidate 8

Code of record (read only):

- `W:` = `/home/user/marscom-tutorials/.t/c8/mARScom-web` (rev d42e1249)
- `A:` = `/home/user/marscom-tutorials/.t/c8/mARScom-apps` (rev 798c1df3)

Lesson sources: `tutorial/lessons/T07..T11.en.md`, walks `e f g h ask`, rendered text `tutorial/build/new-en/T07..T11.md`
(built from Web cf58a29f).

How I checked: I read the screen components, key handlers, sheets, language files, the confirm code and the core's C++.
I ran no screen and no core. Every finding is from code I read. Where the code does not decide a point I say "not determinable".

## Rendered words and keys against C8

I compared every key and every quoted tag in records `e f g h ask` (row new:en) with C8's `sheets/new` and `lang/en/new`.

- `sheets/new` did not change between cf58a29f and d42e1249 (`git diff --quiet` on `sheets`). Every key and label in the
  five rendered lessons is still right.
- Every quoted screen word in the five rendered lessons has the same text in C8's `lang/en/new`.
- So no rendered word or key is stale. The findings below are about behaviour. The largest one (T07-1) comes from a C8 change
  in the core, not from a changed word.

## Counts

| Lesson | Steps | Steps with no finding | wrong | incomplete | missing-instruction | minor |
|---|---|---|---|---|---|---|
| T07 | 5 | 0 | 1 | 3 | 2 | 1 |
| T08 | 3 | 2 | 0 | 1 | 1 | 0 |
| T09 | 9 | 4 | 1 | 2 | 2 | 1 |
| T10 | 12 | 5 | 1 | 4 | 5 | 2 |
| T11 | 9 | 1 | 1 | 3 | 3 | 2 |

"Steps with no finding" means: screen, route, key, quoted words and result all match the code, and I found no failure the
operator must be told about. A step with a finding can still have correct keys and words.

---

## T07 Turn radio silence (EMCON) on

Checked and correct, 0 steps without a finding. What is correct inside the steps: the layer key and its label; SETTINGS opens with
its letter from the start screen in Station setup only (`W:src/screens.ts:86`, `W:src/keys.ts:113-117`); the radio silence key
on SETTINGS (`W:sheets/new/radio.json` table `radio-SETTINGS`, `emcon-on`; `W:src/screens/parity/Settings.tsx:293-295`);
the question "Turn radio silence (EMCON) ON?" (`W:lang/en/new/settings.json:93`); the yes key; the strip words
"radio silence ON (EMCON)" (`W:lang/en/new/frame.json:559`); "stops all sends and cancels all standing grants"
(`W:lang/en/new/settings.json:95-97`, `A:appliance/docs/api.md:2835-2837`, `:3878`).

### T07-1 — step `start` — wrong (under C8)

- Lesson: "Check the status strip. It shows **{{read:st-emcon}}**." (renders "EMCON off"; the walk note says "power-on: the start screen")
- Code: each start of the core is in radio silence. `EmconHold()` calls `by_start()`, which sets it on with cause `restart`
  (`A:appliance/src/emcon.h:36`, `A:appliance/src/emcon.cpp:15-18`; `A:appliance/docs/api.md:2839-2844`).
  The strip then shows "radio silence ON (EMCON): station restarted" (`W:src/frame/parts.tsx:346,356`,
  `W:src/core/emcon.ts:22-23`, `W:lang/en/new/frame.json:561`). SETTINGS shows the row as ON and a second line
  "Radio silence is ON because the station started again. Messages and settings did not change."
  (`W:src/screens/parity/Settings.tsx:321-322`, `W:lang/en/new/radio.json:519`). The guide card says the same
  (`A:guide/EMCON.page:15-16`).
- Result: at power-on the lesson's first statement is false, and the lesson has nothing left to do. The strip reads
  "EMCON off" only after an operator released radio silence.
- Proposed wording (the placeholders stay; add a second read for the restart words, tag `strip.emcon-on-restart`):
  "Check the status strip. After a station start it shows **{{read:st-emcon-restart}}**: each start turns radio silence on.
  If it shows **{{read:st-emcon}}**, radio silence is off. Do this lesson only when radio silence is off."

### T07-2 — steps `start`, `settings`, `emcon-on`, `confirm-emcon` — incomplete (training mode)

- Lesson: says nothing about Practice traffic.
- Code: while Practice traffic is on, the strip shows "practice EMCON off" / "practice radio silence ON (EMCON)"
  (`W:src/frame/parts.tsx:356`, `W:lang/en/new/frame.json:558,560`). The key on SETTINGS acts on the practice copy only
  (`W:src/core/emcon.ts:15-18`, `A:appliance/src/api_server.cpp:3096`, `A:appliance/docs/api.md:2873-2877`).
  The question is "Turn radio silence (EMCON) ON in the practice copy only?" with the first line
  "Practice only. This does not silence the real station." (`W:src/screens/settings/acts.ts:563-567`,
  `W:lang/en/new/settings.json:405,412`). The line after the yes is a warning, for example "Practice only. The real station is
  NOT silent: its radio silence is OFF. To silence it: turn Practice traffic off, then press {key}."
  (`W:src/screens/settings/acts.ts:540-545`, `W:lang/en/new/settings.json:406-408`).
- Result: an operator who does this lesson with Practice traffic on does not silence the real station. None of the lesson's
  quoted words appear.
- Proposed wording (new sentence in `start`): "Do this with Practice traffic off. With Practice traffic on, the key
  changes the practice copy only. The real station is not silenced."

### T07-3 — step `emcon-on` — incomplete (safety)

- Lesson: "If radio silence is off, press {{key}}. Read the question."
- Code: the same key is `emcon-off` when radio silence is on (`W:src/screens/parity/Settings.tsx:293`). It then asks
  "Continue, and turn radio silence (EMCON) OFF?" and lists what waits and which automatic modes are on
  (`W:src/screens/settings/acts.ts:569`, `W:src/confirm/controller.ts:528-542`, `W:src/core/emcon.ts:43-58`,
  `W:lang/en/new/settings.json:77`). A yes there releases radio silence and the queue goes out
  (`W:lang/en/new/settings.json:80`).
- Result: the lesson says what to do when it is off, and does not say what to do when it is on. The next step says
  "Press {{key}} to turn it on" without a check that the question is the ON question.
- Proposed wording: "If the row reads ON, do not press the key: radio silence is on already. If it is off, press {{key}}.
  The question must read **{{read:confirm}}**. If the question asks to turn radio silence OFF, press {{key:confirm.no}}."
  (the key placeholders stay; the second one is the confirm table's `no`).

### T07-4 — step `confirm-emcon` — missing-instruction

- Lesson: "Press {{key}} to turn it on. Look for **{{read:st-emcon}}** on the status strip."
- Code, what can go wrong:
  - Any key that is not the yes key answers No; a click on Yes does nothing but flash "press y on the keyboard: a click never says yes"
    (`W:src/confirm/protected.ts:42-58`, `W:src/confirm/ConfirmPanel.tsx:45-49,74-79`). After a No the line reads
    "No: nothing was done" (`W:src/confirm/controller.ts:956`, `W:lang/en/new/frame.json:164`).
  - A yes pressed less than 0.3 s after the question shows is dropped: "that y came before the question: press y again"
    (`W:src/confirm/protected.ts:19,49`, `W:lang/en/new/frame.json:201`).
  - No connection to the station program: the key is refused, "the core is down: nothing can be changed until it is back"
    (`W:src/frame/guards.ts:32`, `W:lang/en/new/frame.json:322`), or after the yes "radio silence not turned on: the core is down"
    (`W:src/confirm/controller.ts:663-666`).
  - The core does not report it on: "radio silence not turned on: ..." (`W:src/screens/settings/acts.ts:549-553`).
  - Success line: "radio silence ON (EMCON): nothing is sent; every standing grant is revoked"
    (`W:lang/en/new/settings.json:94`). The walk reads it (`act.emcon.on.done`), the lesson does not use it.
- Proposed wording: "Press {{key}}. Only this key on the keyboard says yes. Each other key says no, and the line then reads
  **{{read:no-line}}**: start again at the step before. The line reads **{{read:help-line}}** when radio silence is on.
  If the line starts with **{{read:refused}}**, radio silence is not on: read the reason and do the step again."
  (new reads: `confirm.no-nothing-done`, `act.emcon.on.done`, `act.emcon.on.refused`.)

### T07-5 — step `confirm-emcon` — incomplete

- Lesson: "The station stops all sends and cancels all standing grants. The old grants stay off."
- Code: correct as far as it goes. Not said: ACKs stop too; messages stay queued and nothing is lost
  (`W:lang/en/new/settings.json:95`, `A:guide/EMCON.page:7-8`); receiving goes on (`A:guide/EMCON.page:8`);
  to turn it off later the station asks a question that shows what waits (`A:appliance/docs/api.md:2846-2871`).
- Not determinable: the core code that revokes the grants when radio silence goes on. `A:appliance/src/core.cpp.in:730`
  holds only the marker `// @network emcon`; the body is not in the checkout. The statement rests on
  `A:appliance/docs/api.md:3878,3905-3906` and the screen's own line.
- Proposed wording: "The station sends nothing, ACKs included. Messages stay in the queue. The station still receives.
  All standing grants are cancelled, and they stay off when you turn radio silence off: you give each one again."

### T07-6 — step `station-setup` — missing-instruction

- Lesson: "Press {{key}} for {{label}}." (T08, T09 and T10 add "The layer shows **{{read:layer}}**"; T07 does not, though
  walk `e` has the read.)
- Code: the layer key toggles. In Station setup it goes back to Operate and closes station screens
  (`W:src/frame/guards.ts:54`, `W:src/state/frame.ts:242-258`). In Operate the SETTINGS letter is refused with
  "Settings (SETTINGS) is under Station setup: press F8 first" (`W:src/App.tsx:419-420`, `W:lang/en/new/frame.json:290`).
- Proposed wording: "Press {{key}} for {{label}}. The layer shows **{{read:layer}}**. If it shows that already, do not press the key."

### T07-7 — whole lesson — minor

- Code: the EMCON function key turns radio silence on at once, with no question, from each screen and both layers
  (`W:src/App.tsx:324-331`, `W:src/confirm/controller.ts:322-333`, `W:sheets/new/frame.json:48`, help text
  "Turn on radio silence (EMCON) now. Press again and confirm with y to turn it off."; `A:guide/EMCON.page:18`).
  The lesson teaches only the slower way. A sentence can name the fast way (key placeholder `{{key:fkeys.emcon}}`).

---

## T08 Find a station heard today

Checked and correct, 2 of 3 steps: `start` (the Contacts panel, `W:src/screens/Main.tsx:247-256`, shows at most 10 stations,
`W:src/screens/main/panels.ts:59,76`, so "to see all of them, go to the full list" is right) and `station-setup`.
In `open-heard` the key, the screen name, the help line and the column head all match
(`W:sheets/new/frame.json:153`, `W:src/screens.ts:73`, `W:lang/en/new/frame.json:396-397`, `W:lang/en/new/radio.json:151`).

### T08-1 — step `open-heard` — incomplete

- Lesson: "A station heard today shows a time and no day."
- Code: "today" is the UTC day, not the local day. Today reads `HH:MMZ`; before that `DD HH:MMZ`
  (`W:src/screens/radio/common.ts:27-37`, `W:lang/en/new/radio.json:12-13`). A favourite not heard yet reads "not heard yet"
  and is listed last (`W:src/screens/radio/Heard.tsx:84`, `W:lang/en/new/radio.json:154`).
- Proposed wording: "The time is UTC and ends in Z. A station heard today (UTC) shows a time and no day. A station heard before
  today shows the day of the month, then the time. A favourite that was not heard shows **{{read:heard-never}}**."

### T08-2 — step `open-heard` — missing-instruction

- Code, what the operator can see in place of the list:
  - Favourites only. The screen remembers this choice in the session (`W:src/screens/radio/Heard.tsx:54,58`). The source line
    then ends "; favourites only (f: all)" (`:103`, `W:lang/en/new/radio.json:156`), and the list can read
    "no favourites on this box" (`:106`, `radio.json:144`). The key that shows all stations is `radio-HEARD.fav-all`.
  - "no station heard yet" (`radio.json:143`), "reading…" (`radio.json:307`).
  - "the stations can't be read: {why}" (`Heard.tsx:101`, `radio.json:141`); the list is then the last good read, greyed (`:57,97`).
  - On the start screen the panel reads "no stations heard" or "reading the stations heard..." (`W:src/screens/Main.tsx:250`).
- Proposed wording: "If the line above the list says favourites only, press {{key:radio-HEARD.fav-all}} to see all stations.
  If the list says that no station was heard, no station was heard: this is not a fault. If a red line says the stations
  cannot be read, press {{key:radio-HEARD.again}} to read again."
- Not determinable: what HEARD lists while Practice traffic is on (I did not find what the practice station answers to `heard_stations`).

---

## T09 Load a key tape

Checked and correct, 4 of 9 steps: `start`, `station-setup`, `load-tape` (`W:src/screens/keys/Keys.tsx:150`), `paste-tape`
(masked box, focused when it opens, `Keys.tsx:49,86-88,196-197`). Also correct: KEYS is in Station setup only
(`W:src/screens.ts:98`); the question "Type LOAD, Enter, then y to load it." (`W:src/screens/settings/acts.ts:342-348`,
`W:lang/en/new/settings.json:126`); the result line starts "loaded" (`settings.json:127`).

### T09-1 — step `confirm-load` — wrong

- Lesson: "The new key is now in the list of keys held. The keys in use do not change. This lesson does not show how to put a
  held key into use."
- Code: there is no operator step that puts a held key into use. A key is in use when its period is current:
  state is `next`, `current` or `receive only` by the clock (`A:appliance/src/keys.cpp:663`), and the keys the box sends with are
  the current ones (`A:appliance/src/keys.cpp:683-688`; shown as "In use now" from `rally_status.keys_now`,
  `A:appliance/src/api_server.cpp:2426-2432`, `W:src/screens/keys/Keys.tsx:178-180`). A tape whose key is current now changes
  "In use now" at once; a key for a later period goes into use by itself at its start time. The question's own line says
  "Its keys go into use on this box." (`W:lang/en/new/settings.json:124`). The guide card: "a key that is current today
  shows under 'In use now' at once" (`A:guide/KEYS.page:22-24`).
- Source of the error: walk `g` notes that the stub answers a fixed `keys_now`; the lesson states the stub's behaviour as the box's.
- Proposed wording: "The keys of the tape are now in the list of keys held. A key that is for today is in use at once: it shows
  in the line of keys in use. A key for a later day stays in the list of keys held and goes into use by itself on its day.
  There is no key to press for this."

### T09-2 — step `confirm-load` — incomplete

- Lesson: "The line starts with the word **{{read:help-line}}** The new key is now in the list of keys held."
- Code: a line that starts "loaded" can report that no key was added. The line is
  "loaded: tape X for NET (label): N key(s) added, M held already, K expired" (`W:src/screens/settings/acts.ts:333-340,352`,
  `W:lang/en/new/settings.json:127,138`). A key past its time is counted as expired and not kept; a key held already is not
  added again (`A:appliance/src/keys.cpp:606-626`).
- Proposed wording: "The line starts with the word **{{read:help-line}}** Read the numbers in the line: how many keys were added,
  how many the box held already, and how many were too old. If no key was added, the tape gave the box no new key."

### T09-3 — steps `submit-tape`, `confirm-load` — missing-instruction (refusals)

- Code:
  - Empty box: "not loaded: paste the key tape in the box" (`W:src/screens/keys/Keys.tsx:125`, `W:lang/en/new/bbs.json:560`); the box stays open.
  - The core refuses the tape: "not loaded: key tape not loaded: {reason}" (`W:src/screens/settings/acts.ts:353`,
    `A:appliance/src/api_server.cpp:3521`). Reasons in the core: the text is not a tape; the tape is for another cipher
    (`A:appliance/src/keys.cpp:584-588`); "key X is already held from another tape: zeroize tape T first if this one replaces it" (`:598-604`).
  - No reply: "unknown: the core may have loaded it (...); g reads it again" (`W:src/screens/settings/rows.ts:233-234`, `W:lang/en/new/settings.json:525`).
- Proposed wording: "If the line starts with **{{read:not-loaded}}**, the box did not load the tape. Read the reason in the line.
  If the line starts with **{{read:unknown}}**, press {{key:keys.again}} and read the list of keys held."

### T09-4 — steps `type-word`, `go-on`, `confirm-load` — missing-instruction (the typed word and a no)

- Code: the word is taken from keyboard keys only; a paste types nothing (`W:src/confirm/protected.ts:77-86`). A wrong word and
  Enter flashes "not what is asked for: type it exactly, then Enter" (`W:src/confirm/ConfirmPanel.tsx:67`,
  `W:lang/en/new/frame.json:171`). Esc, or each key that is not the yes key after the word, answers No: "No: nothing was done"
  (`W:src/confirm/protected.ts:80`, `:52`, `W:src/confirm/controller.ts:956`). The tape box is closed before the question
  opens (`W:src/screens/keys/Keys.tsx:126-127`), so after a No the pasted tape is gone.
- Proposed wording (add to `go-on`): "If the box says the word is not exact, correct it and press {{key}} again."
  (add to `confirm-load`): "Only {{key}} says yes. If you press a different key, nothing is loaded and the tape text is gone:
  start again at the step that loads a tape."

### T09-5 — whole lesson — incomplete (training mode)

- Code: with Practice traffic on, `key_import` loads into the practice station's own keyring, never the real one
  (`A:appliance/src/training.cpp:134-137`, `A:appliance/docs/api.md:2576-2578`).
- Proposed wording (in `start`): "Do this with Practice traffic off. With Practice traffic on, the tape goes into the practice
  copy only, and the real station does not get the key."

### T09-6 — step `open-keys` — minor (new in C8)

- Lesson: "Note which keys the box holds and which it uses now."
- Code: the "In use now" line is drawn only when a key is current (`W:src/screens/keys/Keys.tsx:178-180`); no line means no key
  is in use. C8 adds a line "Published key, part of the station: ... It is not secret." apart from the tape keys
  (`Keys.tsx:185-187`, `W:lang/en/new/bbs.json:512-513`); a tape does not change it (`A:appliance/src/api_server.cpp:3614-3620`).
- Proposed wording: "If there is no line of keys in use, the box has no key for today. A published key has its own line.
  It is not secret and a tape does not change it."

---

## T10 Change a setting

Checked and correct, 5 of 12 steps: `start`, `station-setup`, `open-settings`, `leave-find` (Enter leaves the box and the text
stays, `W:src/screens/parity/Settings.tsx:334`), `type-value`. Also correct: the find, change and set keys
(`W:sheets/new/radio.json` table `radio-SETTINGS`); "Set it?" for an ungated row (`W:src/screens/settings/acts.ts:98`,
`W:lang/en/new/settings.json:197`); "takes effect from the next start" (`acts.ts:65`, `settings.json:209`).

### T10-1 — step `clear-value` — wrong

- Lesson: "Press {{key}} to delete the old value." (renders "Press Backspace")
- Code: the value box is a plain text input that only gets the focus (`W:src/screens/settings/parts.tsx:78-79`,
  `W:src/screens/parity/Settings.tsx:234-236`). Nothing selects the value. One press deletes one character. A setting with a
  list (yes/no, or a choice) opens a list, not a text box: there is nothing to delete, and the value is picked from the list
  (`parts.tsx:73-76`).
- Not determinable from the code: where the cursor is when the box opens (the walk note says after the value).
- Proposed wording: "Press {{key}} again and again until the old value is gone. One press deletes one character.
  If the box is a list, do not delete: pick the new value in the list with the arrow keys." (the key placeholder stays)

### T10-2 — step `set` — incomplete (gated settings ask a different question)

- Lesson: "Press {{key}} to set it. The box asks: **{{read:confirm}}**" (renders "Set it?")
- Code: "Set it?" is asked only for a row with gate none. A row with gate confirm asks "Type {value}, Enter, then y to set it."
  and the value is typed again on the question (`W:src/screens/settings/acts.ts:95-98`, `W:lang/en/new/settings.json:229`).
  Gate confirm rows: Station call and Key by CAT command in the core (`A:appliance/src/settings.cpp:69,110`), and Web holds
  the same gate on Modem mode, PTT line, Expire after and Hold incomplete parts (`W:src/screens/settings/rows.ts:106-109`).
  The row shows its gate in the "Class, gate" column (`W:src/screens/settings/parts.tsx:26`).
- Proposed wording: "Press {{key}} to set it. For most settings the box asks: **{{read:confirm}}** For a setting whose row says
  confirm, the box tells you to type the new value again and press Enter first."

### T10-3 — step `set` — incomplete (code defect in the typed check; found by reading, not by a run)

- Code: the typed check stores each typed letter in upper case (`W:src/confirm/protected.ts:84`) and then compares it exactly with
  the value to set (`:83`; the value is passed as typed, `W:src/screens/settings/acts.ts:95`, `W:src/confirm/ConfirmPanel.tsx:27,58`).
  A gated value that holds a lower-case letter can never match: the panel flashes "not what is asked for: type it exactly, then
  Enter" each time. Affected: Key by CAT command (values `yes`/`no`, `W:src/screens/settings/rows.ts:139`) and a Modem mode or
  station call typed in lower case. The tests type digits only (`W:e2e/settings.spec.ts:62-74`).
- This is a defect in Web, not in the lesson. Until it is corrected the lesson should not use such a setting as its example,
  and can say: "Type a value that has letters in capital letters."

### T10-4 — step `set` — missing-instruction (refusals before the question)

- Code:
  - Same value: "{label} is {value} already: nothing to set"; the box stays open (`W:src/screens/parity/Settings.tsx:257`, `W:lang/en/new/radio.json:540`).
  - Bad value: the box closes first, then the line says "not set: {why}" — "a whole number", "at least N", "at most N",
    "one of ...", "up to 200 characters" (`Settings.tsx:258-259`, `W:src/screens/settings/acts.ts:77-78`,
    `W:src/screens/settings/rows.ts:202-219`, `W:lang/en/new/settings.json:208`). The typed value is gone.
  - The row changed since it was read: "not set: {label} is no longer in the settings table" or "... gate changed since it was
    read; g reads it again" (`acts.ts:29-39`).
  - The label "New value (...)" in the box says what the value may be (`W:lang/en/new/settings.json:520`).
- Proposed wording: "The label of the box says what the value can be. If the line says **{{read:not-set}}**, the value was not
  accepted and the box is closed: read the reason, then do the change step again."

### T10-5 — step `confirm-set` — incomplete

- Lesson: "Press {{key}}. The line says when the new value takes effect. For a setting that takes effect at the next start,
  it says: **{{read:help-line}}**"
- Code: three endings: "takes effect from the next start", "takes effect now", "kept" (`W:src/screens/settings/acts.ts:65`,
  `W:lang/en/new/settings.json:204,207,209`). The line starts "{label} is {value}" (`acts.ts:63`). A key that is not the yes key
  answers No: "No: nothing was done" (`W:src/confirm/controller.ts:956`), and the typed value is gone (`Settings.tsx:258`).
  After the yes the core can still refuse: "not set: {reason}" (`acts.ts:62`), or
  "unknown: the core may have set it (...); g reads it again" (`W:src/screens/settings/rows.ts:233-234`).
- Proposed wording: "Press {{key}}. The line names the setting and its new value. Then it says when the value takes effect:
  now, or from the next start. If the line says **{{read:no-line}}** or starts with **{{read:not-set}}**, the setting did not
  change."

### T10-6 — step `confirm-set` — missing-instruction (training mode)

- Code: with Practice traffic on, the core refuses each settings change: "settings_set isn't done in training: turn training
  off first" (`A:appliance/src/api_server.cpp:2907-2913`); the line reads "not set: ..." (`W:src/screens/settings/acts.ts:62`).
- Proposed wording (in `start`): "Do this with Practice traffic off. With Practice traffic on, the station refuses each change of a setting."

### T10-7 — step `confirm-set` — missing-instruction (a next start means radio silence)

- Lesson: "Some take effect at the next start."
- Code: the value is kept and used from the next start (`W:lang/en/new/settings.json:30`, `A:appliance/src/settings.cpp:437`).
  Each start puts the station in radio silence and revokes the standing grants (`A:appliance/src/emcon.h:36`,
  `A:appliance/docs/api.md:2839-2844`). The lesson does not say that the operator must start the station again, or what that
  start does.
- Proposed wording: "A setting that takes effect at the next start does not change the station now. It changes when the
  station starts again. After each start, radio silence (EMCON) is on and the standing grants are off."

### T10-8 — step `pick-row` — incomplete

- Lesson: "Press {{key}} to pick the row of the setting."
- Code: the key picks the first row only when no row is picked (`W:src/screens/msg/common.ts:20-23`). SETTINGS remembers the
  picked row in the session (`W:src/screens/parity/Settings.tsx:204-205`); if that row is still in the found list the key
  moves to the next row. More than one setting can match the typed text (`:203`). The screen names the picked row:
  "Rows go by group: ... Picked: {group}, {label}." (`:342`, `W:lang/en/new/radio.json:531`).
- Proposed wording: "Press {{key}} until the line above the list names your setting after the word **{{read:picked}}**"

### T10-9 — step `change` — missing-instruction

- Code (`W:src/screens/parity/Settings.tsx:238-253`): no row picked: "pick a setting first: Up and Down move, a click selects";
  a locked row: "{label} is locked: {why}" and nothing opens; the services row opens the services pick; the "Calls in each
  service" row opens the calls box; the Cipher row goes to KEYS.
- Proposed wording: "If the line says the setting is locked, you cannot change it here: pick a different setting. If a different
  box opens, press {{key:radio-SETTINGS.close}} and pick a setting whose row shows a value."

### T10-10 — step `type-find` — missing-instruction

- Lesson: "Type {{typed}}." (renders "the first words of the label")
- Code: the list keeps each setting whose label holds the text at any place, not only at the start
  (`W:src/screens/parity/Settings.tsx:202-203`). No match: "No setting's label holds what you typed. Clear the box to see them
  all." (`:348`, `W:lang/en/new/radio.json:527`); the pick key then does nothing (`W:src/screens/msg/common.ts:18`).
- Proposed wording: "Type some words of the label. If the list is empty, the words are not in a label: go back into the box and correct them."

### T10-11 — step `find` — minor

- Lesson: "Press {{key}} to find a setting. A box opens."
- Code: the Find box is always on the screen; the key puts the cursor in it (`W:src/screens/parity/Settings.tsx:296,329-336`).
- Proposed wording: "Press {{key}} to find a setting. The cursor goes into the Find box."

### T10-12 — step `confirm-set` — minor

- Lesson: "The row shows the new value and when it takes effect."
- Code: the row adds " (from the next start)" only while a saved value waits for a start (`W:src/screens/settings/parts.tsx:23`).
  For a setting that takes effect at once the row shows the value only; the line under the list says "applies at once" or
  "applies at the next start" for the picked row (`parts.tsx:53-56`).
- Proposed wording: "The row shows the new value. If the value waits for the next start, the row says so. The line under the
  list says when the picked setting takes effect."

---

## T11 Ask for help

Checked and correct, 1 of 9 steps with no finding (`type-question`: the Ask box has the focus when the topic shows,
`W:src/screens/guide/Guide.tsx:209-213`). Also correct: the topic-before key from the first topic reaches Ask
(`Guide.tsx:152-158,351`); Enter asks (`:470`); "Waiting for the answer. This can take some minutes." (`:437`);
the answer under "Help:" (`:436`); the two no-answer lines (`:439-442`, `A:appliance/src/help_ask.cpp:248-263`);
"sends nothing and changes nothing" (`A:appliance/src/api_help.cpp:70-73`); outlines numbered on the screen you came from
(`W:src/frame/help-marks.tsx:93-136`).

### T11-1 — step `clear-marks` — wrong on each screen except the start screen

- Lesson: `start` says "Go to the screen you have a question about." `clear-marks` says "Press {{key}} again to clear the outlines."
- Code: the frame clears the outlines on Esc only when Esc reaches the frame as "back" (`W:src/App.tsx:414`). A screen whose
  action bar binds Esc gets the key first (`W:src/keys.ts:107` is before `:109`). SETTINGS, KEYS, HEARD and most screens bind
  Esc to Back (for example `W:src/screens/parity/Settings.tsx:275-276`, `W:src/screens/radio/Heard.tsx:74`). There the second
  Esc leaves the screen; the outlines go because the screen changed (`W:src/frame/help-marks.tsx:98-101`). The start screen
  binds no Esc, so the lesson is right there only (the walk is from MAIN).
- Proposed wording: "Press {{key}} again to clear the outlines. On the start screen you stay on the screen. On other screens
  this key also goes back one screen."

### T11-2 — step `start` — incomplete (what the help agent gets)

- Lesson: "The help agent sees the interface text of that screen. It never sees the text of messages, keys, recordings or calls."
- Code: the screen snapshot is as the lesson says (deny by default; `W:src/frame/screen-snapshot.ts:29-47,60-67,87`). But the
  request also carries the question exactly as typed, cut in length only (`A:appliance/src/help_ask.cpp:140`), and station
  facts: unit name, build, version, profile, language, services, EMCON on or off, radio and receiver models, present faults
  (`A:appliance/src/help_ask.cpp:137-156`, `A:appliance/src/api_help.cpp:22-68`). So message text, a key or a call that the
  operator types in the question does go to the help agent. The guide card says so (`A:guide/GUIDE-ASK.page:19-23`).
- Proposed wording: "The help agent gets your question as you type it. It also gets the interface text of that screen and some
  facts about the station: its unit name, software version, services, radios, radio silence and faults. It takes no message
  text, keys, recordings or calls from the screen. Do not type them in your question."

### T11-3 — step `no-answer` — incomplete (a third case)

- Lesson: names two cases.
- Code: a third line, in red, shows when the call itself fails: "guide: {why}" or "the guide is not served by this core"
  (`W:src/screens/guide/Guide.tsx:75-78,438`). Reasons in the core: "help-unit is not set: ..." (`A:appliance/src/api_help.cpp:80-84`),
  "not asked: ..." (`:109-111`); in Web, no reply in 340 s (`W:src/core/api.ts:27,283`). The "cannot be reached" line can come
  after a wait of up to 330 s (`A:appliance/src/api_help.cpp:89,114`, `help_ask.cpp:255`).
- Proposed wording (add): "If a red line that starts with **{{read:guide-failure}}** shows, the station could not ask. Tell the
  station technician what the line says. The answer or one of these lines can take some minutes."

### T11-4 — step `read-answer` — incomplete (choices and more questions)

- Code: an unclear question gets numbered choices, "Press a number to pick one. Or type a new question."
  (`W:src/screens/guide/Guide.tsx:136-145,455-464`, `W:lang/en/new/frame.json:270`). After an answer: "Press Enter to ask more.
  Press N for a new conversation." (`Guide.tsx:365-366,465`, `frame.json:268`). The walk lists the choices as not shown by the stub.
- Proposed wording: "If the answer gives numbered choices, press the number of the one you want. To ask more, press
  {{key:guide.ask-next}} and type. To start again, press {{key:guide.new-conversation}}."

### T11-5 — steps `send-question`, `back-to-screen` — missing-instruction (leaving loses the answer)

- Code: the conversation is held in the guide screen only (`W:src/screens/guide/Guide.tsx:170-171`). A reply that comes after
  the guide was left is dropped (`:236`), and so are its outlines (`:238-241`). The guide card: "Leaving GUIDE starts fresh:
  the conversation is not kept" (`A:guide/GUIDE-ASK.page:28`). An empty question is not sent (`Guide.tsx:226-227`).
- Proposed wording (in `send-question`): "Stay in the guide until the answer comes. If you leave, the answer is lost."
  (in `back-to-screen`): "Read the answer first. When you go back, the guide does not keep it."

### T11-6 — step `open-guide` — missing-instruction

- Lesson: "Press {{key}} to open the guide." (renders "?")
- Code: with the cursor in a text box the key is typed into the box and the guide does not open (`W:src/keys.ts:99-103`).
  The guide function key works from each screen and from a text box (`W:src/keys.ts:92`, `W:src/frame/guards.ts:53`).
- Proposed wording: "Press {{key}} to open the guide. If the cursor is in a text box, press {{key:fkeys.guide}}."

### T11-7 — step `back-to-screen` — missing-instruction

- Lesson: "Press {{key}} to go back to the screen you came from."
- Code: with the cursor in the Ask box, Esc only leaves the box (`W:src/keys.ts:100`; the screen's prompt: "Esc leaves the box",
  `W:lang/en/new/frame.json:272`). A second press goes back. The outlines line on the answer says how many parts are marked
  (`W:src/screens/guide/Guide.tsx:446`, `frame.json:267`); no such line means no outlines.
- Proposed wording: "Press {{key}} to go back. If the cursor is in the question box, press it two times."

### T11-8 — step `open-guide` — minor

- Lesson: "The box shows **{{screen}}**." (renders "Guide (GUIDE)")
- Code: the words "Guide (GUIDE)" are not drawn on the guide screen. The title bar draws the id `guide` and the plain name
  "Guide" (`W:src/frame/parts.tsx:76-78`, `W:sheets/new/frame.json:263-266`). The heading reads "Guide: {screen you came from}"
  (`W:src/screens/guide/Guide.tsx:391`, `W:lang/en/new/bbs.json:462`).
- Proposed wording: "The heading reads **{{read:guide-title}}** with the name of the screen you came from."

### T11-9 — step `go-ask` — minor

- Rendered: "Press ArrowLeft". The sheet gives this key no display name (`W:sheets/new/bbs.json:386-390`), and the screen's own
  prompt calls it "Left" ("Left and Right change the topic", `W:lang/en/new/frame.json:272`). T10 renders "Down" for the same
  kind of key. A `show` value in the sheet (Web's file) corrects it; the lesson text needs no change.

---

## Not determinable (collected)

- T07: the core code that revokes standing grants when radio silence goes on (`A:appliance/src/core.cpp.in:730`, marker only).
- T07: what happens to a send that is on the air at the moment radio silence goes on.
- T08: what HEARD lists while Practice traffic is on.
- T10: where the cursor is in the value box when it opens.
- T11: what a real help agent answers, its wait, and whether an answer outlines parts (as the walk already notes).
