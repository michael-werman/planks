#!/bin/bash
# second batch (FLOATING POINT)
cd "$(dirname "$0")"
python3 -I run_families.py scale2 96 > log_scale2.txt 2>&1
python3 -I run_families.py clusters2 112 > log_clusters2.txt 2>&1
python3 -I run_large.py > log_large.txt 2>&1
