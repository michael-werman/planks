# EXACT: best c = 1/m with m on a 1/10 grid, for the two-cap method (all n > d; tail K >= 10^5).
from fractions import Fraction as Fr
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from constants_exact import check
for d0, m0 in [(2, 35), (3, 29), (8, 25), (11, 24)]:
    m = Fr(m0)
    while not check(d0, 1/m, 10**5, 'new'): m += Fr(1, 10)
    print(f"d>={d0}: c = 1/{float(m)} = {1/m} proved for all n > d")
