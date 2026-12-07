# Certificate: the six-arc lemma for Proposition prop:three (lambda_2(3) = 1/2)

**Status (later on 2026-12-07): confirmation only.** The vertex check below was replaced in the paper by a hand
argument (paragraphs "Sine products", "A linear condition" and "The four pieces" of the proof). It now only
confirms that each of the four pieces lies in the set G_k of its candidate arc. The scripts are unchanged; their
docstrings describe the earlier role.

Paper I (`paper1/main_short.tex`), Section `sec:three`. Since 2026-12-07 the proof of Proposition `prop:three` is the
six-arc proof: the midpoint of one of the (at most six) arcs cut from the unit circle by the chord endpoints is at
distance at least 1/2 from the three side lines. The hand part of the proof reduces this to a check at the vertices of
four polytopes I-IV in the simplex {t >= 0, t_0 + ... + t_5 = 1} (t_i = half-arc i, in units of pi).

- `check_sixarc.py` (the certificate; Python integers and Fractions only): lists all vertices of I-IV exactly
  (14, 18, 6, 6), and at each vertex checks the three sine products of the region's candidate arc against 1/4: the
  three equality pairs {1/12, 5/12}, {1/10, 3/10}, {1/6, 1/6} (after u -> min(u, 1-u)) are identities proved by hand
  in the paper; every other product is shown > 1/4 by a rational lower bound (pi > 333/106 and the degree-7 Taylor
  lower bound for sin). 132 products. Log: `check_sixarc.log.txt`.
- `verify_independent.py` (independent second check, written separately; sympy exact rationals, five free
  coordinates, rank test): recomputes the vertex sets, compares them with `check_sixarc.log.txt`, and rechecks every
  product with sympy (equality exactly, strict inequalities by sympy's evaluation). Log: `verify_independent.log.txt`.

Commands (from this folder):

    python3 ../run_logged.py --log check_sixarc.log.txt --params TEXT check_sixarc.py
    python3 ../run_logged.py --log verify_independent.log.txt --params TEXT verify_independent.py check_sixarc.log.txt

Runtimes about 1 s and 10 s. The proof was found by a fresh-context search and refereed 2026-12-07 (statement, proof
and an earlier version of the check; the referee also enumerated the vertices independently). The earlier hand proof
(caps and one-dimensional Helly) is in the git history of `paper1/main_short.tex` before this date; the branch-and-bound
checks in `../lambda2_three/` and `../lambda2_three_independent/` remain independent checks of the statement.
