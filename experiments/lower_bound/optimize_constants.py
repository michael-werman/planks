#!/usr/bin/env python3
"""FLOATING POINT exploration of the constants of the polar-cylinder bound (experiments/lower_bound/NOTES.md).
Cylinder Z = {a <= t <= a+h, |x_perp| <= r}, (a+h)^2 + r^2 <= 1; split at s0 = sin psi0, c0 = cos psi0.
Conditions: eps* = c0 a - s0 (1 + r) > 0 (> (1+gamma)/(d+1) for the all-n version);
f_B = 1/(r s0 (1-c0)); beta = h c0 (1 - gamma f_B)/(2(1+gamma)) > 2^{-d}. Output: best gamma per d."""
import math, sys
def best_gamma(d, alln):
    best = (0, None)
    for ia in range(1, 40):
        a = ia / 40
        for ir in range(1, 40):
            r = ir / 40
            if a * a + r * r >= 1: continue
            hmax = math.sqrt(1 - r * r) - a
            for ih in (0.25, 0.5, 0.75, 1.0):
                h = hmax * ih
                if h <= 0: continue
                for js in range(1, 60):
                    s0 = js / 60; c0 = math.sqrt(1 - s0 * s0)
                    es = c0 * a - s0 * (1 + r)
                    if es <= 0: continue
                    fB = 1 / (r * s0 * (1 - c0))
                    lo, hi = 0.0, 1 / fB
                    for _ in range(50):
                        g = (lo + hi) / 2
                        beta = h * c0 * (1 - g * fB) / (2 * (1 + g))
                        ok = beta > 2.0 ** (-d) and (not alln or (1 + g) / (d + 1) < es)
                        if ok: lo = g
                        else: hi = g
                    if lo > best[0]: best = (lo, dict(a=a, h=round(h, 4), r=r, s0=round(s0, 4)))
    return best
if __name__ == '__main__':
    for d in [int(x) for x in sys.argv[1:]]:
        ga, pa = best_gamma(d, True); gl, pl = best_gamma(d, False)
        thA = {2: 0.0535, 3: 0.0714}.get(d, 0.075 / math.sqrt(d))
        print('d=%4d  all n > d: gamma=%.4f %s | liminf: gamma=%.4f %s | Theorem A c_d > %.4f' % (d, ga, pa, gl, pl, thA), flush=True)
