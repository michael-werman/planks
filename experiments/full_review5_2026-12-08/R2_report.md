# R2 (2_additive): no FATAL
Verdicts: Prop B-blowup (a)-(c), lem:box-cosets, lem:B-seed, Prop B-random, rem factor 2, Main Thm (b) proof: correct. lem:B-random correct if Janson's Delta-bar sums over unordered pairs.
1. FIXABLE (verify ref) App B: Delta-bar <= delta mu/2 assumes unordered pairs in [Janson, Thm 2]; ordered-pair convention fails for delta > 0.187. Either verify, or make robust: delta <= 1/8, drop the 1/2, d >= 2981 in Prop B-random Step 1. Also check dependency-graph hypothesis form.
2. COSMETIC lem:B-random: d>=3 unused (d>=2 works).
3. COSMETIC App A "Idea": seed element replaced by {l_j} x X_j in Z_N0 x Z_M, not an AP in Z_M; "The last step" -> "The key step".
4. COSMETIC LaTeX comments with dated literature searches / arXiv numbers visible in arXiv source: remove before submission.
5. COSMETIC/flag p_2(12)=56 and Haanpaa tables: proofs use only the lower bound (verified); equality rests on citation.
6. COSMETIC no change: o(1) in Prop B-random slow; do not suggest asymptotics at moderate d.
Checks: check_seed56.py, check_blowup.py, check_blowup_d3.py (exact); check_random.py (exact + FLOATING POINT), check_random_instance.py (FLOATING POINT logs, exact coverage).
