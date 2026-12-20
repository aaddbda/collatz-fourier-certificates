#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for n in 81 243;do
  cp input/hits18.tsv aggregate.py "work/corr$n/"
  (cd "work/corr$n";python3 aggregate.py "$n")
  cp "work/corr$n/moments.tsv" "moments$n.tsv"
done
