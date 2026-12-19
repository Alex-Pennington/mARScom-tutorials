# T07 STE review (independent, second review)

Reviewer: ste-review worker, who did not write T07. Subject: `tutorial/lessons/T07.ste.md` against `T07.en.md`, row `new:ste`,
Web pin c791693. Date 2026-12-19.

## Basis and limit

No ASD-STE100 dictionary or specification is on this host. The only local aids are the project's own short lists
(`mARScom-station/tools/ste/not-approved.txt`, `technical-names.txt`) and Web's `lang/ste` words. The rule names below come from my knowledge of
ASD-STE100 (Issue 9 layout). I cite rules by name, not by number, because I could not check the numbers. Where I
doubt that a word is approved, the finding says so and is not corrected. A person with the dictionary must settle those.

Limits applied: procedural sentence 20 words or fewer; descriptive sentence 25 words or fewer; one instruction per sentence; active voice;
no -ing form used as a verb; articles present; one word for one thing.

## Result

Every sentence is within the length limits (longest: 9 words). No passive voice, no -ing verb ("standing" is a product term in
`technical-names.txt`), no missing article. Eight findings. Three are corrected in the STE source. Five are left (one note, one English-file fix, three for the English owner or the dictionary check).

## Findings

| # | Where (T07.ste.md) | Rule | Finding | Action |
|---|---|---|---|---|
| 1 | block `confirm-emcon`, line 28, sentence 3 | Words: approved words and parts of speech | "stops all transmissions": English says "sends" as a noun, which STE does not allow, and the first STE draft swapped it for "transmissions", whose noun status I cannot confirm. Web's own `ste` sheet says "the core sends nothing" (`act.emcon.on.done`). | Corrected: "The station sends nothing." |
| 2 | `title` (line 3), `task` (line 5), block `confirm-emcon` sentence 1 | Words: one word for one meaning (use the screen's term) | The screen asks "Turn radio silence (EMCON) ON?" and the English says "turn it on". The STE said "start radio silence". The operator sees two words for one act. | Corrected: "turn radio silence on" in title, task and block. |
| 3 | block `settings`, line 20 | Punctuation: end each sentence with a full stop | "It shows **...**" has no final stop. The English has the same fault. | Corrected: stop added after the bold text. English left to its owner (finding 8). |
| 4 | block `confirm-emcon`, last sentence | Procedures: give the steps in the order of doing; one instruction per sentence | "Read the question before you confirm." comes after "Press {{key}} ...", so it says to read after the press. Step `emcon-on` already says "Read the question." The English has the same order. | Not corrected: STE must follow the English. English owner: move or drop the sentence. |
| 5 | block `confirm-emcon`, last sentence | Words: approved words | "confirm" as a verb: I believe it is not an approved verb, and here it points at the key press without saying so. Unverified. | Not corrected. Check the dictionary; if refused, the English owner words it "before you press {{key}}". |
| 6 | block `confirm-emcon`, sentence 4 | Words: approved words | "cancels": I am not sure the verb is approved. Web's `ste` sheet uses the technical word "revokes" for this act. Unverified. | Not corrected. Check the dictionary. |
| 7 | block `confirm-emcon`, sentence 5 | Descriptive text: clear meaning | "The old grants stay off." means "no grant comes back on its own" (Web `act.emcon.off.l2`). It is understandable, so I left it. | No change. Note only. |
| 8 | `T07.en.md` line 20 (English) | Punctuation | Same missing stop as finding 3. | Not touched (outside my scope). |

Also noted, not an STE finding: `{{screen}}` renders "Settings (SETTINGS)" in blocks 3, a Web label string. It is not T07 prose.

## Meaning check against the English

Block `start`, `station-setup`, `emcon-on`: same meaning, same words as the English or simpler ("Look at" for "Check", "shows" for "reads"). Block `settings`: same meaning
after finding 3. Block `confirm-emcon`: same meaning; "The station sends nothing" matches "stops all sends"; the English "and" join is split into two sentences, which is
correct STE. The task line drops "read it" and says "Look at the status strip": same act.

## Count by rule

- Words (approved word, one term): 4 (findings 1, 2, 5, 6)
- Punctuation: 2 (findings 3, 8; one is in the English file)
- Procedures (order of steps): 1 (finding 4)
- Descriptive text (clarity): 1 (finding 7, no change)

Corrected: 1, 2, 3. Open: 4, 5, 6 (and 8 in English). The review ledger records this reviewer for all five blocks, as reviewed
with findings 4, 5, 6 open.
