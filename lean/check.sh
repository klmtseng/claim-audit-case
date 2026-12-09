#!/bin/bash
# Compiles the Lean reasoning, then runs mutation controls: each single-fact change must break the build.
# Usage: bash lean/check.sh        exit 0 = build passes AND every mutant fails
set -u
cd "$(dirname "$0")"
LEAN="$HOME/.elan/bin/lean +leanprover/lean4:v4.34.1"
build() { ( cd "$1" && $LEAN -o Facts.olean Facts.lean > build.log 2>&1 && LEAN_PATH=. $LEAN Logic.lean >> build.log 2>&1 ); }
python3 gen_facts.py > /dev/null || { echo "RESULT: FAIL (generator)"; exit 1; }
build . ; base=$?
echo "base build exit=$base"
fail=0
[ $base -ne 0 ] && fail=1
MUTANTS=(
 's/def p : Frac := ⟨51, 276⟩/def p : Frac := ⟨5, 276⟩/'
 's/def trueEffect : Int := (-100)/def trueEffect : Int := 0/'
 's/def mdePopulation : Nat := 200/def mdePopulation : Nat := 150/'
 's/def analystSawThrough : Nat := 290/def analystSawThrough : Nat := 276/'
 's/def lStar : Nat := 0/def lStar : Nat := 3/'
 's/(6, 150)/(6, 200)/'
 's/def blocks : List Int := \[(-190), 13/def blocks : List Int := [(-190), (-13)/'
 's/def corrByLag : List Int := \[(-117), (-90), (-77)\]/def corrByLag : List Int := [(-117), 90, (-77)]/'
)
for m in "${MUTANTS[@]}"; do
  d=$(mktemp -d); cp Facts.lean Logic.lean "$d/"; sed -i "$m" "$d/Facts.lean"
  if cmp -s "$d/Facts.lean" Facts.lean; then echo "mutant NOT APPLIED: $m"; fail=1
  else build "$d"; e=$?; if [ $e -eq 0 ]; then echo "mutant SURVIVED: $m"; fail=1; else echo "mutant killed: $m"; fi; fi
  rm -rf "$d"
done
if [ $fail -eq 0 ]; then echo "RESULT: PASS (base builds; ${#MUTANTS[@]} of ${#MUTANTS[@]} mutants killed)"; exit 0; else echo "RESULT: FAIL"; exit 1; fi
