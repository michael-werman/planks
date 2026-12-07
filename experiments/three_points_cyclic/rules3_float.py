# FLOATING POINT: rules restricted to "admissible" gaps i, i.e. the three arcs A_{i-2},A_{i-1},A_i
# containing I_i all have half-length P >= pi/3 (all three caps nonempty).
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import sample_d, zs, fmin, gap_mid, P
rng = random.Random(13)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
def Pj(e, j): return e[j % 6] + e[(j + 1) % 6] + e[(j + 2) % 6]
worst = {}; ex = {}; fails = {}; noadm = 0
for _ in range(N):
    d = sample_d(rng); e = [x / 2 for x in d]
    z = zs(d)
    mids = [fmin(gap_mid(d, i), z) for i in range(6)]
    adm = [i for i in range(6) if min(Pj(e, i - 2), Pj(e, i - 1), Pj(e, i)) >= P / 3 - 1e-12]
    if not adm:
        noadm += 1; continue
    R = {}
    R["largest e_i among admissible"] = max(adm, key=lambda i: e[i])
    R["max min P among all"] = max(range(6), key=lambda i: min(Pj(e, i - 2), Pj(e, i - 1), Pj(e, i)))
    R["max e_i + min(P)"] = max(adm, key=lambda i: e[i] + min(Pj(e, i - 2), Pj(e, i - 1), Pj(e, i)))
    R["max sum sin(e_i/2)-ish: e_i - |e_{i-1}-e_{i+1}|"] = max(adm, key=lambda i: e[i] - abs(e[i - 1] - e[(i + 1) % 6]))
    for k, i in R.items():
        v = mids[i]
        if v < worst.get(k, 9): worst[k] = v; ex[k] = d
        if v < 1 - 1e-9: fails[k] = fails.get(k, 0) + 1
print("FLOAT N=", N, "no admissible gap:", noadm)
for k in worst:
    print(f"{k:50s} worst={worst[k]:.5f} fails={fails.get(k,0)} d/pi={[round(x/P,4) for x in ex[k]]}")
