"""FLOATING POINT EXPLORATION: Laplacian of the line profile h of the unit square Q=[-1/2,1/2]^2.

For fixed theta, h's integrand depends on z only through the offset p = z.n_theta (|grad p| = 1), so
    Lap h(z) = (2/3) int_0^pi (l_theta^3)''(p(theta,z)) dtheta   (distributionally).
With c=|cos|, s=|sin|: on the sloping part of the trapezoid l_theta, (l^3)'' = 6 l/(cs)^2; at the two
kinks |p| = lo, (l^3)' jumps by -3 L^2/(cs), L = 1/max(c,s); at |p| = hi, l = 0 (no mass).
The kinks met at z are the lines through z and a corner v, and d/dtheta of (z-v).n_theta has modulus
|z-v| there. Hence
    Lap h(z) = 4 int_{corner-cutting chords through z} l/(cs)^2 dtheta  -  2 sum_{v corner} L_v^2/(c_v s_v |z-v|).
Usage: python3 laplacian.py [M]
"""
import sys, math
import numpy as np
M = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
TH = (np.arange(M) + 0.5) * math.pi / M
C, S = np.abs(np.cos(TH)), np.abs(np.sin(TH))
cs, ss = np.cos(TH), np.sin(TH)
LO, HI, MX, CS = np.abs(C - S) / 2, (C + S) / 2, np.maximum(C, S), C * S
W = math.pi / M
CORNERS = [(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5)]

def lap(x, y):
    p = -x * ss + y * cs
    ap = np.abs(p)
    slope = (ap > LO) & (ap < HI)
    l = np.where(slope, (HI - ap) / CS, 0.0)
    pos = 4.0 * np.sum(l / CS ** 2) * W
    neg = 0.0
    for vx, vy in CORNERS:
        dx, dy = vx - x, vy - y
        d = math.hypot(dx, dy)
        c, s = abs(dx) / d, abs(dy) / d
        L = 1.0 / max(c, s)
        neg += 2.0 * L ** 2 / (c * s * d)
    return pos - neg, pos, neg

if __name__ == "__main__":
    print("FLOATING POINT  M=%d" % M)
    print("centre: Lap = %.4f (Hessian estimate gave 2*(-22.5495) = -45.099)" % lap(0, 0)[0])
    for z in [(0.012, -0.366), (0.2, -0.3), (0.0, -0.45)]:
        print("z=%s: Lap = %.4f (pos %.3f, neg %.3f)" % ((z,) + lap(*z)))
    G = 201; best = (-1e9, None)
    for x in np.linspace(0, 0.5, G)[:-1]:
        for y in np.linspace(-0.5, -x, max(3, int(round((0.5 - x) * 2 * (G - 1))) + 1))[1:]:
            if abs(x) + 1e-12 >= 0.5 or y <= -0.5 + 1e-9:
                continue
            v = lap(x, y)[0]
            if v > best[0]:
                best = (v, (round(x, 4), round(y, 4)))
    print("max Lap over interior grid of the triangle (grid %d): %.4f at %s" % (G, best[0], best[1]))
