import re,sys
t=open(sys.argv[1]).read()
body=re.sub(r'(?<!\\)%.*','',t)
labels=re.findall(r'\\label\{([^}]+)\}',body)
refs=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',body)
cites=[c.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',body) for c in g.split(',')]
bib=re.findall(r'\\bibitem\{([^}]+)\}',body)
print("dup labels",[l for l in set(labels) if labels.count(l)>1])
print("undefined refs",sorted(set(refs)-set(labels)))
print("unreferenced labels",sorted(set(labels)-set(refs)))
print("uncited bib",sorted(set(bib)-set(cites)))
print("missing bib",sorted(set(cites)-set(bib)))
# first use order of bib
order=[]
for c in cites:
    if c not in order: order.append(c)
print(order)
