# Conjecture conj:simplex for d = 4: near the extremal pencil (started 2026-12-07)

Paper: `paper1/main_short.tex` (read only; not edited). Conjecture `conj:simplex`: λ_d(d+1) = sin(π/(2(d+1))); for
d = 4, s = sin(π/10) = (√5 − 1)/4 = 0.3090170. Nothing was committed. No literature is used or cited. Nothing from
the archived project is used; the d = 4 floating-point data of `../simplex_d3/` (same repository) are re-analysed.

Status labels: **PROVED (unrefereed)** — a complete proof is in `proof.md`, not yet refereed (no referee agent was
available in this session); **EXACT** — checked with sympy exact simplification / Python Fractions;
**RIGOROUS (interval)** — mpmath interval arithmetic with outward rounding; **FLOATING POINT** — numerics only.

## 0. Summary

| # | Statement | Status |
|---|-----------|--------|
| L1 | Step-1 function W_K(t) = π − (K−1)arcsin(s+t) − (K+1)arcsin(s−t) ≥ 0 on [0, μ] for admissible μ; s+μ ≤ 2√K/(K+1) suffices; μ = 3/5 for K = 5 | PROVED; constants EXACT |
| L2 | Caps lemma (`lem:caps`) for K = d+1 hyperplanes, any d ≥ 2 (windows of K caps; extremes k, k+K−1) | PROVED |
| L2B | Great-circle variant of Step 2 (only the arc J_k of the geodesic between the extreme caps must lie in the middle caps); weaker hypothesis than (G) | PROVED |
| P3 | Near-pencil proposition, all d ≥ 2: normals within α of the regular pencil, offsets ≤ M, M + α ≤ r_K = s cos(π/K)/(1+cos(π/K)) ⇒ some x ∈ S^{d−1} at distance ≥ s from all K hyperplanes; **d = 4: r_5 = s/√5 = (5−√5)/20 = 0.13820** (d = 3: the paper's 0.1585) | PROVED; constants EXACT |
| P3B | Larger neighbourhood in the offset direction (explicit inequalities (H1)–(H3)) | PROVED |
| A3A | Strictness: in Proposition 3's neighbourhood every simplex has ρ(P) > s strictly (no rate) | PROVED (unrefereed) |
| C3C | d = 4: ρ(P) ≥ sin(π/10) if M + α ≤ 0.1382 or (α, M) in [0,.060]×[0,.10] ∪ [0,.044]×[0,.15] ∪ [0,.029]×[0,.20] ∪ [0,.012]×[0,.25] | PROVED; boxes RIGOROUS (interval) |
| R4c | Within "Step 1 by averaging + lens Step 2 in every window", r_K is optimal in the offset direction | PROVED (Remark 4(c)) |
| N1 | The neighbourhood ceilings of the lens method (any coefficients, best window) are ≈ r_5 | FLOATING POINT |
| N2 | Earlier near-optimal d = 4 simplices: the 17 best lie inside P3's neighbourhood (21 inside C3C), and 38 of 39 satisfy the lemma's per-configuration criterion | FLOATING POINT |
| N3 | Rate of strictness: (ρ − s)/r for simplices within r of a 2-flat; minimal ρ outside the window | FLOATING POINT (Section 5); rate inconclusive |
| N5 | Lemma 2B as a per-configuration test covers window distance ≈ 0.2 (worst direction: normals) | FLOATING POINT, 1 seed |
| N4 | Off-centre pencils: h(δ) > s for δ > 0; the tangent pencil gives 1/3 = 2/(d+2) (with evenly spaced cosines), margin 0.024 | FLOATING POINT (value 2/(K+1) for K = 3..6 to 1e-12) |

## 1. Approach

The d = 3 argument of the paper (Lemma `lem:caps`, Proposition `prop:window`) uses only: K = 4 hyperplanes, the 2K caps
C_k = {x ∈ S^{d−1}: ⟨x, c_k⟩ ≥ t_k} with c_{k+K} = −c_k, windows of K consecutive caps, the averaging identity of
Step 1, and the recurrence q_{k+1} = √2 q_k + q_{k+3}, q_{k+2} = q_k + √2 q_{k+3} among the pencil directions. All of
these generalise to K = d+1 with no new idea:

- Step 1: Φ_j = ℓ_j − β_j − β_{j+K+1} ≥ 0 (caps j and j+K+1 meet). Averaging over j = 0..K−1 gives
  max Φ ≥ (1/K)[Λ − π + max_i Δ(|m_i|) − Σ χ(m_i)] ≥ W_K(μ)/K, using 2K arcsin s = π.
  W_K is unimodal because W_K′ ≥ 0 iff (s + Kt)(Ks + t) ≤ K.
- Step 2: the recurrence becomes the sine identity
  sin(π/K) q_{k+i} = sin((i+1)π/K) q_k + sin(iπ/K) q_{k+K−1}, 1 ≤ i ≤ K−2, with coefficient sums
  g_i = sin((2i+1)π/(2K))/sin(π/(2K)) ≥ 1 + 2cos(π/K). For K = 5 the coefficients are φ, 1 (and 1, φ; φ, φ), with
  φ = (1+√5)/2.
- The slack of (G) at the pencil is 2cos(π/K)s, which is **exactly 1/2 for K = 5** (√2 s for K = 4).
- The radius: (g−1)s ≥ (g+1)(M+α) with g = 1 + 2cos(π/K) gives r_K = s cos(π/K)/(1+cos(π/K)); for K = 5,
  r_5 = s/√5 = (5−√5)/20.

So a proof for all d ≥ 3 near the pencil was within reach and is in `proof.md` (Proposition 3).

## 2. Checks of the constants

- `exact_checks.py` (EXACT, 24/24 PASS): sin(π/10), cos(π/5) in radicals; r_5 = s/√5 = (5−√5)/20; slack 1/2; the
  sine identity (symbolic) and its K = 5 instances; sin 3x; the W′ factorisation; W_5(3/5) > 0.27 via rational
  bounds s < 0.309017, π < 3.1416; 3π(K+1) ≤ 8K^{3/2} for K ≥ 3; s_4 + 3/5 < 1.
- `prop3b_check.py` part 1 (RIGOROUS, interval): the four boxes of Corollary 3C; smallest certified slack 0.0054.
  arcsin/arccos enclosures are computed with mpmath and then verified with interval cosines.
- `check_lemma.py` (FLOATING POINT; `log_check_lemma.txt`, 20 000 trials per K for K = 3..7, 81 s):
  - the Step-1 averaging inequality holds on random configurations (min margin ≥ 0.006);
  - near the pencil with M + α ≤ r_K: max Φ > 0, the Step-2 slack ≥ 0.0075, the lens point is at distance ≥ s
    (−1e-15) and the sphere max-min ≥ s.
- `prop3b_check.py` part 2 (FLOATING POINT): random configurations in the four boxes have V2 slack ≥ 0.07 and sphere
  max-min ≥ s.

## 3. The near-optimal simplices found earlier (`old_runs.py`, `log_old_runs.txt`; FLOATING POINT)

Data: `../simplex_d3/results_d4_seeds0-39.json` (`python3 search.py 4 40 0 4 600`, best 0.3116953).

Window distance: Procrustes frame per labelling plus a Nelder–Mead polish of the max-norm. This is an upper bound for
the true distance, so "inside" is a valid conclusion.

- The stored points are rounded to 6 digits. Recomputed ρ agrees to ≤ 3e-5: the simplices are thin, about 0.02 from
  a 2-flat, so ρ is sensitive to rounding.
- Seed 30 is degenerate at that precision: the smallest singular value of every facet is 4e-7, so all five points lie
  in a 2-flat up to rounding. Its recomputed ρ (0.441) does not reproduce the logged 0.328, and it is skipped.
- **All 17 best runs (ρ ≤ 0.3255) lie inside Proposition 3's neighbourhood.**
  - Window distance 0.024–0.126 (α 0.011–0.051, M 0.013–0.083).
  - Normals in the fitted 2-plane with gaps 33.6°–38.1° (ideal 36°).
  - Vertices within 0.018–0.116 of the 2-flat E through 0.
- In total 21 of 39 lie inside Corollary 3C's region.
- 38 of 39 satisfy the per-configuration criterion (G) of Lemma 2 with the pencil coefficients (slack +0.14 to
  +0.46), up to window distance 0.34. The exception is seed 5 (ρ = 0.372, gaps 4°/48°/…), which is not near a
  pencil.
- So, numerically, every near-optimal d = 4 simplex found is a thickened pencil, and Lemma 2 covers far more than
  the explicit (M, α) ball.

## 4. How large a neighbourhood can be proved? (`neighbourhood.py`; FLOATING POINT)

Setup: adversarial DE (popsize 15, 300 iterations, 2–4 seeds) plus a Nelder–Mead polish, over 5 hyperplanes in ℝ⁴.
The normals have |c_k − q_k| ≤ α, imposed exactly through geodesic parametrisation in a fixed frame, and the offsets
|m_k| ≤ M, with M + α = r.

| mode (log) | what is minimised | result |
|---|---|---|
| pencil (`log_neigh_pencil.txt`) | Step-2 slack, pencil coefficients | threshold exactly r_5; worst case α = 0, offsets ±M (slack −0.0427 at r = 0.15) |
| opt (`log_neigh_opt_partial.txt`) | optimal (γ, γ′) in every window | same worst case and threshold (−0.0065 at r = 0.14); stopped early |
| optalpha (`log_neigh_optalpha.txt`) | optimal coefficients, M = 0 | slack +0.015 at α = 0.14, −0.133 at α = 0.18 |
| bestwin (`log_neigh_bestwin.txt`) | best window among those whose extremes meet, optimal coefficients | +0.017 at r = 0.14 (α only); −0.0065 at r = 0.14 (offsets only); −0.13 at 0.18 |
| true (`log_neigh_true.txt`) | max over the sphere of min distance, minus s, arbitrary hyperplanes | never below 0 for r ≤ 0.6; every run returns to the pencil itself (value 0) |
| v2all (`log_neigh_v2all.txt`, 1 seed, 200 it.) | great-circle (Lemma 2B) slack, min over all meeting windows | +0.250 at r = 0.15 (worst: offsets); +0.140 at 0.20, −0.011 at 0.25, −0.188 at 0.30 (worst: normals, M = 0). F − s ≥ 0.12 at all of them |
| box (`box_adversarial.py`, `log_box_adversarial.txt`, 1 seed) | Lemma 2B slack inside each Corollary 3C box | min +0.24589, +0.18336, +0.11866, +0.05663 (boxes in the order of C3C): no counterexample to Proposition 3B |

(`v3all` was not run: the container restarted, and v2all supersedes it.)

Conclusions.

- The lens form of Step 2 (Lemma 2) cannot prove a uniform (M + α)-ball larger than ≈ r_5, even with optimal
  coefficients and the best meeting window. In the offset direction this is a theorem (Remark 4(c) of `proof.md`).
  In the normal direction the ceiling is ≈ 0.14–0.15.
- The truth is far larger. At the adversarial lens-breaking configurations the conclusion holds with a large margin:
  F − s = M = 0.14 at r = 0.14, and F − s ≈ 0.09–0.11 at α = 0.14–0.18.
- The great-circle Step 2 (Lemma 2B) removes the offset obstruction. The lens contains the lift of the in-plane
  vertex y* of the two extreme half-planes, but the great-circle arc J_k does not. This gives Proposition 3B and
  Corollary 3C, a proved neighbourhood reaching M = 0.25 (α ≤ 0.012).
- The hand estimate of Proposition 3B has a ceiling of M ≈ 0.292 at α = 0 (floating-point scan). In the normal
  direction it gives no gain, because of the triangle-inequality error (1 + g)α.
- As a per-configuration test (exact slack of Lemma 2B, not the hand estimate of Proposition 3B), the great-circle
  Step 2 holds up to window distance ≈ 0.2–0.25 (single adversarial seed; a lower adversarial value would only
  lower this). So a computer-assisted WIN test based on Lemma 2B would have a window about 1.5× r_5.
- Earlier hand estimates with independent angles (`v2_bound.py`, `log_v2_bound.txt`) are cruder: 0.29 in M, but only
  0.074–0.08 in α. They are kept only as a record.

## 5. Strictness near the pencil (`simplex_local.py`; FLOATING POINT)

- *Hyperplane space.* At the regular pencil the max-min equals s exactly. Proposition 3 gives ≥ s on the whole
  neighbourhood.
  - The non-strict directions are the symmetries: rotations, and translations along the common 2-flat, which fix
    every hyperplane.
  - Translating the pencil off the centre increases the value: h(δ) > s for δ > 0 (Section 6).
  - Run `outside … planes` measures min F − s at window distance η (see the results below).
- *Simplices.* A simplex is never exactly a pencil, so the infimum s is approached only by degenerating simplices.
  Run `thin` measures (ρ − s)/r for simplices within r of a 2-flat through 0 (r = 0.1 … 0.003).
  - The moment-curve construction alone gives (ρ − s)/r → 0.309 (r = 0.003: 0.3090; r = 0.001: 0.3090).
  - Results below.

Results.

- **Proved instead (Addendum 3A of `proof.md`):** ρ(P) > s strictly for every simplex in Proposition 3's
  neighbourhood, so the pencil value is not attained by simplices there. No rate is proved.
- `thin` (`log_thin.txt`, 4 seeds per r, DE 300 it. + Nelder–Mead): smallest (ρ − s)/r found
  0.053 (r = 0.1), 0.059 (0.03), 0.116 (0.01), 0.139 (0.003); the seeds scatter by a factor 2–4. Each value is
  attained by a genuine simplex, so these are upper bounds for inf (ρ − s)/r. The search gets worse as r → 0, so
  whether inf (ρ − s)/r > 0 (a linear rate) is **inconclusive**. All minimisers lie inside r_5 (window 0.004–0.09).
- `outside … simplex` (`log_outside_simplex.txt`, 1 seed, 200 it.; penalty on the fast window distance): smallest ρ
  found with window distance ≥ η: η = 0.10 and 0.14: 0.33217 (the same configuration, window 0.149, margin 0.023;
  Lemma 2's criterion still holds there, slack +0.35); η = 0.2: 0.33634; η = 0.3: 0.35033. These are upper bounds for
  the constrained minima (single seed). They suggest a margin of ≈ 0.02 outside the proved neighbourhood. Note
  0.3322 < 1/3: the tangent pencil is not the next-best configuration.
- `outside … planes` was not run (the container restarted); for hyperplanes see `log_neigh_true.txt` (Section 4).

## 6. Off-centre pencils and the tangent pencil (`pencils_offcentre.py`, `log_pencils_offcentre.txt`; FLOATING POINT)

Five hyperplanes through a common 2-flat at distance δ from 0 reduce to five lines through a point at distance δ in
the unit disc. h(δ) = min over the line directions of max over the disc of min distance:

| δ | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| h(δ) | 0.30902 | 0.32705 | 0.34313 | 0.35715 | 0.36877 | 0.37726 | 0.38191 | 0.38026 | 0.36691 | 0.34796 | 0.33323 |

- Only δ = 0 attains s.
- δ = 1 (the 2-flat tangent to the sphere) is a second local minimum. The optimal normals there make angles with the
  radius to the tangency point whose cosines are 2/3, 1/3, 0, −1/3, −2/3 (evenly spaced), and the value is
  1/3 = 2/(d+2).
- The same evenly-spaced-cosine tangent pencil gives exactly 2/(K+1) for K = 3, 4, 5, 6 (dense sampling, error
  ≤ 1e-12). K = 3 is the boundary-cluster equality case 1/2 of d = 2, and K = 4 is the value 2/5 of
  `../simplex_d3/NOTES.md`.
- **Conjecture (pattern):** the tangent pencil gives 2/(d+2), with margin 2/(d+2) − sin(π/(2(d+1))) > 0 for d ≥ 3:
  0.0173 for d = 3 and 0.0243 for d = 4. No proof.

## 7. Towards a global d = 4 result (structural remarks; no proofs)

1. **WIN test.** The d = 3 computer proof's WIN test generalises verbatim.
   - Lemma 2 needs Step 1 with |m_i| ≤ 3/5 (proved for K = 5), and (G) with slack exactly 1/2 at the pencil.
   - Lemma 2B is a strictly weaker per-configuration test (arc instead of lens), checkable in closed form (sinusoid
     minimum).
   - Both cover a neighbourhood of the pencil in plane coordinates, including the degenerate limits of simplices.
2. **Parameter count.** Plane coordinates for d = 4 give 5 normals in S³ modulo O(4) (15 − 6 = 9 parameters) plus
   5 offsets, so a 14-dimensional box, against 9 for d = 3. The d = 3 dry run extrapolated to ~1e8 cells.
   - A naive d = 4 branch and bound is therefore far heavier.
   - Margins outside the window must be measured first (Section 5, `outside` runs). The window should be as large
     as possible, since the cell count near its boundary scales like a negative power of its radius.
3. **Next-best families.** The tangent pencil (margin 0.024) is one competitor; the `outside` run found a
   simplex with ρ = 0.3322 (margin 0.023, window distance 0.149) just outside r_5, so the region just outside the
   proved neighbourhood is at least as tight.
   - It is better separated than for d = 3 (0.017).
   - It sits at the boundary of the compactified plane space (all hyperplanes through a boundary point). A separate
     local lemma around it, analogous to Proposition 3 but with caps centred differently, could remove that region
     from a computer search.
4. **Structure of degenerations.** As for d = 3 (`../simplex_d3/NOTES.md`, "Degenerate limits"), the closure of the
   facet-hyperplane 5-tuples in plane space should consist of genuine simplices and configurations whose hyperplanes
   share a common point. This is not checked for d = 4.
   - d = 4 has more strata: a common point, a common line or a common 2-flat, depending on how vertices merge or
     align.
   - Only the common-2-flat stratum (pencils) was explored here (Section 6).
5. **Lens obstruction.** The worst cases of the lens method are pure offsets with an alternating sign pattern
   (Remark 4(c)), and normals tilted out of the pencil plane.
   - The great-circle variant handles the first.
   - A sharper treatment of tilts would combine the second-order effect of tilts on the arc with the first-order
     error (1+g)α, which currently ignores that only the in-plane part of c_j − γc − γ′c′ matters.

## 8. Open points

- Referee `proof.md` (Lemmas 1, 2, 2B, Propositions 3, 3B, Addendum 3A, Corollary 3C) before any use.
- Proposition 3B's (1+g)α term: a projection-based bound could enlarge the normal direction too (the v2all runs suggest the
  exact Lemma 2B test reaches α ≈ 0.2, floating point).
- Rate of strictness for simplices (a D > 0 with ρ ≥ s + D r): not proved; the `thin` numerics give upper bounds
  0.05–0.14 for the best D and cannot decide whether D > 0.
- Is the tangent-pencil value exactly 2/(d+2), and is it a local minimum for all d?
- Global d = 4: not attempted (as instructed).

## 9. Files and commands

All in `experiments/simplex_d4/`; run with `python3 -I -B`. Wall times are on 4 cores, run concurrently with other
jobs.

| file | content |
|---|---|
| `proof.md` | statements and proofs |
| `pencil.py` | helpers: caps, Φ, Step-2 slacks (pencil, optimal), window distance, random near-pencil configurations; imports `rho_planes` from `../simplex_d3/rho_fast.py` |
| `exact_checks.py` | EXACT constants (24 checks) |
| `prop3b_check.py` | Corollary 3C boxes: RIGOROUS interval part, plus a floating sanity part (`log_prop3b_check.txt`) |
| `check_lemma.py` | random sanity checks, K = 3..7 (`python3 -I -B check_lemma.py 20000`, 81 s, `log_check_lemma.txt`) |
| `old_runs.py` | re-analysis of the earlier d = 4 search (`log_old_runs.txt`, ~45 s) |
| `neighbourhood.py` | adversarial neighbourhood searches, modes pencil/opt/optalpha/bestwin/true/v2all/v3all (`run_neigh.sh`, `run_final.sh`; `run_final.sh` replaced the earlier queue scripts; logs `log_neigh_*.txt`, results `results_neigh_*.json`) |
| `v2_bound.py` | crude hand-estimate scans for a great-circle Step 2 (`log_v2_bound.txt`) |
| `simplex_local.py` | thin simplices near the pencil; minimal ρ outside the window (`run_local.sh`, `run_final.sh`; logs `log_thin.txt`, `log_outside_simplex.txt`) |
| `box_adversarial.py` | adversarial check of the Corollary 3C boxes (`python3 -I -B box_adversarial.py 1 150`, ~10 s per box) |
| `pencils_offcentre.py` | h(δ) for off-centre pencils (`log_pencils_offcentre.txt`, ~3 min) |
