#!/bin/sh
# FLOATING POINT. Reduced final queue (replaces the tail of run_local.sh, run_v3.sh, run_v2.sh, run_box.sh for time).
while pgrep -f "simplex_local.py thin" > /dev/null; do sleep 15; done
python3 -I -B box_adversarial.py 1 150 > log_box_adversarial.txt 2>&1
python3 -I -B simplex_local.py outside 0.1,0.14,0.2,0.3 1 200 simplex > log_outside_simplex.txt 2>&1
python3 -I -B neighbourhood.py v2all 0.15,0.2,0.25,0.3 1 200 > log_neigh_v2all.txt 2>&1
