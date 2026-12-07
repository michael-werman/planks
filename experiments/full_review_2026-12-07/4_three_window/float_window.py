# FLOATING-POINT tests of lem:W(a), lem:opposite-caps, prop:window (not certificates).
import numpy as np, math
rng = np.random.default_rng(3)
asin = np.arcsin
# lem:W(a)
for K in range(3, 12):
    s = math.sin(math.pi/(2*K)); mu = 2*math.sqrt(K)/(K+1) - s
    t = np.linspace(0, mu, 20001)
    W = math.pi - (K-1)*asin(s+t) - (K+1)*asin(s-t)
    assert W.min() > -1e-12, (K, W.min())
print("W_K >= 0 on [0, 2sqrtK/(K+1)-s], K=3..11: ok")
# lem:opposite-caps: random m, labelling, ell with sum exactly pi
for K in range(3, 8):
    s = math.sin(math.pi/(2*K)); mu = min(2*math.sqrt(K)/(K+1) - s, 1-s-1e-9)
    worst = 9
    for _ in range(20000):
        m = rng.uniform(-mu, mu, K) * (rng.random() < 0.5 and 1 or rng.random())
        iota = rng.permutation(K); zeta = rng.choice([-1, 1], K)
        ell = rng.dirichlet(np.ones(K)*rng.uniform(0.2, 5)) * math.pi
        z2 = np.concatenate([zeta, -zeta]); io2 = np.concatenate([iota, iota]); l2 = np.concatenate([ell, ell])
        beta = asin(s + z2*m[io2])
        Phi = [l2[j] - beta[j] - beta[(j+K+1) % (2*K)] for j in range(2*K)]
        worst = min(worst, max(Phi))
    print(f"K={K}: min over trials of max_j Phi_j = {worst:.3e}")
# prop:window: hyperplanes at the bound M+alpha = s cos/(1+cos); max over sphere of min dist >= s ?
def sphere_pts(d, n):
    x = rng.standard_normal((n, d)); return x/np.linalg.norm(x, axis=1, keepdims=True)
for d in [2, 3, 4]:
    K = d+1; s = math.sin(math.pi/(2*K)); B = s*math.cos(math.pi/K)/(1+math.cos(math.pi/K))
    worst = 9
    for trial in range(300 if d > 2 else 2000):
        lam = rng.random(); M = lam*B; alpha = B - M
        e = np.linalg.qr(rng.standard_normal((d, d)))[0]
        U = []; m = []
        for k in range(K):
            qk = math.cos(k*math.pi/K)*e[:, 0] + math.sin(k*math.pi/K)*e[:, 1]
            p = rng.standard_normal(d); p *= alpha*rng.uniform(0.8, 1)/np.linalg.norm(p)
            u = qk + p; u /= np.linalg.norm(u)
            if np.linalg.norm(u - qk) > alpha:   # renormalising may move it; shrink
                u = qk + 0.5*p; u /= np.linalg.norm(u)
            sg = rng.choice([-1, 1]); U.append(sg*u); m.append(rng.choice([-1, 1])*M*rng.uniform(0.8, 1))
        U = np.array(U); m = np.array(m)
        X = sphere_pts(d, 200000 if d > 2 else 20000)
        val = (np.abs(X@U.T - m)).min(1).max()
        worst = min(worst, val - s)
    print(f"d={d}: min over trials of (max_sphere min_k dist - s) = {worst:.3e}  (sampled; negative small = sampling error)")
