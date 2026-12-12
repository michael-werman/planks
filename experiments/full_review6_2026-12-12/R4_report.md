# Referee report R4: Section 5 (Simplices), clarity and readability

Line numbers are those of the LaTeX source as given in `P4_simplices.txt` (897–1269).

## 1. Overall verdict

The mathematics of Section 5 checks out: I re-derived every displayed identity and inequality in 5.1–5.2 and the slack values in 5.3, and found no error. It does not read well on a first pass, though. In 5.1, the reader proves the Six-arcs lemma without knowing where its four linear conditions come from. That is only revealed in one subordinate clause 120 lines later (l. 1031–1033). The case split in the lemma's proof (the quantity `h`, pieces I–IV) has no motivation. In 5.2, the most technical objects (`Δ`, `χ`, `W_K`, admissibility, Lemma W) come before any cap has been defined. The labelling (ι, ζ) is never given its geometric meaning. `β_k`, `Φ_j` and `ℓ_j` are each defined two or three times. 5.3 compresses the whole computer proof into two overloaded sentences. Its tests refer to conditions (N), (O1)–(O3), (F) that are defined only in the appendix. It also says nothing about degenerate sets, and its "e_3" clashes with the e_1, e_2 of Proposition 5.7.

**The three changes that would help a reader most:**
1. **5.1: put the reduction first.** State the sine-product bound on the hexagon `(5.2)` before Lemma 5.1, or at least say in the opening paragraph and right after the lemma that `(5.1)` is `(5.2)` with `c = τ/2`. Add one sentence explaining the choice of `k` in the proof (issues 1, 2, 6).
2. **5.2: give the caps a geometric meaning before the formulas.** In the "idea" paragraph, define `C(c,τ)` and say what the labelling means geometrically. Explain `Δ` and `χ` as changes of cap radii, and note that at the pencil the extreme caps of every window just touch. Move Lemma 5.4 (W) after Lemma 5.6 (Caps). Delete the repeated definitions (issues 3, 4, 8–11).
3. **5.3: rewrite the outline as a short list of tests with one-line meanings.** Mention degenerate sets and why `D` is a box, and remove the `e_3` versus `e_1, e_2` clash (issues 5, 7).

## 2. Issues

**1. [major] The origin of the linear conditions (5.1) is hidden. (l. 903–906, 908–915, 1029–1033)**

The opening paragraph speaks of "an inequality for a product of two sines, valid on a hexagon in the plane with coordinates the smaller argument and the sum of the two arguments". This sentence carries three claims and nothing in it can be decoded yet. Lemma 5.1 then states `6τ≥1, 3w≤6τ+1, τ+2w≥1, 3τ+w≥1` with no hint of where they come from. The key fact, that `(5.1)` is exactly `(5.2)` at `c=τ/2`, is never stated. The reader must find it from "applied with c the smaller argument ... shows that t∈G_k if τ=t_k satisfies (5.1)". This also answers the specific question: the split between the lemma and the proposition is natural, but the text does not make clear why the conditions are what they are.

Fix:
- (a) Replace l. 903–906 by:
  > `The side lines cut the unit circle into at most six arcs, and we show that the midpoint of one of them is at distance at least $\frac12$ from all three lines. Each of these distances is $2\sin(\pi c)\sin(\pi(w-c))$, where $2\pi c\le2\pi(w-c)$ are the lengths of two arcs from the midpoint and $2\pi w$ is the total length of three consecutive arcs. This is at least $\frac12$ whenever $(c,w)$ lies in the hexagon cut out by $c\le\frac w2$, $w\le1$ and the linear inequalities~\eqref{eq:sixarc-star}, and $c$ is at least half the length of the arc whose midpoint is used. So it suffices to find an arc for which these linear inequalities hold with $c$ replaced by half its length. Lemma~\ref{lem:sixarc} finds one; it is a statement about six numbers and does not involve the geometry.`
- (b) After `\end{lemma}` (l. 915) add:
  > `In the proof of Proposition~\ref{prop:three}, $2\pi t_i$ are arc lengths, and~\eqref{eq:sixarc-G} is~\eqref{eq:sixarc-star} with $c=\tau/2$.`
- (c) Replace l. 1031–1033 "As \eqref{eq:sixarc-star} persists when $c$ increases, the above, applied with $c$ the smaller argument and $w$ the block (which satisfy $c\le\frac w2$ and $w\le1$), shows that $t\in \mathcal G_k$ if $\tau=t_k$ satisfies~\eqref{eq:sixarc-G}." by:
  > `With $c=\frac\tau2$ and $\tau=t_k$, the conditions~\eqref{eq:sixarc-star} are exactly~\eqref{eq:sixarc-G}, and they persist when $c$ increases. So if $\tau=t_k$ satisfies~\eqref{eq:sixarc-G}, the sine-product bound, applied with $c$ the smaller argument and $w$ the block (so $c\le\frac w2$ and $w\le1$), gives $t\in\mathcal G_k$.`
- (Better still: make "Sine products" (l. 1012–1027) a short lemma placed before Lemma 5.1, so that Lemma 5.1 can be stated as "some `k` satisfies `(5.2)` with `c=t_k/2` for all three blocks containing `t_k`".)

**2. [major] The case split in the proof of Lemma 5.1 is unmotivated. (l. 929–937)**

The quantity `h=3p+2(y+z)-1` and the four pieces appear without explanation. The reader cannot see the rule behind the choice `k=1,0,1,2` until all four bullet points have been checked.

Fix: after "...$q+r\ge y+z$ and $r\ge z$." (l. 937) add:
> `In words: $k$ is an index in the heaviest block $w_0$, namely $k=0$ if $p\ge q$ and $h\ge0$, and otherwise the index of $\max(q,r)$; the inequality $h\ge0$ is half of the condition for the block $w_4$ when $k=0$ (see II below).`

**3. [major] Order in 5.2: `Δ`, `χ`, `W_K`, `f`, admissibility and Lemma 5.4 come before any cap exists. (l. 1079–1109)**

The reader meets the most technical definitions and a full lemma with a two-part proof while having no idea what they are for. `W_K` only makes sense at the last line of the proof of Lemma 5.5 (l. 1142).

Fix:
- (a) Move Lemma `lem:W` and its proof (l. 1086–1109) to just before Proposition `prop:window`. It is used only there (part (a)) and in the appendix (part (b)).
- (b) Before "For $|t|\le1-s$ put" (l. 1079) insert:
  > `An offset $m$ changes the angular radii of the two caps of a hyperplane from $\frac\pi2-\arcsin s$ each to $\frac\pi2-\arcsin(s+m)$ and $\frac\pi2-\arcsin(s-m)$. Below, $\Delta(m)$ is the difference of these two radii and $\chi(m)$ the decrease of their sum, and \emph{admissibility} of $\mu$ is the condition on the offsets, $|m_i|\le\mu$, under which the averaging argument of Lemma~\ref{lem:opposite-caps} works.`

**4. [major] The labelling has no geometric meaning. (l. 1111–1113)**

The idea paragraph (l. 1072–1074) says that caps are numbered by `Z_{2K}` so that windows contain one cap per hyperplane. The formal labelling never says that it encodes this numbering, or which cap is "cap k".

Fix: replace l. 1111 "A \emph{labelling} is" by "We formalise the numbering of the caps. A \emph{labelling} is", and after "put $\zeta_{k+K}=-\zeta_k$." (l. 1113) add:
> `Cap $k$ will be the cap of $H_{\iota(k)}$ on the side of the normal $\zeta_ku_{\iota(k)}$; caps $k$ and $k+K$ belong to the same hyperplane, on opposite sides, and the $K$ caps $k,\dots,k+K-1$ of a window belong to different hyperplanes.`

**5. [major] Section 5.3 is not understandable without the appendix. (l. 1257–1269)**

Two sentences of 60 and 90 words carry the whole method. Several things are missing or undefined:
- (N), (O1)–(O3) and (F) are used without any gloss.
- The witness test is not named (WIT), while WIN is named only at the end.
- Degenerate (coplanar) sets are not mentioned, although the appendix (l. 1588) says it follows "the plan of Section 5.3: degenerate sets are handled directly".
- Nothing says why `D` is a box, given that stereographic coordinates are unbounded in general.
- The motivation (no margin at the pencil) comes after "the search relies on the latter test".

Fix: replace l. 1257–1269 by:
> ```
> The proof (Appendix~\ref{app:tetra}) is computer-assisted; we outline it. A coplanar $P$ spans at most one plane, so $\rho(P)\ge1$. Otherwise $\rho(P)$ depends only on the four facet planes, each given by a unit normal and an offset. Orthogonal maps remove three of these twelve parameters; using them, the signs of the normals and the order of the planes, we make the first normal $(0,0,1)$ and give the others nonnegative third coordinate. The tetrahedron then corresponds to a point of a box $D\subset\R^9$: the four offsets, the first stereographic coordinate of the second normal (its second one is $0$), and both stereographic coordinates of the third and fourth normals. The program covers $D$ by boxes and certifies each box, in exact rational arithmetic, by one of five tests:
> \begin{itemize}
> \item DOM, ORD, INF: no point of the box comes from a normalised tetrahedron, as every point violates, respectively, the condition (N) that the stereographic coordinates lie in the unit disc, one of the ordering conditions (O1)--(O3) of the normalisation, or the condition (F) that every three of the planes meet in $\ball^3$;
> \item WIT: one point $x\in\ball^3$ (a \emph{witness}) is at distance at least $\sin(\pi/8)$ from the four planes, at every point of the box;
> \item WIN: all offsets are at most $\frac35$ in absolute value (so $\mu=\frac35$ is admissible, by Lemma~\ref{lem:W}(b)), and~\eqref{eq:caps-G} holds, for one labelling, at every point of the box; then Lemma~\ref{lem:caps} gives $\rho\ge\sin(\pi/8)$.
> \end{itemize}
> WIN is what lets the search finish near the extremal pencil. At the pencil $\rho=\sin(\pi/8)$ exactly, so a witness has no margin there to absorb the variation of the planes over a box. Lemma~\ref{lem:caps}, in contrast, asks for inequalities between normals and offsets, and at the pencil these hold with a margin: for the labelling with $c_k=q_k:=\cos(k\pi/4)\,e_1+\sin(k\pi/4)\,e_2$ ($k\in\Z_8$, with orthonormal $e_1,e_2$ as in Proposition~\ref{prop:window}) and $\tau_k=s$, condition~\eqref{eq:caps-G} holds with slack $\sqrt2\sin(\pi/8)$ for $(\gamma,\gamma')=(\sqrt2,1)$ if $j=k+1$ and $(1,\sqrt2)$ if $j=k+2$ (the proof of Proposition~\ref{prop:window} with $K=4$). By continuity, WIN succeeds on every small enough box near the pencil, so no region needs a separate argument.
> ```

**6. [major] The "Six arcs" paragraph of the proof of Proposition 5.2 is overloaded. (l. 974–982)**

The goal (endpoints labelled `P_0..P_5` in order, with chords `[P_k,P_{k+3}]`) is stated only at the very end. A 50-word parenthetical about coincident endpoints sits in the middle of the definition of `D,D',E,E'`. The heading "Six arcs" also repeats the name of Lemma 5.1.

Fix: replace l. 974 "\emph{Six arcs.} Each side line" up to "(Figure~\ref{fig:sixarc})." (l. 982) by:
> ```
> \emph{Labelling the endpoints.} Each side line contains two vertices, so it meets $\ball^2$ in a chord with two distinct endpoints on the circle, and any two of the three chords meet, at a common vertex. We label the six endpoints $P_0,\dots,P_5$, indices mod~$6$, in weak counter-clockwise order (coincidences allowed), so that the chords are $[P_k,P_{k+3}]$, $k=0,1,2$ (Figure~\ref{fig:sixarc}). This is possible because the chords meet pairwise: if chords $[A,A']$ and $[C,C']$ meet, then $C$ and $C'$ do not both lie in one open arc of the circle minus $\{A,A'\}$, as the two open arcs lie on opposite sides of the line $AA'$.
>
> In detail, fix one chord $[A,A']$. Each other chord has an endpoint on each of the closed counter-clockwise arcs from $A$ to $A'$ and from $A'$ to $A$; call them $D,D'$ and $E,E'$. An endpoint equal to $A$ or $A'$ lies on both closed arcs; we put it on the arc that does not contain the other endpoint of its chord (which is not $A$ or $A'$, as distinct side lines share at most one point). Name the two chords so that $D$ does not come after $E$ on the first arc and, if $D=E$, $D'$ does not come after $E'$ on the second. If $D\ne E$, then $D'$ does not come after $E'$ either, as otherwise $E$ and $E'$ both lie in the open counter-clockwise arc from $D$ to $D'$ and the two chords would not meet. So $(P_0,\dots,P_5)=(A,D,E,A',D',E')$ is the required labelling.
> ```

**7. [major] `e_3` clashes with `e_1, e_2` in 5.3. (l. 1260 "the first normal is $e_3$"; l. 1266 "$c_k=q_k:=\cos(k\pi/4)\,e_1+\sin(k\pi/4)\,e_2$")**

A reader takes `e_1, e_2, e_3` as the standard basis. But then `e_3` (the first normal) would be orthogonal to every pencil normal `q_k`, and so could not be one of the `±q_k`. The `e_1, e_2` of Proposition 5.7 are arbitrary orthonormal vectors.

Fix: write "the first normal is $(0,0,1)$", and "with orthonormal $e_1,e_2$ as in Proposition~\ref{prop:window}" (both included in the replacement in issue 5).

**8. [minor] No sentence explains what condition `(5.3)` means. (l. 1147–1153)**

Lemma 5.6 is stated with no explanation of `(5.3)`, which is the heart of Step 2.

Fix: before `\begin{lemma}[Caps]` insert:
> `Condition~\eqref{eq:caps-G} below says that the centre $c_j$ of each middle cap of a window is, up to an error term, a nonnegative combination $\gamma c_k+\gamma'c_{k+K-1}$ of the centres of the two extreme caps, with room to spare in the offsets; at the extremal pencil the error term vanishes (see the proof of Proposition~\ref{prop:window}).`

**9. [minor] The key intuition behind Step 1 is missing. (l. 1074–1077)**

At the pencil, the two extreme caps of every window just touch. That is why Step 1 needs an averaging argument rather than a margin. The idea paragraph should say so; it is a one-line check (centres at angle `π−π/K`, radii `π/2−π/(2K)` each).

Fix: replace "Near the pencil, the caps of a window are spread along a half great circle. We show that the two extreme caps of some window meet" by:
> `Near the pencil, the caps of a window are spread along a half great circle, and at the pencil itself the two extreme caps of each window just touch. We show that the two extreme caps of some window still meet`

**10. [minor] `C(c,τ)` is defined too late. (l. 1158–1159)**

`C(c,τ)` is defined inside the proof of Lemma 5.6, although the idea paragraph (l. 1071) already talks about the caps of `H`.

Fix: in l. 1071–1072, after "of points at distance at least $s$ from $H$." add:
> `namely $C(u,s+m)$ and $C(-u,s-m)$, where $C(c,\tau)=\{x\in\Sph^{d-1}:\ip xc\ge\tau\}$ is the closed cap with centre $c$ and angular radius $\arccos\tau=\frac\pi2-\arcsin\tau$.`

Then shorten l. 1158–1159 to "Then $c_{k+K}=-c_k$, and as $|\tau_k|\le s+\mu<1$, the cap $C_k=C(c_k,\tau_k)$ is defined for $k\in\Z_{2K}$."

**11. [minor] `β_k`, `Φ_j` and `ℓ_j` are each defined twice or three times. (l. 1116–1118 versus 1160, 1164, 1171, 1174)**

`β_k` is defined in Lemma 5.5, again at l. 1160 ("write $\beta_k=\arcsin\tau_k$"), and restated at l. 1174. `Φ_j:=` appears in both Lemma 5.5 and the proof of Lemma 5.6.

Fix: replace l. 1169 "So $C_j$ and $C_{j+K+1}$ meet if" through l. 1175 "for some $j\in\Z_{2K}$." by:
> `So $C_j$ and $C_{j+K+1}$ meet if $\Phi_j=\ell_j-\beta_j-\beta_{j+K+1}\ge0$, with $\beta_k=\arcsin\tau_k$ as in Lemma~\ref{lem:opposite-caps}. As $\ell_0+\dots+\ell_{K-1}\ge\pi$, being the length of a path from $c_0$ to $c_K=-c_0$, that lemma gives such a $j$.`

Also delete "; write $\beta_k=\arcsin \tau_k$" at l. 1160.

**12. [minor] Lemma 5.5 is titled "Two nearly opposite caps" but its statement contains no caps. (l. 1115–1120)**

Out of context, the statement is a puzzle about arbitrary reals `ℓ_j`.

Fix: before `\begin{lemma}[Two nearly opposite caps]` add:
> `The next lemma is Step~1 in terms of numbers: in Lemma~\ref{lem:caps}, $\ell_j$ will be the angle between consecutive cap centres and $\frac\pi2-\beta_k$ the radius of cap $k$, so that $\Phi_j\ge0$ says that the nearly opposite caps $j$ and $j+K+1$ meet.`

**13. [minor] The Remark "Equality cases" is overloaded and its title overclaims. (l. 1042–1062)**

The remark packs together three configurations, references to internal pieces of a proof, a convergence proof for `T_ℓ`, a covering-radius computation and an equality check. The title suggests a characterisation, but none is claimed. The phrase "Three points of $\mathcal T$" also collides with "three points in the plane". Lines 1057–1061 repeat Proposition 5.2 and the regular-pencil fact of Section 1.

Fix:
- Retitle it `[Extremal configurations]`.
- Replace l. 1043 "Three points of $\mathcal T$ (up to shifting and reversing the indices) correspond to extremal configurations:" by:
  > `The value $\frac12$ is attained, or approached, by three kinds of configuration, with the following arc vectors $t\in\mathcal T$ (up to shifting and reversing the indices):`
- Set the three cases as an `itemize`, and drop the parentheticals "(a large arc)" and "(in pieces I and II of the proof of Lemma~\ref{lem:sixarc})".
- Start a new paragraph `\emph{Tiny triangles at the boundary.}` at "The last are the limit".
- Replace l. 1056–1061 ("In all three cases ... $0,\frac\pi6,-\frac\pi6$.") by:
  > `Equality holds at $(\frac12,\frac{\sqrt3}2)$, at distances $\frac{\sqrt3}2,1,\frac12$ from the lines of directions $0,\frac\pi6,-\frac\pi6$. (For the other two configurations the value $\frac12$ is Proposition~\ref{prop:three} and the regular pencil of Section~\ref{sec:intro}.)`

**14. [minor] The section introduction gives no roadmap, and "matching" is misleading. (l. 899)**

The upper bound matches the lower bounds only for `d=2,3`.

Fix: replace l. 899 by:
> `This section proves lower bounds for simplices, $n=d+1$, to be compared with the upper bound $\sin(\pi/(2(d+1)))$ of Corollary~\ref{cor:simplex}. Section~\ref{sec:three} settles $d=2$ by hand; Section~\ref{sec:window} proves the bound for all $d$ near the extremal pencil; and Section~\ref{sec:tetra} combines its main tool with a computer search to settle $d=3$.`

**15. [minor] The off-by-one in hyperplane indices forces an awkward re-indexing. (l. 1111, 1148, 1189, 1208–1209)**

Lemma 5.6 indexes the hyperplanes `1..K`, while Proposition 5.7 indexes them `0..K-1`. The proof of Proposition 5.7 therefore has to say "taken as its $H_1,\dots,H_K$ in this order, with $\iota(k)=k+1$ ... Reading the indices of $u$ and $m$ mod $K$".

Fix: let the labelling be a bijection from `{0,…,K−1}` onto the index set of the hyperplanes, whatever it is. Then Proposition 5.7 uses ι = identity, and the first sentence of its proof becomes "Apply Lemma~\ref{lem:caps} with $\iota$ the identity, the given signs and $\mu=\bar m$; this gives $c_k=\zeta_ku_k$ and $\tau_k=s+\zeta_km_k$ (indices of $u$, $m$ mod $K$)". Alternatively, number the hyperplanes of Proposition 5.7 `H_1..H_K`.

**16. [minor] The statement of Proposition 5.2 is wordy. (l. 962–965)**

"one such point is the midpoint of one of the arcs into which the endpoints of the chords $L\cap\ball^2$, $L$ a side line, cut the circle".

Fix: replace l. 962–964 (up to "cut the circle.") by:
> `The three side lines of a triangle with vertices in $\ball^2$ cut the unit circle into at most six arcs, and the midpoint of one of these arcs is at distance at least $\frac12$ from all three side lines.`

**17. [minor] The "Sine products" claim is buried. (l. 1012–1016)**

The claim is introduced by a bare "If", and its region is called a "convex polygon" here but a "hexagon" at l. 904.

Fix: replace "\emph{Sine products.} If" with "\emph{Sine products.} We claim: if". Replace "define the convex polygon" with "define the convex hexagon", and "on the polygon" (l. 1027) with "on the hexagon".

**18. [minor] Notation collisions across the section.**
- `τ` is `t_k` in Lemma 5.1, a cap offset `τ_k` in 5.2, and a generic argument of `C(c,τ)`.
- `c` is the sine-product variable, the cap centres `c_k`, the real `c` in the identity at l. 1219–1221, and `c(d,ε_0)` in Section 1.
- `s` in 5.2 is `sin(π/(2K))`, but l. 1066 sends the reader to Figure `fig:d3`, where `s=0.3` and `s→0` is the cluster parameter.
- `ℓ` denotes both angles `ℓ_j` and the triangle size in `T_ℓ`.
- The points `P_0..P_5` clash with the set `P` in the statement being proved.

Fix: rename the triangle size `ℓ` to `\epsilon`. At l. 1066 write "Figure~\ref{fig:d3}, right, shows the pencil for $d=3$; its $s$ is a different parameter". Rename `P_k` to `Q_k`, or accept it but avoid "set $P$" in the same proof. For `a,b,c` see issue 19.

**19. [minor] The identity at l. 1219–1225 uses `a,b,c` inside a proof where `c_k` are the cap centres.**

Fix: replace `$a,b,c$` with `$\phi,\psi,\theta$` throughout l. 1219–1225:
> `\sin(\psi-\phi)\,v(\theta)=\sin(\psi-\theta)\,v(\phi)+\sin(\theta-\phi)\,v(\psi)`

and "With $\phi=k\pi/K$, $\psi=(k+K-1)\pi/K$ (so $\sin(\psi-\phi)=\sin(\pi/K)$) and $\theta=(k+i)\pi/K$".

**20. [minor] Line 1065 says the bound holds "exactly in an explicit neighbourhood".**

"Exactly" is ambiguous here; it could mean equality.

Fix: "The lower bound $\sin(\pi/(2(d+1)))$ of Conjecture~\ref{conj:simplex} holds not only in the limit for hyperplanes tending to the centre (the Barrier Theorem~(a)) but for every configuration in an explicit neighbourhood of the extremal pencil".

**21. [minor] One paragraph treats two cases. (l. 939–945)**

The paragraph covers pieces I/II and III/IV together, plus a closing remark about `w_0, w_1`, with nested parentheticals such as "($\tau=q$ in I, $\tau=p$ in II)".

Fix: split it into "\emph{Pieces I and II.} Let $\tau=\max(p,q,r)$, that is, $\tau=q$ in I and $\tau=p$ in II. ...", then "\emph{Pieces III and IV.} Let $\tau=\max(q,r)$, that is, $\tau=q$ in III and $\tau=r$ in IV. ...", and make the final sentence (l. 943–945) its own paragraph.

**22. [minor] The proof of Lemma 5.1 starts with an undefined `u`. (l. 918)**

"Write a block containing $t_k$ as $w=\tau+u$".

Fix: "Write a block containing $t_k$ as $w=\tau+u$, where $u$ is the sum of its other two entries, and let $v=1-w$ ...". At l. 919 also replace "they hold if" with "these two conditions hold if".

**23. [minor] Lemma 5.4(b) is unmotivated in the text. (l. 1089)**

Part (a) already gives an admissible `μ` for `K=4`; the reader is not told why (b) is needed.

Fix: "(b) For $K=4$, $\mu=\frac35$ is admissible; (a) gives only $\mu\le\frac45-s\approx0.417$ (used in Appendix~\ref{app:tetra})."

**24. [minor] No picture for 5.2.**

The caps, windows and the touching extreme caps carry the whole argument, but there is no figure for them. (Figure `fig:d3` shows only planes.)

Action: add a small figure for `d=2` (`K=3`), where the caps are arcs of the circle. Show the six caps numbered `0..5`, one window highlighted, and its two extreme caps touching at the pencil.

**25. [minor] Long sentences in the proof of Lemma 5.5. (l. 1135–1138)**

One sentence carries three facts: `Λ≥π`, the formula for `ΣA_i`, and a telescoping argument with a choice of `a`.

Fix: end the sentence after "$=\pi+\sum_i\chi(m_i)$." and start a new sentence "The summands $|\delta_{j+1}-\delta_j|$ are $K$-periodic in $j$, ...".

**26. [cosmetic] Parenthetical in the statement of Lemma 5.1. (l. 909–910)**

"(the \emph{blocks}; $w_{k-2}$, $w_{k-1}$ and $w_k$ are the three blocks containing $t_k$)".

Fix: "and let $w_i=t_i+t_{i+1}+t_{i+2}$. We call the $w_i$ \emph{blocks}; $w_{k-2}$, $w_{k-1}$ and $w_k$ are the three blocks containing $t_k$. Then ...". Optionally display `(5.1)` as
> `6\tau\ge1,\quad\text{and, for }w=w_{k-2},w_{k-1},w_k:\quad 3w\le6\tau+1,\quad \tau+2w\ge1,\quad 3\tau+w\ge1.`

**27. [cosmetic] Parenthetical after the display of the four pieces. (l. 935)**

"(each also defined by $t\ge0$, ... and $t_i<\frac13$)".

Fix: replace it with a sentence after the display: "Each piece is also subject to the standing conditions $t\ge0$, $\sum_it_i=1$, $w_0\ge w_1,\dots,w_5$, $p\ge r$ and $t_i<\frac13$. We show that ...".

**28. [cosmetic] "window" is defined and then dropped. (l. 1073; 1162)**

The term is defined in the idea paragraph but not used in the proof it describes.

Fix: at l. 1162 replace "it suffices to find a common point of $K$ consecutive caps" with "it suffices to find a common point of the caps of one window".

**29. [cosmetic] Clutter after Proposition 5.7. (l. 1204–1205)**

The parenthetical "(A pencil is not the set of facet hyperplanes of a simplex, but simplices give the same limit value $\sin(\pi/(2K))$; see Corollary~\ref{cor:simplex}.)" repeats Section 1.

Fix: delete it.

**30. [cosmetic] Line 1070: "$K=d+1$ $(=\binom{d+1}d)$".**

Fix: "$K=d+1=\binom{d+1}d$, the number of facet hyperplanes,".

**31. [cosmetic] Compressed step in the proof of Lemma 5.4(a). (l. 1094)**

"As $(K+1)^2-4K=(K-1)^2>0$, $s+\mu<1$." skips a step.

Fix: "As $(K+1)^2-4K=(K-1)^2>0$, we have $2\sqrt K<K+1$, so $s+\mu<1$."

**32. [cosmetic] `W` versus `W_4`. (l. 1101)**

"$W(t)=W_4(t)$" introduces a second name for the same function.

Fix: keep `W_4` throughout (b), or say "write $W=W_4$".

**33. [cosmetic] The auxiliary `μ` in Lemmas 5.5 and 5.6.**

"$\max_i|m_i|\le\mu$ for an admissible $\mu$" introduces a `μ` that plays no further role. Admissibility is inherited by smaller values.

Fix: "with $\max_i|m_i|$ admissible" in Lemma 5.6, and similarly "$m_1,\dots,m_K$ with $\max_i|m_i|$ admissible" in Lemma 5.5.

**34. [cosmetic] Notation `dist(X,YZ)` is not explained. (l. 971)**

Fix: "$\dist(X,YZ)=\frac12|XY|\,|XZ|$, where $YZ$ is the line through $Y$ and $Z$ (the \emph{chord identity})".

**35. [cosmetic] Parentheticals in Step 1 of Lemma 5.6. (l. 1167–1169)**

"(if $\omega=0$ this is the common centre, and if $\omega=\pi$ any half great circle will do)" interrupts the argument.

Fix: move it to the end of the sentence as a separate clause, or delete it. The case `ω=π` is covered by "a shortest great-circle arc", since any half great circle is one.

**36. [cosmetic] The definedness check for `β_k` comes after `β_k` is used. (l. 1116 versus 1123)**

The proof of Lemma 5.5 starts by checking that the `β_k` are defined, after the statement has already used them.

Fix: in the statement write "put $\beta_k=\arcsin(s+\zeta_km_{\iota(k)})$ (defined, as $|s\pm m_i|\le s+\mu<1$)", and delete the first sentence of the proof up to "are defined."

**37. [cosmetic] English and idiom.**
- l. 904: "a hexagon in the plane with coordinates the smaller argument and the sum" (replaced in issue 1).
- l. 1201: "passes within $\bar m$ of the centre": fine, but "at distance at most $\bar m$ from the centre" matches the hypothesis `|m_k|≤\bar m` more directly.
- l. 1263: "Near the pencil the search relies on the latter test" refers to "the latter" across a list of five tests (replaced in issue 5).
