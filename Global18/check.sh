#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
mkdir -p work
if [[ ${1:-} == full ]]; then
 bash build.sh
 bash last.sh
 bash third.sh
 bash regen16.sh
 bash tail.sh
 bash detail.sh
 python3 price18.py jobs
fi
if [[ -f powers.bin || ${1:-} == full ]];then
 sha256sum --quiet -c RAW.sha256
 python3 cover.py |cmp - cover.log
 python3 price18.py |cmp - price.log
 echo "Coverage and pricing PASS"
else
 echo "Summary only. Use bash check.sh full to regenerate raw tables."
fi
python3 report18.py |cmp - summary.log
sha256sum --quiet -c SHA256SUMS
echo "Global18 PASS"
