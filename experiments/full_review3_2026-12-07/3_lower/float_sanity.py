# FLOATING-POINT sanity check (not a certificate): random point sets in B^2, rho estimated
# from below on a grid (conservative for the tested inequalities), then Lemmas two-caps,
# incidences, tilt and second-moment tested; also localisation at grid points.
import numpy as np, itertools, math
rng = np.random.default_rng(7)
d = 2
g = np.linspace(-1, 1, 401)
G = np.array([(a, b) for a in g for b in g if a*a+b*b <= 1])
th = np.linspace(0, 2*np.pi, 4000, endpoint=False)
G = np.vstack([G, np.c_[np.cos(th), np.sin(th)]])
bad = {"twocaps": 0, "incid": 0, "tilt": 0, "secmom": 0, "loc": 0}
tests = 0
for trial in range(300):
    n = rng.integers(3, 7)
    scale = rng.choice([1.0, 0.3, 0.05])
    P = rng.normal(size=(n, 2)); P = P/np.maximum(1, np.linalg.norm(P, axis=1))[:, None]*scale*rng.random()**0.0
    P = P/np.maximum(1, np.linalg.norm(P, axis=1, keepdims=True))
    hyps = []
    for F in itertools.combinations(range(n), 2):
        a, b = P[F[0]], P[F[1]]
        dv = b-a
        if np.linalg.norm(dv) < 1e-12: continue
        u = np.array([-dv[1], dv[0]])/np.linalg.norm(dv); m = u@a
        hyps.append((F, u, m))
    K = math.comb(n, 2)
    D = np.min(np.abs(np.stack([G@u-m for _, u, m in hyps])), axis=0)
    eps = D.max()  # lower estimate of rho
    # v maximising sum |<u,v>| (grid over angles)
    vs = np.c_[np.cos(th), np.sin(th)]
    S = np.sum(np.abs(np.stack([vs@u for _, u, _ in hyps])), axis=0)
    for v in [vs[S.argmax()], vs[rng.integers(len(vs))]]:
        tests += 1
        t = P@v; m0 = t.mean()
        sF, dF, gF = [], [], []
        for F, u, m in hyps:
            c = u@v
            if c < 0: u, m, c = -u, -m, -c
            s = math.sqrt(max(0, 1-c*c)); tau = m*c
            sF.append(s); dF.append(m0-tau); gF.append(1-c)
            for p in F:
                if abs(t[p]-tau) > s+1e-9: bad["loc"] += 1
            # localisation for grid points within eps
            close = np.abs(G@u-m) <= eps
            if np.any(np.abs(G[close]@v-tau) > s+eps+1e-9): bad["loc"] += 1
        nd = K-len(hyps)
        sF_all = np.array(sF+[1.0]*nd); dF_all = np.array(dF+[m0]*nd); gF_all = np.array(gF+[1.0]*nd)
        # distinct hyperplanes for two-caps (dedupe)
        seen = {}
        for (F, u, m), s, dd in zip(hyps, sF, dF):
            key = tuple(np.round(np.r_[u*np.sign(u[np.argmax(np.abs(u))]), m*np.sign(u[np.argmax(np.abs(u))])], 9))
            seen[key] = s*s+dd*dd
        if eps < 1 and sum(seen.values()) <= (1-eps**2-2*eps**3)/(6*eps): bad["twocaps"] += 1
        theta = (n-d)/(n*(d-1))
        if np.sum(dF_all**2) > (1+theta)*np.sum(sF_all**2)+1e-9: bad["incid"] += 1
        if v is vs[S.argmax()]:
            if np.sum(gF_all) > K-1/D.max()+1e-6*0 + 1e-3: bad["tilt"] += 1  # eps underestimated: K-1/eps_est <= K-1/eps
        if K*eps-1/(K*eps) <= (1-eps**2-2*eps**3)/(6*(2+theta)): bad["secmom"] += 1
print("FLOAT sanity, tests:", tests, "violations:", bad)
