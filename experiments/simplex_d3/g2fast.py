#!/usr/bin/env python3
"""FLOATING POINT. Fast (G2') slack, vectorised over all 48 labelings x 8 windows x 2 middle caps.
For unit c1, c2, cm and thresholds t1, t2, tm in (0,1):  V = sup_{a,b>=0} a t1 + b t2 - |cm - a c1 - b c2|  (concave).
Interior critical point (A = [c1 c2], G = A^T A, P the projection onto span A, cm_perp = (I-P) cm):
  needs q = t^T G^{-1} t < 1; beta = sqrt(1-q); |r| = |cm_perp|/beta; y = G^{-1}(A^T cm + |r| t); value t.y - |r|; valid if y >= 0.
If q >= 1 and d = G^{-1} t >= 0, V = +inf (then K(c1,t1) cap K(c2,t2) is empty: <x, A d> >= t.d >= |A d| forces equality).
Edges (b = 0 or a = 0): sup_{a>=0} a t - |cm - a c| = t p - q_perp sqrt(1-t^2) if a* = p + t q_perp/sqrt(1-t^2) >= 0, else -1
  (p = <cm,c>, q_perp = sqrt(1-p^2)); also the corner a = b = 0 gives -1.
slack(config) = max over labelings of min over windows, mids of (V - tm).
Usage: python3 g2fast.py check N   (compares with g2prime.slack)
       python3 g2fast.py adversarial Mmax seed maxiter popsize"""
import sys, math, itertools, numpy as np
import relaxed as R, global_window as GW
s = R.S8

PERMS = [((0,) + perm, (1,) + sg) for perm, sg in GW.LABELINGS]
KIDX = np.array([[(k + o) % 8 for o in (0, 3, 1)] for k in range(8)] + [[(k + o) % 8 for o in (0, 3, 2)] for k in range(8)])

def edge(t, c, cm):
    p = np.einsum('...i,...i->...', cm, c); p = np.clip(p, -1, 1); qp = np.sqrt(np.maximum(1 - p * p, 0))
    a = p + t * qp / np.sqrt(1 - t * t)
    return np.where(a >= 0, t * p - qp * np.sqrt(1 - t * t), -1.0)

def V(t1, t2, c1, c2, cm):
    G11 = np.ones_like(t1); G22 = G11; G12 = np.einsum('...i,...i->...', c1, c2)
    det = G11 * G22 - G12 * G12
    best = np.maximum(edge(t1, c1, cm), edge(t2, c2, cm))
    ok = det > 1e-12
    Gi11 = np.where(ok, G22 / np.where(ok, det, 1), 0); Gi22 = np.where(ok, G11 / np.where(ok, det, 1), 0)
    Gi12 = np.where(ok, -G12 / np.where(ok, det, 1), 0)
    q = t1 * (Gi11 * t1 + Gi12 * t2) + t2 * (Gi12 * t1 + Gi22 * t2)
    d1 = Gi11 * t1 + Gi12 * t2; d2 = Gi12 * t1 + Gi22 * t2
    inf_case = ok & (q >= 1) & (d1 >= 0) & (d2 >= 0)
    w1 = np.einsum('...i,...i->...', c1, cm); w2 = np.einsum('...i,...i->...', c2, cm)
    co1 = Gi11 * w1 + Gi12 * w2; co2 = Gi12 * w1 + Gi22 * w2           # projection coefficients
    perp = cm - co1[..., None] * c1 - co2[..., None] * c2; pn = np.linalg.norm(perp, axis=-1)
    beta = np.sqrt(np.maximum(1 - q, 1e-300)); rn = pn / beta
    y1 = Gi11 * (w1 + rn * t1) + Gi12 * (w2 + rn * t2); y2 = Gi12 * (w1 + rn * t1) + Gi22 * (w2 + rn * t2)
    interior = ok & (q < 1) & (y1 >= 0) & (y2 >= 0)
    val = np.where(interior, t1 * y1 + t2 * y2 - rn, -np.inf)
    out = np.maximum(best, val)
    return np.where(inf_case, np.inf, out)

def all_setups(U, m):
    C = np.empty((48, 8, 3)); T = np.empty((48, 8))
    for a, (order, eps) in enumerate(PERMS):
        for k in range(8):
            sg = eps[k % 4] * (1 if k < 4 else -1)
            C[a, k] = sg * U[order[k % 4]]; T[a, k] = s + sg * m[order[k % 4]]
    return C, T

def slack(U, m):
    C, T = all_setups(U, m)
    c1 = C[:, KIDX[:, 0]]; c2 = C[:, KIDX[:, 1]]; cm = C[:, KIDX[:, 2]]
    t1 = T[:, KIDX[:, 0]]; t2 = T[:, KIDX[:, 1]]; tm = T[:, KIDX[:, 2]]
    v = V(t1, t2, c1, c2, cm) - tm                                   # (48, 16)
    return float(np.max(np.min(v, axis=1)))

if __name__ == '__main__':
    if sys.argv[1] == 'check':
        import g2prime, time
        rng = np.random.default_rng(3); worst = 0; N = int(sys.argv[2]); ang = np.arange(4) * math.pi / 4
        U0 = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1); t_slow = t_fast = 0
        for i in range(N):
            eps = [0.05, 0.2, 0.5, 2.0][i % 4]
            U = U0 + eps * rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; m = rng.uniform(-0.15, 0.15, 4)
            t0 = time.time(); a = slack(U, m); t1_ = time.time(); b = g2prime.slack(U, m); t2_ = time.time()
            t_fast += t1_ - t0; t_slow += t2_ - t1_
            if math.isfinite(a) or math.isfinite(b): worst = max(worst, abs(a - b) if math.isfinite(a - b) else abs(a - b))
            if abs(a - b) > 1e-6: print('mismatch', i, eps, a, b)
        print(f'max |fast - slow| over {N}: {worst:.2e}; time fast {t_fast/N*1e3:.1f} ms, slow {t_slow/N*1e3:.0f} ms')
