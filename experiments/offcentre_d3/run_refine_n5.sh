#!/bin/bash
# FLOATING POINT, sequential (one process at a time).
python3 -I refine.py 5 0    60 21 40 random:20 line:6 structured_n5.json@6 multistart_n5_seed1.json@5 > log_refine_n5_delta0.txt 2>&1
python3 -I refine.py 5 0.25 60 22 40 random:10 structured_n5.json@4 > log_refine_n5_delta0.25.txt 2>&1
python3 -I refine.py 5 0.5  60 23 40 random:10 structured_n5.json@4 > log_refine_n5_delta0.5.txt 2>&1
echo ALLDONE
