# Finite seeds (found by heuristic search; verified here exactly with Python ints by enumerating all
# d-subsets).  For each: the n elements of S are distinct mod N, and every residue mod N is a sum of d distinct
# elements of S.  Density N/n^d is printed as an exact Fraction; the constant pi*n^d/(2N) (upper bound for
# limsup n^d lambda_d(n) from this seed) is FLOATING POINT, for information only, and enters no decision.
# Command: python3 seeds.py (from this folder); writes seeds.json; exit status 0 iff every seed passes.
import itertools, json, math, sys, time
from fractions import Fraction
seeds = [
  (2, 56,  [0, 1, 12, 15, 22, 29, 32, 43, 44, 48, 50, 52]),   # A_56 of Paper I (Haanpaa, Table 4)
  (2, 56,  [3, 4, 8, 10, 12, 16, 17, 28, 31, 38, 45, 48]),   # A_56 + 16, used for the d=2 blown-up instance
  (2, 6,   [0, 1, 2, 4]),
  (3, 20,  [1, 4, 10, 17, 18, 19]),
  (3, 95,  [7, 10, 26, 40, 64, 65, 75, 83, 85, 90]),
  (3, 63,  [2, 10, 16, 18, 38, 39, 49, 56, 60]),
  (4, 66,  [0, 7, 19, 23, 46, 47, 48, 57]),
  (4, 103, [4, 9, 14, 38, 41, 44, 67, 79, 93]),
  (5, 103, [4, 9, 14, 38, 41, 44, 67, 79, 93]),   # complement of the d=4 set (9 elements, 9-4 = 5)
  (6, 63,  [2, 10, 16, 18, 38, 39, 49, 56, 60]),   # complement of the d=3 set (9 elements, 9-3 = 6)
  (5, 210, [6, 64, 67, 69, 74, 133, 153, 173, 197, 205]),
  (4, 145, [21, 45, 48, 51, 69, 82, 93, 104, 139, 143]),
  (6, 145, [21, 45, 48, 51, 69, 82, 93, 104, 139, 143]),   # complement of the d=4 set (10 elements)
  (5, 222, [7, 20, 25, 33, 59, 61, 98, 102, 171, 211]),   # added 2026-11-30: d=5 seed (10,222)
]
out = []
all_ok = True
print('d N n distinct_mod_N covers subsets density=N/n^d constant_pi_n^d/(2N)[float]')
for d, N, S in seeds:
    t0 = time.time()
    n = len(S)
    distinct = len({x % N for x in S}) == n
    subsets = 0
    sums = set()
    for c in itertools.combinations(S, d):
        subsets += 1
        sums.add(sum(c) % N)
    ok = distinct and len(sums) == N and subsets == math.comb(n, d)
    all_ok &= ok
    const = math.pi * n ** d / (2 * N)
    out.append(dict(d=d, N=N, n=n, S=S, covers=ok, distinct_mod_N=distinct, subsets_enumerated=subsets,
                    density=str(Fraction(N, n ** d)), density_float=N / n ** d,
                    constant_pi_nd_over_2N_float=const, runtime_s=round(time.time() - t0, 4)))
    print(d, N, n, distinct, ok, subsets, Fraction(N, n ** d), f'{const:.6g}')
json.dump(dict(command='python3 seeds.py',
               note='exact check: elements distinct mod N, all d-subsets enumerated with Python ints; '
                    'density_float and constant_pi_nd_over_2N_float are floating point, for information',
               seeds=out), open('seeds.json', 'w'), indent=1)
print('ALL SEEDS OK' if all_ok else 'SOME SEED FAILED')
sys.exit(0 if all_ok else 1)
