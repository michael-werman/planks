# FLOATING POINT: does some cap centre psi_j (midpoint of the arc Z_j..Z_{j+3}) work?
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import sample_d, zs, fmin, gap_mid, P
rng = random.Random(3)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
worst_c, worst_cm = 9, 9
ex = None
for _ in range(N):
    d = sample_d(rng)
    z = zs(d) + [zs(d)[0] + 2 * P]
    zz = zs(d)
    cent = []
    for j in range(6):
        a = zz[j]; b = zz[(j + 3) % 6] + (2 * P if j >= 3 else 0)
        cent.append(fmin((a + b) / 2, zz))
    mids = [fmin(gap_mid(d, i), zz) for i in range(6)]
    if max(cent) < worst_c:
        worst_c = max(cent); ex = d
    worst_cm = min(worst_cm, max(max(cent), max(mids)))
print("FLOAT N=", N, "worst max_j fmin(psi_j) =", worst_c, "at d/pi", [round(x / P, 4) for x in ex])
print("worst over centres and gap midpoints:", worst_cm)
