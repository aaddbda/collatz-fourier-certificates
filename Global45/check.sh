#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=${JOBS:-14} OMP_WAIT_POLICY=PASSIVE
if test -f SHA256SUMS;then sha256sum --quiet -c SHA256SUMS;fi
python3 -u check.py "${1:-quick}"
