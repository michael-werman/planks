#!/bin/bash
# FLOATING POINT, sequential.
for n in 3 4 5 6; do python3 -I relw_refine.py general 2 $n 12 $((n+100)); done
for n in 5 6; do python3 -I relw_refine.py central 2 $n 6 $((n+200)); done
for n in 4 5; do python3 -I relw_refine.py general 3 $n 8 $((n+300)) 40; done
for n in 4 5; do python3 -I relw_refine.py central 3 $n 4 $((n+400)) 40; done
echo ALLDONE
