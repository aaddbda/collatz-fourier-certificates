#!/bin/bash
set -euo pipefail
export OMP_NUM_THREADS=6
while read name T; do
 if [[ ${1:-} == resume && -s $name.rows && -s work/$name.rows ]];then continue;fi
 if [[ ${1:-} == resume ]]; then
  for ((i=0; i<180; i++)); do if [[ -s $name.last ]];then break;fi; sleep 1; done
 fi
 test -s $name.last
 work/third "$name" "$T" >work/$name.prune
 mv work/$name.prune $name.rows
 work/dense "$name" "$T" >work/$name.dense
 mv work/$name.dense work/$name.rows
 echo "$(date +%T) $name"
done <work/panels
