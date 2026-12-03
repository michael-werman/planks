#!/usr/bin/env python3
"""FLOATING POINT. Test of the pairwise relaxation of Conjecture 2 for d = 3 (lambda_3(4) = sin(pi/8)).

Facet planes {<x,u_i> = m_i}, i = 1..4, |u_i| = 1, of a tetrahedron with vertices in B^3. Put theta_i = arccos(m_i).
Any two facets share a vertex V (|V| <= 1); h(x) = arccos<V,x> is 1-Lipschitz on S^2 with h(u_i) = theta_i and
h(-u_j) = pi - theta_j, so for all i != j, with A_ij = angle(u_i, u_j):
    (P)   |theta_i - theta_j| <= A_ij   and   |theta_i + theta_j - pi| <= pi - A_ij.
(For d = 2 these are the constraints (V) of Proposition prop:three.) The RELAXED problem forgets the tetrahedron:
    F_S = inf over (u, theta) satisfying (P) of  max_{x in S^2} min_i |<x,u_i> - cos theta_i|
and F_B the same with x in B^3. F_S >= sin(pi/8) would be the statement a planar-style proof needs.
Feasible set is star-shaped: (P) is kept under theta - pi/2 -> lam (theta - pi/2), 0 <= lam <= 1; final points are
projected this way, so every reported value is at an exactly feasible (up to rounding) point.
Usage: python3 relaxed.py selftest | python3 relaxed.py search seeds0 nseeds workers maxiter
       python3 relaxed.py profile nseeds workers maxiter delta1 delta2 ...   (stability profile, sphere only:
       g(delta) = inf F over (P) with m_1 >= delta, i.e. some plane at distance >= delta from the centre)
"""
import sys, json, math, time, itertools
import numpy as np
from scipy.optimize import differential_evolution, minimize

S8 = math.sin(math.pi / 8)
_groups = []
for k in (1, 2, 3):
    idx, sg = [], []
    for A in itertools.combinations(range(4), k):
        for s in itertools.product([1.0, -1.0], repeat=k - 1):
            idx.append(A); sg.append((1.0,) + s)
    _groups.append((np.array(idx), np.array(sg)))
_sig_int = np.array([(1.0,) + s for s in itertools.product([1.0, -1.0], repeat=3)])

def value(U, m, sphere_only=True):
    """max over x in S^2 (or B^3) of min_i |<x,u_i> - m_i|, by KKT candidates (same scheme as rho_fast.rho)."""
    cands = []
    if not sphere_only:
        M = np.zeros((8, 4, 4)); rhs = _sig_int * m[None, :]
        M[:, :, :3] = _sig_int[:, :, None] * U[None, :, :]; M[:, :, 3] = -1.0
        ok = np.abs(np.linalg.det(M)) > 1e-12
        if ok.any():
            cands.append(np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0][:, :3])
    for idx, sg in _groups:
        UA = U[idx]; G = UA @ np.transpose(UA, (0, 2, 1))
        good = np.abs(np.linalg.det(G)) > 1e-12
        if not good.any(): continue
        UA, G, sgk, mA = UA[good], G[good], sg[good], m[idx[good]]
        a = np.linalg.solve(G, sgk[..., None])[..., 0]; b = np.linalg.solve(G, mA[..., None])[..., 0]
        Ga = np.einsum('bij,bj->bi', G, a); Gb = np.einsum('bij,bj->bi', G, b)
        qa = np.einsum('bi,bi->b', a, Ga); qb = np.einsum('bi,bi->b', a, Gb); qc = np.einsum('bi,bi->b', b, Gb) - 1.0
        disc = qb * qb - qa * qc; r = disc >= 0
        if not r.any(): continue
        sq = np.sqrt(disc[r])
        for sgn in (1.0, -1.0):
            t = (-qb[r] + sgn * sq) / qa[r]
            cands.append(np.einsum('bi,bij->bj', t[:, None] * a[r] + b[r], UA[r]))
    X = np.concatenate(cands, axis=0)
    X = X[np.einsum('bi,bi->b', X, X) <= 1 + 1e-10]
    return float(np.max(np.min(np.abs(X @ U.T - m[None, :]), axis=1)))

PAIRS = list(itertools.combinations(range(4), 2))
def violation(U, th):
    v = 0.0
    for i, j in PAIRS:
        A = math.acos(max(-1.0, min(1.0, float(U[i] @ U[j]))))
        v += max(0.0, abs(th[i] - th[j]) - A) + max(0.0, abs(th[i] + th[j] - math.pi) - (math.pi - A))
    return v

def project(U, th):
    """largest lam in [0,1] with theta = pi/2 + lam (th - pi/2) feasible (exact per-pair bound)."""
    a = np.asarray(th) - math.pi / 2; lam = 1.0
    for i, j in PAIRS:
        A = math.acos(max(-1.0, min(1.0, float(U[i] @ U[j]))))
        if abs(a[i] - a[j]) > 1e-300: lam = min(lam, A / abs(a[i] - a[j]))
        if abs(a[i] + a[j]) > 1e-300: lam = min(lam, (math.pi - A) / abs(a[i] + a[j]))
    return math.pi / 2 + lam * a * (1 - 1e-12), lam

def unpack(z):
    U = z[:12].reshape(4, 3); U = U / np.linalg.norm(U, axis=1)[:, None]
    th = math.pi / 2 + (math.pi / 2) * np.tanh(z[12:16])
    return U, th

def obj(z, sphere_only=True, pen=5.0):
    U, th = unpack(z)
    if np.min(np.linalg.norm(z[:12].reshape(4, 3), axis=1)) < 1e-6: return 10.0
    return value(U, np.cos(th), sphere_only) + pen * violation(U, th)

def final(z, sphere_only):
    U, th = unpack(z); th2, lam = project(U, th)
    return value(U, np.cos(th2), sphere_only), U, th2, lam

def selftest():
    sys.path.insert(0, '.'); from rho_fast import rho, facets
    rng = np.random.default_rng(0); worst = 0.0; maxviol = 0.0
    for _ in range(300):
        P = rng.normal(size=(4, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None] * rng.uniform(1, 3)
        U, m = facets(P)
        worst = max(worst, abs(value(U, m, False) - rho(P)), abs(value(U, m, True) - rho(P, sphere_only=True)))
        maxviol = max(maxviol, violation(U, np.arccos(np.clip(m, -1, 1))))
    print('max |value - rho_fast.rho| over 300 tetrahedra (ball and sphere):', worst)
    print('max violation of (P) by actual tetrahedra (should be 0):', maxviol)
    # central zones: four planes through a line, normals 45 deg apart -> sin(pi/8)
    ang = np.arange(4) * math.pi / 4; U = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1)
    print('central pencil, sphere / ball:', value(U, np.zeros(4)), value(U, np.zeros(4), False), ' sin(pi/8) =', S8)
    # "cylinder" family: same normals, all m_i = -sin a (feasible iff |a| <= pi/8)
    for a in (0.05, 0.1, 0.2, math.pi / 8):
        th = np.full(4, math.pi / 2 + a)
        print(f'cylinder a={a:.4f} viol={violation(U, th):.2e} sphere={value(U, np.cos(th)):.7f} ball={value(U, np.cos(th), False):.7f}')

def run(seed, sphere_only, maxiter):
    rng = np.random.default_rng(seed)
    bounds = [(-1, 1)] * 12 + [(-3, 3)] * 4
    res = differential_evolution(obj, bounds, args=(sphere_only,), seed=seed, maxiter=maxiter, popsize=20, tol=1e-10,
                                 polish=False, init='sobol')
    z = res.x
    for _ in range(3):
        z = minimize(obj, z + 1e-5 * rng.normal(size=16), args=(sphere_only,), method='Nelder-Mead',
                     options={'maxfev': 20000, 'xatol': 1e-12, 'fatol': 1e-14, 'adaptive': True}).x
    v, U, th, lam = final(z, sphere_only)
    return dict(seed=seed, sphere_only=sphere_only, value=v, lam=lam, U=U.tolist(), theta=th.tolist(),
                m=np.cos(th).tolist(), angles_deg=[math.degrees(math.acos(np.clip(U[i] @ U[j], -1, 1))) for i, j in PAIRS])

def unpack_p(z, delta):
    U = z[:12].reshape(4, 3); U = U / np.linalg.norm(U, axis=1)[:, None]
    th = math.pi / 2 + (math.pi / 2) * np.tanh(z[12:16])
    th[0] = math.acos(delta + (1 - delta) * (1 + math.tanh(z[12])) / 2)
    return U, th

def obj_p(z, delta, pen=5.0):
    if np.min(np.linalg.norm(z[:12].reshape(4, 3), axis=1)) < 1e-6: return 10.0
    U, th = unpack_p(z, delta)
    return value(U, np.cos(th)) + pen * violation(U, th)

def run_profile(delta, seed, maxiter):
    rng = np.random.default_rng(seed)
    bounds = [(-1, 1)] * 12 + [(-3, 3)] * 4
    res = differential_evolution(obj_p, bounds, args=(delta,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-10,
                                 polish=False, init='sobol')
    z = res.x
    for _ in range(3):
        z = minimize(obj_p, z + 1e-5 * rng.normal(size=16), args=(delta,), method='Nelder-Mead',
                     options={'maxfev': 20000, 'xatol': 1e-12, 'fatol': 1e-14, 'adaptive': True}).x
    U, th = unpack_p(z, delta); viol0 = violation(U, th)
    th2, lam = project(U, th); m = np.cos(th2)
    return dict(delta=delta, seed=seed, value=value(U, m), maxm=float(np.max(np.abs(m))), lam=lam, viol_before=viol0,
                U=U.tolist(), m=m.tolist(),
                angles_deg=[math.degrees(math.acos(np.clip(U[i] @ U[j], -1, 1))) for i, j in PAIRS])

if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        selftest()
    elif sys.argv[1] == 'profile':
        from multiprocessing import Pool
        ns, workers, maxiter = (int(a) for a in sys.argv[2:5]); deltas = [float(a) for a in sys.argv[5:]]
        t0 = time.time()
        with Pool(workers) as pool:
            out = pool.starmap(run_profile, [(dl, s, maxiter) for dl in deltas for s in range(ns)])
        for dl in deltas:
            rs = sorted([r for r in out if r['delta'] == dl], key=lambda r: r['value'])
            for r in rs:
                print(f"delta={dl:.3f} seed={r['seed']} F={r['value']:.7f} F-s8={r['value']-S8:+.7f} "
                      f"max|m|={r['maxm']:.4f} (F-s8)/max|m|={(r['value']-S8)/r['maxm']:.4f} lam={r['lam']:.6f} "
                      f"m={np.round(r['m'], 3).tolist()} angles={np.round(r['angles_deg'], 1).tolist()}", flush=True)
        print(f'runtime {time.time() - t0:.0f} s')
        json.dump(out, open('results_relaxed_profile.json', 'w'), indent=1)
    else:
        from multiprocessing import Pool
        s0, ns, workers, maxiter = (int(a) for a in sys.argv[2:6])
        jobs = [(s, so, maxiter) for so in (True, False) for s in range(s0, s0 + ns)]
        t0 = time.time()
        with Pool(workers) as pool:
            out = pool.starmap(run, jobs)
        for r in sorted(out, key=lambda r: (not r['sphere_only'], r['value'])):
            print(f"{'sphere' if r['sphere_only'] else 'ball  '} seed={r['seed']:3d} value={r['value']:.7f} "
                  f"ratio={r['value']/S8:.4f} lam={r['lam']:.4f} m={np.round(r['m'], 3).tolist()} "
                  f"angles={np.round(r['angles_deg'], 1).tolist()}", flush=True)
        print(f'runtime {time.time() - t0:.0f} s')
        json.dump(out, open(f'results_relaxed_seeds{s0}-{s0 + ns - 1}.json', 'w'), indent=1)
