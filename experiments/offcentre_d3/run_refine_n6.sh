#!/bin/bash
# FLOATING POINT, sequential (one process at a time).
python3 -I refine.py 6 0    40 31 40 structured_n6.json@4 line:3 random:5 > log_refine_n6_delta0.txt 2>&1
python3 -I refine.py 6 0.25 40 32 40 random:4 > log_refine_n6_delta0.25.txt 2>&1
echo ALLDONE
