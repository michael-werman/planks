# FLOATING POINT: coordinator's item 1. Normalised data: 0<=a<pi/2, |b|,|c|<=a, alpha_i>0, sum pi,
# alpha1>=a-b, alpha2>=|c-b|, alpha3>=a+c.  Does one of T6,T1,T2 pass (including definedness tau>=-pi/6)?
# Also: does it fail if definedness is dropped (i.e. is the definedness clause needed in the statement)?
import math, random, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def triple(t3, al2, tol=1e-12):   # t3 = (tau_{k-1},tau_k,tau_{k+1}), al2 = (alpha_{k-1}, alpha_k)
    if min(t3) < -P/6 - tol: return None
    r = [R(x) for x in t3]
    return min(r[0] + r[1] - al2[0], r[1] + r[2] - al2[1], r[0] + r[2] - al2[0] - al2[1])
rng = random.Random(4); N = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
worst = 9; undefined_needed = 0; cnt = 0
for _ in range(N):
    a = (P/2) * rng.random() ** rng.choice([1, 3, 8])
    b = rng.uniform(-a, a); c = rng.uniform(-a, a)
    lo = [a - b, abs(c - b), a + c]; rest = P - sum(lo)
    if rest <= 0: continue
    wts = [rng.expovariate(1) * (rng.random() < 0.8) for _ in range(3)]; s = sum(wts) or 1
    al = [lo[i] + rest * wts[i] / s for i in range(3)]
    if min(al) <= 0: continue
    cnt += 1
    T6 = triple((-b, -c, a), (al[1], al[2])); T1 = triple((-c, a, b), (al[2], al[0])); T2 = triple((a, b, c), (al[0], al[1]))
    m = max(v for v in (T6, T1, T2) if v is not None) if any(v is not None for v in (T6, T1, T2)) else -9
    worst = min(worst, m)
print("FLOAT normalised samples", cnt, "min over samples of max(T6,T1,T2 margin) =", worst)
