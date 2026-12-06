# FLOATING POINT: literal decision tree of Section 5 on random admissible data
import math,random,sys
sys.path.insert(0,'.')
P=math.pi
exec(open('ref_indep_float.py').read().split('def e(t)')[0])
def perm_systems(lab):  # lab maps new names->old; returns systems in old naming
    pass
def tree(A,B,C,ta,tb,tc):
    # returns set of candidate systems (in current labels) claimed
    th=[ta,tb,tc]
    if all(x>=0 for x in th): return ('T',)
    if all(x<=0 for x in th): return ('T-',)
    neg=sum(x<0 for x in th)
    return ('N',) if neg==1 else ('N-',)
fails=0;cnt={}
def check(A,B,C,ta,tb,tc):
    global fails
    S=systems(A,B,C,ta,tb,tc)
    if not any(S.values()):
        fails+=1; print("FAIL",A,B,C,ta,tb,tc)
    # specific branch claims in case N-III (most delicate), labels: theta_a<0
    if ta<0<=tb and tc>=0 and A<P/3<B and A<P/3<C:
        p,q,eta=tb,tc,-ta
        if p<=P/6 and q<=P/6 and not S['EA']:
            if eta>=max(p,q): k='ii';ok=S['WB'] or S['WC']
            elif eta<=min(p,q): k='iii';ok=S['EB'] or S['EC']
            elif p<eta<q: k='iv';ok=S['EB'] or S['WC']
            else: k='v';ok=S['EC'] or S['WB']
            cnt[k]=cnt.get(k,0)+1
            if not ok: fails+=1;print("branch fail",k,A,B,C,ta,tb,tc)
random.seed(7)
N=int(sys.argv[1]) if len(sys.argv)>1 else 400000
for it in range(N):
    while True:
        A=random.uniform(0,P);B=random.uniform(0,P-A);C=P-A-B
        if random.random()<0.5:  # bias to N-III region
            A=random.uniform(0,P/3);B=random.uniform(P/3,2*P/3-0) ;C=P-A-B
            if not(C>P/3): continue
        sc=random.choice([1,0.3,0.05])
        th=[random.uniform(-P/2,P/2)*sc for _ in range(3)]
        if random.random()<0.5: th[0]=-abs(th[0]);th[1]=abs(th[1]);th[2]=abs(th[2])
        ta,tb,tc=th
        if abs(ta+tb)<=C and abs(tb+tc)<=A and abs(tc+ta)<=B and min(A,B,C)>0: break
    check(A,B,C,ta,tb,tc)
print("fails",fails,"N-III branch counts",cnt)
