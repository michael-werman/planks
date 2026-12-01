# A computer-free proof that $\lambda_2(3)=1/2$, and partial results for $d+1$ points

Folder: `experiments/human_three/`. Scripts here are **floating-point sanity checks only**; the proof in Sections 1–3
does not use them. No literature is used for Sections 1–3. Section 6 uses only results already cited in
`paper1/main.tex` (Lemma lem:bang; the zone theorem [JP, Theorem 1] as stated there).

---------------------------------------------------------------------------------------------------------------------

## 0. Verdict

**Complete human proof, refereed 2026-12-01: correct** (independent referee given only the statement, Sections 1–3 and
the definitions; no FATAL or FIXABLE issues; its cosmetic remarks are applied below; its floating-point test scripts are
in `referee_checks/`). For every triangle with vertices in the closed unit
disc $B$ there is a point $X$ of the unit circle with $\operatorname{dist}(X,L_i)\ge 1/2$ for its three side lines
$L_1,L_2,L_3$. Hence $\rho\ge1/2$ for every three non-collinear points of $B$ and, with Proposition prop:smalln(i) of the
paper, $\lambda_2(3)=1/2$.

The proof keeps the reduction of `experiments/lambda2_three/NOTES.md` (Sections 2–3 there: the parameters
$(\alpha,\tau)$, the vertex constraints (V), the caps and the triple criterion; restated with proofs in Section 1 below)
and replaces **everything else** — the exact branch and bound, and the hand lemmas EQ and CEN — by a short case analysis
(Section 3, about two pages). Lemma BC of the old notes is reused (re-proved in Case I below). The new ingredients are:

* $R(t)=\arccos(\frac12-\sin t)$ is **concave** on its whole domain $[-\pi/6,\pi/2]$, by the identity
  $R''(t)=-\dfrac{1-w\sin t}{2(1-w^2)^{3/2}}$, $w=\frac12-\sin t$ (Section 2);
* the inequality $2R(s)+R(-s)\ge\pi$ on $[0,\pi/6]$ (concave, equal to $\pi$ at both ends; the two ends are the centre
  cluster and the inscribed equilateral triangle);
* a **pigeonhole over the three triples that contain the big cap of the side line farthest from the centre**:
  their (C)-slacks add up to $2R(a)+g(b)+g(c)-2\pi\ge0$, independently of the angles $\alpha$;
* conditions (A), (B) of the chosen triple follow from a tie-break rule and two elementary one-variable estimates
  (Lemma B uses only chords of concave functions and the exact values $R(-\pi/10)=\pi/5$, $R(\pi/10)\ge2\pi/5$).

The proof also gives an explicit rule for the point (Section 4).

**$d+1$ points:** no proof of the conjecture $\lambda_d(d+1)=\sin(\pi/(2(d+1)))$. Proved (Section 6), for all $d\ge2$:
(i) every simplex with vertices in $B^d$ **having a vertex at the centre** has a point of the sphere at distance
$\ge\sin(\pi/(2(d+1)))$ from all facet hyperplanes (a corollary of the zone theorem), and this is sharp within the
class; (ii) every **regular simplex** in $B^d$, of any size and position, has $\rho\ge1/\sqrt{d+2}$ ($d$ even),
$\rho\ge\sqrt d/(d+1)$ ($d$ odd), hence $\rho\ge\sin(\pi/(2(d+1)))$ (Bang's sign argument). Also (floating point): planar
pencils through a boundary point, the third equality case for $d=2$, are not extremal for $d\ge3$. Section 6.4 says why
the planar argument does not extend.

---------------------------------------------------------------------------------------------------------------------

## 1. Set-up (from `experiments/lambda2_three/NOTES.md`, Sections 2–3, restated with proofs)

Let $T$ be a triangle with vertices in $B$ and side lines $L_1,L_2,L_3$ (pairwise non-parallel). Write
$e(\theta)=(\cos\theta,\sin\theta)$. Label the lines and choose unit normals $u_j=e(\psi_j)$ with
$\psi_1<\psi_2<\psi_3<\psi_1+\pi$. Put $\alpha_1=\psi_2-\psi_1$, $\alpha_2=\psi_3-\psi_2$, $\alpha_3=\psi_1+\pi-\psi_3$, so
$\alpha_i>0$ and $\alpha_1+\alpha_2+\alpha_3=\pi$. Write $L_j=\{x:\langle x,u_j\rangle=p_j\}$; as $L_j$ contains two
points of $B$, $|p_j|<1$; define $\tau_j\in(-\pi/2,\pi/2)$ by $p_j=-\sin\tau_j$. Extend indices mod 6:
$\psi_{j+3}=\psi_j+\pi$, $u_{j+3}=-u_j$, $p_{j+3}=-p_j$, $\tau_{j+3}=-\tau_j$, $\alpha_{j+3}=\alpha_j$. Then $L_{j+3}=L_j$,
$\psi_{j+1}-\psi_j=\alpha_j$, and $\alpha_j+\alpha_{j+1}+\alpha_{j+2}=\pi$ for all $j$.

**Lemma 1 (V).** $|\tau_{j+1}-\tau_j|\le\alpha_j$ for all $j$.

*Proof.* $L_j\ne L_{j+1}$ meet at a vertex $V$, $|V|\le1$. Let $h(\theta)=\arccos\langle V,e(\theta)\rangle$. As
$\langle V,u_j\rangle=p_j=\cos(\pi/2+\tau_j)$, $h(\psi_j)=\pi/2+\tau_j$, and likewise $h(\psi_{j+1})=\pi/2+\tau_{j+1}$
(also for $j+1>3$, as $u_{j+1}=-u_{j-2}$, $p_{j+1}=-p_{j-2}$). $h$ is 1-Lipschitz: for $V=r\,e(\varphi)$, $r<1$,
$|h'|=r|\sin(\theta-\varphi)|/\sqrt{1-r^2\cos^2(\theta-\varphi)}\le1$; for $r=1$, $h$ is an angular distance. $\square$

**Lemma 2 (caps).** For $X=e(\theta)$, $\langle X,u_j\rangle-p_j=\cos(\theta-\psi_j)+\sin\tau_j$, and this is $\ge\frac12$
iff $\tau_j\ge-\pi/6$ and the angular distance from $\theta$ to $\psi_j$ is at most
$$R(\tau_j),\qquad R(t):=\arccos\bigl(\tfrac12-\sin t\bigr)\quad(-\pi/6\le t\le\pi/2).$$
Call this closed arc $\mathrm{Cap}_j$ (empty if $\tau_j<-\pi/6$); its points are at distance $\ge1/2$ from $L_j$.

*Proof.* The condition is $\cos(\theta-\psi_j)\ge\frac12-\sin\tau_j$; the right side exceeds 1 iff $\tau_j<-\pi/6$, and
otherwise lies in $[-\frac12,1]$. $\square$

**Lemma 3 (triples).** Write $R_j=R(\tau_j)$. Say that the triple $\mathcal T_k$ (caps $k-1,k,k+1$) **passes** if
$\tau_{k-1},\tau_k,\tau_{k+1}\ge-\pi/6$ and
$$(A)\ R_{k-1}+R_k\ge\alpha_{k-1},\qquad (B)\ R_k+R_{k+1}\ge\alpha_k,\qquad (C)\ R_{k-1}+R_{k+1}\ge\alpha_{k-1}+\alpha_k .$$
If some $\mathcal T_k$ passes, some $X$ on the unit circle has $\operatorname{dist}(X,L_i)\ge1/2$ for $i=1,2,3$.

*Proof.* Lift to $\mathbb R$ with the centres at $0<\alpha_{k-1}<\alpha_{k-1}+\alpha_k$; (A), (B), (C) say that the three
lifted intervals meet pairwise, so they share a point (Helly in dimension 1); its image lies in three caps, of three
different lines since $k-1,k,k+1$ are distinct mod 3. $\square$

**Proposition P.** Let $\alpha_1,\alpha_2,\alpha_3\ge0$ with $\sum\alpha_i=\pi$, and $\tau_1,\tau_2,\tau_3\in[-\pi/2,\pi/2]$,
extended by $\tau_{j+3}=-\tau_j$, with (V). Then some $\mathcal T_k$, $k\in\mathbb Z/6$, passes.

Lemmas 1 and 3 and Proposition P give the Theorem of Section 0. (Only the 'if' direction of Lemma 2 is used. In Lemma 3,
$R_j\le2\pi/3<\pi$, so a point of a lifted interval lies in the cap.)

**Symmetries** (both preserve the hypotheses of P and map triples to triples):
* *Shift* $\tau'_j=\tau_{j+s}$, $\alpha'_j=\alpha_{j+s}$: $\mathcal T'_k$ passes iff $\mathcal T_{k+s}$ passes.
* *Reflection* (Section 3.0).

---------------------------------------------------------------------------------------------------------------------

## 2. Facts about $R$

Write $w=w(t)=\frac12-\sin t$, so $R=\arccos w$, and $|w|<1$ exactly for $-\pi/6<t<\pi/2$.

* **(R1) Values.** $R(-\pi/6)=0$, $R(0)=\pi/3$, $R(\pi/6)=\pi/2$, $R(\pi/2)=2\pi/3$. With $\sin\frac\pi{10}=\frac{\sqrt5-1}4$,
  $\cos\frac\pi5=\frac{1+\sqrt5}4$, $\cos\frac{2\pi}5=\frac{\sqrt5-1}4$:
  $R(-\frac\pi{10})=\arccos\frac{1+\sqrt5}4=\frac\pi5$ exactly, and $R(\frac\pi{10})=\arccos\frac{3-\sqrt5}4\ge\frac{2\pi}5$
  because $\frac{3-\sqrt5}4\le\frac{\sqrt5-1}4\iff2\le\sqrt5$.
* **(R2) Increasing:** $R'(t)=\cos t/\sqrt{1-w^2}>0$ on $(-\pi/6,\pi/2)$.
* **(R3) Concave on $[-\pi/6,\pi/2]$.** On the open interval
  $$R''(t)=\frac{-\sin t\,(1-w^2)-w\cos^2t}{(1-w^2)^{3/2}}=-\frac{1-w\sin t}{2(1-w^2)^{3/2}}<0 .$$
  The numerator: $-\sin t+w^2\sin t-w+w\sin^2t=-(\sin t+w)+w\sin t\,(w+\sin t)=-\frac12(1-w\sin t)$ since $w+\sin t=\frac12$;
  and $|w\sin t|<1$. $R$ is continuous on the closed interval, hence concave there. (Floating-point check of the formula:
  `facts.py`.)
* **(R4)** $g(t):=R(t)+R(-t)$ on $[-\pi/6,\pi/6]$ is even and concave, hence non-increasing in $|t|$ (for $0\le s<t$, $s$ is
  a convex combination of $\pm t$). Values: $g(0)=2\pi/3$, $g(\pm\pi/6)=\pi/2$, $g(\pi/10)\ge\pi/5+2\pi/5=3\pi/5$. So
  $\pi/2\le g\le2\pi/3$.
* **(R5) Lemma K.** $2R(s)+R(-s)\ge\pi$ for $0\le s\le\pi/6$. *Proof:* the left side is concave in $s$ (R3) and equals
  $\pi$ at $s=0$ ($2\cdot\frac\pi3+\frac\pi3$) and at $s=\pi/6$ ($2\cdot\frac\pi2+0$). $\square$
  Consequently $3R(s)+R(-s)\ge\pi$ there.
* **(R6) Chords** (concavity, (R1), (R4)):
  $R(-x)\ge\frac\pi3-\frac43x$ on $[0,\frac\pi{10}]$; $\ g(x)\ge\frac{3\pi}5-\frac32(x-\frac\pi{10})$ on
  $[\frac\pi{10},\frac\pi6]$; $\ g(x)+2x\ge\frac{2\pi}3+\frac43x$ on $[0,\frac\pi{10}]$ (endpoint values $\frac{2\pi}3$ and
  $\ge\frac{3\pi}5+\frac\pi5$); $\ g(x)+4x\ge\pi$ on $[\frac\pi{10},\frac\pi6]$ (concave; $\ge\frac{3\pi}5+\frac{2\pi}5$ and
  $=\frac\pi2+\frac{2\pi}3$ at the ends).

---------------------------------------------------------------------------------------------------------------------

## 3. Proof of Proposition P

### 3.0 Normalisation, notation, reflection

Choose $j$ with $\tau_j=\max_i|\tau_i|$ (possible as $\tau_{i+3}=-\tau_i$) and shift it to index 1. So from now on
$$a:=\tau_1\ \ge\ |\tau_j|\ \text{for all }j,\qquad b:=\tau_2,\quad c:=\tau_3,\qquad (\tau_1,\dots,\tau_6)=(a,b,c,-a,-b,-c),$$
$0\le a\le\pi/2$, $|b|,|c|\le a$. Since $a-b\ge0$ and $a+c\ge0$, (V) reads
$$\alpha_1\ge a-b,\qquad\alpha_2\ge|c-b|,\qquad\alpha_3\ge a+c. \tag{V'}$$
We shall show that one of the three triples containing cap 1 passes. Written out (using $\alpha_{j+3}=\alpha_j$):

| triple | caps | (A) | (B) | (C) |
|---|---|---|---|---|
| $\mathcal T_6$ | 5,6,1 | $R(-b)+R(-c)\ge\alpha_2$ | $R(-c)+R(a)\ge\alpha_3$ | $R(-b)+R(a)\ge\alpha_2+\alpha_3$ |
| $\mathcal T_1$ | 6,1,2 | $R(-c)+R(a)\ge\alpha_3$ | $R(a)+R(b)\ge\alpha_1$ | $R(-c)+R(b)\ge\alpha_3+\alpha_1$ |
| $\mathcal T_2$ | 1,2,3 | $R(a)+R(b)\ge\alpha_1$ | $R(b)+R(c)\ge\alpha_2$ | $R(a)+R(c)\ge\alpha_1+\alpha_2$ |

**Reflection.** The map $(a,b,c;\alpha_1,\alpha_2,\alpha_3)\mapsto(a,-c,-b;\alpha_3,\alpha_2,\alpha_1)$ preserves the
normalisation and (V') (the three inequalities are permuted), and, by inspection of the table, $\mathcal T_2$ for the new
data is $\mathcal T_6$ for the old data (conditions (A),(B),(C) become (B),(A),(C), and the caps 1,2,3 become 1,6,5),
while $\mathcal T_1$ goes to $\mathcal T_1$ ((A)$\leftrightarrow$(B)). (It is the reversal of the cyclic order,
$j\mapsto2-j$.)

Cases: **I** $b>\pi/6$; **II** $c<-\pi/6$; **III** $b<-\pi/6$; **IV** $c>\pi/6$; **V** $b,c\in[-\pi/6,\pi/6]$. Each case
assumes that the earlier ones do not apply. Case I uses only $b>\pi/6$, and Case III uses only $b<-\pi/6\le c$. In
Case II the reflected data have $b'=-c>\pi/6$ (Case I), and in Case IV they have $b'=-c<-\pi/6\le-b=c'$ (Case III); as
the reflection maps $\mathcal T_1,\mathcal T_2$ to $\mathcal T_1,\mathcal T_6$, only Cases I, III and V need proofs. (Case II yields $\mathcal T_6$ if $b\le0$ and $\mathcal T_1$ if $b>0$; Case IV yields
$\mathcal T_2$.)

### 3.1 Case I: $b>\pi/6$ (proved in full here; it is Lemma BC of the old notes, cited for provenance only)

Then $a\ge b>\pi/6$, so $R(a),R(b)\ge\pi/2$ (R1, R2), hence $R(a)+R(b)\ge\pi\ge$ every $\alpha_i$, and
$R(a)\ge\frac{2\pi}3-a$, $R(b)\ge\frac{2\pi}3-b$ (as $\pi/2\ge\frac{2\pi}3-t$ for $t\ge\pi/6$).

* $c\ge0$: take $\mathcal T_2$ (caps non-empty). $R(c)\ge\pi/3$ and, by (V'), $\alpha_3\ge a+c\ge\pi/6$. (A) holds. (B):
  $R(b)+R(c)\ge\frac{5\pi}6\ge\pi-\alpha_3=\alpha_1+\alpha_2\ge\alpha_2$. (C): $R(a)+R(c)\ge(\frac{2\pi}3-a)+(\frac\pi3-c)
  \ge\pi-\alpha_3=\alpha_1+\alpha_2$.
* $c<0$: take $\mathcal T_1$ (caps non-empty: $-c>0$). $R(-c)\ge\pi/3\ge\frac\pi3+c$, and $\alpha_2\ge b-c\ge\pi/6$. (A):
  $R(-c)+R(a)\ge\frac{5\pi}6\ge\pi-\alpha_2=\alpha_1+\alpha_3\ge\alpha_3$. (B) holds. (C):
  $R(-c)+R(b)\ge(\frac\pi3+c)+(\frac{2\pi}3-b)=\pi-(b-c)\ge\pi-\alpha_2=\alpha_3+\alpha_1$.

### 3.2 Case III: $b<-\pi/6$ (and $c\ge-\pi/6$)

Then $a\ge|b|>\pi/6$, so $R(a)>\pi/2$ and $a-b>\pi/3$. If $c>\pi/6$, (V') gives $\alpha_1\ge a-b>\pi/3$,
$\alpha_2\ge c-b>\pi/3$, $\alpha_3\ge a+c>\pi/3$, contradicting $\sum\alpha_i=\pi$. So $-\pi/6\le c\le\pi/6$. Take
$\mathcal T_6$: caps 5, 6, 1 have $\tau=-b>\pi/6$, $-c\ge-\pi/6$, $a$, so they are non-empty, and $R(-b)>\pi/2$.

* (C): $R(-b)+R(a)>\pi\ge\alpha_2+\alpha_3$.
* (A): by (V'), $\alpha_2=\pi-\alpha_1-\alpha_3\le\pi-(a-b)-(a+c)<\frac{2\pi}3-(a+c)$, and $R(-b)>\pi/2$; so it suffices that
  $R(-c)+a+c\ge\pi/6$. If $c\le0$: $R(-c)\ge\pi/3$ and $a+c\ge0$. If $c>0$: $a+c>\pi/6$.
* (B): $\alpha_3\le\pi-(a-b)-|c-b|<\frac{2\pi}3-|c-b|$ and $R(a)>\pi/2$; so it suffices that $R(-c)+|c-b|\ge\pi/6$. If
  $c\le0$: $R(-c)\ge\pi/3$. If $c>0$: $|c-b|=c-b>\pi/6$.

### 3.3 Case V: $b,c\in[-\pi/6,\pi/6]$

All of caps 1, 2, 3, 5, 6 are non-empty ($a\ge0$). Define the (C)-slacks
$$S_6=R(a)+R(-b)+\alpha_1-\pi,\qquad S_1=R(b)+R(-c)+\alpha_2-\pi,\qquad S_2=R(a)+R(c)+\alpha_3-\pi ,$$
so that (C) of $\mathcal T_k$ is $S_k\ge0$ (use $\alpha_2+\alpha_3=\pi-\alpha_1$ etc.).

**Pigeonhole lemma.** $S_6+S_1+S_2=2R(a)+g(b)+g(c)-2\pi\ge0$.

*Proof.* The identity is the sum of the three definitions with $\sum\alpha_i=\pi$. Let $m=\max(|b|,|c|)\le\min(a,\pi/6)$.
By (R4) $g(b),g(c)\ge g(m)$, and $R(a)\ge R(m)$ (R2). So the sum is
$\ge2R(m)+2g(m)-2\pi=2\,(2R(m)+R(-m)-\pi)\ge0$ by Lemma K. $\square$

(Note that the $\alpha$'s have dropped out.)

**V.1: if $S_1\ge0$, $\mathcal T_1$ passes.** (C) is $S_1\ge0$, i.e. $R(-c)+R(b)\ge\alpha_3+\alpha_1$. Since $a\ge b$ and
$a\ge-c$, $R(a)\ge R(b)$ and $R(a)\ge R(-c)$; hence (A) $R(-c)+R(a)\ge R(-c)+R(b)\ge\alpha_3$ and
(B) $R(a)+R(b)\ge R(-c)+R(b)\ge\alpha_1$.

**V.2: if $S_1<0$ and $S_2\ge S_6$, $\mathcal T_2$ passes.**

* (C): $S_2\ge\frac12(S_2+S_6)=\frac12(S_6+S_1+S_2-S_1)>0$ by the pigeonhole lemma.
* (A) $R(a)+R(b)\ge\alpha_1$: $S_2\ge S_6$ means $\alpha_3-\alpha_1\ge R(-b)-R(c)$. Hence
  $2\alpha_1\le\alpha_1+\alpha_3-R(-b)+R(c)=\pi-\alpha_2-R(-b)+R(c)\le\pi-R(-b)+R(a)$ (as $\alpha_2\ge0$, $c\le a$). So
  it suffices that $R(a)+2R(b)+R(-b)\ge\pi$. If $b\ge0$: $R(a)\ge R(b)$ and $3R(b)+R(-b)\ge\pi$ (R5). If $b<0$:
  $R(a)\ge R(-b)$, so the left side is $\ge2g(b)\ge\pi$ (R4).
* (B) $R(b)+R(c)\ge\alpha_2$: suppose not. Then
  (i) from $S_1<0$: $2R(b)+g(c)=R(b)+R(-c)+[R(b)+R(c)]<R(b)+R(-c)+\alpha_2<\pi$;
  (ii) from $S_2\ge S_6$ and (V'): $\pi=\alpha_1+\alpha_2+\alpha_3>\alpha_1+R(b)+R(c)+\alpha_1+R(-b)-R(c)
  =2\alpha_1+g(b)\ge2(a-b)+g(b)$.
  If $b\ge0$, (i) is false: $2R(b)+g(c)\ge\frac{2\pi}3+\frac\pi2$. If $b<0$, put $\beta=-b\in(0,\pi/6]$, $\gamma=|c|$; then
  (i) and (ii) read $2R(-\beta)+g(\gamma)<\pi$ and $g(\beta)+2a+2\beta<\pi$, which contradicts Lemma B. $\square$

**V.3: if $S_1<0$ and $S_6>S_2$, $\mathcal T_6$ passes.** Apply V.2 to the reflected data: reflection keeps Case V,
fixes $S_1$ and swaps $S_2$ and $S_6$ ($S'_2=R(a)+R(-b)+\alpha_1-\pi=S_6$), and $\mathcal T'_2$ is $\mathcal T_6$.

**Lemma B.** Let $0<\beta\le\pi/6$, $0\le\gamma\le\pi/6$ and $a\ge\max(\beta,\gamma)$. Then
$2R(-\beta)+g(\gamma)\ge\pi$ or $g(\beta)+2a+2\beta\ge\pi$.

*Proof.*
* $\beta\ge\pi/10$: $g(\beta)+2a+2\beta\ge g(\beta)+4\beta\ge\pi$ by (R6).
* $\beta<\pi/10$, $\gamma\le\pi/10$: $R(-\beta)\ge R(-\pi/10)=\pi/5$ and $g(\gamma)\ge g(\pi/10)\ge3\pi/5$ (R1, R2, R4), so
  $2R(-\beta)+g(\gamma)\ge\pi$.
* $\beta<\pi/10<\gamma$: by (R6), $2R(-\beta)+g(\gamma)\ge\frac{2\pi}3-\frac83\beta+\frac{3\pi}5-\frac32\gamma+\frac{3\pi}{20}
  =\frac{17\pi}{12}-\frac83\beta-\frac32\gamma$, which is $\ge\pi$ iff $16\beta+9\gamma\le\frac{5\pi}2$; and, as $a\ge\gamma$,
  $g(\beta)+2a+2\beta\ge\frac{2\pi}3+\frac43\beta+2\gamma$, which is $\ge\pi$ iff $4\beta+6\gamma\ge\pi$. If the latter fails,
  $16\beta<4\pi-24\gamma$, so $16\beta+9\gamma<4\pi-15\gamma<4\pi-\frac{3\pi}2=\frac{5\pi}2$ (as $\gamma>\pi/10$), and the
  former holds. $\square$

This completes the proof of Proposition P, hence of the Theorem. $\blacksquare$

---------------------------------------------------------------------------------------------------------------------

## 4. Remarks on the proof

* **Explicit rule.** Let $L$ be a side line farthest from the centre, $\delta=\operatorname{dist}(0,L)$ (so $\delta=\sin a$),
  and consider the three unbounded cells of the arrangement on the side of $L$ containing the centre (the triples
  containing cap 1). The good circle point lies in one of them, chosen by: Cases I–IV as above; in Case V, the middle one
  ($\mathcal T_1$) if $S_1\ge0$, otherwise the side one with the larger (C)-slack. In every case the point can be taken
  as an endpoint of one of the three caps (Helly).
* **Where it is tight.** Lemma K is an equality exactly at $s=0$ (centre cluster: $a=b=c=0$, $\alpha_i=\pi/3$, all
  $S_k=0$) and at $s=\pi/6$ (inscribed equilateral triangle: $|\tau_j|=\pi/6$). The boundary cluster of the old notes
  (concurrent lines through a boundary point at $-30^\circ,0^\circ,30^\circ$ from the radius) has $|p_j|\in\{0,\frac12\}$,
  i.e. $a=\pi/6$, at the junction of Cases I/III and V. Lemma B and the derivation of (B) in V.2 have slack (floating
  point: $\min\max\text{(i)},\text{(ii)}$ is $0.122$ on a grid); the sufficient condition $R(a)+2R(b)+R(-b)\ge\pi$ for (A)
  in V.2 is an equality e.g. at $b=-\pi/6=-a$ ($\frac\pi2+0+\frac\pi2$).
* **Comparison with the computer-assisted proof** (`experiments/lambda2_three/`, `certificates/lambda2_three/`): the same
  reduction (Lemmas 1–3, Proposition P), but no branch and bound and no Lemmas EQ, CEN; Lemma BC survives as Case I.
  The earlier failed searches for a rule (Section 1 of the old notes) used rules symmetric in the six arcs; the rule
  here is anchored at the farthest line, and the decisive step (the pigeonhole lemma) does not see the angles at all.
* **Suggested change to the paper (not made; the paper was not edited):** the proof of Proposition prop:three can be
  replaced by Sections 1–3 (the parametrisation, caps and triples paragraphs stay; the boundary-cluster, equilateral,
  centre-cluster and branch-and-bound paragraphs are replaced by Section 3), and the sentence "All proofs are by hand
  except that of Proposition prop:three" and Section sec:comp(iii) would change accordingly. This should wait for a
  referee check (the project's rule: proofs are refereed before they are claimed).

---------------------------------------------------------------------------------------------------------------------

## 5. Numerical sanity checks (ALL FLOATING POINT; the proof does not depend on them)

* `check_proof.py 200000 1`: 200 000 random triangles (uniform in $B$, inscribed, tiny clusters of size down to
  $10^{-4}$ anywhere in $B$, near-boundary, near-inscribed-equilateral). For each: computes $(\alpha,\tau)$, checks (V),
  runs exactly the case analysis of Section 3 (normalisation, Cases I–V, rule V.1–V.3), checks that the selected
  triple passes, and evaluates $\min_i\operatorname{dist}$ at the cap endpoints of the selected triple. Result: 0
  failures; all cases occur (I 40138, II 30790, III 11464, IV 11429, V.1 16146, V.2 45097, V.3 44936); smallest slack
  of a selected triple $2.2\cdot10^{-4}$; the constructed circle point always has $\min_i\operatorname{dist}\ge
  0.500000000$; pigeonhole identity error $\le3\cdot10^{-15}$; $\min(R(a)+2R(b)+R(-b)-\pi)=0.044$ and
  $\min\max(\text{(i)},\text{(ii)})=0.154$ on these samples.
* `check_P.py 0 300000`: 300 000 samples directly in the domain of Proposition P (including $\alpha_i=0$, $|\tau|$ up
  to $\pi/2$, samples within $10^{-6}$ of the three equality configurations and of the grid $\tau\in\frac\pi6\mathbb Z$).
  0 failures, smallest slack $4.6\cdot10^{-9}$ (near the equality configurations), all cases occur.
* `facts.py`: $R''$ formula vs finite differences (relative error $3\cdot10^{-5}$), $\max R''<0$, the values (R1), Lemma K,
  the chords (R6).

Explorations that led to the proof (floating point): `explore_mid.py` (the six-point/half-arc form: with half-arcs
$b_0,\dots,b_5$ between consecutive chord endpoints, $\sum b=\pi$, the distances from the midpoint of gap $j$ to the
chords are $\cos(b_{j+1}+b_{j+2})-\cos(b_j+b_{j+1}+b_{j+2})$, etc.; the best gap midpoint always works, minimum exactly
at the three equality configurations); `exact_gap.py` (exact gap criterion in half-arc form; in this form, a gap is
good iff six open arcs $I_j=(\theta_j-\sigma_{j+3},\theta_j+\sigma_j)$ around the chord endpoints, $\sigma=Q-\rho(Q)$,
fail to cover it — a covering formulation where plain measure counting fails exactly at the centre cluster);
`rules.py`, `patterns.py`, `claimA.py` (symmetric rules fail; when all three lines are within $1/2$ of the centre the gap
with the largest (C)-slack passes); `pigeon.py` (the $\alpha$-free inequality $\sum_m\max(R(\tau_m)+R(-\tau_{m+1}),
R(-\tau_m)+R(\tau_{m+1}))\ge2\pi$ on $[-\pi/6,\pi/6]^3$, which became the pigeonhole lemma); `omega0.py`, `omega0b.py`
(the rule of Section 3.3 works; sign-based rules do not); `b2margin.py` (margin $0.122$ in (B)).

---------------------------------------------------------------------------------------------------------------------

## 6. $d+1$ points in $B^d$: partial results

Conjecture (generalise/NOTES.md, 7.1): every simplex $S$ with vertices in $B^d$ has a point of $B^d$ at distance
$\ge\varepsilon_d:=\sin(\pi/(2(d+1)))$ from all $d+1$ facet hyperplanes. Known (Paper I, as summarised in
`experiments/generalise/NOTES.md` Section 7): $\le$ holds, approached by near-central simplices; near-central sequences
cannot beat it (Corollary cor:barrier(a)); simplices containing the centre satisfy it asymptotically (Prop. 7.2 there).

### 6.1 Simplices with a vertex at the centre (exact, all $d$)

**Proposition D.** Let $d\ge2$ and let $S$ be a $d$-simplex with vertices in $B^d$, one of them at the centre $0$. Then
some $X\in S^{d-1}$ has $\operatorname{dist}(X,H)\ge\varepsilon_d$ for every facet hyperplane $H$ of $S$. The constant is
sharp in this class.

*Proof.* Write the facet hyperplanes as $H_i=\{\langle x,n_i\rangle=h_i\}$, $|n_i|=1$, $i=0,\dots,d$, where
$H_1,\dots,H_d$ are the facets through the vertex $0$ ($h_i=0$) and $H_0$ is the opposite facet. Let
$F(v)=\min_{0\le i\le d}|\langle v,n_i\rangle|$ on $S^{d-1}$. If $\max F=\varepsilon'<\varepsilon_d$, the closed zones
$\{v:|\langle v,n_i\rangle|\le\varepsilon'\}$ of angular width $2\arcsin\varepsilon'$ cover $S^{d-1}$, and the zone theorem
(Jiang–Polyanskii, [JP, Theorem 1] in paper1/main.tex: zones covering the sphere have total width $\ge\pi$) gives
$(d+1)\,2\arcsin\varepsilon'\ge\pi$, i.e. $\varepsilon'\ge\varepsilon_d$, a contradiction. So some $v\in S^{d-1}$ has
$|\langle v,n_i\rangle|\ge\varepsilon_d$ for all $i$. Both $X=\pm v$ have $\operatorname{dist}(X,H_i)=|\langle v,n_i\rangle|
\ge\varepsilon_d$ for $i\ge1$; choose the sign with $\langle X,n_0\rangle h_0\le0$, so that
$\operatorname{dist}(X,H_0)=|\langle X,n_0\rangle|+|h_0|\ge\varepsilon_d$.

Sharpness: let $m_0,\dots,m_d$ be unit normals of $d+1$ lines through $0$ in a 2-plane $E$, at angular spacing
$\pi/(d+1)$; then $\max_{x\in B^d}\min_i|\langle x,m_i\rangle|=\sin(\pi/(2(d+1)))$ (project $x$ to $E$; the lines cut the
unit disc of $E$ into sectors of angle $\pi/(d+1)$). Orient the $m_i$ so that they lie in no closed half-plane of $E$, take
$\lambda>0$ with $\sum\lambda_im_i=0$, and generic $q_i\in E^\perp$ with $\sum\lambda_iq_i=0$; for small $\eta>0$ the vectors
$m_i+\eta q_i$ positively span $\mathbb R^d$ and any $d$ of them are independent, so $\{x:\langle x,m_i+\eta q_i\rangle\le t\}$
is a simplex. Translate it so that a vertex is at $0$ and let $t\to0$, then $\eta\to0$: all facet hyperplanes tend to the
central hyperplanes $m_i^\perp$, and $\rho$ is continuous in the hyperplanes, so $\rho\to\varepsilon_d$. $\square$

(For $d=2$ this is a special case of Section 3; the zone theorem is then just measure counting on the circle.)
Floating-point sampling (`check_dplus1.py`): for random such simplices, $d=3,4$, the sampled maxima are far above
$\varepsilon_d$ (min $0.528$, resp. $0.493$), consistent with the bound being attained only in the near-central limit.

### 6.2 Regular simplices of any size and position (exact, all $d$; Bang)

**Remark R.** If $S\subset B^d$ is a regular simplex (any size, any position), then $\rho(S)\ge1/\sqrt{d+2}$ for even
$d$ and $\rho(S)\ge\sqrt d/(d+1)$ for odd $d$; these bounds are $\ge\varepsilon_d$, and equal to it only for $d=2$.

*Proof.* The facet normals satisfy $\sum u_i=0$, $\langle u_i,u_j\rangle=-1/d$ ($i\ne j$). For signs $\xi$,
$|\sum\xi_iu_i|^2=(d+1)-\frac1d\bigl((\sum\xi_i)^2-(d+1)\bigr)=\frac{(d+1)^2-(\sum\xi_i)^2}d$, whose maximum is
$(d+1)^2/d$ ($d$ odd, $\sum\xi_i=0$) or $d+2$ ($d$ even, $\sum\xi_i=\pm1$). Since
$\max_{|v|=1}\sum_i|\langle u_i,v\rangle|=\max_\xi|\sum_i\xi_iu_i|$ and the closed $\rho$-slabs cover $B^d$, Lemma lem:bang of
the paper gives $\rho\ge1/\max_\xi|\sum\xi_iu_i|$. Comparison: $d=2$: $1/2=\varepsilon_2$. Odd $d\ge3$:
$\varepsilon_d<\frac\pi{2(d+1)}<\frac{\sqrt d}{d+1}$ as $\sqrt3>\pi/2$. Even $d\ge4$: $\frac\pi{2(d+1)}\le\frac1{\sqrt{d+2}}$
iff $\pi^2(d+2)\le4(d+1)^2$, true for $d=4$ ($59.3\le100$) and increasingly so. $\square$

(This generalises Remark 7.2 of the old notes; it is immediate from the paper's Lemma lem:bang. The regular
simplex is not extremal for $d\ge3$, consistent with generalise/NOTES.md §7.)

### 6.3 The third equality case does not generalise (FLOATING POINT)

The boundary cluster of $d=2$ (three concurrent lines through a boundary point) has $d$-dimensional analogues: tiny
simplices at a point $P$ of the sphere whose facet normals tend to $k=d+1$ vectors in a 2-plane $E\ni P$; then
$\operatorname{dist}(x,H_i)$ depends only on the projection to $E$, and $\rho$ tends to the planar value for $k$ lines through
a boundary point of the disc, $\max_\varphi2\cos\varphi\min_i|\sin(\varphi-\beta_i)|$. `pencil_k.py` minimises it over the
directions: $k=3$: $0.5003$ (exact value $1/2$; coarse optimisation); $k=4$: $0.4025>\sin(\pi/8)=0.3827$; $k=5$:
$0.3377>0.3090$; $k=6$: $0.2992>0.2588$; $k=8$: $0.2595>0.1951$. So for $d\ge3$ these pencils are not extremal and do not
contradict the conjecture; only the centre cluster is expected to be tight.

### 6.4 Why the planar proof does not extend, and what remains

* The planar proof uses the cyclic order of the six oriented normals $\pm u_j$ on $S^1$ (cells $\leftrightarrow$
  consecutive triples), 1-dimensional Helly (pairwise conditions (A)–(C)), and the exact cap formula
  $R(t)=\arccos(\frac12-\sin t)$ whose concavity drives Lemma K. In $S^{d-1}$, $d\ge3$, the unbounded cells correspond
  to sign patterns that are not "consecutive", the cap-intersection criterion needs $d$-fold (not pairwise) conditions,
  and the analogue of the pigeonhole lemma would have to recover the zone theorem in the central case — so any
  extension must contain a proof (or use) of the zone theorem.
* The natural analogue of the planar strategy: take the facet hyperplane farthest from the centre and the cells on the
  centre's side of it. A tempting route is a zone-type theorem for *non-central* slabs with the right "width": for a slab
  at offset $\delta$, the angular width of its trace on the sphere is $\arccos(\delta-\varepsilon)-\arccos(\delta+\varepsilon)$,
  which *increases* with $\delta$ (generalise/NOTES.md §7), so plain zone counting on the sphere cannot work; the
  constraint that the hyperplanes bound a simplex in $B^d$ (the analogue of (V)) must enter. In the plane it enters only
  through (V'), in Cases III/V.2; I did not find a $d$-dimensional replacement.
* **Open:** Conjecture 7.1 for $d\ge3$, even for simplices containing the centre (only asymptotic, Prop. 7.2 of
  generalise/NOTES.md) or with a vertex on the sphere. Proposition D is the only exact case found here beyond the
  trivial ones (all facets at distance $\ge\varepsilon_d$ from $0$) and the regular simplices.
* **Not proved for $d=2$ either:** uniqueness of the extremal triangle (equality $\rho=1/2$) — the proof above shows
  where equality can occur in the estimates (Lemma K at $s\in\{0,\pi/6\}$, the pigeonhole lemma, Case I/III boundaries),
  which may make a characterisation tractable, but this was not attempted.

---------------------------------------------------------------------------------------------------------------------

## 7. Files (all scripts FLOATING POINT)

* `NOTES.md` — this file (the proof: Sections 1–3).
* `check_proof.py`, `check_P.py`, `facts.py` — sanity checks of the proof (Section 5).
* `explore_mid.py`, `exact_gap.py`, `rules.py`, `patterns.py`, `claimA.py`, `pigeon.py`, `omega0.py`, `omega0b.py`,
  `b2margin.py` — explorations (Section 5).
* `pencil_k.py`, `check_dplus1.py` — Section 6.

Command lines: `python3 check_proof.py 200000 1`, `python3 check_P.py 0 300000`, `python3 facts.py`,
`python3 pencil_k.py`, `python3 check_dplus1.py` (each under a few minutes; Python 3.13, numpy, scipy).
