# FLOATING POINT: more selection rules for the gap midpoint.
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import sample_d, zs, fmin, gap_mid, P
rng = random.Random(11)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
def rules(d):
    al = [d[i] + d[(i + 3) % 6] for i in range(6)]
    out = {}
    i = max(range(3), key=lambda i: al[i]); out["max alpha, longer of pair"] = i if d[i] >= d[i + 3] else i + 3
    i = min(range(3), key=lambda i: al[i]); out["min alpha, longer of pair"] = i if d[i] >= d[i + 3] else i + 3
    out["max d_i + d_{i+3}/2"] = max(range(6), key=lambda i: d[i] + d[(i + 3) % 6] / 2)
    out["max d_i + d_{i+3}"] = max(range(6), key=lambda i: 10 * (d[i] + d[(i + 3) % 6]) + d[i])
    return out
worst = {}; ex = {}
cnt = {}
for _ in range(N):
    d = sample_d(rng)
    z = zs(d)
    mids = [fmin(gap_mid(d, i), z) for i in range(6)]
    for k, i in rules(d).items():
        v = mids[i]
        if v < worst.get(k, 9):
            worst[k] = v; ex[k] = d
        if v < 1 - 1e-9: cnt[k] = cnt.get(k, 0) + 1
for k in worst:
    print(f"{k:35s} worst={worst[k]:.5f} fails={cnt.get(k,0)} d/pi={[round(x/P,4) for x in ex[k]]}")
