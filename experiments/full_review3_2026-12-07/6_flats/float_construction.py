# FLOATING POINT sanity check (not a certificate) of Prop flats-constr for small (d,j,M):
# builds P_s, computes sin(phi_*) for the transversal directions w_T (sampling), and the covering radius
# in the ball of the transversal flats for small s (sampling of the sphere and of interior shells).
import numpy as np, itertools, math
rng = np.random.default_rng(0)
def build(d, j, M, s, eta=0.2):
    m = d-j+1
    nu = (M**(j+1)-1)/2
    G = list(itertools.product(range(M), repeat=m-1))
    B = [[np.array([g[h]-nu for h in range(m-1)]+[nu]) for g in G]]
    for l in range(1, j+1):
        B.append([np.array([M**l*g[h] for h in range(m-1)]+[0.0]) for g in G])
    c = [1/np.prod([l-lp for lp in range(j+1) if lp != l]) for l in range(j+1)]
    t = [eta*np.array([l**k for k in range(1, j)], float) for l in range(j+1)]
    S = lambda v, i: np.roll(v, i)
    pts = set(); trans = []
    for i in range(m):
        groups = [[np.concatenate([t[l], s*S(b, i)/c[l]]) for b in B[l]] for l in range(j+1)]
        for g in groups:
            for p in g: pts.add(tuple(np.round(p, 12)))
        for combo in itertools.product(*[range(len(B[l])) for l in range(j+1)]):
            Y = np.array([groups[l][combo[l]] for l in range(j+1)])
            w = S(sum(B[l][combo[l]] for l in range(j+1)), i)
            trans.append((Y, w))
    return np.array(sorted(pts)), trans
def dist_to_flats(X, flats):
    best = np.full(len(X), np.inf)
    for (o, Qb) in flats:
        Z = X-o
        r = Z - (Z@Qb)@Qb.T
        best = np.minimum(best, np.linalg.norm(r, axis=1))
    return best
def flat_of(Y):
    o = Y[0]; V = (Y[1:]-o).T
    Qb, R = np.linalg.qr(V); assert abs(np.prod(np.diag(R))) > 1e-14
    return o, Qb
def samples(d, N):
    X = rng.normal(size=(N, d)); X /= np.linalg.norm(X, axis=1)[:, None]
    return np.vstack([X, X*0.7, X*0.4])
for (d, j, M) in [(3,1,2),(4,2,2),(4,1,2),(3,1,3)]:
    m = d-j+1; theta = math.sqrt(m-1)/(M**(j+1)-1)
    pts, trans = build(d, j, M, 1e-3)
    assert np.all(np.linalg.norm(pts, axis=1) <= 1)
    # sin phi_* from directions w_T (sampling v on S^{m-1})
    W = np.array([w/np.linalg.norm(w) for _, w in trans])
    V = rng.normal(size=(200000, m)); V /= np.linalg.norm(V, axis=1)[:, None]
    cosang = np.max(np.abs(V@W.T), axis=1); sinphi = math.sqrt(max(0, 1-np.min(cosang)**2))
    # covering radius of the transversal flats, small s, sampling ball
    X = samples(d, 20000)
    flats = [flat_of(Y) for Y, _ in trans]
    rad = np.max(dist_to_flats(X, flats))
    print(f"d={d} j={j} M={M}: n_M={m*(j+1)*M**(m-1)} distinct pts={len(pts)} theta_M={theta:.4f} "
          f"sin(phi*)~{sinphi:.4f} cover radius(s=1e-3, sampled)~{rad:.4f}")
