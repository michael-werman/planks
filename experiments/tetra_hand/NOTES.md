# Toward a computer-free proof of lambda_3(4) = sin(pi/8): what was tried (2026-12-07)

Everything numerical here is FLOATING POINT (numpy/scipy) unless marked "exact". Nothing here is used in any proof of
the paper. The hand lemmas are in `proof.md` and are NOT REFEREED. This folder changes nothing in `paper1/` or `certificates/`,
and nothing was committed. s = sin(pi/8) = 0.3826834.

## 0. Summary

- **Status: no hand proof; the computer part is not reduced.** No candidate replaces the 13.5M-box search.
- **The certificate's work is spread over the bulk of D, not concentrated near the pencil.** In a replay of 384 of
  the certificate's 4096 work items (Section 6), the WIT leaves have large margins: at the leaf centres rho - s has
  median 0.208 and 1% quantile 0.039 (no sampled centre below 0.025), and the half-widths are 2^-3 to 2^-5. Leaves near
  the extremal pencil are a negligible fraction. So a hand treatment of the pencil region would not shrink the search noticeably. A drastic
  reduction needs a uniform argument for the bulk, where there is a lot of slack.
- **Any hand proof contains the four-equal-zone theorem (proved, `proof.md` Lemma 1).** Any four central planes are
  limits of facet planes of tetrahedra in B. So thm:tetra implies that four zones of angular width pi/4 do not cover
  S^2. Bang's lemma and the GKP spherical-segment bound (prop:nearcentral) are both sharp exactly at the central pencil.
  Both ignore the vertex condition (F). The off-centre part of the problem needs (F).
- **The central case has a one-paragraph proof by a product witness (proved modulo the Bernstein-Szego inequality,
  `proof.md` Lemma 2).** The maximiser x_0 of prod_i |<x,u_i> - m_i| on S^2 is at angular distance >= pi/8 from every
  plane, for any four planes.
  - For tetrahedra, x_0 was a witness (distance >= s from all four facet planes) in every random sample: 1400 samples
    in 7 families and 1500 needles near the extremal limit.
  - **It is not a witness in general.** It fails near tangent pencils (flat tetrahedra at a boundary point). An
    explicit configuration has rho = 0.554 but prod witness 0.350 (Section 4).
- **Simple witness rules (idea (a)): none works alone, and no proof-ready combination was found (Section 2).**
  - Vertex antipodes, Bang poles, the 16 sign-sum points sum xi_i u_i / |.|, the six great circles perpendicular to the
    edges ("edge circles") and Bang's bound 1/beta each fail somewhere.
  - Edge circles are exact (equal to rho) whenever the maximiser has at most two active planes ("lens" type). This
    holds near the pencil.
  - The union of five rules was >= 0.4247 in every adversarial run (away from the pencil). But a union of rules is not a
    proof without a hand-checkable partition, and none was found.
- **Equilibrium / barycentric view (idea (b)).** dist(x, H_l) = |lambda_l(x)| h_l, with lambda the barycentric
  coordinates and h_l the heights. This is equivalent to sum A_i u_i = 0 together with the volume identity. It is a clean
  reformulation, but no new inequality came out of it.
- **Off-axis witnesses from Bang's direction (idea (c)).** The Bang poles +-v work at the pencil (v is then a midpoint)
  and at 80-97% of random samples. They fail adversarially. Bang's bound itself holds at only 5-9% of the certificate's
  WIT leaf centres.
- **Caps / Helly (idea (d)).** The relevant earlier work (`../simplex_d3/NOTES.md`, Helly reduction and face-selection
  rules) already shows that no simple face rule works. The new point is that the product maximiser is a canonical,
  label-free choice. It is the right one in the central case and fails off-centre.

## 1. Tools (FLOATING POINT)
- `tools.py`: rho over the sphere/ball by KKT enumeration (the algorithm of `../simplex_d3/rho_fast.py`, copied);
  Bang's beta = max_xi |sum xi_i u_i|; `circle_value` (exact candidate enumeration of the max over one great circle);
  a wrapper for the (G2') slack of Lemma G (`../simplex_d3/g2fast.py`, imported read-only).
  `selftest.py`: rho, sphere version >= dense sampling, circle value >= sampling, rho >= 1/beta on 300 random cases, and
  the pencil gives exactly s for rho, the circle and 1/beta.
- `families.py`: seven random families (ball, sphere, needle through 0, needle off-centre, small cluster, flat,
  boundary cluster). `rules.py`: the witness rules. `explore1.py`: the map over families. `adv1.py`, `adv2.py`: adversarial
  differential evolution (12 vertex coordinates clipped to B) against a rule or a union of rules. `adv3.py`: the same
  restricted to needles. `prodrule.py`, `adv4.py`, `adv5.py`, `pw_needle.py`: the product witness. `pencil2d.py`: line pencils.
  `leafmap.py`, `analyze_leaves.py`: replay and statistics of the certificate's tree.
  `adv3.py` and `adv5.py` were written but NOT RUN; no result here depends on them.

## 2. Idea (a): simple witness rules

Rules: each value is the min distance to the four facet planes at explicit points, so it is a lower bound for
rho. The exception is 'bang' = 1/beta, which is Bang's lemma (lem:bang), also a lower bound for rho.
- anti: the best vertex antipode -p/|p|.
- poles: +-v, with v the Bang direction.
- bpts: the 16 sign-sum points sum xi_i u_i / |sum xi_i u_i|.
- cedge / cpair: the best point on the six great circles span(u_i, u_j). These are the circles perpendicular to the
  edge H_i cap H_j.
- csvd: the circle perpendicular to the least singular vector of the normal matrix.
- cbv: 36 great circles through v.

**Random families** (`python3 explore1.py 400 1`, 19 s; 400 tetrahedra per family). Fraction with rule >= s:

| family | min rho | bang | poles | anti | csvd | cedge | cbv |
|---|---|---|---|---|---|---|---|
| ball | 0.595 | 2.5% | 92.2% | 51.2% | 100% | 100% | 100% |
| sphere | 0.483 | 3.5% | 79.2% | 54.2% | 100% | 100% | 100% |
| needle (through 0) | 0.487 | 0.2% | 97.2% | 9.2% | 100% | 100% | 100% |
| needle off-centre | 0.550 | 0.5% | 92.2% | 46.5% | 100% | 100% | 100% |
| small cluster | 0.597 | 3.0% | 87.8% | 54.8% | 100% | 100% | 100% |
| flat | 0.591 | 0.2% | 98.2% | 86.8% | 100% | 100% | 100% |
| boundary cluster | 0.717 | 0.0% | 97.0% | 95.2% | 100% | 100% | 100% |

Random samples are far from the hard region (min rho 0.48), so this table only shows which rules are plausible.

**Structure of the maximiser (exact reasoning, KKT).** At a maximiser x* of min_i |<x,u_i> - m_i| on S^2, either
at most two planes are active, or three are. If two planes i, j are active (a "lens"), x* lies in span(u_i, u_j),
which is the great circle perpendicular to the edge H_i cap H_j. Then cedge = rho. The second case is a "triangle". At
the pencil the maximisers are lens points (two active planes), so cedge = rho near the pencil. In the random samples
cedge was equal to rho in most cases (min(rho - cedge) = -4e-16).

**Adversarial** (differential evolution over the 12 vertex coordinates, popsize 15, maxiter 300, then Nelder-Mead; 8
seeds; logs `log_adv1_*.txt`, `log_adv2_all5.txt`):
- cedge alone FAILS: 0.1377 (rho 0.639), 0.307 (rho 0.716) and 0.347 (rho 0.677). In these "triangle" maxima, three
  planes are active, there is a small near-central base and one vertex is on the sphere.
- max(bang, cedge) FAILS: 0.3520 (rho 0.696; two vertices nearly coincide) and 0.3717 (rho 0.670).
- max(bang, poles, bpts, cedge, anti): the minimum over 8 seeds was 0.4247 (rho 0.560). There is no failure, but
  differential evolution never reaches the thin pencil region.
- Not used as a proof: a union of rules proves nothing unless one has a hand-checkable partition of the configurations
  into regions where each rule provably works. None was found.

**Rules at the certificate's own WIT leaves** (`leaf_rules.py leaves384.npz 3000`, `log_leaf_rules.txt`; centres of
3000 random WIT leaves of the replay in Section 6). Fraction of leaf centres where the rule is >= s:

| max|m| | leaves | bang | poles | bpts | cpair | far poles | prod |
|---|---|---|---|---|---|---|---|
| [0, 0.3) | 282 | 0.089 | 0.851 | 0.996 | 1.000 | 0.248 | 1.000 |
| [0.3, 0.6) | 1569 | 0.047 | 0.521 | 0.969 | 1.000 | 0.431 | 0.888 |
| [0.6, 1] | 1149 | 0.066 | 0.346 | 0.970 | 1.000 | 0.559 | 0.882 |

The six edge circles alone hold at every sampled leaf centre. So in the bulk of D the best witness is almost always
a lens point, a one-dimensional problem on one of six explicit circles. The adversarial failures above show that this
is not universal: triangle-type maxima with cedge < s exist, with rho >= 0.64 there.

## 3. The central limit, Bang and GKP (ideas (c), (d)); proof.md Lemma 1

- **Lemma 1 (proved, `proof.md`).** For any unit u_1..u_4 there are tetrahedra T_t in B with
  rho(T_t) <= rho_0(U) + t, where rho_0(U) = max_B min_i |<x,u_i>|. The construction:
  - the polar tetrahedron {<x, xi_i u_i> <= 1}, with signs from the linear dependency of the u_i;
  - scaled by t -> 0;
  - extended to non-generic U by continuity.
  So thm:tetra implies the equal-zone theorem for four zones on S^2. A hand proof must prove or cite that case. Paper I
  cites [JP], [OM], [Zhao]; Lemma 2 gives a proof given the Bernstein-Szego inequality.
- **Two global inequalities are sharp at the central pencil and blind to (F).**
  - Bang (lem:bang): rho >= 1/beta, beta = max_xi |sum xi_i u_i|; equality at the pencil (beta = 1/s).
  - GKP spherical segments (prop:nearcentral): covering of S^2 forces sum_i w_eps(|m_i|) >= pi. Since w_s(mu) >= w_s(0)
    = 2 arcsin s, with equality only at mu = 0, GKP gives rho >= s only when all m_i = 0. For small offsets it gives
    rho >= s - O(max m^2).
  - Neither uses that the planes are facet planes of a tetrahedron in B, so neither can finish the proof. Four planes
    with regular-tetrahedron normals at offset 2/3 have rho_sphere = 1/3 < s (`../simplex_d3/NOTES.md`); they violate
    (F). Bang still gives rho_ball >= 0.433 for them, so the ball version of that example is not a counterexample to
    "(F) not needed"; the ball constraint matters. Four parallel equally spaced planes (offsets +-1/4, +-3/4) give
    rho_ball = 1/4, so some form of (F) is needed for the ball too.
- **Where Bang holds.** Bang's bound is >= s at only 5-9% of the certificate's WIT leaf centres (Section 2 table) and at
  0-3.5% of random tetrahedra. It is not a large region.
- **Bang's poles (idea (c)).** At the pencil the Bang direction v is itself an optimal witness, a midpoint between
  consecutive normals at angle 67.5 deg. In random samples the poles +-v work 79-98% of the time; at the WIT leaf
  centres 35-85%, worse for large offsets. The circles through v (cbv, 36 per configuration) were 100% on random
  samples but were not tested adversarially. Off-axis points cos(theta) v + sin(theta) w on circles through v contain
  the pencil witness. No rule for choosing w was found that is not equivalent to solving the problem.

## 4. The product witness (proof.md Lemma 2; `prodrule.py`, `pw_needle.py`, `adv4.py`)

Rule: x_0 = argmax over S^2 of Phi(x) = prod_i |<x,u_i> - m_i|, computed by a Fibonacci grid plus Nelder-Mead from the
3 best grid points (FLOATING POINT; an approximate maximiser). The witness value is min_i |<x_0,u_i> - m_i|. It is
label-free and needs no choice of sign vector or edge.

- **Central planes (all m_i = 0).** Lemma 2 proves |<x_0,u_i>| >= s for every maximiser, given (BS). Numerically: on
  200 random central configurations the minimum was 0.4315. At the pencil x_0 is an optimal witness (value s).
- **Random tetrahedra** (7 families x 200): x_0 was a witness in 100% of cases; family minima 0.413-0.538.
- **Needles near the extremal limit** (`pw_needle.py`, 1500 samples): no failure; the ratio (pw - s)/(rho - s) was
  >= 0.337, so the witness keeps a fixed fraction of the true margin as the needle shrinks to the pencil.
- **Certificate WIT leaf centres** (Section 2 table): 100% for max|m| < 0.3, 88-89% for max|m| >= 0.3.
- **Counterexample (adversarial, `adv4.py free`; confirmed by 400k-point sampling of Phi).** Vertices
  ```
  [[0.99777315287, 0.011154017866, -5.0299144336e-04],
   [0.99010341550, 0.14033832579,   6.1719842185e-04],
   [0.99182202773, -0.12762833987, -2.6863476477e-04],
   [0.99789508182, -0.0099101502832, 2.4824535110e-04]]
  ```
  A flat tetrahedron near the boundary point e_1 (a near-tangent pencil). rho = 0.5536 but the product witness is 0.3501
  < s. The maximiser x_0 = (0.208, -0.018, -0.978) sits in the small cap cut off by plane 2 (m = -0.571). This is
  exactly the failure mode left open by the separation argument (proof.md, Remark: inside a small cap, pi/8 angular
  separation gives only 2 sin(pi/16) sin(theta - pi/16)). Phi rewards being far from three planes enough to tolerate
  being close to the fourth.
- **Offset-restricted adversary** (`adv4.py freemu MU`: penalty 10 max(0, max|m| - MU); 4 seeds, maxiter 100):
  no failure in either run (`log_adv4_mu0.3.txt`, `log_adv4_mu0.15.txt`, about 260 s each).
  - MU = 0.3: the smallest witness margin found was +0.0054 (rho - s = 0.213); the other seeds gave +0.014 to +0.020.
  - MU = 0.15: the smallest witness margin found was +0.0072 (rho - s = 0.071); the other seeds gave +0.022 to +0.029.
  - Caveats: these are short runs (maxiter 100, 4 seeds), and the maximiser of Phi is approximate. The "fine grid"
    column sometimes finds a better maximiser with a larger witness value. The adversary pushes the witness close to s
    while rho - s stays >= 0.07, so the product witness is tight in places where rho is not.
  - Reading: consistent with "the product maximiser is a witness when max|m| is small", which is a conjecture, not a
    result. It does not cover the large-offset part of D, where most leaves are (Section 6).

Conjecture-level variants not resolved here: a weighted product prod |f_i|^{a_i} (e.g. weights from facet areas, see
Section 5), or Phi restricted to the region where all f_i have the sign of the centroid. Neither was tested.

## 5. Idea (b): equilibrium and barycentric form (exact reasoning, no new bound)

Let T have outward unit normals u_l, facet planes <x,u_l> = m_l, facet areas A_l, heights h_l, volume V. Then
- sum_l A_l u_l = 0 (Minkowski) and A_l h_l = 3V for each l;
- the barycentric coordinates are lambda_l(x) = (m_l - <x,u_l>)/h_l, sum_l lambda_l = 1, so
  dist(x, H_l) = |lambda_l(x)| h_l, and the signed distances d_l(x) = m_l - <x,u_l> satisfy sum_l A_l d_l(x) = 3V for
  every x (equivalently sum A_l m_l = 3V).

So rho >= s asks for x in B whose barycentric coordinates satisfy |lambda_l(x)| >= s/h_l for all l. The identity
sum A_l d_l = 3V is linear and constant in x, so it constrains the signed distances only on average; points outside T
have mixed signs and the identity does not force any |d_l| to be large. Condition (F) (every three facet planes meet in
B, i.e. the vertices are in B) is |q_l| <= 1 for the vertices q_l = the points with lambda_l = 1. I did not find an
inequality combining the equilibrium with (F) that gives a witness. The reformulation is recorded because it makes the
weights A_l (or 1/h_l = A_l/3V) the natural candidates for the weighted product of Section 4.

## 6. Where the certificate spends its effort (`leafmap.py`, `analyze_leaves.py`)

`leafmap.py` replays the certificate's subdivision in FLOATING POINT on randomly chosen initial work items, using the
split rule of `certificates/lambda3_four/proposals.py` (imported read-only), and records each leaf with its type.
The replay's leaf decisions are floating point and need not match the exact certificate leaf for leaf.

- 384 of 4096 items (478 s): 1,494,926 leaves (DOM 14,638; ORD 211,487; INF 362,618; WIN 4,702; WIT 901,481);
  scaled by 4096/384 that is ~1.59e7, the same order as the certificate's 13.5M boxes.
- WIT leaves (60%): max|m| median 0.56, 38% have max|m| > 0.6; half-width typically 2^-3 (10% at 2^-5).
- At 4000 sampled WIT leaf centres rho - s has quantiles 1%: 0.039, 10%: 0.081, 50%: 0.208, 90%: 0.316. The fraction
  with margin < 0.05 is 2.1%, < 0.1 is 15%; none below 0.025. Small margins occur at all offsets (joint table in
  `log_analyze384.txt`).
- ORD and INF leaves (38% together) are mostly at large offset (max|m| median 0.625).
- WIN leaves (the prop:window region near the pencil) are only 0.3% of the leaves: max|m| 0.03-0.16, half-width 2^-5 to 2^-6.
- Smallest singular value of the normal matrix < 0.1 at only 2.5% of WIT centres.

Consequence: the leaf count is driven by the 9-dimensional volume of D at moderate resolution (2^-3 to 2^-5 per
coordinate), with ample margin, not by the extremal configuration. A hand treatment of the pencil neighbourhood (WIN)
would save < 1% of the leaves. Shrinking the computer part needs either a uniform witness for the bulk that can be
certified on much larger cells, or a hand argument covering most of D outright.

## 7. Line pencils (`pencil2d.py`, `log_pencil2d.txt`)

Four planes through a common line at distance delta from the centre. This is the 2D problem of four lines through
q = (delta, 0) in the unit disc; since all lines pass through q, the max over the disc is on the unit circle.
H(delta) = min over the four directions of the covering radius, minimised by differential evolution plus Nelder-Mead
(3 seeds), so each value is a FLOATING-POINT upper estimate of the true minimum:

| delta | 0 | 0.02 | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| H - s | 0 | 0.0046 | 0.0112 | 0.0218 | 0.0410 | 0.0571 | 0.0778 | 0.0717 | 0.0323 | 0.0173 |

H(delta) > s for delta > 0, with slope ~0.23 at 0; at delta = 1 (tangent pencil) H = 2/5. The extremum is isolated in
this one-parameter family and the growth is linear, consistent with prop:window. The tangent pencil (value 2/5) is the
other low point of this family; it is where the product witness fails (Section 4).

## 8. Assessment and possible next steps

What was achieved:
- A proof (NOT REFEREED) that thm:tetra contains the four-equal-zone theorem (Lemma 1), so no hand proof can avoid it.
- A short proof of that zone case, modulo the Bernstein-Szego inequality (Lemma 2, TODO verify ref), via the
  product maximiser. This is a candidate replacement for the citation [JP]/[OM]/[Zhao] for this case; the author should
  check whether it is already known (TODO verify ref).
- A floating-point map of the certificate: its work is in the bulk of D with margins >= ~0.03, not at the pencil.
- Negative results: Bang, GKP, the sign-sum points, Bang poles, vertex antipodes, edge circles and the product witness
  each fail somewhere (explicit configurations in the logs).

What was not achieved: no hand proof of thm:tetra, and no reduction of the computer region. No claim here changes the
paper or the certificate.

Suggestions (none started):
1. Edge circles dominate in the bulk (100% of 3000 WIT leaf centres). The failures are triangle-type maxima with
   rho >= 0.64. A dichotomy "cedge >= s, or rho is large for an explicit reason" would reduce the problem to a family of
   one-dimensional problems on six circles. The second branch needs a hand criterion; none was found.
2. A weighted product witness prod |f_i|^{a_i} with weights from the facet areas (Section 5) might repair the
   tangent-pencil failure; Lemma 2's argument extends to weights only in the form of a polynomial bound, which would
   need checking.
3. Before investing in hand arguments for the bulk, measure how many leaves a certificate with the edge-circle witness
   (an exact 1-D bound per circle) would need. This is an experiment, not a claim.
