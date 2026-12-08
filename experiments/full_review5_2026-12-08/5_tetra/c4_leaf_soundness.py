"""EXACT checks of leaf claims at sampled points. Random dyadic sub-boxes of D (sides 2^-2..2^-7, plus boxes
around the normalised pencil); proposals from proposals.py (floating point, untrusted); exact leaf test from
exact.py (as the driver does). For each certified box, 30 random rational points p of the closed box (incl. corners)
are checked directly in exact arithmetic: DOM -> (N) fails; ORD -> (O1),(O2) or (O3) fails; INF -> the triple's
planes have no common point in B (exact linear solve); WIT -> |<x,u_i>-m_i| >= s for all i; WIN -> (G2') with the
same gammas (sqrt rounded up, s by the safe bound)."""
import sys, random, itertools; sys.path.insert(0, '/home/user/planks/certificates/lambda3_four')
from fractions import Fraction as F
import numpy as np
import exact as E, proposals as P
random.seed(5); D = E.DEN
RLO = [0, -D, -D, -D, 0, -D, 0, -D, -D]
def rand_box():
    lo, hi = [], []
    for j in range(9):
        L = RLO[j]; width = D - L; k = random.randint(2, 7); w = width >> k
        a = L + w * random.randint(0, (width // w) - 1); lo.append(a); hi.append(a + w)
    return lo, hi
def pencil_box():
    a3 = int(round((2**0.5 - 1) * D)); e = D >> random.randint(6, 10); sh = lambda: random.randint(-e, e) // 4 * 2
    lo = [0, -e, -e, -e, D - e, a3 - e + sh(), 0, -a3 - e + sh(), -e]; hi = [e, e, e, e, D, a3 + e + sh(), e, -a3 + e + sh(), e]
    return [min(x, y) for x, y in zip(lo, hi)], [max(x, y) for x, y in zip(lo, hi)]
def dy(x, k): return F(int(round(float(x) * (1 << k))), 1 << k)
def solve3(A, b):
    import copy; M = [list(A[i]) + [b[i]] for i in range(3)]
    for c in range(3):
        piv = next((r for r in range(c, 3) if M[r][c] != 0), None)
        if piv is None: return None
        M[c], M[piv] = M[piv], M[c]
        for r in range(3):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [M[r][i] - f * M[c][i] for i in range(4)]
    return [M[i][3] / M[i][i] for i in range(3)]
cnt = {c: 0 for c in range(1, 6)}; viol = 0; npts = 0
boxes = [rand_box() for _ in range(1500)] + [pencil_box() for _ in range(150)]
for lo, hi in boxes:
    flo = np.array([lo], float) / D; fhi = np.array([hi], float) / D
    code, inf_t, inf_lam, win_L, win_a, win_b, wit_x = P.propose(flo, fhi)
    c = int(code[0]); C = E.Cell(lo, hi)
    if c == 0: continue
    if c == 1: ok = E.check_dom(C)
    elif c == 2: ok = E.check_ord(C)
    elif c == 3: lam = [F(float(v)) for v in inf_lam[0]]; ok = E.check_inf(C, int(inf_t[0]), lam)
    elif c == 4:
        perm, sg = P.LABS[int(win_L[0])]; ab = [(dy(win_a[0, n], 30), dy(win_b[0, n], 30)) for n in range(16)]
        ok = E.check_win(C, list(perm), list(sg), ab)
    else: x = [dy(v * (1 - 2.0 ** -30), 40) for v in wit_x[0]]; ok = E.check_wit(C, x)
    if not ok: continue
    cnt[c] += 1
    for t in range(30):
        p = [F(random.choice([lo[j], hi[j], random.randint(lo[j], hi[j])]), D) for j in range(9)]
        U = [(0, 0, 1), E.st(p[4], F(0)), E.st(p[5], p[6]), E.st(p[7], p[8])]; m = p[:4]; npts += 1
        if c == 1: good = p[5]**2 + p[6]**2 > 1 or p[7]**2 + p[8]**2 > 1
        elif c == 2:
            o1 = all(abs(E.dot(U[i], U[j])) >= E.dot(U[0], U[1]) for i, j in itertools.combinations(range(4), 2))
            good = not (o1 and m[0] >= abs(m[1]) and abs(m[2]) >= abs(m[3]))
        elif c == 3:
            T = E.TRIPLES[int(inf_t[0])]; y = solve3([U[i] for i in T], [m[i] for i in T])
            if y is None: good = True; continue   # parallel/degenerate: not tested here
            good = E.dot(y, y) > 1
        elif c == 5: good = all(abs(E.dot(x, U[i]) - m[i]) >= E.S_HI for i in range(4))
        else:
            good = True
            for n, (k, mid) in enumerate(E.WINDOWS):
                a, b = ab[n]; (ip, zp), (iq, zq), (iv, zv) = E.cap(perm, sg, k), E.cap(perm, sg, k + 3), E.cap(perm, sg, mid)
                w = [zv * U[iv][j] - a * zp * U[ip][j] - b * zq * U[iq][j] for j in range(3)]
                coef = a + b - 1; sv = E.S_LO if coef >= 0 else E.S_HI
                val = a * zp * m[ip] + b * zq * m[iq] - zv * m[iv] + coef * sv - E.sqrt_up(E.dot(w, w))
                good &= val >= 0
        if not good: viol += 1; print('VIOLATION', c, lo, hi, p)
print('certified boxes by type (DOM,ORD,INF,WIN,WIT):', [cnt[c] for c in range(1, 6)], ' sampled points:', npts, ' violations:', viol)
