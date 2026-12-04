#!/usr/bin/env python3
"""FLOATING POINT exploration (not a certificate): for the two-ball argument of prop:uniform, the largest eta0 for which
some (s0, r) gives t_* > 0 and gamma > 2^-d, with eps = (1+eta0)/(d+1) (K >= d+1). Grid search over s0, r, bisection on eta0.
t_* = (1-r)c0 - r - s0 - eps, c0 = sqrt(1-s0^2); gamma = (r - eta0/(1-c0))/(1+eta0)."""
import numpy as np
S = np.linspace(0.005, 0.8, 800)[:, None]; R = np.linspace(0.005, 0.6, 800)[None, :]
C = np.sqrt(1 - S**2)
def ok(eta, d):
    t = (1 - R) * C - R - S - (1 + eta) / (d + 1)
    g = (R - eta / (1 - C)) / (1 + eta)
    return bool(np.any((t > 0) & (g > 2.0**-d)))
for d in range(2, 13):
    lo, hi = 0.0, 0.2
    if not ok(1e-9, d): print(d, 'none'); continue
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ok(m, d) else (lo, m)
    print('d=%2d  eta_max ~ %.5f  (1/%.1f)' % (d, lo, 1 / lo))

# One-ball variance argument of prop:alld (worst case K >= 3, q^d <= q^2): need t_* > 0, q = 4 eta/((1+eta) t_*^2) <= 1
# and q^2 < gamma, with eps = (1+eta)/3.
def ok_alld(eta):
    t = (1 - R) * C - R - S - (1 + eta) / 3
    g = (R - eta / (1 - C)) / (1 + eta)
    with np.errstate(divide='ignore', invalid='ignore'):
        q = 4 * eta / ((1 + eta) * t**2)
    return bool(np.any((t > 0) & (q <= 1) & (q**2 < g)))
lo, hi = 0.0, 0.05
for _ in range(50):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if ok_alld(m) else (lo, m)
print('prop:alld (all d >= 2): eta_max ~ %.6f  (1/%.1f)' % (lo, 1 / lo))
