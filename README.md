# Planks through points — companion repository

Companion repository to two papers:

- **Paper I**: *Planks through points: covering by spanned hyperplanes*. Source `paper1/main_lean.tex` (pdfLaTeX,
  with `paper1/macros.tex` and `paper1/figures/`). Earlier versions (`paper1/main_short.tex`, the long
  `paper1/main.tex` and their submission copies) were removed from the working tree on 2026-12-23; they remain in the
  git history, for example at commit `9b51d6b`.
- **Paper II**: *The covering radius of flats spanned by random points in a convex body*. Source `paper2/main.tex`.

The sections below concern Paper I. `paper1/COMPUTATIONS.md` lists every computation behind it: the script, the
command, the parameters, the runtime and the log. That file is the reference. This README is an overview.

## Paper I: what depends on a computer

Two results of Paper I depend on a computer. Both are checked in exact arithmetic (Python integers and fractions):

- `certificates/lambda3_four/`: Theorem 5.9, λ₃(4) = sin(π/8) (the case d = 3 of Main Theorem (d); Appendix C). This
  is an exact branch and bound over a box in R⁹, with an independently written second checker. The main run takes
  about 40 minutes on four cores.
- `certificates/lambda2_five/`: the bound λ₂(5) ≤ 0.1705 (Sections 1.2 and 8), which is used nowhere else. This is an
  exact quadtree check, with an independent second checker. It runs in under a second.

All other proofs in Paper I are by hand, including their numerical steps. The following exact checks only confirm
steps of hand proofs; no proof uses them:

- `certificates/second_moment/check_one_case.py`: the rational comparison that ends the proof of Proposition 4.7, and
  the numerical facts of Corollary 4.8 and Remark 4.13.
- `certificates/blowup_bases/check_seed56.py`: the seed A₅₆ of Lemma 3.2. Its output still uses the earlier
  normalisation σ₂ = lim p₂(n)/n², under which the bound reads σ₂ ≥ 7/18. The paper now uses
  σ₂ = lim p₂(n)/C(n,2), under which the same bound reads σ₂ ≥ 7/9.
- `certificates/lambda2_three_sixarc/`: an exact vertex enumeration that confirms the last step of the hand proof of
  Proposition 5.3, λ₂(3) = 1/2.
- `certificates/lambda2_three/` and `certificates/lambda2_three_independent/`: two independent exact branch-and-bound
  checks of Proposition 5.3 away from its equality cases.

Floating-point experiments (evidence only) are in `experiments/`. The simplex search quoted in Section 8 is in
`experiments/simplex_d3/`.

Every log in `certificates/` was written by `certificates/run_logged.py`. A log records:

- the command and parameters;
- the date and the Python version;
- the base commit;
- the SHA-256 hash of the script (and, for the main λ₃(4) run, of the modules it imports);
- the wall time and the exit status.

## Rerunning the checks of Paper I

Run each command from the repository root. They need Python 3, plus:

- numpy for `lambda3_four`, whose floating-point proposals are then checked exactly;
- mpmath for `lambda2_three_independent`;
- sympy for `lambda2_three_sixarc/verify_independent.py`.

The two computer-dependent results:

```
cd certificates/lambda3_four && python3 cert_lambda3_four.py 4 4096 30 500000     # about 40 min on 4 cores
cd certificates/lambda3_four && python3 verify_independent.py 4 4096 30 500000    # independent check, about 30 min
cd certificates/lambda2_five && python3 cert_lambda2_five.py 40 341/2000          # under 1 s
cd certificates/lambda2_five && python3 cert_lambda2_five_indep.py 341/2000 25    # independent check, under 1 s
```

The confirmation-only checks:

```
cd certificates/second_moment && python3 check_one_case.py                         # under 1 s
cd certificates/blowup_bases && python3 check_seed56.py                            # under 1 s
cd certificates/lambda2_three_sixarc && python3 check_sixarc.py                    # about 1 s
cd certificates/lambda2_three_sixarc && python3 verify_independent.py check_sixarc.log.txt   # about 10 s
cd certificates/lambda2_three && python3 cert_lambda2_three.py 60                  # about 2 s
cd certificates/lambda2_three_independent && python3 verify_independent.py --max-depth 120 --audit 50   # about 3 s
```

To write a log as the committed ones were written, run a check through the logger, for example:

```
cd certificates/lambda2_five && python3 ../run_logged.py --log my.log.txt --params "maxdepth 40; eps 341/2000" cert_lambda2_five.py 40 341/2000
```

## Other folders

The following folders support earlier versions of the papers. The current Paper I does not cite them; they are kept
for the record.

- `paper1/main.tex` (in the git history only, e.g. commit `9b51d6b`): an earlier long version of Paper I.
- `certificates/gamma6_gamma5/`: interval and integer bounds on the hexagon angles γ₆ and γ₅ (see its `RECORD.txt`
  and `soundness.tex`).
- `certificates/qd/`: the constants of the long version's Theorem A and appendix.
- `certificates/hexagon_and_gamma5_exact/`: exact hexagon computations.
- `certificates/sigma2_seven_eighteenths/`: checks for an earlier d = 2 version of the blow-up.
- `certificates/uniform_bang/` and `certificates/table_rows_rational/`: the earlier pole-ball method for the
  improvement of Bang's bound.
- `certificates/line_measures/`: a check for an exploration in `experiments/direction_fourier/`.
- `experiments/`: Paper II uses `square_profile/` and `ball_constants/`. The other folders are explorations, notes and
  review records, and nothing in either paper depends on them.

Requirements: Python 3 (3.13 was used); numpy, mpmath and sympy as listed above; numpy and scipy for the
floating-point experiments; gcc for `certificates/gamma6_gamma5/cert.c`.
