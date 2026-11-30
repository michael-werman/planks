# Certificate: q_d bounds of Paper I (Appendix A)

Exact rational arithmetic (Python `fractions.Fraction`); no floating point enters any decision.

- Command: `python3 check_qd.py` (from this folder); exit status 0 means every check passed.
- Parameters: rows (d, upper bound for C_d, c, s) = (4, 1.5708, 0.05885, 1), (5, 2, 0.04968, 1), (6, 2.3562, 0.08, 2),
  (7, 8/3, 0.08, 2.236); for d >= 8, c = 0.08 with 1/sqrt6 <= 0.40825 and sqrt(pi/2) <= 1.2534.
- Checks: every table row (Proposition A.1 of the current paper; Appendix A writes the quadratic's coefficients as Psi_2, Psi_1, Psi_0 and the parameters as c*, s*, which this script calls h_2, h_1, h_0 and c, s) has h_2 > 0 and negative discriminant, and its printed entries agree with the
  exact values (h_i to six decimals, discriminant to three significant figures); the d >= 8 quadratic likewise; the rational bounds
  (pi < 3.1416, 2.236 <= sqrt5, 0.40825^2 >= 1/6, 1.2534^2 > 1.5708); the polynomial identity in (c);
  L_4 >= 25.412 and L_5 >= 125.96.
- Runtime: 0.04 s (Python 3, this container).
- Code version: written in round 10 of Paper I, on top of commit e603245; recorded in the commit that adds this folder.

## Historical, not cited by the current paper: bounds on chi_{i,d} (former Lemma A.1)

- Command: `python3 check_chi.py`; exit status 0 means every bound passed. (The table rows that used these bounds have been
  removed from the paper and from check_qd.py.)
- Method: exact rational arithmetic (Python `Fraction` and integer square roots), every square root and operation rounded
  in the safe direction to a multiple of 10^-30; left Riemann sums of decreasing integrands; cell bounds on a grid of step
  min(1/2000, (1-a)/400) up to a* = 0.99 (d=4) or 0.995 (d=5,6,7); the tail a >= a* uses the monotone function of Lemma R; a* is the first grid point >= 0.99 or 0.995 (printed
  exactly in the log), and the Riemann sums run to a last node y_L with 1 - y_L <= 10^-9.
- Parameters (targets T_{1,d}, T_{2,d}): d=4: 0.34, 0.34; d=5: 0.53, 0.51; d=6: 0.67, 0.61; d=7: 0.80, 0.69.
- Output (bounds obtained): d=4: 0.33488, 0.33488; d=5: 0.52202, 0.50273; d=6: 0.66736, 0.60492; d=7: 0.79085, 0.68471.
- Runtime: 2.0 s (Python 3.13.18, this container).

## Run logs

`check_qd.log.txt` (current) and `check_chi.log.txt` (historical) hold the full output of `python3 check_qd.py` and `python3 check_chi.py`, run from
this folder with Python 3.13.18 (2026-11-28), with exit status and wall time (0.04 s and 2.0 s). The logs were made on
top of commit 0ff80d6, with the script revisions (docstrings, table comparison, simplified `powk`, exact a* printed)
recorded in the commit that adds the logs. The first version of this folder was added in commit 42344a4.

## Theorem A(b): the constants c_2, c_3

- Command: `python3 check_cd.py`; exit status 0 means both checks passed. Log: `check_cd.log.txt`.
- Method: exact Fractions; c_d is the root of the decreasing function h(c) = g_d((1+c)/(d+1)) - c of the proof of
  Theorem A(b), so h(c0) > 0 gives c_d > c0. Parameters: c0 = 0.0535 (d = 2), 0.0714 (d = 3).
- Output: both PASS; c_2 ~ 0.053579, c_3 ~ 0.071497 (floating point, for information). Runtime under 0.1 s.

## Note (2026-11-29)
Paper I no longer uses Lemma A.1 or the bounds on chi_{i,d}: Lambda_d is now the hand formula (formerly Lambda^h_d), and
check_qd.py checks only the four hand rows of the table of Proposition A.2, the d >= 8 quadratic and L_4, L_5.
check_chi.py and its log are kept for the record but are not cited by the paper.

## lambda_2(3) > 0.3511 and lambda_2(4) > 0.1770 (open problem on small n)

- Command: `python3 check_lambda2.py` (from this folder); exit status 0 means every check passed.
- Method: exact rational arithmetic (`fractions.Fraction`). With F(K,r) = K r - 1 - g_2(r) and
  g_2(r) = ((1-r^2)/3)/(5+r+5r^2/6) (the d = 2 case of the finite-n bound of Proposition A-quant), checks
  F(3, 35119/100000) < 0 and F(6, 177009/1000000) < 0. As F(K, .) is increasing on [0,1], this gives
  lambda_2(3) >= 0.35119 > 0.3511 and lambda_2(4) >= 0.177009 > 0.1770.
- Runtime: 0.03 s (Python 3.13.18). Log: `check_lambda2.log.txt`. Run on top of commit e3b32b7; added in the commit that
  adds this section.
