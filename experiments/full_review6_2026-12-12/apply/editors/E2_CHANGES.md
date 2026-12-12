# E2: chunk c2 (original lines 328–585, §2 constructions and §3 additive bases)

File: `rd/E2/override_c2_constr_additive.tex`.

## Items

- **A4**: done. Convention, stated once, in Lemma `lem:B-moment`(b). Details are under "Cross-chunk notes" (for E1).
- **A11 (R2.32)**: done. The undefined `R` in the proof of Lemma 2.1(ii) is now `r`, introduced as "Let $r>0$".
- **A13 (R2.12)**: done. The proof of Lemma 2.2 now checks that $c^F$ is the affine dependency and that $w_F\ne0$ before it applies Lemma 2.1. The first equality of (2.1) is proved in the proof, and the paragraph before the lemma points to it. $\max_k|x_k|$ is now $\max_{k\in F}|x_k|$.
- **B1 (§3)**: done, as in G1.
  - Prop 3.1(c) now states $\sigma_d=\lim p_d(n)/\binom nd$, and that this equals $\sup_{n>d}d!\,p_d(n)/n^d\le1$, with a new proof.
  - Lemma 3.2: $\sigma_2\ge7/9$.
  - Prop 3.4: $\sigma_d\ge(1+o(1))/(2d\log d)$.
  - Main Theorem (b) proof: $\limsup\binom nd\lambda_d(n)\le\pi/(2\sigma_d)$, with $\pi/(2\sigma_d)\le\pi(d+1)^{d-1}/(2\,d!)$, $9\pi/14$ for $d=2$, and $(\pi+o(1))\,d\log d$.
  - The remark is in the new normalisation.
- **B3**: done in this chunk. One reason per sentence, causal "Since", splits at ";", parentheticals removed. No causal "As" is left.
- **B13 (R2.1)**: done, adapted. The mechanism (arguments add, partial fractions) now comes before the formulas.
  - (2.1) now reads $w_F=\dots$.
  - $c^F_k$ is given inline, not as a new display, to save space.
  - A chord-rule sentence is added for $d=2$ (R6.6).
- **B14**: done, except the move of the general-$j$ lemma to an appendix, which the task excluded.
  - Base points, lifts and affine dependency are defined inside the lemma.
  - $R_{E_0}$ and $\phi_*$ are displayed.
  - (iii) is split into (iii) (covering radius) and (iv) ($\phi_*=G/2$ for $j=d-1$).
  - The scaling remark on $c$ is moved to the start of the proof.
  - The R6.6 sentence is added before the lemma.
- **B15 (R2.4, R6.4)**: done. Lemma 2.2 is itemised as (a)–(c). "Identify $\mathbb C$ with $\R^2$" and the run-on "with weights … in Lemma" are gone. The set-up of $y_k(s)$ stays: it defines the configuration.
- **B16**: done.
  - §3 has an opening paragraph (R2.5, in the G1 normalisation, and it says a seed is relative to the fixed $d$).
  - The hypotheses of Lemma 3.3 are labelled (H1)–(H3) and used throughout.
  - The idea paragraph says what (H3) does (R7.27).
- **B17**: done. Remark 3.5 is now after the proof of the Main Theorem (b) and has 3 sentences (R6.8 and R2.8, merged). The proof is itemised (R2.9).
- **C1 (§2 rows)**: done.
  - $\mu\to\kappa'$ ($=s\kappa$) in the proof of Lemma 2.1. $\kappa$ is the coefficient in the same proof, and $\kappa'$ is deliberately its rescaling.
  - $R\to r$.
  - R2.25: one name, "affine dependency $c^F$". "Divided-difference weights" is used once, as the name of the formula. The proof writes $c_i=c^F_{k_i}$.
- **C9**: done.
  - Prop 3.1 has a title and no unused $l_j$ (R2.15).
  - Lemma 3.2: the attribution sentence is moved before the lemma (R2.17), and the first sentence of the proof is rewritten (R2.18).
  - Corollary 2.3: the statement is reworded (R2.13), the independence argument is reordered, and a sentence before it relates it to the Construction Theorem (R2.14).
  - "Closer to 1" is replaced by explicit $O(\cdot)$ (R2.21).
  - The Step 3 chain is displayed (R2.22).
  - Lemma 2.1 uses "the $j$-flat through" (R2.28).
- **C14 (in chunk)**: done. "$d$-sets" becomes "$d$-subsets" in the idea paragraph. There is no comma after "in particular" (G5). R7.31 is covered by the Lemma 2.2 rewrite. R7.32 (first bullet) and R7.33 ("Putting $\mu$") are done.
- **R2.1–R2.33**:
  - Done: 1, 2 (but the scaling remark goes to the proof, per R6.6), 3, 4, 5, 7, 8, 9, 10, 11 (in Lemma 2.2(b)), 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 28, 30, 31, 32, 33.
  - 29: done twice over. The subsection is renamed "Clusters", and the lemma is renamed "Limits of cluster flats". Labels are unchanged.
  - 6: partly. B2 says to keep the cluster picture in §1.2 and §2.2 only, so the bridging paragraph was cut to one pointer plus the R6.6 sentence.
  - 26: partly. The angle notation stays in the §2 opening, since §1 Notation is E1's chunk, but it now reads "the line $\R y$", not "a line through the centre". The R2.26 roadmap is cut to one sentence, for length.
  - 27: partly. G4 governs: $\mu\to\kappa'$ and $R\to r$. $\kappa$ is not renamed to $\gamma$.
  - 19: skipped (see "Problems found").
- **R6.6**: done, as listed under B14 and B13.
- **R6.4 (Lemma 2.2)**: done, as listed under B15.
- **R6.8 (Remark 3.5)**: done, as listed under B17.
- **R7 in my range**: 27, 30.2, 31, 32 (first bullet), 33 (first bullet), 35 and 43 are done. R7.45's $\kappa$ versus $\kappa_d$ is left alone: it is local, and G4 suggests $\kappa'$.
- **Not done, as instructed**:
  - the Lemma 3.2 table and the proof of Prop 3.4 stay in the text, tightened: the table now has two column groups with the same 36 entries, and the existence argument of Step 1 is shorter;
  - the hypothesis $d\ge3$ is unchanged.

## Changed proofs and statements

- **lem:B-lemma2-flats**
  - Statement: restructured, with the same mathematics.
    - Base points, affine dependencies and lifts are defined inside it.
    - $\mathcal M_s$ and $L_w$ are defined before (i). $L_w$ is written $\R^{j-1}\times\R w$, the same set as $E_0\oplus\R(0,w)$.
    - (iii) is split, and the old last sentence of (iii) is the new (iv): for $j=d-1$, $\phi_*=G/2$, with "largest gap" defined inline.
    - The parenthetical "$c$, and so $w$, is determined up to a factor …; for $j=1$, $c$ is a multiple of $(1,-1)$" is moved to the proof.
  - Proof of (i): now says explicitly that the kernel of $\beta\mapsto\sum\beta_it_i$ on $\Lambda$ is one-dimensional, hence the line of affine dependencies. This proves the "form a line" claim of the statement; before, it was implicit.
  - Proof of (ii): the three-line aligned chain is replaced by stating $\dist(x,\mathcal M_s)=|(I-\Pi_s)(x-y_0)|$ and $\dist(x,L_w)=|(I-\Pi_0)(x-p)|$, giving their vector difference and then the same final bound. The triangle-inequality step is now implicit in "difference of these two vectors". A referee may want it back.
  - Proofs of (iii) and (iv): wording only.
- **lem:B-moment**
  - Statement: itemised as (a)–(c).
  - (b) now includes the formula $c^F_k$ and a new sentence: $L_{w_F}=\R^{d-2}\times\R w_F$ meets $E_0^\perp=\{0\}\times\mathbb C$ in $\R w_F$ and has normal direction $\frac\pi2-\sum\theta_k$ mod $\pi$ there. This is new stated content, but immediate.
  - Proof: reordered (A13). It now states $|y_k(s)|^2<\frac12+s^2\le1$ (the old text said $\le1$).
- **Construction Theorem (proof only)**: cites Lemma 2.2(c). It adds the reason why the $\theta_k$ lie in $(0,\pi)$ and that $l$ runs over $\Z_N$. Otherwise wording only.
- **cor:simplex**
  - Statement: reworded; equivalent.
  - Proof: the same argument. The independence part is reordered (reduce to one $s$ first, then contradiction for small $s$), and it now cites Lemma 2.2(a),(c).
- **prop:B-blowup**
  - (a): wording only.
  - (b): the hypothesis no longer names the seed elements $\{l_1,\dots,l_{n_0}\}$. A one-sentence idea of the Appendix A proof is added after "(b) is proved in Appendix A".
  - (c): **renormalised (G1)**. It now states $\sigma_d=\lim_n p_d(n)/\binom nd=\sup_{n>d}d!\,p_d(n)/n^d\le1$. The new proof:
    1. by (b), $\liminf d!p_d(n)/n^d\ge S:=\sup_{m>d}d!p_d(m)/m^d\ge\limsup$;
    2. $S\le1$ by (a) and $\binom nd\le n^d/d!$;
    3. $p_d(n)/\binom nd$ is $d!p_d(n)/n^d$ times $\prod_{i<d}(1-i/n)^{-1}\to1$.

    The new $\sigma_d$ is $d!$ times the old.
- **lem:B-seed**
  - Statement: $\sigma_2\ge2\cdot56/144=7/9$ (was $7/18$, in the old normalisation).
  - Proof: the first sentence is rewritten, with the same content.
  - Table: reformatted into two column groups with the same 36 entries. I rechecked by exact integer computation: the entries are distinct, they are exactly the 36 residues not of the form $0+b$ or $1+b$, and the $0+b$, $1+b$ sums give 20 residues, with overlap $\{44\}$.
  - The last line now says "since $12>2$".
- **lem:B-random**: the hypotheses are labelled (H1)–(H3), with the same inequalities. "(for this $d$)" is dropped from the statement; the §3 opening now says that seeds are relative to the fixed $d$.
- **prop:B-random**
  - Statement: $\sigma_d\ge(1+o(1))/(2d\log d)$ (was $\sigma_d\,d!\ge\dots$). The content is the same under G1.
  - Proof:
    - Step 1 assumes $d\ge55$ explicitly. It still checks $\delta\le\frac14$ and $1+2\delta\le\frac32$, and the existence of the largest $N$ (the same argument, shorter).
    - Step 2 cites (H1)–(H3). The $o(1)$ claims are justified explicitly: $1+2\delta=1+O(1/\log d)$, $\log4=O(1)$, and $d^2/(2n_0)=O(1/(d(\log d)^3))$.
    - Step 3 is displayed, without $d!$ on the left.
- **Proof of the Main Theorem (b)**: rewritten in the $\binom nd$ normalisation and itemised. The same three bounds, renormalised: $\sigma_d\ge d!(d+1)^{1-d}$, $\sigma_2\ge7/9$, and $1/\sigma_d\le(2+o(1))d\log d$.
- **Remark "Origin of the factor 2"** (unlabelled)
  - Moved after the proof and cut to 3 sentences.
  - The speculative sentence on $n_0=d^{2+o(1)}$ and the sharper concentration argument is removed.
  - The clause "$\sigma_d=1/d!$ would give the conjectured value" is removed. G1 puts the $\sigma_d=1$ statement in §1.

## New labels and removed environments

- New labels: none. (An interim `c2:eq-cF` was removed again.)
- Removed environments: none. All labels are kept: `sec:upper`, `sec:clusters`, `sec:hyperplanes`, `lem:B-lemma2-flats`, `eq:pf`, `lem:B-moment`, `cor:simplex`, `sec:pd`, `prop:B-blowup`, `lem:B-seed`, `lem:B-random`, `prop:B-random`.
- Retitled:
  - subsection `sec:clusters`: "Clusters shrinking towards a flat" becomes "Clusters";
  - Lemma `lem:B-lemma2-flats`: becomes "Limits of cluster flats";
  - Prop `prop:B-blowup`: gets the title "Basic facts and blow-up".

## Cross-chunk notes

- **E1 (§1.2), A4 convention.**
  - Identify $E_0^\perp=\{0\}\times\R^2$ (with $E_0=\R^{d-2}\times\{0\}$, the flat $E$) with $\mathbb C$.
  - The *direction* of a nonzero $w\in\mathbb C$ is $\arg w$ mod $\pi$.
  - $w_F$ lies **in** the limiting hyperplane $L_{w_F}=\R^{d-2}\times\R w_F$. It spans the trace line $L_{w_F}\cap E_0^\perp=\R w_F$, and its direction is $-\sum_{k\in F}\theta_k$ mod $\pi$.
  - The limiting hyperplane's **normal** direction in $E_0^\perp$ is that rotated by $\pi/2$, that is, $\frac\pi2-\sum_{k\in F}\theta_k$ mod $\pi$.
  - This is stated in Lemma `lem:B-moment`(b), so §1.2's "normal direction $\frac\pi2-\sum\theta_k$ in $E^\perp$" is consistent, and E1 may cite "Lemma 2.2(b)".
  - For $d=2$ the chords are the traces, so they have direction $-\sum\theta$.
- **E1, chord rule (R6.6).** §2.2 now ends: "the lift $a_k=\sin\theta_k e^{-\mathrm i\theta_k}=-\frac{\mathrm i}2+\frac12e^{\mathrm i(\pi/2-2\theta_k)}$ lies at angle $\frac\pi2-2\theta_k$ on the circle about $-\frac{\mathrm i}2$ through the centre". E1 can delete "and the chord rule gives these directions directly" from §1.2 or point to §2.2.
- **E1, angle notation.** The definition of $\angle(x,y)$ and $\angle(x,\R y)$ is still at the start of §2 (R2.26 wanted it in §1 Notation). If E1 moves it to Notation, the sentence in §2 should be deleted.
- **E1, other.**
  - §1.2 must define the new $\sigma_d$ as G1 says. Prop 3.1(c) now proves exactly "$\sigma_d=\lim p_d(n)/\binom nd=\sup_{n>d}d!p_d(n)/n^d\le1$".
  - Seed bounds in §1.2 are $\sigma_d\ge d!N_0/n_0^d$, and Haanpää gives $7/9$.
  - "Largest gap" is now also defined in Lemma 2.1(iv).
- **E5 (§6).**
  - Theorem 6.1(c) has "$\limsup_nn^d\lambda^{(d-1)}_\Omega(n)\le\pi R_{d-1}(\Omega)/(2\sigma_d)$". Under the new $\sigma_d$ this must become $\pi R_{d-1}(\Omega)\,d!/(2\sigma_d)$, or be written as $\limsup\binom nd\lambda\le\pi R/(2\sigma_d)$.
  - In its proof (orig. l. 1362), "$p_d(n)/n^d\to\sigma_d$" becomes "$d!\,p_d(n)/n^d\to\sigma_d$" (or "$p_d(n)/\binom nd\to\sigma_d$").
  - Orig. l. 1350: "$\pi/(2\sigma_d)\le\frac\pi2(d+1)^{d-1}$ (the Main Theorem (b))" is now $\pi/(2\sigma_d)\le\pi(d+1)^{d-1}/(2\,d!)$. Its comparison with $U_{d,d-1}=(2d)^d$ is in the $n^d$ normalisation, so a $d!$ is needed there.
  - Orig. l. 1356: "By that lemma and its proof" can become "By Lemma~\ref{lem:B-moment}(a),(b)" (R2.4).
  - Orig. l. 1360: the use of $\phi_*=G/2$ is now Lemma 2.1(iv), so write "Lemma 2.1(iii),(iv) for $\Omega'$".
  - Orig. l. 1296 ($R_{E_0}$ in (iii)) and App. D l. 1727, 1738 ((iii) for general $j$) are still correct.
- **E5 (§7, Open problem `op:sigma`).**
  - "Is $\sigma_d\,d!$ bounded away from 0" becomes "Is $\sigma_d$ bounded away from 0".
  - "$\limsup n^d\lambda_d(n)=\Theta(d!)$" becomes "$\limsup\binom nd\lambda_d(n)=\Theta(1)$".
  - "$\sigma_d\,d!\le1$" becomes "$\sigma_d\le1$".
  - "upper bound below $\frac12$ for $\sigma_2$" becomes "below $1$".
- **E5 (App. A).** Prop 3.1(b) no longer names the seed elements. App. A (its "Idea" and its proof use $l_j$) should start: "Let $\{l_1,\dots,l_{n_0}\}\subset\Z_{N_0}$ be the seed" (R2.15). App. A still proves $\liminf p_d(n)/n^d\ge N_0/n_0^d$, which is exactly the unchanged statement of (b).
- **E5 (App. B).** The hypotheses of Lemma 3.3 are now (H1)–(H3). App. B should cite them where they are used:
  - $\mu\ge(1+2\delta)\log(2N)$ is (H1), used for $n_0\ge2d$ and in the final exponent;
  - $n_0-d+1\ge\mu d^2/\delta$ is (H2);
  - $\binom{n_0}2/N<\frac12$ uses (H3).

  Also "$d$-sets" becomes "$d$-subsets" (orig. l. 1569, 1572; R7.35).
- **All.** The title of Lemma 2.1 changed. No other chunk quotes the old title.

## Problems found

- **R2.19 / D1 ($d\ge3$ in Lemma 3.3)**: I could not find where the proof in App. B uses $d\ge3$, so I left the hypothesis and added nothing. Every step I checked holds for all $d\ge1$:
  - $n_0-d+1\ge4\log2\cdot d^2\ge d+1$;
  - Bernoulli with $d/(n_0-d+1)\le1$;
  - the overlap count;
  - Suen with $\delta\le\frac14$;
  - $\binom{n_0}2/N<\frac12$ from (H3).

  The hypothesis may be superfluous. Removing it is the author's call, and it is only applied for large $d$ anyway.
- No mathematical error found. The new proof of Prop 3.1(c) and the renormalised constants were checked by hand. $9\pi/14\approx2.0196$ and $e^4\approx54.6<55$ were checked in floating point.

## Build

`assemble.sh rd/E2`: `exit=0`, `overfull=0`, no undefined or multiply-defined references, `pages= 36`.

The baseline (all original chunks) builds to 35 pages. My chunk is about half a page longer: §4 now starts about halfway down p. 12, not at its top, and the overflow pushes the end of the paper onto a 36th page. The extra length comes from the requested additions: the §3 opening, the itemised Lemmas 2.2 and 3.1, the (H1)–(H3) display, the itemised proof of Main Theorem (b), and the R2.1 explanation. The cuts (Remark 3.5, the bridging paragraph, the compact table, the shorter Lemma 2.1(ii) proof) offset part of it.
