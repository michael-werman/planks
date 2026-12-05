#!/usr/bin/env python3
"""EXACT (same machinery as lattice_dirs.py): enumerate ALL labelled n-point sets (no three collinear, d_12 = 0,
p_1 = (0,0), p_2 = (1,0)) whose C(n,2) directions are all integer multiples of pi/N, and classify them:
concyclic or not (exact: four points with lattice labels are concyclic iff the inscribed-angle condition
d_ac - d_bc = d_ad - d_bd (mod N) holds, a directed-angle criterion; no three collinear is enforced), and the
number of distinct directions.  Reports counts and the largest number of distinct directions among the
non-concyclic sets.
Usage: python3 -I lattice_classify.py n N_min N_max"""
import sys, os, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lattice_dirs as L

def lab(s, i, j):
    return s[(min(i, j), max(i, j))]

def concyclic(s, n, N):
    for a, b, c, d in itertools.combinations(range(1, n + 1), 4):
        if (lab(s, a, c) - lab(s, b, c) - lab(s, a, d) + lab(s, b, d)) % N:
            return False
    return True

n, N0, N1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for N in range(N0, N1 + 1):
    t = time.time()
    sols = L.search(n, N, 'all', verbose=False)
    nc = [s for s in sols if not concyclic(s, n, N)]
    best_c = max((len(set(s.values())) for s in sols if concyclic(s, n, N)), default=0)
    best_nc = max((len(set(s.values())) for s in nc), default=0)
    print(f"n={n} N={N}: {len(sols)} labelled sets; non-concyclic {len(nc)}; max #directions concyclic {best_c}, "
          f"non-concyclic {best_nc}  [{time.time()-t:.1f}s]", flush=True)
    if nc:
        s = max(nc, key=lambda s: len(set(s.values())))
        pts, err = L.realise(n, N, s)
        print("   example non-concyclic:", sorted(s.items()), "points", pts.round(5).tolist(), "err", err)
