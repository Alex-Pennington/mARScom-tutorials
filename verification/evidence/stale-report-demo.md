# Stale report demonstration

Written by `verification/make_evidence.sh`. Every run is on a disposable copy of the pinned Web and Apps.

## 1. The pinned sources

```
$ tutorials.py check --no-pin-check
Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```

Change: the sheet binds radio silence (`fkeys.emcon`) to F3. No card is edited.

## 2. A changed key flags the cards that name it, and only those

```
$ tutorials.py check --no-pin-check
Guide cards: current 88, stale 6, missing 0, fallback 3 (of 94 rows)
  en: current 44, stale 3, missing 0, fallback 0
  ste: current 44, stale 3, missing 0, fallback 3
EMCON         en   stale    no  screen EMCON
EMCON         ste  stale    yes screen EMCON
FKEYS         en   stale    no  screen FKEYS
FKEYS         ste  stale    yes screen FKEYS
TRAINING      en   stale    no  screen TRAINING
TRAINING      ste  stale    yes screen TRAINING
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
  tutorial/records/first-start.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix
  tutorial/records/first-start.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fi
  tutorial/records/training.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: p
  tutorial/records/training.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: 
  tutorial/records/a.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/a.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/b.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/b.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/c.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/c.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/e.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/e.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/f.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/f.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/g.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/g.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
  tutorial/records/h.new-en.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3 
  tutorial/records/h.new-ste.json: stale (changed: sheets/new/frame.json (b27b459b -> 5b7b1536)). Fix: python3
[exit 1]
```

## 3. Generation puts the new key into Apps and Web

```
$ tutorials.py generate-cards --apps <copy>/apps --web <copy>/web
wrote guide/EMCON.page
wrote guide/FKEYS.page
wrote guide/TRAINING.page
wrote guide/ste/EMCON.page
wrote guide/ste/FKEYS.page
wrote guide/ste/TRAINING.page
generate-cards Apps: 6 file(s) written, 88 unchanged, 0 extra
wrote src/core/core-guide/EMCON.page
wrote src/core/core-guide/FKEYS.page
wrote src/core/core-guide/TRAINING.page
wrote src/core/core-guide/ste/EMCON.page
wrote src/core/core-guide/ste/FKEYS.page
wrote src/core/core-guide/ste/TRAINING.page
generate-cards Web: 6 file(s) written, 88 unchanged, 0 extra
[exit 0]
```

## 4. A second generation changes nothing

```
$ tutorials.py generate-cards --apps <copy>/apps --web <copy>/web
generate-cards Apps: 0 file(s) written, 94 unchanged, 0 extra
generate-cards Web: 0 file(s) written, 94 unchanged, 0 extra
[exit 0]
```

The lesson records that read the changed sheet file are flagged too. Regeneration rewrites them.

## 4a. Lessons are regenerated

```
$ tutorials.py build --no-pin-check
build: 18 file(s) written, 26 unchanged
[exit 0]
```

The STE cards stay flagged: their English changed, and only a review clears that.

## 5. Reviewed corrections clear the card report

```
$ tutorials.py check --no-pin-check
Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```

Change: one sentence added to the English Tuner card, then generated.

## 6. An English edit flags its STE pair only

```
$ tutorials.py check --no-pin-check
Guide cards: current 93, stale 1, missing 0, fallback 1 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 1, missing 0, fallback 1
TUNER         ste  stale    yes screen TUNER
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

## 7. Review clears it

```
$ tutorials.py review card TUNER --reviewer 'demo reviewer (stands for a person)' && tutorials.py generate-cards --apps <copy>/apps --web <copy>/web && tutorials.py check --no-pin-check
reviewed TUNER: marker and ledger now match English 94526fb1
wrote guide/ste/TUNER.page
generate-cards Apps: 1 file(s) written, 93 unchanged, 0 extra
wrote src/core/core-guide/ste/TUNER.page
generate-cards Web: 1 file(s) written, 93 unchanged, 0 extra
Guide cards: current 94, stale 0, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 47, stale 0, missing 0, fallback 0
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 0]
```

