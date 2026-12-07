#!/usr/bin/env python3
"""FLOATING POINT. Do the near-optimal d = 4 simplices of ../simplex_d3/results_d4_seeds0-39.json lie near the extremal
pencil, and inside the neighbourhood of the near-pencil proposition (window distance M + alpha <= r_5 = 0.13820)?
For each run: rho (recomputed), the window distance (Procrustes frame + Nelder-Mead polish: an UPPER bound for the
optimum, so "inside" is a valid conclusion and "outside" is only probable), alpha, M, the gaps of the projected normal
directions in the best-fit 2-plane, the largest distance of a vertex from the best 2-flat through 0 (the flat E
orthogonal to the fitted e1, e2), and the Step-2 slack of the proposition with the found labelling (pencil
coefficients; >= 0 means Lemma 2 applies to that configuration, in floating point).
The stored points are rounded to 6 digits; rho changes by up to ~3e-5 (thin simplices), and one stored configuration
(seed 30) is degenerate at that precision and is skipped.
Usage: python3 -I -B old_runs.py
"""
import os, sys, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pencil as P  # noqa: E402

K = 5; s = P.s_of(K); r5 = P.r_of(K)
BOXES = [(0.06, 0.10), (0.044, 0.15), (0.029, 0.20), (0.012, 0.25)]     # Corollary 3C of proof.md


def in3C(a, M):
    return M + a <= r5 or any(a <= a1 and M <= M1 for a1, M1 in BOXES)
res = json.load(open(os.path.join(P.HERE, '..', 'simplex_d3', 'results_d4_seeds0-39.json')))
res.sort(key=lambda r: r['rho'])
print('# FLOATING POINT. d=4, s = sin(pi/10) = %.6f, r_5 = %.6f' % (s, r5))
print('# seed  rho      rho-s    win=M+alpha alpha   M      inside  gaps(deg) of normals in the fitted plane      maxdist(v,E)  slack(pencil coeffs)  in Cor.3C')
for r in res:
    Pts = np.array(r['points'])
    smin = min(np.linalg.svd(np.delete(Pts, i, 0)[1:] - np.delete(Pts, i, 0)[0], compute_uv=False)[-1] for i in range(K))
    if smin < 1e-4:
        print('%5d  stored rho %.5f; the stored (6-digit) points are degenerate (all facets ill-conditioned, smallest '
              'singular value %.1e): rho recomputed = %.5f, NOT comparable; skipped' % (r['seed'], r['rho'], smin, P.rho(Pts)))
        continue
    U, m = P.facets(Pts)
    rh = P.rho(Pts)
    w, a, M, lab = P.window_dist(U, m, return_all=True)
    perm, sg = lab
    C = np.array([sg[k] * U[perm[k]] for k in range(K)])
    A = P.pencil_dirs(K)[:K]
    E = np.linalg.svd(C.T @ A, full_matrices=False)
    Ef = E[0] @ E[2]                                 # d x 2 frame (Procrustes)
    proj = C @ Ef
    angs = np.sort(np.degrees(np.arctan2(proj[:, 1], proj[:, 0])) % 180)
    gaps = np.diff(np.r_[angs, angs[0] + 180])
    # distance of vertices from the 2-flat E = (span e1,e2)^perp through 0  = |projection on span(e1,e2)|
    vd = np.linalg.norm(Pts @ Ef, axis=1).max()
    CC, TT = P.caps(U, m, perm, sg)
    sl = P.step2_pencil_slack(CC, TT)
    print('%5d  %.5f  %.5f  %.4f      %.4f  %.4f  %-6s  %s  %.3f  %+.4f   %s' % (
        r['seed'], rh, rh - s, w, a, M, 'yes' if w <= r5 else 'no', np.round(gaps, 1), vd, sl,
        'yes' if in3C(a, M) else 'no'))
