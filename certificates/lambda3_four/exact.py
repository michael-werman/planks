"""EXACT ARITHMETIC (Python ints and fractions.Fraction only; no floats anywhere in this file).

The leaf tests of the branch and bound of cert_lambda3_four.py. Every function returns True only if the stated
inequality has been verified exactly for EVERY configuration in the closed cell. Proposals (witness points, Farkas
multipliers, labellings, coefficients a, b) are passed in as Fractions; where they come from does not matter.

Configuration space (9 parameters, see NOTES.md, Section 2):
  p = (m1, m2, m3, m4, a2, a3, b3, a4, b4);  planes H_i = {x : <x,u_i> = m_i}, i = 0..3 (paper's 1..4), with
  u_0 = e3, u_1 = St(a2, 0), u_2 = St(a3, b3), u_3 = St(a4, b4),  St(a,b) = (2a, 2b, 1-a^2-b^2)/(1+a^2+b^2).
A cell is a closed box given by integer corners lo, hi (coordinates = integer / 2^SC).

Bounds used on a cell with centre p0 and half-widths h:
  |m_i - m_i0| <= hm_i (exact);
  |u_i - u_i0| <= r_i, r_i = 2/(1 + minsq(a) + minsq(b)) * sqrt(ha^2 + hb^2) rounded up
  (|dSt| = 2/(1+a^2+b^2) |d(a,b)| (St is conformal), integrated along the segment from p0, inside the box).
"""
from fractions import Fraction as Fr
from math import isqrt

SC = 50
DEN = 1 << SC
ONE = Fr(1)
ZERO = Fr(0)
THREE_FIFTHS = Fr(3, 5)


def sqrt_up(q, k=64):
    """a rational >= sqrt(q), q >= 0 rational; error <= 2^-k / denominator scale."""
    q = Fr(q)
    if q < 0:
        raise ValueError('negative')
    n, d = q.numerator, q.denominator
    return Fr(isqrt((n * d) << (2 * k)) + 1, d << k)


def sqrt_down(q, k=64):
    q = Fr(q)
    n, d = q.numerator, q.denominator
    return Fr(isqrt((n * d) << (2 * k)), d << k)


# s = sin(pi/8) = sqrt(2 - sqrt 2)/2.  sqrt2 in [R2L, R2H]; s in [S_LO, S_HI] by monotonicity of sqrt.
_K = 100
R2L = Fr(isqrt(2 << (2 * _K)), 1 << _K)
R2H = R2L + Fr(1, 1 << _K)
if not (R2L * R2L <= 2 <= R2H * R2H):
    raise RuntimeError('sqrt 2 bracket')
S_LO = sqrt_down((2 - R2H) / 4)
S_HI = sqrt_up((2 - R2L) / 4)
if not (S_LO * S_LO <= (2 - R2H) / 4 and S_HI * S_HI >= (2 - R2L) / 4 and 0 < S_LO < S_HI):
    raise RuntimeError('s bracket')


def minsq(lo, hi):
    """min of t^2 over [lo, hi] (Fractions)."""
    if lo <= 0 <= hi:
        return ZERO
    return min(lo * lo, hi * hi)


def st(a, b):
    r2 = a * a + b * b
    d = 1 + r2
    return (2 * a / d, 2 * b / d, (1 - r2) / d)


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1] + x[2] * y[2]


class Cell:
    """exact data of a closed cell"""
    __slots__ = ('lo', 'hi', 'c', 'h', 'm0', 'hm', 'U0', 'r')

    def __init__(self, ilo, ihi):
        self.lo = [Fr(v, DEN) for v in ilo]
        self.hi = [Fr(v, DEN) for v in ihi]
        self.c = [Fr(ilo[k] + ihi[k], 2 * DEN) for k in range(9)]
        self.h = [Fr(ihi[k] - ilo[k], 2 * DEN) for k in range(9)]
        lo, hi, c, h = self.lo, self.hi, self.c, self.h
        self.m0 = c[0:4]
        self.hm = h[0:4]
        self.U0 = [(ZERO, ZERO, ONE), st(c[4], ZERO), st(c[5], c[6]), st(c[7], c[8])]
        r1 = 2 / (1 + minsq(lo[4], hi[4])) * h[4]
        r2 = 2 / (1 + minsq(lo[5], hi[5]) + minsq(lo[6], hi[6])) * sqrt_up(h[5] * h[5] + h[6] * h[6])
        r3 = 2 / (1 + minsq(lo[7], hi[7]) + minsq(lo[8], hi[8])) * sqrt_up(h[7] * h[7] + h[8] * h[8])
        self.r = [ZERO, r1, r2, r3]


# ------------------------------------------------------------------------------------------------ DOM, ORD
def check_dom(C):
    """(a3,b3) or (a4,b4) has squared norm > 1 on the whole cell: no normalised configuration (normals with z >= 0
    correspond to the closed unit disc)."""
    lo, hi = C.lo, C.hi
    return (minsq(lo[5], hi[5]) + minsq(lo[6], hi[6]) > 1) or (minsq(lo[7], hi[7]) + minsq(lo[8], hi[8]) > 1)


PAIRS_ORD = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def check_ord(C):
    """some labelling condition fails on the whole cell:
       |<u_i,u_j>| >= <u_0,u_1> for all pairs (the pair {0,1} has the largest angle between normal lines),
       m_0 >= |m_1|, |m_2| >= |m_3|."""
    lo, hi = C.lo, C.hi
    a2h = hi[4]
    if lo[4] < 0:                                        # a2 >= 0 is needed for monotonicity below
        return False
    c01lo = (1 - a2h * a2h) / (1 + a2h * a2h)          # <u_0,u_1> = (1-a2^2)/(1+a2^2), decreasing for a2 >= 0
    for i, j in PAIRS_ORD:
        up = abs(dot(C.U0[i], C.U0[j])) + C.r[i] + C.r[j]
        if up < c01lo:
            return True
    absm1min = ZERO if lo[1] <= 0 <= hi[1] else min(abs(lo[1]), abs(hi[1]))
    if absm1min > hi[0]:
        return True
    absm2max = max(abs(lo[2]), abs(hi[2]))
    absm3min = ZERO if lo[3] <= 0 <= hi[3] else min(abs(lo[3]), abs(hi[3]))
    if absm2max < absm3min:
        return True
    return False


# ------------------------------------------------------------------------------------------------ INF
TRIPLES = [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]


def check_inf(C, t, lam):
    """Farkas certificate: for the planes of triple t, sum lam_l m_l > |sum lam_l u_l| on the whole cell, so no point
    of the closed unit ball lies on the three planes (it would give |sum lam m| = |<p, sum lam u>| <= |sum lam u|)."""
    T = TRIPLES[t]
    sm = ZERO; v = [ZERO, ZERO, ZERO]; lossr = ZERO
    for l, i in enumerate(T):
        L = lam[l]
        sm += L * C.m0[i] - abs(L) * C.hm[i]
        u = C.U0[i]
        v[0] += L * u[0]; v[1] += L * u[1]; v[2] += L * u[2]
        lossr += abs(L) * C.r[i]
    if sm <= 0:
        return False
    return sm - sqrt_up(dot(v, v)) - lossr > 0


# ------------------------------------------------------------------------------------------------ WIT
def check_wit(C, x):
    """|<x,u_i> - m_i| >= s for all i on the whole cell, with |x| <= 1."""
    nx2 = dot(x, x)
    if nx2 > 1:
        return False
    nx = min(sqrt_up(nx2), ONE)
    for i in range(4):
        g = dot(x, C.U0[i]) - C.m0[i]
        if abs(g) - C.hm[i] - nx * C.r[i] < S_HI:
            return False
    return True


# ------------------------------------------------------------------------------------------------ WIN
def cap(perm, sg, k):
    """cap index k in Z_8 -> (plane, sign): c_k = zeta u_plane, t_k = s + zeta m_plane."""
    k %= 8
    return perm[k % 4], sg[k % 4] * (1 if k < 4 else -1)


WINDOWS = [(k, mid) for k in range(8) for mid in (k + 1, k + 2)]


def check_win(C, perm, sg, ab):
    """Step 1 of prop:window (valid for max|m_i| <= 3/5, experiments/simplex_d3/local_lemma.md, addendum) and the
    sufficient condition (G2') for Step 2 in all 8 windows, for the labelling (perm, sg):
      for k in Z_8, mid in {k+1,k+2}:  a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid  (a, b >= 0)
    on the whole cell. ab = list of 16 pairs (a, b) in the order of WINDOWS."""
    for i in range(4):
        if C.lo[i] < -THREE_FIFTHS or C.hi[i] > THREE_FIFTHS:
            return False
    if not (sorted(perm) == [0, 1, 2, 3] and len(sg) == 4 and all(z in (1, -1) for z in sg)):
        return False
    for n, (k, mid) in enumerate(WINDOWS):
        a, b = ab[n]
        if a < 0 or b < 0:
            return False
        (ip, zp), (iq, zq), (iv, zv) = cap(perm, sg, k), cap(perm, sg, k + 3), cap(perm, sg, mid)
        up, uq, uv = C.U0[ip], C.U0[iq], C.U0[iv]
        w = [zv * uv[j] - a * zp * up[j] - b * zq * uq[j] for j in range(3)]
        # t_X0 = s + z_X m0_X ; robust: a (t_p0 - hm_p - r_p) + b (t_q0 - hm_q - r_q) - |w| - (t_v0 + hm_v + r_v)
        const = (a * (zp * C.m0[ip] - C.hm[ip] - C.r[ip]) + b * (zq * C.m0[iq] - C.hm[iq] - C.r[iq])
                 - (zv * C.m0[iv] + C.hm[iv] + C.r[iv]))
        coef = a + b - 1
        sval = S_LO if coef >= 0 else S_HI
        val = const + coef * sval - sqrt_up(dot(w, w))
        if val < 0:
            return False
    return True
