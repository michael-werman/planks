#!/usr/bin/env python3
"""FLOATING POINT statistics of the replayed certificate leaves (leafmap.py output).
For each leaf: centre configuration (planes), cell size, rho at the centre (sphere and ball), and simple quantities.
Usage: python3 analyze_leaves.py leaves.npz [max_wit_sample]"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tools import *
from rules import SIG16

def st(a, b):
    d = 1 + a * a + b * b; return np.array([2 * a / d, 2 * b / d, (1 - a * a - b * b) / d])

def planes(c):
    U = np.array([[0, 0, 1.0], st(c[4], 0), st(c[5], c[6]), st(c[7], c[8])]); return U, c[:4].copy()

if __name__ == '__main__':
    D = np.load(sys.argv[1]); L = D['leaves']; nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    code = L[:, 0].astype(int); C = L[:, 1:10]; H = L[:, 10:19]
    names = {1: 'DOM', 2: 'ORD', 3: 'INF', 4: 'WIN', 5: 'WIT'}
    print('leaves:', {names[k]: int(np.sum(code == k)) for k in names})
    for k in (2, 3, 4, 5):
        sel = code == k
        if not sel.any(): continue
        mm = np.max(np.abs(C[sel, :4]), axis=1); hmax = np.max(H[sel], axis=1)
        print(f'{names[k]}: max|m| quantiles (10,50,90%) {np.round(np.quantile(mm, [.1, .5, .9]), 3)}; '
              f'log2 max half-width quantiles {np.round(np.quantile(np.log2(hmax), [.1, .5, .9]), 1)}; '
              f'fraction max|m| > 0.6: {np.mean(mm > 0.6):.3f}')
    # WIT leaves: margin and rules at the centre (random subsample)
    rng = np.random.default_rng(0)
    idx = np.where(code == 5)[0]; idx = rng.choice(idx, min(nmax, len(idx)), replace=False)
    rows = []
    for i in idx:
        U, m = planes(C[i])
        rs = rho_planes(U, m, sphere_only=True); rb = rho_planes(U, m)
        beta = bang_beta(U); W = SIG16 @ U; nr = np.linalg.norm(W, axis=1)
        bp = np.max(np.min(np.abs((W / nr[:, None]) @ U.T - m), axis=1))
        rows.append((rs, rb, 1 / beta, bp, np.max(np.abs(m)), np.max(H[i]), np.linalg.svd(U, compute_uv=False)[-1]))
    R = np.array(rows)
    print(f'WIT sample {len(R)}: rho_sphere - s quantiles (1,10,50,90%): {np.round(np.quantile(R[:,0]-S, [.01,.1,.5,.9]), 4)}')
    print(f'   rho_ball - rho_sphere > 1e-9 in {np.mean(R[:,1]-R[:,0] > 1e-9):.3f}')
    for lab, j in (('Bang 1/beta >= s', 2), ('sign-sum points >= s', 3)):
        print(f'   {lab}: {np.mean(R[:, j] >= S):.3f}')
    for t in (0.01, 0.02, 0.03, 0.05, 0.1):
        print(f'   fraction with rho_sphere - s < {t}: {np.mean(R[:,0] - S < t):.3f}')
    for mu in (0.3, 0.45, 0.6, 0.75):
        print(f'   fraction with max|m| >= {mu}: {np.mean(R[:,4] >= mu):.3f}')
    for sv in (0.05, 0.1, 0.2, 0.3):
        print(f'   fraction with smallest singular value of U < {sv} (normals near a plane): {np.mean(R[:,6] < sv):.3f}')
    # 2-d histogram margin vs max|m|
    print('   joint: rows max|m| bins [0,.2,.4,.6,.8,1], cols margin bins [0,.01,.02,.05,.1,inf]')
    mb = np.digitize(R[:, 4], [.2, .4, .6, .8]); gb = np.digitize(R[:, 0] - S, [.01, .02, .05, .1])
    tab = np.zeros((5, 5), int)
    for a, b in zip(mb, gb): tab[a, b] += 1
    print(tab)
    np.save(sys.argv[1].replace('.npz', '_witstats.npy'), R)
