#!/bin/bash
# Background batch: try to beat 7/18 (N/k^2 > 7/18). Heuristic; 'none' means not found, not nonexistence.
cd "$(dirname "$0")"
run(){ k=$1; N=$2; for s in 1 2 3; do python3 search.py $k $N 300 $s; done; }
export -f run
{
  echo "start $(date -u +%FT%TZ) on $(git -C /home/user/planks rev-parse --short HEAD)"
  printf '%s\n' "15 88" "15 89" "15 90" "15 92" "16 100" "16 102" "17 113" "17 115" "18 126" "13 66" "13 62" \
    | xargs -P "$(nproc)" -n 2 bash -c 'run "$0" "$1"'
  echo "end $(date -u +%FT%TZ)"
} > batch.log 2>&1
