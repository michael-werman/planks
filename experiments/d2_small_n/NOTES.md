# d = 2, small n: global search for low rho (FLOATING POINT exploration; stopped by hand, 2026-12-02)

Purpose: evidence for or against Conjecture 1 of the short version of Paper I (liminf n^2 lambda_2(n) >= pi).
Not used in the paper (author's decision, 2026-12-02).

- `rho2.py`: rho(P) for P in the unit disc, exact up to rounding: f(x) = min over spanned lines of the distance is
  piecewise linear, and its maximum is taken over all candidates (three equidistant lines inside the disc, two
  equidistant lines on the circle, the points +-u_L). Self-test against dense sampling: sampled max never exceeds rho.
  Reproduces the square (h = 1/sqrt(10+4 sqrt2)), the hexagon (a/2, a = 1/sqrt(14+4 sqrt3)) and the inscribed triangle (1/2).
- `search.py n budget seed`: structured families (regular ring, ring + centre, two rings with or without centre,
  each optimised over radii/twist), then Nelder-Mead on all 2n coordinates from perturbed best families and random
  starts. References printed: construction sin(pi/(2 p_2(n))) (p_2 from OEIS A004131 / Haanpaa), near-central
  barrier sin(pi/(2 C(n,2))), Bang 1/C(n,2).
- Runs: first launch (log of that launch in `crashed_run/`) crashed for n = 5..11 on a family-name parsing bug
  (fixed); relaunch for n = 5..11 and the first n = 12 run were stopped by hand before finishing.

Best values found (floating point; runs incomplete for n >= 8, so these are upper bounds only):

| n  | best rho   | configuration         | construction | barrier   | n^2 rho |
|----|------------|-----------------------|--------------|-----------|---------|
| 5  | 0.1829258  | two rings 3+2         | 0.1736482    | 0.1564345 | 4.57    |
| 6  | 0.1092959  | regular hexagon       | 0.1205367    | 0.1045285 | 3.93    |
| 7  | 0.0899455  | regular heptagon      | 0.0922684    | 0.0747301 | 4.41    |
| 8  | 0.0622995  | regular octagon       | 0.0654031    | 0.0560704 | 3.99    |
| 9  | 0.0530334  | regular 9-gon         | 0.0523360    | 0.0436194 | 4.30    |
| 10 | 0.0406531  | regular 10-gon        | 0.0436194    | 0.0348995 | 4.07    |
| 12 | 0.0284144  | 11-gon + centre       | 0.0280463    | 0.0237977 | 4.09    |

Reading: nothing found beats the near-central barrier; n^2 rho stays in [3.9, 4.6], above pi; scaled regular polygons
beat the construction's bound for n = 6, 7, 8, 10 but not 5, 9, 12 (both families give n^2 rho ~ 4 at these n). A local
search cannot show that nothing better exists; says nothing about large n.
