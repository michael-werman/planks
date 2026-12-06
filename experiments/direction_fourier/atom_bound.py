"""FLOATING POINT (exploration). Single-atom limit nu = delta_c, |c| = t: circle test bound
   beta(t) = max( pi*(1-t)/2 , sup_{R^2 > 1-t^2} L(t,R)/2 ),  L(t,R) = R * |{psi : |c + R e^{i psi}| <= 1}|."""
import numpy as np
def L(t, R):
    if t == 0:
        return 2 * np.pi * R if R <= 1 else 0.0
    g = (1 - t * t - R * R) / (2 * R * t)
    if g >= 1: return 2 * np.pi * R
    if g <= -1: return 0.0
    return R * 2 * (np.pi - np.arccos(g))
def beta(t):
    Rs = np.linspace(np.sqrt(max(1 - t * t, 0)) + 1e-9, 1 + t, 4000)
    b2 = max(L(t, R) / 2 for R in Rs) if t > 0 else 0
    return max(np.pi * (1 - t) / 2, b2), b2
ts = np.linspace(0, 1, 201)
vals = [beta(t)[0] for t in ts]
k = int(np.argmin(vals))
for t in (0, 0.25, 0.5, 0.75, 0.9, 1.0):
    print('t = %.2f  beta = %.4f' % (t, beta(t)[0]))
print('min over t: beta = %.4f at t = %.3f   (compare 181/180 = %.4f, pi/2 = %.4f)' % (vals[k], ts[k], 181/180, np.pi/2))
