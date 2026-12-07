# Looking for a shorter proof of Proposition 5.1 (three points), 2026-12-07

All scripts are floating-point explorations, not proofs. Random tests use t in the 6-simplex (the six arcs of the
proof), or random triangles in the unit disc. Run with `python3 -I -B <script>`.

Each rule below tries to name one point of the unit circle that is always at distance >= 1/2 from all three side
lines. None of them works; the table gives the failure counts.

| script | rule tested | failures |
|---|---|---|
| explore1.py | outward unit normal u_i of a side (the side with smallest offset, or any side) | 3508 / 1052 of 20000 triangles |
| explore2.py | midpoint of the longest arc t_k | 604 of 1e5 |
| explore2.py | longest arc inside the longest block | 431 of 1e5 |
| explore2.py | other one-arc rules | 2817-52921 of 1e5 |
| explore3.py | longest arc, but the best point inside it (not the midpoint) | 165 of 3e4 |
| explore3.py | longest arc in the longest block, best point inside it | 107 of 3e4 |
| explore4.py | when the longest arc fails: which arcs work, relative to it | no fixed pattern (10 patterns) |
| explore5.py | rays in direction u_A (A the largest angle) from the incentre, from the midpoint of BC, from A; the bisector ray from A | 2925-5781 of 20000 |
| explore5.py | the good points lie in the edge region of BC or the vertex region of A | 115 of 5000 have neither |
| explore6.py | the six midpoints of the arcs cut off by single chords (directions +-u_i) | 7426 of 2e5 |

Why one rule is unlikely to work: Remark 5.2 lists three equality configurations of different types, and any proof
has to be tight at all three.

| configuration | where the good points are |
|---|---|
| inscribed equilateral triangle | edge arcs |
| three lines through the centre at angles pi/3 | bisectors |
| three lines through a boundary point | the vertex region of the obtuse angle |

Other observations:
- The product of the three distances is |p(X)|/8, with p(z) the product of (z - P_j) over the six chord endpoints.
  Averaging over a regular hexagon gives max|p| >= 2 on the circle, so the product is >= 1/4 somewhere. This does
  not force each distance to be >= 1/2.
- Measure alone fails: a slab around a line near the boundary covers up to half the circle.
- Exact form of the sine-product condition: 2 sin(pi c) sin(pi(s-c)) = cos(pi(s-2c)) - cos(pi s). In terms of a
  chord, the good set is two arcs: one centred at the midpoint of each arc the chord cuts off, of half-width
  a(L) = arccos(1/2 + cos(pi L))/(2 pi) for an arc of length L >= 1/3, empty for L < 1/3. This is a cleaner
  reformulation, but it does not remove the case analysis.

## Outcome
No shorter proof was found this way. Instead, the author's revision of the end of the proof went into the paper:
- a large-arc case (max t_i >= 1/3) is handled first;
- the routine conditions of (eq:sixarc-G) are then settled once, before the four pieces.

The referee's packet, check scripts and summarised report are in `referee/`. The referee found the revised proof correct.
