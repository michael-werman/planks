# Improving the second-moment bound: K·λ_d(n) ≥ 1 + 1/36 (all d ≥ 2), 1 + 1/30 (d ≥ 3)

**Status.** Complete proofs of every change relative to
`/home/user/planks/experiments/bang_second_moment/proof.md` (cited below as [P], with its numbering).
**Not yet checked by the `referee` subagent** (this agent could not run it). All numerical comparisons
used in the corollaries are checked in exact arithmetic (`constants_exact.py`, `finer_exact.py`).
The individual inequalities were also tested in **floating point** on 49 configurations
(`check_chain_float.py`: all passed).

Notation as in [P]: B = B^d, P ⊂ B finite, |P| = n > d ≥ 2, K = C(n,d), ρ = ρ(P), κ = Kρ, v attains M,
a_H, s_H, τ_H, t_g, t̄, 𝒮, a_S, s_S, t̄_S, σ² as in [P] §2. New notation:

  θ = θ(n,d) = (n−d)/(n(d−1))  (so 0 < θ < 1/(d−1)),
  f(ρ) = ρ · Σ_{j≥1, (2j−1)ρ<1} (1 − (2j−1)ρ)²,   F_ρ(a) = Σ_{j≥1} ((a − (2j−1)ρ)₊)²  (so f(ρ) = ρF_ρ(1)).

## Results

**Theorem A (goal 1: [P]'s argument, sharper Step 3).** [P]'s Steps 1–5 give K ρ − 1 ≥ f(ρ)/18, and
together with Lemma 3 below, K·λ_d(n) ≥ 1 + 1/122 for all n > d ≥ 2. (With the exact factor (2+√θ)²
of [P] Step 4 in place of 9, the same argument gives 1 + 1/109 for all n > d ≥ 2.)

**Theorem B (two-cap second moment).** If H_P ≠ ∅ and 0 < ρ < 1, then

  κ − 1/κ ≥ f(ρ)/(2 + θ).                                                            (★★)

**Corollary C.** K·λ_d(n) ≥ 1 + c with the following constants (all proved; exact checks):

| range | c (all n > d) | finer c (all n > d) | K ≥ 1000 | limit K → ∞ (closed form, value) |
|---|---|---|---|---|
| d ≥ 2 | 1/36 | 5/178 = 1/35.6 | 1/36 | κ∞ − 1 = 1/35.507… |
| d ≥ 3 | 1/30 | 5/148 = 1/29.6 | 1/30 | 1/29.508… |
| d ≥ 8 | 1/26 | 10/253 = 1/25.3 | 1/26 | 1/25.224… |
| d ≥ 11 | 1/25 | 5/124 = 1/24.8 | 1/25 | 1/24.710… |
| d → ∞ | — | — | — | 1/23.510… |

Here κ∞ = (γ + √(γ² + 4))/2 with γ = (d₀−1)/(6(2d₀−1)), the root of κ − 1/κ = 1/(6(2 + 1/(d₀−1))).
The limits are liminf over K → ∞ uniformly in d ≥ d₀ (the decimals are floating point).
For comparison with [P]'s method (same table, exact checks): 1/122 (fixed 9) or 1/109 (exact θ) for
d ≥ 2; 1/88 (d ≥ 3), 1/68 (d ≥ 8), 1/65 (d ≥ 11), all n.

**Comparison with the other method** quoted in the task (1/50 for d ≥ 11, all n; for K ≥ 1000: 1/90 for
d ≥ 3, 1/40 for d ≥ 8): Corollary C beats all three (1/25, 1/30, 1/26), and also gives 1/36 for every
d ≥ 2 and every n > d.

## Lemma 3 (the sum in Step 3)

(a) f(ρ) > (1 − ρ² − 2ρ³)/6 for 0 < ρ < 1. (b) f(ρ) = 2ρ − 8ρ² + 10ρ³ on [1/5, 1/3] and f(ρ) = ρ(1−ρ)²
on [1/3, 1), and f is nonincreasing on [1/5, 1). (c) Hence, for 0 < r < 1,

  inf_{0<ρ<r} f(ρ) ≥ m(r) := (1 − r² − 2r³)/6 if r ≤ 1/5,   m(r) := min(59/375, f(r)) if 1/5 < r < 1.

*Proof.* (a) is [P] (2) (the second inequality there, multiplied by ρ). (b) For ρ ∈ [1/5, 1/3) exactly
j = 1, 2 satisfy (2j−1)ρ < 1, so f = ρ[(1−ρ)² + (1−3ρ)²] = 2ρ − 8ρ² + 10ρ³, with derivative
2(5ρ−1)(3ρ−1) ≤ 0; at ρ = 1/3 both formulas give 4/27. For ρ ∈ [1/3, 1) only j = 1 counts, f = ρ(1−ρ)²,
with derivative (1−ρ)(1−3ρ) ≤ 0. (c) For ρ < min(r, 1/5), (a) and monotonicity of 1 − ρ² − 2ρ³ give
f(ρ) > (1 − r² − 2r³)/6 if r ≤ 1/5, and f(ρ) > (1 − 1/25 − 2/125)/6 = 59/375 otherwise. For
1/5 ≤ ρ < r, (b) gives f(ρ) ≥ f(r). ∎

Values: f(1/5) = 4/25, f(1/3) = 4/27 (the global dip; the grid minimum ≈ 0.14814 in [P]'s Remarks).

## Proof of Theorem A

[P] Step 3 (first inequality of (2)), Step 4 and Step 1 give f(ρ)/ρ = F_ρ(1) ≤ Σ_H D_H² ≤ 9Kσ² ≤
18(Kρ − 1)/ρ, i.e. Kρ − 1 ≥ f(ρ)/18. Let K ≥ 3. If ρ ≥ 41/122 then Kρ ≥ 123/122 = 1 + 1/122. If
ρ < 41/122, Lemma 3(c) gives f(ρ) ≥ min(59/375, f(41/122)) and f(41/122) = 269001/1815848 ≥ 9/61,
59/375 ≥ 9/61 (exact), so Kρ − 1 ≥ (9/61)/18 = 1/122. ∎
(1/121 is out of reach this way: at K = 3, ρ ↑ 1/3 one only has f ≈ 4/27 < 18/121.)

## Proof of Theorem B

Assume 0 < ρ < 1, so the slabs Σ_H = {|⟨y,u_H⟩ − m_H| ≤ ρ} cover B ([P] §2). [P] Corollary 2 and
Step 2 are used unchanged. We do **not** need t̄ ≥ 0.

**Step 1′ (normals).** σ² ≤ ε(2 − ε), where ε = 1 − 1/κ ∈ [0, 1].

Let y = (1/K)Σ_S (1 − a_S). As in [P] Step 1, Σ_S a_S ≥ M ≥ 1/ρ, so 0 ≤ y ≤ ε ≤ 1 (each a_S ∈ [0,1]).
Since s_S² = (1−a_S)(1+a_S) = 2(1−a_S) − (1−a_S)², and (1/K)Σ(1−a_S)² ≥ y² (Cauchy–Schwarz),
σ² ≤ 2y − y² ≤ 2ε − ε², because 2y − y² is increasing on [0,1]. ∎
Note Kε(2−ε) = K(1 − 1/κ²) = (κ − 1/κ)/ρ.

**Step 3′ (Bang on both caps).** For H ∈ H_P put δ_H = t̄ − τ_H, L_H = s_H + δ_H, U_H = s_H − δ_H.
Then (i) for each j ≥ 1 with (2j−1)ρ < 1 + t̄, at least j hyperplanes have L_H ≥ 1 + t̄ − (2j−1)ρ;
(ii) for each j ≥ 1 with (2j−1)ρ < 1 − t̄, at least j hyperplanes have U_H ≥ 1 − t̄ − (2j−1)ρ. Hence

  Σ_H (L_H)₊² + Σ_H (U_H)₊² ≥ F_ρ(1+t̄) + F_ρ(1−t̄) ≥ 2F_ρ(1) = 2f(ρ)/ρ.                    (3)

*Proof.* (i) Fix 0 < w < 1 + t̄ − (2j−1)ρ and let Q⁻ be the closed ball with centre −((1 − t̄ + w)/2)v and
radius r⁻ = (1 + t̄ − w)/2 > 0. Since |t̄| ≤ 1 < 1 + w, the centre's coefficient is negative, so
|centre| + r⁻ = 1 and Q⁻ ⊂ B; its top is at level t = t̄ − w, so Q⁻ ⊂ {t ≤ t̄ − w}. If y ∈ Q⁻ ∩ Σ_H with
L_H < w, then by [P] Step 2(i), t(y) ≥ τ_H − s_H − ρ = t̄ − L_H − ρ > t̄ − w − ρ. So Q⁻ is covered by the
slabs with L_H ≥ w (width 2ρ each) and the plank {t̄ − w − ρ ≤ t ≤ t̄ − w} (width ρ). By [P] Corollary 2(a),
2Nρ + ρ ≥ 2r⁻ = 1 + t̄ − w > (2j−1)ρ, where N = #{H : L_H ≥ w}; so N ≥ j. Let w ↑ 1 + t̄ − (2j−1)ρ.
(ii) is the same with v replaced by −v in the construction: Q⁺ has centre ((1 + t̄ + w)/2)v, radius
(1 − t̄ − w)/2, lies in B ∩ {t ≥ t̄ + w}, and a slab with U_H < w meets B only in t ≤ τ_H + s_H + ρ =
t̄ + U_H + ρ < t̄ + w + ρ ([P] Step 2(i)); the extra plank is {t̄ + w ≤ t ≤ t̄ + w + ρ}.
For (3): by (i) the j-th largest L_H is ≥ 1 + t̄ − (2j−1)ρ > 0 for every j counted in F_ρ(1+t̄), so
Σ(L_H)₊² ≥ F_ρ(1+t̄); likewise for U. Each a ↦ ((a − (2j−1)ρ)₊)² is convex, so F_ρ is convex and
F_ρ(1+t̄) + F_ρ(1−t̄) ≥ 2F_ρ(1). ∎

**Step 3″ (pointwise).** (L_H)₊² + (U_H)₊² ≤ 2(s_H² + δ_H²).
*Proof.* s_H ≥ 0, so the left side is (s+|δ|)² + ((s−|δ|)₊)². If |δ| ≤ s it equals 2s² + 2δ². If |δ| > s
it is (s+|δ|)² ≤ 2s² + 2δ². ∎

**Step 4′ (second moment).** Σ_H (s_H² + δ_H²) ≤ (2 + θ)Kσ².

*Proof.* Let Var_S = (1/d)Σ_{g∈S}(t_g − t̄_S)². For every S, Var_S ≤ s_S² ([P] Step 4, second bullet), so
e_S := (s_S² − Var_S)^{1/2} is defined. If H is assigned S (affinely independent, aff S = H), then by
[P] Step 2(ii), (1/d)Σ_{g∈S}(t_g − τ_H)² ≤ s_S², and the left side equals Var_S + (t̄_S − τ_H)²; hence
|t̄_S − τ_H| ≤ e_S and |δ_H| ≤ x_S + e_S, with x_S = |t̄_S − t̄|. By injectivity of H ↦ S and nonnegativity,

  Σ_H (s_H² + δ_H²) ≤ Σ_{S∈𝒮} s_S² + Σ_{S∈𝒮} (x_S + e_S)².

With X_g = t_g − t̄: (1/d)Σ_{g∈S}X_g² = Var_S + x_S², and Σ_S (1/d)Σ_{g∈S}X_g² = (1/d)C(n−1,d−1)Σ_g X_g² = K·V
(V = (1/n)ΣX_g², C(n−1,d−1) = Kd/n). [P] Step 4 (first bullet) gives Σ_S x_S² = KV(n−d)/(d(n−1)), hence
Σ_S Var_S = KV·n(d−1)/(d(n−1)) and Σ_S x_S² = θ Σ_S Var_S. By Cauchy–Schwarz,
(x + e)² ≤ (1 + θ)(x²/θ + e²), so

  Σ_S (x_S + e_S)² ≤ (1+θ)(Σ_S Var_S + Σ_S (s_S² − Var_S)) = (1+θ)Kσ².

Adding Σ_S s_S² = Kσ² proves the claim. ∎

**Step 5′ (conclusion).** By (3), Step 3″, Step 4′ and Step 1′:

  2f(ρ)/ρ ≤ 2Σ_H(s_H² + δ_H²) ≤ 2(2+θ)Kσ² ≤ 2(2+θ)(κ − 1/κ)/ρ,

which is (★★). ∎

## Proof of Corollary C

Put γ(c) = (1+c) − 1/(1+c) (increasing in c). **Criterion:** if (2+θ)γ(c) ≤ m((1+c)/K) (with m from
Lemma 3(c), and (1+c)/K < 1), then K·λ_d(n) ≥ 1 + c. Indeed if κ < 1 + c for some P, then ρ < (1+c)/K < 1,
H_P ≠ ∅ (else ρ = ∞), and (★★) gives γ(c) > κ − 1/κ ≥ f(ρ)/(2+θ) ≥ m((1+c)/K)/(2+θ), a contradiction.

For "d ≥ d₀, all n > d" the script checks the criterion exactly (Fractions) for every (d, n) with d ≥ d₀
and C(n,d) < K₁ using the exact θ(n,d) (finitely many pairs, since C(n,d) ≥ d+1), and for C(n,d) ≥ K₁ the
single comparison (2 + 1/(d₀−1))·γ(c) ≤ (1 − r² − 2r³)/6, r = (1+c)/K₁ ≤ 1/5, which suffices because
θ < 1/(d−1) ≤ 1/(d₀−1) and m(r) = (1 − r² − 2r³)/6 decreases in r, so m((1+c)/K) ≥ m((1+c)/K₁) for K ≥ K₁. K₁ = 3000 for the integer-m column,
K₁ = 10⁵ for the finer column; the K ≥ 1000 column is the tail comparison alone with K₁ = 1000.
Limits: m(r) → 1/6 as r → 0, so any c with γ(c) < 1/(6(2 + 1/(d₀−1))) satisfies the criterion for all
large K. [P]'s method is checked the same way with Kρ − 1 ≥ f(ρ)/(2(2+√θ)²), √θ bounded above by a
rational.

Floating-point note (`binding_float.py`, not used in any proof): for each d the binding case is K → ∞;
small n is better (e.g. d = 2: n = 3, 4, 5 give about 1/31.0, 1/30.5, 1/31.1). So using K ≥ d+1 or
K ≥ 3 in the corollary costs nothing: the all-n constant equals the K → ∞ one up to rounding.

## Ceiling of this method (proved)

f(ρ) ≤ 1/6 (midpoint rule for the convex (1−x)₊²: 2ρΣ_j(1−x_j)₊² ≤ ∫_0^∞(1−x)₊² dx = 1/3) and
2 + θ > 2, so (★★) can never give more than κ − 1/κ = 1/12, i.e. c ≈ 1/23.51, in any dimension.

## What was tried (one line each)

* Sharper Step-3 estimate alone in [P]'s chain (goal 1): proved 1/122 (1/109 with exact θ); 1/121.5 not reachable at K = 3.
* [P]'s factor (2+(d−1)^{−1/2})² for d ≥ 3: proved 1/88 (d ≥ 3), 1/68 (d ≥ 8), 1/65 (d ≥ 11): worse than the other method; superseded by Theorem B.
* **Main gain:** use both caps (above and below t̄) and keep L,U one-sided: the cross term 2s|δ| in D² = (s+|δ|)² disappears and Bang is used twice; factor 9·2 = 18 becomes 2(2+θ) ≤ 6.
* Minkowski step: replaced by weighted Cauchy–Schwarz with the exact relation Σx_S² = θΣVar_S plus |t̄_S − τ_H|² ≤ s_S² − Var_S (gain from 9 to 2+θ together with the above).
* Constant 2 in s² ≤ 2(1−a): replaced by s² = 2(1−a) − (1−a)²; gives κ − 1/κ instead of 2(κ − 1); second-order gain only (about 1–2% in c).
* K ≥ 3 / K ≥ d+1 in the corollary: no longer the binding case (K → ∞ is), so nothing to gain there.
* Caps at a level t* ≠ t̄: t̄ minimises Σ_S(t* − t̄_S)², so no gain in this chain.
* Bang's theorem for the cap body instead of its inscribed ball: the cap's minimal width equals the inscribed ball's diameter here, no gain.
* Factor √(1−m_H²) in Step 2 (points of H lie in a (d−1)-ball of radius √(1−m²)): helps only hyperplanes far from the centre, which are not the ones forcing F_ρ(1); not pursued.
* Finer piecewise bound for f on ρ < 1/5: irrelevant, since the binding case is ρ → 0.

## Files (all in this folder; run with `python3 -I -B`)

* `constants_exact.py` — **exact** (Fractions): all comparisons of Theorem A and Corollary C (integer-m column, K ≥ 1000 column, [P]-method comparison). Runtime < 1 s.
* `finer_exact.py` — **exact**: the "finer c" column (K₁ = 10⁵). Runtime ≈ 5 s.
* `check_chain_float.py` — **floating point**: tests Step 3′(i),(ii), Step 3″, Step 4′, Step 1′ and (★★) on 49 configurations (d = 2, 3; random, near-collinear, regular polygons, two rows, near-planar). All passed. ρ(P) is estimated by sampling + Nelder–Mead.
* `binding_float.py` — **floating point**: per-(d,n) constants for small n, and the K → ∞ limits.
