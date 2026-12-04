# Matrix tilt: replacing the scalar tilt budget by M = sum_F u_F u_F^T (exploration, 2026-12-04)

Source of the idea: an external review. Paper: `paper1/main_short.tex`, Section "Bang's sign argument and the tilt
budget" (lem:bang, lem:tilt), lem:pole, lem:heights, prop:alld, prop:nearcentral / cor:barrier.
Nothing here is used in the paper. Status labels: PROVED (unrefereed), HEURISTIC, CONJECTURE, EVIDENCE.
All numerics are FLOATING POINT, and nothing here is a certificate.

Notation: eps = rho(P); u_F, m_F = unit normal and offset of H(F) for an independent d-subset F; M = sum_F u_F u_F^T
(trace = number of independent F); G = Gram matrix (u_F . u_G); h(v) = sum_F |<u_F, v>| (support function of the
zonotope Z = sum_F [-u_F, u_F]); R(Z) = max_v h(v) = max_xi |sum_F xi_F u_F| (circumradius of Z).

## Bottom line

The matrix M brings nothing beyond the scalar tilt budget, for three reasons.

1. Bang's sign argument controls exactly one number, R(Z), and gives rho >= 1/R(Z). Any statement about the
   spectrum of M (or about G) is a relaxation of this (R(Z)^2 <= SDP(G) <= K lambda_1(M)). Several eigenvalues do
   not enter: the sign argument only sees max_xi xi^T G xi (Statement 1).
2. Information about the normals alone cannot beat Bang's 1/K at all: flattened configurations have nearly parallel
   normals, and slabs with those normals can cover the ball at half-width 1/K + o(1) (Statement 2). The rank-one
   regime is ruled out only through the offsets, which is what lem:heights + lem:pole do.
3. Near Bang's bound, "M is nearly rank one" is the tilt budget squared: the matrix tail is sum sin^2 psi <=
   K - 1/(K eps^2), which differs from the paper's 2(K - 1/eps) by the factor (1 + 1/(K eps))/2. This moves the
   optimised constant of prop:alld from 1/523.9 to 1/523.7 (Statement 3).

The most useful finding is a different one, from the numerics (Statement 4). The best known configurations (the
square, the equilateral triangle, regular pencils, and in the limit the moment-curve simplices) satisfy
rho * R(Z) = 1 exactly. So for them Bang's sign argument with the true normals is sharp, and the tilt budget is an
equality. The gap between 1/K and the truth is entirely the tilt K - R(Z). For these configurations the loss in
the paper's lower bounds is not in Bang or in lem:tilt; it is in turning the tilt into geometry (heights, pole). M
is the same, (K/2) I, for all the planar extremal candidates (square, pencils, regular polygons), so it cannot tell
them apart.

## Statements

### 1. Bang = zonotope radius; spectral bounds are relaxations. PROVED (refereed 2026-12-04: accept with fixes, applied), elementary.
(a) In lem:bang the point x_xi = eps' sum_i xi_i u_i satisfies |x_xi|^2 = eps'^2 xi^T G xi, and the proof yields
exactly eps * R(Z) >= 1 with R(Z)^2 = max_{xi in {+-1}^k} xi^T G xi = (max_v h(v))^2.
(b) R(Z)^2 <= SDP(G) := max{tr(G X): X psd, X_ii = 1} = min{sum_i y_i : sum_i u_i u_i^T / y_i <= I}
(semidefinite duality, strong as X = I is strictly feasible (Slater); dual feasibility forces y_i >= 1 > 0;
Diag(y) >= U^T U is equivalent to U Diag(1/y) U^T <= I), and y_i = lambda_1(M) is dual
feasible, so R(Z)^2 <= k lambda_1(M). This is the Cauchy-Schwarz bound eps >= 1/sqrt(k lambda_1).
(c) For d = 2 and k even, given only the spectrum, (b) is the best bound (referee fix: not for odd k, e.g. k = 3 with
3/2 < lambda_1 < 3 gives R < sqrt(3 lambda_1) strictly, FLOATING POINT search; for d >= 3 a construction
u_i = (c, s w_i) with the w_i in +- pairs should work but is not written out, TODO verify ref for frame existence).
Example: k/2 normals (c, s) and k/2 normals (c, -s) with c >= s. Then lambda_1 = k c^2 and R = k c = sqrt(k lambda_1).
These normal lists are abstract (not the spanned-line normals of a point set). Any "several eigenvalues" improvement would
need non-spectral information, and the exact non-spectral quantity is R(Z) itself.
(d) d = 2, in Fourier form. Write theta_F for the normal angle and z_m = (1/K) sum_F e^{2 i m theta_F}. Then
lambda_{1,2}(M) = K (1 +- |z_1|)/2. From |cos x| = 2/pi + (4/pi) sum_{m>=1} (-1)^{m+1} cos(2mx)/(4m^2-1),
    K rho >= K / R(Z) >= [ 2/pi + (4/pi) sum_{m>=1} |z_m| / (4m^2 - 1) ]^{-1}.
So the spectrum of M sees only the first harmonic z_1. Isotropic M (z_1 = 0) still allows R/K up to 1/sqrt2
(normals at 0 and pi/2 only). Corollary: if the directions of the spanned lines of P_i (the multiset over all K pairs) equidistribute mod pi
(z_m -> 0 for each fixed m; dominated convergence, as |z_m| <= 1), then liminf K_i rho(P_i) >= pi/2, which is
Conjecture conj:asymp's constant. In d >= 3 (referee fix: the Fourier argument does not carry over; proof): by Bang, K rho >= 1 / max_v int |<u,v>| d mu_i
with mu_i = (1/K) sum_{F indep} delta_{+-u_F} (symmetrised; mass (K - A_dep)/K <= 1). The functions v -> |<u,v>| are
bounded and 1-Lipschitz on a compact set, so if mu_i -> mu weakly the maxima converge, and
liminf K rho >= 1 / max_v int |<u,v>| d mu(u) (with 1/0 = infinity; mu may have mass < 1, which only helps). This is pi/2 for mu uniform on a great circle, and
sqrt(pi) Gamma((d+1)/2)/Gamma(d/2) (= 2 for d = 3) for mu uniform on the sphere. This is the tilt budget
restated: a counterexample to conj:asymp needs normals more concentrated than "uniform on a great circle" in
the sense max_v (1/K) sum_{F indep} |cos psi_F| > 2/pi (for each single P with K rho < pi/2).

### 2. No-go for normals-only bounds. PROVED (unrefereed), elementary.
For a multiset U of unit normals, let eps*(U) be the least half-width at which slabs with these normals (offsets
free) can cover B^d. For n > d, let P_s be a fixed set of n points in general position in {x_d = 0} cap B^d,
lifted by s * (generic heights). All d-subsets are independent and all u_F -> e_d as s -> 0. Put
m_i = -1 + (2i-1)/K and note |<x, u_i> - <x, e_d>| <= |u_i - e_d| on B^d. The slabs of half-width
1/K + max_i |u_i - e_d| around {<x,u_i> = m_i} contain the parallel slabs {|x_d - m_i| <= 1/K} cap B^d, which
cover. So eps*(U_{P_s}) -> 1/K. Hence any lower bound rho(P) >= F(U_P) derived from the covering property of
slabs with the given normals (F <= eps*) gives at most lambda_d(n) >= 1/K + o(1). Every gain over Bang must use
the offsets m_F (incidences): flattened P are excluded only because their hyperplanes all pass near the
flattening hyperplane, so rho(P_s) -> 1.
Side remark, EVIDENCE: for fixed normals Bang's sign bound is not sharp in general. For two lines with normals
at angle beta, multistart local search gives eps* = min(cos(beta/2), (1+sin(beta/2))/2) for beta <= 60 deg, with
a third arrangement below both at beta = 80 deg. So eps* R > 1 for 0 < beta < 90 deg (1.30 at 60 deg). For two
pairs of parallel normals at +-alpha, the result is eps* = (1 + sin alpha)/4 (two contiguous bands) for
alpha <= 30 deg, against 1/R = 1/(4 cos alpha). For three random normals, eps* R is in [1.09, 1.33]. The normals of
the square, the K = 4 pencil and {e1, e1, e2} give eps* R = 1 (`fixed_normals.py`, `log_fixed_normals.txt`; local
search, so the eps* values are upper bounds, and the run was stopped before the random k = 4, 5 cases). Covering
therefore constrains the normals beyond Bang. By Statement 2 this cannot help lambda_d(n) without offsets.

### 3. Near Bang's bound the matrix version is the scalar budget. PROVED (unrefereed) + FLOATING POINT.
With Bang's v (lem:tilt) and k = K - A_dep, sum_{F indep} cos psi_F >= 1/eps. Given only this,
max sum_{F indep} sin^2 psi_F = k - 1/(k eps^2) (attained by equal cosines), so
    lambda_2(M) + ... + lambda_d(M) <= sum_F sin^2 psi_F + A_dep <= K - 1/(K eps^2)  ( <= 2(K - 1/eps) ).
The steep count in lem:pole, #{psi_F with cos < c0} <= (K - 1/eps)/(1 - c0), is already the optimal consequence of
the same information. The scalar form is better there by the factor (1+c0)/(1+1/(K eps)) < 1. Plugging the
refinement into lem:heights gives Q_P <= 2n(1 - 1/(K eps)^2) instead of 4n eta/(1+eta). In the proof of prop:alld
this raises the floating-point optimum of eta from 1/523.9 to 1/523.7 (`heights_constant.py`; 1/523.9 reproduces
the paper's "about 1/524"). Negligible. A dichotomy on lambda_1(M)/K instead of on K eps ("either M is far from
rank one, so K eps >= (lambda_1/K)^{-1/2}, or heights concentrate along the top eigenvector and lem:pole applies")
works with the top eigenvector in place of v. To first order it gives the same constant.
The same holds for the "great circle" structure (normals of hyperplanes through a common (d-1)-subset G lie on
the great circle orthogonal to the direction space of aff G). It gives lambda_1(M)/K <= max_v mean_G |Pi_G v|^2,
with Pi_G the projection onto that 2-plane. For d = 3 this says again that the edge directions, and hence the
heights, concentrate (it reproduces lem:heights up to constants). For d = 2 it is empty.

### 4. Extremal configurations are Bang-tight. PROVED for the first three items (exact), FLOATING POINT otherwise.
rho * R(Z) = 1 exactly for:
- the regular central pencil of K hyperplanes: eps = sin(pi/(2K)), and Z is a regular 2K-gon with edge 2 and
  circumradius 1/sin(pi/(2K)) (sum_{j<K} sin((2j+1)x) = sin^2(Kx)/sin x at x = pi/(2K));
- the inscribed equilateral triangle: R = 2, rho = 1/2;
- the square of rem:square: R = |2e_1 + 2e_2 + (e_1+e_2)/sqrt2 + (e_1-e_2)/sqrt2| = sqrt(10 + 4 sqrt2) = 1/h;
- parallel equally spaced slabs (R = K);
- in the limit: moment-curve triangles and tetrahedra (cor:simplex), and additive clusters with N = K
  (n = 4, N = 6); here rho R = 1 + O(s).
For these, lem:tilt with the optimal v is an equality, sum kappa = K - 1/eps. Not Bang-tight: the tiny boundary
triangle of rem:boundary (rho R = 1.366, normals in a 60-degree sector), additive clusters with N < K (1.17 for
n = 5 up to 1.37 for n = 7), the best scaled regular polygons n = 5..10 (1.06-1.22), the inscribed regular
tetrahedron (1.54). M is (K/2) I for the square, the pencils and all the regular polygons, and is (K/2) diag(1,1,0)
for the moment-curve tetrahedra. Table: `log_configs.txt`.
EVIDENCE (`small_n_bang.py`; weak local search, 40 starts for n = 4 and 30 for n = 5, which did not even find the
square): across local optima, K rho and rho R are strongly correlated (corr 0.986 for n = 4 and 0.984 for
n = 5). R/K stays near 0.65-0.71 and lambda_1/K in [0.50, 0.60], so the quality of a local optimum is mostly its
Bang inefficiency rho R, not the spread of its normals.

### 5. A matrix identity for spanned hyperplanes (Q2). PROVED (refereed 2026-12-04: accept; identities checked in exact arithmetic for d = 2, 3, 4): Cauchy-Binet.
Let A be the n x (d+1) matrix with rows (1, p^T), X = A^T A, and for a d-subset F let c_F in R^{d+1} be the vector of
maximal minors of A_F with alternating signs (-1)^j (the generalised cross product; without the signs the identities fail). Then c_F = |N_F| (-m_F, u_F) up to sign, where |N_F| = (d-1)! vol_{d-1}(conv F) (0 for
dependent F), and by Cauchy-Binet sum_F c_F c_F^T = adj(X). If the centroid of P is 0 and S = sum_p p p^T, then
with w_F = |N_F|^2:
    sum_F w_F u_F u_F^T = n adj(S),    sum_F w_F m_F u_F = 0,    sum_F w_F m_F^2 = det S.
For d = 2 (centroid 0): sum_{p<q} |p-q|^2 u_pq u_pq^T = n J S J^T (the rotated scatter matrix). The unweighted M has no such
identity, but in d = 2 lambda_{1,2}(M) = K/2 +- |sum_{p<q} ((q-p)/|q-p|)^2|/2 (complex numbers).
Consequences: (i) sum_F w_F sin^2 psi_F = n (tr adj S - v^T adj S v), a weighted, exact form of lem:heights;
(ii) the volume-weighted mean square distance of the spanned hyperplanes from the centroid is
det S / (n tr adj S) = (1/n)(sum_i 1/sigma_i)^{-1} <= (smallest principal variance of P), where sigma_i are the
eigenvalues of S (if rank S = d - 1 the value is 0; if rank S <= d - 2 all w_F vanish and the ratio is 0/0). So if the point cloud is
thin in some direction, its heavy hyperplanes pass near its centroid. Checked numerically (`identity_check.py`,
relative error 1e-15). HEURISTIC: the weights w_F (volumes, which are tiny in cluster constructions) prevent
transferring this to the counts used by prop:nearcentral, so it does not reach the barrier.

## Answers to the three questions

1. Covering gives eps * R(Z) >= 1 and nothing else through Bang's argument. Spectral consequences are relaxations
   of this (Statement 1). The covering condition does constrain the normals beyond Bang (Statement 2, side
   remark), but no normals-only constraint can improve lambda_d(n) >= 1/K (Statement 2).
2. Spanned structure: exact identities hold for the volume-weighted tensor (Statement 5). The great-circle
   structure and the d = 2 double-angle formula reproduce lem:heights up to constants (Statement 3).
3. Near Bang: yes, M is near rank one, but this is lem:tilt + Cauchy-Schwarz and gains about 0.04% in the constant
   (Statement 3). Pencil regime: M is close to (K/2) * (projection on a 2-plane), but that is already true for
   isotropic planar configurations that are not pencils (the square), so it carries no pencil information. The
   barrier and rem:pencil-stability use positions (offsets), not normals. No improved bound for moderate n came out
   of this.

## Suggested next steps (none started)

- The productive formulation is K rho = (rho R) * (K/R): the "spread" factor K/R(Z) (Bang, normals only) times
  the "Bang inefficiency" rho R(Z) >= 1 (offsets). The extremal small configurations have rho R = 1. Proofs
  should aim at an inequality coupling the two, such as "if R(Z)/K >= a then rho R(Z) >= g(a)", with g from the
  offsets (heights/pole for a near 1; the long version's Theorem A test measures in between). For d = 2, n = 4 a
  target is a computer-assisted bound on max R(Z_P) over P with K rho(P) <= 1.5 (exact arithmetic needed for a
  certificate).
- An exact study of the equality case rho R(Z) = 1 for spanned configurations. At equality the farthest point is
  Bang's point x_xi/|x_xi|. Which P are Bang-tight? The square and the pencil limits are. Is the n = 4 optimum
  necessarily Bang-tight?
- Statement 1(d) (equidistributed directions give pi/2) might be worth a sentence in the paper, as a reading of
  lem:tilt: a counterexample to conj:asymp needs spanned normals that are more concentrated than a uniform great
  circle.

## Files
- `common.py`: rho for arbitrary hyperplanes in B^d (candidate enumeration incl. degenerate/parallel cases;
  self-test vs sampling and local optimisation), R(Z), spectrum of M, spanned hyperplanes.
- `configs.py` -> `log_configs.txt`: table for known configurations (d = 2, 3).
- `fixed_normals.py` -> `log_fixed_normals.txt`: eps*(U) for fixed normals vs 1/R(Z) (local search).
- `heights_constant.py` -> `log_heights_constant.txt`: effect of Statement 3 on prop:alld's constant.
- `identity_check.py` -> `log_identity.txt`: Statement 5.
- `small_n_bang.py` -> `log_small_n4.txt`, `log_small_n5.txt`: local optima for n = 4, 5 (imports the planar rho
  from `../d2_small_n/rho2.py`, read-only).
