# FLOATING-POINT sanity checks (not certificates) for packet 3_lower, d=2.
# rho(P) is estimated from BELOW by sampling the disc; each tested inequality is monotone in eps in the
# direction that makes a lower estimate of rho the more stringent test.
import numpy as np
from itertools import combinations
from math import comb, pi, asin, acos, sqrt
rng = np.random.default_rng(7)

# sample points of the disc (polar grid incl. boundary)
R = np.concatenate([np.linspace(0, 1, 160)])
T = np.linspace(0, 2*pi, 720, endpoint=False)
RR, TT = np.meshgrid(R, T)
S = np.stack([(RR*np.cos(TT)).ravel(), (RR*np.sin(TT)).ravel()], 1)

def lines(P):
    out = {}
    for i, j in combinations(range(len(P)), 2):
        dvec = P[j]-P[i]
        if np.linalg.norm(dvec) < 1e-14: continue
        u = np.array([-dvec[1], dvec[0]]); u /= np.linalg.norm(u)
        m = u @ P[i]
        if u[0] < 0 or (u[0] == 0 and u[1] < 0): u, m = -u, -m
        key = (round(u[0], 12), round(u[1], 12), round(m, 12))
        out[key] = (u, m)
    return list(out.values())

def rho_lb(P):
    L = lines(P)
    U = np.array([u for u, m in L]); M = np.array([m for u, m in L])
    D = np.abs(S @ U.T - M)
    return D.min(1).max(), L

def check(P):
    n = len(P); d = 2; K = comb(n, d)
    eps, L = rho_lb(P)
    th = (n-d)/(n*(d-1))
    res = {}
    # Lemma second-moment
    res['secmom'] = K*eps - 1/(K*eps) > (1-eps**2-2*eps**3)/(6*(2+th))
    # Lemma two-caps for several unit v (holds for every v)
    okc = True
    for ang in rng.uniform(0, 2*pi, 8):
        v = np.array([np.cos(ang), np.sin(ang)])
        m0 = (P @ v).mean()
        tot = 0
        for u, m in L:
            c = u @ v
            if c < 0: u, m, c = -u, -m, -c
            s = sqrt(max(0, 1-c*c)); tau = m*c
            tot += s*s + (m0-tau)**2
        if eps < 1:
            okc &= tot > (1-eps**2-2*eps**3)/(6*eps)
    res['twocaps'] = okc
    # Prop nearcentral: sum w_eps(dist) >= pi  (w increasing in eps, so lower estimate is stringent)
    if eps < 1:
        w = lambda mu: acos(min(1, mu-eps)) - acos(min(1, mu+eps))
        res['nearcentral'] = sum(w(abs(m)) for u, m in L) >= pi - 1e-9
    # Bang
    res['bang'] = K*eps >= 1 - 1e-9
    return eps, res

bad = 0; cnt = 0
for n in [3, 4, 5, 6]:
    for trial in range(150):
        mode = trial % 3
        if mode == 0:
            P = rng.uniform(-1, 1, (n, 2)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
        elif mode == 1:   # small cluster near the centre
            P = 0.01*rng.normal(size=(n, 2))
        else:             # cluster near a random point
            P = rng.uniform(-0.5, 0.5, 2) + 0.05*rng.normal(size=(n, 2))
        eps, res = check(P)
        cnt += 1
        if not all(res.values()):
            bad += 1; print('VIOLATION', n, eps, res)
print('random configs tested:', cnt, 'violations:', bad)

# Square of the Remark
h = 1/sqrt(10+4*sqrt(2))
P = np.array([[h, h], [h, -h], [-h, h], [-h, -h]])
e, _ = rho_lb(P)
print('square: rho_lb =', e, ' h =', h, ' (rho_lb <= h expected, ~equal)')
# fine check: max over a dense disc grid
xs = np.linspace(-1, 1, 2001); X, Y = np.meshgrid(xs, xs); Z = np.stack([X.ravel(), Y.ravel()], 1)
Z = Z[(Z**2).sum(1) <= 1]
L = lines(P); U = np.array([u for u, m in L]); M = np.array([m for u, m in L])
print('square: dense grid max-min =', np.abs(Z @ U.T - M).min(1).max())

# Near-central regular configuration (fig. sums): b=(0,1,2,4) on a tiny circle -> rho -> sin(pi/12)
r = 1e-4
P = np.array([[r*np.cos(2*pi*b/6), r*np.sin(2*pi*b/6)] for b in (0, 1, 2, 4)])
print('tiny (0,1,2,4)/6 cluster rho_lb =', rho_lb(P)[0], ' sin(pi/12)=', np.sin(pi/12))

# arcsin facts
ys = np.linspace(0, 1, 100001)
print('2 arcsin y <= pi y on [0,1]:', bool(np.all(2*np.arcsin(ys) <= pi*ys + 1e-15)))
# f_eps nondecreasing on [0,1-eps]
okm = True
for e in [0.01, 0.2, 0.5, 0.9]:
    mu = np.linspace(0, 1-e, 20001)
    f = np.arccos(mu-e) - np.arccos(np.minimum(1, mu+e))
    okm &= bool(np.all(np.diff(f) >= -1e-12)) and abs(f.max() - 2*np.arcsin(np.sqrt(e))) < 1e-9
print('f_eps nondecreasing and max = 2 arcsin sqrt eps (float):', okm)
