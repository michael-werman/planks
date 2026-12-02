# Random seeds: sigma_d d! >= (1+o(1))/(4 d ln d)

Status (2026-12-01): refereed, verdict "accept with fixes", fixes applied below. Suen's inequality checked in Janson's
preprint (see Reference). Not yet in Paper I.

Idea. sigma_d = sup over seeds (Paper I, Proposition B-blowup(c)): one finite seed of density N/m^d suffices, and the
blow-up keeps d fixed. A random m-set with m of order d^3 log d covers Z_N with N ~ C(m,d)/(2 ln N): the log loss is
in N, i.e. only a factor O(d log d), while prod (1 - i/m) ~ 1. Products of bounded seeds lose e^{-cd}.
(Seed size is called m here, to keep n for the number of points in lambda_d(n).)

## Claim R
Let d >= 3, theta = 1/4, and let m, N be integers with
  (i)  mu := C(m,d)/N >= 2 ln N,       (ii)  mu d^2 <= theta (m - d + 1),       (iii)  m^2 <= N.
Then some m-subset of Z_N is a d-seed (m distinct residues, every residue a sum of d distinct elements). Hence
sigma_d >= N/m^d.
(For d = 2 the hypotheses are inconsistent: (iii) gives mu < 1/2.)

*Proof.* Let x_1, ..., x_m be independent uniform in Z_N. For a d-subset T of [m] let A_T = {sum_{i in T} x_i = r}, r fixed.
P(A_T) = 1/N. If T != T', pick i in T \ T'; conditioned on (x_j)_{j != i}, A_{T'} is determined and A_T has probability 1/N;
so P(A_T A_T') = 1/N^2 (pairwise independence). Graph: T ~ T' iff T != T' and T ∩ T' != ∅. It is a dependency graph in
the strong sense required by Suen's inequality: if two families I, J of d-sets have no edge between them, the unions of the
sets in I and in J are disjoint subsets of [m], so the two families of events are functions of disjoint blocks of
independent variables, hence independent.
  mu = sum_T P(A_T) = C(m,d)/N.
  #{T' ~ T} = C(m,d) - C(m-d,d) - 1 <= C(m,d) d^2/(m-d+1), since C(m-d,d)/C(m,d) = prod_{i<d}(m-d-i)/(m-i)
  >= (1 - d/(m-d+1))^d >= 1 - d^2/(m-d+1) (trivial if m < 2d).
  delta := max_T sum_{T' ~ T} P(A_T') <= mu d^2/(m-d+1) <= theta.
  Delta := sum over unordered adjacent pairs {T,T'} of P(A_T A_T') <= (1/2) C(m,d) * C(m,d) d^2/(m-d+1) / N^2
        <= (theta/2) mu.
Suen's inequality (Janson's version, Theorem 2): P(no A_T) <= exp(-mu + Delta e^{2 delta}). So
P(r is not a sum) <= exp(-mu (1 - (theta/2) e^{2 theta})) = exp(-mu (1 - e^{1/2}/8)) <= exp(-0.7939 mu).
Union bound over r, with (i): P(some r missed) <= N^{1 - 2*0.7939} = N^{-0.5878} <= 0.443 for N >= 4 (N >= 9 is forced
by (iii) and m >= 3). P(x_i = x_j for some i < j) <= C(m,2)/N < 1/2 by (iii). So with positive probability the x_i are
distinct and every r is a sum of d of them with distinct indices, i.e. of d distinct elements. □

(Sensitivity, from the referee: with mu >= 2 ln N the argument survives a missing factor 1/2 in Delta or e^{4 delta} in
place of e^{2 delta}; lowering theta rescues any such variant at the cost of a constant in K.)

## Consequence
Let d >= 3, m = ceil(64 d^3 ln d), and N the largest integer with C(m,d) >= 2 N ln N. Then (i) holds, and by maximality
mu < 2 ln(N+1)(1 + 1/N), with ln(N+1) <= ln C(m,d) <= d ln(e m/d) = d(2 ln d + O(ln ln d)). Condition (ii) holds for
K = 64 and all d >= 3 (referee: up to rounding (ii) reads K ln d >= 8 ln K + 24 ln d + 8 ln ln d + O(d^{-2}); with K = 64,
40 ln d >= 33.3 + 8 ln ln d; checked exactly for d = 3, 5, 10, 20, 40, 80). Condition (iii): N >= C(m,d)/(2 d ln m) - 1
and C(m,d) >= (K d^2 ln d)^d. Then
  sigma_d d! >= N d!/m^d = (C(m,d) d!/m^d)/mu >= (1 - d^2/(2m))/mu = (1 + o(1))/(4 d ln d).
Hence, with limsup_{n} n^d lambda_d(n) <= pi/(2 sigma_d) (Paper I, Corollary main):
  d!(1 + q_d) <= liminf n^d lambda_d(n) <= limsup n^d lambda_d(n) <= (1 + o(1)) 2 pi d! d ln d.
The constant is d! e^{O(log d)}: the exponential gap is closed; a factor O(d log d) remains.
The o(1) converges slowly (referee, floating point: N d!/m^d * 6 d ln d = 0.53, 0.61, 0.69, 0.76, 0.81, 0.86 for
d = 3, 5, 10, 20, 40, 80 with the earlier constant), so for small d the seeds of Table 1 and Proposition B-product are better;
comparisons must use actual numbers.
Referee's unrefereed sketch: theta -> 0 and mu = c ln N with c -> 1 should give (1+o(1))/(2 d ln d).

## Numerical evidence (referee; exact covering check by DP over Z_N, parameters floating point)
Random sets with mu = 2 ln N always covered (d = 3, 4, 5; 40 sets each); mu = ln N fails about half the time; missed
residues track N e^{-mu} (Poisson-like). Inside the hypotheses: d = 3, m = 1147, N = 7 893 667: 3 of 3 random sets covered.

## Reference
S. Janson, New versions of Suen's correlation inequality, Random Structures Algorithms 13 (1998), 467-483. Checked in the
author's preprint (sj121.pdf, 23 Sept 1997): strong dependency graph (Section 2), Delta over unordered pairs, Theorem 2:
P(S=0) <= exp(-mu + Delta e^{2 delta}). Journal theorem numbering not checked against the printed version.
Prior art (literature agent): C. Sandor, Random B_h sets and additive bases in Z_n, Integers 7 (2007) A32, Theorem 1.2:
sharp threshold for random h-bases of Z_n in the Bernoulli model, |A|^h/h! ~ n log n, for FIXED h (no explicit
h-dependence; Brun's sieve + Janson). Yadin, Israel J. Math. 174 (2009) (h = 2, Suen). Bogart-Morales arXiv:2411.13767
(h ~ log q). No statement found combining random seeds with a blow-up, uniformly in d.

## Sharpening (2026-12-01; refereed: accept with fixes, fixes applied): sigma_d d! >= (1+o(1))/(2 d log d)

Lemma A. Let d >= 3, 0 < theta <= 1/4, and m, N integers with
 (i) mu := C(m,d)/N >= (1 + 2 theta) log(2N),  (ii) mu d^2 <= theta (m - d + 1),  (iii) m^2 <= N.
Then some m-subset of Z_N is a d-seed.
Proof: as Claim R with general theta (here m >= 2d: by (i) mu >= log 2, so by (ii) m - d + 1 >= 4 log 2 d^2 >= d):
delta <= theta, Delta <= theta mu/2, so P(r missed) <= exp(-mu (1 - theta e^{2theta}/2)) <= exp(-log 2N) = 1/(2N), since
e^{2theta} <= e^{1/2} < 1.65 gives (1 + 2theta)(1 - theta e^{2theta}/2) >= 1 + 1.175 theta - 1.65 theta^2 >= 1 on (0, 1/4].
Union over residues <= 1/2; collisions < m^2/(2N) <= 1/2. □

Consequence A. theta = 1/log d (d >= 55), m = ceil(d^3 (log d)^3), N the largest integer with C(m,d) >= (1 + 2theta) N log(2N).
- 2N + 2 <= C(m,d) <= (em/d)^d: (1+2theta) 11 log 22 <= 1.5 * 34.01 < 52 <= C(m,d), so N >= 11, log(2N) > 3 and
  C(m,d) >= 3N >= 2N + 2; and C(m,d) <= m^d/d! <= (em/d)^d.
- N -> oo, since C(m,d) < 1.5 (N+1) log(2N+2) and C(m,d) >= (m/d)^d -> oo.
- mu < (1+2theta)(1+1/N) log(2N+2) <= (1+o(1)) d log(em/d), and log(em/d) <= 1 + 2 log d + 3 log log d + log(1 + d^{-3}(log d)^{-3})
  = (2 + o(1)) log d; so mu <= (2 + o(1)) d log d.
- (ii) holds for large d (referee, exact/interval arithmetic: fails for 55 <= d <= 97, holds for d = 98, 99, 100, 150, ...,
  2000); (iii) holds for large d.
- sigma_d d! >= (1 - d^2/(2m))/mu >= (1 + o(1))/(2 d log d); explicitly
  sigma_d d! >= (1 - d^2/(2m)) / [(1+2theta)(1+1/N) d log(em/d)].
Hence limsup_n n^d lambda_d(n) <= (pi + o(1)) d! d log d (Paper I currently states 2 pi, from (1+o(1))/(4 d log d)).
The o(1) is slow: N d!/m^d * 2 d log d = 0.41, 0.44, 0.50, 0.52, 0.54 at d = 55, 100, 500, 1000, 2000 (floating point).

Limit of the method. Suen-type inequalities need delta ~ mu d^2/m small, i.e. m >> d^3 log d. Reaching
(1+o(1))/(d log d) would need a Poisson approximation for seeds of size m ~ d^{2+o(1)} (numerically the Poisson heuristic
holds there; no proof). Random seeds cannot beat 1/(d log d): coverage needs mu >= ln N ~ d ln(m/d), and m >> d^2 is
forced by the blow-up loss prod(1 - i/m).

## (b) structured seeds (2026-12-01): see experiments/structured_seeds/
Multiplicative subgroups beat random sets by 1.5-1.9x but also lose a logarithm (heuristic: a multiplier group G reduces
ln N to ln(N/|G|) >= ln(N/m), a factor about d/(d-1)). No construction found that removes the logarithm.

## Removing the factor 2 (attempt, 2026-12-02; analysis only, no new result)

Target: sigma_d d! >= (1+o(1))/(d log d), the limit of single-stage random arguments with a union bound. It needs seeds
of size m = omega d^2 (omega -> oo slowly, so the blow-up loss prod(1 - i/m) -> 1), N ~ C(m,d)/mu and
mu ~ log N ~ d log(m/d) ~ d log d, i.e. a lower-tail bound Pr(r(b) = 0) <= e^{-(1-o(1)) mu} for r(b) = #{d-sets T :
sum_T x = b} while delta = mu d^2/m ~ log N/omega is LARGE.

Facts. The events A_T = {sum_{i in T} x_i = b} are pairwise independent (Pr(A_T and A_T') = 1/N^2 for T != T'), so
Var r(b) = mu (1 - 1/N): the second moment is exactly Poisson-like and all dependence is of higher order. For N prime,
Pr(A_{T_1},...,A_{T_k}) = N^{-rank} (if consistent), rank over F_N of the 0/1 incidence rows; the smallest dependent
configurations are 4 sets with T_1 + T_2 = T_3 + T_4 as multisets, and their relative weight in the k-th factorial
moment is about k^4 4^d/(mu^2 N).

Tools tried, all fail at the same place:
 - Suen / Janson (exp(-mu + Delta e^{2 delta}), exp(-mu^2/(mu + 2 Delta))): Delta sums Pr(A and A'), not covariances,
   Delta ~ mu^2 (e^{d^2/m} - 1); both need mu d^2 << m, i.e. m >> d^3 log d, hence log(m/d) >= 2 log d: exactly the 2.
 - The Bernoulli model (A a random subset of Z_N, events "T subset of A" are up-sets, so Janson applies): same Delta,
   same constraint.
 - Brun's sieve with the factorial moments above: rank-deficient tuples are rare, but the alternating sum must be
   accurate at the scale e^{-mu} ~ 1/N while the terms are of size up to e^{mu} ~ N, so the relative error must be
   about N^{-2}; the counting gives only about N^{-1}.
 - Talagrand-type lower tails for certifiable functions: certificates have size d, which loses a factor d.
 - Alteration (cover the few uncovered residues by one new element each): only reduces log N to log(N d/m), a relative
   gain of order 1/d.
Conclusion: not removed. A proof would need a lower-tail inequality that uses the pairwise independence (vanishing
covariances), not Pr(A and A'). Floating-point evidence that the Poisson heuristic holds for m ~ d^2: see above.

## Is sigma_d d! bounded below? Literature (2026-12-02, looked up, sources read)

Open, and not posed in this exact form. Nearest:
 - Bajnok, Additive Combinatorics: A Menu of Research Problems (arXiv:1705.07444v2): Prop. B.11 (base-a digits,
   phi(Z_n,[0,s]) < s n^{1/s}, ratio about s^s/s! ~ e^s; also with distinct terms, Prop. B.74), Problems B.15-B.16
   (constants for fixed s), B.72 (perfect restricted bases); Section B.3.1 (exactly h distinct terms) is empty.
 - Integers (postage stamp): best constructions exponential in h (about 2.35^h, Faust-Tait arXiv:2507.23627 Thm 1.3;
   their v2 is withdrawn for a gap in the LOWER bound; Mrose-type products about 2.54^h); best uniform lower bound
   ratio >= 1/(1 - 0.083) (Yu, J. Number Theory 156 (2015), as quoted by Faust-Tait).
 - Covering codes: nonlinear density (1+o(1)) R log R (Krivelevich-Sudakov-Vu 2003, Cor. 1.4 with factor e; Shapiro
   arXiv:2605.19094 removes the e); conjecture mu*(R) = 1 open for R >= 2. Linear codes (Green, 100 open problems,
   Problem 40): f(1) = 1, f(2) <= 1.27 (Davydov et al. arXiv:2609.16078), f(r) <= r^r/r! ~ e^r, f(r) -> oo? open.
 - Perfect restricted s-bases (Bajnok-Berson-Just arXiv:2211.13675, Question 12): open.
Consequence: our (2+o(1)) d log d (Prop. B-random + blow-up) appears to be the first polynomial-in-d bound for additive
bases of Z_N (the blow-up needs CRT in Z, so it does not transfer to F_2 and Green's Problem 40). A bounded ratio would
need structure beyond any known construction; not attempted.
