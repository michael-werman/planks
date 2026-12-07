"""FLOATING POINT exploration (not a proof). Normalise t so that the window w_0 = t_0+t_1+t_2 is the heaviest
and t_0 >= t_2 (reflection), write (t_0..t_5) = (p,q,r,x,y,z). Test simple rules choosing k in {0,1,2}
against the true condition min_j F^j_k >= 1/4."""
import numpy as np
rng = np.random.default_rng(11)
s = lambda u: np.sin(np.pi * u)
def Fmin(t, k):
    T = lambda i: t[(k + i) % 6]; a = T(0) / 2
    return min(s(a) * s(a + T(1) + T(2)), s(a) * s(a + T(-1) + T(-2)), s(a + T(-1)) * s(a + T(1)))
def normalise(t):
    w = [t[i] + t[(i+1) % 6] + t[(i+2) % 6] for i in range(6)]; i0 = int(np.argmax(w))
    t = np.roll(t, -i0)
    if t[0] < t[2]: t = np.array([t[(2 - i) % 6] for i in range(6)])
    return t
rules = {
 "paper: p if p>=q and h>=0, else larger of q,r": lambda p,q,r,x,y,z: 0 if (p >= q and 3*p+2*(y+z) >= 1) else (1 if q >= r else 2),
 "largest of p,q,r": lambda p,q,r,x,y,z: int(np.argmax([p, q, r])),
 "p if p>=q else q": lambda p,q,r,x,y,z: 0 if p >= q else 1,
 "q if q>=r... else largest": lambda p,q,r,x,y,z: 1 if q >= max(p, r) / 2 else int(np.argmax([p, q, r])),
 "p if 3p+2(y+z)>=1 else larger of q,r": lambda p,q,r,x,y,z: 0 if 3*p+2*(y+z) >= 1 else (1 if q >= r else 2),
}
worst = {k: (9, None) for k in rules}
S = list(rng.dirichlet(np.ones(6) * 0.5, 150000)) + list(rng.dirichlet(np.ones(6) * 3, 150000))
for _ in range(150000):
    t = rng.dirichlet(np.ones(6)); t[rng.random(6) < 0.4] = 0
    if t.sum() > 0: S.append(t / t.sum())
for t in S:
    t = normalise(t)
    for name, rule in rules.items():
        v = Fmin(t, rule(*t))
        if v < worst[name][0]: worst[name] = (v, t.round(3))
for name, (v, t) in worst.items(): print(f"{name:<48} worst min F = {v:.5f}  {'OK' if v >= 0.25 - 1e-9 else 'FAILS'}  {t}")
