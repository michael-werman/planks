#!/usr/bin/env python3
"""FLOATING POINT (numpy float64; spot checks with mpmath at 50 digits). Not a proof.

The set where the first-order coefficient D vanishes, and the second order near it (d = 3), for the degenerating
tetrahedra p_k(r) = t_k w + r e_k (w = e_3, e_k horizontal, read as complex numbers).

Reduced tetrahedron. Q = conv{(e_k, t_k)} is the image of P(r) under diag(1/r, 1/r, 1). The facet plane i of P(r) is
<n_i, x_h> + r tau_i z = r mu_i, where <n_i, y> + tau_i z = mu_i (|n_i| = 1) is the facet plane i of Q. So (n_i, tau_i,
mu_i) are EXACT facet data of Q (no expansion), and min over horizontal translations alpha of D = 0 iff
mu_i + <n_i, alpha> = 0 for all i, i.e. iff the four facet planes of Q pass through the common point (-alpha, 0).
For a nondegenerate tetrahedron Q this never happens (three facet planes meet only at a vertex, which is not on the
fourth). Hence the zero set {min_alpha D = 0} is EMPTY (also when vertical shifts of t are allowed).

Explicit description used below:
 * z_i = second divided difference of e on {t_k : k != i}; the recursion for divided differences gives
   z_i = Z - t_i T (Z, T complex), so the z_i are collinear points on a line l, met by the four limit lines; evenly
   spaced limit directions (angles i pi/4 for facet i) <=> t is a projective image of tan(i pi/4 - psi): the cross ratio
   (t1, t3; t2, t4) = -1, i.e. (t1 + t3)(t2 + t4) = 2 (t1 t3 + t2 t4)  [the hypersurface det4(t) = 0 of local_D.py,
   for its facet/angle assignment]. Modulo affine maps of t the curve is parametrised by psi in (0, pi/4).
 * representative e_k = A t_k^2 + B t_k^3 + alpha + beta t_k with T = B, Z = A + B (t1+...+t4); then
   mu_i = <n_i, B> prod_{k != i} t_k + <n_i, alpha>  (checked below).
 * moduli of D: psi, the vertical shift g of t (any g is realised after scaling t by lambda, which leaves D unchanged),
   alpha (translation); beta is a rotation (no effect). Normalisation |e0|_2 = 1, e0 = projection of e off span{1, t}.

Usage: python3 second_order.py  > log_second_order.txt
"""
import sys, math, time, io, contextlib
import numpy as np
import mpmath as mp
from scipy.optimize import linprog, minimize
from rho_fast import rho
S8 = math.sin(math.pi / 8)
PHI = np.arange(4) * math.pi / 4


# ---------------------------------------------------------------- curve, facet data, LP for min D
def curve_point(psi, rot=0.3137):
    """t on the harmonic curve (normalised: mean 0, max|t| = 1) and e0 (|e0|_2 = 1, orthogonal to span{1,t}),
    rotated by the generic angle rot (avoids the normal-orientation ambiguity at angle 0 mod pi)."""
    t = np.tan(PHI - psi); t = t - t.mean(); t = t / np.abs(t).max()
    M = np.array([[-math.sin(p), math.cos(p), math.sin(p) * ti, -math.cos(p) * ti] for p, ti in zip(PHI, t)])
    v = np.linalg.svd(M)[2][-1]
    Z = v[0] + 1j * v[1]; B = v[2] + 1j * v[3]; A = Z - B * t.sum()
    e = A * t ** 2 + B * t ** 3
    K = np.column_stack([np.ones(4), t]); e0 = (np.eye(4) - K @ np.linalg.pinv(K)) @ e
    return t, e0 / np.linalg.norm(e0) * np.exp(1j * rot), (Z, B, A)


def facets_Q(t, e):
    """rows (nx, ny, tau, mu) of the facets of Q = conv{(e_k, t_k)}, |n| = 1."""
    out = []
    for i in range(4):
        M = np.array([[e[k].real, e[k].imag, t[k], -1.0] for k in range(4) if k != i])
        v = np.linalg.svd(M)[2][-1]; out.append(v / math.hypot(v[0], v[1]))
    return np.array(out)


def ordered(F):
    ang = np.arctan2(F[:, 1], F[:, 0]); flip = (ang < 0) | (ang >= math.pi)
    F = F.copy(); F[flip] *= -1
    ang = np.mod(np.arctan2(F[:, 1], F[:, 0]), math.pi); o = np.argsort(ang)
    return F[o], ang[o]


def D_formula(mu):
    return 0.5 * max(abs(mu[1] - mu[0]), abs(mu[2] - mu[1]), abs(mu[3] - mu[2]), abs(mu[3] + mu[0]))


def min_D(t, e, shift=True):
    """min over (g, alpha) [or alpha only] of D, by LP. v_i = mu_i + g tau_i + <n_i, alpha>."""
    F, ang = ordered(facets_Q(t, e))
    L = np.column_stack([F[:, 2] * (1.0 if shift else 0.0), F[:, 0], F[:, 1]]); c = F[:, 3]
    lin = [L[1] - L[0], L[2] - L[1], L[3] - L[2], L[3] + L[0]]
    cst = [c[1] - c[0], c[2] - c[1], c[3] - c[2], c[3] + c[0]]
    A, b = [], []
    for l, cc in zip(lin, cst):
        A.append(list(l / 2) + [-1.0]); b.append(-cc / 2)
        A.append(list(-l / 2) + [-1.0]); b.append(cc / 2)
    res = linprog([0, 0, 0, 1], A_ub=A, b_ub=b, bounds=[(None, None)] * 3 + [(0, None)])
    assert res.status == 0
    gaps = np.diff(np.append(ang, ang[0] + math.pi))
    return res.fun, res.x[:3], float(np.max(np.abs(gaps - math.pi / 4)))


def best_config(psi):
    """D-minimising configuration on the curve: physical heights tt = t + g (to be scaled by lambda), e = e0 + alpha."""
    t, e0, _ = curve_point(psi)
    m, (g, a1, a2), gerr = min_D(t, e0)
    return m, t + g, e0 + (a1 + 1j * a2), gerr


def P_of(r, e, tt, lam):
    return np.column_stack([r * e.real, r * e.imag, lam * tt])


def min_Dbar(t, e):
    """min over (g, alpha) of Dbar = mean_j |w_j| = (1/8)(|v2-v1| + |v3-v2| + |v4-v3| + |v4+v1|), by LP.
    Dbar is the infimum of the first-order coefficient over families p_k = t_k w + r e_k + r^2 f_k (+ r s_k w):
    the corrections change the four gaps by r*gamma_j (sum 0), which adds cos(pi/8) gamma_j / 2 at gap j, so the
    coefficient is max_j (cos(pi/8) gamma_j/2 + |w_j|) >= mean_j |w_j|, with equality for suitable gamma."""
    F, ang = ordered(facets_Q(t, e))
    L = np.column_stack([F[:, 2], F[:, 0], F[:, 1]]); c = F[:, 3]
    lin = [L[1] - L[0], L[2] - L[1], L[3] - L[2], L[3] + L[0]]
    cst = [c[1] - c[0], c[2] - c[1], c[3] - c[2], c[3] + c[0]]
    A, b = [], []
    for j, (l, cc) in enumerate(zip(lin, cst)):
        row = np.zeros(7); row[:3] = l; row[3 + j] = -1; A.append(row); b.append(-cc)
        row = np.zeros(7); row[:3] = -l; row[3 + j] = -1; A.append(row); b.append(cc)
    res = linprog([0, 0, 0] + [1 / 8] * 4, A_ub=A, b_ub=b, bounds=[(None, None)] * 3 + [(0, None)] * 4)
    assert res.status == 0
    w = np.array([abs(l @ res.x[:3] + cc) / 2 for l, cc in zip(lin, cst)])
    return res.fun, res.x[:3], w


def gap_family(psi):
    """Dbar-minimising configuration (tt, e) and a first-order direction dl = (d e_re, d e_im, d t) of Q that changes
    the gaps by gamma_j = (2/cos(pi/8)) (Dbar - |w_j|), so that every gap has first-order gain Dbar. The family is
    p_k(r) = lambda (tt_k + r dt_k) w + r (e_k + r de_k): horizontal corrections at order r^2, vertical at order r."""
    t, e0, _ = curve_point(psi)
    Db, (g, a1, a2), w = min_Dbar(t, e0)
    e = e0 + (a1 + 1j * a2); tt = t + g
    ang = lambda E, T: ordered(facets_Q(T, E))[1]
    J = np.zeros((4, 12)); h = 1e-6
    for k in range(12):
        d = np.zeros(12); d[k] = h
        J[:, k] = (ang(e + d[:4] + 1j * d[4:8], tt + d[8:]) - ang(e - d[:4] - 1j * d[4:8], tt - d[8:])) / (2 * h)
    gam = (2 / math.cos(math.pi / 8)) * (Db - w)
    da = np.array([0, gam[0], gam[0] + gam[1], gam[0] + gam[1] + gam[2]])
    dl = np.linalg.lstsq(J, da, rcond=None)[0]
    return Db, w, e, tt, dl


def P_gap(r, e, tt, dl, lam):
    return P_of(r, e + r * (dl[:4] + 1j * dl[4:8]), tt + r * dl[8:], lam)


# ---------------------------------------------------------------- independent rho in mpmath (KKT enumeration)
def rho_mp(P, dps=50):
    """max over |x| <= 1 of min_i |<x,u_i> - m_i| by enumerating all KKT candidates in mpmath (same candidate
    classes as rho_fast.py, written independently)."""
    import itertools
    mp.mp.dps = dps
    Pm = [[mp.mpf(repr(float(c))) if not isinstance(c, mp.mpf) else c for c in row] for row in P]
    U, m = [], []
    for i in range(4):
        Q = [Pm[k] for k in range(4) if k != i]
        a = [Q[1][j] - Q[0][j] for j in range(3)]; b = [Q[2][j] - Q[0][j] for j in range(3)]
        u = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        nu = mp.sqrt(sum(x * x for x in u)); u = [x / nu for x in u]
        U.append(u); m.append(sum(u[j] * Q[0][j] for j in range(3)))
    val = lambda x: min(abs(sum(U[i][j] * x[j] for j in range(3)) - m[i]) for i in range(4))
    best = mp.mpf(-1); bx = None
    for sg in itertools.product([1, -1], repeat=3):           # interior: all four equal (sign of the first fixed)
        s = (1,) + sg
        M = mp.matrix([[s[i] * U[i][0], s[i] * U[i][1], s[i] * U[i][2], -1] for i in range(4)])
        rhs = mp.matrix([s[i] * m[i] for i in range(4)])
        try:
            x = mp.lu_solve(M, rhs)
        except ZeroDivisionError:
            continue
        x = [x[0], x[1], x[2]]
        if sum(c * c for c in x) <= 1:
            v = val(x)
            if v > best: best, bx = v, x
    for k in (1, 2, 3):                                         # sphere, active set A, x = U_A^T y
        for A in itertools.combinations(range(4), k):
            for sg in itertools.product([1, -1], repeat=k - 1):
                s = (1,) + sg
                G = mp.matrix(k, k)
                for p in range(k):
                    for q in range(k):
                        G[p, q] = sum(U[A[p]][j] * U[A[q]][j] for j in range(3))
                if abs(mp.det(G)) < mp.mpf(10) ** (-40): continue
                a = mp.lu_solve(G, mp.matrix([s[p] for p in range(k)]))
                b = mp.lu_solve(G, mp.matrix([m[A[p]] for p in range(k)]))
                Ga, Gb = G * a, G * b
                qa = sum(a[p] * Ga[p] for p in range(k)); qb = sum(a[p] * Gb[p] for p in range(k))
                qc = sum(b[p] * Gb[p] for p in range(k)) - 1
                disc = qb * qb - qa * qc
                if disc < 0: continue
                for sgn in (1, -1):
                    tt = (-qb + sgn * mp.sqrt(disc)) / qa
                    y = [tt * a[p] + b[p] for p in range(k)]
                    x = [sum(y[p] * U[A[p]][j] for p in range(k)) for j in range(3)]
                    v = val(x)
                    if v > best: best, bx = v, x
    return best, bx


# ---------------------------------------------------------------- main
def main():
    T0 = time.time()
    print('# second_order.py -- FLOATING POINT (float64; mpmath 50 digits where stated). Not a proof.')
    print('# sin(pi/8) = %.15f' % S8)

    print('\n## 1. The hypersurface det4 = 0 is the harmonic condition (t1+t3)(t2+t4) = 2(t1 t3 + t2 t4)')
    with contextlib.redirect_stdout(io.StringIO()):
        from local_D import t_roots
    rng = np.random.default_rng(7); worst, cnt = 0.0, 0
    while cnt < 30:
        t3 = np.sort(rng.uniform(-0.99, 0.99, 3))
        for x in t_roots(t3):
            t = np.append(t3, x); cnt += 1
            worst = max(worst, abs((t[0] + t[2]) * (t[1] + t[3]) - 2 * (t[0] * t[2] + t[1] * t[3])) / np.ptp(t) ** 2)
    print('%d roots of det4 from local_D.t_roots: max |harmonic residual| / spread^2 = %.1e' % (cnt, worst))
    gw = max(min_D(*curve_point(p)[:2])[2] for p in np.linspace(1e-3, math.pi / 4 - 1e-3, 200))
    print('curve t = tan(i pi/4 - psi), 200 psi: max |gap - pi/4| of the facet normals of Q = %.1e' % gw)

    print('\n## 2. mu identity and the zero set')
    t, e0, (Z, B, A) = curve_point(0.3, rot=0.0)
    al, be = 0.3 - 0.2j, 0.7 + 0.1j
    e = A * t ** 2 + B * t ** 3 + al + be * t
    F = facets_Q(t, e)
    err = max(abs(F[i, 3] - ((np.conj(F[i, 0] + 1j * F[i, 1]) * B).real * np.prod(np.delete(t, i))
                             + (np.conj(F[i, 0] + 1j * F[i, 1]) * al).real)) for i in range(4))
    print('mu_i = <n_i,B> prod_{k!=i} t_k + <n_i,alpha>: max error %.1e (psi = 0.3, random alpha, beta)' % err)
    print('Zero set {min over alpha (and vertical shift g) of D = 0}: EMPTY (the four facet planes of a tetrahedron are')
    print('never concurrent). Along the curve (|e0|_2 = 1; symmetric under psi <-> pi/4 - psi):')
    print('  m(psi)    = min over (g, alpha) of D = (1/2) max_j |w_j|  [family with f = 0, as in the notes]')
    print('  Dbar(psi) = min over (g, alpha) of mean_j |w_j|           [inf over all first-order corrections]')
    print('%10s %11s %12s %8s %11s  %s' % ('psi', 'm(psi)', 'min_alpha D', 'g*', 'Dbar(psi)', '|w_j| at the Dbar optimum'))
    for p in [1e-6, 1e-4, 1e-3, 0.01, 0.03, 0.06, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, math.pi / 8]:
        t, e0, _ = curve_point(p)
        m, x, _ = min_D(t, e0); m0, _, _ = min_D(t, e0, shift=False); Db, _, w = min_Dbar(t, e0)
        print('%10.2e %11.8f %12.6f %8.5f %11.8f  %s' % (p, m, m0, x[0], Db, np.round(w, 6).tolist()))
    ps = np.linspace(1e-6, math.pi / 4 - 1e-6, 2001)
    fine = [min_D(*curve_point(p)[:2])[0] for p in ps]
    fineb = [min_Dbar(*curve_point(p)[:2])[0] for p in ps]
    print('fine grid (2001 psi): m in [%.8f, %.8f] (inf at psi -> 0; sqrt(3)/8 = %.8f)'
          % (min(fine), max(fine), math.sqrt(3) / 8))
    print('                      Dbar in [%.8f, %.8f], min at psi = %.6f (pi/8 = %.6f)'
          % (min(fineb), max(fineb), ps[int(np.argmin(fineb))], math.pi / 8))

    print('\n## 3. Explicit configurations (|e0|_2 = 1); vertices p_k(r) = lambda (tt_k + r dt_k) w + r (e_k + r de_k)')
    m, tt, e, _ = best_config(math.pi / 8)
    print('m-optimal, psi = pi/8 (f = 0): m = %.10f\n  tt = %s\n  e  = %s'
          % (m, np.array2string(tt, precision=10, separator=', '), np.array2string(e, precision=10, separator=', ')))
    for p in (math.pi / 8, 0.1, 0.01):
        Db, w, e, tt, dl = gap_family(p)
        print('Dbar-optimal, psi = %.6f: Dbar = %.10f\n  tt = %s\n  e  = %s\n  de = %s\n  dt = %s'
              % (p, Db, np.array2string(tt, precision=10, separator=', '), np.array2string(e, precision=10, separator=', '),
                 np.array2string(dl[:4] + 1j * dl[4:8], precision=6, separator=', '),
                 np.array2string(dl[8:], precision=6, separator=', ')))

    print('\n## 4. Second order: rho(r) = sin(pi/8) + D1 r + C r^2 + ..., cubic fit through rho_fast at r = h, h/2, h/4;')
    print('    mp-f64 = (50-digit mpmath KKT rho) - (rho_fast) at r = h. C depends on lambda.')
    print('%5s %8s %6s %9s %11s %11s %12s %10s %9s' % ('fam', 'psi', 'lam', 'h', 'predicted', 'D1_fit', 'C_fit', 'C*psi^2', 'mp-f64'))
    for fam in ('f=0', 'gap'):
        for p in (math.pi / 8, 0.3, 0.2, 0.1, 0.03, 0.01, 0.003):
            if fam == 'f=0':
                pred, tt, e, _ = best_config(p); dl = np.zeros(12)
            else:
                pred, _, e, tt, dl = gap_family(p)
            lmax = 1 / np.abs(tt).max()
            for lam in (0.9 * lmax, 0.3 * lmax):
                h = min(1e-3, 0.02 * p * p)
                R = [h, h / 2, h / 4]
                ex = [rho(P_gap(r, e, tt, dl, lam)) - S8 for r in R]
                V = np.array([[r, r * r, r ** 3] for r in R]); Dr, Cr, Er = np.linalg.solve(V, ex)
                rm, _ = rho_mp(P_gap(h, e, tt, dl, lam))
                print('%5s %8.4f %6.3f %9.2e %11.7f %11.7f %12.4f %10.5f %9.1e' % (fam, p, lam, h, pred, Dr, Cr, Cr * p * p,
                                                                             float(rm) - (ex[0] + S8)))

    print('\n## 5. Scan of (rho - sin(pi/8))/r over 120 values r in [1e-7, 0.5] (lambda = 0.9 lam_max)')
    for fam in ('f=0', 'gap'):
        for p in (math.pi / 8, 0.1, 0.01, 0.001):
            if fam == 'f=0':
                pred, tt, e, _ = best_config(p); dl = np.zeros(12)
            else:
                pred, _, e, tt, dl = gap_family(p)
            lam = 0.9 / np.abs(tt).max(); vals = []
            for r in np.logspace(-7, math.log10(0.5), 120):
                P = P_gap(r, e, tt, dl, lam)
                if np.any(np.linalg.norm(P, axis=1) > 1): continue
                vals.append(((rho(P) - S8) / r, r))
            v, rr = min(vals)
            print('%s psi=%.4f predicted %.6f: min_r (rho-s)/r = %.6f at r = %.1e (largest r used %.2f); rho > s at all r: %s'
                  % (fam, p, pred, v, rr, vals[-1][1], min(a for a, b in vals) > 0))

    print('\n## 6a. Local check of Dbar without the theory: Nelder-Mead over all 12 first-order corrections (dt, de),')
    print('     objective (rho(P) - sin(pi/8)) / (r |e0(r)|_2), P = P(r) as in 3, started from dt = de = 0 (f = 0)')

    def obj_local(F, e, tt, lam, r):
        E = e + r * (F[:4] + 1j * F[4:8]); T = tt + r * F[8:]
        K = np.column_stack([np.ones(4), T]); res = np.linalg.norm((np.eye(4) - K @ np.linalg.pinv(K)) @ E)
        P = P_of(r, E, T, lam)
        if np.any(np.linalg.norm(P, axis=1) > 1): return 1e6
        return (rho(P) - S8) / (r * res)
    for p in (math.pi / 8, 0.2, 0.05):
        Db, w, e, tt, dl = gap_family(p); lam = 0.9 / np.abs(tt).max()
        for r in (1e-4, 1e-5):
            simplex = np.vstack([np.zeros(12)] + [2.0 * np.eye(12)[k] for k in range(12)])
            best = None
            for rep in range(4):
                x0 = np.zeros(12) if best is None else best.x
                sim = simplex + x0 if best is None else np.vstack([x0] + [x0 + 0.5 * np.eye(12)[k] for k in range(12)])
                rr = minimize(obj_local, x0, args=(e, tt, lam, r), method='Nelder-Mead',
                              options=dict(maxfev=8000, xatol=1e-10, fatol=1e-12, initial_simplex=sim))
                if best is None or rr.fun < best.fun: best = rr
            print('psi=%.4f r=%.0e: start %.6f -> NM min %.6f;  Dbar = %.6f' %
                  (p, r, obj_local(np.zeros(12), e, tt, lam, r), best.fun, Db))

    print('\n## 6b. Global-ish check: Nelder-Mead on all of (e, t) (12 reals), objective (rho - sin(pi/8))/(r |e0|_2),')
    print('     P = (r e_k, t_k), r = 1e-4, 30 noisy starts near random curve points, 3 restarts each')
    rng = np.random.default_rng(11); r = 1e-4; res_all = []

    def obj(z):
        e = z[:4] + 1j * z[4:8]; t = 0.98 * np.tanh(z[8:])
        K = np.column_stack([np.ones(4), t])
        res = np.linalg.norm((np.eye(4) - K @ np.linalg.pinv(K)) @ e)
        if res < 1e-9 or np.min(np.abs(np.subtract.outer(t, t)) + np.eye(4)) < 1e-6: return 1e6
        P = P_of(r, e / res, t, 1.0)
        if np.any(np.linalg.norm(P, axis=1) > 1): return 1e6
        return (rho(P) - S8) / r
    for k in range(30):
        p = rng.uniform(1e-3, math.pi / 4 - 1e-3)
        m, tt, e, _ = best_config(p)
        lam = rng.uniform(0.2, 0.9) / np.abs(tt).max()
        e = e * np.exp(1j * rng.uniform(0, 6.3)) + (rng.normal() + 1j * rng.normal()) * 0.5 * tt
        z0 = np.concatenate([e.real, e.imag, np.arctanh(lam * tt / 0.98)]) + rng.normal(scale=0.02, size=12)
        x = z0
        for rep in range(3):
            rr = minimize(obj, x, method='Nelder-Mead', options=dict(maxfev=6000, xatol=1e-10, fatol=1e-10)); x = rr.x
        t = 0.98 * np.tanh(rr.x[8:])
        res_all.append((rr.fun, obj(z0), p, t))
    res_all.sort(key=lambda a: a[0])
    for f, f0, p, t in res_all[:5]:
        print('NM min %.6f (start %.1f, start psi %.4f); final t = %s' % (f, f0, p, np.round(t, 4).tolist()))
    print('over 30 starts: min %.6f, median %.6f  (inf Dbar = %.6f; at r = 1e-4 higher orders add a little)'
          % (res_all[0][0], np.median([a[0] for a in res_all]), min(fineb)))
    print('\nruntime %.1f s' % (time.time() - T0))


if __name__ == '__main__':
    main()
