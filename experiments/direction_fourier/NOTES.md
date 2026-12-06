# Asymptotic lower bounds in the plane: Bang in the limit, and where it is weak

Status (2026-12-06): F1-F5 PROVED (refereed: accept with fixes, applied); F5', F6, F7, F8 PROVED (refereed 2026-12-06: F7 correct; F5', F6, F8 correct with fixes, applied). Numerics FLOATING POINT (exploration only).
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
B(nu) >= pi/2 for every nu. We do not know whether kappa_* = pi/2.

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

## Where this leaves the asymptotic problem

Proved: in the limit, Bang alone gives pi/2 when the spanned directions are equidistributed (op:stability) and is
weak only near line measures (F3); on lines, atomless limits are impossible (F4), and clusters all of mass <= 1/2
(F7) or a single cluster anywhere (F5') give >= pi/2. Remaining:
- a line measure with one atom of mass > 1/2 plus other mass on the line (expected >= pi/2 by combining the layer of
  F5' with F7; the other atoms' lines meet the layer at angles bounded below once the layer is cut near the endpoints of
  l, but the constants are not yet worked out);
- measures near but not on a line, and spread measures whose directions are not equidistributed (e.g. uniform on a
  square: Bang gives 1.568, just below pi/2 = 1.571, in floating point): an explicit lower bound for kappa_* needs a
  quantitative combination of the Bang term and test regions.
An explicit kappa_* >= c with c > 181/180 would improve Paper I's asymptotic bound; F5' and F7 suggest c well above 1.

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
