# FLOATING POINT exploration only. Tests each inequality of the two-cap argument in proof_improved.md
# on random / near-degenerate configurations (d = 2, 3). rho(P) is estimated by sampling + Nelder-Mead
# (an estimate from below), so this is evidence, not proof.
import numpy as np, itertools
from math import comb
from scipy.optimize import minimize
rng = np.random.default_rng(7)

def hyperplanes(P):
    d = P.shape[1]; Hs = []; subs = []
    for S in itertools.combinations(range(len(P)), d):
        Q = P[list(S)]; A = (Q[1:] - Q[0]).reshape(d-1, d)
        _, sv, Vt = np.linalg.svd(A)
        if sv.min() < 1e-12: subs.append((S, None)); continue
        u = Vt[-1]; m = u @ Q[0]
        subs.append((S, (u, m)))
        if not any((np.allclose(u, h[0]) and abs(m-h[1]) < 1e-12) or (np.allclose(u, -h[0]) and abs(m+h[1]) < 1e-12) for h in Hs):
            Hs.append((u, m))
    return Hs, subs

def rho_est(P, Hs, nsamp=40000):
    d = P.shape[1]; U = np.array([h[0] for h in Hs]); m = np.array([h[1] for h in Hs])
    X = rng.normal(size=(nsamp, d)); X /= np.linalg.norm(X, axis=1)[:, None]; X *= rng.random(nsamp)[:, None]**(1/d)
    Bd = rng.normal(size=(nsamp//4, d)); Bd /= np.linalg.norm(Bd, axis=1)[:, None]; X = np.vstack([X, Bd])
    f = lambda Y: np.min(np.abs(Y @ U.T - m), axis=1)
    vals = f(X); best = vals.max()
    for i in np.argsort(-vals)[:30]:
        g = lambda z: -f((z/max(1, np.linalg.norm(z)))[None])[0]
        r = minimize(g, X[i], method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-13, 'maxiter': 4000})
        best = max(best, -r.fun)
    return best

def Mmax(Hs, d):
    U = np.array([h[0] for h in Hs])
    if d == 2:
        th = np.linspace(0, np.pi, 200001); V = np.stack([np.cos(th), np.sin(th)], 1)
    else:
        V = rng.normal(size=(200000, d)); V /= np.linalg.norm(V, axis=1)[:, None]
    v = V[np.abs(V @ U.T).sum(1).argmax()]
    r = minimize(lambda z: -np.abs(U @ (z/np.linalg.norm(z))).sum(), v, method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-13})
    return -r.fun, r.x/np.linalg.norm(r.x)

def F(a, r):
    j = np.arange(1, int(a/(2*r)) + 3); x = a - (2*j-1)*r
    return (np.maximum(x, 0)**2).sum()

def analyse(P, label):
    n, d = P.shape; K = comb(n, d); th = (n-d)/(n*(d-1))
    Hs, subs = hyperplanes(P); r = rho_est(P, Hs); M, v = Mmax(Hs, d)
    t = P @ v; tb = t.mean(); kap = K*r; eps = 1 - 1/kap
    a_S = []; s2_S = []
    for S, h in subs:
        if h is None: a_S.append(0.0); s2_S.append(1.0)
        else: a = abs(h[0] @ v); a_S.append(a); s2_S.append(1 - a*a)
    sig2 = np.mean(s2_S)
    L = []; U = []; sd = 0
    for u, m in Hs:
        a = u @ v
        if a < 0: u, m, a = -u, -m, -a
        tau = m*a; s = np.sqrt(max(0, 1 - a*a)); dl = tb - tau
        L.append(s + dl); U.append(s - dl); sd += s*s + dl*dl
    L = np.sort(L)[::-1]; U = np.sort(U)[::-1]; tol = 1e-6
    ok = {}
    ok['capL'] = all(L[j-1] >= 1 + tb - (2*j-1)*r - tol for j in range(1, len(L)+1) if (2*j-1)*r < 1 + tb)
    ok['capU'] = all(U[j-1] >= 1 - tb - (2*j-1)*r - tol for j in range(1, len(U)+1) if (2*j-1)*r < 1 - tb)
    lhs2 = (np.maximum(L, 0)**2).sum() + (np.maximum(U, 0)**2).sum()
    ok['LU<=2(s2+d2)'] = lhs2 <= 2*sd + 1e-12
    ok['sum<=(2+th)Ksig2'] = sd <= (2+th)*K*sig2 + 1e-12
    ok['sig2<=eps(2-eps)'] = sig2 <= eps*(2-eps) + tol
    f = r*F(1, r)
    ok['main'] = kap - 1/kap >= f/(2+th) - tol
    print(f"{label:24s} n={n} d={d} K={K:3d} Krho={kap:.4f} kap-1/kap={kap-1/kap:.4f} f/(2+th)={f/(2+th):.4f} "
          f"2F(1)={2*F(1,r):.3f} LU={lhs2:.3f} 2sum={2*sd:.3f} 2(2+th)Ks2={2*(2+th)*K*sig2:.3f} "
          + ("OK" if all(ok.values()) else "FAIL " + str([k for k in ok if not ok[k]])))
    return all(ok.values())

allok = True
for n in [3, 4, 5, 6, 8]:
    for _ in range(3):
        P = rng.normal(size=(n, 2)); P /= np.linalg.norm(P, axis=1)[:, None]; P *= rng.random(n)[:, None]**0.5
        allok &= analyse(P, "random disc")
for n in [3, 4, 5, 6, 8, 10]:
    for e in [0.3, 0.05, 0.01]:
        x = np.linspace(-0.95, 0.95, n); y = e*rng.normal(size=n); P = np.stack([x, y], 1)
        P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
        allok &= analyse(P, f"near-collinear e={e}")
for n in [3, 4, 5, 6, 7, 9]:
    a = 2*np.pi*np.arange(n)/n; allok &= analyse(np.stack([np.cos(a), np.sin(a)], 1), "regular polygon")
for k in [2, 3, 4]:
    x = np.linspace(-0.8, 0.8, k); P = np.vstack([np.stack([x, 0.3+0*x], 1), np.stack([x, -0.3+0*x], 1)])
    allok &= analyse(P, "two rows")
for n in [4, 5, 6]:
    for _ in range(2):
        P = rng.normal(size=(n, 3)); P /= np.linalg.norm(P, axis=1)[:, None]; P *= rng.random(n)[:, None]**(1/3)
        allok &= analyse(P, "random ball d=3")
    P = np.zeros((n, 3)); P[:, 0] = np.linspace(-.9, .9, n); P[:, 1] = rng.normal(size=n)*.5; P[:, 2] = rng.normal(size=n)*.02
    P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
    allok &= analyse(P, "near-planar d=3")
print("ALL OK" if allok else "SOME FAIL")
