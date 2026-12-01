#!/usr/bin/env python3
"""Seed search driver (heuristic; FLOATING-POINT-free but not exhaustive: a failure proves nothing).
For each (d, n): coarse scan of N downward from 0.95*C(n,d) in steps of ~1.5% of C(n,d) until a seed is found, then a
fine scan of every N above the coarse hit (coverage is not monotone in N). Each attempt: ./anneal d n N iters restarts.
Every FOUND seed is re-checked exactly by verify.is_seed before it is recorded. Output: results.jsonl, one line per (d,n).
Usage: python3 search.py [budget_factor]"""
import json, math, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from verify import is_seed

BF = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
PAIRS = [(2, n) for n in (12, 14, 16, 18, 20)] + [(3, n) for n in (8, 10, 12, 14, 16, 18)] + \
        [(4, n) for n in (8, 10, 12, 14, 16)] + [(5, n) for n in (10, 11, 12, 13, 14)] + [(6, n) for n in (12, 13, 14)]

def attempt(d, n, N, seed):
    C = math.comb(n, d)
    iters = int(BF * max(2e6, 4e3 * C)); restarts = 4
    p = subprocess.run(['./anneal', str(d), str(n), str(N), str(iters), str(restarts), str(seed)], capture_output=True, text=True)
    line = p.stdout.strip()
    if line.startswith('FOUND'):
        S = [int(x) for x in line.split(':')[1].split()]
        assert is_seed(d, N, S), line
        return N, S
    return N, None

def best_for(pool, d, n):
    C = math.comb(n, d); step = max(1, round(0.015 * C))
    hi = int(0.95 * C); hit = None; N = hi
    while hit is None and N > n:
        batch = [N - k * step for k in range(4) if N - k * step > n]
        for N2, S in pool.map(lambda m: attempt(d, n, m, m), batch):
            if S is not None and (hit is None or N2 > hit[0]): hit = (N2, S)
        N = batch[-1] - step
    top = min(hi, hit[0] + step - 1)
    cand = list(range(top, hit[0], -1))
    for i in range(0, len(cand), 4):
        for N2, S in pool.map(lambda m: attempt(d, n, m, 7 * m), cand[i:i + 4]):
            if S is not None and N2 > hit[0]: hit = (N2, S)
    return hit

if __name__ == '__main__':
    with ThreadPoolExecutor(4) as pool, open('results.jsonl', 'a') as out:
        for d, n in PAIRS:
            t0 = time.time()
            N, S = best_for(pool, d, n)
            C = math.comb(n, d)
            rec = dict(d=d, n=n, N=N, S=S, efficiency_N_over_binom=N / C, sigma_d_factorial=float(Fraction(N * math.factorial(d), n ** d)),
                       density=str(Fraction(N, n ** d)), budget_factor=BF, seconds=round(time.time() - t0, 1))
            out.write(json.dumps(rec) + '\n'); out.flush()
            print('d=%d n=%2d N=%5d  N/C(n,d)=%.3f  sigma*d! >= N d!/n^d = %.3f  (%.0fs)' %
                  (d, n, N, N / C, rec['sigma_d_factorial'], rec['seconds']), flush=True)
