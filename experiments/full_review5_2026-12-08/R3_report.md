# R3 (3_lower): no FATAL
Verdicts: lem:bang (citation only), lem:tilt, localisation, lem:two-caps, lem:incidences, lem:second-moment, prop:alld (91*44286750 < 1980043*2070; 1/44 fails), cor:bang-large-n (kappa_2 ~ 1.02816, kappa_inf=(1+sqrt577)/24), prop:nearcentral (given GKP), Barrier Thm (a),(b), cor:barrier, rem square: correct.
1. FIXABLE-citation lem:bang: Verreault Lemma 2.5 numbered as in arXiv v2 (already stated in text and checked in round 3/4); Bang vs Bang50 which is meant.
2. COSMETIC remove % comment lines (dated checks) before arXiv.
3. COSMETIC lem:tilt "$\eps>0$, and there is" -> "$\eps>0$ and there is".
4. FIXABLE-citation prop:nearcentral: verify GKP Def 1.14/Cor 1.15 allows arbitrary hyperplanes, caps (phi_-=0), all d>=3 (checked in earlier rounds against GKP v5).
5. COSMETIC Sec 4 intro "gives 1/45 for all d and n" -> "gives $K\lambda_d(n)\ge1+\frac1{45}$ for all d and n".
6. COSMETIC Sec 4 intro overclaim: incidences bounds levels, not heights -> "the levels of the hyperplanes stay close, in mean square, to the mean height m_0 of the points (heights t_p=<p,v>)".
7. COSMETIC lem:second-moment and lem:incidences: "With P, eps and v as above".
8. COSMETIC lem:bang statement: reorder "(i=1..k, k>=1; not necessarily distinct)".
9. Optional: floating point suggests >= 1.028 for all (d,n) tried; not proved.
Also: second_moment README command differs from the command recorded in the log (minor).
Checks: exact_arith.py (exact), float_checks.py (FLOATING POINT).
