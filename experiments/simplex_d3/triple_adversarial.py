#!/usr/bin/env python3
"""FLOATING POINT. Adversarial search for configurations where the triple route fails (E > 0), |m_i| <= Mmax.
Maximises E (triple_route.E_of) by differential evolution, and separately by Nelder-Mead from perturbed central pencils.
Usage: python3 triple_adversarial.py Mmax seed maxiter"""
import sys, math, numpy as np
from scipy.optimize import differential_evolution, minimize
import relaxed as R, triple_route as T
Mmax, seed, maxiter = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); s = R.S8
def unpack(z):
    U = z[:12].reshape(4, 3); U = U / np.maximum(np.linalg.norm(U, axis=1), 1e-9)[:, None]; return U, Mmax * np.tanh(z[12:])
def negE(z):
    U, m = unpack(z); return -T.E_of(U, m)
if seed >= 0:
    res = differential_evolution(negE, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=8, polish=False, tol=1e-9)
    z = res.x
else:
    rng = np.random.default_rng(-seed); ang = np.arange(4) * math.pi / 4
    U0 = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1)
    z = np.concatenate([(U0 + 0.05 * rng.normal(size=(4, 3))).ravel(), 0.3 * rng.normal(size=4)])
    z = minimize(negE, z, method='Nelder-Mead', options={'maxfev': 3000, 'adaptive': True}).x
U, m = unpack(z); E = T.E_of(U, m); F = R.value(U, m) - s
G = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(G[i, j]), 0, 1))), 2) for i, j in R.PAIRS]
print(f'Mmax={Mmax} seed={seed}: max E found {E:.6f}  (F-s = {F:.6f})  m={np.round(m, 4).tolist()}  line angles={ang}', flush=True)
