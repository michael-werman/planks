#!/usr/bin/env python3
"""FLOATING POINT. Weaker (stronger-result) replacements for Step 2, per labeling and window k (end caps k, k+3, middle
caps k+1, k+2; D = d(c_k, c_{k+3}), r = arccos t). Step 1 gives some window with Phi_k = r_k + r_{k+3} - D >= 0; then:
  V1 (G2')  every point of K_k cap K_{k+3} lies in both middle caps          (g2fast; needs nothing about Phi_k)
  V2 (arc)  every point of the arc J_k = {gamma(t): t in [D - r_{k+3}, r_k]} of the geodesic c_k -> c_{k+3} (J_k is
            in both end caps, and nonempty iff Phi_k >= 0) lies in both middle caps   [vacuous if J_k is empty]
  V3 (mid)  the midpoint gamma((D - r_{k+3} + r_k)/2) of J_k lies in both middle caps   [only windows with Phi_k >= 0]
  V4 (ceil) the window has a common point                                              [only windows with Phi_k >= 0]
A configuration is certified by Vi if some labeling satisfies Vi in all 8 windows (plus Step 1: M <= s tan(pi/8)).
margin_i(config) = max over labelings of min over windows of the Vi slack (+inf for vacuous windows).
Usage: python3 g3.py scans | python3 g3.py adversarial V Mmax seed maxiter"""
import sys, math, json, numpy as np
from scipy.optimize import differential_evolution, minimize
import relaxed as R, g2fast as G2, global_window as GW
s = R.S8

def arc_terms(c0, c3, cm, tm):
    """<gamma(t), cm> - tm = A cos t + B sin t - tm along the geodesic from c0 toward c3."""
    cD = np.clip(np.einsum('...i,...i->...', c0, c3), -1, 1); D = np.arccos(cD)
    w = c3 - cD[..., None] * c0; wn = np.linalg.norm(w, axis=-1); w = w / np.maximum(wn, 1e-15)[..., None]
    A = np.einsum('...i,...i->...', c0, cm); B = np.einsum('...i,...i->...', w, cm)
    return D, A, B

def arcmin(A, B, tm, lo, hi):
    """min over t in [lo, hi] of A cos t + B sin t - tm (lo <= hi <= pi)."""
    f = lambda t: A * np.cos(t) + B * np.sin(t) - tm
    v = np.minimum(f(lo), f(hi))
    tstar = np.mod(np.arctan2(B, A) + math.pi, 2 * math.pi)      # minimiser of A cos + B sin
    for sh in (0.0, -2 * math.pi):
        ts = tstar + sh
        inside = (ts >= lo) & (ts <= hi)
        v = np.where(inside, np.minimum(v, f(ts)), v)
    return v

def margins(U, m, v4=True):
    C, T = G2.all_setups(U, m)                                   # (48,8,3), (48,8)
    k = np.arange(8); c0 = C[:, k]; c3 = C[:, (k + 3) % 8]; t0 = T[:, k]; t3 = T[:, (k + 3) % 8]
    r0 = np.arccos(t0); r3 = np.arccos(t3)
    out = {}
    # V1
    out['V1'] = G2.slack(U, m)
    lo = None
    res = {'V2': [], 'V3': [], 'V4': []}
    D, _, _ = arc_terms(c0, c3, c0, t0)
    Phi = r0 + r3 - D
    lo = np.maximum(D - r3, 0.0); hi = np.minimum(r0, D); nonempty = lo <= hi + 1e-15
    mid = 0.5 * (lo + hi)
    v2 = np.full(D.shape, np.inf); v3 = np.full(D.shape, np.inf)
    for off in (1, 2):
        cm = C[:, (k + off) % 8]; tm = T[:, (k + off) % 8]
        _, A, B = arc_terms(c0, c3, cm, tm)
        v2 = np.minimum(v2, np.where(nonempty, arcmin(A, B, tm, lo, np.maximum(hi, lo)), np.inf))
        v3 = np.minimum(v3, np.where(Phi >= 0, A * np.cos(mid) + B * np.sin(mid) - tm, np.inf))
    out['V2'] = float(np.max(np.min(v2, axis=1))); out['V3'] = float(np.max(np.min(v3, axis=1)))
    if not v4:
        out['V4'] = float('nan'); return out
    # V4: window common point (exact KKT), only windows with Phi >= 0
    best = -math.inf
    for a, (perm, sg) in enumerate(GW.LABELINGS):
        worst = math.inf
        for kk in range(8):
            if Phi[a, kk] < 0: continue
            idx = [(kk + i) % 8 for i in range(4)]
            worst = min(worst, GW.wmargin(C[a, idx], T[a, idx]))
            if worst < best: break
        best = max(best, worst)
    out['V4'] = best
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'scans':
        ang = np.arange(4) * math.pi / 4
        def U_of(tilts, dpsi=np.zeros(4)):
            a = ang + dpsi; t = np.array(tilts)
            return np.stack([np.cos(a) * np.cos(t), np.sin(a) * np.cos(t), np.sin(t)], 1)
        cases = [('tilt one', lambda t: (U_of([t, 0, 0, 0]), np.zeros(4))),
                 ('tilt alternate', lambda t: (U_of([t, -t, t, -t]), np.zeros(4))),
                 ('tilt one + m 0.1', lambda t: (U_of([t, 0, 0, 0]), np.array([0.1, 0, 0, 0])))]
        for name, f in cases:
            for t in (0.2, 0.3, 0.4, 0.5, 0.6, 0.8):
                U, m = f(t); mg = margins(U, m)
                print(f"{name:18s} t={t:.1f}: F-s={R.value(U, m) - s:.4f}  " + '  '.join(f'{k}={v:+.4f}' for k, v in mg.items()), flush=True)
        d = json.load(open('g2adv_M0.0_s0.json')); U = np.array(d['U']); m = np.array(d['m'])
        print('worst (G2\')-failing config: F-s=%.4f' % (R.value(U, m) - s), margins(U, m))
    else:
        V, Mmax, seed, maxiter = sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); TAU = 1e-4
        USE_P = len(sys.argv) > 6 and sys.argv[6] == 'P'      # impose the vertex constraints (P) (penalty)
        def unpack(z):
            U = z[:12].reshape(4, 3); U = U / np.maximum(np.linalg.norm(U, axis=1), 1e-9)[:, None]
            return U, Mmax * np.tanh(z[12:16])
        def obj(z):
            U, m = unpack(z); mg = margins(U, m, v4=(V == 'V4'))[V]
            pen = 10 * R.violation(U, np.arccos(np.clip(m, -1, 1))) if USE_P else 0.0
            return R.value(U, m) - s + 10 * max(0.0, min(mg, 1.0) + TAU) + pen
        if seed >= 0:
            z = differential_evolution(obj, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=15,
                                       polish=False, tol=1e-12, init='sobol').x
        else:
            d = json.load(open('g2adv_M0.0_s0.json')); rng = np.random.default_rng(-seed)
            z = np.concatenate([(np.array(d['U']) + 0.02 * rng.normal(size=(4, 3))).ravel(), 0.05 * rng.normal(size=4)])
        for _ in range(3):
            z = minimize(obj, z, method='Nelder-Mead', options={'maxfev': 15000, 'adaptive': True, 'xatol': 1e-11, 'fatol': 1e-13}).x
        U, m = unpack(z); mg = margins(U, m); F = R.value(U, m) - s
        Gm = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(Gm[i, j]), 0, 1))), 2) for i, j in R.PAIRS]
        viol = R.violation(U, np.arccos(np.clip(m, -1, 1)))
        print(f'{V} Mmax={Mmax} P={USE_P} viol={viol:.1e} seed={seed}: F-s={F:.5f} margins={dict((k, round(v, 5)) for k, v in mg.items())} '
              f'm={np.round(m, 4).tolist()} line angles={ang}', flush=True)
        json.dump(dict(V=V, Mmax=Mmax, seed=seed, F_minus_s=F, margins=mg, U=U.tolist(), m=m.tolist()),
                  open(f'g3adv_{V}_M{Mmax}{"_P" if USE_P else ""}_s{seed}.json', 'w'))
