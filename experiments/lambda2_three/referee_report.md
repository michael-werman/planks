# Referee report: three lines, unit circle, distance 1/2 (PROOF.md + cert_lambda2_three.py + cen_constants.py)

## 1. Verdict

**ACCEPT WITH FIXES.** All the fixes are cosmetic or about documentation. I found no gap in the mathematics and no unsound step in the certificate. The statement proved (Theorem, first sentence) is exactly the requested one.

## 2. Issues

| # | Label | Location | Issue | Fix |
|---|---|---|---|---|
| 1 | FIXABLE (docs only) | Sec. 6, "Sanity checks" | The mutation evidence "removing any one of BC, CEN, EQ leaves undecided boxes (74 028 / 322 / 346 at depth 26)" shows nothing. At depth 26 the **unmutated** certificate also fails, with 306 undecided boxes, because it needs depth 34. | Report the mutations at the production depth 60. My run at depth 60 gives: without BC, 132 undecided; without CEN, 168; without EQ, 18. Without any of the three, the unmutated run succeeds at depth 34. |
| 2 | COSMETIC | Sec. 6, "Each R_lo lies below the floating-point R, by at most 1e-9" | The observed maximum gap is 1.0009e-9 (the 1e-9 slack plus dyadic flooring at 2^-40). The gap is never negative. | Write "by at most about 1.001e-9", or just "by at most 2e-9". |
| 3 | COSMETIC | Sec. 6 run metadata | The commit is read from `git -C /home/user/planks rev-parse HEAD`. That is the current HEAD of some repository, not the provenance of the script. My run printed `11dca96…`, while PROOF.md records `a670f48…`. The SHA-256 is the real identifier; it is `52b8a74d…7ad8` for the file I ran. | Record the script SHA-256 in PROOF.md. Drop or qualify the commit. |
| 4 | COSMETIC | Sec. 5 CEN / Sec. 6 | `python3 -I cen_constants.py` fails with `ModuleNotFoundError: cert_lambda2_three`, because `-I` does not put the script's directory on `sys.path`. The script runs fine without `-I`. No command is recorded for it. | State the command, or insert the folder into `sys.path` explicitly. |
| 5 | COSMETIC | Files referenced but not supplied | `cert_lambda2_three.log`, `cen_constants.log`, `cert_mutation_tests.py`, `bnb_design_float.py` and `bnb_proto.py` were not available, so I could not compare the logs. The script docstrings refer to "NOTES.md"; the file is PROOF.md. | Ship the logs with the certificate, or fix the references. |
| 6 | COSMETIC | Sec. 2, lines 3-7 | (a) The lines must be **labelled** so that ψ increases (after choosing one of the two normals of the first line). The text reads as if the labels were given first. (b) "These are the angles of T" is asserted without proof. It is true (I checked 4000 random triangles numerically) but never used, since only α_i>0 and Σα_i=π are needed. | Say "label the lines so that…". Drop the angle claim or mark it as unused. |
| 7 | COSMETIC | Sec. 3, remark after Lemma 3 (unbounded cells) | Unproved and unused. | Mark it as a heuristic remark. |
| 8 | COSMETIC | Certificate docstring (D3) | Says "R is increasing on [-3,3]". R is defined, and increasing, only on [-1,3] in units. The code correctly skips caps with lower end below -1. | Write [-1,3]. |
| 9 | OUT OF SCOPE | Theorem, second sentence | "ρ ≥ 1/2 … and λ₂(3)=1/2, using Proposition (smalln)(i) of the paper" uses an undefined ρ and an external result I was not given. I checked only the first sentence, which is the requested statement. Sharpness is consistent with my numerics: the inscribed equilateral triangle gives exactly 0.5, and so does a tiny equilateral triangle at the centre. | Keep the requested statement separate from the λ₂ claim, or supply the cited result for review. |
| 10 | NOTE (not an error) | Certificate margins | 620 of the 6 552 triple leaves have **exactly zero** slack at the worst corner. Such a leaf passes only because of the exact values R(0)=2, R(-1)=0, R(1)=3 and R(3)=4 (in units), which are correct. The certificate does not depend on these equalities: lowering all of them by 2^-40 still certifies at depth 60 (29 825 boxes). | Optionally say so in Sec. 6. |

## 3. What I checked and how

### Set-up and orientation

- **Normals and τ.** Because the lines are non-parallel, the normal directions mod π are distinct, so sorting them is possible. A line through two distinct points of the closed disc has |p|<1, so τ_j is well defined.
- **Extension rules.** I checked ψ_{j+1}−ψ_j = α_j for j = 3 and j = 6 (the wrap-around), and the signed-distance identity.
- **Lemma 1 at the wrap-around.** At j = 3, h(ψ_4) = arccos(−p_1) = π/2 − τ_1 = π/2 + τ_4, as claimed.
- **Numerical check (float).** I built the parametrisation exactly as in the text for 4000 random triangles: boundary vertices, tiny triangles of size 1e-6 to 1e-1, near-collinear and obtuse ones, and generic ones.
  - The largest violation of (V) was 4.7e-12, which is roundoff; equality is attained when a vertex lies on the circle.
  - The α's equal the triangle's angles in every case.
  - A Lemma-3 triple passed in every case.
  - A direct circle scan over 300 of these triangles found a minimum of 0.60. The inscribed equilateral triangle gives 0.5000.
- **Symmetries.** Shift (τ'_j = τ_{j+1}, α'_j = α_{j+1}) and reversal (τ'_j = τ_{−j}, α'_j = α_{−j−1}) both preserve (V) and permute the triples. Shift by 3 is τ ↦ −τ, which maps N_eq^+ to N_eq^−.

### Lemma 1

- The derivative formula and the bound |h'| ≤ 1 ⟺ r² ≤ 1 are correct. The cases r = 0 and r = 1 are covered.
- Float test of the Lipschitz ratio over 20 000 random samples: maximum 0.99999.

### Lemma 2 and the facts about R

- The empty-cap case τ < −π/6 is right. Caps j and j+3 together are exactly the set where the distance is at least 1/2.
- **R1 values:** exact. Checked symbolically and with mpmath to 50 digits.
- **R2 algebra:** verified step by step. The minimum of R(t) − (π/3 + t) on [0, π/6] is 0 (equality at the ends). It fails just beyond π/6, so the range is sharp.
- **R3:** the formula agrees with mpmath's numerical R'' to 5e-47 on 41 points; R'(0) = 2/√3.

### Lemma 3

- Lifted intervals with increasing centres intersect pairwise exactly under (A), (B), (C). Then 1-D Helly applies.
- R ≤ 2π/3 < π, so a lifted distance ≤ R implies cos(θ − ψ) ≥ cos R. Arcs longer than π cause no problem.
- The centres ψ_{c−1}, ψ_c = ψ_{c−1} + α_{c−1}, ψ_{c+1} are consistent for every c in 1…6 under ψ_{j+3} = ψ_j + π. The indices c−1, c, c+1 are distinct mod 3.

### Lemma BC

- Both cases checked line by line.
- The wrap-around identities τ_{j+3} = −τ_j and τ_{j−1} = −τ_{j+2} are used correctly.
- (B) and (A) use α_{j+2} ≥ π/6 (respectively α_{j+1} ≥ π/6), which follows from the stated constraint.

### Lemma EQ

- The pigeonhole step is correct: three strict inequalities above π/3 would give Σα > π.
- The radius bound R(π/12) ≥ 5π/12 comes from R2.
- Every α_i ≤ 5π/12, and every sum of two angles is π − α_k ≤ 3π/4 ≤ 5π/6.
- The N_eq^− case follows by the shift by 3.

### Lemma CEN

- **The six triples.** Each (C) requirement re-derived index by index matches the list.
- **Slack formula.** With σ = sign s_i, the slack is at least k|s_i| + a_i − K(p_i² + q_i²).
- **Inversion.** The formulas for x, y, z are correct, so p² + q² ≤ S²/2.
- **Averaging.** The averaging step uses Σa_i = 0; the threshold S ≤ 2k/(3K) = 5/(3√3) follows. S ≤ 6δ = π/4 ⟺ 27π² ≤ 400.
- **The bound |R''| ≤ 1.6.** Each step is valid and uses g > 0. The true maximum of |R''| on [−δ, δ] is 1.157 (mpmath).
- **(\*) itself.** It holds numerically, with minimum gap 0 at t = 0.
- **cen_constants.py.** I ran it: all 8 exact checks pass. Each check implies the claimed step, including k ≤ 2/1.732 via 1.732² ≤ 3.
- **Float check of the conclusion.** On 20 000 random points of N_cen, the best (C)-slack is at least 0.016.

### Neighbourhoods match

- The certificate's CEN test (|a−2| ≤ 1/4, |t| ≤ 1/4, with α₃'s range derived from the box) is N_cen with δ = π/24.
- The EQ test (radius 1/2, centres ±(1, −1, 1)) is N_eq^±.
- The BC test (lower bounds ≥ 1 on two cyclically adjacent caps, including the pair (6, 1)) is Lemma BC's hypothesis.

### Certificate

- **Exact arithmetic.** Every decision is a Fraction comparison. Floats only propose the R_lo candidate (`rf`), and that candidate is then verified exactly.
- **π.** The Machin partial sums bracket π correctly for alternating series with decreasing terms. Checked against mpmath: the enclosure contains π, width 3.5e-86.
- **sin/cos enclosures.** The Taylor remainders are correct: the next nonzero term is used, which is valid because the omitted even/odd terms vanish. The interval width is added through the 1-Lipschitz property, and `rad` covers the case x0 < xl. Tested against mpmath at 120 digits on 2997 random intervals in [−4, 4] (8991 point evaluations): 0 failures.
- **R_lo.** The certification argument (cos(rπ/6) ≥ g_hi, with rπ/6 ∈ [0, 2π/3]) is valid. All 23 non-exact R_lo values satisfy 1.0e-9 ≥ R − R_lo > 0 (mpmath); the 4 exact ones are equal to R. No fallback to 0 occurred.
- **Worst corner.** Each radius uses the lower end of the cap's τ interval (cap j+3 uses −τ_j^max). The α's use their box maxima, and α_{c−1} + α_c is bounded by 6 − (lower bound of α_{c+1}). The code's index mapping (0-based c to middle cap c+1) was checked against Lemma 3 by hand.
- **D0.** The tests use exact interval distances, so they declare a box infeasible only when it is.
- **Domain.** The root box [0,8]² × [−4,4]³ contains every admissible point. The leaves partition the root box: their total volume equals 8⁵ exactly.
- **Run.** `python3 -I cert_lambda2_three.py 60` gives exit 0 in 1.7 s, with 20 301 boxes, depth 34, and discard counts exactly as in PROOF.md.

### Independent leaf audit (mpmath, 40 digits; sampling, not a proof)

- I re-ran the branch and bound, recorded all 10 151 leaves, and sampled 56 points per leaf (40 random points and 16 corners).
- **Infeasible leaves:** no feasible sample was found.
- **Other leaves:** at every feasible sample the stated reason held. That is 173 661 triple tests (the named triple passes with the true R), 700 BC, 2 576 CEN and 20 EQ. There were 0 violations.

### Mutations (I tried to break the certificate)

| Mutation (depth 60) | Result | Expected? |
|---|---|---|
| Remove BC | Fails, 132 undecided | Yes |
| Remove CEN | Fails, 168 undecided | Yes |
| Remove EQ | Fails, 18 undecided | Yes |
| Remove (V) from D0 (depth 26) | Fails, 221 550 undecided | Yes |
| Shrink CEN to 1/8 | Certifies (22 225 boxes) | Shows room in the lemma |
| Shrink EQ to 1/4 | Certifies | Shows room in the lemma |
| Lower all exact R values by 2^-40 | Certifies | Shows no dependence on exact ties |
| Unsound: use upper corner | Certifies wrongly | The leaf audit flags it |
| Unsound: A12 uses ah | Certifies wrongly | The leaf audit flags it (113 violations) |
| Unsound: R_lo + 1/100 | Certifies wrongly | The leaf audit flags it (112 violations) |
| Unsound: tolerance −1/100 | Certifies wrongly | Not passed through the leaf audit |

As expected, a branch and bound cannot detect an unsound rule by itself. Soundness rests on the hand review above. The audit does detect every unsound mutation I passed through it, and it reports 0 violations on the original.

### Scope

- The statement holds for non-collinear points anywhere in the closed disc. That includes boundary points, obtuse and nearly degenerate triangles, and arbitrarily small triangles: (V) uses only |V| ≤ 1, and Proposition P covers the closed parameter set α_i ≥ 0, |τ_i| ≤ π/2.
- Nothing in the proof assumes a size or shape restriction.

### Referee scripts

Floating point and mpmath only, not certificates. All are in `/tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/referee_l23/ref/`:

- `check_analytic.py`
- `check_geom.py`
- `check_leaves.py`
- `check_leaves_mod.py`
- `zero_slack.py`
- `check_enclosures.py`
- `mutate.py`
- `mut_*.py`
