#!/usr/bin/env python3
"""FLOATING POINT independent cross-check of 'no perfect 5-point configuration' (lattice_dirs.py is the exact proof).
Every bijection sigma: pairs -> Z_10 with sigma(12) = 0 (9! = 362880 of them) defines the linear system
(x_j - x_i) sin(pi s/10) - (y_j - y_i) cos(pi s/10) = 0, s = sigma(ij), whose solutions are the realisations
(translations always solve it).  A perfect configuration needs a kernel of dimension >= 3 containing a vector with
5 distinct points.  We report the number of sigma with kernel dimension >= 3 (singular values < 1e-9) and whether
any such kernel contains a non-degenerate configuration (random kernel vector, minimal pairwise distance).
Usage: python3 -I crosscheck_perfect5.py"""
import itertools, math
import numpy as np
n, K = 5, 10
pairs = list(itertools.combinations(range(n), 2))
rng = np.random.default_rng(0)
cnt3, nondeg, total = 0, 0, 0
perms = itertools.permutations(range(1, K))
while True:
    chunk = list(itertools.islice(perms, 20000))
    if not chunk:
        break
    S = np.array([(0,) + c for c in chunk])            # labels for pairs in order
    th = S * math.pi / K
    A = np.zeros((len(S), K, 2 * n))
    for r, (i, j) in enumerate(pairs):
        A[:, r, j] += np.sin(th[:, r]); A[:, r, i] -= np.sin(th[:, r])
        A[:, r, n + j] -= np.cos(th[:, r]); A[:, r, n + i] += np.cos(th[:, r])
    U, sv, Vt = np.linalg.svd(A)
    # kernel dimension = 2n - rank
    rank = (sv > 1e-9).sum(1)
    kd = 2 * n - rank
    total += len(S)
    for idx in np.nonzero(kd >= 3)[0]:
        cnt3 += 1
        ker = Vt[idx][rank[idx]:]
        v = rng.normal(size=len(ker)) @ ker
        P = np.c_[v[:n], v[n:]]
        dmin = min(np.linalg.norm(P[i] - P[j]) for i, j in pairs)
        if dmin > 1e-6 * np.abs(P).max():
            nondeg += 1
print(f"bijections checked: {total}; kernel dim >= 3: {cnt3}; with a non-degenerate realisation: {nondeg}")
