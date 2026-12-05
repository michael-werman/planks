#!/bin/bash
# FLOATING POINT, sequential.
for n in 3 4 5 6; do python3 -I relw.py general 2 $n 30 $n 6000; done
for n in 3 4 5 6; do python3 -I relw.py central 2 $n 12 $((n+10)) 6000; done
for K in 3 6 10 15; do python3 -I relw.py pencil $K 12 $K; done
echo ALLDONE
