# FLOATING POINT: case |b|,|c|<=pi/6, S_1<0.  Per-condition slack of T_6 in the branches
#   (notA2): R(a)+R(b) < alpha_1      and      (notB2): R(b)+R(c) < alpha_2 .
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rule_s1neg_float as M
R, conds, sample, P = M.R, M.conds, M.sample, M.P
rng = random.Random(21)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
mins = {}
for _ in range(N):
    a, b, c, al = sample(rng)
    T2, T6, S1 = conds(a, b, c, al)
    if S1 >= 0: continue
    for br, i in (("notA2", 0), ("notB2", 1)):
        if T2[i] < 0:
            for j, n in enumerate("ABC"):
                k = (br, n)
                if T6[j] < mins.get(k, (9,))[0]:
                    mins[k] = (T6[j], round(a/P,4), round(b/P,4), round(c/P,4), [round(x/P,4) for x in al])
for k in sorted(mins): print("FLOAT", k, "min slack of T6", k[1], "=", round(mins[k][0], 5), "at a,b,c/pi", mins[k][1:4], "alpha/pi", mins[k][4])
