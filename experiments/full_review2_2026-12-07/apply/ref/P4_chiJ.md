Context (Appendix A, proof of a blow-up lemma): a_1,...,a_d are pairwise coprime positive integers, M = a_1 ... a_d, so Z_M = prod_k Z_{a_k} (CRT). V_J is a d x d integer matrix with det V_J invertible mod M; u_j in Z^d are vectors.

Text to check:

\emph{The homomorphisms $\chi_J$.} By the Chinese remainder theorem, $\Z_M\cong\prod_k\Z_{a_k}$; let $g_j\in\Z_M$ satisfy
$g_j\equiv(u_j)_k\pmod{a_k}$ for every $k$, and for $J\in\mathcal J$ let $\chi_J:\Z^d\to\Z_M$, $\chi_J(z)=\sum_sz_sg_{j_s}$,
whose $k$-th component is $(V_Jz)_k\bmod a_k$. As $\det V_J$ is invertible mod $M$, for any $y\in\Z^d$ the vector
$z\equiv(\det V_J)^{-1}\adj(V_J)\,y\pmod M$, with $(\det V_J)^{-1}$ an inverse mod $M$, has $V_Jz\equiv y\pmod M$. Taking
$y=(w,\dots,w)$ for an integer $w$ gives $\chi_J(z)\equiv w\pmod{a_k}$ for every $k$, so $\chi_J(z)=w$ in $\Z_M$, and $\chi_J$ is onto.

Here (u_j)_k is the k-th coordinate of u_j, J=(j_1,...,j_d), and V_J is the matrix whose s-th column is u_{j_s} (so (V_J z)_k = sum_s z_s (u_{j_s})_k).

Task: check the statement and proof (or the claims) line by line. Report CORRECT, or each gap with a concrete fix.
Use only this packet; do not search the web. Label any computation as exact or floating point. At most 300 words.