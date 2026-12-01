# FLOATING POINT: margin of (B)_2 in the reduced problem.
# a>=max(|b|,|c|), b,c in [-pi/6,pi/6], a<=pi/2. Upper bound for alpha_2 from S_1<0, S_2>=S_6, (V), sum=pi:
# U = min(pi-R(b)-R(-c), pi-(a-b)-max(a+c, a-b+R(-b)-R(c))). margin = R(b)+R(c)-U.
import numpy as np
P=np.pi
def R(t): return np.arccos(np.clip(0.5-np.sin(t),-1,1))
n=301; g=np.linspace(-P/6,P/6,n)
b,c=np.meshgrid(g,g,indexing='ij')
a=np.maximum(np.abs(b),np.abs(c))
U=np.minimum(P-R(b)-R(-c), P-(a-b)-np.maximum(a+c,a-b+R(-b)-R(c)))
M=R(b)+R(c)-U
i=np.unravel_index(np.argmin(M),M.shape)
print('FLOATING POINT min margin %.5f at b=%.4f c=%.4f (a=max)'%(M.min(),b[i],c[i]))
# conditions separately
c1=2*R(b)+(R(c)+R(-c))-P; c2=(R(b)+R(-b))+2*(a-b)-P; c3=R(b)+R(c)+2*a+c-b-P
mm=np.maximum(np.maximum(c1,c2),c3); j=np.unravel_index(np.argmin(mm),mm.shape)
print('min of max(cond1,cond2,cond3) %.5f at b=%.4f c=%.4f'%(mm.min(),b[j],c[j]))
mm2=np.maximum(c1,c2); j=np.unravel_index(np.argmin(mm2),mm2.shape)
print('min of max(cond1,cond2) %.5f at b=%.4f c=%.4f'%(mm2.min(),b[j],c[j]))
