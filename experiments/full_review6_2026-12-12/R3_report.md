# Referee report R3: Section 4 (Lower bounds), clarity and readability

Scope: source lines 586-896 of `P3_lower.txt` (Section 4: Lemmas 4.1-4.5, Proposition 4.6, Corollary 4.7, Section 4.3 and Remark 4.10). Line numbers below are the source line numbers printed in that file.

## 1. Overall verdict

The mathematics is correct. I re-derived every step of Lemmas 4.1-4.5, Proposition 4.6 (including the exact arithmetic), Corollary 4.7, Proposition 4.8, the Barrier Theorem, Corollary 4.9 and Remark 4.10, and found no error. The section is still hard to read on a first pass.

- **Roadmap (588-597).** It is a single dense paragraph. It uses ε, "tilts" and "levels" before they are defined, and it never shows the one inequality chain the whole of Section 4.2 is built to prove. That chain appears only at line 743, inside a proof.
- **Notation.** The reader must carry ψ_H, γ_H, s_H, τ_H, δ_H and m_0, plus F-versions with separate conventions for dependent sets that are set out in two places (626, 657-658). γ is not needed at all (issue 2).
- **The barrier proofs (841-881).** These are 40 lines of run-in prose with no displays. The key idea, that slabs far from the centre cut wider segments, is never said.

**The three changes that would help a reader most:**
1. Rewrite the roadmap as three steps. Open Section 4.2 with the displayed master chain (now line 743) and say which lemma gives which inequality. This also settles the "sum over H versus sum over F" question in one place (issues 1, 3).
2. Remove the tilt γ. Write the tilt budget as Σ_F cos ψ_F ≥ 1/ε, so that the "Tilts" step becomes two lines of Cauchy-Schwarz. Merge the two standing-assumption paragraphs, and make Localisation a numbered lemma (issues 2, 4).
3. Restructure Section 4.3 (issues 5-8):
   - add a two-sentence intuition and define segment width;
   - display the split inequality in (a), (b) and Corollary 4.9;
   - split (b) into steps;
   - cut the parenthetical alternative proof of (a).

## 2. Issues (most important first)

**1. [major] Roadmap (588-597), "Bang's sign argument (Lemma~\ref{lem:bang}) gives a unit vector $v$ such that, when $K\eps$ is close to $1$, ... their tilts, summed over $d$-subsets, are at most $K-1/\eps$ ... We then compare two second moments ..."**

*Problem:*
- ε, "tilts", "levels" and "heights" are used before they are defined.
- "two second moments" is never identified.
- Lemma 4.4 is cited before Lemma 4.3.
- The overall idea (a stability version of Bang's bound) is never stated. Line 1435-1437 of the paper states it well, but in Section 7.

*Fix:* replace lines 588-597 by:
```latex
This section proves lower bounds for all $n>d$, simplices included; Section~\ref{sec:simplices} treats simplices
in more detail. The idea is a stability version of Bang's bound $K\rho(P)\ge1$: if $K\rho(P)$ is close to $1$, the
spanned hyperplanes must be nearly parallel and the points nearly at one height, and this is impossible. Fix $P$
with $\eps=\rho(P)$ and a unit vector $v$, and call $\ip xv$ the \emph{height} of $x$.
\begin{enumerate}[label=(\arabic*)]
  \item Bang's sign argument (Lemma~\ref{lem:bang}) gives a $v$ to which the normals of the spanned hyperplanes
    are, on average, nearly parallel (Lemma~\ref{lem:tilt}).
  \item As each spanned hyperplane passes through $d$ of the points, such hyperplanes stay close, in mean square,
    to the mean height of the points (Lemma~\ref{lem:incidences}).
  \item But Bang's bound, applied to balls in $\ball^d$ below and above that height, needs many hyperplanes that
    are tilted or far from it (Lemma~\ref{lem:two-caps}).
\end{enumerate}
Comparing (2) and (3) (Lemma~\ref{lem:second-moment}) gives $K\lambda_d(n)\ge1+\frac1{45}$ for all $d\ge2$ and
$n>d$ (Proposition~\ref{prop:alld}), and the larger constant $\kappa_d$ as $n\to\infty$
(Corollary~\ref{cor:bang-large-n}). Section~\ref{sec:barrier}, which does not depend on
Sections~\ref{sec:bang}--\ref{sec:alld}, treats near-central configurations.
```

**2. [major] The tilt γ is unnecessary, and Lemma 4.2 is overloaded (619-647, 731-737).**

*Problem:*
- The Lemma 4.2 statement packs in a definition (orientation, ψ_H, γ_H, γ_F), an existence claim, ε>0, the inequality and a claim about -v.
- γ_H, γ_F, γ̄, z and the monotonicity of 2y-y² serve only to derive (4.3).
- With cos ψ_F, (4.3) is a two-line Cauchy-Schwarz bound. The two are equivalent: Σγ_F ≤ K-1/ε is the same as Σ cos ψ_F ≥ 1/ε.
- γ, ψ_F and Lemma 4.2 are not used outside Section 4 (checked in the full source).

*Fix:* replace lines 619-647 (from "From now on, up to the end of Section~\ref{sec:alld}, $d\ge2$" to "and $t_p=t(p)$ for $p\in P$.") by:
```latex
From now on, up to the end of Section~\ref{sec:alld}, $n>d\ge2$, $P\subset\ball^d$ is an $n$-point set with
$\eps=\rho(P)<\infty$, and $\theta_{n,d}=\frac{n-d}{n(d-1)}$; $F$ ranges over the $K$ $d$-subsets of $P$, dependent
ones included, and $H(F)$ is the hyperplane of an independent $F$. For $H\in\mathcal H_P$ write
$H=\{\ip x{u_H}=m_H\}$ with $|u_H|=1$.

Given a unit vector $v$, orient each $H\in\mathcal H_P$, replacing $(u_H,m_H)$ by $(-u_H,-m_H)$ if needed, so that
$\ip{u_H}v\ge0$, and let $\psi_H\in[0,\pi/2]$, the \emph{tilt} of $H$, be the angle between $u_H$ and $v$; thus
$\cos\psi_H=|\ip{u_H}v|$. Put $\psi_F=\psi_{H(F)}$ if $F$ is independent and $\psi_F=\pi/2$ if $F$ is dependent.
For $-v$ in place of $v$ one can take $(-u_H,-m_H)$ in place of $(u_H,m_H)$, and every $\psi_H$ is unchanged. The
\emph{height} of $x$ is $t(x)=\ip xv$, and $t_p=t(p)$ for $p\in P$.

\begin{lemma}[Tilt budget]\label{lem:tilt}
$\eps>0$, and there is a unit vector $v$ with
\begin{equation}\label{eq:tilt}
\sum_F\cos\psi_F\ge\frac1\eps ;
\end{equation}
$-v$ then also satisfies~\eqref{eq:tilt}.
\end{lemma}

\begin{proof}
As $\eps<\infty$, some $F$ is independent. Every $x\in\ball^d$ is within $\eps$ of some $H\in\mathcal H_P$, so the
closed $\eps$-slabs around the hyperplanes $H(F)$, $F$ independent (with repetition), cover $\ball^d$. By
Lemma~\ref{lem:bang} some unit vector $v$ has $\eps\sum_{F\text{ indep}}|\ip{u_{H(F)}}v|\ge1$. Hence $\eps>0$,
and~\eqref{eq:tilt} holds, as $\cos\psi_F=|\ip{u_{H(F)}}v|$ for independent $F$ and $\cos\psi_F=0$ for dependent
$F$. Both sides of~\eqref{eq:tilt} are unchanged when $v$ is replaced by $-v$.
\end{proof}

Up to the end of Section~\ref{sec:alld}, $v$ is fixed as in Lemma~\ref{lem:tilt}. Only~\eqref{eq:sm-tilt} below
uses~\eqref{eq:tilt}; the other lemmas hold for every unit vector $v$.
```
Then replace the "Tilts" paragraph (731-737) by:
```latex
\emph{Tilts.} For every $F$, $s_F^2=1-\cos^2\psi_F$. By Cauchy--Schwarz and~\eqref{eq:tilt},
$\sum_F\cos^2\psi_F\ge\frac1K\bigl(\sum_F\cos\psi_F\bigr)^2\ge\frac1{K\eps^2}$, so
\begin{equation}\label{eq:sm-tilt}
\textstyle\sum_Fs_F^2\le K-\frac1{K\eps^2}=\frac1\eps\Bigl(K\eps-\frac1{K\eps}\Bigr).
\end{equation}
```
This cuts four symbols and one monotonicity argument, and it merges the two standing-assumption paragraphs. It also removes the confusing parenthetical "(Lemma~\ref{lem:two-caps} below holds for every unit vector $v$ with this orientation)" at line 646.

**3. [major] The opening of Section 4.2 (651-659) is out of order, and the master chain is hidden in a proof (743).**

*Problem:*
- Line 655 uses δ_F and s_F, which are defined two sentences later (657-658).
- "τ_H is the level of H" is said twice (652, 654).
- "sums over d-subsets, dependent ones included" (656) is repeated at 658-659.
- "level hyperplanes {t(x)=const}" (653) clashes with "level of H".
- "it vanishes with the tilt" (654) is unidiomatic.
- The H-versus-F bridge (739-740) appears only at the end of Lemma 4.5.

*Fix:* replace lines 651-659 by:
```latex
Let $m_0=\frac1n\sum_{p\in P}t_p$ be the mean height of the points. For $H\in\mathcal H_P$ put
\[
s_H=\sin\psi_H,\qquad\tau_H=m_H\cos\psi_H,\qquad\delta_H=m_0-\tau_H .
\]
So $s_H$ is the sine of the angle between $H$ and the horizontal hyperplanes $\{t(x)=\text{const}\}$; $\tau_H$, the
\emph{level} of $H$, is the height of the point of $H$ nearest the centre; and $\delta_H$ is the signed distance of
this level from $m_0$. For a $d$-subset $F$ put $(s_F,\tau_F)=(s_{H(F)},\tau_{H(F)})$ if $F$ is independent and
$(s_F,\tau_F)=(1,0)$ if $F$ is dependent, and $\delta_F=m_0-\tau_F$; thus $s_F=\sin\psi_F$ for every $F$.

For $\eps<1$ we shall prove the chain
\begin{equation}\label{eq:chain}
\frac{1-\eps^2-2\eps^3}{6\eps}<\sum_{H\in\mathcal H_P}(s_H^2+\delta_H^2)\le\sum_F(s_F^2+\delta_F^2)
\le(2+\theta_{n,d})\sum_Fs_F^2\le\frac{2+\theta_{n,d}}\eps\Bigl(K\eps-\frac1{K\eps}\Bigr).
\end{equation}
The first inequality is Lemma~\ref{lem:two-caps}. The second holds as every $H$ is $H(F)$ for some $F$ and all terms
are nonnegative. The third is Lemma~\ref{lem:incidences}, and the last is the tilt budget, in the form~\eqref{eq:sm-tilt}.
All of them rest on the following localisation lemma.
```
Then replace the "Conclusion" paragraph and its display (739-746) by:
```latex
\emph{Conclusion.} For each $H\in\mathcal H_P$ choose an independent $F_H$ with $H(F_H)=H$; distinct hyperplanes get
distinct sets, and $(s_H,\delta_H)=(s_{F_H},\delta_{F_H})$. This gives the second inequality of~\eqref{eq:chain}; the
first and third are Lemmas~\ref{lem:two-caps} and~\ref{lem:incidences}, and the last is~\eqref{eq:sm-tilt}.
Comparing the two ends of~\eqref{eq:chain} gives~\eqref{eq:second-moment}.
```

**4. [major] Localisation (661-666) is an unnumbered run-in paragraph, yet it is cited as "by localisation" three times (678, 707) and holds two unrelated claims in one sentence.**

*Fix:* replace lines 661-666 by:
```latex
Within $\ball^d$, a hyperplane $H$ stays within height $s_H$ of its level:
\begin{lemma}[Localisation]\label{lem:local}
\begin{enumerate}[label=(\roman*)]
  \item If $H\in\mathcal H_P$, $y\in\ball^d$ and $\dist(y,H)\le\eps$, then $|t(y)-\tau_H|\le s_H+\eps$.
  \item If $F$ is a $d$-subset of $P$ and $p\in F$, then $|t_p-\tau_F|\le s_F$.
\end{enumerate}
\end{lemma}
\begin{proof}
(i) Write $u=u_H$, $a=\cos\psi_H$ and $c_H=m_Hu$, and let $y'=y-(\ip yu-m_H)u\in H$. Then $y'-c_H\perp u$ and
$|y'-c_H|^2=|y|^2-\ip yu^2\le1$, and $|v-au|^2=1-a^2=s_H^2$; so, as $t(c_H)=\tau_H$,
$|t(y')-\tau_H|=|\ip{y'-c_H}{v}|=|\ip{y'-c_H}{v-au}|\le s_H$. Also $|t(y)-t(y')|=a|\ip yu-m_H|\le\eps$.
(ii) For independent $F$, take $H=H(F)$ and $y=p=y'$ in the proof of~(i); for dependent $F$, $|t_p|\le1=s_F$ and
$\tau_F=0$.
\end{proof}
```
Replace "by localisation" at 678 and "localisation gives" at 707 by "by Lemma~\ref{lem:local}(i)" and "Lemma~\ref{lem:local}(ii) gives".

**5. [major] Section 4.3 gives no intuition for w_ε, and "width" is undefined (796-800, 803-811).**

*Problem:*
- The reader is not told why Proposition 4.8 yields a barrier: a slab far from the centre cuts a wider segment (up to 2 arcsin √ε, against 2 arcsin ε at the centre).
- The width of a spherical segment is defined only inside the proof (825), by citation.
- Line 796 refers forward to Corollary 4.9 before the reader knows what it is.

*Fix:* replace lines 796-800 by:
```latex
We prove the Barrier Theorem of Section~\ref{sec:intro-results} from Proposition~\ref{prop:nearcentral}, a direct
consequence of the covering theorem of Glazyrin, Karasev and Polyanskii~\cite[Corollary~1.15]{GKP}: spherical
segments (parts of the sphere between two parallel hyperplanes; the segment
$\{x\in\Sph^{d-1}:\phi_-\le\angle(x,u)\le\phi_+\}$ has width $\phi_+-\phi_-$) that cover the sphere have total width
at least $\pi$. Zones are the segments symmetric about the centre. A closed $\eps$-slab at distance $\mu$ from the
centre meets the sphere in a segment of width $w_\eps(\mu)$, which grows from $2\arcsin\eps$ at $\mu=0$ to
$2\arcsin\sqrt\eps$ at $\mu=1-\eps$. So slabs far from the centre are more efficient, and the bound of the zone
theorem survives as long as few spanned hyperplanes are far from the centre. For $n=d+1$ the bound of the Barrier
Theorem~(a) is attained in the limit (Corollary~\ref{cor:simplex} and Figure~\ref{fig:d3}).
```

**6. [major] Barrier Theorem (b) proof (856-871).** This is 16 lines of prose with the two key inequalities inline (862, 865). One inline formula ends in "→ ... d!, and C_* is at least this", where it is unclear what tends to what. Three hypotheses are handled in one paragraph without signposts.

*Fix:* replace lines 856-871 by:
```latex
\emph{Barrier Theorem~(b).} Recall the hypotheses, for a fixed $\delta\in[0,1)$: (H1) at most $o(n_i^{d/2})$
spanned hyperplanes of $P_i$ are farther than $\delta$ from the centre; (H2) at most $o(\sqrt{n_i})$ points of $P_i$
are; (H3) all spanned hyperplanes pass within $\delta_i$ of the centre, with $\limsup_i\delta_i\le\delta$. Let
$K_i=\binom{n_i}d$ and $C_*=\liminf_in_i^d\eps_i$, which we may assume finite; pass to a subsequence with
$n_i^d\eps_i\to C_*$, so that $n_i^d\eps_i\le C_*+1$ for large $i$ and $\eps_i\to0$.

\emph{Step 1: under (H1), $C_*\ge\frac\pi2\sqrt{1-\delta^2}\,d!$.} Let $h_i=o(n_i^{d/2})$ be the number of spanned
hyperplanes farther than $\delta$ from the centre. For large $i$, $\eps_i<1-\delta$. In
Proposition~\ref{prop:nearcentral}, each of the at most $K_i$ hyperplanes within $\delta$ of the centre contributes
at most $f_i(\delta)$, which is $\ge0$, and each of the $h_i$ others at most $2\arcsin\sqrt{\eps_i}$. So
\[
\pi\le K_i\bigl[\arccos(\delta-\eps_i)-\arccos(\delta+\eps_i)\bigr]+2h_i\arcsin\sqrt{\eps_i}.
\]
As $2\arcsin y\le\pi y$ for $0\le y\le1$, the last term is at most $\pi h_i\sqrt{C_*+1}\,n_i^{-d/2}\to0$. By the mean
value theorem the bracket is $2\eps_i/\sqrt{1-y_i^2}$ for some $y_i$ between $\delta-\eps_i$ and $\delta+\eps_i$, so
\[
n_i^d\eps_i\ \ge\ \frac{n_i^d}{K_i}\cdot\frac\pi2\sqrt{1-y_i^2}\,\Bigl(1-\frac{2h_i}\pi\arcsin\sqrt{\eps_i}\Bigr)
\ \longrightarrow\ \frac\pi2\sqrt{1-\delta^2}\,d!.
\]

\emph{Step 2: (H2) implies (H1).} A spanned hyperplane farther than $\delta$ from the centre contains only points
farther than $\delta$, so it is spanned by $d$ of these $a_i=o(\sqrt{n_i})$ points; there are at most
$\binom{a_i}d\le a_i^d/d!=o(n_i^{d/2})$ such hyperplanes.

\emph{Step 3: under (H3), the bound holds.} For $\delta'\in(\delta,1)$ and large $i$, no spanned hyperplane is
farther than $\delta'$, so (H1) holds with $\delta'$, and Step~1 gives the bound with $\delta'$; let
$\delta'\downarrow\delta$.

Finally, if one of the hypotheses holds for every $\delta\in(0,1)$, the bound holds for every such $\delta$; let
$\delta\to0$.
```

**7. [major] Corollary 4.9 proof (873-881).** Three classes of hyperplanes, each with a count bound and a term bound, are packed into one sentence with nested parentheses (874-877). The resulting inequality is inline.

*Fix:* replace lines 874 ("Split") to 881 by:
```latex
Split the spanned hyperplanes into three classes:
\begin{itemize}
  \item at most $K_i$ within $\eta$ of the centre, each contributing at most $f_i(\eta)$;
  \item at most $h_i'=o(n_i^d)$ at distance in $(\eta,1-c_0]$, each contributing at most $f_i(1-c_0)$, as $f_i$ is
    nondecreasing on $[0,1-\eps_i]$;
  \item at most $h_i''=o(n_i^{d/2})$ farther than $1-c_0$, each contributing at most $2\arcsin\sqrt{\eps_i}$.
\end{itemize}
As $f_i\ge0$ on $[0,1-\eps_i]$, Proposition~\ref{prop:nearcentral} gives
\[
\pi\le K_if_i(\eta)+h_i'f_i(1-c_0)+2h_i''\arcsin\sqrt{\eps_i}.
\]
By the mean value theorem, $f_i(1-c_0)=2\eps_i/\sqrt{1-y_i^2}$ for some $y_i$ between $1-c_0\pm\eps_i$; as
$\eps_i<c_0/2$ and $c_0<1$, $-(1-c_0/2)<1-\frac32c_0<y_i<1-c_0/2$, so
$f_i(1-c_0)\le2\eps_i/\sqrt{1-(1-c_0/2)^2}=O(n_i^{-d})$. So the middle term is $o(n_i^d)\cdot O(n_i^{-d})\to0$, and
the last tends to $0$ as in~(b). Step~1 of~(b), with $\eta$ in place of $\delta$, now gives
$C_*\ge\frac\pi2\sqrt{1-\eta^2}\,d!$; let $\eta\downarrow0$.
```

**8. [minor] Barrier Theorem (a), alternative proof (849-854), "(Alternatively, by compactness: ... applied to the distinct $H_k$.)"**

*Problem:* This is a 6-line parenthetical second proof inside a proof. The introduction (line 175) already says that (a) "follows from the zone theorem by compactness".

*Fix:* delete from "(Alternatively, by compactness:" to "applied to the distinct $H_k$.)". If it is worth keeping, move it to a one-paragraph remark after the proof.

**9. [minor] Lemma 4.3 proof (673-685): the claim is buried after "We show:", and there is no intuition for why Bang's bound on balls gives large L_H.**

*Fix:* insert before Lemma 4.3 (line 668):
```latex
If all spanned hyperplanes were horizontal at height $m_0$, the part of $\ball^d$ far below that height would be
uncovered. Bang's bound, applied to balls in that part, shows that many hyperplanes must reach it, and those have
large $s_H$ or $\delta_H$.
```
In the proof, replace "We show: for every $j\ge1$ with" with:
```latex
\emph{Claim.} For every $j\ge1$ with
```
and start a new paragraph at "Let $0<w<$" with "\emph{Proof of the claim.} Let $0<w<$".

Before "Let $\Xi(\alpha)=$" (686), insert:
```latex
Squaring and summing these lower bounds gives about $\frac1{2\eps}\int_0^1(1-x)^2\,dx=\frac1{6\eps}$ when
$m_0=0$; the rest of the proof makes this precise for every $m_0$.
```

**10. [minor] Order of Lemmas 4.3 and 4.4 versus the roadmap.** Both the roadmap (593-595) and line 655 present Incidences before Two balls, but the text proves them in the opposite order.

*Fix:* move Lemma 4.4 (701-719), together with its proof, before Lemma 4.3 (668-699). The narrative is then: tilt budget, localisation, incidences (upper side), two balls (lower side), comparison. No other change is needed, since labels are used throughout.

**11. [minor] Notation clash: δ.** δ_H and δ_F (653-747) mean "mean height minus level". Twenty lines later, δ, δ_i and δ' (845-871) mean "distance from the centre", and so does δ in the Barrier Theorem statement. A reader moving from 4.2 to 4.3 meets two δ's within a page.

*Fix:* in lines 651-747 rename `\delta_H`, `\delta_F`, `\delta_{F_H}` to `\Delta_H`, `\Delta_F`, `\Delta_{F_H}`. Section 5's function Δ(t) is unrelated and far away; if that matters, use `e_H`, `e_F` instead. The Barrier Theorem's δ cannot change, because it is in the introduction.

**12. [minor] Notation clash: m_0.** m_0 (651) looks like one of the offsets m_H, but it is the mean height of the points. It appears next to m_H in τ_H = m_H cos ψ_H and in R = ½(1+m_0-w-ε).

*Fix:* rename `m_0` to `\bar t` throughout lines 651-719, since it is the mean of the t_p. For example, "Let $m_0$ be the mean of the heights $t_p$." becomes "Let $\bar t=\frac1n\sum_{p\in P}t_p$ be the mean height of the points."

**13. [minor] There are too many per-hyperplane symbols to track from prose alone (651-659).**

*Fix:* after the definitions of issue 3, or instead of the sentence "So $s_H$ is the sine ... from $m_0$.", give a small table:
```latex
\begin{center}\small
\begin{tabular}{@{}lll@{}}
\toprule
symbol & meaning & dependent $F$\\
\midrule
$t(x)=\ip xv$, $t_p=t(p)$ & height & ---\\
$m_0$ & mean of the $t_p$ & ---\\
$\psi_H\in[0,\frac\pi2]$ & tilt: angle between $u_H$ and $v$ & $\psi_F=\frac\pi2$\\
$s_H=\sin\psi_H$ & sine of the tilt & $s_F=1$\\
$\tau_H=m_H\cos\psi_H$ & level: height of the point of $H$ nearest $0$ & $\tau_F=0$\\
$\delta_H=m_0-\tau_H$ & offset of the level from $m_0$ & $\delta_F=m_0$\\
\bottomrule
\end{tabular}
\end{center}
```

**14. [minor] A picture is missing for Sections 4.1-4.2.**

*Problem:* The two-ball argument and the meaning of ψ_H, τ_H and δ_H are geometric and easy to draw in the plane spanned by v and u_H. Without a figure, a non-specialist must reconstruct them.

*Fix:* add one figure, referenced from Lemma 4.3. It should show, in the plane of v and u_H:
- the unit circle and v pointing up;
- a dashed horizontal line at height m_0;
- a line H at angle ψ_H to the horizontal, with its nearest point to 0 at height τ_H, and δ_H marked;
- the ball Q tangent to the circle at -v, with its top at height m_0-w-ε.

**15. [minor] Proposition 4.6 chain (756-763).** The displayed chain runs "91/2070 = ... > Kε-1/(Kε) > ... > ... = 1980043/44286750" and then announces "which is false". The reader has to realise that the falsity is the comparison of the two ends.

*Fix:* replace from "Suppose that $K\eps<\frac{46}{45}$." to "gives the claim." by:
```latex
Suppose that $K\eps<\frac{46}{45}$. Then $\eps<r:=\frac{46}{135}$, as $K=\binom nd\ge d+1\ge3$, and
$6(2+\theta_{n,d})<18$, as $\theta_{n,d}<\frac1{d-1}\le1$. Since $x\mapsto x-1/x$ is increasing and
$x\mapsto1-x^2-2x^3$ is decreasing for $x>0$, and $1-r^2-2r^3=\frac{1980043}{2460375}>0$, the two sides
of~\eqref{eq:second-moment} satisfy
\[
K\eps-\frac1{K\eps}<\frac{46}{45}-\frac{45}{46}=\frac{91}{2070}
\qquad\text{and}\qquad
\frac{1-\eps^2-2\eps^3}{6(2+\theta_{n,d})}>\frac{1-r^2-2r^3}{18}=\frac{1980043}{44286750}.
\]
As $91\cdot44286750<1980043\cdot2070$, this contradicts~\eqref{eq:second-moment}. So $K\eps\ge\frac{46}{45}$, and
taking the infimum over $P$ gives the claim.
```

**16. [minor] Corollary 4.7 proof (780-789).** It is one paragraph that mixes set-up, a case split, the limit and the numerical values. "As $c_K<g<\frac1{12}<\frac32=2-\frac12$, $x_K<2$" is cryptic: the reader must see that 2-½ is the value of x-1/x at 2. The aside "(true unless $(d,n)=(2,3)$)" is irrelevant to a limit statement.

*Fix:* replace lines 780-789 (the whole proof body) by:
```latex
Fix $d$ and put $g=\frac{d-1}{6(2d-1)}$; then $6(2+\theta_{n,d})<6\bigl(2+\frac1{d-1}\bigr)=\frac1g$. Let $n$ be so
large that $K\ge4$, put $c_K=(1-4K^{-2}-16K^{-3})g$, so that $0<c_K<g$, and let
$x_K=\frac12\bigl(c_K+\sqrt{c_K^2+4}\bigr)$ be the positive root of $x-\frac1x=c_K$. As $x\mapsto x-\frac1x$ is
increasing on $(0,\infty)$ and $c_K<\frac32=2-\frac12$, $x_K<2$.

Let $P$ be as in the proof of Proposition~\ref{prop:alld}; we show $K\eps>x_K$. This is clear if $K\eps\ge2$. If
$K\eps<2$, then $\eps<2/K$, so $1-\eps^2-2\eps^3>1-4K^{-2}-16K^{-3}>0$, and Lemma~\ref{lem:second-moment} gives
$K\eps-\frac1{K\eps}>c_K$, that is, $K\eps>x_K$. Hence $K\lambda_d(n)\ge x_K$. As $n\to\infty$, $c_K\to g$ and
$x_K\to\frac12\bigl(g+\sqrt{g^2+4}\bigr)=\kappa_d$; with $n^d\lambda_d(n)/d!\ge K\lambda_d(n)$ this proves the first
claim.

For the values: $g$ increases to $\frac1{12}$, and $\kappa_d$ increases with $g$; for $d=2$, $g=\frac1{18}$ and
$\frac{1+\sqrt{1297}}{36}>\frac{37}{36}$ as $\sqrt{1297}>36$; similarly $\frac{1+\sqrt{577}}{24}>\frac{25}{24}$ as
$\sqrt{577}>24$.
```

**17. [minor] Two names for one function: w_ε and f_ε (803-811, 829-831, 842-880).** f_ε is just w_ε restricted to [0,1-ε], and the barrier proofs then switch to f_i.

*Fix:*
- In the statement (810-811), replace "Here $0\le w_\eps\le2\arcsin\sqrt\eps$, and on $[0,1-\eps]$ the function $w_\eps(\mu)=f_\eps(\mu):=\arccos(\mu-\eps)-\arccos(\mu+\eps)$ is nondecreasing." with "Moreover, $0\le w_\eps\le2\arcsin\sqrt\eps$, and on $[0,1-\eps]$ the function $w_\eps(\mu)=\arccos(\mu-\eps)-\arccos(\mu+\eps)$ is nondecreasing."
- In 829-831, replace `f_\eps` by `w_\eps`.
- In 842, replace "and $f_i=f_{\eps_i}$" by "and $w_i=w_{\eps_i}$", and replace `f_i` by `w_i` throughout 842-881. If issues 6 and 7 are adopted, do the same in their replacement text.

**18. [minor] Lemmas 4.4 and 4.5 both restate "With $P$, $\eps$ and $v$ as above, let $n>d$ and $\theta_{n,d}=\frac{n-d}{n(d-1)}$" (702, 722).**

*Fix:* put n>d and θ_{n,d} into the standing assumptions, as in issue 2. Lemma 4.4 then reads "Then $\sum_F\delta_F^2\le(1+\theta_{n,d})\sum_Fs_F^2$." and Lemma 4.5 reads "Then \begin{equation}...\end{equation}".

**19. [minor] Corollary 4.9 is unmotivated, and its proof is merged with the Barrier Theorem's (835-882).**

*Problem:* Nothing says why Corollary 4.9 is stated. It weakens the hypothesis of (b) and is what Open problem 3(i) would feed. The joint proof environment "Proof of the Barrier Theorem and Corollary~\ref{cor:barrier}" makes the reader hold the corollary's hypotheses while reading (a) and (b).

*Fix:*
- Move the Corollary 4.9 statement after the end of the Barrier Theorem proof.
- Retitle the proof "\begin{proof}[Proof of the Barrier Theorem]", and give the corollary its own "\begin{proof}[Proof of Corollary~\ref{cor:barrier}]".
- Precede the corollary by:
```latex
The hypotheses of the Barrier Theorem~(b) can be weakened: most spanned hyperplanes need only tend to the centre,
provided few of them approach the boundary. Open problem~\ref{op:stability}(i) asks whether near-optimal
configurations satisfy this.
```

**20. [minor] Lemma 4.1 proof (607-611).** It cites Bang's weighted sign lemma, with arXiv version numbering, as giving the signs, and then reproves it in a parenthetical "(To see this, ...)". This doubles the length and the reader cannot tell which is the proof.

*Fix:* replace lines 607-612 (from "This is Bang's argument" to "and $|x|>1$.") by:
```latex
This is Bang's argument~\cite{Bang}; see also~\cite[Lemma~2.5]{Verreault}. Let $\eps'>\eps$, and choose
$\xi\in\{\pm1\}^k$ maximising $f(\xi)=|x|^2-2\eps'\sum_i\xi_im_i$, where $x=x(\xi)=\eps'\sum_i\xi_iu_i$. Flipping
$\xi_l$ changes $f$ by $4\eps'\xi_l(m_l-\ip x{u_l})+4\eps'^2\le0$, so $\xi_l(\ip x{u_l}-m_l)\ge\eps'$, that is,
$\dist(x,H_l)\ge\eps'>\eps$, for every $l$. So $x$ lies in no closed $\eps$-slab, and $|x|>1$.
```
If the arXiv numbering matters, put it in the bibliography entry.

**21. [cosmetic] Lemma 4.1 statement (602-603).** The parenthetical "($i=1,\dots,k$, $k\ge1$; not necessarily distinct)" is clutter, and so is "(the maximum exists by continuity and compactness)".

*Fix:*
```latex
Let $H_i=\{\ip x{u_i}=m_i\}$, $i=1,\dots,k$, be $k\ge1$ hyperplanes, not necessarily distinct, with $|u_i|=1$. If
the closed $\eps$-slabs $\{x:\dist(x,H_i)\le\eps\}$ cover $\ball^d$, then
\[
\eps\cdot\max_{|v|=1}\sum_{i=1}^k|\ip{u_i}v|\ge1;
\]
in particular, $\eps\ge1/k$.
```

**22. [cosmetic] Proposition 4.8 proof (821-827): parenthetical clutter.** The asides "(triangle inequality for angles, with equality on a great circle through $u$ and $x$)" and "(For $d=2$ this is elementary: ... $2\pi/2=\pi$.)" both interrupt the argument.

*Fix:*
- Delete the d=2 parenthetical; GKP covers all d≥2.
- Shorten the other aside to "(by the triangle inequality for angles)".

**23. [cosmetic] Barrier Theorem (a), line 848, "each of the at most $K$ terms is at most $f_i(\delta_i)\ge0$, and".** "At most X ≥ 0" reads badly, and the reason f_i(δ_i) ≥ 0 matters (replacing |H_{P_i}| by K) is not said.

*Fix:* replace with "each of the at most $K$ terms is at most $f_i(\delta_i)$; as $f_i(\delta_i)\ge0$, the sum is at most $Kf_i(\delta_i)$, so".

**24. [cosmetic] Line 769, "This comparison (with $K\ge3$ and $\theta_{n,d}<1$) fails for $\frac1{44}$ in place of $\frac1{45}$."** "Fails" can be misread as saying the inequality is false. The same paragraph also introduces the corollary.

*Fix:* replace with "With only $K\ge3$ and $\theta_{n,d}<1$, this argument does not give $\frac1{44}$ in place of $\frac1{45}$." Start a new paragraph at "As $n\to\infty$".

**25. [cosmetic] Corollary 4.7 statement (774-775), "where $\kappa_d>1$ is defined by $\kappa_d-\frac1{\kappa_d}=\frac{d-1}{6(2d-1)}$".**

*Fix:* replace with "where $\kappa_d$ is the positive root of $x-\frac1x=\frac{d-1}{6(2d-1)}$ (so $\kappa_d>1$)".

**26. [cosmetic] Lines 764-766: a certificate URL inside the proof of Proposition 4.6.** The arithmetic is two integer products that the reader can check, and a commit-hash URL in a proof is visual clutter.

*Fix:* move "The arithmetic is confirmed exactly by ... (Section~\ref{sec:comp})." to a footnote, or to Section 7.1 only.

**27. [cosmetic] Lemma 4.3 proof, line 680, "(so $N_w\ge1$, as $Q\ne\emptyset$)" placed mid-sentence.**

*Fix:* "The map $x\mapsto(x+(1-R)v)/R$ takes $Q$ onto $\ball^d$ and these slabs to slabs of half-width $\eps/R$. As $Q\ne\emptyset$, $N_w\ge1$, and Lemma~\ref{lem:bang} gives $N_w\ge R/\eps>j-1$, that is, $N_w\ge j$."

**28. [cosmetic] Lemma 4.3 proof, line 682, "Replacing $v$ by $-v$ (Lemma~\ref{lem:tilt})".** With issue 2, the -v fact is part of the orientation convention, not of Lemma 4.2.

*Fix:* "Replacing $v$ by $-v$ (see the orientation convention before Lemma~\ref{lem:tilt})".

**29. [cosmetic] Lemma 4.4 proof, line 711: q appears from nowhere.**

*Fix:* replace "Let $q=\frac{n-d}{d(n-1)}\in(0,1)$." with "Let $q=\frac{n-d}{d(n-1)}\in(0,1)$; this choice makes the terms $A_F$ cancel after summation."

**30. [cosmetic] Lemma 4.3 proof, lines 673 and 683: the names L_H and U_H are unexplained.**

*Fix:* "Put $L_H=s_H+\delta_H$ and $U_H=s_H-\delta_H$ (for the balls in the lower and the upper part of $\ball^d$)."

**31. [cosmetic] Remark 4.10, last sentence (893-895), "the square beats six central lines ($16\sin(\pi/12)\approx4.14$) but not $\pi$".** This compares a configuration with a number.

*Fix:* "On the scale of Conjecture~\ref{conj:asymp}, $n^2\rho(P)=16h\approx4.044$: below $16\sin(\pi/12)\approx4.14$, the value for six central lines, but above $\pi$."

**32. [cosmetic] Remark 4.10, first sentence (885-888).** It carries the claim, the Barrier Theorem comparison, the definition of h and a four-term numerical chain.

*Fix:* split after "have $\liminf\rho\ge\sin(\pi/12)$." Continue with: "The square $P$ with vertices $(\pm h,\pm h)$, $h=1/\sqrt{10+4\sqrt2}$, does better: $\rho(P)=h<0.2528<0.2588<\sin(\pi/12)=(\sqrt6-\sqrt2)/4$."

**33. [cosmetic] Section 4.2's title and Proposition 4.6's label.** "Two second moments" hides that this subsection contains the proof of Main Theorem (a), and the reader navigating from the introduction looks for it.

*Fix:*
- Retitle the subsection "\subsection{Two second moments and the proof of the Main Theorem~(a)}".
- Write "\begin{proposition}[Main Theorem~(a)]\label{prop:alld}".

**34. [cosmetic] Causal "As ..." opens many sentences, often stacked.** Example (757-758): "As $x\mapsto x-1/x$ is increasing and $1-x^2-2x^3$ is decreasing for $x>0$, and $1-r^2-2r^3=\dots>0$, Lemma ... gives". Other examples are 783-785 and 847-849. The reader must hold several premises before reaching the main clause.

*Fix:* where a sentence has more than one "as" clause, put the main clause first and the reasons after it, or split the sentence. Issues 15 and 16 do this for 756-789.

**35. [cosmetic] Line 645, "Up to the end of Section~\ref{sec:alld}, also fix $v$" repeats the scope phrase of line 619.** This is resolved by the merged paragraph of issue 2. If issue 2 is not adopted, merge lines 645-647 into line 619-621.

## 3. Mathematical check

No errors found. I re-derived the following:
- the sign-lemma flip computation (610);
- localisation (663-666);
- the claim and the Ξ estimate of Lemma 4.3, including the integral identity and 1-ε ≤ 2Jε < 1+ε;
- the double counting and 1/(1-q) = 1+θ_{n,d} in Lemma 4.4;
- (4.3);
- 1-r²-2r³ = 1980043/2460375, and 91·44286750 = 4030094250 < 4098689010 = 1980043·2070;
- that 1/44 is indeed not reached (89/1980 ≈ 0.04495 > 0.04470);
- κ_2 and κ_∞;
- the necessity of K ≥ 4 in Corollary 4.7;
- monotonicity and the bound of w_ε;
- the mean-value bounds in (b) and Corollary 4.9;
- all numbers in Remark 4.10.

The γ-free version in issue 2 is equivalent to (4.1) and gives (4.3) verbatim.
