"""EXACT certificate (Python ints / fractions.Fraction only; no floating point, no sympy) for Paper I,
Proposition smalln (Small n in the plane), mainly part (iii), the regular hexagon, plus the numerical claims of
parts (ii) and (iii) and the small computations of the proof's first paragraph and part (ii).

Arithmetic.
  QS(a, b) = a + b*sqrt(M), a, b Fractions, M = 3 (or 2 for the square), M a positive non-square integer.
    sign(a + b sqrt M): if a, b >= 0 (<= 0) the sign is clear; if a > 0 > b it is sign(a^2 - M b^2), if a < 0 < b it is
    sign(M b^2 - a^2) (compare two positive numbers through their squares).
  QE(u, v) = u + v*sqrt(D), u, v in QS, D in QS with D > 0 (checked), sqrt(D) the positive root. Here
    D = 14 + 4 sqrt3 (hexagon, so r = 1/sqrt(D) = sqrt(D)/D = QE(0, 1/D)) and D = 10 + 4 sqrt2 (square, h = 1/sqrt(D)).
    sign(u + v sqrt D) by the same rule with u^2 and v^2 D (elements of QS).
  Every comparison below is the exact sign of an element of QS or QE; equality means sign 0.
Hexagon coordinates are scaled by 1/r: the scaled vertices (+-1, 0), (+-1/2, +-sqrt3/2) and the scaled offsets of the
spanned lines lie in Q(sqrt3); the true offsets are r times these, and the true vertices r times the scaled ones
(both checked in QE). Similarly for the square with h.
Command: python3 cert_hexagon_int.py (from this folder). Exit status 0 iff every check passed."""
from fractions import Fraction as Fr
import itertools, math, sys, time

T0 = time.perf_counter()
FAILS = []


def check(tag, statement, cond):
    print(('PASS ' if cond else 'FAIL ') + f'[{tag}] {statement}')
    if not cond:
        FAILS.append(tag)


def fsign(x):
    return (x > 0) - (x < 0)


class QS:
    """a + b*sqrt(M), a, b rational."""
    __slots__ = ('a', 'b', 'M')

    def __init__(self, a, b=0, M=3):
        r = math.isqrt(M)
        assert M > 0 and r * r != M, 'M must be a positive non-square'
        self.a, self.b, self.M = Fr(a), Fr(b), M

    def _c(self, o):
        if isinstance(o, QS):
            assert o.M == self.M
            return o
        return QS(o, 0, self.M)

    def __add__(self, o):
        if isinstance(o, QE): return NotImplemented
        o = self._c(o); return QS(self.a + o.a, self.b + o.b, self.M)
    __radd__ = __add__
    def __neg__(self): return QS(-self.a, -self.b, self.M)
    def __sub__(self, o):
        if isinstance(o, QE): return NotImplemented
        return self + (-self._c(o))
    def __rsub__(self, o): return self._c(o) - self

    def __mul__(self, o):
        if isinstance(o, QE): return NotImplemented
        o = self._c(o)
        return QS(self.a * o.a + self.M * self.b * o.b, self.a * o.b + self.b * o.a, self.M)
    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, QE): return NotImplemented
        o = self._c(o)
        n = o.a * o.a - self.M * o.b * o.b          # norm; nonzero for o != 0 as M is not a square
        assert n != 0, 'division by zero in QS'
        return self * QS(o.a / n, -o.b / n, self.M)

    def __rtruediv__(self, o): return self._c(o) / self

    def sign(self):
        a, b, M = self.a, self.b, self.M
        if a >= 0 and b >= 0:
            return 0 if (a == 0 and b == 0) else 1
        if a <= 0 and b <= 0:
            return -1
        if a > 0:                                   # a > 0 > b
            return fsign(a * a - M * b * b)
        return fsign(M * b * b - a * a)             # a < 0 < b

    def __eq__(self, o): return (self - o).sign() == 0
    def __lt__(self, o): return (self - o).sign() < 0
    def __le__(self, o): return (self - o).sign() <= 0
    def __gt__(self, o): return (self - o).sign() > 0
    def __ge__(self, o): return (self - o).sign() >= 0
    def key(self): return (self.a, self.b)
    def __hash__(self): return hash(self.key())

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        return f'({self.a} + {self.b}*sqrt{self.M})' if self.a else f'{self.b}*sqrt{self.M}'


def qs_sqrt_rational(q, M):
    """Exact square root of a nonnegative rational q inside Q(sqrt M), when it is s or s*sqrt(M) with s rational."""
    q = Fr(q)
    assert q >= 0

    def rsqrt(x):
        n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
        return Fr(n, d) if n * n == x.numerator and d * d == x.denominator else None
    s = rsqrt(q)
    if s is not None:
        return QS(s, 0, M)
    s = rsqrt(q / M)
    assert s is not None, f'sqrt({q}) not in Q(sqrt{M}) by this routine'
    return QS(0, s, M)


class QE:
    """u + v*sqrt(D), u, v in QS, D in QS positive; sqrt(D) is the positive root."""
    __slots__ = ('u', 'v', 'D')

    def __init__(self, u, v, D):
        self.u, self.v, self.D = u, v, D

    def _c(self, o):
        if isinstance(o, QE):
            return o
        return QE(o if isinstance(o, QS) else QS(o, 0, self.D.M), QS(0, 0, self.D.M), self.D)

    def __add__(self, o): o = self._c(o); return QE(self.u + o.u, self.v + o.v, self.D)
    __radd__ = __add__
    def __neg__(self): return QE(-self.u, -self.v, self.D)
    def __sub__(self, o): return self + (-self._c(o))
    def __rsub__(self, o): return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return QE(self.u * o.u + self.v * o.v * self.D, self.u * o.v + self.v * o.u, self.D)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = self._c(o)
        n = o.u * o.u - o.v * o.v * self.D
        assert n.sign() != 0, 'division by zero in QE'
        return self * QE(o.u / n, -o.v / n, self.D)

    def sign(self):
        su, sv = self.u.sign(), self.v.sign()
        if su >= 0 and sv >= 0:
            return 0 if (su == 0 and sv == 0) else 1
        if su <= 0 and sv <= 0:
            return -1
        if su > 0:                                  # u > 0 > v
            return (self.u * self.u - self.v * self.v * self.D).sign()
        return (self.v * self.v * self.D - self.u * self.u).sign()   # u < 0 < v

    def __abs__(self): return self if self.sign() >= 0 else -self
    def __eq__(self, o): return (self - o).sign() == 0
    def __lt__(self, o): return (self - o).sign() < 0
    def __le__(self, o): return (self - o).sign() <= 0
    def __gt__(self, o): return (self - o).sign() > 0
    def __ge__(self, o): return (self - o).sign() >= 0
    def __repr__(self): return f'[{self.u} + {self.v}*sqrt({self.D})]'


# ---------------------------------------------------------------- generic plane geometry in QS (scaled coordinates)
def dot(p, q): return p[0] * q[0] + p[1] * q[1]
def vkey(p): return (p[0].key(), p[1].key())


def canon_line(n, c):
    """Line {x : n.x = c}, n a unit normal; orientation fixed by c > 0, or c = 0 and n_y > 0, or c = n_y = 0, n_x > 0."""
    if c.sign() < 0 or (c.sign() == 0 and (n[1].sign() < 0 or (n[1].sign() == 0 and n[0].sign() < 0))):
        n, c = (-n[0], -n[1]), -c
    return n, c


def lkey(n, c): return (n[0].key(), n[1].key(), c.key())


def line_through(p, q, M):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L2 = dx * dx + dy * dy
    assert L2.b == 0, 'squared length expected rational here'
    L = qs_sqrt_rational(L2.a, M)
    assert L * L == L2 and L.sign() > 0
    n = (-dy / L, dx / L)
    return canon_line(n, dot(n, p))


def spanned_lines(V, M):
    lines = {}
    for i, j in itertools.combinations(range(len(V)), 2):
        n, c = line_through(V[i], V[j], M)
        lines.setdefault(lkey(n, c), (n, c, set()))[2].update((i, j))
    return lines


def unit_dirs(M):
    """(cos k pi/6, sin k pi/6), k = 0..11, as elements of Q(sqrt3) (M = 3)."""
    assert M == 3
    h, s = QS(Fr(1, 2), 0, 3), QS(0, Fr(1, 2), 3)
    o, z = QS(1, 0, 3), QS(0, 0, 3)
    base = [(o, z), (s, h), (h, s), (z, o), (-h, s), (-s, h)]
    return base + [(-x, -y) for x, y in base]


def direction_index(n, dirs):
    """The line with unit normal n has direction t = (-n_y, n_x); return k in 0..5 with t = +-(cos k pi/6, sin k pi/6)."""
    t = (-n[1], n[0])
    for k in range(6):
        if (t[0] == dirs[k][0] and t[1] == dirs[k][1]) or (t[0] == -dirs[k][0] and t[1] == -dirs[k][1]):
            return k
    return None


def mat_mul(A, B):  # 2x2 matrices as (a11, a12, a21, a22)
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


def orthogonal(A):  # A A^T = I
    one, zero = QS(1, 0, A[0].M), QS(0, 0, A[0].M)
    return all(x == y for x, y in zip(mat_mul(A, (A[0], A[2], A[1], A[3])), (one, zero, zero, one)))


def mat_app(A, p): return (A[0] * p[0] + A[1] * p[1], A[2] * p[0] + A[3] * p[1])
def mkey(A): return tuple(x.key() for x in A)


def group(gens, M):
    one, zero = QS(1, 0, M), QS(0, 0, M)
    I = (one, zero, zero, one)
    G = {mkey(I): I}
    frontier = [I]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = mat_mul(g, A)
                if mkey(B) not in G:
                    G[mkey(B)] = B
                    new.append(B)
        frontier = new
    return list(G.values())


def map_line(A, n, c):  # A orthogonal: {n.x = c} -> {(A n).x = c}
    return canon_line(mat_app(A, n), c)


# ================================================================ part (iii): the regular hexagon
print('=== Proposition smalln(iii): regular hexagon, r = 1/sqrt(14 + 4 sqrt3) ===')
M = 3
Q = lambda a, b=0: QS(a, b, M)
s3 = Q(0, 1)
half = Q(Fr(1, 2))
D = Q(14, 4)                                    # 1/r^2
check('H0', 'D = 14 + 4 sqrt3 > 1, so r = 1/sqrt(D) is real with 0 < r < 1 (vertices |p| = r lie in the unit disc)',
      D.sign() > 0 and D > Q(1))
r = QE(Q(0), 1 / D, D)                          # 1/sqrt(D) = sqrt(D)/D
check('H0b', 'r = sqrt(D)/D satisfies r > 0 and r^2 * D = 1 (exact, in Q(sqrt3)(sqrt D))',
      r.sign() > 0 and r * r * D == QE(Q(1), Q(0), D))

# scaled vertices, as in the statement: (+-1, 0), (+-1/2, +-sqrt3/2)
W = [(Q(1), Q(0)), (Q(-1), Q(0)), (half, s3 / 2), (half, -s3 / 2), (-half, s3 / 2), (-half, -s3 / 2)]
rot60 = (half, -s3 / 2, s3 / 2, half)
refl = (Q(1), Q(0), Q(0), Q(-1))
orbit = [(Q(1), Q(0))]
for _ in range(5):
    orbit.append(mat_app(rot60, orbit[-1]))
check('H1', 'the six listed vertices are the rotations of (r, 0) by k*pi/3 (regular hexagon), all at distance r from 0',
      {vkey(p) for p in orbit} == {vkey(p) for p in W} and len({vkey(p) for p in W}) == 6
      and all(dot(p, p) == Q(1) for p in W) and orthogonal(rot60) and orthogonal(refl))

# label vertices cyclically: Wc[k] = rotation of (1,0) by k pi/3; side = consecutive, short diag = distance 2, long = 3
Wc = orbit
lines = spanned_lines(Wc, M)
dirs = unit_dirs(M)
check('H2', '6 vertices span exactly 15 distinct lines, each through exactly 2 vertices (no three collinear)',
      len(lines) == 15 and all(len(v[2]) == 2 for v in lines.values()))

kind = {1: 'side', 5: 'side', 2: 'short', 4: 'short', 3: 'long'}
table = []
ok_class = True
for key, (n, c, ij) in lines.items():
    i, j = sorted(ij)
    k = direction_index(n, dirs)
    nk = (-dirs[k][1], dirs[k][0])          # fixed normal of direction class k: direction rotated by +pi/2
    off = dot(nk, Wc[i])                    # signed scaled offset w.r.t. nk
    ok_class &= (k is not None) and dot(nk, Wc[j]) == off
    table.append((k, kind[(j - i) % 6], off, n, c, (i, j)))
for k in range(6):
    offs = sorted([t[2] for t in table if t[0] == k], key=lambda x: (x.a + 2 * x.b))  # order only for printing
    kinds = sorted(t[1] for t in table if t[0] == k)
    print(f'  direction {k}*pi/6: scaled offsets {offs}, kinds {kinds}')
check('H3', 'directions 0, pi/3, 2pi/3: a long diagonal (offset 0) and two sides (offsets +-r sqrt3/2); '
      'directions pi/6, pi/2, 5pi/6: two short diagonals (offsets +-r/2)', ok_class and all(
          sorted((t[1], t[2].key()) for t in table if t[0] == k) ==
          (sorted([('long', Q(0).key()), ('side', (s3 / 2).key()), ('side', (-s3 / 2).key())]) if k % 2 == 0
           else sorted([('short', half.key()), ('short', (-half).key())]))
          for k in range(6)))

# true coordinates: vertex r*Wc[i] lies on {n.x = c r} iff i is one of the two defining vertices
P = [(r * QE(x, Q(0), D), r * QE(y, Q(0), D)) for x, y in Wc]
check('H4', 'in true coordinates (exact in Q(sqrt3)(sqrt D)), the line {n.x = r*c} contains exactly its two vertices r*W_i',
      all({i for i in range(6) if (n[0] * P[i][0] + n[1] * P[i][1] - r * c).sign() == 0} == ij
          for n, c, ij in lines.values()))

# symmetries: group generated by rotation by pi/3 and the reflection y -> -y
G = group([rot60, refl], M)
lineset = set(lines)
check('H5', 'rotation by pi/3 and reflection in the x-axis generate a group of 12 orthogonal maps, each mapping the '
      'vertex set and the set of 15 lines onto itself',
      len(G) == 12 and all({vkey(mat_app(A, p)) for p in W} == {vkey(p) for p in W} and
                           {lkey(*map_line(A, n, c)) for n, c, _ in lines.values()} == lineset and orthogonal(A)
                           for A in G))
e0, e1 = dirs[0], dirs[1]                       # sector 0 <= arg z <= pi/6 = cone{s e0 + t e1 : s, t >= 0}
dk = {vkey(p): j for j, p in enumerate(dirs)}
imgs = {frozenset((dk.get(vkey(mat_app(A, e0))), dk.get(vkey(mat_app(A, e1))))) for A in G}
check('H6', 'the 12 images of the sector 0 <= arg z <= pi/6 are the 12 sectors [j pi/6, (j+1) pi/6] (bounding rays '
      'mapped to consecutive rays), so the sector is a fundamental domain and its images cover the plane',
      imgs == {frozenset((j, (j + 1) % 12)) for j in range(12)})

# the three lines used in the sector argument (scaled): y = 0, y = sqrt3/2, x/2 - (sqrt3/2) y = 1/2
used = [((Q(0), Q(1)), Q(0)), ((Q(0), Q(1)), s3 / 2), ((half, -s3 / 2), half)]
check('H7', 'y = 0, y = r sqrt3/2 and x/2 - (sqrt3/2) y = r/2 are spanned lines (unit normals)',
      all(lkey(*canon_line(n, c)) in lineset and dot(n, n) == Q(1) for n, c in used))
ell = lambda p: p[0] / 2 - s3 / 2 * p[1]
check('H8', 'in the sector, y >= 0 and x/2 - (sqrt3/2) y >= 0 (both linear forms are >= 0 on the bounding rays '
      'e0 = (1,0), e1 = (sqrt3/2, 1/2): values 0, 1/2 and 1/2, 0)',
      e0[1] == Q(0) and e1[1] == half and ell(e0) == half and ell(e1) == Q(0))
check('H9', 'r/2 > (sqrt3 - 1) r/2 (i.e. 2 > sqrt3, with r > 0), and r sqrt3/2 +- r/2 = (sqrt3 +- 1) r/2',
      Q(1) > s3 - 1 and r.sign() > 0)
check('H10', '2r + sqrt3 * (1 + sqrt3) r/2 = (7 + sqrt3) r/2', Q(2) + s3 * (1 + s3) / 2 == (7 + s3) / 2)
a7, a1 = (7 + s3) / 2, (1 + s3) / 2
check('H11', '(7+sqrt3)/2 > 0, (1+sqrt3)/2 > 0 and ((7+sqrt3)^2 + (1+sqrt3)^2)/4 = 14 + 4 sqrt3, '
      'so x^2 + y^2 > r^2 (14 + 4 sqrt3) = 1 (checked as r^2 * (a7^2 + a1^2) = 1 in Q(sqrt3)(sqrt D))',
      a7.sign() > 0 and a1.sign() > 0 and a7 * a7 + a1 * a1 == D and
      (r * r * QE(a7 * a7 + a1 * a1, Q(0), D)) == QE(Q(1), Q(0), D))
check('H12', '(Figure caption) the corner ((7+sqrt3) r/2, (1+sqrt3) r/2) lies in the sector (y >= 0, x/2 - sqrt3 y/2 '
      '= r > 0) and on the unit circle', a1.sign() > 0 and ell((a7, a1)) == Q(1))

# witness (0,1): distance to {n.x = r c} is |n_y - r c|
dist = []
for n, c, ij in lines.values():
    i, j = sorted(ij)
    dist.append((abs(QE(n[1], Q(0), D) - r * c), n, c, kind[(j - i) % 6], direction_index(n, dirs)))
rh = r * QE(half, Q(0), D)
eq = [t for t in dist if t[0] == rh]
rest = [t for t in dist if not (t[0] == rh)]
check('H13', '(0,1) is in the unit disc and its distance to every spanned line is >= r/2, with equality exactly for '
      'the two lines x = +-r/2 (the short diagonals of direction pi/2)',
      all(t[0] >= rh for t in dist) and len(eq) == 2 and all(t[3] == 'short' and t[4] == 3 for t in eq))
second = QE(half, Q(0), D) - r * QE(s3 / 2, Q(0), D)
m2 = [t for t in rest if t[0] == second]
check('H14', 'the next smallest distance from (0,1) is 1/2 - r sqrt3/2, attained by exactly two lines, both sides '
      '(directions pi/3 and 2pi/3), and every other line is farther',
      len(m2) == 2 and all(t[3] == 'side' for t in m2) and {t[4] for t in m2} == {2, 4}
      and all(t[0] > second for t in rest if not (t[0] == second)))
check('H15', '1/2 - r sqrt3/2 > r/2 (equivalently (1 + sqrt3)^2 < 14 + 4 sqrt3)',
      second > rh and (1 + s3) * (1 + s3) < D)
q2 = Q(56, 16)
check('H16', 'r/2 = 1/sqrt(56 + 16 sqrt3): 4(14 + 4 sqrt3) = 56 + 16 sqrt3, and (r/2)^2 * (56 + 16 sqrt3) = 1',
      4 * D == q2 and rh * rh * QE(q2, Q(0), D) == QE(Q(1), Q(0), D) and rh.sign() > 0)
b = Fr('0.10930')
check('H17', '1/sqrt(56 + 16 sqrt3) < 0.10930: 0.10930^2 * (56 + 16 sqrt3) > 1 (sign exact in Q(sqrt3))',
      (b * b) * q2 > Q(1))

# ================================================================ part (ii): the square, and sin(pi/12)
print('=== Proposition smalln(ii): square, h = 1/sqrt(10 + 4 sqrt2); sin(pi/12) ===')
M2 = 2
R = lambda a, b=0: QS(a, b, M2)
s2 = R(0, 1)
Dh = R(10, 4)
h = QE(R(0), 1 / Dh, Dh)
check('S0', 'D = 10 + 4 sqrt2 >= 2, so h = 1/sqrt(D) > 0 and the vertices (+-h, +-h) (norm sqrt2 h) lie in the unit disc',
      Dh >= R(2) and h.sign() > 0 and h * h * Dh == QE(R(1), R(0), Dh))
Ws = [(R(1), R(1)), (R(1), R(-1)), (R(-1), R(1)), (R(-1), R(-1))]
sl = spanned_lines(Ws, M2)
expect = [((R(1), R(0)), R(1)), ((R(-1), R(0)), R(1)), ((R(0), R(1)), R(1)), ((R(0), R(-1)), R(1)),
          ((-s2 / 2, s2 / 2), R(0)), ((s2 / 2, s2 / 2), R(0))]
check('S1', 'the square spans exactly the 6 lines x = +-h, y = +-h, y = x, y = -x', len(sl) == 6 and
      set(sl) == {lkey(*canon_line(n, c)) for n, c in expect})
rot90 = (R(0), R(-1), R(1), R(0))
G4 = group([rot90, (R(1), R(0), R(0), R(-1))], M2)
f0, f1 = (R(1), R(0)), (s2 / 2, s2 / 2)
dirs8 = [(R(1), R(0)), (s2 / 2, s2 / 2), (R(0), R(1)), (-s2 / 2, s2 / 2),
         (R(-1), R(0)), (-s2 / 2, -s2 / 2), (R(0), R(-1)), (s2 / 2, -s2 / 2)]
dk8 = {vkey(p): j for j, p in enumerate(dirs8)}
check('S2', 'its 8 symmetries permute the 6 lines, and the images of the sector 0 <= y <= x (0 <= arg z <= pi/4) are '
      'the 8 sectors [j pi/4, (j+1) pi/4]',
      len(G4) == 8 and all({lkey(*map_line(A, n, c)) for n, c, _ in sl.values()} == set(sl) for A in G4) and
      {frozenset((dk8.get(vkey(mat_app(A, f0))), dk8.get(vkey(mat_app(A, f1))))) for A in G4}
      == {frozenset((j, (j + 1) % 8)) for j in range(8)})
check('S3', 'in the sector, y >= 0 and x - y >= 0 (values on the rays (1,0), (1,1)/sqrt2); (2 + sqrt2) > 0 and '
      '(4 + (2 + sqrt2)^2) = 10 + 4 sqrt2, so x^2 + y^2 > (4 + (2+sqrt2)^2) h^2 = 1',
      f0[1] == R(0) and f1[1].sign() > 0 and (f0[0] - f0[1]).sign() > 0 and (f1[0] - f1[1]) == R(0)
      and (2 + s2).sign() > 0 and 4 + (2 + s2) * (2 + s2) == Dh)
hd = [abs(QE(n[1], R(0), Dh) - h * c) for n, c, _ in sl.values()]
one = QE(R(1), R(0), Dh)
target = [h, h, one - h, one + h, QE(s2 / 2, R(0), Dh), QE(s2 / 2, R(0), Dh)]
check('S4', 'at (0,1) the distances to the six lines are h, h, 1-h, 1+h, 1/sqrt2, 1/sqrt2 (as a multiset), '
      'and their minimum is h',
      all(sum(1 for x in hd if x == t) == sum(1 for y in target if y == t) for t in target)
      and all(x >= h for x in hd))
c2 = Fr('0.25273')
check('S5', 'h < 0.25273: 0.25273^2 * (10 + 4 sqrt2) > 1 (sign exact in Q(sqrt2))', (c2 * c2) * Dh > R(1))
sin2 = (2 - s3) / 4                               # sin^2(pi/12) = (1 - cos(pi/6))/2, cos(pi/6) = sqrt3/2
s15 = Fr('0.25881')
check('S6', 'sin(pi/12) > 0.25881: sin^2(pi/12) = (1 - sqrt3/2)/2 = (2 - sqrt3)/4 > 0.25881^2 (sign exact in Q(sqrt3); '
      'sin(pi/12) > 0); also ((sqrt6 - sqrt2)/4)^2 = (8 - 4 sqrt3)/16 = (2 - sqrt3)/4',
      (1 - s3 / 2) / 2 == sin2 and sin2 > Q(s15 * s15) and (8 - 4 * s3) / 16 == sin2)
check('S7', 'sin(pi/12) - h > 0.25881 - 0.25273 = 0.00608 > 0.0060 (exact rationals), hence also h < sin(pi/12)',
      s15 - c2 == Fr('0.00608') and Fr('0.00608') > Fr('0.0060'))

# ================================================================ proof, first paragraph: gamma_3, gamma_4
print('=== Proof, first paragraph: equilateral triangle, with and without its centroid ===')
A3 = [dirs[0], (-half, s3 / 2), (-half, -s3 / 2)]       # unit vectors at angles 0, 2pi/3, 4pi/3
check('T1', '(i) a1 + a2 + a3 = 0, |a_i| = 1 and <a_i, a_j> = -1/2 for i != j',
      sum((p[0] for p in A3), Q(0)) == Q(0) and sum((p[1] for p in A3), Q(0)) == Q(0)
      and all(dot(p, p) == Q(1) for p in A3) and all(dot(A3[i], A3[j]) == -half for i, j in [(0, 1), (0, 2), (1, 2)]))
tri = spanned_lines(A3, M)
tric = spanned_lines(A3 + [(Q(0), Q(0))], M)
check('T2', 'the triangle spans 3 lines with directions in {pi/6, pi/2, 5pi/6} (gaps pi/3); with its centroid, 6 lines '
      'with directions k pi/6, k = 0..5 (all gaps pi/6)',
      sorted(direction_index(n, dirs) for n, c, _ in tri.values()) == [1, 3, 5] and
      sorted(direction_index(n, dirs) for n, c, _ in tric.values()) == [0, 1, 2, 3, 4, 5])

print(f'runtime {time.perf_counter() - T0:.3f} s')
print('ALL CHECKS PASSED' if not FAILS else f'FAILED: {FAILS}')
sys.exit(0 if not FAILS else 1)
