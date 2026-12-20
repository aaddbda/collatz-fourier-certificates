#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${JOBS:-14} OMP_WAIT_POLICY=PASSIVE
sed '/^int main()/,$d' class.cpp >work/common.cpp
cat conv.cpp >>work/common.cpp
g++ -I. -std=c++20 -O3 -fopenmp work/common.cpp -o work/conv
(cd work;./conv <../input/test_indices.txt >conv.tmp;mv conv.tmp conv.bin;sha256sum conv.bin)
