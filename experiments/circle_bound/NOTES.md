# The circle (boundary-arc) bound versus Paper I

Started 2026-12-04 (research subagent session), as next step 5 of `../two_clusters/NOTES.md` (Section 7). Repository
commit `0fd60f3`. Nothing outside this folder was edited; nothing is committed. Nothing here is refereed and nothing is a
certificate. Status labels: **PROVED (unrefereed)**, **HEURISTIC**, **CONJECTURE**, **EVIDENCE (FLOATING POINT)**.
"Paper" = `paper1/main_short.tex` (line numbers as of this commit); "long version" = `paper1/main.tex`.

Object of study: Proposition E, Corollary E' and the direction version of `../two_clusters/NOTES.md`, Section 4
(refereed there: E accept; E' and direction version accept with fixes).

## 0. Summary

| # | Statement | Status |
|---|---|---|
| Q1 | E is the case `d = 2` of `prop:nearcentral` (lines 959-989), with one extra ingredient for clusters (cross lines). In `d = 2` the GKP step of that proof is just arc length; the long version says so explicitly (`main.tex`, line 1095: "For d=2 the slab meets the circle in two arcs ... so 2kw >= 2π"). E for `P ⊂ D(0,s)` is the first special case of `cor:barrier(b)` (lines 996-1003, proof 1014-1024) with `d = 2`: `n^2 ρ >= π sqrt(1-s^2)`, same constant, same mean-value-theorem step. With `δ = 0` it is the planar zone bound `sin(π/(2k))` of lines 79-86 (exactly, not only to first order, if the arcs are not linearised) | PROVED (unrefereed), comparison |
| Z | `d`-dimensional measure version: the normalised measure of `S^{d-1} ∩ slab` is `c_d ∫_{m-ε}^{m+ε} (1-t^2)^{(d-3)/2} dt`, `c_d = Γ(d/2)/(sqrt(π) Γ((d-1)/2))`. Covering gives `Σ_H σ_d(m_H) >= 1`. `d = 2`: same as E. `d = 3`: every slab has measure `ε` (Archimedes), so only Bang's `Kε >= 1`, whatever the distances. `d >= 4`: central slabs have the largest measure `≈ 2c_d ε > ε`, so the bound is *below* Bang (`0.785, 0.667, …` for `d = 4, 5, …`). Only the GKP **width** version (`Σ_H w(m_H) >= π`, `w(m) ≈ 2ε/sqrt(1-m^2)`, `w <= 2 arcsin sqrt ε`), which is what the paper uses, gains in `d >= 3` | PROVED (unrefereed) + FLOATING POINT table |
| D | Distribution form (all `d`, from the proof of `prop:nearcentral`): `Kε · E_H[(1-m_H^2)^{-1/2}] >= (π/2)(1-o(1))` if `o(n^{d/2})` slabs are near-tangent. It beats Bang iff `E_H[(1-m_H^2)^{-1/2}] < π/2`; distances uniform on `[0,1]` (parallel equally spaced slabs) give exactly `π/2`, i.e. Bang | PROVED (unrefereed), routine |
| T | The arc bound is tight both for the regular pencil and for `K` parallel equally spaced slabs with `Kε = 1` (sum of arcs = `2π` exactly). Hence arc bound + Bang's bound, for arbitrary lines, give **no** gain over `1`; any gain must use that the lines are spanned | PROVED (unrefereed) + FLOATING POINT check |
| A | Far lines cover **more** arc per unit half-width, not less: `2ε/sqrt(1-m^2)` per arc, increasing in `m`, up to `2 arccos(1-2ε) ≈ 4 sqrt ε` for a near-tangent slab. So the arc bound charges far lines little, and `≍ n^{d/2}` near-tangent slabs make it vacuous (that is the exponent `d/2` of `cor:barrier(b)`) | PROVED (elementary) |
| F | Radial test measures `∝ (1-|x|^2)^{β-1/2}` on the disc, `β ∈ (-1/2, 0]`, interpolate between E (`β → -1/2`) and the Archimedes measure of the long version's Theorem A (`β = 0`, slab mass `= ε`). For slabs all at distance `δ` the bound `B(1/2, β+1)(1-δ^2)^{-β}/2` is log-convex in `β`, so the best is `max(1, (π/2)sqrt(1-δ^2))`: nothing between the endpoints | PROVED (unrefereed) + FLOATING POINT |
| C | Dichotomy attempt, `d = 2`: with `Kε = 1+η`, the arc constraint can be met by a fraction `c = η/((1+η)(1-2/π))` of the lines through one tiny cluster at a boundary point at the end of the height band (no height-variance cost, total tilt within the budget); their arc sum grows like `(4/π)c(1+η) log(1/ε)`. It reaches `2π` at `log n ≈ 58.5` for `η = 1/180` (`≈ 195` for `η = 1/600`, `≈ 6.3` for `η = 1/20`). So the arc constraint gives **no asymptotic gain** (Corollary `cor:bang-large-n`, the liminf); at most a gain for `n <= exp(C/η)`, which no statement of the paper is about | EVIDENCE (FLOATING POINT) + HEURISTIC |
| P | Arc version of `lem:pole` (cover the polar arc of `S^1` instead of the ball `D`): it forces only `≍ α/sqrt ε` slabs against Bang's `r/ε` for the ball (ratio 11.5 at `K = 1000`, 365 at `K = 10^6`, `r = 0.14`) | PROVED (elementary) + FLOATING POINT |
| S | Small `n`, `d = 2`: without distance information the arc bound gives only `ε >= sin^2(π/(2K))` (near-tangent slabs), far below Bang (`K = 6`: `Kε >= 0.40`) | PROVED (elementary) |
| E'' | The cross-line trick of E' (all lines between two tiny clusters lie in one slab of half-width `ρ+τ` around `ℓ_jl`) is the one ingredient not in the paper. It improves `cor:barrier(b)` only for configurations that are unions of tiny clusters at fixed centres (factor `1/Σ f_j^2`), which are far above `π` and irrelevant to the conjectures | PROVED (refereed in `../two_clusters`), comparison |

**Verdict.** E is not new relative to the paper: it is `prop:nearcentral` / `cor:barrier(b)` for `d = 2` (and the
long version states the arc form verbatim). It does not improve Main Theorem (a), `cor:bang-large-n`, `cor:barrier`, or
the `d = 2` small-`n` bounds. The proposed dichotomy ("many far lines ⇒ Bang/tilt/pole gain; few ⇒ arc gives π/2")
fails quantitatively: the arc bound needs only `≍ n^{d/2}` far (near-tangent) slabs, or a vanishing fraction
`≍ η` of the lines through one boundary cluster, and those cost a vanishing part of the tilt budget and nothing in height
variance. Recommendation: **do not add E to the paper.** Optional, one sentence (author's call): after `prop:nearcentral`,
"for `d = 2`, Corollary 1.15 of [GKP] is not needed: the slab meets the circle in two arcs of length at most `w`, so
`2kw >= 2π`" (the long version has this sentence, `main.tex` line 1095). The long version's Theorem A (test measures,
`c_2 > 0.0535`, `main.tex` lines 162-167, 803 ff.; not checked here) is the natural home of any measure-based improvement and
is far stronger than anything obtainable from E; the paper's TODO at `main_short.tex` line 351 already flags it.

## 1. Q1: is the argument in the paper?

* `prop:nearcentral` (lines 959-989): slabs at distance `m` meet `S^{d-1}` in a spherical segment of width
  `w(m) = arccos(m-ε) - arccos(min(1, m+ε))`; `w` nondecreasing on `[0, 1-ε]`, `w <= 2 arcsin sqrt ε` always;
  segments covering the sphere have total width `>= π` ([GKP, Cor. 1.15]). For `d = 2` a segment of width `w` is two arcs
  of length `w`, so GKP reduces to `Σ 2w >= 2π`: **this is E's arc count**, and E's per-arc bound
  `2ρ/sqrt(1-(δ+ρ)^2)` is the mean-value step in the proof of `cor:barrier(b)` (line 1019-1021).
* `cor:barrier(b)` (lines 996-1003): `liminf n^d ρ >= (π/2) sqrt(1-δ^2) d!` if `o(n^{d/2})` spanned hyperplanes are
  farther than `δ`, or if all are within `δ_i` with `limsup δ_i <= δ`, or if `o(sqrt n)` points are farther than `δ`.
  For `d = 2` and `P ⊂ D(0,s)`: `n^2 ρ >= π sqrt(1-s^2)(1-o(1))`, identical to E's consequence ("for P ⊂ D(0,s)" in the
  task). The paper's form is stronger (it allows `o(n)` far lines). The last part (three classes `m <= η`,
  `η < m <= 1-c`, `m > 1-c`, lines 1029-1037) is the per-class weighting used in E'.
* `cor:barrier(a)`: the case `δ_i -> 0`; in `d = 2` with exact arcs, `4K arcsin ε >= 2π` gives `sin(π/(2K))` exactly.
* Intro, "Bang's bound and pencils" (lines 65-90): central slabs meet the sphere in zones of width `2 arcsin ε`; the zone
  theorem [JP] gives `sin(π/(2k))`. In `d = 2` this is E with `δ = 0` (trivial arc counting). Lines 172-178 and 338-341 and
  1040-1042 explain the exponent `d/2` by the width `2 arcsin sqrt ε` of a far slab — that is item A.
* `rem:pencil-stability` (1057-1074): uses the equality case of [JP]; E adds nothing (in `d = 2` the arc bound has many
  equality cases, item T; rigidity there comes from `δ_i -> 0`).
* `lem:pole` (770-800) and `prop:alld`: a ball touching the sphere at a pole and Bang's bound in that ball; no arcs.
  Item P shows the arc analogue is much weaker.
* `prop:three` (`λ_2(3) = 1/2`, Section 5.1 `sec:three`; intro lines 343-345): a case analysis of arcs of the circle far from the side
  lines with one-dimensional Helly; it works on `S^1` but is not a measure count. Different argument.
* Long version `main.tex`: `prop:nearcentral` (lines 1083-1100) contains the explicit `d = 2` arc sentence; its
  Theorem A uses the Archimedes (hat-box) measure on 2-spheres (lines 803 ff.), the `β = 0` end of family F.

So: E (single cluster / disc) = special case (`d = 2`) of `prop:nearcentral` + `cor:barrier(b)`; E' = the same plus the
cross-line trick (E''), which the paper does not have and does not need; the direction version is outside the paper's scope.

## 2. Q2: does E or its `d`-dimensional analogue improve anything?

**Zones, measure version (Z).** Table (FLOATING POINT, `ε = 1e-4`, `log_circle_bound.txt`): `σ_d(m)/ε` at
`m = 0, 0.5, 0.771, 0.9, 0.99`: `d = 2`: `0.637, 0.735, 1.000, 1.461, 4.51`; `d = 3`: `1` throughout; `d = 4`:
`1.273, 1.103, 0.811, 0.555, 0.180`; `d = 8`: `2.037, 0.992, 0.213, 0.032, 0.000`. So in `d >= 4` far slabs cover *less*
measure, but central ones cover more than `ε`, and the bound `Kε >= 1/(2c_d)` is worse than Bang. In terms of the
distance distribution: `Kε E_H[2c_d (1-m_H^2)^{(d-3)/2}] >= 1`. The width version (D) is the useful one in every `d`.

**No gain without spanning (T, F).** Parallel equally spaced slabs, `Kε = 1`, satisfy the arc bound with equality
(sum of arcs / `2π` = `1.000000000` for `K = 50, 1000`), and every radial test measure gives `<= 1` on them. So the
arc bound can only gain in combination with the tilt budget / heights / pole lemma.

**Dichotomy attempt for `d = 2` (C).** Suppose `Kε = 1+η`. Lemma `lem:heights` puts most heights near `m_0 <= 0`; the
arc bound requires `E_H[(1-m_H^2)^{-1/2}] >= π/(2(1+η))` (with near-tangent slabs counted at their true arc). Lines
through band points that are shallow have `|m_H| ≈ |m_0|`; far lines through band points must be steep (e.g. `m >= 0.9`,
band half-width `0.18`, `m_0 = 0`: tilt `>= 0.41`). The cheapest supply of arc found: a tiny cluster at an end of the
band (`w ⊥ v`, heights `≈ m_0`, no variance cost) spanning `L = cK` lines with spread directions, average tilt
`1 - 2/π`, so `c = η/((1+η)(1-2/π))` exhausts the budget. Their arc sum is `(L/π) I(ε)`, `I(ε) = 4ε(log(1/ε) + 3.08)`
(FLOATING POINT; checked against the exact sum: 0.27374 vs 0.27378 at `K = 10^8`, `L = 10^6`). With the other `K - L`
lines central (`4ε` each), the total reaches `2π` only at `log n ≈ 195` (`η = 1/600`), `58.5` (`η = 1/180`), `6.3`
(`η = 1/20`). Outlier points spread round the circle give the same order (tilt-limited to `≈ 1.4ηn` points, each with
`n` lines). Conclusions:
* `cor:bang-large-n` (liminf, `1 + 1/180`): **no improvement** from the arc bound (log growth beats any fixed deficit).
  HEURISTIC that no argument of this type can help asymptotically; the example above is a feasible point of the relaxed
  constraint set (tilt budget, height variance, arc sum), not a configuration.
* A finite-`n` improvement for `n <= exp(C/η)` might be provable by bounding the arc of each line by
  `4ε(A + Bκ_H log(1/ε) + …)`; it would not change any stated result (Main Theorem (a) is governed by small `K`, the
  liminf by large `n`). Not attempted. HEURISTIC.
* Main Theorem (a) (`1 + 1/600`, all `n`): the binding case is small `K` (`ε <= 601/1800`), where near-tangent slabs
  cover arcs `4 arcsin sqrt ε` (e.g. `2.46` at `ε = 1/3`, `1.68` at `ε = 1/6`); the arc bound alone gives only
  `ε >= sin^2(π/(2K))` (S). **No improvement.**
* `cor:barrier`: E/D are its content; E'' improves it only for multi-cluster configurations (irrelevant). **No improvement
  worth stating.**
* `d = 2` small-`n` bounds (`λ_2(3) = 1/2` exact; `λ_2(4) >= 601/3600` from (a)): **no improvement** (S).
* The best constant from "arc + Bang" for arbitrary lines is exactly `1` (T); with the spanning constraints used in the
  paper (tilt budget, heights, pole) the arc bound adds nothing asymptotically (C) and nothing for small `K` (S).

## 3. Q3: literature

Not cited from memory. A web search for the general technique (2026-12-04) found that the area argument for the
3-ball (a slab of width `h` cuts area `2πh` from the unit sphere, Archimedes; so covering slabs have total width `>= 2`) is
described as classical in the plank survey of Verreault (arXiv:2203.05540), which the paper already cites — `TODO verify
ref` (exact location in the survey not checked). For the planar arc count (boundary circle covered by arcs
`2ε/sqrt(1-m^2)`) nothing specific was found: `TODO verify ref`. The zone theorem [JP] and the segment theorem [GKP,
Cor. 1.15] are the sharp versions and are already cited.

## 4. Files and commands

`python3 -I circle_bound.py` (all sections, about 1 s; Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1), output in
`log_circle_bound.txt`. Sections: `zones` (Z), `tight` (T), `family` (F), `cluster` (C), `pole` (P). All FLOATING POINT.

## 5. Suggested next steps (none started)

1. If the author wants a measure-based improvement of Main Theorem (a) for `d = 2, 3`, the long version's Theorem A
   (`c_2 > 0.0535`, `c_3 > 0.0714`) is the candidate; it would need its own refereeing before any use.
2. Optional sentence after `prop:nearcentral` (above). Nothing else from E for the paper.
