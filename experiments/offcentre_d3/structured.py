#!/usr/bin/env python3
"""FLOATING POINT. Structured off-centre candidates in B^3 for n = 5, 6, with their free scale/shape parameters
optimised by multistart Nelder-Mead on the exact-KKT rho of rhoball.py. Points outside the ball are radially
projected onto the sphere (so every evaluated configuration lies in B^3).
Usage: python3 -I structured.py n starts seed
"""
import sys, os, math, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import minimize
from rhoball import rho

def into_ball(P):
    P = np.asarray(P, float)
    return P / np.maximum(1.0, np.linalg.norm(P, axis=1))[:, None]

def ring(k, a, z, phase=0.0):
    return [[a * math.cos(phase + 2 * math.pi * j / k), a * math.sin(phase + 2 * math.pi * j / k), z] for j in range(k)]

# each family: (name, n, number of params, builder(params) -> points, sampler(rng) -> initial params)
U = lambda rng, k: rng.uniform(-1, 1, k)
FAM = [
    # n = 5
    ('tri_bipyramid', 5, 4, lambda p: ring(3, p[0], p[1]) + [[0, 0, p[2]], [0, 0, p[3]]],
     lambda rng: np.r_[rng.uniform(0, 1), rng.uniform(-.5, .5), rng.uniform(0, 1), rng.uniform(-1, 0)]),
    ('tri_bipyramid_sym', 5, 2, lambda p: ring(3, p[0], 0) + [[0, 0, p[1]], [0, 0, -p[1]]],
     lambda rng: rng.uniform(0, 1, 2)),
    ('sq_pyramid', 5, 3, lambda p: ring(4, p[0], p[1]) + [[0, 0, p[2]]],
     lambda rng: np.r_[rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)]),
    ('rect_pyramid', 5, 4, lambda p: [[p[0], p[1], p[2]], [-p[0], p[1], p[2]], [-p[0], -p[1], p[2]], [p[0], -p[1], p[2]], [0, 0, p[3]]],
     lambda rng: np.r_[rng.uniform(0, .8, 2), rng.uniform(-1, 1, 2)]),
    ('two_planes_2+3', 5, 9, lambda p: [[p[0], p[1], p[8]], [p[2], p[3], p[8]], [p[4], p[5], -p[8]], [p[6], p[7], -p[8]], [-p[4]-p[6], -p[5]-p[7], -p[8]]],
     lambda rng: np.r_[rng.uniform(-.8, .8, 8), rng.uniform(0, 1)]),
    ('two_planes_1+4', 5, 10, lambda p: [[p[0], p[1], p[8]], [p[2], p[3], p[8]], [p[4], p[5], p[8]], [p[6], p[7], p[8]], [0, 0, p[9]]],
     lambda rng: np.r_[rng.uniform(-.8, .8, 8), rng.uniform(-1, 1, 2)]),
    # n = 6
    ('octahedron_reg', 6, 1, lambda p: [[p[0], 0, 0], [-p[0], 0, 0], [0, p[0], 0], [0, -p[0], 0], [0, 0, p[0]], [0, 0, -p[0]]],
     lambda rng: rng.uniform(0.05, 1, 1)),
    ('octahedron_axes', 6, 3, lambda p: [[p[0], 0, 0], [-p[0], 0, 0], [0, p[1], 0], [0, -p[1], 0], [0, 0, p[2]], [0, 0, -p[2]]],
     lambda rng: rng.uniform(0.05, 1, 3)),
    ('octahedron_offset', 6, 6, lambda p: [[p[0], 0, 0], [-p[1], 0, 0], [0, p[2], 0], [0, -p[3], 0], [0, 0, p[4]], [0, 0, -p[5]]],
     lambda rng: rng.uniform(0.05, 1, 6)),
    ('tri_prism', 6, 5, lambda p: ring(3, p[0], p[1]) + ring(3, p[2], p[3], p[4]),
     lambda rng: np.r_[rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(-1, 0), rng.uniform(0, 2 * math.pi / 3)]),
    ('pent_pyramid', 6, 3, lambda p: ring(5, p[0], p[1]) + [[0, 0, p[2]]],
     lambda rng: np.r_[rng.uniform(0, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)]),
    ('two_planes_3+3', 6, 13, lambda p: [[p[0], p[1], p[12]], [p[2], p[3], p[12]], [p[4], p[5], p[12]], [p[6], p[7], -p[12]], [p[8], p[9], -p[12]], [p[10], p[11], -p[12]]],
     lambda rng: np.r_[rng.uniform(-.8, .8, 12), rng.uniform(0, 1)]),
    ('two_planes_2+4', 6, 14, lambda p: [[p[0], p[1], p[12]], [p[2], p[3], p[12]], [p[4], p[5], p[13]], [p[6], p[7], p[13]], [p[8], p[9], p[13]], [p[10], p[11], p[13]]],
     lambda rng: np.r_[rng.uniform(-.8, .8, 12), rng.uniform(-1, 1, 2)]),
    ('two_planes_1+5', 6, 12, lambda p: [[p[0], p[1], p[10]], [p[2], p[3], p[10]], [p[4], p[5], p[10]], [p[6], p[7], p[10]], [p[8], p[9], p[10]], [0, 0, p[11]]],
     lambda rng: np.r_[rng.uniform(-.8, .8, 10), rng.uniform(-1, 1, 2)]),
]

def obj(p, build):
    return rho(into_ball(build(p)))

def run(n, starts, seed, maxfev):
    out = {}
    for name, nn, k, build, samp in FAM:
        if nn != n: continue
        rng = np.random.default_rng(seed); t0 = time.time()
        best = (9, None); vals = []
        for s in range(starts):
            x = samp(rng)
            for _ in range(2):
                r = minimize(obj, x, args=(build,), method='Nelder-Mead',
                             options={'xatol': 1e-9, 'fatol': 1e-11, 'maxfev': maxfev, 'adaptive': k > 4})
                x = r.x
            vals.append(r.fun)
            if r.fun < best[0]: best = (r.fun, r.x)
        P = into_ball(build(best[1]))
        out[name] = dict(value=best[0], params=list(best[1]), points=P.tolist(), all=sorted(vals))
        print('%-18s n=%d k=%2d best %.6f  (starts: %s)  %.0f s' % (name, n, k, best[0],
              ' '.join('%.4f' % v for v in sorted(vals)[:6]), time.time() - t0), flush=True)
        print('    points:', np.array2string(P, precision=4, suppress_small=True).replace('\n', ''), flush=True)
    return out

if __name__ == '__main__':
    n, starts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    maxfev = int(sys.argv[4]) if len(sys.argv) > 4 else 4000
    print('python', sys.version.split()[0], 'numpy', np.__version__, 'n =', n, 'starts =', starts, 'seed =', seed, 'maxfev =', maxfev)
    K = math.comb(n, 3)
    print('barrier sin(pi/(2K)) = %.6f' % math.sin(math.pi / (2 * K)))
    res = run(n, starts, seed, maxfev)
    json.dump(res, open('structured_n%d.json' % n, 'w'), indent=1)
