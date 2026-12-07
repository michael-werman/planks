# Spanned hyperplanes never attain Bang's bound: K·λ_d(n) ≥ 1 + 1/134

**Status: complete proof** (self-contained apart from elementary facts). It has not yet been
checked by the `referee` subagent. Every lemma was also tested numerically (floating point), and
the final numerical step was checked in exact arithmetic (see "Computations" at the end).

## Setting and result

B = B^d is the closed unit ball of R^d, d ≥ 2. P ⊂ B is finite with |P| = n > d, and K = C(n,d) ≥ d+1 ≥ 3.
H_P is the set of hyperplanes aff(S), where S runs over the affinely independent d-subsets of P, and

  ρ(P) = max_{x∈B} min_{H∈H_P} dist(x,H),   with λ_d(n) = inf_P ρ(P).

**Theorem.** If H_P ≠ ∅ and ρ = ρ(P), then

  K ρ > 1 + (1 − ρ² − 2ρ³)/108.                                                    (★)

**Corollary.** K·λ_d(n) ≥ 1 + 1/134 for all n > d ≥ 2. In addition, liminf K·λ_d(n) ≥ 1 + 1/108 as K → ∞.

*Proof of the Corollary from (★).* If H_P = ∅ then ρ(P) = ∞. If ρ ≥ 42/125 then Kρ ≥ 3ρ ≥ 126/125 > 1 + 1/134.
If ρ < 42/125 then 1 − ρ² − 2ρ³ > 1 − (42/125)² − 2(42/125)³ = 1584449/1953125 > 108/134, and (★)
gives Kρ > 1 + 1/134. For the limit statement, either Kρ ≥ 2 or ρ ≤ 2/K, and then (★) gives
Kρ ≥ 1 + (1 − 4K⁻² − 16K⁻³)/108. ∎

**Key idea.** Bang's lemma produces an uncovered point of the form x = ρ Σ_H ε_H u_H, so it can
only fail to lie in B when almost all normals u_H are nearly parallel to a single direction v. In that
case the spanned hyperplanes are nearly orthogonal to v *and* pass through points of P. Because every
d-subset spans one of them, the points of P (and hence all hyperplanes) are concentrated around one
level ⟨·,v⟩ = t̄, and the second moment is controlled. Bang's bound, applied to the balls inscribed in
the caps {⟨y,v⟩ ≤ t̄ − w}, needs many hyperplanes far from that level. This contradicts the
second-moment bound unless Kρ exceeds 1 by a constant.

## 1. Bang's lemma and two consequences

**Lemma 1 (Bang's lemma).** Let u_1,…,u_N ∈ R^d be unit vectors, m_1,…,m_N ∈ R and w_1,…,w_N > 0. Then there
are signs ε_i ∈ {±1} such that x = Σ_j ε_j w_j u_j satisfies |⟨x,u_i⟩ − m_i| ≥ w_i for every i.
(Attributed to T. Bang, 1951 — TODO verify ref; the proof below is self-contained.)

*Proof.* Choose ε that maximises F(ε) = |Σ_j ε_j w_j u_j|² − 2 Σ_j ε_j w_j m_j over {±1}^N. Let ε′ be ε with
the i-th sign flipped. Then x′ = x − 2ε_i w_i u_i, and

  F(ε′) − F(ε) = −4ε_i w_i⟨x,u_i⟩ + 4w_i² + 4ε_i w_i m_i ≤ 0.

Dividing by 4w_i gives ε_i(⟨x,u_i⟩ − m_i) ≥ w_i. ∎

**Corollary 2.** (a) *(Bang's bound for balls)* If closed planks (closed regions between two parallel
hyperplanes) of widths w_1,…,w_N cover a closed ball of radius r, then Σ w_i ≥ 2r.
(b) For H ∈ H_P write H = {z : ⟨z,u_H⟩ = m_H} with |u_H| = 1. Put M = max_{|v|=1} Σ_{H∈H_P} |⟨u_H,v⟩|. Then ρ(P) ≥ 1/M.

*Proof.* (a) Let the ball be centred at z, let the i-th plank be {|⟨y,u_i⟩ − m_i| ≤ w_i/2}, and suppose
Σ w_i < 2r. Pick w_i′ > w_i with Σ w_i′ < 2r. Apply Lemma 1 with centres m_i − ⟨z,u_i⟩ and widths w_i′/2.
This gives a point y = z + Σ ε_j (w_j′/2) u_j with |y − z| ≤ Σ w_j′/2 < r and
|⟨y,u_i⟩ − m_i| ≥ w_i′/2 > w_i/2 for every i. So y lies in the ball but in no plank, a contradiction.
(b) Apply Lemma 1 with w_H = 1/M to get x = M⁻¹ Σ ε_H u_H. Then dist(x,H) = |⟨x,u_H⟩ − m_H| ≥ 1/M for
all H. Let e be a unit vector in the direction of Σ ε_H u_H. Then |Σ ε_H u_H| = Σ ε_H⟨u_H,e⟩ ≤ M, so
x ∈ B. ∎

(Since M ≤ |H_P| ≤ K, part (b) already contains the known bound Kρ ≥ 1.)

## 2. Proof of the Theorem

If ρ ≥ 1 then Kρ ≥ 3 and (★) holds. So assume 0 < ρ < 1. (ρ > 0 because finitely many hyperplanes cannot
cover B.) Since x ↦ min_H dist(x,H) is continuous and B is compact, ρ is a maximum. So the slabs
Σ_H = {y : |⟨y,u_H⟩ − m_H| ≤ ρ}, H ∈ H_P, cover B.

**Notation.** Fix a unit vector v that attains M. Orient each u_H so that a_H := ⟨u_H,v⟩ ≥ 0, and put
s_H = (1 − a_H²)^{1/2} and τ_H = m_H a_H. Write t(y) = ⟨y,v⟩, t_g = t(g) for g ∈ P, and t̄ = (1/n)Σ_g t_g.
Replacing v by −v changes the signs of t, t̄ and τ but leaves a, s and M unchanged, so we may assume t̄ ≥ 0.
Let 𝒮 be the set of all K d-subsets of P. For S ∈ 𝒮 put a_S = a_{aff S} and s_S = s_{aff S} if S is affinely
independent, and a_S = 0, s_S = 1 otherwise. Put t̄_S = (1/d)Σ_{g∈S} t_g and σ² = (1/K)Σ_{S∈𝒮} s_S².

**Step 1 (normals concentrate).** σ² ≤ 2(1 − 1/(Kρ)).

Assign to each H ∈ H_P one affinely independent S with aff S = H. Distinct H receive distinct S, and
every a_S ≥ 0, so Σ_S a_S ≥ Σ_H a_H = M ≥ 1/ρ by Corollary 2(b). Since s_S² = (1 − a_S)(1 + a_S) ≤ 2(1 − a_S),
we get Kσ² ≤ 2(K − Σ_S a_S) ≤ 2(K − 1/ρ). ∎

**Step 2 (localisation).** Let H ∈ H_P. (i) If y ∈ B and |⟨y,u_H⟩ − m_H| ≤ ρ, then |t(y) − τ_H| ≤ s_H + ρ.
(ii) If g ∈ H ∩ B, then |t_g − τ_H| ≤ s_H.

*Proof.* Write u = u_H, m = m_H, a = a_H, c = m u, and let y′ = y − (⟨y,u⟩ − m)u ∈ H.
Then |y′ − c|² = |y|² − ⟨y,u⟩² ≤ 1. Because y′ − c ⊥ u,

  t(y′) − τ_H = ⟨y′ − c, v⟩ = ⟨y′ − c, v − a u⟩,  so |t(y′) − τ_H| ≤ |y′ − c|·|v − a u| ≤ s_H.

Also |t(y) − t(y′)| = |⟨y,u⟩ − m|·a ≤ ρ. Part (ii) is the case y = y′ = g. ∎

Define D_H = |τ_H − t̄| + s_H. By (i),

  Σ_H ∩ B ⊂ {y : t(y) ≥ t̄ − D_H − ρ}.                                                (1)

**Step 3 (Bang on caps: many hyperplanes are far from level t̄).** For every integer j ≥ 1 with (2j−1)ρ < 1,
at least j hyperplanes H ∈ H_P satisfy D_H ≥ 1 − (2j−1)ρ. Consequently

  Σ_{H∈H_P} D_H² ≥ Σ_{j≥1, (2j−1)ρ<1} (1 − (2j−1)ρ)² > (1 − ρ² − 2ρ³)/(6ρ).          (2)

*Proof.* Fix w with 0 < w < 1 − (2j−1)ρ and let N = #{H : D_H ≥ w}. Let Q be the closed ball of radius
r = (1 + t̄ − w)/2 centred at −((1 − t̄ + w)/2)·v. Since 0 ≤ t̄ ≤ 1, Q ⊂ B and Q ⊂ {t ≤ t̄ − w}.
Let y ∈ Q, and let Σ_H be a slab containing y. If D_H < w, then by (1)
t̄ − w − ρ < t(y) ≤ t̄ − w. So Q is covered by the N slabs with D_H ≥ w (each of width 2ρ) together with
the single plank {t̄ − w − ρ ≤ t ≤ t̄ − w} of width ρ. Corollary 2(a) gives

  2Nρ + ρ ≥ 2r = 1 + t̄ − w ≥ 1 − w > (2j−1)ρ,

so N ≥ j. Letting w ↑ 1 − (2j−1)ρ shows that the j-th largest value of D_H is at least 1 − (2j−1)ρ. This
proves the first claim and the first inequality in (2).

For the second inequality, let J = max{j : (2j−1)ρ < 1}. Then J ≥ 1, and 1 − ρ ≤ 2Jρ < 1 + ρ. For
x_j = (2j−1)ρ, the function (1−x)² is a quadratic, so ∫_{x_j−ρ}^{x_j+ρ}(1−x)²dx = 2ρ(1−x_j)² + 2ρ³/3.
Summing over j ≤ J, the intervals tile [0, 2Jρ] ⊃ [0, 1−ρ]. Hence

  (1 − ρ³)/3 = ∫_0^{1−ρ}(1−x)²dx ≤ 2ρ Σ_{j≤J}(1−x_j)² + 2Jρ³/3 < 2ρ Σ_{j≤J}(1−x_j)² + (1+ρ)ρ²/3,

which rearranges to Σ_{j≤J}(1 − x_j)² > (1 − ρ² − 2ρ³)/(6ρ). ∎

**Step 4 (second moment of D).** Σ_{H∈H_P} D_H² ≤ 9Kσ².

*Proof.* Let H ∈ H_P with assigned S. By Step 2(ii), |τ_H − t̄_S| ≤ (1/d)Σ_{g∈S}|τ_H − t_g| ≤ s_S.
Hence D_H ≤ x_S + 2s_S, where x_S = |t̄_S − t̄|. Using injectivity and Minkowski's inequality,

  Σ_H D_H² ≤ Σ_{S∈𝒮}(x_S + 2s_S)² ≤ ( (Σ_S x_S²)^{1/2} + 2(Σ_S s_S²)^{1/2} )².

It therefore suffices to show Σ_S x_S² ≤ Σ_S s_S² = Kσ². Let X_g = t_g − t̄ (so Σ_g X_g = 0) and
V = (1/n)Σ_g X_g². Each point lies in C(n−1,d−1) sets S and each pair in C(n−2,d−2) sets S. Using the
identities C(n−2,d−1) = K·d(n−d)/(n(n−1)) and C(n−2,d−2) = K·d(d−1)/(n(n−1)):

* Σ_S x_S² = d⁻² Σ_S (Σ_{g∈S} X_g)² = d⁻²·nV·[C(n−1,d−1) − C(n−2,d−2)] = K·V·(n−d)/(d(n−1)).
* Put Var_S = (1/d)Σ_{g∈S}(t_g − t̄_S)². Then Var_S ≤ s_S². If S is affinely independent this holds
  because Var_S ≤ (1/d)Σ_{g∈S}(t_g − τ_{aff S})² ≤ s_S² by Step 2(ii). Otherwise Var_S ≤ (1/d)Σ t_g² ≤ 1 = s_S².
  Also d·Var_S = (1/d)Σ_{{p,q}⊂S}(t_p − t_q)², and Σ_{{p,q}⊂P}(t_p − t_q)² = n²V. Therefore
  dΣ_S Var_S = d⁻¹ C(n−2,d−2) n² V, that is, V = d² Σ_S Var_S /(n² C(n−2,d−2)) ≤ d(n−1)σ²/((d−1)n).

Combining the two bullets, Σ_S x_S² ≤ Kσ²(n−d)/((d−1)n) ≤ Kσ². ∎

**Step 5 (conclusion).** Steps 3, 4 and 1 give

  (1 − ρ² − 2ρ³)/(6ρ) < Σ_H D_H² ≤ 9Kσ² ≤ 18K(1 − 1/(Kρ)) = 18(Kρ − 1)/ρ.

Multiplying by ρ/18 gives (★). ∎

## Remarks

* For d ≥ 3, Step 4 gives the factor (2 + (d−1)^{−1/2})² < 9 in place of 9, so the constant improves.
* The only loss for small K comes from Step 3. Exact rational evaluation of ρ·Σ_j(1−(2j−1)ρ)² on the
  grid ρ = k/3000 ≤ 0.337 has minimum ≈ 0.14814, near ρ = 1/3. This suggests c ≈ 1/121.5 is reachable
  with the same argument and a sharper (piecewise-cubic) estimate in place of (2). That estimate was
  **not** proved; it was only evaluated on a grid.
* The proof uses no result beyond Bang's lemma, and that lemma is proved above. Bang's plank theorem is
  only needed for balls, and there it follows from Lemma 1 (Corollary 2(a)).

## Routes tried (and why they were dropped)

1. **Overlap with the Archimedes measure (d = 2: the projection of area on S² to the disc, under which
   every slab inside the disc has mass equal to its half-width).** Pairwise rhombus overlaps of crossing
   slabs add up to a constant amount (Radon gives ≥ 1/3 of disjoint pairs crossing). But triple and
   higher overlaps near points of P are of the same order, and controlling them is long. Dropped.
2. **Boundary-arc measure / "fans".** This gives a gain of π/2 for hyperplanes near the centre but loses
   for chords near the boundary, which a configuration near the boundary (e.g. a regular n-gon) can
   supply. No uniform gain.
3. **Mixtures of Archimedes measures on smaller concentric balls.** These help when many hyperplanes are
   far from the centre (they settle the regular n-gon) but not uniformly.
4. **Local Bang on sub-balls plus Lebesgue averaging over the centres.** This only recovers
   κ_d/(2κ_{d−1}) < 1, so it is weaker than Bang.
5. **Threshold version of the final argument.** Markov's inequality on the tilts 1 − a_S, a window of
   points of width 4√(2δ), and Bang on one cap. It is complete but gives only c ≈ 1/714 (δ = 1/72).
   Superseded by the second-moment version above.
6. **Layer-cake with first moments and Cauchy–Schwarz.** Gives √c-type losses, about 1/512 at best
   asymptotically. Superseded.

## Computations (in this directory; run with `python3 -I -B`)

* `check2d.py` (**floating point**) tests the following on random, near-collinear, regular-polygon,
  two-row (d = 2) and random (d = 3) configurations with n ≤ 9: ρ(P) ≥ 1/M (estimate of ρ from sampling
  plus Nelder–Mead), Σ D_H² ≤ 9Kσ², the j-th-largest bound of Step 3, and (★). All passed.
* `check_lemmas.py` (**floating point**) tests Step 2(i) on 2·10⁵ random instances (max violation
  −0.00098, so the bound is nearly tight but never violated). It also tests Step 3 on n = 10, 12, 14
  configurations (random, grid-like, near-parallel). All passed.
* `exact_constant.py` (**exact, Fractions**) checks the final numbers of the Corollary
  (3·42/125 = 126/125 ≥ 1 + 1/134; 1 − r₀² − 2r₀³ = 1584449/1953125 > 54/67 = 108/134). It also checks the
  sum inequality in (2) on the grid k/1000. This is not a certificate in the sense of the project rules;
  the proof does not depend on it beyond the two displayed rational comparisons, which can be checked
  by hand.
