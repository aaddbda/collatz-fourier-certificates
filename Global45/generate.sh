#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${JOBS:-14} OMP_WAIT_POLICY=PASSIVE PYTHONDONTWRITEBYTECODE=1
mkdir -p work
cp input/groups.tsv work/
g++ -std=c++20 -O3 -fopenmp class.cpp -o work/class
(cd work;python3 ../input/phase16.py;./class >class.tmp;mv class.tmp class.bin;sha256sum class.bin)
