#!/bin/bash
# NEEDS THE MiraZ PAGE AND ITS qa/ TOOLS (not included). Read it as an example of a number gate.
# bash gate.sh PAGE [OUTDIR]   run from <PROJECT>. PAGE = the built test page, for example qa/dev/n20.html
# Number gate before publishing. Copies nothing and publishes nothing. Exit 0 = every number check passed.
# A pass proves: it loads, no broken numbers, no page errors, no arm drawn inside out. It does NOT prove that it looks right:
# the pictures of references/checks.md section 2 and the film at full speed still have to be looked at.
# OPEN = list of open fault cards, one JSON object per line with id, grade (3 anyone sees it, 2 cheap or unnatural, 1 small), state.
# Cards of grade 2 or 3 with state "open" stop the gate. ONLY="syntax seat" runs some of the checks.
PG=$1; [ -f "$PG" ] || { echo "no page: $PG"; exit 2; }
HERE="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"; OUT=${2:-qa/gate/$(date +%m%d_%H%M%S)}; mkdir -p "$OUT"; OPEN=${OPEN:-qa/fix/open.jsonl}; FAIL=0
ONLY=${ONLY:-syntax allrun seat gmin smoke open}
want(){ [[ " $ONLY " == *" $1 "* ]]; }
# run NAME 'pattern that must be there' 'pattern that must not be there' command... : a failure is run once more, both logs are kept
run(){ local n=$1 good=$2 badp=$3; shift 3; local try
  for try in 1 2; do "$@" > "$OUT/$n.$try.txt" 2>&1; local x=$?
    if [ $x = 0 ] && grep -qE "$good" "$OUT/$n.$try.txt" && ! { [ -n "$badp" ] && grep -qE "$badp" "$OUT/$n.$try.txt"; }; then
      echo "ok    $n$([ $try = 2 ] && echo ' (only on the second run: note it)')"; return 0; fi; done
  echo "FAIL  $n, see $OUT/$n.*.txt"; tail -3 "$OUT/$n.2.txt" | cut -c1-300; FAIL=1; }
sha256sum "$PG" | tee "$OUT/page.sha256"
if want syntax; then for f in app/*.js; do node --check "$f" 2>"$OUT/syntax.txt" || { echo "FAIL  syntax $f"; FAIL=1; }; done; echo "done  syntax of app/*.js (the page itself is an older or newer build if app changed since)"; fi
want allrun && run allrun 'bad 0 .*errors 0' '' node qa/dev/allrun.cjs "$PG"
want seat && run seat 'seated acts [1-9].* bad 0 errors 0' 'CRASH|BROKEN' node "$HERE/seatrun.cjs" "$PG" "${SEATFIT:-o_navy}" "${SEATIDS:-all}"
want gmin && run gmin 'arms under .15: 0' '' node qa/dev/gmin.cjs "$PG"
want smoke && run smoke '390 errors 0' 'errors [1-9]|overflow [1-9]' node qa/dev/smokeT.cjs "$PG"
if want open; then if [ -f "$OPEN" ]; then node -e '
const L=require("fs").readFileSync(process.argv[1],"utf8").split("\n").filter(x=>x.trim()).map(JSON.parse).filter(q=>q.state=="open");
for(const q of L.sort((a,b)=>b.grade-a.grade))console.log("open  grade",q.grade,q.id,"|",(q.what||"").slice(0,160));
process.exit(L.some(q=>q.grade>=2)?1:0)' "$OPEN" || { echo "FAIL  open faults of grade 2 or 3"; FAIL=1; }
  else echo "note  no open-fault list at $OPEN: state the open faults by hand"; fi; fi
echo "not covered here: looks, softness, other outfits of the seat, camera (camtest), tracking (tracktest), keys and mouse (mirror, keytest), jolts (jerkall in lots)"
[ $FAIL = 0 ] && echo "GATE PASSED (numbers only)" || echo "GATE STOPPED: do not publish"; exit $FAIL
