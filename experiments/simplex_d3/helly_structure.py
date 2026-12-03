#!/usr/bin/env python3
"""FLOATING POINT analysis (not a proof): where is the best face, in terms of the tetrahedron the four planes bound?
Four planes in general position bound a tetrahedron Delta; sigma0 = sign pattern of its interior (eps_i = sign of
<x,u_i> - m_i inside). The 14 admissible faces (eps != ±sigma0, Remark in local_lemma.md) are the unbounded regions
of the affine arrangement: k = Hamming(eps, sigma0) = 1 (beyond facet i), 2 (beyond edge ij: the vertical wedge of the
interior dihedral angle delta_ij), 3 (beyond vertex l: the vertical cone). Reports, per configuration set:
type of the best face, of the R1 / centre faces, vertex norms, whether the centre is inside Delta, and for edge faces
whether the best one is the edge with the largest interior dihedral angle / farthest from or closest to the origin.
Usage: python3 helly_structure.py N Mmax seed | tetra N seed (random genuine tetrahedra, vertices in B^3)
       | advtetra RULE seed maxiter (RULE in R1, R3, maxdih: minimise the picked face margin over genuine tetrahedra)"""
import sys, glob, json, math, itertools, numpy as np
import relaxed as R
from helly_rules import faces, pick, rand_P

def tetra(U, m):
    V = np.array([np.linalg.solve(U[[i for i in range(4) if i != l]], m[[i for i in range(4) if i != l]]) for l in range(4)])
    g = V.mean(0); sig0 = np.sign(U @ g - m)
    n = -sig0[:, None] * U                     # outward unit normals
    dih = {(i, j): math.pi - math.acos(np.clip(n[i] @ n[j], -1, 1)) for i, j in R.PAIRS}
    # edge ij = line through the two vertices not in {i, j}'s opposite: vertices l not in {i,j}
    edist = {}
    for i, j in R.PAIRS:
        a, b = [V[l] for l in range(4) if l not in (i, j)]
        d = b - a; d /= np.linalg.norm(d); p = a - (a @ d) * d; edist[(i, j)] = np.linalg.norm(p)
    return V, sig0, dih, edist, bool(np.all(sig0 * (0 - m) > 0))

def describe(U, m):
    try: return _describe(U, m)
    except (ValueError, np.linalg.LinAlgError): return None

def _describe(U, m):
    V, sig0, dih, edist, cin = tetra(U, m)
    fs = faces(U, m); best = max(fs, key=lambda f: f['wm']); r1 = pick(fs, 'R1', m)
    def kind(f):
        diff = tuple(np.nonzero(f['e'] != sig0)[0]); return len(diff), diff
    kb, db = kind(best); out = dict(R1=r1['wm'], R3=pick(fs, 'R3', m)['wm'], kbest=kb, k_R1=kind(r1)[0], R1_ok=r1['wm'] >= 0, cin=cin,
                                    vmax=float(np.max(np.linalg.norm(V, axis=1))), F=best['wm'])
    edge_faces = [f for f in fs if kind(f)[0] == 2]
    be = max(edge_faces, key=lambda f: f['wm']); de = kind(be)[1]
    out['best_edge_ok'] = be['wm'] >= 0
    out['edge_is_maxdih'] = de == max(dih, key=dih.get)
    out['edge_is_far'] = de == max(edist, key=edist.get); out['edge_is_near'] = de == min(edist, key=edist.get)
    for nm, key in (('maxdih', max(dih, key=dih.get)), ('far', max(edist, key=edist.get)), ('near', min(edist, key=edist.get))):
        f = [f for f in edge_faces if kind(f)[1] == key][0]; out['rule_' + nm] = f['wm']
    out['ngood_k'] = {k: sum(f['wm'] >= 0 for f in fs if kind(f)[0] == k) for k in (1, 2, 3)}
    return out

def summary(name, rows):
    nbad = sum(r is None for r in rows); rows = [r for r in rows if r is not None]
    if nbad: print(f'[{name}] {nbad} degenerate configs skipped (vertices undefined)')
    n = len(rows); c = lambda p: sum(1 for r in rows if p(r))
    print(f'[{name}] n={n}  min F-s={min(r["F"] for r in rows):.4f}')
    print(f'  best face type k=1/2/3: {c(lambda r: r["kbest"]==1)}/{c(lambda r: r["kbest"]==2)}/{c(lambda r: r["kbest"]==3)};'
          f'  R1 face type k=1/2/3: {c(lambda r: r["k_R1"]==1)}/{c(lambda r: r["k_R1"]==2)}/{c(lambda r: r["k_R1"]==3)}; R1 fails {c(lambda r: not r["R1_ok"])}')
    print(f'  centre inside Delta: {c(lambda r: r["cin"])};  max vertex norm: median {np.median([r["vmax"] for r in rows]):.2f}, max {max(r["vmax"] for r in rows):.2f}')
    print(f'  some edge face good: {c(lambda r: r["best_edge_ok"])};  configs with a good face of type k=1/2/3: '
          f'{c(lambda r: r["ngood_k"][1]>0)}/{c(lambda r: r["ngood_k"][2]>0)}/{c(lambda r: r["ngood_k"][3]>0)}')
    for nm in ('maxdih', 'far', 'near'):
        v = [r['rule_' + nm] for r in rows]
        print(f'  edge rule "{nm}": fails {sum(x < -1e-12 for x in v)}, worst {min(v):.4f}')

def planes_from_points(P):
    U, m = [], []
    for l in range(4):
        a, b, c = [P[i] for i in range(4) if i != l]; u = np.cross(b - a, c - a); u /= np.linalg.norm(u)
        U.append(u); m.append(u @ a)
    return np.array(U), np.array(m)

def rand_tetra(rng, on_sphere):
    P = rng.normal(size=(4, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    if not on_sphere: P *= rng.uniform(0, 1, 4)[:, None] ** (1 / 3)
    return planes_from_points(P)

def advtetra(rule, seed, maxiter):
    from scipy.optimize import differential_evolution
    def pts(z):
        P = z.reshape(4, 3); n = np.linalg.norm(P, axis=1)
        return P / np.maximum(n, 1)[:, None]          # points outside the unit ball are projected onto S^2
    def obj(z):
        P = pts(z)
        if abs(np.linalg.det(P[1:] - P[0])) < 1e-9: return 10.0
        d = describe(*planes_from_points(P))
        return 10.0 if d is None else d['rule_maxdih' if rule == 'maxdih' else rule]
    res = differential_evolution(obj, [(-1.2, 1.2)] * 12, seed=seed, maxiter=maxiter, popsize=10, polish=False, tol=1e-12)
    P = pts(res.x); d = describe(*planes_from_points(P))
    print(f'advtetra {rule} seed={seed}: min picked-face margin {res.fun:.5f}; F-s={d["F"]:.5f}; R1={d["R1"]:.5f} '
          f'R3={d["R3"]:.5f} maxdih={d["rule_maxdih"]:.5f}; best type k={d["kbest"]}; |P|={np.round(np.linalg.norm(P, axis=1), 3).tolist()}', flush=True)
    json.dump(dict(rule=rule, seed=seed, value=res.fun, P=P.tolist()), open(f'tadv_{rule}_s{seed}.json', 'w'))

if __name__ == '__main__' and sys.argv[1] == 'advtetra':
    advtetra(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])); sys.exit()

if __name__ == '__main__' and sys.argv[1] == 'tetra':
    N, seed = int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
    for on in (True, False):
        summary(f'random tetrahedra, vertices {"on S^2" if on else "in B^3"}', [describe(*rand_tetra(rng, on)) for _ in range(N)])
    sys.exit()

if __name__ == '__main__':
    N, Mmax, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed)
    summary(f'random (P), Mmax={Mmax}', [describe(*rand_P(rng, Mmax)) for _ in range(N)])
    for pat in ('hadv_*.json', 'g3adv_*.json', 'g2adv_*.json'):
        rows = [describe(np.array(d['U']), np.array(d['m'])) for d in (json.load(open(f)) for f in sorted(glob.glob(pat)))]
        if rows: summary(pat, rows)
