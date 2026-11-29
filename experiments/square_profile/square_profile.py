"""Profile h(z) for lines (d=2, j=1) and uniform points in the unit square Q0=[-1/2,1/2]^2.

h(z) = (2/3) * int_0^pi c_theta(z)^3 dtheta, where c_theta(z) is the length of the chord of Q0 through z
in direction theta (from Lemma 3.2(c) with b = pi, kappa_1 = 2, g_L(p) = c^3/3).

Part 1 (exact, sympy): the value at an edge midpoint, (4 sqrt5 + 11 log phi)/12.
Part 2 (FLOATING POINT, exploration only): h on a grid of Q0 and a local refinement; reports the minimiser.
Usage: python3 square_profile.py [grid]   (default grid 201)
"""
import sys, time, math
import numpy as np
import sympy as sp

t0 = time.time()
# ---- Part 1: exact midpoint value ------------------------------------------------------------------
u = sp.symbols('u', positive=True)
phi = (1 + sp.sqrt(5)) / 2
ua = sp.atan(2)
I1 = sp.Rational(1, 8) * sp.integrate(sp.sec(u)**3, (u, 0, ua))   # ray hits a side: length 1/(2 cos u)
I2 = sp.integrate(sp.csc(u)**3, (u, ua, sp.pi / 2))               # ray hits the top: length 1/sin u
hmid = sp.Rational(2, 3) * 2 * (I1 + I2)
target = (4 * sp.sqrt(5) + 11 * sp.log(phi)) / 12
diff = sp.simplify(sp.expand_log(sp.simplify(hmid - target), force=True))
print("exact midpoint h - (4 sqrt5 + 11 log phi)/12 =", diff, " (numeric %.3e)" % float(sp.N(hmid - target, 50)))
print("c_Q0 = 8/h_mid = 96/(4 sqrt5+11 log phi) =", float(sp.N(96 / (4 * sp.sqrt(5) + 11 * sp.log(phi)), 20)))

# ---- Part 2: floating point ------------------------------------------------------------------------
def chord(x, y, th):
    """length of chord of Q0 through (x,y) with direction (cos th, sin th); vectorised in th."""
    c, s = np.cos(th), np.sin(th)
    big = 1e300
    with np.errstate(divide='ignore', invalid='ignore'):
        # parameters where the line meets x=+-1/2 and y=+-1/2
        tx1 = np.where(np.abs(c) > 1e-15, (0.5 - x) / c, big); tx2 = np.where(np.abs(c) > 1e-15, (-0.5 - x) / c, -big)
        ty1 = np.where(np.abs(s) > 1e-15, (0.5 - y) / s, big); ty2 = np.where(np.abs(s) > 1e-15, (-0.5 - y) / s, -big)
    tmax = np.minimum(np.maximum(tx1, tx2), np.maximum(ty1, ty2))
    tmin = np.maximum(np.minimum(tx1, tx2), np.minimum(ty1, ty2))
    return np.maximum(tmax - tmin, 0.0)

M = 20000
TH = (np.arange(M) + 0.5) * math.pi / M  # midpoint rule; integrand is piecewise smooth
def h(x, y):
    return (2.0 / 3.0) * np.sum(chord(x, y, TH) ** 3) * (math.pi / M)

print("FLOATING POINT: h(edge midpoint) = %.10f, formula %.10f" % (h(0.0, -0.5), float(sp.N(target))))
print("FLOATING POINT: h(centre) = %.6f, h(corner) = %.6f" % (h(0, 0), h(0.5, 0.5)))
G = int(sys.argv[1]) if len(sys.argv) > 1 else 201
xs = np.linspace(0, 0.5, G)            # by symmetry, the triangle 0 <= x <= -y <= 1/2 suffices
best = (1e9, None)
for x in xs:
    for y in np.linspace(-0.5, -x, max(2, int(round((0.5 - x) / 0.5 * (G - 1))) + 1)):
        v = h(x, y)
        if v < best[0]:
            best = (v, (x, y))
print("FLOATING POINT grid %d: min h = %.8f at %s" % (G, best[0], best[1]))
# boundary profile along the bottom edge
edge = [(x, h(x, -0.5)) for x in np.linspace(0, 0.5, 26)]
print("FLOATING POINT h along bottom edge x=0..0.5:", " ".join("%.4f" % v for _, v in edge))
print("runtime %.1f s" % (time.time() - t0))
