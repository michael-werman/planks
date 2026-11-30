"""Exact exploration (integers; not a certificate): can the restricted blow-up (Paper I, Prop. B-blowup(b)) be applied
to ORDINARY 2-bases of Z_N (A+A = Z_N, a+a allowed)?  The blow-up needs, for every residue r, two DIFFERENT seed indices
with l_i + l_j = r.  A residue reachable only as a double 2a is handled by a second 'virtual copy' of a (same residue,
different Vandermonde parameter t), which costs one seed element.  So an ordinary basis A of Z_N gives
  sigma_2 >= N / (|A| + |D|)^2,  D a smallest set of elements of A whose doubles are needed.
Seeds: Haanpaa (J. Integer Seq. 7 (2004), Art. 04.2.6, Table of minimum sum covers of cyclic groups).
Usage: python3 doubles.py
"""
from fractions import Fraction as Fr
from itertools import combinations
import sys

seeds = {  # k: (N, A)  -- cyclic minimum sum covers from Haanpaa's table
    2: (3, [0, 1]), 3: (5, [0, 1, 2]), 4: (9, [0, 1, 3, 4]), 5: (13, [0, 1, 2, 6, 9]), 6: (19, [0, 1, 3, 12, 14, 15]),
    7: (21, [0, 1, 3, 7, 11, 15, 19]), 8: (30, [0, 1, 3, 9, 11, 12, 16, 26]), 9: (35, [0, 1, 3, 13, 15, 17, 27, 29, 30]),
    10: (43, [0, 1, 2, 3, 10, 15, 21, 25, 31, 36]), 11: (51, [0, 1, 3, 7, 10, 15, 18, 22, 24, 25, 38]),
    12: (63, [0, 1, 3, 8, 12, 18, 22, 27, 29, 30, 43, 50]), 13: (67, [0, 1, 2, 3, 4, 5, 6, 16, 24, 33, 40, 49, 57]),
}
best_restricted = Fr(56, 144)   # 7/18 from the restricted seed A_56 (Haanpaa), the value used in Paper I
ok = True
for k, (N, A) in seeds.items():
    full = {(a + b) % N for a in A for b in A}
    assert full == set(range(N)), (k, "not a sum cover")
    distinct = {(a + b) % N for a, b in combinations(A, 2)}
    need = sorted(set(range(N)) - distinct)            # residues only reachable as doubles
    # smallest D with {2a : a in D} covering 'need' (several a may share a double when N is even)
    cand = {r: [a for a in A if (2 * a) % N == r] for r in need}
    D = []
    for r in need:                                     # each needed residue needs one a with 2a = r; distinct r need distinct a
        D.append(cand[r][0])
    ratio = Fr(N, (k + len(D)) ** 2)
    print(f"k={k:2d} N={N:3d} ordinary ratio N/k^2={float(Fr(N,k*k)):.4f}  double-only residues={len(need)}  "
          f"bound N/(k+|D|)^2={float(ratio):.4f}  {'>' if ratio > best_restricted else '<='} 7/18={float(best_restricted):.4f}")
print("exit status 0" if ok else "FAIL")
