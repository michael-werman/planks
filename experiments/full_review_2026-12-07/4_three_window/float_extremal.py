# FLOATING-POINT: where is phi(t) = max_{circle} min_k dist(x, P_kP_{k+3}) close to 1/2 ?
import math, random
import numpy as np
random.seed(2)
th = np.linspace(0, 2*np.pi, 4001)
X = np.stack([np.cos(th), np.sin(th)], 1)
def phi(t):
    t = np.abs(np.array(t)); t = t/t.sum()
    pos = 2*np.pi*np.concatenate([[0], np.cumsum(t)[:-1]])
    P = np.stack([np.cos(pos), np.sin(pos)], 1)
    ds = []
    for k in range(3):
        a, b = P[k], P[k+3]
        u = b-a; n = np.linalg.norm(u)
        if n < 1e-12: return 9
        u = u/n
        ds.append(np.abs((X[:,0]-a[0])*u[1]-(X[:,1]-a[1])*u[0]))
    return np.min(ds, 0).max()
def canon(t):
    t = np.abs(np.array(t)); t = t/t.sum()
    best = None
    for rev in [False, True]:
        tt = t[::-1] if rev else t
        for sh in range(6):
            c = tuple(np.round(np.roll(tt, sh), 3))
            if best is None or c > best: best = c
    return best
found = {}
for run in range(300):
    t = np.random.dirichlet(np.ones(6)*0.7)
    f = phi(t); step = 0.05
    while step > 1e-5:
        improved = False
        for _ in range(30):
            c = np.abs(t + step*np.random.randn(6)); c /= c.sum()
            fc = phi(c)
            if fc < f: t, f, improved = c, fc, True
        if not improved: step /= 2
    if f < 0.5005:
        key = canon(t); found[key] = min(found.get(key, 9), f)
for k, v in sorted(found.items(), key=lambda kv: kv[1]):
    print(k, round(v, 6))
