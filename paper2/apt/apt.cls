\def\filename{apt.cls}
\def\fileversion{22}
\def\filedate{19 September 2025}
%% This is apt.cls
%% Copyright (C) 2001 Applied Probability Trust.
%% Written by Stephen Webb.
%% Updated by Maria Kelly, by David Cruickshank, by David Winters, and by Emma Talib
%% All rights reserved.
%% Copying of this file is authorized only if
%% you make absolutely no changes to your copy.
%%
\ProvidesPackage{apt}
\typeout{\filename\space v\fileversion, (C) Copyright Applied Probability Trust, \filedate}
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{apt}[2002/05/29]
%%
% More packages. To get all sizes of Euler Fraktur and Euler Cursive/Script, include
% `psamsfonts' as an option in the \documentclass line. Then \usepackage[mathscr]{eucal} to
% produce Euler Cursive/Script using \mathscr.
%
\RequirePackage{amsbsy}
% \RequirePackage[psamsfonts]{amsfonts}       % `psamsfonts' provides interpolated Euler sizes
% \RequirePackage[psamsfonts]{amssymb}         % `psamsfonts' provides interpolated Euler sizes
\RequirePackage{amsfonts}       % `psamsfonts' provides interpolated Euler sizes
\RequirePackage{amssymb}         % `psamsfonts' provides interpolated Euler sizes
\RequirePackage{amsmath}


%%
% Various options, for AAP (SGSA), JAP and TMS, with cropmarks,
% paper numbers, the stamp for proofs and, of course, the
% final version option
\newcounter{yearzero}
\newcommand\withinsections{}
%%
% AAP definitions
%%
\DeclareOption{aap}
              {\def\crsize{156.5pt}
               \def\location{England}
               \def\journal{Adv.\ Appl.\ Prob.}
               \setcounter{yearzero}{1968}
               \def\heade{}
               \def\heado{}
               \def\jab{AAP}
               \def\draft{\draftmark}
               \def\stamp{}
              }
%%
% SGSA definitions
%%
\DeclareOption{sgsa}
              {\def\crsize{160.5pt}
               \def\location{England}
               \def\journal{Adv.\ Appl.\ Prob.\ (SGSA)}
               \setcounter{yearzero}{1968}
               \def\heade{\,\raisebox{1pt}{$\bullet$}\,SGSA}
               \def\heado{SGSA\,\raisebox{1pt}{$\bullet$}\,}
               \def\jab{AAP}
               \def\draft{\draftmark}
               \def\stamp{}
              }
%%
% JAP definitions
%%
\DeclareOption{jap}
              {\def\crsize{156.5pt}
               \def\location{England}              %{Israel}
               \def\journal{J.\ Appl.\ Prob.}
               \setcounter{yearzero}{1963}
               \def\heade{}
               \def\heado{}
               \def\jab{JAP}
               \def\draft{\draftmark}
               \def\stamp{}
              }

%%
% The author PDF offprint stamp
%%
\newcommand{\offprint}
           {\SetWatermarkLightness{0.6} %to change the grey scale
            \SetWatermarkAngle{0}
            \SetWatermarkFontSize{12pt}
            \SetWatermarkText{%
               \begin{minipage}{21cm}\centering\vskip-640pt\hskip-100pt
                {\bf AUTHOR(S)'S PERSONAL PDF OFFPRINT COPY}
               \end{minipage}
                             }
           }
%%
% The following sorts out cropmarks for Ben-Zvi and for the proofs
% to scare the authors
%%
\DeclareOption{cropmarks}
              {\input cropmrks
               \topcropmark = 0pt plus6pt
               \bottomcropmark = 664pt plus6pt
               \leftcropmark = 40pt plus6pt
               \rightcropmark = 419pt plus6pt
              }
%%
% TMS definitions
%%
\DeclareOption{tms}
              {\def\crsize{156.5pt}
               \def\location{England}
               \def\journal{Math.\ Scientist}
               \setcounter{yearzero}{1975}
               \def\heade{}
               \def\heado{}
               \def\jab{TMS}
               \def\draft{\draftmark}
               \def\stamp{}
              }
%%
% Equation and environment numbering within sections
%%
\DeclareOption{withinsections}
              {\renewcommand\withinsections
               {\numberwithin{equation}{section}
                \numberwithin{thm}{section}
                \numberwithin{lem}{section}
                \numberwithin{cor}{section}
                \numberwithin{prop}{section}
                \numberwithin{conj}{section}
                \numberwithin{assert}{section}
                \numberwithin{assumpt}{section}
                \numberwithin{cond}{section}
                \numberwithin{res}{section}
                \numberwithin{ex}{section}
                \numberwithin{defn}{section}
                \numberwithin{prob}{section}
                \numberwithin{obs}{section}
                \numberwithin{rem}{section}
                \numberwithin{nte}{section}
               }
              }
%%
% The stamps for proofs
%%
%\DeclareOption{austamp}
%              {\renewcommand{\stamp}
%                            {\begin{color}{red}
%                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
%                             {\smash{\sf\fontsize{13}{24}\selectfont
%                              \begin{tabular}{|l|}\hline
%                              {\fontsize{16}{0}\selectfont
%                              PLEASE CHECK AND RETURN}\\ \hline
%                              To author:\qq\qq\begin{color}{black}
%                              {\normalsize \today}\end{color}\\ \hline
%                              From author:\\[-9pt]
%                              (please sign and date)\\ \hline
%                              Received by APT:\\ \hline
%                              \end{tabular}}
%                             }}\end{color}
%                            }
%              }
\DeclareOption{austampe}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              TO AUTHOR:\qq\qq\begin{color}{black}
                              {\normalsize \today}\end{color}\\ \hline
                              {\fontsize{14}{0}\selectfont
                              PLEASE CHECK AND RETURN}\\
                              {\fontsize{14}{0}\selectfont
                              ANY CORRECTIONS TO}\\
                              \begin{color}{black}
                              {\normalsize\qq\qq\qq \raisebox{3pt}{apt@sheffield.ac.uk}}
                              \end{color}\\
                              {\fontsize{14}{0}\selectfont
                              WITHIN THREE DAYS OF RECEIPT}\\
                               \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }


\DeclareOption{proofe}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              TO AUTHOR:\qq\qq\begin{color}{black}
                              {\normalsize \today}\end{color}\\ \hline
                              {\fontsize{14}{0}\selectfont
                              PLEASE CHECK AND RETURN}\\
                              {\fontsize{14}{0}\selectfont
                              ANY CORRECTIONS TO}\\
                              \begin{color}{black}
                              {\normalsize\qq\qq\qq \raisebox{3pt}{e.talib@sheffield.ac.uk}}
                              \end{color}\\
                              {\fontsize{14}{0}\selectfont
                              WITHIN ONE DAY OF RECEIPT}\\
                               \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }

\DeclareOption{auproof}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              TO AUTHOR:\qq\qq\begin{color}{black}
                              {\normalsize \today}\end{color}\\ \hline
                              {\fontsize{14}{0}\selectfont
                              UPDATED PRESS-READY PROOF}\\
                              {\fontsize{14}{0}\selectfont
                              FOR YOUR SATISFACTION}\\
                              \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }

\DeclareOption{austamph}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              TO AUTHOR:\qq\qq\begin{color}{black}
                              {\normalsize \today}\end{color}\\ \hline
                              {\fontsize{14}{0}\selectfont
                              PLEASE CHECK AND RETURN}\\
                              {\fontsize{14}{0}\selectfont
                              ANY CORRECTIONS TO}\\
                              \begin{color}{black}
                              {\normalsize\qq\qq\qq \raisebox{3pt}{h.m.parry@sheffield.ac.uk}}
                              \end{color}\\
                              {\fontsize{14}{0}\selectfont
                              WITHIN THREE DAYS OF RECEIPT}\\
                               \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }
\DeclareOption{austamptms}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              TO AUTHOR:\qq\qq\begin{color}{black}
                              {\normalsize \today}\end{color}\\ \hline
                              {\fontsize{14}{0}\selectfont
                              PLEASE CHECK AND RETURN}\\
                              {\fontsize{14}{0}\selectfont
                              ANY CORRECTIONS}\\
                              {\fontsize{14}{0}\selectfont
                              WITHIN THREE DAYS OF RECEIPT}\\
                               \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }
\DeclareOption{edstamp}
              {\renewcommand{\stamp}
                            {\begin{color}{red}
                             \makebox[0pt][l]{\raisebox{72pt}[0pt][0pt]
                             {\smash{\sf\fontsize{13}{24}\selectfont
                              \begin{tabular}{|l|}\hline
                              Typeset:\\ \hline
                              Proofreader:\qq\qq Sent: \qq\qq Recd:\qq\qq\qq\\ \hline
                              Collated:\\ \hline
                              \end{tabular}}
                             }}\end{color}
                            }
              }
%%
% The press option for the final version
%%
\DeclareOption{press}
              {\def\draft{}
               \def\stamp{}
              }
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ExecuteOptions{jap}
\ProcessOptions\relax
\LoadClass[twoside]{article}
%%
% Sundry packages
%%
\usepackage{newtxtext}\usepackage{newtxmath}
\DeclareMathAlphabet{\mathcal}{OMS}{cmsy}{m}{n}
\DeclareSymbolFont{CMlargesymbols}{OMX}{cmex}{m}{n}
\DeclareMathDelimiter{(}{\mathopen} {operators}{"28}{CMlargesymbols}{"00}
\DeclareMathDelimiter{)}{\mathclose}{operators}{"29}{CMlargesymbols}{"01}
% \RequirePackage{times}
% \RequirePackage[mtbold,mtpluscal,noTS1,nofontinfo]{mathtime}
\RequirePackage{pifont}
\RequirePackage{ifthen,calc}
% \RequirePackage[centerlast,small]{caption2}
\RequirePackage{caption}
\RequirePackage{booktabs} %,lettersp}
\newcommand\hmmax{0} % to stop too many fonts being loaded (I think)
%\RequirePackage{bm}
\RequirePackage{srcltx}
\RequirePackage{theorem}
\RequirePackage[LY1]{fontenc}
\RequirePackage{color}
\RequirePackage{empheq}
\RequirePackage{mathdots}
%\RequirePackage[psamsfonts,mathscr]{eucal}
%%
% A new environment like {cases} but with individual line numbering.
% Uses package {empheq}. Example:
%
% \begin{ncases}[left={\text{LHS} = \empheqlbrace}]{alignat=2}
% &\text{RHS 1} &\quad \text{condition 1}\\
% &\text{RHS 2} &\quad \text{condition 2}
% \end{ncases}
%
\newenvironment{ncases}[2][]{%
   \setkeys{EmphEqEnv}{#2}%
   \setkeys{EmphEqOpt}{#1}
   \EmphEqMainEnv}%
   {\endEmphEqMainEnv}
%%
% The number of the last page and inputing DOCINFO for pdf
%%
\newcommand\pdfinf{}
\AtEndDocument{\label{theverylastpage}\pdfinf}
%%
% The following sorts out the dimensions of the page
%%
\usepackage[papersize={17.4cm,25cm}, left=2cm, right=2cm, top=2.75cm]{geometry}
\normalsize
%\evensidemargin=0pt
%\oddsidemargin=0pt
%\hoffset=6pt
%\voffset=30pt
\textwidth 380pt
\setlength{\textheight}{569.6788pt}% should be 564pt?
%\headheight 11pt
%\headsep 19pt
%\footskip 24pt
%\parindent 12pt
%\topskip 10pt
%\abovedisplayskip=10pt plus 2pt minus 8pt
%\belowdisplayskip=10pt plus 2pt minus 8pt
%\abovedisplayshortskip=3pt plus 2pt minus 2pt
%\belowdisplayshortskip=5pt plus 3pt minus4pt
%%%
% The following are for list structures
%%
\newcommand\itemlabel[1]{{\hfill\hfill\mbox{\upshape{#1}}}}
%
\renewenvironment{itemize}
                 {\begin{list}{$\bullet$}
                  {\renewcommand\makelabel{\itemlabel}
                   \setlength{\topsep}{\medskipamount}
                   \setlength{\partopsep}{0pt}
                   \setlength{\itemsep}{\medskipamount}
                   \setlength{\parsep}{0pt}
                   \setlength\leftmargin{25pt}
                   \setlength{\labelwidth}{20pt}
                  }}
                 {\end{list}}
%
\newcounter{enumdepth}
\renewcommand\theenumi{{\upshape(\roman{enumi})}}
\renewcommand\theenumii{{\upshape(\alph{enumii})}}
\renewcommand\theenumiii{{\upshape\arabic{enumiii}.}}
\renewcommand\theenumiv{{\upshape(\Roman{enumiv})}}
\newcounter{enumv}
\renewcommand\theenumv{{\upshape(\Alph{enumv})}}
\renewenvironment{enumerate}[1][]%
                 {\stepcounter{enumdepth}%
                  \ifthenelse{\equal{#1}{i}}{\setcounter{enumdepth}{1}}{}%
                  \ifthenelse{\equal{#1}{a}}{\setcounter{enumdepth}{2}}{}%
                  \ifthenelse{\equal{#1}{1}}{\setcounter{enumdepth}{3}}{}%
                  \ifthenelse{\equal{#1}{I}}{\setcounter{enumdepth}{4}}{}%
                  \ifthenelse{\equal{#1}{A}}{\setcounter{enumdepth}{5}}{}%
                  \ifthenelse{\equal{#1}{b}}{\setcounter{enumdepth}{6}}{}%
                  \ifthenelse{\equal{\theenumdepth}{1}}%
                             {\def\enumlabel{\stepcounter{enumi}\theenumi}}{%
                  \ifthenelse{\equal{\theenumdepth}{2}}%
                             {\def\enumlabel{\stepcounter{enumii}\theenumii}}{%
                  \ifthenelse{\equal{\theenumdepth}{3}}%
                             {\def\enumlabel{\stepcounter{enumiii}\theenumiii}}{%
                  \ifthenelse{\equal{\theenumdepth}{4}}%
                             {\def\enumlabel{\stepcounter{enumiv}\theenumiv}}{%
                  \ifthenelse{\equal{\theenumdepth}{5}}%
                             {\def\enumlabel{\stepcounter{enumv}\theenumv}}%
                             {\def\enumlabel{$\bullet$}}}}}}%
                  \begin{list}{\enumlabel}
                  {\renewcommand\makelabel{\itemlabel}
                   \setlength{\topsep}{\medskipamount}
                   \setlength{\partopsep}{0pt}
                   \setlength{\itemsep}{\medskipamount}
                   \setlength{\parsep}{0pt}
                   \setlength\leftmargin{25pt}
                   \setlength{\labelwidth}{20pt}
                  }}
                 {\end{list}
                  \ifthenelse{\equal{\theenumdepth}{1}}
                             {\setcounter{enumi}{0}}{
                  \ifthenelse{\equal{\theenumdepth}{2}}
                             {\setcounter{enumii}{0}}{
                  \ifthenelse{\equal{\theenumdepth}{3}}
                             {\setcounter{enumiii}{0}}{
                  \ifthenelse{\equal{\theenumdepth}{4}}
                             {\setcounter{enumiv}{0}}{
                  \ifthenelse{\equal{\theenumdepth}{5}}
                             {\setcounter{enumv}{0}}{}}}}}
                  \addtocounter{enumdepth}{-1}
                 }
%\renewenvironment{itemize}
%                 {\begin{list}{$\bullet$}
%                  {\setlength{\topsep}{6pt plus 2pt minus2pt}
%                   \setlength{\partopsep}{0pt}
%                   \setlength{\itemsep}{3pt}
%                   \setlength{\parsep}{0pt}
%                  }}{\end{list}
%                 }
%%
\setlength{\topsep}{6pt plus 2pt minus2pt}
\setlength{\partopsep}{0pt}
\setlength{\itemsep}{3pt}
\setlength{\parsep}{0pt}
%%
% The title page heading style
%%
\def\ps@firstpg{\let\@mkboth\@gobbletwo
\def\@evenhead{\raisebox{-30pt}{\stamp}\hfil\crnotice}
\def\@oddhead{\raisebox{-30pt}{\stamp}\hfil\crnotice}
\def\@evenfoot{{\small\textrm\hfil\thepage\hfil}}
\def\@oddfoot{{\small\textrm\hfil\thepage\hfil}}}
%%
\newcommand{\papernoa}{00001}
\newcommand{\partnoa}{1}
\newcommand{\montha}{March}
\newcounter{volnoa}
\setcounter{volnoa}{1}
\newcommand{\partno}[1]
{\renewcommand{\partnoa}{#1}
 \ifthenelse{\equal{#1}{1}}
            {\renewcommand{\montha}{March}}
            {\ifthenelse{\equal{#1}{2}}
                        {\renewcommand{\montha}{June}}
                        {\ifthenelse{\equal{#1}{3}}
                                    {\renewcommand{\montha}{September}}
                                    {\ifthenelse{\equal{#1}{4}}
                                                {\renewcommand{\montha}{December}}
                                                {}
                                    }
                        }
            }
}
\newcommand{\paperno}[1]{\renewcommand{\papernoa}{#1}}
\newcommand{\volno}[1]{\setcounter{volnoa}{#1}}
\newcounter{pubyr}
\newcommand\firstpagea{1}
\newcommand\firstpage[1]{\setcounter{page}{#1}\renewcommand\firstpagea{#1}}
%%
% The copyright notice:
%%
\newcommand\apt{Applied Probability Trust}
\newcommand{\crnotice}
           {\setcounter{pubyr}{\value{volnoa}+\value{yearzero}}
            \raisebox{-30pt}{\smash{\parbox[b]{{\crsize}}
            {\begin{flushright} \small
            \emph{{\journal}}~{\bf {\thevolnoa},}
            \firstpagea--\pageref{theverylastpage}\ ({\thepubyr})\makebox[0pt]{\hspace{2pt}\draft}\\
            \emph{Printed in {\location}}\\
            \Pisymbol{psy}{211}\ \emph{\apt} {\thepubyr}\\
            \end{flushright}}}}\ignorespaces
           }
%%
% Headings for the later pages
%%
\def\ps@myheadings{\let\@mkboth\@gobbletwo
\def\@evenhead{{\small\textrm\thepage{\heade}}\hfill{\small\textrm{\uppercase{\authornamesb}}}\makebox[0pt]{\draft}}
\def\@oddhead{{\mathversion{normal}\small\textit{\shorttitleb}}\hfill{\small\textrm{\heado} \thepage}\makebox[0pt]{\draft}}
\def\@evenfoot{\rm\hfill}
\def\@oddfoot{\rm\hfill}}
%%
\pagestyle{myheadings}
%%
\newcommand{\shorttitlea}{Short title}
\newcommand{\shorttitleb}{Short title}
\newcommand{\shorttitle}[1]{\renewcommand{\shorttitlea}{#1}\renewcommand{\shorttitleb}{#1}}
\newcommand{\authornamesa}{AUTHOR NAMES}
\newcommand{\authornamesb}{AUTHOR NAMES}
\newcommand{\authornames}[1]{\renewcommand{\authornamesa}{#1}\renewcommand{\authornamesb}{\uppercase{#1}}}
%%
% The draft label
%%
\newcommand{\draftmark}
           {\renewcommand{\fboxsep}{3pt}
            \begin{color}{red}
            \smash{\makebox[0pt][l]{\quad\fbox{\Large{$
            \begin{matrix}
            \textsf{\jab\thevolnoa.\partnoa}\\
            \textsf{\papernoa}\end{matrix}$}}}}
            \end{color}
           }
%%
% A proper format for dates (for the stamp)
%%
\renewcommand{\today}
             {\number\day \space \ifcase\month\or
              January\or February\or March\or April\or May\or June\or
              July\or August\or September\or October\or November\or
              December\fi \space \number\year
             }
%%
% Marginal queries
%%
% for the author
%%
\newcommand{\Auquo}[1]
           {\renewcommand{\fboxsep}{3pt}
            \normalmarginpar
            \marginpar{\begin{color}{red}\fbox{\parbox{2.5cm}{\raggedright\sf Author:\\
            #1}}\end{color}}
           }
\newcommand{\Auque}[1]
           {\renewcommand{\fboxsep}{3pt}
            \reversemarginpar
            \marginpar{\begin{color}{red}\fbox{\parbox{2.5cm}{\raggedright\sf Author:\\
            #1}}\end{color}}
           }
%%
% for the Editor
%%
\newcommand{\Edquo}[1]
           {\renewcommand{\fboxsep}{3pt}
            \normalmarginpar
            \marginpar{\begin{color}{red}\fbox{\parbox{2.5cm}{\raggedright\sf Editor:\\
            #1}}\end{color}}
           }
\newcommand{\Edque}[1]
           {\renewcommand{\fboxsep}{3pt}
            \reversemarginpar
            \marginpar{\begin{color}{red}\fbox{\parbox{2.5cm}{\raggedright\sf Editor:\\
            #1}}\end{color}}
           }
%%
% A red box
%%
\newcommand{\redbox}[1]
           {\renewcommand{\fboxsep}{2pt}
            \hspace{-4.8pt}\smash{\begin{color}{red}\framebox{\begin{color}{black}#1\end{color}}\end{color}}\hspace{-2.4pt}\makebox[0pt]{\phantom{#1}}
           }
%%
% The title
%%
\renewcommand{\title}[1]
             {\thispagestyle{firstpg}
              \vspace*{9pt}
              \noindent\fontsize{11}{13}\selectfont
              \textbf{\mathversion{bold}\uppercase{#1}\vspace{13pt}}
             }


%%
% Submission/acceptance date:
%%
% \newcommand{\recd}[2]{\footnotetext[0]{\hspace*{-14.5pt}Received #1; revision received #2.}}




%%
% This abbreviated command should be used in the title to give the correct spacing
%%
\newcommand{\ltsp}[1]{\letterspace to 1.05\naturalwidth{#1}}
%%
% The author/institution:
%%


%%
% The author/institution:
%%
\newcommand{\authorone}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*}$ \textit{#1}}\par}
\newcommand{\authortwo}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{**}$ \textit{#1}}\par}
\newcommand{\authorthree}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{***}$ \textit{#1}}\par}
\newcommand{\authorfour}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{****}$ \textit{#1}}\par}
\newcommand{\authorfive}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*****}$ \textit{#1}}\par}
\newcommand{\authoronetwo}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*~**}$ \textit{#1}}\par}
\newcommand{\authoronethree}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*~***}$ \textit{#1}}\par}
\newcommand{\authoronefour}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*~****}$ \textit{#1}}\par}
\newcommand{\authoronefive}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{*~*****}$ \textit{#1}}\par}
\newcommand{\authortwothree}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{**~***}$ \textit{#1}}\par}
\newcommand{\authortwofour}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{**~****}$ \textit{#1}}\par}
\newcommand{\authortwofive}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{**~*****}$ \textit{#1}}\par}
\newcommand{\authorthreefour}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{***~****}$ \textit{#1}}\par}
\newcommand{\authorthreefive}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{***~*****}$ \textit{#1}}\par}
\newcommand{\authorfourfive}[2][]{\noindent\hspace*{9pt}{\small\textrm{\uppercase{#2}},$^{****~*****}$ \textit{#1}}\par}

%%
% The address
%%
\newcommand{\addressone}[1]{\footnote{\hspace*{-14pt}$^{*}\,$Postal address: #1}\par}
\newcommand{\addresstwo}[1]{\footnote{\hspace*{-14pt}$^{**}\,$Postal address: #1}\par}
\newcommand{\addressthree}[1]{\footnote{\hspace*{-14pt}$^{***}\,$Postal address: #1}\par}
\newcommand{\addressfour}[1]{\footnote{\hspace*{-14pt}$^{****}\,$Postal address: #1}\par}
\newcommand{\addressfive}[1]{\footnote{\hspace*{-14pt}$^{*****}\,$Postal address: #1}\par}
%%
% The 'current' address (in case they've moved)
%%
\newcommand{\curaddone}[1]{\footnote{\hspace*{-14pt}$^{*}\,$Current address: #1}\par}
\newcommand{\curaddtwo}[1]{\footnote{\hspace*{-14pt}$^{**}\,$Current address: #1}\par}
\newcommand{\curaddthree}[1]{\footnote{\hspace*{-14pt}$^{***}\,$Current address: #1}\par}
\newcommand{\curaddfour}[1]{\footnote{\hspace*{-14pt}$^{****}\,$Current address: #1}\par}
\newcommand{\curaddfive}[1]{\footnote{\hspace*{-14pt}$^{*****}\,$Current address: #1}\par}
%%
%  Email address
%%
\newcommand{\email}[1]{\begin{footnotesize}Email address: #1\end{footnotesize}}
\newcommand{\emailone}[1]{\footnote{\hspace*{-14pt}$^{*}\,$Email address: #1}\par}
\newcommand{\emailtwo}[1]{\footnote{\hspace*{-14pt}$^{**}\,$Email address: #1}\par}
\newcommand{\emailthree}[1]{\footnote{\hspace*{-14pt}$^{***}\,$Email address: #1}\par}
\newcommand{\emailfour}[1]{\footnote{\hspace*{-14pt}$^{****}\,$Email address: #1}\par}
\newcommand{\emailfive}[1]{\footnote{\hspace*{-14pt}$^{*****}\,$Email address: #1}\par}

\newcommand{\authoronenoaffil}[1]{\hspace*{9pt}{\small\textrm{\uppercase{#1}}\,$^{*}$}\par}
\newcommand{\authortwonoaffil}[1]{\hspace*{9pt}{\small\textrm{\uppercase{#1}}\,$^{**}$}\par}
\newcommand{\authornone}[2][]{\hspace*{9pt}{\small\textrm{\uppercase{#2}}, \textit{#1}}\par}
\newcommand{\authornonesame}[1]{\hspace*{9pt}{\small\textrm{\uppercase{#1}} \textsc{and}}\par}
\newcommand{\authornonenoaffil}[1]{\hspace*{9pt}{\small\textrm{\uppercase{#1}}}\par}

%%
% The footnotes on the title page
%%
\renewcommand\thefootnote{}
\renewcommand\footnoterule{\noindent\raisebox{2pt}{\rule{42.68pt}{0.4pt}}}
\skip\footins=17.07pt
%%
% The received date
%%
\newcommand{\recd}[2]{\footnotetext[0]{\hspace*{-14.5pt}Submitted #1; accepted #2.}}
\newcommand{\recdnorevise}[1]{\footnotetext[0]{\hspace*{-14.5pt}Received #1.}}
%%
% General footnotes
%%
\newcommand{\footnotenone}[1]{\footnotetext[10]{\hspace*{-14.5pt}#1}\par}
\newcommand{\footnoteone}[1]{\footnotetext[1]{\hspace*{-14.5pt}$^{*}\,$#1}\par}
\newcommand{\footnotetwo}[1]{\footnotetext[2]{\hspace*{-14.5pt}$^{**}\,$#1}\par}
\newcommand{\footnotethree}[1]{\footnotetext[3]{\hspace*{-14.5pt}$^{***}\,$#1}\par}
\newcommand{\footnotefour}[1]{\footnotetext[4]{\hspace*{-14.5pt}$^{****}\,$#1}\par}
\newcommand{\footnotefive}[1]{\footnotetext[5]{\hspace*{-14.5pt}$^{*****}\,$#1}\par}
%%
\renewcommand{\author}{\authorone}
\newcommand{\address}{\addressone}
%%
% The abstract environment
%%
\renewenvironment{abstract}
                 {\vspace{12pt}
                  \begin{center}
                  \begin{minipage}{315.83pt}
                  \small
                  \begin{center}
                  {\bf \abstractname}
                  \end{center}
                  \noindent\ignorespaces
                 }
                 {\end{minipage}\end{center}}
%%
% Keywords
%%
\newcommand{\keywords}[1]
           {\begin{center}
            \begin{minipage}{315.83pt}
            \small
            \noindent \emph{Keywords:}~{\textrm{#1}}
            \end{minipage}
            \end{center}
            \newcommand\keywds{#1}\normalsize
           }
%%
% AMS classes
%%
\newcommand{\amsprimary}[1]
           {\begin{center}
            \begin{minipage}{315.83pt}
            \small
            \noindent 2010 Mathematics Subject Classification:~Primary {\uppercase{#1}}
            \end{minipage}
            \end{center}\par
            \newcommand\mscpri{#1}
            \newcommand\mscsec{}
            \normalsize
           }
%%
\newcommand{\ams}[2]
           {\begin{center}
            \begin{minipage}{315.83pt}
            \small
            \noindent 2010 Mathematics Subject Classification:~Primary {\uppercase{#1}}\\
            \phantom{2010 Mathematics Subject Classification:~}Secondary {\uppercase{#2}}
            \end{minipage}
            \end{center}\par
            \newcommand\mscpri{#1}
            \newcommand\mscsec{#2}
            \normalsize
           }
%%
\newcommand\msc[2]{\ams{#1}{#2}}
\newcommand\mscprimary[1]{\amsprimary{#1}}
%%
% The section headings
%%
\renewcommand{\section}{\makeatletter
\renewcommand{\@seccntformat}[1]{{\csname the##1\endcsname.}\hspace{0.45em}}
\makeatother
\@startsection
{section}%                                            the name
{1}%                                                  the level
{0pt}%                                                the indent
{\baselineskip}%                                      the beforeskip
{0.5\baselineskip}%                                   the afterskip
{\centering\normalsize\bfseries\mathversion{bold}}}%  the style
%%
\renewcommand{\subsection}{\makeatletter
\renewcommand{\@seccntformat}[1]{{\csname the##1\endcsname.}\hspace{0.45em}}
\makeatother
\@startsection
{subsection}%                                         the name
{2}%                                                  the level
{0pt}%                                                the indent
{0.5\baselineskip}%                                   the beforeskip
{0.25\baselineskip}%                                  the afterskip
{\normalsize\bfseries\mathversion{bold}}}%            the style
%%
\renewcommand{\subsubsection}{\makeatletter
\renewcommand{\@seccntformat}[1]{{\rm{\csname the##1\endcsname.}}\hspace{0.45em}}
\makeatother
\@startsection
{subsubsection}%                   the name
{3}%                               the level
{0pt}%                             the indent
{0.5\baselineskip}%                the beforeskip
{-0.25\baselineskip}%              the afterskip
{\normalsize\itshape}}%            the style
%%
%%
% Appendices
%%
\renewcommand{\appendix}{\setcounter{section}{0}\renewcommand{\thesection}{\Alph{section}}
\renewcommand{\section}{\makeatletter
\renewcommand{\@seccntformat}[1]{{\appendixname\ \csname thesection\endcsname.}\hspace{0.45em}}
\makeatother
\@startsection
{section}%                                            the name
{1}%                                                  the level
{0pt}%                                                the indent
{\baselineskip}%                                      the beforeskip
{0.5\baselineskip}%                                   the afterskip
{\centering\normalsize\bfseries\mathversion{bold}}}%  the style
}

%Appendices without titles, therefore, should have no full stop

\newcommand{\notitleappendix}{\setcounter{section}{0}\renewcommand{\thesection}{\Alph{section}}
\renewcommand{\section}{\makeatletter
\renewcommand{\@seccntformat}[1]{{\appendixname\ \csname thesection\endcsname}\hspace{0.45em}}
\makeatother
\@startsection
{section}%                                            the name
{1}%                                                  the level
{0pt}%                                                the indent
{\baselineskip}%                                      the beforeskip
{0.5\baselineskip}%                                   the afterskip
{\centering\normalsize\bfseries\mathversion{bold}}}%  the style
}

%%
% The Acknowledgement(s) section
%%
\newcommand\ackbmk{}
\newcommand\acksbmk{}
\newcommand\ackname{Acknowledgement}
\newcommand\ack{\section*{\ackname\ackbmk}}
\newcommand\acksname{Acknowledgements}
\newcommand\acks{\section*{\acksname\acksbmk}}

\newcommand\fund{\section*{Funding Information}}
\newcommand\Fund{\section*{Funding Information}}

\newcommand\competing{\section*{Competing Interests}}
\newcommand\Competing{\section*{Competing Interests}}

\newcommand\data{\section*{Data}}
\newcommand\Data{\section*{Data}}

\newcommand\supp{\section*{Supplementary material}}
\newcommand\Supp{\section*{Supplementary material}}

%% 
% The bibliography styles
%%
\newcommand\refbmk{}
%%
% for numbered entries
%%
\renewenvironment{thebibliography}[1]
     {\section*{\refname\refbmk}%
      \list{\@biblabel{\@arabic\c@enumiv}}%
           {\settowidth\labelwidth{\@biblabel{#1}}%
            \leftmargin\labelwidth
            \advance\leftmargin\labelsep
            \@openbib@code
            \usecounter{enumiv}%
            \let\p@enumiv\@empty
            \renewcommand\theenumiv{\@arabic\c@enumiv}
            \setlength{\itemsep}{-4truept}
            \footnotesize\frenchspacing}%
      \sloppy
      \clubpenalty4000
      \@clubpenalty \clubpenalty
      \widowpenalty4000%
      \sfcode`\.\@m}
     {\def\@noitemerr
       {\@latex@warning{Empty `thebibliography' environment}}%
      \endlist}
%%
% for name�date references
%%
\newenvironment{harvreferences}
               {\section*{\refname\refbmk}
                \begin{footnotesize}\frenchspacing
                \begin{list}{}{\setlength{\itemsep}{0pt}
                               \setlength{\parsep}{0pt}
                               \setlength{\labelwidth}{0pt}
                               \setlength{\leftmargin}{12pt}
                               \setlength{\labelsep}{0pt}}
                \setlength{\itemindent}{-12pt}
               }{\end{list}\end{footnotesize}}
%%
% for citeable name-date references
%%
\newcommand\harvitem[3]{\item[\Ndef{#1}{#3}\Ddef{#2}{#3}]}
\newcommand\Ndef[2]{\makeatletter\immediate\write\@auxout{\string\newlabel{#2N}{{#1}{\thepage}}}\makeatother}
\newcommand\Ddef[2]{\makeatletter\immediate\write\@auxout{\string\newlabel{#2D}{{#1}{\thepage}}}\makeatother}
\newcommand\citeN[1]{\ref{#1N}}
\newcommand\citeD[2][]{(\ifthenelse{\equal{#1}{}}{\ref{#2D}}{\ref{#2D}, #1})}
\newcommand\citeND[2][]{\citeN{#2} \citeD[#1]{#2}}
\newenvironment{harvbibliography}
     {\section*{\refname\refbmk}%
      \footnotesize\frenchspacing
      \list{}%
           {\setlength{\itemsep}{0pt}
            \setlength{\parsep}{0pt}
            \setlength{\labelwidth}{0pt}
            \setlength{\leftmargin}{12pt}
            \setlength{\labelsep}{0pt}}
            \setlength{\itemindent}{-12pt}
      \sloppy
      \clubpenalty4000
      \@clubpenalty \clubpenalty
      \widowpenalty4000%
      \sfcode`\.\@m}
     {\def\@noitemerr
       {\@latex@warning{Empty `harvbibliography' environment}}%
      \endlist}
%%
% The following commands refer to floats
%%
\renewcommand{\textfraction}{0.1}
\renewcommand{\floatpagefraction}{0.9}
\setlength{\textfloatsep}{10pt plus 2pt minus 2pt}
\setlength{\floatsep}{10pt plus 2pt minus 2pt}
\def\fnum@figure{{\sc\figurename}~\thefigure}
\def\fnum@table{{\sc\tablename}~\thetable}
\newcommand\nocaption{\renewcommand*\captionlabeldelim{.}\caption{}\renewcommand*\captionlabeldelim{:}}
%%
% The following commands are to do with theorem-like environments.
%%
% This bit defines the style
%%
\gdef\th@plain{\normalfont\itshape
               \def\@begintheorem##1##2{\item[\hskip\labelsep
                                        \theorem@headerfont ##1\ {\bf ##2.}] }
               \def\@opargbegintheorem##1##2##3{\item[\hskip\labelsep
                                                \theorem@headerfont ##1\ ##2.]{\upshape(}\emph{##3.}{\upshape)} }
              }
%%
\theoremheaderfont{\normalfont\bfseries}
\theorembodyfont{\itshape} %%%%%%%%%%%%%%%%%%%%%%%
\setlength{\theorempreskipamount}{6pt plus 2pt}
\setlength{\theorempostskipamount}{6pt plus 2pt}
\setlength{\medskipamount}{6pt plus 2pt}
%%
% These are the various environment options, the option
% withinsections determines whether these environments (and
% equations) are numbered within sections or not.
%%
% These are the various available environments


%%
% For Theorem-like environments numbered Theorem 1, Lemma 1, Corollary 1, Propostion 1,...
%%
\newtheorem{theorem}{\noindent Theorem}
\newtheorem{lemma}{\noindent Lemma}
\newtheorem{corollary}{\noindent Corollary}
\newtheorem{proposition}{\noindent Proposition}
\newtheorem{conjecture}{\noindent Conjecture}
\newtheorem{condition}{\noindent Condition}
%%
%  For Theorem-like environments numbered Theorem 1.1, Lemma 1.1, Corollary 1.1, Propostion 2.1,...
%%
\newtheorem{thm}{\noindent Theorem}[section]
\newtheorem{lem}{\noindent Lemma}[section]
\newtheorem{cor}{\noindent Corollary}[section]
\newtheorem{prop}{\noindent Proposition}[section]
\newtheorem{conj}{\noindent Conjecture}[section]
\newtheorem{cond}{\noindent Condition}[section]

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%%
% For Non-Theorem-like environments numbered Definition 1, Assertion 1, Example 1, Remark 1,...
%%
{\theorembodyfont{\rmfamily} \newtheorem{definition}{\noindent Definition}}
{\theorembodyfont{\rmfamily} \newtheorem{assertion}{\noindent Assertion}}
{\theorembodyfont{\rmfamily} \newtheorem{assumption}{\noindent Assumption}}
{\theorembodyfont{\rmfamily} \newtheorem{example}{\noindent Example}}
{\theorembodyfont{\rmfamily} \newtheorem{remark}{\noindent Remark}}
{\theorembodyfont{\rmfamily} \newtheorem{remarks}{\noindent Remarks}}
{\theorembodyfont{\rmfamily} \newtheorem{problem}{\noindent Problem}}
{\theorembodyfont{\rmfamily} \newtheorem{observation}{\noindent Obervation}}
{\theorembodyfont{\rmfamily} \newtheorem{note}{\noindent Note}}
{\theorembodyfont{\rmfamily} \newtheorem{notes}{\noindent Notes}}
%%
% For Non-Theorem-like environments numbered Definition 1.1, Assertion 1.1, Example 1.1, Remark 2.1,...
%%
{\theorembodyfont{\rmfamily} \newtheorem{defn}{\noindent Definition}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{assert}{\noindent Assertion}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{assumpt}{\noindent Assumption}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{ex}{\noindent Example}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{rem}{\noindent Remark}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{rems}{\noindent Remarks}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{prob}{\noindent Problem}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{obs}{\noindent Observation}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{nte}{\noindent Note}[section]}
{\theorembodyfont{\rmfamily} \newtheorem{ntes}{\noindent Notes}[section]}
%%
% To determine whether numbering is within sections or not
%%
\withinsections
%%
% For unnumbered Example, Definition, Remark,...
%%
{\theorembodyfont{\rmfamily} \newenvironment{defnn}{\addvspace{\medskipamount}\noindent\textbf{Definition.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{assertnn}{\addvspace{\medskipamount}\noindent\textbf{Assertion.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{assumptnn}{\addvspace{\medskipamount}\noindent\textbf{Assumption.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{exnn}{\addvspace{\medskipamount}\noindent\textbf{Example.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{remnn}{\addvspace{\medskipamount}\noindent\textbf{Remark.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{remsnn}{\addvspace{\medskipamount}\noindent\textbf{Remarks.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{probnn}{\addvspace{\medskipamount}\noindent\textbf{Problem.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{obsnn}{\addvspace{\medskipamount}\noindent\textbf{Observation.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{notenn}{\addvspace{\medskipamount}\noindent\textbf{Note.}}{\medbreak}}
{\theorembodyfont{\rmfamily} \newenvironment{notesnn}{\addvspace{\medskipamount}\noindent\textbf{Notes.}}{\medbreak}}
%%
% The proof environment (it's a one-item list, really)
%%
\newenvironment{proof}[1][Proof]
               {\par \normalfont \topsep6\p@\@plus2\p@\relax
                \trivlist
                \item[\hspace{17pt}\itshape #1{.}]\ignorespaces
               }{\hfill\ensuremath{\square}\endtrivlist}
%%
%\newenvironment{theorem}{\begin{thm}}{\end{thm}}
%\newenvironment{lemma}{\begin{lem}}{\end{lem}}
%\newenvironment{corollary}{\begin{cor}}{\end{cor}}
%\newenvironment{proposition}{\begin{prop}}{\end{prop}}
%\newenvironment{assumption}{\begin{assumpt}}{\end{assumpt}}
%\newenvironment{definition}{\begin{defn}}{\end{defn}}
%\newenvironment{example}{\begin{ex}}{\end{ex}}
%\newenvironment{remark}{\begin{rem}}{\end{rem}}
%\newenvironment{remarks}{\begin{rems}}{\end{rems}}
%%
%
%%
\renewcommand{\eqref}[1]{(\ref{#1})}
%%
% Various useful definitions
%%
\hyphenpenalty=1000
%%
\chardef\ii="10 % seems to be a dotless i = \i?
%%
\renewcommand{\mid}{\nonscript\,\,|\,\nonscript\,}
%%
\def\var{\mathop{\rm var}\nolimits}    %variance
\def\cov{\mathop{\rm cov}\nolimits}    %covariance
\def\corr{\mathop{\rm corr}\nolimits}  %correlation
\def\support{\mathop{\rm support}\nolimits}  %support
\def\sup{\mathop{\rm sup}\nolimits}  %supremum
\def\card{\mathop{\rm card}\nolimits}  %cardinality
\renewcommand{\mod}[2]{#1\, ({\rm mod}\, #2)} %mod
%%
\newcommand{\rd}{\mathrm{d}} %differential d
\newcommand\sd{\,\rd}        %differential d preceeded by a thin space, when needed
                             %(was \DeclareMathOperator\sd{d\!})
\newcommand{\ri}{\mathrm{i}} %imaginary i
\newcommand{\re}{\mathrm{e}} %exponential e
\DeclareMathOperator\sP{P}   %probability, treated as an operator
\newcommand{\rP}{\mathrm{P}} %probability, when spacing isn't a worry
\newcommand{\kP}{\mathbb{P}} %probability (house style as of 2013)
\newcommand{\kE}{\mathbb{E}} %expectation (house style as of 2013)
\DeclareMathOperator\sE{E}   %expectation, treated as an operator
\newcommand{\rE}{\mathrm{E}} %expectation, when spacing isn't a worry
%%
\newcommand{\trans}{^\top}   %matrix transpose
%%
\renewcommand\emptyset{\varnothing} %fatter empty set symbol
%%
\renewcommand\Re{\operatorname{Re}} %Real part function
\renewcommand\Im{\operatorname{Im}} %Imaginary part function
%%
\newcommand{\cvgpr}{\xrightarrow{\text{\upshape\sc p}}}   %convergence in probability (old style)
\def\mbp{\hbox{\fontsize{5.5}{3.5}\selectfont $\mathbb{P}\ $}}
\newcommand{\cvgp}{\xrightarrow{\mbp}}                    %convergence in probability(2013 onwards style)
\newcommand{\cvgwk}{\xrightarrow{\text{\upshape\sc w}}}   %weak convergence
\newcommand{\cvgdist}{\xrightarrow{\text{\upshape\sc d}}} %convergence in distribution
\newcommand{\eqdist}{\stackrel{\text{\upshape\sc d}}{=}}  %equality in distribution
\newcommand{\cvgvg}{\xrightarrow{\text{\upshape\sc v}}}   %vague convergence
%%
% For accurate alignment in the align environment
%%
\newcommand\jump{\quad\,} %%%%%%%%%% 7/6 quad
%%
%   \, = 3/18 quad, \: = 4/18 quad, \; = 5/18 quad, \,\, = 1/3 quad = #
%%
% For a caligraphic I that looks like a caligraphic I
%%
\newcommand\calI{\mathcal{4}}
%%
% For the soft prime in transcriptions of Russian names
%%
\newcommand\cprime{\char180}
%\newcommand\cprime{'}
%%
% Sorts out the size of (sub)subscripts in small text (in the abstract
% and in figures and tables)
%%
\DeclareMathSizes{9}{9}{7}{5.5}
%%
\newcommand{\nn}{\nonumber}
\newcommand{\qq}{\qquad}
\newcommand{\mrm}[1]{\mathrm{#1}}
\newcommand{\dsty}{\displaystyle}
\newcommand{\et}{\textit{et al.}\ }
\newcommand{\leftshift}[1]{\hspace{#1mm}&\hspace{-#1mm}}
\newcommand{\link}[1]{\quad\text{#1}\quad}
\newcommand{\ui}[1]{\item[\upshape(#1)]}
\newcommand{\qts}[1]{\quad\text{#1~}}
\newcommand{\dint}{\iint}
%%
\newcommand{\balpha}{\boldsymbol{\alpha}}
\newcommand{\bbeta}{\boldsymbol{\beta}}
\newcommand{\bgamma}{\boldsymbol{\gamma}}
\newcommand{\bdelta}{\boldsymbol{\delta}}
\newcommand{\bepsilon}{\boldsymbol{\epsilon}}
\newcommand{\bzeta}{\boldsymbol{\zeta}}
\newcommand{\bfeta}{\boldsymbol{\eta}}
\newcommand{\btheta}{\boldsymbol{\theta}}
\newcommand{\biota}{\boldsymbol{\iota}}
\newcommand{\bkappa}{\boldsymbol{\kappa}}
\newcommand{\blambda}{\boldsymbol{\lambda}}
\newcommand{\bmu}{\boldsymbol{\mu}}
\newcommand{\bnu}{\boldsymbol{\nu}}
\newcommand{\bxi}{\boldsymbol{\xi}}
\newcommand{\bpi}{\boldsymbol{\pi}}
\newcommand{\brho}{\boldsymbol{\rho}}
\newcommand{\bsigma}{\boldsymbol{\sigma}}
\newcommand{\btau}{\boldsymbol{\tau}}
\newcommand{\bupsilon}{\boldsymbol{\upsilon}}
\newcommand{\bphi}{\boldsymbol{\phi}}
\newcommand{\bchi}{\boldsymbol{\chi}}
\newcommand{\bpsi}{\boldsymbol{\psi}}
\newcommand{\bomega}{\boldsymbol{\omega}}
\newcommand{\bvarepsilon}{\boldsymbol{\varepsilon}}
\newcommand{\bvartheta}{\boldsymbol{\vartheta}}
\newcommand{\bvaromega}{\boldsymbol{\varomega}}
\newcommand{\bvarrho}{\boldsymbol{\varrho}}
\newcommand{\bvarsigma}{\boldsymbol{\varsigma}}
\newcommand{\bvarphi}{\boldsymbol{\varphi}}
\newcommand{\bpartial}{\boldsymbol{\partial}}
\newcommand{\bell}{\boldsymbol{\ell}}
\newcommand{\bimath}{\boldsymbol{\imath}}
\newcommand{\bjmath}{\boldsymbol{\jmath}}
%%
\newcommand{\binfty}{\boldsymbol{\infty}}
\newcommand{\bnabla}{\boldsymbol{\nabla}}
\newcommand{\bdot}{\boldsymbol{\cdot}}
%%%%%
% Changes
%%%%%
% `mathdots' added to required packages list 02/04/07. Allows
% the command \iddots, which produces diagonal dots going from
% bottom-left to top-right.
%%%%%
% \mod added 27/10/06
%%%%%
% {ncases} environment added 01/08/06. Requires `empheq' package, added
% to required packages 01/08/06
%%%%%
% psamsfonts options added 25/5/06
%%%%%
% \card, \cvgvg, \qts{}, \dint added 19/4/06
%%%%%
% \sc used in \cvgpr, \cvgwk, \cvgdist, \eqdist instead of \tiny 24/6/04
%%%%%
% \authoronefour added 8/6/04
%%%%%
% \authoronethree and \authortwothree added 17/5/04
%%%%%
% Redefined \pdfinf (added \montha) 4/2/04
%%%%%
% Redefined \ams, \amsprimary, added \msc, \mscprimary 11/9/03
%%%%%
% Added \authornonenoaffil 3/9/03
%%%%%
% Added harvbibliography 24/3/03
%%%%%
% Defined \ind as an operator 5/3/03
%%%%%
% Spacing after December in \today 20/12/02
%%%%%
% Added \Re and \Im 31/10/02
%%%%%
% Added \nocaption 18/10/02
%%%%%
% Added nofontinfo option to mathtime 16/10/02
%%%%%
% Added \cprime 14/10/02
%%%%%
% Added \upshape to \makelabel 11/10/02
%%%%%
% Added option [A] to enumerate
% changed skip from \small to \med in lists 4/10/02
%%%%%
% moved \theoremheaderfont, etc. to preceed definitions
% of theorem-like environments
% increased space in \mid 1/8/02
%%%%%
% added i, a, I, 1, b options to {enumerate} 29/5/02
%%%%%
% added \calI = \mathcal{4}
%%%%%
% redefined {enumerate} 2/5/02
%%%%%
%
%%%%%
