#!/usr/bin/env python3
"""FLOATING POINT. Polish the second relaxed family (offsets about +-0.6, +-0.2, F about 0.400) found by
`relaxed.py profile` (results_relaxed_profile.json, delta = 0.5) with the unconstrained relaxed objective (sphere)."""
import json, math, numpy as np
from scipy.optimize import minimize
import relaxed as R
out = json.load(open('results_relaxed_profile.json'))
rng = np.random.default_rng(0)
for r in sorted([r for r in out if r['delta'] == 0.5], key=lambda r: r['value'])[:3]:
    U = np.array(r['U']); th = np.arccos(np.clip(r['m'], -1, 1))
    z = np.concatenate([U.ravel(), np.arctanh(np.clip((th - math.pi / 2) / (math.pi / 2), -0.999999, 0.999999))])
    for _ in range(6):
        z = minimize(R.obj, z + 1e-6 * rng.normal(size=16), method='Nelder-Mead',
                     options={'maxfev': 40000, 'xatol': 1e-13, 'fatol': 1e-15, 'adaptive': True}).x
    v, U2, th2, lam = R.final(z, True)
    m = np.cos(th2); A = [math.degrees(math.acos(np.clip(U2[i] @ U2[j], -1, 1))) for i, j in R.PAIRS]
    act = [(i, j, round(abs(th2[i] - th2[j]) - math.radians(a), 6), round(abs(th2[i] + th2[j] - math.pi) - (math.pi - math.radians(a)), 6))
           for (i, j), a in zip(R.PAIRS, A)]
    print(f"seed {r['seed']}: before {r['value']:.7f}  after {v:.10f}  lam={lam:.6f}  m={np.round(m, 6).tolist()}")
    print('   angles', np.round(A, 3).tolist())
    print('   constraint slacks (|dtheta|-A, |sum-pi|-(pi-A)), 0 = active:', act)
