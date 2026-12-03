#!/usr/bin/env python3
"""FLOATING POINT exploration of an ANALYTIC lower bound for lambda_3(4) (the proof uses no computer; this script
only locates the constant). If a tetrahedron with vertices in B^3 has rho = eps, then with v a maximiser in Bang's
lemma (lem:bang), c_i = |<u_i, v>| (normals oriented so <u_i,v> >= 0), z_i = m_i / c_i (the height where H_i crosses
the axis R v) and t_i = tan(angle(u_i, v)):
 (B) sum_i c_i >= 1/eps                                              [Bang, lem:bang]
 (S) sum_i w_eps(|m_i|) >= pi, |m_i| = c_i |z_i|                       [sphere covered; GKP, as in prop:nearcentral]
 (P) eps >= max_{+-} min_i c_i |1 -+ z_i|                              [the poles +-v are witnesses]
 (A) eps >= max_{|z| <= 1} min_i c_i |z - z_i|                         [every point of the axis is a witness]
 (E) |z_i - z_j| <= t_i + t_j                                          [H_i, H_j share an edge meeting B]
eps* = least eps for which (B), (S), (P), (E) are simultaneously satisfiable; then lambda_3(4) >= eps*.
Usage: python3 analytic_bound.py [constraints, default BSPE]"""
import sys, math, itertools, numpy as np
from scipy.optimize import differential_evolution
CON = sys.argv[1] if len(sys.argv) > 1 else 'BSPE'
def w(m, e):
    return math.acos(max(-1.0, min(1.0, m - e))) - math.acos(max(-1.0, min(1.0, m + e)))
def axis_best(c, z):
    """max over |y| <= 1 of min_i c_i |y - z_i|: endpoints and weighted equalisers of pairs."""
    cand = [-1.0, 1.0]
    for i, j in itertools.combinations(range(4), 2):
        cand += [(c[i] * z[i] + c[j] * z[j]) / (c[i] + c[j])]
        if abs(c[i] - c[j]) > 1e-12: cand += [(c[i] * z[i] - c[j] * z[j]) / (c[i] - c[j])]
    cand = np.clip(cand, -1, 1)
    return float(max(min(c * np.abs(y - z)) for y in cand))
def violation(x, e):
    c = np.clip(x[:4], 1e-6, 1.0); z = x[4:]; t = np.sqrt(1 - c ** 2) / c; v = 0.0
    if 'B' in CON: v += max(0.0, 1 / e - c.sum())
    if 'S' in CON: v += max(0.0, math.pi - sum(w(abs(c[i] * z[i]), e) for i in range(4)))
    if 'P' in CON:
        v += max(0.0, max(min(c * np.abs(1 - z)), min(c * np.abs(1 + z))) - e)
    if 'A' in CON:
        v += max(0.0, axis_best(c, z) - e)
    if 'E' in CON:
        for i, j in itertools.combinations(range(4), 2): v += max(0.0, abs(z[i] - z[j]) - t[i] - t[j])
    return v
def feasible(e, seeds=6):
    best = 9
    for s in range(seeds):
        r = differential_evolution(violation, [(0.02, 1)] * 4 + [(-3, 3)] * 4, args=(e,), seed=s, tol=1e-14,
                                   maxiter=1500, polish=True)
        best = min(best, r.fun)
        if best < 1e-10: return True, r.x
    return False, None
lo, hi = 0.25, 0.40
for _ in range(14):
    mid = (lo + hi) / 2; ok, x = feasible(mid)
    if ok: hi = mid; xs = x
    else: lo = mid
print('# FLOATING POINT; constraints %s: eps* in [%.5f, %.5f]' % (CON, lo, hi))
c = np.clip(xs[:4], 0, 1); z = xs[4:]
print('# witness at eps=%.5f: c=%s z=%s |m|=%s' % (hi, np.round(c, 4), np.round(z, 4), np.round(np.abs(c * z), 4)))
