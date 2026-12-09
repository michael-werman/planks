# Reference check, 2026-12-08

Check of the references marked "TODO verify ref" or "checked only bibliographically" in `paper1/main_short.tex`,
done by three agents with web access. Sources are listed as they were actually read; nothing was taken from memory.
ams.org, sciencedirect.com, Wiley and the Uppsala pages refused automated access, and no workaround was used.

| Ref | What was read | Result |
|---|---|---|
| Tarski 1932 | Original: Parametr 2, no. 8-10 (Oct-Dec 1932), scan from the Trysektor club, Silesian Univ. of Technology (ms.polsl.pl/trysektor, file Par1932nr8-10.zip), pp. 310-314 | Data correct. Theorem A (p. 310): if F contains a disc of diameter equal to its width and is divided into n parts, its width is at most the sum of their widths; for the disc the proof "is almost a literal repetition of the proof of Lemma I" of Moese. Literal title: "Remarks on the degree of equivalence of polygons". Page p. 310 also checked by eye in this session. |
| Moese 1932 | Same scan, pp. 305-309 | Data correct (author line "HENRYK MOESE (Kepno)"). Lemma I: a disc of radius r needs ceil(2r/x) strips of width x; proof by projection to a hemisphere (Archimedes). AKP 1404.0871v3 Section 8.1: Corollary 8.3 "extending the original proof of Moese" - matches the paper. |
| Hunter 1993 | zbMATH summary only (ams.org blocked) | "just when equality occurs for two special cases in the plane, namely, two planks covering any convex body and three planks covering a triangle." Data correct. Paper itself still not seen. |
| Jia 1990 | zbMATH review only (sciencedirect blocked) | Every finite abelian group G has a basis of order h (sums with repetition) with \|A\| <= h(1+2^{-1/h})^{1/h}\|G\|^{1/h}; this bound gives \|A\|^h/(h!N) <= h^h(1+2^{-1/h})/h!, exponential in h. The paper's sentence was reworded to say this. Paper itself still not seen. |
| HHO 2004 | Full text, accepted version, in H. Haanpaa's thesis record (aaltodoc.aalto.fi) | Sets in Z_n whose sums of two distinct elements are all distinct; smallest n for given size, k <= 15; the authors call it packing. "Packing counterpart" is accurate. |
| Kohonen 2017 | arXiv:1606.04770v2 (author's final version) | Sets of non-negative integers whose sumset A+A contains [0,n]; largest range for given size; Mrose's 2/7 cited. The paper's "additive 2-bases of Z" was made precise. |
| Graham-Sloane 1985 | Scan of the published paper, neilsloane.com/doc/Me114.pdf | Covering radius of binary linear codes; the syndrome characterisation of the covering radius is stated on p. 386 (credited to a survey). Accurate. Note: GS85 uses "seeds" for base codes, a different meaning. |
| Cohen-Honkala-Litsyn-Lobstein 1997 | Library of Congress and zbMATH records, Crossref | Data correct (North-Holland Math. Library 54, Elsevier/North-Holland, 1997, ISBN 0444825118). Text not reached. |
| Janson 1998 | Not reached (Wiley, Uppsala blocked); secondary: arXiv:2006.14466, 2607.00732 | Delta over unordered pairs confirmed by secondary sources. "Theorem 2" still only from the 1997 preprint. |

Changes made in `paper1/main_short.tex` (not committed):
- Section 1 opening: "(Tarski [Tarski, Theorem A], with Moese's proof [Moese])".
- Hunter: the two cases named.
- Kohonen/Mrose: "(finite sets of non-negative integers whose sums of two elements, repetitions allowed, cover an interval [0,n])".
- Jia/Bajnok sentence: states that the known bounds are exponential in d, with Jia's bound, repetitions and all finite abelian groups.
- Tarski bib entry: English title "[Remarks on the degree of equivalence of polygons]".
- TODO comments: removed for HHO, Kohonen, GS85 and Moese; kept for Hunter, Jia, Janson, CHLL, FM.

Not changed: the AI note (author's text); proposed wording is in the chat.
