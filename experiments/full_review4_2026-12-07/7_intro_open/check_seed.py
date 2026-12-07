# Exact: Haanpaa seed (12,56) covers Z_56 by sums of two distinct elements; 56/144 = 7/18.
from itertools import combinations
from fractions import Fraction as F
A=[0,1,12,15,22,29,32,43,44,48,50,52]
assert len(A)==12 and {(a+b)%56 for a,b in combinations(A,2)}==set(range(56))
assert F(56,144)==F(7,18)
# p_d(d+1) = d+1: d-sums of a (d+1)-set are total minus one element, so at most d+1 residues
print("seed ok")
