# R3 (3_lower): no fatal errors; all labelled results correct
Verdicts: lem:bang, lem:tilt, localisation, lem:two-caps, lem:incidences, lem:second-moment, prop:alld (1/45), remark 1/44, cor:bang-large-n, prop:nearcentral (GKP full-width convention), cor:barrier, rem:square: correct. Barrier proof: fixable (presentation).
1. FIXABLE Barrier (a) proof: restate hypotheses as (b) does: "Recall: n fixed, K=binom(n,d), every spanned hyperplane of P_i within delta_i of centre, delta_i->0."
2. FIXABLE Barrier (b) proof: "Recall the three hypotheses (for a fixed delta in [0,1))".
3. COSMETIC delta_H/delta_F vs barrier delta/delta_i/delta' clash (skipped in review 2 for same reason).
4. TODO verify ref GKP Def 1.14/Cor 1.15 width convention (checked in review 1 against v5: full angular width).
Checks: 3_lower/check_arith.py, check_lemmas.py (exact); float_sanity.py, float_barrier.py (FLOATING POINT).
