# FLOATING POINT: test Sum_m Phi_m >= 2 pi on tau in [-pi/6,pi/6]^3, where for vertex m (pair (tau_m,tau_{m+1}),
# with tau_4=-tau_1), Phi_m = max(R(a)+R(-b), R(b)+R(-a)), R(t)=arccos(1/2-sin t).
import numpy as np
P=np.pi
def R(t): return np.arccos(np.clip(0.5-np.sin(t),-1,1))
def Phi(a,b): return np.maximum(R(a)+R(-b),R(b)+R(-a))
n=81; g=np.linspace(-P/6,P/6,n)
x,y,z=np.meshgrid(g,g,g,indexing='ij')
S=Phi(x,y)+Phi(y,z)+Phi(z,-x)-2*P
i=np.unravel_index(np.argmin(S),S.shape)
print('FLOATING POINT grid %d^3: min(Sum Phi - 2pi)=%.6f at tau(deg)=%s'%(n,S.min(),np.degrees([g[i[0]],g[i[1]],g[i[2]]])))
# also along diagonal-type lines
for t in np.linspace(0,P/6,7):
    print('%.1f deg: (t,t,t) %.5f  (t,0,-t) %.5f  (t,t,-t) %.5f'%(np.degrees(t),Phi(t,t)+Phi(t,t)+Phi(t,-t)-2*P,Phi(t,0)+Phi(0,-t)+Phi(-t,-t)-2*P,Phi(t,t)+Phi(t,-t)+Phi(-t,-t)-2*P))
