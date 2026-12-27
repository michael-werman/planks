# Certificate: rational comparisons for Proposition prop:alld and Corollary cor:bang-large-n (Paper I)

Exact arithmetic (Python `fractions.Fraction` and ints); no floating point enters any decision. Confirmation only: the
proof in the paper is by hand, and every comparison is a short rational computation.

Lemma `lem:second-moment`: for an n-point P in the unit ball with eps = rho(P) < infinity and n > d >= 2,
K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3)/(6(2 + theta)), theta = (n-d)/(n(d-1)).

- `check_one_case.py` (current paper): Proposition `prop:alld` in one case. With theta < 1 and K >= 3, K eps < 46/45
  would give eps < r = 46/135 and 46/45 - 45/46 > (1 - r^2 - 2r^3)/18, which is false. The script checks this exactly,
  that 1/44 fails the same comparison, the bounds on theta and K used (on a finite window; the general facts are by
  hand), 23/135 > 0.170 (then Remark `rem:square`; now the text after Proposition `prop:square`), and the arithmetic facts of Corollary `cor:bang-large-n`.
  Command: `python3 ../run_logged.py --log check_one_case.log.txt --params TEXT check_one_case.py` from this folder;
  exit status 0 means all checks passed. Log: `check_one_case.log.txt`.
- `check_second_moment.py` (earlier version, kept for the record): the criterion
  6(2 + theta_bar)((1+c) - 1/(1+c)) <= 1 - r^2 - 2r^3 with r = (1+c)/K_min in seven cases (1/36 for d = 2; 1/30 for
  d >= 3; 1/26 for d >= 8; 1/25 for d >= 11), that the next fractions (1/35, 1/29, 1/25, 1/24) fail, and the
  square-root facts of the corollary. Log: `check_second_moment.log.txt`.

Proofs and their history: `experiments/bang_second_moment/` (first version, 1/134) and
`experiments/bang_second_moment/improved/` (two caps and the second-moment identity; checked by the referee). The
earlier parameter rows (`certificates/table_rows_rational/`, `certificates/uniform_bang/`) certify the replaced
pole-ball method and are kept for the record.
