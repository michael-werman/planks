# Decisions that span sections (all five editors must follow these)

The paper is `paper1/main_short.tex` at commit d298d2a. A copy is in `rd/ORIGINAL_d298d2a.tex`, where `rd` is this file's directory. It is split into chunks:

| Chunk | Original lines | Editor |
|---|---|---|
| c1 | 1–327 (preamble, abstract, §1) | E1 |
| c2 | 328–585 (§2–3) | E2 |
| c3 | 586–896 (§4) | E3 |
| c4 | 897–1269 (§5) | E4 |
| c5 | 1270–1744 (§6, §7, App. A–D) | E5 |
| c6 | 1745–end | protected (AI note, declarations, bibliography): nobody edits it |

Line numbers in the review reports and in `MERGED.md` refer to the original file.

## G1. One normalisation: K = binom(n,d), bounds on Kλ_d(n)

- Every bound on λ_d(n) or ρ(P) for large n is written for Kλ_d(n) or Kρ(P), with K = \binom nd (K_i = \binom{n_i}d for sequences). Never use n^dλ or n^dλ/d!.
- Asymptotically Kλ = n^dλ/d!·(1+o(1)), so every statement keeps its meaning.
- Bang's bound: Kλ_d(n) ≥ 1.
- Conjecture 1 becomes "For every d≥2, \liminf_{n\to\infty}\binom nd\lambda_d(n)\ge\frac\pi2."
- Delete "we normalise by n^d" (l. 66–67).
- **σ_d is renormalised** (no new letter): σ_d := \lim_n p_d(n)/\binom nd.
  - It exists and equals \sup_{n>d} d!\,p_d(n)/n^d ≤ 1. Proposition 3.1(c) must prove this from (b). Note that p_d(n)/\binom nd = (d!p_d(n)/n^d)·(n^d/(d!\binom nd)), and the last factor tends to 1 and is at least 1.
  - The old σ_d is the new σ_d divided by d!. Every σ_d bound changes:
    - seed (n_0,N_0) with n_0>d: σ_d ≥ d!N_0/n_0^d;
    - Haanpää seed: σ_2 ≥ 2·56/144 = 7/9;
    - simplex: σ_d ≥ d!(d+1)^{1-d} (as p_d(d+1)=d+1);
    - Prop. B-random: σ_d ≥ (1+o(1))/(2d\log d).
  - Old "σ_d d!" becomes new "σ_d", and old "σ_d ≤ 1/d!" becomes "σ_d ≤ 1".
- **Main Theorem (b):** \limsup_n \binom nd\lambda_d(n) \le \pi/(2\sigma_d), with:
  - \pi/(2\sigma_d) ≤ \frac{\pi(d+1)^{d-1}}{2\,d!};
  - \pi/(2\sigma_2) ≤ 9\pi/14 (≈2.02);
  - \pi/(2\sigma_d) ≤ (\pi+o(1))\,d\log d as d→∞.
- If σ_d = 1 and Conjecture 1 holds, then \lim_n Kλ_d(n) = π/2.
- **Barrier Theorem (b)** conclusion: \liminf_i \binom{n_i}d\rho(P_i) \ge \frac\pi2\sqrt{1-\delta^2}.
- Corollary 4.9: \liminf_i \binom{n_i}d\rho(P_i) \ge \frac\pi2.
- Corollary 4.7 (κ_d) is already stated for \binom nd λ.
- Open problems: "Does \lim_n\binom nd\lambda_d(n) exist?" and so on.
- **Flats (§6) keep their own normalisation** n^{(j+1)/(d-j)}. G1 is about hyperplanes only.

## G2. Statements whose wording is fixed across chunks

- **Main Theorem:** keep the lettering (a)–(d), because other sections cite "Main Theorem (a)/(b)/(c)/(d)". E1 may move the σ_d bounds out of (b) into a sentence after the theorem. E2 proves them in "Proof of the Main Theorem (b)", which must still exist.
- **Barrier Theorem:** keep (a) and (b). New (b) (E1 states it, E3 proves it):
  > (b) Let $n_i\to\infty$, $0\le\delta<1$, and let $P_i\subset\ball^d$ be $n_i$-point sets of which at most $o(n_i^{d/2})$ spanned hyperplanes are farther than $\delta$ from the centre. Then $\liminf_i\binom{n_i}d\rho(P_i)\ge\frac\pi2\sqrt{1-\delta^2}$.

  E1 adds right after the theorem, in prose: the hypothesis of (b) holds if at most o(√n_i) points of P_i are farther than δ from the centre. If all spanned hyperplanes pass within δ_i of the centre with \limsup δ_i ≤ δ, the conclusion still holds. E3's proof of (b) must contain short proofs of these two consequences, as the current proof does (l. 866–871). The "in particular … for every δ" clause is dropped from the statement; E3 may keep it as one sentence in the proof or drop it if nothing cites it.
- **Contraposition (B7).**
  - E1 deletes the "By contraposition …" paragraph (l. 178–183) and writes one sentence: "So a configuration beating either conjectured bound must have spanned hyperplanes bounded away from the centre (Remark~\ref{rem:barrier-contra})."
  - E3 creates `\begin{remark}[…]\label{rem:barrier-contra}` after Corollary 4.9 with the quantitative statement in the G1 normalisation. Suggested form: for every ε_0∈(0,1) there is δ_0=δ_0(d,ε_0)>0 such that every P⊂\ball^d with n>d points and ρ(P) ≤ (1−ε_0)\sin(\pi/(2K)) has a spanned hyperplane farther than δ_0 from the centre. Moreover, there are c=c(d,ε_0)>0 and n_1=n_1(d,ε_0) such that for n≥n_1 there are at least cn^{d/2} such hyperplanes.
  - For n=d+1 this is the simplex form. E3 writes a short proof: Barrier (a) for bounded n, Barrier (b) for n→∞, using K\sin(\pi/(2K)) < π/2.
  - The rename η_0→δ_0 and n_0(d,ε_0)→n_1 (G4) applies here.
- **Localisation:** E3 turns the run-in paragraph into a numbered lemma, `\label{lem:localisation}`.
- **λ₂(5) example** (B12):
  - E1 deletes the paragraph (l. 259–265) from §1.2 and leaves one sentence: "Clusters on a circle built from additive bases are not always best: a five-point cluster off a circle gives $\lambda_2(5)\le0.1705<\sin(\pi/18)$ (Section~\ref{sec:comp})."
  - E5 inserts the full example (coordinates, the p_2(5)=9 argument with \cite[Theorem~5]{GS}, the certificate link and "(As these points are not on a circle …)") into §7.1. Rewrite the last sentence as R6.2 suggests: "This does not settle whether angles with unequally spaced $d$-sums can beat $\pi/p_d(n)$, since the five points are not of the form of Lemma~\ref{lem:B-moment}."
- **"Status, flats and other bodies"** (B4):
  - E1 cuts it to about two sentences: Conjecture 1 is open even for d=2, Conjecture 2 for d≥4 (Table 1), and the order n^{-(j+1)/(d-j)} for flats (Theorem 6.1).
  - The "three kinds of triangle with ρ=1/2" sentence goes to Remark 5.3 (E4 adds it there, if it is not already there in substance).
  - The R_{d-1}(Ω), (6.1) and ellipsoid sentences are deleted from §1. E5 makes sure §6 says the corresponding things: §6 already does; check.
- **Computer proof of λ₃(4), told once** (B2, B26):
  - In §1 only Main Theorem (d) and a pointer.
  - E4 replaces §5.3's long outline with a short version (R6.4 has replacement text). It needs no test names (DOM/ORD/…) and no conditions (N)/(O1)–(O3)/(F), all of which are defined in App. C.
  - E5 merges the §7.1 bullet on Theorem 5.8 into App. C "The run" or removes the duplication.
- **Grid paragraph** in §6 (B28, l. 1327–1339): E5 moves it into App. D and leaves one sentence in §6.

## G3. Labels

- Do not rename or delete an existing `\label`: other chunks may cite it. If you remove an environment that carries a label, put the label on the text that replaces it.
- New labels are allowed: `rem:barrier-contra` and `lem:localisation` (E3); any others must start with your chunk prefix (`c1:`, `c2:` and so on).
- Theorem numbers will change. Cite by `\ref`, never by a hard number.

## G4. Renames (C1). Each applies in every chunk where the symbol occurs.

| Old | New | Where |
|---|---|---|
| m_0 (mean height, §4) | \bar t | §4 |
| δ_H, δ_F (mean height minus level, §4.2) | \Delta_H, \Delta_F | §4. The Barrier δ, δ_i keep δ. |
| η_0 (contraposition threshold) | δ_0 | goes with G2 |
| n_0(d,ε_0) | n_1 | goes with G2 |
| τ := t_k in Lemma 5.1 | α | §5 |
| sin(π/(2K)) =: s in §5.2 and App. C | s_K | §5.2, App. C. Keep the cluster scale s of §2 as s. |
| threshold w in the proof of Lemma 4.3 | a | if a is free there; otherwise pick a free letter and say so |
| P_0,…,P_5 in §5.1 and Figure 3 | Q_0,…,Q_5 | E4 also edits `paper1/figures/make_fig8_sixarc.py` and regenerates `fig8_sixarc.pdf` |
| grid G in App. D | \Gamma_M | App. D (G stays the largest gap) |
| μ in the proof of Lemma 2.1 | a free letter (κ′ suggested; check that κ is not already used nearby) | §2 |
| f_ε (§4.3) | w_ε (one name) | §4 |

## G5. Style (B3, C14)

- One reason per sentence. A causal sentence opens with "Since", not "As"; keep "as" for comparisons and limits. Split at ";" when the two halves are separate claims.
- Take proofs and justifications out of parentheses. At most one parenthetical per sentence, and no nested parentheses.
- Spelling:
  - British (normalise, centre);
  - "nonnegative", "noncollinear", "nonempty", "nonzero";
  - "$k$th" (not "$k$-th");
  - "$d$-subsets" (not "$d$-sets");
  - "that is" (never "i.e.");
  - no comma after "in particular".
- Do not change any mathematics except as stated in G1/G2. Constants, hypotheses and conclusions must stay equivalent. If you find a mathematical problem, do not fix it silently: report it in your CHANGES file.
- Do not add literature or citations from memory. Keep every existing \cite with its locator.
- Do not edit `paper1/macros.tex`. Do not add `\newcommand`s.
- Do not touch the c6 chunk: AI note, its TODO comments, declarations, bibliography.
- Keep author TODO comments (`% TODO (author)…`, `% TODO verify ref…`) where they are, unless the text they annotate moves; then move the comment with the text.
- All repository links (`\href{https://github.com/michael-werman/planks/...}`) must use the commit `25182226890ddd64eb45a8ee069fd6291a95b0c2` (A12). The cited folders are unchanged from their old commits to this one; this was checked with git diff.
- The paper is currently 35 pages; the target is about 28–30. Prefer cutting repetition to adding text. Where a reviewer gives replacement text, use it, adapted to G1–G4.
