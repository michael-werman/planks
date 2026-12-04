# Near-pencil structure, step 1: must near-optimal planar configurations concentrate?

Started 2026-12-04 (research subagent session). Repository commit `c4013d7` (the working tree has uncommitted edits
elsewhere; nothing outside this folder was touched). Paper: `paper1/main_short.tex` ("Planks through points").

Status labels. **PROVED (unrefereed)**: a complete proof is written below; it has not been refereed. **PROVED (refereed)**:
checked by the `referee` agent on 2026-12-04 (verdicts in the session scratchpad, `referee13/`), with the fixes applied
below and marked "(referee fix)".
**HEURISTIC**: an argument that is not a proof. **CONJECTURE**. **EVIDENCE (FLOATING POINT)**: numerical only.
All numbers in Section 4 are FLOATING POINT; commands, versions and seeds are in Section 6. No literature is cited
from memory; the only external facts used are statements of the paper (cited by label/line) and elementary geometry;
where a literature pointer would help it is marked `TODO verify ref`.

Notation. `B` closed unit disc, `S^1` its boundary, `e(t) = (cos t, sin t)`, `D(z,r)` the closed disc. For finite
`P ⊂ B`, the spanned lines are the lines through two distinct points of `P`; `rho(P)` is their covering radius in `B`;
`K = C(n,2)`. A *slab* of half-width `w` about a line `L` is `S(L,w) = {x : dist(x,L) <= w}`. For a direction
(of a line) we work mod `pi`. `mu_P = (1/n) sum_{p in P} delta_p` is the empirical measure, and
`a_P(r) = max_z |P ∩ D(z,r)| / n` the largest fraction of points in a disc of radius `r`.

External fact used (Tarski's plank theorem for the disc, as stated in `paper1/main_short.tex`, Section 1, paragraph
"Bang's bound and pencils", line 65, citing [Tarski]): *if finitely many slabs cover a disc, their total width is at
least its diameter.* For `B`: if `B ⊂ ∪_i S(L_i, w_i)` then `sum_i w_i >= 1`.

## 0. Summary

| # | Statement | Status |
|---|-----------|--------|
| Q1 | (concentration) `n^2 rho(P_n) <= C` ⇒ some disc of radius `r_n -> 0` holds `>= c(C) n` points | **CONJECTURE** (open) |
| Q1' | same with `r_n = A(C)/n` | CONJECTURE (scale `1/n` is attained by rings, see P4, E2) |
| Q2 | (near-pencil) `>= c(C) n^2` spanned lines pass within `r_n` of one point | CONJECTURE; implied by Q1 |
| Q3 | every weak limit of the empirical measures `mu_{P_n}` has an atom | CONJECTURE; implied by Q1 (P1) |
| O1 | any admissible `c(C)` in Q1 satisfies `c(C) <= sqrt(9 pi/(7C))` (for `C > 9pi/7`) | PROVED (refereed: accept), uses Main Thm (b) |
| O2 | `k` small additive clusters at the points of a grid: `n^2 rho <= 51.1 k^{3/2} (1+o(1))` with largest cluster `n/k`; hence `c(C) = O(C^{-2/3})` | PROVED (refereed: accept with fixes, applied) |
| P1 | Q1 (sequential form) ⇒ Q3 | PROVED (refereed: accept) |
| P2 | all but `o(n)` points in `k` discs of radius `r_n -> 0` (fixed `k`, separation `δ > 0`) ⇒ `n^2 rho >= 2/sum f_j^2 - o(1)`; so Q1 holds in this class with any `c < 2/C` | PROVED (refereed: P2 accept; P2' accept with fixes, applied) |
| P3 | `P ⊂ hZ^2 ∩ B` ⇒ `rho(P) >= h^3/16`; a positive proportion of the lattice points of `B` gives `n^2 rho >= c n^{1/2} -> ∞` | PROVED (refereed: P3 accept; P3' accept with fixes, applied) |
| P4 | `P ⊂ D(c,s)` with only `D` spanned directions ⇒ `rho >= sqrt(1-|c|^2) sin(pi/(2D)) - s`; a cluster with `O(n)` directions (e.g. a regular ring) and `n^2 rho = O(1)` has radius `>= (pi/2 - o(1))/n` | PROVED (refereed: P4 accept; P4' accept with fixes, applied) |
| P5 | each direction carries `<= floor(n/2)` spanned lines; `n^2 rho <= C` ⇒ `>= 2n/C` distinct directions | PROVED (refereed: accept), trivial |
| W | if from every `p ∈ P` all other points are seen within an arc of directions of length `α`, then `rho(P) >= 1 - 6 sin α` | PROVED (refereed: accept) |
| H1–H5 | multiplicity/area count; dual (sinusoid-arrangement) picture; "1-parameter ⇒ pencil" and "2-parameter ⇒ resonance or log loss"; k pencils do not cooperate | HEURISTIC |
| E1–E6 | non-concentrated families: grids, arcs, segments and clusters of radius `≫ 1/n` clearly grow; random sets, jittered grids, polygons and concentric rings grow only slowly (random ≈ `11 log n`) but stay 6–10× above the concentrated values; concentrated ones (rings of radius `α/n`, `α > pi/2`; additive clusters of radius `A/n`) stay bounded; radius `≫ 1/n` grows; multi-cluster values match H5 | EVIDENCE (FLOATING POINT) |

Verdict (Section 5): Q1 is plausible (no counterexample, rigorous in the "tiny clusters + few stray points" class and
for lattice subsets), but a proof would have to exclude 2-parameter ("spread") line structures with bounded covering
multiplicity, which looks as hard as a finite dense-forest problem. Best next steps: prove the "k pencils do not
cooperate" bound for two clusters (it would pin the quantitative form `c(C) ≍ C^{-2/3}` in the cluster class), and
formalise the "1-parameter ⇒ pencil" reduction (H3(a)) with Lemma W.

## 1. Formulations

Throughout, `C` is fixed; Q1 is only meaningful for `C >= liminf n^2 lambda_2(n)`, which is at least
`2 * 601/600` by Main Theorem (a) of the paper.

**Q1 (uniform form).** For every `C` there are `c(C) > 0`, `n_0(C)` and a sequence `r_n = r_n(C) -> 0` such that every
`n`-point `P ⊂ B` with `n >= n_0` and `n^2 rho(P) <= C` has `a_P(r_n) >= c(C)`.

**Q1 (sequential form).** For every sequence `P_n` (`n` in an infinite set `N'`, `|P_n| = n`) with
`sup n^2 rho(P_n) < ∞` there are `c > 0` and `r_n -> 0` with `a_{P_n}(r_n) >= c` for all large `n ∈ N'`.
(The uniform form implies the sequential one; the converse is not needed here and I do not claim it.)

**Q1' (scale).** As Q1 with `r_n = A(C)/n`. (Not with `r_n = o(1/n)` in general: the regular ring of radius `α/n`,
`α > pi/2`, has `n^2 rho` bounded (E1) and every disc of radius `o(1/n)` contains `O(1)` of its points; by P4 a ring
must have radius `>= (pi/2 - o(1))/n`.)

**Q2 (near-pencil).** As Q1 but with "at least `c(C) n^2` spanned lines pass within `r_n` of a common point `z_n`".
Q1 ⇒ Q2 (the `C(cn,2)` lines inside a disc of radius `r_n` pass within `r_n` of its centre), with `c_2 = c^2/2`.

**Q3 (measure form).** For every sequence as in the sequential Q1, every weak-* limit point of `(mu_{P_n})` has an atom.

**Quantitative question.** What is the best `c(C)`? O1 below shows `c(C) <= sqrt(9pi/(7C))` (one sub-cluster of
a fraction `f` already gives `n^2 rho ≈ (9pi/7)/f^2`), and O2 improves this to `c(C) = O(C^{-2/3})` for large `C`
(many equal clusters spread over `B`); P2 gives every `c < 2/C` in the tiny-cluster class. H5 and E4 suggest that
`c(C) ≍ C^{-2/3}` is the truth (CONJECTURE).

**Variant (c) of the task (lines, circles, lattices).** Trivially a positive fraction *can* lie near a line or a
circle, as long as some other positive fraction forms a cluster (O1's construction with the remaining points placed on
the line/circle). The meaningful question is whether such points can replace the cluster; Q1 says no.

### O1. Upper bound on the best constant — PROVED (refereed: accept)

*Claim.* Let `C > 9pi/7` and `f ∈ (sqrt(9pi/(7C)), 1]`. For all large `n` there is an `n`-point `P_n ⊂ B` with
`n^2 rho(P_n) <= C` and `a_{P_n}(r) <= f + 8 r^2 + 3/n` for every `r > 0`. Hence, if `(c(C), r_n)` is admissible in
Q1, then `c(C) <= sqrt(9pi/(7C))`.

*Proof.* Choose `ε > 0` with `(9pi/7 + ε)/f^2 <= C`. By Main Theorem (b) of the paper,
`limsup_m m^2 lambda_2(m) <= 9pi/7`, so for all large `m` there is an `m`-point `Q_m ⊂ B` with
`m^2 rho(Q_m) < 9pi/7 + ε` (definition of `lambda_2(m)` as an infimum). Let `m = ceil(f n)` (`<= n` as `f <= 1`). Let `h = n^{-1/2}`; the
lattice `hZ^2 ∩ B` has at least `pi(1 - h/sqrt2)^2/h^2 >= n` points for large `n` (the squares of side `h` centred at
the lattice points of `B` cover `D(0, 1 - h/sqrt2)`), so we can choose `n - m` of them not in `Q_m` and let `P_n` be
their union with `Q_m`. Every spanned line of `Q_m` is a spanned line of `P_n`, so
`rho(P_n) <= rho(Q_m) < (9pi/7 + ε)/m^2 <= (9pi/7 + ε)/(f^2 n^2) <= C/n^2`. A disc of radius `r` contains at most
`m <= fn + 1` points of `Q_m` and at most `(2r/h + 1)^2 <= 8 r^2 n + 2` lattice points (its lattice points lie in a
square of side `2r` aligned with the lattice; `(x+1)^2 <= 2x^2 + 2`). So `a_{P_n}(r) <= f + 8r^2 + 3/n`. If Q1 holds
with `(c(C), r_n)`, then `c(C) <= a_{P_n}(r_n) <= f + o(1)`; let `n -> ∞`, then `f ↓ sqrt(9pi/(7C))`. ∎

### O2. Many clusters: `c(C) = O(C^{-2/3})` — PROVED (refereed: accept with fixes, applied)

*Additive cluster.* For `m >= 4` let `a = floor((m+1)/2)`, `N = a(m - a + 1)`, `A_m = {0, …, a-1} ∪ {a j : 1 <= j <= m-a}`
(`|A_m| = m`; `m - a >= 2` as `m >= 4`). Every residue mod `N` is a sum of two distinct elements of `A_m`:
`x ∈ [a, N-1]` is `i + a j` with `j = floor(x/a) ∈ [1, m-a]`, `i = x - aj ∈ [0, a-1]`; `x ∈ [1, a-1]` is `0 + x`;
`x = 0 ≡ N = a*1 + a(m-a)` (distinct as `m - a >= 2`). Put `θ_b = pi(b + 1/2)/N` for `b ∈ A_m` and, for `r > 0` and a
centre `c`, let `Q = Q(m, r, c) = {c + r sin θ_b e^{-i θ_b} : b ∈ A_m}` (complex notation). As
`r sin θ e^{-iθ} = -ir/2 + (r/2) e^{i(pi/2 - 2θ)}`, the points of `Q` lie on the circle of radius `r/2` about
`c - ir/2` (so `Q ⊂ D(c, r)`), at angles `φ_b = pi/2 - 2θ_b`, distinct mod `2pi` because the `θ_b` are distinct in
`(0, pi)`. By `e^{iβ} - e^{iα} = 2i sin((β-α)/2) e^{i(α+β)/2}`, the chord through the points `b ≠ b'` has direction
`(φ_b + φ_{b'})/2 + pi/2 ≡ -(θ_b + θ_{b'}) = -pi(b + b' + 1)/N  (mod pi)`. Since `b + b'` takes every residue mod `N`,
the spanned directions of `Q` are exactly the `N` directions `pi j/N + const`, with largest gap `pi/N`. As
`N >= m(m+2)/4 >= m^2/4`, `sin(pi/(2N)) <= 2pi/m^2`. (This is the paper's construction, Section 1.3, with a
specific basis; the facts used are re-proved here.)

*Covering bound.* Let `c_1, …, c_k ∈ D(0, 1 - r)` be pairwise more than `2r` apart, `m_j >= 4`, and
`P = ∪_j Q(m_j, r, c_j)` (`n = sum m_j` points, distinct as the discs `D(c_j, r)` are disjoint). Then

    rho(P) <= max_{x ∈ B} min_j ( |x - c_j| * 2pi/m_j^2 ) + r.

*Proof.* Fix `x ∈ B` and `j`. If `x ≠ c_j`, some spanned direction `ψ` of `Q(m_j, r, c_j)` is within `pi/(2N_j)` of the
direction of `x - c_j`; the corresponding line `L` passes through a point within `r` of `c_j`, so with `L'` the parallel
through `c_j`, `dist(x, L) <= dist(x, L') + r = |x - c_j| |sin(angle)| + r <= |x - c_j| sin(pi/(2N_j)) + r`. (If
`x = c_j` the bound `r` is trivial.) Take the best `j`. ∎

*Choice of centres.* Let `k_0 >= 9`, `s = 3/sqrt(k_0) <= 1`, and let the centres be the points `g ∈ sZ^2` with
`|g| <= 1 - s` (there are `k <= (2/s + 1)^2 <= 9/s^2 = k_0` of them, `k >= 1` as `0` is one; they are `s` apart). For
`x ∈ B`, `x' = (1 - 2s)x` has `|x - x'| <= 2s` and `|x'| <= 1 - 2s`, and the nearest point `g` of `sZ^2` to `x'` has
`|g - x'| <= s/sqrt2`, so `|g| <= 1 - s` and `|x - g| <= (2 + 1/sqrt2) s <= 2.71 s = 8.13/sqrt(k_0)`. (This needs
`s <= 1/2`; if `s > 1/2`, take `g = 0`, a centre, with `|x - g| <= 1 < 2s`. Referee fix.) Take `r = 1/n^2`
(so `r < s/2` for large `n`, and `|c_j| <= 1 - s <= 1 - r`) and sizes `m_j ∈ {floor(n/k), ceil(n/k)}` summing to `n`
(all `>= 4` for large `n`). Then
`n^2 rho(P) <= 2pi * 8.13 k_0^{-1/2} * n^2/floor(n/k)^2 + 1 <= 51.1 k_0^{-1/2} k^2 (1 + o(1)) + 1 <= 51.1 k_0^{3/2}(1+o(1)) + 1`.
Every disc of radius `< s/2 - r` meets at most one cluster (referee fix: points of different clusters can be
`s - 2r` apart), so contains at most `ceil(n/k)` points. The number of centres
is also bounded below: the squares of side `s` centred at the points of `sZ^2 ∩ D(0, 1-s)` cover
`D(0, 1 - s - s/sqrt2)`, so `k >= pi(1 - 1.71 s)^2/s^2 = pi (1 - 1.71 s)^2 k_0/9` when `1 - 1.71 s >= 0`, i.e. `k_0 >= 27` (referee fix: the
bound is false for `k_0 = 9, 10, 11`, where `k = 1`). Given `C >= 7172`, take the largest integer
`k_0` with `51.1 k_0^{3/2} + 2 <= C` (then `k_0 >= 27`); for large `n` the configuration has `n^2 rho <= C`, and if `(c(C), r_n)` is
admissible in Q1 then `c(C) <= lim ceil(n/k)/n = 1/k <= 9/(pi (1 - 1.71 s)^2 k_0) = O(C^{-2/3})`. ∎
(The constants are crude; the point is the exponent `2/3`, better than O1's `1/2`. With these constants the explicit
O2 bound is below O1's only for `C` above about `10^8` (referee, FLOATING POINT bisection: `≈ 9.5e7`).)

## 2. Rigorous partial results

### P1. Q1 (sequential) ⇒ Q3 — PROVED (refereed: accept)

Probability measures on `B` form a compact metrizable space, so the weak-* limit points of `(mu_{P_n})` are exactly
the limits along subsequences. Let `mu_{P_n} -> mu` weakly along `n ∈ N''`. By Q1 there are `c > 0`, `z_n ∈ R^2`, `r_n -> 0` with
`mu_{P_n}(D(z_n, r_n)) >= c` for large `n`. We may take `z_n` within `r_n` of `B` (else the disc misses `P_n`), so a further
subsequence has `z_n -> z`. For fixed `η > 0` and large `n`, `D(z_n, r_n) ⊂ D(z, η)`, so `mu_{P_n}(D(z,η)) >= c`; the
disc is closed, so (portmanteau) `mu(D(z,η)) >= limsup mu_{P_n}(D(z,η)) >= c`. Letting `η ↓ 0`, `mu({z}) >= c`. ∎

### P2. Few tiny clusters plus few stray points — PROVED (refereed: P2 accept; P2' accept with fixes, applied)

**Proposition P2.** Let `P ⊂ B`, `|P| = n >= 2`, be the disjoint union of `S` (stray points, `|S| = a`) and groups
`G_1, …, G_k` (`k >= 1`), `|G_j| = n_j`, with `G_j ⊂ D(z_j, r)` and `|z_j - z_l| >= δ > 2r` for `j ≠ l`. Put
`τ = r (1 + 6/(δ - 2r))` (and `τ = 0` if `k = 1`). Then

    rho(P) * ( sum_j C(n_j, 2) + C(k, 2) + a n ) >= 1 - C(k, 2) τ.

*Proof.* Write `ρ = rho(P)`. If `ρ > 1` the claim holds since the bracket is `>= 1` (there is a spanned line, as
`n >= 2`) and the right side is `<= 1`. So let `ρ <= 1`. Every `x ∈ B` lies in `S(L, ρ)` for some spanned line `L`.
Sort the spanned lines: (i) lines through two points of one group: at most `sum_j C(n_j,2)`; (ii) lines through a stray
point: at most `a(n-1) <= a n`; (iii) lines through `p ∈ G_j`, `q ∈ G_l`, `j ≠ l`. For (iii), let `ℓ_{jl}` be the line
through `z_j, z_l`. *Claim:* `S(L, ρ) ∩ B ⊂ S(ℓ_{jl}, ρ + τ)`. Let `x ∈ B ∩ S(L,ρ)` and `y` the foot of the
perpendicular from `x` to `L`; `|x - y| <= ρ`, `|y| <= 1 + ρ <= 2`. Write `y = p + t(q - p)`. As
`|q - p| >= |z_l - z_j| - 2r >= δ - 2r > 0` and `|y - p| <= |y| + |p| <= 3`, `|t| <= 3/(δ - 2r)`. The point
`y' = z_j + t(z_l - z_j)` lies on `ℓ_{jl}` and `|y - y'| = |(1-t)(p - z_j) + t(q - z_l)| <= (|1-t| + |t|) r <= (1 + 2|t|) r <= τ`.
So `dist(x, ℓ_{jl}) <= |x - y| + |y - y'| <= ρ + τ`. Hence `B` is covered by at most `sum_j C(n_j,2) + a n` slabs of
half-width `ρ` and `C(k,2)` slabs of half-width `ρ + τ`, and Tarski's theorem gives
`ρ (sum_j C(n_j,2) + a n) + (ρ + τ) C(k,2) >= 1`. ∎

**Corollary P2'.** Let `P_n` be as in P2 with `k` and `δ` fixed, `r = r_n -> 0`, `a = a_n = o(n)`, and
`f_j = n_j/n`. Then `n^2 rho(P_n) >= (2 - o(1)) / (sum_j f_j^2)`. In particular, if `n^2 rho(P_n) <= C` then
`max_j f_j >= sum_j f_j^2 >= 2/C - o(1)`; as `a_{P_n}(r_n) >= max_j f_j` (`G_j ⊂ D(z_j, r_n)`), Q1 holds in this class
with any `c < 2/C` and `r_n` the cluster radius (referee fix: not `c = 2/C` itself).
More generally the concentration conclusion holds if `k = k_n`, `δ = δ_n` vary, provided `k_n = o(n)` and `k_n^2 r_n / δ_n -> 0`
(and `δ_n >= 4 r_n`).

*Proof.* We may assume all `n_j >= 1`: dropping empty groups decreases `k`, does not decrease `δ` and keeps the
hypotheses (referee fix). `sum_j C(n_j,2) <= n^2 sum_j f_j^2 / 2` and `C(k,2) <= k^2/2`. If `δ >= 4r`, then `δ - 2r >= δ/2` and
`C(k,2) τ <= k^2 r (1 + 12/δ)/2`, which tends to `0` when `k^2 r/δ -> 0` (note `δ <= 2 + 2r`, as the centres are
within `r` of `B` when the groups are nonempty, so also `k^2 r -> 0`). Multiplying P2 by `n^2`:
`n^2 ρ (sum_j f_j^2/2 + k^2/(2n^2) + a/n) >= 1 - o(1)`, i.e.
`n^2 ρ >= (2 - o(1)) / (sum_j f_j^2 + k^2/n^2 + 2a/n)`. With `k^2/n^2 -> 0` and `a/n -> 0` this is the first claim
(for fixed `k`, `sum_j f_j^2 >= (1 - a/n)^2/k` is bounded below, so the error terms are relatively small). If
`n^2 ρ <= C`, the display gives `sum_j f_j^2 >= (2 - o(1))/C - k^2/n^2 - 2a/n = 2/C - o(1)`, and
`sum_j f_j^2 <= max_j f_j * sum_j f_j <= max_j f_j`. ∎

*Remarks.* (1) For fixed `k` and `δ`, only `r_n -> 0` is needed (any rate), because the inter-cluster lines are absorbed into `C(k,2)` slabs
whose extra half-width `τ` must only be `o(1)`, not `o(rho)`. (This sharpens Remark C of
`../planar_lower/NOTES.md` (unrefereed), which asked for `r_n = o(n^{-2})`.) (2) P2' is what Q1 predicts when the
points are already known to sit in `O(1)` shrinking clusters: the content of Q1 is therefore to exclude
configurations in which a non-negligible fraction of the points (not `o(n)`, along a subsequence) is *not* in shrinking
clusters, and also configurations with all points in shrinking clusters that are too many or too close for P2'
(e.g. `k ≍ n^{1/2}` clusters of size `n^{1/2}` with `δ ≍ k^{-1/2}`) (referee fix). (3) The constant `2/C` is probably not sharp:
H5/E4 suggest `k` equal tiny clusters cost `n^2 rho ≍ k^2`, not `≍ k`.

### P3. Lattice subsets — PROVED (refereed: P3 accept; P3' accept with fixes, applied)

**Proposition P3.** Let `0 < h <= 1` and let `P ⊂ hZ^2 ∩ B` have at least two points. Then `rho(P) >= h^3/16`.

*Proof.* Let `M = floor(2/h) >= 2`, `η = 1/(4M)` and `x = h(1/2, η)`; `|x| <= h(1/2 + η) <= h(1/2 + 1/8) < 1`, so `x ∈ B`. Let `L` be
a spanned line, through `hu ≠ hv` with `u, v ∈ Z^2`. Write `v - u = k(-b, a)` with `k ∈ Z \ {0}` and
`gcd(a,b) = 1`. Then `L = {y : a y_1 + b y_2 = h c}` with `c = a u_1 + b u_2 ∈ Z`, and
`h sqrt(a^2+b^2) <= h |k| sqrt(a^2+b^2) = |hv - hu| <= 2`, so `sqrt(a^2+b^2) <= 2/h` and `|b| <= M`. Now
`dist(x, L) = h |a/2 + bη - c| / sqrt(a^2+b^2)`.
*Case `a` odd:* `a/2 - c ∈ Z + 1/2`, so `|a/2 - c| >= 1/2`, while `|bη| <= M/(4M) = 1/4`; hence `|a/2 + bη - c| >= 1/4`
and `dist(x,L) >= h (1/4)/(2/h) = h^2/8`.
*Case `a` even:* then `b` is odd (as `gcd(a,b) = 1`; if `a = 0` then `b = ±1`), `a/2 - c ∈ Z`, and
`0 < |b| η <= 1/4`, so (for an integer `m` and `|y| <= 1/2`, `|m + y| >= |y|`) `|a/2 - c + bη| >= |b| η >= η = 1/(4M) >= h/8`; hence `dist(x,L) >= h (h/8)/(2/h) = h^3/16`.
In both cases `dist(x, L) >= min(h^2/8, h^3/16) = h^3/16` (as `h <= 1`). So `rho(P) >= f(x) := min_L dist(x, L) >= h^3/16`. ∎

**Corollary P3'.** If `P_n ⊂ h_n Z^2 ∩ B`, `|P_n| = n >= 2`, and `n >= θ |h_n Z^2 ∩ B|` for a fixed `θ ∈ (0,1]`, then
`n^2 rho(P_n) >= (pi θ/4)^{3/2} n^{1/2} / 16 -> ∞`. (Translates and other lattices: NOT proved. Taken literally, "`x` next to a lattice point near `0`" can put `x` outside
`B`, e.g. `h = 1`, `w = (1/2,1/2)`. Referee's fix for `w + hZ^2`: take the lattice point `w'` with `|w'_i| <= h/2` and
`x = w' + h(σ_1/2, σ_2 η)` with `σ_i = -sign(w'_i)`; then `|x| <= h sqrt(1/4 + 25/64) < 1` and the parity argument is
unchanged. For `A Z^2` the argument must be written out; constants depend on `A`.)

*Proof.* As in O1, `|hZ^2 ∩ B| >= pi (1 - h/sqrt2)^2 / h^2 >= pi/(4h^2)` when `h <= 1/sqrt2`; so
`n >= θ pi/(4 h^2)`, i.e. `h >= (pi θ/(4n))^{1/2}`. If `h > 1/sqrt2` the same lower bound on `h` holds trivially since
`pi θ/(4n) <= 1/2`. Also `h <= 1`: if `h > 1` then `hZ^2 ∩ B = {0}`, contradicting `n >= 2`. Apply P3. ∎

*Remark.* The proof shows *why* lattices fail: the point `x` sits next to a lattice line in a "rational" position, and
every lattice line is either far (`a` odd) or misses `x` by a Diophantine amount `|b| η` that is only `~1/M`. This is the
resonance mechanism of H3 in its simplest form. Numerically (E3) a square grid has `n^2 rho` growing roughly like
`n^{1/2}`, consistent with P3 (a lower bound).

### P4. Few directions force a large cluster — PROVED (refereed: P4 accept; P4' accept with fixes, applied)

**Proposition P4.** Let `P ⊂ D(c, s) ∩ B`, `|c| < 1`, and suppose the spanned lines of `P` have exactly `D >= 1` distinct
directions. Then `rho(P) >= sqrt(1 - |c|^2) sin(pi/(2D)) - s`.

*Proof.* The `D` directions cut `R/piZ` into `D` arcs, one of length `>= pi/D`; let `φ` be its midpoint. Every
direction `ψ` of a spanned line has `|φ - ψ|_{R/piZ} >= pi/(2D)`. The line through `c` with direction `e(φ)` meets
`S^1` in two points `c + t_± e(φ)`, where `t_±` are the roots of `t^2 + 2t<c, e(φ)> + |c|^2 - 1 = 0`; so
`|t_+| |t_-| = 1 - |c|^2` and one of them, `x = c + t e(φ)`, has `|t| >= sqrt(1 - |c|^2)`. A spanned line `L` with direction `ψ` contains a point `p ∈ P`, so the
parallel line `L_c` through `c` satisfies `dist(x, L) >= dist(x, L_c) - |p - c| >= |t| |sin(φ - ψ)| - s
>= sqrt(1 - |c|^2) sin(pi/(2D)) - s`. ∎

**Corollary P4'.** If `P_n ⊂ D(0, s_n) ∩ B`, `n >= 2`, has at most `A n` spanned directions and `n^2 rho(P_n) <= C`, then
`s_n >= sin(pi/(2An)) - C/n^2 = (pi/(2A) - o(1))/n` (P4 with `D <= An`, as `sin(pi/(2D))` decreases in `D`). For the regular `n`-gon of radius `R` about `0`, `n >= 3` (`D = n` directions,
as chord `ij` has direction depending only on `i + j mod n`): `n^2 rho <= C` forces `R >= (pi/2 - o(1))/n`. This proves
only one side: rings of radius `α/n` with `α < pi/2` have `n^2 rho -> ∞`; that `α > pi/2` gives bounded `n^2 rho` rests
on numerics alone (E2: `α = 1.3` grows, `α = 1.6, 2` bounded) (referee fix).

### P5 and W. Two elementary facts — PROVED (refereed: accept)

**P5.** Parallel spanned lines are disjoint and each contains `>= 2` points of `P`, so a direction carries at most
`floor(n/2)` spanned lines. If `n^2 rho <= C`, Tarski applied to the (distinct) spanned lines gives
`#lines >= 1/rho >= n^2/C`, so there are at least `(n^2/C)/(n/2) = 2n/C` distinct directions. ∎

**Lemma W.** Let `α ∈ [0, pi/2]` and `|P| >= 2`. If for every `p ∈ P` the directions of the lines `pq` (`q ∈ P \ {p}`) lie in a closed arc
`W_p ⊂ R/piZ` of length `α`, then `rho(P) >= 1 - 6 sin α`.

*Proof.* Fix `p_0 ≠ q_0` in `P` and let `d_0` be the direction of `p_0 q_0`. For `r ≠ s` in `P`: if `r = p_0`, the
direction `d(rs) ∈ W_{p_0}` is within `α` of `d_0`; otherwise `d(rs)` and `d(r p_0)` both lie in `W_r`, and `d(p_0 r)`
and `d_0` both lie in `W_{p_0}`, so `|d(rs) - d_0| <= 2α`. So every spanned line has unit normal `ν` with
`|ν ∓ ν_0| <= 2 sin α` for a sign, `ν_0` the unit normal of `ℓ_0 = p_0 q_0`. Every point `r ∈ P` lies within
`|r - p_0| sin α <= 2 sin α` of `ℓ_0` (as `d(p_0 r)` is within `α` of `d_0`). One of `±ν_0` is a point `x ∈ S^1` with
`dist(x, ℓ_0) >= 1`. For a spanned line `L ∋ r` with normal `ν` (sign chosen so `|ν - ν_0| <= 2 sin α`):
`dist(x, L) = |<x - r, ν>| >= |<x - r, ν_0>| - |x - r| |ν - ν_0| >= (dist(x, ℓ_0) - 2 sin α) - 2 * 2 sin α >= 1 - 6 sin α`. ∎

W is used only in the heuristic H3 ("narrow views force near-collinearity, which cannot cover").

## 3. Heuristics (HEURISTIC throughout)

**H1 (multiplicity).** A slab of half-width `ε` meets `B` in area `<= 4ε`. With `K ≈ n^2/2` lines and `ε = C/n^2`
the slabs have total area `<= 2C`, so the *average covering multiplicity* of `B` is `<= 2C/pi`. Bounded `n^2 rho` is
therefore a covering of `B` by spanned lines with bounded multiplicity. "Generic" (random-like) lines need
multiplicity `≍ log(1/ε)` (coupon-collector), which is why random point sets should have `n^2 rho ≍ log n` (E3).

**H2 (dual picture).** Parametrise lines as `{x : <x, e(ψ)> = m}`, `(ψ, m) ~ (ψ + pi, -m)`. A point `p` becomes the
sinusoid `σ_p(ψ) = <p, e(ψ)>`, the line `pq` is a crossing of `σ_p` and `σ_q`, and `dist(x, L) = |σ_x(ψ_L) - m_L|`.
So: the spanned lines are the `K` vertices of the arrangement of the `n` sinusoids `σ_p`, and `rho(P) <= ε` iff every
sinusoid `σ_x` (`|x| <= 1`) passes within vertical distance `ε` of a vertex. A cluster at `c` of radius `s` is an
arrangement inside the band `|m - σ_c| <= s`; near its two crossings with that band, `σ_x` is a straight segment of slope
`≈ ±|x - c|`, and covering asks that the vertices meet every such segment (for slopes in `[0, 1+|c|]`).

**H3 (1-parameter vs 2-parameter vertex sets).** Coverings with bounded multiplicity come in two kinds.
*(a) 1-parameter:* the vertices lie within `w` of a curve `Γ = {m = g(ψ)}` crossed by every sinusoid (e.g. `g = σ_c`,
the pencil through `c`; or tangent lines of a deltoid). Then each `σ_p` must carry its `n - 1` vertices near `Γ`. If
`σ_p` crosses `Γ` transversally at `O(1)` places, those vertices are within `O(w)` of `O(1)` points of `Γ`, i.e. all
lines through `p` lie in `O(1)` narrow double wedges; if this happens for most `p`, Lemma W (in its natural extension to
`O(1)` wedges, not proved) forbids covering. So for most `p`, `σ_p` stays within `w` of `Γ` along a long `ψ`-interval;
two sinusoids within `w` of each other on an interval of length `≍ 1` belong to points at distance `O(w)`
(`|σ_p - σ_q|` has amplitude `|p - q|`), and `Γ` itself is then close to one sinusoid `σ_c`: a positive fraction of
points within `O(w)` of `c`. This is Q1 for 1-parameter structures, with scale `w`.
*(b) 2-parameter:* the vertices fill a 2-dimensional region of the `(ψ, m)` band. Then covering with bounded
multiplicity is a *finite dense-forest* property: every sinusoid (locally, every segment with slope in an interval)
must pass within `ε ≍ 1/(#vertices)` of a vertex. Lattice-like vertex sets fail at rational slopes (empty strips much
wider than `ε`: the resonance of P3), random-like ones lose a logarithm (H1). Whether *any* planar point set of size
`N` in a region of area `≍ 1` meets every segment of length `≍ 1` (in an interval of directions) within `O(1/N)` is, as far
as I know, a hard problem related to Danzer's problem and to dense forests (`TODO verify ref`: dense forests / visibility,
Danzer's problem; I did not look these up). If such sets do not exist, H3(b) cannot happen and Q1 should hold.

**H4 (scale).** For a near-pencil of radius `s` with `D` directions and `≈ K/D` parallel lines per direction, the
lines of one direction must cover their direction class with spacing `≍ ε` across offsets `|m| <= s`, so
`s ≍ (K/D) ε`; by P5 `K/D <= n/2`, so `s ≲ n ε ≍ 1/n`; and P4 shows `s >= (pi/2 - o(1))/D` when only `D`
directions occur. The two extremes are the regular
ring (`D = n`, `s ≈ (pi/2)/n`) and the additive cluster (`D = K`, `s ≲ 1/n^2`). Hence Q1' with `r_n = A/n`.

**H5 (k pencils do not cooperate).** Let `P` be `k` tiny clusters at fixed centres `c_j`, cluster `j` a pencil with
largest direction gap `G_j`. Inter-cluster lines are essentially `C(k,2)` lines and useless. At `x`, pencil `j` is at
distance `≈ |x - c_j| sin(phase_j(x))`, `phase_j(x)` = angular distance from the direction of `x - c_j` to the
pencil's directions. The O2 bound `rho <= max_x min_j |x - c_j| sin(G_j/2)` is attained if some `x` is at mid-gap for
all pencils at once. For `k = 2`: mid-gap rays from `c_1` and from `c_2` cross in a set that becomes dense as the
pencils get finer, so (heuristically, and probably provably) `rho ≈ max_x min_j |x - c_j| sin(G_j/2)`. For `k >= 3`
the phases of the other pencils at the `≍ K^2` crossing points behave like independent variables, so for *fixed* `k` and
`n -> ∞` simultaneous near-mid-gap points exist near every `x`. Hence, for `k` equal clusters,
`n^2 rho ≈ k^2 s_{n/k} R_k`, where `s_m = m^2 sin(G/2)` is the single-cluster constant (`≈ 6.1` for the two-AP basis at
`m ≈ 64`) and `R_k = max_{x∈B} min_j |x - c_j|` (covering radius of the centres in `B`). Since `R_k >= k^{-1/2}`
(`k` discs of radius `R_k` cover `B`), `n^2 rho ≳ s k^{3/2}`, which together with O2 suggests `c(C) ≍ C^{-2/3}` in the
cluster class (and, if Q1 holds, plausibly in general). Predictions vs measurements are in E4: two clusters at
`±0.5 e_1`, `n = 64`: `4 * s_32 * sqrt(1.25) = 4 * 5.914 * 1.118 = 26.4` (measured 26.1); four clusters on the circle of
radius `0.6`: `R_4 = sqrt(1.36 - 1.2 cos(pi/4)) = 0.715`, prediction `16 * 5.58 * 0.715 = 63.9` (measured 59.6 at
`n = 64`); a single cluster at `c`: `(1 + |c|) s_n`.

## 4. Experiments (EVIDENCE, FLOATING POINT)

Accuracy. `rho_bb.py` is a branch and bound on the 1-Lipschitz function `f(x) = min_L dist(x, L)` (docstring):
the printed value is a lower bound `L` *attained at an explicit point of `B`*, and `rho <= (1 + tol) L` with
`tol = 1%` (0.5% in `log_base_part1.txt`), both up to floating-point rounding (no interval arithmetic; not a
certificate). Checks: square of Remark rem:square and inscribed triangle exact to 1e-16; agreement with the independent
`../planar_study/rho_fast.py` to `4.6e-7` relative on 40 random sets. Inscribed `n`-gons: `n^2 rho ∈ [6.766, 6.800],
[11.998, 12.058], [16.418, 16.500], [20.035, 20.135], [29.396, 29.543]` for `n = 8, 16, 32, 64, 128`. (The task quotes
19.7 at `n = 64`, below our attained lower bound 20.035, so that value was presumably a grid underestimate.)
Concentration columns in the logs: `c(r)` = max over `p ∈ P` of the fraction of points within `r` of `p`, for
`r = 1/n, n^{-1/2}, 0.1` (the max over all disc centres is between `c(r)` and `c(2r)`).

Values below are `n^2 L` (so `n^2 rho` up to `+1%`).

**E1. Concentrated baselines (bounded).**

| family | n=16 | 32 | 64 | 96 | 128 | note |
|---|---|---|---|---|---|---|
| additive cluster, `r = 1e-9` | 5.585 | 5.914 | 6.093 | 6.155 | 6.187 | equals `n^2 sin(pi/(2N))` (O2), limit `2pi` |
| ring `R = 1.6/n` | 4.994 | 5.019 | 5.025 | 5.026 | – | `-> 1.6 pi = 5.027` |
| ring `R = 2/n` | 6.243 | 6.273 | 6.281 | 6.282 | – | `-> 2pi` |
| ring `R = 1.3/n` | 5.278 | 9.143 | 17.57 | 26.16 | 34.78 | grows; P4 gives `n^2 rho >= n^2 (sin(pi/(2n)) - 1.3/n) ≈ 0.271 n` = 34.6 at 128 |

So rings of radius `α/n` are bounded iff `α >= pi/2` (with value `≈ pi α`), exactly at the threshold of P4.

**E2. Scale of the cluster (question (b)).** Same pencil structure, growing radius.

| family | n=16 | 32 | 64 | 96 |
|---|---|---|---|---|
| additive cluster `r = 1/n^2` | 5.640 | 5.929 | 6.094 | – |
| additive cluster `r = 1/n` | 6.523 | 6.450 | 6.374 | – |
| additive cluster `r = 4/n` | 10.78 | 11.71 | 12.15 | 12.30 |
| additive cluster `r = n^{-3/4}` | 7.462 | 7.193 | 8.594 | 9.622 |
| additive cluster `r = n^{-1/2}` | 10.78 | 16.56 | 24.31 | – |
| additive cluster `r = 0.5` | 18.90 | 31.63 | 40.22 | – |
| additive circle `R = 1/n^2` | 5.699 | 5.943 | 6.097 | – |
| additive circle `R = 1/n` | 7.435 | 6.989 | 6.667 | – |
| additive circle `R = 4/n` | 19.49 | 23.42 | 24.31 | 24.59 |
| additive circle `R = n^{-3/4}` | 10.78 | 13.93 | 17.19 | 19.24 |
| additive circle `R = n^{-1/2}` | 19.49 | 29.73 | 36.78 | – |
| additive circle `R = 0.5` | 22.20 | 42.42 | 55.35 | – |
| ring `R = 3/n` | 7.786 | 8.298 | 9.421 | – |
| ring `R = n^{-1/2}` | 8.754 | 12.25 | 15.86 | – |
| ring `R = 0.3` | 10.50 | 13.88 | 17.08 | – |

("additive circle" = points on the circle of radius `R` about the centre at angles `2θ_b`: all `K` spanned directions
are the `N` equally spaced ones *exactly*, but offsets `R cos(θ_b - θ_b')` spread over `[0, R]`.) Radius `A/n`:
bounded, with a constant increasing in `A`. Radius `n^{-3/4}`, `n^{-1/2}`, fixed: growing. This is the behaviour
predicted by H4 and supports Q1' (`r_n = A(C)/n`). Note that exact equal spacing of directions is not enough: the
offsets must be `O(1/n)` (or structured as in a ring).

**E3. Spread (non-concentrated) families: all grow.** (`n <= 96` from `log_spread.txt`; larger `n` in E3' below.)

| family | n=16 | 32 | 64 | 96 | `c(0.1)` at 96 |
|---|---|---|---|---|---|
| uniform random in `B` (seed 1) | 45.1 | 45.4 | 40.0 | 50.0 | 0.05 |
| uniform random in `B` (seed 2) | 20.8 | 39.3 | 45.1 | 51.7 | 0.06 |
| uniform random in `D(0, 0.2)` (seed 1) | 22.0 | 32.4 | 29.8 | 36.4 | 0.31 |
| square grid filling `B` | 23.1 | 39.9 | 46.5 | 71.0 | 0.01 |
| jittered grid (`σ = 0.2h`, seed 1) | 18.0 | 30.9 | 35.6 | 38.4 | 0.02 |
| two concentric rings `R = 1/2, 1` | 16.1 | 19.4 | 19.4 | 24.3 | 0.03 |
| inscribed regular `n`-gon | 12.0 | 16.4 | 20.0 | 26.9 | 0.03 |
| noisy segment (length 1, `σ = 0.02`) | 153 | 122 | 305 | 409 | 0.25 |
| arc `R = 1`, span `pi/3` | 478 | 1911 | 7643 | 17197 | 0.20 |
| arc `R = 0.5`, span `pi`, random | 181 | 664 | 2317 | 5056 | 0.20 |

Arcs have `rho` of order `1` numerically (spanned directions confined to an interval); a noisy segment has
nearly parallel lines (the Lemma W regime, though W's hypothesis is not checked here). Lattices grow roughly like `n^{1/2}` (P3). Random sets grow slowly
(H1 predicts `≍ log n`); jittering a grid removes the worst resonances but still grows.

E3' (larger `n`, `log_large.txt`, `n^2 L`):

| family | n=32 | 64 | 128 | 192 | 256 |
|---|---|---|---|---|---|
| uniform random, mean of seeds 1–4 | 46.4 | 47.0 | 53.4 | 54.2 | 60.0 |
| (same) divided by `log n` | 13.4 | 11.3 | 11.0 | 10.3 | 10.8 |
| square grid | 39.9 | 46.5 | 81.4 | 117.5 | 152.0 |
| jittered grid (`σ = 0.2h`, seed 1) | 30.9 | 35.6 | 49.7 | 41.5 | 44.0 |
| inscribed regular `n`-gon | 16.4 | 20.0 | 29.4 | 33.5 | 37.1 |
| two concentric rings | 19.4 | 19.4 | 26.8 | 33.7 | 29.7 |

Reading: the grid grows faster than `n^{1/2}` in this range (`n^2 L / sqrt n` = 7.1 → 9.5), consistent with P3.
Random sets stay near `11 log n` (H1); this is weak evidence (seed-to-seed spread about ±15%, `n` range a factor of 8).
The jittered grid, polygon and concentric rings grow slowly and irregularly; over this range their values are
**not clearly unbounded**. They are, however, 6–10 times the concentrated values (5–6). So the experiments do not
rule out some spread family with a large but bounded `n^2 rho`. Q1 for large `C` therefore rests on H1/H3, not on
these data.

**E4. Unions of tiny clusters: H5 is quantitatively right.** (`s_m = m^2 sin(pi/(2N_m))`, the single-cluster value;
prediction `k^2 s_{n/k} R_k`, `R_k = max_{x∈B} min_j |x - c_j|`.)

| configuration | n | measured `n^2 L` | prediction | Tarski/P2 bound `2/sum f_j^2` |
|---|---|---|---|---|
| 1 cluster at `(0.5, 0)` | 112 | 9.259 | `1.5 s_112 = 9.26` | 2 |
| 2 clusters at `±0.5 e_1` | 64 | 26.10 | `4 s_32 sqrt(1.25) = 26.4` | 4 |
| 3 clusters on circle 0.5 | 112 | 46.78 | `9 s_37 * 0.866 ≈ 46.4` | 6 |
| 4 clusters on circle 0.6 | 64 | 59.57 | `16 s_16 * 0.715 = 63.9` | 8 |
| 7 clusters (centre + hexagon 0.6) | 112 | 142.3 (increasing: 119, 134, 142 at 56, 84, 112) | `49 s_16 * 0.566 = 154.8` | 14 |
| `k = round(sqrt n)` clusters on circle 0.6 | 64 | 136.7 (grows ≈ linearly in `n`) | – | `2k = 16` |

(`s_16 = 5.585`, `s_32 = 5.914`, `s_37 ≈ 5.95`, `s_112 ≈ 6.17` from `n^2 sin(pi/(2N))`; `R_k` computed by hand
in H5.) The measured values approach the "no cooperation" prediction from below as `n` grows and are far above
Tarski's `2k`. So in the cluster class the relevant scaling is `k^2 R_k ≳ k^{3/2}`, supporting `c(C) ≍ C^{-2/3}`.
Two non-tiny clusters (`r = 0.1` at `±0.5 e_1`) grow (25.96 → 33.61 for `n = 32 → 64`), as do two rings of radius
`1.3/(n/2)` (below the P4 threshold).

**E5. Cluster fraction plus random rest.** Tiny additive cluster with `ceil(f n)` points at the centre, the rest
uniform in `B` (seed 1):

| f | n=16 | 32 | 64 | `s_{fn}/f^2` at 64 |
|---|---|---|---|---|
| 1 | 5.585 | 5.914 | 6.093 | 6.09 |
| 0.5 | 20.09 | 22.34 | 23.65 | 23.66 |
| 0.25 | 30.18 | 47.90 | 55.39 | 89.3 |

The cluster alone gives `s_{fn}/f^2`; the random rest helps a little at `f = 0.25` (it is itself near
`n^2 rho ≈ 40–50` at these sizes), not at `f = 0.5`. Consistent with O1.

**E6. Local search from spread starts (`n = 12`, `local_search.py`, 3000 single-point moves, seeds 1–3).**
`n^2 rho`: 22.8 → 12.44, 24.4 → 9.24, 25.0 → 9.75. Half-mass radius `R_half` stays 0.41–0.48 (a ring of radius
`1.6/12` has `R_half ≈ 0.13`). The best known values at `n = 12` are about 4.09 (`../planar_study`, ring + centre)
and 4.97 for our ring `R = 1.6/n`. So spread local minima exist at 2–3× the optimum, and this crude search does not
drift towards a cluster. At `n = 12` this says little about asymptotics.

## 5. Verdict and next steps

**Verdict.** Q1 (a positive fraction `c(C)` of the points in a disc of radius `r_n -> 0`) is *plausible* and, in my
view, probably true, with the natural scale `r_n = A(C)/n` (Q1') and the natural quantitative form
`c(C) ≍ C^{-2/3}` (CONJECTURE). It is *not proved*. What is proved (refereed 2026-12-04, fixes applied):
- Q1 inside the class "all but `o(n)` points in `O(1)` shrinking, separated clusters" with any `c < 2/C` (P2'), and for
  lattice subsets (they cannot have bounded `n^2 rho` at all, P3);
- the scale: clusters with `O(n)` directions (rings) must have radius `>= (pi/2 - o(1))/n` (P4), and rings of radius
  `α/n`, `α > pi/2`, are bounded (numerics, E1), so `r_n = o(1/n)` is impossible in Q1;
- the constant: `c(C) <= sqrt(9pi/(7C))` (O1) and `c(C) = O(C^{-2/3})` (O2), so `c(C) -> 0` necessarily, and the
  multi-cluster construction is the better one for large `C`.

Evidence: of the non-concentrated families, grids, arcs, noisy segments, clusters of radius `≫ 1/n` and `sqrt n` small
clusters clearly grow. Random sets (≈ `11 log n`), jittered grids, regular polygons and concentric rings grow only
slowly over `n <= 256`, so the data alone do not rule out a spread family with a large *bounded* `n^2 rho` (≥ 30, say).
The smallest non-concentrated values at `n >= 64` are about 19.4 (two concentric rings, n = 64) and 20.0 (64-gon); every family found with `n^2 rho <= 13` at `n >= 64` has a cluster of radius `O(1/n)` containing a positive fraction of the points; and the multi-cluster
predictions of H5 match the measurements (E4). Variant (c): a positive fraction near a line or circle is possible only
together with a cluster (O1). Without one, short arcs and noisy segments are catastrophic numerically (`rho` of order
`1`; their spanned directions are confined to an interval of length `< pi`; no proof given here), grids grow, and
polygons and rings grow slowly.

What a proof must overcome (H3): bounded `n^2 rho` means a covering of `B` by spanned lines with bounded
multiplicity (H1). "1-parameter" line structures (dual vertices near a curve) reduce to pencils, i.e. concentration,
by an argument that uses Lemma W and looks formalisable. "2-parameter" structures (dual vertices spread in the
`(ψ, m)` band) must be excluded by something like "a finite point set cannot meet every long segment of a range of
slopes at distance `O(1/N)` unless it is concentrated near `O(1)` curves" — a finite dense-forest statement. Lattice
(P3) and random (H1) sets fail it for different reasons (resonance vs. logarithmic loss); I do not know a general
theorem (`TODO verify ref`: dense forests, Danzer's problem).

**Suggested next steps** (for the author to choose; none started):
1. Make H5 rigorous for `k = 2` tiny clusters (crossing mid-gap rays): `liminf n^2 rho >= ` (prediction of E4). This
   would show that the Tarski-type bound P2 is far from sharp and pin the cluster-class constant.
2. Formalise H3(a): if all but `o(n^2)` spanned lines lie within `w` (in the dual metric) of a single "line field"
   `{m = g(ψ)}` with `g` Lipschitz, then `>= c n` points lie within `O(w)` of one point. Lemma W is the basic tool.
3. A first genuinely 2-dimensional case: `P` contained in `O(1)` circles or lines (any radii/positions, no
   shrinking), or `P` an affine image of a lattice subset, or `P` a perturbation of size `o(1/n)` of such sets.
4. Literature check (not done, per the rules): finite dense forests / Danzer-type problems, and empty strips
   ("largest empty corridor") among `N` points, to see whether a theorem of the form needed in H3(b) is known.
5. Referee P2, P3, P4, O1, O2, W (short proofs) before using any of them. DONE 2026-12-04 (all accepted; fixes applied).

## 6. Files and commands

All in `experiments/near_pencil/`, run from that folder with `python3 -I` (Python 3.13.18, NumPy 2.5.3, no other
packages; Linux, 4 cores). Repository commit `c4013d7`. Every number is FLOATING POINT.

- `rho_bb.py` — covering radius by branch and bound (docstring has the method). Returns a lower bound `L` attained at
  an explicit point of `B` and guarantees `rho <= (1 + tol) L` up to rounding (no interval arithmetic). Self-test
  `python3 -I rho_bb.py`: square of Remark rem:square `0.2527247325622118` (exact value `1/sqrt(10 + 4 sqrt2)`),
  inscribed triangle `0.5`, inscribed `n`-gons. `crosscheck.py` (log `log_crosscheck.txt`): against the independent
  routine `../planar_study/rho_fast.py` on 40 random sets (seed 20261204), max relative difference `4.6e-7` at
  `tol = 1e-6`.
- `families.py` — generators (two-AP additive basis, additive clusters/circles, rings, random discs, grids, arcs,
  noisy segments, tiny clusters, mixed). `python3 -I families.py` checks the basis (largest gap 1 for n = 8…128).
- `run_families.py GROUP NMAX [FILTER]` — the tables of Section 4 (tol 1%, except `log_base_part1.txt`: tol 0.5%).
  Logs: `log_base_part1.txt` (base, n <= 128; the run was killed by an out-of-memory event after the n-gon rows; all
  printed rows are complete), `log_base_ring16.txt`, `log_base_ring2.txt`, `log_spread.txt`, `log_clusters.txt`,
  `log_clusters2.txt`, `log_scale.txt`, `log_scale2.txt` (a first attempt `log_scale2_failed_partial.txt` stopped at a
  configuration outside `B`), `log_mixed.txt`; JSON in `results_*.json`. Drivers `run_all.sh`, `run_all2.sh`,
  `run_all3.sh`.
- `run_large.py` — spread families up to `n = 256` (`log_large.txt`; an aborted attempt with `n = 384` is in
  `log_large_aborted_384.txt`: too slow).
- `local_search.py n seed steps` — hill climbing from uniform random starts (`log_local_search.txt`, final
  configurations `ls_n*_seed*.npy`); RNG seeds `seed` (start) and `1000 + seed` (moves).
- Seeds: random families use `numpy.random.default_rng(seed)` with the seed printed in the family name.
