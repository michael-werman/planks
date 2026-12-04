# Two pencils: making H5 rigorous for k = 2 tiny clusters

Started 2026-12-04 (research subagent session), as next step 1 of `../near_pencil/NOTES.md` (Section 5). Repository
commit `c4013d7`; nothing outside this folder was edited. Nothing here is refereed and nothing is a certificate.

Status labels: **PROVED (unrefereed)** = complete proof written below, not refereed (rule: the `referee` agent must
check it before it is called correct); **PROVED (refereed …)** = checked by the `referee` agent on 2026-12-04 (verdicts
in the session scratchpad, `referee13/verdict_D/E/F.md`), fixes applied and marked "referee"; **HEURISTIC**; **CONJECTURE**; **EVIDENCE (FLOATING POINT)**. No literature is
cited from memory; Tarski's plank theorem is used only through `../near_pencil/NOTES.md` P2 (for comparison); where a
reference would help it is marked `TODO verify ref`. Results imported from `../near_pencil/NOTES.md` are named with
their label there (P2, P4, O2, H5, E4).

## 0. Summary

Setting: `B` closed unit disc, `S^1 = ∂B`, `e(t) = (cos t, sin t)`, directions of lines in `R/πZ`. `P = P_1 ⊔ P_2 ⊂ B`,
`P_j ⊂ D(c_j, r)`, `|P_j| = n_j >= 2`, `c_1 ≠ c_2 ∈ B`, `d = |c_1 - c_2| > 2r`, `D_j` = set of directions of the lines
spanned by `P_j` (`N_j = |D_j| <= C(n_j,2)`), `G_j` its largest gap, `a_j = sin(G_j/2)`, `ℓ_12` the line `c_1 c_2`,
`f_j = n_j/n`.

| # | Statement | Status |
|---|---|---|
| R | `|rho(P) - Φ(D_1,D_2)| <= τ = r(1 + 4/(d-2r))`, where `Φ` = covering radius of the two exact pencils `Λ_j` (lines through `c_j` with directions `D_j`) together with `ℓ_12` | PROVED (refereed: accept) |
| U | `Φ <= Ψ := max_{x∈B} min_j a_j |x - c_j|` (the H5 prediction) | PROVED (refereed: accept), trivial |
| BP | bipolar angle coordinates: `x ↦ (dir(x-c_1), dir(x-c_2))` is a bijection from `R^2 \ ℓ_12` onto the torus minus three circles; "both phases deep" is a *product* set | PROVED, elementary |
| L, C1 | perturbation lemma; crossing bound `Φ >= λ e^{-4h/μ(x)} min_j a_j|x-c_j|` at any `x` with explicit margins, where `h` = how densely the `λ`-deep directions sit | PROVED (refereed: L accept with fix (x ∈ B), C1 accept) |
| C2 | **fine pencils do not cooperate:** for every `ε` there is `η(c_1,c_2,ε)` with `(1-ε)^3 Ψ <= Φ <= Ψ` whenever `h_{1-ε}(D_j) <= η`; any `c_1 ≠ c_2 ∈ B`, any ratio `a_1/a_2`. Variant: `h_λ(D_j) -> 0` ⇒ `liminf Φ/Ψ >= λ` | PROVED (refereed: main statement accept; λ-variant accept with fix) |
| C3 | two tiny clusters with fine directions and `r = o(n^{-2})`: `rho = (1+o(1))Ψ`, hence `n^2 rho >= (π - o(1)) max_x min_j |x-c_j|/f_j^2 >= (π - o(1)) R_2/max_j f_j^2`; `R_2 := max_{x∈B} min_j |x-c_j| >= 1` | PROVED (refereed: accept) |
| C4 | equally spaced directions (additive clusters of O2, `r = o(n^{-2})`): `n^2 rho -> 2π max_{x∈B} min_j |x-c_j|/f_j^2`; equal halves: `8π R_2 >= 8π`. At `±0.5e_1`: `28.10` (P2 gives 4) | PROVED (refereed: accept with fixes) |
| C' | gap *profiles*: if the local largest gap of `D_j` near `ψ` is `≈ s_n g_j(ψ)` (`g_j` continuous), then `Φ/s_n -> max_x min_j |x-c_j| g_j(dir(x-c_j))/2` | PROVED (refereed: accept with fixes) |
| E | circle bound, any direction sets, any `r -> 0`: `n^2 rho >= (π - o(1)) / sum_j (f_j^2/κ_j)`, `κ_j = sqrt(1-|c_j|^2)`; beats P2 by `(π/2)κ` (equal κ); direction version `Φ >= (π/2 - o(1))/(sum_j N_j/κ_j)` beats P2 by a factor `≍ n^2/(N_1+N_2+1)` when clusters have few directions | PROVED (refereed: E accept; E' and direction version accept with fixes) |
| F1 | H5 with largest gaps is **false** without fineness: two parabola clusters whose largest gaps are parallel have `rho -> 0` while `Ψ >= 0.27` (`rho/Ψ = 0.11` at `n = 130`) | PROVED (refereed: accept; side claims fixed) + EVIDENCE |
| F2 | random direction sets: `Φ/Ψ ≈ 0.6–0.83` for `N <= 1600` (C2 applies only with `λ` well below 1) | EVIDENCE (FLOATING POINT) |
| F3 | shaping: non-uniform direction profiles lower the two-pencil value; at `±0.5e_1` a Voronoi-shaped profile gives `0.672 ×` the uniform value (prediction and B&B agree to 4 digits). Whether point clusters can realise shaped profiles with `≍ m^2` directions is open | PROVED formula (C') + EVIDENCE; realisability OPEN |
| X | numerics: `Φ` (idealised lines) equals `rho_bb` of the actual points (`r = 1e-9`) to 5 digits; `Φ/Ψ -> 1` for equally spaced sets in 5 geometries | EVIDENCE (FLOATING POINT) |

Verdict. H5 for `k = 2` is now a theorem in the form "**fine** pencils do not cooperate" (C2/C3/C4), with the exact
limit for the additive clusters of O2 (`8πR_2` for equal halves, vs. Tarski/P2's `4`; E4's measured 26.10 at `n = 64`
is reproduced exactly as `Φ`, and the limit is 28.10). Without fineness the H5 formula fails (F1, F2), and the correct
general description is the local gap profile (C'); profiles can be shaped to beat uniform pencils by a constant
factor (F3), so the H5/E4 *constant* is not the infimum over direction sets. The only bound proved for arbitrary
direction sets is the circle bound E, which beats P2 by the factor `(π/2)κ` (e.g. 5.44 vs 4 at `±0.5e_1`) but does not
see non-cooperation.

## 1. Reduction to two exact pencils

Notation. For finite nonempty `D ⊂ R/πZ` and a point `c`, `Λ(c, D)` is the set of lines through `c` with directions in
`D`. For `x ≠ c`, `dir(x - c) ∈ R/πZ` and `ph_{c,D}(x) = dist_{R/πZ}(dir(x-c), D) ∈ [0, π/2]`. For the line `L`
through `c` with direction `ψ`, `dist(x, L) = |x-c| |sin(dir(x-c) - ψ)| = |x-c| sin dist_{R/πZ}(dir(x-c), ψ)` (as `|sin|`
is `π`-periodic, even, and increasing on `[0, π/2]`), so

    dist(x, Λ(c,D)) = |x - c| sin ph_{c,D}(x)      (exact; = 0 at x = c).

Define, with `ph_j = ph_{c_j, D_j}`,

    Φ = Φ(c_1,c_2; D_1,D_2) = max_{x ∈ B} F(x),   F(x) = min( |x-c_1| sin ph_1(x), |x-c_2| sin ph_2(x), dist(x, ℓ_12) ),

the covering radius in `B` of the finite line family `Λ_1 ∪ Λ_2 ∪ {ℓ_12}`, and `Ψ = max_{x∈B} min_j a_j |x - c_j|`.

**Lemma R.** In the setting of Section 0 (the Summary's setting, `k = 2`, `d = |c_1 - c_2|`; `P ⊂ B`, `c_j ∈ B`, `d > 2r`), `|rho(P) - Φ| <= τ := r(1 + 4/(d - 2r))`.

*Proof.* Let `f_P(x)` be the distance from `x ∈ B` to the nearest spanned line, so `rho(P) = max_B f_P`; it suffices to
show `|f_P - F| <= τ` on `B`. Spanned lines are of three kinds. (i) Lines spanned by `P_j`: such a line `L` has a
direction `ψ ∈ D_j` and contains a point `p ∈ D(c_j, r)`; the parallel `L'` through `c_j` is in `Λ_j` and
`|dist(x,L) - dist(x,L')| <= |p - c_j| <= r`. Conversely each line of `Λ_j` is such an `L'`. So the minimum over
kind (i) lines of cluster `j` is within `r` of `dist(x, Λ_j)`. (ii) Lines `L = pq`, `p ∈ P_1`, `q ∈ P_2` (there is at
least one). Let `x ∈ B`. Let `y` be the foot of `x` on `ℓ_12`, `y = c_1 + t(c_2 - c_1)`; `|y - c_1| <= |x - c_1| <= 2`,
so `|t| <= 2/d`. The point `y'' = p + t(q - p) ∈ L` has `|y - y''| = |(1-t)(c_1 - p) + t(c_2 - q)| <= (1 + 2|t|) r`, so
`dist(x, L) <= dist(x, ℓ_12) + r(1 + 4/d)`. Symmetrically, with `y` the foot of `x` on `L`, `y = p + t(q-p)`,
`|y - p| <= |x - p| <= 2` and `|q - p| >= d - 2r`, so `|t| <= 2/(d-2r)` and
`dist(x, ℓ_12) <= dist(x, L) + r(1 + 4/(d-2r))`. Hence every kind (ii) line is within `τ` of `ℓ_12` in this sense, and
the minimum over kind (ii) lines is within `τ` of `dist(x, ℓ_12)`. Taking minima, `|f_P(x) - F(x)| <= max(r, τ) = τ`. ∎

**Lemma U.** `Φ <= Ψ`: drop the `ℓ_12` term and use `ph_j <= G_j/2` (convention `G_j = π` if `N_j = 1`). ∎

So for tiny clusters (`τ = o(Φ)`, i.e. `r = o(Φ)` with `d` bounded below) the problem is, up to a factor `1 + o(1)`, the two-pencil functional `Φ`. Note that `r = o(Φ)` is
essential: rings of radius `α/n` (P4, E1 of `../near_pencil`) have only `n` directions, so `Φ ≍ 1/n`, while
`rho ≍ 1/n^2`. In the bounded-`n^2 rho` regime this means `r = o(n^{-2})` (the O2 choice `r = 1/n^2` is not enough
for asymptotics; it changes `n^2 rho` by `O(1)`).

## 2. Bipolar angle coordinates and the crossing lemma

Let `u = (c_2 - c_1)/d`, `φ_12 = dir(u)`, `H^+` the open half-plane left of the directed line `c_1 → c_2`. For
`x ∈ H^+` let `α_1 ∈ (0,π)` be the angle at `c_1` between `u` and `x - c_1`, `α_2` the angle at `c_2` between `-u` and
`x - c_2`, `γ = π - α_1 - α_2` the angle at `x`. By ASA, `x ↦ (α_1, α_2)` is a bijection from `H^+` onto
`T = {α_1, α_2 > 0, α_1 + α_2 < π}`, and by the law of sines

    |x - c_1| = d sin α_2 / sin(α_1+α_2),   |x - c_2| = d sin α_1 / sin(α_1+α_2),
    dir(x - c_1) = φ_12 + α_1,   dir(x - c_2) = φ_12 - α_2   (mod π),   dist(x, ℓ_12) = |x-c_1| sin α_1.

(On `H^-` replace `α_j` by `-α_j` in the directions.) Consequently the map `x ↦ (dir(x-c_1), dir(x-c_2))` is a
bijection from `R^2 \ ℓ_12` onto `(R/πZ)^2` minus the diagonal and the two circles `{φ_j = φ_12}` (**BP**), and

> the set where cluster 1 has phase `>= θ_1` and cluster 2 has phase `>= θ_2` is, in these coordinates, the
> product `M_1 × M_2` of two unions of arcs.

(Referee: precisely, the set is `M_1 × M_2` minus the diagonal and the two circles, and not a product after
restriction to `B`.) This product structure is special to `k = 2` (a third phase is not a function of one coordinate);
it is what the proof of C1/C2 uses (HEURISTIC that it is what makes H5 provable).

**Lemma L (perturbation).** Let `x ∈ H^+ ∩ B` (referee fix: `x ∈ B` is needed for the last bound), `μ = μ(x) = min(sin α_1, sin α_2, sin(α_1+α_2))`, and let `|α'_j - α_j| <= h_j`
with `h = h_1 + h_2 <= μ/2`. Then `(α'_1, α'_2) ∈ T`; the corresponding point `x'` satisfies
`e^{-4h/μ} <= |x' - c_j|/|x - c_j| <= e^{4h/μ}` (`j = 1, 2`) and `|x' - x| <= 2(e^{4h/μ} - 1 + h)`.

*Proof.* If `sin a >= s` and `|a' - a| <= η < s`, then `sin >= s - η > 0` between `a` and `a'` (sin is 1-Lipschitz) and
`|cot| <= 1/sin`, so `|log sin a' - log sin a| <= η/(s - η)`. With `s = μ` and `η <= h <= μ/2` each such term is
`<= 2η/μ`. By the law of sines `log|x'-c_1| - log|x-c_1|` is the difference of two such terms (for `α_2` with
`η = h_2`, and for `α_1+α_2` with `η = h`), so it is at most `2h_2/μ + 2h/μ <= 4h/μ` in absolute value; same for `c_2`.
Membership in `T`: `α_j >= sin α_j >= μ > h_j`, and `π - (α_1+α_2) >= sin(α_1+α_2) >= μ > h`. Finally
`|x' - x| <= ||x'-c_1| - |x-c_1|| + |x-c_1||α'_1 - α_1| <= |x - c_1|(e^{4h/μ} - 1 + h_1)` and `|x - c_1| <= 2`. ∎

*Deep directions.* For `λ ∈ (0,1]` let `M_λ(D) = {ψ : dist(ψ, D) >= λ G(D)/2}` (it contains the midpoint of a largest
gap) and `h_λ(D) = max_ψ dist(ψ, M_λ(D))` (covering radius of the deep set). For each `ψ ∈ D`, `dist(ψ, M_λ) >= λG/2`,
so `G(D) <= 2h_λ(D)/λ`. Examples: equally spaced `N` directions: `h_λ = λπ/(2N)`. The paper's additive clusters
(O2): directions exactly `πj/N`, same.

**Proposition C1 (crossing bound).** Let `x ∈ B \ ℓ_12`, `λ ∈ (0,1]`, `h_j = h_λ(D_j)`, `h = h_1+h_2`, `μ = μ(x)`, and
assume `h <= μ/2`, `G_1, G_2 <= μ`, `1 - |x| >= 2(e^{4h/μ} - 1 + h)`. Then

    Φ >= λ e^{-4h/μ} min_j a_j |x - c_j|.

*Proof.* Swapping the labels `c_1 ↔ c_2` (everything, including `μ`, is symmetric) we may assume `x ∈ H^+`. Pick `ψ_1 ∈ M_λ(D_1)` within `h_1` of `φ_12 + α_1` and write `ψ_1 = φ_12 + α'_1`,
`|α'_1 - α_1| <= h_1`; pick `ψ_2 ∈ M_λ(D_2)` within `h_2` of `φ_12 - α_2`, `ψ_2 = φ_12 - α'_2`. Lemma L gives
`x' ∈ H^+` with `dir(x'-c_j) = ψ_j` and `x' ∈ B`. There `ph_j(x') >= λG_j/2`, so `sin ph_j(x') >= sin(λG_j/2) >= λ a_j`
(concavity of sin on `[0, π/2]`), and `|x'-c_j| sin ph_j(x') >= λ a_j e^{-4h/μ}|x - c_j|`. The `ℓ_12` term is not
binding: `sin α'_1 >= sin α_1 - h_1 >= μ/2 >= G_1/2 >= a_1`, so
`dist(x', ℓ_12) = |x'-c_1| sin α'_1 >= a_1 |x'-c_1| >= e^{-4h/μ} a_1 |x - c_1|`. Hence `F(x') >=` the claimed value. ∎

**Lemma N (near-maximisers away from ℓ_12 and ∂B, uniformly in the ratio).** Let `c_1 ≠ c_2 ∈ B` and `ε ∈ (0,1)`. There
are finitely many points `x_1, …, x_k` in the open disc, off `ℓ_12`, such that for all `a_1, a_2 > 0`,
`max_i min_j a_j|x_i - c_j| >= (1-ε) Ψ(a_1, a_2)`.

*Proof.* Both sides are 1-homogeneous in `(a_1, a_2)`; put `t = a_1/a_2` and `w_t(x) = min(t|x-c_1|, |x-c_2|)`,
`Ψ_t = max_B w_t > 0`. *Large t.* `Ψ_t <= max_B |x - c_2| = 1 + |c_2|`. Choose `y_2` in the open disc, off `ℓ_12`,
`y_2 ≠ c_1`, with `|y_2 - c_2| >= (1-ε)(1+|c_2|)` (points near a farthest point of `S^1` from `c_2`). For
`t >= T_2 := |y_2-c_2|/|y_2-c_1|`, `w_t(y_2) = |y_2 - c_2| >= (1-ε)Ψ_t`. *Small t:* symmetric, a point `y_1` works for
`t <= 1/T_1`. *Middle:* `(t,x) ↦ w_t(x)` is continuous, hence so is `t ↦ Ψ_t`. For each `t ∈ [1/T_1, T_2]` pick
`x_t` in the dense set `B° \ ℓ_12` with `w_t(x_t) > (1 - ε/2)Ψ_t`; the inequality `w_{t'}(x_t) > (1-ε)Ψ_{t'}` holds on
an open neighbourhood of `t`; finitely many cover the compact interval. ∎

**Theorem C2 (fine pencils do not cooperate).** Let `c_1 ≠ c_2 ∈ B`, `ε ∈ (0,1)`. There is `η = η(c_1,c_2,ε) > 0` such that
for all finite nonempty `D_1, D_2 ⊂ R/πZ` with `h_{1-ε}(D_1), h_{1-ε}(D_2) <= η`,

    (1 - ε)^3 Ψ <= Φ <= Ψ.

More generally, for `λ ∈ (0,1]` there is `η = η(c_1,c_2,ε,λ) > 0` such that `h_λ(D_j) <= η` implies `λ(1-ε)^2 Ψ <= Φ`
(referee fix: `η` must depend on `λ`, via the condition `2η/λ <= μ_0` below).

*Proof.* Take the points of Lemma N, `μ_0 = min_i μ(x_i) > 0`, `β_0 = min_i (1 - |x_i|) > 0`, and `η` so small that
`2η <= μ_0/2`, `2η/λ <= μ_0` (`λ = 1 - ε` for the main statement), `e^{-8η/μ_0} >= 1-ε`, `2(e^{8η/μ_0} - 1 + 2η) <= β_0`. Then `G_j <= 2h_λ/λ <= μ_0`, and C1
applies at every `x_i` with `h <= 2η`, giving `Φ >= λ(1-ε) max_i min_j a_j|x_i - c_j| >= λ(1-ε)^2 Ψ`. Upper bound: U. ∎

Remarks. (1) `η` depends only on the geometry and `ε` (via a compactness argument; it is effective in principle).
(2) Centres on `S^1` are allowed; the ratio `a_1/a_2` is arbitrary (e.g. clusters of very different sizes).
(3) The proof never uses the largest gap alone: it uses that `λ`-deep directions are `η`-dense, i.e. many gaps of size
`>= λG` everywhere. That is exactly what fails in F1/F2.

**Lemma 2D (two discs).** For any `c_1, c_2 ∈ R^2`, `R_2 := max_{x∈B} min_j |x - c_j| >= 1`.

*Proof.* If `R_2 < 1`, the discs `D(c_j, R_2)` cover `S^1`. A disc meets `S^1` in an arc (`|e(t) - c|^2 = 1 + |c|^2 -
2<e(t), c>` has arcs as sublevel sets). Two arcs covering `S^1` include one of length `>= π`, which contains two
antipodal points, at distance `2 > 2R_2`: contradiction. ∎

**Corollary C3 (two tiny clusters with fine directions).** Let `P_n = P_{n,1} ⊔ P_{n,2}` as in Section 0 with fixed
`c_1 ≠ c_2 ∈ B`, `n_j/n -> f_j ∈ (0,1)`, `h_λ(D_{n,j}) -> 0` for every `λ < 1`, and `r_n = o(n^{-2})`. Then
`rho(P_n) = (1 + o(1)) Ψ_n` and

    n^2 rho(P_n) >= (π - o(1)) max_{x∈B} min_j |x - c_j|/f_j^2 >= (π - o(1)) R_2 / max_j f_j^2 >= (π - o(1)) / max_j f_j^2.

*Proof.* `G_j <= 2h_λ/λ -> 0`, and `G_j >= π/N_j >= π/C(n_j,2)`, so `a_j >= sin(π/(n_j(n_j-1)))` and
`n^2 a_j >= (π - o(1))/f_j^2`. Hence `n^2 Ψ_n >= (π - o(1)) max_x min_j |x-c_j|/f_j^2`, which is bounded below; so
`r_n = o(Ψ_n)`, and R + C2 give `rho = (1+o(1))Ψ`. Last steps: `min_j |x-c_j|/f_j^2 >= min_j|x-c_j|/max f^2`, and 2D. ∎

Comparison with P2 (`n^2 rho >= 2/(f_1^2+f_2^2) - o(1) <= 2/max f_j^2`): C3 is better by a factor `>= (π/2) R_2 >= π/2`;
for equal halves it gives `4π R_2 >= 4π ≈ 12.6` against `4`. It is not a factor growing with `n`: when `N_j ≍ n_j^2` (e.g. additive clusters) both bounds are `Θ(1/n^2)` and the
gain is the constant (non-cooperation `R_2` and the pencil factor). (Referee fix: under C3's hypotheses alone `rho` can
be of order `1/n`, e.g. equally spaced directions with `N_j ≍ n_j`. Also Lemma R needs `d > 2r_n`, true for large `n`.)

**Corollary C4 (equally spaced directions; the additive clusters of O2).** Let `c_1 ≠ c_2 ∈ B` be fixed. If `D_{n,j}` is a rotate of
`(π/N_{n,j}) Z` with `N_{n,j} -> ∞` and `r_n = o(Ψ_n)`, then `rho(P_n) = (1+o(1)) max_x min_j |x-c_j| sin(π/(2N_{n,j}))`.
For two additive clusters (O2: `m_j >= 4` points, `N_j = b_j(m_j - b_j + 1)`, `b_j = floor((m_j+1)/2)`, so
`N_j = (1+o(1)) m_j^2/4`; only this asymptotic is used; referee: the formula exceeds `C(m,2)` for `m = 2, 3`, outside O2's range) with `m_j = f_j n` and `r_n = o(n^{-2})`:

    n^2 rho(P_n) -> 2π max_{x∈B} min_j |x - c_j| / f_j^2 ;   equal halves: 8π R_2(c_1, c_2) >= 8π.

*Proof.* `h_λ = λπ/(2N_j) -> 0`; C3's argument; and `n^2 sin(π/(2N_j)) -> 2π/f_j^2` with continuity of `Ψ` in
`(a_1,a_2)`. ∎

At `c = ±0.5e_1`, `R_2 = sqrt(1.25)`, the limit is `28.10`; this is H5/E4's prediction `4 s_{n/2} R_2` with
`s_m -> 2π`.

## 3. Gap profiles (what replaces the largest gap in general)

**Theorem C' (profiles).** Let `c_1 ≠ c_2 ∈ B` be fixed, `Φ_n = Φ(c_1, c_2; D_{n,1}, D_{n,2})`, `g_1, g_2 : R/πZ -> (0, ∞)` continuous, `s_n -> 0`, and windows `w_n -> 0` with
`s_n = o(w_n)`. Suppose, uniformly in `ψ`: every gap of `D_{n,j}` meeting `[ψ - w_n, ψ + w_n]` has length
`<= s_n(g_j(ψ) + o(1))`, and some gap inside that window has length `>= s_n(g_j(ψ) - o(1))`. Then

    Φ_n / s_n -> F* := max_{x ∈ B} min_j |x - c_j| g_j(dir(x - c_j)) / 2.

*Proof.* Upper: the gap containing `dir(x-c_j)` meets the window, so `ph_j(x) <= s_n(g_j + o(1))/2`; drop `ℓ_12`; use
`sin u <= u`. Lower: `F(x) := min_j |x-c_j| g_j(dir(x-c_j))/2` is continuous on `B` (it tends to 0 at `c_j`), so a near
maximiser can be taken in `B° \ ℓ_12`, with some `μ(x) > 0` and margin `1 - |x| > 0`. The midpoint `ψ'_j` of a long gap
in the window of `ψ_j = dir(x - c_j)` is within `h := w_n + O(s_n) -> 0` of `ψ_j` and has phase `>= s_n(g_j(ψ_j) - o(1))/2`.
Lemma L moves `x` to `x'` with `dir(x'-c_j) = ψ'_j` at relative cost `e^{-4h/μ} -> 1`; the `ℓ_12` term at `x'` is
`>= |x'-c_1|μ/2`, far above `s_n`. ∎

(Referee notes: the limit profile is called `F*`; the term is `0` at `x = c_j`; `h` in Lemma L is at most
`2(w_n + O(s_n))`, harmless; `s_n = o(w_n)` only makes the two hypotheses compatible.) C' generalises C2 with a
fixed ratio `a_1/a_2` (C2 also allows the ratio to vary). With Lemma R and `r = o(s_n)` (so `|rho - Φ_n| = o(s_n)`), C'
shows the right general form of H5: **`rho ≈ max_x min_j |x - c_j| × (local half-gap of cluster j in direction x - c_j)`**,
not the global largest gap.

*Shaping (F3; formula PROVED given C', numbers FLOATING POINT).* With budgets `∫_0^π dψ/g_j = B_j` (the number of
directions is `≈ B_j/s_n`), let `A_j = {x ∈ B : |x - c_j| g_j(dir(x-c_j)) <= 2F*}` (so `A_1 ∪ A_2 = B`) and
`ℓ_j(ψ) = sup{|x - c_j| : x ∈ A_j, dir(x - c_j) = ψ}`. Then `g_j <= 2F*/ℓ_j`, so `F* >= max_j ∫_0^π ℓ_j / (2B_j)`;
conversely, for any cover `(A_1, A_2)` with `ℓ_j` continuous and positive, `g_j = 2V/ℓ_j` achieves `F* <= V`. Hence the
best profile value is `min over covers of max_j ∫ℓ_j/(2B_j)`, whereas with equal budgets `B_1 = B_2 = B` the uniform profile `g ≡ π/B` gives `π R_2/(2B)`.
At `±0.5e_1` with the Voronoi cover (`A_1 = B ∩ {x_1 <= 0}`), `∫_0^π ℓ_1 = 2.3614` vs `π R_2 = 3.5124`: shaped
profiles are at most `0.6723 ×` uniform (and, by `area(A_j) <= ∫ ℓ_j^2 <= 1.5 ∫ ℓ_j`, at least `0.30 ×`). Numerically
(E-profile) `Φ` for the shaped sets matches `V*` to 4 digits. **Caveat:** these are direction sets, not point sets.
Uniform profiles with `≍ m^2/4` directions are realised by additive clusters (O2); whether a cluster of `m` points can
have `≍ m^2` spanned directions with a prescribed non-uniform profile is open (parabola points with additive abscissae
give slope-uniform profiles `g ∝ cos^2 ψ` plus a vertical gap; hyperbola points with geometric abscissae give
log-slope-uniform ones; I have not analysed these). If realisable, the cluster-class constant is below the H5/E4
uniform prediction by a constant factor (CONJECTURE: by about the shaping ratio), but the `k^2 R_k`-type scaling is
untouched.

## 4. Unconditional bounds (any direction sets)

**Proposition E (circle bound).** Let `P = P_1 ⊔ … ⊔ P_k ⊂ B` (`k >= 2`), `P_j ⊂ D(c_j, r)`, `|c_j| < 1`, centres pairwise
`>= d > 2r` apart, `ρ = rho(P)`, `L_j` the number of lines spanned by `P_j` (`<= C(n_j,2)`), `δ_{jl}` the distance from
`0` to the line `c_j c_l`, `τ = r(1 + 4/(d-2r))`, and assume `|c_j| + r + ρ < 1`, `δ_{jl} + ρ + τ < 1`. Then

    2π <= 4ρ [sum_j L_j / sqrt(1 - (|c_j| + r + ρ)^2)] + sum_{j<l} 4(ρ + τ) / sqrt(1 - (δ_{jl} + ρ + τ)^2).

*Proof.* Every point of `S^1` is within `ρ` of a spanned line. For a line `L` at distance `δ` from `0`, the set
`S^1 ∩ {dist(·, L) <= ρ}` consists of the `e(s)` with `cos(s - s_L) ∈ [δ - ρ, δ + ρ]`: two arcs, each of length
`arccos(δ-ρ) - arccos(δ+ρ) <= 2ρ / sqrt(1 - (δ+ρ)^2)` (mean value theorem: the difference is `2ρ/sqrt(1-ξ^2)` with
`|ξ| < δ + ρ` as `δ >= 0`, and `δ - ρ > -1`; the bound increases with `δ`). A line spanned by `P_j` has `δ <= |c_j| + r`. A line through
`p ∈ P_j`, `q ∈ P_l` satisfies, on `B`, `dist(x, ℓ_{jl}) <= dist(x, pq) + τ` (second half of the proof of R, which uses only `|q - p| >= d - 2r`), so all those lines together
cover at most `S^1 ∩ {dist(·, ℓ_{jl}) <= ρ + τ}`. Add arclengths. ∎

**Corollary E'.** For fixed `k`, fixed distinct centres in the open disc (or uniformly: `|c_j| <= 1 - η`, pairwise
distances `>= d_0 > 0`), `n -> ∞`, `r_n -> 0` (any rate) and `f_j = n_j/n`:
`n^2 rho(P_n) >= (π - o(1)) / sum_j (f_j^2/κ_j)`, `κ_j = sqrt(1 - |c_j|^2)`. (If `rho_n` does not tend to 0 the claim
is trivial along a subsequence with `liminf rho_n > 0`; otherwise divide E by `n^2`, using `L_j <= n_j^2/2`.) Compared with P2 (`2/sum f_j^2`) this is better by the
factor `(π/2) κ` when all `|c_j| = |c|`, i.e. whenever `|c| < sqrt(1 - 4/π^2) ≈ 0.771`. For a single cluster (E with `k = 1`; the proof works verbatim) it is
P4's bound `π sqrt(1 - |c|^2)` again, and for lines through the centre it is the first-order form of the central-pencil
bound `sin(π/(2K))` quoted in the paper's introduction (`main_short.tex`, around line 83). Whether this boundary-arc
argument is in the literature: `TODO verify ref`.
(Later comparison, `../circle_bound/NOTES.md`: E is the `d = 2` case of the paper's `prop:nearcentral` +
`cor:barrier(b)` (the arc count and its mean-value step); the only new ingredient is E''s cross-line step for clusters.)

**Direction version.** Assume `|c_j| + Φ < 1` and `δ_12 + Φ < 1`, and put `κ_12 = sqrt(1 - δ_12^2)`. Applied to the
idealised family of R (each pencil line has `δ <= |c_j|`), the same argument
gives `2π <= 4Φ sum_j N_j/sqrt(1 - (|c_j|+Φ)^2) + 4Φ/sqrt(1 - (δ_12 + Φ)^2)`, so
`Φ >= (π/2 - o(1)) / (sum_j N_j/κ_j + 1/κ_12)`, and `rho >= Φ - τ` (the `o(1)` is as `Φ -> 0`; if `Φ` does not tend to `0` the bound is trivial). When the clusters have few directions
(`N_j = o(n_j^2)`, e.g. tiny rings: `N_j = n_j`) this beats P2 by a factor `≍ n^2/(N_1 + N_2 + 1) -> ∞`, as long as
`r = o(1/N)`. It does **not** see non-cooperation: at `±0.5e_1` with equal halves E' gives `5.44`, while C3 gives
`n^2 rho >= 4πR_2 - o(1) = 14.05 - o(1)` for direction sets that are *fine in the sense of C2/C3*, and C4 gives `28.10`
(additive). (Referee: the bound `14.05` is NOT valid for arbitrary direction sets: Voronoi-shaped direction sets give
`n^2 Φ ≈ 10.2–10.45` for `n_j = 10, 12`, heuristic limit `9.45` (FLOATING POINT), consistent with F3's shaping ratio
`0.672 × 14.05 ≈ 9.44`. Whether such direction sets are spanned by actual point clusters is the open question of F3.) Constants for other geometries: `log_circle.txt`
(near the boundary, `|c| = 0.85`, `k = 2`, equal halves, E' gives only 3.31 < 4).

Why no unconditional version of C2 is possible: F1 below. What one *can* hope for unconditionally is
`Φ >= c(c_1,c_2) max_x min_j |x-c_j| π/(2N_j)` ("average gap" in place of largest gap); E proves this with the weaker
`R_2`-free constant. A sweep argument (fix a deep direction `φ_1` of cluster 1 at angle `>= ψ_0` from `ℓ_12`; along that
line the directions seen from `c_2` sweep an interval of length `β`, which contains a direction at distance
`>= β/(2(N_2+1))` from `D_2`) gives another unconditional bound with explicit but poor constants; I did not pursue it.

## 5. What fails

**F1 (parallel largest gaps; PROVED, refereed: accept, side claims fixed).** Let `c_{1,2} = (∓s, 0)`, `0 < s < 1`, `V_w = (π/2 - w, π/2 + w)` with
`tan w < s`, and let every direction outside `V_w` be within `ε` of `D_j` (`j = 1,2`). Then `Φ <= 2 sin ε`.
*Proof.* Let `x ∈ B`. If `dir(x - c_j) ∉ V_w` for some `j`, then `ph_j(x) <= ε` and `F(x) <= 2 sin ε`. Otherwise
`|x_1 + s| < |x_2| tan w <= tan w` and `|x_1 - s| < tan w`, so `2s < 2 tan w`: impossible. ∎
If moreover `D_j ∩ V_{w'} = ∅`, then `G_j >= 2w'` and `Ψ >= sqrt(1 + s^2) sin w'` (at `x = (0, ±1)`; referee fix). *Realisation by points:* the parabola
cluster `c_j + r(u, b u^2)/(1+b)`, `u = t/M`, `t = -M..M`, has chord slopes `b(t + t')/M` — every multiple of `b/M` with
`|slope| <= b(2M-1)/M` and nothing steeper than `2b`. With `b = 2`, `s = 1/2`, `M >= 2`: `w = arctan(1/(4 - 2/M)) <= arctan(1/3)`
satisfies `tan w < 1/2`, `ε <= 1/M`, `w' = arctan(1/4)`. So `rho <= 2 sin(1/M) + r` (each chord is within `r` of the parallel through its centre), which tends to `0` if
`r = r_M -> 0`, while `Ψ >= sqrt(5/68) ≈ 0.2712` (referee fix).
Measured (FLOATING POINT, `log_parallel.txt`, `r = 1e-9`): `rho/Ψ = 0.643, 0.388, 0.217, 0.114` for `M = 4, 8, 16, 32`
(`n = 18 … 130`), `n rho ≈ 4`. Mechanism: each cluster covers the other's gap ("complementary gaps cooperate"). This
configuration has `n^2 rho -> ∞` (only `≍ n` directions; measured, and provable by a strip-area argument giving
`rho >= c/M - O(r)` when `r_M = o(1/M)`, not written out), so it does not contradict H5 in the bounded regime; but it
shows that any rigorous version needs a hypothesis like fineness, or the profile form C'.

**F2 (random direction sets; EVIDENCE, FLOATING POINT, `log_random.txt`).** `D_j` = `N` i.i.d. uniform directions,
`±0.5e_1`: `Φ/Ψ` = 0.53–0.66 (`N = 50`), 0.65–0.74 (100), 0.69–0.77 (200), 0.63–0.75 (400), 0.57–0.62 (800),
0.60–0.83 (1600). The 0.9-deep directions are very sparse (`h_{0.9} ≈ (0.3–0.5)π` at `N = 1600`). HEURISTIC: gaps
`>= λG` number about `N^{1-λ}`, so `h_λ -> 0` for every `λ < 1` but only like `N^{-(1-λ)}`; C2's variant gives
`liminf Φ/Ψ >= λ` for each `λ < 1`, hence `Φ/Ψ -> 1` in probability, but extremely slowly.

**F3 (shaping)**: Section 3. **Other limitations.** (a) `r` must be `o(Φ)` (Section 1). (b) `k >= 3`: no product
structure; C1's two-dimensional freedom is used up by two pencils, so the third phase at the crossing grid would need
an equidistribution argument (H5's "independent phases"). (c) `η` in C2 is not explicit. (d) Crossings outside `B` are
not an issue in C2 (Lemma N picks near-maximisers with a margin inside `B` and off `ℓ_12`), but near `ℓ_12`, near the
centres and near `S^1` the crossing grid degenerates (`μ -> 0`), which is why only near-maximisers with `μ >= μ_0` are
used; the finite-`N` loss `1 - Φ/Ψ` is `≈ (0.6–1.0) G` for the additive clusters.

## 6. Numerics (EVIDENCE, FLOATING POINT)

`Φ` is computed by `phi.py` (branch and bound of `../near_pencil/rho_bb.py` on the explicit lines `Λ_1 ∪ Λ_2 ∪ {ℓ_12}`;
the printed value `L` is attained at a point of `B` and `Φ <= (1+tol)L`, up to rounding). `Ψ` by maximising over `S^1`
and the Apollonius curve.

*Additive clusters at `±0.5e_1` (`log_additive.txt`, tol 1e-3).*

| m (n = 2m) | N | `n^2 Φ` | `n^2 rho_bb(points)`, `r = 1e-9` | `n^2 Ψ` | `Φ/Ψ` |
|---|---|---|---|---|---|
| 8 | 20 | 21.333 | 21.333 | 22.456 | 0.950 |
| 16 | 72 | 23.922 | 23.922 | 24.975 | 0.958 |
| 32 | 272 | 26.210 | 26.210 | 26.446 | 0.991 |
| 64 | 1056 | 27.197 | – | 27.248 | 0.998 |
| 128 | 4160 | 27.656 | – | 27.667 | 0.9996 |
| ∞ | | 28.099 = `8πR_2` | | 28.099 | 1 |

(E4 of `../near_pencil` measured 26.10 at `n = 64` with tol 1%; the exact-direction functional gives 26.21.)

*Equally spaced, random rotations, `N_1 = N`, `N_2 = 2N+1` (`log_rotations.txt`, tol 2e-3).* `Φ/Ψ` at `N = 25 → 400`:
`±0.5e_1`: 0.975 → 0.999; close centres `±0.1e_1`: 0.9996 → 1.000; near boundary `±0.85e_1`: 0.983 → 0.997;
`(0,0),(0.6,0.3)`: 0.997 → 1.000; centre on `S^1`, `(1,0),(-0.3,0.2)`: 0.994 → 0.999. The maximiser of `Φ` converges to
that of `Ψ` (up to the symmetry `y ↦ -y` where present).

*Profiles (`log_profile.txt`).* (a) C' check: `g_1 = 1 + 0.6cos 2ψ`, `g_2 = 1 - 0.6 cos 2ψ`: `Φ/F* = 0.986, 0.994, 0.997`
(`N = 100, 400, 1600`); `g_1 = g_2 = 1 + 0.6 sin 2ψ`: `0.9994, 0.9998, 0.9999`. (b) Voronoi-shaped vs uniform, `N` each:
`N Φ = 1.1804, 1.1807, 1.1807` (prediction `1.1807`) vs uniform `1.7507, 1.7534, 1.7534` (prediction `1.7562`):
ratio `0.674`.

*Circle-bound constants (`log_circle.txt`):* equal halves, E vs P2 (=4) vs `4πR_2` (C3, any fine sets) vs `8πR_2` (C4):
`±0.5e_1`: 5.44 / 4 / 14.05 / 28.10; `±0.1e_1`: 6.25 / 4 / 12.63 / 25.26; `±0.85e_1`: 3.31 / 4 / 16.49 / 32.99.

## 7. Suggested next steps (none started)

1. Referee R, L, C1, N, C2, 2D, C3, C4, C', E, F1 (short, self-contained proofs). C2's proof is the core: Lemma L +
   product structure + Lemma N.
2. Realisability of shaped direction profiles by point clusters with `≍ m^2` spanned directions (parabola/hyperbola
   variants of the additive construction, or unions of sub-clusters). This decides whether the two-cluster constant is
   `8πR_2`-like (uniform, H5/E4) or smaller (F3 suggests up to `0.67×` at `±0.5e_1`).
3. Solve the cover problem `min_{A_1 ∪ A_2 = B} max_j ∫ ℓ_j` (Section 3) for general centres; it is the profile analogue
   of `R_2`, and together with step 2 would give the true two-cluster constant.
4. `k = 3` for uniform pencils: equidistribution of the third phase on the crossing grid of the first two (a Weyl-type
   statement for directions `π j/N_1`, `π j'/N_2` seen from a third point), to make H5's `k^2 R_k` rigorous for fixed `k`.
5. Use Proposition E beyond clusters: for any `P ⊂ D(0, s)` it gives `n^2 rho >= π sqrt(1 - s^2)(1 - o(1))`; check
   whether this is already in the paper and whether it helps in the concentrated regime of Main Theorem (a).

## 8. Files and commands

All in `experiments/two_clusters/`, run from that folder with `python3 -I` (Python 3.13.18, NumPy 2.5.3; Linux, 4
cores; commit `c4013d7` plus uncommitted edits elsewhere). Everything is FLOATING POINT; nothing is a certificate.

- `phi.py` — `Φ` (lines B&B, reusing `../near_pencil/rho_bb.py` read-only), `Ψ`, `R_2`, phases, `h_λ`. Self-test
  `python3 -I phi.py`: `R_2(±0.5e_1) = sqrt(1.25)`, `h_λ` formula, and `Φ` vs `rho_bb` on actual points (`m = 8, 16`).
- `run_two.py EXP` — `additive` (`log_additive.txt`), `rotations` (`log_rotations.txt`, rng seed 7), `random`
  (`log_random.txt`, rng seed 11), `parallel` (`log_parallel.txt`), `profile` (`log_profile.txt`), `circle`
  (`log_circle.txt`). Runtimes: `additive` about 6 min (5 min of it for m = 128), the others 15 s to a few minutes each.
