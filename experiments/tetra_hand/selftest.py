#!/usr/bin/env python3
"""FLOATING POINT self-test of tools.py: rho vs sampling, circle_value vs sampling, Bang bound rho >= 1/beta."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from tools import *
rng = np.random.default_rng(0)
w1 = w2 = 0; bang_ok = True
for it in range(300):
    P = to_ball(rng.normal(size=12) * rng.uniform(0.3, 2))
    U, m = facets(P)
    r = rho_planes(U, m); rs = rho_planes(U, m, sphere_only=True)
    Y = rng.normal(size=(20000, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
    samp = np.max(np.min(np.abs(Y @ U.T - m), axis=1))
    assert samp <= rs + 1e-9 and rs <= r + 1e-12
    w1 = max(w1, rs - samp)
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    cv = circle_value(U, m, n)
    a = np.array([1., 0, 0]) - n[0] * n; a /= np.linalg.norm(a); b = np.cross(n, a)
    t = np.linspace(0, 2 * math.pi, 20000)
    X = np.outer(np.cos(t), a) + np.outer(np.sin(t), b)
    cs = np.max(np.min(np.abs(X @ U.T - m), axis=1))
    assert cs <= cv + 1e-9 and cv <= rs + 1e-9, (cs, cv, rs)
    w2 = max(w2, cv - cs)
    if r < 1 / bang_beta(U) - 1e-12: bang_ok = False
print('rho_sphere - sample max gap', w1, '; circle - sample max gap', w2, '; Bang bound holds:', bang_ok)
# pencil check
ang = np.arange(4) * math.pi / 4; U = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1); m = np.zeros(4)
print('pencil: rho', rho_planes(U, m), 'circle', circle_value(U, m, [0, 0, 1]), '1/beta', 1 / bang_beta(U), 's', S)
