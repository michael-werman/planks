"""FLOATING POINT checks for Section 2.13 of NOTES.md (local expansion at the regular pencil, with offsets).

Not a certificate. Everything here is numpy/scipy floating point.

Conventions (NOTES.md 2.13): K planes in R^d (d=2 or 3), regular pencil normals Q_j = e(j*pi/K) in the
e1e2-plane, perturbed normals U_j = normalise(Q_j + A_j e3 + B_j Q_j^perp), offsets C_j, planes
H_j = {<x,U_j> = C_j}.  R = max_{|x|<=1} min_j |<x,U_j> - C_j|.

Checks:
  1. brute-force R (16/2^K sign patterns, concave program per pattern, SLSQP) versus the exact local formula
     R = max_{k in Z_2K} F_k  (Theorem E1);
  2. second-order coefficient along slice tilts (mode m=3), with the equalising B, versus gamma*sin(2pi/K);
  3. R along rays in each of the quotient directions, at larger amplitudes (looking for a return to s_K);
  4. W_K(tau_K) >= 0 for the generalised window (Proposition E3);
  5. d=2, K=3: the equilateral family (offsets in mode m=3) R(c), c in [0, 0.5];
  6. K=4, d=3: random slice perturbations, ratios (R-s)/(|B|+|C|+|A|^2), (R-s)/dist^2, (R-s)/dist;
  7. tetrahedra near the pencil: fixed-base clusters versus needles, rho-s against alpha+M of prop:window;
  8. Theorem E4 (explicit window bound) never above R; Lambda-pi versus 2K sin(2pi/K) mean A^2.

Usage: python3 local_pencil.py [check ...]   (checks: 1 2 3 4 5; default all)
"""
import sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(12345)


def e(t):
    return np.array([np.cos(t), np.sin(t)])


def config(K, A, B, C, d=3):
    """Normals U (K x d) and offsets C for the perturbation (A,B,C) of the regular K-pencil."""
    U = np.zeros((K, d))
    for j in range(K):
        th = j * np.pi / K
        v = np.zeros(d)
        v[:2] = e(th) + B[j] * e(th + np.pi / 2)
        if d == 3:
            v[2] = A[j]
        U[j] = v / np.linalg.norm(v)
    return U, np.array(C, dtype=float)


def R_brute(U, C, starts=6):
    """max_{|x|<=1} min_j |<x,U_j>-C_j| : max over sign patterns of a concave program (FLOATING POINT)."""
    K, d = U.shape
    best = -np.inf
    for mask in range(2 ** K):
        sg = np.array([1 if (mask >> j) & 1 else -1 for j in range(K)])
        cons = [{'type': 'ineq', 'fun': (lambda z, j=j: sg[j] * (z[:d] @ U[j] - C[j]) - z[d])} for j in range(K)]
        cons.append({'type': 'ineq', 'fun': lambda z: 1.0 - z[:d] @ z[:d]})
        for s in range(starts):
            x0 = np.zeros(d + 1)
            if s:
                x0[:d] = rng.normal(size=d)
                x0[:d] *= 0.9 / np.linalg.norm(x0[:d])
            x0[d] = min(sg[j] * (x0[:d] @ U[j] - C[j]) for j in range(K))
            r = minimize(lambda z: -z[d], x0, constraints=cons, method='SLSQP',
                         options={'ftol': 1e-14, 'maxiter': 500})
            z = r.x
            if np.linalg.norm(z[:d]) <= 1 + 1e-9:
                val = min(abs(z[:d] @ U[j] - C[j]) for j in range(K))
                best = max(best, val)
    return best


def R_formula(U, C):
    """Theorem E1: R = max_{k in Z_2K} F_k, pairs (U_k, -U_{k-1}) with offsets (C_k, -C_{k-1})."""
    K = len(U)
    UU = np.concatenate([U, -U])
    CC = np.concatenate([C, -C])
    vals = []
    for k in range(2 * K):
        Uk, Um = UU[k], UU[k - 1]
        Ck, Cm = CC[k], CC[k - 1]
        V = (Uk - Um) / 2
        W = Uk + Um
        delta = Ck + Cm
        sig = (Ck - Cm) / 2
        assert abs(delta) <= W @ W / 2
        vals.append(np.linalg.norm(V) * np.sqrt(1 - delta ** 2 / (W @ W)) - sig)
    return max(vals)


def check1():
    print("Check 1: brute force vs exact local formula (FLOATING POINT)")
    for K in (3, 4, 5):
        worst = 0.0
        for trial in range(40):
            sc = [0.002, 0.01, 0.03][trial % 3]
            A, B, C = (sc * rng.normal(size=K) for _ in range(3))
            U, CC = config(K, A, B, C)
            rb, rf = R_brute(U, CC), R_formula(U, CC)
            worst = max(worst, abs(rb - rf))
        print(f"  K={K}: max |R_brute - R_formula| over 40 random perturbations (scales 2e-3..3e-2): {worst:.2e}")


def slice_tilt(K, phase=0.0):
    """Mode m=3 tilt A_j = cos(3 j pi/K - phase), normalised to mean A^2 = 1 (over j=0..K-1)."""
    A = np.array([np.cos(3 * j * np.pi / K - phase) for j in range(K)])
    return A / np.sqrt(np.mean(A ** 2))


def equalised_R(K, A, offsets=False):
    """min over B (and C if offsets) of R_formula for tilt A, by Nelder-Mead (FLOATING POINT).
    With offsets, start from the B-optimum (C=0), so the result is <= the B-only value."""
    n = K + (K if offsets else 0)
    z0 = np.zeros(n)
    if offsets:
        z0[:K] = equalised_R_arg(K, A)

    def f(z):
        B = z[:K]
        C = z[K:] if offsets else np.zeros(K)
        U, CC = config(K, A, B, C)
        return R_formula(U, CC)
    r = minimize(f, z0, method='Nelder-Mead',
                 options={'xatol': 1e-13, 'fatol': 1e-15, 'maxiter': 40000, 'maxfev': 40000})
    return r.fun


def equalised_R_arg(K, A):
    def f(B):
        U, CC = config(K, A, B, np.zeros(K))
        return R_formula(U, CC)
    return minimize(f, np.zeros(K), method='Nelder-Mead',
                    options={'xatol': 1e-13, 'fatol': 1e-15, 'maxiter': 40000, 'maxfev': 40000}).x


def check2():
    print("Check 2: second-order tilt coefficient (FLOATING POINT)")
    for K in (3, 4, 5, 6):
        s, g = np.sin(np.pi / (2 * K)), np.cos(np.pi / (2 * K))
        mu = g * np.sin(2 * np.pi / K)
        for phase in (0.0, 0.7):
            A0 = slice_tilt(K, phase)
            out = []
            for t in (0.02, 0.01, 0.005):
                Rz = equalised_R(K, t * A0)
                Rz_off = equalised_R(K, t * A0, offsets=True)
                U, CC = config(K, t * A0, np.zeros(K), np.zeros(K))
                out.append(((Rz - s) / t ** 2, (Rz_off - s) / t ** 2, (R_formula(U, CC) - s) / t ** 2))
            print(f"  K={K} phase={phase}: predicted mu=gamma*sin(2pi/K)={mu:.6f}; "
                  + "; ".join(f"t={t}: B-opt {a:.6f}, B,C-opt {b:.6f}, B=0 {c:.6f}"
                              for t, (a, b, c) in zip((0.02, 0.01, 0.005), out)))
        print(f"     relative constant c_K = mu/s = sin(2pi/K)cot(pi/(2K)) = {mu / s:.6f}")


def check3():
    print("Check 3: R along rays in the 9 quotient directions, K=4, d=3 (FLOATING POINT; R_brute)")
    K = 4
    s = np.sin(np.pi / 8)
    th = np.arange(K) * np.pi / K
    z = np.zeros(K)
    dirs = {
        'tilt cos3': (np.cos(3 * th), z, z), 'tilt sin3': (np.sin(3 * th), z, z),
        'inplane cos2': (z, np.cos(2 * th), z), 'inplane sin2': (z, np.sin(2 * th), z),
        'inplane (-1)^j': (z, (-1.0) ** np.arange(K), z),
        'offset cos1 (translation)': (z, z, np.cos(th)), 'offset sin1 (translation)': (z, z, np.sin(th)),
        'offset cos3': (z, z, np.cos(3 * th)), 'offset sin3': (z, z, np.sin(3 * th)),
    }
    for name, (A, B, C) in dirs.items():
        row = []
        for t in (0.01, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0):
            for sgn in (1, -1):
                U, CC = config(K, sgn * t * A, sgn * t * B, sgn * t * C)
                row.append((sgn * t, R_brute(U, CC, starts=3) - s))
        print(f"  {name:28s}: " + " ".join(f"{t:+.2f}:{v:+.4f}" for t, v in row))


def W(K, t):
    s = np.sin(np.pi / (2 * K))
    return np.pi - (K - 1) * np.arcsin(s + t) - (K + 1) * np.arcsin(s - t)


def check4():
    print("Check 4: generalised window, tau_K = s_K tan(pi/2K) cot(pi/K), W_K(tau_K) (FLOATING POINT)")
    for K in list(range(3, 13)) + [20, 50, 100, 1000]:
        s = np.sin(np.pi / (2 * K))
        tau = s * np.tan(np.pi / (2 * K)) / np.tan(np.pi / K)
        print(f"  K={K}: s_K={s:.6f} tau_K={tau:.6f} tau_K/s_K={tau / s:.6f} W_K(tau_K)={W(K, tau):.6e}")


def check5():
    print("Check 5: d=2, K=3, regular directions, offsets c*(-1)^j (equilateral family) (FLOATING POINT)")
    K = 3
    for c in (0.0, 0.01, 0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.45, 0.5):
        U, CC = config(K, np.zeros(K), np.zeros(K), c * (-1.0) ** np.arange(K), d=2)
        print(f"  c={c:.2f}: R={R_brute(U, CC):.6f}")


def rotvec(w):
    th = np.linalg.norm(w)
    if th < 1e-15:
        return np.eye(3)
    k = w / th
    Kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th) * Kx + (1 - np.cos(th)) * Kx @ Kx


def pencil_dist(U, C, starts=8):
    """alpha + M of Proposition prop:window: min over rotations g, labellings, signs of
    max_j |zeta_j g u_j - q_j| + max_j |m_j| (K=4, d=3). FLOATING POINT (Nelder-Mead)."""
    import itertools
    K = len(U)
    Q = np.array([[np.cos(j * np.pi / K), np.sin(j * np.pi / K), 0.0] for j in range(K)])
    M = np.max(np.abs(C))
    best = np.inf
    for perm in itertools.permutations(range(K)):
        Up = U[list(perm)]

        def f(w):
            V = Up @ rotvec(w).T
            return max(min(np.linalg.norm(V[j] - Q[j]), np.linalg.norm(V[j] + Q[j])) for j in range(K))
        for s in range(starts):
            r = minimize(f, rng.normal(size=3) * (0.3 if s else 0.0), method='Nelder-Mead',
                         options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 4000})
            best = min(best, r.fun)
    return best, M


def slice_random(K, scA, scB, scC):
    th = np.arange(K) * np.pi / K
    A = scA * (rng.normal() * np.cos(3 * th) + rng.normal() * np.sin(3 * th))
    B = scB * rng.normal(size=K)
    B -= B.mean()
    C = scC * rng.normal(size=K)
    return A, B, C


def check6():
    print("Check 6: K=4, d=3, random slice perturbations; ratios of R-s to |B|+|C|+|A|^2 (sup norms), (FLOATING POINT)")
    K = 4
    s = np.sin(np.pi / 8)
    for sc in (1e-3, 1e-2, 3e-2):
        r_mixed, r_sq, r_lin = np.inf, np.inf, np.inf
        for trial in range(400):
            ws = rng.uniform(0, 1, size=3) ** 3   # vary the mix strongly
            A, B, C = slice_random(K, sc * ws[0] * 3, sc * ws[1], sc * ws[2])
            U, CC = config(K, A, B, C)
            val = R_formula(U, CC) - s
            a, b, c = np.max(np.abs(A)), np.max(np.abs(B)), np.max(np.abs(C))
            dist = a + b + c
            r_mixed = min(r_mixed, val / (b + c + a * a))
            r_sq = min(r_sq, val / dist ** 2)
            r_lin = min(r_lin, val / dist)
        print(f"  scale {sc}: min (R-s)/(|B|+|C|+|A|^2) = {r_mixed:.4f}; min (R-s)/dist^2 = {r_sq:.4f}; "
              f"min (R-s)/dist = {r_lin:.2e}")


def tetra_planes(P):
    """Facet planes (unit normal u, offset m) of the tetrahedron P (4x3), in the order F_j = all but vertex j."""
    U, C = [], []
    for j in range(4):
        a, b, c = [P[i] for i in range(4) if i != j]
        n = np.cross(b - a, c - a)
        n /= np.linalg.norm(n)
        U.append(n)
        C.append(n @ a)
    return np.array(U), np.array(C)


def check7():
    print("Check 7: tetrahedra near the pencil (FLOATING POINT): rho - s versus pencil distance alpha+M")
    s = np.sin(np.pi / 8)
    x = np.array([-1 / np.tan((2 * k + 1) * np.pi / 8) for k in range(4)])
    lift = np.array([[np.real(1 / (1j - xk)), np.imag(1 / (1j - xk))] for xk in x])
    for name, base, liftsc in (("cluster, base 0.3x_k fixed, lift eps", lambda e: 0.3, lambda e: e),
                               ("needle, base 0.3 eps x_k, lift eps^2", lambda e: 0.3 * e, lambda e: e * e)):
        print("  " + name)
        for eps in (0.08, 0.04, 0.02, 0.01):
            P = np.column_stack([base(eps) * x, liftsc(eps) * lift])
            assert np.all(np.linalg.norm(P, axis=1) <= 1)
            U, C = tetra_planes(P)
            rho = R_brute(U, C, starts=3)
            al, M = pencil_dist(U, C, starts=3)
            dd = al + M
            print(f"    eps={eps}: rho-s={rho - s:.3e}  alpha={al:.3e} M={M:.3e}  (rho-s)/(alpha+M)={(rho - s) / dd:.3f}"
                  f"  (rho-s)/(alpha+M)^2={(rho - s) / dd ** 2:.3f}")


def E4_bound(U, C, K):
    """Lower bound of Theorem E4 for rho - s_K, from the signed normals c_j = U_j (already oriented near Q_j),
    offsets m_j = C_j, with e1,e2 the standard pair (identity rotation).  Returns (bound, alpha, M) or None if
    the window hypothesis M + alpha <= tau_K fails."""
    s = np.sin(np.pi / (2 * K))
    a = np.pi / (2 * K)
    tau = s * (1 - np.tan(a) ** 2) / 2
    Q = np.array([[np.cos(j * np.pi / K), np.sin(j * np.pi / K), 0.0] for j in range(K)])
    alpha = max(np.linalg.norm(U[j] - Q[j]) for j in range(K))
    M = np.max(np.abs(C))
    if M + alpha > tau:
        return None
    cc = np.concatenate([U, -U])
    ell = np.array([np.arccos(np.clip(cc[j] @ cc[j + 1], -1, 1)) for j in range(K)])
    Lam, G = ell.sum(), ell.max()
    y = s + 2 * tau
    kap = y / (1 - y * y) ** 1.5
    first = (Lam - np.pi) / K + M * (2 - K * kap * M) / K
    second = G - np.pi / K - kap * M * M
    return min(tau, np.sqrt(1 - (s + tau) ** 2) / 2 * max(first, second)), alpha, M


def check8():
    print("Check 8: Theorem E4 lower bound versus R (must never exceed it), and Lambda-pi asymptotics (FLOATING POINT)")
    for K in (4, 5, 6):
        s = np.sin(np.pi / (2 * K))
        worst, n, ratios = np.inf, 0, []
        for trial in range(300):
            sc = rng.choice([0.003, 0.01, 0.03])
            A, B, C = sc * rng.normal(size=K), sc * rng.normal(size=K), sc * rng.normal(size=K)
            U, CC = config(K, A, B, C)
            r = E4_bound(U, CC, K)
            if r is None:
                continue
            n += 1
            Rv = R_formula(U, CC) - s
            worst = min(worst, Rv - r[0])
            if r[0] > 0:
                ratios.append(Rv / r[0])
        print(f"  K={K}: {n} configurations in the window; min (R-s) - bound = {worst:.3e} (>=0 expected); "
              f"median (R-s)/bound = {np.median(ratios):.3f}")
    for K in (3, 4, 5, 6):
        A0 = slice_tilt(K, 0.4)
        for t in (0.02, 0.005):
            U, CC = config(K, t * A0, np.zeros(K), np.zeros(K))
            cc = np.concatenate([U, -U])
            Lam = sum(np.arccos(np.clip(cc[j] @ cc[j + 1], -1, 1)) for j in range(K))
            print(f"  K={K} t={t}: (Lambda-pi)/(t^2 mean A0^2) = {(Lam - np.pi) / t ** 2:.5f}; "
                  f"predicted 2K sin(2pi/K) = {2 * K * np.sin(2 * np.pi / K):.5f}")


if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4', '5', '6', '7', '8']
    for w in which:
        globals()['check' + w]()
