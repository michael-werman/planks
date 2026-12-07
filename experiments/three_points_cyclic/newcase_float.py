# FLOATING POINT check of every implication used in the reorganised case S_1<0 (proof.md, Section 4),
# on random normalised data with |b|,|c|<=pi/6, plus the one-variable facts (L10) on a grid.
import math, random, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def g(t): return R(t) + R(-t)
TOL = 1e-12

# one-variable facts (L10) and monotonicity facts, on a grid
n = 20000
worst = {}
def upd(k, v): worst[k] = min(worst.get(k, 9), v)
for i in range(n + 1):
    x = (P / 6) * i / n
    if x <= P / 10:
        upd("L10a 3R(-x)+R(x)-pi on [0,pi/10]", 3 * R(-x) + R(x) - P)
        upd("L10b R(x)+2R(-x)+2x-pi on [0,pi/10]", R(x) + 2 * R(-x) + 2 * x - P)
    else:
        upd("L10c g(x)+4x-pi on [pi/10,pi/6]", g(x) + 4 * x - P)
    if i:
        xp = (P / 6) * (i - 1) / n
        upd("M1 R(-x)+x nonincreasing (prev - cur)", (R(-xp) + xp) - (R(-x) + x))
upd("R(pi/10)+pi/10-pi/2", R(P / 10) + P / 10 - P / 2)

def sample(rng):
    while True:
        b = rng.uniform(-P / 6, P / 6); c = rng.uniform(-P / 6, P / 6)
        m = max(abs(b), abs(c))
        a = m + (P / 2 - m) * rng.random() ** rng.choice([1, 4, 12])
        lo = [a - b, abs(c - b), a + c]; rest = P - sum(lo)
        if rest <= 0: continue
        w = [rng.expovariate(1) * (rng.random() < 0.8) for _ in range(3)]; s = sum(w) or 1
        al = [lo[i] + rest * w[i] / s for i in range(3)]
        if min(al) > 0: return a, b, c, al

rng = random.Random(17)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
viol = {}
cnt = 0
for _ in range(N):
    a, b, c, al = sample(rng)
    a1, a2, a3 = al
    A2 = R(a) + R(b) - a1; B2 = R(b) + R(c) - a2; C2 = R(a) + R(c) - a1 - a2
    A6 = R(-b) + R(-c) - a2; B6 = R(-c) + R(a) - a3; C6 = R(-b) + R(a) - a2 - a3
    S1 = R(b) + R(-c) + a2 - P
    if S1 >= 0: continue
    cnt += 1
    def bad(name, cond):
        if not cond: viol[name] = viol.get(name, 0) + 1
    bad("F1: notA2 => T6", not (A2 < -TOL) or min(A6, B6, C6) >= -TOL)
    bad("F1': notB6 => T2", not (B6 < -TOL) or min(A2, B2, C2) >= -TOL)
    bad("F2: notB2 => C6", not (B2 < -TOL) or C6 >= -TOL)
    bad("F2': notA6 => C2", not (A6 < -TOL) or C2 >= -TOL)
    bad("F3: S2+S6>0 i.e. C2 or C6", C2 >= -TOL or C6 >= -TOL)
    bad("Y: B2 or A6", B2 >= -TOL or A6 >= -TOL)
    bad("conclusion: T2 or T6", min(A2, B2, C2) >= -TOL or min(A6, B6, C6) >= -TOL)
print("FLOAT one-variable minima (must be >= 0):")
for k, v in worst.items(): print(f"   {k:45s} {v: .6f}")
print("FLOAT samples with |b|,|c|<=pi/6 and S1<0:", cnt, " violations:", viol if viol else "none")
