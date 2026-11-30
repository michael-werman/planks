"""Build main_apt.tex (Applied Probability Trust class apt.cls) from ../main.tex.

Usage: python3 make_apt.py   (run in paper2/apt). main.tex stays the single source of the text;
re-run this script after editing it. apt.cls is the APT class (templates of 2026-07-29).
"""
import re, shutil, pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here.parent / 'main.tex').read_text()
shutil.copy(here.parent / 'fig_clump.tex', here / 'fig_clump.tex')

def between(a, b):
    i = src.index(a); j = src.index(b, i)
    return src[i:j]

abstract = between(r'\begin{abstract}', r'\end{abstract}') + '\\end{abstract}\n'
body = between(r'\section{Introduction}', r'\section*{Statements and declarations}')
bib = between(r'\begin{thebibliography}', r'\end{document}')

# theorem-like environments: one counter within sections, as in main.tex
for old, new in [('theorem', 'Thm'), ('lemma', 'Lem'), ('corollary', 'Cor'), ('proposition', 'Prop'), ('remark', 'Rem')]:
    body = body.replace(r'\begin{%s}' % old, r'\begin{%s}' % new).replace(r'\end{%s}' % old, r'\end{%s}' % new)

def para(name):
    m = re.search(r'\\paragraph\{%s\.\}\s*(.*?)(?=\n\s*\n|\\paragraph|\Z)' % re.escape(name), src, re.S)
    return m.group(1).strip()

macros = (here.parent / 'macros.tex').read_text()
keep = [l for l in macros.splitlines() if l.startswith(('\\newcommand', '\\renewcommand', '\\DeclareMathOperator'))]

out = r"""\documentclass[aap,press]{apt} \volno{58} \partno{}
\firstpage{1}\usepackage{lineno}\linenumbers %line numbering
\usepackage[colorlinks = true,linkcolor = blue,urlcolor  = blue,citecolor = blue,anchorcolor = blue]{hyperref}

%%%%%%%%%Do not amend anything before this line %%%%%%%%%%%%%

\paperno{AP-XXXX-XXXX}
\authornames{M.~WERMAN}
\shorttitle{Covering radius of spanned flats}

\usepackage{tikz}
\numberwithin{equation}{section}
\newtheorem{Thm}{\noindent Theorem}[section]
\newtheorem{Lem}[Thm]{\noindent Lemma}
\newtheorem{Cor}[Thm]{\noindent Corollary}
\newtheorem{Prop}[Thm]{\noindent Proposition}
{\theorembodyfont{\rmfamily}\newtheorem{Rem}[Thm]{\noindent Remark}}
""" + "\n".join(keep) + r"""

\begin{document}%\recd{}{}%Do not alter this line - for office use.

\title{The covering radius of flats spanned by random points in a convex body}

\authorone[The Hebrew University of Jerusalem]{Michael Werman}

\addressone{School of Computer Science and Engineering, The Hebrew University of Jerusalem, Edmond J. Safra Campus, Givat Ram,
Jerusalem 9190401, Israel.}
\emailone{michael.werman@mail.huji.ac.il}

""" + abstract + r"""
\keywords{Random flat; covering radius; coverage threshold; Janson's inequality; Blaschke--Petkantschin formula; geometric probability}

\ams{60D05}{52A22; 60F15}

""" + body + r"""\fund """ + para('Funding') + r"""

\competing """ + para('Competing interests') + r"""

\data """ + para('Data availability') + r"""

""" + bib + r"""\end{document}
"""
(here / 'main_apt.tex').write_text(out)
print('wrote', here / 'main_apt.tex')
