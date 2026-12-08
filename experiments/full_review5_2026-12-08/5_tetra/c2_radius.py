"""EXACT. On random dyadic boxes (incl. boxes straddling 0 and near |w|=1), random rational points p in the box:
|St(p)-St(p0)|^2 <= r^2 with r as in Appendix C (r^2 = 4(ha^2+hb^2)/(1+min a^2+min b^2)^2), and <= R2 (independent
check's chordal bound). Also: the chordal identity |St(p)-St(q)|^2 = 4|p-q|^2/((1+|p|^2)(1+|q|^2)) exactly."""
import sys, random; sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
from fractions import Fraction as F
import exact as E
random.seed(1)
worst = 0
for trial in range(20000):
    k = random.randint(1, 12); W = F(1, 2**k)
    c = [F(random.randint(-2**k, 2**k), 2**k), F(random.randint(-2**k, 2**k), 2**k)]
    lo = [x - W / 2 for x in c]; hi = [x + W / 2 for x in c]
    p = [lo[i] + (hi[i] - lo[i]) * F(random.randint(0, 64), 64) for i in range(2)]
    d = [p[i] - c[i] for i in range(2)]
    s0, s1 = E.st(*c), E.st(*p)
    dist2 = sum((s0[i] - s1[i]) ** 2 for i in range(3))
    chord = 4 * (d[0]**2 + d[1]**2) / ((1 + p[0]**2 + p[1]**2) * (1 + c[0]**2 + c[1]**2))
    assert dist2 == chord
    hh = (W / 2) ** 2 * 2
    mn = E.minsq(lo[0], hi[0]) + E.minsq(lo[1], hi[1])
    r2 = 4 * hh / (1 + mn) ** 2
    R2 = 4 * hh / ((1 + mn) * (1 + c[0]**2 + c[1]**2))
    assert dist2 <= R2 <= r2, (lo, hi, p)
    if r2: worst = max(worst, dist2 / r2)
print('20000 exact trials OK; max |St(p)-St(p0)|^2 / r^2 =', float(worst))
# ORD inequality ||<u,v>|-|<u0,v0>|| <= |u-u0|+|v-v0| for unit vectors (floating point, random)
import math
mx = 0
for t in range(100000):
    def rv():
        v = [random.gauss(0, 1) for _ in range(3)]; n = math.sqrt(sum(x*x for x in v)); return [x/n for x in v]
    u0, v0 = rv(), rv(); e = random.random() * 0.3
    u = [u0[i] + e * random.gauss(0, 1) for i in range(3)]; n = math.sqrt(sum(x*x for x in u)); u = [x/n for x in u]
    v = [v0[i] + e * random.gauss(0, 1) for i in range(3)]; n = math.sqrt(sum(x*x for x in v)); v = [x/n for x in v]
    dot = lambda a, b: sum(a[i]*b[i] for i in range(3)); nm = lambda a, b: math.sqrt(sum((a[i]-b[i])**2 for i in range(3)))
    lhs = abs(abs(dot(u, v)) - abs(dot(u0, v0))); rhs = nm(u, u0) + nm(v, v0)
    mx = max(mx, lhs - rhs)
print('ORD inequality (floating point, 1e5 trials): max(lhs-rhs) =', mx)
