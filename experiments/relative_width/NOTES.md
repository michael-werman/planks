# Relative widths (Ball's setting) for planks around spanned lines/planes

Started 2026-12-04 (subagent session). Repository commit `c4013d7` (working tree has uncommitted edits elsewhere;
nothing outside `experiments/offcentre_d3/` and `experiments/relative_width/` was touched). Nothing is committed.

Status labels: **PROVED (unrefereed)** = full proof written here, not refereed; **FLOATING POINT** = numerics only;
**HEURISTIC**; **TODO verify ref** = literature not checked.

Notation. `C` a centrally symmetric convex body (centre 0), `h_C(u) = max_{x in C} <x,u>`, `w_C(u) = 2 h_C(u)` its
width in direction `u` (`|u| = 1`). Plank `S = {x : |<x,u> - m| <= t}` (closed), half-width `t`, relative width
`rel_C(S) = 2t / w_C(u) = t / h_C(u)`. For `P ⊂ C` (`|P| = n`) the spanned hyperplanes `H` are those through `d`
affinely independent points of `P`, `K = C(n,d)`.

## 1. The ellipsoid remark (Task B, first part)

**Claim as proposed:** "for an ellipsoid `C`, an affine map to the disc makes this the same as the paper's problem
(equal Euclidean widths become equal relative widths)." **This is not exactly right as stated.** What is exactly
right is the statement with *equal relative widths in `C`*; equal *Euclidean* widths in `C` do not transfer.

**Proposition E (PROVED, unrefereed; elementary).** Let `C = A B^d + c` with `A` invertible linear, and
`T(x) = A^{-1}(x - c)`, so `T(C) = B^d`. For finite `P ⊂ C` let

`rho^rel_C(P) = min{ eps : the planks of relative width eps (w.r.t. C) centred on the spanned hyperplanes of P cover C }`.

Then `rho^rel_C(P) = rho(T(P))`, the paper's covering radius in `B^d`. Hence
`inf{ rho^rel_C(P) : P ⊂ C, |P| = n } = lambda_d(n)`, and every statement of the paper about `lambda_d(n)` (Bang's
bound `K lambda_d(n) >= 1`, the `1 + 1/600` improvement, the constructions) holds verbatim for equal relative widths
in any ellipsoid.

*Proof.* WLOG `c = 0`. For unit `u`, `h_C(u) = max_{|y|<=1} <Ay,u> = |A^T u|`. Let `H = {<x,u> = m}` and
`S = {|<x,u> - m| <= t}`. Then `T(S) = {y : |<Ay,u> - m| <= t} = {y : |<y,v> - m'| <= t'}` with
`v = A^T u/|A^T u|`, `m' = m/|A^T u|`, `t' = t/|A^T u| = t/h_C(u) = rel_C(S)`; and `T(H) = {<y,v> = m'}` is the
centre hyperplane of `T(S)`. `T` is an affine bijection, so `d` points of `P` are affinely independent iff their
images are, and the spanned hyperplanes of `T(P)` are exactly the images of those of `P`. A family of planks covers
`C` iff its image covers `B^d`. So planks of relative width `eps` around the spanned hyperplanes of `P` cover `C` iff
planks of Euclidean half-width `eps` around the spanned hyperplanes of `T(P)` cover `B^d`, i.e. iff
`eps >= rho(T(P))`. Finally `P -> T(P)` is a bijection between `n`-subsets of `C` and of `B^d`. QED.

(For `B^d` itself, relative width = `2t/2 = t` = Euclidean half-width, which is why the paper's normalisation
`K lambda_d(n) >= 1` *is* the relative-width statement of Bang/Ball for the ball.)

**What goes wrong with equal Euclidean widths.** With `x = A y + c`,
`dist(x, H) = |<x,u> - m| = |A^T u| · |<y,v> - m'| = s_H · dist(y, T(H))`, `s_H = |A^T u_H| = h_C(u_H)`.
So the Euclidean covering radius of the spanned hyperplanes in `C`,
`rho^Eucl_C(P) = max_{x in C} min_H dist(x,H) = max_{y in B^d} min_H s_H dist(y, T(H))`,
is a *weighted* covering radius in the ball, with weights `s_H` between the smallest and largest semi-axis
`a_min <= s_H <= a_max` of `C`. Hence only
`a_min · rho(T(P)) <= rho^Eucl_C(P) <= a_max · rho(T(P))`,
and equal Euclidean planks in `C` correspond to *unequal* planks in the ball (relative widths `t/s_H`, which vary with
the direction of `H`) unless all `s_H` are equal; for a non-spherical ellipsoid that fails for generic `P`. So:

* correct: "equal **relative** widths in an ellipsoid = equal Euclidean widths in the ball" (Proposition E);
* not correct: "equal Euclidean widths in an ellipsoid = equal relative widths". The Euclidean equal-width problem in a
  non-round ellipsoid is a different (non-affine-invariant) problem; it is only sandwiched as above. (Its total-width
  lower bound from Bang's theorem would be `K t >= ` minimal width `/2 = a_min`, again not the same normalisation.)

## 2. The square `C = [-1,1]^2` (and cube), equal and free relative widths

`h_C(u) = |u_1| + |u_2|` (`+ |u_3|` for the cube).

### 2.1 Free individual widths: the minimum total relative width is exactly 1 (trivial)

**Proposition F (PROVED, unrefereed).** For every symmetric convex body `C ⊂ R^d` and every `n >= d`, the infimum over
`n`-point `P ⊂ C` and over individual relative widths `eps_H >= 0` with `∪_H {planks} ⊇ C` of `sum_H eps_H` equals 1,
and it is attained (if planks of width 0 are allowed; otherwise it is an infimum).

*Proof.* Lower bound: Ball's Theorem 1 (quoted in Section 4) applied to the normed space with unit ball `C`: a
plank `{|<x,u> - m| <= t}` is `{|phi(x) - m/h_C(u)| <= t/h_C(u)}` with `phi = <.,u>/h_C(u)` of dual norm 1, so Ball's
"half-width" is exactly the relative width; covering `C` forces `sum >= 1`. Upper bound: choose `P` containing `d`
affinely independent points on a hyperplane `H_0` through 0 (e.g. for `d = 2` the points `(0,±1)`). The plank of
relative width 1 around `H_0` is `{|<x,u_0>| <= h_C(u_0)} ⊇ C`; give all other spanned hyperplanes width 0 (or `delta`,
total `1 + (K-1) delta`). QED.

So option (ii) of the task is degenerate in every body (the disc included): the paper's problem is only interesting
because the widths are **equal**. Results below are for equal relative widths.

### 2.2 Equal relative widths in the square and cube: numerics (FLOATING POINT)

Software: Python 3.13.18, numpy 2.5.3, scipy 1.18.1; `python3 -I`; one process at a time.
`relw.py` computes `eps(P) = max_{x in C} min_H |<x,u_H> - m_H| / h_C(u_H)` exactly up to rounding by enumerating the
vertices of the LPs `max t s.t. sigma_H(<x,u_H> - m_H)/h_C(u_H) >= t, x in C` (on each face of `C`: k+1 equalised
constraints); total relative width of the cover = `K eps(P)`. Self-test (`python3 -I relw.py selftest`,
`log_selftest.txt`): over 40 + 20 random 4- and 6-sets in the square and 15 random 5-sets in the cube, sampling
(300 000 points incl. boundary) never exceeds the exact value (max excess 0.0) and comes within 1e-4 to 5e-3 of it; one
central line through (0,±1) gives eps = 1 exactly. Searches: `run_square.sh` (Nelder-Mead multistart, `log_square.txt`;
stopped by the 50-min background limit during the last item, `pencil 15`) and `run_refine.sh` (`relw_refine.py`, the
SLSQP minimax refinement of `../offcentre_d3/refine.py` adapted to the cube; `log_refine.txt`). Seeds are in the
command lines of the logs. 'central' = tiny cluster at the centre (limit r -> 0: hyperplanes through 0 with the
normals of the d-subsets of a shape Q); 'pencil' = K free central lines (not necessarily spanned; a lower reference
for tiny clusters, which give central pencils).

| C | n | K | best total `K eps` found | type of best | central (tiny cluster) best | free central pencil |
|---|---|---|---|---|---|---|
| square | 3 | 3 | **1.220126** | off-centre: P = (0.10308, 0.27213), (-1, 0.98639), (-0.26798, -0.10331); offsets/h = 0.21, 0.08, 0.20 | 1.226414 | 1.226414 |
| square | 4 | 6 | **1.315342** | central (general search converges to tiny clusters, 1.315388) | 1.315342 | 1.315342 |
| square | 5 | 10 | **1.477962** | central (general search: 1.533525, a tiny cluster) | 1.477962 | 1.359371 |
| square | 6 | 15 | **1.536993** | central (general search: 1.771717, a tiny cluster) | 1.536993 | (run stopped) |
| cube | 4 | 4 | **1.117921** | central, degenerate shape (3 of the 4 points nearly coincide) | 1.117921 | - |
| cube | 5 | 10 | **1.493000** | near-central (general search) | 1.732252 (4 starts only) | - |

For comparison, the disc/ball (paper's normalisation, `K rho`): n = 3: 1.5 (= 3 lambda_2(3)); n = 4: 6h = 1.516 (square);
n = 5: 10 x 0.17044 = 1.704; ball d = 3, n = 4: 4 sin(pi/8) = 1.531 (conjectured optimal).
These are upper bounds (values of configurations found by local search with 7-30 starts), not the infima.

**Answer (FLOATING POINT evidence only).** Spanned lines in the square do NOT get close to Ball's bound 1 for n = 3..6:
the best totals found are 1.22, 1.32, 1.48, 1.54, increasing with n, i.e. a gap of the same nature as in the disc,
though smaller (the disc's are 1.5, 1.52, 1.70). As in the disc, near-central configurations win from n = 4 on; for
n = 3 an off-centre triangle is slightly better than the best centre cluster (1.2201 vs 1.2264). For the cube,
n = 4 gives 1.118 (much closer to 1 than the ball's 1.531), n = 5 gives 1.493. Nothing here bounds the infimum from
below except Ball's theorem (`>= 1`); a strict gap for spanned planks in the square is not proved.

### 2.3 Central pencils in the square: an exact-looking formula (HEURISTIC + FLOATING POINT)

A central plank `{|<x,u>| <= eps h(u)}` covers `C` along with `x` all of `[0,1] x` (star-shaped), so central planks cover
`C` iff they cover the boundary. On the edge `x_1 = 1` write `x = (1, s)`; a central line meeting the edge at `s_0`
(`|s_0| <= 1`) covers `|s - s_0| <= eps (1 + |s_0|)`. In the parameter `tau = sign(s) ln(1 + |s|)` (total boundary
measure `8 ln 2`) a piece not containing an edge midpoint or a corner has measure exactly `L(eps) = ln((1+eps)/(1-eps))`
(computed); a diagonal plank (through two opposite corners) covers two pieces of measure `C(eps) = -2 ln(1-eps)` each;
pieces straddling an edge midpoint are shorter. *Assuming* (not proved here) that no other position covers more than
`L(eps)` per piece and that at most the two diagonals reach the corner bonus, covering the boundary by `K` central
planks needs `(K-2) L(eps) + 2 C(eps) >= 4 ln 2`, hence `K eps -> 2 ln 2 = 1.3863` as `K -> infinity` (compare
`pi/2 = 1.5708` for the disc). `pencil_formula.py` (`log_pencil_formula.txt`): the root of this equation is
eps = 0.219224 (K = 6; numerical free pencil 0.219224, equal to 6 digits) and 0.135918 (K = 10; numerical 0.135937),
K = 15: total 1.3740; K = 100: 1.3860. So the heuristic barrier for near-central configurations in the square is
`K eps >~ 2 ln 2` asymptotically (vs `pi/2` in the disc). The optimal 6-pencil (normals at 0.0871, 0.25, 0.4128, 0.5871,
0.75, 0.9128 times pi, i.e. both diagonals plus two symmetric pairs) is realised by a 4-point tiny cluster (1.315342).

## 3. Literature (Task C)

Searches made 2026-12-04 (web search + arXiv PDFs downloaded to the session scratchpad and read with `pdftotext`;
nothing downloaded is stored in the repository). Exactly what was read is listed; quotations are verbatim from the PDF
text (layout reflowed).

### 3.1 K. Ball, "The plank problem for symmetric bodies", Invent. Math. 104 (1991) 535-543

Open version read in full: **arXiv:math/9201218v1** (submitted 25 Sep 1990), https://arxiv.org/abs/math/9201218
(the arXiv page links DOI 10.1007/BF01245089; the journal version itself was NOT read, so page-level agreement with
the published text is `TODO verify ref`).

Statements (verbatim from the arXiv version):
* Definition: "A plank in X, is a region of the form {x ∈ X: |φ(x) − m| ≤ w} where φ is a functional in X*, m a real
  number and w a positive number. If φ is taken to be a functional of norm 1, w is said to be the half-width of the
  plank." (With `X = (R^d, ||.||_C)`, this half-width is exactly the relative width `2t/w_C(u)` used above.)
* "Theorem 1. If the unit ball of a Banach space X is covered by a (countable) collection of planks in X, then the sum
  of the half-widths of these planks is at least 1."
* "The theorem is obviously best possible in the sense that for every unit vector φ ∈ X*, the ball of X can be covered
  by one (or more) planks, perpendicular to φ, whose half-widths add up to 1."
* "Theorem 2. If (φ_i)_1^n is a sequence of unit functionals on a finite-dimensional normed space X, (m_i)_1^n is a
  sequence of reals and (w_i)_1^n a sequence of positive numbers with Σ w_i = 1 then there is a point x in the unit
  ball of X for which |φ_i(x) − m_i| ≥ w_i for every i."
* Corollary: "If C is a convex body, with a center of symmetry, in R^d and (H_i)_1^n are hyperplanes, then there is a
  set of the form x + (1/(n+1)) C inside C, whose interior is not met by any H_i. The result is obviously sharp for
  every n and C."

**Equality cases: the paper does not characterise them.** The only sharpness statements are the two quoted ("obviously
best possible" via parallel planks perpendicular to any unit functional; the Corollary "obviously sharp"). I found no
characterisation of the equality cases of Ball's theorem in any source read (see 3.3). Status: *no characterisation
found*; whether one exists elsewhere is `TODO verify ref`.

Remark (elementary, from Theorem 2 as quoted): Theorem 2 gives a point with `|φ_i(x) − m_i| ≥ w_i`, i.e. *not in the
interior* of any plank; so with closed planks the sum `= 1` is possible (parallel planks), and open planks covering
force sum `> 1`. Equality (sum exactly 1, closed planks) is attained by parallel families; whether only by them is not
settled by anything I read. Note GKP Remark 1.9 (below) shows that for the polynomial generalisation of Bang's theorem
in the Euclidean ball the equality cases are *not* only parallel hyperplanes.

### 3.2 Equality in Bang's theorem

Bang's papers ([Bang50] Mat. Tidsskr. B 1950; [Bang] Proc. AMS 2 (1951) 990-993) were NOT read (the AMS PDF returned
HTTP 403 to the fetch tool; I did not try to get round it). So **Bang's own statements on equality are `TODO verify
ref`.** What I read:
* W. Verreault, "Plank theorems and their applications: a survey", **arXiv:2203.05540v2** (22 Oct 2025), Section 2.2.3,
  p. 9: "Hunter [58] looked for simple cases of equality in Bang's conjecture in the plane when the number of planks is
  given but the convex body can vary. For instance, given a covering of a triangle by three planks, [...] it is shown
  that the sum of the relative widths of the three planks is 1 when and only when the sum of the segments t1 + t2 + t3
  in Fig. 4 equals 1 [...]. The arguments of Hunter also show that Theorem 2.6 holds for a covering by two planks in the
  plane". ([58] = H. F. Hunter, Some special cases of Bang's inequality, Proc. Amer. Math. Soc. 117(3) (1993) 819-821;
  Hunter's paper itself was NOT read (AMS 403): `TODO verify ref` for its exact statements.) The web-search summary
  of its abstract says it treats "two planks covering any convex body, and three planks covering a triangle".
* Glazyrin, Karasev, Polyanskii, "Covering by planks and avoiding zeros of polynomials", **arXiv:2112.05382v5**
  (14 Aug 2022): Theorem 1.3 (equality case of the spherical polynomial theorem, verbatim): "If a polynomial
  P ∈ R[x1,...,xd] of degree n has nonzero restriction to the unit sphere S^{d−1} ⊂ R^d and attains its maximal
  absolute value on S^{d−1} at a point p and p is precisely at angular distance π/(2n) from the intersection of the
  zero set of P with S^{d−1} then there exists a circle Σ ⊆ S^{d−1} through p centered at the origin such that the 2n
  zeros and the 2n maxima of the absolute value of the restriction P|Σ interlace and split the circle Σ in 4n segments
  of length π/(2n) each." Remark 1.9 (verbatim): "Equality cases in Theorem 1.5 and Conjecture 1.8 are not just those
  defined by hyperplane configurations from the Bang theorem. Apart from sets of parallel hyperplanes, the bounds are
  sharp for unions of cylinders over concentric spheres of any dimension or even combinations of cylinders over spheres
  of different dimensions. [...] We do not know whether all equality cases can be obtained in a similar manner."
  Corollary 1.15 (verbatim): "If the unit sphere S^{d−1}, d ≥ 2, is covered by a set of spherical segments, then the sum
  of their widths is at least π." (This is the result behind the paper's near-central barrier; Theorem 1.3 is the
  natural tool for its equality case, which is the regular pencil.)
* Bakaev and Yehudayoff, "Volume stability of plank covers", **arXiv:2609.30409v2** (8 Oct 2026), Introduction
  (verbatim): "Bang's celebrated theorem [7, 8] shows that the answer is no: a single plank of minimum width is
  optimal." and, after Theorem 1.2: "It also shows that the only configuration where there are no leftovers after moving
  mass around is when there is no hole and there is essentially a single plank." Theorem 1.3 there: for origin-symmetric
  `K ⊂ R^n`, if the hole `H = K \ ∪P` lies in `rK`, `0 < r < r_1`, then `Σ_P |P ∩ K| ≥ |K| + (c_1/r)|H|` (volume, not
  width; a stability statement, not an equality characterisation for width).
* Bakaev and Yehudayoff, "A note on the affine plank conjecture", arXiv:2602.20290v2 (23 Aug 2026): abstract only (lower
  bound for Bang's affine conjecture in general bodies); nothing on equality.
* Akopyan and Polyanskii, "A short proof of Ball's plank theorem", arXiv:2609.36163v1 (28 Sep 2026): read the statement
  and warm-up (planks there are OPEN: "A plank is the open region between two distinct parallel hyperplanes"); nothing
  on equality cases.

Summary: *no general characterisation of equality in Bang's or Ball's theorem was found*; Hunter (1993) characterises
two special planar cases (secondary source only); GKP characterise equality in the spherical polynomial version.

### 3.3 Planks centred on hyperplanes spanned by points

Searches (2026-12-04): "covering a convex body by slabs around lines spanned by n points ... covering radius";
"Frankl Maehara 'Projecting a finite point-set into a hyperplane'"; "'lines determined by' points in a disc every point
of the disc close to a connecting line plank covering n points". None returned a paper on planks centred on spanned
lines/hyperplanes. Closest hits (not read beyond search snippets, `TODO verify ref` if used): Bezdek-Litvak, "Covering
convex bodies by cylinders and lattice points by flats", arXiv:0903.4842 (lines covering lattice points, a different
problem); two-line-centre / slab-cover algorithms (computational geometry; different problem).
P. Frankl and H. Maehara, "Projecting a finite point-set into a hyperplane", Ryukyu Math. J. 8 (1995) 27-35, cited in
`paper1/main_short.tex` (bibitem FM) with an author TODO saying it is not online: no copy found by the search above;
its content is `TODO verify ref` (the paper's own comment already records this).
**Status: no paper found that studies planks centred on spanned hyperplanes; the search was short (3 queries) and
does not establish that none exists.**

## 4. Files
`relw.py` (eps(P) for the square/cube, NM searches, free pencils), `relw_refine.py` (SLSQP minimax refinement),
`pencil_formula.py`, `run_square.sh`, `run_refine.sh`; logs `log_*.txt`; results `res_*.json` (Nelder-Mead),
`refined_*.json` (refinement; every final configuration).
