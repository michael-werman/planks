# Brief for the section editors (E1–E5)

You are revising one chunk of a mathematics paper, "Planks through points: covering by spanned hyperplanes" (discrete geometry), for clarity and readability. Seven referees reviewed it. None found a mathematical error, but all found the presentation hard to follow.

Paths: `rd` = /tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/rd; `review` = /home/user/planks/experiments/full_review6_2026-12-12.

## Read first

- `rd/GLOBAL.md`: decisions that span chunks. These are binding.
- `review/MERGED.md`: the merged list. Your assigned items are given in your task message.
- The review reports `review/R1_report.md` … `R7_report.md`. Read the issues cited in your items in full: they contain the exact locations and often replacement text. R6 (`R6_report.md`) and R7 (notation and English) cover the whole paper, so look in them for anything in your line range.
- `rd/ORIGINAL_d298d2a.tex`: the whole original paper, read-only. Use it to see context and how other sections use your material.

## Do

- Edit ONLY your file: `rd/Ek/override_<chunk>.tex`, where Ek is your editor id. It starts as a copy of your chunk.
- Do not edit `/home/user/planks/paper1/main_short.tex`, the shared chunks in `rd/`, `macros.tex` or the c6 chunk.
- Apply every assigned item, unless applying it would be wrong. If you skip or modify an item, say why.
- Build: `rd/assemble.sh rd/Ek`. This puts your override together with the original other chunks and compiles. It prints the exit status, the Overfull count, undefined references and the page count.
  - Target: exit 0, 0 Overfull boxes, and no undefined references that come from your chunk.
  - References from other chunks to labels you kept are fine. References that other editors' new labels will satisfy (`rem:barrier-contra`, `lem:localisation`) may show as undefined in your build; list them.
- Python, if you need it: `python3 -I -B`. Floating-point checks are fine for your own verification; label them as floating point.
- Do not web-search. Do not search for the author's own papers.
- Do not commit; git is not yours to use (read-only `git log`/`git show` is fine).

## Deliver

1. The edited chunk `rd/Ek/override_<chunk>.tex`, which must build.
2. `rd/Ek/CHANGES.md`, containing:
   - **Items:** for each assigned item, one line: the id, then done, partly or skipped, then what you did, or why not.
   - **Changed proofs and statements:** every theorem, lemma, proposition, corollary or remark whose statement or proof changed in more than wording. For each, give its label and a short note on what changed mathematically. A pure wording change is "wording only". These go to an independent referee, so be complete and honest.
   - **New labels and removed environments.**
   - **Cross-chunk notes:** anything another chunk must change for consistency, such as a text you deleted that should appear elsewhere, or a symbol whose meaning changed.
   - **Problems found:** any mathematical doubt. Do not fix it silently.
   - **Build:** the final line of `assemble.sh` output (pages, Overfull, undefined).
3. A final message of at most 15 lines summarising the above.
