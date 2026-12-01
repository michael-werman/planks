"""EXACT check (Python ints) of a seed: n distinct residues mod N, every residue a sum of d distinct elements."""
import itertools, math
def is_seed(d, N, S):
    if len({x % N for x in S}) != len(S): return False
    return len({sum(c) % N for c in itertools.combinations(S, d)}) == N
