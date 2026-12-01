#!/usr/bin/env python3
"""Make a submission copy of main.tex without LaTeX comments (internal TODOs, source-check notes, referee logs).
Usage: python3 make_submission.py [input.tex] [output.tex]   (defaults: main.tex -> main_submission.tex)
Removes full-line comments; in other lines drops the text after an unescaped % but keeps the % itself (so line-end
spacing is unchanged); keeps escaped \\%. Assumes no verbatim material (there is none).
The comments stay in main.tex in the repository."""
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'main.tex'
dst = sys.argv[2] if len(sys.argv) > 2 else 'main_submission.tex'
out = []
for line in open(src, encoding='utf-8'):
    if re.match(r'^\s*%', line):
        continue                                   # full-line comment
    m = re.search(r'(?<!\\)%', line)
    if m:
        line = line[:m.start() + 1] + '\n'          # keep a bare % (it may suppress a line-end space)
    out.append(line)
text = ''.join(out)
text = re.sub(r'\n{3,}', '\n\n', text)                # collapse blank runs left by removed comment blocks
open(dst, 'w', encoding='utf-8').write(text)
print('wrote %s (%d lines; %d comment-bearing lines removed or trimmed)' % (dst, text.count('\n'),
      sum(1 for l in open(src, encoding='utf-8') if re.search(r'(?<!\\)%', l))))
