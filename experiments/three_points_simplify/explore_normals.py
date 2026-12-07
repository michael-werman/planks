"""FLOATING POINT exploration (not a proof). For a triangle with vertices in the unit disc, write side line i as
{<x,n_i> = h_i}, |n_i|=1, h_i >= 0. Test whether one of the six points +-n_i of the circle (the midpoints of the two
arcs cut off by side line i) is at distance >= 1/2 from all three side lines."""
import numpy as np
rng = np.random.default_rng(5)
def lines(A):
    L = []
    for i in range(3):
        P, Q = A[(i + 1) % 3], A[(i + 2) % 3]
        d = Q - P; n = np.array([-d[1], d[0]]); n /= np.linalg.norm(n); h = n @ P
        if h < 0: n, h = -n, -h
        L.append((n, h))
    return L
def best(A):
    L = lines(A)
    cands = [s * n for n, _ in L for s in (1, -1)]
    return max(min(abs(X @ n - h) for n, h in L) for X in cands)
def rand_tri(mode):
    if mode == 0: r = np.sqrt(rng.random(3)); th = rng.random(3) * 2 * np.pi
    elif mode == 1: r = np.ones(3); th = rng.random(3) * 2 * np.pi
    else:
        c = rng.random(2) * 2 - 1; c *= rng.random() / max(1e-9, np.linalg.norm(c)); s = rng.random() ** 3
        P = c + s * rng.normal(size=(3, 2)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]; return P
    return np.c_[r * np.cos(th), r * np.sin(th)]
worst, arg = 9, None
for it in range(300000):
    A = rand_tri(it % 3)
    if abs((A[1]-A[0])[0]*(A[2]-A[0])[1]-(A[1]-A[0])[1]*(A[2]-A[0])[0]) < 1e-9: continue
    b = best(A)
    if b < worst: worst, arg = b, A.round(3)
print("min over samples of max over the six points +-n_i of the min distance:", round(worst, 5)); print(arg)
