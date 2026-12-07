# FLOATING POINT: the B-condition of T_2 in the paper's case |b|,|c|<=pi/6, S_1<0, S_2>=S_6.
# For fixed (a,b,c) the largest admissible alpha_2 is
#   min( pi - R(b) - R(-c)                              [S_1<0, strict]
#      , pi - (a-b) - max(a+c, (a-b) + R(-b) - R(c)) )  [alpha_1>=a-b, alpha_3>=a+c, S_2>=S_6]
# margin = R(b)+R(c) - that.  (B) holds for all admissible alpha iff margin >= 0.
import math, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def margin(a, b, c, paper=False):
    m1 = P - R(b) - R(-c)
    if paper:  # the paper's relaxation: drop alpha_3 >= a+c
        m2 = P - 2 * (a - b) - (R(-b) - R(c))
    else:
        m2 = P - (a - b) - max(a + c, (a - b) + R(-b) - R(c))
    return R(b) + R(c) - min(m1, m2)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 120
for paper in (False, True):
    best = (9, None)
    for i in range(n + 1):
        b = -P / 6 + (P / 3) * i / n
        for j in range(n + 1):
            c = -P / 6 + (P / 3) * j / n
            m = max(abs(b), abs(c))
            for k in range(n + 1):
                a = m + (P / 2 - 1e-9 - m) * k / n
                v = margin(a, b, c, paper)
                if v < best[0]: best = (v, (a / P, b / P, c / P))
    print("FLOAT paper-relaxation" if paper else "FLOAT exact-alpha", "min margin =", round(best[0], 6), "at (a,b,c)/pi =", [round(x, 4) for x in best[1]])
