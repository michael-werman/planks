# Referee report: P6 (Section 1.2 excerpt, Section 2, Prop. B-blowup, Lemma B-random, Appendices A and B)

Source: `rd/referee/P6_sec2_appAB.txt`, macros `rd/referee/macros.tex`. Line numbers below are from the excerpt file.
Check scripts: `/tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/p6chk/{geo,rho,lem21,appA,appB,pd}.py`
(run with `python3 -I -B`). Checks marked FP use floating point; checks marked EXACT use Python ints/Fractions.

## 1. Verdict

**ACCEPT WITH (cosmetic) FIXES.** I found no mathematical error and no real gap. Every proof step checks out, and so
does every numerical constant. Section 1.2 agrees with Lemma 2.2(b) and Lemma 2.1(iv) on the trace direction
-Σθ_k mod π and on the largest gap. Section 1.2 does not state the normal direction π/2-Σθ_k (see m5). Only cosmetic
and housekeeping items remain.

## 2. Per-item verdicts

| Item | Verdict | Notes |
|---|---|---|
| Notation and Section 1.2 text, Figs 1 and 3 captions (l.1-78) | CORRECT | see 3.1 and minor items m1, m5 |
| Lemma 2.1 (lem:B-lemma2-flats) statement (i)-(iv) | CORRECT | m3 (wording "so w_F≠0") |
| Proof of 2.1, preamble (choice of c) | CORRECT | |
| Proof of 2.1(i) | CORRECT | |
| Proof of 2.1(ii) (vector difference / triangle inequality) | CORRECT | identity and bound verified, see 3.2 |
| Proof of 2.1(iii) | CORRECT | |
| Proof of 2.1(iv) | CORRECT | including the case where all directions agree (G=π) |
| Section 2.2 lead-in, eq. (pf), d=2 chord-rule remark | CORRECT | |
| Lemma 2.2 (lem:B-moment) (a) | CORRECT | |
| Lemma 2.2 (b) (trace R w_F, normal π/2-Σθ in E_0^⊥) | CORRECT | m4 (one-line justification of "normal lies in E_0^⊥") |
| Lemma 2.2 (c) | CORRECT | |
| Proof of the Construction Theorem | CORRECT | m1 (thmK environment) |
| Remark before Cor. 2.3 (p_d(d+1)=d+1) | CORRECT | |
| Corollary 2.3 (cor:simplex) and proof (reordered independence argument) | CORRECT | |
| Prop. B-blowup statement (a)-(c) | not refereed beyond consistency (proofs of (a), (c) not in the excerpt) | |
| Lemma A.1 (lem:box-cosets) and proof | CORRECT | |
| Proof of Prop. B-blowup(b) (Appendix A), including the new surjectivity argument | CORRECT | |
| Lemma B-random statement | CORRECT | m6 (d≥3 is never used) |
| Appendix B proof (Suen taken as stated) | CORRECT | |

## 3. What I checked and how

### 3.1 Section 1.2 compared with Section 2 (the specific request)
- **Trace.** A hyperplane containing E meets the plane E^⊥ in a line, since dim (H∩E^⊥) = (d-1)-(d-2) = 1. In Lemma 2.2(b),
  L_{w_F} ∩ ({0}×C) = {0}×R w_F, so the trace direction is arg w_F = -Σ_{k∈F}θ_k mod π, by (pf) and
  ∏ sinθ_k > 0. This is exactly 1.2, l.27-28: "trace has direction -Σ_{k∈F}θ_k mod π". MATCH.
- **Normal.** L_{w_F} ⊇ R^{d-2}×{0}, so its unit normal lies in E_0^⊥ and is w_F rotated by π/2: direction π/2-Σθ_k mod π.
  FP check (`geo.py`): I computed the true normal of M^F_s at s=1e-7 for d=2,3,4 with random θ. Its E_0^⊥ angle equals
  (π/2-Σθ) mod π to within 1e-13, and its E_0 component is ≤ 6e-7. 1.2 never states the normal direction, so nothing
  there contradicts it.
- **Largest gap.** 1.2, l.22-24 says: largest gap of the traces is G, so the covering radius is close to sin(G/2).
  Lemma 2.1(iv) gives φ_* = G/2 for the directions of the w_F, which are the trace directions. Lemma 2.1(iii) with
  Ω = B^d gives the limit sin φ_*. MATCH. Lemma 2.2(c): negation is an isometry of R/πZ, so the directions -Σθ have the
  same largest gap as the sums Σθ. MATCH with l.28-29 ("change of sign ... leaves the gaps unchanged"). A common shift α
  rotates every d-sum by dα, which also preserves gaps.
- **Chord rule.** (e^{iα}-e^{iβ}) = 2i sin((α-β)/2) e^{i(α+β)/2}, so the chord direction is (α+β)/2+π/2. FP check:
  agreement. The identity a_k = sinθ_k e^{-iθ_k} = -i/2 + ½e^{i(π/2-2θ_k)} checks by hand. So the chord direction is
  (π-θ_k-θ_l) ≡ -(θ_k+θ_l), consistent with (pf) for d=2.
- **Fig. 3 caption.** The pair sums of {0,1,2,4} mod 6 are {1,2,4,3,5,0} = Z_6. The chord direction π(b+b')/6+π/2
  corresponds to Σθ+π/2 with θ=πb/6, which is -Σθ up to a sign and a common shift (π/4 each, d=2), as stated.
  sin(π/12) follows from G=π/6.
- **Fig. 1 caption.** For θ_k=(k-½)π/4, the sum of all four is θ̄=2π, so the triple sums are ≡ -θ_l and the trace
  directions are θ_l = π/8, 3π/8, 5π/8, 7π/8. These are equally spaced at π/4, giving distance sin(π/8). The η=¼
  condition holds: max η²x_k² = 0.364 < ½. s=0.3 ≤ 1/√2.
- **Remaining l.55-74 claims.** Brute force (`pd.py`, EXACT) gives p_2(4)=6, p_2(5)=9, p_3(4)=4. sin(π/18)=0.17365 > 0.1705.
  The bound d!·p_d(n)/n^d ≤ d!·C(n,d)/n^d ≤ 1 holds.

### 3.2 Lemma 2.1
- **Statement and dimensions.** (j-1)+m = d. Λ has dimension j and maps onto R^{j-1}, so the kernel is a line. The case
  j=1 (R^0, T=0, C=0) goes through.
- **(i).** Decomposition β = T(u)+κc. Σβ_i y_i = (u, sC(u)+sκw). B_s is injective because w≠0. Affinely independent
  because the direction space has dimension j. All correct.
- **(ii).** I re-derived the vector identity
  (I-Π_s)(x-y_0) - (I-Π_0)(x-p) = (Π_0-Π_s)(x-y_0) + (I-Π_0)(p-y_0). Correct.
  Reverse triangle inequality: ||A|-|B|| ≤ |A-B|. Also |x-y_0| ≤ r+|t_0|+s|a_0|, |p-y_0| = s|a_0|, and ‖I-Π_0‖ ≤ 1.
  Π_s → Π_0 because B_s → B_0 (‖B_s-B_0‖ = s‖C‖) with B_0 injective. FP check (`lem21.py`): (d,j) ∈ {(4,2),(5,1),(3,2),
  (5,4),(2,1)}, s ∈ {0.3, 0.03, 0.003}, 2000 random x with |x| ≤ 2. The bound held every time and is fairly tight
  (e.g. 0.00349 against 0.00358).
- **(iii).** The max-min map is 1-Lipschitz in sup norm. dist(x, R^{j-1}×Rw) = dist(z_2, Rw) = |z_2| sin∠(z_2, Rw).
  sin is increasing on [0,π/2]. The maximum exists by continuity of arccos(|⟨v,w⟩|/|w|). Attainment at (0,v) ∈ B^d.
  All correct.
- **(iv).** ∠(v, Rw) is the R/πZ distance between the directions. The max-min distance to a finite set is G/2, which
  covers the G=π case. FP check: grid maximum against G/2 for 3 random 5-direction sets, agreement within 1e-5
  (grid resolution).

### 3.3 Lemma 2.2, Construction Theorem, Corollary 2.3
- **(pf) and the dependencies.** FP check (`geo.py`): for d=2..5 and all d-subsets of d+3 random θ, (pf) holds and
  Σc_k x_k^e = 0 for e ≤ d-2, to within 5e-15. The O(|z|^{-d}) argument kills the coefficients z^{-1}..z^{-(d-1)},
  i.e. e=0..d-2. Correct. The Vandermonde (d-1)×d matrix has rank d-1, so the base points affinely span R^{d-2}.
- **(a).** Ball containment |y_k|² < ½ + s²sin²θ_k ≤ 1. Distinctness via injectivity of cot and of z ↦ 1/(i-z).
- **(c).** H_{P_s} = {M^F_s}, since every d-subset is independent. Lemma 2.1(iii),(iv) apply with s-independent data.
  FP check (`rho.py`, boundary/near-boundary sampling, d=2): random θ gives ρ(P_s) = 0.3958, 0.3911, 0.3891 at
  s = 0.3, 0.05, 0.005, against sin(G/2) = 0.3894. The basis {0,1,2,4}, N=6 gives 0.384, 0.262, 0.2589 against
  sin(π/12) = 0.2588. Consistent with convergence.
- **Construction Theorem.** θ_0 + π(N-1)/N < π. The sums mod π depend only on Σb mod N, and all N residues occur, so
  G = π/N. Correct.
- **Corollary 2.3.** The d+1 values θ̄-θ_l span dπ/(d+1) < π, so all gaps equal π/(d+1). δ(s) → 0 by 2.1(ii) at x=0.
  The scaling map (u,v) ↦ (u,(s'/s)v) is linear, invertible, and sends y_k(s) ↦ y_k(s'). If d+1 points lie in H_0 with
  every d-subset independent, then H_P = {H_0} and ρ = 1+dist(0,H_0) ≥ 1, which contradicts ρ(P_s) → sin(π/(2(d+1))) < 1.
  The reordered argument is valid and not circular: (c) does not use independence of all d+1 points.

### 3.4 Appendix A
- **Lemma A.1.** z_k ∈ [T_k^-, T_k^- + T_k]. The positive-entry sum is T_k + T_k^-. The box b+B_T meets every coset, and
  translation gives χ(B_T) = Z_M. Randomized EXACT test (`appB.py`, M ∈ {37, 30, 91}): no failures.
- **Prop. (b) proof.** I checked by hand the coprimality argument, the CRT description of χ_J, surjectivity via
  V_J^{-1} mod M (valid since gcd(D_J, M) = 1), integrality of Θ_J (W_0 V_J^{-1} = (W_0/det V_J)·adj V_J),
  det Θ_J = M, T ≤ ν+C_0, the lift, the choice of the largest ν with ν > n/n_0-C_0-W_0, the two cases n ≤ N_0M and
  n > N_0M, and the final threshold (C_0+W_0 ≥ 2 gives n ≥ 2n_0 ≥ 2d ≥ d+1).
  EXACT end-to-end test (`appA.py`):
  - d=2, seed {0,1,2} ⊂ Z_3, ν ∈ {7,13}: W_0=6, C_0=31, M ∈ {91, 247}.
  - d=3, seed {0,1,2,3} ⊂ Z_4, ν=13: W_0=12, C_0=145, M=12025.
  - In all three runs: a_k pairwise coprime; every Θ_J integral with det = M; T ≤ ν+C_0; X_{j_1}+…+X_{j_d} = Z_M for
    every J; and the d-fold distinct sums of S cover Z_{N_0}×Z_M.

### 3.5 Appendix B (Suen's inequality as stated)
- P(A_J ∩ A_J') = 1/N² by conditioning. The dependency-graph property holds via disjoint unions.
- n_0 ≥ 2d follows from 4 log 2 · d² ≥ d+1.
- Neighbour count and Bernoulli bound: EXACT for d=2..8 and n_0 = 2d..2d+299, no violations of
  C(n_0,d)-C(n_0-d,d)-1 ≤ C(n_0,d)d²/(n_0-d+1) or of the two intermediate inequalities.
- δ̄ ≤ δ and Δ̄ ≤ δμ/2 (unordered edges, factor ½ correct).
- Constants: e^{1/2} = 1.64872 < 1.65. FP: min over δ ∈ (0,¼] of (1+2δ)(1-(δ/2)e^{2δ}) is 1.00015 ≥ 1. The algebraic
  form 1+1.175δ-1.65δ² ≥ 1 holds for δ ≤ 0.712.
- Final step: union bound ≤ ½, and C(n_0,2)/N < n_0²/(2N) ≤ ½ strictly, so the good event has positive probability.
- Non-vacuity: d=3, δ=¼, n_0=3000, N=⌊C(3000,3)/40⌋ satisfies (H1)-(H3).

## 4. Minor issues

- **m1 (COSMETIC/compile), l.62.** `\begin{thmK}` is not defined in `macros.tex`, which defines only lemma, thmA, thmB,
  proposition, corollary, definition, remark. The proof is headed "Proof of the Construction Theorem". Fix: add
  `\newtheorem*{thmK}{Construction Theorem}` to macros.tex, unless main_short.tex already defines it.
- **m2 (COSMETIC/housekeeping), l.76-78.** An author TODO comment ("decide where they go, and whether to tell the
  editor") is still in the source. It does not render, but it should come out before submission or sharing of the
  .tex.
- **m3 (COSMETIC), l.101.** "(so w_F := Σc^F_i a^F_i ≠ 0)": w_F≠0 is part of "data as above", not a consequence of
  s-independence. Fix: "(in particular w_F := … ≠ 0)".
- **m4 (COSMETIC), l.210.** "the normal direction is that of R w_F rotated by π/2". Add "since L_{w_F} ⊇ E_0, its
  normal lies in E_0^⊥" so that the phrase "normal direction in E_0^⊥" in (b) is justified explicitly.
- **m5 (COSMETIC), Section 1.2.** 1.2 describes only the trace direction (-Σθ). The normal direction π/2-Σθ appears only
  in Lemma 2.2(b). There is no inconsistency. If the authors want 1.2 to "match (b)" literally, one clause would do,
  e.g. "(normal direction π/2-Σθ_k in E^⊥)". Also, Fig. 3's chord formula π(b+b')/6+π/2 has the form of a normal
  direction of the lemma with the sign flipped. The caption's "up to a common shift and a sign" covers this, but a
  reader comparing it with (b) may briefly confuse the two.
- **m6 (COSMETIC), Lemma B-random.** The hypothesis d ≥ 3 is never used in the proof, which works for every d ≥ 1.
  Either drop it or say why it is there, e.g. it is only needed where the lemma is applied.
- **m7 (COSMETIC), Appendix B.** The symbol δ (the lemma's parameter) sits next to Janson's δ̄, and μ serves as both
  Janson's μ and the lemma's μ. The text points out that the two μ coincide, so this is fine; δ vs δ̄ is merely
  close notation.
