# Presentation of Lemma lem:B-moment (Paper I, Section 2.2), 2026-12-07

In the paper since 2026-12-07. Suggested by an outside review: state the partial-fraction identity as the central
observation and explain at once why its argument is minus the sum of the angles. The identity is now the displayed
equation eq:pf in the paragraph before the lemma, and the proof refers to it. The mathematics is unchanged.

- `referee/packet.md`: what the referee subagent was given.
- `referee/check_moment.py`: its checks (exact with sympy, except one floating-point section, labelled as such).

Verdict: correct; applied fixes: why z = i may be substituted (the x_k are real), where the second equality of eq:pf
comes from, distinctness of the x_k (cot is injective on (0,pi)), c^F != 0, the limit s -> 0 in the last line, and
x_k, c^F defined before use in the paragraph.
