#!/bin/bash
# FLOATING POINT runs, sequential (one process at a time).
set -x
python3 -I basin.py 5 0    30 11 1500 4 multistart_n5_seed1.json structured_n5.json > log_basin_n5_delta0.txt 2>&1
python3 -I basin.py 5 0.25 30 12 1500 3 random structured_n5.json   > log_basin_n5_delta0.25.txt 2>&1
python3 -I basin.py 5 0.5  30 13 1500 3 random structured_n5.json   > log_basin_n5_delta0.5.txt 2>&1
echo ALLDONE
