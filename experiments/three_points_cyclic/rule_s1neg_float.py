# FLOATING POINT: case |b|,|c|<=pi/6 of the paper's normalisation, S_1<0.
# Compare selection rules between T_2 and T_6; report the minimal slack of each condition over random/grid data.
import math, random, sys
P = math.pi
def R(t): return math.acos(max(-1, min(1, 0.5 - math.sin(t))))
def conds(a, b, c, al):
    a1, a2, a3 = al
    T2 = (R(a) + R(b) - a1, R(b) + R(c) - a2, R(a) + R(c) - a1 - a2)
    T6 = (R(-b) + R(-c) - a2, R(-c) + R(a) - a3, R(-b) + R(a) - a2 - a3)
    S1 = R(b) + R(-c) + a2 - P
    return T2, T6, S1
def sample(rng):
    while True:
        b = rng.uniform(-P/6, P/6); c = rng.uniform(-P/6, P/6)
        if rng.random() < 0.3: b = rng.choice([-1, 0, 1]) * P/6 * rng.random()**8
        if rng.random() < 0.3: c = rng.choice([-1, 0, 1]) * P/6 * rng.random()**8
        m = max(abs(b), abs(c))
        a = m + (P/2 - m) * rng.random() ** rng.choice([1, 4, 12])
        lo = [a - b, abs(c - b), a + c]
        rest = P - sum(lo)
        if rest < 0: continue
        w = [rng.expovariate(1) * (rng.random() < 0.8) for _ in range(3)]
        s = sum(w) or 1
        al = [lo[i] + rest * w[i] / s for i in range(3)]
        if min(al) <= 0: continue
        return a, b, c, al
if __name__ == "__main__":
    rng = random.Random(2)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    rules = {
      "paper: S2>=S6 -> T2": lambda a,b,c,al: (R(a)+R(c)+al[2]) >= (R(a)+R(-b)+al[0]),
      "b+c>=0 -> T2": lambda a,b,c,al: b + c >= 0,
      "alpha3>=alpha1 -> T2": lambda a,b,c,al: al[2] >= al[0],
      "alpha3-alpha1 >= -(b+c) -> T2": lambda a,b,c,al: al[2]-al[0] >= -(b+c),
    }
    stats = {k: [9, 9, 9, None, 0] for k in rules}
    cnt = 0
    for _ in range(N):
        a, b, c, al = sample(rng)
        T2, T6, S1 = conds(a, b, c, al)
        if S1 >= 0: continue
        cnt += 1
        for k, f in rules.items():
            T = T2 if f(a, b, c, al) else T6
            st = stats[k]
            for i in range(3):
                if T[i] < st[i]:
                    st[i] = T[i]
                    if i == 1 or True: st[3] = (round(a/P,4), round(b/P,4), round(c/P,4), [round(x/P,4) for x in al])
            if min(T) < -1e-12: st[4] += 1
    print("FLOAT samples with S1<0:", cnt)
    for k, st in stats.items():
        print(f"{k:32s} min slack A={st[0]: .4f} B={st[1]: .4f} C={st[2]: .4f} failures={st[4]}  last-min-at {st[3]}")
