# Off-centre configurations in B^3, n = 5, 6: can they beat the near-central barrier? (ALL FLOATING POINT)

Started 2026-12-04 (subagent session). Repository commit `c4013d7` (working tree has uncommitted edits elsewhere;
nothing outside this folder and `../relative_width/` was touched; nothing committed). Paper: `paper1/main_short.tex`
(definitions of rho, lambda_d(n), p_d(n), the Barrier Theorem (a), the Construction Theorem).

**Everything below is floating point (IEEE double, numpy/scipy), except p_3(5) = 9 and p_3(6) = 20, which are exact
integer brute force. Nothing here is a proof or a certificate.** Software: Python 3.13.18, numpy 2.5.3, scipy 1.18.1,
all scripts run as `python3 -I`, one process at a time. Seeds are in each command / json.

## 0. Summary

| | n = 5 (K = 10) | n = 6 (K = 20) |
|---|---|---|
| barrier sin(pi/(2K)) | 0.156434 | 0.078459 |
| pencil sin(pi/(2 p_3(n))) | 0.173648 (p_3(5) = 9) | **0.078459** (p_3(6) = 20 = K: {0,1,2,4,7,13} has all 20 triple sums distinct mod 20) |
| best near-central found | **0.170442** (limit of a free line cluster; actual configurations 0.170458) | 0.078459 (pencil limit; actual configurations 0.078495 at small r) |
| tiny 3-dim cluster at the centre (limit) | 0.180867 (12 starts) | 0.1828 (1 start, stopped) |
| best structured off-centre | 0.193851 (tetrahedron of circumradius 0.609 + centre, = "triangular bipyramid" optimum) | 0.156697 (twisted triangular prism, all 6 points on the sphere) |
| best clearly off-centre local min of the general search | 0.188271 (5 points near one boundary point; largest plane offset 0.81) | 0.126979 (constraint "some plane at distance >= 0.25" active; points near one boundary point) |
| overall best of the general search | 0.170458-0.170465, near-central line cluster | 0.078495, near-central pencil |

**Verdict.** No off-centre configuration found beats the near-central barrier, or even the best near-central value, for
n = 5 or n = 6; the gap is large (n = 5: best off-centre 0.1883 vs near-central 0.1704 vs barrier 0.1564; n = 6:
0.127-0.157 vs 0.0785). Every unconstrained local search that got close to the best value ended in a near-central
configuration (all spanned planes within 0.001 of the centre, points near a central line, some triples nearly
collinear), and refining actual pencil configurations at r = 0.003-0.3 always went back to the r -> 0 limit from above.
So in d = 3 there is **no sign of the planar phase transition**: in d = 2 the square wins at n = 4 and clusters win from
n = 5; in d = 3 near-central line clusters win already at n = 4 (`../simplex_d3/NOTES.md`: best 0.38307 vs sin(pi/8)
= 0.38268, off-centre families >= ~0.40) and at n = 5 and 6. For n = 6 the near-central infimum equals the barrier
(p_3(6) = K), so lambda_3(6) <= sin(pi/40) by the Construction Theorem; whether lambda_3(6) = sin(pi/40) is open (it would
need the off-centre case to be excluded; the numerics say off-centre configurations are far worse).
Caveat: local search in 15-18 dimensions with few starts (about 40 for n = 5, 20 for n = 6) is evidence, not proof.

## 1. Computing rho (`rhoball.py`, log `log_selftest.txt`)

rho(P) = max_{x in B^3} min_H |<x,u_H> - m_H| over the K spanned planes. For each sign vector the problem
max t s.t. sigma_H(<x,u_H> - m_H) >= t, |x| <= 1 is convex, so its maximiser is a KKT point: an interior point
equalising 4 planes, or a sphere point x in the span (cone) of k <= 3 active normals with those k equalised (a
quadratic in t). All such candidates are enumerated (n = 6: 38 760 interior + 4 960 sphere systems) and the TRUE
objective is evaluated at each; the maximum is returned. This generalises `../simplex_d3/rho_fast.py` (K = d+1) to any K.
Checks (`python3 -I rhoball.py`, 9.6 s):
* d = 2 square (+-h, +-h): rho = 0.252724732562 = h = (10 + 4 sqrt2)^{-1/2} (agreement to 12 digits).
* d = 3 simplices: max |difference| from `../simplex_d3/rho_fast.py` over 200 random simplices 5.6e-16.
* 30 random 5-sets and 15 random 6-sets: sphere + ball sampling (60 000 + 60 000 points) followed by Nelder-Mead
  polishing of the 20 best samples never exceeds the KKT value by more than 6e-13 and reaches it (difference 0.0).
Accuracy: the KKT value is a candidate value (a lower bound up to rounding) and the sampling check is consistent with it
being the maximum; a failure would need a missed degenerate candidate (singular systems, |det| < 1e-12, are skipped).
I estimate the values below are accurate to ~1e-9 in floating point; not certified. Cost: 2 ms (n = 5), 26 ms (n = 6).
Degenerate d-subsets (relative |normal| < 1e-12) are dropped; dropping planes can only increase rho, so no
configuration can gain from it.

## 2. Near-central reference values (`near_central.py`; logs `log_near_central_n5.txt`, `log_near_central_n6.txt`)

Commands: `python3 -I near_central.py 5 12 0` (~9 min), `python3 -I near_central.py 6 8 0 3 6000` (tiny stage stopped by
hand after 1 of 3 starts, see the log; the first attempt `log_near_central_n6_killed.txt` was also stopped).
1. p_3(n) by exhaustive search (exact integers): p_3(5) = 9 (basis {0,1,2,3,6}; note 3-sums of 5 elements are
   (total) minus 2-sums, so p_3(5) = p_2(5)); p_3(6) = 20 = C(6,3), basis {0,1,2,4,7,13} (re-checked: the 20 sums are
   0..19 mod 20). Pencil check (`pencil_check`): with theta_k = pi(b_k + 1/2)/20 and the paper's lifts in the
   line-cluster model, the largest gap is 0.050000 pi and rho of the actual configuration at r = 1e-5 is 0.078463.
2. 'theta' (Construction Theorem with free real angles, Nelder-Mead): n = 5: 0.173649 (= the p_3 value);
   n = 6: 0.087 only (Nelder-Mead fails to find the perfect basis; irrelevant given 1).
3. 'line' = general line clusters p_k = t_k w + r e_k, r -> 0 (limit planes contain the line Rw; trace in w^perp given by
   the second divided difference of e over the triple). n = 5: largest gap 0.109039 pi, value sin(G/2) = **0.170442**,
   confirmed by rho of the actual configuration at r = 1e-6: 0.170442. (The same number as the planar n = 5 tiny cluster
   0.1704421 of the paper, largest gap 1.0904 pi/10; not investigated why - presumably a duality between 3-subsets
   and 2-subsets of 5 points; HEURISTIC.) n = 6: Nelder-Mead only reached 0.104 (the pencil is better).
4. 'tiny' = tiny 3-dimensional clusters (limit: central planes with the normals of the triples of a shape Q):
   n = 5: 0.180867 (checked: rho(10^-6 Q) = 0.180867); n = 6: 0.1828 after one start. Worse than line clusters.

## 3. Structured candidates (`structured.py`; logs `log_structured_n5.txt`, `log_structured_n6.txt`)

Commands: `python3 -I structured.py 5 8 0 3000` (~4 min), `python3 -I structured.py 6 4 0 1500` (~40 min). Free
parameters optimised by multistart Nelder-Mead (2 rounds per start); points outside the ball projected radially.
n = 5: triangular bipyramid (triangle radius/height, two apex heights) 0.193851 (optimum degenerates to a regular
tetrahedron of circumradius 0.609 plus a point at the centre); symmetric bipyramid 0.208601; square pyramid 0.274556;
rectangular pyramid 0.276628; two parallel planes 2+3: 0.232576, 1+4: 0.259067.
n = 6: regular octahedron +-a e_i: 0.177175 at a = 0.3069 (many coincident planes: only 11 distinct planes);
octahedron with 3 axis lengths 0.177175; with 6 independent axis points 0.227384; triangular prism with twist (two
triangles, radii, heights, twist) 0.156802 (all points on the sphere, near the poles z = +-0.938, twist ~ antiprism);
pentagonal pyramid 0.217215; two parallel planes 3+3: 0.196608, 2+4: 0.204113, 1+5: 0.211334.
All far above the barrier (n = 5: ratio >= 1.24; n = 6: ratio >= 2.0).

## 4. General local search

### 4.1 Nelder-Mead multistart (`multistart.py`, `log_multistart_n5.txt`, `multistart_n5_seed1.json`)
`python3 -I multistart.py 5 40 1 4000 3 1500` (986 s): 40 starts (uniform, near-sphere, small cluster, structured +
noise, near a central line), 3 rounds of 4000 evaluations. Best 0.181170 (a near-central line cluster). Nelder-Mead is
weak on this nonsmooth minimax; basin hopping with it (`basin.py`, `log_basin_n5_delta0.txt`, 6 starts x 30 hops)
improved little (0.2079 -> 0.2005 at best) and was stopped (`log_run_basin_n5.txt`).

### 4.2 Minimax refinement (`refine.py`) - the main search
Sequential SLSQP on the epigraph form: at the current P keep the 40 KKT candidates of largest true value whose
equalised distance equals their true value; each is a smooth function of P; minimise s subject to s >= each, |p| <= 1,
a trust region |dP|_inf <= Delta; accept a step iff the full-enumeration rho decreases. From the Nelder-Mead best
0.181170 it reaches 0.170465 in 46 s. Optional off-centre constraint: the plane that is farthest from 0 at the start
keeps distance >= delta (starts that violate it at the outset cannot move; such entries are marked below).

| run (command) | starts | best | comments |
|---|---|---|---|
| `refine.py 5 0 60 21 40 random:20 line:6 structured_n5.json@6 multistart_n5_seed1.json@5` (2135 s) | 37 | **0.170465** | 10 best are all near-central (max plane offset <= 0.001, nearly collinear triples), 0.170465-0.1784; best off-centre local minima: 0.188271 (5 points near one sphere point, offsets up to 0.81), 0.193842 (tetrahedron + centre), 0.2099, 0.2111, 0.2194, 0.2227 ... |
| `refine.py 5 0.25 60 22 40 random:10 structured_n5.json@4` (1079 s) | 14 | 0.193197 (feasible, max offset 0.265) | constraint active in most runs |
| `refine.py 5 0.5 60 23 40 random:10 structured_n5.json@4` (330 s) | 14 | 0.210807 feasible (max offset 0.723) | the printed BEST 0.193851 is an infeasible start that could not move; 0.188271 above is feasible for delta <= 0.81 |
| `refine.py 5 0 40 41 40 pencil_starts_n5.json@4` (251 s) | 4 | 0.170458 | starts = optimal line cluster at r = 0.003, 0.03, 0.1, 0.3 (rho 0.1715, 0.1808, 0.2073, 0.2984); all four return to the r -> 0 limit, 0.170458-0.170469 |
| `refine.py 6 0 40 31 40 structured_n6.json@4 line:3 random:5` (902 s) | 12 | 0.099723 | near-central line clusters 0.0997-0.1169; off-centre local minima 0.1431, 0.1541, 0.1567 (prism), 0.1598, 0.1608, 0.1622, 0.1772 (octahedron) |
| `refine.py 6 0.25 40 32 40 random:4` (354 s) | 4 | 0.126979 | constraint active (offset exactly 0.250): the minimiser wants to become central |
| `refine.py 6 0 40 42 40 pencil_starts_n6.json@4` | 4 | see 4.3 | starts = the p_3(6) = 20 pencil at r = 0.003, 0.03, 0.1, 0.3 (rho 0.0803, 0.1340, 0.2346, 0.4089) |

Pencil starts are made by `python3 -I pencil_starts.py 5`, `python3 -I pencil_starts.py 6` (`log_pencil_starts.txt`).

### 4.3 n = 6 from the pencil (`log_refine_n6_from_pencil.txt`, 797 s)
From r = 0.003 and 0.03 the refinement goes to 0.078495 and 0.078520 (ratio to the barrier 1.0005, 1.0008; max plane
offset 0.001, the points end up even more concentrated on a central line); from r = 0.1 and 0.3 it stalls at 0.0983 and
0.1041 (other near-central local minima). Nothing below sin(pi/40) = 0.078459: the barrier is approached from above
by shrinking towards the pencil limit, never crossed.

## 5. Files
`rhoball.py` (rho), `near_central.py`, `structured.py`, `multistart.py`, `basin.py`, `refine.py`, `pencil_starts.py`,
`run_basin_n5.sh`, `run_refine_n5.sh`, `run_refine_n6.sh`; logs `log_*.txt`; results `*.json` (every final
configuration with invariants).
