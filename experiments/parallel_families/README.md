# Parallel-rich point sets vs the near-central barrier (FLOATING POINT exploration, not used in any proof)

Question: can configurations rich in parallel spanned lines beat the near-central barrier
rho >= sin(pi/(2N)), N = binom(n,2) (Paper I, Corollary barrier), i.e. r = rho/sin(pi/(2N)) < 1?
Reference: the bases clusters of Theorem B have r about N/p_2(n) (1.18 at n = 12, p_2(12) = 56; about 1.29 asymptotically).

Command: `python3 rho_families.py 6 8 10 12 16 20 24 30` (log `log_families.txt`, about 3 min). rho is computed per cell of
the line arrangement by LP over inscribed/circumscribed 2048-gons, cells chosen by a grid/Lipschitz bound (see docstring);
sanity checks: inscribed equilateral triangle 1/2, the square of Paper I gives h = 0.2527247.

Result: no family comes near the barrier. r ranges from 1.7 to 15 and grows with n; n^2 rho grows too, so none of these
families is even of order n^-2. Best at every n: the regular (n-1)-gon plus its centre (n^2 rho about 6-11, against about
4.0 for the bases clusters). Lattices lose lines to collinearity; points on 2-3 parallel chords are worst for large n.
