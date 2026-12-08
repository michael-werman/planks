# R8 (whole paper): MAJOR (novelty source unseen, AI note, density); no math error
Spot checks all fine (constants exact; Lemmas 4.3-4.5, Prop 4.6; Prop 5.1 hexagon + 3e5 random t; Lemma 5.3(b); Prop 5.6 constants; Lemma 3.2; lambda_2(5); intro inequality d<=8,n<60; App C counts; Lemma 2.2 float). All labels/refs/cites resolve.
1. FIXABLE-novelty [FM] unseen: obtain before submission; d=2 contribution may shrink.
2. FIXABLE AI note says author checked every proof; source comment lists AI-only checks and names results not in this version (uniform, farpoints, heights). [Author's text: not to be changed by us.]
3. FIXABLE links: two to main, others pinned to three commits -> one archived release (DOI + commit).
4. FIXABLE structure: contrapositive with c n^{d/2} proved in the intro -> move to Sec 4.3 as numbered corollary.
5. FIXABLE significance: gains small; method weak where answer known (Lemma 4.5 with exact K, theta: K lambda >= 1.029 at (2,3) vs truth 1.5). Actions: motivation paragraph; name main results / rename Barrier Theorem; replace "somewhat larger constant" by values (recompute exactly); shorten (move Rem 6.3, Rem 3.5, Cor 4.9, lambda_2(5) example; or split flats).
6. COSMETIC notation overloads: M (Prop 5.6 / App A / Sec 6), s, Phi (Lemma 4.3, 5.5, Rem 6.3), delta, eta. Suggest \bar m in Prop 5.6, Xi in Lemma 4.3.
7. COSMETIC Thm 5.7 and end App C "with the Main Theorem (c)" -> "with Corollary cor:simplex".
8. COSMETIC Table 1: "sin pi/8 if d=3 (computer-assisted)".
9. COSMETIC macros.tex unused thmA/thmB, \E, \Var, \Q. [macros.tex not to be edited.]
10. COSMETIC abstract ~230 words, cut eta_0 sentence; Sec 1.1 flats sentence > 80 words -> split.
11. COSMETIC "According to its zbMATH review" for [FM], [Hunter], [Jia]: read or drop.
12. COSMETIC redundancy: end of 5.3 vs App C outline; 7.1 vs App C run details; regular pencil re-explained in 5.2.
Scripts: refs.py, checks.py (exact where possible), three.py (exact vertices + FLOATING POINT), moment.py, const.py (FLOATING POINT).
