# FLOATING POINT: local minimisation over gap vectors d (sum 2pi, d>=0) of
#   G(d) = max_x min_j f_j(x)        (true optimum, grid + refinement)
#   Gm(d) = max_i min_j f_j(mid of gap i)
# to locate the configurations where the value 1 is attained.
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_float import zs, fmin, gap_mid, P

def Gm(d):
    z = zs(d)
    return max(fmin(gap_mid(d, i), z) for i in range(6))

def G(d, n=720):
    z = zs(d)
    b, bx = -1, 0
    for k in range(n):
        x = 2 * P * k / n
        v = fmin(x, z)
        if v > b:
            b, bx = v, x
    h = 2 * P / n
    for _ in range(50):
        for x in (bx - h, bx + h):
            v = fmin(x, z)
            if v > b:
                b, bx = v, x
        h *= 0.7
    return b

def proj(w):
    w = [max(0.0, x) for x in w]
    s = sum(w)
    return [2 * P * x / s for x in w]

def local_min(F, d, rng, steps=3000):
    val = F(d)
    sc = 0.3
    for _ in range(steps):
        c = proj([x + sc * rng.gauss(0, 1) * (1 if rng.random() < 0.5 else 0) for x in d])
        v = F(c)
        if v <= val:
            d, val = c, v
        else:
            sc *= 0.995
        sc = max(sc, 1e-7)
    return d, val

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "Gm"
    F = Gm if which == "Gm" else G
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    starts = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    out = []
    for s in range(starts):
        d = proj([rng.expovariate(1) for _ in range(6)])
        d, v = local_min(F, d, rng, 1500 if F is G else 4000)
        out.append((v, [round(x / P, 4) for x in d]))
    out.sort()
    print("FLOAT", which)
    for v, d in out:
        print(round(v, 7), "d/pi =", d)
