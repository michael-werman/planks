# Three points in the disc: an independent proof that $\lambda_2(3)=1/2$

**Statement.** *Every triangle with vertices in the closed unit disc $\mathbb B^2$ has a point of the unit circle $\mathbb S^1$ at distance at least $1/2$ from each of its three side lines. Hence $\rho(P)\ge 1/2$ for every set $P$ of three points of $\mathbb B^2$, and $\lambda_2(3)=1/2$, attained by the inscribed equilateral triangle.*

Throughout, $\langle\cdot,\cdot\rangle$ is the Euclidean inner product, $e(t)=(\cos t,\sin t)$, and all angles are in radians. A point $x\in\mathbb S^1$ is called **good** (for a given triangle) if its distance to each of the three side lines is $\ge 1/2$.

The proof is organised as follows.

* §0 handles degenerate point sets and reduces everything to the Theorem (non-degenerate triangles).
* §1 fixes notation: angles $A,B,C$ and *signed* offsets $c_a,c_b,c_c$ of the side lines, written as $c_j=\sin\theta_j$.
* §2 shows that the vertices lying in $\mathbb B^2$ give $|\theta_a+\theta_b|\le C$ and the two cyclic analogues (Lemma 1).
* §3 collects the properties of $r(t)=\arccos(\tfrac12+\sin t)$ that are used (Lemma 2).
* §4 turns "the good points in one of the six unbounded regions of the line arrangement form a non-empty set" into three explicit inequalities (Lemmas 3, 4).
* §5 proves by a finite case analysis that one of the six inequality systems always holds (Proposition 5).
* §6 assembles the result and proves the matching upper bound.

---

## 0. Degenerate configurations and the reduction

Let $P=\{p_1,p_2,p_3\}\subset\mathbb B^2$ be a set of three (distinct) points. Its independent $2$-subsets are all three pairs, since two distinct points are affinely independent. So $\mathcal H_P$ is the set of lines $p_ip_j$, which is non-empty, and $\rho(P)<\infty$.

* **Collinear $P$.** All three pairs span the same line $L$, so $\mathcal H_P=\{L\}$. Let $h=\operatorname{dist}(0,L)$ and let $u$ be a unit normal of $L$ with $L=\{y:\langle y,u\rangle=h\}$. The point $x=-u\in\mathbb B^2$ satisfies $\operatorname{dist}(x,L)=|-1-h|=1+h\ge1$. Hence $\rho(P)\ge1\ge 1/2$.
* **Non-collinear $P$.** $P$ is the vertex set of a non-degenerate triangle, and $\mathcal H_P$ is exactly the set of its three side lines. If $x\in\mathbb S^1\subset\mathbb B^2$ is good, then $\rho(P)\ge\min_{H\in\mathcal H_P}\operatorname{dist}(x,H)\ge1/2$.

So the lower bound $\rho(P)\ge1/2$ follows from:

> **Theorem.** Every non-degenerate triangle with vertices in $\mathbb B^2$ has a good point on $\mathbb S^1$.

Vertices on the circle and arbitrarily small triangles (anywhere, including near the boundary) are covered: the Theorem is proved for *every* non-degenerate triangle with vertices in the closed disc, with no limiting argument. (For a "triangle" with two coincident vertices the three side lines are not defined; such a configuration is not a 3-point set and does not enter $\lambda_2(3)$.)

---

## 1. Notation

Let $T$ be a non-degenerate triangle with vertices in $\mathbb B^2$, labelled $A,B,C$ counter-clockwise. The letters $A,B,C$ also denote the interior angles, so $A,B,C>0$ and $A+B+C=\pi$. The side lines are $L_a=BC$, $L_b=CA$ and $L_c=AB$.

Let $n_a,n_b,n_c$ be the outward unit normals and $c_a,c_b,c_c\in\mathbb R$ the *signed* offsets. Then
$$
L_j=\{y:\langle y,n_j\rangle=c_j\},\qquad T=\{y:\langle y,n_j\rangle\le c_j,\ j=a,b,c\}.
$$
Thus $c_j>0$ means that the origin $O$ is strictly on the inner side of $L_j$, and $c_j<0$ that $O$ is strictly beyond $L_j$. For every $y\in\mathbb R^2$ we have $\operatorname{dist}(y,L_j)=|\langle y,n_j\rangle-c_j|$.

**Positions of the normals.** Traverse $\partial T$ counter-clockwise. The direction of travel turns left at each vertex by the exterior angle: $\pi-C$ at $C$ (from side $a$ to side $b$), $\pi-A$ at $A$, $\pi-B$ at $B$. The outward normal is the direction of travel rotated by $-\pi/2$, so it turns by the same angles. After a rotation of the plane about $O$ (which changes no distance from $O$ and maps $\mathbb S^1$ to itself) we may assume
$$
n_a=e(0),\qquad n_b=e(\pi-C),\qquad n_c=e(\pi-C+\pi-A)=e(\pi+B).\tag{1.1}
$$

**Offsets lie in $(-1,1)$.** The vertex $C$ lies on $L_a$, so $c_a=\langle C,n_a\rangle$ and $|c_a|\le|C|\le1$. Equality would force $C=\pm n_a$ with $L_a$ tangent to $\mathbb S^1$ at $C$. But then $L_a\cap\mathbb B^2=\{C\}$, whereas $B\in L_a\cap\mathbb B^2$ and $B\neq C$. Hence $|c_a|<1$, and likewise for $c_b,c_c$. Define
$$
\theta_j=\arcsin c_j\in(-\tfrac\pi2,\tfrac\pi2)\qquad(j=a,b,c).
$$

---

## 2. Vertices in the disc

**Lemma 1.** $|\theta_a+\theta_b|\le C$, $|\theta_b+\theta_c|\le A$ and $|\theta_c+\theta_a|\le B$.

*Proof.* We prove the first inequality; the other two follow by the cyclic relabelling $(A,a)\to(B,b)\to(C,c)\to(A,a)$, which keeps the counter-clockwise orientation and turns (1.1) into the same statement after a rotation.

Write $C=\rho\,e(\psi)$ with $0\le\rho=|C|\le1$. Since $C\in L_a\cap L_b$, (1.1) gives
$$
c_a=\langle C,n_a\rangle=\rho\cos\psi,\qquad c_b=\langle C,n_b\rangle=\rho\cos(\psi-\pi+C)=-\rho\cos(\psi+C).
$$
Put $f(t)=\arcsin(\rho\cos t)$. Then $\theta_a=f(\psi)$ and, because $\arcsin$ is odd, $\theta_b=-f(\psi+C)$. So $\theta_a+\theta_b=f(\psi)-f(\psi+C)$, and it suffices to show that $f$ is $1$-Lipschitz.

* If $\rho=0$, $f\equiv0$.
* If $0<\rho<1$, then $|\rho\cos t|<1$ and $f$ is differentiable, with
  $$f'(t)^2=\frac{\rho^2\sin^2t}{1-\rho^2\cos^2t}\le1 \iff \rho^2\sin^2t\le1-\rho^2\cos^2t\iff\rho^2\le1,$$
  which holds. So $f$ is $1$-Lipschitz by the mean value theorem.
* If $\rho=1$, then $f(t)=\lim_{\rho\uparrow1}\arcsin(\rho\cos t)$ pointwise ($\arcsin$ is continuous on $[-1,1]$). A pointwise limit of $1$-Lipschitz functions is $1$-Lipschitz.

Hence $|\theta_a+\theta_b|=|f(\psi)-f(\psi+C)|\le C$. $\square$

---

## 3. The function $r$

For $t\in[-\pi/2,\pi/6]$ put
$$
r(t)=\arccos\!\big(\tfrac12+\sin t\big).
$$
This is well defined because $\tfrac12+\sin t\in[-\tfrac12,1]$, and $r(t)\in[0,2\pi/3]$.

**Lemma 2.**

* **(a)** $r$ is continuous and decreasing on $[-\pi/2,\pi/6]$, with $r(\pi/6)=0$, $r(0)=\pi/3$, $r(-\pi/6)=\pi/2$ and $r(-\pi/2)=2\pi/3$.
* **(b)** $r$ is concave on $[-\pi/2,\pi/6]$.
* **(R1)** $r(t)\ge \pi/3-2t$ for $t\in[0,\pi/6]$.
* **(R2)** $r(-t)\ge\pi/3+t$ for $t\in[0,\pi/6]$.
* **(R3)** $r(-t)\ge\pi/2$ for $t\in[\pi/6,\pi/2]$. Consequently $r(-t)\ge\pi/3+\min(t,\pi/6)\ge\pi/3$ for all $t\in[0,\pi/2]$.
* **(R4)** $r(\pi/12)\ge 5\pi/24$.
* **(R5)** $K(p):=r(p)+r(-p)+2\,r\big(\min(p,\tfrac\pi6-p)\big)\ge\pi$ for all $p\in[0,\pi/6]$.
* **(R6)** $H(p,q):=3r(p)+r(q)+p+q\ge\pi$ on the triangle $\Delta=\{0\le p\le q,\ p+q\le\pi/6\}$.

*Proof.*

**(a)** $\sin$ is increasing on $[-\pi/2,\pi/6]$ and $\arccos$ is decreasing on $[-1,1]$. The values are $\arccos 1=0$, $\arccos\frac12=\frac\pi3$, $\arccos0=\frac\pi2$ and $\arccos(-\frac12)=\frac{2\pi}3$.

**(b)** On the open interval $(-\pi/2,\pi/6)$, put $s=\sin t\in(-1,\tfrac12)$. Then $\cos t=\sqrt{1-s^2}>0$ and $1-(\tfrac12+s)^2=(\tfrac12-s)(\tfrac32+s)>0$, so $r$ is differentiable with
$$
r'(t)=-\frac{\cos t}{\sqrt{1-(\frac12+s)^2}}<0,\qquad r'(t)^2=h(s):=\frac{1-s^2}{\frac34-s-s^2}.
$$
Differentiate $h$ by the quotient rule. The numerator of $h'(s)$ is
$$
-2s\big(\tfrac34-s-s^2\big)+(1-s^2)(1+2s)=1+\tfrac s2+s^2,
$$
which is $>0$ for all real $s$ (its discriminant is $\frac14-4<0$). So $h$ is increasing in $s$, and $s=\sin t$ is increasing in $t$. Hence $|r'(t)|=\sqrt{h(\sin t)}$ is increasing, that is, $r'$ is decreasing, and $r$ is concave on the open interval. By continuity, $r$ is concave on the closed interval.

**(R1), (R2)** A concave function lies above its chords. The chord of $r$ over $[0,\pi/6]$ joins $(0,\pi/3)$ and $(\pi/6,0)$; its equation is $\pi/3-2t$. The function $t\mapsto r(-t)$ is concave on $[0,\pi/2]$ (a concave function composed with an affine map). Its chord over $[0,\pi/6]$ joins $(0,\pi/3)$ and $(\pi/6,\pi/2)$; its equation is $\pi/3+t$.

**(R3)** By (a), $r(-t)\ge r(-\pi/6)=\pi/2$ for $t\ge\pi/6$. Combining with (R2) gives the second statement.

**(R4)** Since $\arccos$ is decreasing, the claim is equivalent to $\tfrac12+s\le\cos\frac{5\pi}{24}$, where $s=\sin\frac{\pi}{12}=\frac{\sqrt6-\sqrt2}4$ (from $\sin(45^\circ-30^\circ)$).

* By the half-angle formula, $\cos\frac{5\pi}{24}=\sqrt{\frac{1+\cos(5\pi/12)}2}=\sqrt{\frac{1+s}2}$, because $\cos\frac{5\pi}{12}=\sin\frac{\pi}{12}$.
* Both sides are positive. Squaring, the claim becomes $\frac14+s+s^2\le\frac12+\frac s2$, i.e. $s^2+\frac s2-\frac14\le0$, i.e. $s\le\frac{\sqrt5-1}4$ (the positive root).
* Now $\frac{\sqrt6-\sqrt2}4\le\frac{\sqrt5-1}4\iff\sqrt6+1\le\sqrt5+\sqrt2\iff 7+2\sqrt6\le7+2\sqrt{10}$ (both sides positive, squared), which is true.

**(R5)** Split $[0,\pi/6]$ at $\pi/12$.

* On $[0,\pi/12]$: $K(p)=3r(p)+r(-p)$, a sum of concave functions of $p$. So $K$ is concave and $K\ge\min\{K(0),K(\pi/12)\}$ there.
  * $K(0)=4\pi/3$.
  * $K(\pi/12)=3r(\pi/12)+r(-\pi/12)\ge \frac{15\pi}{24}+\big(\frac\pi3+\frac\pi{12}\big)=\frac{25\pi}{24}$, by (R4) and (R2).
* On $[\pi/12,\pi/6]$: $K(p)=r(p)+r(-p)+2r(\frac\pi6-p)$. The argument $\frac\pi6-p$ lies in $[0,\frac\pi{12}]$, inside the domain. Each term is concave in $p$, so $K\ge\min\{K(\pi/12),K(\pi/6)\}$.
  * $K(\pi/12)\ge\frac{25\pi}{24}$ as above.
  * $K(\pi/6)=0+\frac\pi2+2\cdot\frac\pi3=\frac{7\pi}6$.

All four values are $\ge\pi$.

**(R6)** $H$ is concave on $\Delta$ (a sum of concave functions of $p$ and of $q$, plus a linear term). A concave function on a compact convex polygon is at least its minimum over the vertices: every point is a convex combination of the vertices. The vertices of $\Delta$ are:

* $(0,0)$: $H=4\pi/3$;
* $(0,\pi/6)$: $H=\pi+0+0+\frac\pi6=\frac{7\pi}6$;
* $(\frac\pi{12},\frac\pi{12})$: $H=4r(\frac\pi{12})+\frac\pi6\ge\frac{5\pi}6+\frac\pi6=\pi$, by (R4).

All are $\ge\pi$. $\square$

---

## 4. Caps, and the six regions

**Lemma 3 (one line).** Let $m$ be a unit vector, $\kappa\in\mathbb R$ and $\sigma\in\{1,-1\}$, and let $L=\{y:\langle y,m\rangle=\kappa\}$. If $x\in\mathbb S^1$ satisfies $\langle x,\sigma m\rangle\ge\sigma\kappa+\frac12$, then $\operatorname{dist}(x,L)\ge\frac12$.

*Proof.* $\operatorname{dist}(x,L)=|\langle x,m\rangle-\kappa|\ge\sigma(\langle x,m\rangle-\kappa)=\langle x,\sigma m\rangle-\sigma\kappa\ge\frac12$. $\square$

**Lemma 3' (three caps).** Let $t_1\le t_2\le t_3$ be real numbers and $\varrho_1,\varrho_2,\varrho_3\in[0,\pi]$, and suppose
$$
t_2-t_1\le\varrho_1+\varrho_2,\qquad t_3-t_2\le\varrho_2+\varrho_3,\qquad t_3-t_1\le\varrho_1+\varrho_3.
$$
Then there is $t\in\mathbb R$ with $\langle e(t),e(t_i)\rangle\ge\cos\varrho_i$ for $i=1,2,3$.

*Proof.* Let $\ell=\max_i(t_i-\varrho_i)$ and $u=\min_i(t_i+\varrho_i)$. We check $t_i-\varrho_i\le t_j+\varrho_j$ for all $i,j$.

* For $i\le j$ this holds because $t_i\le t_j$ and the radii are $\ge0$.
* For $i>j$ it is one of the three hypotheses.

Hence $\ell\le u$. Take $t=\ell$. Then $|t-t_i|\le\varrho_i\le\pi$ for every $i$. Since $\cos$ is even and decreasing on $[0,\pi]$, $\langle e(t),e(t_i)\rangle=\cos(t-t_i)=\cos|t-t_i|\ge\cos\varrho_i$. $\square$

**The six regions.** The three side lines cut the plane into seven regions: $T$, three *edge regions* (beyond exactly one side) and three *vertex regions* (beyond exactly two sides, i.e. the vertical angles). For a good point we look for $x\in\mathbb S^1$ that is beyond some sides by at least $\tfrac12$ and inside the others by at least $\tfrac12$. We write the conditions out for two regions, using (1.1). The other four follow from the cyclic relabelling (which keeps the orientation).

* **$E_A$ (beyond $a$, inside $b$ and $c$).** We need
  $$\langle x,n_a\rangle\ge c_a+\tfrac12,\qquad\langle x,-n_b\rangle\ge-c_b+\tfrac12,\qquad\langle x,-n_c\rangle\ge -c_c+\tfrac12.$$
  * The centres are $-n_b=e(-C)$, $n_a=e(0)$ and $-n_c=e(B)$, by (1.1).
  * If $\theta_a\le\frac\pi6$, the first condition reads $\langle x,e(0)\rangle\ge\cos r(\theta_a)$, since $c_a+\frac12=\frac12+\sin\theta_a=\cos r(\theta_a)$.
  * If $\theta_b\ge-\frac\pi6$, the second reads $\langle x,e(-C)\rangle\ge\cos r(-\theta_b)$. Similarly for the third, if $\theta_c\ge-\frac\pi6$.
  * Apply Lemma 3' with $t_1=-C\le t_2=0\le t_3=B$ and radii $r(-\theta_b),r(\theta_a),r(-\theta_c)\in[0,2\pi/3]$.
* **$W_A$ (beyond $b$ and $c$, inside $a$).** The centres are $n_b=e(\pi-C)$, $-n_a=e(\pi)$ and $n_c=e(\pi+B)$, with radii $r(\theta_b),r(-\theta_a),r(\theta_c)$. Apply Lemma 3' with $t_1=\pi-C\le t_2=\pi\le t_3=\pi+B$.

**Lemma 4.** For each of the six systems below, if every argument of $r$ in it lies in $[-\pi/2,\pi/6]$ (the *definedness* condition) and its three inequalities hold, then $T$ has a good point on $\mathbb S^1$.

| region | definedness | inequalities |
|---|---|---|
| $E_A$ | $\theta_a\le\frac\pi6$; $\theta_b,\theta_c\ge-\frac\pi6$ | $C\le r(\theta_a)+r(-\theta_b)$; $B\le r(\theta_a)+r(-\theta_c)$; $B+C\le r(-\theta_b)+r(-\theta_c)$ |
| $E_B$ | $\theta_b\le\frac\pi6$; $\theta_c,\theta_a\ge-\frac\pi6$ | $A\le r(\theta_b)+r(-\theta_c)$; $C\le r(\theta_b)+r(-\theta_a)$; $C+A\le r(-\theta_c)+r(-\theta_a)$ |
| $E_C$ | $\theta_c\le\frac\pi6$; $\theta_a,\theta_b\ge-\frac\pi6$ | $B\le r(\theta_c)+r(-\theta_a)$; $A\le r(\theta_c)+r(-\theta_b)$; $A+B\le r(-\theta_a)+r(-\theta_b)$ |
| $W_A$ | $\theta_a\ge-\frac\pi6$; $\theta_b,\theta_c\le\frac\pi6$ | $C\le r(-\theta_a)+r(\theta_b)$; $B\le r(-\theta_a)+r(\theta_c)$; $B+C\le r(\theta_b)+r(\theta_c)$ |
| $W_B$ | $\theta_b\ge-\frac\pi6$; $\theta_c,\theta_a\le\frac\pi6$ | $A\le r(-\theta_b)+r(\theta_c)$; $C\le r(-\theta_b)+r(\theta_a)$; $C+A\le r(\theta_c)+r(\theta_a)$ |
| $W_C$ | $\theta_c\ge-\frac\pi6$; $\theta_a,\theta_b\le\frac\pi6$ | $B\le r(-\theta_c)+r(\theta_a)$; $A\le r(-\theta_c)+r(\theta_b)$; $A+B\le r(\theta_a)+r(\theta_b)$ |

*Proof.*

* For $E_A$, Lemma 3' gives $x=e(t)\in\mathbb S^1$ satisfying the three displayed conditions. Lemma 3 is applied three times:
  * with $(m,\kappa,\sigma)=(n_a,c_a,1)$, giving $\operatorname{dist}(x,L_a)\ge\frac12$;
  * with $(n_b,c_b,-1)$, giving $\operatorname{dist}(x,L_b)\ge\frac12$;
  * with $(n_c,c_c,-1)$, giving $\operatorname{dist}(x,L_c)\ge\frac12$.
* $W_A$ is identical, with the signs $(-1,1,1)$.
* The rows $E_B,E_C,W_B,W_C$ are the rows $E_A,W_A$ after the cyclic relabelling. Since that relabelling preserves orientation, (1.1) holds again after a rotation. $\square$

**Two symmetries of the inequality family.** Call data $(A,B,C;\theta_a,\theta_b,\theta_c)$ **admissible** if $A,B,C>0$, $A+B+C=\pi$, $\theta_j\in(-\pi/2,\pi/2)$ and the three inequalities of Lemma 1 hold.

* **(S1)** The set of six systems is invariant under every permutation of the labels, applied to vertices and opposite sides together.
  * Cyclic permutations hold by construction.
  * For the transposition $(B,b)\leftrightarrow(C,c)$: the system $E_A$ goes to itself (its first two inequalities swap), $W_A$ goes to itself, $E_B\leftrightarrow E_C$ and $W_B\leftrightarrow W_C$. This can be checked line by line in the table.
  * Admissibility is also invariant under every permutation.
* **(S2)** Replacing $\theta\mapsto-\theta$ maps the system $E_V$ (definedness included) to the system $W_V$ and vice versa, for each $V\in\{A,B,C\}$. Admissibility is invariant, since Lemma 1 involves only $|\theta_i+\theta_j|$.

---

## 5. The case analysis

**Proposition 5.** For admissible data, at least one of the six systems of Lemma 4 holds, definedness included.

With Lemma 1 (§1 data are admissible) and Lemma 4, this proves the Theorem.

*Reduction.* At least one of the following holds:

* (T) all $\theta_j\ge0$;
* (T$^-$) all $\theta_j\le0$;
* (N) exactly one $\theta_j<0$ and the other two are $\ge0$;
* (N$^-$) exactly one $\theta_j>0$, the other two are $\le0$, and at least one of those is $<0$.

Indeed, if no $\theta$ is negative we are in (T). If exactly one is negative we are in (N). If two are negative, the third is either $0$ (so (T$^-$)) or positive (so (N$^-$)). If three are negative we are in (T$^-$).

By (S2), cases (T$^-$) and (N$^-$) follow from (T) and (N) applied to $-\theta$. By (S1) we may relabel freely. Below, $m(t):=\min(t,\pi/6)$.

### Case (T): $\theta_a,\theta_b,\theta_c\ge0$

(Geometrically, $O\in T$.) Lemma 1 gives $\theta_a+\theta_b\le C$, $\theta_b+\theta_c\le A$ and $\theta_c+\theta_a\le B$. All arguments $-\theta_j$ are $\le0$, so by (R3) every term $r(-\theta_j)$ is defined and $\ge\pi/3$.

**(T-I) At most one angle exceeds $\pi/3$.** Let $A$ be a largest angle. Then $A\ge\pi/3\ge B,C$.

* *If $\theta_a\le\pi/6$, then $E_A$ holds.* Definedness holds.
  * $C\le\pi/3\le r(-\theta_b)\le r(\theta_a)+r(-\theta_b)$.
  * Likewise $B\le r(\theta_a)+r(-\theta_c)$.
  * $B+C=\pi-A\le2\pi/3\le r(-\theta_b)+r(-\theta_c)$.
* *If $\theta_a>\pi/6$.* Then $\theta_b\le C-\theta_a<\pi/3-\pi/6=\pi/6$, and similarly $\theta_c<\pi/6$. By (S1) (swap $B,C$) assume $\theta_b\le\theta_c$. We show $E_B$. Definedness holds ($\theta_b<\pi/6$, and $\theta_c,\theta_a\ge0$).
  * $C\le\pi/3\le r(-\theta_a)\le r(\theta_b)+r(-\theta_a)$.
  * Using $\theta_c+\theta_a\le B$, then (R2) with $\theta_c<\pi/6$, and (R3) with $\theta_a>\pi/6$:
    $$C+A=\pi-B\le\pi-\theta_a-\theta_c<\tfrac{5\pi}6-\theta_c\le\big(\tfrac\pi3+\theta_c\big)+\tfrac\pi2\le r(-\theta_c)+r(-\theta_a).$$
  * Using both vertex inequalities at $B$ and $C$, then (R1), (R2) and $\theta_b\le\theta_c\le2\theta_c$:
    $$A=\pi-B-C\le\pi-(\theta_a+\theta_c)-(\theta_a+\theta_b)<\tfrac{2\pi}3-\theta_b-\theta_c\le\tfrac{2\pi}3-2\theta_b+\theta_c\le r(\theta_b)+r(-\theta_c).$$

**(T-II) Two angles exceed $\pi/3$.** Call them $A,B$. Then $C=\pi-A-B<\pi/3$, so $\theta_a+\theta_b\le C<\pi/3$, and $\theta_a,\theta_b$ are not both $>\pi/6$.

* *If $\theta_a,\theta_b\le\pi/6$.* Both $E_A$ and $E_B$ are defined.
  * In $E_A$: $C<\pi/3\le r(-\theta_b)$ gives the first inequality, and $B+C=\pi-A<2\pi/3$ gives the third. Only (∗) $B\le r(\theta_a)+r(-\theta_c)$ can fail.
  * In $E_B$: $C<\pi/3\le r(-\theta_a)$ and $C+A=\pi-B<2\pi/3$. Only (∗∗) $A\le r(\theta_b)+r(-\theta_c)$ can fail.
  * If both fail, add them and use (R1) and $r(-\theta_c)\ge\pi/3$:
    $$\pi-C=A+B>r(\theta_a)+r(\theta_b)+2r(-\theta_c)\ge\tfrac{4\pi}3-2(\theta_a+\theta_b).$$
    So $C<2(\theta_a+\theta_b)-\pi/3$. Together with $C\ge\theta_a+\theta_b$ this gives $\theta_a+\theta_b>\pi/3$, contradicting $\theta_a+\theta_b<\pi/3$. Hence $E_A$ or $E_B$ holds.
* *If $\theta_a>\pi/6$.* Then $\theta_b\le C-\theta_a<\pi/6$. We show $E_B$. Definedness holds. Its second and third inequalities hold as above.
  * Using (R1), (R2) and $\theta_b\le\pi/6$:
    $$A=\pi-B-C<\tfrac{2\pi}3-C\le\tfrac{2\pi}3-\theta_a-\theta_b<\tfrac\pi2-\theta_b\le\tfrac{2\pi}3-2\theta_b\le r(\theta_b)+r(-\theta_c).$$
* *If $\theta_b>\pi/6$.* Symmetric: swap $(A,a)\leftrightarrow(B,b)$ by (S1). Then $E_A$ holds.

### Case (N): $\theta_a=-\eta<0\le\theta_b=:p,\ \theta_c=:q$

(Geometrically, $O$ is beyond $BC$ and inside the angle at $A$.) Relabel by (S1) so that the negative one is $\theta_a$. Lemma 1 gives in particular
$$
p+q\le A.\tag{5.1}
$$
Throughout this case, $r(\theta_a)=r(-\eta)$, $r(-p)$ and $r(-q)$ are defined, and each is $\ge\pi/3$ by (R3). In particular $E_A$ is always defined.

**(N-I) $A\ge\pi/3$: then $E_A$ holds.**

* $B,C\le\pi-A\le2\pi/3$.
* $C\le\frac{2\pi}3\le r(-\eta)+r(-p)$, and $B\le\frac{2\pi}3\le r(-\eta)+r(-q)$.
* $B+C=\pi-A\le\frac{2\pi}3\le r(-p)+r(-q)$.

For the rest of case (N) assume $A<\pi/3$. Then $B+C>2\pi/3$, so $B>\pi/3$ or $C>\pi/3$. Below we write the conditions of $E_A,W_B,E_B,W_C,E_C$ with the present data:

* $E_A$: (e1) $C\le r(-\eta)+r(-p)$; (e2) $B\le r(-\eta)+r(-q)$; (e3) $B+C\le r(-p)+r(-q)$.
* $W_B$ [needs $q\le\pi/6$]: (wb1) $A\le r(-p)+r(q)$; (wb2) $C\le r(-p)+r(-\eta)$; (wb3) $C+A\le r(q)+r(-\eta)$.
* $E_B$ [needs $p,\eta\le\pi/6$]: (eb1) $A\le r(p)+r(-q)$; (eb2) $C\le r(p)+r(\eta)$; (eb3) $C+A\le r(-q)+r(\eta)$.
* $W_C$ [needs $p\le\pi/6$]: (wc1) $B\le r(-\eta)+r(-q)$; (wc2) $A\le r(-q)+r(p)$; (wc3) $A+B\le r(-\eta)+r(p)$.
* $E_C$ [needs $q,\eta\le\pi/6$]: (ec1) $A\le r(q)+r(-p)$; (ec2) $B\le r(q)+r(\eta)$; (ec3) $A+B\le r(-p)+r(\eta)$.

Since $A<\pi/3$ and each of $r(-p),r(-q)$ is $\ge\pi/3$, the inequalities (wb1), (eb1), (wc2) and (ec1) hold whenever their systems are defined.

**(N-II) $A<\pi/3$ and $C\le\pi/3$.** (The case $A<\pi/3$, $B\le\pi/3$ is its mirror image under (S1), swapping $(B,b)\leftrightarrow(C,c)$, which swaps $p\leftrightarrow q$, $W_B\leftrightarrow W_C$ and $E_B\leftrightarrow E_C$.)

Here (e1) and (wb2) hold, since $C\le\pi/3<2\pi/3$ and each right-hand side is $\ge2\pi/3$.

* *(i) If $q>\pi/6$, then $E_A$ holds.* By (5.1), $p\le A-q<\pi/6$.
  * (e2): $B\le\pi-A\le\pi-p-q<\frac{5\pi}6\le\frac\pi3+\frac\pi2\le r(-\eta)+r(-q)$, by (R3).
  * (e3): $B+C=\pi-A\le\pi-p-q$. By (R2) and (R3), $r(-p)+r(-q)\ge\frac\pi3+p+\frac\pi2$. And $\pi-p-q\le\frac{5\pi}6+p$ because $2p+q\ge q>\pi/6$.
* *(ii) Let $q\le\pi/6$.* Then $W_B$ is defined, and (wb1), (wb2) hold. Suppose $W_B$ fails. Then (wb3) fails:
  $$A+C>r(q)+r(-\eta)\ge\big(\tfrac\pi3-2q\big)+\big(\tfrac\pi3+m(\eta)\big),\tag{5.2}$$
  by (R1) and (R3).
  * *(e2) holds.* From (5.2) and $r(q)\ge\frac\pi3-2q$: $B=\pi-(A+C)<\frac{2\pi}3+2q-r(-\eta)$. It suffices that $\frac{2\pi}3+2q-r(-\eta)\le r(-\eta)+\frac\pi3+q$, since $r(-q)\ge\frac\pi3+q$ by (R2). That is, $\frac\pi3+q\le2r(-\eta)$. This holds because $2r(-\eta)\ge\frac{2\pi}3\ge\frac\pi3+q$.
  * So if $E_A$ also fails, then (e3) fails:
    $$B+C>r(-p)+r(-q)\ge\big(\tfrac\pi3+m(p)\big)+\big(\tfrac\pi3+q\big).\tag{5.3}$$
  * *Then $E_B$ holds.*
    * Add (5.2) and (5.3): $\pi+C>\frac{4\pi}3-q+m(\eta)+m(p)$. With $C\le\pi/3$ this gives $q>m(\eta)+m(p)$.
    * Since $q\le\pi/6$, we get $m(\eta),m(p)<\pi/6$. So $\eta,p<\pi/6$, $m(\eta)=\eta$, $m(p)=p$, and $q>\eta+p$. In particular $E_B$ is defined, and (eb1) holds.
    * (eb2): $r(p)+r(\eta)\ge\frac{2\pi}3-2(p+\eta)>\frac{2\pi}3-2q\ge\frac\pi3\ge C$, by (R1).
    * (eb3): from (5.3), $A=\pi-(B+C)<\frac\pi3-p-q$, so $A+C<\frac{2\pi}3-p-q$. By (R2) and (R1), $r(-q)+r(\eta)\ge\frac{2\pi}3+q-2\eta$. Finally $\frac{2\pi}3-p-q\le\frac{2\pi}3+q-2\eta\iff2\eta\le p+2q$, which holds because $\eta<q$.

**(N-III) $A<\pi/3<B$ and $A<\pi/3<C$.** Then $B=\pi-A-C<2\pi/3$, and likewise $C<2\pi/3$. Since every $r(-\cdot)$ term here is $\ge\pi/3$, the inequalities (e1), (e2), (wb2) and (wc1) hold. Together with (wb1), (eb1), (wc2) and (ec1), each system now reduces as follows:

* $E_A\iff$ (e3);
* $W_B\iff[q\le\pi/6$ and (wb3)];
* $W_C\iff[p\le\pi/6$ and (wc3)];
* $E_B\iff[p,\eta\le\pi/6$, (eb2) and (eb3)];
* $E_C\iff[q,\eta\le\pi/6$, (ec2) and (ec3)].

* *(i) If $q>\pi/6$ or $p>\pi/6$, then $E_A$ holds.* Say $q>\pi/6$; the other case is the same with $p,q$ exchanged. By (5.1), $p<\pi/6$. Then
  $$B+C=\pi-A\le\pi-p-q<\tfrac{5\pi}6-p\le\big(\tfrac\pi3+p\big)+\tfrac\pi2\le r(-p)+r(-q).$$

So assume $p,q\le\pi/6$, and that $E_A$ fails:
$$
B+C>r(-p)+r(-q),\quad\text{hence}\quad A<\pi-r(-p)-r(-q)\le\tfrac\pi3-p-q.\tag{5.4}
$$
With (5.1), this gives $p+q\le A<\frac\pi3-p-q$, so
$$
p+q<\pi/6.\tag{5.5}
$$
The four orderings of $\eta$ against $p,q$ exhaust all possibilities.

* *(ii) $\eta\ge\max(p,q)$: then $W_B$ or $W_C$ holds.* Both are defined. If both fail, (wb3) and (wc3) fail:
  $$A+C>r(q)+r(-\eta),\qquad A+B>r(p)+r(-\eta).$$
  Adding these and the first inequality of (5.4):
  $$2\pi>\big[r(p)+r(-p)\big]+\big[r(q)+r(-q)\big]+2r(-\eta).$$
  By (R1), (R2) and (R3) the right side is $\ge\big(\frac{2\pi}3-p\big)+\big(\frac{2\pi}3-q\big)+\frac{2\pi}3+2m(\eta)$. So $p+q>2m(\eta)$.
  * If $\eta\le\pi/6$, this says $p+q>2\eta\ge p+q$, impossible.
  * If $\eta>\pi/6$, it says $p+q>\pi/3$, contradicting (5.5).
* *(iii) $\eta\le\min(p,q)$: then $E_B$ or $E_C$ holds.* Both are defined ($\eta\le p,q\le\pi/6$). Suppose both fail: one of (eb2), (eb3) fails and one of (ec2), (ec3) fails.
  * **(eb3) and (ec3) fail.** Adding, $2A+B+C>r(-q)+r(-p)+2r(\eta)$. With (5.4), $\pi+A<2\pi-r(-p)-r(-q)$, so $2\pi>2r(-p)+2r(-q)+2r(\eta)$. By (R2) and (R1), $\pi>\big(\frac\pi3+p\big)+\big(\frac\pi3+q\big)+\big(\frac\pi3-2\eta\big)$, i.e. $p+q<2\eta$. This is impossible since $2\eta\le p+q$.
  * **(eb2) and (ec2) fail.** Adding, $\pi-A=B+C>r(p)+r(q)+2r(\eta)$. With $A\ge p+q$ from (5.1): $p+q+r(p)+r(q)+2r(\eta)<\pi$. By symmetry assume $p\le q$. Since $\eta\le p$ and $r$ is decreasing, $r(\eta)\ge r(p)$. So $H(p,q)<\pi$ with $(p,q)\in\Delta$ by (5.5). This contradicts (R6).
  * **(eb2) and (ec3) fail.** Adding, $\pi=A+B+C>r(p)+r(-p)+2r(\eta)$. By (5.5), $q<\frac\pi6-p$, so $\eta\le\min(p,q)\le\min(p,\frac\pi6-p)$ and $r(\eta)\ge r(\min(p,\frac\pi6-p))$. Hence $K(p)<\pi$ with $p\in[0,\pi/6]$. This contradicts (R5).
  * **(eb3) and (ec2) fail.** Adding, $\pi>r(q)+r(-q)+2r(\eta)$. As in the previous item, with the roles of $p,q$ exchanged, $K(q)<\pi$, contradicting (R5).
* *(iv) $p<\eta<q$: then $E_B$ or $W_C$ holds.* Both are defined ($p,\eta<q\le\pi/6$). Suppose both fail. Then (wc3) fails, $A+B>r(p)+r(-\eta)$, and (eb2) or (eb3) fails.
  * **(eb3) fails**, $A+C>r(-q)+r(\eta)$. Adding to (wc3) and using (5.4): $2\pi>\big[r(p)+r(-p)\big]+2r(-q)+\big[r(\eta)+r(-\eta)\big]$. The right side is $\ge\big(\frac{2\pi}3-p\big)+\big(\frac{2\pi}3+2q\big)+\big(\frac{2\pi}3-\eta\big)$, by (R1) and (R2). So $p+\eta>2q$. This is impossible since $p<q$ and $\eta<q$.
  * **(eb2) fails**, $C>r(p)+r(\eta)$. Adding to (wc3): $\pi>2r(p)+r(\eta)+r(-\eta)$. By (5.5), $p<\frac\pi6-q<\frac\pi6-\eta$; also $p<\eta$. So $p<\min(\eta,\frac\pi6-\eta)$ and $r(p)\ge r(\min(\eta,\frac\pi6-\eta))$. Hence $K(\eta)<\pi$ with $\eta\in[0,\pi/6]$, contradicting (R5).
* *(v) $q<\eta<p$: then $E_C$ or $W_B$ holds.* This is (iv) under the mirror (S1) $(B,b)\leftrightarrow(C,c)$, which preserves the hypotheses of (N-III) and swaps $p\leftrightarrow q$.

The cases (N-I), (N-II) with its mirror, and (N-III) cover case (N). Hence Proposition 5 holds. $\square$

---

## 6. Conclusion and the matching upper bound

**Proof of the Theorem.** Given a non-degenerate triangle with vertices in $\mathbb B^2$, label it counter-clockwise and form the data of §1. By Lemma 1 these data are admissible. By Proposition 5 one of the six systems holds, and by Lemma 4 there is a good point on $\mathbb S^1$. $\square$

**Lower bound.** By §0, every 3-point set $P\subset\mathbb B^2$ has $\rho(P)\ge\frac12$: $\rho(P)\ge1$ if $P$ is collinear, and $\rho(P)\ge\frac12$ by the Theorem otherwise. Hence $\lambda_2(3)\ge\frac12$.

**Upper bound.** Let $P=\{e(0),e(2\pi/3),e(4\pi/3)\}$ be the inscribed equilateral triangle. The side opposite the vertex $e(2\pi i/3)$ joins the other two vertices; its midpoint is $-\frac12e(2\pi i/3)$, and it is perpendicular to $e(2\pi i/3)$. Writing $w_i=-e(2\pi i/3)$ for $i=0,1,2$, the side lines are
$$
L_i=\{y:\langle y,w_i\rangle=\tfrac12\},\qquad\text{so}\qquad\operatorname{dist}(y,L_i)=|\langle y,w_i\rangle-\tfrac12|.
$$
(Check: both endpoints $-e(2\pi i/3)\cdot\frac12\pm\frac{\sqrt3}2e(2\pi i/3+\pi/2)$ of the side satisfy $\langle\cdot,w_i\rangle=\frac12$.) Let $y\in\mathbb B^2$.

* Since $w_0+w_1+w_2=0$, we have $\sum_i\langle y,w_i\rangle=0$, so some $i$ has $\langle y,w_i\rangle\ge0$.
* Also $\langle y,w_i\rangle\le|y|\le1$.
* So $\langle y,w_i\rangle\in[0,1]$ and $\operatorname{dist}(y,L_i)\le\frac12$.

Hence $\min_i\operatorname{dist}(y,L_i)\le\frac12$ for every $y\in\mathbb B^2$, i.e. $\rho(P)\le\frac12$. With the lower bound, $\rho(P)=\frac12$ and
$$
\lambda_2(3)=\tfrac12,
$$
attained by the inscribed equilateral triangle. (For example, $y=0$ is at distance exactly $\frac12$ from all three lines.) $\blacksquare$

**Remark (equality cases, not used in the proof).** Floating-point exploration indicated three configurations where the circle bound $\frac12$ is attained:

* the inscribed equilateral triangle;
* the degenerate limit of three concurrent lines through $O$ at mutual angles $60^\circ$;
* the degenerate limit of three lines through a point of $\mathbb S^1$, one a diameter and the other two at $\pm30^\circ$ to it.

This is why the case analysis cannot be replaced by a single uniform choice of the good point.

---

## 7. Honest assessment: weakest steps

1. **(1.1) and the region conditions (Lemma 4).** The proof depends on the exact angular positions of $\pm n_a,\pm n_b,\pm n_c$ for a counter-clockwise triangle, and on reading off the six inequality systems from them. I derived $E_A$ and $W_A$ by hand. The other four were obtained by cyclic relabelling, and the table was cross-checked numerically (floating point, see below). A sign or label slip here would propagate everywhere. A referee should re-derive at least one of $E_B,W_B$ independently.
2. **Symmetry reductions (S1), (S2).** (S1) uses that the family of six systems is invariant under the transposition $(B,b)\leftrightarrow(C,c)$, a reflection. The check is by inspection of the table, which I did line by line, but it is easy to get wrong. (S2) is immediate from the table. Both are used to cut the number of cases. If either fails, cases (T$^-$), (N$^-$), (N-II mirror) and (N-III v) would need their own arguments.
3. **Case (N-III).** This is the most delicate part: it uses the exact chord bounds (R1)–(R3), the exact constant (R4), and the concavity minimisations (R5), (R6). Each inequality chain is written out, but the margins are small in places. For example, $H(\pi/12,\pi/12)\ge\pi$ holds with equality in the bound used, and it relies on $r(\pi/12)\ge5\pi/24$ exactly. (Strictness is still fine, because the assumptions give strict inequalities.)
4. **Concavity of $r$ (Lemma 2b).** This is proved by an explicit derivative computation. I consider it solid, but it underlies (R1), (R2), (R5) and (R6).
5. **Not referee-checked.** Following the project rule (CLAUDE.md, item 6), this proof has **not** yet been checked by the `referee` subagent. I could not invoke it from inside this subagent run. It should be refereed before being called correct.

**Numerical support (floating point only; not part of the proof).** The scripts in `chk/indep_*` include:

* `indep_verify_tree2.py`: on about $2\times10^5$ random triangles in $\mathbb B^2$, including vertices on $\mathbb S^1$ and tiny triangles near the boundary down to diameter $10^{-6}$, the decision tree of §5 always selected a region whose inequalities hold. The explicit point built from Lemma 3' had minimal distance $\ge0.5-10^{-15}$.
* `indep_verify_param2.py`: about $1.8\times10^6$ random *admissible parameter* data (a superset of the realisable data), with no failure of the tree. Every branch of the case analysis was exercised.
