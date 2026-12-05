# Concentration (Q1): the "1-parameter ⇒ pencil" reduction, lattices, circles, and why the general case is Danzer-like

Started 2026-12-04 (research subagent session) as steps 2–4 of `../near_pencil/NOTES.md`, Section 5. Repository commit
`6bf74ae`; nothing outside this folder was edited. Nothing here is refereed (no referee agent was launched in this
session, by instruction) and nothing is a certificate.

Status labels. **PROVED (unrefereed)**: complete proof below, not checked by the `referee` agent (it must be before
the result is used). **HEURISTIC**. **CONJECTURE**. **EVIDENCE (FLOATING POINT)**: numerics only.
Results imported from `../near_pencil/NOTES.md` (Q1, Q1', Q2, Q3, P2, P3, P4, P5, W, H1–H5, E1–E3) and from
`../two_clusters/NOTES.md` (R, E) are named by their labels there; nothing from the archive is used. The only external
fact used in proofs is Tarski's plank theorem for the disc, exactly as in `../near_pencil/NOTES.md` (paper1,
Section 1, line 65): *if slabs of widths `w_i` cover a disc of diameter `D`, then `sum w_i >= D`.* Literature in
Section 5 was looked up in this session; every reference listed there was opened (what was read is stated).

Notation as in `../near_pencil`: `B` closed unit disc, `e(t) = (cos t, sin t)`, `D(z,r)` closed disc,
`S(L,w)` slab of half-width `w` about `L`, `rho = rho(P)`. A line is `L(ψ,m) = {y : <y, e(ψ)> = m}`, `(ψ,m) ~ (ψ+π,-m)`;
`σ_p(ψ) = <p, e(ψ)>`; `L(ψ,m)` contains `p` iff `σ_p(ψ) = m`.

## 0. Summary

| # | Statement | Status |
|---|---|---|
| A1 | **Strong near-pencil ⇒ concentration.** If `n^2 rho <= C`, all but `δ n^2` spanned lines pass within `u_n -> 0` of a point `c_n ∈ B`, and `δ < 1/(5C)`, then some disc of radius `ω_n sqrt(u_n)` (any `ω_n -> ∞` with `ω_n sqrt(u_n) -> 0`) contains `>= min(1/2, sqrt(2/C - 10δ) - o(1)) n` points. Finite-`n` version with explicit constants. | PROVED (unrefereed) |
| F | **Fat points concentrate** (second half of H3(a), any curve `Γ`): if `m` points have `|Z_p| >= τ` (`Z_p` = normals where `σ_p` is within `u` of `Γ`), then `>= m τ^2/(2π^2)` of them lie within `2u/sin(τ^2/(4π))` of one of them | PROVED (unrefereed) |
| Wk | **Lemma W for `k` narrow double wedges** (Tarski form): if every `p` sees all other points within `k` arcs of directions of length `α`, then `rho >= 1/(kn) - 2 sin(α/2)`; density version A2 | PROVED (unrefereed), elementary |
| A2 | H3(a) for a general curve `Γ`: if `n^2 rho <= C` and all but `δn^2` lines are good, a fraction `>= sqrt(2(1 - a)/C - 2δ) - o(1)` of the points is *not* `(k, a/(kn))`-thin | PROVED (unrefereed) |
| A3 | H3(a) in general (non-thin ⇒ near the envelope of `Γ` ⇒ concentration) | OPEN; reduction and obstruction in Section 1.4 (HEURISTIC) |
| P3★ | **Affine lattices** (extends P3): `P ⊂ w + MZ^2`, reduced basis `|m1| <= |m2| <= 1` ⇒ `rho(P) >= (sqrt3/(32 sqrt2)) |m1| |m2|^2`; a fraction `θ` of the lattice points of `B` (`|m2| <= 1/2`) gives `n^2 rho >= 0.0383 (πθ/4)^2/|m1| >= 0.0082 θ^2 sqrt(n)` | PROVED (unrefereed); checked numerically (E7) |
| B1 | odd regular `n`-gon on a circle of radius `R` about `c`: `rho >= R sin(π/(2n))` (so `n^2 rho >= (π R/2 - o(1)) n`); general circle sets: `rho >= R sin(γ/2)` with `γ` = distance of the chord angles from antipodality | PROVED, trivial (E8 matches to 4 digits) |
| B2 | local Tarski: `#{spanned lines meeting D(z, t + rho)} >= t/rho` whenever `D(z,t) ⊂ B`; on a circle this is a pair-correlation condition between `A` and `A + π`; it is satisfied by bounded-density limits, so counting arguments of this kind cannot prove Q3 | PROVED (statement) / HEURISTIC (remark) |
| B3 | two parallel lines: covering ⟺ every convex combination `(1-λ)A + λB` is `O(ε)`-dense (`λ` in a range); points on two *crossing* lines can form near-optimal "X-clusters" at the crossing (`n^2 rho = O(log n)` by a two-geometric-progression construction) | PROVED (equivalence, elementary) / HEURISTIC (X-cluster value) |
| T | abstract line sets: the triangular line arrangement covers `B` with `N` lines of half-width `ε`, `N ε -> 2` (pencil: `π/2`; Tarski: `>= 1`), without any 1-parameter non-parallel structure; it is excluded for *spanned* lines only by P5 | PROVED, elementary |
| E7–E9 | lattices (P3★ bound holds with room), circles (odd polygons `n rho = R π/2` exactly; even polygons, random and additive angle sets on a fixed circle grow, slowly and irregularly for even polygons) | EVIDENCE (FLOATING POINT) |
| Lit | finite/infinite dense forests and Danzer's problem: the pure "vertex-set" version of H3(b) is a Danzer-type problem that is open; Alon's forests show `ε^{-1-o(1)}` visibility is achievable for arbitrary point sets | literature (opened; Section 5) |

Verdict: the "1-parameter ⇒ pencil" reduction is now a theorem **in the pencil case** (A1: the hypothesis of a strong
Q2 implies Q1, with scale `n^{-1/2+o(1)}` instead of the conjectured `A/n`), and half of it (F, A2) for a general
Lipschitz curve. The remaining step for general curves (A3) is a statement about points near the envelope of the
line family, which I could not close. Item (b): the lattice case is closed for all fine affine lattices (P3★); the
circle and few-lines cases are genuinely 2-dimensional and reduce to a structured (product-set) Danzer-type
problem; I proved only trivial special cases (B1) and found that two crossing lines admit near-optimal concentrated
"X-clusters" (consistent with Q1). Item (c): no unconditional result; Section 3 explains why the available counting
tools (Tarski, local Tarski, boundary arcs) are all satisfied, up to constants, by bounded-density configurations.

## 1. H3(a): "1-parameter ⇒ pencil"

### 1.1 Setting

`g : R -> R` continuous with `g(ψ + π) = -g(ψ)`, so `Γ = {L(ψ, g(ψ))}` is a well-defined 1-parameter family of lines (the
pencil through `c` is `g = σ_c`). For `u > 0` call a spanned line `L(ψ,m)` **good** if `|m - g(ψ)| <= u` (same normal;
a dual distance `w` with `g` `Λ`-Lipschitz gives this with `u = (1 + Λ) w`). For `p ∈ P` put
`h_p = σ_p - g` and `Z_p = {ψ ∈ R/πZ : |h_p(ψ)| <= u}` (well defined: `h_p(ψ+π) = -h_p(ψ)`). If `L(ψ, m) ∋ p` is good,
then `ψ ∈ Z_p` (as `m = σ_p(ψ)`).

For the pencil `g = σ_c`: `h_p = σ_{p-c} = |p - c| cos(ψ - θ_p)`, and a line through `p` is good iff it passes within
`u` of `c`.

### 1.2 Theorem A1 (pencil case) — PROVED (unrefereed)

**Theorem A1.** Let `P ⊂ B`, `|P| = n >= 2`, `ρ = rho(P) <= 1`, `c ∈ B`, `δ >= 0`, `0 < u <= 1`, and suppose that at most `δ n^2`
spanned lines have distance `> u` from `c`. Let `0 < u < d <= 2` and `u < d' <= 2`. Then

* either `|P ∩ D(c, d)| >= n/2`,
* or `M := |P ∩ D(c, d')|` satisfies `M^2 >= 2(1 - ρ - η)/ρ - 10 δ n^2`, where `η = u + 4(u + 2u/d)/(d' - u)`.

*Proof.* Call the lines at distance `<= u` from `c` good, the others exceptional. The exceptional degrees sum to at
most `2δn^2`, so at most `n/2` points have exceptional degree `> 4δn` (if `δ = 0`, none); let `P'` be the others,
`|P'| >= n/2`. If `P' ⊂ D(c,d)` the first alternative holds. Otherwise fix `p ∈ P'` with `|p - c| > d` and let `ℓ` be
the line `pc`.

*Step 1 (one line).* Let `q ≠ p` with `pq` good, and `β` the angle between `pq` and `ℓ`. As `p` lies on both lines,
`dist(c, pq) = |p - c| sin β`, so `sin β <= u/d`, and `dist(q, ℓ) = |q - p| sin β <= 2u/d =: h`. Hence
`Q := {q ∈ P : dist(q, ℓ) <= h}` contains `p` and all but at most `4δn` points.

*Step 2 (collapse).* Sort the spanned lines `L = q_1 q_2`: (d) an endpoint outside `Q`: at most `4δn · n`; (c) both
endpoints in `Q`, exceptional: at most `δ n^2`; (b) both endpoints in `Q ∩ D(c,d')`, good: at most `C(M,2) <= M^2/2`;
(a) the rest: good, both endpoints in `Q`, one of them, `q`, with `|q - c| > d'`. For `L` in (a), let `c'` be the foot
of `c` on `L` (`|c' - c| <= u`), so `|q - c'| > d' - u > 0`. Let `x ∈ B ∩ S(L, ρ)` and `y` its foot on `L`
(`|y| <= 1 + ρ <= 2`). Write `y = c' + t(q - c')`; then `|y - c'| <= |y| + |c| + u <= 4` (as `|c| <= 1`, `u <= 1`), so
`|t| <= 4/(d' - u)`. The signed distance `s` to `ℓ` is affine and
`|s(c')| <= |c' - c| <= u` (as `c ∈ ℓ`), `|s(q)| <= h`, so
`dist(y, ℓ) = |(1-t) s(c') + t s(q)| <= (1 + |t|) u + |t| h <= u + 4(u + h)/(d' - u) = η`, and
`dist(x, ℓ) <= ρ + η`. So all lines of class (a) are covered, inside `B`, by the single slab `S(ℓ, ρ + η)`.

*Step 3 (Tarski).* `B` is covered by `S(ℓ, ρ + η)` and at most `M^2/2 + 5δn^2` slabs of half-width `ρ`, so
`2(ρ + η) + 2ρ(M^2/2 + 5δn^2) >= 2`, which is the second alternative. ∎

**Corollary A1'.** Let `n^2 rho(P_n) <= C`, `c_n ∈ B`, `δ < 1/(5C)`, and suppose all but `δn^2` spanned lines of
`P_n` pass within `u_n` of `c_n`, where `u_n -> 0`. Let `ω_n -> ∞` with `r_n := ω_n sqrt(u_n) -> 0`. Then for large `n`

    |P_n ∩ D(c_n, r_n)| >= min( 1/2, sqrt(2/C - 10δ) - o(1) ) n.

*Proof.* Take `d = d' = r_n` in A1: `η <= u + 4(u + 2u/r_n)/(r_n - u) = O(u_n^{1/2}) + O(1/ω_n^2) -> 0`, and
`ρ <= C/n^2`, so `M^2/n^2 >= 2(1 - o(1))/C - 10δ`. ∎

*Remarks.* (1) This is H3(a) for the pencil family, i.e. **a strong form of Q2 implies Q1**: Q2 asks for `c n^2` lines
near one point; here all but `δ n^2` lines must be, with `δ < 1/(5C)`. The fraction `sqrt(2/C)` is better than the
`2/C` of P2'. (2) Scale: the radius is `n^{-1/2+o(1)}` when `u_n ≍ 1/n`, not the conjectured `A/n` (Q1'). The loss is
in Step 2: points of `Q` at distance `d'` from `c` along `ℓ` give lines that are only `≈ (u + h)/d'` close to `ℓ`.
Rings of radius `α/n` (`../near_pencil` E1) satisfy the hypothesis with `δ = 0`, `u = α/n` and are concentrated at
scale `α/n`, so A1 is consistent with Q1' but does not prove it. (3) Step 1 is the only place where the pencil
structure is used: *from a far point `p` with few exceptional lines, all good lines through `p` are within `u/d` in
angle of the single line `pc`.* For a general curve `Γ` there are several `Γ`-lines through `p`, and none of them
need pass near a common point; this is the obstruction in 1.4.

### 1.3 Fat points, thin points (any curve Γ) — PROVED (unrefereed)

**Lemma F (fat points concentrate).** Let `F ⊂ P`, `|F| = m >= 1`, `τ ∈ (0, π]`, and `|Z_p| >= τ` (Lebesgue measure in
`R/πZ`) for all `p ∈ F`. Then some `p ∈ F` has at least `m τ^2/(2π^2)` points `q ∈ F` (including itself) with
`|p - q| <= 2u / sin(τ^2/(4π))`.

*Proof.* By Cauchy–Schwarz on `R/πZ` (measure `π`),
`sum_{p,q ∈ F} |Z_p ∩ Z_q| = ∫ (sum_p 1_{Z_p})^2 >= (sum_p |Z_p|)^2/π >= m^2 τ^2/π`, so some `p` has
`sum_q |Z_p ∩ Z_q| >= m τ^2/π`. With `τ' = τ^2/(2π)`, each term is `<= π`, so
`sum_q |Z_p ∩ Z_q| <= π #{q : |Z_p ∩ Z_q| >= τ'} + m τ'`, whence `#{q : |Z_p ∩ Z_q| >= τ'} >= mτ^2/(2π^2)`. For such
`q`, on `Z_p ∩ Z_q`: `|σ_{p-q}(ψ)| = |h_p(ψ) - h_q(ψ)| <= 2u`. Write `p - q = s e(θ)`, `s = |p-q|`. If `s > 2u`, the set
`{ψ ∈ R/πZ : |cos(ψ - θ)| <= 2u/s}` has measure `2 arcsin(2u/s)`, which must be `>= τ'`; so `s <= 2u/sin(τ'/2)`. ∎

**Lemma Wk (narrow double wedges, Tarski form).** Let `P ⊂ B`, `|P| = n >= 2`, and suppose that for every `p ∈ P` the
directions of the lines `pq` (`q ∈ P \ {p}`) lie in at most `k` closed arcs of `R/πZ` of length `α`. Then
`kn (rho(P) + 2 sin(α/2)) >= 1`, i.e. `rho(P) >= 1/(kn) - 2 sin(α/2)`.

*Proof.* For each `p` and each of its arcs, let `ℓ_{p,i}` be the line through `p` whose direction is the arc's midpoint.
Let `L` be a spanned line through `p` with direction in arc `i`, `x ∈ B ∩ S(L, ρ)`, `y` the foot of `x` on `L`.
Then `|y - p| <= |x - p| <= 2` (`p ∈ L`), so `dist(y, ℓ_{p,i}) <= 2 sin(α/2)` and `dist(x, ℓ_{p,i}) <= ρ + 2 sin(α/2)`.
So `B` is covered by `kn` slabs of half-width `ρ + 2 sin(α/2)`; Tarski. ∎

(For `k = 1` this is much weaker than Lemma W, `rho >= 1 - 6 sin α`, which uses the global structure. Whether
`rho >= c_k - C_k α` holds with `c_k` independent of `n` is a CONJECTURE: the hypothesis forces a hierarchy of at most
`≈ k` levels of "needles", which should give `O_k(1)` effective lines; not written out.)

**Theorem A2 (thin points cannot cover).** In the setting of 1.1, let `rho(P) <= C/n^2`, let at most `δn^2` spanned lines
be not good, and call `p` *(k, α)-thin* if `Z_p` is covered by `k` arcs of length `α`. If `α <= a/(kn)`, then at least
`n sqrt(max(0, 2(1 - a - kC/n)/C - 2δ))` points are not `(k,α)`-thin.

*Proof.* Let `T` be the thin points and `m = n - |T|`. A good line through `p ∈ T` has normal in `Z_p`, hence
direction in one of `k` arcs of length `α`; as in Wk its slab is inside `S(ℓ_{p,i}, ρ + 2 sin(α/2))` on `B`. Lines with
both endpoints outside `T`: at most `m^2/2`; not good: at most `δn^2`. Tarski:
`k|T|(ρ + 2 sin(α/2)) + ρ(m^2/2 + δ n^2) >= 1`. With `|T| <= n`, `2 sin(α/2) <= α <= a/(kn)` and `ρ <= C/n^2`:
`kC/n + a + C(m^2/(2n^2) + δ) >= 1`, i.e. `m^2/n^2 >= 2(1 - a - kC/n)/C - 2δ`. ∎

For the pencil `g = σ_c`, `Z_p` is one arc of length `2 arcsin(u/|p-c|)` (if `|p - c| > u`): `p` is `(1, α)`-thin iff
`|p - c| >= u/sin(α/2)`, and `τ`-fat iff `|p - c| <= u/sin(τ/2)` (roughly). With `u = A/n`: thin means
`|p - c| >~ 2A/a` (a *constant*), fat means `|p - c| <~ A/(τ n)`. A2 + F alone therefore leave the whole range
`A/n << |p - c| << 1` uncontrolled; Theorem A1 bridges it in the pencil case by the combinatorial Step 1 instead of
counting.

### 1.4 General Γ: where it stops (HEURISTIC; A3 OPEN)

Let `E(ψ) = g(ψ) e(ψ) + g'(ψ) e'(ψ)` be the envelope of `Γ` (for `g ∈ C^1`; `E ≡ c` for the pencil). For
`p ∈ L(ψ, g(ψ))`, `p = g e + t e'`, one has `h_p(ψ) = 0` and `h_p'(ψ) = t - g'(ψ)`: **the slope with which `σ_p` crosses
`Γ` at `ψ` is the distance from `p` to `E(ψ)` along that line.** So a point is thin with `α ≈ 2u/dist(p, E)` and `k` = the
number of `Γ`-lines through it (bounded by `1 + π sup|h_p''|/(2 dist)`), and non-thin points are within `O(u n)` of `E`
when `u ≍ 1/n`: a constant distance, as in the pencil case. To finish one needs an analogue of Step 1 of A1: a far
point `p` with few exceptional lines puts almost all points near the `k` `Γ`-lines through `p`; repeating at a second far
point gives "near `O(k^2)` points or near one common `Γ`-line"; lines from a blob at `b` to points spread along a
`Γ`-line are good only if `Γ` contains a pencil piece at `b` (`E ≈ b` on an interval), so for a curve `E` without such
pieces most of those pairs are exceptional. I expect this to give A3 for `g ∈ C^2` with `E` having no constant
pieces, with a conclusion of the type "positive fraction within `o(1)` of a point of `E`", but the case analysis
(blob sizes depend on angles between `Γ`-lines, which may be small) is not done. **Not proved.**

## 2. Item (b): lattices, circles, few lines

### 2.1 Affine lattices — PROVED (unrefereed)

**Facts on reduced bases** (elementary; proof included). Every lattice `MZ^2` (`det M ≠ 0`) has a basis `m1, m2` with
`|m1| <= |m2|` and `|m1·m2| <= |m1|^2/2` (*reduced*). *Proof.* Let `m1` be a shortest nonzero vector and `m2` a shortest
lattice vector not in `R m1`; minimality of `|m2|` against `m2 - k m1` gives `|m1·m2| <= |m1|^2/2`. If `{m1, m2}` were not a
basis, some lattice point `y = α m1 + β m2` with `|α|, |β| <= 1/2`, `β ≠ 0` would exist (reduce the coefficients of a
lattice point outside `Z m1 + Z m2` modulo 1; `β = 0` would give a nonzero lattice vector `α m1` shorter than `m1`), and
`|y|^2 <= (α^2 + |αβ|)|m1|^2 + β^2|m2|^2 <= (3/4)|m2|^2 < |m2|^2`, contradicting the choice of `m2`. ∎ For a reduced
basis: `|x1 m1 + x2 m2|^2 >= (x1^2|m1|^2 + x2^2|m2|^2)/2` (as `2|x1 x2 m1·m2| <= |x1||m1| |x2||m2|`), and
`det = |m1||m2| sin φ >= (sqrt3/2)|m1||m2|` (`|cos φ| <= 1/2`).

**Proposition P3★.** Let `Λ = w + MZ^2` with reduced basis `M = [m1 m2]`, `|m1| <= |m2| <= 1`, and `P ⊂ Λ ∩ B`,
`|P| >= 2`. Then `rho(P) >= c0 |m1| |m2|^2`, `c0 = sqrt3/(32 sqrt2) ≈ 0.0383`.

*Proof.* A spanned line through `w + Mu`, `w + Mv` (`u ≠ v ∈ Z^2`): write `v - u = k(d1, d2)`, `(d1,d2)` primitive,
`(a, b) = (d2, -d1)`, `c = a u1 + b u2 ∈ Z`; in coordinates `x = w + Mξ` the line is `{a ξ1 + b ξ2 = c}`, and
`dist(x, L) = |aξ1 + bξ2 - c| / |M^{-T}(a,b)|`. For `2×2` matrices `M^T J M = det(M) J` (`J` the rotation by `π/2`),
so `M^{-T} = J M J^T/det M` and `|M^{-T}(a,b)| = |M(d1,d2)|/|det M| <= 2/|det M|` (as `|k||M(d1,d2)| = |M(v-u)| <= 2`).
By the reduced-basis inequality, `|d2||m2| <= sqrt2 |M(d1,d2)| <= 2 sqrt2`, so `|a| <= A* := floor(2 sqrt2/|m2|)`
(`>= 2` as `|m2| <= 1`). Put `η = 1/(4A*) >= |m2|/(8 sqrt2)` (`η <= 1/8`).
*Test point.* Let `t = M^{-1}w`, `ξ0 = -round(t) ∈ Z^2`, `s = t + ξ0 ∈ [-1/2, 1/2]^2`, `σ_i = -sgn(s_i)` (`+1` if `s_i = 0`),
`ξ = ξ0 + (σ1 η, σ2/2)` and `x = w + Mξ = M(s + (σ1 η, σ2/2))`. Both coordinates of `s + (σ1η, σ2/2)` are in
`[-1/2, 1/2]`, so `|x| <= (|m1| + |m2|)/2 <= 1`: `x ∈ B`.
*Parity.* `aξ1 + bξ2 - c = I + aσ1η + bσ2/2` with `I ∈ Z`. If `b` is odd, `I + bσ2/2 ∈ Z + 1/2` and `|aη| <= 1/4`,
so `|·| >= 1/4`. If `b` is even, `a` is odd (primitive), `I + bσ2/2 ∈ Z`, and `|aη| <= 1/4`, so `|·| >= |a|η >= η`.
So `dist(x, L) >= η |det M|/2 >= (|m2|/(8 sqrt2)) (sqrt3/2)|m1||m2| / 2 = c0 |m1||m2|^2` for every spanned line. ∎

**Corollary P3★'.** If moreover `|m2| <= 1/2` and `|P| = n >= θ |Λ ∩ B|`, then
`n^2 rho(P) >= c0 (πθ/4)^2/|m1| >= 0.0082 θ^2 sqrt(n)`.

*Proof.* The tiles `y + M[-1/2,1/2)^2` (`y ∈ Λ`) tile the plane, have area `det` and lie within `(|m1|+|m2|)/2 <= |m2|` of
`y`. Tiles of `y ∈ Λ ∩ B` are disjoint and inside `D(0, 1 + |m2|)`; tiles meeting `D(0, 1 - |m2|)` have `y ∈ B`. So
`π(1-|m2|)^2/det <= |Λ ∩ B| <= π(1+|m2|)^2/det`, i.e. `θπ/(4 det) <= n <= 9π/(4 det)`. Then
`n^2 rho >= c0 n^2 |m1||m2|^2 >= c0 n^2 det^2/|m1| >= c0 (θπ/4)^2/|m1|` (`det <= |m1||m2|`), and
`|m1|^2 <= |m1||m2| <= (2/sqrt3) det <= (2/sqrt3)(9π/4)/n`, i.e. `|m1| <= 2.86/sqrt(n)`. ∎

So P3' extends to every translate of every affine lattice whose reduced basis has `|m2| <= 1/2` (constants are
crude; the square lattice gives `c0 = 0.038` vs P3's `1/16`). Skewed lattices are *worse*: `n^2 rho >~ 1/|m1|` can be
much larger than `sqrt n`. Not covered: `|m2| > 1/2` with `n -> ∞` (then `Λ ∩ B` lies on at most 5 parallel lines
along `m1`, each an arithmetic progression of step `|m1|`): a "few parallel lines" case (2.3). For two such rows the
midline argument of 2.3 gives `n^2 rho >~ n`; for 3–5 rows the other row pairs interfere and I have no proof.

### 2.2 One circle

**B1 (trivial).** If `P` lies on the circle of radius `R` about `c ∈ B`, at angles `A`, the chord `ab` is at distance
`R |cos((b - a)/2)| = R |sin((b - a - π)/2)|` from `c`, so `rho(P) >= R sin(γ/2)`,
`γ = min_{a ≠ b} dist_{R/2πZ}(b - a, π)`. For the regular `n`-gon with `n` odd, `γ = π/n`:
`rho >= R sin(π/(2n))`, `n^2 rho >= (πR/2 - o(1)) n`. (E8: measured `n L = R π/2` to 4 digits for `n = 17, …, 97`, maximiser at `c`.)

**B2 (local Tarski; any `P`).** If `D(z, t) ⊂ B` then at least `t/rho` spanned lines meet `D(z, t + rho)`: the others
cover no point of `D(z,t)`, and Tarski applies to `D(z,t)`. On a circle about `c = z` this says: for every `t`,
`#{(a,b) ∈ A^2, a<b : R|sin((b-a-π)/2)| <= t + ρ} >= t/ρ` — a lower bound on the pair correlation of `A` with
`A + π` at every scale `>= ρ`. *Remark (HEURISTIC, why this cannot prove Q3):* if the points have density `<= M` at all
scales `>= 1/n`, the number of pairs whose line meets `D(z, t)` is `≍ t n^2` (a point at distance `r` from `z` sees
`D(z,t)` in an angle `≍ t/r`, and `∫ dμ(p)/|p - z| < ∞` for bounded densities), matching B2 up to constants. The same
holds for the boundary-arc count (`../two_clusters` E) and for area counts. So every counting bound used so far is
satisfied, up to constants, by "spread" configurations; Q1 needs an arithmetic/structural input (as in P3, B1).

*Why one circle should be impossible (HEURISTIC).* A cluster of radius `r_n -> 0` on a fixed circle is nearly
collinear (its chords have directions within `≈ r_n/R` of one tangent direction), so it cannot act as a pencil;
Q1 together with "a cluster that matters must have many directions" (P4, H4) would give `n^2 rho -> ∞` for every
sequence on one fixed circle. CONJECTURE B: `n^2 rho(P_n) -> ∞` for points on a fixed circle (any angles). E8/E9 are
consistent but weak: regular even polygons grow slowly and irregularly (`R = 0.5`: 14.4, 21.4, 21.6, 25.8, 27.2,
26.9 for `n = 32 … 192`).

### 2.3 Few lines

*Two parallel lines* `y = 0`, `y = 1` (after an affine map; for points of `B` take the strip between them), points
`(a, 0)`, `a ∈ A`, and `(b, 1)`, `b ∈ B'`. The line through `(a,0)`, `(b,1)` meets the height `y = λ` at
`(1-λ)a + λb`. So `x = (ξ, λ)` with `0 < λ < 1` is within `ε` of a cross line iff `dist(ξ, (1-λ)A + λB') <= ε'` with
`ε' ≍ ε` (the cross lines have slopes bounded below inside `B`). Hence: **`rho <= ε` forces every convex combination
`(1-λ)A + λB'` (`λ ∈ [λ0, 1-λ0]`) to be `O(ε)`-dense** in an interval of length `≍ 1`, i.e. every projection of the
product set `A × B'` in a range of directions has no gap `>> ε`. This is the "empty strip" (largest empty corridor)
question for product sets. Easy consequences: for `A, B'` arithmetic progressions of step `h` (rows of a lattice),
at `λ = 1/2` the set is `(a0+b0)/2 + (h/2)Z`, so the midline point halfway between two of these is at distance
`>= c h` from all cross lines (and `>= 1/4`-ish from the two rows): `rho >= c' h`, `n^2 rho >~ n`. For general `A, B'`
the question is: can `|(1-λ)A + λB'|_ε ≍ |A||B'|` hold for *all* `λ` in a range with `ε ≍ 1/(|A||B'|)`? Lattice-like
sets fail at rational `λ` (resonance), random sets fail by coupon-collector (`log`); I have no proof that every pair
fails (OPEN; it is a product-set special case of the Danzer-type problem of Section 5).

*Two crossing lines: X-clusters (HEURISTIC).* Points `s e_1` (`s ∈ A`) and `t e_2` (`t ∈ B'`) near the crossing `0`,
`|s|, |t| <= r`. The cross line through them has direction determined by `t/s` and passes within `r` of `0`, so the
cross lines form a pencil at `0` (up to `r`) with direction set `{arctan(t/s)}` (both signs). Taking `|A|`, `|B'|`
geometric progressions `±r q^i` and `±r q^{(n/4) j}` makes the ratios a full geometric progression with `≍ n^2/16`
terms; choosing the range `[e^{-T}, e^T]` with `T ≍ log n` gives direction gaps `≍ T/n^2`, so `n^2 rho = O(log n)`
(if `r = o(1/n^2)`), and non-uniform (density `∝ 1/cosh`) difference sets would remove the log if realisable (same
question as F3 of `../two_clusters`). So points on two crossing lines can be nearly optimal **only by concentrating at
the crossing** — consistent with Q1, and showing that for lines the right conjecture is "concentration at a crossing
point", not "`n^2 rho -> ∞`".

## 3. Item (c): unconditional statements

No unconditional result was obtained. What is true and what blocks:

* **T (abstract line sets cover efficiently without pencils; PROVED, elementary).** The triangular arrangement (three
  families of parallel lines at `120°`, spacing `s`, concurrent in triples) cuts the plane into equilateral triangles of
  height `s`, whose points are within the inradius `s/3` of the lines. With `ε = s/3`, about `3 · 2/s = 2/ε` lines meet
  `B`: `N ε -> 2`, against Tarski's `N ε >= 1` and the pencil's `N sin(π/(2N)) -> π/2`. Its dual vertex set is three
  vertical segments (`ψ` fixed, `m` varying), not a curve `m = g(ψ)`. *For spanned lines* this is excluded by P5 (a
  direction carries `<= n/2` spanned lines), and more generally parallel classes of spanned lines are short. So any
  proof of Q1 must use the spanned structure (P5-type constraints, or: the lines through each point form a pencil of
  `n - 1` lines), not just bounded multiplicity of the covering — H1/H3 should be read with this in mind.
* **Q3 for bounded densities.** "If `mu_{P_n} -> mu` with a bounded density then `n^2 rho -> ∞`" would exclude e.g.
  `≍ sqrt n` small clusters spread uniformly (E4 of `../near_pencil`: grows) and random sets (`≈ 11 log n`). All
  counting arguments available (Tarski, local Tarski B2, boundary arcs, area) are satisfied by such limits up to
  constants (B2 remark), so a proof needs a genuinely new input.
* **Random sets (a rigorous H1 is plausible; NOT done).** For `n` i.i.d. uniform points and a fixed `x`, in polar
  coordinates about `x` a pair `(p_i, p_j)` covers `x` at level `ε` iff `|sin(θ_i - θ_j)| <= ε|p_i - p_j|/(r_i r_j)`; a
  point at distance `r` from `x` forbids an angular window `≍ ε/r` to the others, and `E[1/r] < ∞`, which suggests
  `P(x uncovered) >= exp(-K n^2 ε)`; a second moment over `≍ ε^{-2}` well-separated test points would then give
  `n^2 rho >= c log n` w.h.p. The second moment needs the dependence between test points on a common line, which I did
  not control. (Proof plan only; HEURISTIC.)
* **Partial concentration `>= n^α` points in a disc of radius `A/n`.** No argument found; even "some pair within
  `A/n`" (`α = 0`, two points) seems to need excluding separated spread configurations, i.e. the same problem.

## 4. Experiments (EVIDENCE, FLOATING POINT)

`rho_bb` from `../near_pencil` (loaded by `_load.py` without writing bytecode): it returns `L` attained at a point of `B`
with `rho ∈ [L, L(1 + tol)]` up to rounding, `tol = 1%`. Machine: 4 cores (shared), Python 3.13.18, NumPy 2.5.3.

**E7. Affine lattices vs P3★** (`exp_lattice.py`, `log_lattice.txt`, 34 s). All lattice points of `B`.

| lattice (reduced `m1`, `m2`) | n | L | P3★ bound | bound/L | n^2 L | n^2 L |m1| |
|---|---|---|---|---|---|---|
| square 0.2 | 78 | 8.81e-3 | 3.06e-4 | 0.035 | 53.6 | 10.7 |
| square 0.15 | 140 | 4.06e-3 | 1.29e-4 | 0.032 | 79.5 | 11.9 |
| rect 0.1 × 0.3 | 107 | 6.02e-3 | 3.45e-4 | 0.057 | 68.9 | 6.9 |
| rect 0.06 × 0.4 | 134 | 5.24e-3 | 3.67e-4 | 0.070 | 94.1 | 5.7 |
| hexagonal 0.2 | 88 | 6.77e-3 | 3.06e-4 | 0.045 | 52.4 | 10.5 |
| skew (0.124, 0.308) | 85 | 7.00e-3 | 4.49e-4 | 0.064 | 50.6 | 6.3 |
| rect 0.04 × 0.5 | 148 | 6.12e-3 | 3.83e-4 | 0.063 | 134.1 | 5.4 |

The bound holds with a factor 15–30 to spare, and `n^2 L |m1|` stays in `[5, 12]`, consistent with Corollary P3★'
(`n^2 rho >~ 1/|m1|`); skewed lattices have larger `n^2 rho` at comparable `n`.

**E8. One fixed circle** (`exp_circle.py`, `log_circle.txt`, 3.3 min). `n^2 L`:

| family | R | n=16 | 17 | 32 | 33 | 64 | 65 | 96 | 97 |
|---|---|---|---|---|---|---|---|---|---|
| regular | 1 | 12.0 | 26.7 | 16.4 | 51.8 | 20.0 | 102.1 | 27.0 | 152.4 |
| random (seed 1) | 1 | 50.8 | 57.3 | 151.2 | 77.7 | 108.4 | 111.8 | 93.6 | 95.6 |
| random (seed 2) | 1 | 69.9 | 32.8 | 38.6 | 41.1 | 84.9 | 44.5 | 63.6 | 65.0 |
| additive angles | 1 | 28.0 | 31.6 | 47.7 | 50.7 | 66.6 | 68.6 | 79.3 | 81.0 |
| regular | 0.5 | 8.1 | 13.3 | 14.4 | 25.9 | 21.4 | 51.1 | 21.6 | 76.2 |
| random (seed 1) | 0.5 | 28.3 | 32.0 | 83.0 | 44.8 | 62.7 | 64.7 | 64.1 | 65.4 |
| random (seed 2) | 0.5 | 44.7 | 26.4 | 28.3 | 30.0 | 49.6 | 36.4 | 40.4 | 41.2 |
| additive angles | 0.5 | 22.2 | 25.1 | 42.4 | 45.1 | 55.4 | 57.1 | 72.5 | 74.0 |

Odd regular polygons: `n L = π R/2` to 4 digits, maximiser at the centre (B1 is sharp for them). "Additive angles"
(the O2 basis on a *fixed* circle — not a cluster) grows steadily (≈ `n^{1/2}`). Random angle sets are erratic
(seed-dependent), mostly 30–110.

**E9. Even regular polygons, larger n** (`exp_circle_even.py`, `log_circle_even.txt`, 9.4 min). `n^2 L` for
`n = 32, 64, 96, 128, 160, 192`: `R = 0.5`: 14.4, 21.4, 21.6, 25.8, 27.2, 26.9; `R = 0.3`: 13.9, 17.1, 23.8, 23.7,
28.5, 24.8. Growth is slow and non-monotone; over this range these are *not clearly unbounded* (as for the rings of
`../near_pencil` E3'), though always ≥ 3× the concentrated values (5–6). Conjecture B rests on the heuristic of 2.2.

## 5. Literature (looked up 2026-12-04; only items opened are listed)

* N. Alon, *Uniformly discrete forests with poor visibility*, preprint dated August 19, 2017 (PDF from the author's
  Princeton page, `web.math.princeton.edu/~nalon/PDFS/forest2.pdf`; I read the abstract, introduction and Theorem 1.1).
  A *dense forest* is `F ⊂ R^2` with a visibility function `f` such that every segment of length `f(ε)` passes within `ε`
  of `F`. Theorem 1.1: there is a uniformly discrete planar forest with visibility `f(ε) = 2^{C sqrt(log(1/ε))}/ε`;
  `Ω(1/ε)` is a trivial lower bound. *Finite reformulation (my rescaling, not in the paper):* there are `N` points in a
  unit square meeting the `δ`-neighbourhood of every unit segment with `δ = N^{-1} e^{O(sqrt(log N))}`. So for
  **arbitrary** point sets, the "2-parameter" covering of H3(b) is possible with only a sub-polynomial loss; any proof of
  Q1 must use more than "the vertices form an `N`-point set".
* F. Adiceam, *Around the Danzer problem and the construction of dense forests*, arXiv:2010.06756 (survey; I read the
  problem statements of Sections 1–3). Danzer's problem (1965): is there a set of finite density meeting every convex
  set of volume 1? Its finite form (Danzer–Rogers): an `ε`-net for boxes of area `ε` in `[0,1]^2` of size `O(1/ε)`; the
  survey states the best known size is `O(ε^{-1} log ε^{-1})` (probabilistic, Haussler–Welzl, as cited there) and that
  in the plane (only) a dense forest with visibility `O(1/ε)` exists iff a Danzer set exists (Section 3.1, with a
  correction footnote for `n >= 3`). Both open.
* K. Kashkan, *A new construction of forests with low visibility*, arXiv:2407.01633 (abstract only): Poisson-based
  finite-density sets in `R^d` blocking every segment of length `O(ε^{-(d-1)} ln ε^{-1})`.
* Largest empty corridor: the search returned only algorithmic papers (computing a widest empty corridor among `n`
  points in `O(n^2)` time, attributed in the results to Houle–Maciel); I did not open them (`TODO verify ref`). They do not
  address existence bounds of the type needed here.

*Relation to Q1 (HEURISTIC).* In the dual (H2), `rho <= ε` says every sinusoid `σ_x` (`x ∈ B`, a 2-parameter family of
curves) passes within `ε` of the `≤ n^2/2` vertices. For a 2-parameter family, `ε`-nets of size `O(1/ε)` exist trivially
(vertices along one transversal curve = a pencil); Q1 asks for a *stability* statement: every such net of size
`C/ε` is concentrated near `O(1)` curves, and moreover the vertices must form an arrangement (each sinusoid `σ_p`
carries `n - 1` of them). The forest/Danzer literature concerns 3-parameter families (all segments) and arbitrary
point sets; it shows that without the arrangement structure one cannot hope for more than `e^{O(sqrt(log))}`-type
obstructions, and that even the `O(1/ε)` question for all segments is open. I found no theorem that directly gives
"`N` points meeting every long segment within `O(1/N)` is impossible" (that is the open planar Danzer problem, in the
equivalent forest form stated in Adiceam's survey).

## 6. Suggested next steps (none started)

1. Referee A1/A1', F, Wk, A2, P3★ (all short).
2. Sharpen A1 to the scale `A/n` (Q1' under the strong-Q2 hypothesis): replace the one-slab collapse of Step 2 by a
   multi-scale version (points of `Q` at distance `~ 2^j/n` from `c` give lines within `~ 2^{-j}` relative angle), or use
   P4-type direction counting inside `Q`.
3. A3 for `g ∈ C^2` with envelope `E` without constant pieces (Section 1.4 outline).
4. Two parallel lines (2.3): decide whether `(1-λ)A + λB'` can be `O(1/(|A||B'|))`-dense for all `λ` in an interval;
   a resonance argument (choose `λ` with `(1-λ)/λ` a ratio of two differences of `A` and `B'` occurring often) might
   give `n^2 rho -> ∞` for "additively structured" pairs, and a probabilistic one for "random-like" pairs.
5. Rigorous H1 for random sets (Section 3 plan).
6. Realisability of non-uniform X-clusters on two crossing lines (would pin the constant on two lines; same question as
   F3 of `../two_clusters`).

## 7. Files and commands

All in `experiments/concentration/`, run from that folder with `python3 -I`; every number is FLOATING POINT.

- `_load.py` — loads `../near_pencil/rho_bb.py` with `sys.dont_write_bytecode = True` (no `__pycache__` anywhere).
- `exp_lattice.py` → `log_lattice.txt` (E7; 34 s).
- `exp_circle.py` → `log_circle.txt` (E8; 3.3 min). Random angles: `numpy.random.default_rng(seed)`, seeds 1, 2;
  phase `0.1234` for regular polygons.
- `exp_circle_even.py` → `log_circle_even.txt` (E9; 9.4 min).
