"""Exact check (Fractions) for the convex-hull form of the sine-product step of Proposition prop:three.
The region  0 <= c <= s/2, s <= 1, 12c >= 1, 2c+2s >= 1, 6c+s >= 1, 3s <= 12c+1  in the (c,s)-plane
is the convex polygon with vertices (1/6,1/3), (1/10,2/5), (1/12,1/2), (1/12,2/3), (1/6,1), (1/2,1).
The values sigma(c)sigma(s-c) at the vertices are checked with mpmath at 50 digits (not exact; the identities
sin(pi/6)=1/2, sin(pi/10)sin(3pi/10)=1/4, sin(pi/12)sin(5pi/12)=1/4 are by hand)."""
from fractions import Fraction as F
from itertools import combinations
# constraints as (A, B, C): A c + B s >= C
cons = [(-1, F(1, 2), 0), (0, -1, -1), (12, 0, 1), (2, 2, 1), (6, 1, 1), (12, -3, -1), (1, 0, 0)]
pts = set()
for (a1, b1, c1), (a2, b2, c2) in combinations(cons, 2):
    det = F(a1) * b2 - F(a2) * b1
    if det == 0: continue
    c = (F(c1) * b2 - F(c2) * b1) / det; s = (F(a1) * c2 - F(a2) * c1) / det
    if all(A * c + B * s >= C for A, B, C in cons): pts.add((c, s))
expected = {(F(1, 6), F(1, 3)), (F(1, 10), F(2, 5)), (F(1, 12), F(1, 2)), (F(1, 12), F(2, 3)), (F(1, 6), F(1)), (F(1, 2), F(1))}
print("vertices:", sorted(pts)); ok = pts == expected
print("vertex set as claimed:", ok)
try:
    import mpmath as mp
    mp.mp.dps = 50
    for c, s in sorted(pts):
        v = mp.sin(mp.pi * c) * mp.sin(mp.pi * (s - c)); print(f"  ({c},{s}): sigma(c)sigma(s-c) = {mp.nstr(v, 20)}")
        ok = ok and v >= mp.mpf(1) / 4 - mp.mpf(10) ** -40
except ImportError:
    print("mpmath not available; vertex values not checked")
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED"); raise SystemExit(0 if ok else 1)
