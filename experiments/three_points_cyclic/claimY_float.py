# FLOATING POINT: Claim Y (case |b|,|c|<=pi/6, a>=|b|,|c|):
#   S_1<0  ==>  alpha_2 < max(R(b)+R(c), R(-b)+R(-c))      ("caps 2,3 meet or caps 5,6 meet").
# Largest admissible alpha_2 is min(pi-R(b)-R(-c), pi-2a+b-c) (also >= |c-b| needed); worst a = max(|b|,|c|).
import math, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
best = (9, None)
for i in range(n + 1):
    b = -P/6 + P/3 * i / n
    for j in range(n + 1):
        c = -P/6 + P/3 * j / n
        a = max(abs(b), abs(c))
        sup = min(P - R(b) - R(-c), P - 2*a + b - c)
        if sup < abs(c - b): continue
        v = max(R(b) + R(c), R(-b) + R(-c)) - sup
        if v < best[0]: best = (v, (b/P, c/P))
print("FLOAT Claim Y min slack", round(best[0], 5), "at (b,c)/pi", [round(x, 4) for x in best[1]])
