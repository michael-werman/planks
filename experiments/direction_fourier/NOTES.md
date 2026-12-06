# Asymptotic lower bounds in the plane: Bang in the limit, and where it is weak

Status (2026-12-06): F1-F5 PROVED (refereed: accept with fixes, applied); F5', F6, F7, F8, F9, F10, F11 PROVED (refereed 2026-12-06: F7 correct; F5', F6, F8, F9, F10, F11 correct with fixes, applied). Numerics FLOATING POINT (exploration only).
Archive results are not used. Related: the long version's Theorem A (test measures) is not assumed here; F5 is a
test-measure argument of the same kind, done from scratch in the limit.

Setting. P_n in the closed unit disc B, |P_n| = n -> infinity, K = C(n,2), rho = rho(P_n). For a pair x != y let u(x,y)
be a unit normal of the line xy. Empirical measures nu_n = (1/n) sum_{p in P_n} delta_p; after passing to a subsequence,
nu_n -> nu weakly (B is compact). Bang (Paper I, lem:bang, as used in op:stability): K rho >= 1 / max_{|v|=1} g_n(v),
g_n(v) = (1/K) sum_{pairs} |<u_F, v>|. Target (op:dim, d = 2): liminf K rho > 181/180 (equivalently
liminf n^2 rho > 2 * 181/180); conjecture: liminf K rho >= pi/2.

## F1. Fourier form of Bang's bound (PROVED)

For normal angles theta_F (mod pi) let mu = (1/K) sum delta_{theta_F} and muhat_k = (1/K) sum exp(2ik theta_F).
On R/piZ, |cos t| = 2/pi + sum_{k>=1} a_k cos(2kt), a_k = (4/pi)(-1)^{k+1}/(4k^2-1) (absolutely convergent), so
g(alpha) = 2/pi + sum_k a_k Re(muhat_k e^{-2ik alpha}) for v = (cos alpha, sin alpha). Since
sum_{k>=1} 1/(4k^2-1) = 1/2 and sum_{k>L} 1/(4k^2-1) = 1/(2(2L+1)),

    max g - 2/pi <= (2/pi) max_{k<=L} |muhat_k| + 2/(pi(2L+1))   for every L >= 0.

So if max g >= 2/pi + eps, then |muhat_k| >= pi eps/4 for some k <= L = ceil(2/(pi eps)). Bang is weak only if the
spanned directions have a large LOW Fourier mode.

## F2. Bang in the limit (PROVED)

For |v| = 1 let phi_v(x,y) = |<u(x,y), v>| for x != y and phi_v(x,x) = 1, and G_nu(v) = integral of phi_v d(nu x nu).
Claim: limsup_n max_v g_n(v) <= max_v G_nu(v); hence liminf K rho(P_n) >= 1 / max_v G_nu(v).

Proof. phi_v is upper semicontinuous on B x B (continuous off the diagonal, and equal to its maximum 1 on it), and
nu_n x nu_n -> nu x nu weakly, so limsup integral phi_v d(nu_n x nu_n) <= integral phi_v d(nu x nu) (portmanteau for
bounded usc functions). Also g_n(v) = (n^2 integral phi_v d(nu_n x nu_n) - n) / (n(n-1)) (the n diagonal terms have
phi = 1), so limsup g_n(v) <= G_nu(v) for each v. Both g_n and G_nu are 1-Lipschitz in v
(| |<u,v>| - |<u,w>| | <= |v - w|), so a finite net of directions gives the claim for the maximum. QED

(For atomless nu the diagonal has nu x nu-measure 0 and G_nu(v) is the |cos|-average of the direction distribution of
nu x nu; atoms contribute their squared masses at the full value 1.)

## F3. Bang in the limit is weak only near a line (PROVED, qualitative)

(a) max_v G_nu(v) = 1 iff nu is supported on a line. If nu lives on a line with normal v, phi_v = 1 nu x nu-a.e.
Conversely, G_nu(v) = 1 forces phi_v = 1 nu x nu-a.e., i.e. <x,v> = <y,v> for nu x nu-a.e. pair; then the push-forward
omega of nu by x -> <x,v> has omega x omega(off-diagonal) = 0, so omega is a point mass and nu lives on a line.
(b) For each eta > 0 there is delta(eta) > 0 with max_v G_nu(v) <= 1 - delta(eta) for every probability measure nu on
B at Levy-Prokhorov distance >= eta from all measures supported on a line. Indeed (v, nu) -> integral phi_v d(nu x nu)
is upper semicontinuous (usc in nu as in F2, uniformly Lipschitz in v), so nu -> max_v G_nu(v) is usc. The line measures form a closed set: if nu_m(l_m) = 1 and nu_m -> nu, pass to
l_m -> l (lines meeting B form a compact family); for each eps, l_m cap B lies in the closed eps-neighbourhood l^eps of
l for large m, so nu(l^eps) >= 1 by portmanteau, and nu(l) = 1. Hence the set of nu at distance >= eta from the line
measures is closed in the compact space of probability measures on B (Prokhorov), so compact; an usc function attains its maximum there, and the
maximum is < 1 by (a). QED
So: every weak limit along a subsequence with limsup K rho < 1/(1 - delta(eta)) is within eta of a line measure.
(delta(eta) is not explicit; F3 is a reduction, not a bound.)

## F4. Atomless limits on a line are not near-optimal (PROVED)

If nu is supported on a line l and has no atoms, then K rho(P_n) -> infinity.

Proof. Write l = {<x,w> = h} with |w| = 1, h >= 0, and let D' be the closed disc of radius 1/4 centred at -w/2; then
D' is in B and every point of D' is at distance >= 1/4 from l. We may assume rho < 1/8 (else K rho >= K/8). Fix
delta in (0,1] and eps > 0 with eps(1 + 4/delta) < 1/8. Call a pair {p,q} of P_n tame if dist(p,l), dist(q,l) <= eps and
|p - q| >= delta. A point z of the line pq with |z| <= 1 is z = p + t(q - p) with |t| <= 2/delta, and the signed
distance to l is affine in t, so dist(z,l) <= eps + (2/delta)(2 eps) < 1/8. If y in D' were within rho of the line pq,
the nearest point z has |z| <= 3/4 + rho < 1, so dist(y,l) <= rho + 1/8 < 1/4, impossible. So D' is covered by the
planks of the non-tame pairs; D' has width 1/2, so by Bang's plank theorem (#non-tame) 2 rho >= 1/2, i.e.
K rho >= K/(4 #non-tame). Now #non-tame/K <= 2 nu_n({dist(.,l) >= eps}) n/(n-1) + (n/(n-1)) nu_n x nu_n({|x-y| <= delta}),
and by the portmanteau theorem (closed sets) the limsup is <= 2 nu({dist >= eps}) + nu x nu({|x-y| <= delta})
= nu x nu({|x-y| <= delta}). Hence liminf K rho >= min(lim K/8, 1/(4 nu x nu({|x-y| <= delta}))) for every delta, and
nu x nu({|x-y| <= delta}) -> nu x nu(diagonal) = 0 as delta -> 0 (no atoms), so K rho -> infinity. QED

## F5. A single shrinking cluster: annulus bound (PROVED, refereed; superseded by F5')

If nu = delta_c, liminf K rho >= 1.12 (annuli centred at c; numerics in `atom_bound.py`, floating point). The full
statement and proof are in commit b21ad18; F5' below is stronger and simpler.

## F6. Test regions in the limit (PROVED; refereed 2026-12-06: correct with fixes, applied)

For a closed set S in B and a line L let |L cap S| be the length of L cap S. Put phi_S(x,y) = |l(x,y) cap S| for x != y
(l(x,y) the line xy) and phi_S(x,x) = W(x,S) := sup over lines L through x of |L cap S|, and D_S(nu) = integral of phi_S
d(nu x nu). Claim: area(S) <= 2 D_S(nu) liminf K rho(P_n); so if area(S) > 0, then liminf K rho(P_n) >= area(S) / (2 D_S(nu))
(= +infinity if D_S(nu) = 0).

Proof. We may assume K rho bounded, so rho -> 0. L -> |L cap S| is upper semicontinuous on lines meeting B (S closed:
project L_m cap S orthogonally onto L; the image lies in S^eps and has length cos(angle) |L_m cap S|, so
limsup |L_m cap S| <= |L cap S^eps| for every eps, and |L cap S^eps| decreases to |L cap S|). For rho0 > 0 put
Psi_rho0(x,y) = sup{ |L cap S| : dist(x,L) <= rho0, dist(y,L) <= rho0 } on all of B x B. The constraint set is closed
and the lines meeting B form a compact set, so Psi_rho0 is usc; it is bounded by 2; and it decreases to phi_S as
rho0 -> 0, including W(x,S) on the diagonal (take maximising lines, pass to a convergent subsequence, use usc).
For a line L and its translates L_s at signed distance s, area(plank_rho(L) cap S) = integral_{-rho}^{rho} |L_s cap S| ds.
If rho <= rho0, every line l(p,q)_s with |s| <= rho is admissible for Psi_rho0(p,q), so this area is <= 2 rho Psi_rho0(p,q).
The planks cover B, hence S, so area(S) <= 2 rho sum_pairs Psi_rho0(p,q) <= 2 rho K (n/(n-1)) integral Psi_rho0 d(nu_n x nu_n)
(Psi_rho0 >= 0, so adding the diagonal only increases the right side). By the portmanteau theorem (usc, bounded),
limsup_n integral Psi_rho0 d(nu_n x nu_n) <= integral Psi_rho0 d(nu x nu). Let rho0 -> 0 (dominated convergence,
bound 2). QED
F4 is the case of S a disc away from the line (D_S = 0, area(S) > 0). F5' below is F6 for a layer along the circle.

## F5'. A single shrinking cluster satisfies the conjecture (PROVED; refereed 2026-12-06: correct with fixes, applied; supersedes F5)

If nu = delta_c, |c| = t, then liminf K rho(P_n) >= E(t) + t >= pi/2, where E(t) = integral_0^{pi/2}
sqrt(1 - t^2 sin^2 theta) d theta is the complete elliptic integral of the second kind. (t = 0 is the barrier case,
Paper I cor:barrier for d = 2.) The bound is tight for exact clusters (lines exactly through c need angular density
r(psi)/(2 rho), which gives the same integral).

Proof. Polar coordinates (s, psi) around c, psi measured from the direction of c; r(psi) = distance from c to the unit
circle in direction psi = -t cos psi + sqrt(1 - t^2 sin^2 psi), so r(psi) + r(psi+pi) = 2 sqrt(1 - t^2 sin^2 psi) (chord
through c) and |r(psi) - r(psi+pi)| = 2t|cos psi|. For small W > 0 let a: [0, 2pi) -> [0, infinity) be continuous with
a(psi) <= r(psi), a(psi) + a(psi+pi) <= W, and
  integral_0^pi [r(psi) a(psi) + r(psi+pi) a(psi+pi)] dpsi >= W integral_0^pi max(r(psi), r(psi+pi)) dpsi - o(W).
Choices: for t < 1 and W <= 1 - t, a = W chi with chi(psi) = clamp(1/2 - cos(psi)/(2 delta), 0, 1) (so chi(psi) +
chi(psi+pi) = 1, a <= W <= min r), delta -> 0 slowly; for t = 1, a(psi) = min(W, r(psi)) (near the tangent direction the
chord is shorter than W, and the loss is o(W)). Let S = {c + s e(psi) : r(psi) - a(psi) <= s <= r(psi)}, a closed layer
along the circle (continuous image of a compact set; r is continuous, also at t = 1). Rays in distinct directions meet
only at c, so a line through c in direction psi meets S in length a(psi) + a(psi+pi) <= W; hence D_S(delta_c) =
W(c,S) <= W. area(S) = integral_0^{2pi} (r a - a^2/2) dpsi >= W integral_0^pi max(r(psi), r(psi+pi)) dpsi - o(W). By F6,
liminf K rho >= (1/2) integral_0^pi max(r(psi), r(psi+pi)) dpsi - o(1) = (1/2) integral_0^pi (sqrt(1 - t^2 sin^2 psi)
+ t|cos psi|) dpsi - o(1) = E(t) + t - o(1); let W -> 0. Finally sqrt(1 - t^2 sin^2 theta) >= 1 - t sin theta (square:
t sin theta <= 1), so E(t) >= pi/2 - t and E(t) + t >= pi/2. QED
Numerics (FLOATING POINT, `layer_bound.py`; reproduced independently by the referee): E(t) + t = 1.571, 1.796, 1.967,
2.068, 2.072, 2.000 at t = 0, 0.25, 0.5, 0.75, 0.9, 1; maximum about 2.078 near t = 0.84. A finite layer W = 0.02 at
t = 0.6 gives 2.002 (limit 2.018); W = 0.001 gives 2.017.
(F5, with annuli centred at c, gave only >= 1.12; the layer along the far boundary is much better.)

## F7. Clusters on a line (PROVED; refereed 2026-12-06: correct)

If nu is supported on a line l, with atoms c_j of masses f_j (and possibly an atomless part on l), then
liminf K rho >= pi / (4 sum_j f_j^2). In particular, if every atom has mass <= 1/2, then sum f_j^2 <= max f_j <= 1/2 and
liminf K rho >= pi/2.
Proof. F6 with S = B minus the open strip of width eta around l: off-diagonal pairs of nu lie on l, so phi_S = 0 there;
diagonal mass is sum f_j^2 with W(c_j,S) <= 2 (a chord); area(S) -> pi as eta -> 0. QED

## F8. A variational lower bound for the asymptotic constant (PROVED; refereed 2026-12-06: correct, cosmetic fixes applied)

Let lambda_2(n) = inf over n-point P in B of rho(P), kappa = liminf_n K lambda_2(n), and, for probability measures nu on B,
B(nu) = max( 1/max_v G_nu(v),  sup_S area(S)/(2 D_S(nu)) )   (S over closed subsets of B of positive area).
Then kappa >= kappa_* := min_nu B(nu), and the minimum is attained.
Proof. Along a subsequence realising the liminf choose P_n with K rho(P_n) <= K lambda_2(n) + 1/n, and pass to a weakly
convergent subsequence; F2 and F6 give kappa >= B(nu). nu -> max_v G_nu(v) is usc (F3(b)) and >= 2/pi > 0; nu -> D_S(nu)
is usc (portmanteau; phi_S = inf_rho0 Psi_rho0 is usc by F6). x -> area(S)/(2x) is continuous and decreasing from
[0, infinity] to (0, infinity], so both terms are lsc in nu, and so is B (a max of sups of lsc functions). The space of
probability measures on B is compact (Prokhorov). QED
Also kappa_* <= pi/2, in fact B(delta_0) = pi/2. For nu = delta_0 the Bang term is 1, and for any S,
W(0,S) >= (1/pi) integral_0^pi |L_psi cap S| dpsi = (1/pi) integral_S dA/|y| >= area(S)/pi (psi -> |L_psi cap S| is usc,
hence measurable), so the test term is <= pi/2; the boundary annulus {1 - W <= |y| <= 1} (area 2 pi W - pi W^2,
W(0,S) = 2W) shows it equals pi/2 (also F5' at t = 0).
So the method can give at most the conjectured constant; Conjecture conj:asymp for d = 2 would follow from
B(nu) >= pi/2 for every nu. In fact kappa_* < pi/2 (F10(b)), so this route alone cannot prove the conjecture.

## One principle (unrefereed remarks)

All lower bounds here are of two kinds. (i) Bang (F1-F3): strong for spread configurations, equal to pi/2 when the
spanned directions are equidistributed. (ii) Test measures (F6): for a measure tau on B with X-ray transform
X_tau(L) = lim tau(plank_rho(L))/(2 rho), in the limit K rho >= tau(B) / (2 integral X_tau d(nu x nu)), the diagonal
weighted by the worst line through the point. F4 (disc off the line), F5' (layer along the far boundary) and F7 (disc
minus a strip) are instances; mixing test measures never helps (the bound for a mixture is a mediant). F8 packages both
kinds: Conjecture conj:asymp for d = 2 would follow from max(Bang term, sup over test measures) >= pi/2 for every nu.
The middle ground where neither kind is near pi/2 is open (see below).
F5' is in Paper I as prop:cluster (finite-n form, all but o(n) points within delta_i -> 0 of c; the usc step of F6 is
done directly for the layer).

## Line measures with a dominant atom (exploration, 2026-12-06; FLOATING POINT; now superseded by F9)

Setting: nu on a line l (here a diameter), atoms c_j with masses f_j, max f_j = f > 1/2 (the case F7 misses).
Off-diagonal pairs span l, so away from l the circle is covered by lines through the atoms, sum_j f_j^2 K of them
through c_j. Limit model (`line_atoms_lp.py`): liminf K rho >= 1/(2 t*), with t* = max over angular densities mu_j
(int mu_j = f_j^2) of min over circle points theta of sum_j mu_j(psi_j(theta)) / r_j(theta); the rigorous form is the
dual (circle weights w, as in F5'/F6): K rho >= int w / (2 sum_j f_j^2 M_j(w)), M_j(w) = sup over chords through c_j
of the sum over its ends of w / sin(crossing angle).
Numerics (LP on a 360 x 180 grid; it reads about 1% low, e.g. 1.553 for a single central atom, exact pi/2):
- two atoms, f in {0.55,...,0.9}, positions on a grid: minimum 1.89 (f = 0.9, atoms at 0 and 0.2);
- 60 random configurations of 2-4 atoms with f > 1/2: minimum 1.91; f = 0.99 at the centre: 1.585.
So the limit model stays above pi/2, approaching it only for a single central atom (F5', t = 0).
Structure: a line through a point of l has one end on each side of l, so the covering splits into two coupled
problems on the two arcs. Obstacle to a proof: the far-end weight of F5' for the dominant atom c_0 gives other atoms
c_j near the boundary a large cost M_j (about 4.5 for c_j = -0.9, t = 0.3, growing as the strip around l narrows,
because chords from c_j near the endpoint of l cross the circle at small angles). The universal weight
w(theta) = min(|theta - q_1|, |theta - q_2|)/2 (q_i the endpoints of l; it satisfies w <= sin(phi_c) for every c on l)
gives only 0.586 / sum f_j^2. A proof needs weights adapted to all atoms at once (e.g. F5' weight cut off near the
endpoints of l, plus a separate weight for atoms near the boundary).

## F9. Measures on a line satisfy the conjecture (PROVED; refereed 2026-12-06: correct with fixes, applied)

Uses F6 (and F5' for a tangent line). The final one-variable inequality is checked in exact arithmetic:
`certificates/line_measures/check_endpoint.py` (log `check_endpoint.log.txt`, N = 200, CERTIFIED).
How it was found: the limit covering LP (`line_atoms_lp.py`), the dual circle weights tapered towards l
(`taper_weight.py`), and the transport view (a weight good for every point of l at once is a pair of Kantorovich
potentials between the two arcs; for a diameter the optimum is dist(., l), which is the S' of Lemma 1 below and gives
(a)). The set S' turns the circle weight into a region with an exact power-of-a-point estimate.

Proposition F9. Suppose nu is supported on a line l. Write its atoms as c_j with masses f_j (possibly none, possibly
countably many; sum f_j <= 1) and F = sum_j f_j^2.
(a) liminf_n K rho(P_n) >= 1/F (+infinity if F = 0).
(b) If c_0 is an atom of mass f, t = |c_0|, g = sum_{j != 0} f_j^2, then for every beta in [0,1] (with beta = 0 if t = 0
    and beta = 1 if t = 1) and mu > 0,
      liminf_n K rho(P_n) >= [E(t) + beta t - (pi/mu)(c_f a_f^2 + c_n a_n^2)] / (f^2 + mu g),
    a_f = (1+beta)/2, a_n = (1-beta)/2, c_f = 1/2 + ln(1+t)/4, c_n = 1/2 + ln(1/(1-t))/4 (the term c_n a_n^2 is 0 if
    beta = 1).
(c) Consequently liminf_n K rho(P_n) >= pi/2.

Proof.

If l cap B is a single point q (l tangent), then nu = delta_q, so F = f = 1, g = 0, t = 1, beta = 1: (a) claims >= 1,
(b) claims 2 - (pi/mu)(1/2 + ln2/4) < 2 and (c) claims pi/2, all implied by F5' (single cluster, bound E(1) + 1 = 2).
So assume h := dist(0, l) < 1. Write d(x) = dist(x, l).

Lemma 1 (power of a point). For W' > 0 let S' = {x in B : 1 - |x|^2 <= W' d(x)} (closed). Let c in l cap B, let L be a
line through c at angle a to l, e a unit vector along L, and L cap B = {c + s e : -r' <= s <= r}, r, r' >= 0,
D = r + r'. Put sigma = W' sin a. Then
 (i) S' cap {c + s e : 0 <= s <= r} = {c + s e : r - b <= s <= r} (up to the single point s = 0), where
     b = [(D + sigma) - sqrt((D + sigma)^2 - 4 sigma r)]/2, and b >= sigma r/(D + sigma); likewise on the other side
     with r' in place of r (length b'). (If D = 0, i.e. c on the circle and L tangent there, then b = b' = 0.)
 (ii) |L cap S'| <= b + b' <= sigma <= W'. In particular W(c, S') <= W', and |l cap S'| = 0.
Proof. 1 - |c + s e|^2 is a quadratic in s with leading coefficient -1 vanishing at s = r and s = -r', so it equals
(r - s)(r' + s); and d(c + s e) = |s| sin a. If sigma = 0 (L = l) the set is {s : (r - s)(r' + s) <= 0} cap [-r', r],
two points. Let sigma > 0. On [0, r], q(s) = (r - s)(r' + s) - sigma s is concave with q(0) = r r' >= 0 and
q(r) = -sigma r <= 0, so {q > 0} is an interval (containing 0 if q(0) > 0) and {q <= 0} cap [0, r] = [s_+, r] (plus
possibly {0}), s_+ the larger root; r - s_+ = [(D + sigma) - sqrt((r - r' - sigma)^2 + 4 r r')]/2 and
(r - r' - sigma)^2 + 4 r r' = (D + sigma)^2 - 4 sigma r (>= (D - sigma)^2 >= 0 as r <= D). Rationalizing,
b = 2 sigma r/((D + sigma) + sqrt(...)) >= sigma r/(D + sigma). For (ii) let X = D + sigma, u = sqrt(X^2 - 4 sigma r),
v = sqrt(X^2 - 4 sigma r'); b + b' = X - (u + v)/2, so it suffices that u + v >= 2D. Now (u + v)^2 =
2X^2 - 4 sigma D + 2uv = 2D^2 + 2 sigma^2 + 2uv, so we need uv >= D^2 - sigma^2; trivial if sigma >= D, otherwise
square: (uv)^2 = X^2 (X^2 - 4 sigma D) + 16 sigma^2 r r' = X^2 (D - sigma)^2 + 16 sigma^2 r r' >= (D - sigma)^2 X^2 =
(D^2 - sigma^2)^2. QED

Polar coordinates. For c in l cap B and a direction psi let r(psi) be the distance from c to the circle along e(psi),
D(psi) = r(psi) + r(psi + pi) (the chord), and s_psi = |sin(psi - gamma)|, gamma the direction of l; the end point
x(psi) = c + r(psi) e(psi), with polar angle theta(psi), has d(x(psi)) = r(psi) s_psi. The chord through c in direction psi meets the circle
at equal angles phi at both ends, sin phi = D/2, and d theta / d psi = r / sin phi = 2r/D.

Lemma 2. liminf_{W' -> 0} area(S')/W' >= 2.
Proof. Take c = c* the foot of the perpendicular from 0 to l (|c*| = h < 1). By Lemma 1(i), area(S') =
integral_0^{2 pi} (r b - b^2/2) d psi with b >= W' s_psi r/(D + W') and b <= sigma <= W', so area(S')/W' >=
integral r^2 s_psi/(D + W') d psi - pi W', which increases to integral_0^{2 pi} r^2 s_psi / D d psi as W' -> 0. By the
change of variables theta = theta(psi), this is (1/2) integral_0^{2 pi} d(e(theta)) d theta = (1/2) integral_0^{2 pi}
|sin theta - h| d theta (coordinates with l = {y = h}); as a function of h this is even (theta -> -theta) and convex,
so it is >= its value 4/2 = 2 at h = 0. QED

Proof of (a). Apply F6 to S' (area > 0 for small W' by Lemma 2). Off the diagonal, nu x nu lives on pairs of distinct
points of l, for which phi_{S'} = |l cap S'| = 0. The diagonal has nu x nu-mass F, carried by the atoms, and
phi_{S'}(c_j, c_j) = W(c_j, S') <= W' (Lemma 1). So D_{S'}(nu) <= F W', and liminf K rho >= area(S')/(2 F W'); let
W' -> 0 and use Lemma 2. If F = 0, D_{S'} = 0. QED

Proof of (b). Polar coordinates around c_0, psi measured from the direction of c_0 (any if t = 0); r' = r(psi + pi).
Then r r' = 1 - t^2, D = 2 sqrt(1 - t^2 sin^2 psi), r - r' = -2t cos psi, and p := r/D = r^2/(r^2 + 1 - t^2) is
increasing in r in [1 - t, 1 + t], so p in [(1-t)/2, (1+t)/2]; p(psi + pi) = 1 - p(psi).
(If t = 0, then beta = 0 by assumption.) Fix eta in (0, 1/4) and
  alpha(psi) = 1/2 + (beta/2) k((p(psi) - 1/2)/eta),  k(x) = max(-1, min(1, x)),
alpha(psi) + alpha(psi + pi) = 1 (k odd), alpha = a_f where p >= 1/2 + eta, a_n where p <= 1/2 - eta.
For W > 0 let a = min(W alpha, r) (a = 0 where r = 0). Then a is continuous in psi: for t < 1, D > 0 and p, alpha are
continuous; for t = 1, a = min(W, r) where cos psi < 0 and a = 0 otherwise, continuous as r -> 0 at psi = +-pi/2.
So L_0 = {c_0 + s e(psi) : r - a <= s <= r}, the continuous image of {(psi, lambda) : lambda in [0, 1]} under
(psi, lambda) -> c_0 + (r - lambda a) e(psi), is closed (and in B). Let S = L_0 cap S'
with W' = mu W. Rays from c_0 meet only at c_0, so a line through c_0 in direction psi meets L_0 in length
a(psi) + a(psi + pi) <= W: W(c_0, S) <= W. By Lemma 1, W(c, S) <= mu W for every c in l cap B, and |l cap S| = 0.
So, as in (a), D_S(nu) <= f^2 W + g mu W.
Area: on the ray in direction psi, S is {r - m <= s <= r} with m = min(a, b) = min(W alpha, b) (b <= r), so
area(S) = integral_0^{2 pi} (r m - m^2/2) d psi, and m >= W min(alpha, mu s_psi r/(D + mu W)), m <= W. Hence
area(S)/W >= integral r min(alpha, mu s_psi r/(D + mu W)) d psi - pi W, which increases, as W -> 0, to
2 J_eta, J_eta := (1/2) integral_0^{2 pi} r min(alpha, mu p s_psi) d psi. By F6, liminf K rho >= J_eta/(f^2 + mu g) (if J_eta <= 0 there
is nothing to prove; otherwise area(S) > 0 for small W, as F6 requires).
Now J_eta = (1/2) integral r alpha - (1/2) Loss, Loss = integral_0^{2 pi} r (alpha - mu p s_psi)_+ d psi.
Main term: r alpha + r' alpha' = D/2 + (beta/2) k(.) (r - r'), and k(.)(r - r') >= |r - r'| - 2 eta D (k has the sign of
r - r'; if |p - 1/2| < eta then |r - r'| = D |2p - 1| < 2 eta D). With integral_0^pi D/2 = 2E(t) and
integral_0^pi |r - r'| = 4t: (1/2) integral_0^{2 pi} r alpha >= E(t) + beta t - beta pi eta.
Loss: Loss = integral_0^pi D [p (alpha - mu p s)_+ + p' (alpha' - mu p' s)_+] d psi with s = s_psi (the same for psi and
psi + pi), p' = 1 - p, alpha' = 1 - alpha. By symmetry of the bracket assume p >= 1/2. Then alpha <= a_f and
p in [1/2, (1+t)/2]; if p >= 1/2 + eta then alpha' = a_n and p' in [(1-t)/2, 1/2]. So the bracket is at most
G_f(s) + G_n(s), with G_f(s) = max_{p in [1/2,(1+t)/2]} p (a_f - mu p s)_+ and G_n(s) = max_{p in [(1-t)/2, 1/2]}
p (a_n - mu p s)_+, except on T = {psi : |p - 1/2| < eta}, where it is at most G_f(s) + 1/4. As |p - 1/2| =
t |cos psi|/D >= t |cos psi|/2, T has measure <= 2 pi eta/t (t > 0; for t = 0, beta = 0 and alpha = 1/2 = a_f = a_n,
so no exception). G_f, G_n are nonincreasing in s, D <= 2, s_psi has period pi, and |sin u| >= 2|u|/pi on
[-pi/2, pi/2], so
  Loss <= 2 integral_{-pi/2}^{pi/2} (G_f + G_n)(|sin u|) du + pi eta/t <= 2 pi integral_0^inf (G_f + G_n) + pi eta/t.
Lemma 3. For 0 < p1 <= p2, A >= 0, mu > 0: integral_0^inf max_{p in [p1,p2]} p (A - mu p s)_+ ds =
(A^2/mu)(1/2 + (1/4) ln(p2/p1)).
Proof. Substitute s = A x/mu (A > 0): (A^2/mu) integral_0^inf max_p p (1 - p x)_+ dx. For x <= 1/(2 p2) the max is
p2 (1 - p2 x); for 1/(2 p2) <= x <= 1/(2 p1) it is 1/(4x) (at p = 1/(2x)); for x >= 1/(2 p1) it is p1 (1 - p1 x)_+.
The three integrals are 3/8, (1/4) ln(p2/p1), 1/8. QED
Hence (G_n = 0 if a_n = 0, also when t = 1) integral_0^inf G_f = c_f a_f^2/mu, integral_0^inf G_n = c_n a_n^2/mu, and
J_eta >= E(t) + beta t - (pi/mu)(c_f a_f^2 + c_n a_n^2) - pi eta - pi eta/(2t) (the last term absent if
t = 0). Let eta -> 0. QED

Proof of (c). Let f be the largest atom mass (if there are no atoms, (a) gives +infinity).
If f <= 1/2, then F <= f sum f_j <= 1/2. If 1/2 <= f <= 7/10, then F <= f^2 + (1 - f)^2 <= 29/50 (convex in f; the
values at 1/2 and 7/10 are 1/2 and 29/50). In both cases (a) gives >= 50/29 > pi/2 (as 29 pi < 100).
Let f > 7/10, so g <= (sum_{j != 0} f_j)^2 <= (1 - f)^2. Apply (b) with beta = t. E is concave in m = t^2 (the
integrand sqrt(1 - m sin^2) is), with E = pi/2 at m = 0 and 1 at m = 1, so E(t) >= pi/2 - (pi/2 - 1) t^2 and the
numerator in (b) is >= A - B/mu with A = pi/2 + (2 - pi/2) t^2, B = pi (c_f a_f^2 + c_n a_n^2), a_f = (1+t)/2,
a_n = (1-t)/2. If g = 0 let mu -> infinity: the bound is >= A/f^2 >= pi/2. If g > 0 take mu = sqrt(2B/(pi g)):
A - B/mu - (pi/2)(f^2 + mu g) = A - (pi/2) f^2 - sqrt(2 pi B g) >= M(f) := A - (pi/2) f^2 - sqrt(2 pi B)(1 - f).
M is concave in f, M(1) = (2 - pi/2) t^2 >= 0, and M(7/10) > 0 for all t in [0,1] by an exact-arithmetic check
(certificates/line_measures/check_endpoint.py: interval subdivision of [0,1] into 200 parts, monotonicity of A, of
c_f a_f^2 and of c_n a_n^2 = phi(1 - t), phi(x) = (1/2 + ln(1/x)/4) x^2/4 increasing on (0,1]; 333/106 < pi < 355/113;
upper bounds for ln from the atanh series with tail bound; smallest slack in the squared inequality 0.143; in
floating point, min_t M(7/10) is about 0.086, at t about 0.53). So M >= 0 on [7/10, 1], i.e. the
bound in (b) is >= pi/2. QED


## F10. Stability of F9, and its failure at delta_0: kappa_* < pi/2 (PROVED; refereed 2026-12-06: correct with fixes, applied)

Uses F3(b), F8, F9. Notation of F8 (B(nu), kappa_*); here B also denotes the disc.

Proposition F10. Let Lambda be the set of probability measures on B supported on a line, and d the Levy-Prokhorov metric.
(a) (Stability of F9 away from delta_0.) B(nu_0) > pi/2 for every nu_0 in Lambda other than delta_0. Hence for every
    eta > 0 there is eps > 0 such that B(nu) > pi/2 whenever d(nu, nu_0) < eps for some nu_0 in Lambda with
    d(nu_0, delta_0) >= eta.
(b) (Failure at delta_0.) Let sigma_eps be the uniform probability measure on the circle |x| = eps. For 0 < f < 1 and
    0 < eps < 1 - f^2, the measure nu = (1 - f) delta_0 + f sigma_eps has B(nu) < pi/2. In particular kappa_* < pi/2,
    and there are nu with B(nu) < pi/2 arbitrarily close to delta_0 (d(nu, delta_0) <= eps).

Proof of (a). Let nu_0 in Lambda, nu_0 != delta_0, on a line l; use the notation of F9 (atoms c_j, masses f_j, largest
mass f at c_0, t = |c_0|, g = sum_{j != 0} f_j^2, F = sum f_j^2). B(nu_0) >= sup_S area(S)/(2 D_S(nu_0)), and F9
bounds this supremum below by the bound of F9(a) or (b), as follows.
 - No atoms: F = 0, and the proof of F9(a) gives a closed S' with area(S') > 0 and D_{S'}(nu_0) = 0, so B = +infinity.
 - f <= 7/10: F9(a) and the first step of F9(c) give B >= 50/29 > pi/2.
 - f > 7/10, g > 0: in the proof of F9(c), the bound of F9(b) minus pi/2 is >= M(f)/(f^2 + mu g) with mu > 0, and
   M(f) > 0 for 7/10 <= f < 1 (M is concave in f, M(7/10) > 0, M(1) >= 0); here f < 1 since g > 0.
 - f > 7/10, g = 0: F9(b) with mu -> infinity gives B >= A/f^2 with A = pi/2 + (2 - pi/2) t^2 >= pi/2; this is > pi/2
   unless f = 1 and t = 0, i.e. nu_0 = delta_0.
Now fix eta > 0 and let C = {nu_0 in Lambda : d(nu_0, delta_0) >= eta} (if C is empty there is nothing to prove). Lambda is closed (proof of F3(b)), so C is a
closed subset of the compact space of probability measures on B, hence compact. B is lower semicontinuous (F8), so it
attains its minimum m on C, and m > pi/2 by the above (m = +infinity allowed). Pick a with pi/2 < a < m. The set
U = {nu : B(nu) > a} is open (lsc) and contains the compact set C, so it contains {nu : d(nu, C) < eps} for some
eps > 0. QED

Proof of (b). Bang term. sigma_eps has no atoms, so (nu x nu)(diagonal) = (1 - f)^2. nu x nu is invariant under
(x, y) -> (Rx, Ry) for every rotation R, and |<u(Rx,Ry), Rv>| = |<u(x,y), v>|, so G_nu(Rv) = G_nu(v): G_nu is constant.
Averaging over v in the unit circle, (1/2pi) integral |<u, v>| dv = 2/pi for each unit u, so
  G_nu = (1 - f)^2 + (1 - (1 - f)^2)(2/pi) > 2/pi   (as f < 1 and 2/pi < 1),
and the Bang term 1/max_v G_nu(v) is < pi/2.
Test term. For psi in [0, 2pi) and s >= 0 let L(psi, s) = {x : <x, e(psi)> = s}, e(psi) = (cos psi, sin psi), and for a
closed S in B let X(psi, s) = |L(psi, s) cap S|.
Claim: for 0 <= s < 1, integral_0^{2pi} X(psi, s) dpsi = 2 integral_{S cap {|y| > s}} dA(y) / sqrt(|y|^2 - s^2).
Indeed y(psi, tau) = s e(psi) + tau e(psi)^perp has Jacobian |det(s e^perp - tau e, e^perp)| = |tau|; every y with
|y| > s has exactly two preimages in [0, 2pi) x R, both with |tau| = sqrt(|y|^2 - s^2) (the two lines through y at
distance s from 0 if s > 0; psi and psi + pi if s = 0); points with |y| < s have none, and |y| = s is a null set.
Tonelli (1_S is Borel) and integral_R 1_S(y(psi, tau)) dtau = X(psi, s) give the claim.
Write D_S(nu) = (1-f)^2 W(0,S) + 2f(1-f) integral |l(0,x) cap S| dsigma(x) + f^2 integral |l(x,y) cap S| d(sigma x sigma)
(sigma x sigma gives the diagonal measure 0). Then:
 - W(0,S) = sup_psi X(psi, 0) >= (1/2pi) integral_0^{2pi} X(psi, 0) dpsi = (1/pi) integral_S dA/|y|.
 - For x = eps e(theta), l(0,x) = L(theta + pi/2, 0); theta is uniform, so the middle integral is (1/pi) integral_S dA/|y|.
 - For x = eps e(theta_1), y = eps e(theta_2), theta_1 != theta_2, write theta_1 = theta_2 + delta; then l(x,y) = L(psi, s)
   with s = s(delta) = eps |cos(delta/2)|. Under sigma x sigma, (theta_2, delta) is uniform on the torus; rotating both
   points by theta fixes delta and shifts psi by theta, so psi = theta_2 + c(delta) mod 2pi is uniform given delta.
   So the last integral is
   (1/2pi) integral_0^{2pi} (1/pi) integral_{S cap {|y| > s(delta)}} dA/sqrt(|y|^2 - s(delta)^2) ddelta.
Hence D_S(nu) >= (1/pi) integral_S Kfun(|y|) dA with
  Kfun(r) = (1 - f^2)/r + f^2 (1/2pi) integral_0^{2pi} 1_{r > s(delta)} (r^2 - s(delta)^2)^{-1/2} ddelta,
using (1-f)^2 + 2f(1-f) = 1 - f^2. For eps <= r <= 1, s(delta) <= eps <= r, so (r^2 - s^2)^{-1/2} >= (1 - s^2)^{-1/2}
and Kfun(r) >= 1 - f^2 + f^2 E_eps, E_eps = (1/2pi) integral_0^{2pi} (1 - eps^2 cos^2(delta/2))^{-1/2} ddelta > 1
(the integrand is >= 1 with equality only at delta = pi). For 0 < r < eps, Kfun(r) >= (1 - f^2)/r > (1 - f^2)/eps > 1.
So Kfun >= k_0 := min(1 + f^2 (E_eps - 1), (1 - f^2)/eps) > 1 on (0, 1], and area(S) <= (pi/k_0) D_S(nu) for every
closed S in B. For area(S) > 0 this gives D_S > 0 and area(S)/(2 D_S(nu)) <= (pi/2)/k_0 < pi/2.
Both terms of B(nu) are therefore < pi/2 (the supremum over S is <= (pi/2)/k_0), so B(nu) < pi/2 and
kappa_* = min B <= B(nu) < pi/2. Finally d(nu, delta_0) <= eps: the coupling X = 0, Y ~ nu has |X - Y| <= eps a.s. QED
More generally, for every f in [0,1] and eps in (0,1] the proof gives sup_S area(S)/(2 D_S(nu)) <= (pi/2)/inf_{(0,1]} Kfun
(at eps = 1, s(delta) = 1 only on a null set); the hypothesis eps < 1 - f^2 only makes inf Kfun > 1 evident. For an
annulus W(0,S) equals its average, so thin annuli at the minimising radius show this bound is sharp on the family.

Numerics (FLOATING POINT, `mixture_upper.py`; a minimum over r of Kfun on a grid, so the test bound is approximate):
using the general bound above (not the hypothesis of (b)), the best upper bound for B on this family is about 1.34:
1.3395 at f = 0.45, eps = 0.975 to 0.99 (Bang term 1/G = 1.3395, test bound 1.33 at eps = 0.99; min Kfun = 1.18 > 1);
at eps = 1 it is 1.341. Near delta_0 the drop is small (eps = 0.1: 1.567). So kappa_* is at most
about 1.34 (floating point; other families may give less): the F8 method cannot prove the conjecture pi/2, though it
may still beat Paper I's target 181/180.

## F11. Joint bound: one line measure for Bang, test regions and local Bang (PROVED; refereed 2026-12-06: correct with fixes, applied)

Uses F6 (usc of X_S) and the sign argument of Paper I's lem:bang.

Lines. Let Lspace be the set of lines meeting B, L = {x : <x,u> = c} with |u| = 1, |c| <= 1, i.e. the quotient of
S^1 x [-1,1] by (u,c) ~ (-u,-c): a compact metric space. The functions L -> |<u_L, v>| (v fixed) and
L -> dist(z, L) = |<z,u> - c| (z fixed) are well defined and continuous. For a closed S in B, X_S(L) = |L cap S|; we also use lines with |c| <= 2, setting X_S = 0 on lines missing B (X_S stays
upper semicontinuous: lines with |c| > 1 form an open set where X_S = 0, and limits at tangent lines are 0).
For P_n (n distinct points in B), K = C(n,2), the line measure is lambda_n = (1/K) sum_{pairs {p,q}} delta_{l(p,q)}, a
probability measure on Lspace. Lines spanned by several pairs (collinear triples) are counted with multiplicity;
Lemma A and the covering sums allow repeated lines.

Lemma A (local Bang). If the closed eps-planks around lines L_1..L_k (unit normals u_i) cover a closed disc
D = D(z,R) in R^2, R > 0, then eps * max_{|v|=1} sum_{i in I} |<u_i, v>| >= R, where I = {i : dist(z, L_i) <= R + eps}.
Proof. A plank with i not in I misses D, so the planks with i in I cover D; in particular I is nonempty. Write
L_i = {<x,u_i> = m_i} and m_i' = m_i - <z,u_i>. For eps' > eps choose signs xi_i (i in I) maximising
|y_xi|^2 - 2 eps' sum xi_i m_i', y_xi = eps' sum_{i in I} xi_i u_i. Flipping xi_l changes this by
-4 eps' [xi_l(<y_xi,u_l> - m_l') - eps'] <= 0, so |<z + y_xi, u_l> - m_l| = |<y_xi,u_l> - m_l'| >= eps' > eps for every
l in I. So z + y_xi is in no plank with index in I, hence not in D: |y_xi| > R. With w = y_xi/|y_xi|,
R < <y_xi, w> <= eps' sum_I |<u_i, w>|. Let eps' -> eps. QED
(For D = B, z = 0, R = 1 this is Paper I's lem:bang, whose proof is the same.)

Proposition F11. Suppose lambda_n -> lambda weakly along a subsequence. Then, along that subsequence,
liminf K rho(P_n) >= B(lambda), where
B(lambda) is the largest of
 (i)   1 / max_v integral |<u_L, v>| dlambda(L)                                   (Bang),
 (ii)  sup_S area(S) / (2 integral X_S dlambda), S closed in B, area(S) > 0          (test regions),
 (iii) sup over closed discs D(z,R) in B, R > 0, of R / max_v integral_{dist(z,L) <= R} |<u_L, v>| dlambda(L)
                                                                                 (local Bang),
each ratio read as +infinity when its denominator is 0. (The denominator in (i) is never 0: the max over v is at
least the average over v, 2/pi.)
If moreover nu_n -> nu (empirical point measures), with atoms c_j of masses f_j, then
  lambda = T_#((nu x nu) restricted to {x != y}) + sum_j f_j^2 lambda_j,
where T(x,y) = l(x,y) and each lambda_j is a probability measure on lines through c_j.

Proof. Let l be the liminf along the given subsequence; we may assume l < infinity and pass to a further subsequence
realising it, so K rho is bounded and, as K -> infinity, rho -> 0. A derived inequality area(S) <= 2 l * 0 or
R <= l * 0 below is impossible, which is why a zero denominator gives +infinity.
(i) The planks cover B, so by Lemma A with D = B: K rho max_v integral |<u_L,v>| dlambda_n >= 1. The integrand is
continuous on Lspace and 1-Lipschitz in v, so max_v integral ... dlambda_n -> max_v integral ... dlambda (finite net in
v). Hence liminf K rho >= (i).
(ii) For a line L and its parallel translates L_s at signed distance s, area(plank_rho(L) cap S) =
integral_{-rho}^{rho} X_S(L_s) ds <= 2 rho Psi_r0(L) for rho <= r0, Psi_r0(L) = sup_{|s| <= r0} X_S(L_s). X_S is upper
semicontinuous on Lspace (F6), so Psi_r0 is usc (sup over a compact parameter of a jointly usc function), bounded by 2,
and Psi_r0 decreases to X_S as r0 -> 0 (take maximising s_m -> 0 and use usc). Here L_s may miss B (then X_S = 0);
the signed translate is not defined on the quotient, but Psi_r0 is, since the range |s| <= r0 is symmetric. The planks cover S, so
area(S) <= 2 rho K integral Psi_r0 dlambda_n; limsup_n integral Psi_r0 dlambda_n <= integral Psi_r0 dlambda
(portmanteau, usc bounded); let r0 -> 0 (monotone convergence). So area(S) <= 2 (liminf K rho) integral X_S dlambda.
(iii) By Lemma A with D = D(z,R) (contained in B, so covered): K rho max_v h_n(v) >= R with
h_n(v) = integral_{dist(z,L) <= R + rho} |<u_L,v>| dlambda_n <= integral g_{r0,v} dlambda_n for rho <= r0, where
g_{r0,v}(L) = 1_{dist(z,L) <= R + r0} |<u_L,v>| is usc (closed indicator times continuous, nonnegative) and bounded.
Portmanteau gives limsup_n integral g_{r0,v} dlambda_n <= integral g_{r0,v} dlambda =: H_r0(v) for each v. The maps
v -> integral g_{r0,v} dlambda_n and H_r0 are 1-Lipschitz, so (finite net) limsup_n max_v h_n <= max_v H_r0. As r0
decreases to 0, H_r0 decreases pointwise to H(v) = integral_{dist(z,L) <= R} |<u_L,v>| dlambda (dominated convergence);
the H_r0 are 1-Lipschitz on the compact circle, so the convergence is uniform (Dini) and max H_r0 -> max H. Hence
R <= (liminf K rho) max_v H(v).
Structure. Let Z = {(x, y, L) in B x B x Lspace : x in L, y in L}, a closed set. Put
Gamma_n = (1/(n(n-1))) sum over ordered pairs (p, q), p != q, of delta_{(p, q, l(p,q))}, a probability measure on Z.
Its Lspace-marginal is lambda_n (each unordered pair occurs twice), and its B x B-marginal is
(n/(n-1)) (nu_n x nu_n - (1/n^2) sum_p delta_{(p,p)}), which converges weakly to nu x nu (the subtracted part has mass
1/n). Pass to a further subsequence with Gamma_n -> Gamma; Gamma is a probability measure carried by Z (closed), with
marginals nu x nu and lambda (projections are continuous).
Off the diagonal: for x != y the fibre {L : (x, y, L) in Z} is the single line T(x, y), and T is continuous on the open
set {x != y}. So Gamma restricted to {x != y} x Lspace is carried by the graph of T and has first marginal
(nu x nu) restricted to {x != y}; a measure carried by the graph of a Borel map with first marginal m equals (id, T)_# m.
On the diagonal: (nu x nu)(diagonal) = sum_j f_j^2, carried by the points (c_j, c_j). Put
lambda_j = Gamma({(c_j, c_j)} x .)/f_j^2, a probability measure, carried by {L : c_j in L} because Gamma(Z^c) = 0.
Projecting Gamma = Gamma|{x != y} + sum_j Gamma|{(c_j,c_j)} x Lspace to Lspace gives
lambda = T_#((nu x nu)|{x != y}) + sum_j f_j^2 lambda_j. QED

Remark (comparison with F8). Call lambda admissible for nu if it has the form T_#((nu x nu)|{x != y}) +
sum_j f_j^2 lambda_j with lambda_j probability measures on lines through c_j. For every admissible lambda, B(lambda) >= B(nu) of F8: the Bang integrand satisfies
integral |<u_L,v>| dlambda_j <= 1 = phi_v(c_j, c_j), and integral X_S dlambda_j <= W(c_j, S); the local Bang term (iii)
is new. So the joint bound kappa_joint := inf over nu and admissible lambda of B(lambda) satisfies
kappa >= kappa_joint >= kappa_* (kappa = liminf_n K min rho over n-point sets: take near-minimisers, a subsequence
realising the liminf, and a further one along which nu_n and lambda_n converge; the limit is admissible).

On the F10 family (FLOATING POINT, `joint_bound.py`; grids eps in {0.1, 0.3, ..., 0.99, 1}, f in [0.02, 0.98] step
0.04, cluster direction law with density >= p/pi and the rest on one direction (the adversary's best), p step 0.025,
local Bang on small discs at radius r in [0.5, 1], v on a 46-point grid): min over (f, p) of
max((i), rotation-invariant (ii), small-disc (iii)) is pi/2 for every eps, attained at p = 1 (uniform cluster
directions, where (i) = pi/2); for p < 1 the small-disc term near the boundary exceeds pi/2. So on this family the joint
bound reaches the conjectured constant, where F8 gives only about 1.34 (F10).
Heuristic (unrefereed): for small discs at boundary points e, take v = the tangent t_e in (iii). A line crossing the
circle at angle phi is met by the discs along an arc of length about 2R/sin(phi) at each end and contributes
|<u_L, t_e>| = sin(phi), so the average over e of sum_{L meets D(e,R)} |<u_L, t_e>| is about (2R/pi) times the total
mass, independent of the crossing angles. This is the source of pi/2; the obstruction to a general argument is the
max over v (lines crossing nearly tangentially have |<u_L, radial>| near 1), which thin ellipses along the boundary
instead of discs might control.

## Where this leaves the asymptotic problem

Proved: in the limit, Bang alone gives pi/2 when the spanned directions are equidistributed (op:stability) and is
weak only near line measures (F3); on lines, atomless limits are impossible (F4), and every measure on a line gives
>= pi/2 (F9; it contains F7), strictly except delta_0, and so does a neighbourhood of the line measures away from
delta_0 (F10(a)). But kappa_* < pi/2 (F10(b); about 1.34 or less, floating point): the two kinds of bound taken
separately (F8) cannot prove the conjecture. Remaining:
- real configurations shaped like the F10 measures (FLOATING POINT, `mixture_configs.py`): a small cluster (polygon or
  segment) at the centre plus points on |x| = eps gives K rho >= 5.38 (n = 30) and 6.72 (n = 20) over a scan of shapes;
  a crude local search (single-point random moves) from the best n = 20 shape reaches 6.21, from a random start 7.31.
  No sign of K rho < pi/2: the cluster-to-circle lines come in only k directions and nearly coincide, a loss the limit
  bound does not see. (Paper I's constructions, centre clusters with spread directions, give about 9 pi/14 = 2.02.)
- combined bounds: F11 puts Bang, test regions and local Bang on one limiting line measure; on the F10 family it reaches
  pi/2 (floating point). Open: whether kappa_joint >= pi/2 in general (that would be the conjecture's limit form for
  this method), and a rigorous (exact-arithmetic) version on the F10 family;
- an explicit kappa_* >= c with c > 181/180 would still improve Paper I's asymptotic bound.

## Exploration (FLOATING POINT, `fourier_check.py`, n = 144)

| set | mu_1 | mu_2 | mu_3 | mu_4 | max g |
|---|---|---|---|---|---|
| square grid 12x12 | 0.000 | 0.005 | 0.000 | 0.066 | 0.6377 |
| random disc | 0.024 | 0.004 | 0.008 | 0.003 | 0.6469 |
| regular 144-gon | 0 | 0 | 0 | 0 | 0.6366 = 2/pi |
| thin strip, width 0.1 | 0.900 | 0.816 | 0.743 | 0.675 | 0.9674 |
| thin strip, width 0.6 | 0.510 | 0.271 | 0.133 | 0.054 | 0.8339 |

(|mu_k| = |muhat_k|.) Spread-out sets have Bang within 2% of the conjectured constant; only thin sets have large low
modes, as F1-F3 predict.

## Files
- `fourier_check.py`: direction modes and max g for sample sets (floating point). `python3 -I -B fourier_check.py`
- `atom_bound.py`: beta(t) of the superseded F5 (floating point). `python3 -I -B atom_bound.py`
- `layer_bound.py`: E(t) + t of F5' and a finite-layer check (floating point). `python3 -I -B layer_bound.py`
- `line_atoms_lp.py`: limit covering LP for atoms on a line (floating point). `python3 -I -B line_atoms_lp.py`
- `taper_weight.py`: F9 candidate bound, distance and angle tapers (floating point). `python3 -I -B taper_weight.py`
- `mixture_upper.py`: upper bound for B(nu) on the F10 family (floating point). `python3 -I -B mixture_upper.py`
- `mixture_configs.py`: K rho of finite cluster-plus-circle configurations, crude local search (floating point).
- `joint_bound.py`: the F11 joint bound on the F10 family (floating point). `python3 -I -B joint_bound.py`
