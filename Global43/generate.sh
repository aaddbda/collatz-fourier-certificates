#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${JOBS:-14} OMP_WAIT_POLICY=PASSIVE
n=${1:-40}
step=${2:-1}
d=work/k${n}_${step}
mkdir -p "$d/input"
cp input/{angles.py,energy.cpp,phase16.py} "$d/input/"
cp input/groups.tsv lags.cpp "$d/"
(cd "$d";g++ -std=c++20 -O3 -fopenmp -DCOUNT="$n" -DSTEP="$step" lags.cpp -o lags;python3 input/phase16.py;./lags >result.bin;sha256sum result.bin)
