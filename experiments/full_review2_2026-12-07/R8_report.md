R8 (whole paper): no wrong cross-reference; all recomputed constants match (float); theorem names consistent; no leaked comments.
(a) 1 FIXABLE: Status "for j=d-1 the Construction Theorem transfers to Omega" -> only the p_d form, with factor R_{d-1}(Omega).
    2 FIXABLE: "the covering radius in Omega has optimal order" -> "the least covering radius ... of the spanned j-flats of n points".
    3 FIXABLE: Hunter and Jia statements from zbMATH only (bib comments) -> "According to its zbMATH review, ...".
    4: op2 "out of reach" -> "probably out of reach".
    5: Contributions near-central barrier: add the Barrier Theorem.
(b) 6: "Two caps" lemma uses balls; "caps" also means spherical caps in 5.2 -> rename "Two balls"; op3 "which two caps rule out" -> "which Lemma two-caps rules out".
    7: "window" means three arcs in Prop 5.1 proof and K caps in 5.2 -> "triple".
    8: overloaded symbols; at least sigma(u) in Prop 5.1 and sets G_k.
    9: seed elements b_k vs l_k; A_0 in Prop 3.1(b) unused.
    10: = R6 C1 (S^i in App D).
    11: Construction Theorem used in Status before it is stated -> add "(Section 1.2)".
    12: = R7 I8.
    13: "near-pencil" undefined in 1.2.
(c) 14 FIXABLE: 5.3 "(this is not used in the proof)" reads as if Lemma caps were unused (my C4 edit last round) -> "Near the pencil the search terminates only because of the latter test (termination itself is not needed for the proof)."
    15: macros.tex thmA/thmB leftovers (macros.tex is read-only by rule -> report only); TODO comment (author).
(d) 17: grid construction three times (sec 6 opening, paragraph, App D opening).
    18: Thm 6.1(c) repeats angle choice of Construction Thm proof with a different shift (conflicts with last round's A7, which made it self-contained on R6's request).
    19: Barrier (a) two proofs (conflicts with last round's A6, user-approved).
    20: limiting direction pi/2 - sum theta stated three times.
    21: sec 3 opening repeats 1.2.
    22: Contributions "(Main Theorem (a), Proposition 4.6 and Corollary 4.7)": MT(a) is Prop 4.6.
(e) 23 = R7 I2; 24 "three kinds of triangle"; 25 "that we found in the literature"; 26 "the other d-subsets are dependent"; 27 App C tense "It took about 40 minutes"; 28 drop "on simplices"; 29 "other angles do better" vague, move/expand; 30 7.1 first bullet has no main verb (my C6 reorder last round).
Checks: 8_whole_paper/sanity.py (float).
