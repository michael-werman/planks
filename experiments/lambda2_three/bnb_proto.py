# FLOATING POINT prototype of a monotone branch-and-bound in (alpha1,alpha2,tau1,tau2,tau3) to estimate box counts.
# A box is closed if some triple c succeeds at its worst corner (radii minimal, angles maximal), or the box is infeasible.
import numpy as np, sys, time
P=np.pi
def R(t): return np.arccos(0.5-np.sin(t)) if t>=-P/6 else -np.inf
# triple c: caps (c-1,c,c+1) ; cap j has tau_j with tau_{j+3}=-tau_j ; sign of tau index for cap j: j%6 -> (line j%3, sign +1 if j%6<3 else -1)
def cap_tau_lo(tlo,thi,j):
    j%=6; i=j%3
    return tlo[i] if j<3 else -thi[i]
def ok_box(alo,ahi,tlo,thi):
    # alo/ahi: 3 angles intervals (alpha3 derived), tlo/thi 3 tau intervals
    for c in range(6):
        r=[R(cap_tau_lo(tlo,thi,c+d)) for d in (-1,0,1)]
        if min(r)==-np.inf: continue
        a1=ahi[(c-1)%3]; a2=ahi[c%3]
        if r[0]+r[1]>=a1 and r[1]+r[2]>=a2 and r[0]+r[2]>=a1+a2: return True
    return False
def infeasible(alo,ahi,tlo,thi):
    # interval check of |tau2-tau1|<=a1, |tau3-tau2|<=a2, |tau1+tau3|<=a3
    def mindist(lo1,hi1,lo2,hi2):  # min |u-v|
        return max(0,lo1-hi2,lo2-hi1)
    if mindist(tlo[1],thi[1],tlo[0],thi[0])>ahi[0]: return True
    if mindist(tlo[2],thi[2],tlo[1],thi[1])>ahi[1]: return True
    if mindist(tlo[0],thi[0],-thi[2],-tlo[2])>ahi[2]: return True
    if alo[2]>ahi[2] or ahi[2]<=0: return True
    return False
def excluded(alo,ahi,tlo,thi,eps):
    # boxes inside eps-neighbourhoods (sup norm) of the two equality points (and symmetric copies) are left to local lemmas
    pts=[(np.array([P/3]*3),np.zeros(3)),(np.array([P/3]*3),np.array([P/6,-P/6,P/6])),(np.array([P/3]*3),np.array([-P/6,P/6,-P/6]))]
    for a,t in pts:
        if all(alo[i]>=a[i]-eps and ahi[i]<=a[i]+eps for i in range(3)) and all(tlo[i]>=t[i]-eps and thi[i]<=t[i]+eps for i in range(3)):
            return True
    return False
def run(eps,maxdepth=40):
    stack=[(np.array([0,0.]),np.array([P,P]),np.array([-P/2]*3),np.array([P/2]*3),0)]
    closed=0; excl=0; failed=0; t0=time.time(); maxd=0
    while stack:
        a12lo,a12hi,tlo,thi,d=stack.pop()
        alo=np.r_[a12lo,P-a12hi.sum()]; ahi=np.r_[a12hi,P-a12lo.sum()]
        alo[2]=max(alo[2],0)
        if a12lo.sum()>=P or infeasible(alo,ahi,tlo,thi): closed+=1; continue
        if ok_box(alo,ahi,tlo,thi): closed+=1; continue
        if excluded(alo,ahi,tlo,thi,eps): excl+=1; continue
        if d>=maxdepth: failed+=1; continue
        maxd=max(maxd,d)
        # split widest coordinate
        w=np.r_[a12hi-a12lo,thi-tlo]; i=int(np.argmax(w))
        for half in (0,1):
            l1,h1,l2,h2=a12lo.copy(),a12hi.copy(),tlo.copy(),thi.copy()
            if i<2:
                m=(l1[i]+h1[i])/2
                if half: l1[i]=m
                else: h1[i]=m
            else:
                k=i-2; m=(l2[k]+h2[k])/2
                if half: l2[k]=m
                else: h2[k]=m
            stack.append((l1,h1,l2,h2,d+1))
        if (closed+excl)%200000==0: print('progress',closed,excl,len(stack),time.time()-t0,flush=True)
    print('FLOATING POINT prototype eps=%g: closed %d, excluded %d, failed(maxdepth) %d, max depth %d, %.1fs'%(eps,closed,excl,failed,maxd,time.time()-t0))
run(float(sys.argv[1]) if len(sys.argv)>1 else 0.1, int(sys.argv[2]) if len(sys.argv)>2 else 30)

def failures(eps,maxdepth):
    stack=[(np.array([0,0.]),np.array([P,P]),np.array([-P/2]*3),np.array([P/2]*3),0)]; F=[]
    while stack:
        a12lo,a12hi,tlo,thi,d=stack.pop()
        alo=np.r_[a12lo,P-a12hi.sum()]; ahi=np.r_[a12hi,P-a12lo.sum()]; alo[2]=max(alo[2],0)
        if a12lo.sum()>=P or infeasible(alo,ahi,tlo,thi) or ok_box(alo,ahi,tlo,thi) or excluded(alo,ahi,tlo,thi,eps): continue
        if d>=maxdepth: F.append(np.r_[(alo+ahi)/2,(tlo+thi)/2]); continue
        w=np.r_[a12hi-a12lo,thi-tlo]; i=int(np.argmax(w))
        for half in (0,1):
            l1,h1,l2,h2=a12lo.copy(),a12hi.copy(),tlo.copy(),thi.copy()
            if i<2:
                m=(l1[i]+h1[i])/2
                if half: l1[i]=m
                else: h1[i]=m
            else:
                k=i-2; m=(l2[k]+h2[k])/2
                if half: l2[k]=m
                else: h2[k]=m
            stack.append((l1,h1,l2,h2,d+1))
    return np.array(F)
