#!/usr/bin/env python3
"""FLOATING POINT. Multistart local search for min rho(P) over n-point sets P in B^3 (rho exact-KKT, rhoball.py).
Parametrisation: point = y if |y| <= 1 else y/|y| (y in R^3). Nelder-Mead (adaptive), restarted `rounds` times.
Start types (cycled): 0 uniform in the ball; 1 on/near the sphere; 2 a small cluster (radius 0.05-0.3) at a random
point of the ball; 3 the best structured configuration of structured_n<n>.json plus noise 0.05 (if available);
4 near a random line through 0 (points spread along it, offsets 0.05).
Usage: python3 -I multistart.py n starts seed maxfev rounds [time_limit_s]
"""
import sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from rhoball import rho, spanned

def to_ball(y):
    P = y.reshape(-1, 3)
    return P / np.maximum(1.0, np.linalg.norm(P, axis=1))[:, None]

def f(y):
    return rho(to_ball(y))

def start(typ, n, rng, struct):
    if typ == 0:
        Y = rng.normal(size=(n, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]; return (Y * rng.uniform(0, 1, (n, 1)) ** (1 / 3)).ravel()
    if typ == 1:
        Y = rng.normal(size=(n, 3)); Y /= np.linalg.norm(Y, axis=1)[:, None]; return (Y * rng.uniform(0.85, 1.05, (n, 1))).ravel()
    if typ == 2:
        c = rng.normal(size=3); c *= rng.uniform(0, 0.8) / np.linalg.norm(c)
        return (c + rng.uniform(0.05, 0.3) * rng.normal(size=(n, 3))).ravel()
    if typ == 3 and struct is not None:
        return (struct[rng.integers(len(struct))] + 0.05 * rng.normal(size=(n, 3))).ravel()
    w = rng.normal(size=3); w /= np.linalg.norm(w)
    return (np.outer(rng.uniform(-1, 1, n), w) + 0.05 * rng.normal(size=(n, 3))).ravel()

def invariants(P):
    U, m = spanned(P)
    r, x = __import__('rhoball').rho_planes(U, m, return_x=True)
    A = []
    import itertools
    for F in itertools.combinations(range(len(P)), 3):
        A.append(0.5 * np.linalg.norm(np.cross(P[F[1]] - P[F[0]], P[F[2]] - P[F[0]])))
    return dict(norms=sorted(np.linalg.norm(P, axis=1).round(4).tolist()), plane_offsets=sorted(np.abs(m).round(4).tolist()),
                min_triangle_area=float(min(A)), diameter=float(max(np.linalg.norm(P[i] - P[j]) for i in range(len(P)) for j in range(i))),
                maximiser=x.round(5).tolist(), maximiser_norm=float(np.linalg.norm(x)))

if __name__ == '__main__':
    n, starts, seed, maxfev, rounds = map(int, sys.argv[1:6])
    tlim = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'argv', sys.argv[1:], flush=True)
    K = math.comb(n, 3); bar = math.sin(math.pi / (2 * K))
    print('K = %d, barrier sin(pi/(2K)) = %.6f' % (K, bar), flush=True)
    struct = None
    try:
        S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'structured_n%d.json' % n)))
        struct = [np.array(v['points']) for k, v in sorted(S.items(), key=lambda kv: kv[1]['value'])[:3]]
    except FileNotFoundError:
        pass
    rng = np.random.default_rng(seed); T0 = time.time(); out = []
    for s in range(starts):
        if time.time() - T0 > tlim: print('time limit reached'); break
        typ = s % 5
        if typ == 3 and struct is None: typ = 0
        y = start(typ, n, rng, struct); t0 = time.time()
        for _ in range(rounds):
            r = minimize(f, y, method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-11, 'maxfev': maxfev, 'adaptive': True})
            y = r.x
        P = to_ball(y)
        out.append(dict(start=s, type=typ, value=float(r.fun), P=P.tolist(), **invariants(P)))
        best = min(o['value'] for o in out)
        print('start %3d type %d: rho = %.6f (ratio to barrier %.4f)  best %.6f  maxnorm %.3f  offsets %s  minarea %.1e  %.0f s'
              % (s, typ, r.fun, r.fun / bar, best, max(out[-1]['norms']),
                 ' '.join('%.3f' % v for v in out[-1]['plane_offsets'][:4]) + ' .. %.3f' % out[-1]['plane_offsets'][-1],
                 out[-1]['min_triangle_area'], time.time() - t0), flush=True)
        json.dump(dict(n=n, K=K, barrier=bar, argv=sys.argv[1:], runs=out),
                  open('multistart_n%d_seed%d.json' % (n, seed), 'w'), indent=1)
    out.sort(key=lambda o: o['value'])
    print('BEST: %.6f  P = %s' % (out[0]['value'], np.array2string(np.array(out[0]['P']), precision=5).replace('\n', '')))
    print('total %.0f s' % (time.time() - T0))
