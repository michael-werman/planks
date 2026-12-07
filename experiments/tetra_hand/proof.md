# Hand lemmas from `experiments/tetra_hand` (2026-12-07). NOT REFEREED.

Status: proofs by hand, written for a referee check (CLAUDE.md rule: the `referee` subagent, with only the statement,
proof and definitions). Not yet refereed: this session ran as a subagent without a way to call the referee.
Neither lemma proves Theorem thm:tetra. Lemma 1 says what any hand proof must contain. Lemma 2 proves that part
(the central case), given one classical inequality, and is the starting point of the conjecture in NOTES.md, Section 4.

## Notation

- s = sin(pi/8). B = closed unit ball of R^3, S^2 = unit sphere.
- A plane is H = {x : <x,u> = m} with |u| = 1. For x in R^3, dist(x, H) = |<x,u> - m|.
- rho(T) = max_{x in B} min_i dist(x, H_i) over the four facet planes of a tetrahedron T (Paper I).
- For unit vectors U = (u_1, .., u_4) put rho_0(U) = max_{x in B} min_i |<x,u_i>|. This is the covering radius of the
  four central planes u_i^perp.

## Lemma 1 (the central limit: Theorem thm:tetra contains the equal-zone theorem for four zones on S^2)

**Statement.** For all unit vectors u_1, .., u_4 in R^3,
  inf { rho(T) : T a tetrahedron with vertices in B } <= rho_0(U).
Hence Theorem thm:tetra implies: for any four unit vectors u_i there is y in S^2 with |<y,u_i>| >= s for i = 1..4.
That is, four open zones {y in S^2 : |<y,u_i>| < s}, each of angular width 2 arcsin s = pi/4, do not cover S^2.
This is the case of four equal zones of the zone theorem (Paper I cites [JP, Theorem 1] and, for equal zones, [OM, Zhao]).

So a computer-free proof of thm:tetra contains a proof of this case, or cites it. Lemma 2 below proves it, given
the Bernstein-Szego inequality.

**Proof.**
*Step 1 (every three u_i linearly independent).* Four vectors in R^3 are linearly dependent:
sum_i c_i u_i = 0 with c != 0. If some c_i = 0, the other three u_j would be dependent; so every c_i != 0. Put
xi_i = sign(c_i), n_i = xi_i u_i and w_i = |c_i| > 0, so that sum_i w_i n_i = 0. For each i, let q_i be the unique
solution of <q, n_j> = 1 for all j != i (the three n_j, j != i, are independent).

- Taking the inner product of sum_j w_j n_j = 0 with q_i gives w_i <q_i, n_i> + sum_{j != i} w_j = 0. So
  gamma_i := <q_i, n_i> = -(sum_{j != i} w_j)/w_i < 0.
- The q_i are affinely independent. Suppose sum_j a_j q_j = 0 with sum_j a_j = 0. The inner product with n_k gives
  sum_{j != k} a_j + a_k gamma_k = 0, i.e. a_k (gamma_k - 1) = 0, so a_k = 0.
- Hence T_0 = conv{q_1, .., q_4} is a tetrahedron. Its facet opposite q_i is conv{q_j : j != i}, which spans the plane
  {<x, n_i> = 1}: each q_j with j != i satisfies <q_j, n_i> = 1, and the three are affinely independent. So the facet
  planes of T_0 are {<x,u_i> = xi_i}, i = 1..4.

For 0 < t <= 1/max_i |q_i|, the tetrahedron T_t = t T_0 has its vertices in B and facet planes {<x,u_i> = t xi_i}. For
x in B, | |<x,u_i> - t xi_i| - |<x,u_i>| | <= t. So rho(T_t) <= rho_0(U) + t. Let t -> 0.

*Step 2 (general U).* For x in B, | |<x,u>| - |<x,u'>| | <= |u - u'|. So |rho_0(U) - rho_0(U')| <= max_i |u_i - u_i'|,
and rho_0 is continuous. Configurations in which every three u_i are linearly independent are dense, so Step 1 and
continuity give the inequality for all U.

*Step 3 (the zone statement).* If thm:tetra holds, then rho_0(U) >= s for all U. So there is x in B with
|<x,u_i>| >= s for all i. Then x != 0, and y = x/|x| in S^2 has |<y,u_i>| >= s/|x| >= s. QED

(Remark. The same construction, with T_0 translated before it is scaled, gives inf rho <= max_{x in B} min_i
|<x - p, u_i>| for every p in the open ball: any four planes through a common point p of the open ball are limits of
facet planes of tetrahedra in B. This is the stratum D0 of `../simplex_d3/NOTES.md`.)

## Lemma 2 (product maximiser; separation pi/8)

**Statement.** Let f_i(x) = <x,u_i> - m_i, i = 1..4, with |u_i| = 1 and m_i real, and let Phi(x) = prod_i |f_i(x)|.
Let x_0 be a maximiser of Phi on S^2. Then Phi(x_0) > 0. Moreover, every x in S^2 with angle(x, x_0) < pi/8 has
Phi(x) > 0. Equivalently, x_0 is at angular distance >= pi/8 from each circle H_i cap S^2.

In particular, if all m_i = 0, then |<x_0,u_i>| >= sin(pi/8) for i = 1..4. This proves Lemma 1's zone statement, given
the inequality (BS) below.

**Ingredient (BS), not proved here.** (Reference checked 2026-12-07 by web search: J. G. van der Corput and
G. Schaake, Ungleichungen fuer Polynome und trigonometrische Polynome, Compositio Math. 2 (1935), 321-361; the result is also
traced to Szego (1928) (exact 1928 reference not yet checked). It holds for REAL trigonometric polynomials; for complex ones it is false.)
**Prior work.** The central case (all m_i = 0) is known, with a proof by the same product maximiser: Y. Zhao, Exploring a
planet, revisited, arXiv:2110.04376 (Amer. Math. Monthly 129 (2022), 678-680, as cited in paper1), simplifying
O. Ortega-Moreno, An optimal plank theorem, PAMS 149 (2021). Both conclude by an elementary zero count of
f(theta) - cos(n theta) instead of (BS). What is new here is only the off-centre separation statement (m_i arbitrary).
**Statement of (BS).** If T is a real trigonometric polynomial of degree at most n and M = max_theta |T(theta)|, then
T'(theta)^2 + n^2 T(theta)^2 <= n^2 M^2 for all theta.

**Proof.**
- *Phi(x_0) > 0.* Each zero set {f_i = 0} cap S^2 is a circle, a point or empty, so it has empty interior in S^2.
  The union of the four has empty interior too (a finite union of closed nowhere dense sets is nowhere dense). So Phi is
  not identically 0 on S^2. Phi is continuous and S^2 is compact, so M := Phi(x_0) = max Phi > 0.
- *The circle through x_0 and x.* Let x in S^2 with 0 < angle(x, x_0) = theta_1 < pi/8. Then x != +-x_0. Choose a unit
  y orthogonal to x_0 with x = cos(theta_1) x_0 + sin(theta_1) y, and put x(theta) = cos(theta) x_0 + sin(theta) y.
- *A trigonometric polynomial.* Put T(theta) = prod_i f_i(x(theta)). Each factor is
  <x_0,u_i> cos theta + <y,u_i> sin theta - m_i, of degree <= 1. So T has degree <= 4. Also |T(theta)| = Phi(x(theta))
  <= M, with equality at theta = 0. So max |T| = M.
- *The Lipschitz bound.* T is not constant ±M on any interval, since then |T| = M > 0 everywhere and there is nothing
  to prove. So T - M and T + M are nonzero trigonometric polynomials, and Z = {theta : |T(theta)| = M} is finite
  modulo 2 pi. Let g = arcsin(T/M), which is continuous. Off Z, g is differentiable and
  |g'| = |T'|/sqrt(M^2 - T^2) <= 4 by (BS) with n = 4. By the mean value theorem on the intervals between points of Z,
  and continuity, g is 4-Lipschitz.
- *Conclusion.* |g(0)| = pi/2, so |g(theta)| >= pi/2 - 4|theta| > 0 for |theta| < pi/8. Hence T(theta_1) != 0, that is
  Phi(x) > 0.
- *Central planes.* For m_i = 0 the circle H_i cap S^2 is the great circle u_i^perp. The angular distance from x_0 to it
  is arcsin|<x_0,u_i>|, which is >= pi/8. QED

**Remark (why this does not prove thm:tetra).** For an off-centre plane the separation pi/8 is not enough. Orient
m_i = m >= 0 and let theta = arccos m, the angular radius of the small cap {<x,u_i> >= m}. A point of S^2 at angular
distance >= pi/8 from the circle H_i cap S^2 has polar angle <= theta - pi/8 (inside the cap) or >= theta + pi/8
(outside). By the product-to-sum formula cos a - cos b = 2 sin((a+b)/2) sin((b-a)/2), the distance to H_i is then at least
  inside:  cos(theta - pi/8) - cos(theta) = 2 sin(pi/16) sin(theta - pi/16) = sqrt(1-m^2) s - m (1 - c),
  outside: cos(theta) - cos(theta + pi/8) = 2 sin(pi/16) sin(theta + pi/16) = sqrt(1-m^2) s + m (1 - c),
with c = cos(pi/8) (outside bound valid while theta + pi/8 <= pi). The closed forms in m were checked symbolically
(sympy, exact). The inside bound is < s for every m > 0 (sqrt(1-m^2) < 1 and c < 1). The outside bound is >= s exactly
when m <= s (it is >= s iff theta + pi/16 lies in [7pi/16, 9pi/16]). At m = 3/5: inside = 0.2605, outside = 0.3518
(floating point); both are < s, which is exact: s - outside = s/5 - 3(1-c)/5 > 0 because s > 19/50 and c > 23/25
(Fraction check of the squared bounds) give 3(1-c) < 6/25 < 19/50 < s. So a proof along these lines must use the
vertex condition (F), and the product structure, not only the zero sets. NOTES.md, Section 4, records the numerical
evidence (and an explicit failure: x_0 inside a small cap of a near-tangent pencil).
