#!/usr/bin/env python3
"""EXACT (integer brute force).  "Circle plus centre": m points e^{2 pi i b_k/N} (b_k in Z_N, N even) and the centre 0.
Chord directions are pi(b_i+b_j)/N + pi/2, radius directions are 2 pi b_k/N; in units pi/N the labels are
b_i + b_j + N/2 (i<j) and 2 b_k.  c(m) := largest even N such that some m-set B has these C(m+1,2) labels
covering Z_N; then g(m+1) <= pi/c(m) (if no three of the m+1 points are collinear, i.e. no b_i - b_j = N/2).
Compare with p_2(m+1).  WLOG 0 in B.
Usage: python3 -I centre_basis.py m_min m_max"""
import sys, time
from itertools import combinations
def ok(N, m):
    h = N // 2
    for rest in combinations(range(1, N), m - 1):
        B = (0,) + rest
        S = {(a + b + h) % N for a, b in combinations(B, 2)} | {(2 * b) % N for b in B}
        if len(S) == N:
            if all((a - b) % N != h for a, b in combinations(B, 2)):
                return B
    return None
for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    t = time.time()
    K = m * (m + 1) // 2
    for N in range(K - (K % 2), 1, -2):
        B = ok(N, m)
        if B:
            print(f"m={m} (n={m+1} points): largest even N = {N}, B = {B}  [{time.time()-t:.1f}s]", flush=True)
            break
