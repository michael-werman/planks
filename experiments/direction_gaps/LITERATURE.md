# Literature check: largest gap of the direction set, g(n)

Date: 2026-12-04. Every reference below was found and opened (the page, a PDF, or a
zbMATH/Crossref/OEIS record) unless it is marked `TODO verify ref`. "Opened via record only"
means I saw the bibliographic record or review but not the paper itself.

Notation as in the task: D(P) ⊂ R/πZ, G(P) is the largest gap, g(n) = min G(P),
p(n) = largest N such that Z_N has an n-element restricted (distinct-summand) additive 2-basis.

## 1. Has g(n), or an equivalent quantity, been studied? Yes, once (1995)

**P. Frankl, H. Maehara, "Projecting a finite point-set into a hyperplane", Ryukyu Math. J. 8
(1995), 27–35.** zbMATH Zbl 0847.51023, https://zbmath.org/846112 (record and review opened
through the zbMATH API at https://api.zbmath.org/v1/document/846112). Also listed in Frankl's
publication list, https://users.renyi.hu/~pfrankl/FPpubl.html. I could **not** obtain the paper
itself: it is not in the Ryukyu repository search and has no DOI. Its theorem numbers and its
bounds on ρ_2(n) are therefore `TODO verify ref`.

From the zbMATH review (J. Linhart): for X ⊂ R^d with |X| = n, let ρ(H,X) = min over x ≠ y of
|p(x) − p(y)|/|x − y|, where p is the orthogonal projection onto the hyperplane H. Then
ρ_d(X) = sup_H ρ(H,X) and ρ_d(n) = inf over n-point X of ρ_d(X). The review reports:
- ρ_2(3) = 1/2 and ρ_2(4) = sin 15°;
- ρ_3(4) = 1/√2, and ρ_d of the regular simplex is computed and conjectured to equal ρ_d(d+1);
- "for ρ_2(n), certain upper and lower bounds are derived";
- ρ_d(n) > sqrt(1 − 4 log n/(d − 1)) for d > 1 + 4 log n.

**Equivalence (my derivation, not from the paper).** In the plane, project onto a line whose
normal has direction φ. A pair x, y then has ratio |sin(φ − θ_xy)|. So
ρ_2(X) = max_φ sin(dist(φ, D(X))) = sin(G(X)/2), and **ρ_2(n) = sin(g(n)/2)**. Checks: ρ_2(3) = 1/2
gives g(3) = π/3, and ρ_2(4) = sin 15° gives g(4) = π/6. Both equal π/C(n,2), which matches
p(3) = 3 and p(4) = 6 (Graham–Sloane, below).

**Strong hint that they used the same construction.** OEIS A004131 (https://oeis.org/A004131),
"Modular postage stamp problem: largest m such that ... 0..m−1 can be expressed as a mod-m sum of
two distinct elements of S", i.e. p(n), gives this Frankl–Maehara paper as one of only two
literature references, the other being Graham–Sloane. So the upper bound on ρ_2(n) in the paper
very likely comes from restricted bases mod m placed on a circle, i.e. the same construction as
ours. Whether they prove a matching lower bound, or anything beyond the trivial one, is unknown
to me: `TODO verify ref` (the paper must be obtained, e.g. through interlibrary loan or by
writing to Maehara).

I found no other work on g(n), ρ_2(n), "angular density", the "largest gap" of the directions
determined by n points, or "ε-dense directions from n points". Searches combining slopes or
directions with gap, dense, uniform, ε-net, or covering the circle of directions turned up only
direction-counting results (§3).

## 2. Bounds on σ, i.e. on p(k)/k² (restricted 2-bases of Z_N)

- **R. L. Graham, N. J. A. Sloane, "On additive bases and harmonious graphs", SIAM J. Algebraic
  Discrete Methods 1 (1980), 382–404.** PDF (scan): https://neilsloane.com/doc/RLG/073.pdf.
  Their n_γ(k) is exactly our p(k): the largest n with A = {0 = a_1 < ... < a_k} such that every
  r ∈ Z_n is a_i + a_j with i < j.
  - **Theorem 1(2):** (5/18)(k − 1)² < n_γ(k), n_δ(k) < (1/2)k² + O(k). The lower bound comes
    from n_α(k) ≤ n_γ(k) and a modification of Hämmerer–Hofmeister's bound for n_β (p. 385).
  - **Theorem 5:** n_γ(k) = C(k,2) if and only if k = 2, 3 or 4; otherwise n_γ(k) < C(k,2).
  - **Table II:** n_γ(k) for k ≤ 10: 1, 3, 6, 9, 13, 17, 24, 30, 36.
- **H. Haanpää, "Minimum sum and difference covers of abelian groups", J. Integer Seq. 7 (2004),
  Article 04.2.6.** https://cs.uwaterloo.ca/journals/JIS/VOL7/Haanpaa/haanpaa.pdf. In the
  paper's notation n'_ss(k) = p(k) ("strict sum cover").
  - **Table 1:** n'_ss(k) for k = 3..14 is 3, 6, 9, 13, 17, 24, 30, 36, 42, 56, 61, 72, with
    explicit sets in Table 4.
  - **Theorem 2.1:** n_ss(k) < C(k,2) for k ≥ 5, over all abelian groups.
  - It gives no asymptotic bound beyond the counting bound n'_ss(k) ≤ C(k,2).
- OEIS A004131 (above) lists the same values up to k = 11 (= 42).
- **About "7/18 ≤ σ":** I could not find 7/18 as a proved asymptotic lower bound anywhere. It is
  exactly 56/144 = n'_ss(12)/12², a single small value. The ratios p(k)/k² for k = 5..14
  (floating point) are 0.360, 0.361, 0.347, 0.375, 0.370, 0.360, 0.347, 0.389, 0.361, 0.367.
  The **verified** bounds are only (5/18 − o(1))k² < p(k) < k²/2. It is also not known that
  σ = lim p(k)/k² exists, so the statement "p(n) ~ σn²" should be written with liminf and limsup
  unless a source turns up. Treat 7/18 as `TODO verify ref`.
- **Not the same problem, but easily confused:**
  - X. Jia, J. Shen, "Extremal bases for finite cyclic groups", SIAM J. Discrete Math. 31 (2017),
    no. 2, 796–804, https://doi.org/10.1137/15M1013237. Abstract seen via Crossref; the paper
    itself is paywalled. It proves m(2,k) ≥ (1/3)(1 − ε)k², where m(2,k) concerns sums of **at
    most two, not necessarily distinct** elements. This is the unrestricted, "[0,2]" problem.
    Bajnok's Menu (below, p. 130) cites it as the current best for φ(Z_n,[0,2]).
  - J. Kohonen, "An improved lower bound for finite additive 2-bases", arXiv:1606.04770, gives
    85/294 for **integer** (interval) 2-bases.
  - J. Kohonen, "Early pruning in the restricted postage stamp problem", arXiv:1503.03416. Here
    "restricted" means something different (range = twice the largest element).
  - B. Bajnok, *Additive Combinatorics: A Menu of Research Problems*, arXiv:1705.07444v2. Its
    section B.3.1 ("Restricted sumsets, fixed number of terms", i.e. h^A = G) is **empty**, so the
    restricted 2-fold modular spanning problem is listed there without any results.

## 3. Nearby results

- **Direction counts, not distribution.** Scott, "On the sets of directions determined by n
  points", Amer. Math. Monthly 77 (1970), 502–505 (Crossref record, doi 10.2307/2317384). Ungar,
  "2N noncollinear points determine at least 2N directions", J. Combin. Theory Ser. A 33 (1982),
  343–347 (zbMATH Zbl 0496.05001). Pach–Pinchasi–Sharir, "Solution of Scott's problem on the
  number of directions determined by a point set in 3-space", Discrete Comput. Geom. 38 (2007),
  399–441 (doi 10.1007/s00454-007-1344-5). Jamison, "Few slopes without collinearity", Discrete
  Math. 60 (1986), 199–206, and "Planar configurations which determine few slopes", Geom.
  Dedicata 16 (1984), 17–34 (both zbMATH reviews). All of these concern the **minimum number** of
  directions. None looks at gaps or evenness. In the circle and regular-polygon examples, the
  directions are sums θ_i + θ_j, the same additive structure as ours.
- **Fitch–Jamison** ("Minimum sum covers of small cyclic groups", Congr. Numer. 147 (2000),
  65–81, Zbl 0983.20051; zbMATH record opened). A search-engine snippet claims they note that
  sum covers give constructions for "the minimum number of points that generate all slopes in a
  finite affine plane". That is the AG(2,q) analogue of p(n). The PDF was blocked (403):
  `TODO verify ref`.
- **Parabola ↔ sumsets.** F. de Zeeuw, "A survey of Elekes–Rónyai-type problems",
  arXiv:1601.06404 (2016), §1.3 after Corollary 1.5: points (i, i²) determine directions i + j.
  Corollary 1.5: on the graph of a polynomial of degree ≥ 3, |S(P)| = Ω(|P|^{4/3}). On a
  parabola, D(P) is the restricted sumset of the x-coordinates (slopes, not angles), and on a
  circle D(P) is the restricted sumset of the half-angles shifted by π/2. This is why conics are
  where additive bases live.
- **Smallest positive angle (a "dual" question).** P. Erdős, "Some old and new problems in
  combinatorial geometry", Ann. Discrete Math. 20 (1984), 129–136,
  https://static.renyi.hu/~p_erdos/1984-22.pdf. Corrádi, Hajnal and Erdős ask whether n points
  not all on a line always determine a positive angle ≤ π/n. Erdős writes that they "have not
  even been able to show that it is less than c/n". Angles at a common vertex are differences of
  elements of D(P), so this concerns small gaps rather than the largest gap.
- **Distribution of angles at triples.** Conway, Croft, Erdős, Guy, "On the distribution of
  values of angles determined by coplanar points", J. London Math. Soc. (2) 19 (1979), 137–143,
  https://static.renyi.hu/~p_erdos/1979-13.pdf. It studies proportions of angles above or below
  α, not gaps of D(P).
- **Gap statistics of directions from one point** (lattices and quasicrystals). For example
  Hammarhjelm, Strömbergsson, Yu, "Asymptotic estimates of large gaps between directions in
  certain planar quasicrystals", arXiv:2409.19514. This concerns a different object (directions
  to the points of an infinite set, seen from the origin), but it is the only "largest gap of
  directions" literature I found.

## 4. Verdict on novelty

The quantity has been studied, in an equivalent form: ρ_2(n) = sin(g(n)/2), introduced by
Frankl and Maehara (Ryukyu Math. J. 8, 1995). They computed n = 3, 4 and gave unspecified upper
and lower bounds. OEIS cites the paper for p(n), which strongly suggests they already used the
circle/restricted-basis construction. Any write-up must cite and engage with that paper, and
obtaining it is the first priority. Beyond it I found nothing: there is no follow-up literature
on ρ_2(n) or on evenly spread directions, nothing proves asymptotic optimality of
additive-basis-on-a-circle constructions, and nothing improves on the trivial lower bound
g(n) ≥ π/C(n,2). On the additive side, the only proved constants are
5/18 ≤ liminf p(k)/k² ≤ limsup p(k)/k² ≤ 1/2 (Graham–Sloane 1980). The figure 7/18 is a single
data point (k = 12), not a theorem. Whether g(n) ~ π/p(n) therefore looks open, but this
verdict depends on the content of Frankl–Maehara, which I could not read: `TODO verify ref`.

---
*Note added by the main session (2026-12-04):* the paper itself proves σ_2 ≥ 7/18 and the existence of
σ_2 = lim p_2(n)/n^2 = sup_n p_2(n)/n^2 (Lemma B-seed with the Z_56 seed of size 12, and Proposition B-blowup(c) in
`paper1/main_short.tex`, with the exhaustive check `certificates/blowup_bases/check_seed56.py`). So "7/18 is not
established" in (2) above refers to the prior literature only; it is one of the paper's results. The paper's
related-work paragraph (Section 1, `\cite{FM}`) already identifies Frankl–Maehara's ρ_2^FM(n) with the cluster version.
