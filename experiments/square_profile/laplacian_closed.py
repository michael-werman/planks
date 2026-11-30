"""Closed form for the Laplacian of the line profile h of the unit square Q=[-1/2,1/2]^2 (d=2, j=1),
h(z) = (2/3) int_0^pi len_theta(z)^3 dtheta.

Derivation (see laplacian.py for the distributional formula):
    Lap h(z) = sum over the four corners v of [ P_v(z) - N_v(z) ],
with (a, b) the distances from z to the two sides of Q meeting at v, d = sqrt(a^2+b^2), and
    N_v = 2 d^3 / (a b max(a,b)^2)                         (kink of len^3 on the line through z and v),
    P_v = 4 [ a G(m) + b H(m) ]_{m=b/(1-a)}^{m=(1-b)/a}   if a+b < 1, else 0   (chords cutting corner v),
    G(m) = -(1+m^2)^{3/2}/m + (3/2)(m sqrt(1+m^2) + asinh m),
    H(m) = -(1+m^2)^{3/2}/(2 m^2) + (3/2)(sqrt(1+m^2) - asinh(1/m)).
Here a chord through z cutting corner v has slope -m in local coordinates at v, intercepts X = a + b/m <= 1 and
Y = b + a m <= 1, length X sqrt(1+m^2), and contributes l/(cs)^2 dtheta = (a m + b)(1+m^2)^{3/2}/m^3 dm.

Part 1 (symbolic, exact): antiderivatives and the centre value -32 sqrt 2.
Part 2 (FLOATING POINT): comparison with the theta-integral formula of laplacian.py, and the maximum over a
grid of the fundamental triangle 0 <= x <= -y <= 1/2.
Usage: python3 laplacian_closed.py [grid]
"""
import sys, math, time
import sympy as sp

t0 = time.time()
m = sp.symbols('m', positive=True)
Gs = -(1 + m**2)**sp.Rational(3, 2) / m + sp.Rational(3, 2) * (m * sp.sqrt(1 + m**2) + sp.asinh(m))
Hs = -(1 + m**2)**sp.Rational(3, 2) / (2 * m**2) + sp.Rational(3, 2) * (sp.sqrt(1 + m**2) - sp.asinh(1 / m))
assert sp.simplify(sp.diff(Gs, m) - (1 + m**2)**sp.Rational(3, 2) / m**2) == 0
assert sp.simplify(sp.diff(Hs, m) - (1 + m**2)**sp.Rational(3, 2) / m**3) == 0
print("exact: G' = (1+m^2)^(3/2)/m^2 and H' = (1+m^2)^(3/2)/m^3 verified symbolically")

def corner_terms_sym(a, b):
    d = sp.sqrt(a**2 + b**2)
    N = 2 * d**3 / (a * b * sp.Max(a, b)**2)
    if sp.simplify(a + b - 1) >= 0:
        return 0, N
    m1, m2 = b / (1 - a), (1 - b) / a
    F = a * Gs + b * Hs
    return 4 * (F.subs(m, m2) - F.subs(m, m1)), N

half = sp.Rational(1, 2)
cen = sum(p - n for p, n in [corner_terms_sym(half, half)] * 4)
print("exact: Lap h(0,0) =", sp.nsimplify(sp.simplify(cen)), "=", sp.simplify(cen + 32 * sp.sqrt(2)) == 0 and "-32*sqrt(2)" or "?")

# ---- floating point --------------------------------------------------------------------------------
def G(t): return -(1 + t*t)**1.5 / t + 1.5 * (t * math.sqrt(1 + t*t) + math.asinh(t))
def H(t): return -(1 + t*t)**1.5 / (2 * t*t) + 1.5 * (math.sqrt(1 + t*t) - math.asinh(1 / t))

def corner(a, b):
    d = math.hypot(a, b)
    N = 2 * d**3 / (a * b * max(a, b)**2)
    if a + b >= 1:
        return 0.0, N
    m1, m2 = b / (1 - a), (1 - b) / a
    P = 4 * ((a * G(m2) + b * H(m2)) - (a * G(m1) + b * H(m1)))
    return P, N

def lap_closed(x, y):
    tot = 0.0
    for a, b in [(0.5 - x, 0.5 - y), (0.5 + x, 0.5 - y), (0.5 + x, 0.5 + y), (0.5 - x, 0.5 + y)]:
        P, N = corner(a, b)
        tot += P - N
    return tot

if __name__ == "__main__":
    sys.argv = sys.argv[:1] + ["200000"] + sys.argv[2:] if len(sys.argv) < 2 else sys.argv
    import importlib.util
    spec = importlib.util.spec_from_file_location("lapnum", __file__.replace("laplacian_closed.py", "laplacian.py"))
    lapnum = importlib.util.module_from_spec(spec)
    argv = sys.argv; sys.argv = ["laplacian.py", "200000"]; spec.loader.exec_module(lapnum); sys.argv = argv
    print("FLOATING POINT comparison with the theta-integral formula (M=200000):")
    for z in [(0, 0), (0.012, -0.366), (0.2, -0.3), (0, -0.45), (0.3, -0.31), (0.1, -0.1), (0.45, -0.46), (0.25, -0.25)]:
        print("  z=%-14s closed %.6f   theta-integral %.6f" % (z, lap_closed(*z), lapnum.lap(*z)[0]))
    Gd = int(argv[1]) if len(argv) > 1 and argv[1] != "200000" else 801
    best = (-1e18, None)
    for i in range(Gd):
        x = 0.5 * i / (Gd - 1)
        if x >= 0.5:
            continue
        k = max(3, int(round((0.5 - x) * 2 * (Gd - 1))) + 1)
        for jj in range(1, k):
            y = -0.5 + (0.5 - x) * jj / (k - 1)
            v = lap_closed(x, y)
            if v > best[0]:
                best = (v, (x, y))
    print("FLOATING POINT: max of the closed form over the triangle grid (%d): %.6f at (%.5f, %.5f)" % (Gd, best[0], *best[1]))
    print("runtime %.1f s" % (time.time() - t0))
