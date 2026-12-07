# NOTES: shorter final step for `prop:three` (cyclic cap lemma), 2026-12-07

**Status: partial / negative.**

- I found no single cleaner lemma that replaces the whole case analysis.
- I found and proved an alternative argument for the hardest sub-case ($|b|,|c|\le\pi/6$, $S_1<0$). It uses one
  variable only and treats the two triples symmetrically.
- That alternative is about 26% longer than the text it replaces.
- I found and proved an exact "six-point" reformulation of the final step.

The statement and proofs are in `proof.md`. No external referee has checked them, and nothing was committed.
The paper was not edited.

## Approach, in order

1. **Statement (proof.md §1).** I checked the normalised target against the paper. "Passes" must include the
   definedness clause $\tau\ge-\pi/6$. No other hypothesis is needed. Floating point: the minimum over
   normalised samples of the best margin of $\mathcal T_6,\mathcal T_1,\mathcal T_2$ is $0.0024>0$
   (`target_float.py`).

2. **Reformulation (§2, proved).** The vertex constraints (V) say exactly that the six chord endpoints
   $z_j=\psi_j-p_j$, $z_{j+3}=\psi_j+p_j$ (with $p_j=\pi/2+\tau_j$) are in cyclic order. This is the statement
   that the three chords cross pairwise in the closed disc. In addition:
   - $\operatorname{dist}(X,L_j)=\frac12|XZ_j||XZ_{j+3}|$;
   - $\mathcal T_k$ passes iff the arc $I_{k+1}=[z_{k+1},z_{k+2}]$ contains a good point;
   - so (F) is the six-point lemma: *$Z_1..Z_6$ cyclic implies some $X$ on the circle with
     $|XZ_j||XZ_{j+3}|\ge1$ for $j=1,2,3$*.

   `explore_float.py` confirms that the two formulations agree on 2000 random (V)-data (floating point).

3. **Global selection rules (all floating point, all failed, or work empirically but are unproved).**
   - Some arc midpoint always works. The minimum over arcs of the best midpoint value is exactly 1, attained
     only at the three equality configurations (`rules_float.py` with 1e5 samples, `minimise_float.py`).
   - No simple choice of the arc works:

     | rule | worst value (need $\ge 1$) |
     |---|---|
     | longest arc | 0.67 |
     | largest $\alpha$, longer arc of the pair | 0.34 |
     | longest arc among those whose three caps are nonempty | 0.94 |
     | cap centres $\psi_j$ | 0.34 |

   - A linear score search (`search_rules_float.py`) found $\max_i\ 6d_i+2(d_{i-1}+d_{i+1})-d_{i+3}$, which
     works on 2e4 samples (worst value 1.0). It is unmotivated, and a proof would need a 5-dimensional
     semi-algebraic argument. Not pursued.
   - Length or measure arguments fail. The total length of the bad arcs is $\ge2\pi$, with equality only at
     $\tau=0$, as the coordinator also noted. Averaging $\log|XZ|$ gives exactly 0 (Jensen), which does not
     control the three products separately.
   - The coordinator reports that line-direction bisectors also fail.

4. **The $\pi/10$ obstruction (coordinator's item 3).** The true margin of (B) for $\mathcal T_2$, in the paper's
   branch, has minimum $\approx0.122$ at $a=-b=-c=\pi/10$ (`bmargin_float.py`). No fixed convex combination of
   the two available upper bounds on $\alpha_2$ works (`theta_float.py`), which agrees with the coordinator's
   checks. The new symmetric Claim (Y) has its minimum margin $0.122$ at exactly the same point,
   $\beta=\gamma=a=\pi/10$ (`claimY_float.py`). There, the two upper bounds on $\alpha_2$ coincide *exactly*:
   - $\pi-2R(-\beta)=\pi-4\beta$ because $R(-\pi/10)=\pi/5$;
   - both equal $3\pi/5$ (E6);
   - the slack is $R(\pi/10)-2\pi/5$.

   So $\pi/10$ is the crossing point of the two binding constraints and is intrinsic to the problem. Any proof
   must handle both sides of it.

   What *can* be removed is the second variable. In the reorganised argument, the symmetry
   $(\beta,\gamma)\mapsto(\gamma,\beta)$ allows $\gamma\le\beta$, and then $\pi/10$ appears only as the crossing
   of two concave functions of one variable: (La) and (Lc). The paper's version is asymmetric because of the
   choice by $S_2\gtrless S_6$, so the second variable $\bar c$ stays free and a two-variable three-way split is
   needed.

5. **Reorganisation of the sub-case $S_1<0$ (proof.md §4).** The failure patterns (`patterns_float.py`,
   `lemmaX_float.py`, floating point) show that when $S_1<0$:
   - failure of (A$_2$) forces $\mathcal T_6$ to pass with slack $\ge1.05$;
   - failure of (B$_2$) forces $\mathcal T_6$ to pass with slack $\ge0.47$;
   - only failures of (C) are nearly tight, and (C) is controlled by $S_2+S_6>0$.

   This gave the chain (F1), (F2), (Y) together with the averaging step. The alternative selection rule
   "$\alpha_3-\alpha_1\ge-(b+c)\Rightarrow\mathcal T_2$" also works numerically, but it is not easier.

## Exact versus floating-point checks

**EXACT** (`exact_checks.py`, sympy with integer comparisons):

- the chord-product identity;
- the identity behind (R3);
- the values $R(-\pi/6)$, $R(0)$, $R(\pi/6)$ and $R(-\pi/10)=\pi/5$;
- $R(\pi/10)>2\pi/5$ (reduces to $16<20$);
- the identity $S_6+S_1+S_2=2R(a)+g(b)+g(c)-2\pi$;
- the (R5) endpoints;
- all endpoint values used in (La)–(Ld);
- $R'(0)=2/\sqrt3>1$, used for (M1);
- $U_1=U_2=3\pi/5$ at the $\pi/10$ point.

One item, E2$'$, is a 50-digit floating-point spot check of the formula for $R''$, labelled in the output.
Concavity itself is the paper's (R3), whose identity is checked exactly.

**FLOATING POINT** (every `*_float.py`): all exploration, all selection rules, all margins, and the end-to-end
check of the new chain (`newcase_float.py`: 320,850 samples, no violations).

## Size comparison with the old proof

| text | characters (LaTeX source) |
|---|---|
| Old final step (lines 955–1043) | 6,903 |
| Old part replaced: the two $S_1<0$ paragraphs | 2,202 |
| New replacement (`new_case_S1neg.tex`) | 2,784 (+26%) |

Everything else in the final step is unchanged. Net: no shortening. The structural gains are listed in
proof.md §5.

## Open items, suggested and not started

- Prove the arc-midpoint statement of §2 with a natural selection rule. This would give a global,
  normalisation-free proof. No rule found so far is both true and provable.
- If the author wants the reorganised sub-case, an independent referee should check §4 against only the
  statement in §1, the facts (R1)–(R5) and the definitions.

## Files

All in `experiments/three_points_cyclic/`:

- `proof.md`, `NOTES.md`, `new_case_S1neg.tex`;
- `exact_checks.py`;
- the floating-point scripts: `explore_float.py`, `rules_float.py`, `rules2_float.py`, `rules3_float.py`,
  `search_rules_float.py`, `minimise_float.py`, `capcentre_float.py`, `shortest_float.py`,
  `bmargin_float.py`, `theta_float.py`, `rule_s1neg_float.py`, `patterns_float.py`, `lemmaX_float.py`,
  `a6_float.py`, `claimY_float.py`, `target_float.py`, `newcase_float.py`.

Run every script with `python3 -I -B <script>`.
