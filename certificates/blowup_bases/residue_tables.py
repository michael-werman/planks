"""Residue tables for the seeds of Paper I, Table 1 (d = 3, 4, 5), moved out of Appendix C.
For each seed (d, N0, S), lists one representation of every residue mod N0 as a sum of d distinct elements of S
(the lexicographically first d-subset), and checks it exactly with Python ints. Output: residue_tables.txt.
Command: python3 residue_tables.py (from this folder)."""
import itertools, sys, time
SEEDS = [(3, 95, [7, 10, 26, 40, 64, 65, 75, 83, 85, 90]),
         (4, 66, [0, 7, 19, 23, 46, 47, 48, 57]),
         (5, 210, [6, 64, 67, 69, 74, 133, 153, 173, 197, 205])]
t0 = time.time(); ok = True; lines = []
for d, N, S in SEEDS:
    rep = {}
    for c in itertools.combinations(S, d):
        rep.setdefault(sum(c) % N, c)
    good = len(set(S)) == len(S) and sorted(rep) == list(range(N)) and all(sum(rep[r]) % N == r for r in rep)
    ok &= good
    lines.append(f'd = {d}, N0 = {N}, S = {S}: every residue covered: {good}')
    for r in range(N):
        lines.append(f'  {r}: ' + '+'.join(map(str, rep[r])) + f' = {sum(rep[r])} = {r} mod {N}')
lines.append(f'ALL OK: {ok}; runtime {time.time() - t0:.3f} s; Python {sys.version.split()[0]}')
open('residue_tables.txt', 'w').write('\n'.join(lines) + '\n')
print(lines[-1]); sys.exit(0 if ok else 'FAILED')
