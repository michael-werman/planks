"""FLOATING POINT. Implements the normalisation of Appendix C literally on 20000 random tetrahedra in B^3 (vertices
uniform in the ball, and a batch with vertices on the sphere) and checks: p in D, (N), (O1)-(O3), (F), the inverse
St formula, and that each normalised plane is the image of an original facet plane under one orthogonal map g
(up to sign)."""
import numpy as np, itertools
rng = np.random.default_rng(3)
def ball(n, sphere=False):
    v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    return v if sphere else v * rng.random((n, 1)) ** (1 / 3)
bad = 0; maxerr = 0
for t in range(20000):
    V = ball(4, sphere=(t % 2 == 0))
    planes = []
    for i in range(4):
        A = V[[j for j in range(4) if j != i]]
        u = np.cross(A[1] - A[0], A[2] - A[0]); u /= np.linalg.norm(u); planes.append((u, u @ A[0], i))
    # relabel
    best = min(itertools.combinations(range(4), 2), key=lambda ij: abs(planes[ij[0]][0] @ planes[ij[1]][0]))
    i, j = best
    if abs(planes[i][1]) < abs(planes[j][1]): i, j = j, i
    k, l = [x for x in range(4) if x not in best]
    if abs(planes[k][1]) < abs(planes[l][1]): k, l = l, k
    P = [list(planes[x]) for x in (i, j, k, l)]
    if P[0][1] < 0: P[0][0], P[0][1] = -P[0][0], -P[0][1]
    # rotation g1 taking u1 to e3 (Householder-type reflection composed to a rotation; any orthogonal map is allowed)
    u1 = P[0][0]; e3 = np.array([0, 0, 1.])
    w = u1 - e3
    G = np.eye(3) if np.linalg.norm(w) < 1e-14 else np.eye(3) - 2 * np.outer(w, w) / (w @ w)
    for q in P: q[0] = G @ q[0]
    for q in P[1:]:
        if q[0][2] < 0: q[0], q[1] = -q[0], -q[1]
    ang = np.arctan2(P[1][0][1], P[1][0][0]); c, s = np.cos(-ang), np.sin(-ang)
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); G = R @ G
    for q in P: q[0] = R @ q[0]
    if P[2][0][1] < 0:
        Fm = np.diag([1, -1, 1.]); G = Fm @ G
        for q in P: q[0] = Fm @ q[0]
    m = [q[1] for q in P]; U = [q[0] for q in P]
    ab = [(u[0] / (1 + u[2]), u[1] / (1 + u[2])) for u in U]
    p = [m[0], m[1], m[2], m[3], ab[1][0], ab[2][0], ab[2][1], ab[3][0], ab[3][1]]
    lo = [0, -1, -1, -1, 0, -1, 0, -1, -1]; tol = 1e-12
    ok = all(lo[x] - tol <= p[x] <= 1 + tol for x in range(9)) and abs(ab[1][1]) < 1e-12
    ok &= all(a * a + b * b <= 1 + tol for a, b in ab[1:])
    ok &= all(abs(U[x] @ U[y]) >= U[0] @ U[1] - tol for x, y in itertools.combinations(range(4), 2))
    ok &= abs(U[0] @ U[1] - (1 - p[4]**2) / (1 + p[4]**2)) < 1e-12
    ok &= m[0] >= abs(m[1]) - tol and abs(m[2]) >= abs(m[3]) - tol
    def St(a, b): r = a*a + b*b; return np.array([2*a, 2*b, 1 - r]) / (1 + r)
    ok &= all(np.linalg.norm(St(*ab[x]) - U[x]) < 1e-9 for x in range(1, 4))
    # each normalised plane = g(original) up to sign; vertex g(V) lies on 3 normalised planes (F)
    GV = V @ G.T
    for x, (u, mm, idx) in zip(range(4), [(U[y], m[y], P[y][2]) for y in range(4)]):
        res = [abs(GV[v] @ u - mm) for v in range(4) if v != idx]
        maxerr = max(maxerr, max(res))
    ok &= abs(np.linalg.det(G)) - 1 < 1e-12
    bad += not ok
print('failures:', bad, ' max residual of g(vertices) on normalised planes:', maxerr)
