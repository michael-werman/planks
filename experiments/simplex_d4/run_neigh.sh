#!/bin/sh
# FLOATING POINT adversarial searches (see neighbourhood.py). The first runs (modes pencil, opt; logs
# log_neigh_pencil.txt, log_neigh_opt_partial.txt) showed that the worst case is alpha = 0 (pure offsets) with
# threshold exactly r_5, so opt is not continued; the runs below separate the directions.
python3 -I -B neighbourhood.py optalpha 0.14,0.18,0.22,0.26,0.30,0.35 2 300 > log_neigh_optalpha.txt 2>&1
python3 -I -B neighbourhood.py bestwin 0.14,0.18,0.22,0.26,0.30 2 300 > log_neigh_bestwin.txt 2>&1
python3 -I -B neighbourhood.py true 0.2,0.3,0.4,0.5,0.6 2 300 > log_neigh_true.txt 2>&1
