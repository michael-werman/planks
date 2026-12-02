# FLOATING POINT: for each starting dimension d0, the largest eta0 for which the cylinder argument of Prop. uniform
# works for ALL d >= d0 (conditions are monotone in d), over a grid of (t0, w0, r1, s0).
import math, numpy as np
def feasible(eta, d0):
    for s0 in np.linspace(0.2, 0.8, 61):
        c0 = math.sqrt(1 - s0 * s0)
        for r1 in np.linspace(0.1, 0.8, 71):
            for w0 in (0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.2):
                t0 = math.sqrt(1 - r1 * r1) - w0
                if t0 <= 0: continue
                if c0 * t0 - s0 * (1 + r1) <= (1 + eta) / (d0 + 1): continue
                fB = 1 / (r1 * s0 * (1 - c0))
                if eta * fB >= 1: continue
                b0 = w0 * c0 * (1 - eta * fB) / (2 * (1 + eta))
                if b0 > 2.0 ** (-d0): return (round(t0, 3), w0, round(r1, 3), round(s0, 3))
    return None
for d0 in range(2, 16):
    lo, hi, best = 0.0, 0.05, None
    for _ in range(25):
        mid = (lo + hi) / 2; f = feasible(mid, d0)
        if f: lo, best = mid, f
        else: hi = mid
    print('d0=%2d: best eta0 ~ %.5f (1/%.0f)  params %s' % (d0, lo, 1 / lo if lo else float('inf'), best))
