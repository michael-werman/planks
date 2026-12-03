# lambda_3(4): global numerics for the simplex conjecture (2026-12-01; ALL FLOATING POINT, not a proof)

Conjecture (paper, op:simplex): lambda_d(d+1) = sin(pi/(2(d+1))); for d = 3, sin(pi/8) = 0.3826834.

## Tools
- `rho_fast.py`: rho of a simplex with vertices in B^d by batched enumeration of KKT candidates (interior points
  equalising all d+1 signed distances; sphere points x = U_A^T y with the active set A equalised, a quadratic in the
  common value). Agrees with `../generalise/simplex_ball.py` to 1.1e-15 on 200 random simplices; dense sampling
  (40 000 points, d = 2, 3, 300 simplices each) never exceeds it. 0.4 ms per evaluation for d = 3.
- `search.py`: differential evolution (12 parameters; vertex = y if |y| <= 1, else y/|y|) plus Nelder-Mead polishing,
  invariants of every final configuration logged; `results_d3_seeds0-63.json` has all final configurations.
- `boundary_family.py`: the same with all vertices within delta of a boundary point.

## Results
- d = 2 sanity check (`python3 search.py 2 4 0 4 150`): every run finds the inscribed equilateral triangle, rho = 0.5.
- d = 3, 64 runs (`python3 search.py 3 64 0 4 400`, 983 s, `log_d3_seeds0-63.txt`): best 0.3830729 (ratio 1.0010);
  nothing below the conjecture. Local minima found: 0.3831-0.3949 (6 runs), a family 0.4066-0.4272 (7 runs), 0.4309
  (13 runs, the same configuration), 0.4329, 0.4338, 0.4554 (34 runs, the same configuration).
- **The near-extremal configurations are all of one type: clusters around a line through the centre.** For the six
  best, all vertices are within 0.0016-0.075 of a line through 0 (vertex norms spread along it, e.g. 0.08, 0.40, 0.97,
  1.0, so these are NOT small clusters at the centre), the facet normals are perpendicular to the line to within 0.06,
  and their directions around the line have gaps 45 +- 1.5 degrees. This is the Theorem B construction with E a central
  line (Lemma lem:B-lemma2-flats, j = d-1 = 2), whose limit is a pencil of 4 central planes at angles pi/4, the
  equality case of the zone theorem; rho -> sin(pi/8) from above.
- The second family (0.4066 and up): small simplices with all vertices on the sphere near one boundary point (centroid
  norm 0.77-0.94), two facet offsets ~0.19 and two ~0.59; rho decreases as the simplex shrinks. Confined near a
  boundary point (`python3 boundary_family.py 4 250`, `log_boundary_family.txt`): best 0.4209, 0.4132, 0.4160, 0.4126,
  0.4300 for delta = 0.5, 0.2, 0.05, 0.01, 0.002 (4 runs each, noisy), consistent with the pencil limit 0.4025 of
  `../human_three/NOTES.md`, Section 6.3. So the planar boundary-cluster equality case has no analogue for d = 3.
- The inscribed regular simplex is far off (rho >= 2/3 by the paper's remark).

## Consequences for a proof (d = 3)
Unlike d = 2 (three equality cases: centre cluster, inscribed equilateral, boundary cluster), d = 3 appears to have
only one: four facet planes containing (in the limit) a common central line, normals evenly spaced. A proof could aim at
 (1) a stability statement: if some facet plane is at distance >= delta_0 from the centre, or the four planes are far
     from a common central line, then rho >= sin(pi/8) + c(delta_0); and
 (2) the near-central regime. Proposition prop:nearcentral alone does not suffice there: with offsets up to delta > 0 it
     only gives 4[arccos(delta - eps) - arccos(delta + eps)] >= pi, which allows eps < sin(pi/8). One needs that the
     offsets of a simplex's facet planes cannot all be small and nonzero in a way that helps, i.e. the coupling of
     offsets through the vertices (four points near a central line force the four planes to nearly contain it).
(First steps below.)

## Stability (2026-12-01; ALL FLOATING POINT)

### Global profile (`python3 stability.py 8 300`, `log_stability.txt`, `results_stability.json`)
Penalised searches (noisy; read the lower envelope):
- (S) sphere version, max over the unit SPHERE only: best 0.3895, nothing below sin(pi/8). So "some point of S^2 is at
  distance >= sin(pi/8) from all four facet planes" is a sound target (all near-extremal maximisers are on S^2).
- (O) some facet plane at distance >= delta from 0: best 0.4034 (delta = 0.05), 0.4078 (0.1), <= 0.4146 (0.2, 0.3;
  the 0.2 run found only 0.4342), and the boundary family of the main search gives <= 0.4066 with max|m| = 0.59.
- (L) Lrms (rms distance of the vertices to the best line through 0) >= eta: 0.3895 (eta = 0.02, actual 0.030), 0.4003
  (0.05), 0.4030 (0.1), 0.4328 (0.2).
So outside a neighbourhood of size ~0.05 of the central-line clusters, rho >= ~0.400 (margin ~0.02, 5%), with the
boundary family (limit ~0.4025) as the next-best type; inside, the excess shrinks roughly linearly.

### First order at the extremal limit (`local_D.py`, `log_local_D.txt`)
Vertices p_k(r) = t_k w + r e_k. The limiting facet planes are span(w, z_i), z = C(t) e with C the divided-difference
weights. C kills complex-affine lifts e_k = alpha + beta t_k (moving the axis), so z ranges over a 2-dim complex space,
and rotating all e_k rotates all z_i (phi0 is a symmetry). Hence evenly spaced limit directions (rho -> sin(pi/8))
occur exactly on a HYPERSURFACE det4(t) = 0 in t-space (the Theorem B configurations lie on it: checked, gaps 45.000
degrees), with e = e0 + alpha + beta t, e0 unique up to scale. D(t, alpha, beta) = lim (rho(r) - sin(pi/8))/r,
estimated at r = 1e-5 with |e0| = 1 and minimised over alpha, beta in C:
- 26 points t on the hypersurface (60 random (t1,t2,t3), roots t4): min D = 0.238, quartiles 0.52, 0.93, 2.92; D > 0
  in every case.
So, numerically, the extremal limit is FIRST-ORDER STABLE: rho = sin(pi/8) + D r + O(r^2) with D > 0 in every sample
(the smallest D occur when two t_k are close; whether D -> 0 as two t_k merge is not known; 26 samples only).

### Proof plan suggested by this (d = 3)
(i) Local: an explicit first-order formula. At the limit the only points of B^3 at distance sin(pi/8) from all four
    planes are the 8 equator points midway between the planes; rho(r) - sin(pi/8) ~ r * max over these 8 points (and
    their first-order displacements) of the min over the two neighbouring planes of the first-order change. Showing
    this max-min is positive on the hypersurface is a finite-dimensional linear problem (LP duality), possibly by hand.
(ii) Global: away from the clusters the margin is ~5%; a proof there needs either a new inequality or an exact branch
    and bound (9 parameters after rotations; heavy).
(iii) Middle: uniform control of the O(r^2) term between (i) and (ii).

### Explicit first-order formula (2026-12-02; derivation by hand, checked numerically, NOT refereed)
To first order in r, facet plane i has horizontal unit normal n_i (exactly independent of r: the horizontal part of
the cross product is r R(v_i), v_i proportional to z_i), tilt r tau_i and offset r mu_i, mu_i = <n_i, e_a> + tau_i t_a
(any vertex a on the plane). Number the normals by angle in [0, pi). At the limit the maximisers are the 8 equator points
midway between consecutive planes, two planes active at each; the gradients are horizontal with opposite tangential
parts, so the best O(r) tangential shift equalises them, and the first-order gain at a midpoint is the average of the
two active planes' changes, -(sigma_a mu_a + sigma_b mu_b)/2. Antipodal midpoints have opposite signs. Hence
  D = (1/2) max(|mu2 - mu1|, |mu3 - mu2|, |mu4 - mu3|, |mu4 + mu1|) >= 0      (sign flip at the wrap: normals mod pi).
`d_formula.py`: agrees with rho(r) at r = 1e-6 to <= 2e-4 in 12 cases (after fixing an orientation bug for normals at
angle 0 mod pi). Consequences:
- near the extremal limit rho never decreases to first order: D >= 0 always;
- D = 0 iff mu_1 = ... = mu_4 = 0, i.e. all four planes pass through the centre to first order. A translation by
  r alpha adds <n_i, alpha> to mu_i, a rotation changes no mu_i; so min over alpha of D vanishes iff mu lies in the 2-dim
  space {(<n_i, alpha>)_i}: two conditions, so (expected) a CURVE on the 3-dim hypersurface det4(t) = 0, where the
  second-order term decides. The 26 random samples (min D 0.238) did not come near it. Next: locate that curve and
  compute the second-order coefficient there; a negative value would be a counterexample to the conjecture for d = 3.

## d = 4 (`python3 search.py 4 40 0 4 600`, 2008 s, `log_d4_seeds0-39.txt`; FLOATING POINT)
Conjecture sin(pi/10) = 0.3090170. Best 0.3116953 (ratio 1.0087); nothing below. The six best configurations have their
vertices within 0.02-0.08 of a 2-plane through the centre (the (d-2)-flat of Theorem B), as for d = 3.

## Second order on the D = 0 curve (2026-12-02; FLOATING POINT)
`python3 second_order.py > log_second_order.txt` (231 s; float64, rho values spot-checked by an independent 50-digit
mpmath KKT enumeration, agreement <= 4e-16). Derivations by hand, checked numerically, NOT refereed.

**The zero set is empty; the expected curve does not exist.**
- Reduced tetrahedron: Q = conv{(e_k, t_k)} is the image of P(r) under diag(1/r, 1/r, 1), so (n_i, tau_i, mu_i) are
  EXACTLY the facet planes <n_i, y> + tau_i z = mu_i of Q (|n_i| = 1), for every r. min over alpha of D = 0 iff
  mu_i + <n_i, alpha> = 0 for all i iff the four facet planes of Q pass through the point (-alpha, 0). Three facet planes
  of a tetrahedron meet only in a vertex, which is not on the fourth, so this never happens (not even with a vertical
  shift). The count "two conditions on the 3-dim hypersurface" fails because the conditions are incompatible.
- The hypersurface, explicitly: by the divided-difference recursion z_i = Z - t_i T (Z, T complex), so the z_i are points
  of one line cut by four evenly spaced lines through 0. Hence det4(t) = 0 iff the cross ratio (t1, t3; t2, t4) = -1, i.e.
  (t1 + t3)(t2 + t4) = 2(t1 t3 + t2 t4) (for local_D's assignment facet i <-> angle i pi/4; residual 1e-15 on 30 roots of
  det4). Modulo affine maps of t it is the curve t_i = tan(i pi/4 - psi), psi in (0, pi/4), symmetric under
  psi <-> pi/4 - psi; at the ends (psi -> 0) three heights merge. With e_k = A t_k^2 + B t_k^3 + alpha + beta t_k
  (T = B, Z = A + B sum t): mu_i = <n_i, B> prod_{k != i} t_k + <n_i, alpha> (checked to 2e-16).
- D depends on psi, alpha and a vertical shift g of t (any g is realised after scaling t by lambda, which leaves D
  unchanged). With |e0|_2 = 1: m(psi) = min over (g, alpha) of D lies in [sqrt(3)/8 = 0.216506 (limit psi -> 0, to 8
  digits), 0.234345 (psi = pi/8)]. (The earlier 0.238 was minimised over alpha, beta only, not over g.)

**Correction: D is not the infimum of the first-order coefficient.** D is the coefficient for p_k = t_k w + r e_k with t
exactly on the hypersurface. Corrections r^2 f_k (horizontal) or r s_k w (vertical) move the gaps between consecutive
normals by r gamma_j (sum gamma_j = 0), which adds cos(pi/8) gamma_j / 2 at both midpoints of gap j. The coefficient is
max_j (cos(pi/8) gamma_j / 2 + |w_j|), w = (mu2-mu1, mu3-mu2, mu4-mu3, mu4+mu1)/2, and its infimum over the corrections
is the MEAN: Dbar = (1/4) sum_j |w_j| (still 0 iff all mu_i = 0, so never). min over (g, alpha) of Dbar along the curve:
[0.141440 (psi = pi/8), 0.153094 (psi -> 0)]; the optimum has one w_j != 0. Checks: an explicit family realising the gap
changes (configurations in the log, section 3) has (rho - s)/r -> Dbar (7 digits); Nelder-Mead over all 12 first-order
corrections, started at f = 0 (0.5658 at psi = pi/8), ends at 0.141447 (r = 1e-4) and 0.141440 (r = 1e-5), never below
Dbar; a cruder 12-parameter search from 30 noisy starts (r = 1e-4) gives min 0.2037.

**Second order.** There is no point where it decides. At the minimisers of both families, psi in {pi/8, 0.3, 0.2, 0.1,
0.03, 0.01, 0.003}, lambda = 0.9 and 0.3 of its maximum: C = lim (rho - s - D1 r)/r^2 > 0 in all 28 cases, from 0.21 to
1.1e5, with C ~ kappa/(lambda psi)^2 near the end (C psi^2 -> 0.106 and 0.96 for the two lambdas). Scans over 120 values
r in [1e-7, 0.5]: rho > sin(pi/8) throughout, (rho - s)/r smallest at the smallest r.

**Conclusion (a), stronger form:** to first order rho - sin(pi/8) >= (0.14144 + o(1)) r |e0|_2 for every degenerating
family (floating point), so no second-order question arises. The non-uniformity is at the ends psi -> 0 (three vertices
in a small cluster, one far) and lambda -> 0 (all four near the centre), where C blows up (positively in every check) and
the expansion holds only for r << lambda psi.

**What a rigorous local proof would need** (not a proof): (1) a lower bound for rho near each of the 8 midpoints with an
explicit error, rho >= sin(g_j/2) + r|w_j| - K r^2 (g_j the gaps), from the exact reduced description; (2) averaging,
using sum g_j = pi: max_j (sin(g_j/2) + r|w_j|) >= sin(pi/8) + (r/4) sum_j |w_j| - O(max (g_j - pi/4)^2); (3) the
inequality min over (g, alpha) of sum_j |w_j| >= c |e0|_2 near the curve (a quantitative non-concurrency of the facet
planes of Q; one-parameter in psi, LP in (g, alpha), suitable for exact arithmetic); (4) separate arguments for the
regimes psi -> 0 and lambda -> 0, where K is not uniform.

## Pairwise relaxation (2026-12-03; FLOATING POINT; derivation by hand, NOT refereed)
`relaxed.py` (started 2026-12-03T10:08:55Z at commit d7b125b; `python3 relaxed.py search 0 32 4 400`, 1494 s,
`log_relaxed_seeds0-31.txt`, `results_relaxed_seeds0-31.json`; self-test `python3 relaxed.py selftest`).

Relaxation. Facet planes {<x,u_i> = m_i}, theta_i = arccos m_i. Any two facets of a tetrahedron share a vertex V,
|V| <= 1, and arccos<V,.> is 1-Lipschitz on S^2, so for all i != j, with A_ij = angle(u_i,u_j),
  (P)  |theta_i - theta_j| <= A_ij  and  |theta_i + theta_j - pi| <= pi - A_ij
(for d = 2 these are the constraints (V) of Proposition prop:three). Forget the tetrahedron and minimise
F = max_{x in S^2 (or B^3)} min_i |<x,u_i> - m_i| over all (u, theta) satisfying (P).
- Self-test: agrees exactly with rho_fast.rho (ball and sphere) on 300 random tetrahedra; actual tetrahedra never violate
  (P); central pencil (4 planes through a line, normals 45 deg apart) gives sin(pi/8) exactly.
- (P) does real work: without it, four planes with regular-tetrahedron normals at offset 2/3 (slabs = caps) give
  F = 1/3 < sin(pi/8); they violate (P).
- Search (differential evolution + Nelder-Mead, penalty 5 * violation, final points projected exactly onto (P) by
  scaling theta - pi/2; the projection was never needed, lam = 1 in all runs): 32 runs on the sphere, 32 on the ball.
  **Best 0.3826896 (sphere and ball), ratio 1.0000; nothing below sin(pi/8).** Every run ended at or near the central
  pencil: offsets |m_i| <= 0.04, pairwise angles {45, 90, 135} (coplanar normals 45 deg apart); the value grows with
  the offsets (|m| ~ 0.005 -> +0.0015, |m| ~ 0.025 -> +0.006). No other local minimum was found.

Consequences.
- Numerically, the relaxed statement holds and is sharp, and its minimum is ATTAINED (by the central pencil, which
  satisfies (P)), unlike for tetrahedra, where sin(pi/8) is only approached by degenerating simplices. So a proof of
  Conjecture 2 for d = 3 may go through the relaxed statement and never see the degeneration:
  (R) if four planes satisfy (P), some point of S^2 is at distance >= sin(pi/8) from all of them.
- (R) at m = 0 is the covering of S^2 by four equal central zones; (R) says that off-centre zones under (P) do not help.
  The data suggest (R) is stable: F >= sin(pi/8) + c max|m_i| near the pencil (to be checked).

### Stability profile of the relaxation (2026-12-03; FLOATING POINT)
`python3 relaxed.py profile 6 4 300 0.002 0.005 0.01 0.02 0.05 0.1 0.2 0.3 0.5 0.7 0.9` (started 10:5xZ, 869 s,
`log_relaxed_profile.txt`, `results_relaxed_profile.json`): g(delta) = inf F over (P) with m_1 >= delta (some plane at
distance >= delta from the centre), sphere only, 6 runs per delta; `python3 polish_family2.py` polishes family 2.

First-order prediction (by hand, not refereed). At the central pencil the maximisers are the 8 equator midpoints; offsets
delta mu_i change the value at the midpoint between consecutive planes a, b by +-(mu_b - mu_a)/2 (sign flips at the
antipodal midpoint; mu_4 + mu_1 at the wrap); in-plane rotations shift the gaps (changes summing to 0), which can only
average the four pair terms; tilts are second order. So the coefficient is mean_j |w_j|, w = (mu2-mu1, mu3-mu2, mu4-mu3,
mu4+mu1)/2, and the cycle mu_1 -> ... -> mu_4 -> -mu_1 gives mean_j |w_j| >= max|mu|/4: g(delta) = s + delta/4 + O(delta^2).

| delta | best F (family 1) | (F - s)/max|m| |
|-------|-------------------|----------------|
| 0.002 | 0.3831829 | 0.2497 |
| 0.005 | 0.3839298 | 0.2493 |
| 0.01  | 0.3851660 | 0.2480 |
| 0.02  | 0.3876207 | 0.2469 |
| 0.05  | 0.3946585 | 0.2395 |
| 0.1   | 0.4055269 | 0.2283 |
| 0.2   | 0.4229409 | 0.2013 |
| 0.3   | 0.4342729 | 0.1720 |

- Family 1 (near the central pencil): the coefficient 1/4 is confirmed (0.2497 at delta = 0.002), with a concave
  correction; F - s >= 0.2 max|m| up to max|m| = 0.2.
- Family 2 (a second local minimum): F = 0.40000 at offsets (3/5, -3/5, -1/5, -1/5) up to labels and signs (polish:
  0.4000033, m = 0.599998, 0.199995), with one constraint of (P) active for every pair (all shared "vertices" on the
  sphere?); pairwise angles 25.33, 48.41, 73.74, 106.26, 131.59, 154.67, 156.93 deg (cos 73.74 = 0.2800). The exact
  value 2/5 is suggested, not established. It is found from delta = 0.3 (1 run) and delta = 0.5 (5 of 6 runs), so the
  delta = 0.2, 0.3 rows are not the infimum: the true g(delta) is min(family 1, 0.4000) for delta <= 0.6. Relative to
  tetrahedra it looks like the relaxation of the boundary family (offsets ~0.19 and ~0.59, value -> 0.4025).
- delta = 0.7: 0.4251; delta = 0.9: 0.4753 (one plane nearly tangent, the other three central at 120 deg).

So, numerically: F >= s + min(0.2 max|m|, 0.0173) whenever max|m| <= 0.6, and F >= 0.425 beyond (sparse). A proof of (R)
would split into |m| <= delta_0 (first-order argument above, with an explicit O(delta^2) bound; the margin is ~delta/4)
and |m| >= delta_0 (margin >= ~0.0173, the family-2 value, i.e. 4.5%; certifiable by branch and bound if no hand proof).

## Global replacement for Step 2 of the window lemma (2026-12-03; FLOATING POINT; no proof)
Goal: replace Step 2 of `local_lemma.md` (which needs the pencil frame) by something valid for all configurations.
Step 1 (inequality (W)) already holds for every labeling (cyclic order + signs of the 8 cap centres).

1. Window rules (`global_window.py`; random 3000 + 3000 configurations, M = 0 and 0.15; DE adversarial, short runs,
   logs `log_global_window_*.txt`). A = shortest antipodal tour, window argmax Phi_j: FAILS (one random central
   configuration, margin -0.008 while F - s > 0). B = shortest tour, best window among Phi_j >= 0: equal to the truth F - s
   in every test (but as a statement it is equivalent to F >= s, so it is not a proof route by itself). Central case
   reformulation: a window has a common point iff its 4 centres (4 consecutive tour points) lie in a cap of radius 3 pi/8.
2. Triple route (`triple_route.py`, `triple_adversarial*.py`, logs `log_triple_adversarial*.txt`): solve for 3 planes,
   then move toward the 4th cap; E = min_T [R_T + d_j(x_T)] <= 0 certifies. Holds at the pencil (E = 0) and in all
   random/near-pencil tests, but FAILS far from the pencil (E up to 0.058 at M = 0, 0.043 at M = 0.15), where the truth has
   large margin (F - s = 0.11-0.17). Not a global route.
3. Generalised Step 2 (G2') (`g2prime.py`): for window k and mid in {k+1, k+2}, some a, b >= 0 with
   a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid (then every point of K_k cap K_{k+3} is in K_mid). If some
   labeling satisfies (G2') in all 8 windows, Step 1 + (G2') prove the configuration (M <= s tan(pi/8)). (G2') is
   checkable per configuration and robust (it is a strict inequality away from boundary cases), so it is suitable for a
   certificate over cells. Where it fails, the true margin is large in every test:
   - one-parameter scans from the pencil: one tilted normal: (G2') holds to t ~ 0.47 (F - s = 0.045 there); alternate
     tilts: to t ~ 0.2 (F - s = 0.041); squeezing one gap: holds to t = 0.6 at least; tilt + offset 0.1: to t ~ 0.35
     (F - s = 0.077);
   - random perturbations of the pencil (size 0.05, 0.15, 0.3; |m| <= 0.1; 60 each): where (G2') fails, F - s >= 0.10.
   So the hard (equality) region is covered by Step 1 + (G2'), and the rest has margin >= ~0.04 (one-parameter scans; no
   adversarial search yet, as slack() is slow, ~0.7 s per configuration).

Proof architecture suggested (not done): (a) Step 1 for all labelings [proved for M <= s tan(pi/8); (W) itself extends
to larger M with a sharper bound on sum e(m_i)]; (b) (G2') verified in exact arithmetic over cells near the pencil;
(c) the rest (margin >= ~0.04, and the large-offset regime with margin >= ~0.017 under (P)) by an exact branch and
bound with explicit witness points.

### Adversarial search outside the (G2') region (2026-12-03; FLOATING POINT)
`g2fast.py`: closed-form (G2') slack, vectorised over 48 labelings x 8 windows x 2 middle caps; agrees with
`g2prime.slack` to 1.8e-15 on 80 configurations (`python3 g2fast.py check 80`), 0.8 ms vs 1 s per configuration.
`g2_adversarial.py` (started 12:11Z, 14 min; `log_g2_adversarial.txt`, `g2adv_M*_s*.json`): minimise F - s subject to
(G2') failing for every labeling (penalty 10 max(0, slack + 1e-4)), |m_i| <= Mmax, Mmax in {0, 0.08, 0.1585}; 4 DE runs
(popsize 20, maxiter 250) + 2 Nelder-Mead runs from the scan boundary points per Mmax, each polished by Nelder-Mead.
- **Smallest margin found: F - s = 0.02843 (7.4% of s), at zero offsets**, found by all six Mmax = 0 runs (same
  configuration): four lines, four consecutive angles 48.55 deg, the opposite pairs at 90.0 and 82.9 deg (a pencil
  folded by alternating tilts). Offsets only increase it: best 0.02851 (Mmax = 0.08), 0.02880 (Mmax = 0.1585).
- It sits on the (G2') boundary (slack -1e-4), not at a local minimum of F: a stronger Step 2 would raise it.
So: Step 1 + (G2') cover everything with F - s < 0.0284 (for M <= s tan(pi/8)); everything else has margin >= 0.0284.

Feasibility of an exact branch and bound for the rest (rough): F changes by at most max_i (|du_i| + |dm_i|) under a
perturbation, so a cell of half-width h needs margin >~ 1.5 h; with margin 0.028, h ~ 0.019. The parameter space is 9-dim
(normals modulo rotations: 5; offsets: 4); a uniform grid would need ~1e14 cells, and even an adaptive grid concentrated
near the codimension-1 (G2') boundary looks like >= 1e8 cells. Not feasible as is; the remaining region must first be
shrunk analytically (stronger Step 2, e.g. using the excess in Phi_j, or a second lemma around the folded pencil).

### Option 1: weaker Step 2 conditions (2026-12-03; FLOATING POINT)
`g3.py` (scans: `python3 g3.py scans`; adversarial 12:29Z, 13 min, `log_g3_adversarial.txt`, `g3adv_*.json`).
Per window k (end caps k, k+3; D = d(c_k, c_{k+3}); r = arccos t): the arc J_k = {gamma(t): max(0, D - r_{k+3}) <= t <=
min(r_k, D)} of the geodesic c_k -> c_{k+3} lies in both end caps and is nonempty iff Phi_k >= 0. Each of the following,
holding in all 8 windows of some labeling, finishes the proof together with Step 1 (M <= s tan(pi/8)):
  V2: J_k lies in both middle caps (closed form: min of A cos t + B sin t - t_mid over an interval);
  V3: the midpoint of J_k lies in both middle caps (windows with Phi_k >= 0 only);  V3 slack >= V2 slack.
  (V1 = (G2'): the whole lens; V4 = the window has a common point at all: the ceiling of "Step 1 + any Step 2".)
Scans: the worst (G2')-failing configuration (F - s = 0.028) has V2 slack +0.26; one tilted normal: V2 holds to t = 0.8
(F - s = 0.12); alternate tilts: V2 fails at t ~ 0.35 (F - s ~ 0.10).
Adversarial minimum of F - s where the condition fails for every labeling (4 runs per variant and Mmax):
| variant | Mmax = 0      | Mmax = 0.1585 |
|---------|---------------|---------------|
| V1      | 0.0284        | 0.0288        |
| V2      | 0.0572        | 0.0490        |
| V3      | 0.0608        | 0.0542        |
Worst V2 configurations: zero offsets: lines at 52.2 deg (four consecutive), 90 and 75.6 deg (a folded pencil again);
with offsets ~0.156 the minimum drops to 0.049. So the leftover margin roughly doubles (0.028 -> 0.049 with V2,
0.054 with V3). Cell half-width for a certificate ~ margin/1.5 ~ 0.033 (V2) instead of 0.019: about (1.7)^8 ~ 70 times
fewer cells near a codimension-1 boundary; still large (rough estimate >= 1e6-1e7 adaptive cells).

## Helly reduction and face selection (FLOATING POINT; started 2026-12-03T13:35Z at commit 37a99d3)

Helly reduction (not refereed): caps K_i = {<x,c_i> >= t_i}, i = 1..4, all t_i > 0, centres not positively
dependent: common point iff every three caps meet (Helly in R^3 for the unit ball and the four half-spaces + Farkas).
Without the hemisphere condition it fails (regular tetrahedron, radius 85 deg). The 2 excluded sign patterns are the
2 empty faces of the arrangement. `helly_check.py 2000 0.38 0` and `2000 0.1 1`: 64000 sign patterns, Helly test
and direct 4-cap margin agree in all.

Which face (sign pattern) to pick? `helly_rules.py` (log_helly_screen.txt, log_helly_adv.txt). Rules: R1 max sum of
the four triple margins; R2 max min pair margin; R3 max sum of pair margins; R4 max min triple margin (Helly oracle,
= truth); R5 face of the centre (eps_i = -sign m_i).
- Random (P)-feasible: R2 fails (worst -0.029 at M <= 0.6, -0.009 at M = 0), R5 fails ~40-70%; R1, R3 never fail.
- Best face has all t_i > 0 in only 48% of configs at M <= 0.6 (clipping needed). In the best face min tau = wm
  (median ratio 1.000): one triple is always binding; which one varies.
- Adversarial (DE, maxiter 150, 2 seeds each, M = 0 and M <= 0.6 with (P) by projection):
  R3 FAILS (picked face margin -0.0269, -0.0449 at M <= 0.6; +0.006, +0.011 at M = 0).
  R1 not broken: 0.0192, 0.0145 (M = 0), 0.0102, 0.0099 (M <= 0.6), while F - s there is 0.02-0.22, i.e. R1 picks a
  face far from the best one with margin ~0.01. Short searches; R1 is fragile, not established.
- t <= 0 extension. `helly_neg.py` (log_helly_neg.txt): DE search for a counterexample with 1, 2, 3 caps t < 0,
  centres in an open hemisphere, 4 seeds each, maxiter 300: none (sup of the violation measure = 0^-). A new proof
  (KKT on the ball + conic Caratheodory) with no sign condition on t was refereed CORRECT; see local_lemma.md.
- R1 long search (log_helly_adv_R1long.txt; started 13:58Z, 48 min; DE maxiter 1000, seeds 2-5, M <= 0.6 with (P)):
  R1 FAILS in all 4 seeds (picked face margin -0.014, -0.024, -0.044, -0.032 while F - s = 0.21-0.24). In every
  failure R1 picks the centre face eps_i = -sign(m_i) (= R5): its caps with t = s - |m_i| <= 0 are large and inflate
  the triple-margin sum. No tested rule (R1, R2, R3, R5) survives; only R4 (= truth) does.
- Structure of the failures (`helly_structure.py`, log_helly_structure.txt, log_tadv.txt). (P) is a loose relaxation:
  the tetrahedron bounded by the four planes may have vertices far outside B^3 (random (P): median max |vertex| 2.0,
  max 600; R1/R3 failures: median 12). For GENUINE tetrahedra (vertices in B^3): random 3000 - R1, R3 never fail;
  best face is beyond an edge (k=2) ~60%, beyond a facet (k=1) ~40%, never beyond a vertex when vertices are on S^2;
  edge rules (largest dihedral / farthest / nearest edge) fail. Adversarial over genuine tetrahedra (started
  16:57Z, 18 min, DE maxiter 300, seeds 0-1): R1 min picked margin 0.073, 0.067; R3 0.013, 0.023; max-dihedral edge
  rule fails (-0.383). These searches did not approach the near-central pencil limit (F - s >= 0.23 at their optima).
- Geometric rules from the vertices (`helly_geom.py 1000 3`, log_helly_geom.txt; genuine tetrahedra, 1000 each with
  vertices on S^2 / in B^3 / small near-central): take the face containing a point x0 chosen from the vertices.
  G1 largest empty cap of the vertex directions, G2 farthest from the tetrahedron, G3 antipode of the centroid,
  G4 farthest from the vertices, G5 farthest from the six edge lines. ALL FAIL already on random samples
  (failure rates 0.6-20%, worst margins -0.21 to -0.37, i.e. the picked face is thin). Best: G5 (6-15 failures/1000).
  Points from a 4000-point grid; a few failures could be grid effects at face boundaries, not -0.3 margins.

## Degenerate limits: feasibility study for a branch and bound, part 1 (2026-12-03; FLOATING POINT; at commit 0f981cd)
Script `degenerate.py` (new function `rho_planes(U, m)` in `rho_fast.py`, same KKT enumeration; `rho` now calls it,
self-test unchanged: agrees with the old code to 1.1e-15).

**Compactification in plane space (derivation by hand, NOT refereed).** Work with the facet planes (u_i, m_i) instead of the
vertices. Then the domain is compact: F = closure of the facet-plane quadruples of tetrahedra with vertices in B^3 =
{four planes, every three of which have a common point in B^3}. A limit quadruple is either a genuine tetrahedron
or has all four planes through ONE common point p in B^3 (stratum D0):
- two vertices merging: v_1 = v_2 lies on all four planes;
- three planes sharing a line l (three vertices merge at H_1 cap l, the fourth vertex anywhere on l): all four pass through
  H_1 cap l;
- two planes coincident: forces collinear vertices or a merge, both inside D0 (distinct parallel planes are excluded:
  that triple would have no common point);
- needles (all vertices near a line) give pencils, a special case of D0.
So the only degenerate regime is D0, with rho = max_{x in B} min_i |<x - p, u_i>| (attained on the sphere by
homogeneity about p). The window lemma is stated in plane coordinates, so it covers a neighbourhood of the equality set in
F, degenerate points included. In plane coordinates the parameter space is compact, so no separate analysis of tiny or
needle tetrahedra is needed.

**Results.**
- **Concurrent planes, G(r) = min rho over 4 planes through p, |p| = r** (`degenerate.py G 4 200`, 96 s,
  `log_degenerate_G.txt`).
  - Nothing is below sin(pi/8) for r = 0, 0.25, 0.5, 0.75, 0.9, 1.
  - Every best run tends to the central-line pencil (planes containing the line 0p, gaps 45 deg, window distance -> 0),
    which gives exactly sin(pi/8) for every r.
  - The search is weak for r > 0 (best rho - s between 3e-3 and 1.7e-2, not reaching s).
- **Pencils, h(delta) = min rho over four planes through a common line at distance delta from 0** (= four lines through a
  point at distance delta in the unit disc; `degenerate.py H 4 300`, 47 s, `log_degenerate_H.txt`, all 4 seeds agree).
  - h = 0.38268, 0.40451, 0.42367, 0.43982, 0.45241, 0.46049, 0.46231, 0.45437, 0.43356, 0.41503, 0.40000 for
    delta = 0, 0.1, ..., 1.
  - So only delta = 0 attains sin(pi/8). There is a second local minimum at delta = 1 (line tangent to the sphere):
    h(1) = 0.400000000002 after polishing, apparently exactly 2/5.
  - At delta = 1 the normals make angles with the radius to the boundary point whose cosines are 0.6, 0.2, -0.2, -0.6
    (evenly spaced).
  - Local 3-D searches around this tangent pencil (normals tilted, planes still through the boundary point) found nothing
    below 0.40025. This is the "boundary family" limit ~0.4025 noted above.
- **Outside the window neighbourhood**: min rho over D0 subject to window distance >= eta (`degenerate.py W 4 300`,
  312 s, `log_degenerate_W.txt`).
  - Window distance as in prop:window: max_k |eps_k R u_k - q_k| + max|m_k|, with R from Procrustes, an upper bound for
    the true distance, so conservative.
  - Best rho = 0.39441 (eta = 0.16), 0.41113 (0.25), 0.44374 (0.40), i.e. rho - s = 0.0117, 0.0284, 0.0611.
  - The minimisers are central (r <= 0.04) with the normals tilted out of a common plane (smallest singular value of the
    normal matrix 0.2-0.5).
  - Growth is quadratic: (rho - s)/eta^2 = 0.46, 0.45, 0.38. This is consistent with the first-order term vanishing for
    central planes (Section "Explicit first-order formula": D = 0 iff all mu = 0).
  - These searches missed the tangent pencil (window distance about 1.1, rho = 0.4), so the true minimum outside
    eta = 0.4 is <= 0.4000.

**Consequences for Strategy 3.**
1. In plane coordinates there is no non-compactness and, numerically, a single equality orbit (the central-line pencil).
   The window lemma covers it, including its degenerate members.
2. The worst margin outside the window is about 0.0117, at the window's edge, among central configurations with tilted
   normals. The next-worst family is the tangent pencil, margin 0.0173 (2/5 - sin(pi/8)).
3. With a witness-point certificate (each |<x,u_i> - m_i| is 1-Lipschitz in (u_i, m_i)), these margins need cells of
   size about 0.005-0.01 near the window's edge, in a 9-dimensional space after rotations. Part 2 (a dry run on a slice)
   should measure how fast the cell size grows away from there before anything is coded for real.
4. The window lemma's neighbourhood (0.1585) is where the quadratic margin is smallest; enlarging it would help the cell
   count roughly as the square of the radius.
5. Cells must also be discarded when infeasible (some triple has no common point in B^3 throughout the cell); the earlier
   relaxation (P) without this constraint is far too loose.

## Branch and bound dry run, part 2 (2026-12-03; FLOATING POINT, NOT a certificate; at commit 0f981cd)
Script `bnb_dryrun.py` (description of the cell tests in its docstring).
- Plane coordinates, gauge u_1 = e3, u_2 in the xz half-plane, with sign and reflection symmetries used. This leaves
  5 angles + 4 offsets = 9 parameters.
- A cell is closed by one of three tests:
  - a witness point (x = maximiser of rho at the cell centre; per-plane Lipschitz radius |du| + |dm|);
  - lying inside the window neighbourhood of prop:window (Procrustes upper bound);
  - infeasibility (some triple has no common point in B^3 on the whole cell; a lower bound via A^{-1}).
- Otherwise the cell is bisected on its widest Lipschitz-weighted side.
- Slices are obtained by fixing some offsets at 0.
- Sampling mode: split the domain in two along every dimension and solve a random sample of sub-boxes. Checked on the
  central slice: estimate 1.21e6 against the true 1.02e6.

| slice (free parameters)       | dim | evaluations           | leaves (CERT / WIN / INF)  | wall, 4 cores | log |
|-------------------------------|-----|-----------------------|----------------------------|---------------|-----|
| central: all m = 0 (`central 1e-3`) | 5 | 1.02e6, complete    | 490 843 / 37 950 / 0       | 464 s         | `log_bnb_central.txt` |
| + m_1 (`m1 1e-3 8 1 400000`)  | 6   | ~2.5e6 (8 of 64 boxes)  | 146 718 / 5 701 / 11 115 in the sample | 250 s | `log_bnb_m1.txt` |
| + m_1, m_2 (`m12 1e-3 8 1 400000`) | 7 | >= 2.0e7 (8 of 128; one box capped at 4e5) | 614 063 / 17 669 / 30 666 in the sample | 612 s | `log_bnb_m12.txt` |

- No cell was unresolved at width 1e-3 in any run: every cell either got a witness, lay inside the window, or was
  infeasible.
- Maximum depth: 36, 39, 49.
- Most of the work sits at the edge of the window neighbourhood, as predicted by part 1 (margin about 0.012 there,
  quadratic in the distance).

**Extrapolation (crude).**
- The growth factors per added offset are 2.5 and >= 8. Assuming a factor of 8-10 for each of the last two offsets,
  the full 9-parameter run needs ~1e9-2e9 evaluations.
- The tangent-pencil family (margin 0.017) only appears when all four offsets are free, so it is not represented in
  these slices.
- In this Python code (about 1.2 ms per cell including the window test) that is about a week on 4 cores.
- Compiled code is needed. With interval or exact arithmetic at, say, 50 us per cell, the run is ~1e5 core-seconds
  (about a day on one core).

**Easy reductions not yet used.**
1. Plane permutations: any plane can play "plane 1", so each configuration is covered up to ~24 times. Ordering the
   planes, e.g. plane 1 with the largest |m|, should save a factor of several.
2. A witness optimised for the cell: maximise min_i (|<x,u_i> - m_i| - r_i) rather than taking the rho-maximiser.
3. Second-order (Taylor) cell bounds near the window edge. There the margin is quadratic but the Lipschitz loss is
   linear.
4. A larger window neighbourhood (Step 1 is valid up to mu <= 3/5; Step 2 is what limits it).

### Reductions 1 and 2 (2026-12-03; FLOATING POINT; same sample seed 1, 8 sub-boxes, cap 4e5 evals/box)
New options in `bnb_dryrun.py` (see its docstring):
- `--witness`: the cell-optimised witness, max_x min_i (|<x,u_i^0> - m_i^0| - r_i). It is computed by
  `rho_planes(U, m, shift=r)` in `rho_fast.py`, the same KKT enumeration with all sign vectors (the shift breaks the
  sigma -> -sigma symmetry; with the half set, sampling exceeded the value). Checked against 400 000 sample points on
  200 random cases. Median gain over the rho-maximiser 0.009 for r ~ U(0, 0.05).
- `--order`: planes labelled by decreasing |m|.
- `--phi3half`: phi_3 in [0, pi] also when m_1 is free (the mirror y -> -y fixes e3, u_2 and all offsets; the earlier
  [0, 2 pi) was over-conservative).

| slice | baseline | --order --phi3half | all three | log |
|-------|----------|--------------------|-----------|-----|
| central (5), complete runs | 1.02e6 (464 s) | n/a | 1.35e5 (63 s), x7.5 | `log_bnb_central_w.txt` |
| m1 (6), sample | ~2.5e6 | n/a | ~2.8e5, x8.8 | `log_bnb_m1_wop.txt` |
| m12 (7), sample | >= 2.0e7 (one box capped) | ~8.4e6 (319 s) | ~2.1e6 (73 s), >= x9.5 | `log_bnb_m12_op.txt`, `log_bnb_m12_wop.txt` |

- No cell was unresolved in any run.
- With all options the growth per added offset is x2.1, then x7.6.
- In the 7-parameter slice the witness alone gives x3.9 on top of order + phi_3.
- Plane ordering only gains x2 in this slice (two free offsets). With all four offsets free the ordering has 4! = 24
  labellings to remove, not yet measured.

**Revised extrapolation (crude).**
- Assuming x8-10 for each of the last two offsets: ~1.5e8-2e8 evaluations before the extra gain from full ordering,
  perhaps a few 1e7 after it.
- The Python dry run costs ~1.9 ms per evaluation per core (window test included). So the full floating-point dry run
  is roughly a day on 4 cores, and feasible as is.
- An exact or interval version in compiled code is comfortably feasible.
- Caveat: the 9-parameter space contains the tangent-pencil family (margin 0.017) and the boundary family, which these
  slices do not.

## Analytic lower bound lambda_3(4) >= 0.27 (2026-12-03; proof refereed twice, CORRECT after fixes)
In the paper as prop:d3global (Section sec:d3global). Its LaTeX proof was refereed again: CORRECT, cosmetic fixes
applied.
See `analytic_bound.md`. The proof uses Bang's lemma (direction v), the fact that two facet planes share a vertex in B
(|z_i - z_j| <= tan psi_i + tan psi_j for the heights where they cross the axis R v), and the poles +-v as witnesses.
The final step is four hand-checkable corner evaluations. The previous lower bound was (1 + 1/800)/4 = 0.2503 (now (1 + 1/600)/4 = 0.2504, from the ball argument in the paper,
2026-12-03; still well below 0.27).
- Limits of the method (FLOATING POINT, `analytic_bound.py`): Bang + poles + edges 0.2732; with the whole axis 0.2735;
  with the spherical-segment bound (GKP, prop:nearcentral) as well 0.2799.
- Scripts: `bang_tradeoff.py` (min rho given Bang's bound), `analytic_witness.py` (central-section witnesses: these
  fail on flat tetrahedra).
