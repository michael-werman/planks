# Brief: tightening pass (T1–T5)

`rd` = /tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/rd

The paper "Planks through points: covering by spanned hyperplanes" has just been revised for readability by five section editors. The revision follows `rd/GLOBAL.md` and the reviewers' list `/home/user/planks/experiments/full_review6_2026-12-12/MERGED.md`.

The revised paper is `rd/MERGED_v1.tex`, built at 38 pages. It was 35 before; the reviewers wanted it shorter, about 28–30. Your job is to shorten your chunk **without undoing the readability gains**.

## Do

- Your chunk is `rd/Tk/override_<chunk>.tex`, which starts as a copy of the merged chunk. Edit only that file.
- Build with `rd/assemble.sh rd/Tk`. It combines your file with the merged other chunks. Target: exit 0, 0 Overfull, no undefined references.
- Cut repetition, both inside your chunk and of material that another section already states; read `rd/MERGED_v1.tex` to see what is said elsewhere.
- Also cut:
  - wordiness;
  - sentences that only announce what comes next, when the structure already shows it;
  - commentary that is not needed for understanding or correctness;
  - over-long captions;
  - parentheticals that repeat the text.
- Prefer short, plain sentences.
- Merge consecutive short paragraphs when that saves lines without hurting structure. Keep itemised statements itemised.

## Do not

- Change any mathematics, any statement's meaning, or any hypothesis or constant.
- Remove a step a reader needs in order to check a proof.
- Remove a definition, or a `\label` or anything a `\ref` elsewhere points to.
- Remove or alter citations.
- Touch the c6 chunk (AI note, declarations, bibliography), `macros.tex` or the author TODO comments (keep them with their text).
- Reintroduce n^dλ normalisations, causal "As …" sentence openings, nested parentheses or "i.e.". Keep `rd/GLOBAL.md`'s style rules.
- Move results between sections; those moves were decided.

## Word targets

Measure with `wc -w`:

| Chunk | Target |
|---|---|
| c1 (now 3007 words) | at most 2650 |
| c2 (2571) | at most 2250 |
| c3 (2965) | at most 2600 |
| c4 (3660) | at most 3200 |
| c5 (4741) | at most 4300 |

If you cannot reach the target without harming clarity or rigour, stop short and say why.

## Deliver

1. The edited chunk.
2. `rd/Tk/CHANGES_tight.md` with:
   - a bullet list of the cuts by location;
   - the label of every proof or statement whose text you changed in more than trivial wording, with a one-line note on what changed;
   - the word count before and after;
   - the build result.
3. A final message of at most 8 lines.
