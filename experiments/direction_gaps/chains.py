#!/usr/bin/env python3
"""FLOATING POINT: many independent basin-hopping chains for min G(P) (SLP local steps of gap_opt.py).
Each chain: a random start (one of the structured start families of gap_opt.py, or a lattice start given on
the command line), local SLP, then `hops` perturbation+SLP steps accepting improvements only.
Usage: python3 -I chains.py n chains hops seed out.json"""
import sys, os, json, math, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import gap_opt as G
n, chains, hops, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
rng = np.random.default_rng(seed)
K = n*(n-1)//2
pairs = np.array(list(itertools.combinations(range(n), 2)))
def start():
    m = rng.integers(6)
    if m == 0: return rng.normal(size=(n, 2))
    if m == 1:
        t = rng.uniform(0, 2*math.pi, n); return np.c_[np.cos(t), np.sin(t)]
    if m == 2: return G.conic_points(n, rng)
    if m == 3:
        t = rng.uniform(0, 2*math.pi, n-1); return np.vstack([np.c_[np.cos(t), np.sin(t)], [[0.0, 0.0]]])
    if m == 4: return np.vstack([G.conic_points(n-1, rng), rng.normal(size=(1, 2))])
    t = rng.uniform(0, 2*math.pi, n); r = np.where(rng.random(n) < 0.3, rng.uniform(0.05, 0.9), 1.0)
    return np.c_[r*np.cos(t), r*np.sin(t)]
gbest, gP, t0 = 9.0, None, time.time()
finals = []
for c in range(chains):
    P, v = G.slp(start(), pairs)
    for h in range(hops):
        Q = P + rng.normal(scale=10**rng.uniform(-3, -0.7), size=P.shape)
        Q, w = G.slp(Q, pairs, iters=150)
        if w < v - 1e-13: P, v = Q, w
    P, v = G.slp(P, pairs, iters=300, r0=1e-3)
    finals.append(K*v/math.pi)
    if v < gbest - 1e-12:
        gbest, gP = v, P
        print(f"  chain {c}: {K*v/math.pi:.9f}  [{time.time()-t0:.0f}s]", flush=True)
rep = G.report(gP, pairs, n)
rep.update(chains=chains, hops=hops, seed=seed, chain_finals_sorted=sorted(np.round(finals, 6).tolist())[:20])
print(json.dumps(rep)); json.dump(rep, open(out, 'w'), indent=1)
