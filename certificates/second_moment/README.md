# Certificate: rational comparisons for Proposition prop:alld (Paper I, Lemma lem:second-moment)

Exact arithmetic (Python `fractions.Fraction` and ints); no floating point enters any decision. Confirmation only: the
proof in the paper is by hand, and every comparison is a short rational computation.

Lemma `lem:second-moment`: for an n-point P in the unit ball with eps = rho(P) < infinity and n > d >= 2,
K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3)/(6(2 + theta)), theta = (n-d)/(n(d-1)). Proposition `prop:alld` follows from
the criterion 6(2 + theta_bar)((1+c) - 1/(1+c)) <= 1 - r^2 - 2r^3 with r = (1+c)/K_min, in seven cases
(1/36 for d = 2; 1/30 for d >= 3; 1/26 for d >= 8; 1/25 for d >= 11).

`check_second_moment.py` checks the seven cases, the values of r, the bounds on theta and K used (on finite windows; the
general facts are by hand), that the next fractions (1/35, 1/29, 1/25, 1/24) fail the same comparison, and the
square-root facts of Corollary `cor:bang-large-n`.

- Command: `python3 ../run_logged.py --log check_second_moment.log.txt --params TEXT check_second_moment.py` from this
  folder; exit status 0 means all checks passed. Log: `check_second_moment.log.txt`.

Proofs and their history: `experiments/bang_second_moment/` (first version, 1/134) and
`experiments/bang_second_moment/improved/` (two caps and the second-moment identity; checked by the referee). The
earlier parameter rows (`certificates/table_rows_rational/`, `certificates/uniform_bang/`) certify the replaced
pole-ball method and are kept for the record.
