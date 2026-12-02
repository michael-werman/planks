#!/usr/bin/env python3
"""Exhaustive integer check of Lemma lem:B-seed (Paper I, short version): every residue of Z_56 is a sum of two
distinct elements of A_56 = {0,1,12,15,22,29,32,43,44,48,50,52}; hence p_2(12) >= 56 and sigma_2 >= 56/144 = 7/18.
Exit status 0 iff the check passes."""
import sys
from fractions import Fraction as F
from itertools import combinations
A = [0, 1, 12, 15, 22, 29, 32, 43, 44, 48, 50, 52]
assert len(set(A)) == 12 and all(0 <= a < 56 for a in A)
covered = {(a + b) % 56 for a, b in combinations(A, 2)}
ok = covered == set(range(56)) and F(56, 12 ** 2) == F(7, 18)
print('residues covered: %d of 56; 56/144 = %s' % (len(covered), F(56, 144)))
print('ALL CHECKS PASSED' if ok else 'CHECK FAILED')
sys.exit(0 if ok else 1)
