# An analytic lower bound for lambda_3(4) (2026-12-03; refereed twice: FIXABLE, then CORRECT after fixes; cosmetic fixes applied)

Previous best lower bound: (1 + 1/800)/4 = 0.2503 (Main Theorem (b) at the time; since 2026-12-03 the paper's ball
argument gives (1 + 1/600)/4 = 0.2504). Conjecture: sin(pi/8) = 0.3827.

## Setting
- B = closed unit ball of R^3.
- T: a tetrahedron (four affinely independent points of B). Its facet planes are H_i = {x : <x,u_i> = m_i},
  i = 1..4, with |u_i| = 1.
- rho(T) = max_{x in B} min_i dist(x, H_i). Here dist(x, H_i) = |<x,u_i> - m_i|.
- lambda_3(4) = inf of rho(P) over 4-point sets P in B, where rho(P) is defined as above with the planes spanned by P
  (affine hulls of three affinely independent points of P), and min over an empty set is +infinity (paper's
  convention).
- A 4-point set that is not affinely independent spans at most one plane H. If it spans none, rho = +infinity. If it
  spans one plane H = {<x,u> = m}, then rho = max_{x in B} |<x,u> - m| = 1 + |m| >= 1. Hence
  lambda_3(4) >= min(1, inf_T rho(T)), and it suffices to bound rho(T) for tetrahedra.
- The closed eps-slab around H_i is {x : |<x,u_i> - m_i| <= eps} (half-width eps).
- Bang's lemma (paper, lem:bang): if the closed eps-slabs around planes H_i (unit normals u_i) cover B, then
  eps * max_{|v|=1} sum_i |<u_i, v>| >= 1.

## Proposition
rho(T) >= 27/100 for every tetrahedron T with vertices in B. Hence lambda_3(4) >= 0.27.

## Proof
**Setup.** Let eps = rho(T). Then eps > 0 (finitely many planes do not cover B), and the closed eps-slabs around
H_1..H_4 cover B. Suppose eps < 27/100; we derive a contradiction.

**Step 0 (Bang).**
- Bang's lemma gives a unit v with sum_i |<u_i,v>| >= 1/eps > 100/27.
- Replacing (u_i, m_i) by (-u_i, -m_i) where needed (this does not change H_i), we may assume
  c_i := <u_i, v> >= 0.
- Put delta_i = 1 - c_i in [0, 1]. Then sum_i delta_i < 4 - 100/27 = 8/27 =: K.
- In particular every delta_i < K, so c_i > 19/27 > 0.

**Step 1 (coordinates).**
- Put z_i = m_i / c_i and g_i = (u_i - c_i v)/c_i. Then g_i is orthogonal to v and
  |g_i| = t_i := sqrt(1 - c_i^2)/c_i = f(delta_i), where f(d) = sqrt(d(2-d))/(1-d).
- Write x = y + z v with y orthogonal to v. Then <x,u_i> - m_i = c_i (z - z_i + <y, g_i>), since
  <y, u_i> = <y, u_i - c_i v> = c_i <y, g_i>.

**Step 2 (edges).**
- Let i != j. The planes H_i and H_j share an edge of T, so they contain a common vertex w in B.
- Write w = y + z v with y orthogonal to v; then |y| <= |w| <= 1.
- By Step 1, z - z_i + <y,g_i> = 0 = z - z_j + <y,g_j>. Hence
  |z_i - z_j| = |<y, g_i - g_j>| <= |y| (t_i + t_j) <= t_i + t_j.

**Step 3 (the poles +-v).**
- Taking y = 0 and z = +-1 in Step 1 gives dist(+-v, H_i) = c_i |1 -+ z_i|.
- Since +-v lie in B, eps >= min_i c_i |1 - z_i| >= min_i c_i (1 - z_i) and eps >= min_i c_i (1 + z_i).
- Choose a with c_a(1 - z_a) = min_i c_i(1 - z_i), and b with c_b(1 + z_b) = min_i c_i(1 + z_i).
- If a = b: eps >= max(c_a(1-z_a), c_a(1+z_a)) >= c_a > 19/27 > 27/100. This is a contradiction.
- If a != b: max(X, Y) >= (c_b X + c_a Y)/(c_a + c_b) for c_a, c_b > 0, and
  c_b c_a (1 - z_a) + c_a c_b (1 + z_b) = c_a c_b (2 - (z_a - z_b)). With Step 2 this gives
    eps >= Phi(delta_a, delta_b) := c_a c_b (2 - f(delta_a) - f(delta_b)) / (c_a + c_b),
  where c = 1 - delta. Here delta_a, delta_b >= 0 and delta_a + delta_b < K.

**Step 4 (Phi > 0.28 whenever d_1, d_2 >= 0 and d_1 + d_2 < K).**
- *f is nondecreasing on [0, 1):* sqrt(d(2-d)) >= 0 is nondecreasing there and 1/(1-d) > 0 is increasing.
- *Comparison:* let 0 <= e_k <= E_k < 1 (k = 1, 2) with 2 - f(E_1) - f(E_2) > 0. Then Phi(e) >= Phi(E). Indeed:
  - c_1 c_2/(c_1 + c_2) = 1/(1/c_1 + 1/c_2) is increasing in each c_k, hence decreasing in each d_k, so its value
    at e is >= its value at E, which is > 0;
  - 2 - f(e_1) - f(e_2) >= 2 - f(E_1) - f(E_2) > 0, as f is nondecreasing;
  - the product of the two bounds gives Phi(e) >= Phi(E).
- *Covering by four corners:* Phi is symmetric, so take d_1 >= d_2. Then d_2 < K/2 = 4/27, so d_2 lies in
  [(3-k)/27, (4-k)/27] for some k in {0, 1, 2, 3}.
  - For that k: d_2 <= (4-k)/27 and d_1 < K - d_2 <= 8/27 - (3-k)/27 = (5+k)/27.
  - So (d_1, d_2) <= E^(k) := ((5+k)/27, (4-k)/27) componentwise. (The corners themselves have
    d_1 + d_2 = 9/27 > K; only the comparison above is used there, not the constraint d_1 + d_2 < K.)
- *Corner values:* with d = j/27 we have c = (27-j)/27 and f(d) = sqrt(j(54-j))/(27-j).

  | (j_1, j_2) | c_1, c_2      | f_1, f_2                                    | 2 - f_1 - f_2 | Phi    |
  |------------|---------------|---------------------------------------------|---------------|--------|
  | (5, 4)     | 22/27, 23/27  | sqrt(245)/22, sqrt(200)/23 = 0.7115, 0.6149 | 0.674         | 0.2805 |
  | (6, 3)     | 21/27, 24/27  | sqrt(288)/21, sqrt(153)/24 = 0.8081, 0.5154 | 0.676         | 0.2806 |
  | (7, 2)     | 20/27, 25/27  | sqrt(329)/20, sqrt(104)/25 = 0.9069, 0.4079 | 0.685         | 0.2819 |
  | (8, 1)     | 19/27, 26/27  | sqrt(368)/19, sqrt(53)/26  = 1.0097, 0.2800 | 0.710         | 0.2888 |

  - Every 2 - f_1 - f_2 is > 0, so the comparison applies at each corner. Every Phi is > 0.28 > 27/100.
  - Table values are truncated, not rounded.
  - Hand check: the upper bounds sqrt(245) <= 15.66, sqrt(200) <= 14.15, sqrt(288) <= 16.98, sqrt(153) <= 12.37,
    sqrt(329) <= 18.14, sqrt(104) <= 10.20, sqrt(368) <= 19.19, sqrt(53) <= 7.29 (each by squaring) give, in exact
    arithmetic, Phi >= 0.28026, 0.28042, 0.28189, 0.28851 at the four corners, all > 0.28.
- So eps >= Phi(delta_a, delta_b) >= Phi(E^(k)) > 27/100, a contradiction. []

## Remarks
- Only Bang's lemma and the fact that two facet planes share an edge inside B are used. The four corner values are
  hand-checkable (floating-point values in the table were computed in Python).
- The method's own limit is 0.2732 (min over c of max(1/sum c, pole bound); `analytic_bound.py BPE`). Adding the whole
  axis as witness gives 0.2735 (BAE). Adding also the spherical-segment bound of prop:nearcentral (GKP) gives 0.2799
  (BSAE). These are FLOATING POINT optimisations of the relaxation, not bounds proved here.
- The relaxation's worst cases are far from real tetrahedra. Two facets are tilted 35-45 degrees and their edge meets
  the sphere near the equator, where off-axis points of B are far from all planes. A substantially better analytic
  bound needs witnesses off the axis.
- Bang's bound alone is exactly sin(pi/8) on the extremal pencil, since 2 sqrt2 cos(pi/8) sin(pi/8) = 1. So Bang is sharp
  at the extremum and loses only when the facet normals bunch around +-v. Numerically (`bang_tradeoff.py`, FLOATING
  POINT, crude), simplices with Bang's bound <= 0.36 have rho >= 0.435.
