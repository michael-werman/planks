#!/usr/bin/env python3
"""FLOATING POINT. Stronger adversarial search for E > 0 (triple route), central and offset cases:
DE (popsize 12, maxiter given) then Nelder-Mead polish of max E. Usage: python3 triple_adversarial2.py Mmax seed maxiter"""
import sys, math, numpy as np
from scipy.optimize import differential_evolution, minimize
import relaxed as R, triple_route as T
Mmax, seed, maxiter = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); s = R.S8
def unpack(z):
    U = z[:12].reshape(4, 3); U = U / np.maximum(np.linalg.norm(U, axis=1), 1e-9)[:, None]; return U, Mmax * np.tanh(z[12:])
def negE(z):
    U, m = unpack(z); return -T.E_of(U, m)
res = differential_evolution(negE, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=12, polish=False, tol=1e-12)
z = res.x
for _ in range(2):
    z = minimize(negE, z, method='Nelder-Mead', options={'maxfev': 4000, 'adaptive': True, 'xatol': 1e-9, 'fatol': 1e-11}).x
U, m = unpack(z); E = T.E_of(U, m); F = R.value(U, m) - s
G = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(G[i, j]), 0, 1))), 2) for i, j in R.PAIRS]
np.save(f'triple_adv_M{Mmax}_s{seed}.npy', np.concatenate([U.ravel(), m]))
print(f'Mmax={Mmax} seed={seed}: max E found {E:.6f}  (F-s = {F:.6f})  m={np.round(m, 4).tolist()}  line angles={ang}', flush=True)
