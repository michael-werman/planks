#!/bin/bash
# FLOATING POINT experiment driver (sequential). Logs: log_<group>.txt
cd "$(dirname "$0")"
python3 -I run_families.py base 96 "ring R=1.6" > log_base_ring16.txt 2>&1
python3 -I run_families.py base 96 "ring R=2/n" > log_base_ring2.txt 2>&1
python3 -I run_families.py spread 96 > log_spread.txt 2>&1
python3 -I run_families.py clusters 64 > log_clusters.txt 2>&1
python3 -I run_families.py scale 64 > log_scale.txt 2>&1
python3 -I run_families.py mixed 64 > log_mixed.txt 2>&1
