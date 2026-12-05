#!/usr/bin/env python3
"""FLOATING POINT. HEURISTIC formula for K central planks of equal relative width eps in the square [-1,1]^2:
(K-2) ln((1+eps)/(1-eps)) + 2 (-2 ln(1-eps)) = 4 ln 2   (see NOTES.md, Section 2.3); compared with relw.py pencil."""
import math
from scipy.optimize import brentq
L = lambda e: math.log((1 + e) / (1 - e)); C = lambda e: -2 * math.log(1 - e)
for K, num in ((6, 0.219224), (10, 0.135937), (15, None), (30, None), (100, None)):
    e = brentq(lambda e: (K - 2) * L(e) + 2 * C(e) - 4 * math.log(2), 1e-9, 0.9)
    print(K, 'formula eps %.6f total %.6f' % (e, K * e), 'numerical free pencil', num)
print('2 ln 2 =', 2 * math.log(2))
