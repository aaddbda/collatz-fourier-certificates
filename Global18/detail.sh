#!/bin/bash
set -euo pipefail
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
mkdir -p work
g++ -std=c++20 -O3 -fopenmp energy.cpp -o work/detail
python3 phase16.py
tail -n +2 candidates.tsv |cut -f1,2 |work/detail detail >detail.txt
test "$(wc -l <detail.txt)" = 86022
