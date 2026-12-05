#!/usr/bin/env python3
"""FLOATING POINT: structure of a configuration from a best*.json file: best conic through the points (smallest
singular vector of the [x^2,xy,y^2,x,y,1] matrix, relative residual), conic type (ellipse / hyperbola / parabola by
the sign of b^2-4ac), concyclicity, collinear triples, and the near-parallel pairs.
Usage: python3 -I analyze.py best6.json [...]"""
import sys, json, math, itertools
import numpy as np
for fn in sys.argv[1:]:
    r = json.load(open(fn)); P = np.array(r['points']); n = len(P)
    P = (P - P.mean(0)); P /= np.sqrt((P**2).sum(1).max())
    M = np.c_[P[:,0]**2, P[:,0]*P[:,1], P[:,1]**2, P[:,0], P[:,1], np.ones(n)]
    U, S, Vt = np.linalg.svd(M)
    c = Vt[-1]; a, b, cc = c[0], c[1], c[2]
    disc = b*b - 4*a*cc
    kind = 'ellipse' if disc < 0 else 'hyperbola'
    # eccentricity-like: ratio of eigenvalues of quadratic part
    ev = np.linalg.eigvalsh(np.array([[a, b/2], [b/2, cc]]))
    print(f"{fn}: n={n} KG/pi={r['KG_over_pi']:.9f}; singular values of conic matrix: {np.round(S,8).tolist()}")
    if n >= 6:
        print(f"   on a conic? smallest sv / largest = {S[-1]/S[0]:.3e}  (0 means conconic)")
    print(f"   best conic: {kind}, disc={disc:.4g}, quadratic eigenvalues {np.round(ev,5).tolist()} (ratio {ev[0]/ev[1]:.4g})")
    # circle fit residual
    Mc = np.c_[P[:,0]**2 + P[:,1]**2, P[:,0], P[:,1], np.ones(n)]
    Sc = np.linalg.svd(Mc, compute_uv=False)
    print(f"   concyclic? smallest sv / largest of circle matrix = {Sc[-1]/Sc[0]:.3e}")
    pairs = list(itertools.combinations(range(n), 2))
    ang = {p: math.atan2(*(P[p[1]]-P[p[0]])[::-1]) % math.pi for p in pairs}
    K = len(pairs)
    close = sorted(((abs((ang[p]-ang[q]+math.pi/2) % math.pi - math.pi/2))*K/math.pi, p, q) for p, q in itertools.combinations(pairs, 2))[:4]
    print("   closest direction pairs (units pi/K):", [(round(x,4), p, q) for x, p, q in close])
    hull_area = 0
    from scipy.spatial import ConvexHull
    h = ConvexHull(P); print(f"   convex hull vertices: {len(h.vertices)} of {n}")
