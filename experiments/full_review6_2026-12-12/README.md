# Readability review of paper1/main_short.tex (commit d298d2a), 2026-12-12

The author asked for "a serious review, especially as to clearness and readability". Seven reviewers worked independently, each in a fresh context. No reviewer was told about the others or about earlier reviews.

| Report | Scope | Packet |
|---|---|---|
| R1 | Section 1 (introduction, related work) | P1_intro.txt |
| R2 | Sections 2–3 (constructions, additive bases) | P2_constructions_additive.txt |
| R3 | Section 4 (lower bounds, Barrier Theorem) | P3_lower.txt |
| R4 | Section 5 (simplices) | P4_simplices.txt |
| R5 | Sections 6–7, appendices | P5_flats_open_appendices.txt |
| R6 | first-time reader, whole PDF | W1_full_pdf.txt (+ W1_main_short.pdf) |
| R7 | notation and English, whole source | W2_full_source.txt |

- `build.py` builds the packets from `../../paper1/main_short.tex`.
- `MERGED.md` merges the seven reports into a prioritised list:
  - A: errors and wrong pointers;
  - B: structure;
  - C: local clarity and English;
  - D: author decisions.
- No reviewer found a mathematical error. Nothing in the paper was changed by this review.

`W1_main_short.pdf` is a copy of the built PDF given to R6. Do not commit it.
