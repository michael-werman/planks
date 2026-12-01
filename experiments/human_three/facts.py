# FLOATING POINT checks of the one-variable facts used in the hand proof (NOTES.md Section 3).
import numpy as np
P=np.pi
R=lambda t: np.arccos(0.5-np.sin(t))
t=np.linspace(-P/6+1e-7,P/2-1e-7,200001)
w=0.5-np.sin(t)
Rpp_formula=-(1-w*np.sin(t))/(2*(1-w**2)**1.5)
h=1e-5; Rpp_num=(R(t[1:-1]+h)-2*R(t[1:-1])+R(t[1:-1]-h))/h**2
m=(t[1:-1]>-P/6+1e-3)&(t[1:-1]<P/2-1e-3)
print('R\'\' formula vs finite differences, max rel err: %.2e'%np.max(np.abs(Rpp_formula[1:-1][m]-Rpp_num[m])/np.abs(Rpp_num[m])))
print('max of R\'\' on (-pi/6,pi/2): %.4f (must be <0)'%Rpp_formula.max())
print('R(-pi/10)-pi/5 = %.2e ; R(pi/10)-2pi/5 = %.5f (>=0)'%(R(-P/10)-P/5,R(P/10)-2*P/5))
s=np.linspace(0,P/6,100001)
print('min_{[0,pi/6]} 2R(s)+R(-s)-pi = %.3e'%(2*R(s)+R(-s)-P).min())
g=lambda x:R(x)+R(-x)
print('g(pi/10)-3pi/5 = %.5f'%(g(P/10)-3*P/5))
b=np.linspace(0,P/10,10001); G=np.linspace(P/10,P/6,10001)
print('chord bounds: min R(-b)-(pi/3-4b/3) = %.2e ; min g(G)-(3pi/5-1.5(G-pi/10)) = %.2e ; min g(b)+2b-(2pi/3+4b/3) = %.2e'%(
 (R(-b)-(P/3-4*b/3)).min(), (g(G)-(3*P/5-1.5*(G-P/10))).min(), (g(b)+2*b-(2*P/3+4*b/3)).min()))
bb=np.linspace(P/10,P/6,10001); print('min_{[pi/10,pi/6]} g(b)+4b-pi = %.4f'%(g(bb)+4*bb-P).min())
