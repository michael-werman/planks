# Continuous angles: does dropping integrality help? (FLOATING POINT)

Everything here is floating-point exploration (numpy/scipy local search). Nothing is a certificate or is used in a proof.

## Question

The Construction Theorem gives λ_d(n) ≤ sin(G/2) for *any* distinct angles θ_1..θ_n ∈ (0,π), where G is the largest gap
mod π of the d-fold sums. The paper only uses angles θ_k = π b_k/N from additive bases, which give G = π/p_d(n). Let
Γ_d(n) = inf over angles of G. Is Γ_d(n) < π/p_d(n) for some (d,n)? (The pencil bound is π/K with K = binom(n,d).)

## Method

`gap_search.py`: θ_1 = 0 (shift invariance), Nelder–Mead on the other n−1 angles, three chained runs per start;
R uniformly random starts plus R starts seeded from the best additive basis, perturbed by N(0, 0.3π/N).
p_d(n) is computed by exact brute-force integer search. Reported: G·K/π for the best angles found (1 = pencil bound),
K/p_d(n), their ratio, and the best value reached from the random starts alone.

Commands (repo commit 917daf4, Python 3.13.18, numpy 2.5.3, scipy 1.18.1):

    python3 gap_search.py 2 4 9 60 1 > log_d2.txt
    python3 gap_search.py 3 4 7 40 2 > log_d3.txt

## Results

| d | n | K | p_d(n) | best continuous G·K/π | additive K/p_d | ratio | random starts only |
|---|---|---|---|---|---|---|---|
| 2 | 4 | 6 | 6 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 2 | 5 | 10 | 9 | 1.1111 | 1.1111 | 1.0000 | 1.1111 |
| 2 | 6 | 15 | 13 | 1.1538 | 1.1538 | 1.0000 | 1.1539 |
| 2 | 7 | 21 | 17 | 1.2353 | 1.2353 | 1.0000 | 1.2353 |
| 2 | 8 | 28 | 24 | 1.1667 | 1.1667 | 1.0000 | 1.2877 |
| 2 | 9 | 36 | 30 | 1.2000 | 1.2000 | 1.0000 | 1.3477 |
| 3 | 4 | 4 | 4 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 3 | 5 | 10 | 9 | 1.1111 | 1.1111 | 1.0000 | 1.1111 |
| 3 | 6 | 20 | 20 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 3 | 7 | 35 | 30 | 1.1667 | 1.1667 | 1.0000 | 1.1962 |

Best angles found (in units of π) are exactly multiples of 1/p_d(n), i.e. additive bases, in every case (see logs).

## Reading

* In every case tried, the best continuous angles are an additive basis: no gain from non-commensurable angles
  (ratio 1.0000 throughout). This supports the conjecture Γ_d(n) = π/p_d(n), at least for small n.
* For n ≤ 7 (d=2) and n ≤ 6 (d=3), random starts alone reach the same value, so the evidence there does not depend on
  seeding. For d=2, n=8,9 and d=3, n=7, random starts get stuck (1.288, 1.348, 1.196): there the evidence is only that
  local search around the best basis finds nothing better. It is weak evidence.
* d=3, n=6: p_3(6) = 20 = binom(6,3), so the 20 triple sums can be exactly equally spaced; the moment-curve
  construction then reaches the pencil value sin(π/40) in the limit r→0 (floating-point observation; the basis is
  {0,1,2,4,7,13}/20 in the log).
* Heuristic reason to expect Γ = π/p: at a local minimum of the largest gap, the active gaps satisfy linear
  equalities with integer coefficients in the θ_k, which forces rational angles. Not a proof (TODO if wanted:
  make this an LP/vertex argument and send it to the referee).
* Comparison with general planar clusters (experiments/planar_study, earlier, floating point, not saved to a file): for
  n = 5, 6, 7 general clusters reach G·K/π ≈ 1.090, 1.110, 1.179, below the moment-curve/additive values 1.111, 1.154,
  1.235, and they are not concyclic. So for d=2 the restriction is not integrality of angles but the moment-curve
  (concyclic) ansatz itself.

## Possible next steps

* Exact verification of a candidate: given angles as rationals of π, the gap is computed exactly; a certificate
  would only be needed if an improvement over π/p_d(n) were found.
* Save the general-cluster comparison above as a script with its own log.
