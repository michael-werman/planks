# FLOATING-POINT: value of max_k min_j F^j_k at the three t of rem:boundary
import math
sig = lambda u: math.sin(math.pi*u)
def Fs(t, k):
    a = t[k % 6]
    return [sig(a/2)*sig(a/2 + t[(k+1)%6] + t[(k+2)%6]), sig(a/2)*sig(a/2 + t[(k-1)%6] + t[(k-2)%6]),
            sig(a/2 + t[(k-1)%6])*sig(a/2 + t[(k+1)%6])]
for t in ([1/3,0,1/3,0,1/3,0], [1/6]*6, [1/3,1/6,1/6,1/3,0,0]):
    print(t, max(min(Fs(t, k)) for k in range(6)))
