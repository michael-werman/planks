# E5: changes to chunk c5 (original lines 1270–1744)

File: `rd/E5/override_c5_flats_open_app.tex`.

## Items

- **A6** done. Theorem `thm:flats` now opens with "Let Ω ⊂ R^d be compact with nonempty interior and 1 ≤ j ≤ d−1, with ρ_{Ω,j}, λ^{(j)}_Ω, |Ω|, ω_k and R_j(Ω) as above" (R7.2 wording). MERGED says "compact convex body"; that would be wrong, since only the lower bound in (c) needs convexity, so I did not use it.
- **A12** done. Every repository link in c5 uses commit 25182226890ddd64eb45a8ee069fd6291a95b0c2: the repository root, `certificates/`, `paper1/COMPUTATIONS.md`, `certificates/second_moment/`, `certificates/lambda2_five/cert_lambda2_five.py` and `certificates/lambda3_four/`. Before switching, I checked that each path exists at that commit and that `git diff` from the old commits (f9e4144, 0fd60f3, d9f6e6a) is empty for these folders. `sec:comp` now says: "All links to files in this paper point to commit `2518222` of the repository …".
- **A14** done, but differently from R7.42. The parenthetical that cited the inequality "of Section sec:intro" is gone from op:dim (B2/R6.4; lead note (a)). op:dim now only states the problem, plus the "progress" sentence and the planar hint. The pointer to `Remark~\ref{rem:barrier-contra}` is in op:stability(i) instead (lead note (b)): "by Remark rem:barrier-contra, sets beating it need many spanned hyperplanes far from the centre".
- **B1** done.
  - §7: Conjecture 1 is written as liminf C(n,d)λ_d(n) ≥ π/2, the progress target as liminf C(n,2)λ_2(n) > κ_2, op:limit as lim C(n,d)λ_d(n), and op:stability's hypothesis as C(n,d)(ρ(P_n) − λ_d(n)) → 0.
  - op:sigma: "Is σ_d bounded away from 0 … then limsup C(n,d)λ_d(n) = Θ(1)", "σ_d ≤ 1 comes only from p_d(n) ≤ C(n,d)", and "no asymptotic upper bound below 1 for σ_2". With the renormalised σ_d, the old 1/2 becomes 1.
  - Theorem 6.1(c) also had to move to the K normalisation, because σ_d is renormalised. See "Changed statements".
- **B2** done. The §7.1 bullet on Theorem `thm:tetra` is now a single pointer: "proved by an exact branch and bound with an independent second implementation; the method and the run are described in Appendix C". The run statistics appear only in Appendix C, "The run". op:simplex no longer repeats the computer-proof facts beyond "out of reach of the computer search of Appendix C".
- **B12** done. The λ_2(5) example is now a paragraph of `sec:comp`, "The bound λ_2(5) ≤ 0.1705". It contains the coordinates (displayed), the p_2(5)=9 argument with \cite[Theorem~5]{GS} and the certificate link at the unified commit. Its last sentence is the G2/R6.2 wording. I checked by hand that the 2-sums of {0,1,2,4,7} cover Z_9.
- **B28** done.
  - The section now opens by saying it is self-contained and that only the exponent is determined.
  - The setup is restated cleanly (R5.7).
  - The hypotheses are now inside the theorem.
  - The grid paragraph is in Appendix D as "Idea" (shortened). §6 keeps one sentence ("Constructions").
- **B29** done.
  - Each problem is now one question with at most about two sentences of context.
  - op:limit moved to the end of "The conjectures".
  - Problem 4 is cut to (i), (ii) and one sentence (R6.8).
  - §7.1 is now its own section, `\section{Computations}\label{sec:comp}` (Section 8), before `\appendix`. It contains the computer-dependence list, the λ_2(5) paragraph and the simplices paragraph.
  - §7 is renamed "Open problems".
- **B30** done. The Outline now has a test table (test, name, conclusion). The test names are taken from the code comments in `cert_lambda3_four.py`: domain, order, infeasible, witness point, window. (F), (N) and (O1)–(O3) are gathered in one list, and (O3) is now its own item. The normalisation steps are numbered (i)–(iv). The rounding rule now states exactly which quantities are irrational: s_K and the Euclidean norms. I checked this against `exact.py` (`sqrt_up`, `S_LO`/`S_HI`).
- **C1** done.
  - In App C, s → s_4, defined as "K=4 and s_4 = sin(π/8), the value of s_K = sin(π/(2K)) for K=4" (E4's request).
  - In App D, the grid 𝒢 → Γ_M.
  - R5.39: the orthogonal matrix Q in §6 and App D → V. U clashes with U_{d,j}, and Q_0 with the renamed points Q_0…Q_5 of §5.1. V_J exists only in App A.
  - R5.39: the triple T in INF → a set L of three indices. τ would clash with τ_k in WIN.
  - R5.39: the seed index j in App A is not renamed. It occurs about 20 times and is local to App A, so the rename is not "convenient".
- **C8** done.
  - The Gamma aside in Remark 6.2 is deleted.
  - The ellipsoid remark is cut to two sentences, and it keeps its label.
  - "The ball." is no longer a paragraph; it is the first sentence of Remark `rem:flats-lower`, with its short proof (R5.33).
- **C12 / R5.1–40.**
  - Done: all of R5.1–7, 9–20, 22–33 and 35–40, and the appendix retitling.
  - R5.8: done as R6.8 asks. The commentary is cut, not moved, and n^d(ρ−λ) is now in the C(n,d) form.
  - R5.9: adapted to the K normalisation. The near-central parenthetical is dropped (R6.4).
  - R5.17: the whole of §7.1, including "Simplices", is in the new section; I did not split it.
  - R5.21: partly. The Gamma digression is deleted. I did not use the cases display, because it overflows. The sources now follow the definition in one sentence, with every \cite and locator kept.
  - R5.34: done within the two-sentence version. It says "ellipsoid" and why relative width equals half-width in B^d.
- **C14** done in c5.
  - "Since" now opens causal sentences.
  - d-sets → d-subsets.
  - k-th/j-th → kth/jth.
  - Box "half-widths" → "half-side lengths" (R7.40).
  - Parentheticals are split.
  - The "which" antecedent is fixed (R7.25).
- **R6 rec. 4** done: the grid and the computer proof.
- **R6 rec. 8** done: the Remark 6.2 aside, the ellipsoid remark, "The ball" and Open Problem 4.
- **R6** p. 27, the COMPUTATIONS.md path is now "its file paper1/COMPUTATIONS.md" in the named repository.
- **R7.**
  - Done: 2, 22, 25, 40 and 41.
  - Superseded: 42 (see A14).
  - Also done in range: 12 (via s_K), 29.7, 29.10, 29.11, 29.15, 32 (lines 1626 and 1680), 33 (line 1440 is gone), 35 (lines 1496, 1569 and 1572) and 37.
- **Second-moment certificate.** Listed in `sec:comp`, "Confirmation only": "`check_one_case.py` in certificates/second_moment/ (link)", for Proposition `prop:alld` and Corollary `cor:bang-large-n`.
- **(H1)–(H3).** Appendix B cites them where each is used: (H1) for μ ≥ log 2 and in Suen's step, (H2) for n_0 ≥ 2d and for the bounds on δ̄ and Δ̄, and (H3) for distinctness.

## Changed proofs and statements

- **Theorem `thm:flats`.**
  - Hypotheses are added to the statement (as above).
  - (c) is now in the K normalisation: limsup_n C(n,d)λ^{(d-1)}_Ω(n) ≤ πR_{d-1}(Ω)/(2σ_d), with the renormalised σ_d. This is equivalent to the old limsup n^dλ ≤ πR/(2σ_old), since σ_new = d!σ_old and n^d ~ d!C(n,d).
  - In the lower bound of (c), "for all n ≥ d" now sits with the convexity hypothesis (R5.18). The derived "hence n^dλ ≥ d!W/2" is dropped, because it is the same bound in the old normalisation.
- **Proof of (c).**
  - The upper bound now ends with C(n,d)λ ≤ πR·C(n,d)/(2p_d(n)) and p_d(n)/C(n,d) → σ_d > 0.
  - The θ_k are described as "distinct θ_k whose d-sums have largest gap π/N mod π, as in the proof of the Construction Theorem". The justification "(base points on a moment curve … affinely span R^{d−2})" is replaced by "By Lemma B-moment(a),(b)", to match E2's itemised Lemma 2.2.
  - The limit bound now cites Lemma B-lemma2-flats "(iii) and (iv)", since E2 split φ_* = G/2 into item (iv). The general-j citations of (iii) in §6 and App D stay (iii).
  - The rest is wording only.
- **Sentence after the proof of (b)** (not an environment). It is recomputed for the new normalisation: (c) gives limsup n^dλ ≤ d!πR/(2σ_d) ≤ (π/2)(d+1)^{d-1}R, using σ_d ≥ d!(d+1)^{1−d}. The constant is the same as before.
- **Remark `rem:flats-lower`.**
  - It now begins with R_j(B^d) = 1 and that proof, moved from "The ball".
  - The aside "For j=1 the Gamma expression exceeds 1 … below Bang's constant 1" is deleted.
  - The sources are attached to the definition of β_{d,j}.
  - Otherwise wording only.
- **Remark `rem:ellipsoid`.** Cut to two sentences, with the same claim. The justification is shortened to "Φ preserves affine independence and the ratios of distances between parallel hyperplanes". The final sentence on equal Euclidean widths ("the problem in C becomes one in B^d with half-widths depending on the normal direction") is deleted.
- **Open problems.** op:dim, op:stability, op:limit and op:sigma are restated in the K normalisation (B1).
  - op:dim drops the claim that the conjecture holds "for the clusters of Section 2 at fixed n as s→0". In the K normalisation this is not literally true: there Kρ → K sin(π/(2K)) < π/2. It now points to rem:barrier-contra.
  - op:stability drops the [JP] equality-case remark, the remark on the proof of Lemma `lem:second-moment`, and the averaging remark ("that lemma never gives more than ρ ≥ π/(2k)").
  - op:flats now says "holds for j=1,2 (and, by Bang, for j=d−1)", and adds the example values √2 and 6√2 for d=3, j=1. I checked these: ((j+1)!β)^{1/(d−j)} = √2 and U_{3,1} = √2·6.
- **Proposition `prop:B-blowup`(b), proof in App A.**
  - The surjectivity of χ_J is now argued as "gcd(det V_J, M) = 1, so V_J is invertible mod M, so some z has V_J z ≡ (w,…,w)". The explicit adjugate formula is no longer used there (R5.28). The same mathematics.
  - The final bound is displayed, with the two cases n ≤ N_0M and n > N_0M written out.
  - t_j is removed.
  - The coprimality argument uses k, k'.
  - The idea paragraph is rewritten (R5.15).
  - Set-up now begins "Let {l_1,…,l_{n_0}} ⊂ Z_{N_0} be the seed (n_0,N_0), with distinct l_j", because E2's Proposition (b) no longer names the elements.
- **Lemma `lem:B-random`, proof in App B.**
  - Reordered (R5.29). The fact that 1 − (δ/2)e^{2δ} > 0 is stated before the Suen chain, which is now displayed.
  - (H1)–(H3) are cited explicitly.
  - Wording only otherwise.
- **Theorem `thm:tetra`, App C.**
  - The conditions are restated as a list. (F) is now "for each set L of three indices …", which is the same condition.
  - Normalisation steps (i)–(iv) are as before.
  - WIN spells out c_k = ζ_k u_{ι(k)}, τ_k = s_K + ζ_k m_{ι(k)} and the index match with (5.3).
  - The rounding rule is restated (R5.3). It says that p^0, u_i^0, m_i^0 and h are rational, that s_K and the norms are the only irrational quantities, and that these are bounded on the safe side. This describes the program more precisely; I verified it against `exact.py`.
  - The termination rule is reworded (R5.13).
  - "The run" lists the counts in the order DOM, ORD, INF, WIT, WIN.
  - "Each log records the SHA-256 hashes of the scripts it ran" replaces "(the independent log, of its own script only; …)". This is still true: the main log records four hashes, the independent log one.
  - No change to the proof logic.
- **Appendix D.**
  - Charts are defined as sets of lines, with chart coordinates (R5.35).
  - Γ_M is introduced. ν is noted to be a half-integer when M is even.
  - φ_* is recalled.
  - Wording only in Lemma `lem:chart-sumset` and Proposition `prop:flats-constr`, apart from the renames V and Γ_M.
- **Lemma `lem:box-cosets`.** Wording only (one sentence split).

## New labels and removed environments

- No new labels. All existing labels are kept: sec:flats, thm:flats, rem:flats-lower, eq:flats-bounds, rem:ellipsoid, sec:open, op:dim, op:simplex, op:small, op:stability, op:limit, op:sigma, op:flats, sec:comp, app:blowup, lem:box-cosets, app:random, app:tetra, app:flats, lem:chart-sumset, prop:flats-constr.
- `sec:comp` is now on a `\section` (Section 8), no longer a `\subsection` of §7.
- The `\paragraph{The ball.}` is removed (merged into rem:flats-lower).
- The §6 paragraph "The grid construction" is removed (moved to App D, "Idea").
- Items now in this order: op:dim, op:simplex, op:small, op:limit (moved up), op:stability, op:sigma, op:flats. This changes the problem numbers; references use \ref.

## Cross-chunk notes

- **E3:** `rem:barrier-contra` must exist; op:stability cites it. With E3's current override it resolves. Corollary `cor:barrier` must state liminf C(n_i,d)ρ(P_i) ≥ π/2; op:stability(i) relies on it. Proposition `prop:alld` may drop its URL: sec:comp lists `check_one_case.py` in `certificates/second_moment/`.
- **E1:**
  - Delete the λ_2(5) paragraph (orig. l. 259–265) and point to `Section~\ref{sec:comp}`. It is now a section, not §7.1.
  - The §1 sentences on R_{d−1}(Ω), (6.1) and ellipsoids may go: §6's opening now says that (c) transfers the constructions and Bang's bound to Ω, and points to (6.1), op:flats and rem:ellipsoid.
  - The roadmap (if any) should say "Section 7 open problems, Section 8 computations".
- **E1/E2 (D2):** c5 still says "the Construction Theorem" twice: in the proof of Theorem 6.1(c) and in the λ_2(5) paragraph. If the named theorem is dropped, replace both with the lemma or corollary that holds it.
- **E2:**
  - App A proves (b) in the form liminf p_d(n)/n^d ≥ N_0/n_0^d. If (b) is restated with C(n,d), add the conversion there or tell me.
  - The comparison sentence after the proof of 6.1(b) cites "σ_d ≥ d!(d+1)^{1−d} of Section sec:pd".
  - Lemma `lem:B-lemma2-flats`: c5 now cites (i), (ii), (iii) for general j (R_{E_0}, φ_* in (iii)) and (iii)+(iv) for G/2, matching E2's current text. Lemma `lem:B-moment` is cited as (a),(b).
  - Lemma `lem:B-random` must carry the labels (H1)–(H3) in the order given.
- **E4:** App C writes s_4 (= s_K for K=4) and uses Lemma `lem:caps` with τ_k = s_4 + ζ_k m_{ι(k)}, so §5.2 should state Lemma caps with s_K. App C's Outline says "We follow the plan of Section sec:tetra"; the shortened §5.3 should still mention the box D and the five tests (R6.4 text does).
- **c6** (no change needed): it cites `Section~\ref{sec:comp}`, which still resolves.

## Problems found

- `paper1/COMPUTATIONS.md` (repository, not the paper) gives the runtime of the λ_3(4) run as "about half an hour". The paper says about 40 minutes, and the log gives 2373 s, so the paper is right. The repository file should be fixed; I changed nothing.
- In the K normalisation, the old claim in op:dim, "the conjecture holds for the clusters of Section 2 at each fixed n" (via n^d sin(π/(2K)) ≥ (π/2)d!), has no literal analogue, since K sin(π/(2K)) < π/2. It was not wrong in the old normalisation, but it cannot be translated, so I dropped it. Rem:barrier-contra (E3) carries the correct quantitative form.
- G1 says "Flats (§6) keep their own normalisation". I kept n^{(j+1)/(d−j)} for (a), (b), (6.1) and op:flats. Part (c) is about hyperplanes and involves σ_d, so I wrote it as C(n,d)λ to stay consistent with the renormalised σ_d. Please confirm.
- No mathematical errors found.

## Build

`rd/assemble.sh rd/E5`: exit=0, overfull=0, pages=35. The only undefined reference is `rem:barrier-contra`, which E3 will create.

With all editors' current overrides combined (a copy in my scratch folder): exit=0, overfull=0, no undefined references, pages=38. The other chunks are still in progress.

Length: my chunk renders about 30 lines longer than the original. Of those, about 10 lines are the λ_2(5) example moved from §1, which E1 removes. The rest come from the Appendix C test table and condition list (B30), the App D idea paragraph, and the displays requested by R5.16, R5.20 and R5.30. §6 and §7 are shorter than before.
