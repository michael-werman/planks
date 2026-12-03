#!/usr/bin/env python3
"""FLOATING POINT. Cluster (near-central) limit value, seeded from the moment-curve construction.
For each n, find a restricted 2-basis of Z_N, N = p_2(n) (random-restart local search; every residue a sum of two distinct
elements), form Q = {sin(t_k) e^{-i t_k}}, t_k = pi b_k / N + pi/(2N) (Lemma 2.2 of Paper I, d = 2: the spanned directions of Q
are the sums t_k + t_l), check G(Q) = pi/N, then polish G with Nelder-Mead and also from the best of cluster_gap.py.
Prints sin(G/2) before and after the polish. Usage: python3 cluster_seeded.py n_min n_max seed
"""
import sys, math, itertools
import numpy as np
from scipy.optimize import minimize
from cluster_gap import gap, P2

def covers(B, N):
    S = set((a + b) % N for a, b in itertools.combinations(B, 2)); return len(S) == N

def find_basis(n, N, rng, tries=20000):
    for _ in range(tries):
        B = list(rng.choice(N, n, replace=False))
        for it in range(400):
            S = [(a + b) % N for a, b in itertools.combinations(B, 2)]
            missing = N - len(set(S))
            if missing == 0: return sorted(int(b) for b in B)
            i = rng.integers(n); old = B[i]; best = (missing, old)
            for c in range(N):
                if c in B: continue
                B[i] = c; m = N - len(set((a + b) % N for a, b in itertools.combinations(B, 2)))
                if m < best[0]: best = (m, c)
            B[i] = best[1]
            if best[1] == old and rng.random() < 0.3: B[i] = int(rng.choice([c for c in range(N) if c not in B]))
    return None

if __name__ == '__main__':
    n0, n1, seed = (int(a) for a in sys.argv[1:4]); rng = np.random.default_rng(seed)
    for n in range(n0, n1 + 1):
        N = P2[n]; B = find_basis(n, N, rng)
        if B is None: print(f"n={n}: no basis found for N={N}", flush=True); continue
        t = math.pi * np.array(B) / N + math.pi / (2 * N)
        Q = np.stack([np.sin(t) * np.cos(t), -np.sin(t) * np.sin(t)], 1); z = Q.ravel()
        G0 = gap(z, n)
        for it in range(6):
            z = minimize(gap, z + 1e-4 * rng.normal(size=z.size), args=(n,), method='Nelder-Mead',
                         options={'maxfev': 6000 * n, 'xatol': 1e-12, 'fatol': 1e-14, 'adaptive': True}).x
        G1 = gap(z, n)
        try:
            z2 = np.load(f'cluster_best_n{n}.npy').ravel(); G2 = gap(z2, n)
        except FileNotFoundError:
            G2 = math.inf
        G = min(G1, G2)
        print(f"n={n:2d} basis(Z_{N})={B}  construction sin(pi/2N)={math.sin(G0/2):.7f}  after polish={math.sin(G1/2):.7f}  "
              f"best cluster found={math.sin(G/2):.7f}  (G*K/pi={G*n*(n-1)/2/math.pi:.4f})", flush=True)
