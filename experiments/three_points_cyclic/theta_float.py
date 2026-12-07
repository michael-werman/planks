# FLOATING POINT: for a fixed weight th in [0,1], is
#   Phi_th(a,b,c) = R(b)+R(c) - pi + th*(R(b)+R(-c)) + (1-th)*(2(a-b) + R(-b) - R(c))  >= 0
# on the whole region |b|,|c|<=pi/6, max(|b|,|c|)<=a<pi/2 ?  (a single inequality replacing the pi/10 split)
import math, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def Phi(th, a, b, c):
    return R(b) + R(c) - P + th * (R(b) + R(-c)) + (1 - th) * (2 * (a - b) + R(-b) - R(c))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for th in [0, 0.25, 0.4, 0.5, 0.6, 2/3, 0.75, 0.8, 1]:
    best = (9, None)
    for i in range(n + 1):
        b = -P / 6 + (P / 3) * i / n
        for j in range(n + 1):
            c = -P / 6 + (P / 3) * j / n
            a = max(abs(b), abs(c))   # Phi is nondecreasing in a (th<=1), so a = max is the worst case
            v = Phi(th, a, b, c)
            if v < best[0]: best = (v, (a / P, b / P, c / P))
    print(f"FLOAT th={th:.3f} min Phi = {best[0]: .6f} at (a,b,c)/pi = {[round(x,4) for x in best[1]]}")
