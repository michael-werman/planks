#!/usr/bin/env python3
"""FLOATING POINT: local improvement (SLP of gap_opt.py + basin hopping) from a given start.
Start = 'circle N b1,b2,...'  (points e^{2 pi i b/N})  or 'centre N b1,...' (same plus the centre)  or a JSON file.
Usage: python3 -I polish.py START_SPEC hops seed [out.json]
   e.g. python3 -I polish.py "centre 26 0,1,2,4,10,18,24" 300 1 best8_centre.json"""
import sys, os, json, math, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import gap_opt as G
spec, hops, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out = sys.argv[4] if len(sys.argv) > 4 else None
if spec.startswith('circle') or spec.startswith('centre'):
    kind, N, bs = spec.split()
    N = int(N); b = [int(x) for x in bs.split(',')]
    P = np.array([[math.cos(2*math.pi*x/N), math.sin(2*math.pi*x/N)] for x in b])
    if kind == 'centre':
        P = np.vstack([P, [0.0, 0.0]])
else:
    P = np.array(json.load(open(spec))['points'])
n = len(P); K = n*(n-1)//2
pairs = np.array(list(itertools.combinations(range(n), 2)))
v0 = G.maxgap(P, pairs)
print(f"start: n={n} K*G/pi = {K*v0/math.pi:.9f}")
rng = np.random.default_rng(seed)
P, v = G.slp(P, pairs); P, v = G.slp(P, pairs, iters=200, r0=1e-3)
print(f"after SLP: {K*v/math.pi:.9f}", flush=True)
best, bP = v, P
for h in range(hops):
    Q = bP + rng.normal(scale=10**rng.uniform(-4, -1), size=bP.shape)
    Q, w = G.slp(Q, pairs); Q, w = G.slp(Q, pairs, iters=200, r0=1e-3)
    if w < best - 1e-13:
        best, bP = w, Q
        print(f"  hop {h}: {K*w/math.pi:.9f}", flush=True)
rep = G.report(bP, pairs, n)
print(json.dumps(rep))
if out:
    json.dump(rep, open(out, 'w'), indent=1)
