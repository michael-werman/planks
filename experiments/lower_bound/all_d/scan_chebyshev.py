# FLOATING POINT. New argument (one cylinder + variance concentration). For all d >= d0 and n > d, suppose
# K eps <= 1 + eta. Conditions (worst case at d = d0):
#  (t0 + w0)^2 + r1^2 <= 1;  tau = c0 t0 - s0 (1 + r1) - (1 + eta)/(d0 + 1) > 0;
#  fB = 1/(r1 s0 (1 - c0)), fB eta (1 + eta) < 1;  beta = w0 c0 (1 - fB eta (1 + eta)) / (2 (1 + eta));
#  x = 2 eta d0/(d0-1) / tau^2  (Chebyshev fraction, using sigma^2 <= 2 eta d/(d-1)), x <= 1 and x^d0 < beta.
import math, numpy as np
def feasible(eta, d0):
    for s0 in np.linspace(0.05, 0.8, 76):
        c0 = math.sqrt(1 - s0 * s0)
        for r1 in np.linspace(0.05, 0.8, 76):
            fB = 1 / (r1 * s0 * (1 - c0))
            if fB * eta * (1 + eta) >= 1: continue
            for w0 in (0.005, 0.01, 0.02, 0.04, 0.08, 0.15, 0.25, 0.35):
                t0 = math.sqrt(1 - r1 * r1) - w0
                if t0 <= 0: continue
                tau = c0 * t0 - s0 * (1 + r1) - (1 + eta) / (d0 + 1)
                if tau <= 0: continue
                beta = w0 * c0 * (1 - fB * eta * (1 + eta)) / (2 * (1 + eta))
                x = 2 * eta * d0 / (d0 - 1) / tau ** 2
                if x <= 1 and x ** d0 < beta: return (round(t0, 3), w0, round(r1, 3), round(s0, 3), round(tau, 3))
    return None
for d0 in list(range(2, 16)) + [20, 30, 50, 100]:
    lo, hi, best = 0.0, 0.1, None
    for _ in range(22):
        mid = (lo + hi) / 2; f = feasible(mid, d0)
        if f: lo, best = mid, f
        else: hi = mid
    print('d0=%3d: eta ~ %.5f (1/%.0f)  (t0,w0,r1,s0,tau)=%s' % (d0, lo, 1 / lo if lo else float('inf'), best))
