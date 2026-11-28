# Certificate: q_d bounds of Paper I (Section 3.5)

Exact rational arithmetic (Python `fractions.Fraction`); no floating point enters any decision.

- Command: `python3 check_qd.py` (from this folder); exit status 0 means every check passed.
- Parameters: rows (d, upper bound for C_d, c, s) = (4, 1.5708, 0.05885, 1), (5, 2, 0.04968, 1), (6, 2.3562, 0.08, 2),
  (7, 8/3, 0.08, 2.236); for d >= 8, c = 0.08 with 1/sqrt6 <= 0.40825 and sqrt(pi/2) <= 1.2534.
- Checks: every table row has h_2 > 0 and negative discriminant; the d >= 8 quadratic likewise; the rational bounds
  (pi < 3.1416, 2.236 <= sqrt5, 0.40825^2 >= 1/6, 1.2534^2 > 1.5708); the polynomial identity in (c);
  L_4 >= 25.412 and L_5 >= 125.96.
- Runtime: 0.04 s (Python 3, this container).
- Code version: written in round 10 of Paper I, on top of commit e603245; recorded in the commit that adds this folder.
