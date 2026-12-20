#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${JOBS:-14} OMP_WAIT_POLICY=PASSIVE
mkdir -p work
for n in 81 243; do
  d="work/corr$n"
  mkdir -p "$d"
  cp input/{angles.py,energy.cpp,phase16.py} input/regular/groups.tsv "$d/"
  sed 's@input/energy.cpp@energy.cpp@' corr.cpp >"$d/corr.cpp"
  (
   cd "$d"
   opt=()
   if test "$n" = 81; then opt=(-DONLY81);fi
   g++ -std=c++20 -O3 -fopenmp "${opt[@]}" corr.cpp -o corr
   python3 phase16.py
   ./corr > result.bin
   sha256sum result.bin
  )
done
