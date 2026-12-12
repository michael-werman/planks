# T2: tightening of chunk c2 (§2 constructions, §3 additive bases)

File: `rd/T2/override_c2_constr_additive.tex`.

## Cuts by location

- **§2 opening**: cut "This section proves the Construction Theorem and Corollary~\ref{cor:simplex}" (announcement). The angle notation stays, since §1 has no Notation entry for it.
- **§2.1 intro**: cut to two sentences. Dropped the figure pointer (Figure `fig:d3` is still cited in §1.2) and "and $w$ is a vector in the plane $E_0^\perp$", which the lemma states.
- **Lemma `lem:B-lemma2-flats`**:
  - Statement: dropped the appositive "the subspace spanned by $E_0$ and $(0,w)$" after $L_w=\R^{j-1}\times\R w$.
  - (iv): the definition of "largest gap" is replaced by a pointer to §1.2, which defines it.
  - Proof: dropped "For $j=1$, $c$ is a multiple of $(1,-1)$", which is commentary. Dropped the announcement at the start of (i), "We parametrise … the tool for (ii)"; $B_s$ is still defined and shown injective in (i).
- **§2.2 opening paragraph** (repetition with §1.2):
  - Cut "We want this direction to be a prescribed sum of angles …" and "So the direction of $w_F$ is … and good constructions come from angles whose $d$-sums are spread evenly mod $\pi$". §1.2 says both, and Lemma 2.2(b) states the direction.
  - Kept the mechanism, which §1.2 does not give: $\mathbb C$, partial fractions, moment curve, lifts at $z=\mathrm i$, and (2.1).
  - The formula $c^F_k=1/\prod(x_k-x_l)$ is no longer repeated in this paragraph. It stays in Lemma 2.2(b), and the paragraph keeps the name "divided-difference weights $c^F_k$".
  - Chord-rule sentence: cut to the formula $a_k=-\frac{\mathrm i}2+\frac12e^{\mathrm i(\pi/2-2\theta_k)}$. §1.2 already says in words that the point lies on a circle through the centre at angle $\frac\pi2-2\theta_k$.
- **Lemma `lem:B-moment`**:
  - (b): the $L_{w_F}$/$E_0^\perp$ sentence is shortened ("meets the plane … in the line …" becomes "meets … in …"). Same content; §1.2 relies on it.
  - Proof: two sentences on distinctness are merged. "Different $F$ may give the same hyperplane, which does not affect $\rho$" becomes "possibly with repeats".
- **Proof of the Construction Theorem**: the choice of $b_k$ and $\theta_k$ now points to §1.2, which states it ("let $\{b_1,\dots,b_n\}$ and $\theta_k$ … be as in Section 1.2"). The reasons that the $\theta_k$ are distinct and lie in $(0,\pi)$, and the equal-spacing step, are kept.
- **Sentence before `cor:simplex`**: reworded more briefly.
- **Corollary `cor:simplex`**:
  - Statement: "within a distance $\delta(s)$" becomes "within $\delta(s)$".
  - Proof: the last sentence no longer restates the limit $\rho(P_s)\to\sin(\pi/(2(d+1)))<1$, which is three lines above in the same proof.
- **§3 opening** (repetition with §1.2): the redefinitions of $p_d$ and seed, the statement on $\sigma_d$ and the seed bound $\sigma_d\ge d!N_0/n_0^d$ are cut, since §1.2 gives all of them. It now says that $d$ is fixed, that $p_d$, $\sigma_d$ and seeds are as in §1.2, what the blow-up does, and which seeds are used. The roadmap's lemma references are dropped.
- **Proof of `prop:B-blowup`(a)**: the last sentence is shortened. "And $p_d(n)$ is well defined" is dropped, since it is immediate from a nonempty finite set.
- **Before `lem:B-seed`**: the attribution is shortened. Both \cite's are kept, with their locators.
- **Proof of `prop:B-random`**: the roadmap sentence is cut, since the Step headings show the structure. In Step 2(ii), "we have" is cut.
- **Proof of the Main Theorem (b)**:
  - Cut "and it remains to bound $\sigma_d$ from below".
  - The first item is now "$p_d(d+1)=d+1$ by Proposition 3.1(a)". The chain $d+1\le p_d(d+1)\le\binom{d+1}d$ was dropped; it is the same one-line fact, stated before the Corollary.
- **Remark "Origin of the factor 2"**: now two sentences. The clause "any bound $\sigma_d\ge c>0$ gives $\limsup\le\pi/(2c)$" is dropped, since the proof just above shows it.

## Statements and proofs changed beyond trivial wording

- `lem:B-lemma2-flats`:
  - (iv) now defines "largest gap" by reference to §1.2, not inline.
  - Proof (i): the opening announcement is removed.
  - The math is unchanged.
- `lem:B-moment`:
  - (b) is reworded more compactly.
  - In the proof, the "same hyperplane" remark is compressed.
  - The math is unchanged.
- Proof of the Construction Theorem: it now takes $b_k$ and $\theta_k$ from §1.2, not redefining them; the steps are the same. **Dependency:** this needs §1.2 (T1's chunk) to keep the sentence that defines $\{b_1,\dots,b_n\}$, $0\le b_k<N$, and $\theta_k=\pi b_k/N+\theta_0$, $0<\theta_0<\pi/N$. The same holds for the §3 opening, which needs §1.2's definitions of $p_d$, $\sigma_d$ and seed, and for Lemma 2.1(iv), which needs §1.2's definition of "largest gap".
- `cor:simplex` proof: the last sentence is shortened, as above.
- Proof of the Main Theorem (b): first item, as above.
- No constant, hypothesis or conclusion changed. No label was removed. No \cite was altered.

## Word count

`wc -w`: 2571 before, 2249 after. The target was at most 2250.

## Build

`rd/assemble.sh rd/T2`: exit=0, overfull=0, no undefined or multiply defined references, 38 pages. The page count is unchanged because the other chunks are still the merged versions. §3 and §4 still start on pp. 10 and 12, so the saving does not show at section level.
