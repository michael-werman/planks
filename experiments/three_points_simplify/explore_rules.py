"""FLOATING POINT exploration (not a proof): Proposition prop:three in the six-arc form.
For t in the simplex Delta (t_0..t_5 >= 0, sum 1) and k mod 6,
  F1_k = s(t_k/2) s(t_k/2 + t_{k+1} + t_{k+2}),  F2_k = s(t_k/2) s(t_k/2 + t_{k-1} + t_{k-2}),
  F3_k = s(t_k/2 + t_{k-1}) s(t_k/2 + t_{k+1}),   s(u) = sin(pi u);
claim: some k has min_j F^j_k >= 1/4.  Test simple rules for choosing k."""
import numpy as np
rng = np.random.default_rng(3)
s = lambda u: np.sin(np.pi * u)
def Fmin(t, k):
    T = lambda i: t[(k + i) % 6]
    a = T(0) / 2
    return min(s(a) * s(a + T(1) + T(2)), s(a) * s(a + T(-1) + T(-2)), s(a + T(-1)) * s(a + T(1)))
def rule_values(t):
    vals = [Fmin(t, k) for k in range(6)]
    kmax = int(np.argmax(t))
    w = [t[i] + t[(i + 1) % 6] + t[(i + 2) % 6] for i in range(6)]
    # rule B: largest arc among the three in the heaviest window
    i0 = int(np.argmax(w)); kB = max([(i0 + j) % 6 for j in range(3)], key=lambda k: t[k])
    return max(vals), vals[kmax], vals[kB]
worst = [1, 1, 1]; arg = [None] * 3
samples = list(rng.dirichlet(np.ones(6) * 0.5, 200000)) + list(rng.dirichlet(np.ones(6) * 2, 200000))
# sparse samples (some arcs zero)
for _ in range(100000):
    t = rng.dirichlet(np.ones(6)); t[rng.random(6) < 0.4] = 0
    if t.sum() > 0: samples.append(t / t.sum())
for t in samples:
    r = rule_values(t)
    for i in range(3):
        if r[i] < worst[i]: worst[i], arg[i] = r[i], np.round(t, 3)
names = ["best k (the claim)", "k = largest arc", "k = largest arc in heaviest window"]
for i in range(3): print(f"{names[i]:<36} min over samples of min_j F = {worst[i]:.5f} at t = {arg[i]}")
