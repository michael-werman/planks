# FLOATING-POINT sanity test (not a certificate) of lem:tilt, localisation, lem:two-caps (claim and bound),
# lem:incidences and eq:second-moment on random/near-central point sets in the unit disc (d=2).
# eps_up = (grid maximum of min-distance) + grid spacing  >=  rho(P), so eps_up-slabs cover the disc;
# every lemma's proof only uses that covering, so each statement must hold with eps_up in place of rho(P).
import numpy as np
from itertools import combinations
from math import comb
rng = np.random.default_rng(7)
sp_ = 0.004
g = np.arange(-1, 1+sp_, sp_)
GX, GY = np.meshgrid(g, g); M = GX**2+GY**2 <= 1
pts = np.c_[GX[M], GY[M]]
th = np.linspace(0, 2*np.pi, 4000, endpoint=False)
pts = np.r_[pts, np.c_[np.cos(th), np.sin(th)]]

def lines(P):
    L = []
    for i, j in combinations(range(len(P)), 2):
        dv = P[j]-P[i]; u = np.array([-dv[1], dv[0]]); u /= np.linalg.norm(u)
        L.append((u, u@P[i]))
    return L

fails = 0; trials = 0
for trial in range(60):
    n = rng.integers(3, 7)
    if trial % 2:
        P = rng.normal(size=(n, 2)) * 0.1   # near central
    else:
        r = np.sqrt(rng.random(n)); a = rng.random(n)*2*np.pi; P = np.c_[r*np.cos(a), r*np.sin(a)]
    P = P[np.linalg.norm(P, axis=1) <= 1]
    n = len(P)
    if n < 3: continue
    L = lines(P); K = comb(n, 2)
    D = np.min(np.stack([np.abs(pts@u - m) for u, m in L]), axis=0)
    eps = D.max() + sp_
    # tilt-maximising v (fine angular search)
    ang = np.linspace(0, np.pi, 20001)
    V = np.c_[np.cos(ang), np.sin(ang)]
    S = sum(np.abs(V@u) for u, m in L)
    vs = [V[np.argmax(S)]] + [V[k] for k in rng.integers(0, len(V), 3)]
    for idx, v in enumerate(vs):
        trials += 1
        cos = []; s = []; tau = []
        for u, m in L:
            if u@v < 0: u, m = -u, -m
            c = u@v; cos.append(c); s.append(np.sqrt(max(0, 1-c*c))); tau.append(m*c)
        cos = np.array(cos); s = np.array(s); tau = np.array(tau)
        t = P@v; m0 = t.mean(); delta = m0 - tau
        ok = True
        if idx == 0:
            ok &= np.sum(1-cos) <= K - 1/eps + 1e-9          # eq:tilt (all pairs independent here)
            ok &= K*eps - 1/(K*eps) > (1-eps**2-2*eps**3)/(6*(2+(n-2)/n)) - 1e-12   # eq:second-moment
        # localisation for points
        for (i, j), sv, tv in zip(combinations(range(n), 2), s, tau):
            ok &= abs(t[i]-tv) <= sv+1e-12 and abs(t[j]-tv) <= sv+1e-12
        # two-caps claim, L and U
        Ls = np.sort(s+delta)[::-1]; Us = np.sort(s-delta)[::-1]
        for arr, base in ((Ls, 1+m0), (Us, 1-m0)):
            j = 1
            while (2*j-1)*eps < base:
                ok &= len(arr) >= j and arr[j-1] >= base-(2*j-1)*eps - 1e-9
                j += 1
        if eps < 1:
            ok &= np.sum(s**2+delta**2) > (1-eps**2-2*eps**3)/(6*eps) - 1e-12
        thta = (n-2)/(n*1)
        ok &= np.sum(delta**2) <= (1+thta)*np.sum(s**2) + 1e-12   # lem:incidences (no dependent pairs)
        if not ok:
            fails += 1; print("FAIL", trial, idx, n, eps)
print(f"floating-point sanity: {trials} (config, v) pairs, {fails} failures")
