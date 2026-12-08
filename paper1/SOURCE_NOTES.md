# Source notes removed from main_short.tex

Verification and literature-search comments removed from `paper1/main_short.tex` before posting the source
(fifth review, items R2.4/R3.2). Each entry gives the old line numbers, the removed lines verbatim, and the
nearest non-comment source line before it, to locate it. Comment blocks containing a TODO were kept in the paper.

## Old lines 42-42

After: `\noindent\textbf{Mathematics Subject Classification (2020).} 52C17, 52A40, 52C35, 11B13.`

```
% MSC 2020 titles checked 2026-11-30 against msc2020.org/MSC_2020.csv.
```

## Old lines 295-296

After: `(values for $n\le11$; the OEIS entry cites~\cite{FM}).`

```
% [GS] checked 2026-11-30 against the scan at neilsloane.com/doc/RLG/073.pdf: n_gamma (subsets {0=a_1<...<a_k} of Z_n,
% every r a_i+a_j with i<j) defined p. 382; Theorem 1(2), p. 385: (5/18)(k-1)^2 < n_gamma(k).
```

## Old lines 307-309

After: `also Open problem~\ref{op:sigma}).`

```
% [Green, Problem 40] checked 2026-12-07 (open-problems.pdf, update December 2025): density f(r) of linear covering
% codes of radius r in F_2^n; whether f(r) -> infinity is open. [JP, Theorem 1] (arXiv:1703.10550v2) states the
% equality case (normal lines coplanar, consecutive angles alpha_i + alpha_{i+1}).
```

## Old lines 489-494

After: `(b) is proved in Appendix~\ref{app:blowup}.`

```
% Literature search 2026-11-30: no analogous blow-up lemma for restricted bases of Z_N found (Li-Yip, arXiv:2509.24034,
% have a quotient/product construction for unrestricted bases that multiplies sizes); existence of such limits is open
% in neighbouring problems (Guentuerk-Nathanson for integers). Literature search 2026-12-01: the product of
% seeds of the long version (orders add) is Mrose's for integer bases (checked in the GDZ scan, p. 215);
% no statement for Z_N or for distinct summands found (Bajnok's book, Li-Yip, Jia-Shen abstract, arXiv:2601.21423
% Prop. 8 restates Mrose for integers).
```

## Old lines 525-526

After: `shown~\cite[Table~1]{Haanpaa}.`

```
% Checked 2026-12-07: Haanpaa's n'_ss(k) is the largest n such that Z_n has a k-element strict sum cover (sums of two
% distinct elements); Table 1 gives n'_ss(12) = 56 (non-strict: 63), Table 4 lists A_56.
```

## Old lines 605-606

After: `(\cite[Lemma~2.5]{Verreault}, numbered as in arXiv:2203.05540v2) gives signs $\xi_i=\pm1$ such that`

```
% Verreault, arXiv:2203.05540v2 (final version, 22 Oct 2025), Lemma 2.5 = Bang's lemma (signs eps_i with x = sum eps_j w_j u_j
% satisfying |<x,u_i>-m_i| >= w_i); checked 2026-11-30. In v1 it is Lemma 2.6. Published numbering not seen (403).
```

## Old lines 1379-1382

After: `\cite[Corollary~8.3]{AKP}, extending a proof of Moese~\cite{Moese}).`

```
% BL numbering checked in arXiv:0903.4842v1, AKP numbering in arXiv:1404.0871v3 (2026-11-30); journal versions not seen.
% Checked 2026-12-07 in the same versions: BL Thm 3.1 allows cylinders l + B with B any measurable set (so tubes
% around arbitrary lines), and AKP Thm 8.2 (m >= 2) allows cylinders congruent to X x R^m; with X a (d-j)-ball of
% radius rho and unit weights both give exactly k rho^(d-j) >= beta_{d,j}; Cor 8.3 is the case m = 2.
```

## Old lines 1442-1445

After: `below $\frac12$ for $\sigma_2$.`

```
% [GS, Theorem 5] (p. 386): n_gamma(k) = binom(k,2) iff k = 2, 3, 4; checked 2026-11-30.
% Literature search 2026-11-30: no upper bound N <= c k^2 with c < 1/2 is known for 2-bases of Z_N, restricted or
% unrestricted (Bajnok's book: "no progress"; B. Green's open problems list, Problem 33); integer bounds (Yu 0.4585,
% Klotz 0.4802) do not transfer.
```

## Old lines 1770-1772

After: `logs and file hashes) are available in the repository \url{https://github.com/michael-werman/planks}.`

```
% Bibliography policy: issue numbers as in the publisher's record (Crossref), DOIs for all items that have one, arXiv
% identifiers for all items found on arXiv, Zbl numbers for items without a DOI. Data of the items with a DOI checked
% 2026-11-30 against Crossref, arXiv identifiers against the arXiv API, Zbl numbers against zbMATH Open.
```

## Old lines 1777-1777

After: `(2019), no.~6, 1579--1611, \url{https://doi.org/10.4310/JSG.2019.v17.n6.a1}; arXiv:1404.0871.`

```
% Checked 2026-11-30: arXiv:1404.0871v3, Section 8.1 (Theorem 8.2, Corollary 8.3, Conjecture 8.4); data from arXiv and Crossref.
```

## Old lines 1780-1780

After: `\url{https://doi.org/10.1201/9781351137621}; arXiv:1705.07444.`

```
% Checked 2026-11-30 against arXiv:1705.07444v2; book data from the publisher (Zbl 1415.11001); its section numbers not seen.
```

## Old lines 1782-1782

After: `\bibitem{BY} E.~Bakaev and A.~Yehudayoff, Volume stability of plank covers, arXiv:2609.30409 (2026), \url{https://doi.or`

```
% Theorems 1.1-1.3 read 2026-12-02 in the arXiv PDF (v2): covers leaving a hole H in rK; no gain for complete covers.
```

## Old lines 1794-1795

After: `arXiv:0903.4637.`

```
% Data checked 2026-12-02 against Crossref and zbMATH (Zbl 1319.52005). Problem 3.4 read in arXiv:0903.4637v1 (the
% only arXiv version); [AKP] cites it as Problem 3.5 (published numbering not seen).
```

## Old lines 1821-1821

After: `\url{https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf}, accessed 2 December 2026.`

```
% URL and Problem 40 (Section 5, linear covering codes) checked 2026-12-02 in the PDF built 30 Jan 2026.
```

## Old lines 1847-1848

After: `Theory 49 (2003), no.~7, 1812--1815, \url{https://doi.org/10.1109/TIT.2003.813490}.`

```
% Corollary 1.4 (mu*(R) <= e(R log R + log R + log log R + 2), R >= 3) and the remark that their codes come from random
% selection over product decompositions (not claimed linear) read 2026-12-02 in the authors' PDF (IAS site).
```

## Old lines 1859-1859

After: `\url{https://doi.org/10.1090/proc/15228}; arXiv:1906.04126.`

```
% "points set" [sic], as in the journal (Crossref, zbMATH, journal reprint; checked 2026-11-30).
```

## Old lines 1872-1873

After: `Zbl 1176.11001.`

```
% Zbl number and issue checked 2026-12-01 against zbMATH Open; no DOI found in Crossref.
% Theorem 1.2 checked 2026-12-01 in the author's PDF (Bernoulli model, fixed h, sums not necessarily distinct).
```

## Old lines 1881-1882

After: `of polygons], Parametr 2 (1932), 310--314 (in Polish).`

```
% Polish title and data checked 2026-11-29 against Smith's bibliography of Tarski and [JP], which quotes the paper.
% Not found in zbMATH Open (2026-11-30), so no Zbl number.
```
