# Referee report on P1 (claims changed in round 5), summarised
- Claim 1, cor:simplex (gap description, delta(s)): correct. Exact check of the gaps for d=2..7.
- Claim 2, eta_0 quantifier order: correct. The auxiliary chain was checked in exact integer arithmetic, with the sine
  in floating point.
- Claim 3, Section 4 opening: correct, with one fix. "for all d and n" is false at n=d, so it now reads
  "for all d>=2 and n>d" (applied). The paraphrase of Lemma incidences is accurate, as delta_F = m_0 - tau_F and s_F
  is the sine of the tilt.
- Claim 4, Section 5.3 summary: correct. DOM, ORD and INF exclude (N), (O1)-(O3) and (F); WIN applies Lemma caps.
  The pencil slack sqrt2 sin(pi/8) was checked in floating point. Side remark: ORD needs a_2 in [0, a-bar]; the box D
  has a_2 >= 0 (the round-5 R5 check of D against the code).
- Claim 5, Theorem flats (b) limsup: correct. The limit was checked in floating point.
Check script: P1_check/c.py.
