# Certificates: seeds and blown-up restricted bases (Paper I: Table 1, the lemma on the seed A_56, the proposition on p_d(n)(b); numbering changes between versions)

Exact integer arithmetic (Python ints; `verify_cert.py` uses numpy int64 with an overflow guard, assert 3N < 2^62); no
floating point enters any decision. Run every command from this folder,
with Python 3.13.18. The logs of the two large bases below were made on 2026-11-28 on top of commit dfc21d5; the script
changes (local output paths, A_56 added, residue tables printed to stdout) are recorded in the commit that adds this
README. The seed and residue-table logs were regenerated on 2026-11-30 (see "Logs" below).

## Seeds (Table 1)
- `python3 seeds.py` checks every seed by enumerating all d-subsets (and that its elements are distinct mod N) and writes
  `seeds.json` (rerunning it rewrites the runtime fields of `seeds.json`); exit status 0 iff every seed passes.
  Seeds: d=2 A_56 = {0,1,12,15,22,29,32,43,44,48,50,52} in Z_56 (the set of the lemma on the seed A_56, from Haanpaa, Table 4) and its
  translate A_56+16; d=3 (10,95); d=4 (8,66); d=5 (10,222) (Table 1 since 2026-11-30; the earlier (10,210) is kept in seeds.json); plus some smaller and alternative seeds, among them a d=6
  seed (10,145) (complement of the d=4 set in Z_145), and, added 2026-11-30, the d=5 seed
  {7,20,25,33,59,61,98,102,171,211} in Z_222 (density 111/50000; pi n^d/(2N) ~ 707.57 in floating point), which is not
  (yet) in Paper I. The output prints each density N/n^d as an exact Fraction and pi n^d/(2N) in floating point (for
  information only). Runtime 0.035 s (14 seeds).
- `python3 residue_tables.py` prints one representation of every residue for the four seeds of
  Table 1 (d=2,3,4,5) and checks each exactly; all four tables (d=2,3,4,5) are given only here, in `residue_tables.txt`. Runtime < 0.02 s.

## Logs (format since 2026-11-30)
`seeds.log.txt` and `residue_tables.txt` are written by `python3 ../run_logged.py --log <log> --params <text> <script>`
(for seeds.py also `--hash-after seeds.json`), run from this folder. Each starts with a header: command, parameters, date,
Python version, base commit (`git rev-parse HEAD`) and whether the script is committed unchanged or has uncommitted
changes, the script's sha256 (and that of `seeds.json` after the run), wall time and exit status; then the script's
output. The 2026-11-30 logs were made with Python 3.13.18 on top of commit 6096c5d; `seeds.py` then had uncommitted
changes (the d=5 seed (10,222), the distinct-mod-N check, exit status, the floating-point constant), `residue_tables.py`
was unchanged. The previous files (no header, 2026-11-28, commit dfc21d5) are kept as `seeds.log.old.txt`,
`seeds.old.json` and `residue_tables.old.txt`; the residue table itself is unchanged.

## Two large explicit restricted bases (illustration of the proposition on p_d(n), part (b); not used in any proof)
Built by a variant of the blow-up in `blowup.py` (moduli a_k differing by 6, not the moduli nu+(k-1)W of Appendix B):
- `python3 make_cert.py d2_l12 20` -> `d2_l12_t20.json`: d=2, n=10296, N=40269320, N/n^2=0.37987, from the seed A_56+16.
- `python3 make_cert.py d3_l6b 8` -> `d3_l6b_t8.json`: d=3, n=1596, N=301206620, N/n^3=0.074091, from the seed
  {1,4,10,17,18,19} in Z_20.
- `python3 verify_cert.py <file>.json > <file>.verify.txt` checks that every residue is a sum of d distinct elements by
  enumerating all d-subsets, using nothing from the construction. Runtimes: 1.1 s (d=2) and 17.8 s (d=3).
- `python3 blowup.py <config> t v` checks only the needed level-subset sums (smaller instances).


Since 2026-11-30 `residue_tables.py` uses the d=5 seed (10,222) {7,20,25,33,59,61,98,102,171,211} in place of (10,210); log regenerated with `../run_logged.py` (header: command, parameters, Python version, base commit, sha256, wall time, exit status).

2026-12-04: `check_seed56.log.txt` re-run at a commit containing the script (same SHA-256); the earlier log is
`check_seed56.log.old.txt`.
