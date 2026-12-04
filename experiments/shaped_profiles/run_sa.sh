#!/bin/bash
# usage: run_sa.sh BINARY  -> log of the largest N found by basis_sa for each m (heuristic, exact verification)
B=$1
for m in 8 10 12 14 16 20 24 28 32 40; do
  a=$(( (m+1)/2 )); add=$(( a*(m-a+1) ))
  best=""
  N=$add
  fails=0
  while [ $fails -lt 2 ]; do
    ok=0
    for seed in 1 2 3; do
      r=$($B $m $N $(( 400000 * m )) $seed)
      if [ "${r:0:5}" = "FOUND" ]; then best="$r"; ok=1; break; fi
    done
    if [ $ok = 1 ]; then fails=0; else fails=$((fails+1)); fi
    N=$((N+1))
  done
  echo "m=$m additive_N=$add  $best"
done
