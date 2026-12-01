#!/usr/bin/env python3
"""FLOATING POINT: rho of the Theorem B configuration for n = d+1 (theta_k = pi k/(d+1) + theta0) at finite r, eta,
and a hill-climb started from it (does any nearby simplex beat sin(pi/(2(d+1)))?).  Usage: python3 pencil_family.py d"""
import sys, math, numpy as np
from simplex_ball import facets, rho
d = int(sys.argv[1]); n = d + 1; conj = math.sin(math.pi / (2 * n))
def config(r, eta, th0):
    th = math.pi * np.arange(n) / n + th0; tau = -1 / np.tan(th); P = np.zeros((n, d))
    for k in range(n):
        P[k, :d - 2] = eta * np.array([tau[k] ** e for e in range(1, d - 1)])
        w = r / (1j - tau[k]); P[k, d - 2] = w.real; P[k, d - 1] = w.imag
    return P
def R(P):
    if np.max(np.linalg.norm(P, axis=1)) > 1: return 9.0
    if abs(np.linalg.det(P[1:] - P[0])) < 1e-14: return 9.0
    return rho(*facets(P))
print('d=%d conj=%.7f' % (d, conj))
for th0 in (0.05, 0.2, math.pi / (2 * n)):
    for eta in (0.05, 0.2):
        for r in (0.01, 0.1, 0.3, 0.5):
            P = config(r, eta, th0)
            if np.max(np.linalg.norm(P, axis=1)) <= 1:
                print('th0=%.3f eta=%.2f r=%.2f rho=%.7f ratio=%.5f' % (th0, eta, r, R(P), R(P) / conj))
# hill climb from several of them
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
for (r, eta, th0) in [(0.3, 0.2, 0.2), (0.5, 0.05, 0.05), (0.1, 0.05, 0.2)]:
    P = config(r, eta, th0); v = R(P); step = 0.05
    while step > 1e-5:
        improved = False
        for _ in range(300):
            Q = P + step * rng.normal(size=P.shape); w = R(Q)
            if w < v: P, v, improved = Q, w, True
        if not improved: step /= 2
    print('hill-climb from (r,eta,th0)=(%.2f,%.2f,%.2f): rho=%.7f ratio=%.5f max|p|=%.4f' % (r, eta, th0, v, v / conj, np.max(np.linalg.norm(P, axis=1))), flush=True)
