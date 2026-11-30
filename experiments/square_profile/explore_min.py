"""FLOATING POINT EXPLORATION (not a certificate): is the profile of lines in the unit square
minimized at the edge midpoints?

h(z) = (2/3) int_0^pi l(theta, p)^3 dtheta,  p = p(theta, z) = -x sin(theta) + y cos(theta),
where l(theta, p) is the length of the chord of Q=[-1/2,1/2]^2 in direction theta at signed offset p
(a trapezoid in p):  with c=|cos|, s=|sin|, lo=|c-s|/2, hi=(c+s)/2,
    l = 1/max(c,s)            for |p| <= lo,
    l = (hi-|p|)/(c s)        for lo <= |p| <= hi,   0 beyond.
Derivatives: grad h = 2 int l^2 * dl/dp * (-sin, cos) dtheta.

Strategy tested (on the fundamental triangle T = {0 <= x <= -y <= 1/2}):
  (A) d h/d y > 0 in the interior of T  =>  min over T is on the bottom edge y=-1/2;
  (B) d h/d x > 0 on the bottom edge for 0 < x <= 1/2  =>  min at the midpoint (0,-1/2).
Usage: python3 explore_min.py [M]   (M = theta nodes, midpoint rule; default 400000)
"""
import sys, math, time
import numpy as np

t0 = time.time()
M = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
TH = (np.arange(M) + 0.5) * math.pi / M
C, S = np.abs(np.cos(TH)), np.abs(np.sin(TH))
cs, ss = np.cos(TH), np.sin(TH)
LO, HI, MX, CS = np.abs(C - S) / 2, (C + S) / 2, np.maximum(C, S), C * S
W = math.pi / M

def chord(p):
    ap = np.abs(p)
    l = np.where(ap <= LO, 1.0 / MX, np.where(ap <= HI, (HI - ap) / CS, 0.0))
    dl = np.where((ap > LO) & (ap < HI), -np.sign(p) / CS, 0.0)
    return l, dl

def h_and_grad(x, y):
    p = -x * ss + y * cs
    l, dl = chord(p)
    h = (2.0 / 3.0) * np.sum(l ** 3) * W
    g = 2.0 * l ** 2 * dl
    return h, np.sum(g * -ss) * W, np.sum(g * cs) * W

# sanity: known values
phi = (1 + 5 ** 0.5) / 2
print("FLOATING POINT  M=%d" % M)
print("h(0,-1/2) = %.8f  (exact (4sqrt5+11 log phi)/12 = %.8f)" % (h_and_grad(0, -0.5)[0], (4 * 5 ** 0.5 + 11 * math.log(phi)) / 12))
print("h(0,0) = %.6f   h(1/2,-1/2) = %.6f" % (h_and_grad(0, 0)[0], h_and_grad(0.5, -0.5)[0]))

# (A) sign of dh/dy on T (excluding a neighbourhood of the centre, where grad h = 0)
G = 161
worst = (1e9, None); cnt = 0; neg = 0
for x in np.linspace(0, 0.5, G):
    for y in np.linspace(-0.5, -x, max(2, int(round((0.5 - x) * 2 * (G - 1))) + 1)):
        _, hx, hy = h_and_grad(x, y)
        r = math.hypot(x, y)
        if r < 1e-12:
            continue
        cnt += 1
        if hy <= 0:
            neg += 1
        q = hy / r          # normalised by the distance to the centre (grad h ~ Hessian * z near 0)
        if q < worst[0]:
            worst = (q, (round(x, 4), round(y, 4)), hy)
print("(A) dh/dy on T: %d points, %d with dh/dy <= 0; min of (dh/dy)/|z| = %.4f at %s (dh/dy=%.3e)"
      % (cnt, neg, worst[0], worst[1], worst[2]))

# (A') near the centre: Hessian
eps = 1e-4
h0 = h_and_grad(0, 0)[0]
hxx = (h_and_grad(eps, 0)[0] - 2 * h0 + h_and_grad(-eps, 0)[0]) / eps ** 2
hxy = (h_and_grad(eps, eps)[0] - h_and_grad(eps, -eps)[0] - h_and_grad(-eps, eps)[0] + h_and_grad(-eps, -eps)[0]) / (4 * eps ** 2)
print("(A') Hessian at centre ~ [[%.4f, %.4f], [%.4f, %.4f]]" % (hxx, hxy, hxy, hxx))

# (B) sign of dh/dx on the bottom edge
xs = np.linspace(0, 0.5, 2001)[1:]
vals = np.array([h_and_grad(x, -0.5)[1] for x in xs])
print("(B) dh/dx on edge: min %.4e at x=%.4f, min of (dh/dx)/x = %.4f, all positive: %s"
      % (vals.min(), xs[vals.argmin()], (vals / xs).min(), bool((vals > 0).all())))
print("    h along edge x=0,.1,..,.5:", " ".join("%.5f" % h_and_grad(x, -0.5)[0] for x in np.linspace(0, 0.5, 6)))

# (C) inward normal derivative along the bottom edge (one-sided, at y=-1/2)
nd = np.array([h_and_grad(x, -0.5)[2] for x in np.linspace(0, 0.5, 11)])
print("(C) dh/dy on the edge y=-1/2, x=0..0.5:", " ".join("%.4f" % v for v in nd))
print("runtime %.1f s" % (time.time() - t0))
