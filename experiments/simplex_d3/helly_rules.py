#!/usr/bin/env python3
"""FLOATING POINT experiment (not a proof): Helly reduction of the relaxation (R), which face to choose?
Four planes (u_i, m_i) satisfying (P). A face = sign pattern eps in {+-1}^4: caps K_i = {<x,eps_i u_i> >= t_i},
t_i = s + eps_i m_i. Face margin wm(eps) = max_x min_i (<x,c_i> - t_i); F - s = max_eps wm(eps).
Helly (helly_check.py): if all t_i > 0 and the centres are not positively dependent, wm >= 0 iff every triple
margin tau_T >= 0 (T = the face with plane i dropped). Pair margin pi_ab = r_a + r_b - angle(c_a, c_b),
r = pi/2 - arcsin t (>= 0 iff the two caps meet).
Selection rules (each picks one admissible face from data; does the picked face have wm >= 0?):
  R1 max sum_T tau_T     R2 max min_ab pi_ab     R3 max sum_ab pi_ab     R4 max min_T tau_T (Helly oracle)
  R5 centre face eps_i = -sign(m_i)   R6 max sum_i t_i^-1 ... (not used)
Modes: python3 helly_rules.py screen N Mmax seed      (random (P)-feasible configs, plus saved adversarial ones)
       python3 helly_rules.py adversarial RULE Mmax seed maxiter   (minimise wm of the RULE face over (P))"""
import sys, glob, json, math, itertools, numpy as np
from scipy.optimize import differential_evolution
import relaxed as R
s = R.S8
EPS = [np.array(e) for e in itertools.product([1, -1], repeat=4)]

def capmargin(C, t):
    """max over x in S^2 of min_a (<x,C_a> - t_a), k = len(C) caps, KKT candidates."""
    k = len(C); X = [C[a] for a in range(k)]
    for a, b in itertools.combinations(range(k), 2):
        A = np.stack([C[a], C[b]]); G = A @ A.T
        if abs(np.linalg.det(G)) < 1e-14: continue
        p = np.linalg.solve(G, np.ones(2)); q = np.linalg.solve(G, np.array([t[a], t[b]]))
        qa, qb, qc = p @ G @ p, p @ G @ q, q @ G @ q - 1; disc = qb * qb - qa * qc
        if disc < 0: continue
        for sg in (1, -1): X.append(A.T @ ((-qb + sg * math.sqrt(disc)) / qa * p + q))
    for tri in itertools.combinations(range(k), 3):
        A = C[list(tri)]
        if abs(np.linalg.det(A)) < 1e-12: continue
        x0 = np.linalg.solve(A, t[list(tri)]); x1 = np.linalg.solve(A, np.ones(3))
        qa, qb, qc = x1 @ x1, x0 @ x1, x0 @ x0 - 1; disc = qb * qb - qa * qc
        if disc < 0: continue
        for sg in (1, -1): X.append(x0 + (-qb + sg * math.sqrt(disc)) / qa * x1)
    X = np.array(X); X /= np.linalg.norm(X, axis=1)[:, None]
    return float(np.max(np.min(X @ C.T - t[None, :], axis=1)))

def pos_dependent(C):
    a = np.linalg.svd(C.T)[2][-1]
    return bool(np.all(a > 1e-12) or np.all(a < -1e-12))

def faces(U, m):
    out = []
    for e in EPS:
        C = e[:, None] * U; t = s + e * m
        if pos_dependent(C): continue
        tau = [capmargin(C[[j for j in range(4) if j != i]], t[[j for j in range(4) if j != i]]) for i in range(4)]
        r = math.pi / 2 - np.arcsin(np.clip(t, -1, 1))
        pi_ = [r[a] + r[b] - math.acos(np.clip(C[a] @ C[b], -1, 1)) for a, b in R.PAIRS]
        out.append(dict(e=e, wm=capmargin(C, t), tau=np.array(tau), pi=np.array(pi_), tpos=bool(np.all(t > 0))))
    return out

RULES = {'R1': lambda f: f['tau'].sum(), 'R2': lambda f: f['pi'].min(), 'R3': lambda f: f['pi'].sum(),
         'R4': lambda f: f['tau'].min()}

def pick(fs, rule, m):
    if rule == 'R5':
        e = np.where(m > 0, -1, 1)
        for f in fs:
            if np.all(f['e'] == e): return f
        return None
    return max(fs, key=RULES[rule])

def rand_P(rng, Mmax):
    U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    th, lam = R.project(U, np.arccos(rng.uniform(-Mmax, Mmax, 4)))
    return U, np.cos(th)

def analyse(U, m):
    fs = faces(U, m); best = max(fs, key=lambda f: f['wm'])
    res = {rule: (pick(fs, rule, m) or {'wm': -math.inf})['wm'] for rule in ['R1', 'R2', 'R3', 'R4', 'R5']}
    res['T'] = best['wm']; res['ngood'] = sum(f['wm'] >= 0 for f in fs)
    res['bind'] = int(np.argmin(best['tau'])); res['tau_min_best'] = float(best['tau'].min())
    res['best_tpos'] = best['tpos']
    # in the best face: is the binding triple the one dropping the plane farthest from the centre?
    res['bind_is_farthest_dropped'] = res['bind'] == int(np.argmax(np.abs(m)))
    return res

def screen(N, Mmax, seed):
    rng = np.random.default_rng(seed); rows = []
    for _ in range(N): rows.append(analyse(*rand_P(rng, Mmax)))
    for f in sorted(glob.glob('g*adv_*.json')):
        d = json.load(open(f)); rows.append(analyse(np.array(d['U']), np.array(d['m'])))
    nsaved = len(rows) - N
    print(f'screen N={N} random (P)-feasible, Mmax={Mmax}, seed={seed}, + {nsaved} saved adversarial configs')
    for part, rr in (('random', rows[:N]), ('saved adversarial', rows[N:])):
        if not rr: continue
        T = np.array([r['T'] for r in rr])
        print(f'  [{part}] n={len(rr)}  min F-s={T.min():.4f}  faces with wm>=0 per config: min {min(r["ngood"] for r in rr)}, '
              f'median {int(np.median([r["ngood"] for r in rr]))}')
        for rule in ['R1', 'R2', 'R3', 'R4', 'R5']:
            v = np.array([r[rule] for r in rr])
            print(f'    {rule}: fails {int(np.sum(v < -1e-12))}/{len(rr)}, worst wm {v.min():.4f}')
        print(f'    best face has all t>0 in {sum(r["best_tpos"] for r in rr)}/{len(rr)}; '
              f'binding triple = drop plane farthest from centre in {sum(r["bind_is_farthest_dropped"] for r in rr)}/{len(rr)}; '
              f'median tau_min/(F-s) = {np.median([r["tau_min_best"] / r["T"] for r in rr if r["T"] > 1e-9]):.3f}')

def adversarial(rule, Mmax, seed, maxiter):
    def obj(z):
        U = z[:12].reshape(4, 3); nu = np.linalg.norm(U, axis=1)
        if nu.min() < 1e-6: return 10.0
        U = U / nu[:, None]; th, lam = R.project(U, np.arccos(Mmax * np.tanh(z[12:])))
        m = np.cos(th); fs = faces(U, m); f = pick(fs, rule, m)
        return f['wm'] if f is not None else 10.0
    res = differential_evolution(obj, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=10, polish=False, tol=1e-10)
    z = res.x; U = z[:12].reshape(4, 3); U /= np.linalg.norm(U, axis=1)[:, None]
    m = np.cos(R.project(U, np.arccos(Mmax * np.tanh(z[12:])))[0]); a = analyse(U, m)
    print(f'adversarial {rule} Mmax={Mmax} seed={seed}: min wm of picked face {res.fun:.5f}; F-s={a["T"]:.5f}; '
          f'all rules {dict((k, round(a[k], 5)) for k in ["R1","R2","R3","R4","R5"])}; m={np.round(m, 4).tolist()}', flush=True)
    json.dump(dict(rule=rule, Mmax=Mmax, seed=seed, value=res.fun, U=U.tolist(), m=m.tolist()),
              open(f'hadv_{rule}_M{Mmax}_s{seed}.json', 'w'))

if __name__ == '__main__':
    if sys.argv[1] == 'screen': screen(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]))
    else: adversarial(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
