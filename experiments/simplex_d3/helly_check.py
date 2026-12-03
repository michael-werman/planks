#!/usr/bin/env python3
"""FLOATING POINT sanity check of the Helly reduction (not a proof, not a certificate).
Claim: four caps K_i = {x in S^2: <x,c_i> >= t_i}, all t_i > 0, centres c_i not positively dependent
(0 not in conv{c_i}), have a common point iff every three of them do.
(Helly in R^3 for the unit ball and the four half-spaces <x,c_i> >= t_i; a point x of the ball in all of them has
x != 0 and x/|x| still satisfies <x/|x|,c_i> >= t_i/|x| >= t_i.)
Checks: (1) regular-tetrahedron example: without the hemisphere condition, every three caps meet but all four do not;
(2) for random planes and all 16 sign patterns with t > 0: wmargin >= 0  <=>  (hemisphere and all triples meet).
Usage: python3 helly_check.py N Mmax seed"""
import sys, itertools, math, numpy as np
import global_window as GW
s = GW.s

def triple_meets(C, t):
    """min |x| over {<x,C_a> >= t_a, a in triple}, compared with 1 (projection of 0 onto a polyhedron)."""
    best = math.inf
    for r in (1, 2, 3):
        for S in itertools.combinations(range(3), r):
            A = C[list(S)]; G = A @ A.T
            if abs(np.linalg.det(G)) < 1e-14: continue
            x = A.T @ np.linalg.solve(G, t[list(S)])
            if np.all(C @ x - t >= -1e-12): best = min(best, np.linalg.norm(x))
    return best <= 1 + 1e-12, best

def pos_dependent(C):
    a = np.linalg.svd(C.T)[2][-1]          # null vector of the 3x4 matrix
    return np.all(a > 1e-12) or np.all(a < -1e-12)

def tetra():
    V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
    t = np.full(4, math.cos(math.radians(85)))            # caps of radius 85 degrees
    tri = all(triple_meets(V[list(T)], t[list(T)])[0] for T in itertools.combinations(range(4), 3))
    print(f"tetrahedron, radius 85 deg: every three meet = {tri}, all four margin = {GW.wmargin(V, t):.4f}, "
          f"positively dependent = {pos_dependent(V)}")

def main(N, Mmax, seed):
    rng = np.random.default_rng(seed); n = agree = disagree = skipped = 0; bad_hemi_nonempty = 0
    for _ in range(N):
        U = rng.normal(size=(4, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; m = rng.uniform(-Mmax, Mmax, 4)
        for eps in itertools.product([1, -1], repeat=4):
            e = np.array(eps); C = e[:, None] * U; t = s + e * m
            if np.any(t <= 0): skipped += 1; continue
            exact = GW.wmargin(C, t) >= 0
            dep = pos_dependent(C)
            if dep and exact: bad_hemi_nonempty += 1
            hel = (not dep) and all(triple_meets(C[list(T)], t[list(T)])[0] for T in itertools.combinations(range(4), 3))
            n += 1
            if hel == exact: agree += 1
            else: disagree += 1
    print(f"N={N} Mmax={Mmax} seed={seed}: patterns tested {n}, agree {agree}, disagree {disagree}, "
          f"skipped (some t<=0) {skipped}, positively dependent but nonempty {bad_hemi_nonempty}")

if __name__ == "__main__":
    tetra(); main(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]))
