# Research directions after the reviews of 2026-12-01: an assessment

Status: analysis only (no new theorems claimed, nothing refereed). References marked TODO are from memory and must be
checked before use (project rule 3). "Paper" = paper1/main.tex as of commit 02b5542 plus the working copy.

Where the paper stands: d!(1+1/50) <= n^d lambda_d(n) for all n > d (Prop. uniform), liminf >= d!(1+q_d) with
q_d ~ 1/(2 sqrt(2 pi d)) (Theorem A); limsup <= pi/(2 sigma_d) <= (pi+o(1)) d! d log d (Theorem B, Prop. B-random);
near-central configurations cannot beat (pi/2) d! (Cor. barrier); lambda_2(3) = 1/2 (now by hand); flats: order
n^{-(j+1)/(d-j)} (Theorem C).

The three big questions, all already open problems in the paper:
 (Q1) is sigma_d d! bounded below (op:sigma)?  (Q2) is liminf n^d lambda_d(n) >= (pi/2 - o(1)) d! (op:dim)?
 (Q3) is lambda_d(d+1) = sin(pi/(2(d+1))) (op:simplex)?

---------------------------------------------------------------------------------------------------------------------
## 1. (Q1) sigma_d d! >= c > 0: probably as hard as a known open problem on covering codes

Reformulation. A d-seed (m, N) is an m-subset of Z_N whose sums of d distinct elements cover Z_N. Replace Z_N by F_2^r
and "exactly d" by "at most R": the columns of a parity-check matrix H (r x n) of a binary linear code of covering
radius R are exactly such a set (every syndrome is a sum of <= R distinct columns). The density of the code,
V(n,R)/2^r ~ C(n,R)/2^r, is the inverse of our normalisation N d!/m^d. So op:sigma is the cyclic-group analogue of
"do linear covering codes of radius R have density bounded independently of R?", which the paper already compares with
[Green, Problem 40].

What is known for codes (TODO verify ref: Krivelevich, Sudakov, Vu, "Covering codes with improved density", IEEE
Trans. Inform. Theory 2003): random constructions plus an alteration step give density O(R log R) for (general, maybe
not linear) codes; whether O(1) is possible is open. Our Prop. B-random, sigma_d d! >= (1+o(1))/(2 d log d), is the
same quality (log loss in the order, not in N). Structured seeds tried so far (multiplicative subgroups,
experiments/structured_seeds) gain only a constant factor; products of bounded seeds lose e^{-cd} (proved in the
paper).

Honest assessment: a positive answer would be a breakthrough on a problem of covering-code type; unlikely here.
Realistic sub-goals, in order of tractability:
 (a) Upper bounds: prove sigma_2 < 1/2 (the paper says no asymptotic bound below 1/2 is known). For INTEGER bases
     (Rohrbach's problem) bounds below 1/2 are known by Fourier-analytic arguments (TODO verify ref: e.g. Yu,
     "Upper bounds for finite additive 2-bases", Proc. AMS 2009). Adapting such an argument to restricted bases of
     Z_N is a concrete, well-posed problem; it improves no geometric bound, only the additive side.
 (b) The constant in Prop. B-random: 2 d log d -> d log d needs a Poisson approximation for random seeds of size
     m ~ d^{2+o(1)} (random_seeds/NOTES.md, "Limit of the method"); Suen/Janson need m >> d^3 log d. Gains a factor 2.
 (c) An alteration step (random set, then add a few elements to cover the missed residues). In KSV this removes
     log N in favour of log R; we already have log d, so it would at best change constants.

---------------------------------------------------------------------------------------------------------------------
## 2. (Q2) the lower bound: where the loss is, and a planar target

Where the methods stop. Theorem A loses a factor sqrt(d) through the averaging over 2-sections (C_d ~ sqrt(pi d/2) in
Lambda_d); Prop. uniform avoids this, but the cylinder argument tops out near 0.036 (lower_bound/, floating point).
A non-quadratic test function (review suggestion) loses the exact variance identity, which is what makes the
bookkeeping over all d-subsets possible; and the sqrt(d) loss comes from the sections, not from Phi. So "a better
Phi" alone is unlikely to approach pi/2.

What would be needed. pi/2 is the zone (spherical segment) bound: on the sphere, a slab at distance m from the centre
covers an angular width arccos(m-eps) - arccos(m+eps) ~ 2 eps / sqrt(1-m^2), so near-central slabs are the LEAST
efficient on the sphere, while Bang's bound is attained by parallel slabs. A proof of (pi/2) d! would have to show that
spanned hyperplanes cannot be both nearly parallel (good for Bang) and far from the centre (good on the sphere). That
coupling is exactly what Theorem A extracts, weakly, from the variance identity.

Suggested target: d = 2. liminf n^2 lambda_2(n) is between 2(1+q_2) = 32/15 ~ 2.13 and pi/(2 sigma_2) <= 9pi/7
~ 4.04, with the near-central barrier at pi ~ 3.14. In the plane there are extra tools: the cap/arc calculus of
the new proof of lambda_2(3) (exact cap radii R(tau)), and the circle-covering inequality
  sum_H [arccos(m_H - eps) - arccos(m_H + eps)] >= pi   (lines covering the unit circle, each covers two arcs),
which is strong for near-central lines and weak for far ones, while Bang's sign argument is the opposite. A weighted
combination of the two, with the spanned-line structure deciding the weights, is the natural first attempt at
liminf n^2 lambda_2(n) > 32/15 (any improvement), then at pi. Small-n data (lambda_2(3) = 1/2, so C(3,2) lambda = 1.5;
the square, C(4,2) rho = 6/sqrt(10+4 sqrt2) ~ 1.516, an upper bound for C(4,2) lambda_2(4)) are consistent with pi/2 per hyperplane but say nothing about the limit; the n = 5..8
runs were stopped early (lambda2_small/).

---------------------------------------------------------------------------------------------------------------------
## 3. (Q3) lambda_d(d+1) = sin(pi/(2(d+1)))

Known now (human_three/NOTES.md, Section 6; generalise/NOTES.md, Section 7): true for d = 2 (by hand); for every d, true
for simplices with a vertex at the centre (zone theorem) and for regular simplices of any size and position (Bang);
asymptotically true for simplices containing the centre; floating-point evidence for d = 3, 4. The planar proof uses the
cyclic order of six normals and Helly in dimension 1; neither exists for d >= 3.

Assessment: the most concrete and attractive of the three; it is a finite-dimensional problem (d+1 hyperplanes,
coupled through the d+1 vertices). First steps:
 (a) d = 3 numerics done properly: global optimisation of rho over 4-point sets (12 parameters), to confirm the
     conjectured value sin(pi/8) ~ 0.38268 and find ALL near-extremal configurations (the planar case has three; which
     survive in d = 3 guides the proof, and pencils do not, per human_three 6.3).
 (b) A d = 3 analogue of the triple criterion: a point of S^2 in d+1 = 4 "caps" (spherical caps of the 4 facet planes,
     each of angular radius R(tau) as in the plane) exists iff some intersection condition holds; Helly in dimension 2
     needs triples of caps to meet, which is checkable from pairwise angles and the radii. The vertex constraints
     (Lemma 1 there) generalise directly (each vertex lies on 3 facet planes).

---------------------------------------------------------------------------------------------------------------------
## 4. Unifying Theorems B and C ("direction realisation"): mostly already there, and limited

The principle the review asks for is Lemma lem:B-lemma2-flats: a degenerating cluster spans flats E + R w_T with
w_T = sum_l c_l a_l; Theorem B and Theorem C(b) are both read off from it (the paper says so). What differs is the
second step, realising many well-spread directions with few points:
 - Hyperplanes: the direction space RP^1 is a GROUP (angles mod pi). On the moment curve with lifts 1/(i - tau_k), every
   d-subset gives the direction -sum theta_k, so all C(n,d) subsets are used, and covering = additive basis of Z_N.
 - j < d-1: the direction space RP^{d-j} is not a group. Theorem C(b) uses only transversals of j+1 groups (Minkowski
   sums of grids): it uses a fraction m'(j+1)!/(m'(j+1))^{j+1} of the (j+1)-subsets (m' = d-j+1), e.g. 1/6 for lines
   in R^3, plus a grid covering loss sqrt(m'-1).
Attempted generalisation (heuristic, not checked by a referee): lifts with K complex poles, a_k = (1/(z_i - tau_k))_i,
give w_F with coordinates prod_{k in F} 1/(z_i - tau_k), so the direction of w_F is a function of a SUM over F of
phi(tau_k) in T^K x R^{K-1} (phases add, log-moduli add). This is an additive problem in a mixed compact/non-compact
group, but phi(tau) runs over a curve, so for fixed poles the (j+1)-fold sums fill a set of dimension <= j+1, which
cannot be dense in RP^{d-j} if j+1 < d-j. So this route can only work for j >= (d-1)/2, and even then needs
"additive bases on a curve". Random lifts with all subsets give directions with a coupon-collector log loss, i.e. a
WORSE order than Theorem C(b), (log n)^{1/(d-j)} n^{-(j+1)/(d-j)}: the same structure-versus-randomness tension as
in (Q1).
Assessment: only constants in Theorem C(b) are at stake, and the lower-bound constants for flats (beta_{d,j}, the AKP
conjecture) are not sharp either. Low priority unless a specific case (lines in R^3, j = 1, d = 3: gap factor 6 between
sqrt(2)/n and 6 sqrt(2)/n) is wanted as a showcase.

---------------------------------------------------------------------------------------------------------------------
## 5. Points anywhere, for flats: a routine extension

For points allowed anywhere, flats nearly parallel to a fixed j-space V suffice: take j+1 groups with far-apart base
points T v_l (v_0..v_j affinely spanning V, origin with barycentric coordinates lambda_l) and lifts in V^perp from
base-M digit grids; the flat of a transversal tends to V + (0, sum_l lambda_l Y_l) as T -> oo, so the offsets form a
full grid of M^{(d-j)(j+1)} points with n = (j+1) M^{d-j}. This gives mu^{(j)}(n; Omega) = O(n^{-(j+1)/(d-j)}) with a
constant better than Theorem C(b) by about (d-j+1)^{(j+1)/(d-j)} (no blocks, no angular covering), and Theorem C(a)
is the matching-order lower bound (its proof allows points anywhere). Using ALL (j+1)-subsets with exact sums, as
prop:anywhere does for hyperplanes via 1 - tau f(tau) = prod(1 - u_i tau), works only in codimension 1: in higher
codimension the offsets are sum_k lambda^F_k Y_k with F-dependent weights, and choosing Y_k proportional to u_k makes
them collinear. The review's conjecture lim n^d mu_d = d! W/2 would need run_d(n) ~ C(n,d), not expected
(for d = 2 and unrestricted integer bases the analogous constant is below 1/2; TODO verify ref, Rohrbach problem).
Assessment: a correct, modest remark; not worth much space.

---------------------------------------------------------------------------------------------------------------------
## Ranking

1. (Q3) d = 3 simplex: concrete, finite, partial results in hand, good chance of a real theorem (at least d = 3).
2. (Q2) planar lower bound: any improvement of 32/15 for liminf n^2 lambda_2(n), using circle arcs + Bang; open-ended.
3. (Q1)(a) sigma_2 < 1/2 by adapting integer-basis upper bounds: well posed, additive-combinatorial interest only.
4. Section 5 remark (cheap) and Section 4 (constants only): low priority.
Not recommended: non-quadratic test functions alone; higher-order degenerations; weighted/multiple point sets.
