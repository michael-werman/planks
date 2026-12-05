#!/usr/bin/env python3
"""FLOATING POINT: start from the best (n-1)-point set of a JSON file, add one point (random position, or the
centroid / a random point on the circle through three random points), optimise with the SLP of gap_opt.py, and
basin-hop around the best found.
Usage: python3 -I grow.py best_{n-1}.json tries hops seed out.json"""
import sys, os, json, math, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import gap_opt as G
src, tries, hops, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = np.random.default_rng(seed)
P0 = G.normalise(np.array(json.load(open(src))['points']))
n = len(P0) + 1; K = n*(n-1)//2
pairs = np.array(list(itertools.combinations(range(n), 2)))
best, bP = 9.0, None
for t in range(tries):
    x = rng.normal(size=2) * rng.uniform(0.2, 2.0)
    P = np.vstack([P0, x])
    P, v = G.slp(P, pairs); P, v = G.slp(P, pairs, iters=200, r0=1e-3)
    if v < best - 1e-13:
        best, bP = v, P; print(f"  try {t}: {K*v/math.pi:.9f}", flush=True)
for h in range(hops):
    Q = bP + rng.normal(scale=10**rng.uniform(-3.5, -0.7), size=bP.shape)
    Q, w = G.slp(Q, pairs); Q, w = G.slp(Q, pairs, iters=200, r0=1e-3)
    if w < best - 1e-13:
        best, bP = w, Q; print(f"  hop {h}: {K*w/math.pi:.9f}", flush=True)
rep = G.report(bP, pairs, n); rep.update(source=src, tries=tries, hops=hops, seed=seed)
print(json.dumps(rep)); json.dump(rep, open(out, 'w'), indent=1)
