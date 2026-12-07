# Computations for Paper I

This file lists the computations behind *Paper I* (`paper1/main_short.tex`): which script
supports which result, where it lives, and how it was run. The paper's Section "Computations"
(label `sec:comp`) states only what was certified and points here.

All paths are relative to the root of the repository
<https://github.com/michael-werman/planks>.

- `certificates/` holds programs and logs of the exact computations. The logs record the
  command, parameters, Python version, base commit, script SHA-256, runtime and exit status.
- `experiments/` holds the floating-point experiments.

## Summary

Two results depend on a computer. All other proofs, including their numerical steps, are by hand.

| Result in the paper | Kind | Location |
|---|---|---|
| λ₂(5) ≤ 0.1705 (Section `sec:intro-upper`) | exact rational arithmetic, with an independent second check | `certificates/lambda2_five/` |
| Theorem `thm:tetra`: λ₃(4) = sin(π/8) (Appendix `app:tetra`) | exact branch and bound, with an independent second implementation | `certificates/lambda3_four/` |
| Proposition `prop:three`: λ₂(3) = 1/2 (Section `sec:three`) | proof by hand; exact vertex enumeration of its last step, not used in the proof | `certificates/lambda2_three_sixarc/` |
| Proposition `prop:three` (statement) | two independent exact branch-and-bound checks, not used in the proof | `certificates/lambda2_three/`, `certificates/lambda2_three_independent/` |
| Proposition `prop:alld`, Corollary `cor:bang-large-n` | exact arithmetic check of a hand proof | `certificates/second_moment/` |
| Lemmas `lem:two-caps`, `lem:incidences`, `lem:second-moment` | proof by hand; exact and floating-point tests of its steps, not used in the proof | `experiments/bang_second_moment/` |
| Lemma `lem:B-seed` | exact arithmetic check of a hand proof | `certificates/blowup_bases/` |
| Optimised constants for the earlier pole-ball method (not quoted in the paper) | floating point | `experiments/uniform_threshold/` |
| Simplices, Conjecture `conj:simplex` for d = 3, 4 | floating point; evidence only | `experiments/simplex_d3/` |

## The bound λ₂(5) ≤ 0.1705

Paper: Section "Upper bounds: clusters and additive bases" (`sec:intro-upper`); nothing else in
the paper uses this bound.

- Directory: `certificates/lambda2_five/`
- Certificate script: `certificates/lambda2_five/cert_lambda2_five.py`
- Kind: computer check in exact rational arithmetic, with an independent second check.
- What it checks: the set
  10⁻¹² · {(0,0), (10⁶,0), (686808,111689), (134167,−477248), (619207,−873598)}
  has covering radius at most 0.1705.
- Notes: `certificates/lambda2_five/NOTES.md` (exact quadtree certificate, refereed 2026-12-04,
  with an independent exact checker). In floating point, ρ(P) = 0.1704421.
- Related floating-point work (not a certificate): the searches suggesting the same for
  n = 6, 7 are in `experiments/stability/NOTES.md`, Section 2.8 (B4); the exact values of
  p₂(6), p₂(7) are computed by `experiments/stability/p2_small.py`.

## Theorem `thm:tetra`: λ₃(4) = sin(π/8)

Paper: Section "The exact value for d=3" (`sec:tetra`) and Appendix "Proof of Theorem
`thm:tetra`" (`app:tetra`). This is the case d = 3 of Main Theorem (d). The run figures below
also appear in the appendix, which remains the reference for the proof.

- Directory: `certificates/lambda3_four/`
- Certificate script: `certificates/lambda3_four/cert_lambda3_four.py`
- Independent second implementation: `certificates/lambda3_four/verify_independent.py`
- Notes: `certificates/lambda3_four/NOTES.md` (proof refereed in four parts 2026-12-05/06,
  fixes applied).
- Method: exact branch and bound over the box D ⊂ R⁹. The program bisects D at exact dyadic
  midpoints (coordinates in 2⁻⁵⁰ Z) until every box is certified by one of the tests DOM, ORD,
  INF, WIT, WIN. Floating-point arithmetic only proposes which test to try and its data (x, λ,
  the labelling and γ, γ′). Every test is then checked in exact rational arithmetic (Python
  integers and fractions), with square roots replaced by rational bounds in the safe direction
  and s = sin(π/8) by rational bounds less than 10⁻³⁰ apart. A proposal that fails the exact
  check leads to a further bisection.
- Run: 27 066 615 boxes processed, of which 13 533 308 certified
  (DOM 137 686, ORD 2 272 016, INF 2 923 504, WIN 68 782, WIT 8 131 320). The certified
  boxes are the leaves of the bisection tree of D, so they cover D with disjoint interiors;
  as a check, their exact volumes add up to the volume of D.
- Runtime: about half an hour on four cores.
- Independent implementation: the tests implemented separately, with a different bisection;
  it also certifies all of D (13 372 144 boxes).

## Proposition `prop:three` (three points)

Paper: Section "Three points in the plane" (`sec:three`). The proof is by hand; nothing below is used in it.

Since 2026-12-07 the proof is the six-arc proof: the midpoint of one of the arcs cut from the circle by the chord
endpoints works. The claim reduces to four pieces of the simplex of half-arc lengths. A first version showed that each
piece lies in the right set by listing the pieces' vertices by computer and checking three sine products at each
vertex (log-concavity). The same day this step was replaced by a hand argument: a one-variable lemma on sine products
and linear inequalities ("Sine products", "A linear condition", "The four pieces"). The vertex check now only confirms
that step:

- Directory: `certificates/lambda2_three_sixarc/`
- Certificate script: `check_sixarc.py` (Python integers and Fractions only). It lists the vertices exactly
  (14, 18, 6, 6). The 132 products are compared with 1/4: three equality pairs are identities proved in the paper,
  and the others use a rational lower bound for sin (π > 333/106, degree-7 Taylor bound). Runtime about 1 s.
- Independent second check: `verify_independent.py` (sympy exact rationals, different coordinates and method). It
  recomputes the vertex sets, compares them with the log, and rechecks every product (equality exactly, strict inequalities by sympy's evaluation). Runtime about 10 s.
- Notes: `certificates/lambda2_three_sixarc/README.md`.

The earlier hand proof (caps and the one-dimensional Helly theorem) is in the git history. The following checks of the
statement are independent and not used in the proof:

- `certificates/lambda2_three/`: branch-and-bound check of Proposition `prop:three` away from
  the equality cases, in exact rational arithmetic.
- `certificates/lambda2_three_independent/`: a second, independent branch-and-bound check,
  in exact rational arithmetic and also with interval arithmetic.

## Proposition `prop:alld` and Corollary `cor:bang-large-n`

Paper: Section "Two second moments" (`sec:alld`). Since 2026-12-07 these follow from Lemma `lem:second-moment`
(K eps - 1/(K eps) > (1 - eps^2 - 2 eps^3)/(6(2+theta)), theta = (n-d)/(n(d-1))), proved by hand: 1/45 for all
n > d >= 2 (one rational comparison, using theta < 1 and K >= 3), and liminf n^d lambda_d(n)/d! >= kappa_d.

- `certificates/second_moment/check_one_case.py`: exact check of the one comparison of the proof (and that 1/44
  fails it), of 23/135 > 0.170 (Remark `rem:square`) and of the arithmetic facts of the corollary. Runtime under
  0.1 s; command, commit and hash in the log `check_one_case.log.txt`.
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

- `certificates/blowup_bases/check_seed56.py`

## Constants of the earlier pole-ball method (floating point)

Paper: no longer quoted. This paragraph was removed from the paper after the proof of
Proposition `prop:alld` and Corollary `cor:bang-large-n`; the record is kept here.

- Script: `experiments/uniform_threshold/eta_max_small_d.py`
- Method: a grid search over s₀ and r, with bisection on η₀; floating point.
- Result (formerly quoted in the paper): the constants improve only to about 1/524 (then Proposition
  `prop:alld`, d >= 2, since replaced), and to about 1/267 for d = 3 and 1/49 for d = 11 (the same proposition).

## Simplices: Conjecture `conj:simplex` for d = 3, 4 (floating point; evidence only)

Paper: Section "Computations" (`sec:comp`), paragraph "Simplices", and open problem
`op:simplex`.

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
submission; see the TODO comments in the paper's Section `sec:comp` and its Data and code
availability statement.
