# R5 (5_tetra): thm:tetra correct; no FATAL, no FIXABLE
Dependencies taken as given: Main Thm (c); labelling definition (iota(k+4)=iota(k), zeta_{k+4}=-zeta_k: confirm matches lem:caps); Lemma W(b) "admissible" = h(mu)>=0.
- C1 sec:tetra "linear inequalities between the planes" -> eq:caps-G has a norm; "inequalities between the normals and offsets of the planes, not for a point".
- C2 normalisation "fix the signs of u_2,u_3,u_4" -> "(u_2,m_2),(u_3,m_3),(u_4,m_4)".
- C3 INF "left side is larger than the right" -> explicit chain sum xi m >= sum(xi m^0 - |xi| h) > |sum xi u^0| + sum|xi| r >= |sum xi u|.
- C4 WIT: add one-line reason |<x,u_i>-m_i| >= |<x,u_i^0>-m_i^0| - |x||u_i-u_i^0| - |m_i-m_i^0|; Q box vs Q^3 clash.
- C5 Computation: code treats box as too small when ALL sides < 2^-30; text "all of whose sides are below 2^-30"; log: no box with all sides below 2^-5 was split.
- C6 reproducibility: link to tree/main not pinned; logs record scripts as uncommitted at run time but current sha256 match the logs. Pin link to a commit or quote sha256.
Checks: 5_tetra/c1_symbolic.py (sympy exact), c2_exact_spot.py (Fractions; uses exact.py read-only). Pencil slack sqrt2 sin(pi/8) exactly; St conformal; r_i bounds 0 violations in 3000 boxes; extremal pencil passes check_win at side 2^-12; text vs code line by line; logs: 13,533,308 leaves, 27,066,615 boxes, 2374 s, sha256 match.
