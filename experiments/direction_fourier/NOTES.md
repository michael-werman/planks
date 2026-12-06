# Asymptotic lower bounds in the plane: Bang in the limit, and where it is weak

Status (2026-12-06): F1-F5 PROVED (refereed: accept with fixes, applied). Numerics FLOATING POINT (exploration only).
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

## F5. A single shrinking cluster (PROVED)

If nu = delta_c, then liminf K rho(P_n) >= beta(|c|), where

    beta(t) = max( (pi/2)(1 - t),  sup { L(t,R)/2 : R^2 > 1 - t^2 } ),
    L(t,R) = length of the circle C(c,R) inside B = 2R (pi - arccos gamma), gamma = (1 - t^2 - R^2)/(2Rt) clipped to [-1,1]
    for t > 0; L(0,R) = 2 pi R for R <= 1 and 0 for R > 1.
(For t > 0 the first term of the max is redundant: R = sqrt(1-t^2) gives L/2 = (pi/2) sqrt(1-t^2) >= (pi/2)(1-t).)

Proof. We may assume K rho bounded along the sequence, so rho -> 0. Choose r_n -> 0 with nu_n(D(c,r_n)) -> 1 (possible
by weak convergence). Lines through two points of D(c,r_n) ("tame") pass within r_n of c; the number of other lines is
o(K). We use areas, not arc lengths (a plank near-tangent to a circle covers an arc of length about sqrt(rho), not rho).
Fix 0 < R1 < R2 and let A = {R1 <= |y - c| <= R2} (annulus around c). Any plank of half-width rho meets A in area
<= 2 rho (2 R2 + 2 rho) = O(rho), so the o(K) non-tame planks cover area o(K rho) = o(1). A tame plank (line within r_n
of c) meets A in two pieces, around the two rays from (near) c, each of area <= 2 rho (R2 - R1)(1 + o(1)).
(i) If R2 <= 1 - t, A lies in B and must be covered: pi (R2^2 - R1^2) <= 4 rho (R2 - R1) K (1 + o(1)) + o(1), so
liminf K rho >= (pi/4)(R1 + R2); letting R1, R2 -> 1 - t gives (pi/2)(1 - t).
(ii) Let R1^2 > 1 - t^2. The two pieces of a tame plank with direction e consist of points c + a e + b e' and
c - a' e + b' e' (e' perpendicular to e) with |b|, |b'| <= s_n := r_n + rho and a, a' in [a0, R2], a0 = sqrt(R1^2 - s_n^2).
Write p = <c,e>, q = <c,e'>, |q| <= t. If c + a e + b e' is in B, then t^2 + a^2 + 2ap + 2bq + b^2 <= 1, so
p <= -(a0^2 - (1 - t^2) - 2 s_n - s_n^2)/(2 R2); if c - a' e + b' e' is in B, then likewise p >= +(the same quantity).
Since R1^2 > 1 - t^2, this quantity is positive once s_n is small, uniformly in e and over all tame planks; so only one of
the two pieces of a tame plank meets B. Covering A cap B gives
integral_{R1}^{R2} L(t,R) dR = area(A cap B) <= 2 rho (R2 - R1) K (1 + o(1)) + o(1), so liminf K rho is at least the
average of L(t,R)/2 over [R1, R2]; as L is continuous in R, letting R1, R2 -> R gives liminf K rho >= L(t,R)/2 for every
R with R^2 > 1 - t^2. QED

Numerics (FLOATING POINT, `atom_bound.py`): beta(0) = pi/2, beta(0.5) = 1.360, beta(0.9) = 1.145, and
min_t beta(t) = beta(1) = 1.1222 (R about 1.3). So single-cluster limits have liminf K rho >= 1.12, far above 181/180.

## Where this leaves the asymptotic problem

By F2-F5, near-optimal sequences (liminf K rho close to the true asymptotic constant kappa) have limits nu with
1/max G_nu <= kappa. If kappa < 1/(1 - delta(eta)) their limits are eta-close to a line measure (F3); exactly on a
line, atomless limits are impossible (F4) and one atom gives >= 1.12 (F5). The remaining limits are measures on (or
near) a line with at least two atoms, possibly plus an atomless part on the line, and measures near but not on a line.
- Two or more atoms on a line: intra-atom pairs (mass sum f_j^2) span lines with arbitrary directions through the atoms;
  the other lines are near l. A circle/test-measure argument as in F5, with test curves away from l, should give
  K rho >= c / sum f_j^2 (cf. near-pencil P2: n^2 rho >= 2/sum f_j^2 - o(1)) - not yet done.
- Near a line but not on it: F3 gives only a non-explicit delta(eta). An explicit bound needs a quantitative version
  of F3 (Bang term) combined with a quantitative F4 (thin-strip term); this is the real open step.
Program: show min over limit measures nu of max(1/max G_nu, test-measure bounds) >= kappa_0 for an explicit
kappa_0 > 181/180. F5 suggests kappa_0 near 1.1 might be within reach; the conjecture is pi/2.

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
- `atom_bound.py`: beta(t) of F5 (floating point). `python3 -I -B atom_bound.py`
