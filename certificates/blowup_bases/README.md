# Certificates: seeds and blown-up restricted bases (Paper I: Table 1, the lemma on the seed A_56, the proposition on p_d(n)(b); numbering changes between versions)

Exact integer arithmetic (Python ints; `verify_cert.py` uses numpy int64 with an overflow guard, assert 3N < 2^62); no
floating point enters any decision. Run every command from this folder,
with Python 3.13.18. The logs below were made on 2026-11-28 on top of commit dfc21d5; the script changes (local output
paths, A_56 added, residue tables printed to stdout) are recorded in the commit that adds this README.

## Seeds (Table 1)
- `python3 seeds.py > seeds.log.txt` checks every seed by enumerating all d-subsets and writes `seeds.json` (rerunning it rewrites the runtime field of the
  committed `seeds.json`).
  Seeds: d=2 A_56 = {0,1,12,15,22,29,32,43,44,48,50,52} in Z_56 (the set of the lemma on the seed A_56, from Haanpaa, Table 4) and its
  translate A_56+16; d=3 (10,95); d=4 (8,66); d=5 (10,210); plus some smaller and alternative seeds. Runtime < 0.1 s.
- `python3 residue_tables.py > residue_tables.txt` prints one representation of every residue for the four seeds of
  Table 1 (d=2,3,4,5) and checks each exactly; all four tables (d=2,3,4,5) are given only here, in `residue_tables.txt`. Runtime < 0.01 s.

## Two large explicit restricted bases (illustration of the proposition on p_d(n), part (b); not used in any proof)
Built by a variant of the blow-up in `blowup.py` (moduli a_k differing by 6, not the moduli nu+(k-1)W of Appendix B):
- `python3 make_cert.py d2_l12 20` -> `d2_l12_t20.json`: d=2, n=10296, N=40269320, N/n^2=0.37987, from the seed A_56+16.
- `python3 make_cert.py d3_l6b 8` -> `d3_l6b_t8.json`: d=3, n=1596, N=301206620, N/n^3=0.074091, from the seed
  {1,4,10,17,18,19} in Z_20.
- `python3 verify_cert.py <file>.json > <file>.verify.txt` checks that every residue is a sum of d distinct elements by
  enumerating all d-subsets, using nothing from the construction. Runtimes: 1.1 s (d=2) and 17.8 s (d=3).
- `python3 blowup.py <config> t v` checks only the needed level-subset sums (smaller instances).
