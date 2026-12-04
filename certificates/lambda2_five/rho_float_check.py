#!/usr/bin/env python3
"""
FLOATING POINT sanity check (not part of the certificate; nothing here enters cert_lambda2_five.py).

For the set P of cert_lambda2_five.py (P = z/10^12):
 (1) rho(P) by full enumeration of the maximiser candidates of f(x) = min_L dist(x, L) on the closed unit disc:
     f is a minimum of functions |<u_L, x> - m_L|; at a maximiser x* with f(x*) > 0, f is locally the minimum of the
     active affine functions, so (KKT) x* is (I) an interior point equidistant from three lines, (B) a point of the
     circle equidistant from two lines, or (S) a point +-u_L of the circle (one active line, gradient normal to the
     circle).  Degenerate (parallel) cases are covered by these as endpoints.  All candidates are evaluated against all
     10 lines and the maximum is taken.
 (2) an independent lower bound: max of f over a polar grid of the unit circle (f restricted to the circle; for this
     P the maximiser lies on the circle) and over a square grid of the disc.
 (3) the cluster limit sin(G/2), G the largest gap of the 10 line directions mod pi, and the maximising point.
Usage: python3 rho_float_check.py
"""
import itertools, math
import numpy as np

D = 1e12
Z = [(0, 0), (1000000, 0), (686808, 111689), (134167, -477248), (619207, -873598)]
P = np.array(Z, float) / D


def lines(P):
    U, m, th = [], [], []
    for i, j in itertools.combinations(range(len(P)), 2):
        d = P[j] - P[i]; nd = math.hypot(*d); u = np.array([-d[1], d[0]]) / nd
        U.append(u); m.append(u @ P[i]); th.append(math.atan2(d[1], d[0]) % math.pi)
    return np.array(U), np.array(m), np.array(th)


def f(X, U, m):
    return np.min(np.abs(X @ U.T - m[None, :]), axis=1)


def rho_enum(U, m):
    K = len(m); C = []
    for i in range(K):
        C += [U[i], -U[i]]                                                   # (S)
    for i, j in itertools.combinations(range(K), 2):                         # (B)
        for s in (1.0, -1.0):
            w = U[i] - s * U[j]; c = m[i] - s * m[j]; w2 = w @ w
            if w2 < 1e-24: continue
            hh = 1 - c * c / w2
            if hh < 0: continue
            b = w * c / w2; p = np.array([-w[1], w[0]]) / math.sqrt(w2)
            C += [b + math.sqrt(hh) * p, b - math.sqrt(hh) * p]
    for i, j, l in itertools.combinations(range(K), 3):                      # (I)
        for s2 in (1.0, -1.0):
            for s3 in (1.0, -1.0):
                A = np.array([U[i] - s2 * U[j], U[i] - s3 * U[l]]); b = np.array([m[i] - s2 * m[j], m[i] - s3 * m[l]])
                if abs(np.linalg.det(A)) < 1e-14: continue
                x = np.linalg.solve(A, b)
                if x @ x <= 1 + 1e-12: C.append(x)
    C = np.array(C); fc = f(C, U, m); k = int(np.argmax(fc))
    return fc[k], C[k]


U, m, th = lines(P)
r, x = rho_enum(U, m)
ths = np.sort(th); gaps = np.diff(np.r_[ths, ths[0] + math.pi]); G = gaps.max()
t = np.linspace(0, 2 * math.pi, 2_000_001)
circ = f(np.c_[np.cos(t), np.sin(t)], U, m).max()
h = 1 / 1000; g = np.arange(-1, 1 + h / 2, h); X, Y = np.meshgrid(g, g); S = np.c_[X.ravel(), Y.ravel()]
S = S[(S * S).sum(1) <= 1]; sq = f(S, U, m).max()
print('FLOATING POINT (numpy float64)')
print(f'rho(P) by candidate enumeration = {r:.10f}, attained at x = ({x[0]:.8f}, {x[1]:.8f}), |x| = {np.hypot(*x):.12f}')
print(f'lower bounds: max f on 2e6+1 circle points = {circ:.10f}; max f on square grid h=1e-3 in disc = {sq:.10f}')
print(f'largest direction gap G = {G / math.pi * 10:.7f} * pi/10; sin(G/2) = {math.sin(G / 2):.10f}')
print(f'gaps * 10/pi (sorted): {np.round(np.sort(gaps) / math.pi * 10, 7).tolist()}')
print(f'margin 341/2000 - rho(P) = {341 / 2000 - r:.3e};  sin(pi/18) = {math.sin(math.pi / 18):.10f}')
