#!/usr/bin/env python3
"""EXACT (integer brute force): p_2(n) = largest N such that some n-subset of Z_N has its sums of two distinct
elements covering Z_N.  WLOG 0 is in the subset (translation).  Scans N downward from C(n,2).
Usage: python3 -I p2_exact.py n_min n_max"""
import sys, time
from itertools import combinations
def ok(N, n):
    for rest in combinations(range(1, N), n - 1):
        S = (0,) + rest
        if len({(a + b) % N for a, b in combinations(S, 2)}) == N:
            return S
    return None
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    t = time.time()
    for N in range(n * (n - 1) // 2, n - 1, -1):
        S = ok(N, n)
        if S:
            print(f"p_2({n}) = {N}, e.g. {S}; {time.time()-t:.1f}s", flush=True)
            break
