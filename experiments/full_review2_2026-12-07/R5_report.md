R5 (5_tetra): all correct, no FATAL.
F1 FIXABLE: thm:tetra "Hence lambda_3(4)=sin(pi/8)": cite Main Theorem (c) with \ref in statement and Conclusion.
F2: labelling must be combinatorial -> FALSE ALARM if defined before lem:opposite-caps as fixed datum (check wording).
C1: termination claim "explained in Section sec:tetra" overstates: say the pencil is not an obstruction; termination not used.
C2: depth cap 2^-50: say an uncertified box at this depth would abort the run; did not occur.
C3: "rotations remove three of the twelve" -> "orthogonal maps"; "four offsets and stereographic coordinates of three facet normals (the first is e_3)".
C4: (x,y,z)->(x,-y,z) clashes with x,y; h_a,h_b vs h_{a_i},h_{b_i}; e_3 undefined.
C5: slack sqrt2 s holds for the labelling c_k=q_k, t_k=s; say so.
C6: WIT: x rational, |x|<=1 checked exactly.
C7: "theorem env undefined" -> FALSE ALARM (preamble).
Checks: 5_tetra/checks.py (exact): normalisation, St conformal factor, WIN symbolic, pencil slack sqrt2 s exactly, run bookkeeping.
