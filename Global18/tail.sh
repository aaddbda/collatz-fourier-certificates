#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6} PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
mkdir -p work
g++ -O3 -std=c++20 -fopenmp tail18.cpp -o work/tail
cd regular
python3 ../phase16.py
python3 ../order.py tail |../work/tail >tail.bin
