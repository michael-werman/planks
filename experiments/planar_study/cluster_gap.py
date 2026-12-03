#!/usr/bin/env python3
"""FLOATING POINT. Near-central (cluster) limit value for n points in the plane.

If all points of P_r = r Q (Q fixed, r -> 0) shrink to the centre, the spanned lines tend to the central lines with the
directions of Q's spanned lines, and rho(P_r) -> sin(G(Q)/2), where G(Q) is the largest gap of these directions mod pi
(the covering radius of central lines; Lemma 2.1 of Paper I with j = 1, d = 2). This script minimises G(Q) over Q
(random restarts + Nelder-Mead on the 2n coordinates) and prints c(n) = sin(G_min/2), to be compared with the best finite
configurations (planar_study, d2_small_n). Lower reference: pi/K (K equally spaced directions); moment-curve construction:
pi/p_2(n).
Usage: python3 cluster_gap.py n_min n_max restarts seed
"""
import sys, math
import numpy as np
from scipy.optimize import minimize

def gap(z, n):
    Q = z.reshape(n, 2); I, J = np.triu_indices(n, 1); D = Q[J] - Q[I]
    if np.min(np.hypot(D[:, 0], D[:, 1])) < 1e-9: return math.pi
    a = np.sort(np.mod(np.arctan2(D[:, 1], D[:, 0]), math.pi))
    return float(max(np.max(np.diff(a)), a[0] + math.pi - a[-1]))

P2 = {3: 3, 4: 6, 5: 9, 6: 13, 7: 17, 8: 24, 9: 30, 10: 36, 11: 45, 12: 56}   # p_2(n) (read off the d2_small_n table / paper)

if __name__ == '__main__':
    n0, n1, R, seed = (int(a) for a in sys.argv[1:5])
    rng = np.random.default_rng(seed)
    for n in range(n0, n1 + 1):
        K = n * (n - 1) // 2; best = (math.inf, None)
        for _ in range(R):
            z = rng.normal(size=2 * n)
            for it in range(3):
                res = minimize(gap, z, args=(n,), method='Nelder-Mead',
                               options={'maxfev': 4000 * n, 'xatol': 1e-10, 'fatol': 1e-12, 'adaptive': True})
                z = res.x
            if res.fun < best[0]: best = (res.fun, res.x)
        G = best[0]
        print(f"n={n:2d} K={K:2d}  G_min*K/pi={G*K/math.pi:.4f}  cluster value sin(G/2)={math.sin(G/2):.7f}  "
              f"equal-spacing sin(pi/2K)={math.sin(math.pi/(2*K)):.7f}  construction sin(pi/2p2)="
              f"{math.sin(math.pi/(2*P2[n])) if n in P2 else float('nan'):.7f}", flush=True)
        np.save(f'cluster_best_n{n}.npy', best[1].reshape(n, 2))
