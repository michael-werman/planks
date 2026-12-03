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
