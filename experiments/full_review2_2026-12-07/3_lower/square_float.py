# FLOATING-POINT check of rem:square: grid estimate of rho for the square (+-h,+-h).
import numpy as np
h = 1/np.sqrt(10+4*np.sqrt(2))
th = np.linspace(0, 2*np.pi, 200001); g = np.linspace(-1,1,1201)
X, Y = np.meshgrid(g, g); m = X**2+Y**2 <= 1
P = np.r_[np.c_[X[m], Y[m]], np.c_[np.cos(th), np.sin(th)]]
D = np.min(np.stack([abs(P[:,0]-h), abs(P[:,0]+h), abs(P[:,1]-h), abs(P[:,1]+h),
                     abs(P[:,1]-P[:,0])/np.sqrt(2), abs(P[:,1]+P[:,0])/np.sqrt(2)]), axis=0)
print("h =", h, " grid max min-dist =", D.max(), " at", P[D.argmax()])
