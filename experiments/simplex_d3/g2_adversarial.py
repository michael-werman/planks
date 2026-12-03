#!/usr/bin/env python3
"""FLOATING POINT. Adversarial search: smallest true margin F - s over configurations (4 unit normals, offsets |m_i| <= Mmax)
where (G2') fails for every labeling (g2fast.slack < 0). Objective F - s + 10 max(0, slack + tau), tau = 1e-4, by
differential evolution then Nelder-Mead; also Nelder-Mead from the one-parameter boundary points of NOTES.md.
Usage: python3 g2_adversarial.py Mmax seed maxiter     (seed < 0: start from scan boundary points)"""
import sys, math, json, numpy as np
from scipy.optimize import differential_evolution, minimize
import relaxed as R, g2fast as G
s = R.S8; TAU = 1e-4
Mmax, seed, maxiter = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
def unpack(z):
    U = z[:12].reshape(4, 3); U = U / np.maximum(np.linalg.norm(U, axis=1), 1e-9)[:, None]
    return U, Mmax * np.tanh(z[12:16])
def obj(z):
    U, m = unpack(z); sl = G.slack(U, m)
    return R.value(U, m) - s + 10 * max(0.0, sl + TAU)
if seed >= 0:
    res = differential_evolution(obj, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=20,
                                 polish=False, tol=1e-12, init='sobol')
    z = res.x
else:
    ang = np.arange(4) * math.pi / 4; rng = np.random.default_rng(-seed)
    tilt = [np.array([0.47, 0, 0, 0]), np.array([0.2, -0.2, 0.2, -0.2])][(-seed) % 2]
    U0 = np.stack([np.cos(ang) * np.cos(tilt), np.sin(ang) * np.cos(tilt), np.sin(tilt)], 1)
    z = np.concatenate([(U0 + 0.01 * rng.normal(size=(4, 3))).ravel(), 0.1 * rng.normal(size=4)])
for _ in range(4):
    z = minimize(obj, z, method='Nelder-Mead', options={'maxfev': 20000, 'adaptive': True, 'xatol': 1e-11, 'fatol': 1e-13}).x
U, m = unpack(z); sl = G.slack(U, m); F = R.value(U, m) - s
Gm = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(Gm[i, j]), 0, 1))), 2) for i, j in R.PAIRS]
print(f'Mmax={Mmax} seed={seed}: F-s={F:.5f} slack={sl:+.2e} m={np.round(m, 4).tolist()} line angles={ang}', flush=True)
json.dump(dict(Mmax=Mmax, seed=seed, F_minus_s=F, slack=sl, U=U.tolist(), m=m.tolist()),
          open(f'g2adv_M{Mmax}_s{seed}.json', 'w'))
