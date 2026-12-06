# FLOATING POINT stress test of the parametric decision tree (constraint set is a superset of realisable data).
import math, random, sys
exec(open('indep_verify_tree2.py').read().split('# --- geometry')[0])
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
fails=0; labs={}
for it in range(N):
    x=[random.random()**random.choice([1,2,3]) for _ in range(3)]; s=sum(x); g=[PI*v/s for v in x]
    if min(g)<=0: continue
    sc=random.choice([1,0.5,0.2,0.05])
    th=[random.uniform(-PI/2,PI/2)*sc for _ in range(3)]
    if random.random()<0.2: th[random.randrange(3)]=0.0
    if not all(abs(th[(i+1)%3]+th[(i+2)%3])<=g[i] for i in range(3)): continue
    (V,s_),lab=tree(g,th); labs[lab]=labs.get(lab,0)+1
    if not ok(g,th,V,s_,1e-12): fails+=1; print('FAIL',lab,g,th,reg_conds(g,th,V,s_))
print('fails',fails); print(labs)
