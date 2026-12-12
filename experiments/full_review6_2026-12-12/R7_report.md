# R7: copy-edit and consistency report, "Planks through points"

Source: W2_full_source.txt. Line numbers are source lines; rendered numbers (Lemma 4.5 etc.) are from the compiled PDF. Old strings are quoted from the source, with a source line break shown as a space.

## Verdict

British spelling is consistent: centre, neighbourhood, -ise, labelling, analogue. The core terms (plank/slab, half-width, independent/dependent, seed, tilt, height) are defined once and then used consistently. The main clarity problems are of three kinds:
- Two section pointers in the intro point to the wrong sections.
- Several statements rely on context set up elsewhere: Theorem 6.1, and Lemmas 4.2–4.5 and 5.4–5.6.
- Some letters carry several meanings: m_0 beside m_H, w, s, tau, eta_0, n_0, P_k. In Section 4.2 some symbols are used before they are defined.

Recent deliberate changes:
- Xi: fine.
- \bar m: fine and consistent.
- tau_k: matches tau_H, which is good, but collides with tau := t_k in Lemma 5.1.
- w for blocks: consistent within Section 5.1.

The prose has many overlong sentences that carry nested parentheses and "as … as" chains.

## Issues (most important first)

1. **[major] Wrong or incomplete section pointers in the three questions.** Lines 85–88: "(the conjectures below, the Barrier Theorem, Section~\ref{sec:simplices})" and "(the Main Theorem~(b)--(d), Sections~\ref{sec:upper}, \ref{sec:pd} and~\ref{sec:flats})".
   - The Barrier Theorem is in Section 4.3, not Section 5.
   - Main Theorem (d) is in Section 5, which is not listed.
   - Section 6 holds Theorem 6.1, which is not part of the Main Theorem.

   Fix:
   - "(the conjectures below, the Barrier Theorem, Section~\ref{sec:simplices})" -> "(the conjectures below; the Barrier Theorem, Section~\ref{sec:barrier}; Section~\ref{sec:simplices})"
   - "(the Main Theorem~(b)--(d), Sections~\ref{sec:upper}, \ref{sec:pd} and~\ref{sec:flats})" -> "(the Main Theorem~(b)--(d) and Theorem~\ref{thm:flats}; Sections~\ref{sec:upper}, \ref{sec:pd}, \ref{sec:simplices} and~\ref{sec:flats})"

2. **[major] Theorem 6.1 has no hypotheses in its statement.** Lines 1298–1300: "\begin{theorem}\label{thm:flats} \leavevmode \begin{enumerate}". Omega, j, |Omega|, omega_k, R_j, rho_{Omega,j} and lambda^{(j)}_Omega are all set up only in the running text (1281–1290). Fix: "\begin{theorem}\label{thm:flats} \leavevmode \begin{enumerate}" -> "\begin{theorem}\label{thm:flats} Let $\Omega\subset\R^d$ be compact with nonempty interior and $1\le j\le d-1$, with $\rho_{\Omega,j}$, $\lambda^{(j)}_\Omega$, $|\Omega|$, $\omega_k$ and $R_j(\Omega)$ as defined above. \begin{enumerate}"

3. **[major] Lemmas 4.2–4.5 depend on "as above".** Lines 624, 669, 702 and 722. Lemma 4.5's conclusion does not involve v at all, so it can be made fully self-contained.
   - Line 722: "With $P$, $\eps$ and $v$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then" -> "Let $n>d\ge2$, let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$, and put $K=\binom nd$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$. Then"
   - Line 624: "For $P$ and $\eps$ as above, $\eps>0$ and" -> "Let $P\subset\ball^d$ be an $n$-point set with $\eps=\rho(P)<\infty$, and $K=\binom nd$. Then $\eps>0$ and"
   - Line 669: "If $\eps<1$, then" -> "With $P$, $\eps$, $v$, $m_0$, $s_H$ and $\delta_H$ as above, if $\eps<1$, then"
   - Line 702: "With $P$, $\eps$ and $v$ as above," -> "With $P$, $\eps$, $v$, $s_F$ and $\delta_F$ as above,"

4. **[major] The Barrier Theorem (b) statement is hard to parse.** Lines 167–171: "such that one of the following holds: at most $o(n_i^{d/2})$ of their spanned hyperplanes, or at most $o(\sqrt{n_i})$ of their points, are farther than $\delta$ from the centre, or all their spanned hyperplanes pass within $\delta_i$ of the centre with $\limsup_i\delta_i\le\delta$." There are three alternatives, one of them elliptical, and "these hypotheses" is referred to again later. Fix: -> "such that (i) at most $o(n_i^{d/2})$ of their spanned hyperplanes are farther than $\delta$ from the centre, or (ii) at most $o(\sqrt{n_i})$ of their points are farther than $\delta$ from the centre, or (iii) all their spanned hyperplanes pass within $\delta_i$ of the centre, where $\limsup_i\delta_i\le\delta$." Also at 171: "if, for every $\delta\in(0,1)$, one of these hypotheses holds" -> "if, for every $\delta\in(0,1)$, one of (i)--(iii) holds".

5. **[major] m_0 (mean height) sits beside the offsets m_H and m_i.** Line 651: "Let $m_0$ be the mean of the heights $t_p$." In the same section H={<x,u_H>=m_H} (621) and H_i={<x,u_i>=m_i} (602), and tau_H=m_H cos psi_H (652). A reader takes m_0 for an offset. Heights are t_p, and means are barred elsewhere (\bar X_F, \bar\gamma). Fix: rename m_0 -> \bar t in all 26 occurrences, lines 651–706. For example: "Let $m_0$ be the mean of the heights $t_p$." -> "Let $\bar t$ be the mean of the heights $t_p$."

6. **[major] delta_F and s_F are used before they are defined, and one remark appears twice.** Lines 655–659: "Lemma~\ref{lem:incidences} below bounds $\sum_F\delta_F^2$ … (sums over $d$-subsets, dependent ones included), … For a $d$-subset $F$ put … $\delta_F=m_0-\tau_F$. Below, $\sum_F$ runs over all $K$ $d$-subsets, dependent ones included." Fix: replace the whole passage from "Lemma~\ref{lem:incidences} below bounds" to "dependent ones included." with: "For a $d$-subset $F$ put $(s_F,\tau_F)=(s_{H(F)},\tau_{H(F)})$ if $F$ is independent and $(s_F,\tau_F)=(1,0)$ if $F$ is dependent, and $\delta_F=m_0-\tau_F$; below, $\sum_F$ runs over all $K$ $d$-subsets, dependent ones included. Lemma~\ref{lem:incidences} below bounds $\sum_F\delta_F^2$ by a multiple of $\sum_Fs_F^2$, while Lemma~\ref{lem:two-caps} bounds $\sum_H(s_H^2+\delta_H^2)$ below by order $1/\eps$, so for small $\eps$ the $s_H$ and $\delta_H$ cannot all be small."

7. **[minor] The title term "spanned hyperplanes" is never defined.** Lines 50–51 define only \mathcal H_P, yet "spanned hyperplanes" is used from line 58 on. Fix: "$\mathcal H_P$ is the set of hyperplanes through the \emph{independent} (affinely independent) $d$-subsets of $P$; the other" -> "the \emph{spanned hyperplanes} of $P$ are the hyperplanes through its \emph{independent} (affinely independent) $d$-subsets, and $\mathcal H_P$ is the set of them; the other"

8. **[minor] The definition of "near-central" is a non-restrictive clause and covers only sequences.** Lines 159–160: "for \emph{near-central} sequences of point sets, whose spanned hyperplanes all tend to the centre." With the comma, the clause reads as a remark about all sequences. The term is later applied to single sets ("near-central ones", 188; "near-central configurations", 177, 597, 1414; "near-central $P_n$", Table 1). Fix: -> "for \emph{near-central} sequences of point sets, that is, sequences whose spanned hyperplanes all tend to the centre; we also call the sets of such a sequence near-central."

9. **[minor] "respectively" does not match an order.** Lines 177–178: "cannot beat either conjectured bound in the limit (for $(d+1)$-point configurations, and as $n\to\infty$, respectively)". "Either conjectured bound" gives no order, and Conjectures 1 and 2 come in the opposite order. Fix: "So near-central configurations cannot beat either conjectured bound in the limit (for $(d+1)$-point configurations, and as $n\to\infty$, respectively)." -> "So, in the limit, near-central configurations cannot beat the bound of Conjecture~\ref{conj:simplex} for $n=d+1$, nor that of Conjecture~\ref{conj:asymp} as $n\to\infty$."

10. **[minor] eta_0 (a distance threshold) clashes with eta (the moment-curve scale).** Lines 178, 180 and 182. The Figure 1 caption a page earlier uses eta=1/4, and Sections 2.2 and D use eta for the scale. The Barrier Theorem uses delta for exactly this kind of threshold. Fix:
    - "$\eta_0=\eta_0(d,\eps_0)>0$" -> "$\delta_0=\delta_0(d,\eps_0)>0$"
    - "at distance at least $\eta_0$" -> "at distance at least $\delta_0$"
    - "after decreasing $\eta_0$" -> "after decreasing $\delta_0$"

11. **[minor] n_0(d,eps_0) clashes with the seed size n_0 four lines later.** Line 182: "and~(b) for $n\ge n_0(d,\eps_0)$". Line 244: "An $n_0$-subset of $\Z_{N_0}$ … seed $(n_0,N_0)$". Fix: "$n\ge n_0(d,\eps_0)$" -> "$n\ge n_1(d,\eps_0)$".

12. **[minor] The constant s is used outside its stated scope, and s means several things.** Line 1070: "Throughout this subsection $d\ge2$, $K=d+1$ … and $s=\sin(\pi/(2K))$". Section 5.3 also uses this s ("$\tau_k=s$", 1266) but lies outside "this subsection". Elsewhere s is the cluster scale (Figure 1, Corollary 2.3, cited in the same subsection at 1066 and 1204), and s_H is a sine (Section 4.2). Fix: "Throughout this subsection $d\ge2$," -> "Throughout this subsection and Section~\ref{sec:tetra}, $d\ge2$,". Also "and $s=\sin(\pi/(2K))$, so that" -> "and $s=\sin(\pi/(2K))$ (not the scale parameter $s$ of Section~\ref{sec:upper}), so that".

13. **[minor] tau := t_k in Lemma 5.1 clashes with tau_k (the cap levels of Section 5.2) and tau_H (levels, Section 4.2).** Lines 911–958 and 1032: "there is $k$ such that $\tau=t_k$ satisfies …". The recent tau_k change makes "tau" a level everywhere except here, and a reader sees "\tau=t_k" next to "\tau_k" one subsection later. Fix: rename this tau to alpha throughout Lemma 5.1, its proof and line 1032 (alpha is unused in Section 5.1). For example: "such that $\tau=t_k$ satisfies" -> "such that $\alpha=t_k$ satisfies", and in (5.1) "6\tau\ge1 … 3w\le6\tau+1,\quad \tau+2w\ge1,\quad 3\tau+w\ge1" -> "6\alpha\ge1 … 3w\le6\alpha+1,\quad \alpha+2w\ge1,\quad 3\alpha+w\ge1".

14. **[minor] In the proof of Lemma 4.3, w is a threshold.** Lines 675–681: "Let $0<w<1+m_0-(2j-1)\eps$ (such $w$ exist), let $N_w$ be …". Elsewhere w is the key vector w, w_F, w_T (Sections 2 and 6), the width function w_eps (Proposition 4.8, same section) and the blocks w_i (Section 5.1). Fix: replace every w by \omega in lines 675–681, including N_w -> N_\omega. Omega is unused in Section 4.2.

15. **[minor] Points P_k clash with point sets P, P_s and P_i.** Lines 981–999 and the Figure 3 caption (989–991): "$(P_0,\dots,P_5)=(A,D,E,A',D',E')$". Fix: rename P_k -> Q_k in the proof of Proposition 5.2 and in Figure 3. The figure file has the labels P0–P5 embedded, so it must be regenerated.

16. **[minor] K is defined only in the Notation paragraph (59) and used 560 lines later without a reminder.** Line 619: "is an $n$-point set with $\eps=\rho(P)<\infty$; $F$ ranges" -> "is an $n$-point set with $\eps=\rho(P)<\infty$, and $K=\binom nd$; $F$ ranges"

17. **[minor] beta_k is defined twice in two forms, and tau_k only after its first use.** In Lemma 5.5 (1116), beta_k=arcsin(s+zeta_k m_{iota(k)}). In Lemma 5.6, tau_k is defined (1149), then "write $\beta_k=\arcsin\tau_k$" (1160), and then the first form is repeated (1173–1174). Fix:
    - Line 1116: "and put $\beta_k=\arcsin(s+\zeta_km_{\iota(k)})$ for $k\in\Z_{2K}$" -> "and put $\tau_k=s+\zeta_km_{\iota(k)}$ and $\beta_k=\arcsin\tau_k$ for $k\in\Z_{2K}$"
    - Line 1123: "$|s+\zeta_km_{\iota(k)}|\le s+\mu_0<1$" -> "$|\tau_k|\le s+\mu_0<1$"
    - Lines 1173–1174: "being the length of a path from $c_0$ to $c_K=-c_0$; and $\beta_k=\arcsin(s+\zeta_km_{\iota(k)})$. So," -> "being the length of a path from $c_0$ to $c_K=-c_0$. So,"

18. **[minor] Lemmas 5.4–5.6 rely on conventions for the whole subsection (K, s, "admissible", "labelling"; lines 1070–1113).** The statements never say so, and Appendix C cites them out of context. Fix: at the start of each of Lemmas 5.4, 5.5 and 5.6, add "With $K\ge3$ and $s=\sin(\pi/(2K))$ as above," (Lemma 5.4 (a): "If $\mu\ge0$" -> "With $K\ge3$ and $s=\sin(\pi/(2K))$ as above, if $\mu\ge0$").

19. **[minor] The Construction Theorem uses "largest gap" without saying what it is.** Line 254: "have largest gap $G$ mod $\pi$, then $\lambda_d(n)\le\sin(G/2)$" -> "have largest gap $G$ mod $\pi$ (the length of the longest arc into which their distinct values cut $\R/\pi\Z$), then $\lambda_d(n)\le\sin(G/2)$"

20. **[minor] "Direction" means two different things.**
    - Line 236 speaks of the normal direction "$\frac\pi2-\sum_{k\in F}\theta_k$".
    - The chord rule (239) and Lemma 2.2 (420, "the direction of $w_F$ is $-\sum_{k\in F}\theta_k$") speak of line directions.
    - Line 240 then says the chord rule "gives these directions directly".

    Fix: "tend to the one containing $E$ with normal direction $\frac\pi2-\sum_{k\in F}\theta_k$ in $E^\perp$" -> "tend to the one containing $E$ whose trace in $E^\perp$ has direction $-\sum_{k\in F}\theta_k$ (normal direction $\frac\pi2-\sum_{k\in F}\theta_k$)"

21. **[minor] The half-width is called t here and eps everywhere else.** Lines 57–58: "$\rho(P)$ is the least $t$ such that the closed slabs of half-width $t$". t is the height function in Section 4. Fix: -> "$\rho(P)$ is the least $\eps$ such that the closed slabs of half-width $\eps$"

22. **[minor] m is used in Section 6 before it is redefined (1286).** Lines 1277–1278: "indexed by lines in $\R^m$, $m\ge3$, for which" -> "indexed by lines in $\R^{d-j+1}$, $d-j+1\ge3$, for which"

23. **[minor] The definition of "level" is repeated, and "level hyperplanes" uses the word in a second sense.** Lines 652–655: "(the \emph{level} of $H$: …) … Thus $s_H$ is the sine of the angle between $H$ and the level hyperplanes $\{t(x)=\text{const}\}$ (it vanishes with the tilt $\gamma_H$), $\tau_H$ is the level of $H$, and $\delta_H$ is the signed distance of this level from" -> "Thus $s_H$ is the sine of the angle between $H$ and the hyperplanes $\{t(x)=\text{const}\}$ (it vanishes with the tilt $\gamma_H$), and $\delta_H$ is the signed distance of the level of $H$ from"

24. **[minor] Section 5.1 opens without an antecedent, and "them" is ambiguous.** Lines 903–905: "The side lines cut the unit circle into at most six arcs, and we show that the midpoint of one of them is far from all three lines. The distances are products of sines, and an inequality for a product of two sines, valid on a hexagon in the plane with coordinates the smaller argument and the sum of the two arguments, reduces" -> "The three side lines of a triangle cut the unit circle into at most six arcs, and we show that the midpoint of one of these arcs is far from all three lines. The distances are products of sines. An inequality for a product of two sines, valid on a hexagon in the plane whose coordinates are the smaller argument and the sum of the two arguments, reduces"

25. **[minor] "Which" has an ambiguous antecedent (St(a_4,b_4) or p?).** Lines 1613–1614: "$u_4=\operatorname{St}(a_4,b_4)$, which satisfies (F), that is," -> "and $u_4=\operatorname{St}(a_4,b_4)$. The point $p$ satisfies (F), that is,"

26. **[minor] The scope of "according to its zbMATH review" is unclear.**
    - Lines 293–295: does the qualifier also cover [BY]? Fix: "three planks covering a triangle), and Bakaev and Yehudayoff~\cite{BY} prove" -> "three planks covering a triangle). Bakaev and Yehudayoff~\cite{BY} prove"
    - Line 306: "its" follows "those" (the bases). Fix: "those of~\cite{Jia}, which, according to its zbMATH review," -> "those of~\cite{Jia}, which, according to the zbMATH review of~\cite{Jia},"

27. **[minor] The proof sketch of Lemma 3.3 does not say what n_0^2<=N does.** Line 532: "The union bound over residues and $n_0^2\le N$ finish the proof;" -> "The union bound over residues finishes the proof, with $n_0^2\le N$ making the $x_i$ distinct with probability more than $\frac12$;"

28. **[minor] "From above" is ambiguous.** It can mean upper bounds or the question asked earlier. Line 88: "The constructions answer the second question from above:" -> "The constructions give upper bounds for the second question:"

29. **[minor] Overlong sentences: the 15 worst, with proposed splits.**
    1. Lines 180–183: "In the second case this uses~(a) for bounded $n$, as … (by $\sin x\ge x-x^3/6$, …, with $n\pi^2\le24n^2\le24\binom nd^2$), and~(b) for $n\ge n_0(d,\eps_0)$, where (after decreasing $\eta_0$ if necessary) there are even at least $cn^{d/2}$ such hyperplanes, with $c=c(d,\eps_0)>0$."
       -> "In the second case this uses~(a) for bounded $n$, as $n^d\sin(\pi/(2\binom nd))\ge\frac\pi2\,d!$ for $n>d$. (This follows from $\sin x\ge x-x^3/6$, $\binom nd\ge n$ and $n^d\ge\frac n{n-1}\,d!\binom nd$, with $n\pi^2\le24n^2\le24\binom nd^2$.) For $n\ge n_1(d,\eps_0)$ it uses~(b); after decreasing $\delta_0$ if necessary, there are then even at least $cn^{d/2}$ such hyperplanes, with $c=c(d,\eps_0)>0$." This includes the renames of issues 10 and 11.
    2. Lines 319–324: "For restricted additive bases (distinct summands), what is new is that … (so it does not answer~\cite[Problem~B.16]{Bajnok})."
       -> "For restricted additive bases (distinct summands), two things are new. First, the limiting density $\sigma_d$ exists and is positive, by the blow-up of seeds (Proposition~\ref{prop:B-blowup}(b)); we found no analogue for $\Z_N$ with distinct summands. Second, $\sigma_d$ is bounded explicitly in $d$: random seeds with the blow-up (Lemma~\ref{lem:B-random}, Propositions~\ref{prop:B-random} and~\ref{prop:B-blowup}(c)) give $|A|^d/(d!\,N)\le(2+o(1))\,d\log d$. This is the first bound of polynomial order in $d$ that we know of, but it holds only for $N=p_d(n)$, for all large $n$, and as $d\to\infty$, so it does not answer~\cite[Problem~B.16]{Bajnok}."
    3. Lines 976–980: "So, for one chord $[A,A']$, … call them $D,D'$ and $E,E'$ (they may equal … share at most one point), where $D$ does not come after $E$ on the first arc, and, if $D=E$, $D'$ does not come after $E'$ on the second."
       -> "So, for one chord $[A,A']$, each other chord has an endpoint on each of the closed counter-clockwise arcs from $A$ to $A'$ and from $A'$ to $A$. Call the endpoints of one of these chords $D$ (on the first arc) and $D'$ (on the second), and those of the other $E$ and $E'$, numbered so that $D$ does not come after $E$ on the first arc and, if $D=E$, $D'$ does not come after $E'$ on the second. An endpoint may equal $A$ or $A'$, which lie on both closed arcs; it is then taken on the arc that does not contain the other endpoint of its chord. That other endpoint is not $A$ or $A'$, as distinct side lines share at most one point."
    4. Lines 1264–1269: "But Lemma~\ref{lem:caps} asks for … succeeds on every small enough box near the pencil."
       -> "But Lemma~\ref{lem:caps} asks for inequalities between the normals and offsets of the planes, not for a point, and at the pencil these hold with slack. There, for the labelling with $c_k=q_k:=\cos(k\pi/4)\,e_1+\sin(k\pi/4)\,e_2$ ($k\in\Z_8$, as in Proposition~\ref{prop:window}) and $\tau_k=s$, condition~\eqref{eq:caps-G} holds with slack $\sqrt2\sin(\pi/8)$ for $(\gamma,\gamma')=(\sqrt2,1)$ if $j=k+1$ and $(1,\sqrt2)$ if $j=k+2$ (the proof of Proposition~\ref{prop:window} with $K=4$). So, by continuity, the test WIN of Appendix~\ref{app:tetra}, which applies Lemma~\ref{lem:caps}, succeeds on every sufficiently small box near the pencil."
    5. Lines 1056–1061: "In all three cases … is exactly $\frac12$: for the inscribed triangle by …; for the lines through the centre as …; and for the lines through $b$ by the above, …"
       -> "In all three cases the largest distance from a point of $\ball^2$ to the nearest of the three lines is exactly $\frac12$. For the inscribed triangle this is Proposition~\ref{prop:three}. For the lines through the centre, every $x\in\ball^2$ is within angle $\frac\pi6$ of one of them, so at distance at most $|x|\sin\frac\pi6\le\frac12$, with equality for unit vectors bisecting two of them. For the lines through $b$ it is the bound above, with equality at $(\frac12,\frac{\sqrt3}2)$, which is at distances $\frac{\sqrt3}2,1,\frac12$ from the lines of directions $0,\frac\pi6,-\frac\pi6$."
    6. Lines 1051–1054: "For the limit lines, take $x=b+r(-\cos\theta,\sin\theta)\in\ball^2$ with $r\ge0$ and $0\le\theta\le\frac\pi2$ (every point of $\ball^2$ has this form with $|\theta|\le\frac\pi2$, as its first coordinate is at most $1$, and the reflection in the first axis gives $\theta\ge0$); then"
       -> "For the limit lines, write $x\in\ball^2$ as $x=b+r(-\cos\theta,\sin\theta)$ with $r\ge0$ and $|\theta|\le\frac\pi2$, which is possible as its first coordinate is at most $1$. The three lines are symmetric under reflection in the first axis, so we may assume $0\le\theta\le\frac\pi2$. Then"
    7. Lines 1472–1475: "For Proposition~\ref{prop:three}, an exact enumeration … confirm the statement; none is used in the proof."
       -> "For Proposition~\ref{prop:three} there are three checks, none of them used in the proof. An exact enumeration of the vertices of the four pieces of the proof of Lemma~\ref{lem:sixarc}, taken without the condition $t_i<\frac13$, with the sine products evaluated at them, confirms that each piece lies in the set where its candidate arc works. Two independent exact branch-and-bound checks, away from the equality cases, confirm the statement directly; the second also uses interval arithmetic."
    8. Lines 874–877: "Split the hyperplanes into three classes: within $\eta$ … ; farther than $1-c_0$ (at most $h_i''=o(n_i^{d/2})$, terms at most $2\arcsin\sqrt{\eps_i}$)."
       -> "Split the hyperplanes into three classes. (1) Those within $\eta$ of the centre: at most $K_i$ of them, with terms at most $f_i(\eta)$. (2) Those at distance in $(\eta,1-c_0]$: at most $h_i'=o(n_i^d)$ of them, where $h_i'$ is the number of spanned hyperplanes farther than $\eta$, with terms $f_i(\dist(0,H))\le f_i(1-c_0)$, as $f_i$ is nondecreasing on $[0,1-\eps_i]$. (3) Those farther than $1-c_0$: at most $h_i''=o(n_i^{d/2})$ of them, with terms at most $2\arcsin\sqrt{\eps_i}$."
    9. Lines 1257–1260: "As $\rho(P)$ depends only on the four facet planes, … a normalised tetrahedron corresponds to a point of a box $D\subset\R^9$ (the four offsets, …; the first normal is $e_3$)."
       -> "Here $\rho(P)$ depends only on the four facet planes, each given by a unit normal and an offset (three parameters), and orthogonal maps remove three of the twelve parameters. So a normalised tetrahedron corresponds to a point of a box $D\subset\R^9$. Its first facet normal is $e_3$, and the coordinates are the four offsets, the first stereographic coordinate of the second facet normal, and both stereographic coordinates of the third and fourth."
    10. Lines 1419–1421: "The planar proof uses … neither available for $d\ge3$; the computer-assisted proof for $d=3$ searches a $9$-dimensional space, and for $d=4$ the $14$-dimensional space … is probably out of reach of the same method."
        -> "The planar proof uses the cyclic order of the chord endpoints on the circle and the chord identity $\dist(X,YZ)=\frac12|XY|\,|XZ|$ for $X,Y,Z$ on the unit circle; neither is available for $d\ge3$. The computer-assisted proof for $d=3$ searches a $9$-dimensional space. For $d=4$, the $14$-dimensional space of five facet hyperplanes up to rotation is probably out of reach of the same method."
    11. Lines 1667–1670: "Floating-point arithmetic only chooses …, and its data (…); every test is then checked in exact rational arithmetic (…), with square roots and $s$ replaced by rational bounds (…), each taken in the safe direction …"
        -> "Floating-point arithmetic only chooses the coordinate to bisect, which test to try, and the test's data ($x$, $\xi$, the labelling and $\gamma,\gamma'$). Every test is then checked in exact rational arithmetic (Python integers and fractions). Square roots and $s$ are replaced by rational bounds, less than $10^{-30}$ apart for $s$, each taken in the safe direction for the sign of its net coefficient."
    12. Lines 314–319: "To our knowledge the following are new: the improvement of Bang's bound (Main Theorem~(a), i.e.\ …) …; and, apart from what~\cite{FM} may contain, the moment-curve construction … for $d\ge3$."
        -> "To our knowledge the following are new: the improvement of Bang's bound (the Main Theorem~(a), that is, Proposition~\ref{prop:alld}, and Corollary~\ref{cor:bang-large-n}), the value of $\lambda_3(4)$ (Theorem~\ref{thm:tetra}), the bound near the extremal pencil (Proposition~\ref{prop:window}) and the order of magnitude for flats (Theorem~\ref{thm:flats}). Apart from what~\cite{FM} may contain, so are the moment-curve construction for hyperplanes in all dimensions (Lemma~\ref{lem:B-moment}), the Construction Theorem, and the Main Theorem~(b) and~(c) for $d\ge3$."
    13. Lines 61–64: "Planks covering a disc have total width at least its diameter (…), and planks covering a convex body at least its minimal width, the least distance between two parallel supporting hyperplanes, $2$ for $\ball^d$ (…); see~\cite{Ball} …"
        -> "Planks covering a disc have total width at least its diameter (Tarski~\cite[Theorem~A]{Tarski}, with Moese's proof~\cite{Moese}). Planks covering a convex body have total width at least its minimal width, the least distance between two parallel supporting hyperplanes, which is $2$ for $\ball^d$ (Bang~\cite{Bang50,Bang}). See~\cite{Ball} for relative widths in symmetric bodies, and the survey~\cite{Verreault}."
    14. Lines 624–627 (Lemma 4.2): "For any unit vector $v$, orient each $H$, …, so that $\cos\psi_H:=\ip{u_H}v\ge0$ (either orientation if $\ip{u_H}v=0$) with $\psi_H\in[0,\pi/2]$, call … the \emph{tilt} of $H$, and put … dependent. If $v$ has the property above, then"
        -> "For any unit vector $v$, orient each $H$, replacing $(u_H,m_H)$ by $(-u_H,-m_H)$ if needed, so that $\cos\psi_H:=\ip{u_H}v\ge0$ with $\psi_H\in[0,\pi/2]$ (either orientation if $\ip{u_H}v=0$). Call $\gamma_H=1-\cos\psi_H\in[0,1]$ the \emph{tilt} of $H$, and put $\gamma_F=\gamma_{H(F)}$ if $F$ is independent and $\gamma_F=1$ if $F$ is dependent. If $\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1/\eps$, then"
    15. Lines 1589–1591 (Appendix C outline): "satisfying (F), (N) and (O1)--(O3) below, and the boxes of a bisection of $D$ are certified by the tests DOM, ORD, INF (no point of the box satisfies (N), all of (O1)--(O3), or (F), respectively) and WIT, WIN ($\rho\ge s$ at every point of the box)."
        -> "satisfying (F), (N) and (O1)--(O3) below. The boxes of a bisection of $D$ are certified by five tests: DOM, ORD and INF show that no point of the box satisfies (N), all of (O1)--(O3), or (F), respectively, and WIT and WIN show that $\rho\ge s$ at every point of the box."

30. **[minor] "As … as …" causal chains**, where causal "as" mixes with "as $s\to0$", "as in", "as follows":
    1. Lines 90–91: "As $n^d\sin(\pi/(2\binom nd))\to\frac\pi2\,d!$, and $K=d+1$ for simplices, this reads as follows;" -> "Since $n^d\sin(\pi/(2\binom nd))\to\frac\pi2\,d!$, and $K=d+1$ for simplices, the conjectures read as follows;"
    2. Lines 426–427: "The $x_k$ are distinct, as $\cot$ is injective on $(0,\pi)$, so the last components $s/(\mathrm i-x_k)$ are distinct too; and as $|1/(\mathrm i-x_k)|=\sin\theta_k\le1$, the choice" -> "Since $\cot$ is injective on $(0,\pi)$, the $x_k$ are distinct, so the last components $s/(\mathrm i-x_k)$ are distinct too. Since $|1/(\mathrm i-x_k)|=\sin\theta_k\le1$, the choice"
    3. Lines 783–785: "; as $\theta_{n,d}<\frac1{d-1}$ gives $6(2+\theta_{n,d})<6\bigl(2+\frac1{d-1}\bigr)=1/g$, Lemma~\ref{lem:second-moment} gives $K\eps-\frac1{K\eps}>c_K$, and so $K\eps>x_K$, as $x\mapsto x-\frac1x$ is increasing on $(0,\infty)$ and $K\eps>0$." -> ". Since $\theta_{n,d}<\frac1{d-1}$, we have $6(2+\theta_{n,d})<6\bigl(2+\frac1{d-1}\bigr)=1/g$, so Lemma~\ref{lem:second-moment} gives $K\eps-\frac1{K\eps}>c_K$. As $x\mapsto x-\frac1x$ is increasing on $(0,\infty)$ and $K\eps>0$, it follows that $K\eps>x_K$."
    4. Lines 878–880: "as $\eps_i<c_0/2$ and $c_0<1$, $-(1-c_0/2)<\dots$, so $f_i(1-c_0)\le\dots$, and the middle term is $o(n_i^d)\cdot O(n_i^{-d})\to0$, and the last term tends to $0$ as in~(b)." -> "since $\eps_i<c_0/2$ and $c_0<1$, we have $-(1-c_0/2)<1-\frac32c_0<y_i<1-c_0/2$, so $f_i(1-c_0)\le2\eps_i/\sqrt{1-(1-c_0/2)^2}$. Hence the middle term is $o(n_i^d)\cdot O(n_i^{-d})\to0$, and the last term tends to $0$ by the argument of~(b)."
    5. Lines 1124–1127: "Then $\beta_k+\beta_{k+K}=A_{\iota(k)}$, $\delta_{k+K}=-\delta_k$ and $\delta_k=\Delta(\zeta_km_{\iota(k)})$ (as $\beta_{k+K}=\arcsin(s-\zeta_km_{\iota(k)})$), so $|\delta_k|=\Delta(|m_{\iota(k)}|)$, as $\Delta$ is odd and increasing on $[s-1,1-s]$ (its derivative $f(s+t)+f(s-t)$ is positive on the open interval)." -> "Since $\beta_{k+K}=\arcsin(s-\zeta_km_{\iota(k)})$, we have $\beta_k+\beta_{k+K}=A_{\iota(k)}$, $\delta_{k+K}=-\delta_k$ and $\delta_k=\Delta(\zeta_km_{\iota(k)})$. The function $\Delta$ is odd and increasing on $[s-1,1-s]$, as its derivative $f(s+t)+f(s-t)$ is positive on the open interval; so $|\delta_k|=\Delta(|m_{\iota(k)}|)$."

31. **[cosmetic] Lemma 2.2: "in Lemma" should be "as the data of Lemma".** Line 419–420: "lifts $a_k=1/(\mathrm i-x_k)$ ($k\in F$) in Lemma~\ref{lem:B-lemma2-flats}, the direction" -> "lifts $a_k=1/(\mathrm i-x_k)$ ($k\in F$) as the data of Lemma~\ref{lem:B-lemma2-flats}, the direction"

32. **[cosmetic] Stacked parentheticals (beyond those in issue 29).**
    - Lines 340–341: "with $w=\sum c_ia_i\ne0$ ($c$, and so $w$, is determined up to a nonzero factor, which affects neither $L_w$ nor $\phi_*$ below; for $j=1$, $c$ is a multiple of $(1,-1)$), and for $s>0$ put" -> "with $w=\sum c_ia_i\ne0$, and for $s>0$ put". Then add after \end{lemma}: "Here $c$, and so $w$, is determined up to a nonzero factor, which affects neither $L_w$ nor $\phi_*$; for $j=1$, $c$ is a multiple of $(1,-1)$."
    - Lines 826–827: "in $\Sph^1$ each segment here, of width $\omega'$, is two arcs of length $\omega'$ (possibly abutting), so" -> "in $\Sph^1$ each segment here is two possibly abutting arcs, each as long as its width, so"
    - Lines 1047–1049: "at the boundary (angles $\frac\pi6,\frac\pi6,\frac{2\pi}3$; in $\ball^2$ for $0<\ell\le2$, as $|1-\ell|\le1$ and the apex has squared norm $1-\ell+\frac{\ell^2}3$): two of their side lines" -> "at the boundary, with angles $\frac\pi6,\frac\pi6,\frac{2\pi}3$; for $0<\ell\le2$ they lie in $\ball^2$, as $|1-\ell|\le1$ and the apex has squared norm $1-\ell+\frac{\ell^2}3$. Two of their side lines"
    - Lines 1626–1627: "$(a_i,b_i)$ (for $i=2$, $b_2=0$ and $h_{b_2}=0$)," -> "$(a_i,b_i)$, with $b_2=h_{b_2}=0$,"
    - Line 1680: "the scripts they ran (the independent log, of its own script only; Section~\ref{sec:comp})." -> "the scripts they ran, except that the independent log records only that of its own script (see also Section~\ref{sec:comp})."

33. **[cosmetic] Dangling modifiers.**
    - Line 364: "Putting $\mu=s\kappa$, the direction space" -> "With $\mu=s\kappa$, the direction space"
    - Line 1094: "Writing $\pi=(K+1)\arcsin s+(K-1)\arcsin s$," -> "Since $\pi=(K+1)\arcsin s+(K-1)\arcsin s$,"
    - Line 1130: "; averaging over these $j$," -> "; averaging over these $j$ gives"
    - Line 1209: "Reading the indices of $u$ and $m$ mod $K$, this gives" -> "With the indices of $u$ and $m$ read mod $K$, this gives"
    - Line 1440: "shows that, applied to $k$ lines, that lemma never gives" -> "shows that that lemma, applied to $k$ lines, never gives"

34. **[cosmetic] "Width" of a plank is used (61, 1366) but only "half-width" is defined.** Line 47: "its \emph{half-width} is half their distance" -> "its \emph{width} is their distance and its \emph{half-width} half of that"

35. **[cosmetic] "$d$-sets" sits alongside "$d$-subsets", which is used 20 times.** Lines 532, 1496, 1569 and 1572: "$d$-sets" -> "$d$-subsets".

36. **[cosmetic] Hyphenation is inconsistent with nonnegative, nonempty and nonzero elsewhere.**
    - Line 302: "non-negative" -> "nonnegative"
    - Lines 969 and 1035: "non-collinear" -> "noncollinear" (the Ungar title, 1872, stays as published)

37. **[cosmetic] The ordinal style differs.** Line 687 has "the $j$th", while line 1528 has "$k$-th" and line 1720 has "$j$-th". Fix: "$k$-th" -> "$k$th" and "$j$-th" -> "$j$th".

38. **[cosmetic] A missing article, and the only "i.e." in the paper ("that is" is used elsewhere).** Lines 314–315: "(Main Theorem~(a), i.e.\ Proposition~\ref{prop:alld}," -> "(the Main Theorem~(a), that is, Proposition~\ref{prop:alld},". This is already included in issue 29.12.

39. **[cosmetic] Remark 5.3: "Three points of $\mathcal T$" misreads as three points in the plane.** Line 1043: "Three points of $\mathcal T$" -> "Three vectors $t\in\mathcal T$"

40. **[cosmetic] Appendix C uses "half-widths" for boxes, which clashes with the plank term.** Lines 1624–1625: "and half-widths $h$" -> "and half-side lengths $h$", and "the half-widths in the coordinates" -> "the half-side lengths in the coordinates".

41. **[cosmetic] A local symbol that can be dropped: t_j=j in Appendix A.** Lines 1516–1517: "Put $t_j=j$ and $u_j=(1,t_j,\dots,t_j^{d-1})$" -> "Put $u_j=(1,j,\dots,j^{d-1})$", and "$(V_J)_{ks}=t_{j_s}^{k-1}$" -> "$(V_J)_{ks}=j_s^{k-1}$".

42. **[cosmetic] A cross-reference is imprecise.** The inequality cited at line 1415 is in Section 1.1 (line 181). Line 1415: "of Section~\ref{sec:intro})" -> "of Section~\ref{sec:intro-results})"

43. **[cosmetic] Comma after "in particular".** Lines 254 and 603 have the comma; lines 170 and 422 do not. Fix: "; in particular $\liminf$" -> "; in particular, $\liminf$" (170), and "; in particular $\lambda_d(n)$" -> "; in particular, $\lambda_d(n)$" (422).

44. **[cosmetic, optional] delta_H and delta_F (Section 4.2) sit next to delta and delta_i (distance from the centre, Section 4.3 and the Barrier Theorem).** These are different kinds of quantity in one section. If the rename in issue 5 is made, consider also renaming delta_H -> \Delta_H and delta_F -> \Delta_F (lines 653–746). Delta is unused in Section 4.

45. **[cosmetic] Other local clashes, all low risk.**
    - kappa in the proof of Lemma 2.1 (363) versus kappa_d.
    - Lambda is used three times: line 359, Section 6 flats, and line 1133.
    - a_i is a point count at line 867, versus the lifts a_i.
    - F^1_k–F^3_k (1001–1003) versus the d-subsets F.
    - "Blocks" are arc sums in Section 5.1 but groups of points in Section 6 and Appendix D.
    - Proposition 5.7 indexes H_k for k=0,…,K−1, while Lemma 5.6 uses H_i for i=1,…,K; the proof bridges the two with iota(k)=k+1.

    Rename only if convenient.

46. **[cosmetic, not rendered] Stale comments.**
    - Line 1761: the TODO lists "Propositions B-random, uniform and alld, Corollaries barrier and farpoints, and Lemma heights". The labels "uniform", "farpoints" and "heights" do not exist in this version, so the list cannot guide the author's own check of what the referee sessions alone covered.
    - In macros.tex, the comment "Named main results (Theorems A and B)" and the unused thmA/thmB describe an older layout.
