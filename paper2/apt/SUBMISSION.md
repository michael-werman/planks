# Submitting Paper II to the Applied Probability journals (AAP/JAP)

Sources read on 2026-11-30: Cambridge Core author instructions for *Advances in Applied Probability*
(preparing / submitting your materials, publishing policy, fees, research transparency) and the APT page
https://www.appliedprobability.org/author-information. The APT template zip (templates of 2026-07-29) was
downloaded from the link on the APT page; `apt.cls` here is from it.

## Files
- `main_apt.tex` — the paper in the APT class, generated from `../main.tex` by `make_apt.py`
  (re-run after any edit of `../main.tex`; do not edit `main_apt.tex` by hand).
- `fig_clump.tex` — copied from `..` by `make_apt.py`.
- `apt.cls` — APT class file (needs the `newtx` fonts).

## What to submit now
- A **single PDF** via ScholarOne: https://mc.manuscriptcentral.com/apjournals (a ScholarOne account,
  separate from Cambridge Core). No source files at this stage. The APT class is not required at
  submission but "will considerably increase the speed at which papers are processed".
- During submission you choose the **AP Editor** whose interests are closest to the paper.
- iThenticate is run on every submission (the paper's text is not on arXiv; fine).

## Journal assignment (AAP vs JAP)
- A submission is to "the Applied Probability journals"; the Executive Editor assigns it.
- Cambridge: JAP takes research papers "not exceeding 25 printed pages", AAP "longer research papers".
  APT page: rule of thumb 30 pages, 1–30 to JAP, 31+ to AAP.
- At about 20 pages this paper will most likely be assigned to **JAP**, whatever is requested.

## Required elements (all present)
- Abstract of 4–10 lines, non-mathematical description. Keywords (3–6 recommended): 6.
  2020 MSC: primary 60D05; secondary 52A22, 60F15.
- Funding, competing interests and data statements (APT template commands `\fund`, `\competing`, `\data`).
- ORCID: encouraged, not required.

## AI policy — ACTION NEEDED
- APT: if AI contributed significantly to the research, include "a brief two or three-paragraph section
  entitled 'A note on the use of AI'". Present (two paragraphs).
- Cambridge: a declaration should include "the name and version of the tool", dates of use, and "a
  description of how the tool was used". **The note gives the tool (Claude, Anthropic, via Claude Code)
  and how it was used, but not the model version or the dates. Add them.**

## After acceptance
- Upload all source files (main tex, `fig_clump.tex`, `apt.cls`), as a zip or individually; the
  template notes ask to include the class file.
- Figures need alt text at publication (WCAG 2.1 AA).
- Fill in `\paperno` with the AP number.

## Fees
- Normally no charges. Gold open access optional (APC GBP 2460 / USD 3550, unless covered by an
  institutional agreement).
