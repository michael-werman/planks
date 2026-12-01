# FLOATING POINT dry run of the certificate design (units: pi/6).  Coordinates a1,a2 in [0,8], a3=6-a1-a2; t1,t2,t3 in [-4,4].
# Discards: infeasible; Lemma BC (two adjacent caps with tau>=1 on the whole box); boxes inside N_center or N_eq
# (local lemmas); worst-corner triple test.
import numpy as np, sys, time
U=np.pi/6
def R(t):  # t in units, returns units ; -inf if cap empty
    return np.arccos(0.5-np.sin(t*U))/U if t>=-1 else -np.inf
def cap_lo(tlo,thi,j):
    j%=6; return tlo[j] if j<3 else -thi[j-3]
def run(wc,we,maxdepth):
    stack=[((0.,0.,-4.,-4.,-4.),(8.,8.,4.,4.,4.),0)]; n=dict(inf=0,bc=0,cen=0,eq=0,tri=0,fail=0); t0=time.time(); md=0
    F=[]
    while stack:
        lo,hi,d=stack.pop(); md=max(md,d)
        a1l,a2l,*tl=lo; a1h,a2h,*th=hi
        alo=[a1l,a2l,max(0.,6-a1h-a2h)]; ahi=[a1h,a2h,6-a1l-a2l]
        def mind(l1,h1,l2,h2): return max(0.,l1-h2,l2-h1)
        if ahi[2]<0 or mind(tl[1],th[1],tl[0],th[0])>ahi[0] or mind(tl[2],th[2],tl[1],th[1])>ahi[1] or mind(tl[0],th[0],-th[2],-tl[2])>ahi[2]:
            n['inf']+=1; continue
        caps=[cap_lo(tl,th,j) for j in range(6)]
        if any(caps[j]>=1 and caps[(j+1)%6]>=1 for j in range(6)): n['bc']+=1; continue
        if all(abs(x-2)<=wc for x in alo+ahi) and all(abs(x)<=wc for x in tl+th): n['cen']+=1; continue
        if all(abs(x-2)<=we for x in alo+ahi) and (all(abs(tl[i]-s)<=we and abs(th[i]-s)<=we for i,s in enumerate((1,-1,1))) or all(abs(tl[i]-s)<=we and abs(th[i]-s)<=we for i,s in enumerate((-1,1,-1)))):
            n['eq']+=1; continue
        r=[R(c) for c in caps]; ok=False
        for c in range(6):
            r0,r1,r2=r[(c-1)%6],r[c],r[(c+1)%6]
            if min(r0,r1,r2)==-np.inf: continue
            A1=ahi[(c-1)%3]; A2=ahi[c%3]
            if r0+r1>=A1 and r1+r2>=A2 and r0+r2>=A1+A2: ok=True; break
        if ok: n['tri']+=1; continue
        if d>=maxdepth: n['fail']+=1; F.append((lo,hi)); continue
        w=[hi[i]-lo[i] for i in range(5)]; i=int(np.argmax(w)); m=(lo[i]+hi[i])/2
        l2=list(lo); h2=list(hi); l2[i]=m; h2[i]=m
        stack.append((tuple(l2),hi,d+1)); stack.append((lo,tuple(h2),d+1))
    print('FLOATING POINT design dry run wc=%g we=%g: %s, max depth %d, %.1fs'%(wc,we,n,md,time.time()-t0))
    return F
if __name__=='__main__':
    F=run(float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
    for lo,hi in F[:10]: print(np.round(lo,4),np.round(hi,4))
