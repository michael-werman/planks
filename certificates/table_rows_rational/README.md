# Certificate: Table tab:rows with rational c0 (Paper I, Lemma lem:criteria)

Exact rational arithmetic (Python `fractions.Fraction`); no floating point enters any decision.

Since 2026-12-07 every row of Table `tab:rows` takes (s0, c0) from a Pythagorean triple, so c0 = sqrt(1 - s0^2) is
rational and all table entries are exact (before, c0 was irrational and the table gave rational bounds c0^- < c0 < c0^+).
Rows (eta0, s0, c0, r, K0, tau):

- A (prop:alld, d >= 2, criterion (ii)): 1/600, 16/65, 63/65, 1/10, 3, 9/50
- B (prop:uniform, d >= 3, (i)): 1/300, 7/25, 24/25, 21/100, 4
- C (prop:uniform, d >= 11, (i)): 1/50, 189/389, 340/389, 4/25, 12
- D (cor:bang-large-n, d >= 2, (ii)): 1/180, 12/37, 35/37, 7/50, 1000, 17/50
- E (cor:bang-large-n, d >= 3, (i)): 1/90, 36/85, 77/85, 1/4, 1000
- F (cor:bang-large-n, d >= 11, (i)): 1/40, 28/53, 45/53, 17/100, 1000

`check_rows.py` checks s0^2 + c0^2 = 1, recomputes t_bar, gamma and q exactly, compares them with the table, and checks
the criterion of each row ((i): t_bar > 0, gamma > 2^-d0; (ii): t_bar >= tau, q^2 < bound < gamma). The parameters were
found by an exact search over Pythagorean triples near the earlier values (eta0, K0, tau unchanged; r adjusted in rows
B, C, E, F).

- Command: `python3 ../run_logged.py --log check_rows.log.txt --params TEXT check_rows.py` from this folder; exit status 0
  means all checks passed. Log: `check_rows.log.txt`.

**v2 (2026-12-07).** `check_rows_v2.py` is `check_rows.py` with two changes: labels after the merge of Proposition
`prop:uniform` into `prop:alld` (rows B, C), and row F used for d >= 8 instead of d >= 11 (it checks gamma > 2^-8; row F
has K0 = 1000, which does not depend on d). The paper now cites `check_rows_v2.py`; `check_rows.py` and its log are kept
unchanged.

- Command: `python3 ../run_logged.py --log check_rows_v2.log.txt --params TEXT check_rows_v2.py` from this folder; exit
  status 0 means all checks passed. Log: `check_rows_v2.log.txt`.

The earlier scripts in `../uniform_bang/` certify the previous (irrational c0) rows and are kept for the record.
