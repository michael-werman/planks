# Structured vs random seeds (exploration, not a certificate)

`families.py d m1 m2 ...`: for each m, the largest N (scanning downward) for which a set of the family covers Z_N by sums
of d distinct elements, and its efficiency N/C(m,d). Coverage is decided exactly (integer DP). Families: random m-subsets
(best of 3 tries per N; a lower bound for random sets), the order-m multiplicative subgroup of Z_p^* (p prime), and that
subgroup with 0. Logs: `log_d3_small.txt` (as reported in chat, m = 12..36), `log_d3_large.txt`, `log_d4.txt` (2026-12-01).

Result. Random sets: efficiency about 1/ln N, falling (d = 3: 0.41 at m = 12, 0.12 at m = 96). Subgroups: about 1.5-1.9
times better, but also falling (d = 3: 0.44 to 0.22), consistent with the heuristic that a multiplier group G only
reduces the coupon-collector loss from ln N to ln(N/|G|) >= ln(N/m), i.e. a factor about d/(d-1). Symmetry alone does not
remove the logarithm.
