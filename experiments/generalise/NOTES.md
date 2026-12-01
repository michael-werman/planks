# Generalisations of Paper I (exploration, 2026-12-01)

Scope: candidates 1-5 of the task (other bodies, j-flats, upper bounds for flats/bodies, other groups, small n).
Nothing here is in the paper; nothing was refereed. Proofs below are written in full where the verdict is "proved".
Floating-point computations are labelled FLOATING POINT; `check_bounded_constants.py` is exact (Fractions).
References are those already checked in Paper I (cited by its bibliography keys) unless marked `TODO verify ref`.

## Summary

| # | Candidate | Verdict | Statement | Where |
|---|-----------|---------|-----------|-------|
| 1/3 | Hyperplanes in a symmetric body K, K-norm (Ball's relative widths): upper bound | **proved** | `1/C(n,d) <= lambda_K(n) <= 2 sin(pi/(2 p_d(n)))` (`sqrt2` with John's theorem, `TODO verify ref`); `limsup n^d lambda_K(n) <= (pi/2) a_2(K)/sigma_d <= (2 pi + o(1)) d! d log d` (`sqrt2 pi` with John), `a_2(ball) = 1`, `a_2(cube) <= 1` | Section 1 |
| 1 | Uniform improvement of Ball's bound for general K (Main Theorem (a)) | **no** | missing: a K-analogue of Bang's sign lemma / tilt budget (stability of Ball's theorem) | Section 2 |
| 1' | Main Theorem (a) for points in `R B^d` (covering `B^d`) | **proved** | (a) `inf_{P in R B^d} rho(P) > 1/C(n,d)` for all `n > d >= 2`, all R (answers the question of Open problem op:anywhere as posed); (b) `C(n,d) rho(P) > 1 + 4/(625 R^3)` for all `d >= 9`, `n > d`, `R >= 1` | Section 3 |
| 2 | Uniform improvement for j-flats | **no** | missing: stability versions of Bezdek-Litvak / Akopyan-Karasev-Petrov | Section 4 |
| 3 | Polynomial-in-d upper bounds for j-flats | **no** (for `d-j >= 2`) | obstruction: no character on the direction space `RP^{d-j}`; transversals lose `e^{j+1}` | Section 5 |
| 4 | Theorem B for non-cyclic groups | **no** | finite subgroups of `R/piZ` are cyclic; the blow-up is already cyclic by CRT | Section 6 |
| 5a | `d+1` points in `B^d` (simplices) | **partial** | Conjecture `lambda_d(d+1) = sin(pi/(2(d+1)))` (true for d = 2; FLOATING POINT evidence for d = 3, 4). Proved: if the simplex contains a point c then `(d+1) rho >= (pi/2)(1-|c|) - O_{|c|}(d^{-1/3})` (explicit inequality (7.1)); so simplices containing the centre satisfy the conjecture asymptotically | Section 7 |
| 5b | Three points in a symmetric planar K (K-norm) | **partial** | `lambda_K(3)` depends on K: proved (exact arithmetic) `1/3 <= lambda_square(3) <= 18614117/45531357 < 0.4089 < 1/2 = lambda_disc(3)`; FLOATING POINT: square `~0.40880`, regular hexagon `~0.46410` | Section 8 |

Recommendation for the paper: Section 1 (as a remark extending Remark rem:hyperplanes-bodies; it is short and makes Main
Theorem (b) hold for every symmetric body in its own norm), Section 3(a) (three lines; it settles the question of Open
problem op:anywhere, which should then be restated quantitatively) and the conjecture of Section 7 with the numerics
(as an open problem), possibly with Proposition 8.1 as a one-line remark that `lambda_K(3)` depends on K. Section 3(b)
and Proposition 7.2 are optional remarks; Sections 2, 4, 5, 6 record why the
other candidates fail and need not go in.

---

## 0. Conventions

`K` is an origin-symmetric convex body in `R^d` (compact, convex, `K = -K`, `0` interior), `h_K(u) = max_{x in K} <x,u>`,
`||.||_K` its gauge. For a hyperplane `H = {<x,u> = m}`, `|u| = 1`,

    dist_K(x, H) := min_{y in H} ||x - y||_K = |<x,u> - m| / h_K(u).                                   (0.1)

(For `y in H`, `|<x,u>-m| = |<x-y,u>| <= ||x-y||_K h_K(u)`; equality for `y = x - ((<x,u>-m)/h_K(u)) z`, `z in K` with
`<z,u> = h_K(u)`.) So `dist_K(x,H) <= t` says that `x` lies in the slab of half-width `t h_K(u)` around `H`, a plank of
relative width `t` in Ball's sense (width of the plank divided by the width `2h_K(u)` of K in direction u). Put

    rho_K(P) = max_{x in K} min_{H in H_P} dist_K(x,H),     lambda_K(n) = inf{rho_K(P) : P subset K, |P| = n},

so `lambda_{B^d} = lambda_d`. Everything else (`H_P`, `p_d(n)`, `sigma_d`, Lemma lem:B-lemma2-flats = "flat clusters",
etc.) is as in Paper I.

**Lemma 0.1 (linear invariance).** For `A in GL(d)`, `rho_{AK}(AP) = rho_K(P)` and `lambda_{AK} = lambda_K`.

*Proof.* `||Az||_{AK} = ||z||_K`; `A` preserves affine independence, so `H_{AP} = {AH : H in H_P}`, and
`dist_{AK}(Ax, AH) = min_{y in H} ||A(x-y)||_{AK} = dist_K(x,H)`; `x -> Ax` maps `K` onto `AK` and n-point subsets of
`K` onto those of `AK`. QED

**Lemma 0.2 (Ball).** `rho_K(P) >= 1/|H_P| >= 1/C(n,d)`, hence `lambda_K(n) >= 1/C(n,d)` and `liminf n^d lambda_K(n) >= d!`.

*Proof.* With `t = rho_K(P)` the planks `{|<x,u_H> - m_H| <= t h_K(u_H)}`, `H in H_P`, cover `K` and have relative
width `t`; Ball's plank theorem [Ball, Theorem 1] (as quoted in Paper I) gives `|H_P| t >= 1`. QED

---

## 1. Theorem B in every symmetric body (candidates 1 and 3: upper bound) -- PROVED

For a planar origin-symmetric convex body `L` and `N >= 1` let `Phi_N(L)` be the supremum, over all sets `V` of `N`
unit vectors of `R^2` whose directions mod `pi` are equally spaced (consecutive gaps `pi/N`), of

    Phi(L, V) = max_{y in L} min_{nu in V} |<y,nu>| / h_L(nu).

(The value of the inner expression depends on V; the bounds below hold for every such V, which is all we use.)
Let `D(L) = min{D : B^2 subset T L subset D B^2 for some T in GL(2)}` (Banach-Mazur distance to the disc) and
`a(L) = inf_T sup_{y in TL, y != 0} |y| / h_{TL}(y^perp)`, where `y^perp` is a unit vector orthogonal to `y`.
For `K subset R^d` put `D_2(K) = inf_Pi D(Pi K)` and `a_2(K) = inf_Pi a(Pi K)` over linear maps `Pi : R^d -> R^2` of
rank 2 (all "planar projections" of K).

**Theorem 1.1.** Let `d >= 2`, `n > d`, and `K subset R^d` an origin-symmetric convex body. Then

1. `1/C(n,d) <= lambda_K(n) <= D_2(K) sin(pi/(2 p_d(n))) <= 2 sin(pi/(2 p_d(n)))`;
2. `limsup_n n^d lambda_K(n) <= (pi/2) a_2(K) / sigma_d`, and `a_2(K) <= D_2(K) <= 2`;
3. hence, as `d -> oo` uniformly in K, `limsup_n n^d lambda_K(n) <= (pi a_2(K) + o(1)) d! d log d <= (2 pi + o(1)) d! d log d`,
   while `liminf_n n^d lambda_K(n) >= d!`;
4. `a_2(B^d) = 1` and `a_2([-1,1]^d) <= 1`, so for the cube the bound in 2 is the ball's `pi/(2 sigma_d)` (Corollary cor:main).

By John's theorem for planar symmetric bodies (`TODO verify ref`: the John ellipse E of a symmetric planar body L
satisfies `E subset L subset sqrt2 E`), `D_2(K) <= sqrt2`, which gives `sqrt2` in place of `2` in 1 and `(sqrt2 pi + o(1))`
in 3. By a Dvoretzky-type theorem for 2-dimensional projections (`TODO verify ref`) one expects `D_2(K) -> 1` as
`d -> oo` uniformly in K; we do not use this.

*Proof.* The lower bounds are Lemma 0.2 (and `C(n,d) <= n^d/d!`).

*Reduction to a planar projection.* Fix a rank-2 linear `Pi` and put `L = Pi K`. Let `pi_2 : R^d -> R^2` be the
projection to the last two coordinates. The two rows of `Pi` are independent linear functionals; complete them to a basis
of `(R^d)^*` and let `A in GL(d)` have these `d` functionals as rows, the rows of `Pi` last. Then `pi_2 o A = Pi`, so
`pi_2(AK) = L`, and `lambda_{AK} = lambda_K` (Lemma 0.1). Replacing K by AK we may assume `Pi = pi_2`.

*The configuration.* Let `N = p_d(n)`, let `b_1,...,b_n in Z_N` realise `p_d(n)`, and let `theta_k`, `tau_k`, `eta` and
`y_k(r)` (`r^2 <= 1/2`) be exactly as in the proof of Theorem B in Paper I. Choose `r_0 > 0` with `r_0 B^d subset K` and
put `P_r = {r_0 y_k(r)}`, an n-point subset of `r_0 B^d subset K` in which every d-subset is affinely independent
(flat clusters (i)). For a d-subset `F` let `M^F_r` be the hyperplane of `{y_k(r) : k in F}`; then
`H_{P_r} = {r_0 M^F_r}`. By flat clusters (ii) (with `j = d-1`, `s = r`), the orthogonal projector onto the direction
space of `M^F_r` tends to that of `L_F := (R^{d-2} x {0}) + R(0, w_F)`, where `w_F = (prod_{k in F} sin theta_k)
e^{-i sum_{k in F} theta_k}` (complex notation in the last two coordinates). The unit normals of `L_F` are `+-nu_F`,
`nu_F = (0, i w_F/|w_F|)`. As `I - (projector) = (unit normal)(unit normal)^T`, we can choose unit normals `nu_{F,r}` of
`M^F_r` with `nu_{F,r} -> nu_F`; the offsets `m_{F,r} = <r_0 y_k(r), nu_{F,r}>` (`k in F`) tend to
`r_0 <(t_k, 0), nu_F> = 0`, since `y_k(r) -> (t_k, 0)` and `nu_F` is orthogonal to `R^{d-2} x {0}`.

*The limit.* The map `(x, u, m) -> |<x,u> - m| / h_K(u)` is uniformly continuous on `K x S^{d-1} x [-1,1]` (`h_K` is
continuous and `>= r_0`), so `dist_K(., r_0 M^F_r) -> |<., nu_F>| / h_K(nu_F)` uniformly on K, and, a max of a min of
finitely many functions moving by at most their largest uniform change,

    rho_K(P_r) -> Phi := max_{x in K} min_F |<x, nu_F>| / h_K(nu_F)        (r -> 0).

Write `nu_F = (0, nubar_F)`. Then `<x, nu_F> = <pi_2 x, nubar_F>` and `h_K(nu_F) = max_{x in K} <pi_2 x, nubar_F> =
h_L(nubar_F)`, so `Phi = Phi(L, V)` with `V = {nubar_F}`. The directions of the `w_F` mod `pi` are the
`-(d theta_0 + l pi/N)`, `l in Z_N` (proof of Theorem B), so those of the `nubar_F` (rotated by `pi/2`) are `N` equally
spaced directions. Hence `lambda_K(n) <= rho_K(P_r) -> Phi(L, V)`, i.e. `lambda_K(n) <= Phi(L,V)` for this V.

*Planar estimate 1.* If `B^2 subset L subset D B^2` and V is as above, then `Phi(L,V) <= D sin(pi/(2N))`. Indeed, for
`y in L`, `y != 0`, some `nu in V` makes an angle `alpha <= pi/(2N)` between the lines `R nu` and `R y^perp`; then
`|<y,nu>| = |y| sin alpha <= D sin(pi/(2N))`, while `h_L(nu) >= h_{B^2}(nu) = 1`. (For `y = 0` the quotient is 0.)
Applying the reduction with `T Pi` in place of `Pi` (`T in GL(2)`, `T Pi K = TL`) gives 1 with `D_2(K)`.

*D(L) <= 2 (self-contained).* Choose `u, v in L` maximising `|det(u,v)|` (positive, as L has interior) and `T` with
`Tu = e_1`, `Tv = e_2`; the maximality is linearly invariant up to the factor `|det T|`, so `e_1, e_2` maximise
`|det|` on `TL`. For `z in TL`, `|z_1| = |det(z, e_2)| <= 1` and `|z_2| = |det(e_1, z)| <= 1`, so
`TL subset [-1,1]^2 subset sqrt2 B^2`; and `+-e_1, +-e_2 in TL`, so `TL` contains their convex hull, which contains
`(1/sqrt2) B^2`. Scaling by `sqrt2`, `B^2 subset sqrt2 T L subset 2 B^2`.

*Planar estimate 2 (asymptotic).* Let `L` be in any position, `R_L = max_{y in L}|y|`, `r_L = min_{|u|=1} h_L(u) > 0`,
and `a = sup_{y != 0} |y|/h_L(y^perp)` (finite, `<= R_L/r_L`). For `y in L \ {0}` choose `nu in V`, replaced by `-nu` if needed (both sides below are even in `nu`), so that
the angle `alpha` between `nu` and `y^perp` is at most `pi/(2N)`; then `|nu - y^perp| <= alpha`, and as `h_L` is
`R_L`-Lipschitz, `h_L(nu) >= h_L(y^perp) - R_L alpha >= h_L(y^perp)(1 - R_L pi/(2N r_L))`. So for `2N r_L > pi R_L`,

    Phi(L,V) <= a sin(pi/(2N)) / (1 - pi R_L/(2N r_L)),    hence    limsup_{N -> oo} N Phi_N(L) <= (pi/2) a.

With the first part, `n^d lambda_K(n) <= n^d (pi/2)(a + o(1))/p_d(n)`; as `p_d(n) -> oo` and `n^d/p_d(n) -> 1/sigma_d`
(Proposition prop:B-blowup(c)), and the position T and Pi are arbitrary, 2 follows; `a(L) <= R_L/r_L` in the position of
estimate 1 gives `a_2 <= D_2`.

*3* follows from 2 and Proposition prop:B-random (`sigma_d d! >= (1+o(1))/(2 d log d)`); the `o(1)` there does not
depend on K, and `a_2(K) <= 2`.

*4.* For `B^d` take `pi_2`: `L = B^2`, `|y|/h(y^perp) = |y| <= 1`. For the cube take `pi_2`: `L = [-1,1]^2`; for a
boundary point `y = (1, t)`, `|t| <= 1`, `y^perp = (-t,1)/sqrt(1+t^2)`, `h_L(y^perp) = (1+|t|)/sqrt(1+t^2)`, so
`|y|/h_L(y^perp) = (1+t^2)/(1+|t|) <= 1`; the other boundary points follow by symmetry, and interior points have
smaller `|y|` with the same `y^perp`. QED

**Remarks.** (i) For `K = B^d` Theorem 1.1(1) is Theorem B; the new point is that the constant does not depend on K or
d. Remark rem:hyperplanes-bodies of Paper I (Euclidean distances) gives, translated into the K-norm, only
`R_{0,E}(K)/r(K)`, which is up to `sqrt d` in John position; the planar-projection step removes this.
(ii) Together with Ball's theorem this says: *for every symmetric convex body, Ball's bound `1/C(n,d)` for planks
spanned by n chosen points is attained up to a factor `O(d log d)` as `n -> oo`* -- the relative-width answer to the
first half of Open problem op:general for symmetric bodies. For Euclidean distances normalised by the minimal width
(the question as posed there) these constructions do not help for thin bodies. Heuristic, not proved: with directions
forced to be a linear image of an equally spaced set, a `1 x h` rectangle needs about `1/h` times Bang's number of
hyperplanes (the density of directions is proportional to `r(theta)^2` instead of the needed `r(theta)`, `r` the
radial function); not pursued.
(iii) Non-symmetric bodies with relative widths `w_Omega(u)` (sketch, not written out): the same proof (centre o at the centre of the John
ellipse of the projection, `E subset L - o subset 2E`, `TODO verify ref`) gives a constant 2 up to the John factor,
but the matching lower bound is Bang's affine plank conjecture, open as far as we know (`TODO verify ref`).
(iv) Should go into the paper as a remark (half a page). FLOATING POINT check of 4: `Phi` for equally spaced normals in
the square with N = 3 is `0.46410 = 2 sqrt3 - 3` (`central_lines_polygon.py`), below `2 sin(pi/6) = 1`.

---

## 2. A uniform improvement of Ball's bound for general K (candidate 1, lower bound) -- NO

Question: is there an absolute `c > 0` with `C(n,d) lambda_K(n) >= 1 + c` for all symmetric K, d, n > d?

Which steps of Proposition prop:uniform use the ball:

1. *Bang's sign lemma and the tilt budget* (Lemma lem:bang, (eq:tilt-a)): Euclidean. Its proof expands `|x_xi|^2` for
   `x_xi = eps' sum xi_i u_i`, using that `u_i` is both the normal and the norming point of the i-th plank
   (`<u_i,u_i> = 1 = h_B(u_i)`). For general K the norming points `z_i in K` (`<z_i,u_i> = h_K(u_i)`) give a
   non-symmetric matrix `(<z_j,u_i>/h_K(u_i))`, and Bang's lemma needs a symmetric one; as far as we recall (not
   re-read, `TODO verify ref`) this is why Ball's
   theorem needs a different proof. What is missing is a *stability* version of Ball's theorem: if planks of relative
   widths summing to `1 + eta` cover K, then the "tilts" (relative to some direction) sum to `O(eta)` in a sense that
   charges a steep plank near a "pole". We know no such statement (`TODO verify ref`: check whether Ball's proof
   yields one).
2. *Ball's theorem on small bodies near the poles*: works for every K (apply it to `s K + (1-s) a`, `a in bd K`, or to a
   cylinder inscribed in K near `a`), with relative widths.
3. *"Shallow hyperplanes meeting the polar body lie in the upper half"*: works for every K if tilts are measured
   relatively (the condition is `tan psi < h_K(v)/(h_K(e)+...)` with `u = cos psi v + sin psi e`), with constants
   independent of d only if they are expressed through `h_K`.
4. *Counting `C(n_+,d), C(n_-,d) >= beta K`*: does not use the ball.

So only step 1 fails, but it carries the argument. FLOATING POINT data point (Section 8): for the square,
`lambda(3) ~ 0.4088`, strictly between Ball's `1/3` and the disc's `1/2`, so at least for `n = 3`, `d = 2` the square is
also strictly above Ball's bound. Whether `lambda_K(n) > 1/C(n,d)` for every symmetric K (the analogue of Proposition
prop:anywhere(iii)) is also open to us: the compactness argument of Section 3(a) works verbatim once one knows that
equality in Ball's theorem forces parallel planks, which we could not verify (`TODO verify ref`: equality cases of
Ball's plank theorem).

---

## 3. Points in a larger ball (candidate 1': Main Theorem (a) for `P subset R B^d`) -- PROVED

Here the points may lie in `R B^d`, `R >= 1`, and we still cover `B^d`: for `|P| = n` let `rho(P)` be the covering radius
of `B^d` by `H_P` (as in Paper I) and `lambda_d(n; R) = inf{rho(P) : P subset R B^d, |P| = n}`. For `R = oo` this is
`mu_d(n)` of Section sec:ext, which equals `1/C(n,d)` for `(n,d) = (d+1,d), (4,2), (6,3)` (Remark rem:anywhere); Open
problem op:anywhere asks whether `lambda_d(n;R) > 1/C(n,d)` for every R in these cases.

**Proposition 3.1.** Let `d >= 2` and `n > d`.

(a) For every `R > 0`, `lambda_d(n; R) > 1/C(n,d)`.

(b) If `d >= 9` and `R >= 1`, then `C(n,d) rho(P) > 1 + 4/(625 R^3)` for every n-point `P subset R B^d`.

(For `R = 1`, (b) is a weaker form of Proposition prop:uniform; the point is the explicit dependence on R, uniform in
n and d. As `R -> oo` the gain must tend to 0 by Remark rem:anywhere.)

*Proof of (a).* Let `K = C(n,d)` and let `P_i = {p_1^i,...,p_n^i} subset R B^d` with `rho(P_i) -> lambda_d(n;R)`. Pass
to a subsequence along which `p_k^i -> p_k^*` for every k (the limits may coincide), and along which each d-set of
indices `F` is either affinely independent in `P_i` for every i, or dependent for every i.

If some F is always dependent, `|H_{P_i}| <= K - 1` and Lemma lem:bang gives `rho(P_i) >= 1/(K-1)` for all i, so
`lambda_d(n;R) >= 1/(K-1) > 1/K`.

Otherwise write `H_F(P_i) = {<x, u_F^i> = m_F^i}` with `|u_F^i| = 1`; `|m_F^i| <= R` as `H_F(P_i)` meets `R B^d`. Pass
to a further subsequence with `u_F^i -> u_F`, `m_F^i -> m_F` for all F, and let `H_F = {<x,u_F> = m_F}`; by continuity
`p_k^* in H_F` for `k in F`. The covering radius `c((u_F, m_F)_F) = max_{x in B^d} min_F |<x,u_F> - m_F|` changes by at
most `max_F (|du_F| + |dm_F|)` when the parameters change, so `rho(P_i) -> rho^* := c((u_F,m_F)_F)`, the covering
radius of the family `(H_F)_F` (K hyperplanes, possibly repeated). If the `u_F` are not all `+-u` for one `u`, then
`max_{|v|=1} sum_F |<u_F,v>| < K` (the maximum is attained, and at a maximiser some term is `< 1`), and Lemma lem:bang
applied to the K slabs of half-width `rho^*` gives `rho^* > 1/K`. If they are all parallel, then any two `H_F`, `H_F'`
with `F cap F' != 0` share a point `p_k^*` and so coincide; as the graph on d-subsets of `[n]` joining sets that share
`d-1` elements is connected (`n > d >= 2`), all `H_F` are one hyperplane `{<x,u> = m}`, and the point
`-sign(m) u in B^d` (any sign if `m = 0`) is at distance `>= 1` from it, so `rho^* >= 1 > 1/K`. In all cases
`lambda_d(n;R) = rho^* > 1/K`. QED

*Proof of (b).* This is the proof of Proposition prop:uniform with one change in the "shallow" step. Let
`t_0 = 9/10`, `w_0 = 1/100`, `r_1 = 2/5`, `s_0 = 2/(5R)`, `c_0 = sqrt(1 - s_0^2)`, `eta = 4/(625 R^3)`. Let
`P subset R B^d`, `|P| = n`, `eps = rho(P)`, `K = C(n,d) >= d+1 >= 10`, and suppose `K eps <= 1 + eta`; then
`eps <= (1+eta)/10 < 1`. Take Bang's direction `v`, the angles `psi_H in [0, pi/2]`, `kappa_H = 1 - cos psi_H` and the
tilt budget (eq:tilt-a) `sum_H kappa_H <= K - 1/eps` from Section sec:bang (Lemma lem:bang is about slabs covering
`B^d` and does not care where P is). Let `Z_+ = {t_0 <= t(x) <= t_0 + w_0, |x_perp| <= r_1}`, contained in `B^d` as
`(t_0+w_0)^2 + r_1^2 = 0.9881 <= 1`. Ball's theorem on `Z_+` gives (eq:ball-cyl).

*Steep H* (`sin psi_H > s_0`): as in Paper I their terms sum to at most `f_B eps sum_H kappa_H <= f_B (K eps - 1) <=
eta f_B`, with `f_B = 1/(r_1 s_0 (1 - c_0))`.

*Shallow H* (`sin psi_H <= s_0`, so `cos psi_H >= c_0`) with `Sigma_H cap Z_+ != 0`: as in Paper I,
`m_H >= c_0 t_0 - s_0 r_1 - eps`. **New step:** if `x in R B^d` and `t(x) <= 0`, then
`<x, u_H> = cos psi_H t(x) + sin psi_H <x_perp, e> <= sin psi_H |x| <= s_0 R`, and

    c_0 t_0 - s_0 r_1 - eps > s_0 R    (condition (2) below),

so `H cap R B^d subset {t > 0}`; as `H in H_P` is spanned by d points of `P subset R B^d` lying on H, they all have
`t > 0`. The rest is verbatim: at most `C(n_+, d)` shallow H meet `Z_+`, each term is at most `2eps/(w_0 c_0)`, so
`C(n_+,d) >= beta_0 K` with `beta_0 = w_0 c_0 (1 - eta f_B)/(2(1+eta))`; the same at `Z_- = -Z_+` (for
`x in R B^d` with `t(x) >= 0`, `<x,u_H> >= -s_0 R`); `n_+ + n_- <= n` and `C(m,d)/C(n,d) <= (m/n)^d` give
`2 beta_0^{1/d} <= 1`, contradicting `beta_0 > 2^{-9} >= 2^{-d}` (condition (4)).

*Conditions* (exact rational check `check_bounded_constants.py`, all `R >= 1`):
(1) `(t_0+w_0)^2 + r_1^2 = 0.9881 <= 1`.
(2) `c_0 >= sqrt(21)/5 >= 0.9164` (as `s_0 <= 2/5`), `s_0(r_1 + R) = 4/(25R) + 2/5 <= 14/25`, so
    `c_0 t_0 - s_0(r_1+R) >= 0.2647 > (1 + 4/625)/10 >= eps`.
(3) `1 - c_0 >= s_0^2/2` (as `sqrt(1-x) <= 1 - x/2`), so `f_B <= 2/(r_1 s_0^3) = 625 R^3/8` and `eta f_B <= 1/2`.
(4) `beta_0 >= (1/100)(0.9164)(1/2)/(2(1 + 4/625)) > 0.002276 > 2^{-9}`.
Hence `K eps > 1 + 4/(625 R^3)`. QED

*Comments.* (a) answers the question of Open problem op:anywhere as posed (for all `n > d >= 2`, not only the three
listed cases), by compactness; it gives no rate. The natural quantitative question is the behaviour of
`C(n,d) lambda_d(n;R) - 1` as `R -> oo`; (b) gives `>= c R^{-3}` for `d >= 9` uniformly in n. For `d <= 8` we have no
bound uniform in n: Theorem A's proof uses `|m_H| <= 1` and heights in `[-1,1]` (Lemmas lem:slab, lem:sumQ) and would
need rework. The exponent 3 comes from `1 - cos psi ~ psi^2/2` at the threshold `s_0 ~ 1/R`; we did not try to
optimise it.

---

## 4. Uniform improvement for j-flats (candidate 2) -- NO

The lower bounds for `1 <= j <= d-2` are Theorem C(a) (volume) and Proposition prop:flats-lower ([BL] for lines,
[AKP] for `2 <= j <= d-2`). A Main-Theorem-(a)-type improvement needs (i) a *direction* (Bang's v) and a *tilt budget*
for coverings by neighbourhoods of j-flats -- i.e. a stability version of the Bezdek-Litvak / AKP inequalities -- and
(ii) the counting step (j-flats near a "pole" spanned by points of one half). Step (ii) adapts (a j-flat whose
`rho`-neighbourhood meets a small body near a pole and which is "nearly tangent" stays in one half), but for (i) we
have nothing: the proofs of [BL, Theorem 3.1] and [AKP, Theorem 8.2] were not re-read here, and we know no stability
form (`TODO verify ref`). Even the volume bound C(a) is far from sharp for the ball, so the "1 + c" question is only
meaningful relative to [BL]/[AKP]. The special case "flats close to hyperplanes" does not reduce to Section sec:uniform
either: a j-flat with `j < d-1` has a `(d-j)`-dimensional normal space, so there is no analogue of the tilt angle psi_H.

---

## 5. Upper bounds for j-flats with polynomial loss (candidate 3) -- NO for `d - j >= 2`

Normalisation `n^{(j+1)/(d-j)} lambda^{(j)}`, codimension `k = d - j`. Lower: `((j+1)! beta_{d,j})^{1/k}`;
upper: `U_{d,j} = sqrt k ((k+1)(j+1))^{(j+1)/k}`. Their ratio is about `sqrt d (e(k+1))^{(j+1)/k}`: polynomial for
`j = 1` (lines), exponential in `j/k` otherwise (e.g. `k = 2`: `(3e)^{(d-1)/2}`-type).

Where the loss comes from (Proposition prop:flats-constr): only transversals of `(j+1)` groups are used, a fraction
about `(j+1)!/(j+1)^{j+1} ~ e^{-(j+1)}` of all `(j+1)`-subsets of a block; the grid/cube-face covering of
`RP^k` costs only a factor depending on k. Random seeds (Proposition prop:B-random) can improve the transversal sums
`B_0 + ... + B_j` only by factors that do not touch `e^{j+1}`.

To use *all* (j+1)-subsets one needs, as in Theorem B, a family of lifts `a_i = A(tau_i)` (base points on the moment
curve) for which the direction of `w_F = A[tau_F]` (the j-th divided difference) is an additive function of F with
values in a compact group mapping onto `RP^k`. For `k = 1`, `A(tau) = 1/(i - tau)` gives `w_F = 1/prod_F(i - tau_k)`,
whose direction is a character (`-sum theta_k` mod pi). For `k >= 2` the natural candidates
`A(tau) = (1/(zeta_s - tau))_s in C^q` or `(1/(zeta - tau), 1/(zeta - tau)^2)` do give additive data
(`w_F = (prod_F (zeta_s - tau_k)^{-1})_s`, resp. `prod_F (zeta - tau_k)^{-1} (1, sum_F 1/(zeta - tau_k))`), but each
point contributes a point of a *curve* (one real parameter `tau_k`) in a group of dimension `>= k+1`, and covering the
(k-dimensional) direction space by restricted sums of a curve is a new equidistribution problem we did not solve.
Free lifts `a_i` (Gaussian) make each `w_F` rotation-invariant, but `w_F, w_F'` sharing `j` points can be strongly
correlated (the shared part may dominate), which breaks the Janson-inequality argument of prop:B-random. Verdict: open;
for *other bodies* and hyperplanes the answer is Section 1.

---

## 6. Theorem B over other finite abelian groups (candidate 4) -- NO

Theorem B needs the multiset of sums `sum_{k in F} theta_k` to be well spread in the circle `R/piZ`. If
`chi : G -> R/piZ` is a homomorphism from a finite abelian group and `A subset G` a restricted d-basis of G, the sums of
`chi(A)` cover `chi(G)`, a finite subgroup of the circle, hence cyclic of order `|chi(G)| = |G|/|ker chi|`; so only cyclic
quotients matter, and a non-cyclic G does strictly worse than a cyclic group of the same order. Non-homomorphic maps
destroy additivity of the directions. The blow-up (Appendix app:blowup) already works in `Z_{N_0} x Z_M = Z_{N_0 M}` by
the CRT, and products of seeds (prop:B-product) are cyclic by construction. For great hyperspheres (Remark
rem:spheres) and for j-flats the direction space is not a group at all (Section 5). Nothing to add to the paper.

---

## 7. d+1 points in `B^d` (candidate 5a) -- PARTIAL

For `n = d+1` the spanned hyperplanes are the facet hyperplanes of a simplex S with vertices in `B^d`.

*Known from Paper I.* `p_d(d+1) = d+1` (Proposition prop:B-blowup(a)), so Theorem B gives
`lambda_d(d+1) <= sin(pi/(2(d+1)))`, approached by near-central simplices; Corollary cor:barrier(a) shows that
near-central configurations cannot do better; `lambda_2(3) = 1/2 = sin(pi/6)` (Proposition prop:three); the general
lower bounds are `(1 + c_d)/(d+1)` (Theorem A) and `1.02/(d+1)` (prop:uniform).

**Conjecture 7.1.** `lambda_d(d+1) = sin(pi/(2(d+1)))` for every `d >= 2`.

*Remark on the regular simplex.* The inscribed regular simplex is not extremal for `d >= 3`: its facets are
`{<x,a_i> = -1/d}`, and at `x = -a_1` the distances are `1 - 1/d` and `2/d`, so `rho >= 2/d > sin(pi/(2(d+1)))`.

*FLOATING POINT evidence* (`simplex_ball.py`: rho computed by enumerating KKT candidates -- interior points equalising
all d+1 signed distances, and sphere points `x = U_A^T y` equalising the active ones -- and cross-checked by sampling;
Nelder-Mead from random, boundary, clustered and pencil starts; `pencil_family.py`):
- d = 2: best 0.5000000 (sanity check).
- d = 3: conjecture `sin(pi/8) = 0.3826834`; best found over 64 starts `0.38463` (a cluster near the centre; sampled
  check `0.38450`); best
  non-central local minima `0.395-0.41` (with vertices near the sphere); Theorem B configurations at finite r decrease
  to the limit from above (`r = 0.01`: `0.3863`). No configuration below the conjecture was found.
- d = 4: conjecture `sin(pi/10) = 0.3090170`; only 7 starts finished before the run was stopped (`log_simplex_d4_s3.txt`): best `0.32361` (vertices near the sphere), then `0.33828`; none below the conjecture. Weak evidence.
(Local search in this max-min problem is weak; this is evidence, not a proof.)

**Proposition 7.2 (simplices containing a given point).** Let `d >= 2`, S a simplex with vertices in `B^d`,
`rho = rho(S)`, `c in S` with `r := 1 - |c| > 0`, and `e := rho/r`. If `e < 1`, then for every `delta in (0, 1 - e)`,

    pi <= (d+1) * 2e / sqrt(1 - (delta+e)^2) + min(d+1, 2/(delta r)) * arccos(1 - 2e).                (7.1)

Consequently, if `0 in S` then `(d+1) rho >= (pi/2)(1 - 4.2 d^{-1/3})` for `d >= 8`, so
`liminf_d inf{(d+1) rho(S) : 0 in S} >= pi/2`, matching Conjecture 7.1 asymptotically; and in general, for fixed
`tau < 1`, `(d+1) rho(S) >= (pi/2)(1 - tau) - O_tau(d^{-1/3})` whenever `dist(0,S) <= tau`.

*Proof.* The facet hyperplanes `H_i = {<x,u_i> = m_i}` (`i = 0..d`, `|u_i| = 1`) have closed `rho`-slabs covering
`B^d`, hence covering the sphere `c + r S^{d-1} subset B^d`. In the coordinates `y = (x - c)/r` the slabs are
`{|<y,u_i> - mu_i| <= e}` with `|mu_i| = dist(c, H_i)/r`, covering `S^{d-1}`. As `e < 1`, slab i meets `S^{d-1}` in
`{y : arccos(min(mu_i+e,1)) <= angle(y,u_i) <= arccos(max(mu_i-e,-1))}` (taking `mu_i >= 0` after changing the sign of
`(u_i, mu_i)`; empty if `mu_i > 1+e`), which is a spherical segment in the sense of [GKP, Definition 1.14] of width
`W(mu_i,e) = arccos(max(mu_i - e,-1)) - arccos(min(mu_i + e,1))`: for `mu_i + e < 1` see the proof of Proposition
prop:nearcentral; for `mu_i + e >= 1` it is the cap of angular radius `alpha = arccos(mu_i - e)` around `u_i`, which is
the closed geodesic `alpha/2`-neighbourhood of the section `{<y,u_i> = cos(alpha/2)}` (geodesic distance to it is
`|angle(y,u_i) - alpha/2|`), a segment of width `alpha`. By [GKP, Corollary 1.15], `sum_i W(mu_i, e) >= pi`.

Bounds for W: by the computation in the proof of prop:nearcentral, `mu -> W(mu, e)` is nondecreasing on `[0, 1-e]`
and (`= arccos(mu - e)`) decreasing on `[1-e, 1+e]`, so `W(mu,e) <= W(1-e,e) = arccos(1-2e)` always, and for
`mu <= delta` (`< 1-e`) the mean value theorem gives `W(mu,e) <= W(delta,e) = arccos(delta-e) - arccos(delta+e) <=
2e/sqrt(1 - (delta+e)^2)`.

Counting far facets: let `beta_i(c) >= 0` be the barycentric coordinates of `c in S` (`sum beta_i = 1`) and `h_i` the
height of S over facet i; then `dist(c, H_i) = beta_i(c) h_i`, and `h_i <= 2` (it is at most the distance between two
vertices). So `sum_i dist(c,H_i) <= 2`, and at most `2/(delta r)` indices have `mu_i > delta`. Using the first bound for
these and the second for the others (and that the cap bound is the larger one) gives (7.1).

For `0 in S` (`c = 0`, `r = 1`, `e = rho`): if `(d+1) rho >= pi/2` there is nothing to prove; otherwise
`e < pi/(2(d+1)) < 1.6/d`. With `arccos(1 - 2e) = 2 arcsin(sqrt e) <= pi sqrt e` and `delta = d^{-1/6}`, (7.1) gives
`(d+1) rho >= (pi/2) sqrt(1 - (delta+e)^2) (1 - 2 sqrt(e)/delta)`. Here `sqrt e < 1.27 d^{-1/2}`, so
`2 sqrt(e)/delta < 2.54 d^{-1/3}`, and `e/delta < 1.6 d^{-5/6} <= 0.29` for `d >= 8`, so `(delta + e)^2 <= 1.67 d^{-1/3}`
and `sqrt(1 - z) >= 1 - z`; hence `(d+1)rho >= (pi/2)(1 - 1.67 d^{-1/3})(1 - 2.54 d^{-1/3}) >= (pi/2)(1 - 4.21 d^{-1/3})`.
The general statement: take c the point of S nearest to 0, `r = 1 - tau`, and run the same estimate with `e = rho/r`
(if `(d+1) rho >= (pi/2) r` there is nothing to prove, otherwise `e < pi/(2(d+1))`; the far term is now
`(2/(delta r)) pi sqrt e`, whence the dependence of the error on tau). QED

*What is missing for Conjecture 7.1.* (i) Simplices far from the centre: if `dist(0,S) = tau` is not small, (7.1) only
gives `(pi/2)(1-tau)`; for such S one would like to use that every facet hyperplane passes through the cap
`{<x, v_S> >= tau}` (`v_S` the direction of the nearest point), but the tilt budget is tied to Bang's direction `v`,
not to `v_S`, and we could not combine them. The prop:uniform argument specialised to `n = d+1` (where the counting is
free: `n_+, n_- >= d` is impossible) gives only `(d+1) lambda_d(d+1) >= 1.035 - o(1)` (FLOATING POINT optimisation of
`r_1 sin psi_0 (1 - cos psi_0)` with `tan psi_0 = sqrt((1-r_1)/(1+r_1))`, maximum about `0.0358` at `r_1 ~ 0.42`; this is
the same constant as in experiments/lower_bound/NOTES.md). (ii) For fixed small d, (7.1) is useless (the cap terms
dominate); d = 3 would need an analogue of the computer-assisted proof of prop:three in 9 parameters.
Belongs in the paper as an open problem (Conjecture 7.1 with the d = 3 numerics); Proposition 7.2 is optional.

---

## 8. Three points in a symmetric planar body (candidate 5b) -- PARTIAL (one exact bound, otherwise numerics)

`lambda_K(3)` in the K-norm (relative widths), `triangle_polygon.py` (rho computed exactly up to rounding as the
maximum over the vertices of the arrangement of `f_i = 0`, `f_i = +-f_j` and the edges of K; Nelder-Mead over the
triangle) and `central_lines_polygon.py` (three lines through the centre = the limit of triangles shrinking to the
centre, minimised over the three directions). All FLOATING POINT.

| K | Ball's bound | best triangle found | three central lines, optimised | three central lines, equally spaced |
|---|---|---|---|---|
| disc | 1/3 | 0.5 (theorem) | 0.5 | 0.5 |
| square | 1/3 | 0.40908 (tiny triangle at the centre) | **0.408805** (normals at about 28.53, 79.16, 139.99 deg) | 0.464102 (`2 sqrt3 - 3`) |
| regular hexagon | 1/3 | 0.46507 (tiny triangle at the centre) | **0.464102** (`= 2 sqrt3 - 3` to 8 digits; normals at 45, 105, 165 deg, equally spaced) | 0.5 (normals at 0, 60, 120 deg) to 0.4641 (at 45, 105, 165 deg) |

So `lambda_K(3)` is not affinely universal. One bound is proved:

**Proposition 8.1.** For the square `Q = [-1,1]^2` (hence for every parallelogram, by Lemma 0.1),
`1/3 <= lambda_Q(3) <= 18614117/45531357 < 0.4089`, whereas `lambda_{B^2}(3) = 1/2`.

*Proof.* The lower bound is Lemma 0.2. *Cluster limit:* let `nu_1, nu_2, nu_3` be pairwise non-parallel nonzero
vectors, `T` a triangle whose side lines have normals `nu_i` (it exists: take the three lines `<x,nu_i> = c_i` for
generic `c_i`), and `T_s = sT`. For small `s > 0`, `T_s subset Q`, its side lines are `{<x,nu_i> = s c'_i}` and
`dist_Q(x, side_i) = |<x,nu_i> - s c'_i|/h_Q(nu_i) -> |<x,nu_i>|/h_Q(nu_i)` uniformly on Q (formula (0.1), which is
invariant under scaling of `nu_i`); so `lambda_Q(3) <= lim rho_Q(T_s) = Phi := max_{y in Q} min_i |<y,nu_i>|/h_Q(nu_i)`,
with `h_Q(nu) = |nu_1| + |nu_2|`. *Evaluation:* `F(y) = min_i |f_i(y)|`, `f_i(y) = <y,nu_i>/h_Q(nu_i)`, is linear on
each cell of the arrangement of the lines `f_i = 0`, `f_i = +-f_j` and the edges of Q (signs and order of the `f_i` are
constant there), so its maximum over Q is attained at an intersection point of two of these lines or a vertex of Q.
`square_three_exact.py` enumerates these points in exact rational arithmetic for
`nu_1 = (1757/2000, 4777/10000)`, `nu_2 = (1881/10000, 4911/5000)`, `nu_3 = (-383/500, 6429/10000)` (rational
approximations of the FLOATING POINT optimum) and finds `Phi = 18614117/45531357 = 0.408819...`, attained at a point
of the top edge. QED The optimal central lines for the square are not equally spaced, unlike the
disc and the hexagon. In all three bodies the best triangles found are tiny triangles at the centre, i.e. the
cluster limit (as for the disc, where the inscribed triangle ties). A natural question: is `inf_K lambda_K(3) > 1/3`, and is `sup_K lambda_K(3) = 1/2` attained only by ellipses?
Not pursued further; suitable for an open-problem sentence at most.

---

## Files

- `simplex_ball.py`, `pencil_family.py`, logs `log_simplex_d3_s1.txt`, `log_simplex_d3_s2.txt`, `log_simplex_d4_s3.txt`, `log_pencil_family_d3.txt`
  -- Section 7 (FLOATING POINT).
- `triangle_polygon.py`, `central_lines_polygon.py`, logs `log_tri_square.txt`, `log_tri_hexagon.txt`,
  `log_central_lines.txt` -- Section 8 (FLOATING POINT).
- `square_three_exact.py` -- exact rational evaluation for Proposition 8.1 (runtime < 1 s).
- `check_bounded_constants.py` -- exact rational check of the conditions of Proposition 3.1(b)
  (`python3 check_bounded_constants.py`, runtime < 1 s; not a certificate in the sense of `certificates/`, which we
  were not allowed to write to).
