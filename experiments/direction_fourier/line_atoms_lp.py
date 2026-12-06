"""FLOATING POINT exploration (not a certificate).

Limit covering problem for a measure nu supported on a line l with atoms c_j (masses f_j) on l.
Off-diagonal pairs span l itself, so (away from the two points where l meets the circle) the unit circle is
covered by planks of lines through the atoms, with sum_j f_j^2 K lines through c_j.  A line through c_j in
direction psi covers, at each end theta on the circle, an arc of length 2 rho / sin(phi); per unit of boundary,
lines through c_j with angular density mu_j(psi) (per unit psi, directions mod pi, int mu_j = f_j^2) cover
2 rho K mu_j(psi_j(theta)) / r_j(theta), r_j(theta) = |theta - c_j|.  Covering needs
min_theta sum_j mu_j / r_j >= 1/(2 rho K), so liminf K rho >= 1/(2 t*),
t* = max over feasible mu of min_theta sum_j mu_j(psi_j(theta)) / r_j(theta).
(The rigorous form is the dual: weights tau on the circle, as in F5'/F6.)  This script solves the LP on a grid.
Usage: python3 -I -B line_atoms_lp.py
"""
import numpy as np
from scipy.optimize import linprog

def bound(xs, fs, M=720, N=360, eta=0.02):
    th = (np.arange(M) + 0.5) * 2 * np.pi / M
    P = np.stack([np.cos(th), np.sin(th)], 1)
    keep = np.minimum(np.abs(np.sin(th)), 1) > eta          # drop boundary near l = x-axis
    P, th = P[keep], th[keep]
    J = len(xs); nv = J * N + 1                              # mu_{j,k} and t
    A, b = [], []
    for i, p in enumerate(P):
        row = np.zeros(nv); row[-1] = 1.0
        for j, x in enumerate(xs):
            v = p - np.array([x, 0.0]); r = np.hypot(*v)
            psi = np.arctan2(v[1], v[0]) % np.pi
            k = min(int(psi / (np.pi / N)), N - 1)
            row[j * N + k] -= 1.0 / ((np.pi / N) * r)
        A.append(row); b.append(0.0)
    Aeq = np.zeros((J, nv)); beq = np.array([f * f for f in fs])
    for j in range(J): Aeq[j, j * N:(j + 1) * N] = 1.0
    c = np.zeros(nv); c[-1] = -1.0
    res = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv, method='highs')
    return 1.0 / (2 * res.x[-1])

if __name__ == '__main__':
    print('check single atom at 0 (expect pi/2 = 1.5708):', round(bound([0.0], [1.0]), 4))
    print('single atom at 0.6 (expect E+t = 2.018):', round(bound([0.6], [1.0]), 4))
    print('two atoms, x0 x1 f -> bound (F7 gives pi/(4(f^2+(1-f)^2)))')
    worst = (9, None)
    for f in [0.55, 0.6, 0.7, 0.8, 0.9]:
        for x0 in [-0.9, -0.5, 0.0, 0.5, 0.9]:
            for x1 in [-0.95, -0.6, -0.2, 0.2, 0.6, 0.95]:
                if abs(x0 - x1) < 0.05: continue
                v = bound([x0, x1], [f, 1 - f], M=360, N=180)
                if v < worst[0]: worst = (v, (f, x0, x1))
        print(f, 'worst so far', round(worst[0], 4), worst[1], 'F7:', round(np.pi / (4 * (f * f + (1 - f) ** 2)), 4))

def random_search(trials=60, seed=1):
    """Random atoms on the diameter l (x-axis), dominant mass f > 1/2; returns the smallest bound found."""
    rng = np.random.default_rng(seed); worst = (9, None)
    for _ in range(trials):
        J = rng.integers(2, 5); f = rng.uniform(0.5, 1.0)
        rest = rng.dirichlet(np.ones(J - 1)) * (1 - f)
        xs = list(rng.uniform(-0.99, 0.99, J)); fs = [f] + list(rest)
        v = bound(xs, fs, M=360, N=180)
        if v < worst[0]: worst = (v, (np.round(xs, 3).tolist(), np.round(fs, 3).tolist()))
    return worst
