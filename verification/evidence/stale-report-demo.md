# Stale report demonstration

Written by `verification/make_evidence.sh`. Every run is on a disposable copy of the pinned Web and Apps.

## 1. The pinned sources

```
$ tutorials.py check --no-pin-check
Guide cards: current 93, stale 1, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 1, missing 0, fallback 0
MSG-COMPOSE   ste  stale    no  screen MSG-COMPOSE
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

Change: the sheet binds radio silence (`fkeys.emcon`) to F3. No card is edited.

## 2. A changed key flags the cards that name it, and only those

```
$ tutorials.py check --no-pin-check
Guide cards: current 87, stale 7, missing 0, fallback 3 (of 94 rows)
  en: current 44, stale 3, missing 0, fallback 0
  ste: current 43, stale 4, missing 0, fallback 3
EMCON         en   stale    no  screen EMCON
EMCON         ste  stale    yes screen EMCON
FKEYS         en   stale    no  screen FKEYS
FKEYS         ste  stale    yes screen FKEYS
MSG-COMPOSE   ste  stale    no  screen MSG-COMPOSE
TRAINING      en   stale    no  screen TRAINING
TRAINING      ste  stale    yes screen TRAINING
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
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

The STE cards stay flagged: their English changed, and only a review clears that.

## 5. Reviewed corrections clear the card report

```
$ tutorials.py check --no-pin-check
Guide cards: current 93, stale 1, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 1, missing 0, fallback 0
MSG-COMPOSE   ste  stale    no  screen MSG-COMPOSE
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

Change: one sentence added to the English Tuner card, then generated.

## 6. An English edit flags its STE pair only

```
$ tutorials.py check --no-pin-check
Guide cards: current 92, stale 2, missing 0, fallback 1 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 45, stale 2, missing 0, fallback 1
MSG-COMPOSE   ste  stale    no  screen MSG-COMPOSE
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
Guide cards: current 93, stale 1, missing 0, fallback 0 (of 94 rows)
  en: current 47, stale 0, missing 0, fallback 0
  ste: current 46, stale 1, missing 0, fallback 0
MSG-COMPOSE   ste  stale    no  screen MSG-COMPOSE
Lesson blocks: current 69, stale 0, missing 0, fallback 0 (of 69 rows)
  ste: current 69, stale 0, missing 0, fallback 0
[exit 1]
```

