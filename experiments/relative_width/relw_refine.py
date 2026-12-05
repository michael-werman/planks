#!/usr/bin/env python3
"""FLOATING POINT. Minimax refinement (sequential SLSQP on the epigraph form, trust region; same scheme as
../offcentre_d3/refine.py) of eps(P) = max_{x in C} min_H |<x,u_H> - m_H| / h_C(u_H), C = [-1,1]^d, P in C.
Candidates = LP vertices of relw.eps_planes with descriptors (face, active hyperplanes, signs); for a corner the
descriptor is (corner, nearest hyperplane). Only candidates whose equalised value equals their true value are used.
mode 'general': P free in C (clipped); mode 'central': tiny cluster limit (hyperplanes through 0 with the normals of
the d-subsets of a shape Q).
Usage: python3 -I relw_refine.py general|central d n starts seed [outer]
"""
import sys, os, math, time, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from relw import _plan, eps_planes

def hyperplanes(P, central):
    n, d = P.shape; T = np.array(list(itertools.combinations(range(n), d))); Q = P[T]
    if d == 2:
        A = Q[:, 1] - Q[:, 0]; u = np.c_[-A[:, 1], A[:, 0]]
    else:
        u = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0])
    nu = np.linalg.norm(u, axis=1); u = u / nu[:, None]
    m = np.zeros(len(u)) if central else np.einsum('ki,ki->k', u, Q[:, 0])
    return u, m, nu

def normalised(U, m):
    h = np.abs(U).sum(1); return U / h[:, None], m / h

def candidates(U, m, top):
    V, c = normalised(U, m); K, d = U.shape; out = []
    for fi, (fixed, vals, free, idx, sg) in enumerate(_plan(K, d)):
        if idx is None:
            x = np.zeros(d); x[list(fixed)] = vals; g = np.abs(V @ x - c); j = int(np.argmin(g))
            out.append((g[j], (fi, (j,), (1.0,)))); continue
        k = len(free); Vf = V[:, free]
        cf = c - V[:, list(fixed)] @ np.array(vals) if fixed else c
        M = np.empty((len(idx), k + 1, k + 1)); M[:, :, :k] = sg[:, :, None] * Vf[idx]; M[:, :, k] = -1.0
        ok = np.flatnonzero(np.abs(np.linalg.det(M)) > 1e-13)
        if len(ok) == 0: continue
        sol = np.linalg.solve(M[ok], (sg * cf[idx])[ok][..., None])[..., 0]
        X = np.zeros((len(sol), d)); X[:, free] = sol[:, :k]
        if fixed: X[:, list(fixed)] = vals
        inb = np.all(np.abs(X) <= 1 + 1e-10, axis=1)
        tv = np.min(np.abs(X @ V.T - c), axis=1)
        for j in np.flatnonzero(inb):
            if abs(abs(sol[j, k]) - tv[j]) < 1e-9:
                out.append((tv[j], (fi, tuple(idx[ok[j]]), tuple(sg[ok[j]]))))
    out.sort(key=lambda z: -z[0]); return out[:top]

def cand_value(U, m, desc):
    V, c = normalised(U, m); K, d = U.shape
    fi, A, s = desc; fixed, vals, free, idx, sg = _plan(K, d)[fi]; A = list(A); s = np.array(s)
    if idx is None:
        x = np.zeros(d); x[list(fixed)] = vals; return abs(V[A[0]] @ x - c[A[0]])
    k = len(free); cf = c - V[:, list(fixed)] @ np.array(vals) if fixed else c
    M = np.empty((k + 1, k + 1)); M[:, :k] = s[:, None] * V[A][:, free]; M[:, k] = -1.0
    return abs(np.linalg.solve(M, s * cf[A])[k])

def refine(P, central, outer=60, ncand=40, Delta=0.05):
    n, d = P.shape; P = P.copy()
    def true_eps(P):
        U, m, nu = hyperplanes(P, central)
        return 9.0 if nu.min() < 1e-12 else eps_planes(U, m)
    r = true_eps(P)
    for it in range(outer):
        U, m, _ = hyperplanes(P, central); C = candidates(U, m, ncand)
        def cv(z, desc):
            Uz, mz, _ = hyperplanes(z[:-1].reshape(n, d), central); return cand_value(Uz, mz, desc)
        cons = [{'type': 'ineq', 'fun': (lambda z, de=de: z[-1] - cv(z, de))} for _, de in C]
        y0 = P.ravel()
        lo = [max(-1.0, v - Delta) if not central else v - Delta for v in y0]; hi = [min(1.0, v + Delta) if not central else v + Delta for v in y0]
        try:
            res = minimize(lambda z: z[-1], np.r_[y0, r], method='SLSQP', constraints=cons,
                           bounds=list(zip(lo, hi)) + [(0, 3)], options={'maxiter': 100, 'ftol': 1e-12})
            Pn = res.x[:-1].reshape(n, d)
            if not central: Pn = np.clip(Pn, -1, 1)
            else: Pn = (Pn - Pn.mean(0)); Pn /= np.abs(Pn).max()
            rn = true_eps(Pn)
        except (np.linalg.LinAlgError, ValueError):
            rn = 9.0
        if rn < r - 1e-12: P, r = Pn, rn; Delta = min(0.3, 2 * Delta)
        else: Delta /= 2
        if Delta < 1e-7: break
    return P, r

if __name__ == '__main__':
    mode = sys.argv[1]; d, n, starts, seed = map(int, sys.argv[2:6]); outer = int(sys.argv[6]) if len(sys.argv) > 6 else 60
    central = mode == 'central'
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:], flush=True)
    K = math.comb(n, d); rng = np.random.default_rng(seed); T0 = time.time(); out = []
    prev = 'res_%s_d%d_n%d.json' % (mode, d, n)
    S = []
    if os.path.exists(prev): S.append(('NM best', np.array(json.load(open(prev))['P'])))
    for s in range(starts):
        typ = s % 3
        if central or typ == 0: S.append(('uniform', rng.uniform(-1, 1, (n, d))))
        elif typ == 1: S.append(('boundary', np.clip(rng.choice([-1.0, 1.0], (n, d)) * rng.uniform(0.6, 1.2, (n, d)), -1, 1)))
        else: S.append(('small', rng.uniform(-0.3, 0.3, (n, d))))
    for lab, P0 in S:
        P, r = refine(P0, central, outer)
        out.append(dict(source=lab, eps=r, total=K * r, P=P.tolist()))
        print('  %-8s total %.6f' % (lab, K * r), flush=True)
    b = min(out, key=lambda o: o['eps'])
    print('d=%d n=%d K=%d %s REFINED: best eps = %.6f, total K*eps = %.6f  (%d starts, %.0f s)'
          % (d, n, K, mode, b['eps'], b['total'], len(S), time.time() - T0))
    print('   best P:', np.array2string(np.array(b['P']), precision=5, suppress_small=True).replace('\n', ''), flush=True)
    json.dump(dict(argv=sys.argv[1:], runs=out), open('refined_%s_d%d_n%d.json' % (mode, d, n), 'w'), indent=1)
