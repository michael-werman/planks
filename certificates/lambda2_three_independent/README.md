# lambda2_three_independent: second implementation of the three-cap branch and bound

This is a second, independent program for the computer-assisted step. It was written from the
mathematical description alone. Neither `certificates/lambda2_three/` nor
`experiments/lambda2_three/` nor the paper source was opened. The only other file used is the
shared log runner `certificates/run_logged.py`, which takes no mathematical decision.

## Claim checked

Units u = pi/6. The variables are a1, a2 with a3 = 6 - a1 - a2, and t1, t2, t3, extended by
t_{j+3} = -t_j and a_{j+3} = a_j. A point is admissible if a_i >= 0, |t_i| <= 3,
|t2 - t1| <= a1, |t3 - t2| <= a2 and |t1 + t3| <= a3.

R(t) = arccos(1/2 - sin(t u))/u on [-1, 3].

Triple c (caps c-1, c, c+1 mod 6) passes if its three t's are >= -1 and
(A) R(t_{c-1}) + R(t_c) >= a_{c-1}, (B) R(t_c) + R(t_{c+1}) >= a_c, (C) R(t_{c-1}) + R(t_{c+1}) >= a_{c-1} + a_c.

**Claim:** every admissible point lies in BC ∪ N_0 ∪ N^+ ∪ N^- or has a passing triple.

The search box is [0,8]^2 x [-4,4]^3 for (a1, a2, t1, t2, t3).

## Result

`python3 verify_independent.py --max-depth 120` gives **PASS**, exit status 0.

| | |
|---|---|
| boxes examined | 29169 (14584 splits, 14585 decided leaves, 0 undecided) |
| maximal depth reached | 34 (limit 120) |
| leaves | 3879 infeasible, 556 BC, 68 N_0, 5 N^+, 5 N^-, triples 1..6: 1894 / 1863 / 1670 / 1653 / 1516 / 1476 |
| certified R values used | 27 (the grid points t = k/16 near 0 and k/8, k/4, k/2 elsewhere; listed in the log) |
| runtime | 1.08 s wall (`run_main_noaudit.log`); 2.75 s with the floating-point audit (`run_main.log`) |

Environment: Python 3.13.18, mpmath 1.3.0 (pure-Python backend). The script's sha256 is
`b2b595db9ada984c204c616320bfd9b33e42878a7a3078f9873661385c92c756` (also in the headers of run_main.log and run_main_noaudit.log; the sanity logs were made with an earlier version, sha256 9dff246d..., which differed only in the audit and in assertions replaced by explicit checks).

To reproduce:

```
cd certificates/lambda2_three_independent
python3 ../run_logged.py --log run_main.log --params "max depth 120; grid 2^-32 units of pi/6; mpmath.iv 256 bits; exact re-certification with Machin pi and Taylor bounds; audit 50 random points + 32 corners per leaf" verify_independent.py --max-depth 120 --audit 50
```

## Method

1. **Integer grid.** Every coordinate is an integer in units of 2^-K, with K = 32. The root box and
   every bisection point are exact grid points, and the program asserts this. Every decision about a
   box is therefore a comparison of Python integers, with no rounding.

2. **Certified lower bounds for R by inverting the inequality.** R is never evaluated in interval
   arithmetic. Instead, take t in [-1, 3] and a grid number L in [0, 6]. Then z = 1/2 - sin(tu) lies
   in [-1/2, 1] and θ = Lu lies in [0, π]. On [0, π], cos is the inverse of the decreasing bijection
   arccos: [-1, 1] → [0, π]. So

   R(t) >= L  ⟸  cos(Lu) >= z  ⟺  sin(πt/6) + cos(πL/6) >= 1/2.

   For each grid value t that is used, a candidate L is computed from a 256-bit floating-point value
   of R, minus one grid unit. This candidate is untrusted. The right-hand inequality is then proved
   twice, by two independent methods. If a check fails, L is lowered by one unit and checked again.
   This never happened.

   * **Proof 1: `mpmath.iv` at 256 bits.** The program computes `iv.sin(t*iv.pi/6) + iv.cos(L*iv.pi/6)`.
     The grid points enter as point intervals, `iv.mpf(n)/2^K`, and their exactness is asserted. The
     lower endpoint is turned into an exact `Fraction` from the raw (sign, mantissa, exponent) tuple
     and compared exactly with 1/2. This conversion matters: going through `mpmath.mpf(raw)` would
     silently round the endpoint to mp.prec, which defaults to 53 bits. Only the lower endpoint of a
     sum of enclosures is used, so the use is conservative in the safe direction.
   * **Proof 2: exact rationals, without mpmath.** This runs after the search, on every table entry
     with L > 0.
     - π is enclosed with Machin's formula π = 16 atan(1/5) - 4 atan(1/239). Each series is
       alternating with decreasing terms, so the error is at most the next term. The width of the
       enclosure is asserted to be below 2^-100.
     - sin and cos at rational points are bounded by Taylor polynomials minus the Lagrange remainder
       |x|^m/m!.
     - All bounds are rounded outward onto a 2^-160 grid: lower bounds with floor, upper bounds with
       ceiling.
     - Because π is only enclosed, the argument πt/6 is known only to lie in an interval. It lies in
       [-π/2, 3π/2], where sin is increasing and then decreasing. The minimum of sin over a
       subinterval is therefore at an endpoint, and the program takes the minimum over both
       endpoints.
     - Similarly, πL/6 lies in [0, π] (the program asserts L <= 5), where cos is decreasing. The
       minimum of cos is again at an endpoint.

   L = 0 is used without any check, because arccos >= 0. That covers t = -1, where R = 0.

   The lower bounds L(t) are stored in a table keyed by t. Only 27 distinct t values occur in the main
   run.

3. **Monotonicity of R.** For t in [-1, 3], tu lies in [-π/6, π/2], where sin is increasing; arccos is
   decreasing; and u > 0. So R is increasing on [-1, 3]. Hence t >= t_lo >= -1 gives
   R(t) >= R(t_lo) >= L(t_lo).

4. **Worst corner.** A box is decided by triple c if three conditions hold:
   - each of t_{c-1}, t_c, t_{c+1} is >= -1 at its minimum over the box, and
   - each of (A) and (B) holds with the L-values at these minima and with a_{c-1} or a_c at its
     maximum, and
   - (C) holds with a_{c-1} + a_c = 6 - a_{c+1} at its maximum, 6 - min a_{c+1}.

   Minima and maxima are taken over the admissible part of the box, which only sharpens the bounds,
   and soundly:
   - min t_i = t_i,lo.
   - min t_{i+3} = -min(t_i,hi, 3), using t_{i+3} = -t_i and |t_i| <= 3.
   - max a1 = min(a1,hi, 6 - max(a2,lo, 0)), using a3 >= 0; max a2 likewise; max a3 = 6 - a1,lo - a2,lo.
   - min a_i = max(lower end, 0); for a3 the lower end is 6 - a1,hi - a2,hi.

   At every admissible point of the box, each t in the triple is then >= -1 and <= 3. Each R(t) is
   >= L(t_min) by step 3. Each a, and the sum a_{c-1} + a_c, is <= its bound. So (A), (B) and (C) hold
   at that point.

5. **Infeasible boxes.** A box is discarded only if a sound test shows it has no admissible point:
   - some t_i range lies outside [-3, 3], or
   - a3,hi < 0, or
   - for one of the (V) constraints, the exact minimum of |t2 - t1|, |t3 - t2| or |t1 + t3| over the
     box (for example max(0, t2,lo - t1,hi, t1,lo - t2,hi)) is larger than the bound on a1, a2 or a3
     from step 4.

6. **Hand-proved regions.** These are tested on the raw box ranges, without clipping to the
   admissible part, so the box must lie entirely inside the region. The range of a3 over the box is
   the exact [6 - a1,hi - a2,hi, 6 - a1,lo - a2,lo].
   - BC tests the six pairs (j, j+1) with t4..t6 = -t1..-t3. Their minima over the box are t_i,lo and
     -t_i,hi.

7. **Search.** Depth-first search over a stack. An undecided box is bisected in its widest coordinate,
   with the lowest index winning ties. A box that is undecided at `--max-depth` (default 120) is
   recorded, and the program then exits with status 1.

8. **Diagnostics only, outside every decision.**
   - `--audit N` samples N random points and all 32 corners of each decided leaf (the corners were added after a
     referee found a worst-corner transcription mutation that random points missed); the audit is a diagnostic,
     not a proof, and does not by itself rule out transcription errors: the protection is reading the code. At each point it re-checks the verdict
     in plain floating point: inadmissible for an infeasible leaf; otherwise membership in the region,
     or the named triple passing.
   - It also compares the R table with 256-bit floating-point values.
   - Undecided boxes are printed with a floating-point check at their centre.

### How this differs from a straightforward rational implementation

A straightforward version would hold box endpoints as `Fraction`s and get R lower bounds by a direct
rational enclosure of arccos(1/2 - sin(tu))/u. This program differs as follows:

- Box endpoints are integers on a fixed 2^-32 grid.
- arccos is never enclosed. The bound R >= L is certified through the equivalent inequality
  sin + cos >= 1/2, using only sin and cos.
- The certificate for each R bound comes from mpmath interval arithmetic. It is then confirmed by a
  second, mpmath-free rational proof (Machin enclosure of π plus Taylor with remainder).
- The worst-corner quantities are tightened by the admissibility constraints.
- Infeasible boxes are pruned with (V).
- Bisection is by widest coordinate.

## Sanity tests: removing one region at a time

Each run uses the same program with `--remove X`. The logs are `sanity_remove_<X>_depth<D>.log`.
Every run **fails** with exit status 1, as it should. The number of undecided boxes stays the same
from depth 40 to depth 120, which suggests that the failing boxes shrink onto finitely many points.

| removed | depth 40 | depth 60 | depth 120 | where the undecided boxes accumulate |
|---|---|---|---|---|
| BC | 216 undecided, 43281 boxes | 216, 52721 | 216, 81041 | six points: (1,4,0,∓1,∓1), (4,1,±1,±1,0), (1,1,±1,0,∓1) (two consecutive t's equal to ±1, the BC boundary) |
| N_0 | 228, 34497 | 228, 44753 | 228, 75521 | (2, 2, 0, 0, 0) |
| N^+ | 9, 29437 | 9, 29725 | 9, 30589 | (2, 2, 1, -1, 1) |
| N^- | 9, 29437 | 9, 29725 | 9, 30589 | (2, 2, -1, 1, -1) |

The floating-point audit at depth 40 and 60 found no contradicted verdict. In every run, every R
value used was proved by both methods.

**Observation (floating point, exploratory, not a certificate).** A random and local search near
these points (run in a scratch script) found **no** admissible point without a passing triple.

- At (2,2,2,0,0,0), (C) holds with equality for every triple, so the best slack is 0 there and
  positive nearby.
- At the N^± centres, the nearby points with no passing triple (t1, t3 > 1 and t2 < -1, or the
  mirror image) are not admissible. They would need a1 + a2 + a3 > 6. The admissible points nearby
  have slack about 1, but a box straddling t2 = -1 cannot be decided.
- The BC failures behave the same way: nearby admissible points have slack about 1.

So the sanity runs show that the box method cannot do without each region. They do not show that
each region contains a counterexample.

## Possible doubts about soundness

- **Correctness of mpmath.iv.** It is trusted for proof 1. Proof 2 removes that dependency.
- **Standard facts relied on.** These are Machin's formula, the Lagrange remainder, alternating-series
  bounds, the monotonicity and unimodality arguments above, and Python's exact integer and
  `Fraction` arithmetic.
- **Transcription of the claim (indices of a and t, sign conventions).** This is the main remaining
  risk. Two checks address it:
  - The floating-point audit sampled about 730k points in decided leaves (50 per leaf) with zero
    contradictions.
  - A mutation test in a scratch copy weakened (C) by 1/2. The audit flagged 432 contradictions,
    although the mutated program still "passed".
- **Mathematical input taken from the task statement, not re-proved.** This covers the definition of
  admissibility and the facts R(-1) = 0, R(0) = 2, R(1) = 3, R(3) = 4. These values are consistent
  with the certified table: L(0), L(1) and L(3) are one grid unit below 2, 3 and 4.
- **Scope.** Points with |t_i| > 3 or a_i < 0 are inadmissible and are handled as such. The pass
  condition uses R only on [-1, 3].

2026-12-04: `run_main.log` and `run_main_noaudit.log` re-run at a commit containing the script (same SHA-256); the earlier
logs are kept as `run_main.log.old` and `run_main_noaudit.log.old`.
