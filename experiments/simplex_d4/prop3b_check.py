#!/usr/bin/env python3
"""Checks for Proposition 3B of proof.md (great-circle Step 2; larger neighbourhood in the offset direction), K = 5.

Part 1 (RIGOROUS, mpmath interval arithmetic with outward rounding; no floating-point verdicts):
  for each box {alpha <= alpha1, M <= M1} of Corollary 3C, the hypotheses (H1)-(H3) hold on the whole box. By the
  monotonicity/concavity argument in proof.md it suffices to check, for i = 1, 2, 3,
    S_i(alpha1, M(b = min(a1, b1)))  >= 0   and   S_i(alpha1, M1) >= 0,
  where a = 2 arcsin(alpha/2), b = arccos(s - M) - R0, M(b) = s - cos(R0 + b), V = R0 + min(b, 2a - b),
    S_i = min(gam_i, gam'_i) cos V + max(gam_i, gam'_i)(s - M) - (s + M) - (1 + g_i) alpha,
  plus (H2): 2 a1 + b1 <= R0 and 2 a1 < pi/5, and b1 <= pi/10 (concavity range), and (H1): M1 <= 3/5.
Part 2 (FLOATING POINT sanity): random hyperplane configurations in each box (|c_k - q_k| <= alpha, |m_k| <= M, random
  frame): every window whose extreme caps meet has its great-circle arc J_k inside the middle caps (V2 slack >= 0),
  and max over the sphere of min distance >= s.
Usage: python3 -I -B prop3b_check.py [N]
"""
import os, sys, math
import numpy as np
from mpmath import iv, mpf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402
import neighbourhood as NB  # noqa: E402

iv.prec = 120
K = 5
BOXES = [(0.06, 0.10), (0.044, 0.15), (0.029, 0.20), (0.012, 0.25)]   # (alpha1, M1)


def iv_acos(y):
    """Verified enclosure of arccos(y) for an interval y in (-1, 1): endpoints from mpmath (mp) +- 1e-30, then
    VERIFIED with interval cosines (cos is decreasing on [0, pi]): cos(lo) >= max y and cos(hi) <= min y."""
    import mpmath as mp
    mp.mp.prec = 150
    lo = mp.acos(mp.mpf(y.b)) - mp.mpf('1e-30'); hi = mp.acos(mp.mpf(y.a)) + mp.mpf('1e-30')
    assert iv.cos(iv.mpf(lo)).a >= y.b and iv.cos(iv.mpf(hi)).b <= y.a, 'acos enclosure not verified'
    assert lo > 0 and hi < mp.pi
    return iv.mpf([lo, hi])


def iv_asin(y):
    """Verified enclosure of arcsin(y), y in [0, 1): arcsin y = pi/2 - arccos y."""
    return iv.pi / 2 - iv_acos(y)


def rigorous(alpha1, M1):
    pi = iv.pi
    s = iv.sin(pi / 10); R0 = pi / 2 - pi / 10
    al = iv.mpf(alpha1); M1i = iv.mpf(M1)
    a1 = 2 * iv_asin(al / 2)
    b1 = iv_acos(s - M1i) - R0
    ok = True; msgs = []
    def need(name, cond):
        nonlocal ok
        ok = ok and cond; msgs.append(('ok ' if cond else 'FAIL ') + name)
    need('H1 M1 <= 3/5', M1 <= 0.6)
    need('H2 2a1 + b1 <= R0', (2 * a1 + b1 - R0).b < 0)
    need('H2 2a1 < pi/5', (2 * a1 - pi / 5).b < 0)
    need('b1 <= pi/10 (concavity range)', (b1 - pi / 10).b < 0)
    # the two M-values to check: M at b = min(a1, b1) and M1
    bA = a1 if (a1 - b1).b < 0 else (b1 if (b1 - a1).b < 0 else None)
    if bA is None:
        need('a1, b1 comparable', False); return ok, msgs
    pts = [(s - iv.cos(R0 + bA), bA), (M1i, b1)]
    sK = iv.sin(pi / K)
    worst = None
    for i in range(1, K - 1):
        g1 = iv.sin((i + 1) * pi / K) / sK; g2 = iv.sin(i * pi / K) / sK
        lo_c, hi_c = (g1, g2) if (g1 - g2).b <= 0 else (g2, g1)      # (min, max); for i = 2 they are equal
        for M, b in pts:
            V = R0 + (b if (b - (2 * a1 - b)).b <= 0 else (2 * a1 - b))
            if not ((b - (2 * a1 - b)).b <= 0 or (b - (2 * a1 - b)).a >= 0):
                V = R0 + b                                             # undecided: use the smaller cos (V larger)
                V2_ = R0 + 2 * a1 - b
                Sa = lo_c * iv.cos(V) + hi_c * (s - M) - (s + M) - (1 + g1 + g2) * al
                Sb = lo_c * iv.cos(V2_) + hi_c * (s - M) - (s + M) - (1 + g1 + g2) * al
                S = Sa if Sa.a < Sb.a else Sb
            else:
                S = lo_c * iv.cos(V) + hi_c * (s - M) - (s + M) - (1 + g1 + g2) * al
            need('H3 i=%d at M=[%.4f,%.4f]: S >= %.5f' % (i, float(M.a), float(M.b), float(S.a)), S.a >= 0)
            worst = S.a if worst is None else min(worst, S.a)
    return ok, msgs


def floating(alpha1, M1, N, rng):
    s = P.s_of(K); w2 = math.inf; wF = math.inf
    for it in range(N):
        a = alpha1 * rng.uniform(0.5, 1); M = M1 * rng.uniform(0.3, 1)
        U, m, Q = P.random_near_pencil(rng, K, K - 1, a, M)
        m[rng.integers(K)] = rng.choice([-1, 1]) * M
        C, T = P.caps(U, m, tuple(range(K)), (1.0,) * K)
        v = NB.v2_slacks(C, T)
        if v:
            w2 = min(w2, min(v))
        if it < N // 5:
            wF = min(wF, P.rho_planes(U, m, sphere_only=True) - s)
    return w2, wF


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    allok = True
    print('# Part 1: RIGOROUS interval arithmetic (mpmath iv, prec 120)')
    for al, M1 in BOXES:
        ok, msgs = rigorous(al, M1)
        allok = allok and ok
        print('box alpha <= %.3f, M <= %.2f: %s' % (al, M1, 'PASS' if ok else 'FAIL'))
        for x in msgs:
            print('    ' + x)
    print('ALL BOXES PASS' if allok else 'SOME BOX FAILED')
    print('# Part 2: FLOATING POINT random sanity check, N = %d per box' % N)
    rng = np.random.default_rng(5)
    for al, M1 in BOXES:
        w2, wF = floating(al, M1, N, rng)
        print('box alpha <= %.3f, M <= %.2f: min V2 slack over meeting windows = %.4f (>= 0), min sphere max-min - s = %.4f'
              % (al, M1, w2, wF), flush=True)
