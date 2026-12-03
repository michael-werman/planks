#!/usr/bin/env python3
"""FLOATING POINT exploration: for which d0 do some (s0, r) satisfy the two conditions of prop:uniform
(t_* = (1-r)c0 - r - s0 - (1+eta)/(d0+1) > 0 and gamma = (r - eta/(1-c0))/(1+eta) > 2^{-d0}), eta = 1/50?
Exploratory only; not a proof."""
import numpy as np
eta = 0.02
S, R = np.meshgrid(np.linspace(0.01, 0.99, 1981), np.linspace(0.001, 0.5, 1999))
C = np.sqrt(1 - S**2)
for d0 in range(12, 5, -1):
    t = (1 - R) * C - R - S - (1 + eta) / (d0 + 1)
    g = (R - eta / (1 - C)) / (1 + eta)
    okm = (t > 0) & (g > 2.0**-d0)
    if okm.any():
        i = np.argmax(np.where(okm, np.minimum(t, g - 2.0**-d0), -1))
        print('d0=%2d feasible, e.g. s0=%.3f r=%.3f  t_*=%.4f gamma=%.5f vs 2^-d0=%.5f' % (
            d0, S.flat[i], R.flat[i], t.flat[i], g.flat[i], 2.0**-d0))
    else:
        print('d0=%2d infeasible on the grid' % d0)
