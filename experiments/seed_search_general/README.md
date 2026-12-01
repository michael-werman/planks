# Seed search for restricted d-bases, d = 2..6 (heuristic; not a certificate)

Simulated annealing (`anneal.c`, build: `gcc -O2 -o anneal anneal.c -lm`) driven by `search.py` (coarse scan of N
downward from 0.95 C(n,d), then a fine scan above the first hit, since coverage is not monotone in N). Every reported seed is
re-checked exactly (Python ints, all d-subsets) by `verify.py`. A failure proves nothing.

Run of 2026-12-01: `python3 search.py 1.0`; stopped by hand after d = 4, n = 12 (log `log_search.txt`, seeds in
`results.jsonl`). It reproduced Haanpaa's p_2(12) = 56 and p_2(14) = 72, and found the 4-seed (10, 148) (previous: 145), but
it falls short of known seeds for d = 3 (n = 10: 88 against 95), so its efficiencies for larger n are not reliable.
Conclusion: search cannot address sigma_d for large d (useful seeds need n of order d^2 and N of order n^d/d!).
The older d = 2 search is in `../seed_search/`.
