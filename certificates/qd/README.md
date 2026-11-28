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

## Computer-assisted bounds on chi_{i,d} (Lemma "Computer-assisted" in Section 3.5)

- Command: `python3 check_chi.py`; exit status 0 means every bound passed. Then `python3 check_qd.py` checks the four
  table rows that use these bounds ("chi row d=...").
- Method: exact rational arithmetic (Python `Fraction` and integer square roots), every square root and operation rounded
  in the safe direction to a multiple of 10^-30; left Riemann sums of decreasing integrands; cell bounds on a grid of step
  min(1/2000, (1-a)/400) up to a* = 0.99 (d=4) or 0.995 (d=5,6,7); the tail a >= a* uses the monotone function of Lemma R.
- Parameters (targets T_{1,d}, T_{2,d}): d=4: 0.34, 0.34; d=5: 0.53, 0.51; d=6: 0.67, 0.61; d=7: 0.80, 0.69.
- Output (bounds obtained): d=4: 0.33488, 0.33488; d=5: 0.52202, 0.50273; d=6: 0.66736, 0.60492; d=7: 0.79085, 0.68471.
- Runtime: 2.1 s (Python 3, this container).
