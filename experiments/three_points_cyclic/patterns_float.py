# FLOATING POINT: in the case |b|,|c|<=pi/6, S_1<0: joint failure patterns of the conditions of T_2 and T_6,
# and the minimal slack of simple implications such as "(B2) fails => T_6 passes".
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule_s1neg_float import R, conds, sample, P
from collections import Counter
rng = random.Random(9)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
pat = Counter()
imp = {}
for _ in range(N):
    a, b, c, al = sample(rng)
    T2, T6, S1 = conds(a, b, c, al)
    if S1 >= 0: continue
    f2 = "".join(n for n, s in zip("ABC", T2) if s < 0)
    f6 = "".join(n for n, s in zip("ABC", T6) if s < 0)
    pat[(f2 or "-", f6 or "-")] += 1
    # implications: if condition X of T2 fails, min slack of T6 ; and symmetric
    for i, n in enumerate("ABC"):
        if T2[i] < 0:
            k = "T2 " + n + " fails => min(T6)"
            imp[k] = min(imp.get(k, 9), min(T6))
        if T6[i] < 0:
            k = "T6 " + n + " fails => min(T2)"
            imp[k] = min(imp.get(k, 9), min(T2))
print("FLOAT patterns (failed conds of T2, of T6):")
for k, v in sorted(pat.items(), key=lambda x: -x[1]): print("  ", k, v)
for k, v in sorted(imp.items()): print(f"{k:28s} {v: .5f}")
