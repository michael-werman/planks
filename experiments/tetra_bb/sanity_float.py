"""FLOATING POINT sanity checks of tbb_float.py against ../simplex_d3/rho_fast.py."""
import sys, math, numpy as np
sys.path.insert(0, '../simplex_d3'); sys.path.insert(0, '.')
import rho_fast as RF
import tbb_float as T
rng = np.random.default_rng(0)
mx = 0
for _ in range(300):
    P = rng.normal(size=(4, 3)); P /= np.maximum(1, np.linalg.norm(P, axis=1))[:, None]
    U, m = RF.facets(P)
    r1 = RF.rho_planes(U, m)
    v, x = T.best_witness(U[None], m[None], np.zeros((1, 4)))
    mx = max(mx, abs(v[0] - r1))
print('witness KKT vs rho_fast, max diff', mx)
# pencil
s = T.S
U = np.array([[math.cos(k*math.pi/4), math.sin(k*math.pi/4), 0] for k in range(4)])
m = np.zeros(4)
best, L = T.test_win(U[None], m[None], np.zeros((1, 4)), np.zeros((1, 4)))
print('pencil G2 slack', best, 'expected sqrt2 s =', math.sqrt(2)*s)
v, x = T.best_witness(U[None], m[None], np.zeros((1, 4)))
print('pencil rho', v, s)
# infeasibility: regular-tetrahedron normals at offset 2/3 (faces of a big tetra) -> vertices outside
A = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/math.sqrt(3)
sl, t, lam = T.test_inf(A[None], np.full((1,4), 2/3), np.zeros((1,4)), np.zeros((1,4)))
print('inf slack (should be >0):', sl)
sl, t, lam = T.test_inf(A[None], np.full((1,4), 1/3), np.zeros((1,4)), np.zeros((1,4)))
print('inf slack inscribed regular (should be <=0 ~ 0):', sl)
