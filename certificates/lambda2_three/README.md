# Certificate: lambda_2(3) = 1/2 (Paper I)

Independent computer check (not used in the proof; the paper's proof of Proposition prop:three is by hand) that every triangle with vertices in the closed unit disc has a point of the unit circle at
distance >= 1/2 from its three side lines. The mathematics (set-up, Lemmas 1-3, Proposition P, Lemmas BC, EQ, CEN) is in
`experiments/lambda2_three/NOTES.md`, Sections 2-6; floating-point explorations are in that folder too.
Refereed (accept with fixes, fixes applied): `experiments/lambda2_three/referee_report.md`.

Exact arithmetic (Python ints and `fractions.Fraction`); floats only propose candidate rationals, and every inequality used
is checked exactly.

- `cert_lambda2_three.py` — branch and bound proving Proposition P outside the neighbourhoods of Lemmas BC, CEN, EQ.
  Command: `python3 cert_lambda2_three.py 60` (maximal depth 60). Exit status 0 means every box was discarded.
  Output: 20 301 boxes, deepest level 34, 27 certified lower bounds R_lo; discards 6 552 by a triple, 3 177 infeasible,
  366 by BC, 46 by CEN, 10 by EQ.
- `cen_constants.py` — the numerical constants in the proof of Lemma CEN (8 exact checks). Command: `python3 cen_constants.py`.
- `cert_mutation_tests.py` — sanity checks, not part of the proof: 0 <= R - R_lo <= 1.0009e-9 (floating point), and at
  depth 60 switching off BC / CEN / EQ leaves 132 / 168 / 18 undecided boxes, so each hand lemma is needed.
  Command: `python3 cert_mutation_tests.py`.

## Run logs

`*.log.txt` are written by `python3 ../run_logged.py --log <script>.log.txt --params <text> <script>.py [args]`, run from
this folder (header: command, parameters, date, Python version, base commit, script status, sha256, wall time, exit status).
The 2026-12-01 logs: Python 3.13.18, on top of commit ef217fc, scripts not yet committed in their current form (identify
them by sha256). Wall times: 1.7 s, 0.05 s, 7.3 s.

`cert_lambda2_three.log.old.txt` and `cen_constants.log.old.txt` are the first runs (2026-11-30, in
`experiments/lambda2_three/`, on top of a670f48), made before the referee's documentation fixes; identical counts.
