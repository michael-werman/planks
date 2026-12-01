"""Independent branch-and-bound check of the three-cap covering claim (lambda2_three).

Written from the mathematical description only (see README.md in this folder).

Claim. Every admissible point (a1, a2, t1, t2, t3) either lies in BC u N_0 u N^+ u N^- or has a
passing triple c in {1..6}.

Method (all decisions exact; see README.md for the soundness argument):
  * coordinates are integers in units of 2^-K (K = 32), so every box endpoint is an exact dyadic
    rational and every box decision is an integer comparison;
  * R lower bounds L(t) on the 2^-K grid are certified by the INVERSE inequality
        sin(pi t/6) + cos(pi L/6) >= 1/2      (for t in [-1, 3], L in [0, 6])
    which is equivalent to R(t) >= L; the left side is evaluated with mpmath.iv (interval
    arithmetic, 256-bit working precision) and its LOWER endpoint, converted to an exact rational
    from the raw mantissa/exponent, is compared exactly with 1/2. L = 0 needs no check (arccos >= 0);
  * worst corner: a triple passes on a box if it passes with each t at its minimum over the
    (admissible part of the) box and each of a_{c-1}, a_c, a_{c-1}+a_c at its maximum;
  * splitting: bisect the widest of the 5 coordinates (lowest index on ties);
  * exit status 1 if any box reaches --max-depth undecided (or the run is stopped early).

Options --remove {bc,n0,nplus,nminus} drop one hand-proved region (sanity tests; these runs must fail).
"""
import argparse
import sys
import time
from fractions import Fraction

import mpmath
from mpmath import iv, mp

K = 32                      # grid: all coordinates are integers in units of 2^-K
S = 1 << K                  # 1 in grid units
PREC = 256                  # working precision (bits) for mpmath.iv and mpmath.mp

iv.prec = PREC
mp.prec = PREC


# ---------------------------------------------------------------------------------------------
# Certified lower bounds for R on the grid
# ---------------------------------------------------------------------------------------------

def raw_to_fraction(raw):
    """Exact value of a raw mpmath mpf tuple (sign, man, exp, bc). No rounding happens here.
    (Do NOT go through mpmath.mpf(raw): that re-rounds to mp.prec.)"""
    sign, man, exp, _bc = raw
    if man == 0:
        # mpmath's zero is (0, 0, 0, 0); infinities/nan have man == 0 and a special exp
        if raw != (0, 0, 0, 0):
            raise ValueError('non-finite interval endpoint %r' % (raw,))
        return Fraction(0)
    v = Fraction(man) * (Fraction(2) ** exp)
    return -v if sign else v


def iv_endpoints(x):
    lo, hi = x._mpi_
    return raw_to_fraction(lo), raw_to_fraction(hi)


def iv_grid(n):
    """Point interval for the dyadic n * 2^-K, checked to be exact."""
    x = iv.mpf(n) / (1 << K)          # division by a power of two: exact in binary floating point
    lo, hi = iv_endpoints(x)
    q = Fraction(n, S)
    if not (lo == q and hi == q):
        raise AssertionError('grid point %d not represented exactly' % n)
    return x


IV_PI6 = iv.pi / 6
HALF = Fraction(1, 2)
_R_TABLE = {}
STATS = {'R_entries': 0, 'R_retries': 0}


def certify(t_n, L_n):
    """True only if sin(pi t/6) + cos(pi L/6) >= 1/2 is proved by interval arithmetic."""
    s = iv.sin(iv_grid(t_n) * IV_PI6) + iv.cos(iv_grid(L_n) * IV_PI6)
    lo, _hi = iv_endpoints(s)
    return lo >= HALF


def R_lower(t_n):
    """Integer L with L * 2^-K <= R(t_n * 2^-K), for -S <= t_n <= 3S (certified, memoised)."""
    v = _R_TABLE.get(t_n)
    if v is not None:
        return v
    if not (-S <= t_n <= 3 * S): raise ValueError('t outside [-1,3]')
    # floating-point guess (high precision, NOT trusted), then certified by `certify`
    t = mp.mpf(t_n) / S
    r = mp.acos(mp.mpf(1) / 2 - mp.sin(t * mp.pi / 6)) / (mp.pi / 6)
    L = int(mp.floor(r * S)) - 1        # one grid unit of slack below the float value
    while True:
        if L <= 0:
            L = 0                        # R >= 0 always (arccos >= 0): no check needed
            break
        if L > 6 * S: raise ValueError('L > 6')   # so that pi L/6 lies in [0, pi]
        if certify(t_n, L):
            break
        STATS['R_retries'] += 1
        L -= 1
    _R_TABLE[t_n] = L
    STATS['R_entries'] += 1
    return L


# ---------------------------------------------------------------------------------------------
# Second, mpmath-free certification of every table entry (exact rational arithmetic)
# ---------------------------------------------------------------------------------------------
# After the branch and bound, every L actually used is re-proved with Python Fractions only:
#   pi enclosed by Machin's formula pi = 16 atan(1/5) - 4 atan(1/239) with alternating-series
#   error bounds; sin, cos at rational points enclosed by Taylor polynomials with the Lagrange
#   remainder |x|^(m)/m!; bounds rounded outward to a 2^-RB grid to keep the fractions small.

RB = 160


def _down(x):
    return Fraction((x.numerator << RB) // x.denominator, 1 << RB)


def _up(x):
    return -_down(-x)


def _atan_inv(k, terms=60):
    """Enclosure of atan(1/k), k >= 2: alternating series with decreasing terms."""
    x = Fraction(1, k)
    s = Fraction(0)
    for n in range(terms):
        s += (-1) ** n * x ** (2 * n + 1) / (2 * n + 1)
    nxt = x ** (2 * terms + 1) / (2 * terms + 1)
    return s - nxt, s + nxt


def _pi_enclosure():
    a5 = _atan_inv(5)
    a239 = _atan_inv(239)
    return _down(16 * a5[0] - 4 * a239[1]), _up(16 * a5[1] - 4 * a239[0])


PI_LO, PI_HI = _pi_enclosure()


def _factorial(m):
    f = 1
    for i in range(2, m + 1):
        f *= i
    return f


def _sin_lo(x, n=40):
    """Lower bound of sin(x) for |x| <= 4 (Taylor to degree 2n-1, Lagrange remainder)."""
    if abs(x) > 4: raise ValueError('|x| > 4')
    s = Fraction(0)
    for k in range(n):
        s += (-1) ** k * x ** (2 * k + 1) / _factorial(2 * k + 1)
    return _down(s - abs(x) ** (2 * n + 1) / _factorial(2 * n + 1))


def _cos_lo(x, n=40):
    if abs(x) > 4: raise ValueError('|x| > 4')
    s = Fraction(0)
    for k in range(n):
        s += (-1) ** k * x ** (2 * k) / _factorial(2 * k)
    return _down(s - abs(x) ** (2 * n) / _factorial(2 * n))


def certify_exact(t_n, L_n):
    """True only if sin(pi t/6) + cos(pi L/6) >= 1/2 is proved with Fractions.
    x = pi t/6 lies in [PI_LO t/6, PI_HI t/6] (or reversed for t < 0), a subinterval of
    [-pi/2, 3pi/2] for t in [-1, 3], where sin is unimodal (increasing, then decreasing):
    its minimum over the subinterval is at an endpoint. Likewise y = pi L/6 lies in a
    subinterval of [0, pi] for 0 <= L <= 5, where cos is decreasing: minimum at an endpoint."""
    t = Fraction(t_n, S)
    L = Fraction(L_n, S)
    if not (-1 <= t <= 3 and 0 <= L <= 5): raise ValueError('t or L out of range')
    sin_lo = min(_sin_lo(PI_LO * t / 6), _sin_lo(PI_HI * t / 6))
    cos_lo = min(_cos_lo(PI_LO * L / 6), _cos_lo(PI_HI * L / 6))
    return sin_lo + cos_lo >= HALF


def recertify_table():
    """Re-prove every entry with exact rationals; returns the list of failures."""
    if not (PI_LO < PI_HI and PI_HI - PI_LO < Fraction(1, 2 ** 100)): raise ValueError('pi enclosure too wide')
    return [t_n for t_n, L in sorted(_R_TABLE.items()) if L > 0 and not certify_exact(t_n, L)]


# ---------------------------------------------------------------------------------------------
# Box decisions (pure integer arithmetic)
# ---------------------------------------------------------------------------------------------

SIX = 6 * S
THREE = 3 * S
ONE = S
Q = S // 4          # 1/4
H = S // 2          # 1/2
TWO = 2 * S


def a3_range(b):
    (a1l, a1h), (a2l, a2h) = b[0], b[1]
    return (SIX - a1h - a2h, SIX - a1l - a2l)


def infeasible(b):
    """Sound: True only if the box contains no admissible point."""
    (a1l, a1h), (a2l, a2h), (t1l, t1h), (t2l, t2h), (t3l, t3h) = b
    for lo, hi in b[2:]:
        if lo > THREE or hi < -THREE:          # |t_i| <= 3
            return True
    if a1h < 0 or a2h < 0:
        return True
    a3l, a3h = a3_range(b)
    if a3h < 0:                                # a3 >= 0
        return True
    amax = a_max(b)
    # (V): min over the box of |t2 - t1|, |t3 - t2|, |t1 + t3| vs. max of a1, a2, a3
    if max(0, t2l - t1h, t1l - t2h) > amax[0]:
        return True
    if max(0, t3l - t2h, t2l - t3h) > amax[1]:
        return True
    if max(0, t1l + t3l, -(t1h + t3h)) > amax[2]:
        return True
    return False


def a_max(b):
    """Upper bounds of a1, a2, a3 over the admissible part of the box (uses a_i >= 0)."""
    (a1l, a1h), (a2l, a2h) = b[0], b[1]
    a1l0, a2l0 = max(a1l, 0), max(a2l, 0)
    m1 = min(a1h, SIX - a2l0)          # a1 = 6 - a2 - a3 <= 6 - a2
    m2 = min(a2h, SIX - a1l0)
    m3 = SIX - a1l0 - a2l0
    return (m1, m2, m3)


def a_min(b):
    (a1l, a1h), (a2l, a2h) = b[0], b[1]
    a3l, _ = a3_range(b)
    return (max(a1l, 0), max(a2l, 0), max(a3l, 0))


def t_min6(b):
    """Lower bounds of t_1..t_6 over the admissible part of the box (|t_i| <= 3)."""
    t = [None] * 7
    for i in range(3):
        lo, hi = b[2 + i]
        t[1 + i] = lo                      # (lo <= 3 for a feasible box)
        t[4 + i] = -min(hi, THREE)         # t_{i+3} = -t_i, minimum is -max t_i
    return t


def triple_passes(b, c, tm, am, an):
    p = (c - 2) % 6 + 1                    # cap c-1 (mod 6, in 1..6)
    n = c % 6 + 1                          # cap c+1
    tp, tc, tn = tm[p], tm[c], tm[n]
    if tp < -ONE or tc < -ONE or tn < -ONE:
        return False
    ip = (c - 2) % 3                       # index (0-based) of a_{c-1}
    ic = (c - 1) % 3                       # index of a_c
    inx = c % 3                            # index of a_{c+1}
    Rp, Rc, Rn = R_lower(tp), R_lower(tc), R_lower(tn)
    if Rp + Rc < am[ip]:                   # (A)
        return False
    if Rc + Rn < am[ic]:                   # (B)
        return False
    if Rp + Rn < SIX - an[inx]:            # (C): a_{c-1} + a_c = 6 - a_{c+1} <= 6 - min a_{c+1}
        return False
    return True


def in_BC(b):
    t = [None] * 7
    for i in range(3):
        lo, hi = b[2 + i]
        t[1 + i] = lo
        t[4 + i] = -hi
    for j in range(1, 7):
        k = j % 6 + 1
        if t[j] >= ONE and t[k] >= ONE:
            return True
    return False


def a_ranges(b):
    return (b[0], b[1], a3_range(b))


def in_N0(b):
    return (all(TWO - Q <= lo and hi <= TWO + Q for lo, hi in a_ranges(b)) and
            all(-Q <= lo and hi <= Q for lo, hi in b[2:]))


def in_Npm(b, sgn):
    centres = (sgn * ONE, -sgn * ONE, sgn * ONE)
    return (all(TWO - H <= lo and hi <= TWO + H for lo, hi in a_ranges(b)) and
            all(cc - H <= lo and hi <= cc + H for (lo, hi), cc in zip(b[2:], centres)))


def decide(b, removed):
    if infeasible(b):
        return 'infeasible'
    if 'bc' not in removed and in_BC(b):
        return 'BC'
    if 'n0' not in removed and in_N0(b):
        return 'N0'
    if 'nplus' not in removed and in_Npm(b, +1):
        return 'N+'
    if 'nminus' not in removed and in_Npm(b, -1):
        return 'N-'
    tm, am, an = t_min6(b), a_max(b), a_min(b)
    for c in range(1, 7):
        if triple_passes(b, c, tm, am, an):
            return 'triple%d' % c
    return None


def split(b):
    w = [hi - lo for lo, hi in b]
    i = max(range(5), key=lambda k: (w[k], -k))
    lo, hi = b[i]
    if not (w[i] >= 2 and w[i] % 2 == 0): raise ValueError('grid too coarse for this depth')
    mid = lo + w[i] // 2
    b1 = list(b); b1[i] = (lo, mid)
    b2 = list(b); b2[i] = (mid, hi)
    return tuple(b1), tuple(b2)


# ---------------------------------------------------------------------------------------------
# Floating-point diagnostics for undecided boxes (NOT part of any decision)
# ---------------------------------------------------------------------------------------------

def float_centre_report(b):
    import math
    x = [(lo + hi) / 2 / S for lo, hi in b]
    a = [x[0], x[1], 6 - x[0] - x[1]]
    t = [None, x[2], x[3], x[4], -x[2], -x[3], -x[4]]
    adm = (min(a) >= 0 and all(abs(v) <= 3 for v in x[2:]) and abs(x[3] - x[2]) <= a[0]
           and abs(x[4] - x[3]) <= a[1] and abs(x[2] + x[4]) <= a[2])

    def R(v):
        return math.acos(0.5 - math.sin(v * math.pi / 6)) / (math.pi / 6)
    best = -1e9
    for c in range(1, 7):
        p, n = (c - 2) % 6 + 1, c % 6 + 1
        if min(t[p], t[c], t[n]) < -1:
            continue
        ip, ic = (c - 2) % 3, (c - 1) % 3
        m = min(R(t[p]) + R(t[c]) - a[ip], R(t[c]) + R(t[n]) - a[ic],
                R(t[p]) + R(t[n]) - a[ip] - a[ic])
        best = max(best, m)
    return ('centre (a1,a2,t1,t2,t3)=(%s) admissible=%s best triple slack (float)=%s'
            % (', '.join('%.6g' % v for v in x), adm, ('%.3g' % best) if best > -1e9 else 'no triple with t>=-1'))


def audit_leaf(b, verdict, rng, n, tol=1e-9):
    """Floating-point spot check of a decided leaf at n random points and at all 32 corners (diagnostic only).
    Returns the number of sampled points contradicting the verdict."""
    import itertools
    import math

    def R(v):
        return math.acos(0.5 - math.sin(v * math.pi / 6)) / (math.pi / 6)
    bad = 0
    pts = [[rng.uniform(lo / S, hi / S) for lo, hi in b] for _ in range(n)]
    pts += [[(hi if k else lo) / S for k, (lo, hi) in zip(ks, b)] for ks in itertools.product((0, 1), repeat=len(b))]
    for x in pts:
        a = [x[0], x[1], 6 - x[0] - x[1]]
        t = [None, x[2], x[3], x[4], -x[2], -x[3], -x[4]]
        adm = (min(a) >= -tol and all(abs(v) <= 3 + tol for v in x[2:])
               and abs(x[3] - x[2]) <= a[0] + tol and abs(x[4] - x[3]) <= a[1] + tol
               and abs(x[2] + x[4]) <= a[2] + tol)
        if verdict == 'infeasible':
            ok = not adm
        elif not adm:
            ok = True
        elif verdict == 'BC':
            ok = any(t[j] >= 1 - tol and t[j % 6 + 1] >= 1 - tol for j in range(1, 7))
        elif verdict == 'N0':
            ok = all(abs(v - 2) <= 0.25 + tol for v in a) and all(abs(v) <= 0.25 + tol for v in x[2:])
        elif verdict in ('N+', 'N-'):
            sg = 1 if verdict == 'N+' else -1
            ok = (all(abs(v - 2) <= 0.5 + tol for v in a) and abs(x[2] - sg) <= 0.5 + tol
                  and abs(x[3] + sg) <= 0.5 + tol and abs(x[4] - sg) <= 0.5 + tol)
        else:
            c = int(verdict[6:])
            p_, n_ = (c - 2) % 6 + 1, c % 6 + 1
            ip, ic = (c - 2) % 3, (c - 1) % 3
            ok = (min(t[p_], t[c], t[n_]) >= -1 - tol and
                  R(min(t[p_], 3)) + R(min(t[c], 3)) >= a[ip] - tol and
                  R(min(t[c], 3)) + R(min(t[n_], 3)) >= a[ic] - tol and
                  R(min(t[p_], 3)) + R(min(t[n_], 3)) >= a[ip] + a[ic] - tol)
        bad += not ok
    return bad


def audit_R_table():
    """Compare each certified L with a 256-bit floating value of R (diagnostic only)."""
    worst_gap = Fraction(0)
    for t_n, L in _R_TABLE.items():
        t = mp.mpf(t_n) / S
        r = mp.acos(mp.mpf(1) / 2 - mp.sin(t * mp.pi / 6)) / (mp.pi / 6)
        gap = r - mp.mpf(L) / S
        if gap < 0:
            return 'VIOLATION at t=%s' % Fraction(t_n, S)
        if L > 0:
            worst_gap = max(worst_gap, Fraction(int(mp.ceil(gap * S * 1000)), 1000))
    return 'all %d entries below the float value; max gap (where L>0) <= %s grid units' % (len(_R_TABLE), float(worst_gap))


# ---------------------------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-depth', type=int, default=120)
    ap.add_argument('--remove', choices=['bc', 'n0', 'nplus', 'nminus'], action='append', default=[])
    ap.add_argument('--max-undecided', type=int, default=0,
                    help='stop after this many undecided boxes (0 = never stop early)')
    ap.add_argument('--show', type=int, default=5, help='undecided boxes to print')
    ap.add_argument('--audit', type=int, default=0,
                    help='float spot check: sample this many random points in every decided leaf')
    args = ap.parse_args()
    removed = set(args.remove)

    print('python', sys.version.split()[0], '| mpmath', mpmath.__version__, '| backend', mpmath.libmp.BACKEND)
    print('grid K=%d, working precision %d bits, max depth %d, removed regions: %s'
          % (K, PREC, args.max_depth, sorted(removed) or 'none'))

    root = ((0, 8 * S), (0, 8 * S), (-4 * S, 4 * S), (-4 * S, 4 * S), (-4 * S, 4 * S))
    stack = [(root, 0)]
    counts = {}
    boxes = 0
    maxdepth = 0
    undecided = []
    n_undecided = 0
    stopped = False
    import random
    rng = random.Random(20261201)
    audit_bad = audit_pts = 0
    t0 = time.time()
    while stack:
        b, d = stack.pop()
        boxes += 1
        maxdepth = max(maxdepth, d)
        r = decide(b, removed)
        if r is not None:
            counts[r] = counts.get(r, 0) + 1
            if args.audit:
                audit_bad += audit_leaf(b, r, rng, args.audit)
                audit_pts += args.audit
            continue
        if d >= args.max_depth:
            n_undecided += 1
            if len(undecided) < args.show:
                undecided.append(b)
            if args.max_undecided and n_undecided >= args.max_undecided:
                stopped = True
                break
            continue
        counts['split'] = counts.get('split', 0) + 1
        b1, b2 = split(b)
        stack.append((b2, d + 1))
        stack.append((b1, d + 1))
    dt = time.time() - t0

    leaves = sum(v for k, v in counts.items() if k != 'split')
    print('boxes examined: %d (splits %d, decided leaves %d, undecided %d)'
          % (boxes, counts.get('split', 0), leaves, n_undecided))
    print('maximal depth reached: %d' % maxdepth)
    for k in sorted(counts):
        if k != 'split':
            print('  %-11s %d' % (k, counts[k]))
    print('R table: %d certified entries, %d decrements after a failed certification'
          % (STATS['R_entries'], STATS['R_retries']))
    print('runtime (B&B loop incl. any audit): %.1f s' % dt)
    if args.audit:
        print('AUDIT (floating point, diagnostic only): %d sampled points in decided leaves, %d contradict the verdict'
              % (audit_pts, audit_bad))
        print('AUDIT (floating point, diagnostic only) of R table:', audit_R_table())
    for b in undecided:
        print('UNDECIDED box (units 2^-%d): %s' % (K, [(Fraction(lo, S), Fraction(hi, S)) for lo, hi in b]))
        print('   float diagnostic:', float_centre_report(b))
    t1 = time.time()
    fails = recertify_table()
    print('exact-rational re-certification of the %d table entries (mpmath-free): %s (%.1f s)'
          % (len(_R_TABLE), 'all proved' if not fails else 'FAILED for t=%s' % [Fraction(f, S) for f in fails],
             time.time() - t1))
    print('certified lower bounds L(t) used (t, L as exact dyadics; L <= R(t)):')
    for t_n in sorted(_R_TABLE):
        print('   t = %-12s L = %d / 2^%d  (~%.10f)' % (Fraction(t_n, S), _R_TABLE[t_n], K, _R_TABLE[t_n] / S))
    if fails:
        print('RESULT: FAIL (a lower bound for R could not be re-certified)')
        sys.exit(1)
    if stopped:
        print('stopped early after %d undecided boxes' % n_undecided)
    if n_undecided or stopped:
        print('RESULT: FAIL (undecided boxes at the maximal depth)')
        sys.exit(1)
    print('RESULT: PASS (every box decided)')


if __name__ == '__main__':
    main()
