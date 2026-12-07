#!/bin/sh
# FLOATING POINT (see simplex_local.py). Waits for run_neigh.sh to finish.
while pgrep -f run_neigh.sh > /dev/null; do sleep 20; done
python3 -I -B simplex_local.py thin 0.1,0.03,0.01,0.003 4 300 > log_thin.txt 2>&1
python3 -I -B simplex_local.py outside 0.02,0.05,0.1,0.14,0.2,0.3 2 300 planes > log_outside_planes.txt 2>&1
python3 -I -B simplex_local.py outside 0.05,0.1,0.14,0.2,0.3 2 300 simplex > log_outside_simplex.txt 2>&1
