#!/usr/bin/env python3
"""FLOATING POINT. Local minimax refinement of rho(P), P in B^3 (|P| = n), by sequential SLSQP on the epigraph form.
At the current P all KKT candidates of rhoball.rho_planes are enumerated with descriptors (type, active planes, signs,
root); the `ncand` candidates of largest TRUE value whose
equalised value equals the true value (correct active set) are kept, each giving a smooth function v_j(P) = |t_j(P)| (the
equalised distance of that candidate, recomputed from P). SLSQP then solves
    min s  s.t.  s >= v_j(P) (all kept j),  |p_k|^2 <= 1,  |P - P0|_inf <= Delta  [, m_{H0}(P)^2 >= delta^2]
and the step is accepted iff the TRUE rho (full enumeration) decreases (trust region Delta doubled / halved).
Optional off-centre constraint: the plane H0 (largest |offset| at the start) keeps distance >= delta from 0.
Starts: best configurations from json files (multistart / structured / basin format) or 'random:<k>', 'line:<k>'.
Usage: python3 -I refine.py n delta outer seed ncand json_or_random [...]
"""
import sys, os, math, time, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from rhoball import _plan, rho_planes

TRIPLES = {}
def triples(n):
    if n not in TRIPLES: TRIPLES[n] = list(itertools.combinations(range(n), 3))
    return TRIPLES[n]

def planes(P):
    T = triples(len(P)); Q = P[np.array(T)]               # (K,3,3)
    u = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]); nu = np.linalg.norm(u, axis=1)
    u = u / nu[:, None]; m = np.einsum('ki,ki->k', u, Q[:, 0])
    return u, m, nu

def candidates(U, m, top):
    """All KKT candidates with descriptors; returns the `top` best by true value: list of (value, desc)."""
    K, d = U.shape; groups, iidx, isg = _plan(K, d); out = []
    M = np.empty((len(iidx), d + 1, d + 1)); M[:, :, :d] = isg[:, :, None] * U[iidx]; M[:, :, d] = -1.0
    ok = np.abs(np.linalg.det(M)) > 1e-12
    sol = np.linalg.solve(M[ok], (isg * m[iidx])[ok][..., None])[..., 0]
    X = sol[:, :d]; inb = np.einsum('bi,bi->b', X, X) <= 1 + 1e-10
    vals = np.min(np.abs(X @ U.T - m), axis=1)
    ids = np.flatnonzero(ok)
    for j in np.flatnonzero(inb):
        out.append((vals[j], ('int', tuple(iidx[ids[j]]), tuple(isg[ids[j]]), 0)))
    for k, idx, sg in groups:
        UA = U[idx]; G = UA @ np.transpose(UA, (0, 2, 1))
        good = np.flatnonzero(np.abs(np.linalg.det(G)) > 1e-12)
        for gi in good:
            for sgn in (1.0, -1.0):
                x = sphere_point(U, m, idx[gi], sg[gi], sgn)
                if x is None: continue
                out.append((float(np.min(np.abs(U @ x - m))), ('sph', tuple(idx[gi]), tuple(sg[gi]), sgn)))
    out.sort(key=lambda z: -z[0])
    return out[:top]

def genuine(P, C, tol=1e-9):
    """keep candidates whose equalised value equals their true value (the active set is the right one)"""
    return [(v, d) for v, d in C if abs(cand_value(P, d) - v) < tol]

def sphere_point(U, m, A, s, sgn, return_t=False):
    UA = U[list(A)]; G = UA @ UA.T; s = np.array(s)
    a = np.linalg.solve(G, s); b = np.linalg.solve(G, m[list(A)])
    qa = a @ G @ a; qb = a @ G @ b; qc = b @ G @ b - 1
    disc = qb * qb - qa * qc
    if disc < 0 or qa < 1e-15: return None
    t = (-qb + sgn * math.sqrt(disc)) / qa
    x = (t * a + b) @ UA
    return (x, t) if return_t else x

def cand_value(P, desc):
    U, m, _ = planes(P)
    typ, A, s, sgn = desc; A = list(A); s = np.array(s)
    if typ == 'int':
        M = np.empty((4, 4)); M[:, :3] = s[:, None] * U[A]; M[:, 3] = -1.0
        return abs(np.linalg.solve(M, s * m[A])[3])
    r = sphere_point(U, m, A, s, sgn, return_t=True)
    return 9.0 if r is None else abs(r[1])

def true_rho(P):
    U, m, nu = planes(P)
    if nu.min() < 1e-12: return 9.0
    return rho_planes(U, m)

def refine(P, delta=0.0, outer=60, ncand=40, Delta=0.05, verbose=False):
    n = len(P); P = P.copy(); r = true_rho(P)
    H0 = int(np.argmax(np.abs(planes(P)[1]))) if delta > 0 else None
    for it in range(outer):
        U, m, _ = planes(P)
        C = genuine(P, candidates(U, m, 4 * ncand))[:ncand]
        y0 = P.ravel()
        cons = [{'type': 'ineq', 'fun': (lambda z, d=d: z[-1] - cand_value(z[:-1].reshape(n, 3), d))} for _, d in C]
        cons.append({'type': 'ineq', 'fun': lambda z: 1.0 - np.sum(z[:-1].reshape(n, 3) ** 2, axis=1)})
        if H0 is not None:
            cons.append({'type': 'ineq', 'fun': lambda z: planes(z[:-1].reshape(n, 3))[1][H0] ** 2 - delta ** 2})
        bnds = [(v - Delta, v + Delta) for v in y0] + [(0, 2)]
        z0 = np.r_[y0, r]
        try:
            res = minimize(lambda z: z[-1], z0, method='SLSQP', constraints=cons, bounds=bnds,
                           options={'maxiter': 100, 'ftol': 1e-12})
            Pn = res.x[:-1].reshape(n, 3); Pn /= np.maximum(1.0, np.linalg.norm(Pn, axis=1))[:, None]
            ok_off = H0 is None or abs(planes(Pn)[1][H0]) >= delta - 1e-9
            rn = true_rho(Pn) if ok_off else 9.0
        except (np.linalg.LinAlgError, ValueError):
            rn = 9.0
        if rn < r - 1e-12:
            P, r = Pn, rn; Delta = min(0.2, 2 * Delta)
        else:
            Delta /= 2
        if verbose: print('   it %d rho %.7f Delta %.2e' % (it, r, Delta), flush=True)
        if Delta < 1e-7: break
    return P, r

if __name__ == '__main__':
    n = int(sys.argv[1]); delta = float(sys.argv[2]); outer, seed, ncand = map(int, sys.argv[3:6]); srcs = sys.argv[6:]
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:], flush=True)
    K = math.comb(n, 3); bar = math.sin(math.pi / (2 * K)); rng = np.random.default_rng(seed)
    starts = []
    for src in srcs:
        if src.startswith('random:'):
            for _ in range(int(src.split(':')[1])):
                Y = rng.normal(size=(n, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]
                starts.append(('random', Y * rng.uniform(0, 1, (n, 1)) ** (1 / 3)))
        elif src.startswith('line:'):
            for _ in range(int(src.split(':')[1])):
                w = rng.normal(size=3); w /= np.linalg.norm(w)
                starts.append(('line', np.outer(rng.uniform(-1, 1, n), w) + 0.05 * rng.normal(size=(n, 3))))
        else:
            name, top = src.split('@') if '@' in src else (src, '3')
            R = json.load(open(name))
            runs = R.get('runs') or R.get('results') or [dict(value=v['value'], P=v['points']) for v in R.values()]
            starts += [(os.path.basename(name), np.array(o['P'])) for o in sorted(runs, key=lambda o: o['value'])[:int(top)]]
    T0 = time.time(); out = []
    for i, (lab, P0) in enumerate(starts):
        P0 = P0 / np.maximum(1.0, np.linalg.norm(P0, axis=1))[:, None]
        if delta > 0:   # push the start off-centre if needed: translate so that some plane is at distance >= delta
            pass
        r0 = true_rho(P0)
        P, r = refine(P0, delta, outer, ncand)
        U, m, nu = planes(P)
        out.append(dict(start=i, source=lab, initial=r0, value=r, P=P.tolist(), max_offset=float(np.abs(m).max()),
                        offsets=sorted(np.abs(m).round(4).tolist()), norms=sorted(np.linalg.norm(P, axis=1).round(4).tolist()),
                        min_normal_norm=float(nu.min())))
        print('start %2d (%s): %.6f -> %.6f  ratio to barrier %.4f  max offset %.3f  norms %s  minnu %.1e  %.0f s'
              % (i, lab, r0, r, r / bar, out[-1]['max_offset'], out[-1]['norms'], nu.min(), time.time() - T0), flush=True)
        json.dump(dict(argv=sys.argv[1:], barrier=bar, results=out),
                  open('refine_n%d_delta%s_seed%d.json' % (n, delta, seed), 'w'), indent=1)
    b = min(out, key=lambda o: o['value'])
    print('BEST %.6f (barrier %.6f)  P = %s' % (b['value'], bar, np.array2string(np.array(b['P']), precision=6).replace('\n', '')))
    print('total %.0f s' % (time.time() - T0))
