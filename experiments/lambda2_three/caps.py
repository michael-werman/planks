# FLOATING POINT. Cap formulation.  Lines with unit normals u_j=e(psi_j), j=1..6, u_{j+3}=-u_j, psi_{j+1}-psi_j=alpha_j
# (alpha indices mod 3, triangle angles), offsets: L_j={x.u_j = -sin tau_j}, tau_{j+3}=-tau_j.
# Vertices in the closed disc <=> |tau_{j+1}-tau_j| <= alpha_j.   Cap_j = {theta: cos(theta-psi_j) - (-sin tau_j) >= 1/2}
# = arc of radius R(tau_j)=arccos(1/2-sin tau_j) about psi_j (empty if tau_j<-pi/6).
# Triple c (caps c-1,c,c+1) has a common point <=> all three nonempty and
#   A: R_{c-1}+R_c >= alpha_{c-1},  B: R_c+R_{c+1} >= alpha_c,  C: R_{c-1}+R_{c+1} >= alpha_{c-1}+alpha_c.
import numpy as np
P=np.pi
def R(t): return np.arccos(0.5-np.sin(t)) if t>=-P/6 else -np.inf
def taus(t3): t=list(t3); return t+[-x for x in t]
def alph(a3,j): return a3[j%3]
def triple(a3,t3,c):
    t=taus(t3); r=[R(t[(c+d)%6]) for d in (-1,0,1)]
    if min(r)==-np.inf: return -1.0
    A=r[0]+r[1]-alph(a3,c-1); B=r[1]+r[2]-alph(a3,c); C=r[0]+r[2]-alph(a3,c-1)-alph(a3,c)
    return min(A,B,C)
def triple_parts(a3,t3,c):
    t=taus(t3); r=[R(t[(c+d)%6]) for d in (-1,0,1)]
    return r, (r[0]+r[1]-alph(a3,c-1), r[1]+r[2]-alph(a3,c), r[0]+r[2]-alph(a3,c-1)-alph(a3,c))
def feasible(a3,t3):
    t=taus(t3); return all(abs(t[(j+1)%6]-t[j])<=alph(a3,j)+1e-15 for j in range(6))
def from_b(b):
    # b = half-arcs; alpha_j=b_j+b_{j+3}; T_j=b_j+b_{j+1}+b_{j+2}=pi/2+tau_j ; psi indexing: cap j <-> chord j forward arc.
    a3=[b[j]+b[j+3] for j in range(3)]; t3=[b[j]+b[(j+1)%6]+b[(j+2)%6]-P/2 for j in range(3)]; return a3,t3
if __name__=='__main__':
    # consistency with the gap criterion: gap k <-> triple c=k-1
    from gap_conditions import slacks
    rng=np.random.default_rng(0); bad=0
    for _ in range(20000):
        a=rng.random(6)**rng.choice([1,2,4]); b=P*a/a.sum(); a3,t3=from_b(b)
        assert feasible(a3,t3)
        for k in range(6):
            s=slacks(b,k); g=np.isfinite(s).all() and s.min()>=0
            h=triple(a3,t3,k-1)>=0
            if g!=h and abs(triple(a3,t3,k-1))>1e-9: bad+=1
    print('FLOATING POINT: gap criterion vs cap-triple criterion, disagreements:',bad)
