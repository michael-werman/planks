# Third full referee review of Paper I (commit b9464b3), merged

Referees: R1 constructions, R2 additive bases, R3 lower bounds, R4 simplices + near-pencil window,
R5 tetrahedron + certificate code, R6 flats, R7 abstract/intro/open problems, R8 whole-paper consistency.

Verdict: every labelled result correct; no FATAL issue. One overstatement (A1), introduced by the last round's fix.

## A. Inaccuracies and gaps (fix)
- A1 (R7.1, R8.1, R7.2, R8.17) Abstract + paragraph after the Barrier Theorem: "eta depending only on d and the margin"
  is shown for the asymptotic bound only for large n. Fix: state the margin scale (rho <= sin(pi/(2(d+1))) - m,
  resp. n^d rho <= (pi/2)d! - m), use (a) for bounded n together with the new inequality
  n^d sin(pi/(2 binom(n,d))) >= (pi/2) d! for n > d (one-line proof: sin x >= x - x^3/6, binom(n,d) >= n,
  n^d/(n)_d >= n/(n-1)), and say "c n^{d/2} of them for n >= N_0(d,m)". Abstract: "from the centre". New proof -> referee.
- A2 (R3.1, R3.2) Barrier proof (a) uses fixed n, K and delta_i -> 0 without restating them; (b) needs delta < 1.
  Fix: "Recall: n is fixed, K = binom(n,d), and every spanned hyperplane of P_i passes within delta_i of the centre,
  delta_i -> 0" and "Recall the three hypotheses (for a fixed delta in [0,1))". (R8.12 wanted the (b) recap
  deleted; the statement is in Section 1, far away, so we keep it.)
- A3 (R7.5) op:dim: "true for near-central configurations ... in particular for the clusters as s -> 0": at fixed n
  this is (a) plus the inequality of A1; say so.
- A4 (R7.7) Contributions: "though only for N = p_d(n) and large d" reads as every n; Prop B-random gives it for
  some n. Fix: "only for some n and large d".
- A5 (R7.6) op:stability(ii) "this is the most that lemma can give for any configuration": add "(for d = 2)".
- A6 (R5.C1) Section tetra: "Lemma caps asks for linear inequalities between the planes" -- (eq:caps-G) has a norm.
  Fix: "inequalities between the normals and offsets of the planes, not for a point".
- A7 (R5.C5) App C: the code stops splitting when all sides are below 2^-30. Fix: "A box all of whose sides are below
  2^-30 is not split ... (in fact no box with all sides below 2^-5 was split)".
- A8 (R5.C2) App C normalisation: "fix the signs of u_2, u_3, u_4" -> "of (u_2,m_2), (u_3,m_3), (u_4,m_4)".
- A9 (R4.2) lem:caps proof: "the K distinct hyperplanes" (distinctness not assumed, not needed) ->
  "H_iota(k), ..., H_iota(k+K-1), which are H_1, ..., H_K, each once".
- A10 (R1.C2) cor:simplex: affine independence holds for every s in (0, 1/sqrt2] (P_s is an invertible linear image
  of P_{1/sqrt2}); replace "for all small s".

## B. References and reproducibility
- B1 (R8.2) Section 1.3 describes the content of GS85, CHLL (seeds ~ parity-check matrices), HHO (packing counterpart),
  Mrose, Kohonen (additive 2-bases of Z). Verify against the sources, or mark "TODO verify ref" in a comment.
- B2 (R5.C6) Theorem tetra: the link points to tree/main; the logs record the scripts as uncommitted at run time
  (current sha256 match the logs). Pin the link to the commit that contains these files, or quote the sha256.
- No action (already checked in earlier rounds): Janson's Delta over unordered pairs (R2.1, review 2);
  GKP Def 1.14 / Cor 1.15 full angular width (R3.4, review 1, arXiv v5); BL/AKP constants (R6.7, review 1);
  Haanpaa p_2(12) = 56 (R2.6, review 1).

## C. Clarity, notation, redundancy, English
- C1 Section 2 (R1.C1, C3-C6, R8.11, R8.18): G = pi when all sums agree mod pi; reindex F = {k_0..k_{d-1}};
  min over F in I with common j and splitting; "the (t_i,0) are the projections"; state the reverse triangle step;
  the identity i - x_k given once; "are distinct too;".
- C2 Section 3 (R2.3, R2.5): "positive integers n_0, N"; Prop B-blowup(a) "n <= N <= binom(n,d)".
- C3 Section 4 (R8.15, R8.19, R8.20): drop the repeated outline at the start of 4.2; "From now on, up to the end of
  Section alld, fix v"; "confirmed exactly by".
- C4 Section 5 (R4.1, R4.3, R7.4, R8.6, R8.13, R8.14): rem:boundary x = b + r(...); root t^* in lem:W(b);
  "K = d+1 (= binom(d+1,d))"; name the chord identity in the proof of Prop 5.1; "(proof in Appendix tetra)";
  keep "termination not used" only in App C; shorten the third "pencil attains s".
- C5 Section 6 (R6.3-6.6, R7.3, R8.3-8.5, R8.21, R8.10): sigma_d >= (d+1)^{1-d} > 0 written out; define theta_M at
  first use; "as x in E^perp"; rem:ellipsoid Phi(y) = x_0 + Ay, H = {<u,x> = tau}; "Theorem flats(c) is much
  stronger than Theorem flats(b)"; "compact set with nonempty interior"; R_{d-1}(Omega) "(Section flats)" in the
  Status paragraph; shorten the proof of thm:flats(c) by reference to the Construction Theorem proof (-> referee).
- C6 App C (R5.C3, C4): INF explicit chain; WIT one-line reason; Q (box) vs Q^3.
- C7 Notation (R8.7): theta = (n-d)/(n(d-1)) in Section 4 -> theta_{n,d}; varsigma in Lemma A.1 -> T_k^-.
- C8 (R8.22) Move the j-flat definition to the Notation paragraph.

## D. Optional / not recommended
- D1 (R8.8) macros.tex: unused thmA/thmB and a stale header comment (rule: macros.tex is not edited).
- D2 (R8.9) LaTeX comments mention the long version and checks; strip at submission (not the TODO by the AI note).
- D3 (R8.16) Barrier (a) has two proofs; could shorten the alternative.
- D4 (R2.2) lem:B-random "d >= 3" is unused by the proof (restored deliberately in review 2).
- D5 (R4.1, R8.7) further renames: s (cluster scale / block sum / sin(pi/2K)), eta, M, Q, tau, t_k.
- D6 (R1.C7, R2.4, R4.4) one-line remarks: cor:simplex = n = d+1 case of the Construction Theorem; explicit d
  threshold in Prop B-random; M >= 0.

## Dismissed
- R6.1 theorem environment undefined: it is defined in the preamble of main_short.tex.
- R1.L1, R2, R5, R6 packet limits (Construction Theorem statement, p_d(n) definition, labelling, Main Theorem (c)):
  R7 checked the statements in the introduction and found them consistent.
