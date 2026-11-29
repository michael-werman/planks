"""Exact values of c_{B^d} (Corollary 2.2 of Paper II) for 2 <= d <= 5, 1 <= j <= d-1, by sympy (exact Gamma values).
c = (j+1)! (j+1) d / 2 * B(a/2, w+1) B(a/2, j/2) / B(a/2, w+j/2),  a = d-j,  w = j(d+1)/2,  B = Euler beta function.
Usage: python3 ball_table.py
"""
import time, sympy as sp
t0 = time.time()
B = lambda x, y: sp.gamma(x) * sp.gamma(y) / sp.gamma(x + y)
for d in range(2, 6):
    for j in range(1, d):
        a = d - j; w = sp.Rational(j * (d + 1), 2); A = sp.Rational(a, 2)
        c = sp.simplify(sp.factorial(j + 1) * (j + 1) * sp.Rational(d, 2) * B(A, w + 1) * B(A, sp.Rational(j, 2)) / B(A, w + sp.Rational(j, 2)))
        print(d, j, c, "%.4f" % float(c))
print("runtime %.2f s" % (time.time() - t0))
