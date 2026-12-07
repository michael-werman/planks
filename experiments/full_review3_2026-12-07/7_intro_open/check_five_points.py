# Exact check of the claim rho(P) <= 0.1705 for the five-point set of Section intro-upper.
# Bound used (rigorous): for each spanned line L with parallel central line L0,
#   dist(x,L) <= dist(x,L0) + dist(0,L), so rho(P) <= rho0 + max_L dist(0,L),
# where rho0 = covering radius of the central lines = max over consecutive directions of sin(gap/2).
# sin(gap/2) <= c  <=>  cos(gap) >= 1-2c^2 (gap in [0,pi]); with direction vectors v,w (gap < pi/2 checked):
#   <v,w> >= 0 and <v,w>^2 >= (1-2c^2)^2 |v|^2 |w|^2.
from fractions import Fraction as Fr
from itertools import combinations
import math
S = Fr(1, 10**12)
P = [(Fr(0), Fr(0)), (Fr(10**6), Fr(0)), (Fr(686808), Fr(111689)), (Fr(134167), Fr(-477248)), (Fr(619207), Fr(-873598))]
P = [(S*a, S*b) for a, b in P]
ok = lambda c, msg: print(("OK  " if c else "FAIL"), msg)

ok(all(x*x + y*y <= 1 for x, y in P), "points in unit disc")
# no three collinear (else fewer distinct lines)
cross = lambda o, p, q: (p[0]-o[0])*(q[1]-o[1]) - (p[1]-o[1])*(q[0]-o[0])
ok(all(cross(a, b, c) != 0 for a, b, c in combinations(P, 3)), "no three collinear")
# not concyclic: 4-point incircle determinant for every 4-subset nonzero
def incirc(a, b, c, d):
    M = [[p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2 + (p[1]-d[1])**2] for p in (a, b, c)]
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
ok(all(incirc(*q) != 0 for q in combinations(P, 4)), "no four concyclic (so not on a circle)")

dirs = []
offs2 = []
for p, q in combinations(P, 2):
    v = (q[0]-p[0], q[1]-p[1])
    if v[1] < 0 or (v[1] == 0 and v[0] < 0): v = (-v[0], -v[1])     # upper half-plane representative
    dirs.append(v)
    cr = p[0]*v[1] - p[1]*v[0]
    offs2.append(cr*cr / (v[0]**2 + v[1]**2))                      # dist(0,L)^2
# sort by angle in [0,pi) exactly: compare via cross product (all in upper half plane)
import functools
def cmp(u, w):
    c = u[0]*w[1] - u[1]*w[0]
    return -1 if c > 0 else (1 if c < 0 else 0)
dirs.sort(key=functools.cmp_to_key(cmp))
ok(all(cmp(dirs[i], dirs[i+1]) != 0 for i in range(len(dirs)-1)), "10 distinct directions")
pairs = [(dirs[i], dirs[i+1]) for i in range(len(dirs)-1)] + [(dirs[-1], (-dirs[0][0], -dirs[0][1]))]
maxoff2 = max(offs2)
# maxoff <= 2e-6
ok(maxoff2 <= Fr(4, 10**12), "max dist(0,L) <= 2e-6")
c = Fr(1705, 10000) - Fr(2, 10**6)
good = True
worst = None
for u, w in pairs:
    ipr = u[0]*w[0] + u[1]*w[1]
    lhs = ipr*ipr; rhs = (1-2*c*c)**2 * (u[0]**2+u[1]**2) * (w[0]**2+w[1]**2)
    good &= (ipr >= 0 and lhs >= rhs)
ok(good, "every gap has sin(gap/2) <= 0.1705 - 2e-6, hence rho(P) <= 0.1705 (exact)")
# floating point information only
angs = sorted(math.atan2(float(v[1]), float(v[0])) for v in dirs)
gaps = [angs[i+1]-angs[i] for i in range(9)] + [angs[0] + math.pi - angs[-1]]
G = max(gaps)
print("float: largest gap G =", G, " sin(G/2) =", math.sin(G/2), " max offset =", math.sqrt(float(maxoff2)))
print("float: sin(pi/20) (near-central lower bound for n=5) =", math.sin(math.pi/20), " sin(pi/18) =", math.sin(math.pi/18))
