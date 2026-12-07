# Exact (Fraction) independent check that the 5-point cluster has covering radius <= 0.1705.
# Bound used: dist(x,L) <= dist(x,L0) + dist(0,L), L0 the central parallel; covering radius of
# central lines in B^2 = sin(G/2), G the largest gap of directions mod pi.
from fractions import Fraction as F
from itertools import combinations
S = F(1, 10**12)
pts = [(0,0),(10**6,0),(686808,111689),(134167,-477248),(619207,-873598)]
P = [(F(x)*S, F(y)*S) for x,y in pts]
assert all(x*x+y*y <= 1 for x,y in P)
lines = []
for (i,p),(j,q) in combinations(enumerate(pts),2):
    dx, dy = q[0]-p[0], q[1]-p[1]
    if dy < 0 or (dy == 0 and dx < 0): dx, dy = -dx, -dy
    lines.append(((dx,dy),(i,j)))
# collinearity check
for a,b,c in combinations(pts,3):
    assert (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) != 0
# mu_i^2 exactly
mu2 = []
for (dx,dy),(i,j) in lines:
    px,py = P[i]
    cr = dx*py - dy*px
    mu2.append(F(cr*cr, dx*dx+dy*dy))
M = F(2, 10**6)
assert max(mu2) <= M*M
# sort directions in [0,pi) exactly: all have dy>0 or (dy==0,dx>0); compare by cross product
import functools
def cmp(a,b):
    c = a[0]*b[1]-a[1]*b[0]  # >0 means a before b (angle a < angle b)
    return -1 if c>0 else (1 if c<0 else 0)
dirs = sorted([l[0] for l in lines], key=functools.cmp_to_key(cmp))
assert len(set(dirs)) == len(dirs)
T = (F(1705,10000) - M)**2
pairs = list(zip(dirs, dirs[1:])) + [(dirs[-1], (-dirs[0][0], -dirs[0][1]))]
worst = None
for a,b in pairs:
    assert a[0]*b[1]-a[1]*b[0] > 0      # b is counterclockwise of a, gap in (0,pi)
    dot = a[0]*b[0]+a[1]*b[1]
    assert dot > 0                        # gap < pi/2
    na, nb = a[0]**2+a[1]**2, b[0]**2+b[1]**2
    # sin^2(g/2) = (1-c)/2, c = dot/sqrt(na nb); need c >= 1-2T
    ok = F(dot*dot, na*nb) >= (1-2*T)**2
    assert ok, (a,b)
print("exact check passed: covering radius <= 0.1705 with margin M =", M)
# floating point (labelled) diagnostic of the actual largest gap
import math
angs = sorted(math.atan2(d[1],d[0]) for d in dirs)
gaps = [b-a for a,b in zip(angs,angs[1:])] + [angs[0]+math.pi-angs[-1]]
print("FLOAT: largest gap deg", max(gaps)*180/math.pi, "sin(G/2)", math.sin(max(gaps)/2), "max mu", math.sqrt(float(max(mu2))))
