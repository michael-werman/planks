#!/usr/bin/env python3
"""FLOATING POINT. Map simple witness rules over random tetrahedra (families.py).
Rules (each a LOWER bound for rho, as it is the value at specific points or Bang's lemma):
  bang   : 1/beta (Bang's lemma; not a witness point, but a proved bound)
  poles  : max(d(v), d(-v)), v = Bang direction
  anti   : best vertex antipode -p/|p|
  csvd   : best point on the great circle perpendicular to the least singular vector of the normal matrix
  cedge  : best point on the 6 great circles perpendicular to the edges
  cbv    : best point on great circles through the Bang direction v (scan of 36 circles)
  g2     : Lemma G (lem:caps) applies (slack >= 0, max|m| <= 3/5)
Usage: python3 explore1.py N seed"""
import sys, os, time, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tools import *
from families import sample, FAMS

def rules(P):
    U, m = facets(P)
    if U is None: return None
    out = {}
    out['rho'] = rho_planes(U, m, sphere_only=True)
    beta, v = bang_beta(U, True); out['bang'] = 1 / beta
    d = lambda x: float(np.min(np.abs(U @ x - m)))
    out['poles'] = max(d(v), d(-v))
    out['anti'] = max(d(-p / np.linalg.norm(p)) for p in P if np.linalg.norm(p) > 1e-9)
    n3 = np.linalg.svd(U)[2][-1]; out['csvd'] = circle_value(U, m, n3)
    out['cedge'] = max(circle_value(U, m, P[j] - P[i]) for i in range(4) for j in range(i + 1, 4))
    a = np.cross(v, [1, 0, 0] if abs(v[0]) < .9 else [0, 1, 0]); a /= np.linalg.norm(a); b = np.cross(v, a)
    out['cbv'] = max(circle_value(U, m, math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, math.pi, 36, endpoint=False))
    out['g2'] = g2_slack(U, m) if np.max(np.abs(m)) <= 0.6 else -1.0
    return out

if __name__ == '__main__':
    N = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); t0 = time.time()
    keys = ['bang', 'poles', 'anti', 'csvd', 'cedge', 'cbv']
    allrows = []
    for fam in FAMS:
        rows = []
        while len(rows) < N:
            r = rules(sample(rng, fam))
            if r is not None: rows.append(r)
        allrows += [(fam, r) for r in rows]
        rho = np.array([r['rho'] for r in rows])
        print(f'== {fam}: N={N}, min rho {rho.min():.4f}, median {np.median(rho):.4f}')
        for k in keys:
            x = np.array([r[k] for r in rows])
            print(f'   {k:6s}: >= s in {np.mean(x >= S):6.1%}; min {x.min():.4f}; min(rho - rule) {np.min(rho - x):.2e}')
        bang = np.array([r['bang'] for r in rows]); g2 = np.array([r['g2'] for r in rows])
        nb = bang < S
        print(f'   Bang fails in {nb.mean():.1%}; of these: g2 ok {np.mean(g2[nb] >= 0) if nb.any() else float("nan"):.1%}', end='')
        for k in ['poles', 'anti', 'csvd', 'cedge', 'cbv']:
            x = np.array([r[k] for r in rows])
            print(f', {k} ok {np.mean(x[nb] >= S) if nb.any() else float("nan"):.1%}', end='')
        cover = (bang >= S) | (g2 >= 0)
        for k in ['csvd', 'cedge', 'cbv']:
            x = np.array([r[k] for r in rows]); cover2 = cover | (x >= S)
            print(f'\n   bang|g2|{k}: uncovered {np.sum(~cover2)} (min rho there {rho[~cover2].min() if (~cover2).any() else float("nan"):.4f})', end='')
        print()
    print('time %.0f s' % (time.time() - t0))
