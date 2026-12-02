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
