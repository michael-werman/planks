#!/usr/bin/env python3
"""FLOATING POINT: K-norm covering radius of k lines through the centre of a symmetric polygon K, minimised over the
directions (the cluster limit for three points shrinking to the centre is k = 3 lines whose directions are those of a
triangle).  Usage: python3 central_lines_polygon.py body k"""
import sys, itertools, numpy as np
from scipy.optimize import minimize
from triangle_polygon import BODIES, lines_of_polygon

def phi(angles, V, E):
    fs = []
    for a in angles:
        u = np.array([np.cos(a), np.sin(a)]); fs.append(u / np.max(V @ u))
    Fa = np.array(fs)
    lines = [(f[0], f[1], 0.0) for f in fs]
    for i, j in itertools.combinations(range(len(fs)), 2):
        for s in (1, -1):
            g = fs[i] - s * fs[j]; lines.append((g[0], g[1], 0.0))
    lines += [tuple(e) for e in E]
    A = np.array(lines); pts = [v for v in V]
    for i, j in itertools.combinations(range(len(A)), 2):
        M = A[[i, j], :2]
        if abs(np.linalg.det(M)) < 1e-14: continue
        pts.append(np.linalg.solve(M, A[[i, j], 2]))
    X = np.array(pts); X = X[np.all(X @ E[:, :2].T <= E[:, 2] + 1e-12, axis=1)]
    return float(np.max(np.min(np.abs(X @ Fa.T), axis=1)))

if __name__ == '__main__':
    body, k = sys.argv[1], int(sys.argv[2]); V = BODIES[body]; E = lines_of_polygon(V)
    rng = np.random.default_rng(0); best = (9, None)
    for s in range(200):
        r = minimize(phi, rng.uniform(0, np.pi, k), args=(V, E), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxfev=4000))
        if r.fun < best[0]: best = (r.fun, np.sort(np.mod(r.x, np.pi)))
    print(body, 'k=%d' % k, 'min Phi = %.8f' % best[0], 'normal angles (deg):', np.round(np.degrees(best[1]), 4))
    print('equally spaced normals starting at 0:', phi(np.pi * np.arange(k) / k, V, E), ' starting at pi/(2k):', phi(np.pi * (np.arange(k) + .5) / k, V, E))
