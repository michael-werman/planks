# Flats spanned by chosen points in a general body (exploration for Paper I, item 3)

Question: for a compact set Omega in R^d with nonempty interior and 1 <= j <= d-1, is
lambda^{(j)}_Omega(n) = inf over n-point P in Omega of max_{x in Omega} min_F dist(x, F) (F the j-flats spanned by P)
of order n^{-(j+1)/(d-j)}, as for the ball (Paper I, Prop. flats-lower and flats-constr)?

## Claim (analytic sketch; NOT refereed)
Yes, with constants depending on Omega:
- Lower bound (volume): for t <= diam Omega the t-neighbourhood of a j-flat meets Omega in volume at most
  kappa_{d-j} t^{d-j} kappa_j (diam Omega)^j; the binom(n,j+1) neighbourhoods must cover Omega, so
  binom(n,j+1) rho^{d-j} >= |Omega| / (kappa_{d-j} kappa_j (diam Omega)^j).
- Upper bound (construction): Lemma 3.1(ii) (flat clusters) gives uniform convergence on bounded sets of the spanned
  flats to linear j-subspaces L_w through the cluster centre, and does not use the ball. Translate the construction of
  Prop. flats-constr to an interior point o of Omega and shrink it (eta, then s) until all points lie in Omega. Then the
  covering radius of Omega tends to max_{x in Omega} min_w dist(x - o, L_w) <= R_{o,E}(Omega) sin delta(W), where E is the
  (j-1)-subspace common to the L_w and R_{o,E}(Omega) = max_{x in Omega} dist(x, o + E). (For hyperplanes this is
  Paper I's Prop. convex(i) with r_2.) Hence
  limsup n^{(j+1)/(d-j)} lambda^{(j)}_Omega(n) <= R(Omega) * (ball constant of Prop. flats-constr),
  R(Omega) = inf_{o, E} R_{o,E}(Omega); convexity is not needed, only o in the interior.

## Numerical check (floating point, `explore.py`, log `run.log`)
d = 3, j = 1 (lines), M = 2, 3, 4 (n = 24, 54, 96); bodies: unit ball, cube [-1/2,1/2]^3, long box [-2,2]x[-1/2,1/2]^2;
covering radius estimated on a 31^3 grid of test points (a lower estimate of the max); delta estimated by sampling
2*10^5 directions (also a lower estimate).
- All construction points lie inside each body.
- As s -> 0 the computed rho approaches the predicted limit (lines through o) (e.g. M=3: cube 0.0782 vs 0.0778,
  long box 0.3296 vs 0.3300; M=4: cube 0.0465 vs 0.0469), and the limit is <= R sin(delta) up to sampling error.
  For small M the actual rho is below the limit: the non-transversal spanned lines also help.
- n * rho stays roughly constant in M for each body (ball ~7.5, cube ~4.3, long box ~17), consistent with order n^{-1}.

## Status
Exploration only (floating point). The claim is now Theorem 1 of Paper I (Section 2), with a written proof that was
checked by the referee subagent on 2026-11-30.
