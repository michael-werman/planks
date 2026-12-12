#!/bin/bash
# usage: assemble.sh OUTDIR  -- concatenates chunks c1..c6 from $S (or overrides in OUTDIR/override_cN.tex) into OUTDIR/paper1/main_short.tex and builds
S=/tmp/claude-0/-home-user/dfe573f3-5b72-53d9-982b-baa1443d06ad/scratchpad/rd
OUT=$1; mkdir -p $OUT/paper1
mkdir -p $OUT/paper1/figures; cp /home/user/planks/paper1/macros.tex $OUT/paper1/; cp /home/user/planks/paper1/figures/*.png $OUT/paper1/figures/ 2>/dev/null
cp /home/user/planks/paper1/figures/*.pdf $OUT/paper1/figures/
: > $OUT/paper1/main_short.tex
for f in c1_intro c2_constr_additive c3_lower c4_simplices c5_flats_open_app c6_protected; do
  if [ -f $OUT/override_$f.tex ]; then cat $OUT/override_$f.tex; else cat $S/$f.tex; fi >> $OUT/paper1/main_short.tex
done
cd $OUT/paper1 && latexmk -pdf -interaction=nonstopmode -halt-on-error main_short.tex >/dev/null 2>&1; echo "exit=$?"
grep -c "Overfull" main_short.log | sed 's/^/overfull=/'
grep -E "undefined|multiply defined" main_short.log | sort -u | head
python3 -I -B -c "import re;print('pages=',re.search(r'\((\d+) pages',open('main_short.log',errors='ignore').read()).group(1))"
