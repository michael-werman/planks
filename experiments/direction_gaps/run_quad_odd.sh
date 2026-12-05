#!/bin/sh
# odd N only, appends to log_quad_odd.txt
cd /home/user/planks/experiments/direction_gaps
for N in $(seq 41 2 105); do python3 -I quad_classify.py $N $N show >> log_quad_odd.txt 2>&1; done
