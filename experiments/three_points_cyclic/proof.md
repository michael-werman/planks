# Final step of Proposition `prop:three` (Paper I, `main_short.tex`, Section `sec:three`): attempted replacement

**Status: partial / negative.** I did not find a single lemma that replaces the whole final case analysis and
is shorter. This file proves three things:

1. **§1** states exactly what the final step must prove.
2. **§2** gives an exact reformulation of the final step: three pairwise crossing chords, and a "six-point"
   form. It is proved, but it does not by itself shorten the case analysis.
3. **§4** gives a complete alternative proof of the hardest sub-case, "$|b|,|c|\le\pi/6$ and $S_1<0$". The old
   proof of that sub-case uses the comparison $S_2\gtrless S_6$, a three-way split at $\pi/10$, and the concave
   functions $\varphi,\xi$. The new proof replaces all of these by one symmetric argument in which every
   inequality has one variable. It is **about 25% longer** than the text it replaces (§5).

§3 records the parts of the old proof that are kept. NOTES.md records what failed and the evidence for it.

The new argument has **not** been checked by an independent referee. This subagent run could not start one.

---

## 1. The statement the final step needs

**Hypotheses (H)**, exactly as available after "It remains to show that some $\mathcal T_k$ passes":

- $\tau_1,\tau_2,\tau_3\in(-\pi/2,\pi/2)$, extended by $\tau_{j+3}=-\tau_j$ (indices mod 6).
- $\alpha_1,\alpha_2,\alpha_3>0$ with $\alpha_1+\alpha_2+\alpha_3=\pi$, extended by $\alpha_{j+3}=\alpha_j$.
- (V) $|\tau_{j+1}-\tau_j|\le\alpha_j$. It is enough to require this for $j=1,2,3$, since the case $j+3$ is the
  same inequality.

**Definitions.**

- $R(t)=\arccos(\tfrac12-\sin t)$ for $t\in[-\pi/6,\pi/2]$, and $R_j=R(\tau_j)$.
- $\mathcal T_k$ *passes* if $\tau_{k-1},\tau_k,\tau_{k+1}\ge-\pi/6$ and
  - (A) $R_{k-1}+R_k\ge\alpha_{k-1}$,
  - (B) $R_k+R_{k+1}\ge\alpha_k$,
  - (C) $R_{k-1}+R_{k+1}\ge\alpha_{k-1}+\alpha_k$.

**Conclusion (F).** Some $\mathcal T_k$, $k\in\mathbb Z_6$, passes.

**Normalised form** (the coordinator's item 1). Shift indices so that $\tau_1=\max_i|\tau_i|$. Then (H) is
equivalent to:

- $(\tau_1,\dots,\tau_6)=(a,b,c,-a,-b,-c)$ with $0\le a<\pi/2$ and $|b|,|c|\le a$;
- $\alpha_i>0$ and $\sum\alpha_i=\pi$;
- (V$'$) $\alpha_1\ge a-b$, $\alpha_2\ge|c-b|$, $\alpha_3\ge a+c$.

The old proof shows that one of $\mathcal T_6,\mathcal T_1,\mathcal T_2$ passes. This matches the paper's
hypotheses exactly, with one caveat about the coordinator's wording: "satisfies the three cap-intersection
inequalities" must include the definedness clause $\tau\ge-\pi/6$ for the three caps of the triple. When
$|b|>\pi/6$ or $|c|>\pi/6$, some of $R(\pm b)$, $R(\pm c)$ are undefined. No further hypothesis is needed. In
floating point, over 272k random normalised data, the best of the three margins is at least $0.0024$
(`target_float.py`). $\alpha_i>0$ is used only so that the reflected data again satisfy (H).

## 2. Exact reformulation (proved)

Put:

- $p_j=\pi/2+\tau_j\in(0,\pi)$;
- $\psi_1=0$, $\psi_2=\alpha_1$, $\psi_3=\alpha_1+\alpha_2$;
- $z_j=\psi_j-p_j$ and $z_{j+3}=\psi_j+p_j$ for $j=1,2,3$.

**Lemma 2.1.**

(i) (V) holds for $j=1,2,3$ if and only if $z_1\le z_2\le\dots\le z_6\le z_1+2\pi$.

(ii) The line $L_j=\{\langle y,e(\psi_j)\rangle=-\sin\tau_j\}$ is the chord through $Z_j=e(z_j)$ and
$Z_{j+3}=e(z_{j+3})$. For $X=e(x)$,
$$\operatorname{dist}(X,L_j)=|\cos(x-\psi_j)-\cos p_j|=2|\sin\tfrac{x-z_j}2\sin\tfrac{x-z_{j+3}}2|=\tfrac12|XZ_j|\,|XZ_{j+3}|.$$

(iii) Let $I_i$ be the closed arc from $z_i$ to $z_{i+1}$. Then $\mathcal T_k$ passes if and only if some
$X\in I_{k+1}$ has $|XZ_j||XZ_{j+3}|\ge1$ for $j=1,2,3$.

*Proof.*

(i) For $j=1,2$, the inequality $|p_{j+1}-p_j|\le\alpha_j$ is equivalent to the pair $z_j\le z_{j+1}$ and
$z_{j+3}\le z_{j+4}$. For $j=3$, using $\alpha_3=\pi-\alpha_1-\alpha_2$:
- $z_3\le z_4$ is equivalent to $-(\tau_1+\tau_3)\le\alpha_3$;
- $z_6\le z_1+2\pi$ is equivalent to $\tau_1+\tau_3\le\alpha_3$.

(ii) The first equality holds because $\cos p_j=-\sin\tau_j$. The second is the product formula for
$\cos A-\cos B$. The third holds because $|e(x)-e(z)|=2|\sin\frac{x-z}2|$. The squared identity is checked
symbolically (E1 in `exact_checks.py`).

(iii) The arc $A_j$ from $z_j$ to $z_{j+3}$ is $I_j\cup I_{j+1}\cup I_{j+2}$. The cap $C_j$ (centre $\psi_j$,
radius $R_j$) lies in $A_j$, because on $C_j$ we have $\cos(x-\psi_j)\ge\frac12+\cos p_j>\cos p_j$. So, in the
common lift used by the paper, the three caps of $\mathcal T_k$ lie in
$A_{k-1}\cap A_k\cap A_{k+1}=I_{k+1}$.

- If $\mathcal T_k$ passes, the common point lies in $I_{k+1}$ and at distance $\ge\frac12$ from all three lines.
- Conversely, let $X\in I_{k+1}$ be at distance $\ge\frac12$ from all three lines. Then $X$ is not an endpoint
  $Z_i$ (where the distance is 0), so $X$ is interior to $A_{k-1},A_k,A_{k+1}$. The good set of $L_j$ is
  $C_j\cup C_{j+3}$, with $C_{j+3}\subset A_{j+3}$, so $X\in C_{k-1}\cap C_k\cap C_{k+1}$. The lifted caps then
  meet pairwise, which gives (A), (B), (C) and the definedness clause. $\square$

**Consequences.**

- (F) is equivalent to the **six-point lemma**: *for $Z_1,\dots,Z_6$ in cyclic order on the unit circle, some
  point $X$ of the circle has $|XZ_1||XZ_4|,\ |XZ_2||XZ_5|,\ |XZ_3||XZ_6|\ge1$.*
- The two non-consecutive triples $\{1,3,5\}$ and $\{2,4,6\}$ are irrelevant: $A_1\cap A_3\cap A_5$ has empty
  interior.
- In floating point (`rules_float.py`, `minimise_float.py`), *the midpoint of some arc $I_i$ always works*. The
  value 1 is attained only at the three known equality configurations: the gap vector $d/\pi$ is
  $(\frac13)^6$, $(0,\frac23)^3$, or $(0,0,\frac23,\frac13,\frac13,\frac23)$, up to rotation.
- I found no provable rule for choosing the arc. See NOTES.md.

## 3. Parts of the old proof that are kept unchanged

The following parts of the paper are unchanged:

- the facts (R1)–(R5);
- the normalisation and the reflection;
- the cases $b>\pi/6$ and $b<-\pi/6$;
- in the case $|b|,|c|\le\pi/6$: the averaging bound $S_6+S_1+S_2\ge0$, and the step "if $S_1\ge0$, then
  $\mathcal T_1$ passes".

For the record, the averaging bound (the coordinator's item 2) is verified. The identity
$S_6+S_1+S_2=2R(a)+g(b)+g(c)-2\pi$ holds exactly (E4). For the bound, let $m=\max(|b|,|c|)\le\min(a,\pi/6)$. By
(R2) and (R4), $2R(a)+g(b)+g(c)\ge2R(m)+2g(m)=2(2R(m)+R(-m))$, and (R5) gives $2R(m)+R(-m)\ge\pi$. (R5) is
concave and equal to $\pi$ at both endpoints, which is checked exactly (E4).

## 4. New proof of the sub-case $|b|,|c|\le\pi/6$, $S_1<0$

Write (A$_k$), (B$_k$), (C$_k$) for the conditions of $\mathcal T_k$. All radii below are defined, since
$|b|,|c|\le\pi/6$ and $0\le a<\pi/2$. In normalised form:

| triple | (A) | (B) | (C) |
|---|---|---|---|
| $\mathcal T_2$ | $R(a)+R(b)\ge\alpha_1$ | $R(b)+R(c)\ge\alpha_2$ | $R(a)+R(c)\ge\alpha_1+\alpha_2$ |
| $\mathcal T_6$ | $R(-b)+R(-c)\ge\alpha_2$ | $R(-c)+R(a)\ge\alpha_3$ | $R(-b)+R(a)\ge\alpha_2+\alpha_3$ |

The quantity $S_1=R(b)+R(-c)+\alpha_2-\pi$ is as in the paper. Let $g(t)=R(t)+R(-t)$.

**Auxiliary facts.**

- (M1) $t\mapsto R(-t)+t$ is nonincreasing on $[0,\pi/6]$. It is concave by (R3), and its derivative at 0 is
  $1-R'(0)=1-2/\sqrt3<0$ (E5).
- (M2) $t\mapsto R(t)+t$ is increasing, by (R2).
- (L) Each of the following functions is concave by (R3) and (R4), so it suffices to check endpoint values from
  (R1), using $R(-\frac\pi{10})=\frac\pi5$ and $R(\frac\pi{10})>\frac{2\pi}5$ (E3, E5):
  - (La) $3R(-x)+R(x)\ge\pi$ on $[0,\frac\pi{10}]$. The endpoint values are $\frac{4\pi}3$ and
    $\frac{3\pi}5+R(\frac\pi{10})>\pi$.
  - (Lb) $R(x)+2R(-x)+2x\ge\pi$ on $[0,\frac\pi{10}]$. The endpoint values are $\pi$ and
    $R(\frac\pi{10})+\frac{3\pi}5>\pi$.
  - (Lc) $g(x)+4x\ge\pi$ on $[\frac\pi{10},\frac\pi6]$. The endpoint values are $R(\frac\pi{10})+\frac{3\pi}5>\pi$ and
    $\frac{7\pi}6$.
  - (Ld) $R(\frac\pi{10})+\frac\pi{10}>\frac\pi2$.

**Reflection.** The map $\varrho:(a,b,c;\alpha_1,\alpha_2,\alpha_3)\mapsto(a,-c,-b;\alpha_3,\alpha_2,\alpha_1)$:

- preserves (H), the normalisation, $|b|,|c|\le\pi/6$ and $S_1$;
- maps the conditions (A$_2$), (B$_2$), (C$_2$), (A$_6$), (B$_6$), (C$_6$) of the data to the conditions
  (B$_6$), (A$_6$), (C$_6$), (B$_2$), (A$_2$), (C$_2$) of the image.

This can be checked by substitution. For example, (A$_2$) is $R(a)+R(b)\ge\alpha_1$, and (B$_6$) of the image is
$R(b)+R(a)\ge\alpha_1$.

**(F1) If (A$_2$) fails, $\mathcal T_6$ passes.** Hence, by $\varrho$, if (B$_6$) fails, $\mathcal T_2$
passes.

*Proof.* We have $\alpha_2+\alpha_3=\pi-\alpha_1<\pi-R(a)-R(b)$. The left sides of $\mathcal T_6$ are $\alpha_2$,
$\alpha_3$ and $\alpha_2+\alpha_3$, and each is at most $\alpha_2+\alpha_3$. Since $a\ge|b|,|c|$, (R2) gives
$R(a)\ge R(-b)$ and $R(a)\ge R(-c)$. So every right side of $\mathcal T_6$ is at least $R(-b)+R(-c)$. Finally,
$\pi-R(a)-R(b)\le R(-b)+R(-c)$ is equivalent to $g(b)+R(a)+R(-c)\ge\pi$. This holds because
$R(a)+R(-c)\ge R(c)+R(-c)=g(c)$, and $g(b),g(c)\ge\pi/2$ by (R4). $\square$

**(F2) If $S_1<0$ and (B$_2$) fails, then (C$_6$) holds.** Hence, by $\varrho$, if $S_1<0$ and (A$_6$) fails,
then (C$_2$) holds.

*Proof.*

1. The inequalities $R(b)+R(c)<\alpha_2<\pi-R(b)-R(-c)$ give (B1): $2R(b)+g(c)<\pi$.
2. Since $g(c)\ge\pi/2$, we get $R(b)<\pi/4<R(0)$, so $\beta:=-b\in(0,\pi/6]$.
3. (C$_6$) states $\alpha_1\ge\pi-R(a)-R(\beta)$, and $\alpha_1\ge a+\beta$ by (V$'$). So it suffices to show
   $R(a)+a+R(\beta)+\beta\ge\pi$.
4. Suppose not. By (M2) and $a\ge\beta$, $2(R(\beta)+\beta)<\pi$. Then (M2) and (Ld) give $\beta<\pi/10$.
5. If $|c|\le\beta$: (R4) gives $g(c)\ge g(\beta)$, so (B1) gives $3R(-\beta)+R(\beta)<\pi$. This contradicts (La).
6. If $|c|>\beta$: then $a\ge|c|$, so $R(|c|)+|c|+R(\beta)+\beta<\pi$ by (M2). Add (B1), written as
   $2R(-\beta)+R(|c|)+R(-|c|)<\pi$. This gives
   $[2R(|c|)+R(-|c|)]+[R(\beta)+2R(-\beta)+\beta+|c|]<2\pi$. The first bracket is $\ge\pi$ by (R5). Since
   $|c|>\beta$, the second bracket is $>R(\beta)+2R(-\beta)+2\beta$, which is $\ge\pi$ by (Lb). This is a
   contradiction. $\square$

**(Y) If $S_1<0$, then (B$_2$) or (A$_6$) holds.**

*Proof.*

1. Suppose both fail, so $\alpha_2>R(b)+R(c)$ and $\alpha_2>R(-b)+R(-c)$. Together with
   $\alpha_2<\pi-R(b)-R(-c)$ this gives $2R(b)+g(c)<\pi$ and $g(b)+2R(-c)<\pi$.
2. As in (F2), $\beta:=-b>0$ and $\gamma:=c>0$.
3. By (V$'$), $\alpha_2=\pi-\alpha_1-\alpha_3\le\pi-(a+\beta)-(a+\gamma)$.
4. The pair of failing conditions is mapped to itself by $\varrho$, which swaps $\beta$ and $\gamma$. So we may
   assume $\gamma\le\beta$ ($\le a$).
5. Then $g(c)\ge g(\beta)$, so step 1 gives $3R(-\beta)+R(\beta)<\pi$, and $\beta>\pi/10$ by (La).
6. Also $R(\beta)+R(-\gamma)<\alpha_2\le\pi-3\beta-\gamma$. Since $R(-\gamma)+\gamma\ge R(-\beta)+\beta$ by (M1),
   this gives $g(\beta)+4\beta<\pi$. This contradicts (Lc). $\square$

**Conclusion: if $S_1<0$, then $\mathcal T_2$ or $\mathcal T_6$ passes.** Suppose neither passes.

- By (F1) and its reflection, (A$_2$) and (B$_6$) hold.
- Since $S_2+S_6=(S_6+S_1+S_2)-S_1>0$, (C$_2$) or (C$_6$) holds.
- By (Y), (B$_2$) or (A$_6$) holds.

There are two cases.

- If (B$_2$) holds: since $\mathcal T_2$ fails, (C$_2$) fails. So (C$_6$) holds, and since $\mathcal T_6$
  fails, (A$_6$) fails. Then (F2) gives (C$_2$), a contradiction.
- If (A$_6$) holds: since $\mathcal T_6$ fails, (C$_6$) fails. So (C$_2$) holds, and since $\mathcal T_2$
  fails, (B$_2$) fails. Then (F2) gives (C$_6$), a contradiction. $\blacksquare$

This replaces the two paragraphs "If $S_1<0$ and $S_2\ge S_6$ …" and "If $S_1<0$ and $S_6>S_2$ …". A
paper-style LaTeX version is in `new_case_S1neg.tex`.

**Checks.**

- *Floating point* (`newcase_float.py`):
  - every implication (F1), (F1$'$), (F2), (F2$'$), (F3), (Y) and the conclusion holds on 320,850 random
    data points with $S_1<0$;
  - the one-variable facts (La)–(Ld) and (M1) hold on a grid of $2\times10^4$ points. Their minima are
    $0.122$, $0$ (at $x=0$, where (Lb) is used strictly), $0.122$ and $0.122$.
- *Exact* (`exact_checks.py`): all endpoint values used in (L) and (M1), the values in (R1), the identity
  behind (R3), the averaging identity, and the (R5) endpoint values. Comparisons between algebraic numbers are
  reduced to integer comparisons such as $16<20$. One item, E2$'$, a spot check of the formula for $R''$, is a
  50-digit floating-point evaluation and is labelled as such.

## 5. Size comparison

| text | characters (LaTeX source) |
|---|---|
| Old final step: "Facts about R" through the reflected paragraph (`main_short.tex` lines 955–1043) | 6,903 |
| Old case $\lvert b\rvert,\lvert c\rvert\le\pi/6$ (lines 1009–1043) | 2,708 |
| Old sub-case $S_1<0$ (lines 1017–1043), which is the part replaced | 2,202 |
| New sub-case $S_1<0$ (`new_case_S1neg.tex`, without comments) | 2,784 |

The new text is **about 26% longer**. It is arguably simpler in structure:

- no comparison of $S_2$ with $S_6$;
- no three-way split of a two-variable inequality;
- no auxiliary functions $\varphi,\xi$;
- every analytic fact is a concave function of one variable checked at two endpoints;
- the two triples are treated symmetrically.

It does not shorten the proof.
