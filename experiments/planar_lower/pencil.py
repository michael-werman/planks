#!/usr/bin/env python3
"""FLOATING POINT. Covering radius of a pencil of K lines through a point c of the unit disc, |c| = a.

For x = c + s e(theta), dist(x, line through c with direction phi) = |s| |sin(theta - phi)|, and on the line through c
in direction theta, |s| <= M(theta) = |<c,e>| + sqrt(1 - a^2 + <c,e>^2) (the larger distance from c to the circle). So
    rho(pencil) = max_theta M(theta) * min_k |sin(theta - phi_k)|,
and pi_K(a) = min over phi_1..phi_K of this. Computed by bisection on eps with an exact-up-to-grid greedy cover of
theta in R/pi Z (each line covers the component around phi of {M |sin(theta-phi)| <= eps}), minimised over the start.
Also prints K*pi_K(a), to compare with K sin(pi/(2K)) (central regular pencil) and the asymptotic a + E(a).
Usage: python3 pencil.py K1,K2,... [a1,a2,...] [T]"""
import sys, math, numpy as np
from scipy.special import ellipe

T = 2000                      # theta grid on [0, pi)
TH = np.linspace(0, math.pi, T, endpoint=False)

def Mfun(a):
    c = a * np.cos(TH)         # c = (a, 0), <c, e(theta)>
    return np.abs(c) + np.sqrt(1 - a * a + c * c)

_cache = {}
def runs(M, eps):
    key = (id(M), eps)
    if key in _cache: return _cache[key]
    # for each phi index j, left/right ends of the covered run (indices, unwrapped)
    n = len(M); TT = np.concatenate([TH, TH + math.pi, TH + 2 * math.pi]); MM = np.concatenate([M, M, M])
    L = np.empty(n, int); R = np.empty(n, int)
    for j in range(n):
        phi = TH[j]; jj = j + n
        # walk is too slow; use vectorised window of half-width w
        w = n // 2
        seg = MM[jj - w: jj + w + 1] * np.abs(np.sin(TT[jj - w: jj + w + 1] - phi)) <= eps
        # run containing centre index w
        bad = np.nonzero(~seg)[0]
        lb = bad[bad < w]; rb = bad[bad > w]
        L[j] = j - w + (lb.max() + 1 if len(lb) else 0)
        R[j] = j - w + (rb.min() if len(rb) else 2 * w + 1)   # exclusive
    _cache[key] = (L, R)
    return L, R

def min_lines(M, eps, kmax):
    L, R = runs(M, eps); n = len(M)
    best = kmax + 1
    for start in range(0, n, max(1, n // 200)):
        pos, cnt = start, 0
        while pos < start + n and cnt <= kmax:
            # candidates j (unwrapped) with L <= pos: j in [pos - n//2, pos + n//2]
            cand = np.arange(pos - n // 2, pos + n // 2 + 1)
            idx = cand % n; shift = cand - idx
            Lc = L[idx] + shift; Rc = R[idx] + shift
            okk = Lc <= pos
            if not okk.any(): cnt = kmax + 1; break
            newpos = Rc[okk].max()
            if newpos <= pos: cnt = kmax + 1; break
            pos = newpos; cnt += 1
        best = min(best, cnt)
    return best

def pi_K(a, K, lo=1e-4, hi=1.0, it=30):
    M = Mfun(a)
    for _ in range(it):
        mid = (lo + hi) / 2
        _cache.clear()
        if min_lines(M, mid, K) <= K: hi = mid
        else: lo = mid
    return hi

if __name__ == '__main__':
    # usage: python3 pencil.py K1,K2,...  [a1,a2,...]  [T]
    Ks = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else list(range(2, 9))
    As = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [0.0, 0.3, 0.6, 0.8, 0.9, 0.95, 1.0]
    if len(sys.argv) > 3:
        T = int(sys.argv[3]); TH = np.linspace(0, math.pi, T, endpoint=False)
    print(f"theta grid T = {T}; K = {Ks}")
    for a in As:
        row = [f"{K*pi_K(a, K):.4f}" for K in Ks]
        print(f"a={a:.2f}  a+E(a)={a+ellipe(a*a):.4f}  K*pi_K(a): " + " ".join(row), flush=True)
    print("central K sin(pi/2K):            " + " ".join(f"{K*math.sin(math.pi/(2*K)):.4f}" for K in Ks))
