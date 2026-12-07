"""Referee checks for Lemma (clusters shrinking towards a flat), parts (i),(ii).

Exact checks use sympy Rationals. The last block (final estimate) uses floating
point and is labelled as such.
"""
import random
from sympy import Matrix, Rational, zeros, eye, sqrt, N

random.seed(12345)


def rr(lo=-5, hi=5, den=7):
    return Rational(random.randint(lo * den, hi * den), random.randint(1, den))


def instance(d, j):
    m = d - j + 1
    while True:
        t = [Matrix([rr() for _ in range(j - 1)]) if j > 1 else zeros(0, 1) for _ in range(j + 1)]
        # affine span check: rank of [t_i - t_0] = j-1
        D = Matrix.hstack(*[t[i] - t[0] for i in range(1, j + 1)]) if j - 1 > 0 else zeros(0, j)
        if j == 1 or D.rank() == j - 1:
            break
    # A lambda = (sum lambda_i t_i ; sum lambda_i)
    A = Matrix.vstack(Matrix.hstack(*t) if j - 1 > 0 else zeros(0, j + 1), Matrix([[1] * (j + 1)]))
    ns = A.nullspace()
    assert len(ns) == 1, "affine dependencies are not a line"
    c = ns[0]
    while True:
        a = [Matrix([rr() for _ in range(m)]) for _ in range(j + 1)]
        w = sum((c[i] * a[i] for i in range(j + 1)), zeros(m, 1))
        if w != zeros(m, 1):
            break
    # right inverse T: R^{j-1} -> Lambda, T(u) = A^T (A A^T)^{-1} (u;0)
    AAt_inv = (A * A.T).inv()
    def T(u):
        rhs = Matrix.vstack(u, Matrix([0]))
        return A.T * AAt_inv * rhs
    # matrix of T (j+1) x (j-1)
    Tm = Matrix.hstack(*[T(eye(j - 1)[:, k]) for k in range(j - 1)]) if j - 1 > 0 else zeros(j + 1, 0)
    Amat = Matrix.hstack(*a)  # m x (j+1)
    Cm = Amat * Tm  # m x (j-1): C(u) = sum T(u)_i a_i
    return dict(d=d, j=j, m=m, t=t, A=A, c=c, a=a, w=w, Tm=Tm, Cm=Cm)


def ymat(I, s):
    j = I['j']
    return [Matrix.vstack(I['t'][i], s * I['a'][i]) for i in range(j + 1)]


def Bmat(I, s):
    j, m = I['j'], I['m']
    top = Matrix.hstack(eye(j - 1), zeros(j - 1, 1)) if j - 1 > 0 else zeros(0, j)
    bot = Matrix.hstack(s * I['Cm'], I['w']) if j - 1 > 0 else I['w']
    return Matrix.vstack(top, bot)


def proj(B):
    return B * (B.T * B).inv() * B.T


def run(d, j, ninst=3):
    for _ in range(ninst):
        I = instance(d, j)
        # T is a right inverse into Lambda
        if j - 1 > 0:
            tm = Matrix.hstack(*I['t'])
            assert tm * I['Tm'] == eye(j - 1)
            assert Matrix([[1] * (j + 1)]) * I['Tm'] == zeros(1, j - 1)
        for s in [Rational(1), Rational(1, 3), Rational(1, 100)]:
            y = ymat(I, s)
            Dy = Matrix.hstack(*[y[i] - y[0] for i in range(1, j + 1)])
            assert Dy.rank() == j, "(i) fails"
            B = Bmat(I, s)
            assert B.rank() == j, "B_s not injective"
            assert Matrix.hstack(Dy, B).rank() == j, "image of B_s != direction space"
            # identity sum lambda_i y_i = (u, sC(u)+s kappa w)
            for _ in range(3):
                lam = Matrix([rr() for _ in range(j + 1)])
                lam[j] = -sum(lam[:j])
                u = sum((lam[i] * I['t'][i] for i in range(j + 1)), zeros(j - 1, 1))
                Tu = I['Tm'] * u if j - 1 > 0 else zeros(j + 1, 1)
                diff = lam - Tu
                # diff should be kappa c
                assert Matrix.hstack(diff, I['c']).rank() <= 1
                k = next(i for i in range(j + 1) if I['c'][i] != 0)
                kappa = diff[k] / I['c'][k]
                assert diff == kappa * I['c']
                lhs = sum((lam[i] * y[i] for i in range(j + 1)), zeros(d, 1))
                Cu = I['Cm'] * u if j - 1 > 0 else zeros(I['m'], 1)
                rhs = Matrix.vstack(u, s * Cu + s * kappa * I['w'])
                assert lhs == rhs
        # L_w = p + B_0(R^j): B_0 image = E_0 + R(0,w), p in E_0
        B0 = Bmat(I, 0)
        E0w = Matrix.hstack(*( [eye(d)[:, k] for k in range(j - 1)] + [Matrix.vstack(zeros(j - 1, 1), I['w'])] ))
        assert Matrix.hstack(B0, E0w).rank() == j == B0.rank()
        # projector convergence: ||Pi_s - Pi_0||_F^2 / s^2 bounded
        P0 = proj(B0)
        ratios = []
        for s in [Rational(1, 10), Rational(1, 100), Rational(1, 1000)]:
            Ps = proj(Bmat(I, s))
            Dm = Ps - P0
            fro2 = sum(x ** 2 for x in Dm)
            ratios.append(fro2 / s ** 2)
            # identity for the difference of residuals
            x = Matrix([rr() for _ in range(d)])
            y0 = ymat(I, s)[0]
            p = Matrix.vstack(I['t'][0], zeros(I['m'], 1))
            L = (eye(d) - Ps) * (x - y0) - (eye(d) - P0) * (x - p)
            R_ = (P0 - Ps) * (x - y0) + (eye(d) - P0) * (p - y0)
            assert L == R_
            # p in L_w (L_w linear): (I-P0) p == 0
            assert (eye(d) - P0) * p == zeros(d, 1)
        print(f"d={d} j={j}: exact checks pass; ||Pi_s-Pi_0||_F^2/s^2 at s=1/10,1/100,1/1000:",
              [float(r) for r in ratios])
        # FLOATING POINT: final estimate at random |x|<=Rb
        import numpy as np
        Rb = 3.0
        for s in [0.1, 0.01]:
            Ps = np.array(proj(Bmat(I, Rational(s).limit_denominator(1000))).evalf(), dtype=float)
            P0f = np.array(P0.evalf(), dtype=float)
            y0 = np.array(ymat(I, Rational(s).limit_denominator(1000))[0].evalf(), dtype=float).ravel()
            p = np.array(Matrix.vstack(I['t'][0], zeros(I['m'], 1)).evalf(), dtype=float).ravel()
            opn = np.linalg.norm(Ps - P0f, 2)
            bound = opn * (Rb + np.linalg.norm(y0)) + np.linalg.norm(y0 - p)
            worst = 0
            rng = np.random.default_rng(0)
            for _ in range(2000):
                x = rng.normal(size=d); x *= Rb * rng.random() ** (1 / d) / np.linalg.norm(x)
                dm = np.linalg.norm((np.eye(d) - Ps) @ (x - y0))
                dl = np.linalg.norm((np.eye(d) - P0f) @ (x - p))
                worst = max(worst, abs(dm - dl))
            assert worst <= bound + 1e-12
            print(f"   [float] s={s}: max|dist diff| over 2000 pts = {worst:.3e} <= bound {bound:.3e}")


for d, j in [(2, 1), (3, 1), (3, 2), (4, 2), (4, 3), (5, 3)]:
    run(d, j, ninst=2)
print("ALL CHECKS PASSED")
