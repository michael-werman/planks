#!/usr/bin/env python3
"""FLOATING POINT. Is the extremal pencil a strict local minimiser of rho for d = 4?  (s = sin(pi/10))

mode thin  r_list seeds maxiter
    Simplices whose vertices are within r of a 2-flat E through 0:  p_k = (r e_k, y_k) in R^2 x R^2 (first factor =
    E-perp, which contains the pencil normals), max_k |e_k| = 1, |p_k| <= 1. Minimise rho over (e, y) (20 parameters;
    DE + Nelder-Mead; seed 0 starts from the moment-curve construction of Lemma B-moment with
    theta_k = (k - 1/2) pi/5). Reports (rho - s)/r: if it stays bounded below by D > 0 as r -> 0, then rho >= s + D r to
    first order near the pencil (strictness for simplices).
mode outside eta_list seeds maxiter kind
    kind = planes: 5 arbitrary hyperplanes (u_k, m_k), |m_k| <= 1; kind = simplex: facet hyperplanes of 5 points in B^4.
    Minimise rho (max over the BALL of min distance) subject to window distance >= eta (penalty; window distance from
    window_fast, an upper bound, so the constraint is weaker than the true one and the minimum found is <= the true
    constrained minimum, up to search failure). Final configurations are re-measured with the refined window distance.
    For kind = planes this measures F - s at window distance eta (strict local minimum in plane space iff > 0).
Usage: python3 -I -B simplex_local.py thin 0.1,0.05,0.02,0.01 4 300
       python3 -I -B simplex_local.py outside 0.02,0.05,0.1,0.14,0.2,0.3 4 300 planes
"""
import os, sys, math, time, json
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402
from scipy.optimize import differential_evolution, minimize  # noqa: E402

K = 5; d = 4; s = P.s_of(K)


def moment_start(r):
    th = (np.arange(1, K + 1) - 0.5) * np.pi / K
    x = -1 / np.tan(th)
    w = 1 / (1j - x)                                           # E-perp part, |w| = sin(theta) <= 1
    Y = np.stack([x, x ** 2], 1); Y /= 1.05 * np.linalg.norm(Y, axis=1).max()
    e = np.stack([w.real, w.imag], 1); e /= np.linalg.norm(e, axis=1).max()
    return np.concatenate([e.ravel(), Y.ravel()])


def thin_pts(z, r):
    e = z[:2 * K].reshape(K, 2); y = z[2 * K:].reshape(K, 2)
    ne = np.linalg.norm(e, axis=1).max()
    if ne < 1e-9:
        return None
    e = e / ne
    Pt = np.concatenate([r * e, y], 1)
    n = np.linalg.norm(Pt, axis=1)
    return Pt / np.maximum(1.0, n)[:, None]


def obj_thin(z, r):
    Pt = thin_pts(z, r)
    if Pt is None:
        return 10.0
    v = P.rho(Pt)
    return v if math.isfinite(v) else 10.0


def planes_from(z, kind):
    if kind == 'planes':
        U = z[:K * d].reshape(K, d); n = np.linalg.norm(U, axis=1)
        if n.min() < 1e-6:
            return None, None
        return U / n[:, None], np.clip(z[K * d:], -1, 1)
    Y = z.reshape(K, d); Y = Y / np.maximum(1.0, np.linalg.norm(Y, axis=1))[:, None]
    return P.facets(Y)


def obj_out(z, eta, kind):
    U, m = planes_from(z, kind)
    if U is None:
        return 10.0
    w = P.window_fast(U, m)
    v = P.rho_planes(U, m)
    return v + 10 * max(0.0, eta - w)


def run(args):
    mode = args[0]; t0 = time.time()
    if mode == 'thin':
        _, r, seed, maxiter = args
        bounds = [(-1, 1)] * (2 * K) + [(-1, 1)] * (2 * K)
        x0 = moment_start(r) if seed == 0 else None
        res = differential_evolution(obj_thin, bounds, args=(r,), seed=seed, maxiter=maxiter, popsize=15, tol=1e-12,
                                     polish=False, x0=x0, init='sobol' if seed % 2 else 'latinhypercube')
        z, f = res.x, res.fun
        for _ in range(4):
            r2 = minimize(obj_thin, z, args=(r,), method='Nelder-Mead',
                          options=dict(maxfev=20000, xatol=1e-12, fatol=1e-14, adaptive=True))
            if r2.fun < f - 1e-14:
                z, f = r2.x, r2.fun
            else:
                break
        Pt = thin_pts(z, r); U, m = P.facets(Pt)
        w, a, M, _ = P.window_dist(U, m, return_all=True)
        x0r = obj_thin(moment_start(r), r)
        return dict(mode=mode, r=r, seed=seed, rho=f, D=(f - s) / r, moment_rho=x0r, win=w, alpha=a, M=M,
                    pts=Pt.tolist(), secs=round(time.time() - t0, 1))
    _, eta, seed, maxiter, kind = args
    bounds = ([(-1, 1)] * (K * d) + ([(-1, 1)] * K if kind == 'planes' else []))
    res = differential_evolution(obj_out, bounds, args=(eta, kind), seed=seed, maxiter=maxiter, popsize=15,
                                 tol=1e-12, polish=False, init='sobol' if seed % 2 else 'latinhypercube')
    z, f = res.x, res.fun
    for _ in range(3):
        r2 = minimize(obj_out, z, args=(eta, kind), method='Nelder-Mead',
                      options=dict(maxfev=20000, xatol=1e-12, fatol=1e-14, adaptive=True))
        if r2.fun < f - 1e-14:
            z, f = r2.x, r2.fun
        else:
            break
    U, m = planes_from(z, kind)
    wf = P.window_fast(U, m); w, a, M, lab = P.window_dist(U, m, return_all=True)
    rh = P.rho_planes(U, m)
    C, T = P.caps(U, m, *lab)
    sv = np.linalg.svd(U, compute_uv=False)
    return dict(mode=mode, kind=kind, eta=eta, seed=seed, obj=f, rho=rh, win_fast=wf, win=w, alpha=a, M=M,
                pencil_slack=P.step2_pencil_slack(C, T), opt_slack=P.step2_opt_slack(C, T), sv=sv.tolist(),
                U=U.tolist(), m=m.tolist(), secs=round(time.time() - t0, 1))


if __name__ == '__main__':
    mode = sys.argv[1]; vals = [float(x) for x in sys.argv[2].split(',')]
    seeds = int(sys.argv[3]); maxiter = int(sys.argv[4])
    kind = sys.argv[5] if len(sys.argv) > 5 else None
    print('# FLOATING POINT. python3 -I -B simplex_local.py ' + ' '.join(sys.argv[1:]), flush=True)
    print('# d=4, s=sin(pi/10)=%.7f, r_5=%.6f' % (s, P.r_of(K)), flush=True)
    jobs = [(mode, v, sd, maxiter) + ((kind,) if mode == 'outside' else ()) for v in vals for sd in range(seeds)]
    out = []
    with Pool(4) as pool:
        for o in pool.imap_unordered(run, jobs):
            out.append(o)
            if mode == 'thin':
                print('r=%.4f seed=%d rho=%.7f (rho-s)/r=%.4f  [moment start rho=%.7f]  window=%.4f (alpha=%.4f M=%.4f) (%.0fs)'
                      % (o['r'], o['seed'], o['rho'], o['D'], o['moment_rho'], o['win'], o['alpha'], o['M'], o['secs']),
                      flush=True)
            else:
                print('eta=%.3f seed=%d rho=%.6f rho-s=%+.5f obj=%.6f win_fast=%.4f win=%.4f (alpha=%.4f M=%.4f) '
                      'pencil_slack=%+.4f opt_slack=%+.4f sv_min=%.3f (%.0fs)'
                      % (o['eta'], o['seed'], o['rho'], o['rho'] - s, o['obj'], o['win_fast'], o['win'], o['alpha'],
                         o['M'], o['pencil_slack'], o['opt_slack'], min(o['sv']), o['secs']), flush=True)
    tag = mode if mode == 'thin' else mode + '_' + kind
    json.dump(out, open('results_%s.json' % tag, 'w'), indent=1)
