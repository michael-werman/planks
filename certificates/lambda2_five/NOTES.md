# Certificate: lambda_2(5) <= 0.1705 (exact arithmetic)

## What is proved

For the explicit set (D = 10^12)

    P = { (0,0), (1000000, 0), (686808, 111689), (134167, -477248), (619207, -873598) } / D

contained in the closed unit disc B, every point of B lies within distance 341/2000 of one of the 10 lines through
two points of P. So **rho(P) <= 341/2000 for this explicit P, hence lambda_2(5) <= 0.1705 < sin(pi/18) = 0.173648...**
(sin(pi/18) being the bound from additive bases with p_2(5) = 9).

The same script also certifies the sharper value rho(P) <= 68177/400000 = 0.1704425 (second log).

**Refereed 2026-12-04: ACCEPT.** An independent referee read the script line by line, re-ran it, and wrote its own
exact checker with a different method (`cert_lambda2_five_indep.py`: one root box, ternary subdivision, a box is
discarded if its centre c has |c|^2 > (1+R)^2 and accepted if dist(c, L) <= eps - R for some line, where
R = side*99/140 > side/sqrt(2) bounds the half-diagonal; also checks exactly that no three points are collinear, so the
10 lines are distinct). It verifies both eps = 341/2000 and eps = 68177/400000 (logs `cert_lambda2_five_indep*.log.txt`).
The referee's cosmetic points were applied: the safety checks in `cert_lambda2_five.py` are explicit `sys.exit` checks
instead of `assert` (so `python3 -O` cannot switch them off), the script now also checks that no three points are
collinear, and all logs were re-run. p_2(5) = 9: the sums of two distinct elements of {0,1,2,4,7} cover Z_9, and
p_2(5) <= binom(5,2) - 1 = 9 by [GS, Theorem 5] as cited in the paper (checked there 2026-11-30).

## Method (`cert_lambda2_five.py`; Python ints/Fractions only, no floats)

The docstring states exactly what is checked. In short: line through z_i/D, z_j/D written as aX + bY + c = 0 with
integers a, b, c; a point is within eps of the line iff (aX+bY+c)^2 <= eps^2 (a^2+b^2), tested exactly. Quadtree of
closed dyadic boxes covering [-1,1]^2: a box is discarded if its point nearest to 0 has squared norm > 1, accepted if its
four corners lie in one closed eps-slab (convexity), otherwise split; failure if a box below level MAXDEPTH = 40 is
undecided. Also checked exactly: the five points lie in B and are distinct, and each line equation vanishes at both of
its points.

Result for eps = 341/2000: 1940 boxes processed (1212 accepted, 244 discarded as missing the disc, 484 split), deepest
level 14 (box side 2^-14), runtime about 0.005 s (wall time with the interpreter about 0.025 s).
For eps = 68177/400000: 3016 boxes, deepest level 21.

## Floating-point estimate of rho(P) (FLOATING POINT; `rho_float_check.py`)

rho(P) = 0.1704421238 (full enumeration of the maximiser candidates: three equidistant lines inside, two on the circle,
the points +-u_L), attained on the unit circle at x = (-0.10259, 0.99472). Independent grid lower bounds: 0.17044176
(2e6+1 points on the circle), 0.17030 (square grid of step 1e-3). Margin 341/2000 - rho(P) = 5.79e-5.
The direction gaps (in units pi/10) are 0.513, 0.857, 0.998 and seven gaps at 1.09039 (max 1.0903896), so
sin(G/2) = 0.1704417850: P sits 3.4e-7 above its cluster limit.

Sanity check, not a certificate (`cert_lambda2_five_below.log.txt`): with eps = 170442/1000000, just below the float
value, the exact quadtree fails (exit status 1) at level 40 at the box with corner 2^-40 * (-112802840769, 1093709896969)
= (-0.10259, 0.99472), i.e. at the float maximiser. So 341/2000 is not far from rho(P) and the float and exact
computations agree on where the maximum is.

## How P was found (FLOATING POINT exploration; scripts in a scratch folder, not kept)

- Start: the best near-central cluster Q for n = 5 from `experiments/stability/NOTES.md` Section 2.8 (normalised
  q1 = 0, q2 = (1,0)); its largest direction gap is G = 1.0903881 pi/10, and rho(sQ) -> sin(G/2) = 0.1704416 as s -> 0.
- rho(sQ) approaches the limit from above, roughly linearly in s (heuristic reason, not checked: one active gap's two lines are offset by O(s), and the
  antipodal copy of the gap sees the opposite offset, so translating the cluster cannot remove the first-order term):
  with Q centred at its centroid, rho(sQ) = 0.170845, 0.170482, 0.170446 for s = 1e-3, 1e-4, 1e-5; with q1 at the
  origin, 0.170475, 0.170445, 0.170442 for s = 1e-4, 1e-5, 1e-6. Nelder-Mead on all 10 coordinates started from sQ
  with s = 0.03 only shrinks the cluster (0.17431 after polishing).
- P = 10^-6 * (Q rounded to 6 decimals), q1 at the origin; the rounding moves G to 1.0903896 pi/10 (sin(G/2) =
  0.17044178), well inside the margin.

General (non-cluster) search, FLOATING POINT, local search only: 120 multistart Nelder-Mead runs on all 10
coordinates (up to 3 x 3000 evaluations each; 30 starts each from uniform points in B, uniform points in the disc of
radius 0.4, random Gaussian clusters of scale 0.01-0.3, and perturbed rotated copies of Q at scale 0.02-0.3).
Best values per start type: 0.2069, 0.1933, 0.1983, 0.1811; overall best 0.18114 (a cluster of diameter about 0.04).
Nothing came below the cluster limit 0.170442, which agrees with `experiments/d2_small_n` (best finite rho for n = 5
found there: 0.18293). So no non-cluster configuration did better; the certificate uses the scaled cluster.

## Commands (run from this folder)

    python3 ../run_logged.py --log cert_lambda2_five.log.txt --params "maxdepth=40; eps=341/2000; P=z/10^12 as in the docstring" cert_lambda2_five.py 40 341/2000
    python3 ../run_logged.py --log cert_lambda2_five_sharp.log.txt --params "maxdepth=40; eps=68177/400000 (=0.1704425); same P" cert_lambda2_five.py 40 68177/400000
    python3 ../run_logged.py --log cert_lambda2_five_below.log.txt --params "maxdepth=40; eps=170442/1000000, BELOW the float value of rho(P): expected to FAIL (sanity check, not a certificate)" cert_lambda2_five.py 40 170442/1000000
    python3 ../run_logged.py --log cert_lambda2_five_indep.log.txt --params "independent checker (referee, 2026-12-04): ternary subdivision, centre + rational half-diagonal bound; eps=341/2000; maxdepth=25" cert_lambda2_five_indep.py 341/2000 25
    python3 ../run_logged.py --log cert_lambda2_five_indep_sharp.log.txt --params "independent checker; eps=68177/400000; maxdepth=25" cert_lambda2_five_indep.py 68177/400000 25
    python3 ../run_logged.py --log rho_float_check.log.txt --params "FLOATING POINT; circle grid 2e6+1 points, square grid h=1e-3" rho_float_check.py

Logs of 2026-12-04: Python 3.13.18. The certificate logs were re-run on top of commit c4013d7 after the referee's changes (rho_float_check.log.txt is from the first run, on top of 917daf4) (identify them by the sha256 in
the log headers).
