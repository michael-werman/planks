# R5 (5_tetra): no gap; text matches code
Verdicts: thm:tetra, appendix, sec:tetra paragraph: correct.
I1 FIXABLE App C "That the run terminated is not used in the proof" is false as written (the proof uses the recorded outcome). Replace: "No a priori argument that the run terminates is needed: the proof uses only its recorded outcome, that every leaf was certified. Section tetra explains why the extremal pencil is no obstruction, but that explanation is not part of the proof."
I2 COSMETIC "10^-30 apart for s" -> "less than 10^-30 apart" (actual 2.58e-31).
I3 COSMETIC floating point also chooses the coordinate to bisect.
I4 COSMETIC independent run "(13 372 144 certified boxes)".
I5 COSMETIC "the logs record the SHA-256 of each script" -> "of the scripts they ran" (independent log lacks proposals.py hash; proposals untrusted).
I6 provenance: author to check f9e4144 hashes vs logs. DONE by me: all five scripts at f9e4144 match the current files and the hashes in the logs.
I7 COSMETIC code comments use other names (Lemma G, (G2')); mapping sentence in NOTES (certificate dir; code files not to be changed -> NOTES.md is not code but in certificates/; D).
I8 labelling definition combinatorial -> confirmed (defined before lem:opposite-caps as a fixed combinatorial pair).
Checks: 5_tetra/check_sym.py, check_exact.py, subrun.py (exact leaf checks re-run on 4 of 4096 items), norm_float.py (FLOATING POINT), counts.txt.
