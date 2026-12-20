#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
sha256sum --quiet -c SHA256SUMS
base=$PWD
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp -r input *.sh *.cpp *.py streams.sha256 "$tmp/"
cd "$tmp"
case "${1:-quick}" in
  full) bash corr.sh; sha256sum -c streams.sha256; bash collect.sh ;;
  quick) cp "$base"/moments*.tsv . ;;
  *) exit 2 ;;
esac
python3 settle.py
for f in moments{81,243}.tsv bounds{81,243}.tsv corr{81,243}.tsv; do cmp "$f" "$base/$f"; done
echo 'PASS Global42 weighted autocorrelations'
