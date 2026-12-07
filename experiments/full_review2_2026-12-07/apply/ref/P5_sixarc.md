Context: a triangle with vertices in the closed unit disc (non-collinear). Its three side lines meet the disc in chords with two distinct endpoints on the unit circle; any two of the chords meet (at a common vertex).

Text to check (proof of Proposition three, step 'Six arcs'):

\emph{Six arcs.} Each side line contains two vertices, so it meets $\ball^2$ in a chord with two distinct endpoints on the circle, and any two of
the three chords meet, at a common vertex. If chords $[A,A']$ and $[C,C']$ meet, then $C$ and $C'$ do not both lie in
one open arc of the circle minus $\{A,A'\}$, as the two open arcs lie on opposite sides of the line $AA'$. So, for one
chord $[A,A']$, each other chord has an endpoint on each of the closed counter-clockwise arcs from $A$ to $A'$ and from
$A'$ to $A$; call them $D,D'$ and $E,E'$ (they may equal $A$ or $A'$, which lie on both closed arcs; such an endpoint is taken on
the arc that does not contain the other endpoint of its chord), where $D$ does not come after $E$ on the first arc, and, if $D=E$, $D'$ does not
come after $E'$ on the second. If $D\ne E$, then $D'$ does not come after $E'$ either, as otherwise $E$ and $E'$ both
lie in the open counter-clockwise arc from $D$ to $D'$ and the two chords would not meet. So $(P_0,\dots,P_5)=(A,D,E,A',D',E')$, indices mod~$6$, lie
on the circle in weak counter-clockwise order, and the chords are $[P_k,P_{k+3}]$ (Figure~\ref{fig:sixarc}). Let
$2\pi t_k\ge0$ be the angle of the arc from $P_k$ to $P_{k+1}$ in this order ($0$ if $P_k=P_{k+1}$). Then $t=(t_0,\dots,t_5)$ lies in the
simplex $\mathcal T=...

Check in particular the rule for endpoints equal to A or A' ('such an endpoint is taken on the arc that does not contain the other endpoint of its chord'): is it well defined (can the other endpoint also be A or A'?), and does the ordering argument then give six points in weak counter-clockwise order with the chords [P_k,P_{k+3}]?

Task: check the statement and proof (or the claims) line by line. Report CORRECT, or each gap with a concrete fix.
Use only this packet; do not search the web. Label any computation as exact or floating point. At most 300 words.