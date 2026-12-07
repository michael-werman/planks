#!/usr/bin/env python3
"""FLOATING POINT sanity check of the general-K caps lemma and near-pencil proposition (proof.md), K = d+1.
(1) Step 1 identity part: for ARBITRARY unit normals, labellings and offsets |m_i| <= min(0.6, 0.95(1-s)),
      max_j Phi_j >= (1/K)[(Lambda - pi) + max_i Delta(|m_i|) - sum_i chi(m_i)],  Lambda = sum_{j<K} l_j.
(2) Near the pencil (|c_k - q_k| <= alpha, |m_k| <= M, M + alpha = r_K * u, u in (0,1]):
      max_j Phi_j >= 0; the pencil-coefficient Step-2 slack is >= 0; the lens point of the window with Phi >= 0 is at
      distance >= s from all K hyperplanes; max over the sphere (sphere_only rho_planes) >= s.
Usage: python3 -I -B check_lemma.py N   (N trials per K and part)
"""
import sys, math, time
import os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402

def run(K, N, rng):
    d = K - 1; s = P.s_of(K); rK = P.r_of(K)
    Delta = lambda t: math.asin(s + t) - math.asin(s - t)
    chi = lambda t: math.asin(s + t) + math.asin(s - t) - 2 * math.asin(s)
    w1 = math.inf
    for _ in range(N):
        U = rng.normal(size=(K, d)); U /= np.linalg.norm(U, axis=1)[:, None]
        mu = min(0.6, 0.95 * (1 - s)); m = rng.uniform(-mu, mu, K) * rng.uniform(0, 1)
        perm = rng.permutation(K); sg = rng.choice([-1.0, 1.0], K)
        C, T = P.caps(U, m, perm, sg)
        ph = P.Phi(C, T)
        Lam = sum(P.ang(C[j], C[j + 1]) for j in range(K))
        rhs = ((Lam - math.pi) + max(Delta(abs(x)) for x in m) - sum(chi(x) for x in m)) / K
        w1 = min(w1, ph.max() - rhs)
    wphi = wsl = wlens = wsph = math.inf
    for it in range(N):
        tot = rK * rng.uniform(0.2, 1.0) if it % 4 else rK
        a = rng.uniform(0, tot); M = tot - a
        U, m, Q = P.random_near_pencil(rng, K, d, a, M)
        m[rng.integers(K)] = rng.choice([-1, 1]) * M
        C, T = P.caps(U, m, tuple(range(K)), (1.0,) * K)
        ph = P.Phi(C, T); j = int(np.argmax(ph)); k = (j + K + 1) % (2 * K)
        wphi = min(wphi, ph.max())
        wsl = min(wsl, P.step2_pencil_slack(C, T))
        r = np.pi / 2 - np.arcsin(T)
        x = P.lens_point(C[k], r[k], C[(k + K - 1) % (2 * K)], r[(k + K - 1) % (2 * K)])
        wlens = min(wlens, float(np.min(np.abs(U @ x - m))) - s)
        if it < N // 10:
            wsph = min(wsph, P.rho_planes(U, m, sphere_only=True) - s)
    print(f'K={K} (d={d}) s={s:.6f} r_K={rK:.6f}: (1) min[maxPhi - RHS] = {w1:.3e} (>=0);'
          f' (2) min maxPhi = {wphi:.3e}, min Step-2 slack = {wsl:.4f}, min lens dist - s = {wlens:.3e},'
          f' min sphere max-min - s = {wsph:.3e}', flush=True)

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    rng = np.random.default_rng(0); t0 = time.time()
    print('# FLOATING POINT. python3 -I -B check_lemma.py', N)
    for K in (3, 4, 5, 6, 7):
        run(K, N, rng)
    print('# wall %.0f s' % (time.time() - t0))
