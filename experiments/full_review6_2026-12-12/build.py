# Builds the review packets for the sixth full review (readability). Run: python3 -I -B build.py
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, '..', '..', 'paper1', 'main_short.tex')
L = open(TEX).read().split('\n')
def find(s):
    for i, l in enumerate(L):
        if l.startswith(s): return i
    raise SystemExit('missing ' + s)
def numbered(a, b): return '\n'.join(f'{i+1:5d}  {L[i]}' for i in range(a, b))
notation = numbered(find('\\section{Introduction'), find('\\subsection{Upper bounds: clusters'))
cuts = {
 'P1_intro': [(find('\\begin{abstract}'), find('\\section{Geometric constructions}'))],
 'P2_constructions_additive': [(find('\\section{Geometric constructions}'), find('\\section{Lower bounds}'))],
 'P3_lower': [(find('\\section{Lower bounds}'), find('\\section{Simplices}'))],
 'P4_simplices': [(find('\\section{Simplices}'), find('\\section{Lower-dimensional flats'))],
 'P5_flats_open_appendices': [(find('\\section{Lower-dimensional flats'), find('\\section*{A note on the use of AI}'))],
}
for name, spans in cuts.items():
    body = '\n\n'.join(numbered(a, b) for a, b in spans)
    ctx = '' if name == 'P1_intro' else ('CONTEXT (Section 1 up to its upper-bounds subsection: notation, conjectures, main theorems; for reference only, do not review it):\n\n' + notation + '\n\n')
    open(os.path.join(HERE, name + '.txt'), 'w').write(ctx + 'TEXT TO REVIEW (LaTeX source with line numbers):\n\n' + body + '\n')
open(os.path.join(HERE, 'W2_full_source.txt'), 'w').write(numbered(0, len(L)) + '\n')
pdf = os.path.join(HERE, '..', '..', 'paper1', 'main_short.pdf')
txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
open(os.path.join(HERE, 'W1_full_pdf.txt'), 'w').write(txt)
print('ok')
