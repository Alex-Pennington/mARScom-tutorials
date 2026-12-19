# Design: tutorials and guide cards made from the code

Moved into mARScom-tutorials from `docs/tutorials-from-code-design.md` (branch `design/tutorials-from-code`, 57824fe2, of the
archived greybeard-ale repository). The text below is that design with its paths updated. Rulings quoted in it are Alex's own words as
recorded there. The plan for moving the work is [move-plan.md](move-plan.md).

## How to read it in mARScom

Path map. `<web>` is mARScom-web, `<apps>` is mARScom-apps. Both are read at the pins in `tutorial/sources.json`.

| In the design | In mARScom |
|---|---|
| `apps/gale-web/src`, `sheets`, `lang`, `e2e` | `<web>/src`, `sheets`, `lang`, `e2e` |
| `apps/gale-web/src/core/core-guide/*.page` (the copy) | `<web>/src/core/core-guide/*.page` (the mirror) |
| the core's `guide/*.page`, `docs/guide.md`, `src/` | `<apps>/guide/*.page`, `<apps>/appliance/docs/guide.md`, `<apps>/appliance/src/` |
| `tutorial/lessons`, `records`, `build`, `captures` | the same folders in this repository (records and builds are generated) |
| `tools/tutorial_render.py`, `tutorial_check.py` | `tools/tutorials.py` and `tools/tutlib.py`, `tools/cardlib.py` |
| harness tiers T0, T1, the station step, `harness_targets.json` | not carried over (move-plan section 5). The one local command `verification/verify.sh` runs the checks that T0 held, and CI runs the same command. Live runs stay with the station lead. |

What the first hand-off built of this design:

| Design part | State |
|---|---|
| 5.2 homes, 5.3 the lesson (step names, keys by action, reads by tag, placeholders, lint) | Built for one walk. Walk specs live in `tutorial/walks/`; Web owns walks and should adopt them (see inventory). |
| 5.4 drift table | Built: records, rendered lessons and pictures are compared, and the lint refuses typed keys. |
| 5.5 guide cards (Keys block from the sheet, STE set, stale hash) | The stale report is built, and the card sources (English and STE) live in `tutorial/cards/` with a generator for Apps' `guide/` layout. The card text edits and the Keys block belong to Apps and Web. The reply fields are proposed in [contracts-guide-fields-proposal.md](contracts-guide-fields-proposal.md). |
| 5.6 captures | Provenance sidecars and their check are built. The picture tool is Web's and is not yet changed. |
| 5.7 two languages | Built for lessons (block hashes, review ledger) and cards (marker plus ledger). |
| 5.8 player and bundle | Not started. Waits for Alex's decision on where the player lives. |
| Phase 8 lesson text for every screen | Not started. |

Where this repository departs from the design: the stale marker for a translation is the English digest **and** a review ledger
(`tutorial/reviews.json`). The design had the digest alone. A digest alone is cleared by anything that rewrites the file, so
regeneration could mark unreviewed prose current. The ledger is written only by `tools/tutorials.py review`.

---

# Tutorials and guide cards made from the code: a design

Status: a proposal. Nothing here is built. It was written by a design worker on branch
`design/tutorials-from-code`, read against greybeard-ale main a231475c on 2026-12-17. Section 7 records
Alex's rulings of 2026-12-17 on its questions, as the coordinator relayed them. Sections 5 and 6
were changed to match. Section 9 is the review he asked for of where help shows on the screen. The
rest is the worker's proposal, not a ruling.

The task, as the coordinator's brief relays Alex's words of 2026-12-17: "I want to handoff building
the tutorials and guide cards. I want you to dispatch a worker on the fable model to design a system
... where the tutorials are created from the code they are offering. Have the agent gather resources
from across the internet and look at code maintenance best practices."

This page has nine parts:

1. What the roadmap already says.
2. What exists today.
3. What is already drifting.
4. What others do (web research, with sources).
5. The design.
6. The build plan, in phases sized for workers.
7. The questions, and Alex's rulings on them.
8. Sources.
9. Appendix: help on the screen, and the `KEY` lines that say more than the sheet.

---

## Screens pinned

Alex, 2026-12-17: "i think the screens are done, pin the commit you're building against."

The tutorials and guide cards are built against greybeard-ale main `84f54fba`, tagged `tutorials/screens-pin`. The pinned mARScom-web screens, sheets and language files are byte-identical to it (docs/inventory.md).
The screens, sheets, language files and guide cards there are the same as at this branch's base, `a231475c`.
A screen change after the pin brings its tutorial with it (ROADMAP stage 9).

---

## 1. What the roadmap already says

These are the fixed points. The design keeps every one.

- Stage 9 is the operator tutorials. "The tutorials follow the finished screens; a screen that
  changes after this stage starts brings its tutorial with it." (`ROADMAP.md`, stage 9.)
- Alex's idea, 2026-11-30: tutorials are tested by the walks. His words, spelling corrected:
  *"when it comes time to create the tutorials we will be able to use the walks scripts full
  duplex, testing the tutorials and the kiosk match."* The roadmap adds: a walk is a tutorial in
  script form (a key, then the screen expected); each tutorial step names the walk step it
  matches; a kiosk change that breaks a tutorial fails the run; walks start by bringing the kiosk
  to MAIN; "Walks must be written against the real kiosk's screen, not the stub's." (`ROADMAP.md`,
  stage 9.)
- Stage 9 is done when "each operator task on the finished station has its tutorial, walked against
  the station from the operator's seat."
- Tutorials are help only. The AI-guided operator is out (D18). #167 supersedes that "for help
  only, not for operating".
- Landing order item 11: "Stage 9: the tutorials, against the final screens and both languages."
  Alex chose "Scaffolding only" on 2026-12-13: the task list, template and walk mapping before
  stage 8, the lesson text after stage 8.
- For step-by-step walkthroughs in GUIDE Ask, Alex chose the option "Later, with tutorials"
  (2026-12-12, `ROADMAP.md` item 9).
- The agent reads the screen as text, not screenshots (`docs/agent-walk-plan.md`, the five points).
  The brief adds: `<web>/operator/tools/kiosk_screenshots.sh` is the one capture tool for tutorial pictures. It is
  extended, and no second capture path is built.
- The help desk plan (greybeard-guide-agent `docs/helpdesk/roadmap.md`, H3) lists the lessons T1 to
  T11 and a keymaster track. Its stage 9 done-when: "each tutorial is walked against the real kiosk
  from MAIN; the player regenerates with no hand edits; audit #197 closes." Its D3: an article is
  validated "by a passing walk for articles that describe screen steps".

---

## 2. What exists today

A lot of the system is already built. The design extends it and does not replace it.

| Piece | Where | What it does |
|---|---|---|
| Screen ids and layers | `<web>/src/screens.ts` | The list of screens. Labels and keys are read from the sheet. |
| Keys, layout, look | `<web>/sheets/<profile>/*.json` | One table of actions per screen: key, label, help. Profiles: `classic`, `new`. |
| Operator words | `<web>/lang/<lang>/<profile>/*.json` | Every string the operator sees, by tag. Languages: `en`, `ste`. |
| Test ids and text ids | `<web>/scripts/gen-testids.mjs`, `src/testid.gen.ts` | Every input and output carries a `data-testid`. An output names its sheet entry with `data-text-id`. Generated, and checked in T0. |
| The task walk | `<web>/e2e/walk.spec.ts`, `e2e/task-walk.ts` | Walks eight operator tasks on the stub by real keys. Writes each step: key, screen, layer, text read. |
| The walk record | `<web>/docs/ui-review/walk-tasks.<profile>.{json,md}` | Generated by the walk. T0 (`t0:stub-e2e`) compares it byte for byte. |
| Lessons | `tutorial/lessons/T01..T11.md`, `_template.md` | Hand-written. Front matter names the walk, its steps, screens and pictures. |
| Lesson checks | `tools/tutorial_check.py`, `tools/tutorial_walks.py`, harness target `unit:tutorial` | Static check of the front matter, then a run of each lesson's covering stub tests. |
| Pictures | `<web>/operator/tools/kiosk_screenshots.sh`, `e2e-roundtrip/screenshots.ts`, `tutorial/captures/` | `--tutorial` takes the lesson pictures from the stub, with fixture names masked. |
| Text capture | `e2e-roundtrip/station.ts` (`writeSeen`, `StationUI.capture`) | The screen as text and DOM. Works the same on a Playwright page and on the kiosk relay. |
| Kiosk relay | `<web>/kiosk/`, `e2e-roundtrip/relay.ts` (`RelayUI`) | Drives the station's own kiosk screen by keys and reads its text. |
| Guide pages | `<web>/src/core/core-guide/*.page` (47 files) | Copies of the core's `guide/*.page`. The core serves them; gale-web draws the lines. |
| Guide copy check | `<web>/scripts/core-guide.mjs` | `check` compares the copies with a core checkout. `sync` replaces them. |
| Guide coverage | `<web>/operator/tests/test_guide_coverage.py`, `<web>/operator/tests/guide_features.txt` | T0: every screen and feature has a page, or a tracked pending entry. |
| Generated key map | `tools/ui_audit/keymap.py`, `docs/ui-review/keymap.{md,json}` | Every key of every screen, read from the source. Checked in T0. |
| STE check | `tools/ste_check.py`, `tools/ste/` | The operator words against ASD-STE100 writing rules. Warnings only. |
| Storyboard | `tutorial/storyboards/ground-zero.json` | A hand-written storyboard. Its notes say the screen layouts are sketches. |
| Public player | github.com/Alex-Pennington/gale-web-tutorials | A frame-by-frame player. `scripts/import-storyboard.mjs` generates its data from the storyboard. |

What "two languages" means in the repo: the core's `screen-profile` row picks the profile and the
language together. Its choices are `new:en`, `classic:en` and `new:ste` (the core's `docs/api.md`).
`en` is standard English. `ste` is Simplified Technical English (ASD-STE100, #165), on the new
profile only. This page calls each choice a **row**.

Alex ruled on 2026-12-17 that there is only the new layout (section 7.3). So the design covers two
rows: `new:en` and `new:ste`. The classic profile is in the code today, and sections 2 and 3
describe the code as it is.

---

## 3. What is already drifting

These were found while reading. They show where the single source is missing today. None is fixed
here.

**3.1 The guide copy and the core differ, and no gate compares them.** `core-guide.mjs check` is
an npm script. No T0 check runs it. gale-web's copy holds 47 pages. The core branch
`feat/appliance-core` (34272b7) holds 32. The 15 extra
pages came in greybeard-ale commit 032fdb0e (2026-12-14): CHAT, CISA-FOG, CONFIRM, DUTY, FIRST-RUN,
FKEYS, FORMS, GUIDE, GW-FORM-EDIT, HELP, MONTHLY, MSG-LIST, NET, NO-DATA, RX-LOG. The dev stub
serves them. The core's `docs/guide.md` says a screen with no page gets MAIN's page. So on a real
core those 15 screens would show MAIN's page. This was not checked on a station.

**3.2 Guide pages name keys the screens do not have.** A page's `KEY` lines are typed by hand. The
screens' keys come from the sheet. Two checked examples:

- `MSG-OUTBOX.page` says `c` cancels and `r` retries. Both profiles bind Cancel to `x`. On the new
  profile `r` is Release and `a` is Send again.
- `MSG-VIEW.page` says `E` edits a corrected copy and `T` sends it on. That is the classic
  profile. The new profile, the default, binds Correct to `c` and Send again to `a`.

Today a page is one file, and the keys differ by profile. So no hand-written key list can be right
for every row the core offers today. A rough comparison made for this design found 3 of 47 pages
whose `KEY` lines name exactly the keys the new profile binds. Much of the difference is harmless
(pages leave out Esc). Some is wrong keys, as above. `KEYS.page`, `TUNER.page` and seven others have
no `KEY` lines at all. phoenix_nest_mars #39 covered an earlier part of this and is closed.

**3.3 A lesson's prose is not bound to its steps.** `tutorial_check.py` checks the front matter:
step numbers and keys against the walk record. The body only needs a numbered list. The body types
keys by hand ("Press j for KEYS"). A lesson can pass the check while its prose names a key the
front matter does not.

**3.4 Screen words in prose are not checked.** A lesson quotes headings such as "In use now". No
check ties that to a sheet entry.

**3.5 Lessons are walked on the stub only.** The README says so: "Real kiosk walks remain separate
from the stub checks." #197 lists real-kiosk walks as open.

**3.6 Pictures are not checked for age.** The check opens each PNG and reads its first 8 bytes. A
picture of last month's screen passes.

**3.7 Lists kept by hand beside the code.** `LESSON_SHOTS` in `screenshots.ts`, `PAGE_COVER` in
`tutorial_check.py`, and the fixed "T01 to T11" test in the same tool. Each is a second list that
a new lesson must also edit.

**3.8 The same walks run twice.** `t0:stub-e2e` runs the whole stub suite, the task walk included.
`tools/tutorial_walks.py` then runs the lessons' covering tests again.

**3.9 One row only.** Lessons and pictures are `new:en`. The walk already passes in `ste`
(`walk.spec.ts`, `RUNS`), but writes no record for it. The core's guide has no language: its pages
are one English set.

**3.10 The public player holds its own instruction text.** `import-storyboard.mjs` has an `EXTRAS`
table with a tip for each frame. Some tips are instructions. They are typed in the public repo, and
nothing checks them against a screen.

---

## 4. What others do

Each item says what the source states and what this design takes from it. URLs are in section 8.

**Docs as code.** Write the Docs defines it as writing documentation "with the same tools as code":
issue trackers, version control, plain text markup, code reviews, automated tests [S1]. *Software
Engineering at Google* says documents should have clear ownership, be under source control, be
reviewed and "change with the code it documents", have their issues tracked, and "be periodically
evaluated (tested, in some respect)" [S2]. The repo does most of this. The missing part is the
test.

**One source, no copies.** The same chapter says that when documents overlap a team should
"determine the primary source and consolidate" the rest [S2]. Knuth's literate programming puts the
program and its documentation in one source [S3]. Taken: every fact has one home (section 5.2), and
every other place it appears is generated from that home.

**Documentation that runs.** Python's doctest runs the examples in documentation "to verify that
they work exactly as shown", and names the tutorial use "literate testing" or "executable
documentation" [S4]. Rust runs documentation examples as tests so that they "are up to date and
working" [S5]. mdBook and Sphinx do the same for books and manuals [S6] [S7]. Taken: a lesson's
steps are run, not only read.

**Living documentation.** Cucumber describes "system documentation that is automatically checked
against the system's behaviour" [S8]. In Gherkin, each plain-text step "is matched to a code block,
called a step definition", and the keywords exist in many spoken languages [S9]. Concordion
generates its documentation "whenever the checks are run" [S10]. Gauge writes the specification in
Markdown, with each step mapped to code [S11]. Fowler notes that a test and the code say the same
thing twice by different methods, which is what makes the check worth having, and that examples are
never complete on their own [S12]. Taken: the roadmap's rule that each tutorial step names its walk
step is this pattern. This design tightens the match from a step number to a step name.

**Docs as tests.** Doc Detective reads documentation, finds the testable steps and runs them
"directly against your product" in a browser [S13]. It derives tests from prose. Here the flow goes
the other way: the walk exists first, and the prose is attached to it. That suits a kiosk where
every step is one key.

**Terminal sessions as code.** VHS scripts keystrokes in a tape file and can write `.txt` or
`.ascii` output "to generate golden files" for integration tests [S14]. asciinema records a
terminal session as lines of JSON events [S15]. Textual's snapshot tests press keys and then
compare the screen with a saved copy that a person approved [S16]. Taken: the saved thing is the
screen as text, after a list of keys. That is what `TaskWalk` already writes.

**Snapshots and golden files.** Jest: "Commit snapshots and review them as part of your regular
code review process", and tests "should be deterministic" [S17]. Playwright compares text snapshots
and pictures against committed files, and warns that picture rendering "can vary based on the host
OS, version, settings, hardware" [S18]. Its aria snapshots hold a page's structure as text [S19].
Taken: text is compared byte for byte; pictures are not. A picture is tied to the text it was taken
with (section 5.6).

**Pictures in documentation.** GitLab's style guide says to use illustrations sparingly because
"They become outdated", and points to a tool that takes them automatically [S20]. Google's guide
says "Don't use images of text, code samples, or terminal output. Use actual text." [S21]
shot-scraper takes documentation pictures by script [S22]. Taken: lessons carry the screen as text
first. A picture is an extra, and a script takes it.

**Generated files and drift checks.** Cog writes generated text between markers in a hand-written
file. Its `--check` exists for continuous integration, and its checksum guards generated text
against hand edits [S23]. Kubernetes generators have a verify-only mode that fails when the files
on disk "are not what would have been generated" [S24]. `git diff --exit-code` gives the exit code
for the same test [S25]. GitHub can mark generated files so that diffs hide them [S26]. The repo
already does this for `testid.gen.ts`, the walk record and the key map. Taken: the same rule for
every new generated file.

**Kinds of documentation.** Diátaxis separates four kinds. A tutorial is a lesson: "Every step the
learner follows should produce a comprehensible result", it must work every time, and explanation
is kept to a minimum [S27]. A how-to guide serves a reader who already knows the goal [S28].
Reference describes "the machinery", its structure "should mirror the structure of the product",
and some of it "can be generated automatically by the software it describes" [S29]. The help desk
plan already adopts Diátaxis for tutorials and keeps GUIDE pages as reference and how-to. Taken:
section 5.1, rule 5.

**Languages.** gettext keys a translation by the source string. When the source changes,
`msgmerge` marks the old translation fuzzy, and fuzzy entries "call for revision by the
translator" [S30]. Sphinx translates whole manuals this way [S31]. Fluent keys each message by an
id, and each language file stands alone [S32]. The repo's sheets already work the Fluent way: one
tag, the words per language, and a recorded fallback to `en`. Taken: lesson prose is keyed by step
name, and the fuzzy idea marks a second-language step as stale when its English changes. STE itself
is a controlled language: writing rules and a dictionary, made so that technical text is easy for
non-native readers [S33].

**Ownership.** GitHub's CODEOWNERS names who is responsible for paths and requests their review
[S34]. This estate merges through one coordinator, so that feature does not apply. The idea does: section 5.9 names
one owner for each kind of file.

---

## 5. The design

### 5.1 Six rules

1. **A lesson is a walk with words on it.** The walk is code. It says which action to take and
   what to read. The words say why. Nothing in the words repeats what the walk knows.
2. **Every fact has one home.** A key lives in the sheet. A screen word lives in the language
   file. What a task takes lives in the walk. Every other copy is generated.
3. **Generated files are checked in, marked, and compared in T0.** As the walk record is today.
4. **Text first.** The screen is captured as text. A picture is an extra, taken by
   `<web>/operator/tools/kiosk_screenshots.sh` only, and only for a lesson.
5. **Reference is generated; lessons are taught.** A guide page is reference: its key list is made
   from the sheet. A lesson is a tutorial: its prose is written by a person, and its steps are
   proven by the walk.
6. **No help on the working screen.** Alex, 2026-12-17: "help shouldn't clutter the screen or be
   involved in day to day operations unless enabled. like the common tips functions, screen clutter
   is a real issue." Nothing in this design puts a word on a screen the operator works on. Guide
   text shows in GUIDE, which the operator opens. Lessons show on the public site. The help the
   working screens show all the time today, the help line's help sentences and MAIN's hint lines,
   goes behind a switch, off by default. Alex ruled that on 2026-12-17 (section 7.2, part 3). It
   is its own job, greybeard-ale #263, and no phase of this design.

### 5.2 The homes

| Fact | Its one home | Who writes it | Where else it appears, generated |
|---|---|---|---|
| A screen's id and layer | `src/screens.ts` | hand | records, lessons, guide lookups |
| A key for an action | `sheets/<profile>/*.json` | hand | the action bar (today), walk records, lessons, the guide's Keys block, `keymap.md` |
| An operator word | `lang/<lang>/<profile>/*.json` | hand | the screens (today), walk records, lessons |
| What a task takes: actions, screens, text read | the lesson's walk, in `<web>/e2e/` | hand (code) | the walk record |
| What the screen showed | the walk record | **generated** by a run | lessons, the bundle |
| Why a step is done, what to notice | `tutorial/lessons/<id>.<lang>.md`, by step name | hand | the rendered lesson, the bundle |
| A guide page's prose, in each language | the core's `guide/*.page` | hand | gale-web's copy (compared in T0) |
| A guide page's key list | the sheet | generated when the page is drawn | - |
| A picture | none: it is made from a lesson step | **generated** by the screenshot tool | the bundle |
| The public player's data | none: it is the bundle | **generated** | - |

Hand-written, in total: the screens' code, the sheets, the language files, the walks, the lesson
prose and the guide pages' prose. Everything else is generated.

### 5.3 The lesson

**The walk.** Each lesson has exactly one walk. Lessons T03 to T10 have one already: tasks a to h.
T01, T02 and T11 point at a guide page and a table of other tests today. They get recorded walks
of their own, written with the same `TaskWalk`.

Three changes to `TaskWalk`:

- **Steps have names.** `w.act(..., { id: 'open-keys' })`. A lesson binds to the name. A step
  number moves when a step is added; a name does not. The number is still printed.
- **A step is an action, not a key.** `w.act('keys', 'load')` presses the key that the sheet binds
  to action `load` of table `keys`. The record stores the table, the
  action, the key and the label. A key change in the sheet then needs no walk edit and no lesson
  edit. It still changes the record, so T0 fails until the record is regenerated and reviewed.
  Keys that belong to no table (typed text, Tab) stay as `press` and `type`, as today.
- **A read is by tag.** `w.read(testid, pattern(tag, slots))` asserts the sheet entry, not a
  fixture's data. The stub run also stores the text shown, as today. So the same walk can run
  where the data is different: on the real core.

The walk is written against `StationUI` (`key`, `type`, `evaluate`, `capture`), not against a
Playwright page. `StationUI` has two implementations today: `PlaywrightUI` and `RelayUI`. The same
lesson walk then runs on the stub, on a real core, and on the kiosk's own screen.

**The record.** One file per walk and row: `tutorial/records/<walk>.<row>.json`.
Generated, checked in, byte-compared in T0. The format is today's `TaskRecord` with the step name,
table, action and label added. Records are written for `new:en` and `new:ste`, the two rows
(section 7.3). The task record in `docs/ui-review/` stays where it is for the review.

**The prose.** One file per lesson and language: `tutorial/lessons/T09.en.md`. Front matter keeps
id, title, track, task, walk and blocked. It drops `steps`, `screens` and `captures`: those are
read from the record. The body is one block per step name:

    ## open-keys
    Press {{key}} for {{screen}}. Read {{text:keys-in-use.head}} before you load the tape.

    ## load-tape
    Press {{key}}. Paste the tape into the box. The box hides the text.
    shot: yes

- `{{key}}` is the step's key, as the action bar shows it (the sheet's `show` form).
- `{{label}}` is the action's label. `{{screen}}` is the screen's label.
- `{{text:<tag>}}` is a sheet entry's words in the lesson's language.
- `{{shown:<testid>}}` is what the stub run read at that step: the sample of what to expect.
- `shot: yes` asks for a picture of that step (section 5.6).

The placeholder names are a sketch. The worker who builds the renderer settles them.

**The lint.** The prose may not type a key or quote a screen word by hand. The check refuses: a
block whose name is not a step of the record; a `{{text:}}` tag the language file lacks; a
key-shaped word in prose (`F8`, `Ctrl+Enter`, "press j") outside a placeholder. A record step with
no block is listed, not refused, while the lesson text waits for stage 8.

**The rendered lesson.** A renderer joins record and prose into `tutorial/build/<row>/T09.md` and
one bundle, `tutorial/build/lessons.<row>.json` (section 5.8). Both are generated, carry a "do not
edit" header, are checked in, and are compared in T0. A reviewer reads the rendered lesson in the
merge diff. That is the text the operator will read.

**The list of lessons** is the files in `tutorial/lessons/`. The fixed "T01 to T11" test and the
`PAGE_COVER` table go.

**Links, not explanations.** A step's record names its screen. The renderer adds the guide page
for that screen as "more about this screen", with the lookup `test_guide_coverage.py` uses. The
prose stays short, and the explanation stays on the guide page (Diátaxis [S27]).

### 5.4 How drift fails the gate

| A change to | What fails, and where |
|---|---|
| A key in a sheet | The record differs: `t0:stub-e2e`. After regenerating: the rendered lesson differs, and each picture of a screen that shows the key is stale: `t0:tutorial`. No prose edit is needed. |
| An operator word | The same path. |
| A screen's behaviour (a step no longer leads where it did) | The walk fails: `t0:stub-e2e`. |
| A screen id removed or renamed | The walk fails, or the record differs. |
| Lesson prose that types a key, names a missing step, or uses a missing tag | `t0:tutorial`, the lint. |
| English prose of a step changed, `ste` not reviewed | `t0:tutorial`: the `ste` block is stale (section 5.7). |
| A guide page copy edited, or the core's page changed | `t0:core-guide` (section 5.5). |
| A key named in a guide page's prose that the screen does not bind | `t0:guide-coverage`, extended (section 5.5). |
| An English guide page changed, its `ste` page not reviewed | `t0:guide-coverage`, extended (section 5.5). |
| The real core behaves unlike the stub | The lesson walk fails on the loopback pair: T1. |
| The kiosk behaves unlike the bench | The lesson walk fails on the station step. |

Where each check sits:

- **T0, at every merge.** `t0:stub-e2e` already runs the walks and compares the records.
  `t0:tutorial` is new and static: render and compare, lint, stale pictures, stale `ste`. It is
  Python with no browser, as `t0:guide-coverage` is. It reads the records that `t0:stub-e2e` proved
  in the same gate. `unit:tutorial`'s second Playwright run goes (finding 3.8).
- **T1, at every merge.** One new case runs the lesson walks on the loopback pair: the real core
  and the production build of gale-web. The stub cannot hide a difference there.
- **The stations, with the daily run.** One new station step runs the lesson walks on each
  kiosk's own screen through the relay, from MAIN, text only. This is the roadmap's "walked
  against the station from the operator's seat". It follows the T3 pattern: bring the kiosk home
  first, and run RESTORE after a pass, a failure or an interrupt.

Each new path needs a row in `tools/harness_targets.json`, because `t0:path-map` fails on a tracked
path with no target.

**Practice traffic for the real runs.** The core's training mode gives a practice station with its
own store, keys and book, and no radio: "The real radio is never keyed by anything done in
training" (the core's `docs/guide.md`). The T1 and station walks run the lessons in practice
traffic where a lesson allows it. The station is then not keyed and its records are not touched.
Each lesson's front matter says where it is walked: `stub`, `pair`, `station`. A lesson that cannot
be walked on a station gives the reason, as `blocked` does today, and the check lists it. T01
(first start) needs a box with no call, so it is such a lesson. Whether each other lesson's steps
behave the same in practice traffic on the real core is not known yet. Phase 5 finds out.

### 5.5 Guide cards

A guide page has two kinds of content. The design treats them differently.

**The key list is reference. It is generated.** When GUIDE shows a screen's page, gale-web draws
the Keys block from the sheet of the row in use: the same table the screen's action bar reads. It
draws the page's title, text, example and see-also from the core's reply, which already carries
them as separate fields. The keys are then the screen's own, and the words are right for each
language, with no file to regenerate. The core already does this for two kinds of page:
`FORM-` and `TYPE-` pages "are made from what they explain" (the core's `docs/guide.md`). This
extends that rule to the key list.

GUIDE needs to know which key tables belong to a screen. That map is in `<web>/operator/tests/guide_features.txt`
today, as test data. It moves into the source beside `screens.ts`, and the coverage test reads it
from there.

The pages' own `KEY` and `HELP` lines then show nowhere in gale-web. Alex ruled that they come
out of the core's page files (section 7.2, part 1).

The Keys block adds nothing to a working screen. It is inside GUIDE, and GUIDE opens only when the
operator presses F1 or `?`.

A `KEY` line is more than a key. It is a sentence. All 174 `KEY` lines were read beside the
sheet's help for the same action (section 9.2). For 148 of them the sheet says the same or more.
26 say something the sheet's help lacks. Three of those are cautions about the air. Before a
`KEY` line is deleted, its extra sentence gets a home:

- **A sentence about a key goes into the card's own text**, the `BEGIN_TEXT` block, in the words
  the `KEY` line has now. The card's text shows only in GUIDE. It does not go into the sheet's
  help: the help line shows the sheet's help on a working screen, and rule 6 keeps that short.
- **A key the screen takes that is in no sheet table gets a table entry**, kept off the action
  bar, as `bar: false` does for other keys today. The Keys block and HELP then list it. The
  action bar does not grow.
- **A `KEY` line that disagrees with the sheet is checked against the code first.** It is not
  carried over as it is (section 9.3).

This is the worker's proposal under rule 6. It is in the report Alex asked for, and it waits for
his word.

**The prose is hand-written. It is checked.**

- The copy is compared with the core in T0: a new check, `t0:core-guide`, runs
  `core-guide.mjs check` against the core ref T0 already resolves. The 15 pages of finding 3.1 must
  reach the core first, or the check is red on day one. That is a job in phoenix_nest_mars.
- A key named in a page's text must be a key bound on one of the page's screens. A new part of the
  coverage test finds key-shaped words in `BEGIN_TEXT` blocks and looks them up. It reports first,
  and fails once the list is clean.
- Every id on a `SCREENS` or `SEE` line must exist.
- Coverage stays as it is: every screen and feature has a page.

**The pages in both languages.** Alex ruled that the guide cards get an STE set too (section
7.1). The core has one set of pages today and no language choice for them. So this is a core
change:

- The core holds a second set of pages, the `ste` set. The language of the `screen-profile` row
  picks the set.
- A page with no `ste` page is shown in English, and the reply says so. This is the rule
  `sheet.ts` has for a word a language lacks.
- gale-web's copy and `t0:core-guide` cover both sets.
- The coverage test lists each page with no `ste` page.
- Each `ste` page carries the hash of the English page it was written from. When the English
  changes, the coverage test lists the `ste` page as stale until it is reviewed. Lessons use the
  same mark (section 5.7).
- `tools/ste_check.py` reads the `ste` pages' text, as it reads the `ste` sheet today.

The Keys block needs no second set. It is drawn from the sheet in the row's language already. How
a page edited on the box (`guide_page_put`) meets two sets is for the core worker to settle.

### 5.6 Captures

**Text is the capture.** Each step of a record holds what the walk read. The lesson shows it as
"what you see". Text is compared byte for byte, is the same on every machine, can be searched, and
can be read aloud by a screen reader. The stations' runs write text only. `agent_walk` already
deletes any picture a station run leaves, "because a picture cannot be masked".

**A picture is an extra, from the one tool.** `<web>/operator/tools/kiosk_screenshots.sh --tutorial` stays the
only way a lesson picture is made. It runs on the stub only, as today, so every name on screen is
made up. Two changes:

- **The shot list comes from the lessons.** `LESSON_SHOTS` goes. The tool reads each record, and
  for each step marked `shot: yes` it replays that lesson's walk to that step and takes the
  picture. The file name is the lesson and the step: `T09.load-tape.<row>.png`.
- **Each picture has a sidecar.** `T09.load-tape.<row>.json` holds the hash of the step's text
  capture, the row and the commit. `t0:tutorial` compares that hash with the record's. If they
  differ the picture is stale, and the check names the command that retakes it.

So a picture's age is tested through the text, not through pixels. Pixel comparison is not used:
rendering differs between machines [S18].

The fixture mask in `screenshots.ts` stays. So does the README's rule to review each picture
before staging it.

### 5.7 Two languages

The rows are `new:en` and `new:ste`. There is no classic row in the design (section 7.3).
Everything generated comes out once per row with no extra work: keys, labels, screen names and
screen text are read from the row's sheet.

Only prose is written twice. For lessons: `T09.en.md` and `T09.ste.md`, with the same step names.
For guide cards: the English page and its `ste` page (sections 5.5 and 7.1).

- **Parity.** Every step block in `en` exists in `ste`. A missing `ste` block is drawn in `en`,
  and the rendered lesson records that. This is the rule `sheet.ts` already has for a word a
  language lacks.
- **Stale marks.** Each `ste` block carries the hash of the `en` block it was written from. When
  the English changes, the hash no longer matches, and `t0:tutorial` lists the block as stale
  until a person reviews it. This is gettext's fuzzy flag [S30], keyed by step name in place of
  the source string.
- **The STE check.** `tools/ste_check.py` reads the `ste` prose as it reads the `ste` sheet
  today: warnings only, until the owner decides otherwise.
- **Pictures** are per row. A lesson may mark fewer shots than it has steps.

A third language later is one more prose file per lesson and one more record per walk.

### 5.8 Where gale-web-tutorials fits

It is the player, and only the player. It holds no instruction text of its own. Lessons are shown
on the public site only (section 7.4). Nothing in this design shows a lesson on the kiosk.

- **One input.** greybeard-ale builds `tutorial/build/lessons.<row>.json`: each lesson, its
  steps, each step's key, label, screen, text capture, prose and picture name, and the commit it
  was built from. `tutorial/` is already in `tools/public_export.allow`, so the bundle reaches
  greybeard-ale-public with each sync.
- **One import.** The player's import script reads the bundle, as it reads the storyboard today.
  It gets a check mode that fails when the committed data differs from a fresh import (the cog
  and Kubernetes pattern [S23] [S24]). The player shows the commit the lessons were built from.
- **Tips move home.** A frame's tip is operator-facing text. It moves from the `EXTRAS` table
  into the lesson's prose as an optional `tip:` line of the step, where the lint and the STE
  check see it. A tip shows in the player only, never on the kiosk. Pose and animation stay in
  the player: they are presentation.
- **The storyboard.** `ground-zero.json` is not bound to any walk, and its notes say its screens
  are sketches. A frame the player shows is either a lesson step or is marked as a sketch. Ground
  Zero stays in the player, marked as a sketch (section 7.5).
- **Reader feedback.** The player lets a reader give feedback and suggest a clearer or
  alternative text (section 7.6; gale-web-tutorials #8). The bundle gives each step's prose a
  name a suggestion can point at: the lesson, the step name, the row and the commit. A suggestion
  that is taken is an edit to that one prose block in greybeard-ale, and it passes the same
  checks as any other edit. How the player collects the feedback is #8's to settle.

### 5.9 Keeping it maintained

The practices the sources agree on [S1] [S2] [S17], applied here:

| Practice | Here |
|---|---|
| One owner per kind of file | Sheets and language files: whoever changes the screen. Walks: the same change. Guide page prose: `<web>/operator/tests/test_guide_coverage.py` says "Alex owns the wording". Lesson prose: reviewed by an agent, and open to readers' feedback and suggested text (section 7.6). Generated files: no owner; nobody edits them. |
| Change the document with the code | A screen change, its regenerated record and its rendered lessons are one merge. The gate refuses the screen change alone. |
| Generated files are marked and compared | A "generated, do not edit" header and a T0 byte compare on each. |
| Review generated output | The rendered lesson is in the merge diff, so the reviewer sees the operator's text change. |
| Deterministic runs | `normalise()` in `task-walk.ts` already replaces times, dates and ages. New records use it. |
| No second list | The lessons are the files. The shots are the marked steps. The covers are the walks. |
| Track what is left out | A lesson not walked on a station, a step with no prose, and a screen no lesson visits are each listed with a reason, as `guide_pending.json` does with an issue number. |
| Remove what is dead | A lesson whose walk is deleted fails the check. It cannot stay behind. |
| Versions | Lessons live in the repo with the screens. The bundle carries its commit, and the player shows it. |
| Few pictures | Text first. A picture only where a step marks one. |

---

## 6. The build plan

Each phase is one worker's job with one done-statement. Phases 0 and 1 can start now. Phase 3 can
start now with the check of section 9.3 (greybeard-ale #262). Its change to the cards' wording waits
for Alex's word on the report (section 7.2, part 2). Phase 3b needs 3. Phase 2 needs 1. Phases 4, 5
and 6 need 2. Phase 7 needs 4 and 6. Phase 8 is the lesson text, after stage 8. By the ruling in
section 1, phases 0 to 7 are scaffolding and phase 8 is text. Phase 6 writes its `ste` prose only
for text that exists. Placing them in the landing order is the coordinator's call.

**Phase 0. Gate the guide copy.**
Add T0 check `t0:core-guide`: `core-guide.mjs check` against the core ref T0 resolves, with its
row in `harness_targets.json`. Before it can pass, the 15 pages of finding 3.1 go into the core's
`guide/` (a phoenix_nest_mars job).
*Done when:* `python3 -I tools/harness.py run t0:core-guide` passes on main, and a test shows it
fails on an edited copy, a missing copy and an extra copy.

**Phase 1. Every lesson has a recorded walk, by action.**
In `task-walk.ts`: step names, `act(table, action)`, reads by tag, and `StationUI` in place of the
Playwright page. Recorded walks for T01, T02 and T11. Records in `tutorial/records/` for `new:en`
and `new:ste`. Lessons bind by step name. Remove `PAGE_COVER`, the fixed T01 to T11 test, and the
second Playwright run.
*Done when:* `t0:stub-e2e` and the lesson check pass; a test changes one key in a copy of the new
sheet and shows the record differ with no walk edit; no lesson's front matter says `page`.

**Phase 2. The renderer and the lint.**
`tools/tutorial_render.py`: record plus prose to `tutorial/build/<row>/`. The placeholders. The
lint. New T0 check `t0:tutorial`.
*Done when:* the rendered `new:en` lessons are checked in and `t0:tutorial` compares them; tests
show it fail on a typed key in prose, on a block naming no step, and on a missing tag; it lists
steps with no prose and does not fail on them.

**Phase 3. The guide's key list from the sheet.**
In order. (a) Check each `KEY` line of section 9.3 against the code, and say which side is right
(greybeard-ale #262). (b) In the core (phoenix_nest_mars): move the extra sentences of section 9.2
into each card's text, then delete every `KEY` and `HELP` line from the page files, and stop the
core laying out a Keys block. (c) Give each key of section 9.2, kind D, a sheet table entry kept off
the action bar. (d) gale-web's GUIDE draws the Keys block from the sheet of the row in use. The
screen-to-tables map moves into the source. The coverage test gains the prose-key check and the
`SCREENS` and `SEE` checks, and fails on a `KEY` or `HELP` line in a page.
*Done when:* no page file holds a `KEY` or `HELP` line; each sentence of section 9.2 is in its
card's text, or is recorded as dropped with the reason; a unit test proves, for each of `new:en` and
`new:ste`, that every screen page's Keys block lists exactly that screen's bound actions with the
sheet's keys and that row's words; a stub e2e test opens the guide on one screen in both rows and
reads each row's own words; a test shows that no working screen's text changed.

**Phase 3b. The guide cards in STE.**
In the core (phoenix_nest_mars): the `ste` set of pages, picked by the row's language, with
English shown where a page has no `ste` page. In greybeard-ale: the copy and `t0:core-guide` cover
both sets; the coverage test lists missing and stale `ste` pages; `ste_check.py` reads their text.
*Done when:* with the row `new:ste`, a test on the T1 pair opens the guide on a screen and reads
its `ste` page; a test shows a page with no `ste` page drawn in English and marked so; a test
edits one English page and shows its `ste` page listed as stale; every card has its `ste` page.

**Phase 4. Pictures from the lessons.**
`kiosk_screenshots.sh --tutorial` reads the records and takes one picture for each marked step,
with its sidecar. `LESSON_SHOTS` goes. `t0:tutorial` gains the stale-picture check.
*Done when:* the pictures in `tutorial/captures/` are retaken by the tool under their new names;
a test changes a word on a pictured screen and shows the check fail and name the retake command.

**Phase 5. The real core and the real kiosk.**
A T1 case runs the lesson walks on the loopback pair, in practice traffic where the lesson allows
it. A station step runs them on each kiosk through the relay, text only, home before and RESTORE
after. Each lesson states where it is walked.
*Done when:* the T1 case passes; the station step passes on both stations; a test with a
faked relay shows the kiosk brought home and practice traffic turned off after a pass, a failure
and an interrupt; each lesson not walked on a station is listed with its reason.

**Phase 6. The second language.**
`T*.ste.md` beside `T*.en.md`. Parity, fallback and stale marks in `t0:tutorial`. `ste_check.py`
reads the `ste` prose. Rendered lessons and pictures for `new:ste`.
*Done when:* both rows render and compare in T0; a test edits one English block and shows its
`ste` block listed as stale; a test removes one `ste` block and shows the English drawn in its
place and recorded.

**Phase 7. The bundle and the player.**
`tutorial/build/lessons.<row>.json`, generated and compared in T0. In gale-web-tutorials: the
import reads the bundle, with a check mode. Tips move into lesson prose. The player shows the
source commit. Ground Zero stays, marked as a sketch. The bundle names each step's prose so that
reader feedback (gale-web-tutorials #8) can point at it.
*Done when:* the player's data file is regenerated by its import script with no hand edits; its
check mode passes on a fresh import and fails after a hand edit; no instruction text is left in
the import script; every Ground Zero frame shows as a sketch; each step in the bundle carries its
lesson, step name, row and commit.

**Phase 8. The lesson text. After stage 8.**
Prose for every step of every lesson, in both languages. The list of operator tasks is every
screen and feature (section 7.7): the inventory `<web>/operator/tests/test_guide_coverage.py` already builds. A
coverage check holds the lessons to it: each screen and feature is visited by a lesson step, or
has a tracked entry that names an issue, as `guide_pending.json` does. This is far more than the
eleven lessons of today, so the work is split by screen group, one worker each.
*Done when:* the roadmap's stage 9 done-when is met: each operator task on the finished station
has its tutorial, walked against the station from the operator's seat; the tracked list is empty;
no step lacks prose; #197 closes.

---

## 7. The questions, and Alex's rulings on them

These were the questions the code, the roadmap and the standards did not answer. Alex ruled on six
of them on 2026-12-17, and on parts 1 and 3 of 7.2. Part 2 of 7.2 holds his words and the worker's
proposal, which is not a ruling. The coordinator relayed each ruling to this worker, and it is
recorded here as relayed. A choice in quotation marks after "he chose" is an option he chose in the
coordinator's question dialog, not a sentence he typed. Words after "he said" are his.

**7.1 Do the guide pages get an STE set?** The roadmap says the tutorials are in both languages.
It does not say so of the guide pages. The core holds one English set and has no language choice
for pages. A second set would be a core change.

> **Ruled, Alex, 2026-12-17:** he chose "Yes, both languages". As the coordinator put it: the
> guide cards get an STE set too. Design: section 5.5, phase 3b.

**7.2 The `KEY` and `HELP` lines in the core's guide pages.** Section 5.5 has gale-web draw the
Keys block from the sheet. The pages' `KEY` and `HELP` lines then show nowhere in gale-web. That
left two things to decide.

*Part 1. May the `KEY` and `HELP` lines be deleted from the core's page files?*

> **Ruled, Alex, 2026-12-17:** he chose "Delete them". As the coordinator put it: the KEY and HELP
> lines come out of the core's card files. Design: section 5.5, phase 3.

*Part 2. Where does a caution go that only a `KEY` line holds?* The worker had recommended the
sheet's help for that action. Asked whether the warnings should go into the screen's own help for
that key:

> **Alex, 2026-12-17, his words:** "help shouldn't clutter the screen or be involved in day to
> day operations unless enabled. like the common tips functions, screen clutter is a real issue.
> have the design agent review this and report to me."

That is recorded as rule 6 of section 5.1. The worker's earlier recommendation is withdrawn: the
sheet's help shows on the help line of a working screen. The review he asked for is section 9.
What it proposes, which is not a ruling:

- Each extra sentence of a `KEY` line goes into its card's text, which shows only in GUIDE.
- A key that is in no sheet table gets an entry kept off the action bar.
- A `KEY` line that disagrees with the sheet is checked against the code first.

The coordinator filed the `KEY` lines that disagree with the sheet (section 9.3), and the Cancel
question's wording (section 9.2), as greybeard-ale #262. #261 was closed into it.

*Part 3. Does the rule change the screens as built?* The review found that the help line shows a
help sentence on every screen, and MAIN shows hint lines, all the time, with no setting to turn
them off (section 9.1). The worker put two options to Alex: the rule covers new help only, or the
help line's help sentences and MAIN's hints go under a switch, off by default.

> **Ruled, Alex, 2026-12-17:** he chose "Yes, switch them". As the coordinator put it: the help
> line's help sentences and MAIN's hint lines go behind a switch, off by default. The coordinator
> filed it as its own job: greybeard-ale #263, "Help sentences and MAIN hint lines go behind a
> help switch, off by default". Design: rule 6 of section 5.1. It is no phase of this design.

**7.3 Do lessons exist for the classic profile?** The core offers `classic:en`. The lessons'
README says they use the new layout.

> **Ruled, Alex, 2026-12-17:** he chose the new layout only, and he said "there should only be
> new". Issue filed by the coordinator: Alex-Pennington/greybeard-ale-public#91 (ship only new,
> remove classic). Design: the classic row is out of sections 5 and 6.

**7.4 Are lessons shown on the kiosk, or only on the public site?** Alex chose "Later, with
tutorials" for step-by-step walkthroughs in GUIDE Ask. The roadmap does not say whether that means
lessons inside GUIDE. The kiosk is offline, so an operator at the kiosk cannot open the public
player.

> **Ruled, Alex, 2026-12-17:** he chose "Public site only". Design: section 5.8.

**7.5 What happens to the Ground Zero storyboard in the player?** It is the only content the
player has today. Its screens are sketches, it is bound to no walk, and the roadmap records #125
(Ground Zero) as deferred.

> **Ruled, Alex, 2026-12-17:** he chose "Keep, marked sketch". Design: section 5.8, phase 7.

**7.6 Who approves lesson prose?** For guide pages the repo says "Alex owns the wording". For
lessons nothing was written. The walk can prove the steps. It cannot prove the words teach well.

> **Ruled, Alex, 2026-12-17:** he said "the gale web tutorial should allow users to give feedback
> and suggest clearer or alternative texts", and he chose both agent review and reader feedback.
> Issue filed by the coordinator: Alex-Pennington/gale-web-tutorials#8. Design: sections 5.8 and
> 5.9, phase 7.

**7.7 What is the list of operator tasks?** Stage 9 is done when "each operator task" has its
tutorial. The help desk plan lists eleven lessons and a keymaster track. The guide coverage test
lists every screen and feature, which is a much longer list.

> **Ruled, Alex, 2026-12-17:** he chose "Every screen+feature". Design: phase 8.

---

## 8. Sources

Read on 2026-12-17. Where a page could not be read, that is said.

- [S1] Write the Docs, "Docs as Code": https://www.writethedocs.org/guide/docs-as-code/
- [S2] Winters, Manshreck, Wright, *Software Engineering at Google*, chapter 10, "Documentation":
  https://abseil.io/resources/swe-book/html/ch10.html
- [S3] Donald Knuth, "Literate Programming": https://www-cs-faculty.stanford.edu/~knuth/lp.html
- [S4] Python, `doctest`: https://docs.python.org/3/library/doctest.html
- [S5] The rustdoc book, "Documentation tests":
  https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html
- [S6] mdBook, "The test command": https://rust-lang.github.io/mdBook/cli/test.html
- [S7] Sphinx, `sphinx.ext.doctest`: https://www.sphinx-doc.org/en/master/usage/extensions/doctest.html
- [S8] Cucumber, "Behaviour-Driven Development": https://cucumber.io/docs/bdd/
- [S9] Cucumber, "Gherkin Reference": https://cucumber.io/docs/gherkin/reference/
- [S10] Concordion: https://concordion.org/
- [S11] Gauge, "Writing specifications": https://docs.gauge.org/writing-specifications
- [S12] Martin Fowler, "Specification By Example":
  https://martinfowler.com/bliki/SpecificationByExample.html
  (The book of the same name is by Gojko Adzic: https://gojko.net/books/specification-by-example/.
  Only its description page was read.)
- [S13] Doc Detective: https://github.com/doc-detective/doc-detective
- [S14] Charm, VHS: https://github.com/charmbracelet/vhs
- [S15] asciinema, the asciicast v2 format: https://docs.asciinema.org/manual/asciicast/v2/
- [S16] Textual, "Testing" (snapshot testing): https://textual.textualize.io/guide/testing/
- [S17] Jest, "Snapshot Testing": https://jestjs.io/docs/snapshot-testing
- [S18] Playwright, "Visual comparisons": https://playwright.dev/docs/test-snapshots
- [S19] Playwright, "Aria snapshots": https://playwright.dev/docs/aria-snapshots
- [S20] GitLab documentation style guide, "Images, diagrams, and icons":
  https://docs.gitlab.com/development/documentation/styleguide/images_and_diagrams/
- [S21] Google developer documentation style guide, "Figures and other images":
  https://developers.google.com/style/images
- [S22] shot-scraper: https://shot-scraper.datasette.io/en/stable/
- [S23] Cog, "Running cog": https://cog.readthedocs.io/en/latest/running.html
- [S24] Kubernetes, "Changing the API" (generated code and `--verify-only`):
  https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api_changes.md
- [S25] Git, `git diff --exit-code`: https://git-scm.com/docs/git-diff
- [S26] GitHub, "Customizing how changed files appear on GitHub" (`linguist-generated`):
  https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github
- [S27] Diátaxis, "Tutorials": https://diataxis.fr/tutorials/
- [S28] Diátaxis, "How-to guides": https://diataxis.fr/how-to-guides/
- [S29] Diátaxis, "Reference": https://diataxis.fr/reference/
- [S30] GNU gettext manual, "Fuzzy Entries":
  https://www.gnu.org/software/gettext/manual/html_node/Fuzzy-Entries.html
  (The "PO Files" page of the same manual refused each request and was not read. Weblate's page
  on the format was read in its place: https://docs.weblate.org/en/latest/formats/gettext.html)
- [S31] Sphinx, "Internationalization": https://www.sphinx-doc.org/en/master/usage/advanced/intl.html
- [S32] Project Fluent: https://projectfluent.org/
- [S33] Simplified Technical English. The standard's own site, https://www.asd-ste100.org/,
  refused the request. Read in its place: https://en.wikipedia.org/wiki/Simplified_Technical_English
- [S34] GitHub, "About code owners":
  https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners

Repositories read, read-only: greybeard-ale at a231475c; phoenix_nest_mars `feat/appliance-core`
at 34272b7 (`<apps>/guide/`, `docs/guide.md`, `docs/api.md`);
github.com/Alex-Pennington/gale-web-tutorials (README, `scripts/import-storyboard.mjs`,
`PROGRESS.md`); github.com/Alex-Pennington/greybeard-guide-agent `docs/helpdesk/roadmap.md`;
greybeard-ale issue #197.

---

## 9. Appendix: help on the screen, and the `KEY` lines that say more than the sheet

The review Alex asked for on 2026-12-17 (section 7.2). Read from gale-web's source and the new
profile's sheets at a231475c. Nothing was run on a station.

### 9.1 Where help shows today

Alex ruled on 2026-12-17 that the help line's help sentences and MAIN's hint lines go behind a
switch, off by default (section 7.2, part 3). That job is greybeard-ale #263. It is not built.
The tables below show the screens as they are today, before it.

**Always on the screen today. No setting turns these off.**

| What | Where in the source | What the operator sees |
|---|---|---|
| The help line | `src/frame/parts.tsx`, `HelpLine` | One line on every screen. It shows a result when there is one. Otherwise it shows the screen's help sentence (`screen-<ID>.help`). |
| MAIN's hint lines | `src/screens/Main.tsx`, `main-hint-operate`, `main-hint-station`, `main-received-hint` | Under the title: which keys send, read and show details. Under Received: which keys pick a row. |
| The key rail's foot | `src/frame/parts.tsx`, `rail-foot-operate` | "F8: station setup". |
| The title bar's pointer | `head-keys` | "Shift+F1 Keys". |

The key rail, the action bar and the F-key bar are also always there. They are the screen's
controls, a key and a short label each, not help. On the new profile the rail is drawn on MAIN
only.

**On the help line, when the operator points or types.**

| What | When |
|---|---|
| An action's help sentence, from the sheet | When the mouse is over that action on the action bar, the rail or the F-key bar. A key press does not show it. |
| A field's hint and example | When a field of COMPOSE, first start, RESENDS or routing has the cursor. |

**Only when the operator asks.**

| What | Key |
|---|---|
| GUIDE: the card for the screen | F1 or `?` |
| GUIDE Ask, and the outlines an answer draws on the screen | Inside GUIDE. Esc clears the outlines. |
| HELP: every key of the screen, and the state words | Shift+F1 |
| The folded rows of COMPOSE | Alt+M |

**The question before an act** is not help. It says what the act will do, and it shows only after
the operator presses the key.

**A switch that enables help: there is none today.** greybeard-ale #263 is the job that builds it.
The Display group of settings holds the `screen-profile` row. F12 changes the colour theme, and Ctrl
with `=`, `-` or `0` changes the text size. `engineering-readouts` (yes or no, default no) is the
one row that turns extra readouts on. Nothing turns help on or off.

**"The common tips functions": no function in gale-web has that name.** Three things are called a
tip. The core's compose check gives each finding a level, and one level is `tip` (the core's
`docs/api.md`); gale-web draws the errors and does not draw the tips. The public tutorial player
shows a tip on each frame. This design gives a lesson step an optional `tip:` line, shown in the
player only. The worker read Alex's words as the tips switch many programs have: off until the
user turns it on.

### 9.2 The 26 `KEY` lines that say more than the sheet

All 174 `KEY` lines of the 47 pages were read beside the sheet's help for the same action (new
profile, English). 148 say the same as the sheet, or less. These 26 say something the sheet's help
lacks. The line number is the line in the page file.

**Kind A. A caution about the air. 3 lines.**

| Page and line | Key in the page | What only the `KEY` line says | Home |
|---|---|---|---|
| MSG-OUTBOX:7 | `c` | Cancel is for one "that hasn't gone yet. One handed to the station controller may still key: check the log." | The card's text. |
| MSG-OUTBOX:8 | `r` | Retry is "Not one handed to the station controller: wait for its result." | The card's text. |
| MSG-VIEW:15 | `T` | Send it on "keys the radio". The sheet says "Traffic." | The card's text. The send questions have a line for this (`gate.will-key`). Whether this question draws it was not checked. |

One more thing was found here and not fixed. The Cancel question says the message "is not sent"
(`ask-cancel.line`). The `KEY` line says it "may still key". One of the two is incomplete. The
coordinator filed it in greybeard-ale #262.

**Kind B. What a thing is. 7 lines.**

| Page and line | Key in the page | What only the `KEY` line says | Home |
|---|---|---|---|
| MSG-VIEW:12 | `t` | A tag is "a note only this station sees". | The card's text. |
| BBS-ROUTES:9 | `+` | "The first rule that matches wins." | The card's text. |
| MSG-VIEW:6 | Left/Right | The tab names. | None needed: the screen shows the tabs. |
| MSG-COMPOSE:7 | `?` | It also shows the page for the message type picked. | The card's text. |
| MSG-REPORTS:6 | `1` | The station log is "for the dates you picked". The sheet has no help for this key. | The card's text. |
| MSG-REPORTS:8 | `3` | The summary is "opened as a draft to send". The sheet has no help for this key. | The card's text. |
| GUIDE-ASK:8 | Left | "From the first topic it lands on Ask." | The card's text. |

**Kind C. When a key works. 8 lines.**

| Page and line | Key in the page | What only the `KEY` line says | Home |
|---|---|---|---|
| CAPTURES:6 | `A` | Only a closed recording, and only "when its audio is available". | The card's text. |
| RX-LOG:10 | `A` | Only "if audio is available". | The card's text. |
| MSG-COMPOSE:8 | Ctrl+Enter | Only "if the message has no errors". | None needed: the card's text says it already. |
| FKEYS:9, 11, 12, 14 | F4, F6, F7, F9 | Each opens its screen "in Station setup". | The card's text. The screen also says so when the key is pressed in Operate. |
| MSG-PENDING:9 | `d` | "(errors list only)". The sheet says "the selected format error". | None needed. |

**Kind D. A key that is in no sheet table. 8 lines.** A Keys block drawn from the sheet would not
list these.

| Page and line | Key in the page | Home |
|---|---|---|
| GUIDE:9 | 1-9, a numbered related page | A sheet entry, off the action bar. |
| GUIDE-ASK:6, 7, 9 | Enter, Esc and 1-9 in Ask | A sheet entry each, off the action bar. |
| MSG-COMPOSE:6 | Tab | A sheet entry, off the action bar. |
| MONTHLY:6 | Enter in the month field | A sheet entry, off the action bar. |
| START:8, 9 | Enter and `t` at first start | A sheet entry each, off the action bar. Whether `t` works in gale-web was not checked. |

### 9.3 `KEY` lines that disagree with the sheet

These are not carried over. Phase 3 checks each against the code first. The coordinator filed them
as greybeard-ale #262, and closed #261 into it.

| Page and line | The page says | The sheet says |
|---|---|---|
| MSG-INBOX:7 | `k` "tells the sender you have it". | `k`: "Nothing is sent." `K` queues the receipt. |
| BBS-ROUTES:9, 10 | `+` moves a rule up, `-` down. | `-` is Up, `+` is Down. |
| BBS-SETUP:6 | Enter saves the settings. | Enter changes a field. `s` saves. |
| MSG-OUTBOX:7, 8 | `c` cancels, `r` retries. | `x` cancels, `a` sends again, `r` releases a held message. |
| MSG-VIEW:13, 15 | `E` corrects, `T` sends on. | `c` corrects, `a` sends again. |
| CAPTURES:7 | `S` stops. | `t` stops. |
| TRAINING:7 | Enter reloads the sample traffic. | `R` starts the practice over. |
| MSG-COMPOSE:13 | Ctrl+V pastes. | The bar shows Ctrl+Shift+V. |

### 9.4 Does the design add clutter?

- **The guide's Keys block: no.** It is inside GUIDE. No working screen changes. Phase 3 has a
  test for that.
- **The tutorials: no.** They are on the public site only (section 7.4). The kiosk shows no
  lesson, no tip and no picture.
- **The help the screens show today** is not this design's to change. By Alex's ruling of
  2026-12-17 the help line's help sentences and MAIN's hint lines go behind a switch, off by
  default (greybeard-ale #263).
- **One thing was fixed.** The worker's first recommendation put a caution into the sheet's help
  for its key. The help line shows that text on a working screen. That recommendation is withdrawn
  (section 7.2), and the sentences go into the cards' text.

### 9.5 Which side is right

Phase 3(a), greybeard-ale #262. New layout at `84f54fba`. Web paths start at
`<web>/src/`, sheet files at `<web>/sheets/new/` and C++ files at
`<apps>/appliance/src/` in the old core repository. T0 used `feat/appliance-core`
(`tests/ci.py:40`). Its GitHub mirror resolved to `34272b778dda400a533e2097dcfaa9175d6cf8f2`,
the revision in section 3.1.

| Card says | Sheet says | Code does (file:line) | Which is right |
|---|---|---|---|
| MSG-INBOX:7 — `k` tells the sender. | `k` marks locally. `K` queues a receipt. | `k` records QSL here. Only `K` asks to send a receipt for eligible traffic (`msg.json:85-94`, `screens/msg/Inbox.tsx:102-105`, `screens/msg/direct.ts:62`, `screens/msg/acts.ts:110`, `api_inbox.cpp:1012,1066,1081-1125`). | Sheet. |
| BBS-ROUTES:9 — `+` moves up. First match wins. | `+` moves down. | Moves one place later unless already last. The first matching rule wins (`bbs.json:97-101`, `screens/bbs/BbsRoutes.tsx:186-187`, `bbs.cpp:630-639,1017-1019`). | Sheet for direction. Keep the card's first-match rule. |
| BBS-ROUTES:10 — `-` moves down. | `-` moves up. | Moves one place earlier unless already first (`bbs.json:138-142`, `screens/bbs/BbsRoutes.tsx:184-185`, `bbs.cpp:629-639`). | Sheet. |
| BBS-SETUP:6 — Enter saves settings. | Enter changes a field. `s` saves. | Enter toggles, cycles or edits a draft field. `s` asks to save changes through `bbs_set` (`bbs.json:156-160,183-187`, `screens/bbs/BbsSetup.tsx:86-90,119-125`, `screens/bbs/acts.ts:112,132`, `api_bbs.cpp:113-117`). | Sheet. |
| MSG-OUTBOX:7 — `c` cancels unsent traffic. | `x` cancels. | `x` asks to cancel queued, held, written, sent, unacked or failed traffic (`msg.json:184-188`, `screens/msg/Outbox.tsx:131`, `core/outbox-states.ts:7`, `core.cpp:1896-1909`). | Sheet for the key. The card's scope is too narrow. |
| MSG-OUTBOX:8 — `r` retries a failure. Wait after handoff. | `r` releases held traffic. `a` sends again. | `r` releases only held traffic. `a` requeues eligible failures. For written traffic it asks to key the existing copy. The core refuses another attempt after handoff while the result is pending (`msg.json:214-223`, `screens/msg/Outbox.tsx:130-132`, `screens/msg/acts.ts:213-225,247`, `core.cpp:1165-1166,1968-1976,2014-2027`). | Sheet for the keys. Keep the card's warning to wait. |
| MSG-VIEW:13 — `E` edits a corrected copy. | `c` corrects. | `c` opens the editor for received traffic. Saving keeps the original (`msg.json:366-370`, `screens/msg/View.tsx:279,300-305`, `api_inbox.cpp:1291-1297`). | Sheet for the key. Both describe the copy correctly. |
| MSG-VIEW:15 — `T` sends on and keys the radio. | `a` sends again. | `a` opens retransmit options. The question describes the route. Retransmission uses the correction if present. Radio keying depends on the route (`msg.json:431-435`, `screens/msg/View.tsx:284,299`, `screens/msg/acts.ts:142-148,164-168`, `confirm/gate.ts:65-69`, `api_inbox.cpp:1205,1261`). | Sheet. Keep the air warning conditional. |
| CAPTURES:7 — `S` stops playback. | `t` stops playback. | `t` stops the local player (`radio.json:59-63`, `screens/radio/Captures.tsx:187-190,221`). | Sheet. |
| TRAINING:7 — Enter reloads samples in training. | `R` starts practice over. | After confirmation, `R` clears and restarts the practice store, even from off (`settings.json:249-253`, `screens/training/Training.tsx:47-55`, `screens/training/acts.ts:102-111`, `training.cpp:272-277`). | Sheet. |
| MSG-COMPOSE:13 — Ctrl+V pastes copied groups. | Bar shows Ctrl+Shift+V. | The binding `Ctrl+V` requires uppercase `V` from `event.key`. Shift normally supplies it. Lowercase `Ctrl+v` misses the action. Compose reads the app's buffer (`compose.json:39-43`, `keys.ts:59-61,98-108`, `screens/Compose.tsx:615-627,686`). | Sheet for operators. The card quotes the internal key name. |
| MSG-OUTBOX:7, Cancel wording — after handoff it may still key. Check the log. | `ask-cancel.line` says “is not sent” and names `R` for requeue (`<web>/lang/en/new/msg.json:34`). | The core refuses a message it sees on air. It can mark a handed-off message cancelled while the controller may still key it. It logs that risk (`screens/msg/acts.ts:177-181`, `core.cpp:1888-1915`). | Card's caution. Check the log before using `a` to send again. Cancellation cannot prove the message never went out. |
