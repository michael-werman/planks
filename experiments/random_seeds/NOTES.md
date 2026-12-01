# Random seeds: sigma_d d! >= c/(d log d)  (DRAFT, not refereed; Suen's inequality: TODO verify ref)

Idea. sigma_d = sup over seeds (Paper I, Proposition B-blowup(c)): a single finite seed of density N/n^d suffices, and
the blow-up keeps d fixed. A random n-set at n of order d^3 log d covers Z_N with N = C(n,d)/(C log N): the log loss is
in N, i.e. only a factor O(d log d), while (1 - d^2/(2n)) ~ 1. Products of bounded seeds lose e^{-cd}.

## Claim R
Let d >= 2, theta = 1/4, and let n, N be integers with
  (i)  mu := C(n,d)/N >= 1.3 ln N,       (ii)  mu d^2 <= theta (n - d),       (iii)  n^2 <= N.
Then some n-subset of Z_N is a d-seed. Hence sigma_d >= N/n^d.

*Proof.* Let x_1, ..., x_n be independent uniform in Z_N. For a d-subset T of [n] let A_T(r) = {sum_{i in T} x_i = r}.
Fix r. P(A_T) = 1/N. If T != T', pick i in T \ T'; conditioned on (x_j)_{j != i}, A_{T'} is determined and A_T has
probability 1/N; so P(A_T A_T') = 1/N^2. Dependency graph: T ~ T' iff T ∩ T' != ∅, T != T' (A_T is a function of
(x_i)_{i in T}, so A_T is independent of the family {A_T' : T' ∩ T = ∅}).
  mu = sum_T P(A_T) = C(n,d)/N.
  The number of T' != T meeting T is C(n,d) - C(n-d,d) - 1 <= C(n,d) * (1 - C(n-d,d)/C(n,d)) <= C(n,d) d^2/(n-d+1),
  since C(n-d,d)/C(n,d) = prod_{i<d} (n-d-i)/(n-i) >= (1 - d/(n-d+1))^d >= 1 - d^2/(n-d+1).
  delta := max_T sum_{T' ~ T} P(A_T') <= mu d^2/(n-d+1) <= theta.
  Delta := (1/2) sum_T sum_{T' ~ T} P(A_T A_T') <= (1/2) C(n,d) * C(n,d) d^2/(n-d+1) / N^2 <= (theta/2) mu.
Suen's inequality (Janson 1998, TODO verify ref and exact form): P(no A_T(r)) <= exp(-mu + Delta e^{2 delta}).
So P(r is not a sum) <= exp(-mu (1 - (theta/2) e^{2 theta})) = exp(-mu (1 - e^{1/2}/8)) <= exp(-0.79 mu).
Union bound over r: P(some r missed) <= N exp(-0.79 * 1.3 ln N) = N^{1 - 1.027} < 1/2 for N >= 2^{38}? -- FIX:
need N^{-0.027} < 1/2, i.e. N > 2^{37}. (Or take mu >= 2 ln N: N^{-0.58} <= 1/2 for N >= 4.)
P(x_i = x_j for some i < j) <= C(n,2)/N <= 1/2 by (iii). So with positive probability the x_i are distinct and every r
is a sum of d of them with distinct indices, i.e. of d distinct elements. □

## Consequence
Take mu = 2 ln N (to avoid the large-N condition). Choose n = ceil(K d^3 ln d) with K large and N = floor(C(n,d)/mu).
Then ln N <= d ln n, so mu <= 2 d ln n, and (ii) holds if 2 d ln n * d^2 <= (n-d)/4, i.e. n >= 8 d^3 ln n + d,
true for n = K d^3 ln d with K a suitable absolute constant and d >= d_0. Then
  sigma_d d! >= N d!/n^d >= (C(n,d) d!/n^d) / mu - d!/n^d >= (1 - d^2/(2n)) / (2 d ln n) - o(1)
            = (1 + o(1)) / (2 d ln(K d^3 ln d)) = (1 + o(1)) / (6 d ln d).
So limsup n^d lambda_d(n) <= pi/(2 sigma_d) <= (1 + o(1)) 3 pi d! d ln d, against Theorem A's
liminf >= d!(1 + q_d). The constant is d! e^{O(log d)} (exponential gap closed; polynomial gap O(d log d) remains).

Points to check: the dependency graph claim; the exact form of Suen's inequality (Janson, Random Structures Algorithms
13 (1998); TODO verify); the arithmetic of (ii) and the final constant; integrality; d=2,3 small cases are irrelevant
(the result is asymptotic in d; for small d the seeds of Table 1 are better).
