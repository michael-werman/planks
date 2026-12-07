# FLOATING POINT: normalise so that chord Z_1Z_4 is the shortest chord and A_1 = I_1+I_2+I_3 its long side.
# Which of the gap midpoints M_1, M_2, M_3 (inside A_1) are good?
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import sample_d, zs, fmin, gap_mid, P
rng = random.Random(7)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
def normalise(d):
    best = None
    for s in range(6):
        dd = d[s:] + d[:s]
        P1 = (dd[0] + dd[1] + dd[2]) / 2
        if best is None or P1 > best[0]:
            best = (P1, dd)
    return best[1]
from collections import Counter
pat = Counter(); worst_any = 9; worstmid = 9; exm = None
for _ in range(N):
    d = normalise(sample_d(rng))
    z = zs(d)
    m = [fmin(gap_mid(d, i), z) for i in range(3)]
    good = tuple(int(v >= 1 - 1e-12) for v in m)
    pat[good] += 1
    worst_any = min(worst_any, max(m))
    if m[1] < worstmid: worstmid = m[1]; exm = d
print("FLOAT N=", N, "patterns (M1,M2,M3 good):", dict(pat))
print("worst max(M1,M2,M3):", worst_any)
print("worst M2 alone:", worstmid, [round(x / P, 4) for x in exm])
