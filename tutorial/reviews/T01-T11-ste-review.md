# T01-T06 and T08-T11 STE review (independent)

Reviewer: ste-review worker 2, who did not write these lessons. Subject: `tutorial/lessons/T01..T06.ste.md` and `T08..T11.ste.md`
against the matching `.en.md`, row `new:ste`, Web pin c791693 (`lang/ste`, fetched read-only into `.t/src`). Date 2026-12-19.
T07 has its own review (`T07-ste-review.md`) and is not re-reviewed here. Terms were checked against T07 only for consistency.

## Basis and limit

No ASD-STE100 dictionary or specification is on this host. The local aids are the project's own short lists
(`mARScom-station/tools/ste/not-approved.txt`, `technical-names.txt`) and Web's `lang/ste` strings. The rules below come from my
knowledge of ASD-STE100 (Issue 9 layout). I cite rules by name, not by number, because I could not check the numbers. Where I doubt that a
word is approved, the finding says so and the word is not changed. A person with the dictionary must settle those.

Limits applied: procedural sentence 20 words or fewer; descriptive sentence 25 words or fewer; one instruction per sentence; active
voice; no -ing form used as a verb; articles present; one word for one thing. A script split each block into sentences and counted words,
and looked for -ing words, "was/were", and words on `not-approved.txt`.

A word that Web's own `ste` sheet already uses is a product term for this review. I mark it "Web term" and leave it. Web uses, for
example: "made-up traffic", "nothing goes on the air", "newest", "marks it as read", "the topic before", "takes effect now / from the next
start", "Stations heard", "linked", "fills in", "contains", "pick".

## Result

Every sentence is within the length limits. Longest sentence: 19 words (T11 `back-to-screen`, descriptive). No -ing verb ("anything" is a
pronoun). No word from `not-approved.txt`. Twenty-six findings. Fourteen are corrected in the STE source (16 edits: T08-1 covers three sentences, T09-1 and T09-2 one each). Twelve are open: ten for
the dictionary check or the English owner, and two notes with no action.

## Findings

IDs run per lesson: T01-1, T01-2, and so on. "Corrected" means the STE source was changed and `tools/tutorials.py build` was run.

### T01 Start a new box

| # | Where (T01.ste.md) | Rule | Finding | Action |
|---|---|---|---|---|
| T01-1 | block `type-call`, sentence 2 | Meaning: keep the English timing | English "Check it now." says to check before the next press. STE "Make sure that it is correct." lost "now". | Corrected: "Now make sure that it is correct." |
| T01-2 | block `set-call`, last sentence | Words and word order | "It says also:" puts the adverb after the verb. Web's `ste` uses "also" before the verb. | Corrected: "It also says:" |
| T01-3 | whole lesson (also T09, T11) | Words: one word for one meaning | "key" names a keyboard key ("Press {{key}}") and a cryptographic key ("makes the keys of your station"). The English has the same two meanings; "Keys" is also a product screen. | Not corrected. English owner and dictionary check: decide if one needs a second term. |

### T02 Practice with sample traffic

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T02-1 | `task` | Words: approved phrase | "See that nothing goes on the air." "See that" is not the STE phrase for the act; T01 and T09 use "Make sure that". "goes on the air" is a Web term (`screen-TRAINING.help`). | Corrected: "Make sure that nothing goes on the air." |
| T02-2 | block `turn-on`, sentence 1 | Clear reference | "turn it on": "it" can mean the row of the previous block as well as practice traffic. | Corrected: "turn practice traffic on" (the same words as T07's "turn radio silence on"). |
| T02-3 | `title` | Words: one word for one thing | Title says "sample traffic"; task and body say "practice traffic" and "made-up traffic". The English has the same three terms. Web's screen name is "Practice traffic". | Not corrected: the STE title follows the English. English owner: use "practice traffic". |
| T02-4 | block `start` | Words: approved words | "made-up" is a participle from a phrasal verb; I doubt it is approved. It is a Web term. | Not corrected. Check the dictionary. |

### T03 Read a received message

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T03-1 | block `pick-row` | Clear meaning | "until you do" replaces a verb phrase. | Corrected: "until you pick one." |
| T03-2 | block `start` | Words: approved words | "newest" (superlative) may not be in the dictionary. Web term (`msg.keys.msg-activity.newest`). | Not corrected. Check the dictionary. |
| T03-3 | `title`, `task` | Words: participle as adjective | "received messages" uses "received" as an adjective. Web names the list "Received". | Not corrected. Check the dictionary. |

Block `open-message`: "marks it as read" is a Web term (`msg-inbox.read.help`); left.

### T04 Send a routine message to one station

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T04-1 | block `confirm-send`, sentence 3 | Meaning against the English | English: "waits in the outbox". STE: "stays", which drops the idea that the message waits to be sent. "wait" is approved. | Corrected: "The message waits in the outbox." |
| T04-2 | block `type-text` | Words: phrasal verb | "fills in" is a phrasal verb. Web uses it ("The core fills in the fields"). | No change. Note only. |

The STE rewrites "unless you change it" to "if you do not change it" and "the rest" to "the other items". Both are correct.

### T05 Check that a sent message arrived

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T05-1 | `title` | Words: participle as adjective | "a sent message": "sent" is not an adjective in the dictionary I know. The body already says "a message that you sent". | Corrected: "Check if a message that you sent arrived". |

Body: no finding. "It has three separate marks" is a good STE rewrite of "keeps three marks apart".

### T06 See whether the station is linked

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T06-1 | `title` | Words: approved words | "whether" is not approved; the body and the task already use "if". | Corrected: "See if the station is linked". |

Body: no finding. "linked" is a Web term (`strip.link.help`). The English "not the link now" is split correctly into two sentences.

### T08 Find a station heard today

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T08-1 | `task`, block `start` sentence 3, block `open-heard` last sentence | Verbs: active voice | "was last heard" and "was heard today" are passive. The task also read "the time of the last time each station was heard". | Corrected: "Find when the box last heard each station."; "shows the time when the box last heard each station"; "If the box heard the station today, ...". |
| T08-2 | `title`, block `start` ("stations heard") | Words: participle as adjective | "a station heard today" and "stations heard" use "heard" after the noun. "Stations heard (HEARD)" is a Web screen name. | Not corrected. Note: the title is the only place that is not a screen name. |

### T09 Load a key tape

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T09-1 | block `confirm-load`, sentence 2 | Words: participle as adjective | "the list of keys held" (same words as in block `open-keys`: "the box holds"). | Corrected: "the list of keys that the box holds." |
| T09-2 | block `confirm-load`, last sentence | Words: participle as adjective | "a held key". | Corrected: "a key that the box holds". |
| T09-3 | block `open-keys` | Words: approved words | "Note" as a verb: I believe only the noun is approved. Unverified. | Not corrected. Check the dictionary; "Read" is the fallback. |

The 'key' double meaning is T01-3.

### T10 Change a setting

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T10-1 | block `find` | Words: approved words | "a label that holds the text": a label does not hold, it contains. Web uses "contains". | Corrected: "a label that contains the text". |
| T10-2 | block `change` | Words: approved words; one word for one thing | "the present value": "present" as an adjective is doubtful. The next block says "the old value". | Corrected: "The box opens. It has the old value in it." |
| T10-3 | blocks `find`, `leave-find`, `change` | Words: one word for one meaning | "box" means the device ("The box asks") and an input field ("A box opens", "leave the box"). The English and Web do the same. | Not corrected. English owner. |
| T10-4 | block `confirm-set` | Words: one term (Web) | Prose says "takes effect at the next start"; Web's screen says "takes effect from the next start". "at" and "from" are not the same. | Not corrected: the STE follows the English. English owner. |

### T11 Ask for help

| # | Where | Rule | Finding | Action |
|---|---|---|---|---|
| T11-1 | block `no-answer`, sentence 2 | Meaning against the English | English: "cannot reach help". STE: "cannot get help": loses the connection sense. Web uses "cannot reach". | Corrected: "If the box cannot reach help". |
| T11-2 | block `go-ask` | Words: approved words | "the topic before" is the English wording and Web's key help (`topic-prev.help`); "previous" is also a Web term. Unverified. | Not corrected. Check the dictionary. |
| T11-3 | blocks `start`, `read-answer` | Descriptive text: clear meaning | "The help agent sees" and "The answer comes under" are figurative. Understandable. | No change. Note only. |

Body otherwise: "It does not send anything. It does not change anything on the station." is a correct split of the English "and".

## Meaning check against the English

Every block of T01-T06 and T08-T11 carries the English meaning. Three STE sentences lost a part of it; all three are corrected: "now" in T01
(T01-1), "waits" in T04 (T04-1) and "reach" in T11 (T11-1). The other differences are STE style and keep the meaning: "unless" to
"if ... not" (T04), "keeps three marks apart" to "has three separate marks" (T05), "Type X in the To box" to "In the To box, type X"
(T04), and the "If ..., ..." order of conditions (T01, T10, T11). Consistency with T07: "turn ... on" has the same form in T02 and T07
("turn practice traffic on", "turn radio silence on"); "Look at the status strip" is the same in T05, T06 and T07.

## Count by rule

- Words (approved word, one term, participle as adjective, word order, phrase): 19 (T01-2, T01-3, T02-1, T02-3, T02-4, T03-2, T03-3,
  T04-2, T05-1, T06-1, T08-2, T09-1, T09-2, T09-3, T10-1, T10-2, T10-3, T10-4, T11-2)
- Verbs (active voice): 1 (T08-1)
- Meaning against the English: 3 (T01-1, T04-1, T11-1)
- Clear reference or meaning: 3 (T02-2, T03-1, T11-3)

Corrected (14): T01-1, T01-2, T02-1, T02-2, T03-1, T04-1, T05-1, T06-1, T08-1, T09-1, T09-2, T10-1, T10-2, T11-1.

Open (12): T01-3, T02-3, T02-4, T03-2, T03-3, T04-2, T08-2, T09-3, T10-3, T10-4, T11-2, T11-3.
For the English owner: T01-3, T02-3, T10-3, T10-4. For the dictionary check: T02-4, T03-2, T03-3, T08-2, T09-3, T11-2.
Notes with no action: T04-2, T11-3.

The review ledger records this reviewer for every block of T01-T06 and T08-T11, with the open IDs of that lesson named.
