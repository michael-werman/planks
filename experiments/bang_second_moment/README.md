# Second-moment proof of K lambda_d(n) >= 1 + 1/134 (Paper I, Section 4)

Found 2026-12-07 by a fresh-agent search for a shorter proof of the Section 4 lower bound.

- `proof.md`: statement, proof (self-contained apart from Bang's lemma, which is proved there), remarks, routes
  tried. Main inequality: K rho > 1 + (1 - rho^2 - 2 rho^3)/108 for every P with H_P nonempty; hence
  C(n,d) lambda_d(n) >= 1 + 1/134 for all n > d >= 2, and >= 1 + (1 - 4K^-2 - 16K^-3)/108 (-> 1 + 1/108).
- Status: checked by the `referee` subagent on 2026-12-07 (packet: statement, proof and definitions only), verdict
  "correct", cosmetic points only (symbol clashes Sigma_H / x_j, scope of the K -> infinity statement, finiteness of
  H_P in Step 3). Not yet checked by the author.
- `check2d.py`, `check_lemmas.py`: **floating point** tests of the lemmas (d = 2, 3, n <= 14).
- `exact_constant.py`: exact (Fractions) check of the Corollary's two rational comparisons and of the sum
  inequality (2) on a grid. Not a certificate; the two comparisons can be checked by hand.
- `referee/chk.py` (exact, Fractions: counting identities of Step 4, inequality (2) at sample rho, Corollary
  arithmetic) and `referee/chk2.py` (**floating point**: Lemma 1, Step 2, Step 4 inequalities on random
  configurations), written by the referee.

Run with `python3 -I -B <script>` from this folder.
- `referee_paper_version/`: scripts of the referee of the paper's version (Lemma `lem:second-moment`, 2026-12-07; cap
  ball lowered by eps so that only equal slabs are needed). `chk.py` is exact (Fractions); `loc.py` is **floating point**.
  Verdict "correct", cosmetic points only (applied).
