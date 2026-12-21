#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
sha256sum --quiet -c SHA256SUMS
python3 -B verify_bridge.py
(cd Global50 && python3 -B stand.py)
python3 -B supplement/recheck.py
if [[ "${WITH_LEAN:-0}" == 1 ]]; then
  exe=${LEAN_BIN:-lean}
  "$exe" --version | grep 'version 4.35.0-rc2,'
  scratch=$(mktemp -d)
  trap 'rm -rf -- "$scratch"' EXIT
  export LEAN_PATH="$scratch"
  files=(Global46/Positive46 Global47/Finite47 Global48/Cap48 Global48/Cost48 Global49/Cost49 Global49/Mixed49 Global50/Cost50 supplement/ReviewAmounts)
  for f in "${files[@]}"; do
    options=()
    if [[ $f == Global46/Positive46 ]]; then
      options=(-o "$scratch/Positive46.olean")
    fi
    "$exe" -j1 -DwarningAsError=true "${options[@]}" "$f.lean" >> "$scratch/report"
  done
  cat "$scratch/report"
  test "$(grep -c 'does not depend on any axioms$' "$scratch/report")" = 31
  test "$(grep -cF 'depends on axioms: [propext, Quot.sound]' "$scratch/report")" = 2
  test "$(wc -l < "$scratch/report")" = 33
  echo 'PASS 33 axiom reports across eight files'
fi
