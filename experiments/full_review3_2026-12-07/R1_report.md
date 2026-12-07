# R1 (1_construction): no fatal/fixable errors
Verdicts: lem:B-lemma2-flats (i)-(iii) correct; lem:B-moment correct; Construction Thm proof correct (statement/def of p_d(n) not in packet: L1); cor:simplex correct.
- L1 packet limit: confirm the Construction Theorem statement matches the proof (sin(G/2); sin(pi/(2p_d(n))) for n>d).
- C1 lem:B-moment: "largest gap G mod pi" -> add "(of the set of their distinct values; G=pi if they all agree mod pi)".
- C2 cor:simplex: affine independence holds for every s (P_s is an invertible linear image of P_{1/sqrt2}); replace "for all small s".
- C3 proof of lem:B-moment: k used both as label in F and as index 0..d-1; write t^F_i=eta(x_{k_i},...), a^F_i=a_{k_i}, F={k_0,...,k_{d-1}}.
- C4 lem:B-lemma2-flats(iii): min_{F in I}; state same j, splitting, and spanning t^F_i for every F.
- C5 before the lemma: "the (t_i,0) are the projections onto E_0".
- C6 proof of (ii): state the reverse triangle inequality step.
- C7 (optional) cor:simplex is the n=d+1 case of the Construction Theorem since p_d(d+1)=d+1.
Checks: 1_construction/check_exact.py (exact), check_float.py (FLOATING POINT; Monte-Carlo rho(P_s) vs sin(G/2)).
