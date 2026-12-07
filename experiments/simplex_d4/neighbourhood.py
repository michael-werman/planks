#!/usr/bin/env python3
"""FLOATING POINT. How large a neighbourhood of the extremal pencil can be proved (d = 4, K = 5)?
Configurations: K hyperplanes in R^4 with |c_k - q_k| <= alpha (c_k = u_k, q_k the regular pencil in the e1,e2-plane;
the chord bound is imposed exactly via geodesic parametrisation) and |m_k| <= M, with M + alpha = r. Adversarial
minimisation (scipy differential_evolution, then Nelder-Mead polish) over the 21 parameters (3 tangent coordinates per
normal, 5 offsets, the split alpha = lam r) of:
  mode pencil : the Step-2 slack of the proposition's proof (pencil coefficients, all 10 windows x 3 middles)
                [its threshold is r_5 = 0.13820 by the proof; sanity check of the worst case];
  mode opt    : the optimal (G2') Step-2 slack, i.e. sup over gam, gam' >= 0, natural labelling, all windows
                [the ceiling of "Step 1 + Lemma" with the labelling of the proposition];
  mode bestwin: max over windows whose extreme caps meet (Phi >= 0) of the optimal Step-2 slack of that window
                [the ceiling of "Step 1 + Step 2" if the window could be chosen freely among meeting ones];
  mode v2all  : min over windows whose extreme caps meet of: min over the whole arc J_k and the middle caps j of
                <x,c_j> - t_j [great-circle Step 2, variant V2 of ../simplex_d3/NOTES.md; (G) implies it];
  mode v3all  : min over windows whose extreme caps meet of: min over middle caps j of <x,c_j> - t_j at the midpoint
                x of the arc J_k (geodesic c_k -> c_{k+K-1} inside both extreme caps) [a "specific point" Step 2,
                variant V3 of ../simplex_d3/NOTES.md; >= 0 for all windows would give a proof with Step 1];
  mode v3best : the same with max over meeting windows (per-configuration certificate);
  suffix alpha (e.g. optalpha): M = 0 (pure normal perturbations); suffix offset: alpha = 0 (pure offsets);
  mode true   : max_{x in S^3} min_k |<x,u_k> - m_k| - s for arbitrary hyperplanes (no simplex constraint)
                [the truth of the proposition's conclusion].
Usage: python3 -I -B neighbourhood.py mode r1,r2,... seeds maxiter
"""
import os, sys, math, time, json
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402
from scipy.optimize import differential_evolution, minimize  # noqa: E402

K = 5; d = 4; s = P.s_of(K)
Q = P.pencil_normals(K, d)
TB = []                                   # tangent bases at q_k (d x (d-1))
for k in range(K):
    M_ = np.linalg.svd(np.eye(d) - np.outer(Q[k], Q[k]))[0][:, :d - 1]
    TB.append(M_)
NAT = (tuple(range(K)), (1.0,) * K)


FIXLAM = None                             # set by modes ending in 'alpha' (M = 0) or 'offset' (alpha = 0)


def config(z, r):
    lam = 0.5 * (1 + math.tanh(z[-1])) if FIXLAM is None else FIXLAM
    alpha = lam * r; M = r - alpha
    phimax = 2 * math.asin(min(1.0, alpha / 2))
    U = np.empty((K, d))
    for k in range(K):
        w = TB[k] @ z[3 * k:3 * k + 3]; nw = np.linalg.norm(w)
        if nw < 1e-15:
            U[k] = Q[k]; continue
        phi = phimax * min(1.0, nw)
        U[k] = math.cos(phi) * Q[k] + math.sin(phi) * w / nw
    m = M * np.clip(z[3 * K:3 * K + K], -1, 1)
    return U, m, alpha, M


def bestwin_slack(C, T):
    """max over windows k whose extreme caps meet (Phi_{k+K-1} >= 0) of the optimal Step-2 slack of window k."""
    K2 = len(T); ph = P.Phi(C, T); best = -np.inf
    for k in range(K2):
        if ph[(k + K - 1) % K2] < 0:
            continue
        idx = np.array([[k, (k + K - 1) % K2, (k + i) % K2] for i in range(1, K - 1)])
        v = P.Vopt(T[idx[:, 0]], T[idx[:, 1]], C[idx[:, 0]], C[idx[:, 1]], C[idx[:, 2]]) - T[idx[:, 2]]
        best = max(best, float(np.min(v)))
    return best


def v3_slacks(C, T):
    """For each window k whose extreme caps meet: the arc J_k of the geodesic c_k -> c_{k+K-1} inside both extreme
    caps, its midpoint x_k, and min over the middle caps j of <x_k, c_j> - t_j. Returns the list of these slacks."""
    K2 = len(T); out = []
    R = np.arccos(np.clip(T, -1, 1))
    for k in range(K2):
        k2 = (k + K - 1) % K2
        D = P.ang(C[k], C[k2]); lo = max(0.0, D - R[k2]); hi = min(R[k], D)
        if lo > hi:
            continue
        tau = 0.5 * (lo + hi)
        w = C[k2] - (C[k] @ C[k2]) * C[k]; nw = np.linalg.norm(w)
        x = C[k] if nw < 1e-14 else math.cos(tau) * C[k] + math.sin(tau) * w / nw
        js = [(k + i) % K2 for i in range(1, K - 1)]
        out.append(min(float(x @ C[j] - T[j]) for j in js))
    return out


def v2_slacks(C, T):
    """For each window k whose extreme caps meet: min over the arc J_k (great circle c_k -> c_{k+K-1}, inside both
    extreme caps) and the middle caps j of <x, c_j> - t_j. On J_k, <x(tau), c_j> = A cos tau + B sin tau; its minimum
    over [lo, hi] is at an end or at an interior critical point (checked)."""
    K2 = len(T); out = []
    R = np.arccos(np.clip(T, -1, 1))
    for k in range(K2):
        k2 = (k + K - 1) % K2
        D = P.ang(C[k], C[k2]); lo = max(0.0, D - R[k2]); hi = min(R[k], D)
        if lo > hi:
            continue
        w = C[k2] - (C[k] @ C[k2]) * C[k]; nw = np.linalg.norm(w)
        w = w / nw if nw > 1e-14 else w
        best = math.inf
        for i in range(1, K - 1):
            j = (k + i) % K2
            A = float(C[k] @ C[j]); B = float(w @ C[j])
            taus = [lo, hi]
            tc = math.atan2(B, A) + math.pi                # minimiser of A cos + B sin (mod 2 pi)
            for sh in (-2 * math.pi, 0.0, 2 * math.pi):
                if lo <= tc + sh <= hi:
                    taus.append(tc + sh)
            best = min(best, min(A * math.cos(x) + B * math.sin(x) for x in taus) - T[j])
        out.append(best)
    return out


def objective(z, r, mode):
    U, m, _, _ = config(z, r)
    base = mode.replace('alpha', '').replace('offset', '')
    if base == 'true':
        return P.rho_planes(U, m, sphere_only=True) - s
    C, T = P.caps(U, m, *NAT)
    if base == 'pencil':
        return P.step2_pencil_slack(C, T)
    if base == 'bestwin':
        return bestwin_slack(C, T)
    if base in ('v2all', 'v2best'):
        v = v2_slacks(C, T)
        if not v:
            return -1.0
        return min(v) if base == 'v2all' else max(v)
    if base in ('v3all', 'v3best'):
        v = v3_slacks(C, T)
        if not v:
            return -1.0
        return min(v) if base == 'v3all' else max(v)
    return P.step2_opt_slack(C, T)


def run(args):
    mode, r, seed, maxiter = args
    t0 = time.time()
    bounds = [(-1.2, 1.2)] * (3 * K) + [(-1.0, 1.0)] * K + [(-3, 3)]
    res = differential_evolution(objective, bounds, args=(r, mode), seed=seed, maxiter=maxiter, popsize=15,
                                 tol=1e-12, polish=False, init='sobol' if seed % 2 else 'latinhypercube')
    z, f = res.x, res.fun
    for _ in range(3):
        r2 = minimize(objective, z, args=(r, mode), method='Nelder-Mead',
                      options=dict(maxfev=6000, xatol=1e-10, fatol=1e-13, adaptive=True))
        if r2.fun < f - 1e-13:
            z, f = r2.x, r2.fun
        else:
            break
    U, m, a, M = config(z, r)
    C, T = P.caps(U, m, *NAT)
    out = dict(mode=mode, r=r, seed=seed, value=float(f), alpha=a, M=M,
               maxPhi=float(P.Phi(C, T).max()), opt_slack=P.step2_opt_slack(C, T),
               pencil_slack=P.step2_pencil_slack(C, T), bestwin_slack=bestwin_slack(C, T),
               v3all=min(v3_slacks(C, T)), v3best=max(v3_slacks(C, T)),
               v2all=min(v2_slacks(C, T)), v2best=max(v2_slacks(C, T)),
               F_minus_s=P.rho_planes(U, m, sphere_only=True) - s,
               Fball_minus_s=P.rho_planes(U, m) - s,
               win=P.window_dist(U, m), U=U.tolist(), m=m.tolist(), secs=round(time.time() - t0, 1))
    return out


if __name__ == '__main__':
    mode = sys.argv[1]; rs = [float(x) for x in sys.argv[2].split(',')]
    if mode.endswith('alpha'):
        FIXLAM = 1.0
    elif mode.endswith('offset'):
        FIXLAM = 0.0
    seeds = int(sys.argv[3]); maxiter = int(sys.argv[4])
    print('# FLOATING POINT. python3 -I -B neighbourhood.py ' + ' '.join(sys.argv[1:]), flush=True)
    print('# d=4, s=%.6f, r_5=%.6f, mode=%s' % (s, P.r_of(K), mode), flush=True)
    jobs = [(mode, r, sd, maxiter) for r in rs for sd in range(seeds)]
    allres = []
    with Pool(4) as pool:
        for o in pool.imap_unordered(run, jobs):
            allres.append(o)
            print('r=%.3f seed=%d value=%+.5f  alpha=%.4f M=%.4f  maxPhi=%+.4f  pencil_slack=%+.4f opt_slack=%+.4f '
                  'F-s=%+.5f Fball-s=%+.5f  windist(fitted)=%.4f (%.0fs)' %
                  (o['r'], o['seed'], o['value'], o['alpha'], o['M'], o['maxPhi'], o['pencil_slack'], o['opt_slack'],
                   o['F_minus_s'], o['Fball_minus_s'], o['win'], o['secs']), flush=True)
    json.dump(allres, open('results_neigh_%s.json' % mode, 'w'), indent=1)
