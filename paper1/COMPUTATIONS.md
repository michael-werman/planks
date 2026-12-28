# Computations for Paper I

This file lists the computations behind *Paper I* (`paper1/main_lean.tex`; labels below are those
of that file): which script supports which result, where it lives, and how it was run. The
paper's Appendix "Computations" (label `sec:comp`) states only what was certified and points here.
The bound λ₂(5) ≤ 0.1705 appeared only in the earlier version `paper1/main_short.tex`; its
record is kept below. That file is no longer in the working tree; it is in the git history, for example at
commit `9b51d6b`.

All paths are relative to the root of the repository
<https://github.com/michael-werman/planks>.

- `certificates/` holds programs and logs of the exact computations. The logs were written by
  `certificates/run_logged.py` and record the command, parameters, Python version, base commit,
  script SHA-256, runtime and exit status. Commands below are run from the script's folder;
  to write a log, run them as `python3 ../run_logged.py --log LOG --params TEXT SCRIPT.py ARGS`.
- `experiments/` holds the floating-point experiments.

## Summary

In `main_lean.tex` only Theorem `thm:tetra` depends on a computer (in `main_short.tex` also
λ₂(5) ≤ 0.1705). All other proofs, including their numerical steps, are by hand.

| Result in the paper | Kind | Location |
|---|---|---|
| λ₂(5) ≤ 0.1705 (`main_short.tex` only; not in `main_lean.tex`) | exact rational arithmetic, with an independent second check | `certificates/lambda2_five/` |
| Theorem `thm:tetra`: λ₃(4) = sin(π/8) (Appendix `app:tetra`) | exact branch and bound, with an independent second implementation | `certificates/lambda3_four/` |
| Proposition `prop:three`: λ₂(3) = 1/2 (Section `sec:three`) | proof by hand; exact vertex enumeration of its last step, not used in the proof | `certificates/lambda2_three_sixarc/` |
| Proposition `prop:three` (statement) | two independent exact branch-and-bound checks, not used in the proof | `certificates/lambda2_three/`, `certificates/lambda2_three_independent/` |
| Theorem 1.1(a) (formerly Proposition `prop:alld`), Corollary `cor:bang-large-n` | exact arithmetic check of a hand proof | `certificates/second_moment/` |
| Lemmas `lem:two-caps`, `lem:incidences`, `lem:tilt` and inequality `eq:second-moment` (formerly Lemma `lem:second-moment`) | proof by hand; exact and floating-point tests of its steps, not used in the proof | `experiments/bang_second_moment/` |
| Lemma `lem:B-seed` | exact arithmetic check of a hand proof | `certificates/blowup_bases/` |
| Optimised constants for the earlier pole-ball method (not quoted in the paper) | floating point | `experiments/uniform_threshold/` |
| Simplices, Conjecture `conj:simplex` for d = 3, 4 | floating point; evidence only | `experiments/simplex_d3/` |

## The bound λ₂(5) ≤ 0.1705

Paper: only in the earlier version `main_short.tex` (stated in its Section 1.2 and certified in
its Section 8, "Computations"); `main_lean.tex` does not contain this bound.

- Directory: `certificates/lambda2_five/`
- Certificate script: `certificates/lambda2_five/cert_lambda2_five.py`
- Kind: computer check in exact rational arithmetic, with an independent second check.
- What it checks: the set
  10⁻¹² · {(0,0), (10⁶,0), (686808,111689), (134167,−477248), (619207,−873598)}
  has covering radius at most 0.1705.
- Method: the square [-1,1]² is covered by a quadtree of closed dyadic boxes; a box is discarded
  if it misses the unit disc and accepted if its four corners lie in the closed 0.1705-neighbourhood
  of one of the ten lines (which is convex). All tests are in integers. Boxes down to side 2⁻¹⁴
  are needed (1940 boxes processed).
- Command: `python3 cert_lambda2_five.py 40 341/2000` (maximum depth 40, ε = 341/2000).
  Log `cert_lambda2_five.log.txt`; runtime 0.02 s.
- Independent check: `python3 cert_lambda2_five_indep.py 341/2000 25` (ternary subdivision,
  maximum depth 25). Log `cert_lambda2_five_indep.log.txt`; runtime 0.14 s.
- Sanity checks (logs `*_sharp.log.txt`, `*_below.log.txt`): both checkers also certify
  ε = 68177/400000 = 0.1704425, and the first fails, as it should, for ε = 0.170442, which is
  below the floating-point value of ρ(P).
- Notes: `certificates/lambda2_five/NOTES.md` (exact quadtree certificate, refereed 2026-12-04,
  with an independent exact checker). In floating point, ρ(P) = 0.1704421.
- Related floating-point work (not a certificate): the searches suggesting the same for
  n = 6, 7 are in `experiments/stability/NOTES.md`, Section 2.8 (B4); the exact values of
  p₂(6), p₂(7) are computed by `experiments/stability/p2_small.py`.

## Theorem `thm:tetra`: λ₃(4) = sin(π/8)

Paper: Section "The exact value for d=3" (`sec:tetra`) and Appendix "The tetrahedron: proof of
Theorem `thm:tetra`" (`app:tetra`). This is the case d = 3 of Theorem 1.1(c). The run figures below
also appear in the appendix, which remains the reference for the proof.

- Directory: `certificates/lambda3_four/`
- Certificate script: `certificates/lambda3_four/cert_lambda3_four.py`
- Independent second implementation: `certificates/lambda3_four/verify_independent.py`
- Notes: `certificates/lambda3_four/NOTES.md` (proof refereed in four parts 2026-12-05/06,
  fixes applied).
- Method: exact branch and bound over the box Ω ⊂ R⁹. The program bisects Ω at exact dyadic
  midpoints (coordinates in 2⁻⁵⁰ Z) until every box is certified by one of the tests DOM, ORD,
  INF, WIT, WIN. Floating-point arithmetic only proposes which test to try and its data (x, ξ,
  the labelling and γ, γ′). Every test is then checked in exact rational arithmetic (Python
  integers and fractions), with square roots replaced by rational bounds in the safe direction
  and s₄ = sin(π/8) by rational bounds less than 10⁻³⁰ apart. A proposal that fails the exact
  check leads to a further bisection.
- Run: 27 066 615 boxes processed, of which 13 533 308 certified
  (DOM 137 686, ORD 2 272 016, INF 2 923 504, WIN 68 782, WIT 8 131 320). The certified
  boxes are the leaves of the bisection tree of Ω (called D in the logs and code comments), so they cover Ω with disjoint
  interiors; as a check, their exact volumes add up to the volume of Ω.
- Command: `python3 cert_lambda3_four.py 4 4096 30 500000` (4 worker processes, 4096 initial
  work items, MINLOG2 = 30: the run stops if a box with all sides below 2⁻³⁰ would need
  splitting; CAP = 500000 cells per task, which only bounds memory). Requires numpy for
  the proposals. Log `cert_lambda3_four.log.txt` (2026-12-06); it records the SHA-256 hashes of
  `cert_lambda3_four.py` and of the modules it imports (`exact.py`, `proposals.py`,
  `check_step1.py`). These four hashes equal those of the files in the repository
  (unchanged since commit 477ad96).
- Runtime: 2374 s, about 40 minutes, on four cores.
- Independent implementation: `python3 verify_independent.py 4 4096 30 500000`. The tests are
  implemented separately, with a sharper radius bound for St and a different bisection, driven
  by the same floating-point proposal code; it also certifies all of Ω (13 372 144 boxes). This count depends on the
  proposal code, whose version is not pinned in this log (see below); the certification does not.
  Runtime 1835 s on four cores. Log `verify_independent.log.txt` (2026-12-04); it records the
  hash of `verify_independent.py` only, not of the `proposals.py` it imports, which was first
  committed later (56f0a16, 2026-12-05). Proposals are untrusted, so this does not affect
  soundness.
- Other logs: `check_step1.log.txt` (the exact constant of Step 1, 0.05 s) and
  `cert_mutation_tests.log.txt` (sanity and non-vacuity tests, for example that a cell
  around the extremal pencil cannot be closed without WIN; 2026-12-04, before the referee
  fixes; not cited in the paper).

## Proposition `prop:three` (three points)

Paper: Section "Three points in the plane" (`sec:three`). The proof is by hand; nothing below is used in it.

Since 2026-12-07 the proof is the six-arc proof: the midpoint of one of the arcs cut from the circle by the chord
endpoints works (since 2026-12-27 this is shown for triangles with vertices in the open disc, and a limit gives the rest). The claim reduces to four pieces I–IV of the simplex of arc lengths t (Appendix `app:sixarc`). A first version showed that each
piece lies in the right set by listing the pieces' vertices by computer and checking three sine products at each
vertex (log-concavity). The same day this step was replaced by a hand argument: a one-variable lemma on sine products
and linear inequalities (Lemma `c4:lem:sine` on sine products, Lemma `lem:sixarc` "Six arcs" and Appendix
`app:sixarc`, pieces I–IV). The vertex check now only confirms
that step:

- Directory: `certificates/lambda2_three_sixarc/`
- Certificate script: `check_sixarc.py` (Python integers and Fractions only). It lists the vertices exactly
  (14, 18, 6, 6). The 132 products are compared with 1/4: three equality pairs are identities proved in the paper,
  and the others use a rational lower bound for sin (π > 333/106, degree-7 Taylor bound). Command
  `python3 check_sixarc.py`; runtime about 1 s; log `check_sixarc.log.txt`.
- Independent second check: `verify_independent.py` (sympy exact rationals, different coordinates and method). It
  recomputes the vertex sets, compares them with the log, and rechecks every product (equality exactly, strict inequalities by sympy's evaluation). Command
  `python3 verify_independent.py check_sixarc.log.txt`; runtime about 9 s; log `verify_independent.log.txt`.
- Notes: `certificates/lambda2_three_sixarc/README.md`.

The earlier hand proof (caps and the one-dimensional Helly theorem) is in the git history. The following checks of the
statement are independent and not used in the proof:

- `certificates/lambda2_three/`: branch-and-bound check of Proposition `prop:three` away from
  the equality cases, in exact rational arithmetic. Command `python3 cert_lambda2_three.py 60`
  (maximum depth 60); runtime 1.7 s; log `cert_lambda2_three.log.txt`.
- `certificates/lambda2_three_independent/`: a second, independent branch-and-bound check,
  in exact rational arithmetic and also with interval arithmetic (mpmath). Command
  `python3 verify_independent.py --max-depth 120 --audit 50`; runtime 3.3 s (0.9 s without
  the floating-point audit); logs `run_main.log`, `run_main_noaudit.log`.

## Theorem 1.1(a) and Corollary `cor:bang-large-n`

Paper: Section "Two second moments and the proof of Theorem 1.1(a)" (`sec:alld`); in
`main_short.tex` this theorem was Proposition `prop:alld`. Since 2026-12-07 these follow from inequality `eq:second-moment` (formerly Lemma `lem:second-moment`)
(K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3)/(6(2+theta)), theta = (n-d)/(n(d-1))), proved by hand. Since round 14
(2026-12-23) Theorem 1.1(a) is C(n,d) lambda_d(n) >= kappa_2 = (1+sqrt(1297))/36 > 1.028 for all n > d >= 2
(previously 46/45): if K eps <= kappa_2, then 1 - theta >= 3(eps^2 + 2 eps^3) (separately for d >= 3 and d = 2), so
the right side of `eq:second-moment` is at least 1/18. The corollary gives liminf C(n,d) lambda_d(n) >= kappa_d.

- `certificates/second_moment/check_kappa2.py`: exact check (Python Fractions/ints) of the numerical steps of the
  current proof of Theorem 1.1(a) (36.01^2 < 1297 < 36.02^2, 1.028 < kappa_2 < 1.03, the bounds used for d >= 3 and
  for d = 2, the latter also checked directly on finite windows of n), of kappa_2/6 > 0.171 (after Proposition `prop:square`) and
  of the bounds 24^2 < 577 < 24.03^2 on kappa_d in the corollary. Run with `certificates/run_logged.py`: command
  `python3 -I -B ../run_logged.py --log check_kappa2.log.txt --params "none (exact arithmetic; finite windows as
  stated)" check_kappa2.py` from `certificates/second_moment/`; runtime 0.081 s; log `check_kappa2.log.txt`.
- `certificates/second_moment/check_one_case.py`: exact check of the one comparison of the earlier 46/45 proof (and
  that 1/44 fails it), of 23/135 > 0.170 and of arithmetic facts of the corollary; no longer quoted, kept for the
  record. Command `python3 check_one_case.py`; runtime under 0.1 s; log `check_one_case.log.txt`.
- `certificates/second_moment/check_second_moment.py`: the earlier seven-case version of the proposition (1/36 for
  d >= 2, 1/30 for d >= 3, 1/26 for d >= 8, 1/25 for d >= 11), no longer quoted; kept for the record, with its log.
- `experiments/bang_second_moment/`: the proof as first found (1/134; Bang on one cap, Minkowski), its floating-point
  tests, and the referee's checks; `improved/`: the two-cap version with the exact second-moment identity, its exact
  and floating-point scripts and the referee's checks; `simplified/`: the split into Lemmas `lem:two-caps` and
  `lem:incidences` with the shorter incidence proof (exact identity check, floating-point test, referees' checks).
  Not certificates; nothing in the paper depends on them.

Replaced method (pole balls and parameter rows: 1/600, 1/300, 1/50 for all n; 1/180, 1/90, 1/40 for K >= 1000),
kept for the record: `certificates/table_rows_rational/` (`check_rows.py`, `check_rows_v2.py`) and
`certificates/uniform_bang/`. Their READMEs use the labels of that time (`prop:uniform`, rows A-F).

## Lemma `lem:B-seed` (a seed in Z₅₆)

Paper: Section "Additive bases" (`sec:pd`). Exact arithmetic check of the hand proof.

- `certificates/blowup_bases/check_seed56.py`: checks that the sums of two distinct elements of
  A₅₆ = {0,1,12,15,22,29,32,43,44,48,50,52} cover all 56 residues. Command
  `python3 check_seed56.py`; runtime 0.02 s; log `check_seed56.log.txt`.
- Normalisation: the script's docstring and output say "sigma_2 >= 56/144 = 7/18". This uses
  the earlier normalisation σ₂ = lim p₂(n)/n². The paper now uses σ₂ = lim p₂(n)/C(n,2),
  under which the same bound reads σ₂ ≥ 7/9. The folder `certificates/sigma2_seven_eighteenths/`
  is named after the earlier normalisation.
- The paper's Appendix "Computations" names this script.
- Earlier versions of the paper printed a residue table in the proof of Lemma `lem:B-seed`. The script
  does not check that table, which was checked separately in integer arithmetic
  (`experiments/final_review_2026-12-14/F2_report.md`). The table is no longer in the paper.
- The second seed of the lemma, {0,1,2,4,7,13} in Z₂₀ for d = 3, needs no script: the proof lists its
  20 triple sums.

## Constants of the earlier pole-ball method (floating point)

Paper: no longer quoted. This paragraph was removed from the paper after the proof of
Proposition `prop:alld` and Corollary `cor:bang-large-n`; the record is kept here.

- Script: `experiments/uniform_threshold/eta_max_small_d.py`
- Method: a grid search over s₀ and r, with bisection on η₀; floating point.
- Result (formerly quoted in the paper): the constants improve only to about 1/524 (then Proposition
  `prop:alld`, d >= 2, since replaced), and to about 1/267 for d = 3 and 1/49 for d = 11 (the same proposition).

## Simplices: Conjecture `conj:simplex` for d = 3, 4 (floating point; evidence only)

Paper: Appendix "Computations" (`sec:comp`), paragraph "Simplices", and Section 1.1 (paragraph after
Conjecture `conj:simplex`).

- Directory: `experiments/simplex_d3/`; the search script is `search.py`, with logs
  `log_d3_seeds0-63.txt` (d = 3) and `log_d4_seeds0-39.txt` (d = 4) and a results file for
  d = 2 (`results_d2_seeds0-3.json`). Notes: `experiments/simplex_d3/NOTES.md`. These files
  are not in `certificates/`. An earlier local search is described in
  `experiments/generalise/NOTES.md`, Section 7.
- Computing ρ of a simplex (floating point): enumerate the Karush–Kuhn–Tucker candidates,
  namely the interior points equidistant from all d+1 facet hyperplanes and, for each active
  subset A of at most d hyperplanes, the points of the sphere equidistant from those in A at
  which x lies in the span of their normals.
- Minimisation: differential evolution followed by Nelder–Mead; 64 runs for d = 3, 40 for
  d = 4, and 4 for d = 2 as a test.
- Commands (in `experiments/simplex_d3/`): `python3 search.py 3 64 0 4 400` (983 s),
  `python3 search.py 4 40 0 4 600` (2008 s) and `python3 search.py 2 4 0 4 150`.
- Results:
  - d = 2: every run found 1/2.
  - d = 3: best value 0.38307, against sin(π/8) = 0.38268… (ratio 1.0010).
  - d = 4: best value 0.31170, against sin(π/10) = 0.30902… (ratio 1.0087).
  - Nothing below the conjectured values was found.
  - In both cases the six best simplices have all vertices within 0.08 of a line (d = 3) or a
    2-plane (d = 4) through the centre, as in Corollary `cor:simplex`; the best one is within
    0.002 (d = 3) and about 0.02 (d = 4).

## Archiving

A fixed version (git tag or Zenodo DOI, with commit) is still to be archived before
submission; see the TODO comments in the paper's Appendix `sec:comp` and its Data and code
availability statement.
