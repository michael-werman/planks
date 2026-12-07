# R2 (2_additive): no fatal issues; all proofs hold
Verdicts: prop:B-blowup (a)(b)(c), lem:B-seed, lem:B-random (given Janson convention), prop:B-random, remark origin of factor 2, Main Thm (b) proof, lem:box-cosets: correct.
1. FIXABLE(ref) app:random: Delta-bar over unordered pairs "as in Janson" is load-bearing for delta<=1/4 (ordered would need delta<=~0.106). TODO verify Janson Thm 2 convention. [Previously checked in review 2 -> dismissed]
2. COSMETIC lem:B-random "Let d>=3" unused in proof (any d>=1). [Was restored to d>=3 in review 2, A4]
3. COSMETIC lem:B-random: "positive integers n_0,N".
4. COSMETIC prop:B-random: second hypothesis holds only from ~d=100 (float); text says "sufficiently large d" -> fine.
5. COSMETIC prop:B-blowup(a): finiteness also uses N>=n; write n<=N<=binom(n,d).
6. Note lem:B-seed: p_2(12)=56 attained relies on Haanpaa tables (literature; checked in review 1).
Checks: 2_additive/check_seed56.py, check_blowup.py, check_random.py (exact); explore_randomseed_float.py (FLOATING POINT).
