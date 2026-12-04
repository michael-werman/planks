#!/usr/bin/env python3
"""FLOATING POINT check of the Cauchy-Binet identity (NOTES.md, Statement 5).

For P = {p_1..p_n} in R^d let A be the n x (d+1) matrix with rows (1, p^T) and X = A^T A. For a d-subset F let
w_F = ((d-1)! vol_{d-1}(conv F))^2 (0 for dependent F), u_F, m_F the unit normal and offset of H(F). Then
    sum_F w_F (m_F, -u_F)(m_F, -u_F)^T = adj(X)            (up to the sign convention of the first coordinate)
and, if the centroid is 0, with S = sum_p p p^T:
    sum_F w_F u_F u_F^T = n adj(S),   sum_F w_F m_F u_F = 0,   sum_F w_F m_F^2 = det S.
"""
import itertools, math
import numpy as np


def check(n, d, rng, centre=True):
    P = rng.normal(size=(n, d))
    if centre:
        P -= P.mean(0)
    L = np.zeros((d + 1, d + 1))
    for F in itertools.combinations(range(n), d):
        Q = P[list(F)]
        AF = np.hstack([np.ones((d, 1)), Q])
        c = np.array([(-1) ** j * np.linalg.det(np.delete(AF, j, axis=1)) for j in range(d + 1)])
        L += np.outer(c, c)
        # c = (c0, c'), c' = +-|c'| u_F, c0 = -<p, c'>, |c'| = (d-1)! vol_{d-1}
        cp = c[1:]
        if np.linalg.norm(cp) > 1e-12:
            u = cp / np.linalg.norm(cp)
            vol = math.sqrt(max(np.linalg.det((Q[1:] - Q[0]) @ (Q[1:] - Q[0]).T), 0)) if d > 1 else 1.0
            assert abs(np.linalg.norm(cp) - vol) < 1e-8 * max(1, vol), (np.linalg.norm(cp), vol)
            assert np.allclose(Q @ u, Q[0] @ u)
    A = np.hstack([np.ones((n, 1)), P])
    X = A.T @ A
    adjX = np.linalg.det(X) * np.linalg.inv(X)
    err = np.abs(L - adjX).max() / np.abs(adjX).max()
    out = {'err_adjX': err}
    if centre:
        S = P.T @ P
        adjS = np.linalg.det(S) * np.linalg.inv(S)
        out['err_uu'] = np.abs(L[1:, 1:] - n * adjS).max() / np.abs(n * adjS).max()
        out['err_mm'] = abs(L[0, 0] - np.linalg.det(S)) / abs(np.linalg.det(S))
        out['err_mu'] = np.abs(L[0, 1:]).max() / np.abs(adjX).max()
    return out


if __name__ == '__main__':
    rng = np.random.default_rng(11)
    worst = {}
    for d in (2, 3, 4):
        for n in range(d + 1, d + 6):
            for centre in (True, False):
                for k, v in check(n, d, rng, centre).items():
                    worst[k] = max(worst.get(k, 0), v)
    print('FLOATING POINT; max relative errors:', {k: '%.1e' % v for k, v in worst.items()})
