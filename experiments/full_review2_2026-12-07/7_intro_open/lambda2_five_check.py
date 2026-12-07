# Independent exact check of the lambda_2(5) <= 0.1705 claim (5-point cluster).
# rho(P) <= sin(G/2) + max_i dist(0, L_i), where G = largest gap of line directions mod pi.
# Proof: for x in the disc, dist(x,L_i) <= dist(x, L_i^0) + dist(0,L_i), L_i^0 the parallel central line,
# and min_i dist(x,L_i^0) <= |x| sin(G/2).
from fractions import Fraction as Fr
from itertools import combinations
import math

S = Fr(1, 10**12)
pts = [(0,0),(10**6,0),(686808,111689),(134167,-477248),(619207,-873598)]
P = [(Fr(x)*S, Fr(y)*S) for x,y in pts]
assert all(x*x+y*y <= 1 for x,y in P)
# concyclic / collinear test
def det(M):
    import sympy as sp
    return sp.Matrix(M).det()
rows = [[x*x+y*y, x, y, 1] for x,y in pts[:4]]
import sympy as sp
print("first 4 concyclic det (nonzero => not concyclic):", sp.Matrix(rows).det() != 0)
any_concyc = any(sp.Matrix([[x*x+y*y,x,y,1] for x,y in Q]).det()==0 for Q in combinations(pts,4))
print("some 4 concyclic or collinear:", any_concyc)

lines = []
for (p, q) in combinations(P, 2):
    dx, dy = q[0]-p[0], q[1]-p[1]
    if dy < 0 or (dy == 0 and dx < 0):
        dx, dy = -dx, -dy          # direction in upper half-plane, angle in [0,pi)
    # dist(0,line)^2 = cross(p,d)^2/|d|^2
    cr = p[0]*dy - p[1]*dx
    lines.append(((dx, dy), cr*cr/(dx*dx+dy*dy)))

# sort directions by angle exactly: angle in [0,pi), compare via cross product
from functools import cmp_to_key
def cmp(u, v):
    a, b = u[0], v[0]
    c = a[0]*b[1] - a[1]*b[0]
    return -1 if c > 0 else (1 if c < 0 else 0)
L = sorted(lines, key=cmp_to_key(cmp))
dirs = [l[0] for l in L]
# consecutive pairs, plus wraparound (last, -first)
pairs = [(dirs[i], dirs[i+1]) for i in range(len(dirs)-1)] + [(dirs[-1], (-dirs[0][0], -dirs[0][1]))]
t = Fr(17050, 100000)
maxoff2 = max(l[1] for l in L)
# need sin(g/2) <= t - maxoff for each gap g. Use u = t - sqrt(maxoff2) bound: sqrt(maxoff2) <= m_up (rational)
m_up = Fr(math.isqrt(int(maxoff2 * 10**40)) + 1, 10**20)
assert m_up*m_up >= maxoff2
u = t - m_up
print("max offset <=", float(m_up), "(float display); target sin(G/2) <=", float(u))
allok = True
for a, b in pairs:
    dot = a[0]*b[0] + a[1]*b[1]
    n1 = a[0]**2 + a[1]**2; n2 = b[0]**2 + b[1]**2
    # sin^2(g/2) = (1-cos g)/2 <= u^2  <=>  cos g >= 1-2u^2 ; cos g = dot/sqrt(n1 n2)
    c0 = 1 - 2*u*u
    good = dot > 0 and dot*dot >= c0*c0*n1*n2
    allok &= good
    g = math.acos(float(dot)/math.sqrt(float(n1*n2)))
    print("gap (float display) %.6f rad, sin(g/2)=%.6f  exact ok=%s" % (g, math.sin(g/2), good))
print("EXACT: rho(P) <= 0.1705 :", allok)
print("compare sin(pi/18) = %.6f, sin(pi/20) = %.6f (float display)" % (math.sin(math.pi/18), math.sin(math.pi/20)))
