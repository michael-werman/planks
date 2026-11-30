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

Since 2026-11-30 the logs `check_qd.log.txt`, `check_cd.log.txt`, `check_lambda2.log.txt`, `check_cd_exact.log.txt` and
`check_qd_table_disc.log.txt` are written by `python3 ../run_logged.py --log <script>.log.txt --params <text> <script>.py`,
run from this folder. Each starts with a header: command, parameters, date, Python version, base commit
(`git rev-parse HEAD`) and whether the script is committed unchanged, has uncommitted changes or is not yet committed,
the script's sha256, wall time and exit status; then the script's output. The 2026-11-30 logs were made with Python
3.13.18 on top of commit 6096c5d; `check_qd.py`, `check_cd.py` and `check_lambda2.py` were unchanged since that commit,
`check_cd_exact.py` and `check_qd_table_disc.py` were not yet committed. Wall times: check_qd 0.029 s, check_cd 0.027 s,
check_lambda2 0.050 s, check_cd_exact 0.037 s, check_qd_table_disc 0.031 s (including interpreter start).

The previous logs (shorter headers) are kept as `check_qd.log.old.txt` (2026-11-28, commit 0ff80d6 plus the script
revisions recorded in the commit that adds the logs), `check_cd.log.old.txt` and `check_lambda2.log.old.txt` (commit
e3b32b7). `check_chi.log.txt` (historical) holds the full output of `python3 check_chi.py` (Python 3.13.18,
2026-11-28, 2.0 s) and was not regenerated. The first version of this folder was added in commit 42344a4.

## Theorem A(b): the constants c_2, c_3

- Command: `python3 check_cd.py`; exit status 0 means both checks passed. Log: `check_cd.log.txt`.
- Method: exact Fractions; c_d is the root of the decreasing function h(c) = g_d((1+c)/(d+1)) - c of the proof of
  Theorem A(b), so h(c0) > 0 gives c_d > c0. Parameters: c0 = 0.0535 (d = 2), 0.0714 (d = 3).
- Output: both PASS; c_2 ~ 0.053579, c_3 ~ 0.071497 (floating point, for information). Runtime under 0.1 s.
- `python3 check_cd_exact.py` (added 2026-11-30; log `check_cd_exact.log.txt`; exit status 0 iff all checks pass), exact
  Fractions only: computes h_2(0.0535), h_2(0.0536), h_3(0.0714), h_3(0.0715) and asserts that they equal the values
  printed in the proof of Theorem A(b) (38186957/471219698000, -267307/12782776250, 1021336707/10386327245000,
  -95209/28901326000); checks 6 sqrt3/(96 sqrt(3 pi/2) + 185) >= 6*1.732/(96*2.1709 + 185) = 6495/245879 > 0.026 from
  1.732^2 <= 3, 2.1709^2 >= 3*3.1416/2 and pi < 3.1416 (the last proved from Machin's formula with exact
  alternating-series bounds); and the small rational steps of the same paragraph (c_2 sqrt2 > 0.075,
  Lambda_d(1) <= 4 C_d + 7, 24(4C+7)+17 = 96C+185, the rho = 1/2 values, 1/(3A_d) < 1/9, 10/27 < 1/2). Runtime 0.04 s.

## Table tab:qd: discriminants of the exact and of the printed Psi_i

- `python3 check_qd_table_disc.py` (added 2026-11-30; log `check_qd_table_disc.log.txt`), exact Fractions: for each row
  d = 4..7 computes Psi_1^2 - 4 Psi_2 Psi_0 both from the exact Psi_i and from the printed (six-decimal) Psi_i, their
  difference and the a-priori bound for rounding radius 5e-7, and checks: printed Psi_i = exact Psi_i rounded; Psi_2 > 0
  and discriminant < 0 for both the exact and the printed Psi_i; difference <= bound < 1e-5.
- Result: exact -1.52e-5, -9.44e-5, -0.545, -0.880 (these are what the table prints); from the printed Psi_i
  -1.61e-5, -9.31e-5, -0.545, -0.880. So for d = 4, 5 the printed discriminants are not reproducible from the printed
  Psi_i; both are negative, and the differences (-8.9e-7, +1.3e-6) are below the a-priori bounds (2.1e-6) and 1e-5.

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
- Runtime: 0.03 s (Python 3.13.18). Log: `check_lambda2.log.txt` (regenerated 2026-11-30 with the full header, on top of
  commit 6096c5d; the first log, on top of commit e3b32b7, is `check_lambda2.log.old.txt`); added in the commit that
  adds this section.

- `python3 check_cd_bounds.py` (added 2026-11-30; log `check_cd_bounds.log.txt`, run with `../run_logged.py`; exit status 0 iff all checks pass): exact (Fractions/ints) check of the rational steps in the bounds on c_d in the proof of Theorem A(b) of Paper I (eq:cd-bounds, c_d sqrt d > 0.075), plus a redundant end-to-end check for d = 4..5000 with rational enclosures of square roots.
