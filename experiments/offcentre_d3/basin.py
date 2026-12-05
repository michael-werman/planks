#!/usr/bin/env python3
"""FLOATING POINT. Basin hopping (perturb + Nelder-Mead, accept if better) for min rho(P), P in B^3, |P| = n,
optionally constrained to be OFF-CENTRE: penalty 10*max(0, delta - max_H |m_H|), i.e. at least one spanned plane at
distance >= delta from the centre (as in ../simplex_d3/stability.py, profile (O)).
Starts: the best `top` configurations of the given multistart json files (or random if none / with 'random').
Usage: python3 -I basin.py n delta iters seed maxfev top json1 [json2 ...]
"""
import sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from rhoball import rho_planes, spanned

def to_ball(y):
    P = y.reshape(-1, 3); return P / np.maximum(1.0, np.linalg.norm(P, axis=1))[:, None]

def make_obj(n, delta):
    K = math.comb(n, 3)
    def f(y):
        U, m = spanned(to_ball(y))
        if len(U) == 0: return 1.0
        r = rho_planes(U, m)
        if delta > 0: r += 10 * max(0.0, delta - np.max(np.abs(m)))
        return r
    return f

if __name__ == '__main__':
    n = int(sys.argv[1]); delta = float(sys.argv[2]); iters, seed, maxfev, top = map(int, sys.argv[3:7]); files = sys.argv[7:]
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:], flush=True)
    K = math.comb(n, 3); bar = math.sin(math.pi / (2 * K)); f = make_obj(n, delta)
    rng = np.random.default_rng(seed)
    starts = []
    for fn in files:
        if fn == 'random':
            for _ in range(top):
                Y = rng.normal(size=(n, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]; starts.append(Y * rng.uniform(0, 1, (n, 1)) ** (1 / 3))
            continue
        R = json.load(open(fn))
        runs = R['runs'] if 'runs' in R else [dict(value=v['value'], P=v['points']) for v in R.values()]
        starts += [np.array(o['P']) for o in sorted(runs, key=lambda o: o['value'])[:top]]
    T0 = time.time(); results = []
    for i, P0 in enumerate(starts):
        y = P0.ravel().copy(); fy = f(y); f0 = fy
        for it in range(iters):
            sig = [0.01, 0.03, 0.1, 0.3][it % 4]
            z = y + sig * rng.normal(size=y.shape)
            r = minimize(f, z, method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-11, 'maxfev': maxfev, 'adaptive': True})
            if r.fun < fy: y, fy = r.x, r.fun
        P = to_ball(y); U, m = spanned(P)
        results.append(dict(start=i, initial=f0, value=fy, P=P.tolist(), max_offset=float(np.max(np.abs(m))),
                            offsets=sorted(np.abs(m).round(4).tolist()), norms=sorted(np.linalg.norm(P, axis=1).round(4).tolist())))
        print('start %d: %.6f -> %.6f (ratio to barrier %.4f)  max plane offset %.3f  norms %s  %.0f s'
              % (i, f0, fy, fy / bar, results[-1]['max_offset'], results[-1]['norms'], time.time() - T0), flush=True)
        json.dump(dict(argv=sys.argv[1:], barrier=bar, results=results),
                  open('basin_n%d_delta%s_seed%d.json' % (n, delta, seed), 'w'), indent=1)
    b = min(results, key=lambda o: o['value'])
    print('BEST %.6f  P = %s' % (b['value'], np.array2string(np.array(b['P']), precision=5).replace('\n', '')))
