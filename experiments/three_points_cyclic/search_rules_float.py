# FLOATING POINT: search linear selection scores  score_i = c0 d_i + c1 (d_{i-1}+d_{i+1}) + c2 (d_{i-2}+d_{i+2}) + c3 d_{i+3}
# for "the midpoint of the gap with the largest score is good".
import math, random, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import sample_d, zs, fmin, gap_mid, P

rng = random.Random(5)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
data = []
for _ in range(N):
    d = sample_d(rng)
    z = zs(d)
    mids = [fmin(gap_mid(d, i), z) for i in range(6)]
    data.append((d, mids))

res = []
for c0 in range(1, 5):
    for c1, c2, c3 in itertools.product(range(-3, 4), repeat=3):
        worst = 9
        for d, mids in data:
            sc = [c0 * d[i] + c1 * (d[i - 1] + d[(i + 1) % 6]) + c2 * (d[i - 2] + d[(i + 2) % 6]) + c3 * d[(i + 3) % 6]
                  for i in range(6)]
            m = max(sc)
            # ties: take the worst of tied gaps
            v = min(mids[i] for i in range(6) if sc[i] >= m - 1e-12)
            worst = min(worst, v)
            if worst < 0.5:
                break
        res.append((worst, (c0, c1, c2, c3)))
res.sort(reverse=True)
print("FLOAT, N =", N)
for w, c in res[:15]:
    print(c, round(w, 6))
