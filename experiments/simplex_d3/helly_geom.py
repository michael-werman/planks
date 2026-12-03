#!/usr/bin/env python3
"""FLOATING POINT screening (not a proof): geometric face-selection rules for GENUINE tetrahedra (vertices in B^3).
Each rule picks a point x0 in S^2 from the vertices P_1..P_4 and takes the face (sign pattern) containing x0;
the rule works if that face's four caps K(eps_i u_i, s + eps_i m_i) meet (margin wm >= 0).
  G1: centre of the largest empty cap for the radial directions P_l/|P_l|   (max_x min_l angle(x, P_l/|P_l|))
  G2: point of S^2 farthest from the tetrahedron (Euclidean distance to conv P)
  G3: antipode of the centroid direction, -g/|g|
  G4: point of S^2 farthest from the vertices, max_x min_l |x - P_l|
  G5: point of S^2 farthest from the six edge lines
Points are found on a Fibonacci grid (n = 4000), so x0 is approximate (face membership near a boundary may be off).
Usage: python3 helly_geom.py N seed"""
import sys, math, itertools, numpy as np
from helly_rules import faces, capmargin
from helly_structure import planes_from_points
s = math.sin(math.pi / 8)

def fib(n):
    i = np.arange(n) + 0.5; z = 1 - 2 * i / n; r = np.sqrt(1 - z * z); ph = math.pi * (1 + 5 ** 0.5) * i
    return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)
X = fib(4000)
_bary = np.random.default_rng(0).dirichlet(np.ones(4), 1500)

def points(P):
    D = P / np.linalg.norm(P, axis=1)[:, None]
    out = {'G1': X[np.argmax(np.min(np.arccos(np.clip(X @ D.T, -1, 1)), 1))]}
    S = np.vstack([_bary @ P, P]); d2 = (X * X).sum(1)[:, None] + (S * S).sum(1)[None] - 2 * X @ S.T
    out['G2'] = X[np.argmax(d2.min(1))]
    g = P.mean(0); out['G3'] = -g / np.linalg.norm(g) if np.linalg.norm(g) > 1e-12 else X[0]
    dv = np.min(((X[:, None, :] - P[None]) ** 2).sum(2), 1); out['G4'] = X[np.argmax(dv)]
    de = []
    for a, b in itertools.combinations(range(4), 2):
        d = P[b] - P[a]; d /= np.linalg.norm(d); W = X - P[a]; W = W - (W @ d)[:, None] * d; de.append((W * W).sum(1))
    out['G5'] = X[np.argmax(np.min(de, 0))]
    return out

def evaluate(P):
    U, m = planes_from_points(P); fs = faces(U, m); F = max(f['wm'] for f in fs); res = {'T': F}
    for k, x in points(P).items():
        e = np.sign(U @ x - m); C = e[:, None] * U; res[k] = capmargin(C, s + e * m)
    return res

def gen(rng, kind):
    P = rng.normal(size=(4, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    if kind == 'sphere': return P
    if kind == 'ball': return P * rng.uniform(0, 1, 4)[:, None] ** (1 / 3)
    return P * rng.uniform(0, 1, 4)[:, None] ** (1 / 3) * rng.uniform(0.02, 0.3)     # small, near-central

if __name__ == '__main__':
    N, seed = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed)
    for kind in ('sphere', 'ball', 'small'):
        rows = [evaluate(gen(rng, kind)) for _ in range(N)]
        T = np.array([r['T'] for r in rows])
        line = ', '.join(f'{k}: fails {sum(r[k] < -1e-12 for r in rows)}, worst {min(r[k] for r in rows):.4f}' for k in ('G1', 'G2', 'G3', 'G4', 'G5'))
        print(f'[{kind}] N={N} min F-s={T.min():.4f} | {line}', flush=True)
