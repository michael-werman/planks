# Planar case of Conjecture 1 (d = 2): restricted classes, using planar structure

Started 2026-12-04 (session of a research subagent). Sections 1-2 were refereed on 2026-12-04 (reports in the
session scratchpad, `referee9/verdicts/PA.md`, `PA_fixed.md`, `PB.md`); the fixes approved by the author are applied
and each refereed statement is marked accordingly. Proof changes made in applying those fixes are flagged
"[fix 2026-12-04, changes proof]" and go back to the referee. Everything else (Remark C, Section 4) is still
**UNCHECKED (needs referee)**. Computations are FLOATING POINT explorations (no certificates). No literature is cited
from memory; the only external facts used are results of the paper `paper1/main_short.tex` (cited by label) and
standard calculus.

Notation (as in the paper). `B` is the closed unit disc, `S^1` its boundary, `e(t) = (cos t, sin t)`. For a finite
`P` in `B` with at least two distinct points, the spanned lines are the lines through two distinct points of `P`,
`rho(P)` is their covering radius in `B`, `K = C(n,2)`. A line is *within r of c* if `dist(c, L) <= r`. For
`a in [0,1]`,

    E(a) = int_0^{pi/2} sqrt(1 - a^2 sin^2 t) dt      (E(0) = pi/2, E(1) = 1).

## 0. Summary

| # | statement | status |
|---|-----------|--------|
| A | Lines (all but o(n)) through a shrinking neighbourhood of **any** point c, \|c\| = a: liminf n^2 rho >= 2(a + E(a)) >= pi + (4 - pi) a | proof below, REFEREED (accept, 2026-12-04) |
| A.4 | same for: all but o(sqrt n) points within r_n -> 0 of c_n (tiny clusters anywhere, plus a few stray points) | corollary, REFEREED (accept, 2026-12-04), cosmetic fix applied |
| A.6 | fixed n, clusters shrinking to c: liminf rho >= pi_K(a) (covering radius of the best K-line pencil through c) | REFEREED (accept with fixes, 2026-12-04), fixes applied |
| A.7 | pi_K(a) >= sin(pi/(2K)) for K >= 3 (all a) | CONJECTURE; numerics; K = 3 follows from Main Theorem (d); false for K = 2 |
| B | P on a circle of radius R inside B, largest angular gap gamma: rho(P) >= 2R sin^2(gamma/4) >= 2R sin^2(pi/(2n)) | REFEREED (accept, 2026-12-04), cosmetic fix applied |
| B.3 | P on the unit circle, n >= 3: n^2 rho >= 2 n^2 sin^2(pi/(2n)) >= 9/2, -> pi^2/2; equality for n = 3, 4 | REFEREED (accept with fixes, 2026-12-04), fixes applied |
| B.4 | concyclic, n_i -> infinity, radius >= 2/pi: liminf n^2 rho >= pi^2 R / 2 >= pi | REFEREED (accept with fixes, 2026-12-04), fixes applied |
| B.5 | concyclic on circles about the centre (any radii): liminf n^2 rho >= (pi^2/2)/sqrt(1 + pi^2/4) = 2.6501... > 601/300 | REFEREED (accept, 2026-12-04), cosmetic fix applied (uses Cor. barrier(b)) |
| C | k >= 2 tiny clusters (radius o(n^-2)) with fractions f_j: liminf n^2 rho >= 2 / sum f_j^2 | remark, UNCHECKED |
| H | heuristics: regular rings tend to pi^2/2; central symmetry gives free parallel pairs; what a counterexample needs | HEURISTIC |

Not achieved: any constant above 601/300 for **all** planar configurations (Section 5 says what failed); the
concyclic case for circles of radius in (0, 2/pi) that neither shrink nor are centred.

## 1. Near-concurrent configurations

### 1.1 The direction measure of a point

Fix `c in B`, `a = |c|`, and write `c = a e(alpha)`. For `theta in R/(pi Z)` let `l_theta` be the line through `c`
with direction `e(theta)`, and `t = theta - alpha`.

**Lemma A.1 (REFEREED (accept with fixes, 2026-12-04), fixes applied).** The distances from `c` to `S^1` along `+e(theta)` and `-e(theta)` are
`S_+ = -a cos t + sqrt(1 - a^2 sin^2 t)` and `S_- = a cos t + sqrt(1 - a^2 sin^2 t)`. Let

    M(theta) = max(S_+, S_-) = a|cos t| + sqrt(1 - a^2 sin^2 t),

and let `y(theta)` be the endpoint of the chord `l_theta cap B` at distance `M(theta)` from `c`, namely
`y(theta) = c + sigma(theta) M(theta) e(theta)` with `sigma = -sgn(cos t)` for `cos t != 0`. At the one direction
`theta_s` (mod `pi`) with `cos t = 0` (if `a > 0`), both endpoints are at distance `M(theta_s)` from `c`; we fix
one representative `theta_s in R` and put `y(theta_s) = c + M(theta_s) e(theta_s)` for that representative (the
choice affects one point, a null set). For `a = 0` put `theta_s = 0` and `y(theta) = e(theta)` for the representatives
`theta in [0, pi)`. [fix 2026-12-04: the earlier convention `sgn 0 := 1` gave opposite endpoints at `theta_s` and
`theta_s + pi`, so `y` was not well defined there.] Then:

1. `y` is well defined on `R/(pi Z)` and `y(theta) in S^1`. `sigma` itself is not a function on `R/(pi Z)` (it changes
   sign with `e(theta)` under `theta -> theta + pi`); what is used below is that on the fundamental interval
   `(theta_s, theta_s + pi)` the factor `sigma` is constant, so `sigma e(theta)` and `g` below are given there by one
   smooth formula.
2. `int_{R/pi Z} M(theta) d theta = 2(a + E(a))`.
3. `M` is 2-Lipschitz; `M` is C^1 on `R/(pi Z) \ {theta_s}`; `|cos t| <= (1 + a)|cos t| <= M <= 1 + a <= 2`.
4. `y` is injective, and for every measurable `I`, `mu(I) := int_I M d theta <= length(y(I))` (arc length on `S^1`).

*Proof.* `|c + s e|^2 = 1` reads `s^2 + 2s<c,e> + a^2 - 1 = 0`; its positive root is
`-<c,e> + sqrt(1 - a^2 + <c,e>^2)`, and `<c, e(theta)> = a cos t`, `1 - a^2 + a^2 cos^2 t = 1 - a^2 sin^2 t`; the
same with `-e` gives `S_-`. As `S_+ - S_- = -2a cos t`, the farther endpoint is in direction `sigma e(theta)`.
(1) Replacing `theta` by `theta + pi` changes `e` and `sgn(cos t)` (if `cos t != 0`) to their negatives, so `y` is
unchanged; at `theta_s` the value is fixed once, on one representative, so `y` is a function on `R/(pi Z)`; on
`(theta_s, theta_s + pi)`, `cos t` has constant sign. [fix 2026-12-04, changes proof] `y(theta)` is an endpoint of a chord, so lies on `S^1`.
(2) `int_0^pi a|cos t| dt = 2a` and `int_0^pi sqrt(1 - a^2 sin^2 t) dt = 2E(a)` (symmetry about `pi/2`).
(3) `theta -> a cos t` is `a`-Lipschitz and `x -> |x| + sqrt(1 - a^2 + x^2)` is 2-Lipschitz (each summand has
derivative in `[-1,1]` where it exists; for `a = 1` the root is `|x|`), so `M` is `2a`-Lipschitz. The only kink of
`|cos t|` is at `cos t = 0`, and the root is smooth for `a < 1` and equals `|cos t|` for `a = 1`. Finally
`1 - a^2 sin^2 t - cos^2 t = (1 - a^2) sin^2 t >= 0`, so the root is `>= |cos t|` and `M >= (1 + a)|cos t|`; and
`M <= a + 1`.
(4) Distinct `theta` give distinct lines through `c`, which meet only at `c`, and `y(theta) = c` only if
`M(theta) = 0` (at most one `theta`, when `a = 1`); so `y` is injective (for either choice of endpoint at `theta_s`).
`M` is `2a`-Lipschitz, in particular 2-Lipschitz, which is the form used below. On the open arc `R/(pi Z) \ {theta_s}`, `y`
is Lipschitz with `y' = sigma(M' e + M e^perp)` a.e., so `|y'| >= M`, and by the area formula for injective
Lipschitz curves `length(y(I)) = int_I |y'| >= mu(I)`. []

So `mu` is the measure "length of the longer half-chord through `c` in direction `theta`". For `c = 0` it is
`d theta` (total `pi`), for `c in S^1` it is `2|cos t| d theta` (total 4).

**Lemma A.2 (REFEREED (accept, 2026-12-04), cosmetic fixes applied).** For `0 < eps <= 1`, a closed `eps`-strip meets `S^1` in a set of length at
most `4 arcsin sqrt(eps) <= 2 pi sqrt(eps)`.

*Proof.* This is the width bound in the proof of Proposition prop:nearcentral, specialised to the circle. Write the
strip as `|<x,u> - m| <= eps` with `m >= 0`; `e(phi)` (angle `phi` from `u`) lies in it iff
`cos phi in [m - eps, m + eps]`. If `m + eps <= 1` the length is `2 f(m)`, `f(m) = arccos(m - eps) - arccos(m + eps)`,
and `f` is nondecreasing on `[0, 1 - eps]`: `f` is continuous and
`f'(m) = (1 - (m + eps)^2)^{-1/2} - (1 - (m - eps)^2)^{-1/2} >= 0` on `[0, 1 - eps)`, since `|m + eps| >= |m - eps|`
for `m >= 0`. So the length is at most `2 f(1 - eps) = 2 arccos(1 - 2 eps)`. If `1 < m + eps` and `m - eps <= 1`, the
length is `2 arccos(m - eps) <= 2 arccos(1 - 2eps)` (as `m - eps > 1 - 2eps >= -1` and `arccos` decreases). If
`m - eps > 1` the strip misses `S^1` and the bound is trivial. [fix 2026-12-04, changes proof: monotonicity argument
written out, empty case added] Finally `arccos(1 - 2 eps) = 2 arcsin sqrt(eps)` and `arcsin x <= pi x / 2`. []

### 1.2 The theorem

**Theorem A (REFEREED (accept, 2026-12-04)).** Let `P in B` be a finite set of `n >= 2` points, `eps = rho(P)`, `c in B`,
`a = |c|`, `r >= 0`, `h >= 0`, and suppose that all but at most `h` of the spanned lines of `P` are within `r` of `c`.
If `e := eps + r <= 1/27`, then

    K * rho(P)  >=  (1 - 1.1 e^{1/3}) * ( a + E(a) - 16.3 e^{2/3} - pi h sqrt(rho(P)) ).

*Proof.* Let `H` range over the distinct spanned lines; call `H` *near* if it is within `r` of `c`, *far* otherwise
(at most `h` far lines). Every `y(theta)` lies in `B`, so it is within `eps` of some `H`; with
`I_H = {theta : dist(y(theta), H) <= eps}` the sets `I_H` cover `R/(pi Z)`. Put `eta = e^{1/3}` (so `3 eta <= 1`),
`Bad = {theta : M(theta) < 3 eta}`, and `tau_1 = pi e / (6 eta)`. Note `2 tau_1 = (pi/3) e^{2/3} <= eta` because
`e^{1/3} <= 1/3 < 3/pi`.

*Bad set.* By Lemma A.1(3), `Bad` is contained in `{|cos t| < 3 eta}`, whose measure is
`2 arcsin(3 eta) <= 3 pi eta`; as `M < 3 eta` on it, `mu(Bad) <= 9 pi eta^2`.

*Far lines.* By Lemma A.1(4) and Lemma A.2, `mu(I_H) <= length(y(I_H)) <= length(S^1 cap strip) <= 2 pi sqrt(eps)`.

*Near lines.* Write `H = {x : <x - c, nu> = s}` with `nu = e(phi + pi/2)` (so `phi` is the direction of `H`) and
`|s| <= r`. For `x = c + lambda e(theta)`, `<x - c, nu> = lambda sin(theta - phi)`, so

    dist(y(theta), H) = |g(theta) - s|,     g(theta) = sigma(theta) M(theta) sin(theta - phi).

If `theta in I_H \ Bad`, then `M(theta)|sin(theta - phi)| <= eps + |s| <= e`, so `|sin(theta - phi)| <= e/(3 eta)`
and `theta` lies in the arc `W_H` of points within `tau_1` of `phi` (mod `pi`), using `arcsin x <= pi x/2`. Three cases.

- (i) `M(phi) < 2 eta`. On `W_H`, `M < 2 eta + 2 tau_1 <= 3 eta` (Lipschitz), so `W_H` is in `Bad` and
  `I_H \ Bad` is empty.
- (ii) `theta_s in W_H`. Then `I_H \ Bad` lies in the arc `W_s` of points within `2 tau_1` of `theta_s`, and
  `mu(W_s) <= 4 tau_1 * max M <= 8 tau_1`. This bound is for all such lines together.
- (iii) `M(phi) >= 2 eta` and `theta_s` not in `W_H`. On `W_H`: `M >= 2 eta - 2 tau_1 >= eta`; `sigma` is constant
  and `M` is C^1 with `|M'| <= 2`; `cos(theta - phi) >= cos tau_1` and `|sin(theta - phi)| <= tau_1`. So
  `sigma g' = M' sin(theta - phi) + M cos(theta - phi) >= M (cos tau_1 - 2 tau_1/eta) =: M * Lambda`, with
  `Lambda > 0` (checked below). Hence `g` is strictly monotone on `W_H`, `J = W_H cap I_H = W_H cap g^{-1}[s - eps, s + eps]`
  is an interval, and `mu(J) = int_J M <= Lambda^{-1} int_J |g'| <= 2 eps / Lambda`.

Adding up (the `I_H` cover; the parts of case (i)/(ii) lines outside `Bad` lie in `W_s`):

    2(a + E(a)) = mu(R/pi Z) <= 9 pi eta^2 + 8 tau_1 + (2 eps / Lambda) * #(near lines) + 2 pi h sqrt(eps).

Now `9 pi eta^2 + 8 tau_1 = (9 pi + 4 pi / 3) e^{2/3} = (31 pi / 3) e^{2/3}` and `31 pi / 6 < 16.3`;
`#(near lines) <= K`; and `Lambda >= 1 - tau_1^2/2 - (pi/3) e^{1/3} >= 1 - 1.1 e^{1/3} >= 0.63`, since
`tau_1^2/2 = (pi^2/72) e^{4/3} <= 0.006 e^{1/3}` for `e <= 1/27`. Dividing by 2 and multiplying by `Lambda`
gives the claim (if the bracket is negative there is nothing to prove). []

**Lemma A.3 (REFEREED (accept, 2026-12-04); the upper bound is floating point and unused).** `pi/2 + (2 - pi/2) a <= a + E(a) <= 2.0784` on `[0,1]`, with equality on the left only at `a = 0` and `a = 1`.

*Proof.* For each `t`, `a -> sqrt(1 - a^2 sin^2 t)` is concave on `[0,1]` (the upper half of an ellipse), so `E` is
concave and `E(a) >= (1 - a) E(0) + a E(1) = (1 - a) pi/2 + a`; for `0 < a < 1` the inequality is strict, as the
integrand is strictly concave in `a` for every `t` with `sin t != 0`. The upper bound is numerical
(maximum `2.07833` at `a = 0.8379`, scipy `ellipe`, FLOATING POINT); only the lower bound is used. []

**Corollary A.4 (REFEREED (accept, 2026-12-04), cosmetic fix applied).** Let `n_i -> infinity`, `P_i in B` with `|P_i| = n_i`, `c_i in B`,
`a_i = |c_i|`, `r_i -> 0`, `h_i = o(n_i)`, and suppose all but `h_i` spanned lines of `P_i` are within `r_i` of `c_i`.
Then `liminf_i ( n_i^2 rho(P_i) - 2(a_i + E(a_i)) ) >= 0`; in particular `liminf n_i^2 rho(P_i) >= pi + (4 - pi) liminf a_i >= pi`.
This holds in particular if all but `o(sqrt(n_i))` points of `P_i` lie within `r_i` of `c_i`.

*Proof.* If not, there are `delta > 0` and a subsequence with `n_i^2 rho_i <= 2(a_i + E(a_i)) - delta <= 2 + pi`
(as `a + E(a) <= 1 + pi/2`), so `rho_i -> 0`, `e_i = rho_i + r_i -> 0` and
`h_i sqrt(rho_i) <= h_i sqrt(2 + pi) / n_i -> 0`; Theorem A gives `K_i rho_i >= a_i + E(a_i) - o(1)` (uniformly, as
`a + E(a)` is bounded), and `n_i^2 >= 2 K_i`, so `n_i^2 rho_i >= 2(a_i + E(a_i)) - o(1)`, contradicting the margin
`delta`. [fix 2026-12-04, changes proof: margin `delta` made explicit] For the last sentence: a line through a point within `r_i` of `c_i` is within `r_i`
of `c_i`, so the far lines are spanned by two of the `b_i = o(sqrt n_i)` far points, and there are at most
`C(b_i, 2) = o(n_i)` of them. Lemma A.3 gives the explicit constant. []

*Comparison with the paper.* For `c = 0` this is Corollary cor:barrier(b) with `delta -> 0` (the paper's version is
stronger there: it allows a fixed `delta` with the factor `sqrt(1 - delta^2)`). For `c != 0` the paper's corollary
only gives `pi sqrt(1 - a^2) < pi` (the lines are within `a + r` of the centre). Theorem A says that the near-central
barrier is really a **near-concurrent** barrier in the plane, and that concurrency away from the centre is strictly
worse: tiny clusters at distance `a` from the centre have asymptotic constant at least `2(a + E(a))`, which is
`> 9 pi / 7` (the construction's constant) exactly for `a` in `(0.60341, 0.98916)` (FLOATING POINT roots; at
`a = 1` it is `4 < 9 pi/7 = 4.0392`), with maximum `4.1567` at `a = 0.838`. [fix 2026-12-04: the earlier "once
`a > 0.6034`" was false near `a = 1`] This matches the floating-point observation in `../planar_study/NOTES.md` that offset rings converge back
to the centre. The constant `2(a + E(a))` is the asymptotic covering radius of the best pencil through `c`
(numerics in Section 4.1); whether spanned lines of clusters at `c` can approach it is not known (it would need
non-uniformly distributed pair-sum directions).

*Why the proof is planar.* It uses the cyclic order of the lines through (or near) `c`: each such line covers a
`mu`-interval of length about `2 eps`, and the far endpoints `y(theta)` are the worst points of each direction.

### 1.3 Fixed n

**Proposition A.6 (REFEREED (accept with fixes, 2026-12-04), fixes applied).** For `K >= 1` and `a in [0,1]` let
`pi_K(a)` be the least covering radius of `K` lines (repetitions allowed) through a point `c` with `|c| = a`. Let
`M(theta) = max{|lambda| : c + lambda e(theta) in B}` (attained, as `B` is compact; it equals the `M` of Lemma A.1).
For such a pencil with directions `phi_k`, the covering radius is `max_theta M(theta) min_k |sin(theta - phi_k)|`. If `n >= 3` is fixed and
`P_i` are `n`-point sets whose spanned lines are within `r_i -> 0` of `c_i`, with `|c_i| -> a`, then
`liminf rho(P_i) >= pi_K(a)`, `K = C(n,2)`. For `n = 3`: `pi_3(a) >= 1/2` for all `a`.

*Proof.* Every `x in B` is `c + lambda e(theta)` for some `theta` and some `lambda` with `|lambda| <= M(theta)`, and
`dist(c + lambda e(theta), l_phi) = |lambda| |sin(theta - phi)|`; so the maximum over `B` of the distance to the
nearest line is the maximum over `theta` of `max_{|lambda| <= M(theta)} |lambda| min_k |sin(theta - phi_k)|`, and the
inner maximum is attained at `|lambda| = M(theta)`. This gives the formula with equality.
For the limit: first pass to a subsequence along which `rho(P_i)` tends to `liminf rho(P_i)`; then to a further
subsequence along which `c_i -> c` (so `|c| = a <= 1`) and each of the `K` spanned lines (listed by pairs, with unit
normals in `S^1` and offsets in `[-1, 1]`, as every spanned line meets `B`) converges; the limit lines pass through
`c`, since `dist(c_i, L) <= r_i -> 0`. The distance functions converge uniformly on `B`, so `rho(P_i)` converges to the
covering radius of the limit pencil, which is `>= pi_K(a)`. (The hypothesis `n >= 3` is not needed for this part.)
For `n = 3`: every 3-point set in `B` has `rho >= 1/2` (Main Theorem (d)), so every pencil that is a limit of side
lines of triangles in `B` has covering radius `>= 1/2`. Every 3-line pencil through `c` with distinct directions is
such a limit: take a triangle `T` with those side directions and the triangles `c_s + s^2 (T - z)` (`z` a vertex of `T`,
`s -> 0`), where `c_s = (1 - s) c`; these lie in `B` for small `s` (for `a = 1` the inward shift by `s` dominates the
size `O(s^2)`), and their side lines converge to the lines through `c` with the given directions. The covering
radius of a pencil through `c` is continuous in its directions (uniform convergence of the distance functions, as
above), and pencils with distinct directions are dense, so `pi_3(a) >= 1/2` also allows repeated directions.
[fix 2026-12-04, changes proof: definition of `M`, liminf-realising subsequence, inward shift for `a = 1`, density
argument for repeated directions] []

**Conjecture A.7 (CONJECTURE).** `pi_K(a) >= sin(pi/(2K))` for all `K >= 3` and `a in [0,1]`. Then Corollary
cor:barrier(a) for `d = 2` extends from the centre to clusters shrinking to any point, and, with Remark rem:square,
the square beats every 4-point cluster, wherever it is.

Evidence (FLOATING POINT, `pencil.py`, greedy cover on a grid of `T` directions, error about 1% at large `K`):
`K * pi_K(a)` for `K = 3..8`, `a in {0, .3, .6, .8, .9, .95, 1}` (T = 2000), for `a in {.02, .05, .1, .2, .97, .99}`,
`K = 3, 6, 10` (T = 6000; e.g. `a = .02`: 1.517, 1.571, 1.584 against 1.500, 1.553, 1.564; `a = .99`: 1.504, 1.723,
1.830), and for `K` up to 45 with `a in {0, .5, .9, 1}` (T = 3000), is at least the central value
`K sin(pi/(2K))` up to grid error, with equality (exactly) at `a = 0` and at `(K, a) = (3, 1)` (Remark rem:boundary).
It increases with `a` near `a = 0`, and tends to `a + E(a)` as `K` grows (e.g. `a = .5, K = 45`: 1.966 vs 1.9675).

*`K >= 3` is needed.* Two lines through a boundary point `q`, symmetric about the diameter through `q` at angle
`phi` with `sin phi = 1/3`, have covering radius `2/3 < sin(pi/4)`. (Proof: with `t` the angle from the inward
radius, `M = 2|cos t|`; on `|t| <= phi` the distance is at most `2 sin phi = 2/3`; for `phi <= |t| <= pi/2` it is
`2 cos t sin(|t| - phi) = sin(2|t| - phi) - sin phi <= 1 - sin phi = 2/3`.) `K = 2` is not of the form `C(n,2)`.
A partial step towards A.7: `M(theta) >= 1` iff `|cos t| >= a/2`, so any gap of the pencil whose midpoint has
`|cos t| >= a/2` already costs at least the central value; the difficulty is the arc `|cos t| < a/2` of length
`2 arcsin(a/2)`, where the off-centre pencil may use larger gaps.

## 2. Concyclic configurations

**Lemma B.1 (REFEREED (accept, 2026-12-04)).** If `X, p, q` lie on a circle of radius `R` and `p != q`, then
`dist(X, line pq) = |X - p| |X - q| / (2R)`.

*Proof.* Centre the circle at `0`, `X = R e(x)`, `p = R e(alpha)`, `q = R e(beta)`. The line `pq` is
`<z, e((alpha + beta)/2)> = R cos((beta - alpha)/2)`, so `dist(X, pq) = R |cos(x - (alpha+beta)/2) - cos((beta-alpha)/2)|
= 2R |sin((x - alpha)/2) sin((x - beta)/2)|`, and `|X - p| = 2R |sin((x - alpha)/2)|`. []

**Proposition B (REFEREED (accept, 2026-12-04), cosmetic fix applied).** Let `P in B` be `n >= 2` points on a circle
`C` of radius `R` (`C` need not lie in `B`), cutting `C`
into arcs of angular lengths `gamma_1, ..., gamma_n` (sum `2 pi`). If the midpoint `X` of the arc of length `gamma_i`
lies in `B` (e.g. `C in B`), then `rho(P) >= 2R sin^2(gamma_i / 4)`. If `C in B`, then
`rho(P) >= 2R sin^2(pi / (2n))`, so `n^2 rho(P) >= 2R n^2 sin^2(pi/(2n))`, which increases to `pi^2 R / 2`.

*Proof.* Every point of `P` is at angular distance at least `gamma_i/2` from `X` (at most `pi`), and chord length
`2R sin(phi/2)` increases on `[0, pi]`, so `|X - p| >= 2R sin(gamma_i/4)` for `p in P`. Every spanned line is a chord
`pq` with `p, q in P`, so by Lemma B.1 `dist(X, pq) >= (2R sin(gamma_i/4))^2 / (2R)`. Take the largest gap,
`>= 2 pi / n`; `x -> sin x / x` decreases, so `n sin(pi/(2n))` increases to `pi/2`. []

**Corollary B.3 (REFEREED (accept with fixes, 2026-12-04), fixes applied).** If `P` lies on the unit circle,
`n^2 rho(P) >= 2 n^2 sin^2(pi/(2n))`, which is `>= 9/2` for `n >= 3` and tends to `pi^2/2`. Equality holds for the
inscribed regular triangle (`rho = 1/2`) and square (`rho = 1 - 1/sqrt 2`). So for `n >= 3` points on the unit circle
never reach `9 pi / 7` (that is, `n^2 rho(P) > 9 pi / 7`). (For `n = 2` this fails: a diameter has `n^2 rho = 4`.)
[fix 2026-12-04: restricted to `n >= 3`]

*Proof of the triangle.* [fix 2026-12-04, new argument] Prop B gives `rho >= 1/2`. For the vertices `a_1, a_2, a_3`
(unit vectors with sum 0) the side lines are `{<x, a_i> = -1/2}`. For `x in B` the three numbers `<x, a_i>` lie in
`[-1, 1]` and sum to `0`, so one of them lies in `[-1, 0]`, and then `|<x, a_i> + 1/2| <= 1/2`. So `rho <= 1/2`.

*Proof of the square.* Vertices `(+-1, 0), (0, +-1)`; lines `x_1 = 0`, `x_2 = 0`, `+-x_1 +- x_2 = 1`. By symmetry take
`x_1, x_2 >= 0`. If `x` is farther than `1 - 1/sqrt2` from `x_1 = 0`, `x_2 = 0` and `x_1 + x_2 = 1`, then
`x_1 + x_2 > 2 - sqrt 2` and either `x_1 + x_2 < 2 - sqrt 2` (impossible) or `x_1 + x_2 > sqrt 2` (impossible in `B`).
Floating-point check (`concyclic.py`): the regular 5..12-gons inscribed in `S^1` are strictly above the bound.

**Corollary B.4 (REFEREED (accept with fixes, 2026-12-04), fixes applied).** If `n_i -> infinity` and the
`n_i`-point sets `P_i` are concyclic on circles inside `B` of radii `R_i`, then
`liminf n_i^2 rho(P_i) >= (pi^2 / 2) liminf R_i`; this is `>= pi` if `liminf R_i >= 2/pi`, and exceeds `601/300` once
`liminf R_i > 0.406`. [fix 2026-12-04: the hypothesis `n_i -> infinity` was missing, and without it the statement is
false: a fixed diameter of `S^1` has `R = 1` and `n^2 rho = 4 < pi^2/2`.]

*Proof.* [fix 2026-12-04, new proof] By Proposition B, `n_i^2 rho(P_i) >= R_i * 2 n_i^2 sin^2(pi/(2 n_i))`, and the
second factor tends to `pi^2/2 > 0` as `n_i -> infinity`. The liminf of the product of a nonnegative sequence and a
sequence converging to a positive limit is the product of the liminf and the limit. []

**Corollary B.5 (REFEREED (accept, 2026-12-04), cosmetic fix applied).** If `n_i -> infinity` and each `P_i` lies on a circle about the centre
(any radius `R_i <= 1`), then

    liminf n_i^2 rho(P_i) >= min_R max(pi sqrt(1 - R^2), pi^2 R / 2) = (pi^2/2) / sqrt(1 + pi^2/4) = 2.6501...

*Proof.* Pass to a subsequence along which `n_i^2 rho(P_i)` tends to the liminf, and then to a further subsequence
with `R_i -> R`. [fix 2026-12-04, changes proof: order of the subsequences] All spanned lines are chords of the circle, so within `R_i` of the
centre. If `R < R* = (1 + pi^2/4)^{-1/2} = 0.5370`, Corollary cor:barrier(b) of the paper (with `delta = R < 1`, the
case "all spanned hyperplanes within `delta_i`, `limsup delta_i <= delta`") gives `pi sqrt(1 - R^2) > pi sqrt(1 - R*^2)`.
If `R >= R*`, Proposition B gives `pi^2 R / 2 >= pi^2 R* / 2`. Both equal `2.6501` at `R*`. []

*Remark B.6 (concyclic, any centre; not a proved statement, refereed only for consistency).* Let `n_i -> infinity`.
Circles with `R_i -> 0` are covered by Corollary A.4 with `c_i = o_i`, the circle's own centre (not the origin): all
chords pass within `r_i = R_i -> 0` of `o_i`, `o_i in B` because the circle lies in `B`, and `h_i = 0`; A.4 allows the
points `c_i` to vary with `i`. This gives `>= pi`. Circles with `liminf R_i >= 2/pi` are covered by B.4 (which needs
`n_i -> infinity`). The bound `pi sqrt(1 - (|o| + R)^2)` below needs `|o| + R < 1` (Cor. barrier(b)). [fix 2026-12-04] For non-centred circles with radius in
`(0, 2/pi)` I have only `pi^2 R / 2`, the paper's `601/300`, and `pi sqrt(1 - (|o| + R)^2)`. The best known
construction (`d = 2`) is concyclic: in the paper (Section sec:intro-upper) the points `r/(i - x_k) = r sin(theta_k)
e^{-i theta_k}` lie on the circle of radius `r/2` about `-i r/2`, which passes through the centre, and `r -> 0` (for
`d = 2` there is no moment curve; the referee could not see this from the packet).

## 3. Few distinct lines (trivial, recorded for completeness)

*Remark C (UNCHECKED (needs referee)).* Bang's bound applies to the distinct lines: `rho(P) >= 1 / k_P`, `k_P` the
number of distinct spanned lines. So `n^2 rho < pi - delta` forces `k_P >= (2/pi + delta') K`: at most a fraction
`1 - 2/pi = 0.363` of the pairs can be "lost" to collinearity. Examples: points on two lines give
`k_P <= n^2/4 + 2`, hence `liminf n^2 rho >= 4`. For `k >= 2` clusters of radius `r_n = o(n^{-2})` around fixed
distinct points `c_j`, with fractions `f_j` of the points: the lines between clusters `j, l` all lie, inside `B`,
within `C r_n` of the line `c_j c_l` (`C` depending on `min |c_j - c_l|`), so the `eps`-strips are covered by
`sum_j C(n_j, 2) + C(k, 2)` strips of half-width `eps + C r_n`, and Bang gives
`liminf n^2 rho >= 2 / sum_j f_j^2`. (This is `>= pi` only if `sum f_j^2 <= 2/pi`; the case of one dominant cluster
is covered by Corollary A.4 only when the others have `o(sqrt n)` points.)

## 4. Numerics and heuristics (FLOATING POINT; HEURISTIC)

### 4.1 Pencils through an off-centre point (`pencil.py`)
See Conjecture A.7. Logs: `log_pencil_large_K.txt`, `log_pencil_small_a.txt` (the `K = 3..8` table was printed to the
terminal with `python3 pencil.py 2,3,4,5,6,7,8` at `T = 2000`; values: at `a = 1`, `K*pi_K = 1.334, 1.501, 1.603,
1.664, 1.711, 1.745, 1.780` for `K = 2..8`, against `1.414, 1.500, 1.531, 1.545, 1.553, 1.558, 1.561` centrally).

### 4.2 Regular rings (`ring_profile.py`, `ring_scaling.py`)
Regular `n`-gon of radius `alpha/n` about the centre (`log_ring_scaling.txt`): best `n^2 rho` = 4.348 (n = 12),
4.380 (20), 4.704 (30), 4.708 (40), and for `alpha` above a threshold `n^2 rho = pi alpha` to 3-4 digits
(e.g. n = 40: 4.708, 5.021, 5.335 at alpha = 1.5, 1.6, 1.7). At fixed radius the rings are much worse
(`ring_profile.py`: n^2 rho between 6 and 20 for r in [0.05, 1], n = 20, 40).
*Heuristic explanation.* The regular `n`-gon spans only `n` directions (chord `ij` has normal direction
`pi(i+j)/n`), each carrying about `n/2` parallel chords at offsets `R cos(pi k/n)`; near offset 0 their spacing is
`2 pi R / n`, so a point whose nearest direction is perpendicular to it is at distance about `pi R / n = pi alpha / n^2`
from the class; and a far point sees a direction class only if `R >= sin(pi/(2n))`, i.e. `alpha >~ pi/2`. Hence
rings should tend to `pi * pi/2 = pi^2/2 = 4.93`, above the construction (`9 pi/7`), with ring + centre in between
at moderate `n` (planar_study). Not proved.

### 4.3 Why the square and even rings beat clusters at small n (HEURISTIC)
For centrally symmetric `P` (all even rings, the square) every spanned line `L` comes with the parallel line `-L`:
parallel pairs are what Bang's bound rewards, and here they cost nothing. Far from the centre such a pair covers the
circle at four places. For small `n` this beats the near-central limit (`sin(G/2)` with only `K` directions); but the
symmetry also halves the number of directions, and for large `n` the direction count dominates: by
`../planar_study/NOTES.md` (a) (unrefereed), equidistributed directions already force `pi`, and the rings, having only
`n` directions, end near `pi^2/2`. The parity pattern (off-centre advantage at n = 4, 6, 8, 10 only) fits this.

### 4.4 What a counterexample to Conjecture 1 (d = 2) would need
Combining the proved statements (Sections 1-2 refereed 2026-12-04 with fixes applied; Remark C unrefereed) and the paper:
1. its spanned directions must be concentrated: `max_v mean_pairs |<u_H, v>| >= 2/pi + delta` (Bang);
2. many spanned lines must be far from the centre (Cor. barrier(b): more than `o(n)` beyond any fixed `delta`);
3. it must **not** be near-concurrent around any point: for every choice of points `c_n` and radii `r_n -> 0`,
   the number of spanned lines farther than `r_n` from `c_n` is not `o(n)`, and the number of points farther than
   `r_n` from `c_n` is not `o(sqrt n)` (Corollary A.4, if the target constant is below `pi + (4 - pi) liminf |c_n|`);
4. at most a fraction `0.363` of pairs may be lost to collinearity (Remark C);
5. it cannot be concyclic on a circle of radius `>= 2/pi` (B.4), nor concyclic about the centre if the constant is
   below 2.65 (B.5).
So it must be "spread out" (not a shrinking cluster anywhere) yet have strongly concentrated directions, i.e. many
nearly parallel lines through points spread across the disc, each through two points. I found no configuration of this
type with small `rho` (the floating-point searches of ../d2_small_n and ../planar_study found none either).

## 5. What I could not prove, and why the obvious routes fail

1. **A global constant above 601/300 from the pencil measure.** Theorem A uses one point `c`. For a general
   configuration one would take `c in P` (then `n - 1` lines pass exactly through `c` and cost exactly `2 eps` of
   `mu_c` each). But a line not through `c` can cover up to about `4 eps / sqrt(1 - m_H^2)` of `mu_c` (it can meet the
   far arc twice), and these are all but `n - 1` of the `K` lines; the inequality is then weaker than the zone bound.
   Averaging the inequality over `c` with a rotation-invariant law reduces it to `sum_H F(m_H) >= const`, an
   inequality in the offsets only, which equally spaced parallel strips (`K eps = 1`) satisfy; so averaging cannot help
   (this is item (c) of ../planar_study/NOTES.md in another guise).
2. **Pair-averaged constraints.** Bang (concentration of directions), covering of `S^1` (mean of
   `1/sqrt(1 - m^2)` large) and area (mean of `sqrt(1 - m^2)` large) are each averages over pairs. A single horizontal
   chord at height about 0.7 satisfies all three in averaged form with `K eps` about 1.11; it is excluded only because
   all pairs then span few distinct lines. So any proof along these lines must use the count of distinct lines (the
   paper does this through the dependent sets in Lemma lem:heights), not only pair averages. (Check: with
   `y = sqrt(1 - m^2)` for the common line, the averaged constraints read `1 >= 1/kappa`, `1/y >= pi/(2 kappa)`,
   `y >= pi/(4 kappa)`, all compatible once `kappa >= pi/(2 sqrt 2) = 1.11`.)
3. **Quantitative Theorem A (fixed r).** For `r` not tending to 0 the proof loses an absolute `O(r)` near the
   direction `theta_s` perpendicular to `c` (a line there can cover the far endpoints on both sides of `theta_s`, so
   covers about `4 eps`); and the incidence angle changes the per-line cost by a factor at most about
   `(1 + r / sqrt(1 - a^2)) / (1 - r/(1 - a))` (from `sin beta >= (1 - <y,c> - r)/(|y - c| + r)` for a line within `r`
   of `c` meeting `S^1` at `y`). Combined with Proposition B this would give only about 2.07 for all concyclic
   configurations, so I did not write it out.
4. **Conjecture A.7** for `K >= 4` (only numerics).
5. **Concyclic, non-centred, radius in (0, 2/pi)** (Remark B.6).

## 6. Which statement is worth putting into the paper
Theorem A / Corollary A.4 (with Lemma A.3): a planar strengthening of Corollary cor:barrier from "lines near the
centre" to "lines near any point", with the explicit constant `2(a + E(a)) >= pi + (4 - pi) a`. It would sharpen the
sentence "a configuration below either conjectured bound must have spanned hyperplanes far from the centre" to
"... must not be near-concurrent anywhere" for `d = 2`. Proposition B (with the sharp cases `n = 3, 4` of B.3) is a
short remark-level fact. Both were refereed on 2026-12-04 (accept / accept with fixes); the fixes flagged "changes
proof" still need the referee's second look before use.

## Files and commands (all FLOATING POINT; run from this directory)
- `pencil.py`: `pi_K(a)` by bisection + greedy cover. Commands: `python3 pencil.py 2,3,4,5,6,7,8` (T = 2000, values
  above); `python3 pencil.py 3,6,10,15,28,45 0,0.5,0.9,1 3000 > log_pencil_large_K.txt`;
  `python3 pencil.py 3,6,10 0.02,0.05,0.1,0.2,0.97,0.99 6000 > log_pencil_small_a.txt`.
- `concyclic.py`: random concyclic sets vs Proposition B, inscribed regular polygons. `python3 concyclic.py 300`
  (`log_concyclic.txt`; min ratio rho / bound = 1.005 over 300 random sets).
- `ring_profile.py`: `python3 ring_profile.py 20,40 0.05,0.1,0.2,0.3,0.5,0.58,0.7,0.9,1.0` (printed to terminal; values
  quoted in 4.2).
- `ring_scaling.py`: `python3 ring_scaling.py 12,20,30,40,60 0.9 1.7 9 > log_ring_scaling.txt` (stopped by hand
  before n = 60 finished; the log has n = 12..40).
- All use `../planar_study/rho_fast.py` (exact up to rounding).
