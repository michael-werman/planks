#!/usr/bin/env python3
"""FLOATING POINT. Off-centre pencils for d = 4: five hyperplanes through a common 2-flat at distance delta from 0.
This is a planar problem: five lines through a point p, |p| = delta, in the unit disc; by homogeneity about p the
maximum over the disc of the minimum distance is attained on the circle. h(delta) = min over the line directions.
(Analogue of `../simplex_d3/degenerate.py H` for d = 3, where h(1) = 2/5 is a second local minimum.)
Usage: python3 -I -B pencils_offcentre.py
"""
import math
import numpy as np
from scipy.optimize import minimize, differential_evolution

S = math.sin(math.pi / 10)
TH = np.linspace(0, 2 * np.pi, 7201)[:-1]
X = np.stack([np.cos(TH), np.sin(TH)], 1)


def F(phis, delta):
    p = np.array([delta, 0.0])
    U = np.stack([np.cos(phis), np.sin(phis)], 1)
    vals = np.min(np.abs((X - p) @ U.T), axis=1)
    i = int(np.argmax(vals))
    # refine around the best sample (1-D golden section on the circle)
    f = lambda t: -np.min(np.abs((np.array([math.cos(t), math.sin(t)]) - p) @ U.T))
    a, b = TH[i] - 2 * np.pi / 7200, TH[i] + 2 * np.pi / 7200
    g = (math.sqrt(5) - 1) / 2
    for _ in range(40):
        c, d = b - g * (b - a), a + g * (b - a)
        if f(c) < f(d):
            b = d
        else:
            a = c
    return max(vals[i], -f(0.5 * (a + b)))


if __name__ == '__main__':
    print('# FLOATING POINT. python3 -I -B pencils_offcentre.py ; s = sin(pi/10) = %.6f' % S)
    for delta in np.linspace(0, 1, 11):
        best = (9, None)
        for seed in range(3):
            res = differential_evolution(lambda z: F(z, delta), [(0, np.pi)] * 5, seed=seed, maxiter=200, tol=1e-10,
                                         polish=False)
            r2 = minimize(lambda z: F(z, delta), res.x, method='Nelder-Mead',
                          options=dict(xatol=1e-10, fatol=1e-12, maxfev=4000))
            if r2.fun < best[0]:
                best = (r2.fun, np.sort(np.mod(r2.x, np.pi)))
        ang = best[1]; gaps = np.degrees(np.diff(np.r_[ang, ang[0] + np.pi]))
        print('delta=%.1f h=%.6f h-s=%+.5f directions(deg)=%s gaps=%s' %
              (delta, best[0], best[0] - S, np.round(np.degrees(ang), 2), np.round(gaps, 2)), flush=True)
