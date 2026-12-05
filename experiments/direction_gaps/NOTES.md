# Direction gaps: how evenly can n points spread their spanned directions?

Started 2026-12-04 (research subagent session; repository commit `4d16bff`). Only this folder was written; nothing
here is refereed, nothing is in the paper, and `certificates/` was not touched (the exact checks below live in this
folder; moving one to `certificates/` is the author's call). `LITERATURE.md` in this folder is written by a separate
literature agent and was not read or edited by me.

Status labels: **PROVED (unrefereed)** = complete proof below, not checked by the `referee` agent;
**EXACT** = computer result in exact integer/rational/cyclotomic arithmetic (the program's argument is given; not
refereed, not a certificate in the sense of `certificates/`); **EVIDENCE (FLOATING POINT)**; **HEURISTIC**;
**CONJECTURE**. No literature is cited from memory; where a reference would be needed it says `TODO verify ref`.
Results of this repository that are used: the cluster lemma `lem:B-lemma2-flats` and the Construction Theorem of
`paper1/main_short.tex`; B3/B4 of `../stability/NOTES.md` (B3 refereed there); the paper's certified
`lambda_2(5) <= 0.1705` (`certificates/lambda2_five/`).

Notation. `P` a finite planar set, not all collinear, `|P| = n`, `K = C(n,2)`. `D(P) ⊂ R/πZ` the set of directions
of the lines through two points of `P`; `G(P)` its largest gap (length of the longest arc of `R/πZ` minus the
distinct directions); `g(n) = inf_P G(P)`. Trivially `g(n) >= π/K`. `p_2(n)` as in the paper. "KG/π" is the
normalised gap (1 = perfect).

## 0. Summary

| # | Statement | Status |
|---|---|---|
| S1 | Symmetries: `G` is invariant under similarities only; an affine map acts on `D(P)` by the Möbius action of its linear part on `RP^1` | PROVED (trivial) |
| S2 | Near-central check: `rho(P) >= sin(G(P)/2) - δ(P)` (`δ` = largest distance from the centre to a spanned line); hence the best `liminf n^2 rho` over near-central sequences with `n^2 δ -> 0` is **exactly** `L := liminf n^2 g(n)/2`; with `δ -> 0` at an arbitrary rate it lies in `[π, L]` (equality not known) | PROVED (unrefereed) |
| S3 | `p_2(n)` for `n = 3..10`: 3, 6, 9, 13, 17, 24, 30, 36 | EXACT (brute force) |
| S4 | Best `KG/π` found, general sets: n=5: 1.0903881, n=6: **1.0566634**, n=7: **1.0701380**, n=8: **1.0769231** (= 28/26, a lattice set), n=9: 1.1875454 (800 starts only); circle (additive basis) values `K/p_2(n)`: 1.1111, 1.1538, 1.2353, 1.1667, 1.2 | EVIDENCE (FLOATING POINT) for optimality; the upper bounds are EXACT (S5) |
| S5 | Exact upper bounds: `g(5) < 1.09039 π/10`, `g(6) < 1.05667 π/15`, `g(7) < 1.07014 π/21`, `g(8) <= π/26`, `g(9) < 1.18755 π/36 < π/30`; so `g(n) < π/p_2(n)` for `n = 5,...,9`, and `λ_2(6) <= 0.11043`, `λ_2(7) <= 0.07997`, `λ_2(8) <= sin(π/52) = 0.06038` | EXACT (rational configurations, `certify_gap.py`) / PROVED (n=8, elementary) |
| S6 | **No perfect configuration** (K distinct equally spaced directions) for `n = 5, ..., 9` (exact search) and `n = 10, 11, 14, 15` (via S9); hence `g(n) > π/K` for these `n` | EXACT (`lattice_dirs.py`) + B3(2) |
| S7 | Every 4-point set (no three collinear) whose 6 directions lie in `(π/N)Z` with **N odd** is concyclic, for all odd `N <= 73` and `N = 91, 105` (Section 3.3); for even `N` there are many non-concyclic ones | EXACT for the listed `N`; CONJECTURE for all odd `N` |
| S8 | Perfect restricted 2-bases of `Z_N` exist only for `n <= 4` (elementary Fourier proof; the paper cites [GS, Thm 5] for this) | PROVED (unrefereed) |
| S9 | S7+S8 ⇒ no perfect configuration whenever `K` is odd and S7 holds for `N = K` (covers `n = 6, 7, 10, 11, 14, 15`: `K = 15, 21, 45, 55, 91, 105`) | PROVED (unrefereed) given S7 for `N = K` |
| S10 | Lattice-direction sets (all directions in `(π/N)Z`, all `N` multiples realised, no three collinear): the largest such `N` is 9, 13, 18 for `n = 5, 6, 7` (n=7: circle + centre, beats `p_2(7) = 17`); "circle + centre" gives `N = 26 > p_2(8) = 24` for `n = 8` | EXACT |
| S11 | Optima are not concyclic for `n = 5..8`: n=5 lies on an ellipse (affine image of a non-lattice circle configuration), n=6, 7 lie on no conic, n=8 = 7 points of a circle + its centre | EVIDENCE (FLOATING POINT) except n=8 (EXACT) |
| S12 | Any bound `g(n) >= (1+c)π/K` (`c > 0`, all large `n`) implies `σ_2 <= 1/(2(1+c)) < 1/2`, which the paper records as open; so Task 3 contains an open additive problem | PROVED (trivial) |
| S13 | Weak structural facts towards lower bounds (few small gaps; concyclic `L^2` bound `p_2(n) <= K - n/2 + O(√n)`) | PROVED (unrefereed) |

Verdict on the main question. For every `n` we could treat (`5 <= n <= 9`) the circle/additive-basis construction is
**not** optimal: general sets have strictly smaller largest gap (S4, S5; exact for the upper bounds). The improvement
is 1–13% in `K G/π` (n=9: only 1%, with a weak search). For `n = 6, 7, 8` the values `n^2 G/2 = 3.98, 3.92, 3.87` are already below the paper's
asymptotic upper bound `9π/7 ≈ 4.04` for `liminf n^2 λ_2(n)` — but fixed-`n` sets do not give asymptotic bounds
without a blow-up, and **I found no blow-up for non-concyclic sets** (Section 5). Whether `n^2 g(n) -> π/σ_2`
(circle asymptotically optimal) remains open; nothing here decides it. A perfect configuration does not exist for
the `n` we could check (S6, S9).

(Sections 1–6 follow; the commands are in Section 7.)

## 1. Setting, symmetries, and the near-central relation

**S1 (symmetries).** Rotations shift `D(P)`, reflections negate it, translations and homotheties fix it; so `G` is
invariant under similarities, and configurations can be normalised to `p_1 = (0,0)`, `p_2 = (1,0)` (4 parameters
removed; `2n - 4` remain). An affine map `x -> Ax + b` sends the direction of `u` to that of `Au`: it acts on
`D(P) ⊂ RP^1` by the Möbius map induced by `A ∈ GL_2(R)`, which is not an isometry of `R/πZ` unless `A` is a
similarity; so affinely equivalent sets have different gaps. (Projective maps move the line at infinity, i.e.
directions become the intersection points of the spanned lines with another line; no invariance.) Consequence used
below: points on an ellipse are an affine image of points on a circle, so their directions are a Möbius image of
the circle's directions `{(α_i+α_j)/2 + π/2}`; for a parabola `y = x^2` the chord through `(a,a^2)`, `(b,b^2)` has
slope `a + b`; for the hyperbola `xy = 1` the chord through `(a,1/a)`, `(b,1/b)` has slope `-1/(ab)`. In each case
parallel chords correspond to equal sums in a one-parameter group (rotations / translations / dilations); the paper
cites [Pilatte, Prop. 2.2] for this correspondence. Every 5 points with no three collinear lie on a unique conic.

*Infimum.* `g(n)` is an infimum; a minimising sequence normalised to diameter 1 may degenerate (points merging). B3(2)
of `../stability/NOTES.md` (refereed) shows: `g(n) = π/K` iff some `n`-set has `K` equally spaced directions
("perfect"). Whether the infimum is attained in general was not needed and not checked.

**Proposition S2 (near-central; PROVED, unrefereed).** Let `B` be the closed unit disc, `rho(P)` the covering radius of
the spanned lines in `B` (as in the paper), and `δ(P)` the largest distance from `0` to a spanned line (so
`δ(P) <= max_{p∈P}|p|`).
(a) `rho(P) >= sin(G(P)/2) - δ(P)`.
(b) For every `Q`, `rho(sQ) -> sin(G(Q)/2)` as `s -> 0` (`lem:B-lemma2-flats`(iii) with `j = d-1 = 1`, or B3(1)).
(c) Hence, with `L := liminf_n n^2 g(n)/2`:
   - every sequence `P_n` (`|P_n| = n`) with `n^2 δ(P_n) -> 0` has `liminf n^2 rho(P_n) >= L`, and some such sequence
     has `liminf n^2 rho(P_n) = L`;
   - for sequences with `δ(P_n) -> 0` at an arbitrary rate the best `liminf n^2 rho(P_n)` lies in `[π, L]`; the lower
     bound is the paper's near-central barrier (planar case), the upper bound is the first item. I do not know whether
     it equals `L`.
   - `π <= L <= π/(2σ_2) <= 9π/7` (lower: `g(n) >= π/K` and `n^2 π/(2K) = π n/(n-1)`; upper: `g(n) <= π/p_2(n)`, the
     circle construction, and `p_2(n)/n^2 -> σ_2 >= 7/18`).

So the statement in the task ("liminf over near-central configurations of `n^2 rho` equals `liminf n^2 g(n)/2`") is
correct for *fast* near-central sequences (`δ = o(n^{-2})`), which is what the cluster lemma produces; for slower
ones only "`<=`" is proved, since lines at distance `≫ n^{-2}` from the centre can in principle exploit offsets
(as the square does for `n = 4`, paper Remark rem:square).

*Proof.* (a) Let `ψ` be the midpoint of a largest gap of `D(P)` and `x = (cos ψ, sin ψ)`. A spanned line `ℓ` with
unit normal `u` is `{y : <y,u> = m}` with `|m| <= δ(P)`, and `|<x,u>| = |sin ∠(x, ℓ)| >= sin(G(P)/2)` because the
direction of `ℓ` is at distance `>= G/2` from `ψ` in `R/πZ` and `sin` is increasing on `[0, π/2]`. So
`dist(x, ℓ) = |<x,u> - m| >= sin(G/2) - δ`, for every `ℓ`; and `x ∈ B`. (b) is the cited lemma. (c) First item, lower
bound: `n^2 rho(P_n) >= n^2 sin(g(n)/2) - n^2 δ(P_n)` by (a) and `G(P_n) >= g(n)`; and `g(n) <= π/p_2(n) <= π/n -> 0`,
so `n^2 sin(g(n)/2) = (1 + o(1)) n^2 g(n)/2`. Attainment: choose `Q_n` with `G(Q_n) <= g(n)(1 + 1/n)`, then by (b)
`s_n` so small that `rho(s_nQ_n) <= sin(G(Q_n)/2) + n^{-3}` and `n^2 s_n max|Q_n| -> 0`; then
`n^2 rho(s_nQ_n) <= n^2 g(n)(1+1/n)/2 + 1/n` (using `sin x <= x`), and `n^2 g(n) <= π n^2/p_2(n)` is bounded as
`p_2(n)/n^2 -> σ_2 > 0`; so `liminf n^2 rho(s_nQ_n) <= L`. Second item: the sequence of the first item has `δ -> 0`. ∎

(For fixed `n` the same argument gives B3(1): the optimal near-central value is `sin(g(n)/2)`.)

## 2. Small n: numerics and exact upper bounds

`gap_opt.py` (FLOATING POINT): sequential linear programming (SLP) with a trust region on the epigraph form
`min t, gap_k <= t` (cyclic order of the directions frozen at the current point, step accepted only if the true
largest gap drops), multistart from Gaussian / concyclic / random-conic / circle+centre / conic+point / two-circle
starts plus basin hopping around the best; `chains.py` runs independent basin-hopping chains; `polish.py` and
`grow.py` start from given sets. At a non-degenerate local minimum `2n - 3` gaps are active (`2n - 4` free
parameters plus `t`), and the optima found for `n = 5, 6` have exactly `2n - 3` active gaps. `certify_gap.py` (EXACT):
for the float coordinates rounded to `10^{-12}` (rationals), sorts the `K` directions exactly and proves
`tan(gap) < T <= tan(cπ/K)` for every consecutive pair, with `T` a Taylor lower bound for `tan` at `c·π_lo/K`,
`π_lo = 3.14159265358979` (all Taylor coefficients of `tan` are positive).

| n | K | `p_2(n)` | circle `K/p_2` | circle+centre | best found `KG/π` (FLOATING POINT) | how often | exact upper bound (`certify_gap.py` / Section 3.4) |
|---|---|---|---|---|---|---|---|
| 3 | 3 | 3 | 1 | – | 1 (equilateral) | – | `g(3) = π/3` |
| 4 | 6 | 6 | 1 | 1 | 1 | – | `g(4) = π/6` |
| 5 | 10 | 9 | 1.1111 | none | **1.0903881** | 118/400 starts (seed 11) | `G < 1.09039 π/10` (also `< π/9`) |
| 6 | 15 | 13 | 1.1538 | 1.25 | **1.0566634** | 254/1500 (seed 12), rerun 3000 (seed 22): same | `G < 1.05667 π/15` (also `< π/14`) |
| 7 | 21 | 17 | 1.2353 | 1.1667 | **1.0701380** | seed 13 only; seeds 23, 31 (chains), 113 reached only 1.1009, 1.1009, 1.1005 | `G < 1.07014 π/21` (also `< π/19`) |
| 8 | 28 | 24 | 1.1667 | **1.0769** | 1.0769231 (lattice, circle + centre); best non-lattice found 1.1063 (chains, seed 32) | – | `g(8) <= π/26` (exact construction) |
| 9 | 36 | 30 | 1.2 | 1.2 | 1.1875454 (not on a conic) | 16/800 (seed 19); lattice starts (circle, centre) are rigid local minima at 1.2 | `G < 1.18755 π/36` (also `< π/30`) |

Hence, EXACT: `g(n) < π/p_2(n)` for `n = 5, ..., 9`, and with the cluster lemma (`λ_2(n) <= sin(G(Q)/2)` for
every `n`-set `Q`, by `lem:B-lemma2-flats`(iii) / B3(1)): `λ_2(6) < sin(1.05667π/30) = 0.110429`,
`λ_2(7) < sin(1.07014π/42) = 0.079961`, `λ_2(8) <= sin(π/52) = 0.060378`, `λ_2(9) < sin(1.18755π/72) = 0.051794` (Construction Theorem:
`sin(π/26) = 0.1205`, `sin(π/34) = 0.0923`, `sin(π/48) = 0.0654`, `sin(π/60) = 0.0523`). For `n = 5` the paper already has the
certified `λ_2(5) <= 0.1705` with the same optimal set (B4 / `certificates/lambda2_five`). These `λ_2` bounds are
limits along shrinking clusters, not finite certificates; a finite certificate as for `n = 5` (quadtree on `sQ`
for an explicit small `s`) has not been made.

The best sets (coordinates in `best5.json`, `best6.json`, `best7.json`, normalised `p_1 = (0,0)`, `p_2 = (1,0)`;
the exact rationals used are printed in `log_certify.txt`):
- n=5: `(0,0), (1,0), (0.88582360, 0.48826671), (0.22289899, 0.25185800), (0.76386486, -0.58792528)`.
- n=6: `(0,0), (1,0), (0.07619630, -0.70165306), (1.17664692, -0.19123846), (0.62472601, -1.07993670),
  (1.14600151, -0.46095519)`.
- n=7: `(0,0), (1,0), (2.08425724, -0.28224463), (0.41378009, -0.68412284), (0.20072936, -0.49696437),
  (1.07733197, 0.93799089), (0.13437053, 0.54354942)`.
- n=8: `e^{2πi b/26}`, `b ∈ {0,1,2,4,10,18,24}`, and `0`.
- n=9: in `best9.json` (exact rationals in `log_certify.txt`).

## 3. Perfect configurations and lattice-direction sets (exact)

### 3.1 Reduction to labels (the argument behind `lattice_dirs.py`)

Call `P` an *`N`-lattice set* if, after a rotation, all its spanned directions lie in `(π/N)Z` and no three points are
collinear; label the pair `{i,j}` by `d_ij ∈ Z_N` (direction `π d_ij/N`). It is *covering* if every residue occurs
(then `G(P) = π/N` exactly) and *perfect* if moreover `N = K` (all labels distinct). Normalise `p_1 = 0`,
`p_2 = 1` (complex), `d_12 = 0`, and write `a_j = π d_1j/N`, `b_j = π d_2j/N` (`j >= 3`); no three collinear means
`0, a_3, a_4, ...` are pairwise distinct mod `π`, and so are `0, b_3, b_4, ...`, and `a_j ≠ b_j`.

*Lemma 3.1 (PROVED, unrefereed).* (i) `p_j = e^{i a_j} sin b_j / sin(b_j - a_j)`. (ii) For `3 <= j < k`, the line
`p_j p_k` has direction `x` (mod `π`) iff
`sin(b_j - a_j) sin(x - a_k) sin b_k = sin b_j sin(x - a_j) sin(b_k - a_k)`,   (Q_jk)
and (Q_jk) has exactly one solution `x` mod `π`.
*Proof.* (i) `p_j` is on the line through `0` with direction `a_j`, and `p_j - 1` is parallel to `e^{i b_j}`: the
cross product `e^{ia_j} × e^{ib_j} · sin b_j/sin(b_j-a_j) - 1 × e^{ib_j} = sin b_j - sin b_j = 0` (with
`u × v = Im(ū v)`). (ii) `p_k - p_j` is parallel to `e^{ix}` iff `p_k × e^{ix} = p_j × e^{ix}`, i.e.
`sin b_k sin(x-a_k)/sin(b_k-a_k) = sin b_j sin(x-a_j)/sin(b_j-a_j)`; multiply out. Both coefficients
`α = sin(b_j-a_j) sin b_k`, `β = sin b_j sin(b_k-a_k)` are nonzero, and `x -> sin(x-a_k)/sin(x-a_j)
= cos(a_j-a_k) + sin(a_j-a_k) cot(x-a_j)` is injective mod `π` as `a_j ≠ a_k`; so the solution is unique (and
`p_j ≠ p_k` as `a_j ≠ a_k`). ∎

So an `N`-lattice set is the same as a labelling `d` with `d_12 = 0`, the no-three-collinear conditions, and (Q_jk)
for all `3 <= j < k` with `x = π d_jk/N` (plus three distinct labels in each triangle `{i,j,k}`, `i,j,k >= 3`).
*Exactness.* With `ζ = e^{iπ/N}`, `(2i)^3 sin(πu/N) sin(πv/N) sin(πw/N) = Σ_{±} ±ζ^{±u±v±w}`, so (Q_jk) is the
vanishing of an explicit element of `Z[ζ]`, decided exactly by reducing the integer polynomial modulo the
cyclotomic polynomial `Φ_{2N}` (the minimal polynomial of `ζ`). The program computes the real solution `x*` of
(Q_jk) in floating point only to find the nearest lattice point `m`, and then tests (Q_jk) at `m` exactly. By
uniqueness, a lattice solution exists iff `m` passes: if a lattice solution exists it equals `x*`, and the floating
error (about `10^{-13}`) is far below the half-spacing `π/(2N)`. So "no" answers are exact, and every "yes" is an
exactly verified labelling (its float realisation is printed and re-checked, error `< 10^{-14}`).
The search: `d_13, d_23`, then for `k = 4, ..., n` all admissible `(d_1k, d_2k)`, the forced `d_jk`
(`3 <= j < k`), pruning on the conditions; 'perfect' mode requires all labels distinct, 'cover' mode prunes when the
labels used so far plus the pairs still to be labelled cannot reach `N`; 'all' mode lists every lattice set.

### 3.2 Results (EXACT; `log_lattice_A.txt`, `log_lattice_B.txt`)

| n | K | perfect (`N = K`) | covering `N`-lattice sets for `p_2(n) < N < K` | largest covering `N` |
|---|---|---|---|---|
| 3 | 3 | exist (equilateral) | – | 3 |
| 4 | 6 | exist (e.g. hexagon vertices `{0,1,2,4}`; also non-concyclic ones, e.g. `(0,0),(1,0),(3/2,±√3/2)`) | – | 6 |
| 5 | 10 | **none** (648 nodes) | – | 9 = `p_2(5)` |
| 6 | 15 | **none** (6422 nodes) | `N = 14`: none | 13 = `p_2(6)` |
| 7 | 21 | **none** (81020 nodes) | `N = 20, 19`: none; `N = 18`: **exist** (circle + centre) | 18 > `p_2(7) = 17` |
| 8 | 28 | **none** (99922 nodes, `--canon`) | `N = 27`: none; `N = 26`: **exist** (circle + centre) | 26 > `p_2(8) = 24` |
| 9 | 36 | **none** (643810 nodes, 290 s, `--canon`) | not searched | `>= 30` |

(The "no three collinear" restriction matters only for covering sets with `N <= K - 2`; a collinear triple wastes two
labels.) With B3(2): **`g(n) > π/K` for `n = 5, 6, 7, 8, 9`**, i.e. the near-central value of the paper's barrier
is not attained for these `n`. Runs without `--canon` for `n <= 7` (`n = 7`, `N = 21` repeated with `--canon`:
11780 nodes, same answer); `--canon` (points `3..n` ordered by `d_1j`, WLOG as these labels are distinct) for
`n >= 8`. Independent FLOATING POINT cross-check for `n = 5` (`crosscheck_perfect5.py`): for all `9! = 362880`
bijections `pairs -> Z_10` with `σ(12) = 0` the linear realisation system has only the translations as solutions
(kernel dimension 2); the same code finds the 32 labelled perfect 4-point sets that the exact search finds for
`n = 4`.

### 3.3 Quadrilaterals with odd denominators (EXACT; `quad_classify.py`, `log_quad_3_40.txt`, `log_quad_odd.txt`)

All 4-point `N`-lattice sets (labelled, `p_1 = 0`, `p_2 = 1`) were listed and classified: concyclic (exact
inscribed-angle test on labels: `A, B, C, D`, no three collinear, are concyclic iff `d_AC - d_BC ≡ d_AD - d_BD`
mod `N`), orthocentric (`N` even, the three pairs of opposite sides perpendicular), with a pair of parallel opposite
sides, or other. Result: **for all odd `N <= 73` and `N = 91, 105`, every 4-point `N`-lattice set is concyclic**; for every
even `N` in `[6, 40]` there are non-concyclic ones (orthocentric and with a parallel pair of opposite sides; for `N >= 8` also others) (e.g. `N = 30`:
36000 "other" labelled sets out of 60464). CONJECTURE: this holds for all odd `N`. It should follow from the known
classification of rational solutions of the trigonometric Ceva equation `sin x_1 sin x_3 sin x_5 = sin x_2 sin x_4 sin x_6`
(rational-angle quadrilaterals, "adventitious angles"; TODO verify ref — Poonen–Rubinstein-type classification),
if all its sporadic solutions have even denominators; I did not check this.

*Lemma 3.2 (S8; PROVED, unrefereed; the paper cites [GS, Thm 5] for the statement).* There is no `A ⊂ Z_N` with
`|A| = n >= 5` such that every residue is a sum of two distinct elements of `A` in exactly one way (i.e. `N = K`).
*Proof.* Let `f(ξ) = Σ_{a∈A} e(aξ/N)`. For `ξ ≠ 0`, `f(ξ)^2 - f(2ξ) = Σ_{a≠b} e((a+b)ξ/N) = 2 Σ_{x∈Z_N} e(xξ/N) = 0`,
so `f(ξ)^2 = f(2ξ)` (also when `2ξ = 0`, where it says `f(N/2)^2 = n`). Write `N = 2^a m`, `m` odd. If `ξ` has order
not a power of 2, then `η = 2^a ξ ≠ 0` has odd order and lies on a cycle of the doubling map,
`η = 2^r η`, so `|f(η)| = |f(η)|^{2^r}` and `|f(η)| ∈ {0,1}`, whence `|f(ξ)| = |f(η)|^{2^{-a}} ∈ {0,1}`. If `ξ` has
order `2^j` (`1 <= j <= a`), `|f(ξ)| = n^{2^{-j}}`; there are `2^{j-1}` such `ξ`. Parseval,
`Σ_ξ |f(ξ)|^2 = nN`, gives (`ξ = 0`; elements of order `2^j`; the rest)
`nN <= n^2 + Σ_{j=1}^{a} 2^{j-1} n^{2^{1-j}} + N`. If `a = 0` (`N` odd) this is `(n-1)N <= n^2`, i.e.
`(n-1)^2 <= 2n` for `N = n(n-1)/2`: false for `n >= 4`. If `a >= 1`: the `j = 1` term is `n`, and the others are
`<= 2^{j-1}√n`, so `(n-1)N <= n^2 + n + 2^a√n`; with `2^a <= N = n(n-1)/2` this gives
`(n-1)^2 <= 2n + 2 + (n-1)√n`, false for `n >= 7`. The even cases below 7: `n = 5` (`N = 10`, `a = 1`:
`(n-1)N = 40 <= n^2 + n = 30`, false); `n = 6` has `N = 15` odd. ∎

*Corollary 3.3 (S9; PROVED, unrefereed, given 3.3's computation for `N = K`).* If `K = C(n,2)` is odd and every 4-point
`K`-lattice set is concyclic (true for all odd `N <= 73` and `N = 91, 105`), there is no perfect `n`-point configuration (`n >= 5`).
*Proof.* A perfect `P` is a `K`-lattice set (all directions distinct, so no three collinear); its 4-subsets are
`K`-lattice sets, hence concyclic, so `P` lies on the circle through `p_1, p_2, p_3`. Put `p_k = c + r e^{iα_k}`;
by the chord rule the directions are `(α_i+α_j)/2 + π/2`, so `α_i + α_j ∈ 2θ_0 + (2π/K)Z` for all `i < j`; with three
indices, `α_j - α_k ∈ (2π/K)Z`, so `α_k = α_1 + 2π b_k/K`, `b_k ∈ Z_K`, and the labels are `b_i + b_j + const`. They are
distinct and cover `Z_K`: contradiction with Lemma 3.2. ∎

With these `N` this covers `n ∈ {6, 7, 10, 11, 14, 15}` (`K = 15, 21, 45, 55, 91, 105`); `n = 6, 7`
were also done directly in 3.2. For even `K` (`n ≡ 0, 1 mod 4`) the reduction fails (non-concyclic lattice
quadrilaterals abound) and only the direct search is available (`n = 5`, `8`).

### 3.4 Circle plus centre (EXACT; `bases.c` mode 1, `centre_basis.py`, `log_bases_centre.txt`)

`m` points `e^{2πi b_k/N}` (`N` even) and the centre `0`: chords have direction `π(b_i+b_j)/N + π/2`, radii
`2π b_k/N`; in units `π/N` the labels are `b_i + b_j + N/2` (`i < j`) and `2 b_k` — `C(m+1, 2)` labels, as many as
for `m+1` concyclic points, but a different additive structure (`B ∔ B + N/2 ∪ 2·B`). No three of the `m+1`
points are collinear iff no `b_i - b_j = N/2`. Let `c(m)` be the largest even `N` for which some `B` covers `Z_N`:

| n = m+1 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| `c(m)` | 6 | none | 12 | **18** | **26** | 30 | 36 |
| `p_2(n)` | 6 | 9 | 13 | 17 | 24 | 30 | 36 |

Examples: `n = 7`: `B = {0,1,2,4,6,12}`, `N = 18`; `n = 8`: `B = {0,1,2,4,10,18,24}`, `N = 26`. So **`g(7) <= π/18`
and `g(8) <= π/26`** by an elementary exact construction (PROVED: the labels are listed by the program, and the
chord rule is (F5) of B3); for `n = 8` this is the best value found by any method (Section 2). One extra point at
the centre is asymptotically irrelevant, so this does not touch `σ_2`.

## 4. Structure of good configurations (EVIDENCE (FLOATING POINT) unless said otherwise)

- **Conics.** Points on a circle: directions are the restricted sumset `{(α_i+α_j)/2} + π/2`. Ellipse = affine image:
  a Möbius-distorted sumset (S1). Parabola `y = x^2`: slopes `a+b` (an additive sumset seen through `arctan`, which
  compresses large sums towards the vertical direction; to fill the arc near vertical one needs large `|a+b|`).
  Hyperbola `xy = 1`: slopes `-1/(ab)` (a multiplicative sumset; with `a, b > 0`, `log` makes it additive). Only for
  the circle is the group's Haar measure the angle measure, which is why exact lattices (additive bases of `Z_N`)
  are natural there.
- **n = 5.** The optimum (`KG/π = 1.0903881`, 7 active gaps = `2n - 3`, found by 118 of 400 starts in
  `log_opt5.txt`; same value as B4) lies on an **ellipse of axis ratio 2.154**; mapped affinely to a circle, its
  chord directions have very uneven gaps (0.51 to 2.27 in units `π/10`), which the stretch evens out. So it is not a
  distorted lattice configuration, and not concyclic (the paper's certified `λ_2(5) <= 0.1705` uses this set).
- **n = 6.** Optimum `KG/π = 1.0566634` (9 active gaps, found by 254 of 1500 starts, again by the second run with
  more start families); **not on a conic** (smallest singular value of the 6×6 conic matrix 3% of the largest), all 6
  points on the convex hull. This improves B4's `1.1236` (`../stability/NOTES.md` 2.8), whose search used only
  Nelder–Mead.
- **n = 7.** Best `KG/π = 1.0701380` (12 active gaps; seed 13 run; later runs with other seeds and basin-hopping
  chains only reached 1.1005–1.1009, so the landscape is rugged and this may not be optimal). **5 of the 7 points are
  exactly concyclic** (to `10^{-15}`), one point is inside that circle (at 0.149 R from its centre), one outside; 6
  hull vertices. Improves B4's `1.1340`.
- **n = 8.** Random multistart reaches `1.121`, basin-hopping chains `1.1063` (with two parallel pairs); the best set is the exact lattice set "7 points of a
  circle + centre" with `N = 26` (`KG/π = 28/26 = 1.0769`), which SLP + 400 basin hops do not improve (it is a highly
  degenerate vertex: 26 equal gaps, two parallel pairs). EXACT for its value.
- **Lattice-direction sets** (Section 3): for odd `N` all are concyclic (computed range), so for odd `N` the only
  covering lattice sets are additive bases; for even `N` the centre can be added (and many non-concyclic
  quadrilaterals exist), which is how `n = 7, 8` beat `p_2(n)` with exact lattices.

*Trend (EVIDENCE).* `n^2 G/2` for the best sets: 4.28, 3.98, 3.92, 3.87, 4.20 (`n = 5..9`; n=9 poorly searched),
versus the circle values `π n^2/(2p_2(n))`: 4.36, 4.35, 4.53, 4.19, 4.24, and `9π/7 = 4.04`, `π = 3.14`. The general sets improve on the circle by
2–13% for these `n`; the gap is not shrinking, but four values of `n` say nothing about `n -> ∞`.

## 5. Asymptotics: what would be needed to beat `σ_2`

The paper turns a single seed `(n_0, N_0)` into all large `n` by the blow-up (Prop. prop:B-blowup(b), via CRT
and APs in `Z_M`); this uses the exact group structure of the circle. For a general seed set `Q` (non-lattice
directions) I found **no blow-up**, and I think a naive one cannot work (HEURISTIC):
replacing each `q_i` by a small cluster `q_i + εS_i` creates, for each pair `i, j`, `|S_i||S_j|` directions near
`dir(q_i q_j)`, to first order `dir(q_iq_j) + ε<n_ij, s - s'>/|q_i - q_j|` (`s ∈ S_j`, `s' ∈ S_i`, `n_ij` the unit
normal). For these to fill the gap after `dir(q_iq_j)` evenly, the projection of `S_j` minus the projection of
`S_i` on `n_ij` must be (nearly) an arithmetic progression of length `|S_i||S_j|`; for two `m`-sets of reals this
forces a fine/coarse ("digit") structure (sum of two uniform distributions is trapezoidal otherwise; exact tilings
of an interval `X ⊕ Y` are of mixed-radix type — TODO verify ref, de Bruijn), and each cluster would have to be
"fine" in the directions `n_ij` of many `j` at once. Segment clusters are fine only along one direction. So a
blow-up of non-concyclic seeds would need a genuinely new idea; until then the numbers of Section 2 give no
asymptotic information, and `π/(2σ_2)` remains the best asymptotic upper bound for `liminf n^2 g(n)/2`.

*What the small cases do suggest.* If a seed-to-asymptotics transfer existed with the paper's normalisation
`N_0/n_0^2` replaced by `(π/G(Q))/n^2`, the sets found here would give `15/(36·1.0567) = 0.394` (n=6),
`21/(49·1.0701) = 0.400` (n=7), `26/64 = 0.406` (n=8), all above `7/18 = 0.389` (Haanpää's seed, n=12). This is
only an indication that the circle is not the right object for small seeds.

## 6. Lower bounds: what can and cannot be proved

**S12 (PROVED, trivial).** If `g(n) >= (1+c)π/K` for all large `n`, then `π/p_2(n) >= g(n)` gives
`p_2(n) <= K/(1+c)`, so `σ_2 <= 1/(2(1+c)) < 1/2`. The paper (comment after op:sigma in `main_short.tex`, literature
search 2026-11-30) reports that no upper bound below `1/2` is known for `σ_2` (or for unrestricted 2-bases of `Z_N`),
pointing to B. Green's problem list (Problem 33 there; TODO verify ref — not checked by me). So the "pencil bound" with
an absolute `c > 0` contains an open problem in additive combinatorics, even for concyclic sets; I did not prove it.

**S13 (PROVED, unrefereed; weak).**
(a) *Few repeats and few small gaps.* Let `G(P) <= (1+ε)π/K`, let `k <= K` be the number of distinct directions,
`r = K - k` (repeats, i.e. parallel chords counted with multiplicity minus one) and, for `γ > 1`, `s` the number of
gaps (between consecutive distinct directions) shorter than `π/(γK)`. Then
`r(1+ε) + s((1+ε) - 1/γ) <= εK`.
(The gaps `g_i` satisfy `Σ g_i = π`, `g_i <= (1+ε)π/K`; the deficits `(1+ε)π/K - g_i >= 0` sum to
`k(1+ε)π/K - π = επ - r(1+ε)π/K`, and each short gap has deficit `> ((1+ε) - 1/γ)π/K`.) So a configuration within
`1+ε` of perfect has at most `εK/(1+ε)` repeated directions and `O(εK)` consecutive nearly parallel pairs; a lower
bound `cK` on (repeats + consecutive pairs closer than `π/(γK)`) valid for *every* `n`-set would give `ε >= c'`. I
could not prove one. (For the circle with a basis `N = p_2(n)`: `s = 0`, `r = K - N`, `ε = K/N - 1`, equality.)
(b) *Concyclic lattice sets: `p_2(n) <= K - n/2 + √n + 5/2`.* With the notation of Lemma 3.2 and
`s(x) = r(x) - 1 >= 0` (`r(x)` = number of representations as a sum of two distinct elements),
`Σ_x s(x) e(xξ/N) = (f(ξ)^2 - f(2ξ))/2` for `ξ ≠ 0`, so `|f(ξ)|^2 <= |f(2ξ)| + 2E`, `E = Σ s = K - N`. Summing over
`ξ ≠ 0`: `nN - n^2 <= Σ_ξ |f(2ξ)| + 2E(N-1) <= 2N√n + 2E(N-1)` (doubling is at most 2-to-1; Cauchy–Schwarz and
Parseval give `Σ|f| <= N√n`). Hence `E > (n - n^2/N - 2√n)/2`; if `N <= K/2` then `E >= K/2` anyway, and otherwise
`n^2/N < 4n/(n-1) <= 5`. (Probably known; TODO verify ref. It is far from `cn^2`.)
(c) *Exact small cases.* `g(n) > π/K` for the `n` of S6/S9 (Section 3); I have no quantitative lower bound beyond
`π/K` for any `n >= 5`.

*Ideas tried that do not work (HEURISTIC).* Power sums `S_k = Σ_{i<j} w_ij^k` (`w_ij = e^{2iφ_ij}`) vanish for
`1 <= k < K` in a perfect configuration; for concyclic sets `S_k = ±(A_k^2 - A_{2k})/2` (`A_k = Σ e^{ikα_i}`) and the
doubling identity drives Lemma 3.2, and even its continuous version (`|A_k|^{2^m} = |A_{2^m k}|`, Fejér kernel)
rules out perfect concyclic sets with real angles for large `n`; but it is not robust (the error `2|S_k|` is of order
`εK k`, far above `|A_k|^2 ≈ n`), and for non-concyclic sets `S_k` has no product structure. Counting near-parallel
chords at a hull vertex or along an allowable sequence gives only `π/K`. The natural robust statement — every
`n`-set has `>= cK` consecutive direction pairs closer than `π/(2K)` — is, by S12, at least as hard as `σ_2 < 1/2`.

## 7. Files, commands, runtimes (machine: 4 cores shared with other jobs; wall times approximate)

All Python runs as `python3 -I` from this folder (scripts that import siblings set `sys.dont_write_bytecode`).
- `p2_exact.py` (EXACT): `python3 -I p2_exact.py 3 8 > log_p2_exact.txt` (3 s). `bases.c` (EXACT, `gcc -O2 -o bases
  bases.c`): `./bases 0 n` for `n = 3..10` > `log_bases_p2.txt`, `./bases 1 m` for `m = 3..9` > `log_bases_centre.txt`
  (seconds to a few minutes). `centre_basis.py`: Python version of mode 1, `m = 3..7` (`log_centre_basis.txt`).
- `lattice_dirs.py` (EXACT): `python3 -I lattice_dirs.py n N mode [maxsol] [--canon]`; logs `log_lattice_A.txt`
  (`6 15 perfect`, `6 14 cover`, `6 13 cover 1`, `7 21 perfect`), `log_lattice_B.txt` (`7 20 cover`, `7 19 cover`,
  `7 18 cover 3`; the `n = 8` runs there were stopped and redone with `--canon`), `log_lattice_C.txt` (`8 28 perfect`,
  `8 27 cover`, `8 26 cover 1`, all `--canon`), `log_lattice_n9.txt` (`9 36 perfect --canon`). `n = 5`:
  `python3 -I lattice_dirs.py 5 10 perfect` (instant). Runtimes in the logs (n=7 N=19: 378 s; n=8 N=27: 116 s).
- `lattice_classify.py` (EXACT): `python3 -I lattice_classify.py 5 3 24 > log_classify5.txt` (n=5 lattice sets,
  concyclic or not). `quad_classify.py` (EXACT): `python3 -I quad_classify.py 3 40 > log_quad_3_40.txt`; odd `N`:
  `log_quad_odd.txt` (`N = 41..73` odd, one `N` per call, `show`, via `run_quad_odd.sh`, stopped after 73), `log_quad_odd_canon.txt` (`N = 91` 194 s, `N = 105` 213 s, with
  `canon`, which halves the counts; a queued loop over the other odd `N` in `[75, 103]` was stopped unrun).
- `crosscheck_perfect5.py` (FLOATING POINT, independent): `log_crosscheck_perfect5.txt` (about 1 min).
- `gap_opt.py` (FLOATING POINT): `python3 -I gap_opt.py n starts seed out.json [nmodes]`; logs `log_opt5.txt`
  (`5 400 11`), `log_opt6.txt` (`6 1500 12`), `log_opt7.txt` (`7 1500 13`), `log_opt8.txt` (`8 1500 14`) — these four
  with the first version (4 start modes; equivalent to `nmodes = 4`); `log_opt6b.txt` (`6 3000 22`), `log_opt7b.txt`
  (`7 3000 23`), `log_opt8b.txt` (`8 3000 24`) with 7 modes; `log_opt7c.txt` (`7 2000 113 ... 4`), `log_opt9.txt`
  (`9 800 19 ... 4`). `chains.py`: `log_chains7.txt` (`7 150 40 31`), `log_chains8.txt` (`8 150 40 32`). `polish.py`:
  `log_polish8_centre.txt` (`"centre 26 0,1,2,4,10,18,24" 400 2`), `log_polish9_circle.txt`, `log_polish9_centre.txt`.
  `grow.py`: `log_grow8.txt` (`best7.json 300 300 5`). `concyclic_opt.py`: `log_concyclic.txt` (`n 300 1`,
  `n = 5..8`). `analyze.py`: conic/circle fits of `best*.json`. Each `best*.json` holds the configuration and gaps.
- `certify_gap.py` (EXACT): `log_certify.txt`, commands
  `python3 -I certify_gap.py best5.json 109039/100000 --digits 12` (and `best6.json 105667/100000`,
  `best7.json 107014/100000`, and with `10/9`, `15/14`, `21/19` at `--digits 6`); each well under 1 s.
