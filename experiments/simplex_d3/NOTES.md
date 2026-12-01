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
Not attempted yet.
