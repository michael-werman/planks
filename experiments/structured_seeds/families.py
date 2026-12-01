#!/usr/bin/env python3
"""Exploration (not a certificate): efficiency N/C(m,d) of the largest N for which a set of a given family covers Z_N by
sums of d distinct elements. Coverage is decided exactly (integer DP over Z_N: cnt_k <- cnt_k + roll(cnt_{k-1}, x)).
Families: 'random' (best of R random m-subsets of Z_N), 'subgroup' (the order-m subgroup of Z_p^*, p prime, m | p-1),
'subgroup0' (subgroup together with 0, size m+1, compared at its own size).
For random sets, a covering N exists with positive probability; we scan N downward and report the largest N covered by
one of R tries (a lower bound for what random sets reach). Usage: python3 families.py d m1 m2 ...
"""
import sys, math, random
import numpy as np

def covers(S, N, d):
    cnt = [np.zeros(N, dtype=np.int64) for _ in range(d + 1)]
    cnt[0][0] = 1
    for x in S:
        for k in range(d, 0, -1):
            cnt[k] += np.roll(cnt[k - 1], x % N)
            np.minimum(cnt[k], 1 << 40, out=cnt[k])
    return bool((cnt[d] > 0).all())

def isprime(p):
    if p < 2: return False
    for q in range(2, int(p ** 0.5) + 1):
        if p % q == 0: return False
    return True

def subgroup(m, p):
    # generator of Z_p^*, then element of order m
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and isprime(q)]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): break
    h = pow(g, (p - 1) // m, p)
    return [pow(h, i, p) for i in range(m)]

def best_subgroup(d, m, zero):
    C = math.comb(m + (1 if zero else 0), d)
    p = C
    while p > m:
        if (p - 1) % m == 0 and isprime(p):
            S = subgroup(m, p) + ([0] if zero else [])
            if covers(S, p, d): return p
        p -= 1
    return None

def best_random(d, m, R=3, seed=1):
    rng = random.Random(seed)
    C = math.comb(m, d)
    N = C
    while N > m:
        for _ in range(R):
            if covers(rng.sample(range(N), m), N, d): return N
        N -= max(1, N // 200)
    return None

if __name__ == '__main__':
    d = int(sys.argv[1])
    for m in map(int, sys.argv[2:]):
        C = math.comb(m, d); C0 = math.comb(m + 1, d)
        Nr = best_random(d, m); Ns = best_subgroup(d, m, False); N0 = best_subgroup(d, m, True)
        f = lambda N, CC: ('%7s' % N) + (' (%.3f)' % (N / CC) if N else '        ')
        print('d=%d m=%3d  C=%8d  random %s  subgroup %s  subgroup+0 (m+1 elts) %s' % (d, m, C, f(Nr, C), f(Ns, C), f(N0, C0)), flush=True)
