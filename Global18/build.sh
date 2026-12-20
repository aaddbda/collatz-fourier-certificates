#!/bin/bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
mkdir -p work
g++ -O3 -fopenmp -std=c++20 last17.cpp -o work/last
g++ -O3 -fopenmp -std=c++20 third18.cpp -o work/third
g++ -O3 -fopenmp -std=c++20 -DDENSE third18.cpp -o work/dense
python3 plan18.py >work/panels
python3 roots18.py
