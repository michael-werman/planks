# FLOATING POINT: branch notB2 (alpha_2 > R(b)+R(c)) with S_1<0, case |b|,|c|<=pi/6.  Then (B1): 2R(b)+g(c)<pi, b=-beta<0.
# (A6) needs alpha_2 <= R(beta)+R(-c).  Upper bounds:  U1 = pi-R(-beta)-R(-c)  (S_1<0),  U2 = pi-2a-beta-c  ((V')).
# Region also requires (Q): 2a+beta+c+R(-beta)+R(c) < pi.
# Test  th*U1+(1-th)*U2 <= R(beta)+R(-c)  with a = max(beta,|c|) (worst case), over the region where (B1) holds.
import math, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def g(t): return R(t) + R(-t)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
for th in [0, 0.25, 1/3, 0.4, 0.5, 0.6, 2/3, 0.75, 1]:
    best = (9, None); bestmin = (9, None)
    for i in range(1, n + 1):
        be = (P / 6) * i / n
        for j in range(n + 1):
            c = -P / 6 + (P / 3) * j / n
            if 2 * R(-be) + g(c) >= P: continue     # (B1) must hold
            a = max(be, abs(c))
            if 2 * a + be + c + R(-be) + R(c) >= P: continue   # (Q): notB2 with alpha_1>=a+beta, alpha_3>=a+c
            U1 = P - R(-be) - R(-c); U2 = P - 2 * a - be - c
            v = R(be) + R(-c) - (th * U1 + (1 - th) * U2)
            w = R(be) + R(-c) - min(U1, U2)
            if v < best[0]: best = (v, (be / P, c / P))
            if w < bestmin[0]: bestmin = (w, (be / P, c / P))
    print(f"FLOAT th={th:.3f}: min slack {best[0]: .5f} at (beta,c)/pi={[round(x,4) for x in best[1]]};  with min(U1,U2): {bestmin[0]:.5f}")
