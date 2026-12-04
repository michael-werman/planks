# Shaped direction profiles: can tiny point clusters realise them?

Started 2026-12-04 (research subagent session), on question F3 of `../two_clusters/NOTES.md` (Section 3, "Shaping").
Repository commit `0fd60f3` (plus uncommitted edits elsewhere that this session did not touch); nothing outside this
folder was edited. Nothing here is refereed and nothing is a certificate.

Status labels: **PROVED (unrefereed)** = complete proof written below, not checked by the `referee` agent (it must be
before the result is called correct); **HEURISTIC**; **CONJECTURE**; **EVIDENCE (FLOATING POINT)** (or exact-integer
checks where said). No literature is cited from memory; places where a reference is needed say `TODO verify ref`.
Results used from `../two_clusters/NOTES.md`: Lemma R, Lemma U, Theorem C' and the shaping paragraph F3; from
`../near_pencil/NOTES.md`: the circle formula of O2 (chord direction `-(θ+θ')`).

## 0. Summary

Setting as in `../two_clusters/NOTES.md`: two clusters of `m = n/2` points in discs `D(c_j, r)`, `r = o(n^{-2})`,
fixed centres, here mostly `c = ∓0.5 e_1`. *Normalised profile* of a cluster: `γ(ψ) = m^2 × (largest gap of its
direction set near ψ)`; *budget* `β = ∫_0^π dψ/γ` (≈ number of directions `/ m^2`; `β <= 1/2` always, `β = 1/4` for
the additive clusters of O2). For profiles in the sense of C', `n^2 rho -> 2T`, `T = max_x min_j |x-c_j| γ_j(dir(x-c_j))`.
Cover form (F3): with budget `β` for both clusters, the best value is `2J/β`, `J = min over covers B = A_1 ∪ A_2 of
max_j ∫_0^π ℓ_j` (`ℓ_j` = reach of `A_j` from `c_j` along the line of direction `ψ`).

| # | Statement | Status |
|---|---|---|
| M | affine images of the additive cluster realise exactly the "Möbius" profiles `γ = 4π(λ cos^2 + λ^{-1} sin^2)(ψ-ψ_0)` at budget 1/4; non-affine projective images break the equal spacing (only their derivative matters for tiny clusters) | PROVED (refereed: accept), elementary; projective part EVIDENCE |
| A, S | **shaping is free at the additive budget:** for every continuous `γ > 0` on `R/πZ` with `∫_0^π dψ/γ = 1/4` there are `m`-point sets on a circle (any radius, any centre) all of whose direction gaps near `ψ` are `<= (1+o(1)) γ(ψ)/m^2`, uniformly in `ψ` (anchored multi-step sets) | PROVED (refereed: accept with fixes; large `m`) |
| T | two clusters: for every closed cover `B = A_1 ∪ A_2`, `limsup n^2 rho <= 8 max_j ∫ ℓ_j`; at `±0.5e_1` with the Voronoi cover: `limsup n^2 rho <= 8[ln(2+√5) + 1 - 2/√5 + ∫_{arctan 2}^{π/2} sqrt(3+cos^2ψ) dψ] = 18.8909` (vs C4's `8πR_2 = 28.0993` for additive clusters: factor `0.6723`) | PROVED (refereed: accept with fixes; centres in the open disc); the integral is evaluated in FLOATING POINT |
| T' | better covers than Voronoi exist but gain little: best found `max_j ∫ℓ_j = 2.3570` (asymmetric), i.e. `18.856` | EVIDENCE (FLOATING POINT, grid) |
| MÖ | simplest explicit improvement of C4: the image of the additive cluster under `(x,y) -> (0.56x, y)` (and its mirror image): `n^2 rho -> 22.62` | PROVED (unrefereed) via C'; constant FLOATING POINT |
| P | parabola / one-branch hyperbola clusters (conic groups `R`, `R^*`): profiles with macroscopic holes; best parabola value `37.97`, one-branch hyperbola unbounded at `±0.5e_1` | EVIDENCE (FLOATING POINT), formulas elementary |
| LB | for profile-regular clusters (C' hypotheses), `n^2 rho -> 2T >= 4J` (counting `N <= C(m,2)`), so the shaped value is between `4J*` and `8J*` (`≈ 9.43–9.45` and `18.86–18.89` at `±0.5e_1` if `J* ∈ [2.357, 2.3614]`, CONJECTURE); no arc-wise obstruction beyond counting | PROVED (unrefereed) given C' (it is F3's inequality with `β <= 1/2`); numbers EVIDENCE |
| β | uniform budget beyond 1/4: restricted modular 2-bases with `N/m^2 ≈ 0.33–0.37` exist for `m <= 28` (exact integer check); asymptotic constant open (note added by the main session: the paper's Lemma B-seed with Prop. B-blowup gives uniform restricted 2-bases with `N/m^2 -> sigma_2 >= 7/18`, so the *uniform* budget `7/18` is available); whether shaping is also free at budgets `> 1/4` is open | EVIDENCE (small m) / OPEN |
| X | finite-`m` numerics: anchored(+affine) sets give `n^2 Φ = 24.8, 22.6, 22.0, 21.2` for `m = 16, 32, 64, 128` (limit `<= 18.89`, slow `1 + O(m^{-1/2})` convergence); Möbius images `19.9, 21.1, 21.9, 22.25` (limit 22.62, from below); additive `23.9, 26.2, 27.2, 27.65` (limit 28.10); `rho_bb` of the actual points equals `Φ` (`m <= 24`) | EVIDENCE (FLOATING POINT) |

**Answer to F3.** Yes: the shaped two-cluster constant *at the budget of the additive clusters* is achieved by explicit
point sets (Theorem S + Corollary T), so for two clusters at `±0.5e_1` the additive value `28.10` is not optimal and
`limsup n^2 rho <= 18.891` (Voronoi shaping; numerically `<= 18.86` with better covers). The shaping ratio `0.672` is
realised exactly in the limit; the price is slow convergence (`n^2 Φ = 21.2` at `n = 256`). What remains open is the
*budget*: profile-regular clusters with any profile satisfy `n^2 rho >= 4J - o(1) ≈ 9.43` (only `N <= C(m,2)` is
used), and the truth is `2J/β*` where `β* ∈ [1/4, 1/2]` is the best budget at which shaped profiles can be realised;
small-`m` searches suggest that even uniform profiles can beat `1/4` (Section 5). C3's `4πR_2 = 14.05` does not apply
to the shaped clusters (they are not fine in C3's sense: their local gaps vary by the factor `max ℓ/min ℓ = 2.24`); a
point-set value below 14.05 would need shaped profiles at a budget `> 2J/14.05 ≈ 0.336` (OPEN).

## 1. Normalisation and the cover form

For a cluster `P_j` of `m_j` points let `G_j(ψ)` be the length of the gap of its direction set `D_j` that contains
`ψ` (0 if `ψ ∈ D_j`). Then (`../two_clusters/NOTES.md`, Lemma R and the upper half of C') for every `x ∈ B`

    dist(x, spanned lines) <= min_j |x - c_j| sin(G_j(dir(x-c_j))/2) + τ,     τ = r(1 + 4/(d - 2r)).      (1.1)

So an upper bound `G_j(ψ) <= (1+o(1)) γ_j(ψ)/m_j^2`, uniform in `ψ`, gives
`n^2 rho <= (n^2/(2m^2)) max_x min_j |x-c_j| γ_j + o(1) = 2T + o(1)` for `m_j = n/2`, `r = o(n^{-2})`. C' adds the
matching lower bound when the gaps in every small window are comparable (a long one in each window).

*Cover form.* Given a closed cover `B = A_1 ∪ A_2` with reach functions
`ℓ_j(ψ) = max{|x - c_j| : x ∈ A_j, x = c_j or dir(x - c_j) = ψ}` (with `max ∅ = 0`; upper semicontinuous), the profiles
`γ_j = T/ℓ_j` give `min_j |x - c_j|γ_j <= T` on `B` and budget `∫ℓ_j/T`. With budget `β` for both clusters:
`T = max_j ∫ℓ_j / β`, value `2T = 2 max_j ∫ ℓ_j/β`. (F3 of `../two_clusters/NOTES.md` states this with
`g = γ/m^2`-type normalisation; there `B_j` is the budget.) Conversely, for any profiles, the sets
`A_j = {|x - c_j| γ_j <= T}` cover `B` and `γ_j <= T/ℓ_j`, so `β_j >= ∫ℓ_j / T` (Section 5).

## 2. Circle clusters, affine images, projective images

*Circle model* (`../near_pencil/NOTES.md`, O2). For `Θ ⊂ R/πZ` with `m` distinct elements put
`Q(Θ, r, c) = {c + r sin θ e^{-iθ} : θ ∈ Θ}` (complex notation). `r sin θ e^{-iθ}` is `π`-periodic in `θ` and equals
`-ir/2 + (r/2) e^{i(π/2 - 2θ)}`, so the points are distinct, lie on the circle of radius `r/2` about `c - ir/2`
(inside `D(c, r)`), and the chord through the points with parameters `θ ≠ θ'` has direction `-(θ + θ') (mod π)`.
Hence

    D(Q(Θ, r, c)) = -(Θ ∔ Θ),     Θ ∔ Θ := {θ + θ' : θ ≠ θ' ∈ Θ} ⊂ R/πZ.                                  (2.1)

The direction profile of a circle cluster is the (reflected) gap profile of a restricted sumset on the circle group.

**Proposition M (affine images; PROVED (refereed 2026-12-04: accept with cosmetic fixes, applied)).** Let `L ∈ GL_2(R)` and `P` any finite set. The spanned
directions of `L(P)` are `μ_L(D(P))`, where `μ_L : R/πZ -> R/πZ` sends the direction of `v` to that of `Lv` (a real
Möbius map of the projective line). If `L = diag(1, λ)` (`λ > 0`), `tan μ(ψ) = λ tan ψ` and
`μ'(ψ) = λ cos^2 μ(ψ) + λ^{-1} sin^2 μ(ψ)`. So the affine image of the additive cluster (directions `πk/N`) has
consecutive gaps `(π/N) μ'(ξ)` (`ξ` in the preimage gap), i.e. (with `N = (1+o(1)) m^2/4` for the additive cluster) the normalised profile
`γ(ψ) = 4π (λ cos^2(ψ - ψ_0) + λ^{-1} sin^2(ψ - ψ_0)) (1 + o(1))` after a rotation, with budget exactly that of the
additive cluster (`N` is unchanged; `∫_0^π dψ/(λ cos^2 + λ^{-1} sin^2) = π`). Affine images of a cluster in `D(c, r)`
lie in `D(Lc, ||L|| r)`, so tiny clusters stay tiny.

*Proof.* `L` maps lines to lines and parallel lines to parallel lines; `μ_L` is induced by the linear action on
directions. For the derivative, `ψ' = arctan(λ tan ψ)` gives `dψ'/dψ = λ/(cos^2ψ + λ^2 sin^2ψ)`, and with
`tan ψ' = λ tan ψ` one checks `1/(cos^2ψ + λ^2 sin^2ψ) = cos^2ψ' + λ^{-2} sin^2ψ'`. All gaps of `D(L(P))` in a window
of length `w -> 0` around `ψ'` are `(π/N)(μ'(ψ') + O(w))`, so C' applies with `g = μ' ∘ μ^{-1}`, i.e. `g(ψ') = λ cos^2 ψ' + λ^{-1} sin^2 ψ'` as a function of the image direction
(continuous, positive; the error is `O(w + 1/N)`, and windows need `w_n N -> ∞`; referee fixes). ∎

So the affine family gives a 2-parameter family (`λ`, `ψ_0`) of exactly realisable profiles at budget 1/4 — the
push-forwards of the uniform measure under Möbius maps. Best mirror-symmetric pair at `±0.5e_1`
(`cover.py mobius`, FLOATING POINT grid search): `λ = 0.56`, `ψ_0 = π/2` (cluster at `-0.5e_1` densest in the
vertical direction; the map is `(x, y) -> (0.56 x, y)`), `n^2 rho -> 2T = 22.62`, i.e. `0.805 ×` the additive value.

*Projective images (EVIDENCE, `projective.py`).* A projective map `T` sends lines to lines but sends parallel chords to
chords through a common point of `T(L_∞)`. For a cluster of size `r` and a fixed `T`, the chord directions of `T(P)`
differ from those of `dT_c(P)` (an affine image) by `O(r)` (HEURISTIC, first-order Taylor expansion), which is
`o(n^{-2})` in the regime `r = o(n^{-2})` anyway: in the tiny-cluster limit projective maps give nothing beyond
Proposition M. If instead the perspective is comparable to the cluster size, the "all residues are sums" structure is
destroyed: the directions with two representations split into two, so all `C(m,2)` directions become distinct, but
the gaps become irregular and the largest gap *grows*: for `T(p) = p/(1 + κ p_x)` on the additive cluster (circle of
radius 1/2): largest gap `× N/π` = `1.03, 1.29, 2.90` (`m = 32`, `κ = 0.01, 0.1, 0.3`) and
`1.03, 1.83, 5.12` (`m = 64`); windowed (max gap / mean gap) medians `1.4–2.8`. (In conic terms: for points on a conic
the pairs with a common chord direction are the pairs with a common sum for the group law on the conic whose "line at
infinity" is `T^{-1}(L_∞)`; a non-affine `T` changes that group law by a non-linear reparametrisation, which does not
preserve the additive basis structure.)

*Conic groups.* Points on a parabola `(u, u^2)` (chord slope `u + u'`; group `R`) and on a hyperbola `(t, 1/t)` (chord
slope `-1/(tt')`; group `R^*`) give `D = σ(A ∔ A)` with `σ = arctan` resp. `σ(v) = -arctan(1/v)`. With an additive
(two-AP) set of parameters the slopes are an AP in `[-S, S]` (parabola) or a geometric progression (hyperbola), giving
profiles `γ ∝ cos^2(ψ - ψ_0)` (parabola) resp. `∝ |sin 2(ψ - ψ_0)|` (hyperbola) on an arc, with a **macroscopic hole**
outside the arc (the group is not compact; the hole cannot be closed at bounded cost: closing it at scale `1/m^2` needs
`S ≍ m` slopes beyond `1`, which puts all but a vanishing fraction of the directions near the hole). At budget 1/4
the best mirror-symmetric pair at `±0.5e_1` (`cover.py families`, FLOATING POINT): parabola `S = 2.0`, hole around the
vertical: `n^2 rho -> 37.97` (worse than additive); one-branch hyperbola: the two 90° holes always meet inside `B`
(unbounded). Holes are costly here; F1 of `../two_clusters/NOTES.md` is the regime where holes cooperate.

## 3. Construction S: anchored multi-step sets

**Lemma A (anchored sets; PROVED (refereed 2026-12-04: accept, cosmetic fixes applied)).** Let `K >= 2`, `L = π/K`, `0 < δ_k <= Δ < L/2`
(`k = 0, …, K-1`), `c = ⌈L/Δ⌉ + 1`, `b_k = ⌈Δ/δ_k⌉`, `η ∈ R`, and

    C = {η + jΔ : 0 <= j < c},   F_k = {kL - η + iδ_k : 0 <= i < b_k},   Θ = C ∪ F_0 ∪ … ∪ F_{K-1}   (mod π).

(a) For all `η` outside a finite subset of `R/πZ`, the `M := c + Σ_k b_k` listed elements are distinct mod `π`.
(b) If they are distinct, then every gap of `Θ ∔ Θ` (open arc of `R/πZ` between consecutive elements) that meets the
open arc `(kL, (k+1)L)` has length `<= δ_k`.
(c) `M <= L/Δ + Δ Σ_k δ_k^{-1} + K + 2`; with `Δ = (L / Σ_k δ_k^{-1})^{1/2}`, `M <= 2 (L Σ_k δ_k^{-1})^{1/2} + K + 2`
(substitution; AM–GM only shows this `Δ` is optimal; that this `Δ` satisfies `δ_k <= Δ < L/2` is checked in Theorem S).

*Proof.* (a) `C ⊂ η + [0, cΔ)` and `cΔ < L + 2Δ < 2L <= π`, so the elements of `C` are distinct; `F_k ⊂ kL - η + [0,
b_kδ_k)` with `b_kδ_k < Δ + δ_k <= 2Δ < L <= π`, so the elements of each `F_k` are distinct and the `F_k` lie in the
pairwise disjoint arcs `kL - η + [0, L)`. (`b_kδ_k <= 2Δ < L`). An element of `C` equals one of `F_k` iff `2η ≡ kL + iδ_k - jΔ (mod π)`, which excludes
finitely many values of `2η`, hence finitely many `η` mod `π`.
(b) `C ∩ F_k = ∅`, so `C + F_k ⊂ Θ ∔ Θ`, and `C + F_k = kL + Σ_k` with `Σ_k = {jΔ + iδ_k : j < c, i < b_k} ⊂ R`.
In `R`, consecutive elements of `Σ_k` differ by at most `δ_k`: inside the block `j` the step is `δ_k`; the block ends at
`jΔ + (b_k - 1)δ_k >= jΔ + Δ - δ_k`, within `δ_k` of the next block's first element `(j+1)Δ` (blocks may overlap; the
union of sets with internal gaps `<= δ_k`, each starting within `δ_k` after the previous one's end or before it,
again has gaps `<= δ_k`). Its least element is `0` and its largest is `(c-1)Δ + (b_k - 1)δ_k >= cΔ - δ_k >= L + Δ - δ_k
>= L`. So the points `kL + Σ_k` (taken in `R`, then mod `π`) have gaps `<= δ_k` along the arc from `kL` to
`kL + max Σ_k ⊇ [kL, (k+1)L]` (if `max Σ_k >= π` the arc wraps; the conclusion is the same). A gap `γ` of the full
sumset meeting `(kL, (k+1)L)` contains no point of `kL + Σ_k` and a point of that arc, so it lies inside one of its
gaps: `|γ| <= δ_k`.
(c) `c <= L/Δ + 2`, `b_k <= Δ/δ_k + 1`; then AM–GM. ∎

**Theorem S (shaping is free at the additive budget; PROVED (refereed 2026-12-04: accept with fixes, applied)).** Let `h : R/πZ -> (0, ∞)` be continuous and
`B_h = ∫_0^π du/h(u)`. For all large `m` (referee fix; for small `m` take `s_m >= π/min h`) there are `Θ_m ⊂ R/πZ` with `|Θ_m| = m` and `s_m > 0` with
`m^2 s_m -> 4 B_h` such that for every `u ∈ R/πZ`, every gap of `Θ_m ∔ Θ_m` whose closure contains `u` has length
`<= s_m h(u)`. Consequently, for any `r > 0` and centre `c`, the `m`-point cluster `Q(Θ_m, r, c) ⊂ D(c, r)` has the
direction gap whose closure contains `ψ` of length at most `s_m h(-ψ)`:

    G(ψ) <= (1 + o(1)) 4 B_h h(-ψ) / m^2     uniformly in ψ.

*Proof.* Let `K = K_m -> ∞` with `K_m = o(m)` (e.g. `K ≈ m^{1/2}`), `L = π/K`, `I_k = [kL, (k+1)L]`,
`h_k = min_{I_k} h`, and `R_K = Σ_k L/h_k`; by uniform continuity of `1/h`, `R_K -> B_h`. Put
`s = 4R_K/(m - K - 2)^2`, `δ_k = s h_k`, `Δ = (L/Σ δ_k^{-1})^{1/2} = (sL/Σ_k h_k^{-1})^{1/2}`. Then `δ_k = O(m^{-2})`,
`Δ ≍ 1/(mK)`, so `δ_k <= Δ < L/2` for large `m`, and by Lemma A(c) the anchored set has
`M <= 2(R_K/s)^{1/2} + K + 2 = m` elements. Choose `η` as in Lemma A(a) and add `m - M` further elements, chosen
outside the finitely many values that would repeat an element. Extra elements only add sums, so gaps only shrink; by
Lemma A(b) every gap meeting the interior of `I_k` has length `<= δ_k = s h_k`. A gap whose closure contains `u` meets
the interior of some `I_k` with `u ∈ I_k`, so its length is `<= s h_k <= s h(u)`. Finally
`m^2 s_m = 4R_K m^2/(m - K - 2)^2 -> 4B_h`. The cluster statement is (2.1). ∎

Remarks. (1) In the direction variable: for every continuous `γ > 0` on `R/πZ` with `∫ dψ/γ = 1/4` there are
`m`-point clusters (on a circle of any radius, any centre) with `G(ψ) <= (1 + o(1)) γ(ψ)/m^2` uniformly — the same
budget as the additive clusters, for *any* profile shape (take `h(u) = γ(-u)`). (2) Mechanism: the anchors `C` are
shared by all regions; `F_k` carries both the offset `kL` of region `k` and its own step `δ_k`, so the cost is
`2(Σ_k N_k)^{1/2}` rather than `Σ_k 2N_k^{1/2}` for `K` separate additive clusters. (3) The other sums are
`C + C` (an AP of step `Δ ≫ δ_k`, about `2c` points spread over two regions), `F_k + F_l` (all inside `K` arcs of length
`< 4Δ` at the points `(k+l)L - 2η`, total measure `O(KΔ) = O(1/m)`), the overlaps of `C + F_k` past `(k+1)L` (arcs of
length `O(Δ)`), and the `O(Km)` sums involving the `O(K)` padding elements. HEURISTIC (referee: the claim that the lower half of C' holds is FALSE for some
paddings the proof allows: each padding element `p` adds the AP `p + C`, and with `K ≈ m^{1/2}` up to `K+1` padding
elements can halve the gaps in a region — exact counterexample `h ≡ 1, K = 8, m = 74`, largest gap `δ/2` instead of `δ`;
also `p + F_l` can tile `≈ 2/m` of consecutive blocks, so windows need `w ≫ 1/m`). With generic/random padding or
`K = o(m^{1/2})`, windows `w ≫ 1/m`, and the `O(K^2)` padding sums counted, the lower half of C' should hold and the
limit in Corollary T should be an equality; not proved. (Also: blocks of `Σ_k` never overlap, as `(b_k-1)δ_k < Δ`;
the wrap case `max Σ_k >= π` cannot occur; `C ∔ C` can meet three regions.)
(4) The number of distinct directions is `≈ 0.34–0.37 m^2` (exact counts in `log_check.txt`), more than `m^2/4`, but
the excess (apart from the `O(Km) = o(m^2)` padding sums, which are not confined to a small set) is concentrated in sets
of measure `O(1/m)` and does not help the largest local gaps (referee: `|Θ ∔ Θ|/m^2 = 0.32–0.37` exactly for one `h`).
(5) Exact-integer check (`anchored.py check`, angles in units `π/Q`, `Q ≈ 10^8`): for the Voronoi-shaped target and
`m = 8 … 1024`, every gap meeting region `k` is `<= δ_k` (worst ratio exactly `1.000`).

## 4. Two clusters

**Corollary T (PROVED (refereed 2026-12-04: accept with fixes, applied)).** Fix `c_1 ≠ c_2` in the open disc (referee fix: on
`S^1` the circle cluster can leave `B`) and let `A_1, A_2` be closed with `A_1 ∪ A_2 = B`. Then there
are point sets `P_n` (`P_n = Q_{n,1} ⊔ Q_{n,2}`, circle clusters of `⌊n/2⌋` and `⌈n/2⌉` points of radius `r_n = o(n^{-2})`
about `c_1, c_2`) with

    limsup n^2 rho(P_n) <= 8 max_j ∫_0^π ℓ_j(ψ) dψ,      ℓ_j the reach functions of A_j (Section 1).

*Proof.* `ℓ_j` is upper semicontinuous (as `A_j` is closed) and bounded by 2, so for `ε > 0` there are continuous
`ℓ'_j >= max(ℓ_j, ε)` with `∫ℓ'_j <= ∫ℓ_j + 2πε` (a bounded usc function is the pointwise limit of a decreasing
sequence of continuous functions; monotone convergence). Put `T = 4 max_j ∫ℓ'_j`, `γ_j = T/ℓ'_j` (continuous, positive,
`∫ dψ/γ_j <= 1/4`). Theorem S with `h(u) = γ_j(-u)` gives `m_j`-point clusters with
`G_j(ψ) <= (1+o(1)) 4 (∫ dψ/γ_j) γ_j(ψ)/m_j^2 <= (1+o(1)) γ_j(ψ)/m_j^2` uniformly. For `x ∈ B` take `j` with `x ∈ A_j`;
then `|x - c_j| <= ℓ_j(dir(x-c_j)) <= ℓ'_j(dir(x - c_j))` (trivial if `x = c_j`), and by (1.1)
`dist(x, spanned lines) <= |x-c_j| G_j/2 + τ <= (1+o(1)) T/(2m_j^2) + τ`. With `m_j = n/2 + O(1)` and `τ = O(r_n) =
o(n^{-2})` (`d = |c_1 - c_2|` fixed): `limsup n^2 rho <= 2T = 8 max_j ∫ℓ'_j <= 8 max_j ∫ℓ_j + 16πε`. Diagonalise
in `ε` (with `r_n` chosen independently of `ε`, e.g. `r_n = n^{-3}`). ∎

*Value at `±0.5e_1`, Voronoi cover* (`A_1 = B ∩ {x_1 <= 0}`). From `c_1 = (-0.5, 0)`: for `|tan ψ| <= 2` the reach is
attained on the bisector, `ℓ_1 = 0.5/|cos ψ|`; for `|tan ψ| > 2` on the unit circle along the ray with `cos > 0`,
`ℓ_1 = (|cos ψ| + (cos^2 ψ + 3)^{1/2})/2` (the opposite ray is always shorter). Hence

    ∫_0^π ℓ_1 = ln(2 + √5) + 1 - 2/√5 + ∫_{arctan 2}^{π/2} (3 + cos^2 ψ)^{1/2} dψ = 2.3613654 (FLOATING POINT quadrature),

and `limsup n^2 rho <= 8 × 2.3613654 = 18.8909`, against `8πR_2 = 28.0993` for the additive clusters (C4): ratio
`0.67229`, the F3 shaping ratio, now realised by point sets. On `A_1`, `|x - c_1|γ_1 = T` holds exactly on the bisector, on the arc of `S^1` with `-0.5 <= x_1 <= 0`, and at `(-1, 0)`
(referee fix: not on the whole boundary; e.g. ratio `0.724` at `x_1 = -0.707`, FLOATING POINT). The profile `γ_1 = T/ℓ_1` varies by the factor `max ℓ_1/min ℓ_1 = R_2/0.5 = 2.236`.

*Better covers (EVIDENCE, FLOATING POINT; `cover.py iterate`, `iterate_asym`).* Over weighted-Voronoi partitions
`A_1 = {|x - c_1| w_1(dir_1) <= |x - c_2| w_2(dir_2)}` (720 direction bins, grid of `B` with spacing `1/250` plus 12000
boundary points): the fixed-point map `w_j <- 1/ℓ_j` leaves Voronoi fixed; symmetric local search lowers
`max_j ∫ℓ_j` from `2.36137` only to `2.36090` (probably discretisation), asymmetric search to `2.35704` (`8J = 18.856`).
CONJECTURE: the optimal cover value `J*` at `±0.5e_1` lies in `[2.35, 2.3614]`; the Voronoi cover is within 0.2% of
optimal.

*Other realisable profiles at budget 1/4* (all `±0.5e_1`, mirror-symmetric pairs, limits by C'): uniform (additive,
C4) `28.10`; best Möbius (Prop. M, `λ = 0.56`) `22.62`; parabola with hole `37.97`; anchored Voronoi `<= 18.89`.

## 5. Obstructions and the budget question

*Counting is the only obstruction to shaping (PROVED (unrefereed), given C').* For a cluster satisfying C''s
hypotheses with normalised profile `γ` (`s_n` scaled to `m^{-2}`), the number of directions in a window `I` of length
`w` is `>= w/(max gap meeting I) - 1`; summing over `≍ 1/w` windows and using `s_n = o(w)`:
`N >= (1 - o(1)) m^2 ∫ dψ/γ`, and `N <= C(m,2)`, so `β = ∫ dψ/γ <= 1/2`. With the cover argument of Section 1,
`2T >= 2 max_j ∫ℓ_j / β_j >= 4J`. So for two profile-regular clusters at `±0.5e_1`, `lim n^2 rho >= 4J*`
(`≈ 9.43–9.45` if the conjectured `J*` is right; rigorous lower bounds for `J*` are poor: area gives `J* >= 0.30 πR_2`,
`../two_clusters/NOTES.md`). Theorem S shows there is no further obstruction of the kinds suggested in the question:
no lower bound on the number of directions in every arc (beyond what the budget forces), and no lower bound on largest
local gap / average local gap (Theorem S realises any continuous ratio; the additive clusters have ratio 1). Arcs can
even be left empty (holes), at the price of the cover term.

So the two-cluster constant over profile-regular clusters is `2J*/β*` with `β* ∈ [1/4, 1/2]` the largest budget at
which (shaped) profiles are realisable. Theorem S gives `β* >= 1/4`.

*Can the uniform budget beat 1/4? (EVIDENCE, exact integers; `basis_sa.c`, `log_sa.txt`).* By (2.1), circle clusters
with exactly `N` equally spaced directions are the same as restricted 2-bases of `Z_N` (`Θ = πA/N`, `A ∔ A = Z_N`).
Simulated annealing (heuristic; every reported basis re-verified from scratch) finds bases with
`N = 24, 36, 53, 69, 90, 133, 192, 246` for `m = 8, 10, 12, 14, 16, 20, 24, 28`, i.e. `N/m^2 = 0.375, 0.36, 0.368,
0.352, 0.352, 0.333, 0.333, 0.314`, against the two-AP basis `a(m - a + 1)/m^2 = 0.31, 0.30, 0.29, 0.29, 0.28, 0.275,
0.271, 0.268`. (The search loses power from `m = 32`: it only re-finds `N = 272`.) Whether `lim N/m^2 > 1/4` for such
bases is a known-type additive-basis question (modular / postage-stamp bases of order 2; `TODO verify ref` — I do not
cite constants from memory). If uniform clusters with budget `β_u > 1/4` exist, C4's `8πR_2` is not optimal even among
uniform profiles (value `2πR_2/β_u`). Whether such better bases can also be *shaped* is open: the anchored trick of
Lemma A is "bipartite" (only `C + F_k` sums are used, `N <= |C| Σ|F_k| <= m^2/4`), and beating `1/4` needs the
`C + C` / `F + F` sums too, which the construction wastes.

*2D sets.* Everything above uses circle clusters (sums). Non-circle clusters are not restricted to sums; I found no
2D mechanism beating budget 1/4 (two far-apart sub-clusters give `k^2` cross directions in a *narrow* window only; with
collinear sub-clusters the internal pairs are wasted, again `<= m^2/4`). HEURISTIC; not explored numerically.

## 6. Numerics (EVIDENCE, FLOATING POINT unless said)

*Loss factors* (`log_sigma.txt`; `σ_m` = achieved `max(step/target)` relative to the ideal budget-1/4 profile, so the
limit value of the construction at size `m` is `<= σ_m × 18.891`): anchored `σ = 1.68, 1.35, 1.25, 1.15, 1.12, 1.086,
1.063, 1.032, 1.017` for `m = 16, 32, 64, 128, 256, 512, 1024, 4096, 16384`; anchored after an affine map (the anchored
set is built for the pull-back target `γ*(μ(ψ))/μ'(ψ)` and then mapped by `(x,y) -> (λx, y)`, which flattens the target
and needs fewer regions) `σ = 1.35, 1.21, 1.17, 1.12, 1.09, 1.067, 1.049, 1.024, 1.013`. Empirically
`σ_m - 1 ≍ m^{-1/2}` (the `K + 2` overhead and the Riemann-sum loss balance at `K ≍ m^{1/2}`).

*Two-pencil values* (`log_phi.txt`, `log_phi2.txt`; `Φ` by the B&B of `../two_clusters/phi.py`, tol `2e-3`;
`n = 2m`, cluster 2 = mirror image of cluster 1):

| m | anchored `n^2Φ` | anchored+affine `n^2Φ` | Möbius `λ=0.56` | additive (C4) |
|---|---|---|---|---|
| 16 | 31.66 | 24.85 | 19.93 | 23.92 |
| 32 | 25.20 | 22.63 | 21.14 | 26.20 |
| 64 | 23.54 | 22.01 | 21.87 | 27.19 |
| 128 | 21.71 | 21.18 | 22.25 | 27.65 |
| ∞ | `<= 18.891` | `<= 18.891` | 22.62 | 28.10 |

The Möbius and additive columns increase to their limits (finite `N` has more directions than the limit profile
counts); the anchored columns decrease, slowly. Both anchored variants overtake the Möbius images between `m = 64` and
`m = 128` (`n = 256`: `21.18` vs `22.25`).

*Points vs pencils* (`log_points.txt`, `r = 1e-9`): `n^2 rho_bb(points) = n^2 Φ = 30.599, 31.664, 25.830` for the
anchored sets with `m = 8, 16, 24`; chord directions of the actual points agree with `-(θ+θ')` to `6e-15`.

## 7. Suggested next steps (none started)

1. Referee Lemma A, Theorem S, Corollary T and Proposition M (short, self-contained; they use only (2.1), Lemma R and
   the upper half of C').
2. The budget question `β*`: (a) look up the known constants for restricted 2-bases of `Z_N` / postage-stamp bases
   (`TODO verify ref`) and, if a construction with constant `> 1/4` exists, test whether a multi-region ("anchored")
   version of it exists; (b) look for 2D (non-circle) clusters with `≍ m^2` regularly spaced directions beyond the sum
   structure; (c) any upper bound `β* < 1/2` (e.g. from the structure of point sets whose chords realise few
   repeated directions) would give a lower bound better than `4J*`.
3. The cover problem (`../two_clusters` step 3): prove or refute that the Voronoi cover is optimal at symmetric centres
   (numerically it is within 0.2%); a rigorous lower bound for `J*` would turn Section 5 into a numerical theorem.
4. Faster finite-`m` constructions: the anchored sets converge like `1 + O(m^{-1/2})`; smoother "graded" anchors or a
   better choice of the affine pre-map could matter if finite-`n` values are wanted (the Möbius images are best for
   `m <= 64`).

## 8. Files and commands

All in `experiments/shaped_profiles/`, run from that folder with `python3 -I` (Python 3.13.18, NumPy 2.5.3, SciPy
1.18.1; Linux, 4 cores). Scripts set `sys.dont_write_bytecode = True` and import `../two_clusters/phi.py` and
`../near_pencil/rho_bb.py` read-only. Everything is FLOATING POINT except the integer gap checks in
`anchored.py check` and the basis verifications in `basis_sa.c`; nothing is a certificate.

- `cover.py` — profile functionals and covers. `voronoi` (Voronoi `∫ℓ_1`, values at budgets 1/4 and 1/2; <1 s),
  `mobius` (best affine profile, ~30 s), `iterate` / `iterate_asym` (cover searches, ~10 s each; writes
  `best_cover_w.npy`), `families` (parabola / hyperbola profiles, ~50 s). Logs: `log_cover.txt`, `log_families.txt`.
- `anchored.py` — Lemma A / Theorem S construction in integer units `π/Q`. `check` (exact gap checks, `log_check.txt`,
  3 s), `sigma` (`log_sigma.txt`, 1 min), `points` (`log_points.txt`, 2 s), `phi m…` and `phi2 m…` (two-pencil B&B;
  `m = 128` takes ~7–15 min per construction). Logs `log_phi.txt`, `log_phi2.txt`.
- `projective.py` — projective images of the additive cluster (`log_projective.txt`, 1 s).
- `basis_sa.c`, `run_sa.sh` — simulated annealing for restricted modular 2-bases; compile with
  `gcc -O2 -o basis_sa basis_sa.c -lm` (binary kept outside the repository), run `./run_sa.sh ./basis_sa`
  (`log_sa.txt`, ~10 min; seeds 1–3, `4·10^5 m` iterations per try).
