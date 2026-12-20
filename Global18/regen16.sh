#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=11 PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
mkdir -p work regular/work
for m in 1643 670; do
 g++ -O3 -std=c++20 -fopenmp -DROWS=$m energy.cpp -o work/energy$m
 if [[ $m == 1643 ]]; then
  python3 phase16.py
  work/energy1643
 else
  (cd regular; python3 ../phase16.py; ../work/energy670)
 fi
done
g++ -O3 -std=c++20 -fopenmp peel.cpp -o work/peel
(cd regular; python3 ../order.py |../work/peel >fourth_moments.bin)
sha256sum --quiet -c BINARIES.sha256
