"""EXACT. (a) slack sqrt2*s of eq:caps-G at the extremal pencil, in Q(sqrt2) arithmetic (pairs (p,q) = p+q*sqrt2).
(b) exact.check_win on a small box around the NORMALISED pencil, with my own labelling and gamma's (no proposals.py).
(c) exact.check_wit cannot certify the box containing the pencil (sanity)."""
import sys; sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
from fractions import Fraction as F
import exact as E
# (a) q_k for K=4: coordinates in Q(sqrt2): cos(k pi/4), sin(k pi/4); 1/sqrt2 = (0,1/2)
h = (F(0), F(1, 2)); one = (F(1), F(0)); z = (F(0), F(0))
neg = lambda a: (-a[0], -a[1]); add = lambda a, b: (a[0]+b[0], a[1]+b[1])
mul = lambda a, b: (a[0]*b[0] + 2*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
Q = [(one, z), (h, h), (z, one), (neg(h), h)]
Q += [(neg(x), neg(y)) for x, y in Q]
r2 = (F(0), F(1))
for k in range(8):
    for j, (g, gp) in ((k+1, (r2, one)), (k+2, (one, r2))):
        v = [add(add(Q[j % 8][c], neg(mul(g, Q[k][c]))), neg(mul(gp, Q[(k+3) % 8][c]))) for c in range(2)]
        assert v == [z, z], (k, j, v)
print('(a) c_j - g c_k - g\' c_{k+3} = 0 exactly for all 16 windows; slack = (g+g\'-1)s = sqrt2*s')
# (b) normalised pencil: u1=e3, u2=e1 (a2=1), u3=St(sqrt2-1,0), u4=St(1-sqrt2,0), all m=0
D = E.DEN; eps = D >> 12
a3 = int(round((2**0.5 - 1) * D))
lo = [-eps, -eps, -eps, -eps, D - eps, a3 - eps, 0, -a3 - eps, -eps]
hi = [eps, eps, eps, eps, D, a3 + eps, eps, -a3 + eps, eps]
C = E.Cell(lo, hi)
perm = [1, 2, 0, 3]; sg = [1, 1, 1, 1]          # q0=u2, q1=u3, q2=u1=e3, q3=u4 (x-z plane)
R2 = F(1414213562373095, 10**15)
ab = []
for k, mid in E.WINDOWS:
    ab.append((R2, F(1)) if mid == k + 1 else (F(1), R2))
print('(b) check_win on pencil box of side 2^-11 (exact):', E.check_win(C, perm, sg, ab))
lo2 = [v * 64 if v != D else v for v in lo]
eps2 = D >> 5
lo2 = [-eps2, -eps2, -eps2, -eps2, D - eps2, a3 - eps2, 0, -a3 - eps2, -eps2]
hi2 = [eps2, eps2, eps2, eps2, D, a3 + eps2, eps2, -a3 + eps2, eps2]
print('    check_win on pencil box of side 2^-4 (exact, expected False):', E.check_win(E.Cell(lo2, hi2), perm, sg, ab))
# (c) WIT at the pencil centre point: best x is on the bisector; any rational x fails
import itertools
xs = [[F(i, 8), F(j, 8), F(k, 8)] for i, j, k in itertools.product(range(-8, 9), repeat=3)]
print('(c) any WIT on the pencil box with x in (1/8)Z^3:', any(E.check_wit(C, x) for x in xs))
