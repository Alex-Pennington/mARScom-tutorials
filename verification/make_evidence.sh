#!/bin/sh
# Rebuilds verification/evidence/stale-report-demo.md: a changed key and an English edit flag their dependencies, a
# reviewed correction clears the report, and a second generation changes nothing. Works on disposable copies under
# .t/demo of the checkouts in .t/src (python3 -I tools/fetch_sources.py). The committed tree is only read.
set -eu
cd "$(dirname "$0")/.."
R=$(pwd); D=$R/.t/demo; OUT=$R/verification/evidence/stale-report-demo.md
[ -d "$R/.t/src/mARScom-web" ] || { echo "make_evidence: run python3 -I tools/fetch_sources.py first" >&2; exit 2; }
rm -rf "$D"; mkdir -p "$D/tut/verification" "$D/web" "$D/apps" "$R/.t/tmp"
cp -r tools tutorial "$D/tut/"
for r in web apps; do git -C "$R/.t/src/mARScom-$r" archive HEAD | tar -x -C "$D/$r"; done
export TUT_WEB="$D/web" TUT_APPS="$D/apps" TUT_CONTRACTS="$R/.t/src/mARScom-contracts" TMPDIR="$R/.t/tmp"
T="python3 -I $D/tut/tools/tutorials.py --root $D/tut"
say() { printf '%s\n' "$*" >> "$OUT"; }
# run "title" command: the guide card totals, the flagged rows and the exit code
run() {
  say "## $1"; say; say '```'; shift
  say "\$ $(echo "$*" | sed -e "s#$T#tutorials.py#g" -e "s#$D#<copy>#g")"
  rc=0; sh -c "$*" > "$D/last.txt" 2>&1 || rc=$?
  grep -E '^(Guide cards|Lesson blocks|  (en|ste):|[A-Z][A-Z0-9-]+ +(en|ste) |generate-cards|wrote guide|wrote src|reviewed |build: |  tutorial/records/)' "$D/last.txt" \
    | cut -c1-110 | head -34 >> "$OUT" || true
  say "[exit $rc]"; say '```'; say
}
: > "$OUT"
say "# Stale report demonstration"; say
say "Written by \`verification/make_evidence.sh\`. Every run is on a disposable copy of the pinned Web and Apps."; say
run "1. The pinned sources" "$T check --no-pin-check"
python3 -I - "$D/web/sheets/new" <<'PY'
import json, sys
from pathlib import Path
for f in Path(sys.argv[1]).glob("*.json"):
    d = json.loads(f.read_text())
    if "emcon" in d.get("keys", {}).get("fkeys", {}):
        d["keys"]["fkeys"]["emcon"]["key"] = "F3"
        d["keys"]["fkeys"]["emcon"].pop("show", None)
        f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
PY
say "Change: the sheet binds radio silence (\`fkeys.emcon\`) to F3. No card is edited."; say
run "2. A changed key flags the cards that name it, and only those" "$T check --no-pin-check"
run "3. Generation puts the new key into Apps and Web" "$T generate-cards --apps $D/apps --web $D/web"
run "4. A second generation changes nothing" "$T generate-cards --apps $D/apps --web $D/web"
say "The lesson records that read the changed sheet file are flagged too. Regeneration rewrites them."; say
run "4a. Lessons are regenerated" "$T build --no-pin-check"
say "The STE cards stay flagged: their English changed, and only a review clears that."; say
for c in EMCON FKEYS SETTINGS TRAINING; do $T review card $c --reviewer "demo reviewer (stands for a person)" >/dev/null; done
$T generate-cards --apps "$D/apps" --web "$D/web" >/dev/null
run "5. Reviewed corrections clear the card report" "$T check --no-pin-check"
sed -i '0,/^BEGIN_TEXT$/s//BEGIN_TEXT\nA new first sentence./' "$D/tut/tutorial/cards/en/TUNER.page"
$T generate-cards --apps "$D/apps" --web "$D/web" >/dev/null
say "Change: one sentence added to the English Tuner card, then generated."; say
run "6. An English edit flags its STE pair only" "$T check --no-pin-check"
run "7. Review clears it" "$T review card TUNER --reviewer 'demo reviewer (stands for a person)' && $T generate-cards --apps $D/apps --web $D/web && $T check --no-pin-check"
