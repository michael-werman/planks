R4 (4_three_window): all correct (prop:three, rem:boundary, lem:W, opposite-caps, caps, prop:window + remark); no FATAL/FIXABLE. (No square remark in packet: it is in Sec 4, reviewed by R3.)
C1: overloaded symbols (Delta simplex vs Delta(t); t_k arcs vs cap heights; s (c,s)-plane vs sin(pi/2K); tau t_k vs root in lem:W(b); j) -> Delta_6, (c,b)-plane, t_*.
C2: rem:boundary "In all three cases ... exactly 1/2": add the argument for three lines through the centre (within angle pi/6, equality sin(pi/6)).
C3: remark after prop:window "simplices approach it; see cor:simplex": cor only gives the limit value -> "simplices give the same limit value".
C4: six arcs: say how an endpoint equal to A/A' is read.
C5: prop:window proof: independence of (cos a, sin a),(cos b, sin b).
C6: section intro "(the Barrier Theorem (a))" fine in paper (packet gap).
Checks: 4_three_window/exact_checks.py (exact; 13,211 cases of eq:sixarc-G), float_checks.py, float_extremal.py.
