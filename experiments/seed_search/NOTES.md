# Search for restricted 2-bases of Z_N beating sigma_2 >= 7/18 (exploration, 2026-11-30)

Goal: a k-subset of Z_N with every residue a sum of two distinct elements and N/k^2 > 7/18; by Paper I,
Prop. B-blowup(b), it would improve sigma_2 (and the corollary on bases of order 2 of cyclic groups).
Haanpaa's exhaustive search (groups of order <= 90) gives p_2(k) for k <= 14; the best ratio is p_2(12)/144 = 7/18.
Thresholds to beat 7/18: k=15: N >= 88; k=16: N >= 100; k=17: N >= 113; k=18: N >= 126.

Method (`search.py`): simulated annealing on the number of uncovered residues (swap one element; 0 fixed); every hit is
re-checked exactly. Heuristic: "none" means not found, not nonexistence.

Calibration: found the known optimum k=14, N=72 within seconds; did NOT find k=12, N=56 (the extremal 7/18 seed) in
60 s; no false hits for k=13, N=62 and 66 (impossible, as p_2(13)=61 by Haanpaa).

Run (`batch.sh`, log `batch.log`, 4 cores, 2026-11-30, 45 min; commit 33404d6): k=15 with N = 88, 89, 90, 92; k=16 with
N = 100, 102; k=17 with N = 113, 115; k=18 with N = 126; three 300-s runs each. No hits.

Conclusion: no improvement found; the heuristic is too weak to be informative near the extremes (it misses N=56 for
k=12). A stronger method (compiled code, exhaustive search with symmetry breaking, or a SAT/ILP formulation) would be
needed before drawing any conclusion. Nothing here is used in a proof.
