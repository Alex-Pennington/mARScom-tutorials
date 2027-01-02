# Disposable guide verification

Run `sh verification/make_evidence.sh` at the revisions in [sources.json](../../tutorial/sources.json). All mutations and demonstration reviews are isolated. The script checks exact failing sets, exit codes, copies, screenshots and repeat generation.

## Unchanged pins

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 89 by an agent only (of 47 cards and 69 lesson blocks)

Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```

## Rebind main.guide from ? to [ in the copied Web sheet

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 86 by an agent only (of 44 cards and 69 lesson blocks)
Generated output drift:
tutorial/records/b.new-en.json: stale (changed: sheets/new/compose.json (26b2bbc7 -> 9a4e2b62)). Fix: python3 -I tools/tutorials.py build, then review the diff
tutorial/records/b.new-ste.json: stale (changed: sheets/new/compose.json (26b2bbc7 -> 9a4e2b62)). Fix: python3 -I tools/tutorials.py build, then review the diff
tutorial/records/ask.new-en.json: stale (changed: sheets/new/compose.json (26b2bbc7 -> 9a4e2b62)). Fix: python3 -I tools/tutorials.py build, then review the diff
tutorial/build/new-en/T11.md: stale (changed: prose, record or walk). Fix: python3 -I tools/tutorials.py build, then review the diff
tutorial/records/ask.new-ste.json: stale (changed: sheets/new/compose.json (26b2bbc7 -> 9a4e2b62)). Fix: python3 -I tools/tutorials.py build, then review the diff
tutorial/build/new-ste/T11.md: stale (changed: prose, record or walk). Fix: python3 -I tools/tutorials.py build, then review the diff

Guide cards: current 88, stale 6, missing 0, fallback 2 (of 94 rows)
  en: current 44, stale 3, missing 0, fallback 0
  ste: current 44, stale 3, missing 0, fallback 2
card          lang status   fb  screen / changed dependency / owner / correction
GUIDE         en   stale    no  screen GUIDE
                                changed: Apps guide/GUIDE.page, Web src/core/core-guide/GUIDE.page — expected output of tutorial/cards/en/GUIDE.page and its sheet; main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Apps, Tutorials, Web
                                fix: `python3 -I tools/tutorials.py generate-cards --apps <Apps worktree>`, review the diff, commit. In Web run `npm run core-guide:sync -- <Apps worktree>` (or generate-cards --web), review the diff, commit. Check tutorial/cards/en/GUIDE.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE --reviewer NAME`.
GUIDE         ste  stale    yes screen GUIDE
                                changed: English card GUIDE changed after the STE card was reviewed, in its words or a sheet key (bc8ee2e2 vs 66417123); main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Read tutorial/cards/ste/GUIDE.page against the English, then `python3 -I tools/tutorials.py review card GUIDE --reviewer NAME`. Check tutorial/cards/ste/GUIDE.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE --reviewer NAME`.
GUIDE-ASK     en   stale    no  screen GUIDE-ASK
                                changed: Apps guide/GUIDE-ASK.page, Web src/core/core-guide/GUIDE-ASK.page — expected output of tutorial/cards/en/GUIDE-ASK.page and its sheet; main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Apps, Tutorials, Web
                                fix: `python3 -I tools/tutorials.py generate-cards --apps <Apps worktree>`, review the diff, commit. In Web run `npm run core-guide:sync -- <Apps worktree>` (or generate-cards --web), review the diff, commit. Check tutorial/cards/en/GUIDE-ASK.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE-ASK --reviewer NAME`.
GUIDE-ASK     ste  stale    yes screen GUIDE-ASK
                                changed: English card GUIDE-ASK changed after the STE card was reviewed, in its words or a sheet key (13545946 vs 7a8e456a); main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Read tutorial/cards/ste/GUIDE-ASK.page against the English, then `python3 -I tools/tutorials.py review card GUIDE-ASK --reviewer NAME`. Check tutorial/cards/ste/GUIDE-ASK.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE-ASK --reviewer NAME`.
MAIN          en   stale    no  screen MAIN
                                changed: main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/en/MAIN.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings MAIN --reviewer NAME`.
MAIN          ste  stale    no  screen MAIN
                                changed: main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/ste/MAIN.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings MAIN --reviewer NAME`.

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0

Pictures:
  T11.open-guide.new-en.png: stale; changed: record ask.new-en step open-guide changed since the picture; owner: Tutorials; fix: retake the picture with `sh verification/runtime_sim.sh`, review and copy it from .t/rt, then `python3 -I tools/tutorials.py sidecar T11.open-guide.new-en.png`
  T11.open-guide.new-ste.png: stale; changed: record ask.new-ste step open-guide changed since the picture; owner: Tutorials; fix: retake the picture with `sh verification/runtime_sim.sh`, review and copy it from .t/rt, then `python3 -I tools/tutorials.py sidecar T11.open-guide.new-ste.png`
[exit 1]
```

A build resolved the new key in both T11 records and lessons. No prose or walk was edited.

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
wrote guide/GUIDE-ASK.page
wrote guide/GUIDE.page
wrote guide/ste/GUIDE-ASK.page
wrote guide/ste/GUIDE.page
generate-cards Apps: 4 file(s) written, 90 unchanged, 0 extra
wrote src/core/core-guide/GUIDE-ASK.page
wrote src/core/core-guide/GUIDE.page
wrote src/core/core-guide/ste/GUIDE-ASK.page
wrote src/core/core-guide/ste/GUIDE.page
generate-cards Web: 4 file(s) written, 90 unchanged, 0 extra
```

## Regeneration leaves the six binding reviews and two pictures stale

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 86 by an agent only (of 44 cards and 69 lesson blocks)

Guide cards: current 88, stale 6, missing 0, fallback 2 (of 94 rows)
  en: current 44, stale 3, missing 0, fallback 0
  ste: current 44, stale 3, missing 0, fallback 2
card          lang status   fb  screen / changed dependency / owner / correction
GUIDE         en   stale    no  screen GUIDE
                                changed: main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/en/GUIDE.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE --reviewer NAME`.
GUIDE         ste  stale    yes screen GUIDE
                                changed: English card GUIDE changed after the STE card was reviewed, in its words or a sheet key (bc8ee2e2 vs 66417123); main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Read tutorial/cards/ste/GUIDE.page against the English, then `python3 -I tools/tutorials.py review card GUIDE --reviewer NAME`. Check tutorial/cards/ste/GUIDE.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE --reviewer NAME`.
GUIDE-ASK     en   stale    no  screen GUIDE-ASK
                                changed: main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/en/GUIDE-ASK.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE-ASK --reviewer NAME`.
GUIDE-ASK     ste  stale    yes screen GUIDE-ASK
                                changed: English card GUIDE-ASK changed after the STE card was reviewed, in its words or a sheet key (13545946 vs 7a8e456a); main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Read tutorial/cards/ste/GUIDE-ASK.page against the English, then `python3 -I tools/tutorials.py review card GUIDE-ASK --reviewer NAME`. Check tutorial/cards/ste/GUIDE-ASK.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings GUIDE-ASK --reviewer NAME`.
MAIN          en   stale    no  screen MAIN
                                changed: main.guide (sheets/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/en/MAIN.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings MAIN --reviewer NAME`.
MAIN          ste  stale    no  screen MAIN
                                changed: main.guide (sheets/new/compose.json, lang/ste/new/compose.json, src/guide-features.json)
                                owner: Tutorials, Web
                                fix: Check tutorial/cards/ste/MAIN.page against the named Web files. Correct the input or, after review, run `python3 -I tools/tutorials.py review bindings MAIN --reviewer NAME`.

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0

Pictures:
  T11.open-guide.new-en.png: stale; changed: record ask.new-en step open-guide changed since the picture; owner: Tutorials; fix: retake the picture with `sh verification/runtime_sim.sh`, review and copy it from .t/rt, then `python3 -I tools/tutorials.py sidecar T11.open-guide.new-en.png`
  T11.open-guide.new-ste.png: stale; changed: record ask.new-ste step open-guide changed since the picture; owner: Tutorials; fix: retake the picture with `sh verification/runtime_sim.sh`, review and copy it from .t/rt, then `python3 -I tools/tutorials.py sidecar T11.open-guide.new-ste.png`
[exit 1]
```

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
wrote guide/GUIDE-ASK.page
wrote guide/GUIDE.page
wrote guide/ste/GUIDE-ASK.page
wrote guide/ste/GUIDE.page
generate-cards Apps: 4 file(s) written, 90 unchanged, 0 extra
wrote src/core/core-guide/GUIDE-ASK.page
wrote src/core/core-guide/GUIDE.page
wrote src/core/core-guide/ste/GUIDE-ASK.page
wrote src/core/core-guide/ste/GUIDE.page
generate-cards Web: 4 file(s) written, 90 unchanged, 0 extra
```

## Restoring the reviewed key also restores both pictures

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 89 by an agent only (of 47 cards and 69 lesson blocks)

Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```

One English edit adds “This page explains the antenna tuner.” to TUNER. The first generation copies it to both consumers. The second writes nothing.

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
wrote guide/TUNER.page
generate-cards Apps: 1 file(s) written, 93 unchanged, 0 extra
wrote src/core/core-guide/TUNER.page
generate-cards Web: 1 file(s) written, 93 unchanged, 0 extra
```

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
generate-cards Apps: 0 file(s) written, 94 unchanged, 0 extra
generate-cards Web: 0 file(s) written, 94 unchanged, 0 extra
```

## Only the STE TUNER translation needs review

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 88 by an agent only (of 46 cards and 69 lesson blocks)

Guide cards: current 93, stale 1, missing 0, fallback 1 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 1, missing 0, fallback 1
card          lang status   fb  screen / changed dependency / owner / correction
TUNER         ste  stale    yes screen TUNER
                                changed: English card TUNER changed after the STE card was reviewed, in its words or a sheet key (4643892a vs 2876ee05)
                                owner: Tutorials
                                fix: Read tutorial/cards/ste/TUNER.page against the English, then `python3 -I tools/tutorials.py review card TUNER --reviewer NAME`

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

In the disposable tree the STE line reads “This page tells you about the antenna tuner.” The explicit `review card TUNER --reviewer` step records that pair. It grants no project approval.

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
wrote guide/ste/TUNER.page
generate-cards Apps: 1 file(s) written, 93 unchanged, 0 extra
wrote src/core/core-guide/ste/TUNER.page
generate-cards Web: 1 file(s) written, 93 unchanged, 0 extra
```

## Remove the STE Out Box source and embedded copy

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 88 by an agent only (of 46 cards and 69 lesson blocks)

Guide cards: current 93, stale 0, missing 1, fallback 1 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 0, missing 1, fallback 1
card          lang status   fb  screen / changed dependency / owner / correction
MSG-OUTBOX    ste  missing  yes screen MSG-OUTBOX
                                changed: tutorial/cards/ste/MSG-OUTBOX.page
                                owner: Tutorials
                                fix: Write tutorial/cards/ste/MSG-OUTBOX.page from tutorial/cards/en/MSG-OUTBOX.page, then review it: `python3 -I tools/tutorials.py review card MSG-OUTBOX --reviewer NAME`

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

```text
$ python3 -I tools/tutorials.py generate-cards --apps ../apps --web ../web
generate-cards Apps: 0 file(s) written, 94 unchanged, 0 extra
generate-cards Web: 0 file(s) written, 94 unchanged, 0 extra
```

## After recovery and explicit review, 94 current and zero fallback

```text
$ python3 -I tools/tutorials.py check --strict --report report.txt
pin mARScom-web: ok 232565e9250b
pin mARScom-apps: ok 97694d325dc3
pin mARScom-contracts: ok 839d7be81332
STE reviews that are current: 27 by a person, 89 by an agent only (of 47 cards and 69 lesson blocks)

Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0

Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```
