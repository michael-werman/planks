# Does the blow-up give more than 7/18 for ordinary 2-bases of Z_N? (exploration, 2026-11-30)

Question: Paper I's blow-up (Prop. B-blowup(b), Appendix B) gives sigma_2 >= 7/18 from the restricted seed A_56 in Z_56.
A restricted basis is an ordinary one, so ordinary 2-bases of Z_m exist with m >= (7/18 - o(1)) k^2, which beats the best
published bound 1/3 (Jia-Shen 2017; see the literature notes in the session). Haanpaa's ordinary (minimum sum) covers have
larger ratios (k=12: Z_63, 63/144 = 0.4375). Can they be blown up too?

## Where the proof uses distinct summands
Only in J_r: each residue r gets d DIFFERENT seed indices, and the Vandermonde matrix R_J (columns u_j = (1,t_j,...))
must be invertible. A residue reachable only as a double 2a gives a repeated column (det = 0). In the lift, the fibre over
2a would need X_a + X_a = Z_M, but X_a is an arithmetic progression of length T and M ~ T^2.

## Cheapest exact fix and its cost
Give a a second "virtual copy" (same residue, different t). The proof does not need the seed residues to be distinct,
only the parameters t_j, so it goes through, at the cost of one seed element per double-only residue:
  sigma_2 >= N / (k + |D|)^2.
`doubles.py` (exact integers; log `doubles.log`): for Haanpaa's cyclic minimum sum covers, k = 2..13, the number of
double-only residues is 2-8 (k=12, Z_63: 6), and the bound is at most 0.1944 < 7/18. Minimum sum covers use doubles
heavily, so they are poor seeds.

Even a hypothetical cheaper fix cannot help with these seeds: a basis of Z_M (M ~ T^2) needs at least ~sqrt(2M) ~ 1.41 T
elements, so each double-only residue costs at least ~0.41 T extra; for Z_63 this gives at most 63/(12 + 6*0.41)^2 < 0.31.

## Conclusion
No improvement over 7/18 by this route. The right seeds are restricted ones (Haanpaa's strict sum covers; best known
p_2(12) = 56). Improving 7/18 would need a better restricted seed (k >= 15 is unexplored) or a different construction.
Exploration only; nothing here is used in a proof.
