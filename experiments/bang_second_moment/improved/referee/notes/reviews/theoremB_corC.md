# Referee report: Theorem B (two-cap second moment) and Corollary C

## 1. Verdict: ACCEPT WITH (cosmetic) FIXES
No mathematical error found in Theorem B, Lemma 3, Corollary C, Theorem A or the Ceiling claim.
All Corollary C constants independently recomputed in exact arithmetic and confirmed.

## 2. Issues
- COSMETIC (lines 141-142): garbled header ("...(cited below as [P], with its numbering). used in the
  corollaries are checked..."): a sentence fragment is missing. Script header also says proof_improved.md.
- FIXABLE/wording (table, col. "limit K -> oo", and line 173): kappa_inf - 1 is not a proved limit but
  a lower bound: what is proved is liminf_{K->oo} K*lambda_d(n) >= kappa_inf (uniformly in d >= d0),
  i.e. the limiting value of the method. Say so; "The limits are liminf" reads as an equality.
- COSMETIC (Step 1'): "eps in [0,1]" needs kappa >= 1; it follows from 1/rho <= sum_S a_S <= K, say it.
- COSMETIC (floating-point note, line 280): my float recomputation of the criterion threshold for
  d=2: n=3 -> 1/31.03, n=4 -> 1/30.75 (packet: 1/30.5), n=5 -> 1/31.11. Not used in any proof.
- COSMETIC (lines 177-179): "other method quoted in the task" cannot be checked from the packet.
- Remark (Ceiling): correct, but it is a ceiling for inequality (**) as stated (f <= 1/6, 2+theta > 2),
  not for the method's ingredients in general.

## 3. What was checked and how
- Step 1': y in [0, eps] using a_S in [0,1] (dependent S: a_S=0, s_S=1 consistent with
  s^2=(1-a)(1+a)); Jensen (1/K)sum(1-a_S)^2 >= y^2; 2y-y^2 increasing on [0,1];
  K eps(2-eps) = K(1-1/kappa^2) = (kappa-1/kappa)/rho. Correct.
- Step 3': Q- centre -(1-tbar+w)/2 v, radius (1+tbar-w)/2 > 0; |centre|+r = 1 since 1-tbar+w > 0
  (|tbar| <= 1); top at tbar-w. Slab with L_H < w meets Q- only in t > tbar-w-rho by [P] Step 2(i)
  (y in B, y in slab). Cover = N slabs (width 2rho) + one plank (width rho); [P] Cor 2(a) is proved
  for arbitrary widths, so 2N rho + rho >= 1+tbar-w > (2j-1)rho -> N >= j. Limit w up gives j-th
  largest L_H >= 1+tbar-(2j-1)rho > 0. Q+ symmetric (centre coefficient (1+tbar+w)/2 >= 0, bottom at
  tbar+w, slab with U_H < w lies in t < tbar+w+rho). tbar negative allowed: only |tbar| <= 1 used.
  Sum over j distinct top hyperplanes gives sum (L)_+^2 >= F(1+tbar); F convex (sum of convex
  ((a-c)_+)^2), midpoint convexity gives F(1+tbar)+F(1-tbar) >= 2F(1) = 2f/rho. Correct.
- Step 3'': case split |delta| <= s / > s. Correct (equality in first case; float slack ~ -1e-15).
- Step 4': (1/d)sum_S (t_g - tau_H)^2 = Var_S + (tbar_S - tau_H)^2 <= s_S^2 -> |tbar_S-tau_H| <= e_S;
  |delta_H| <= x_S + e_S; injective H -> S, extra S terms nonnegative, s_H = s_S. Identity
  sum_S x_S^2 = theta sum_S Var_S with theta=(n-d)/(n(d-1)) re-derived by hand
  (C(n-2,d-1) = K d(n-d)/(n(n-1)); sum Var = KV n(d-1)/(d(n-1))) and verified EXACTLY (Fractions)
  for (n,d) = (3,2),(4,2),(5,3),(7,3),(6,5),(8,4),(9,2). Weighted C-S (x+e)^2 <= (1+theta)(x^2/theta+e^2)
  valid for theta > 0 (n > d). Sum over ALL S (incl. dependent) used consistently. Correct.
- Step 5': chain multiplies out to f(rho) <= (2+theta)(kappa - 1/kappa). Correct.
- Lemma 3: (a) from [P](2) (re-derived the integral comparison); (b) j-range on [1/5,1/3), polynomial,
  derivative 2(5r-1)(3r-1), and (1-r)(1-3r), endpoint values 4/25, 4/27 (exact); (c) both regimes.
  FLOAT grid check: running inf of f never below m(r).
- Corollary C criterion: logic (kappa < 1+c => rho < (1+c)/K < 1, H_P nonempty, monotonicity of
  kappa - 1/kappa, inf_{rho<r} f >= m(r)). Tail: theta < 1/(d0-1), r=(1+c)/K1 <= 1/5 (asserted),
  m decreasing there. Finite set of pairs: d+1 <= C(n,d) < K1.
  Independent exact script (referee/recheck.py): enumerated all (d,n) with C(n,d) < K1, exact theta:
  1/36 (d>=2), 1/30 (d>=3), 1/26 (d>=8), 1/25 (d>=11) pass with K1=3000 (3218/3143/3084/3070 pairs;
  min slack 3.7e-3 at d=2,n=77); K>=1000 tail-only versions pass; finer 5/178, 5/148, 10/253, 5/124
  pass with K1=1e5; next grid values 2/71 (d>=2), 2/59 (d>=3) fail. Limits (float): 35.507, 29.508,
  25.224, 24.710, d->oo 23.510 — match. Author scripts run and agree.
- Theorem A: 3*41/122 = 123/122, f(41/122) = 269001/1815848 >= 9/61, 59/375 >= 9/61 (exact); 1/109
  and [P]-method constants 1/88, 1/68, 1/65 reproduced by author script (not independently re-coded).
- Ceiling: midpoint rule for convex (1-x)_+^2 on tiles [(2j-2)rho, 2j rho]; float max f -> 1/6.
- FLOAT end-to-end test (referee/chain_float.py, 120 random configs d=2,3, rho by search+refine):
  Steps 1', 3', 3'', 4', (**) all hold (configs are far from tight; weak evidence only).
