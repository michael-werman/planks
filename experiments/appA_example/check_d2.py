#!/usr/bin/env python3
"""Exact integer check of the d = 2 example added to Appendix A (proof of prop:B-blowup(b)).
J = {1,2}, t_j = j, a_1 = nu, a_2 = nu + W0 (nu = 1 mod W0), M = a_1 a_2, g_1 = (1,1), g_2 = (1,2) by CRT.
Claims checked for all W0 <= 12 and nu = 1 mod W0, nu <= 61:
  (1) gcd(a_1, a_2) = 1;
  (2) Theta_J = [[nu - W0, -2 W0], [W0, nu + 2 W0]] equals nu I + W0 V^{-1} Delta V (V = [[1,1],[1,2]], Delta = diag(0,1))
      and has determinant M;
  (3) both columns of Theta_J lie in ker chi_J, chi_J(z) = z_1 g_1 + z_2 g_2 mod M;
  (4) chi_J maps the box {0,...,nu+3W0}^2 onto Z_M.
Exact integer arithmetic; no floating point."""
from math import gcd

def crt(r1, m1, r2, m2):
    for x in range(r1 % m1, m1 * m2, m1):
        if x % m2 == r2 % m2:
            return x
    raise ValueError

n_cases = 0
for W0 in range(1, 13):
    for nu in range(1, 62, W0):
        a1, a2 = nu, nu + W0
        assert gcd(a1, a2) == 1
        M = a1 * a2
        g1, g2 = crt(1, a1, 1, a2), crt(1, a1, 2, a2)
        Th = [[nu - W0, -2 * W0], [W0, nu + 2 * W0]]
        assert g1 == 1
        assert Th[0][0] * Th[1][1] - Th[0][1] * Th[1][0] == M
        for col in range(2):
            z1, z2 = Th[0][col], Th[1][col]
            assert (z1 * g1 + z2 * g2) % M == 0
        T = nu + 3 * W0 + 1
        if M <= 5000:
            img = {(i * g1 + j * g2) % M for i in range(T) for j in range(T)}
            assert len(img) == M, (W0, nu)
        n_cases += 1
# the matrix identity V^{-1} Delta V = [[-1,-2],[1,2]] (exact)
V = [[1, 1], [1, 2]]; Vinv = [[2, -1], [-1, 1]]; Dl = [[0, 0], [0, 1]]
mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert mm(Vinv, V) == [[1, 0], [0, 1]] and mm(Vinv, mm(Dl, V)) == [[-1, -2], [1, 2]]
print("all claims hold;", n_cases, "(W0, nu) pairs; surjectivity checked where M <= 5000")
