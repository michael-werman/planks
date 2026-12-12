# T1: tightening of chunk c1 (preamble, abstract, Section 1)

File: `rd/T1/override_c1_intro.tex`. Preamble and abstract are unchanged.

## Cuts by location

- §1 opening: "in which each plank is centred on a hyperplane spanned by d of the points" became "with each plank centred on a hyperplane through d of the points".
- Notation: dropped the display for ρ(P). It repeated the general definition of covering radius given in the previous sentence. "ρ(P) is the covering radius of H_P, with ρ(P)=∞ if …" stays.
- §1.1: merged the "So the question is where Kλ lies between 1 and K sin(π/(2K))" paragraph into the pencil paragraph. Its content was the previous sentence ("a factor π/2 worse"). The conjecture sentence follows directly.
- §1.1 "Why only": "One might guess that the inscribed regular simplex is extremal. This holds for d=2 but fails for d≥3" became "The inscribed regular simplex is extremal for d=2 but not for d≥3". The proof is unchanged.
- §1.2, second paragraph: removed two passages that repeat §2.2:
  - the parenthetical "(In Lemma 2.2 this trace is spanned by w_F; the normal … π/2−Σθ_k)". Lemma 2.2(b) states this.
  - the sentence on the d=2 point θ_k lying on a circle through the centre at angle π/2−2θ_k. This is stated after (eq:pf) in §2.2.

  The chord rule definition stays, because §2.2 cites it.
- Figure 1 caption: dropped "at s=0.3, ρ≈0.49 (floating point)". "This is the construction of Corollary" became "This is Corollary".
- Figure 2 caption:
  - the parenthetical became a clause;
  - dropped "with all gaps π/6" (this is what "regular pencil" means) and "so ρ→sin(π/12)";
  - "In the notation of Section 1.2" became "In Section 1.2's notation".
- §1.2 p_d paragraph: shortened the b_k → θ_k sentence. The formula θ_k=πb_k/N+θ_0 and G=π/p_d(n) are kept, as the lead asked.
- §1.2 open question: "angles whose d-sums are not equally spaced" became "unequally spaced d-sums".
- §1.2 σ_d paragraph: moved the examples σ_d ≥ d!(d+1)^{1−d} and σ_2 ≥ 7/9 (Haanpää's seed) into the sentence after the Main Theorem, which already restated them as bounds on π/(2σ_d). They are now given once, as "since p_d(d+1)=d+1" and "by Haanpää's seed (12,56)~\cite{Haanpaa} (Lemma B-seed)". The \cite is kept with no locator, as before. The definitions of p_d(n), σ_d, seed (n_0,N_0) and largest gap G all stay in §1.2, as the lead asked, as does σ_d ≥ d!N_0/n_0^d.
- After the Main Theorem: dropped "Since σ_d ≤ 1, it is at least the conjectured π/2" (immediate). The G1 sentence "if σ_d=1 and Conjecture 1 holds, then lim = π/2" stays.
- Near-central barrier:
  - dropped the pre-theorem sentence "The conjectured bounds hold for such sequences, and this is a barrier for constructions". Its content is now said once, after the theorem.
  - shortened "So, in the limit, near-central sequences, such as clusters near a flat through the centre (Section 1.2), cannot beat … for n=d+1 … as n→∞" to "So near-central sequences cannot beat the bound of Conjecture 2, by (a), nor that of Conjecture 1, by the previous sentence with δ=0".
  - removed "We derive both parts of the Barrier Theorem from [GKP, Cor. 1.15] via Proposition 4.10 (Section 4.3); part (a) also follows from the zone theorem by compactness". The derivation is stated in §4.3's opening and in Contributions, where `\cite[Corollary~1.15]{GKP}` remains with its locator. The compactness remark is no longer proved anywhere, since §4.3 dropped it; see below.
  - kept: the two consequences (G2), the clusters-behind-(b) sentence and the `rem:barrier-contra` sentence (G2).
- Table 1:
  - the upper-bound cell lost the weakest line, π/(2σ_d) ≤ π(d+1)^{d−1}/(2d!), which is in the text after the Main Theorem. It is now two lines, with the d=2 and d→∞ bounds.
  - the caption lost "with κ_d as in Cor. 4.8 and σ_d as in Section 1.2". The Source column already points to Cor. 4.8.
- Frankl–Maehara: "These central lines" became "These". "; unlike Conjecture 2, this concerns lines spanned by clusters" became ", which concerns lines, unlike Conjecture 2". The source hedge "defined through orthogonal projections" is kept.
- Contributions:
  - (i): dropped "Main Theorem (a), that is,".
  - (v): dropped "for restricted additive bases (distinct summands)". "With distinct summands" is still in the clause.
- Organisation: cut to the section list. The per-part pointers (which Main Theorem part is proved where) repeated the paragraph after the Main Theorem.

## Statements or proofs changed beyond trivial wording

- No theorem, conjecture, lemma or proof statement was changed. Main Theorem, Barrier Theorem, Construction Theorem and Conjectures 1 and 2 are verbatim.
- Prose claim removed: "part (a) [of the Barrier Theorem] also follows from the zone theorem by compactness". E1 warned that §4.3 no longer contains this argument (E3 dropped it), so in v1 it was an unproved remark. If the author wants it back, §4.3 needs one sentence of proof.
- Prose claim moved: the σ_d lower bounds d!(d+1)^{1−d} and 7/9 (old §1.2) are now stated only as the equivalent π/(2σ_d) bounds after the Main Theorem, with their sources. The mathematics is the same.

## Word count

- Before: 3007 (`wc -w`, including the about 90 words of author TODO comments, which cannot be cut).
- After: 2774. This is 124 above the target of 2650.

I stopped there. What remains is required content (G1/G2 sentences, the consequences of the Barrier Theorem, the roadmap), the definitions T2 relies on, related work with citations, and the protected TODO comments. Further cuts would remove content, for example the "Why only" simplex argument, the related-work paragraphs, or the abstract's message.

## Build

`rd/assemble.sh rd/T1`: exit=0, overfull=0, no undefined or multiply defined references, 38 pages. Other chunks are still the v1 versions. Section 2 now starts on p. 6, against p. 7 in MERGED_v1, so §1 is about two thirds of a page shorter.

Note: I also ran `assemble.sh` once on `rd/MERGE` by mistake. It only rebuilt that folder's build output from its unchanged override files.
