#!/usr/bin/env python3
"""EXACT (Python Fractions) evaluation of the square-norm covering radius of three lines through the centre of the
square Q = [-1,1]^2 with rational normals nu_i:
    Phi = max_{y in Q} min_i |<y,nu_i>| / (|nu_i1| + |nu_i2|)        (h_Q(nu) = |nu_1| + |nu_2|).
F(y) = min_i |f_i(y)| is linear on each cell of the arrangement of the lines f_i = 0, f_i = +-f_j and the edges of Q,
so its maximum over Q is attained at a vertex of that arrangement; all such vertices are enumerated exactly.
By Section 8 of NOTES.md (cluster limit), lambda_Q(3) <= Phi.  Normals: rational approximations (denominator 10^4) of
the FLOATING POINT optimum of central_lines_polygon.py (normal angles 28.5324, 79.1598, 139.9937 degrees)."""
from fractions import Fraction as Fr
import itertools, math

def rat(x, den=10000):
    return Fr(round(x * den), den)

angles = [28.5324, 79.1598, 139.9937]
nus = [(rat(math.cos(math.radians(a))), rat(math.sin(math.radians(a)))) for a in angles]
fs = [(a / (abs(a) + abs(b)), b / (abs(a) + abs(b))) for a, b in nus]          # f_i(y) = <y, f_i>
lines = [(a, b, Fr(0)) for a, b in fs]
for i, j in itertools.combinations(range(3), 2):
    for s in (1, -1):
        lines.append((fs[i][0] - s * fs[j][0], fs[i][1] - s * fs[j][1], Fr(0)))
edges = [(Fr(1), Fr(0), Fr(1)), (Fr(-1), Fr(0), Fr(1)), (Fr(0), Fr(1), Fr(1)), (Fr(0), Fr(-1), Fr(1))]
lines += edges
pts = [(Fr(x), Fr(y)) for x in (-1, 1) for y in (-1, 1)]
for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(lines, 2):
    det = a1 * b2 - a2 * b1
    if det == 0:
        continue
    pts.append(((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det))
best, arg = Fr(0), None
for x, y in pts:
    if abs(x) <= 1 and abs(y) <= 1:
        v = min(abs(a * x + b * y) for a, b in fs)
        if v > best:
            best, arg = v, (x, y)
print('normals:', nus)
print('Phi =', best, '=', float(best), 'attained at', (float(arg[0]), float(arg[1])))
assert best < Fr(4089, 10000) and best < Fr(1, 2)
print('Phi < 0.4089 < 1/2: OK')
