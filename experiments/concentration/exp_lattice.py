#!/usr/bin/env python3
"""EVIDENCE (FLOATING POINT): sanity check of Proposition P3* (affine lattices) on skewed lattices.

For a lattice w + M Z^2 with Lagrange-reduced basis m1, m2 (|m1| <= |m2| <= 1/2), P = all lattice points in B.
Prints n, |m1|, |m2|, the B&B lower bound L (rho in [L, L(1+tol)]), the P3* bound c0 |m1||m2|^2,
c0 = sqrt(3)/(32 sqrt(2)), and n^2 L.  Run: python3 -I exp_lattice.py
"""
import sys, os, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from _load import rho_bb

C0 = math.sqrt(3) / (32 * math.sqrt(2))


def lattice_points(m1, m2, w, R=1.0):
    M = np.array([m1, m2], float).T
    K = int(math.ceil(3.0 / min(np.linalg.svd(M, compute_uv=False)))) + 2
    I, J = np.meshgrid(np.arange(-K, K + 1), np.arange(-K, K + 1), indexing='ij')
    Z = np.stack([I.ravel(), J.ravel()], 1).astype(float)
    X = Z @ M.T + np.asarray(w, float)
    return X[np.hypot(X[:, 0], X[:, 1]) <= R]


def reduced(m1, m2):
    m1, m2 = np.array(m1, float), np.array(m2, float)
    while True:
        if np.dot(m1, m1) > np.dot(m2, m2):
            m1, m2 = m2, m1
        k = round(np.dot(m1, m2) / np.dot(m1, m1))
        if k == 0:
            return m1, m2
        m2 = m2 - k * m1


if __name__ == '__main__':
    tol = 0.01
    cases = [
        ('square h=0.2', (0.2, 0), (0, 0.2), (0.031, 0.017)),
        ('square h=0.15', (0.15, 0), (0, 0.15), (0.031, 0.017)),
        ('rect 0.1 x 0.3', (0.1, 0), (0, 0.3), (0.013, 0.029)),
        ('rect 0.06 x 0.4', (0.06, 0), (0, 0.4), (0.013, 0.029)),
        ('hex 0.2', (0.2, 0), (0.1, 0.2 * math.sqrt(3) / 2), (0.011, 0.007)),
        ('skew', (0.12, 0.03), (0.05, 0.33), (0.02, 0.01)),
        ('rect 0.04 x 0.5', (0.04, 0), (0, 0.5), (0.013, 0.029)),
    ]
    print(f'tol={tol}; columns: name n |m1| |m2| L bound bound/L n^2L n^2L*|m1|')
    for name, a, b, w in cases:
        m1, m2 = reduced(a, b)
        P = lattice_points(m1, m2, w)
        n = len(P)
        L, x = rho_bb(P, tol=tol)
        bd = C0 * np.linalg.norm(m1) * np.linalg.norm(m2) ** 2
        print(f'{name:18s} {n:4d} {np.linalg.norm(m1):.4f} {np.linalg.norm(m2):.4f} {L:.3e} {bd:.3e} '
              f'{bd / L:.3f} {n * n * L:8.2f} {n * n * L * np.linalg.norm(m1):7.2f}', flush=True)
