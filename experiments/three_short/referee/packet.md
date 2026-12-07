# Referee packet: Proposition (Three points) and its proof

Notation: B^2 is the closed unit disc. For a finite point set P in B^2, rho(P) is the largest distance from a point of
B^2 to the nearest line through two points of P; lambda_2(3) is the infimum of rho(P) over 3-point sets P in B^2.

The final part of the proof, from "Write such a block as" to "which proves the claim", is new. Check it with
particular care: the "large arc" case, the normalisation, the common paragraph before "The four pieces", and each
piece. Check also that the pieces, together with the large-arc case, cover the whole simplex T. The earlier parts
have been refereed before, but report any error you find in them.

\begin{proposition}[Three points]\label{prop:three}
Every triangle with vertices in $\ball^2$ has a point of the unit circle at distance at least $\frac12$ from all three
of its side lines; one such point is the midpoint of one of the arcs into which the endpoints of the chords
$L\cap\ball^2$, $L$ a side line, cut the circle. Hence $\rho(P)\ge\frac12$ for every set $P$ of three points of
$\ball^2$, and $\lambda_2(3)=\frac12$, attained by the inscribed equilateral triangle.
\end{proposition}

\begin{proof}
First let the vertices be non-collinear. Write $\varsigma(u)=\sin(\pi u)$. We use two facts about points $X,Y,Z$ of the
unit circle with $Y\ne Z$. If either arc from $X$ to $Y$ has angle $2\pi u$, then $|XY|=2\varsigma(u)$. And
$\dist(X,YZ)=\frac12|XY|\,|XZ|$ (the \emph{chord identity}): if $X\notin\{Y,Z\}$, the triangle $XYZ$ has circumradius $1$, so $|XY|=2\sin\angle
XZY$ by the law of sines, and $\dist(X,YZ)=|XZ|\sin\angle XZY$; if $X\in\{Y,Z\}$, both sides are $0$.

\emph{Six arcs.} Each side line contains two vertices, so it meets $\ball^2$ in a chord with two distinct endpoints on the circle, and any two of
the three chords meet, at a common vertex. If chords $[A,A']$ and $[C,C']$ meet, then $C$ and $C'$ do not both lie in
one open arc of the circle minus $\{A,A'\}$, as the two open arcs lie on opposite sides of the line $AA'$. So, for one
chord $[A,A']$, each other chord has an endpoint on each of the closed counter-clockwise arcs from $A$ to $A'$ and from
$A'$ to $A$; call them $D,D'$ and $E,E'$ (they may equal $A$ or $A'$, which lie on both closed arcs; such an endpoint is taken on
the arc that does not contain the other endpoint of its chord, which is not $A$ or $A'$, as distinct side lines share at most one point), where $D$ does not come after $E$ on the first arc, and, if $D=E$, $D'$ does not
come after $E'$ on the second. If $D\ne E$, then $D'$ does not come after $E'$ either, as otherwise $E$ and $E'$ both
lie in the open counter-clockwise arc from $D$ to $D'$ and the two chords would not meet. So $(P_0,\dots,P_5)=(A,D,E,A',D',E')$, indices mod~$6$, lie
on the circle in weak counter-clockwise order (positions never decrease along the loop from $A$ through the first arc to $A'$ and through the second back to $A$), and the chords are $[P_k,P_{k+3}]$ (Figure~\ref{fig:sixarc}). Let
$2\pi t_k\ge0$ be the angle of the arc from $P_k$ to $P_{k+1}$ in this order ($0$ if $P_k=P_{k+1}$). Then $t=(t_0,\dots,t_5)$ lies in the
simplex $\mathcal T=\{t\in\R^6:t\ge0,\ t_0+\dots+t_5=1\}$.

[Figure omitted: six arcs; chords [P_k,P_{k+3}], k=0,1,2; arc from P_k to P_{k+1} has angle 2 pi t_k.]

Let $M_k$ be the midpoint of the arc from $P_k$ to $P_{k+1}$. The arcs from $M_k$ to $P_k$ and to $P_{k+1}$ have
angle $2\pi\cdot\frac{t_k}2$; going counter-clockwise, those to $P_{k+2}$ and $P_{k+3}$ have angles $2\pi$ times
$\frac{t_k}2+t_{k+1}$ and $\frac{t_k}2+t_{k+1}+t_{k+2}$; going clockwise, those to $P_{k-1}$ and $P_{k-2}$ have angles
$2\pi$ times $\frac{t_k}2+t_{k-1}$ and $\frac{t_k}2+t_{k-1}+t_{k-2}$. So, by the two facts, the distances from $M_k$ to
the lines $P_kP_{k+3}$, $P_{k+1}P_{k-2}$ and $P_{k+2}P_{k-1}$ are $2F^1_k(t)$, $2F^2_k(t)$ and $2F^3_k(t)$, where
\[
  F^1_k=\varsigma\big(\tfrac{t_k}2\big)\,\varsigma\big(\tfrac{t_k}2+t_{k+1}+t_{k+2}\big),\quad
  F^2_k=\varsigma\big(\tfrac{t_k}2\big)\,\varsigma\big(\tfrac{t_k}2+t_{k-1}+t_{k-2}\big),\quad
  F^3_k=\varsigma\big(\tfrac{t_k}2+t_{k-1}\big)\,\varsigma\big(\tfrac{t_k}2+t_{k+1}\big).
\]
It therefore suffices to show that every $t\in\mathcal T$ lies in one of the sets
\[
  \mathcal G_k=\{t\in\mathcal T:F^1_k(t),F^2_k(t),F^3_k(t)\ge\tfrac14\}.
\]
(Then $t_k>0$, as $F^1_k(t)>0$, so $M_k$ is the midpoint
of an arc of positive length.)

\emph{Sine products.} If $c\le\frac s2$, $s\le1$ and
\begin{equation}\label{eq:sixarc-star}
  12c\ge1,\qquad 2c+2s\ge1,\qquad 6c+s\ge1,\qquad 3s\le12c+1,
\end{equation}
then $\varsigma(c)\varsigma(s-c)\ge\frac14$. Indeed, these conditions define the convex polygon in the $(c,s)$-plane
with vertices
\[
  (\tfrac16,\tfrac13),\quad(\tfrac1{10},\tfrac25),\quad(\tfrac1{12},\tfrac12),\quad(\tfrac1{12},\tfrac23),
  \quad(\tfrac16,1),\quad(\tfrac12,1),
\]
on which $0<c\le s-c<1$. At the last vertex $\varsigma(c)\varsigma(s-c)=1$. At the others, as $\varsigma(u)=\varsigma(1-u)$, the
pairs $\{c,s-c\}$ reduce to $\{\frac16,\frac16\}$, $\{\frac1{10},\frac3{10}\}$ and $\{\frac1{12},\frac5{12}\}$, and
$\sin\frac\pi6=\frac12$, $\sin\frac\pi{10}\sin\frac{3\pi}{10}=\frac{\sqrt5-1}4\cdot\frac{\sqrt5+1}4$ and
$\sin\frac\pi{12}\sin\frac{5\pi}{12}=\frac12\sin\frac\pi6$, so $\varsigma(c)\varsigma(s-c)=\frac14$. As $\log\varsigma$ is
concave on $(0,1)$ (its second derivative is $-\pi^2/\sin^2(\pi u)$), $\log\varsigma(c)+\log\varsigma(s-c)$ is a concave
function of $(c,s)$ on the polygon, so it is at least $\log\frac14$ there.

\emph{A linear condition.} Let $w_i=t_i+t_{i+1}+t_{i+2}$ (a \emph{block}). The two arguments of $F^1_k$, $F^2_k$ and $F^3_k$ have
sums $w_k$, $w_{k-2}$ and $w_{k-1}$, the three blocks containing $t_k$, and both arguments are at least
$\frac{t_k}2$. As \eqref{eq:sixarc-star} persists when $c$ increases, the above, applied with $c$ the smaller argument
and $s$ the block (which satisfy $c\le\frac s2$ and $s\le1$), shows: $t\in \mathcal G_k$ if $\tau=t_k$ satisfies
\begin{equation}\label{eq:sixarc-G}
  6\tau\ge1\quad\text{and}\quad 3w\le6\tau+1,\quad \tau+2w\ge1,\quad 3\tau+w\ge1\qquad
  \text{for }w=w_{k-2},w_{k-1},w_k.
\end{equation}
Write such a block as $w=\tau+u$, and let $v=1-w$ be the sum of the three $t_i$ outside it. Then the last two
conditions say $v\le2\tau+u$ and $v\le3\tau$, that is, $v\le2\tau+\min(\tau,u)$. Given $6\tau\ge1$, they hold if
$w\ge\frac12$, as then $v\le\frac12\le3\tau$ and $v\le\frac12\le w=\tau+u\le2\tau+u$.

\emph{A large arc.} Suppose first that $\tau=\max_it_i\ge\frac13$, and choose $k$ with $t_k=\tau$. Then $6\tau\ge2$,
every block satisfies $3w\le3\le6\tau+1$, and each of the three blocks containing $t_k$ satisfies $w\ge\tau\ge\frac13$,
so $v=1-w\le\frac23\le2\tau\le2\tau+\min(\tau,u)$. So $t\in\mathcal G_k$ by~\eqref{eq:sixarc-G}. From now on
$t_i<\frac13$ for all $i$.

\emph{Normalisation.} Shifting and reversing the indices of $t$ permutes the sets $\mathcal G_k$ (it permutes the
$F^j_k$; the reversal $t_i\mapsto t_{2-i}$ sends $\mathcal G_k$ to $\mathcal G_{2-k}$). So we may assume $w_0\ge w_i$ for all $i$, and, applying $(t_i)\mapsto(t_{2-i})$, which maps $w_i$ to $w_{-i}$ and
exchanges $t_0$ and $t_2$, also $t_0\ge t_2$. Write $(t_0,\dots,t_5)=(p,q,r,x,y,z)$ and $h=3p+2(y+z)-1$. The
normalised $t$ form the union of the four pieces
\[
  \text{I: }q\ge p;\qquad\text{II: }p\ge q,\ h\ge0;\qquad\text{III: }p\ge q\ge r,\ h\le0;\qquad
  \text{IV: }p\ge r\ge q,\ h\le0
\]
(each also defined by $t\in\mathcal T$, $w_0\ge w_1,\dots,w_5$, $p\ge r$ and $t_i<\frac13$), and we show that I and III lie in $\mathcal G_1$, II
in $\mathcal G_0$ and IV in $\mathcal G_2$. In this notation the conditions $w_0\ge w_i$ read $p\ge x$, $p+q\ge x+y$,
$p+q+r\ge\frac12\ge x+y+z$, $q+r\ge y+z$ and $r\ge z$.

In I and II let $\tau=\max(p,q,r)$ ($\tau=q$ in I, $\tau=p$ in II). Then $3\tau\ge w_0\ge\frac12$, so $6\tau\ge1$, and
every block satisfies $3w\le3w_0\le9\tau<6\tau+1$. In III and IV let $\tau=\max(q,r)$ ($\tau=q$ in III, $\tau=r$ in
IV). Here $h\le0$, which reads $q+r+x\ge2p+y+z$. Hence $1-w_1=p+y+z\le w_1-p$, so $w_1\ge\frac12$; and, as $x\le p$,
$q+r\ge p+y+z\ge x+y+z$. So $1-p=(q+r)+(x+y+z)\le2(q+r)\le4\tau$, and $p<\frac13$ gives $6\tau>1$; and every block
satisfies $3w\le3w_0\le3p+6\tau<6\tau+1$. In each piece $\tau=t_k$ with $k$ as stated, and $w_0$ (in III and IV also
$w_1$) is a block containing $t_k$ with $w\ge\frac12$. So it remains to check $v\le2\tau+\min(\tau,u)$ for the other
blocks containing $t_k$.

\emph{The four pieces.}
\begin{itemize}
\item I ($k=1$, $\tau=q\ge p\ge r$): for $w_1=q+(r+x)$, $v=p+y+z\le q+(q+r)$ and $r\le\min(q,r+x)$; for
$w_5=q+(z+p)$, $v=r+x+y\le p+(p+q)\le2q+p$ and $p\le\min(q,z+p)$.
\item II ($k=0$, $\tau=p$): for $w_4=p+(y+z)$, $v=q+r+x\le3p$, and $v\le2p+y+z$ is $h\ge0$; for $w_5=p+(z+q)$,
$v=r+x+y\le p+(p+q)$ and $q\le\min(p,z+q)$.
\item III ($k=1$, $\tau=q\ge r$): the remaining block is $w_5=q+(z+p)$, where $z+p\ge q$ and
$v=r+x+y\le r+(q+r)\le3q$ (as $x+y\le x+y+z\le q+r$).
\item IV ($k=2$, $\tau=r\ge q$): the remaining block is $w_2=r+(x+y)$, and $v=p+q+z$. From $q+r\ge p+y+z$ we get
$v\le2q+r-y\le3r$, and from $q+r+x\ge2p+y+z$ we get $v\le2q+r+x-p-y\le2r+x+y$, as $2q\le p+r$.
\end{itemize}
So I and III lie in $\mathcal G_1$, II in $\mathcal G_0$ and IV in $\mathcal G_2$, which proves the claim.

Finally, for non-collinear points the spanned lines are the side lines, so $\rho\ge\frac12$; three collinear points
span one line $L$, and the midpoint of the larger arc cut off by $L\cap\ball^2$ is at distance $1+\dist(0,L)\ge1$ from it. Hence $\lambda_2(3)\ge\frac12$. For the
inscribed equilateral triangle with vertices $a_1,a_2,a_3$ the side lines are $\{\ip x{a_i}=-\frac12\}$; for
$x\in\ball^2$ some $\ip x{a_i}$ lies in $[-1,0]$, as $\sum_i\ip x{a_i}=0$ and $|\ip x{a_i}|\le1$, so
$|\ip x{a_i}+\frac12|\le\frac12$ and $\rho\le\frac12$.
\end{proof}
