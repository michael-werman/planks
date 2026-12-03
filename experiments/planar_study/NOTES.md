# Planar study for Conjecture 1 (d = 2): data and a proof attempt (FLOATING POINT; analysis not refereed)

Started 2026-12-03T07:20Z at commit d7b125b. Command: `python3 study.py` (n = 6 8 10 12 14 16 20 24 30), log
`log_study.txt`, configurations and diagnostics in `results.json`. Not used in any proof.

## Tools
- `rho_fast.py`: rho(P) for P in the unit disc, exact up to rounding. Grid pass for candidate regions (Lipschitz), then
  exact enumeration of the maximiser candidates (three equidistant lines inside, two on the circle, the points +-u_L)
  from the lines within M + sqrt2 h of each candidate grid point; f is then evaluated against all lines. Self-test: agrees
  with ../d2_small_n/rho2.py on 60 random sets to 2e-16; square of Remark rem:square 0.2527247 (= h); inscribed triangle 1/2.
  About 3 s at n = 40.
- `study.py`: scale-optimised families (centred ring, ring + centre, offset ring = ring whose centre is at distance t*r
  from the origin, t in [0,1], t = 1 being the moment-curve construction with equally spaced angles), then a Nelder-Mead
  polish of the best one (n <= 16). Diagnostics with eps = rho(P), lines H (unit normal u_H, offset m_H >= 0):
  - S_B = eps * max_v sum_H |<u_H,v>| (>= 1 by Bang's lemma);
  - S_C = sum_H w_H / (2 pi), w_H the arc of the unit circle inside the eps-strip (>= 1: the strips cover the circle);
  - D = S_B/(K eps) = max_v mean_H |<u_H,v>| in [2/pi, 1] (2/pi: equidistributed directions; 1: parallel lines).

## Results (best configuration per n)

| n  | best family   | n^2 rho | K rho  | rho / barrier | S_B    | S_C    | D      | max m_H / rho |
|----|---------------|---------|--------|---------------|--------|--------|--------|---------------|
| 6  | ring          | 3.9347  | 1.6394 | 1.0456        | 1.0572 | 1.0562 | 0.6449 | 1.7 |
| 8  | ring          | 3.9872  | 1.7444 | 1.1111        | 1.1181 | 1.1177 | 0.6410 | 2.4 |
| 10 | ring          | 4.0653  | 1.8294 | 1.1649        | 1.1696 | 1.1695 | 0.6393 | 3.1 |
| 12 | ring + centre | 4.0917  | 1.8753 | 1.1940        | 1.1963 | 1.1964 | 0.6379 | 3.4 |
| 14 | ring + centre | 4.1295  | 1.9173 | 1.2206        | 1.2225 | 1.2226 | 0.6376 | 4.1 |
| 16 | ring + centre | 4.1724  | 1.9558 | 1.2451        | 1.2466 | 1.2467 | 0.6374 | 4.7 |
| 20 | ring + centre | 4.2550  | 2.0211 | 1.2867        | 1.2878 | 1.2879 | 0.6371 | 6.0 |
| 24 | ring + centre | 4.3262  | 2.0730 | 1.3197        | 1.3205 | 1.3206 | 0.6370 | 7.3 |
| 30 | ring + centre | 4.4116  | 2.1323 | 1.3575        | 1.3580 | 1.3581 | 0.6369 | ~10 |

(n = 30: no polish; the offset-ring fit was cut off by a session restart, so n = 30 is missing from results.json and
its two rows are taken from log_study.txt. "barrier" = sin(pi/(2K)).)

Reading (floating point, local search only):
1. Scaled regular rings (radius about 1.3/n) are the best structured sets for every n tested, and the polish never improved
   them. n^2 rho increases (3.93 -> 4.41); from n = 12 on it exceeds 9 pi/7 = 4.04, the limit of the additive-basis
   construction, so the construction wins for large n.
2. Nothing is below the near-central barrier; the ratio grows from 1.05 to 1.36. With ../d2_small_n (n = 5..12), the only
   n where a configuration beats the near-central limit value is n = 4 (the square).
3. The directions are equidistributed to three decimals (D = 2/pi + O(1/n)), and S_B = S_C to three or four decimals:
   both lower-bound mechanisms have the same slack.
4. The offset ring always converged to t = 0 (centred): moving the pencil point off the centre does not help.

## Proof attempt: what was learned

(a) A rigorous observation (short; to be refereed before any use). Lemma bang gives eps * K' * D' >= 1 for the K' distinct
lines; counting lines with multiplicity over the independent pairs only increases the sum, so K eps >= 1/D with D taken over
pairs. Hence Conjecture 1 holds (liminf n^2 rho(P_n) >= pi) for every sequence whose spanned directions are asymptotically
equidistributed, counted over pairs. In dimension d the same argument gives K eps >= 1/D with D = max_v mean |<u_F, v>|;
normals equidistributed on a great circle give D = 2/pi and the conjectured (pi/2) d!, and normals equidistributed on the
sphere give more. So a counterexample to Conjecture 1 needs normals more concentrated than "uniform on a circle", in addition
to (by the barrier) hyperplanes far from the centre.

(b) The dichotomy "directions equidistributed => Bang; directions concentrated => heights concentrate => Section 3" has no
slack near pi/2. Bang only forces D >= 1/kappa (kappa = K eps): for kappa slightly below pi/2 this is a slight departure from
2/pi, and the tilt budget then gives sum (1 - cos psi_H) <= K (1 - 1/kappa), about the value for equidistributed directions,
so no concentration of heights follows. The height-concentration mechanism of Section 3 only bites when kappa is close to 1.
What is needed is a stability statement for directions close to equidistributed, not a dichotomy.

(c) Local plank arguments reduce to the zone bound near the boundary. Applying Bang/Ball to small discs D(x, r) and
averaging over x on a circle gives exactly the circle-covering inequality sum_H 2 eps / sqrt(1 - m_H^2) >= pi; with a fixed
direction v = tangent at x every line would contribute equally and the average would give pi/2, but Bang's lemma controls
only the maximising v. More generally, every inequality obtained by averaging plank or covering inequalities over regions is
satisfied by parallel equally spaced strips (K eps = 1), so the spanned structure must enter through more than offsets or
direction counts.

(d) Remaining target, stated precisely. By (a), a covering with K eps = kappa <= pi/2 - delta has D >= 1/kappa >= 2/pi +
delta'. So Conjecture 1 in the plane is equivalent to: spanned lines (multiplicity over pairs) whose direction concentration
satisfies D >= 2/pi + delta' cannot cover the disc with K eps <= pi/2 - delta, as n -> infinity. Any proof must use where
the concentrated lines lie (they are spanned by pairs whose difference is nearly parallel), not just how many there are.
The data (best configurations have D -> 2/pi and kappa > pi/2) gives no hint of a counterexample.

## Item 3: does the off-centre advantage of the square (n = 4) persist? (FLOATING POINT, local search)

Near-central limit: rho(rQ) -> sin(G(Q)/2) as r -> 0, G(Q) = largest gap of Q's spanned directions mod pi. So
inf rho over near-central n-sets is at most sin(G/2) for any Q found; "off-centre advantage" at n means a finite
configuration with rho below every cluster value found.
- `cluster_gap.py 6 12 20 1` (log_cluster_gap.txt): random restarts + Nelder-Mead on G. Reliable for n <= 7; for
  n >= 8 it does not even reach the moment-curve construction sin(pi/(2 p_2(n))), so those rows are discarded.
- `cluster_seeded.py 5 10 1` (log_cluster_seeded.txt): seeds from a restricted 2-basis of Z_{p_2(n)} (Lemma 2.2 with
  d = 2), checks G = pi/p_2(n), then polishes. Caveat: its "best cluster found" column takes min(polish, cluster_gap)
  and omits the unpolished construction; for n = 9, 10 the construction itself is better (0.0523360, 0.0436194).

| n  | best finite rho found          | best cluster value found        | off-centre better? |
|----|--------------------------------|---------------------------------|--------------------|
| 4  | square 0.2527                  | 0.2588 (sin 15 deg)             | yes (Remark rem:square) |
| 5  | 0.18293 (3+2 rings, d2_small_n) | 0.17044 (G K/pi = 1.090)       | no  |
| 6  | ring 0.10930                   | 0.11594 (1.110)                 | yes |
| 7  | 0.08995 (heptagon, d2_small_n) | 0.08809 (1.179)                 | no  |
| 8  | ring 0.06230                   | 0.06536 (polished construction) | yes |
| 9  | 0.05303 (d2_small_n)           | 0.05234 (construction)          | no  |
| 10 | ring 0.04065                   | 0.04362 (construction)          | yes |
| 12 | ring + centre 0.02841          | 0.02805 (construction)          | no  |

Reading: the advantage appears at n = 4, 6, 8, 10 (even n; the parity pattern is unexplained) and is gone by n = 12,
where rings already lose to the construction (n^2 rho > 9 pi/7). For n = 5, 6, 7 general clusters beat the
construction (G K / pi = 1.09, 1.11, 1.18 vs K/p_2 = 1.11, 1.15, 1.24); for n = 8..10 nothing better than the
construction was found. All values are upper bounds from local search, not certified.
