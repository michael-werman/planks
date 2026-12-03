#!/usr/bin/env python3
"""FLOATING POINT. Which labeling/window rule could replace Step 2 of the window lemma (local_lemma.md) globally?
For four planes (u_i, m_i) and a labeling (cyclic order of the planes + signs), c_k = eps_k u_{i(k)}, c_{k+4} = -c_k,
caps K_k = {<x,c_k> >= s + eps_k m_{i(k)}}, Phi_j = l_j - rho_j - rho_{j+5} (Step 1). The window W_j = (K_{j+5}, K_{j+6},
K_{j+7}, K_{j+8}) has a common point iff wmargin(W_j) = max_{x in S^2} min_{caps} (<x,c> - t) >= 0.
Rules tested (each returns the best window margin it can certify):
  A: labeling minimising the tour length L = sum_j l_j; window j = argmax Phi_j;
  B: labeling minimising L; best window among j with Phi_j >= 0;
  C: best over all labelings of the window j = argmax Phi_j;
  T: truth, F - s (F = max_x min_i dist(x, H_i)).
Usage: python3 global_window.py random N Mmax seed | python3 global_window.py adversarial rule Mmax nseeds maxiter
"""
import sys, math, itertools, numpy as np
from scipy.optimize import differential_evolution, minimize
import relaxed as R
s = R.S8

def wmargin(C, t):
    """max over x in S^2 of min_k (<x,C_k> - t_k), C: (4,3) unit, by KKT candidates (active sets of size 1, 2, 3)."""
    X = [C[k] for k in range(4)]
    for a, b in itertools.combinations(range(4), 2):         # x in span(C_a, C_b), equal margins
        A = np.stack([C[a], C[b]]); G = A @ A.T
        if abs(np.linalg.det(G)) < 1e-14: continue
        # x = A^T y, <x,C_a> - t_a = <x,C_b> - t_b = lam: G y = lam*1 + t_ab  -> y = lam*p + q, |x|^2 = 1
        p = np.linalg.solve(G, np.ones(2)); q = np.linalg.solve(G, np.array([t[a], t[b]]))
        qa, qb, qc = p @ G @ p, p @ G @ q, q @ G @ q - 1
        disc = qb * qb - qa * qc
        if disc < 0: continue
        for sg in (1, -1):
            lam = (-qb + sg * math.sqrt(disc)) / qa; X.append(A.T @ (lam * p + q))
    for tri in itertools.combinations(range(4), 3):
        A = C[list(tri)]
        if abs(np.linalg.det(A)) < 1e-12: continue
        x0 = np.linalg.solve(A, t[list(tri)]); x1 = np.linalg.solve(A, np.ones(3))   # x = x0 + lam x1
        qa, qb, qc = x1 @ x1, x0 @ x1, x0 @ x0 - 1
        disc = qb * qb - qa * qc
        if disc < 0: continue
        for sg in (1, -1):
            lam = (-qb + sg * math.sqrt(disc)) / qa; X.append(x0 + lam * x1)
    X = np.array(X); X /= np.linalg.norm(X, axis=1)[:, None]
    return float(np.max(np.min(X @ C.T - t[None, :], axis=1)))

LABELINGS = [(perm, sg) for perm in itertools.permutations([1, 2, 3]) for sg in itertools.product([1, -1], repeat=3)]

def setup(U, m, perm, sg):
    order = (0,) + perm; eps = (1,) + sg
    c = np.array([eps[k % 4] * U[order[k % 4]] * (1 if k < 4 else -1) for k in range(8)])
    t = np.array([s + eps[k % 4] * (1 if k < 4 else -1) * m[order[k % 4]] for k in range(8)])
    l = np.array([math.acos(np.clip(c[j] @ c[(j + 1) % 8], -1, 1)) for j in range(8)])
    rho = np.arcsin(t)
    Phi = np.array([l[j] - rho[j] - rho[(j + 5) % 8] for j in range(8)])
    return c, t, l, Phi

def window(c, t, j):
    idx = [(j + 5 + i) % 8 for i in range(4)]
    return wmargin(c[idx], t[idx])

def rules(U, m):
    best_L = None; C_val = -math.inf
    for perm, sg in LABELINGS:
        c, t, l, Phi = setup(U, m, perm, sg)
        L = l.sum()
        if best_L is None or L < best_L[0] - 1e-12: best_L = (L, c, t, l, Phi)
        C_val = max(C_val, window(c, t, int(np.argmax(Phi))))
    L, c, t, l, Phi = best_L
    A_val = window(c, t, int(np.argmax(Phi)))
    B_val = max([window(c, t, j) for j in range(8) if Phi[j] >= 0] or [-math.inf])
    T_val = R.value(U, m) - s
    return dict(A=A_val, B=B_val, C=C_val, T=T_val)

def rand_config(rng, Mmax):
    U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    return U, rng.uniform(-Mmax, Mmax, 4)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'random':
        N, Mmax, seed = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); rng = np.random.default_rng(seed)
        fails = {k: 0 for k in 'ABC'}; worst = {k: math.inf for k in 'ABCT'}
        for _ in range(N):
            U, m = rand_config(rng, Mmax); r = rules(U, m)
            for k in 'ABC':
                fails[k] += r[k] < -1e-12
            for k in 'ABCT': worst[k] = min(worst[k], r[k])
        print(f'random N={N} Mmax={Mmax}: failures A={fails["A"]} B={fails["B"]} C={fails["C"]}; '
              f'worst margins A={worst["A"]:.4f} B={worst["B"]:.4f} C={worst["C"]:.4f} truth F-s={worst["T"]:.4f}', flush=True)
    else:
        rule, Mmax, ns, maxiter = sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        def obj(z):
            U = z[:12].reshape(4, 3); nu = np.linalg.norm(U, axis=1)
            if nu.min() < 1e-6: return 10.0
            return rules(U / nu[:, None], Mmax * np.tanh(z[12:]))[rule]
        for seed in range(ns):
            res = differential_evolution(obj, [(-1, 1)] * 12 + [(-2, 2)] * 4, seed=seed, maxiter=maxiter, popsize=10,
                                         polish=False, tol=1e-9)
            z = res.x; U = z[:12].reshape(4, 3); U /= np.linalg.norm(U, axis=1)[:, None]; m = Mmax * np.tanh(z[12:])
            r = rules(U, m)
            G = U @ U.T; ang = [round(math.degrees(math.acos(np.clip(abs(G[i, j]), 0, 1))), 1) for i, j in R.PAIRS]
            print(f'adversarial rule {rule} Mmax={Mmax} seed={seed}: min={res.fun:.5f}  all rules {dict((k, round(v, 5)) for k, v in r.items())}'
                  f'  m={np.round(m, 3).tolist()}  line angles={ang}', flush=True)
