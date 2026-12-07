# R8 (whole paper): no unsupported headline claim, no broken refs, no leaked draft text
Agreed: labels/bib, refs by hand, constants (1/45, 46/45, 91/2070, 23/135, kappa_2, 9pi/7, 7/18, window bounds, 16h, (2d)^d, App C counts). Float checks: 8_whole_paper/consistency_checks.py (FLOATING POINT).
(a)
1. FIXABLE abstract+S1.1 contraposition: eta uniform in n for the asymptotic bound needs (a) for bounded n plus n^d sin(pi/(2 binom(n,d))) >= (pi/2) d! (not stated; held numerically). Fix: add that + proof, or say "for large n".
2. FIXABLE S1.3: descriptions of GS85, CHLL, HHO, Mrose, Kohonen content -> verify or TODO verify ref.
(b)
3. Status: R_{d-1}(Omega) used before defined (S6) -> "(defined in Section sec:flats)".
4. S6 grid paragraph: theta_M before definition (same as R6.4).
5. S6 "(c) much stronger than (b)" ambiguous with Main Theorem (b) -> Theorem thm:flats(c)/(b).
6. "chord identity" used in op1 before named (op2); name it in Prop 5.1 proof.
7. symbol clashes: s, theta (theta=(n-d)/(n(d-1)) in S4), varsigma (S5.1 vs Lemma A.1), eta, M, Q. Minimal: theta_{n,d}; T_k^- in Lemma A.1; block variable b or w.
8. macros.tex unused thmA/thmB + stale header (macros.tex is not to be edited -> skip / report).
(c)
9. LaTeX comments refer to long version etc.; strip before submission (TODO comment near AI note untouchable).
(d)
10. FIXABLE thm:flats(c) proof repeats Construction Theorem proof; shorten by reference.
11. S2.2 identity i-x_k given twice; paragraph after Lemma 2.2 restates Lemma 2.1(ii) (we shortened it in review 2).
12. Barrier (b) "Recall the three hypotheses" repeats statement (conflicts with R3.1/2 which want MORE restating).
13. "termination not used" in S5.4 and App C -> keep App C.
14. pencil attains s shown three times -> shorten after Prop 5.6.
15. S4.2 opening repeats S4 outline -> delete.
16. optional: Barrier (a) two proofs.
(e)
17. FIXABLE abstract "from it" ambiguous -> "from the centre".
18. Lemma 2.2 proof "are;" -> "are distinct too;".
19. S4.1 "In the same range, fix v" -> "From now on, up to the end of Section sec:alld, fix v".
20. Prop 4.6 "confirmed in exact arithmetic by" -> "confirmed exactly by".
21. S6 "compact body Omega" -> "compact set Omega with nonempty interior".
22. j-flat definition -> move to Notation.
