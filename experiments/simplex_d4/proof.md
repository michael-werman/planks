# Near the extremal pencil for simplices in all dimensions (in particular d = 4)

Status: **Lemmas 1-2, Proposition 3 and Addendum 3A refereed 2026-12-07 (referee subagent): correct; its fixes 1-6 applied. Lemma 2B, Proposition 3B and Corollary 3C NOT refereed.** Every step is by hand; the numerical constants are checked exactly by
`exact_checks.py` (sympy exact simplification and Python `Fraction`s; all 24 checks pass). Floating-point sanity
checks are in `check_lemma.py` (`log_check_lemma.txt`). Nothing here is taken from the archived project; the
statements generalise Lemma `lem:caps` and Proposition `prop:window` of `paper1/main_short.tex` (Section
`sec:window`), whose proofs are followed step by step with 4 replaced by K = d+1. No literature is used.

## Notation

Let d ≥ 2 and K = d+1. Put

    s = s_K = sin(π/(2K)),   r_K = s · cos(π/K) / (1 + cos(π/K)).

For d = 4 (K = 5): s = sin(π/10) = (√5 − 1)/4 = 0.309017…, cos(π/5) = (1 + √5)/4, and
**r_5 = s/√5 = (5 − √5)/20 = 0.138196…** (E1, E2). For d = 3 (K = 4), r_4 = (√2 − 1)s = s tan(π/8), the constant of
`prop:window`.

A hyperplane is H = {y ∈ ℝ^d : ⟨y,u⟩ = m} with |u| = 1, so dist(x,H) = |⟨x,u⟩ − m|. For c ∈ S^{d−1} and −1 < t < 1
the (closed) cap is C(c,t) = {x ∈ S^{d−1} : ⟨x,c⟩ ≥ t}; it has angular radius arccos t = π/2 − arcsin t. We write
∠(a,b) = arccos⟨a,b⟩ ∈ [0,π] for unit vectors; it is a metric on S^{d−1}. Put f(y) = (1 − y²)^{−1/2} = arcsin′(y) for
|y| < 1; f is even, f ≥ 1, and f is increasing on [0,1). Define, for 0 ≤ t < 1 − s,

    Δ(t) = arcsin(s+t) − arcsin(s−t),    χ(t) = arcsin(s+t) + arcsin(s−t) − 2 arcsin s,
    W_K(t) = Δ(t) − K χ(t) = π − (K−1) arcsin(s+t) − (K+1) arcsin(s−t)

(the last form uses 2K arcsin s = π).

## Lemma 1 (step-1 function)

(a) W_K(0) = 0, and W_K is nondecreasing on [0, τ] and nonincreasing on [τ, 1−s) for some τ ∈ [0, 1−s]
(possibly τ = 1 − s). Hence for 0 ≤ μ < 1 − s: if W_K(μ) ≥ 0 then W_K ≥ 0 on [0, μ]. Call such μ *admissible*.

(b) Every μ ≥ 0 with s + μ ≤ 2√K/(K+1) is admissible.

(c) For K = 5, μ = 3/5 is admissible (W_5(3/5) > 0.27).

*Proof.* (a) W_K(0) = π − 2K arcsin s = 0. For 0 ≤ t < 1 − s both s ± t lie in (−1, 1), and
W_K′(t) = (K+1) f(s−t) − (K−1) f(s+t). Since both terms are positive, W_K′(t) ≥ 0 iff
(K+1)²(1 − (s+t)²) ≥ (K−1)²(1 − (s−t)²), and the difference of the two sides equals 4[K − (s + Kt)(Ks + t)] (E5).
The product (s + Kt)(Ks + t) is strictly increasing in t ≥ 0, so W_K′ ≥ 0 exactly on an initial interval [0, τ] of
[0, 1 − s), which gives the monotonicity. If W_K(μ) ≥ 0 and 0 ≤ t ≤ μ, then W_K(t) ≥ min(W_K(0), W_K(μ)) ≥ 0
(on [0, min(τ,μ)] W_K ≥ W_K(0); on [min(τ,μ), μ] W_K ≥ W_K(μ)).

(b) Note 2√K/(K+1) < 1 (as (K+1)² − 4K = (K−1)² > 0), so μ < 1 − s. Write, using π = (K−1) arcsin s + (K+1) arcsin s,

    W_K(μ) = (K+1)[arcsin s − arcsin(s−μ)] − (K−1)[arcsin(s+μ) − arcsin s].

The first bracket is ∫_{s−μ}^{s} f ≥ μ (as f ≥ 1); the second is ∫_s^{s+μ} f ≤ μ f(s+μ) (as f is increasing on [0,1)
and s ≥ 0). So W_K(μ) ≥ μ[(K+1) − (K−1) f(s+μ)] ≥ 0, because f(s+μ) ≤ (K+1)/(K−1) is equivalent to
(s+μ)² ≤ 1 − ((K−1)/(K+1))² = 4K/(K+1)².

(c) K = 5: s + 3/5 < 1 (E6). As arcsin y = π/2 − arcsin √(1−y²) for y ∈ [0,1] and arcsin z ≥ z for z ∈ [0,1],

    W_5(3/5) = π − 4 arcsin(s + 3/5) + 6 arcsin(3/5 − s) = −π + 4 arcsin √(1 − (s+3/5)²) + 6 arcsin(3/5 − s)
             ≥ −π + 4 √(1 − (s+3/5)²) + 6 (3/5 − s),

which is decreasing in s; with s < 0.309017 and π < 3.1416 the right side is > 0.27 (E6, exact rational check of
16 X > (Y + 27/100)² with X = 1 − (0.309017 + 3/5)², Y = 3.1416 − 6(3/5 − 0.309017) > 0). ∎

## Lemma 2 (caps lemma for K = d+1 hyperplanes; generalises `lem:caps`)

Let d ≥ 2, K = d+1, s = sin(π/(2K)), and let H_i = {y : ⟨y,u_i⟩ = m_i}, i = 1, …, K, be hyperplanes in ℝ^d with
|u_i| = 1 and max_i |m_i| ≤ μ for an admissible μ (Lemma 1). Let ι : {0,…,K−1} → {1,…,K} be a bijection and
ζ_0, …, ζ_{K−1} ∈ {1, −1}; for k ∈ ℤ_{2K} write ι(k) for ι of the residue of k mod K, put ζ_{k+K} = −ζ_k,
c_k = ζ_k u_{ι(k)} and t_k = s + ζ_k m_{ι(k)}. Suppose that for every k ∈ ℤ_{2K} and every j ∈ {k+1, …, k+K−2}
there are γ, γ′ ≥ 0 with

    (G)   γ t_k + γ′ t_{k+K−1} − |c_j − γ c_k − γ′ c_{k+K−1}| ≥ t_j .

Then some x ∈ S^{d−1} has dist(x, H_i) ≥ s for i = 1, …, K.

*Proof.* Let μ₀ = max_i |m_i| ≤ μ < 1 − s. Then c_{k+K} = −c_k, t_{k+K} = 2s − t_k and |t_k| ≤ s + μ₀ < 1, so the caps
C_k = C(c_k, t_k), k ∈ ℤ_{2K}, are defined; put β_k = arcsin t_k, so C_k has angular radius π/2 − β_k ∈ (0, π). If
x ∈ C_k then ζ_k(⟨x,u_{ι(k)}⟩ − m_{ι(k)}) = ⟨x,c_k⟩ − ζ_k m_{ι(k)} = ⟨x,c_k⟩ − t_k + s ≥ s, so dist(x, H_{ι(k)}) ≥ s. For every
k the K caps C_k, C_{k+1}, …, C_{k+K−1} (a *window*) belong to the K distinct hyperplanes H_{ι(k)}, …, H_{ι(k+K−1)}
(K consecutive integers are distinct mod K). So it suffices to find a common point of the caps of one window.

*Step 1 (two nearly opposite caps meet).* Let ℓ_j = ∠(c_j, c_{j+1}) for j ∈ ℤ_{2K}; then ℓ_{j+K} = ℓ_j. The caps C_j
and C_{j+K+1} have centres c_j and c_{j+K+1} = −c_{j+1}, at angle ω = π − ℓ_j, and radii adding up to
π − β_j − β_{j+K+1}. Two closed caps with radii r, r′ whose centres are at angle ω ≤ r + r′ meet: the point at angle
min(r, ω) from the first centre on a shortest great-circle arc to the second centre lies in both (its angle to the
second centre is max(ω − r, 0) ≤ r′; if ω = 0 take the common centre; if ω = π any half great circle will do). So
C_j and C_{j+K+1} meet if

    Φ_j := ℓ_j − β_j − β_{j+K+1} ≥ 0 .

Let A_i = arcsin(s + m_i) + arcsin(s − m_i) = 2 arcsin s + χ(m_i) (χ is even) and δ_k = β_k − β_{k+K}. As
t_{k+K} = s − ζ_k m_{ι(k)}, we have β_k + β_{k+K} = A_{ι(k)}, δ_k = Δ(ζ_k m_{ι(k)}) and δ_{k+K} = −δ_k; and
|δ_k| = Δ(|m_{ι(k)}|), as Δ is odd and increasing on [s−1, 1−s] (Δ′(t) = f(s+t) + f(s−t) > 0). Using β_{j+2K+1} = β_{j+1},

    Φ_j + Φ_{j+K} = 2ℓ_j − A_{ι(j)} − A_{ι(j+1)},      Φ_j − Φ_{j+K} = δ_{j+1} − δ_j,

so max(Φ_j, Φ_{j+K}) = ℓ_j − ½(A_{ι(j)} + A_{ι(j+1)}) + ½|δ_{j+1} − δ_j|. As j runs over 0, …, K−1, both ι(j) and
ι(j+1) run over {1, …, K}; averaging over these j,

    max_{j∈ℤ_{2K}} Φ_j ≥ (1/K) [ Λ − Σ_i A_i + ½ Σ_{j=0}^{K−1} |δ_{j+1} − δ_j| ],     Λ = ℓ_0 + … + ℓ_{K−1}.

Here Λ ≥ ∠(c_0, c_K) = ∠(c_0, −c_0) = π (triangle inequality for ∠ along c_0, c_1, …, c_K);
Σ_i A_i = 2K arcsin s + Σ_i χ(m_i) = π + Σ_i χ(m_i); and the summands |δ_{j+1} − δ_j| are K-periodic in j (as
δ_{j+K} = −δ_j), so for every a their sum over j = 0, …, K−1 equals the sum over j = a, …, a+K−1, which is at least
|δ_{a+K} − δ_a| = 2|δ_a|; choosing a with |δ_a| maximal gives ½ Σ_j |δ_{j+1} − δ_j| ≥ max_i Δ(|m_i|) = Δ(μ₀).
Moreover χ′(t) = f(s+t) − f(s−t) ≥ 0 for 0 ≤ t < 1 − s (as |s−t| ≤ s+t and f is even and increasing in |y|), so
Σ_i χ(m_i) ≤ K χ(μ₀). Therefore

    max_{j∈ℤ_{2K}} Φ_j ≥ (1/K) [Δ(μ₀) − K χ(μ₀)] = W_K(μ₀)/K ≥ 0

by Lemma 1(a), as 0 ≤ μ₀ ≤ μ and μ is admissible. So C_j and C_{j+K+1} meet for some j ∈ ℤ_{2K}.

*Step 2 (the middle caps contain the meeting point).* Take such a j and put k = j + K + 1, so that k + K − 1 = j in
ℤ_{2K}; take x ∈ C_k ∩ C_{k+K−1}. For j′ ∈ {k+1, …, k+K−2} and γ, γ′ ≥ 0 as in (G), as |x| = 1,

    ⟨x, c_{j′}⟩ = γ⟨x,c_k⟩ + γ′⟨x,c_{k+K−1}⟩ + ⟨x, c_{j′} − γc_k − γ′c_{k+K−1}⟩
               ≥ γ t_k + γ′ t_{k+K−1} − |c_{j′} − γc_k − γ′c_{k+K−1}| ≥ t_{j′}.

So x lies in C_k, …, C_{k+K−1}, which is the window of k. ∎

*Remarks.* (i) For K = 4 this is `lem:caps` (k+3 = k+K−1, j ∈ {k+1, k+2}, 8 = 2K, 5 = K+1), except that `lem:caps`
takes μ = 3/5 directly. (ii) Neither the hypotheses nor the proof use that the hyperplanes are spanned by points.
(iii) By Lagrange duality, the best value of the left side of (G) over γ, γ′ ≥ 0 is the minimum of ⟨x, c_j⟩ over the
convex lens {|x| ≤ 1, ⟨x,c_k⟩ ≥ t_k, ⟨x,c_{k+K−1}⟩ ≥ t_{k+K−1}} when this lens has interior points (not used).

## Proposition 3 (near the extremal pencil, all d ≥ 2; for d = 4 with r_5 = (5 − √5)/20)

Let d ≥ 2, K = d+1, s = sin(π/(2K)), r_K = s cos(π/K)/(1 + cos(π/K)), and let H_k = {y ∈ ℝ^d : ⟨y,u_k⟩ = m_k},
k = 0, …, K−1, be hyperplanes with |u_k| = 1 and |m_k| ≤ M. Suppose that there are signs ζ_k ∈ {1, −1}, orthonormal
vectors e_1, e_2 ∈ ℝ^d and α ≥ 0 such that, with q_k = cos(kπ/K) e_1 + sin(kπ/K) e_2,

    |ζ_k u_k − q_k| ≤ α   (k = 0, …, K−1)     and     M + α ≤ r_K .

Then some x ∈ S^{d−1} has dist(x, H_k) ≥ s for k = 0, …, K−1. In particular ρ(P) ≥ sin(π/(2(d+1))) for every
affinely independent (d+1)-point set P ⊂ B^d whose facet hyperplanes, suitably numbered, satisfy these conditions.

For d = 4: **if the five facet hyperplanes of a 5-point set P ⊂ B^4 have offsets |m_k| ≤ M and (suitably numbered
and signed) unit normals within α of q_k = cos(kπ/5) e_1 + sin(kπ/5) e_2 for some orthonormal e_1, e_2, with
M + α ≤ (5 − √5)/20 = 0.13819…, then ρ(P) ≥ sin(π/10).**

At M = α = 0 the hyperplanes form the regular pencil through the (d−2)-flat E = {e_1, e_2}^⊥, and
max_{x∈B^d} min_k dist(x, H_k) = s, so the constant s is sharp for hyperplanes. (Proof of "≤ s": for x ∈ B^d let y be
its orthogonal projection to span(e_1, e_2), so |y| ≤ 1 and dist(x, H_k) = |⟨y, q_k⟩|. The K lines q_k^⊥ cut the plane
into 2K sectors of angle π/K, and y is within angle π/(2K) of one of these lines, so min_k |⟨y, q_k⟩| ≤ |y| sin(π/(2K))
≤ s. Equality holds for y on the unit circle bisecting a sector.)

*Proof.* Apply Lemma 2 to H_0, …, H_{K−1}, taken as its H_1, …, H_K in this order (ι(k) = k+1 for k = 0, …, K−1), with
the given signs. Reading the indices of u and m mod K, this gives c_k = ζ_k u_k and t_k = s + ζ_k m_k for k ∈ ℤ_{2K}.

*Offsets.* max_k |m_k| ≤ M ≤ r_K < s/2, as cos(π/K) < 1. Since s ≤ π/(2K), s + M < 3s/2 ≤ 3π/(4K), and
3π/(4K) ≤ 2√K/(K+1) because 3π(K+1) ≤ 8K^{3/2} for K ≥ 3 (true at K = 3, and 8K^{3/2} − 3π(K+1) has derivative
12√K − 3π > 0; E7). So μ = M is admissible by Lemma 1(b). Also s − M ≤ t_k ≤ s + M for all k.

*Recurrence among the pencil directions.* Define q_k by the same formula for all integers k; then q_{k+K} = −q_k, so,
as c_{k+K} = −c_k, the hypothesis gives |c_k − q_k| ≤ α for all k ∈ ℤ_{2K}. For angles a, b, c and
v(θ) = cos θ e_1 + sin θ e_2,

    sin(b − a) v(c) = sin(b − c) v(a) + sin(c − a) v(b)                                     (E3)

(we only need the case sin(b−a) ≠ 0: then v(a), v(b) are a basis of the plane of e_1, e_2, and Cramer's rule for
v(c) = λv(a) + λ′v(b), with det(v(x), v(y)) = sin(y − x) in the basis e_1, e_2, gives λ = det(v(c),v(b))/det(v(a),v(b))
= sin(b−c)/sin(b−a) and λ′ = det(v(a),v(c))/det(v(a),v(b)) = sin(c−a)/sin(b−a); E3 also checks the identity
symbolically). With a = kπ/K, b = (k+K−1)π/K, c = (k+i)π/K this reads, for
1 ≤ i ≤ K−2,

    q_{k+i} = γ_i q_k + γ′_i q_{k+K−1},   γ_i = sin((i+1)π/K)/sin(π/K) > 0,   γ′_i = sin(iπ/K)/sin(π/K) > 0,

as sin((K−1)π/K) = sin(π/K) and sin((K−1−i)π/K) = sin((i+1)π/K). (For K = 4 these are the paper's
q_{k+1} = √2 q_k + q_{k+3} and q_{k+2} = q_k + √2 q_{k+3}.) Their sum is

    g_i = γ_i + γ′_i = [sin((i+1)π/K) + sin(iπ/K)] / sin(π/K) = sin((2i+1)π/(2K)) / sin(π/(2K))

(sum-to-product and sin(π/K) = 2 sin(π/(2K)) cos(π/(2K))). For 1 ≤ i ≤ K−2 the angle (2i+1)π/(2K) lies in
[3π/(2K), π − 3π/(2K)], so g_i ≥ g := sin(3π/(2K))/sin(π/(2K)) = 3 − 4s² = 1 + 2cos(π/K) (sin 3x = 3 sin x − 4 sin³ x
and 1 − 2s² = cos(π/K); E4).

*Condition (G).* Let k ∈ ℤ_{2K} and j = k + i with 1 ≤ i ≤ K−2; take (γ, γ′) = (γ_i, γ′_i). Then

    ν = c_j − γ c_k − γ′ c_{k+K−1} = (c_j − q_j) − γ(c_k − q_k) − γ′(c_{k+K−1} − q_{k+K−1})

has |ν| ≤ (1 + g_i) α, and

    γ t_k + γ′ t_{k+K−1} − |ν| − t_j ≥ g_i (s − M) − (1 + g_i) α − (s + M) = (g_i − 1) s − (g_i + 1)(M + α).

As (g−1)/(g+1) is increasing in g > 0 and g_i ≥ g = 1 + 2cos(π/K),
(g_i − 1)s/(g_i + 1) ≥ (g − 1)s/(g + 1) = s cos(π/K)/(1 + cos(π/K)) = r_K ≥ M + α (E4), so the right side is ≥ 0.
This is (G). So Lemma 2 gives x ∈ S^{d−1} with dist(x, H_k) ≥ s for all k. For the last claim, the facet hyperplanes of
an affinely independent (d+1)-point set are its spanned hyperplanes, and x ∈ S^{d−1} ⊂ B^d. ∎

**Addendum 3A (strictness).** Under the hypotheses of Proposition 3, if max_k |m_k| > 0 then some x ∈ S^{d−1} has
dist(x, H_k) > s for all k. In particular **ρ(P) > sin(π/(2(d+1))) strictly** for every affinely independent
(d+1)-point set P ⊂ B^d whose facet hyperplanes satisfy the hypotheses: its facet hyperplanes cannot all pass through 0
(the intersection of d of them is a vertex, which is not on the remaining one, so 0 would have to equal every vertex).
So, within the neighbourhood, the value s is not attained by simplices. (That s is their infimum there would also need
the degenerating simplices of Corollary `cor:simplex` to satisfy M + α ≤ r_K eventually; see Remark 4(d), not checked
here.)

*Proof.* Let μ₀ = max|m_k| ∈ (0, M]. By Lemma 1(b), W_K(μ₀) ≥ μ₀[(K+1) − (K−1)f(s+μ₀)] > 0, since
s + μ₀ ≤ s + M < 3s/2 ≤ 2√K/(K+1) and f(s+μ₀) < (K+1)/(K−1) when s + μ₀ < 2√K/(K+1) strictly
(by the proof of Proposition 3, s + M < 3s/2). So Step 1 of Lemma 2 gives j with Φ_j > 0, i.e. (with
k = j+K+1) the extreme caps C_k, C_{k+K−1} of a window, with centres at angle D and radii R, R′, satisfy R + R′ > D.
Then some x ∈ S^{d−1} has ∠(x, c_k) < R and ∠(x, c_{k+K−1}) < R′: on a shortest great-circle arc from c_k to c_{k+K−1}
take the point at angle τ from c_k with max(0, D − R′) < τ < min(R, D) if D > 0 (this interval is nonempty as
R + R′ > D and R, R′ > 0), and x = c_k if D = 0. (The case D = π needs no separate treatment: then any half great circle from c_k to c_{k+K−1} will do. In fact D < π, since |c_k − q_k|, |c_{k+K−1} − q_{k+K−1}| ≤ α ≤ r_K
and ∠(q_k, q_{k+K−1}) = (K−1)π/K, so D ≤ (K−1)π/K + 4 arcsin(α/2); and 4 arcsin(α/2) ≤ πα ≤ π r_K < πs/2
≤ π²/(4K) < π/K, using arcsin y ≤ πy/2 on [0,1] and s ≤ π/(2K).) So ⟨x, c_k⟩ > t_k and
⟨x, c_{k+K−1}⟩ > t_{k+K−1}, and, as γ_i, γ′_i > 0, the computation of Step 2 gives ⟨x, c_{k+i}⟩ > t_{k+i} for
1 ≤ i ≤ K−2. Hence ⟨x, c_l⟩ > t_l for the whole window, i.e. dist(x, H_k) > s for every k. ∎

For K = 5 the numbers are exact (E2): γ_1 = γ′_3 = 2cos(π/5) = (1+√5)/2, γ′_1 = γ_3 = 1, γ_2 = γ′_2 = (1+√5)/2,
g_1 = g_3 = (3+√5)/2, g_2 = 1 + √5, and (g_1 − 1)s/(g_1 + 1) = s/√5 = (5 − √5)/20.

## Remark 4 (sharpness, slack, and what the method cannot give)

(a) *The constant s.* At the regular pencil (M = α = 0), for x ∈ B^d let y be its orthogonal projection to the plane
of e_1, e_2, y = |y|(cos φ, sin φ); then dist(x, H_k) = |⟨y, q_k⟩| = |y| |cos(φ − kπ/K)|. The K angles kπ/K are π/K
apart mod π, so some k has |φ − kπ/K − π/2| ≤ π/(2K) mod π, i.e. |cos(φ − kπ/K)| ≤ sin(π/(2K)); hence
min_k dist(x, H_k) ≤ s, with equality at |y| = 1, φ = π/2 + π/(2K). So the conclusion of Proposition 3 is sharp.

(b) *Slack of (G) at the pencil* (useful for a computer-assisted proof, as in Theorem `thm:tetra`): at M = α = 0,
with the coefficients above, the left side of (G) minus t_j equals (g_i − 1)s ≥ 2cos(π/K) s; for K = 5 this is
**exactly 1/2** (E2), for K = 4 it is √2 s. Step 1 needs no slack (it holds for every configuration with
max|m_i| ≤ μ). So, by continuity, Lemma 2 applies on every small enough box of hyperplane data near the pencil.

(c) *The radius r_K is the limit of this argument.* Take α = 0 (ζ_k u_k = q_k) and, for one window k ∈ ℤ_{2K},
offsets with t_k = t_{k+K−1} = s − M and t_{k+1} = s + M; this prescribes the offsets of the three hyperplanes with
indices k, k−1, k+1 mod K (distinct as K ≥ 3), each to ±M. The two lines ⟨y,q_k⟩ = s − M and ⟨y,q_{k+K−1}⟩ = s − M of the e_1e_2-plane meet at y* with
|y*| = (s − M)/s < 1 (the half-angle between q_k and q_{k+K−1} is π/2 − π/(2K)); for d ≥ 3, y* lifts to a point
x ∈ S^{d−1} (add a component orthogonal to the plane) lying in C_k ∩ C_{k+K−1}, with
⟨x, q_{k+1}⟩ = γ_1(s − M) + γ′_1(s − M) = g(s − M) < s + M = t_{k+1} as soon as M > r_K. So for M > r_K the window k
fails, whatever γ, γ′ are used: Step 2 with this labelling cannot be applied to every window. (Whether Step 1 then
selects that window is not controlled; numerically the search of `neighbourhood.py` finds exactly this configuration
as the worst case, and shows that the conclusion itself still holds there with a large margin: F − s = M.)
Within the scheme "Step 1 by averaging + Step 2 in every window", the (M + α)-ball of radius r_K is therefore
optimal in the offset direction. A larger proved neighbourhood needs a different Step 2 (see NOTES.md).

(d) *For the moment-curve simplices* P_s of Corollary `cor:simplex` (θ_k = (k − ½)π/(d+1)), the facet hyperplanes tend
to the regular pencil as s → 0 (Lemma `lem:B-moment` and the proof of Corollary `cor:simplex`: the normals converge to
the limit normals, which are π/(d+1) apart in one plane, and the offsets tend to 0), so Proposition 3 applies to P_s
for all small s, consistently with ρ(P_s) → sin(π/(2(d+1))) from above.

## Lemma 2B (great-circle variant of Step 2)

Same setting and notation as Lemma 2, with the caps C_k = C(c_k, t_k), but without (G). For k ∈ ℤ_{2K} put
c = c_k, c′ = c_{k+K−1}, D_k = ∠(c, c′), R_k = arccos t_k, and, when 0 < D_k < π and R_k + R_{k+K−1} ≥ D_k (the two
extreme caps of the window of k meet), let

    x_k(τ) = [sin(D_k − τ) c + sin τ c′] / sin D_k,       J_k = {x_k(τ) : max(0, D_k − R_{k+K−1}) ≤ τ ≤ min(R_k, D_k)}

(the part of the shortest great-circle arc from c to c′ lying in both extreme caps; nonempty). Suppose that
0 < D_k < π for all k, and that for every k with R_k + R_{k+K−1} ≥ D_k, every j ∈ {k+1, …, k+K−2} and every x ∈ J_k,
⟨x, c_j⟩ ≥ t_j. Then some x ∈ S^{d−1} has dist(x, H_i) ≥ s for all i.

*Proof.* For a window k, the extreme caps are C_k and C_{k+K−1}; their centres are at angle D_k and their radii
are R_k and R_{k+K−1}, so they meet iff R_k + R_{k+K−1} ≥ D_k. In Step 1 of Lemma 2 the caps C_j and C_{j+K+1} are the
extreme caps C_{k+K−1} and C_k of the window k = j + K + 1, and Φ_j = R_k + R_{k+K−1} − D_k (as c_{j+1} = c_{k+K} = −c_k gives ℓ_j = π − D_k, and
β = π/2 − R). So Step 1 gives a window k whose extreme caps meet. For x = x_k(τ) ∈ J_k, since 0 < D_k < π the arc
τ ↦ x_k(τ), 0 ≤ τ ≤ D_k, is the shortest great-circle arc from c to c′ with ∠(x, c) = τ ≤ R_k and
∠(x, c′) = D_k − τ ≤ R_{k+K−1}; so x lies in both extreme caps, and by hypothesis in the K − 2 middle caps. ∎

(G) for a window implies the hypothesis of Lemma 2B for it, since J_k lies in the lens of Step 2 of Lemma 2. For a
computer-assisted proof, Lemma 2B is checkable per configuration: on J_k, ⟨x_k(τ), c_j⟩ = A cos τ + B sin τ, whose
minimum over an interval is at an end or at the critical point.

## Proposition 3B (larger neighbourhood in the offset direction)

Setting of Proposition 3 (K = d + 1 ≥ 3; signs ζ_k, orthonormal e_1, e_2, |ζ_k u_k − q_k| ≤ α, |m_k| ≤ M), but
instead of M + α ≤ r_K assume the following, with R_0 = arccos s = π/2 − π/(2K), a = 2 arcsin(α/2),
b = arccos(s − M) − R_0, V = R_0 + min(b, 2a − b), and γ_i, γ′_i, g_i as in the proof of Proposition 3:

- (H1) μ = M is admissible (Lemma 1; e.g. M ≤ 3/5 for K = 5);
- (H2) 2a + b ≤ R_0 and 2a < π/K;
- (H3) for i = 1, …, K−2:  min(γ_i, γ′_i) cos V + max(γ_i, γ′_i)(s − M) ≥ s + M + (1 + g_i) α.

Then some x ∈ S^{d−1} has dist(x, H_k) ≥ s for all k; for simplices, ρ(P) ≥ sin(π/(2(d+1))).

(H3) is implied by g_i(s − M) ≥ s + M + (1 + g_i)α, the inequality of the proof of Proposition 3, since V ≤ R_0 + b
and so cos V ≥ s − M; the gain is in cos V, which is about s + M rather than s − M when α is small.

*Proof.* Lemma 2B with ι(k) = k + 1. Fix a window k ∈ ℤ_{2K} and write c = c_k, c′ = c_{k+K−1}, q = q_k,
q′ = q_{k+K−1}, D = D_k, R = R_k, R′ = R_{k+K−1}, t = t_k, t′ = t_{k+K−1}. As in Proposition 3, |c_l − q_l| ≤ α for all
l ∈ ℤ_{2K}, so ∠(c_l, q_l) = 2 arcsin(|c_l − q_l|/2) ≤ a, and by the triangle inequality for ∠,
|D − D_0| ≤ 2a with D_0 = ∠(q, q′) = (K−1)π/K = 2R_0. Also t, t′ ∈ [s − M, s + M], so R, R′ ∈ [R_lo, R_hi] with
R_lo = arccos(s + M) and R_hi = arccos(s − M) = R_0 + b.

*Range.* By (H2), D ≥ 2R_0 − 2a ≥ R_0 + b = R_hi ≥ R, R′ > 0, and D ≤ 2R_0 + 2a < π. So 0 < D < π, and
J_k = {x(τ) : D − R′ ≤ τ ≤ R} (when R + R′ ≥ D).

*The middle caps.* Let j = k + i, 1 ≤ i ≤ K−2, (γ, γ′) = (γ_i, γ′_i), g = g_i. As q_j = γq + γ′q′,
|c_j − γc − γ′c′| ≤ (1 + g)α (as in Proposition 3), so for x = x(τ) ∈ J_k (a unit vector with ⟨x, c⟩ = cos τ and
⟨x, c′⟩ = cos(D − τ))

    ⟨x, c_j⟩ ≥ f(τ) − (1 + g)α,     f(τ) = γ cos τ + γ′ cos(D − τ).

f is a sinusoid (f = A cos(τ − φ)), so if f > 0 at both ends of an interval of length less than π, then f > 0 on the
interval (the set {f ≤ 0} is a closed arc of length π) and, as f″ = −f, f is concave there, so its minimum is at an
end. J_k has length R + R′ − D ≤ 2R_hi − D ≤ R_hi < π. So it suffices to show f ≥ s + M + (1 + g)α (> 0) at both ends.

At τ = R: 0 ≤ D − R ≤ U(R) := min(2R_0 + 2a − R, R_hi) (using D ≤ 2R_0 + 2a, and D ≤ R + R′ ≤ R + R_hi), so, as cos
decreases on [0, π], f(R) ≥ F(R) := γ cos R + γ′ cos U(R). We minimise F over R ∈ [R_lo, R_hi]. Put
R* = 2R_0 + 2a − R_hi = R_0 + 2a − b. Note R* ≥ R_0 − b ≥ R_lo (as arcsin(s+M) − arcsin s ≥ arcsin s − arcsin(s−M),
i.e. χ(M) ≥ 0).
- If a ≤ b, then R* ≤ R_hi. On [R_lo, R*], U = R_hi and F = γ cos R + γ′(s − M) decreases, so F ≥ F(R*). On
  [R*, R_hi], F(R) = γ cos R + γ′ cos(2R_0 + 2a − R) is a sinusoid; by the argument above (once the end values are
  shown positive) F ≥ min(F(R*), F(R_hi)). Here F(R*) = γ cos V + γ′(s − M) and F(R_hi) = γ(s − M) + γ′ cos V, with
  V = R* = R_0 + 2a − b = R_0 + min(b, 2a − b).
- If a > b, then U ≡ R_hi on [R_lo, R_hi] and F ≥ (γ + γ′)(s − M); here V = R_0 + b = R_hi and cos V = s − M, so
  this is again min(γ cos V + γ′(s − M), γ(s − M) + γ′ cos V).
As cos V ≥ s − M (V ≤ R_hi), min(γ cos V + γ′(s−M), γ(s−M) + γ′ cos V) = min(γ,γ′) cos V + max(γ,γ′)(s − M), which is
≥ s + M + (1 + g)α > 0 by (H3). (The positivity needed for the sinusoid argument on [R*, R_hi] holds because both end
values are at least this bound.)

At τ = D − R′ the same argument with the roles of (c, γ, R) and (c′, γ′, R′) exchanged gives the same bound, as the
expression is symmetric in γ, γ′. Hence ⟨x, c_j⟩ ≥ s + M ≥ t_j on J_k, for every window whose extreme caps meet, and
Lemma 2B applies (its Step 1 needs (H1)). ∎

## Corollary 3C (d = 4: the proved neighbourhood)

Let P ⊂ B⁴ be an affinely independent 5-point set whose facet hyperplanes, suitably numbered and signed, have normals
within α of q_k = cos(kπ/5)e_1 + sin(kπ/5)e_2 (some orthonormal e_1, e_2) and offsets |m_k| ≤ M. Then
ρ(P) ≥ sin(π/10) if

    M + α ≤ (5 − √5)/20 = 0.1381…   (Proposition 3),   or
    (α, M) ∈ [0, 0.060] × [0, 0.10] ∪ [0, 0.044] × [0, 0.15] ∪ [0, 0.029] × [0, 0.20] ∪ [0, 0.012] × [0, 0.25]
                                                                                          (Proposition 3B).

*Proof of the boxes.* (H1) holds as M ≤ 3/5. (H2) and (H3) are monotone in α in the right direction (a, V increase
with α, and cos V and −(1+g)α decrease), so it suffices to take α = α_1, the box's bound. As a function of b (M is an
increasing function of b), the left minus the right side of (H3) is decreasing for b ≤ a (it is
(g+1) cos(R_0 + b) − 2s − (1+g)α there), and concave for a ≤ b ≤ b_1 (a positive combination of cos(R_0 + 2a − b) and
cos(R_0 + b) with arguments in [0, π/2], as a ≤ π/10 and b_1 ≤ π/10), where b_1 corresponds to M_1. So it suffices to
check (H3) at α = α_1 and b ∈ {min(a_1, b_1), b_1}, for i = 1, 2, 3, plus (H2) and b_1 ≤ π/10 at (α_1, M_1). These
checks are done in `prop3b_check.py` with mpmath interval arithmetic (outward rounding; arccos/arcsin enclosures
verified by interval cosines): all pass, the smallest certified slack being 0.0054 (box 1, i = 1, 3, at M = 0.10). ∎

So in the offset direction the proved neighbourhood reaches M = 0.25 (for α ≤ 0.012), against 0.138 from
Proposition 3. The limit of Proposition 3B itself at α = 0 is M ≈ 0.292 (floating point, `v2_bound.py`-type scan,
NOTES.md). In the normal direction Proposition 3B gives nothing beyond Proposition 3.

## What is proved and what is not

- **Proved (unrefereed):** Lemma 1, Lemma 2, Lemma 2B, Propositions 3 and 3B, Addendum 3A (strictness for
  simplices) (all d ≥ 2) and Corollary 3C (d = 4):
  the regular pencil of d+1 hyperplanes has an explicit neighbourhood (M + α ≤ r_K, enlarged in the offset direction
  by Proposition 3B) in which max_{S^{d−1}} min_k dist(x, H_k) ≥ sin(π/(2(d+1))); hence Conjecture `conj:simplex`
  holds for every simplex whose facet hyperplanes lie in that neighbourhood. For d = 4 the radius is
  (5 − √5)/20 = 0.1382, and offsets up to 0.25 are allowed when α ≤ 0.012 (Corollary 3C); for d = 3, r_4 is the
  paper's 0.1585.
- **Exactly checked:** all numerical constants of Lemma 1 and Proposition 3 (E1–E8 in `exact_checks.py`, sympy and
  Fractions). **Rigorously checked by interval arithmetic:** the four boxes of Corollary 3C (`prop3b_check.py`).
- **Not proved:** that the pencil is the only near-extremal configuration for d = 4, any global statement for d ≥ 4,
  and any quantitative strictness (a bound ρ ≥ s + D·r in terms of the distance r of the simplex from a 2-flat;
  NOTES.md Section 5 has floating-point values of (ρ − s)/r only). Addendum 3A gives strictness, without a rate.
- Proposition 3 should be checked by the referee before it is used (a referee agent is not available in this session).
