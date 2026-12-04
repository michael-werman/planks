#!/bin/bash
# third batch (FLOATING POINT): scale2 (rerun after fixing the out-of-disc check), large spread families up to n=256
cd "$(dirname "$0")"
python3 -I run_families.py scale2 96 > log_scale2.txt 2>&1
python3 -I run_large.py > log_large.txt 2>&1
