# FLOATING-POINT checks for Prop nearcentral (w_eps shape) and the barrier proofs' elementary bounds.
import numpy as np
bad = 0
for e in np.linspace(0.001, 0.999, 300):
    mu = np.linspace(0, 3, 6001)
    w = np.arccos(np.minimum(1, mu-e)) - np.arccos(np.minimum(1, mu+e))
    bad += np.any(w < -1e-12) + np.any(w > 2*np.arcsin(np.sqrt(e))+1e-12)
    i = mu <= 1-e
    bad += np.any(np.diff(w[i]) < -1e-12) + np.any(np.diff(w[~i]) > 1e-12)
y = np.linspace(0, 1, 100001); bad += np.any(2*np.arcsin(y) > np.pi*y+1e-15)
# Cor barrier: f(1-c0) <= 2e/sqrt(1-(1-c0/2)^2) for e<c0/2
for c0 in np.linspace(0.01, 0.99, 99):
    for e in np.linspace(1e-4, c0/2*0.999, 50):
        f = np.arccos(1-c0-e)-np.arccos(1-c0+e)
        bad += f > 2*e/np.sqrt(1-(1-c0/2)**2)+1e-12
print("FLOAT barrier checks, violations:", bad)
