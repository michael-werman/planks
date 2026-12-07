# Simplified proof of Lemma lem:second-moment (draft, 2026-12-07)

Not in the paper yet; nothing in the paper depends on these files.

`sec_alld_new.tex` is a proposed replacement for the subsection "Two second moments" up to Proposition `prop:alld`.
It splits Lemma `lem:second-moment` into the chain

    (1 - eps^2 - 2 eps^3)/(6 eps)  <  sum_H (s_H^2 + delta_H^2)      Lemma lem:two-caps (argument unchanged)
                                   <= sum_F (s_F^2 + delta_F^2)
                                   <= (2 + theta) sum_F s_F^2         Lemma lem:incidences (new proof)
                                   <= (2 + theta)/eps (K eps - 1/(K eps))   tilt budget

with the same constants. The new incidence proof expands (1/d) sum_{p in F} (X_p + delta_F)^2 <= s_F^2
(X_p = t_p - m_0; localisation, with tau_F = 0, s_F = 1 for dependent F), bounds the cross term by AM-GM with
weight q = (n-d)/(d(n-1)), and uses one counting identity, sum_F (mean_F X)^2 = q sum_F (mean_F X^2), which holds
because sum_p X_p = 0. It needs no mu_F, beta_F, V_F, e_F or V, and 1/(1-q) = 1 + theta.

- `identity_exact.py` — exact (Fractions) check of the counting identity and of 1/(1-q) = 1 + theta.
- `check_incidence_float.py` — FLOATING POINT test of the incidence bound and of localisation on random point sets
  (including dependent subsets and points on the sphere); exploration only.
