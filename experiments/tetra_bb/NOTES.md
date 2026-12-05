# lambda_3(4) = sin(pi/8): feasibility study and floating-point prototype of the branch and bound (2026-12-04)

Everything in this folder is FLOATING POINT (exploration, not used in any proof). The certificate built from it is in
`certificates/lambda3_four/` (exact arithmetic; see its `NOTES.md` for the statement, the proof and the run).

## 1. Idea

Work in **plane coordinates** (as in `../simplex_d3/NOTES.md`, "Degenerate limits", part 1): a tetrahedron T with
vertices in the closed unit ball B is replaced by its four facet planes H_i = {<x,u_i> = m_i}. Then

- the only constraint is "every three of the planes have a common point in B" (each triple meets in a vertex);
- the space is compact (needles, tiny tetrahedra, merging vertices are just planes through a common point);
- rho(T) = max_{x in B} min_i |<x,u_i> - m_i| is 1-Lipschitz in each (u_i, m_i) for |x| <= 1;
- the infeasibility of a triple has a linear (Farkas) certificate: sum lambda_l m_l > |sum lambda_l u_l|.

The obstruction in earlier dry runs (`../simplex_d3/NOTES.md`, "Branch and bound dry run") was the neighbourhood of the
extremal pencil: there rho - s -> 0, and prop:window covers only M + alpha <= 0.1585, at whose edge the margin is about
0.012, quadratic in the distance; extrapolated cost 1e8-2e8 cells. **New here:** the window test is replaced by a
per-cell, exactly checkable version of its proof:

- Step 1 of prop:window (two caps C_j, C_{j+5} meet for some j in Z_8) holds for **any** numbering and signs of the
  four planes whenever max|m_i| <= 3/5 (paper's Step 1 + `../simplex_d3/local_lemma.md`, addendum, refereed);
- Step 2 is replaced by condition (G2'): for each of the 8 windows k and each middle cap mid in {k+1, k+2} there are
  a, b >= 0 with a t_k + b t_{k+3} - |c_mid - a c_k - b c_{k+3}| >= t_mid; then every point of C_k cap C_{k+3} lies in
  C_mid (`../simplex_d3/NOTES.md`, "Global replacement for Step 2", item 3).

(G2') is a strict inequality at the extremal pencil (slack sqrt2 s = 0.54 with (a,b) = (sqrt2, 1)), so it holds on
whole cells around the pencil and its degenerate members; the margin rho - s -> 0 is absorbed by Step 1, which is
proved analytically for all configurations at once. Earlier adversarial searches (FLOATING POINT,
`../simplex_d3/NOTES.md`) found the smallest margin rho - s outside the (G2') region to be 0.028 (M <= 0.1585), against
0.012 at the edge of prop:window's neighbourhood; the next family (the tangent pencil, rho = 2/5) has margin 0.017.

## 2. Parameters (gauge), dimension count, Lipschitz constants

Rotations (3 dimensions) are removed by u_1 = e3, u_2 in the xz half-plane; sign and labelling symmetries by:
  {1,2} is a pair of planes with the largest angle between normal LINES; m_1 >= |m_2|; |m_3| >= |m_4|;
  normals represented with z >= 0, through the inverse stereographic projection St(a,b) = (2a,2b,1-a^2-b^2)/(1+a^2+b^2)
  (closed unit disc -> closed upper hemisphere; rational, exactly unit);
  u_2 = St(a2, 0), a2 in [0,1]; u_3 = St(a3,b3), b3 >= 0 (reflection y -> -y); u_4 = St(a4,b4).
So 9 parameters: (m1, m2, m3, m4, a2, a3, b3, a4, b4) in [0,1] x [-1,1]^3 x [0,1] x [-1,1] x [0,1] x [-1,1]^2.

Lipschitz: |St(a,b) - St(a0,b0)| <= 2/(1 + min(a^2+b^2)) |(a,b) - (a0,b0)| (St is conformal with factor
2/(1+a^2+b^2)); a witness x loses at most |x| r_i + hm_i on plane i over a cell, r_i the normal radius and hm_i the
half-width in m_i. So a cell of half-width h has to have margin >~ 2h-3h.

## 3. Floating-point prototype (`tbb_float.py`; sanity checks `sanity_float.py`)

Cell tests (same as the certificate): DOM (normal off the hemisphere), ORD (labelling fails), INF (Farkas), WIN
(max|m| <= 3/5 and (G2') for the best of 24 labellings, a, b in closed form), WIT (cell-optimised witness: maximiser of
min_i (|<x,u_i^0> - m_i^0| - r_i - hm_i) by a batched KKT enumeration, 144 candidates). Batched over cells with numpy.

`python3 sanity_float.py`: the KKT witness agrees with `../simplex_d3/rho_fast.py` to 4e-16 on 300 random
tetrahedra; (G2') slack at the pencil = 0.5411961 = sqrt2 s; Farkas test positive for the big regular tetrahedron.
The closed-form (G2') maximiser agrees with Nelder-Mead to 4e-15 on 300 random cases.

Runs (FLOATING POINT, 2026-12-04, about 7000 cells/s on one core):
- full domain, stopped after 2.2e6 cells (`log_float_full_v1.txt`): no unresolved cell; leaves so far
  DOM 18k, ORD 186k, INF 320k, WIN 0.5k, WIT 582k (the depth-first order had not yet reached the small-offset region);
- sampling (`log_float_sample_s1.txt`, `log_float_sample_s2.txt`; 2^9 sub-boxes, 6 random ones each): estimates
  3.6e6 and 3.0e7 cells for the whole domain (heavy-tailed: most sub-boxes need < 3000 cells, the ones with
  a2 >= 1/2 and small offsets up to 2.6e5); no unresolved cell.

**Assessment.** 9 dimensions, total of order 1e7-1e8 cells, no unresolved cell in any test: feasible in exact
arithmetic in Python (about 3000 cells/s per core including the exact leaf checks). Done in
`certificates/lambda3_four/` (the exact run is the definitive count; see there).

## 4. First exact run: memory blow-up, diagnosis and fix (2026-12-04)

The first exact run (`certificates/lambda3_four/`, 3 workers) certified 2112 of 4096 work items (1.8e7 cells, no
unresolved cell, no proposal rejected by the exact checks) and was then stopped by hand at 56 min: three workers had
reached 4.3 GB each and were growing (an earlier process here was OOM-killed, so I did not wait).

Diagnosis (FLOATING POINT, scratch scripts): work items 2135 and 2151 (m1 in [1/2,1], m2 in [-1,0], a2 in [1/2,1],
(a3,b3), (a4,b4) in [0,1/2]^2) contain configurations with **rho < s that are not tetrahedra**: four planes nearly
through a common line at distance about 1.157 from the centre, offsets about (0.62, -0.62, -0.21, 0.20), normals in a
common plane up to 1e-5. Example (cell centre): rho = 0.382679 < s = 0.3826834 (by 4e-6). They are infeasible (the
line misses B), but every TRIPLE of planes is nearly degenerate (determinants ~1e-5), so the triple-based Farkas
proposal lambda = U_T^{-T} p/|p| had huge |lambda| and the robust INF test failed; WIT fails too (rho < s); so the
cells there were split down to 1e-5 without end. These configurations sit next to the tangent pencil (planes through a
tangent line, rho = 2/5): moving the common line outside the ball lowers rho below s.

Fix: Farkas proposals supported on a PAIR of planes (the line H_i cap H_j misses B: lambda = (G^{-1} m)/|p|, p the point
of the line nearest to 0; well conditioned unless the two normals are nearly parallel). This is the same exact test
(check_inf with one multiplier 0): (F) implies that every pair of planes meets in B. With it, items 2135 and 2151 need
3.7e5 cells each (FLOATING POINT run of `tbb_float.py`; 45 s in the exact code), with no unresolved cell. The driver
now also bounds the work of one task (500 000 cells, stack 1e5 cells) and re-queues the leftover cells, so memory
stays bounded, and it stops at the first 100 unresolved cells.

(A tested extension of Step 1 to offsets up to 1 - s, via the exact inequality (W) of `local_lemma.md` with the actual
offsets instead of the worst case h(max|m|), was not needed for these items and is switched off: `USE_E = False` in
`tbb_float.py`.)

## 5. Exact run (2026-12-04; details in `certificates/lambda3_four/NOTES.md`, Section 4)

With the pair certificates the exact run finished in 1857 s on 4 workers: 27.1e6 cells (13.5e6 leaves: DOM 0.14e6,
ORD 2.27e6, INF 2.92e6, WIN 0.069e6, WIT 8.13e6), no proposal rejected by the exact checks, no undecided cell, at most
3.9e5 cells in one task, memory under 1.5 GB. The total is within the sampling estimates of Section 3 (3.6e6-3.0e7).
