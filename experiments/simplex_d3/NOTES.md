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
