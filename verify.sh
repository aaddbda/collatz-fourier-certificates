#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-quick}" in quick|full) ;; *) echo "Use quick or full" >&2; exit 2;; esac
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
python3 check_links.py
# The expensive panel search is a separate, explicit opt-in.
bash Global18/check.sh
(cd Global22 && sha256sum --quiet -c SHA256SUMS)
for n in 42 43 44 45; do
  printf 'Checking Global%s\n' "$n"
  bash "Global$n/check.sh" "${1:-quick}"
done
bash Global46-50/verify.sh
python3 -B Global51-56/verify.py
for d in FiniteMoments ShortSpectra; do
  (cd "$d" && sha256sum --quiet -c SHA256SUMS)
done
python3 -B FiniteMoments/check.py
python3 -B Global57-58/verify.py
(cd Global74-88 && sha256sum --quiet -c SHA256SUMS)
python3 -B Global74-88/verify.py
(cd Global1-100 && sha256sum --quiet -c SHA256SUMS)
python3 -B Global1-100/verify.py
(cd Global96-HealthCheck && sha256sum --quiet -c SHA256SUMS)
python3 -B Global96-HealthCheck/verify.py
