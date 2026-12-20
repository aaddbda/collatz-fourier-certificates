#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=11
while read name T; do
 if [[ ${1:-} == resume && -s $name.last ]];then continue;fi
 work/last <work/$name.in >work/$name.tmp
 mv work/$name.tmp $name.last
 echo "$(date +%T) $name"
done <work/panels
