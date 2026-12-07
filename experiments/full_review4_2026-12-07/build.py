import re, sys
src = open('/home/user/planks/paper1/main_short.tex').read()
L = src.split('\n')
def line_of(pat):
    for i, l in enumerate(L):
        if pat in l: return i
    raise SystemExit('missing ' + pat)
# environments and their labels
envs = []
stack = []
for i, l in enumerate(L):
    for m in re.finditer(r'\\(begin|end)\{(theorem|lemma|proposition|corollary|conjecture|remark|thmM|thmNC|thmK|equation|table)\}', l):
        if m.group(1) == 'begin': stack.append((m.group(2), i))
        elif stack:
            name, a = stack.pop()
            txt = '\n'.join(L[a:i+1])
            for lab in re.findall(r'\\label\{([^}]*)\}', txt):
                envs.append((lab, name, a, i))
labels = {}
for lab, name, a, b in envs:
    if lab not in labels or (b - a) < (labels[lab][2] - labels[lab][1]): labels[lab] = (name, a, b)
# section labels -> heading line
for i, l in enumerate(L):
    m = re.search(r'\\(sub)?section\*?\{.*\}\\label\{([^}]*)\}', l)
    if m and m.group(2) not in labels: labels[m.group(2)] = ('section', i, i)
notation = '\n'.join(L[line_of('Choose $n$ points in the unit ball'):line_of('\\paragraph{The central question.}') if '\\paragraph{The central question.}' in src else line_of('\\subsection{Pencils, two conjectures, and results}')])
parts = {
 '1_construction': ('\\section{Geometric constructions}', '\\section{Additive bases}'),
 '2_additive': [('\\section{Additive bases}', '\\section{Lower bounds}'), ('\\section{Proof of Proposition~\\ref{prop:B-blowup}(b)}', '\\section{Proof of Theorem~\\ref{thm:tetra}}')],
 '3_lower': ('\\section{Lower bounds}', '\\section{Simplices}'),
 '4_three_window': ('\\section{Simplices}', '\\subsection{The exact value for'),
 '5_tetra': [('\\subsection{The exact value for', '\\section{Lower-dimensional flats'), ('\\section{Proof of Theorem~\\ref{thm:tetra}}', '\\section{The grid construction for flats}')],
 '6_flats': [('\\section{Lower-dimensional flats', '\\section{Open problems'), ('\\section{The grid construction for flats}', '\\section*{A note on the use of AI}')],
 '7_intro_open': [('\\begin{abstract}', '\\section{Geometric constructions}'), ('\\section{Open problems', '\\appendix')],
}
intro_stmts = '\n'.join(L[line_of('\\subsection{Pencils, two conjectures, and results}'):line_of('\\paragraph{Status, flats and other bodies.}')]) + '\n\n' + '\n'.join(L[line_of('\\subsection{Upper bounds: clusters and additive bases}'):line_of('\\subsection{Related work and contributions}')])
for name, rng in parts.items():
    if isinstance(rng, tuple): rng = [rng]
    spans = [(line_of(a), line_of(b)) for a, b in rng]
    body = '\n\n'.join('\n'.join(L[a:b]) for a, b in spans)
    inside = lambda i: any(a <= i < b for a, b in spans)
    refs = []
    for r in re.findall(r'\\(?:eq)?ref\{([^}]*)\}', body):
        if r in labels and not inside(labels[r][1]) and r not in refs: refs.append(r)
    cited = []
    for r in refs:
        kind, a, b = labels[r]
        if kind == 'section': cited.append(f'[{r}] (section heading) ' + L[a])
        else: cited.append(f'[{r}]\n' + '\n'.join(L[a:b+1]))
    out = ['# Referee packet: ' + name, '',
           'Paper: "Planks through points" (discrete geometry). LaTeX macros: /home/user/planks/paper1/macros.tex (read-only).',
           'Results cited from other parts of the paper are given as statements only; take them as proved.', '',
           '## Notation and definitions (from the introduction)', '', notation, '',
           *(['## Conjectures, named theorems and definitions from the introduction (take as given)', '', intro_stmts, ''] if name != '7_intro_open' else []),
           '## Statements cited from elsewhere in the paper (take as given)', '', '\n\n'.join(cited) if cited else '(none)', '',
           '## The part under review', '', body]
    open(name + '.md', 'w').write('\n'.join(out))
    print(name, len(body.split('\n')), 'lines;', len(refs), 'cited')
