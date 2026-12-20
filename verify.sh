#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-quick}" in quick|full) ;; *) echo "Use quick or full" >&2; exit 2;; esac
for n in 43 44 45; do
  printf 'Checking Global%s\n' "$n"
  bash "Global$n/check.sh" "${1:-quick}"
done
