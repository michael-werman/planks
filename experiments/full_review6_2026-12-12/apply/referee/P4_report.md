# Referee report P4: Section 5.1 (lambda_2(3) = 1/2)

Source: `rd/referee/P4_sec51.txt` (line numbers below refer to that file), macros `rd/referee/macros.tex`.
Scripts: `/tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/p4chk/` (hexagon.py, sixarc.py, exh.py exact;
geo.py, rem.py floating point).

## 1. Verdict

**ACCEPT WITH (minor) FIXES.** No mathematical error found. All four statements (Lemma c4:lem:sine, Lemma lem:sixarc,
Prop. prop:three, Rem. rem:boundary) are correct and their proofs are complete up to one unstated trivial fact in the
labelling step (no point lies on all three side lines) and a few wording points.

## 2. Per item

### Lemma c4:lem:sine (l. 69-89): CORRECT
- Hexagon: exact vertex enumeration of {c<=w/2, w<=1, 12c>=1, 2c+2w>=1, 6c+w>=1, 3w<=12c+1} (Fractions) gives exactly
  the six stated vertices; each constraint is active at exactly two vertices, so the set is that hexagon (bounded,
  each inequality an edge). 0<c<=w-c<1 holds at all six vertices, hence on the hexagon.
- Vertex values: reductions {1/6,1/6}, {1/10,3/10}, {1/12,5/12} (via sin(pi u)=sin(pi(1-u))) are right; the three
  identities are right; value 1 at (1/2,1) right.
- (log sin(pi u))'' = -pi^2/sin^2(pi u) correct; concave function composed with affine maps, min of a concave function
  on a polytope at a vertex: correct.
- Float grid check (2001^2 points): min product 0.25 at (0.1,0.4).

### Paragraph l. 91-93 (star at c=alpha/2 is sixarc-G): CORRECT
12c>=1 -> 6a>=1, 2c+2w>=1 -> a+2w>=1, 6c+w>=1 -> 3a+w>=1, 3w<=12c+1 -> 3w<=6a+1. Checked.
Monotonicity in c (used l. 207): the first three have c on the ">=" side with positive coefficient, the fourth has
12c on the larger side; so all persist as c increases at fixed w. Correct.

### Lemma lem:sixarc (l. 95-150): CORRECT
- l. 105-108: a+2w>=1 <=> v<=2a+u and 3a+w>=1 <=> v<=3a (using u=w-a, v=1-w); the w>=1/2 shortcut is right.
- Large arc: correct (6a>=2, 3w<=3<=6a+1, v<=2/3<=2a).
- Normalisation: reversal t_i -> t_{2-i} maps w_i -> w_{-i}, and the triple {w_{k-2},w_{k-1},w_k} for t' equals the
  triple for t_{2-k}; reversal fixes w_0 and swaps t_0,t_2. Correct. The four pieces cover the normalised set
  (q>=p | p>=q,h>=0 | p>=q,h<=0 split by q vs r; p>=r is standing). Overlaps harmless (each proof uses closed
  conditions). Translation of w_0>=w_i into p>=x, p+q>=x+y, p+q+r>=1/2>=x+y+z, q+r>=y+z, r>=z: checked.
- Pieces I/II: a=max(p,q,r) identification right; 3a>=w_0>=1/2; 9a<6a+1 from a<1/3. Correct.
- Pieces III/IV: h<=0 <=> q+r+x>=2p+y+z; 1-w_1<=w_1-p; q+r>=p+y+z>=x+y+z; 1-p<=4a; 6a>1; 3w_0<=3p+6a<6a+1. All
  checked line by line.
- Bullets: I (w_1, w_5), II (w_4: v<=3p from p>=q,r,x; v<=2p+y+z <=> h>=0; w_5), III (w_5, u=z+p>=q, v<=3q),
  IV (w_2: v<=3r and v<=2r+x+y). Each inequality re-derived by hand; the blocks listed are exactly the blocks
  containing t_k minus w_0 (and w_1 in III/IV). Correct.
- Exact computer check (Fractions): (a) 299,944 random rational t (many with zero entries and ties);
  (b) exhaustive: all t with t_i in (1/N)Z, N=1..24 (593,774 points). For each, the proof's rule
  (large arc, else shift to max w_0, reverse if t_0<t_2, pick piece, k=1/0/1/2) was executed, the standing
  conditions asserted, and sixarc-G verified for the chosen k. 0 failures; all pieces exercised
  (III: 786 / 1296, IV: 1081 / 1984 hits).

### Proposition prop:three (l. 152-216): CORRECT, with one small GAP in the labelling
- Chord identity (l. 160-164): law of sines with R=1 and height |XZ| sin(angle XZY); X in {Y,Z} case. Correct.
- Labelling (l. 166-176): interleaving via opposite open half-planes, correct. Placement rule for endpoints equal to
  A or A' and "other endpoint is not A or A'" correct.
  **GAP (FIXABLE, minor), l. 173-174:** "otherwise E and E' both lie in the *open* counter-clockwise arc from D to D'".
  With D strictly before E and E' strictly before D', openness fails only if E = D' (necessarily = A') ; then the
  chords [D,D'], [E,E'] *do* meet (at A'), so the conclusion "would not meet" needs this case excluded. It is excluded
  because then the three side lines pass through A', and no point lies on all three side lines of a triangle
  (pairwise intersections are the three distinct vertices). The same fact also rules out D=E in {A,A'} and
  D'=E'. Fix: add one clause, e.g. "no point lies on all three side lines, so E != D'". Not a real error.
- Sum t=1 / weak order: with A at position 0 of the first arc and at the end of the second, coincidences give t_k=0
  consistently. Correct.
- Distances (l. 187-197): the arc angles from M_k to Q_{k+-1}, Q_{k+-2}, Q_{k+-3} and the three products F^1,F^2,F^3
  checked; chords Q_{k+1}Q_{k-2}=Q_{k+1}Q_{k+4}, Q_{k+2}Q_{k-1}=Q_{k+2}Q_{k+5} are indeed side lines. Argument sums
  w_k, w_{k-2}, w_{k-1} correct. t_k>0 from F^1_k>0 correct; M_k then is the midpoint of a genuine arc (no Q_j
  strictly inside). Correct.
- Reduction (l. 204-209): smaller argument c>=t_k/2, c<=w/2, w<=1; star at a/2 plus monotonicity gives star at c.
  Correct.
- "The rest": spanned lines of noncollinear P = side lines; collinear: 1+dist(0,L)>=1; equilateral upper bound via
  sum <x,a_i> = 0. Correct.
- End-to-end float check (geo.py): 196k random triangles (interior, on-circle, mixed, tiny at a boundary point,
  tiny near centre), labelled exactly as in the proof, k from the lemma's rule: min over all of the distance from M_k
  to the three side lines = 0.500014 (floating point); labelling assertion "D' not after E'" never failed.
  Equilateral gives exactly 0.5 with t = (0,1/3,0,1/3,0,1/3).

### Remark rem:boundary (l. 218-236): CORRECT
- Arc vectors: equilateral -> (0,1/3,0,1/3,0,1/3) (shift of stated); pencil -> (1/6,...); limit lines through b:
  endpoints at angles 0 (three times), 120, 180, 240 deg -> (0,1/3,1/6,1/6,1/3,0), a shift of the stated
  (1/3,1/6,1/6,1/3,0,0). Float: T_eps at eps=1e-3 gives (.1666,.3334,0,.0001,.3332,.1667), consistent.
- T_eps in the disc: |1-eps|<=1, apex norm^2 = 1-eps+eps^2/3 <= 1 for eps<=3. Correct.
- Side lines: directions 0 and -pi/6 through b; third has direction pi/6 through (1-eps,0), distance eps*sin(pi/6) =
  eps/2 from the parallel limit line. Correct. Hence rho(T_eps) <= 1/2+eps/2 (float grid: rho(T_eps) = 1/2+eps/2 to
  6 digits for eps=0.5,0.1,0.01).
- Polar parametrisation, r<=2cos(theta), distance to direction 0 = r sin(theta) <= sin 2theta; distance to direction
  -pi/6 = r|cos(theta+pi/3)| <= |2cos(theta)cos(theta+pi/3)| = |1/2 - sin(2theta-pi/6)| (identity checked, float to
  1e-12 on 20001 values of theta). Case split at pi/12 correct. Equality point (1/2, sqrt3/2) distances
  sqrt3/2, 1, 1/2: checked exactly by hand. Float grid: covering radius of limit lines 0.4999995.
- Near-central: small centred equilateral of size e has rho = 1/2+e/2 numerically -> 1/2. Correct.

## 3. Minor issues (COSMETIC unless stated)
1. l. 173 (see above): add "no point lies on all three side lines" (FIXABLE, one clause).
2. l. 148, bullet IV: "since 2q<=p+r" should read "since 2q<=p+r and y>=0" (the step is 2q-p-y <= r+y).
3. l. 219-221: "is reached by three kinds of triangle" can be read as a classification of equality cases; the title
   says "examples". Suggest "is reached, for example, by...". Also for the near-central and tiny triangles the
   displayed t are *limits* of their arc vectors (e.g. T_{0.1} has t=(.158,.342,0,.009,.324,.167)); say "their
   limiting arc vectors".
4. l. 212: "the larger arc" is ambiguous when L passes through 0 (both arcs equal; either works).
5. l. 233: the reason the second bound is <=1/2 is that sin(2theta-pi/6) in [0,1]; stating that explicitly would help.
6. l. 63-64: "2pi c <= 2pi(w-c) are the angles from the midpoint to the endpoints" - angles measured along the arcs
   through the three consecutive arcs; fine as an overview, but "angles" is the arc angle, not the angle at the centre
   via the short way (for the larger one it can exceed pi). Harmless since sin(pi u)=sin(pi(1-u)).
7. Figure caption l. 181-183 asserts M_1 is the good midpoint for the pictured triangle; not checkable here (figure
   not supplied). Make sure it matches the lemma's rule or say "one good midpoint".
8. Label prefix inconsistency: `c4:lem:sine` vs `lem:sixarc`, `prop:three`.
9. Outside the target section: `\begin{conjecture}` (l. 38, 42) has no `\newtheorem{conjecture}` in macros.tex; check
   that main_short.tex defines it.

## 4. What was checked and how
- Every displayed inequality and every "hence/so" step of Lemma sixarc (paragraph 1, large arc, normalisation,
  piece decomposition, standing conditions, pieces I-IV and the four bullets) re-derived by hand; the whole rule
  executed in exact arithmetic on ~900k points including boundary/degenerate t.
- Lemma sine: exact vertex enumeration, hand check of trig identities and concavity, float grid.
- Prop: labelling argument checked case by case for coincident endpoints (D=E, endpoints equal to A or A', D=A',
  E'=A, E=D'=A'); arc-angle bookkeeping for F^1-F^3; reduction hypotheses (c<=w/2, w<=1, c>=a/2, monotonicity);
  collinear and equilateral parts; float end-to-end test of the proof's construction.
- Remark: all three arc vectors recomputed; T_eps membership, side lines, distance eps/2, theta-parametrisation,
  trig identity, case split and equality point checked by hand and in floating point.
- Not checked: Corollary cor:simplex, Section sec:intro content beyond l. 1-50, the figure.
