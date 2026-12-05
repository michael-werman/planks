#!/usr/bin/env python3
"""EXACT (labels + exact cyclotomic test of lattice_dirs.py): all 4-point sets (p1=(0,0), p2=(1,0), no three
collinear) whose 6 directions lie in (pi/N)Z, classified as
  C = concyclic (inscribed-angle test on labels, exact),
  O = orthocentric (each point is the orthocentre of the other three; on labels: the three pairs of opposite lines
      are perpendicular, d_ab - d_cd = N/2 mod N),
  A = one pair of opposite lines parallel and ... (any other set with a pair of parallel opposite sides),
  X = none of these ("sporadic" for this N).
Usage: python3 -I quad_classify.py N_min N_max [show] [canon]"""
import sys, os, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lattice_dirs as L
def lab(s, i, j): return s[(min(i, j), max(i, j))]
def classify(s, N):
    a, b, c, d = 1, 2, 3, 4
    if (lab(s,a,c)-lab(s,b,c)-lab(s,a,d)+lab(s,b,d)) % N == 0: return 'C'
    opp = [((a,b),(c,d)), ((a,c),(b,d)), ((a,d),(b,c))]
    diffs = [(lab(s,*p)-lab(s,*q)) % N for p, q in opp]
    if N % 2 == 0 and all(x == N//2 for x in diffs): return 'O'
    if any(x == 0 for x in diffs): return 'A'
    return 'X'
N0, N1 = int(sys.argv[1]), int(sys.argv[2]); show = 'show' in sys.argv[3:]
if 'canon' in sys.argv[3:]:
    L.CANON = True   # only d_13 < d_14 (WLOG; halves the counts)
for N in range(N0, N1+1):
    t = time.time()
    sols = L.search(4, N, 'all', verbose=False)
    cnt = {}
    ex = {}
    for s in sols:
        k = classify(s, N); cnt[k] = cnt.get(k, 0) + 1; ex.setdefault(k, s)
    print(f"N={N}: total {len(sols)}  " + "  ".join(f"{k}:{v}" for k, v in sorted(cnt.items())) + f"   [{time.time()-t:.1f}s]", flush=True)
    if show and 'X' in ex:
        print("    X example labels:", sorted(ex['X'].items()))
