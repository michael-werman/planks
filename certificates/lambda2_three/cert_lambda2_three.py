#!/usr/bin/env python3
"""
EXACT-ARITHMETIC CERTIFICATE (Python ints / fractions.Fraction only; floats are used solely to *propose* candidate
rationals, every inequality that is used is checked exactly).

Statement checked (Proposition P of experiments/lambda2_three/NOTES.md, Section 4; Paper I, proof of the theorem
lambda_2(3) = 1/2).  Units: u = pi/6.  Variables a1,a2 (a3 = 6-a1-a2) and t1,t2,t3,
all in units of u.  Put t4=-t1, t5=-t2, t6=-t3, a_{j+3}=a_j.  R(t) := arccos(1/2 - sin(t*u))/u  (radius, in units).
For every point of the domain
      a1,a2,a3 >= 0,   |t2-t1| <= a1,  |t3-t2| <= a2,  |t1+t3| <= a3,  -3 <= t_i <= 3
which is NOT covered by Lemma BC, Lemma EQ or Lemma CEN of NOTES.md, there is c in {1..6} such that the caps c-1,c,c+1
satisfy  t >= -1 (non-empty) and
      R_{c-1}+R_c >= a_{c-1},   R_c+R_{c+1} >= a_c,   R_{c-1}+R_{c+1} >= a_{c-1}+a_c.
Method: branch and bound over dyadic boxes.  A box is discarded if
  (D0) it contains no point of the domain (interval tests of the constraints),
  (D1) two adjacent caps have t >= 1 on the whole box (Lemma BC applies),
  (D2) it lies inside N_cen = {|a_i-2|<=1/4, |t_i|<=1/4} (Lemma CEN) or inside
       N_eq^{+-} = {|a_i-2|<=1/2, |t-(1,-1,1)|<=1/2} or its negative (Lemma EQ),
  (D3) some triple c passes the test at the worst corner: R is increasing on [-1,3] (t in units; caps with t < -1
       are empty and are skipped), so each radius is
       bounded below by R_lo(lower end of the cap's t-interval), and a_{c-1}, a_c, a_{c-1}+a_c = 6-a_{c+1} are bounded
       above by their box maxima.  R_lo(t) <= R(t) is certified by  cos(R_lo*u) >= 1/2 - sin(t*u)  with rigorous
       rational enclosures of pi (Machin formula), sin and cos (Taylor polynomials with Lagrange remainder).
The run fails (exit status 1) if some box reaches the maximal depth without being discarded.
DISABLED (empty here) lets cert_mutation_tests.py switch off rules D1/D2; it is never changed by this script.
Run with certificates/run_logged.py, which records command, date, Python version, commit and sha256.
"""
import sys, time, math
from fractions import Fraction as Fr

# ---------- rigorous pi -------------------------------------------------------------------------------------------
def arctan_inv_bounds(m, K):
    # arctan(1/m) = sum_k (-1)^k / ((2k+1) m^(2k+1)); alternating, decreasing terms -> consecutive partial sums bracket
    s = Fr(0); prev = None
    for k in range(K + 1):
        prev = s
        s += Fr((-1) ** k, (2 * k + 1) * m ** (2 * k + 1))
    return (min(s, prev), max(s, prev))
a5 = arctan_inv_bounds(5, 60); a239 = arctan_inv_bounds(239, 25)
PI_LO = 16 * a5[0] - 4 * a239[1]
PI_HI = 16 * a5[1] - 4 * a239[0]
assert Fr(314159265358979, 10 ** 14) < PI_LO < PI_HI < Fr(314159265358980, 10 ** 14)
assert PI_HI - PI_LO < Fr(1, 10 ** 70)

P = 240                                   # dyadic precision for Taylor centres
def dy_floor(x): return Fr(math.floor(x * 2 ** P), 2 ** P)
def fact(n): return math.factorial(n)

def sin_cos_enclosure(xl, xh, N=30):
    """rigorous enclosures of sin(x), cos(x) valid for all x in [xl,xh], |x|<=4."""
    assert xl <= xh and abs(xl) <= 4 and abs(xh) <= 4
    x0 = dy_floor((xl + xh) / 2)
    rad = max(xh - x0, x0 - xl)
    s = Fr(0); c = Fr(0); p = Fr(1)       # p = x0^n
    for n in range(0, 2 * N + 2):
        if n % 2 == 0: c += (-1) ** (n // 2) * p / fact(n)
        else:          s += (-1) ** (n // 2) * p / fact(n)
        p *= x0
    # p = x0^(2N+2); remainders: sin -> |x0|^(2N+3)/(2N+3)!, cos -> |x0|^(2N+2)/(2N+2)!  (Lagrange)
    rs = abs(p * x0) / fact(2 * N + 3); rc = abs(p) / fact(2 * N + 2)
    # |sin'|,|cos'| <= 1 on [xl,xh]: add rad
    return (s - rs - rad, s + rs + rad), (c - rc - rad, c + rc + rad)

def angle_enclosure(q):
    """q rational (units of pi/6) -> interval containing q*pi/6."""
    a, b = q * PI_LO / 6, q * PI_HI / 6
    return (min(a, b), max(a, b))

R_CACHE = {}
EXACT_R = {Fr(-1): Fr(0), Fr(0): Fr(2), Fr(1): Fr(3), Fr(3): Fr(4)}   # R(-pi/6)=0, R(0)=pi/3, R(pi/6)=pi/2, R(pi/2)=2pi/3
def R_lo(t):
    """certified lower bound (units) for R(t), t in [-1,3] a rational (units)."""
    if t in R_CACHE: return R_CACHE[t]
    if t in EXACT_R:
        R_CACHE[t] = EXACT_R[t]; return EXACT_R[t]
    assert -1 < t <= 3
    (sl, sh), _ = sin_cos_enclosure(*angle_enclosure(t))
    g_hi = Fr(1, 2) - sl                  # upper bound for g = 1/2 - sin(t u)
    rf = math.acos(min(1.0, max(-1.0, 0.5 - math.sin(float(t) * math.pi / 6)))) / (math.pi / 6)
    for slack in (1e-9, 1e-6, 1e-4, 1e-2):
        r = Fr(math.floor(max(0.0, rf - slack) * 2 ** 40), 2 ** 40)
        _, (cl, ch) = sin_cos_enclosure(*angle_enclosure(r))
        if cl >= g_hi:                    # cos(r u) >= g  =>  r u <= arccos(g)  (r u in [0,pi])
            R_CACHE[t] = r; return r
    R_CACHE[t] = Fr(0) if t >= -1 else None
    return R_CACHE[t]

# ---------- branch and bound --------------------------------------------------------------------------------------
H = Fr(1, 2); Q = Fr(1, 4)
DISABLED = set()                          # rule names switched off (mutation tests only)
def cap_lo(tl, th, j):
    j %= 6
    lo = tl[j] if j < 3 else -th[j - 3]
    return max(lo, Fr(-3))

def box_status(lo, hi):
    a1l, a2l, t1l, t2l, t3l = lo; a1h, a2h, t1h, t2h, t3h = hi
    tl = (t1l, t2l, t3l); th = (t1h, t2h, t3h)
    a3l = 6 - a1h - a2h; a3h = 6 - a1l - a2l
    al = (a1l, a2l, a3l); ah = (a1h, a2h, a3h)
    # (D0) infeasible
    if a3h < 0 or any(x > 3 for x in tl) or any(x < -3 for x in th): return 'inf'
    def mind(l1, h1, l2, h2): return max(Fr(0), l1 - h2, l2 - h1)
    if mind(t2l, t2h, t1l, t1h) > a1h or mind(t3l, t3h, t2l, t2h) > a2h or mind(t1l, t1h, -t3h, -t3l) > a3h:
        return 'inf'
    caps = [cap_lo(tl, th, j) for j in range(6)]
    # (D1) Lemma BC
    if 'BC' not in DISABLED and any(caps[j] >= 1 and caps[(j + 1) % 6] >= 1 for j in range(6)): return 'BC'
    # (D2) Lemma CEN / Lemma EQ
    if 'CEN' not in DISABLED and all(abs(x - 2) <= Q for x in al + ah) and all(abs(x) <= Q for x in tl + th): return 'CEN'
    if 'EQ' not in DISABLED and all(abs(x - 2) <= H for x in al + ah):
        for s in ((1, -1, 1), (-1, 1, -1)):
            if all(abs(tl[i] - s[i]) <= H and abs(th[i] - s[i]) <= H for i in range(3)): return 'EQ'
    # (D3) worst-corner triple test
    r = [R_lo(cv) if cv >= -1 else None for cv in caps]
    for c in range(6):
        r0, r1, r2 = r[(c - 1) % 6], r[c], r[(c + 1) % 6]
        if r0 is None or r1 is None or r2 is None: continue
        A1 = ah[(c - 1) % 3]; A2 = ah[c % 3]; A12 = 6 - al[(c + 1) % 3]
        if r0 + r1 >= A1 and r1 + r2 >= A2 and r0 + r2 >= A12: return 'T%d' % (c + 1)
    return None

def run(maxdepth):
    stack = [((Fr(0), Fr(0), Fr(-4), Fr(-4), Fr(-4)), (Fr(8), Fr(8), Fr(4), Fr(4), Fr(4)), 0)]
    counts = {}; fails = []; deepest = 0; nbox = 0
    while stack:
        lo, hi, d = stack.pop(); nbox += 1; deepest = max(deepest, d)
        st = box_status(lo, hi)
        if st is not None:
            key = st if not st.startswith('T') else 'triple'
            counts[key] = counts.get(key, 0) + 1; continue
        if d >= maxdepth:
            fails.append((lo, hi)); continue
        w = [hi[i] - lo[i] for i in range(5)]; i = max(range(5), key=lambda k: w[k]); m = (lo[i] + hi[i]) / 2
        l2 = list(lo); h2 = list(hi); l2[i] = m; h2[i] = m
        stack.append((tuple(l2), hi, d + 1)); stack.append((lo, tuple(h2), d + 1))
    return counts, fails, deepest, nbox

if __name__ == '__main__':
    maxdepth = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    t0 = time.time()
    counts, fails, deepest, nbox = run(maxdepth)
    dt = time.time() - t0
    print('command: python3 %s %s' % (sys.argv[0], ' '.join(sys.argv[1:])))
    print('parameters: maxdepth=%d, Taylor centre precision 2^-%d, R_lo dyadic precision 2^-40, pi via Machin' % (maxdepth, P))
    print('pi enclosure width < 1e-70: %s' % (PI_HI - PI_LO < Fr(1, 10 ** 70)))
    print('boxes processed %d; discarded by rule: %s; deepest level %d; distinct R_lo values certified %d' % (nbox, counts, deepest, len(R_CACHE)))
    print('runtime %.1f s' % dt)
    if fails:
        print('FAILED: %d boxes reached maxdepth undecided; first: %s' % (len(fails), fails[0]))
        sys.exit(1)
    print('RESULT: every box discarded; Proposition P (computer part) CERTIFIED in exact arithmetic.')
