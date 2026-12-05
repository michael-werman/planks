#!/usr/bin/env python3
"""FLOATING POINT (except p_3(n), which is an exact integer brute force). Near-central reference values, d = 3.
 (1) p_3(n): largest N such that some n-subset of Z_N has every residue as a sum of 3 distinct elements
     (Construction Theorem: lambda_3(n) <= sin(pi/(2 p_3(n)))).
 (2) 'theta': Construction Theorem with free angles: minimise the largest gap G (mod pi) of the C(n,3) sums of three
     of theta_1..theta_n; value sin(G/2).
 (3) 'line': general line clusters p_k = t_k w + r e_k (w unit, e_k in w^perp = C), r -> 0. The plane through
     F = {a,b,c} tends to the plane containing w whose trace in C is spanned by the second divided difference
     z_F = sum_{a in F} e_a / prod_{b in F, b != a} (t_a - t_b); value sin(G/2), G the largest gap of arg z_F mod pi.
     Checked against rho of an actual configuration with small r (check_line()).
 (4) 'tiny': tiny clusters p_k = r q_k, r -> 0: the spanned planes tend to the central planes with the normals of the
     triples of Q; value = covering radius of these central planes = max over S^2 of min_F |<x,u_F>|.
Usage: python3 -I near_central.py n starts seed [tiny_starts] [tiny_maxfev]
"""
import sys, os, itertools, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from rhoball import rho_planes, spanned, rho

def p3(n):
    best = None
    for N in range(math.comb(n, 3), n - 1, -1):
        for S in itertools.combinations(range(1, N), n - 1):
            S = (0,) + S
            if len({(a + b + c) % N for a, b, c in itertools.combinations(S, 3)}) == N:
                return N, S
    return None

def gap_mod_pi(angles):
    a = np.sort(np.mod(angles, math.pi))
    g = np.diff(np.concatenate([a, [a[0] + math.pi]]))
    return float(g.max())

def theta_obj(th, n):
    T = [sum(th[list(F)]) for F in itertools.combinations(range(n), 3)]
    return gap_mod_pi(np.array(T))

def line_dirs(t, e):
    n = len(t); out = []
    for F in itertools.combinations(range(n), 3):
        z = 0j
        for a in F:
            den = 1.0
            for b in F:
                if b != a: den *= (t[a] - t[b])
            z += e[a] / den
        out.append(math.atan2(z.imag, z.real))
    return np.array(out)

def line_obj(x, n):
    t = x[:n]; e = x[n:2 * n] + 1j * x[2 * n:]
    if min(abs(t[i] - t[j]) for i in range(n) for j in range(i)) < 1e-6: return math.pi
    return gap_mod_pi(line_dirs(t, e))

def tiny_obj(x, n):
    Q = x.reshape(n, 3)
    U, m = spanned(Q, tol=1e-9)
    if len(U) < math.comb(n, 3): return 1.0
    return rho_planes(U, np.zeros(len(U)), sphere_only=True)

def check_line(t, e, r=1e-6):
    """rho of the actual configuration p_k = (r Re e_k, r Im e_k, t_k) (w = z-axis), scaled into the ball."""
    s = 1.0 / max(1e-9, max(math.sqrt(tk ** 2 + (r * abs(ek)) ** 2) for tk, ek in zip(t, e)))
    P = np.array([[r * ek.real, r * ek.imag, tk] for tk, ek in zip(t, e)]) * min(1.0, s)
    return rho(P)

def pencil_check(S, N, r=1e-5):
    """Construction Theorem pencil in the line-cluster model: theta_k = pi (b_k + 1/2)/N, t_k = x_k = -cot theta_k,
    e_k = 1/(i - x_k) (the paper's lifts, d = 3). Returns the largest gap/pi and rho of the actual configuration."""
    th = np.array([math.pi * (b + 0.5) / N for b in S])
    t = -1 / np.tan(th); e = 1 / (1j - t)
    G = gap_mod_pi(line_dirs(t, e))
    return G / math.pi, check_line(t / np.max(np.abs(t)), e, r)

def run(n, starts, seed, tiny_starts=None, tiny_maxfev=20000):
    tiny_starts = starts if tiny_starts is None else tiny_starts
    rng = np.random.default_rng(seed)
    res = {}
    t0 = time.time()
    # (2) theta
    best = (9, None)
    for s in range(starts):
        th = rng.uniform(0, math.pi, n)
        r = minimize(theta_obj, th, args=(n,), method='Nelder-Mead',
                     options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 20000, 'maxfev': 20000})
        if r.fun < best[0]: best = (r.fun, r.x)
    res['theta'] = dict(G_over_pi=best[0] / math.pi, value=math.sin(best[0] / 2), theta=list(best[1]))
    print('theta: G = %.6f pi, sin(G/2) = %.6f  (%.0f s)' % (best[0] / math.pi, math.sin(best[0] / 2), time.time() - t0), flush=True)
    # (3) line clusters
    best = (9, None)
    for s in range(starts):
        x = np.concatenate([np.sort(rng.uniform(-1, 1, n)), rng.normal(size=2 * n)])
        for _ in range(3):
            r = minimize(line_obj, x, args=(n,), method='Nelder-Mead',
                         options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 30000, 'maxfev': 30000, 'adaptive': True})
            x = r.x
        if r.fun < best[0]: best = (r.fun, r.x)
    x = best[1]; t = x[:n] / np.max(np.abs(x[:n])); e = (x[n:2 * n] + 1j * x[2 * n:])
    e = e / np.max(np.abs(e))
    chk = check_line(t, e)
    res['line'] = dict(G_over_pi=best[0] / math.pi, value=math.sin(best[0] / 2), t=list(t),
                       e_re=list(e.real), e_im=list(e.imag), rho_actual_r1em6=chk)
    print('line: G = %.6f pi, sin(G/2) = %.6f; rho of actual config with r = 1e-6: %.6f  (%.0f s)'
          % (best[0] / math.pi, math.sin(best[0] / 2), chk, time.time() - t0), flush=True)
    # (4) tiny clusters
    best = (9, None)
    for s in range(tiny_starts):
        x = rng.normal(size=3 * n)
        for _ in range(3):
            r = minimize(tiny_obj, x, args=(n,), method='Nelder-Mead',
                         options={'xatol': 1e-9, 'fatol': 1e-11, 'maxiter': tiny_maxfev, 'maxfev': tiny_maxfev, 'adaptive': True})
            x = r.x
        if r.fun < best[0]: best = (r.fun, r.x)
        print('  tiny start %d: %.6f (best %.6f)' % (s, r.fun, best[0]), flush=True)
    Q = best[1].reshape(n, 3); Q = Q - Q.mean(0); Q /= np.linalg.norm(Q, axis=1).max()
    chk = rho(1e-6 * Q)
    res['tiny'] = dict(value=best[0], Q=Q.tolist(), rho_actual_scale1em6=chk)
    print('tiny: value = %.6f; rho of actual config scaled by 1e-6: %.6f  (%.0f s)' % (best[0], chk, time.time() - t0), flush=True)
    return res

if __name__ == '__main__':
    n, starts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    tiny_starts = int(sys.argv[4]) if len(sys.argv) > 4 else None
    tiny_maxfev = int(sys.argv[5]) if len(sys.argv) > 5 else 20000
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:])
    K = math.comb(n, 3)
    N, S = p3(n)
    print('K = %d, barrier sin(pi/2K) = %.6f; p_3(%d) = %d (basis %s), sin(pi/(2 p_3)) = %.6f'
          % (K, math.sin(math.pi / (2 * K)), n, N, S, math.sin(math.pi / (2 * N))), flush=True)
    g, rr = pencil_check(S, N)
    print('pencil check (paper lifts, line-cluster model): largest gap = %.6f pi (pi/p_3 = %.6f pi); rho of actual config, r = 1e-5: %.6f'
          % (g, 1 / N, rr), flush=True)
    res = run(n, starts, seed, tiny_starts, tiny_maxfev)
    res['pencil_check'] = dict(gap_over_pi=g, rho_actual=rr)
    res.update(n=n, K=K, barrier=math.sin(math.pi / (2 * K)), p3=N, p3_basis=S, pencil=math.sin(math.pi / (2 * N)))
    json.dump(res, open('near_central_n%d.json' % n, 'w'), indent=1)
