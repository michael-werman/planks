# EXACT check (Fractions/ints) of Lemma chart-sumset and of the divided-difference coefficients
# used in Prop flats-constr.
from fractions import Fraction as Fr
from itertools import product
import random
random.seed(1)

def sumset_check(j, m, M):
    nu = Fr(M**(j+1)-1, 2)
    G = list(product(range(M), repeat=m-1))
    B = [[tuple([Fr(g[h])-nu for h in range(m-1)]+[nu]) for g in G]]
    for l in range(1, j+1):
        B.append([tuple([Fr(M**l*g[h]) for h in range(m-1)]+[Fr(0)]) for g in G])
    S = {tuple([Fr(0)]*m)}
    for Bl in B:
        S = {tuple(a+b for a,b in zip(s,x)) for s in S for x in Bl}
    X = [Fr(k)-nu for k in range(M**(j+1))]
    target = {tuple(list(xi)+[nu]) for xi in product(X, repeat=m-1)}
    assert S == target, (j,m,M)
    # multiplicity: number of transversals equals size of target (bijection)
    assert len(G)**(j+1) == len(target)
    # grid approximation: random rational p in [-1,1]^{m-1}
    Xs = sorted(x/nu for x in X)
    assert Xs[0] == -1 and Xs[-1] == 1
    assert all(Xs[i+1]-Xs[i] == 1/nu for i in range(len(Xs)-1))
    for _ in range(200):
        p = [Fr(random.randint(-10**6,10**6),10**6) for _ in range(m-1)]
        best = [min(abs(ph-x) for x in Xs) for ph in p]
        assert max(best) <= 1/(2*nu)
        assert sum(b*b for b in best) <= Fr(m-1, 4)/nu**2
    return True

for (j,m,M) in [(1,2,2),(1,2,3),(1,3,2),(1,3,3),(2,2,2),(2,3,2),(2,3,3),(3,2,2),(1,4,2),(2,4,2),(3,3,2)]:
    sumset_check(j,m,M)
print("sumset lemma: OK")

# divided differences: c_l = 1/prod_{l'!=l}(l-l'), sum c_l l^k = 0 for k<j, nonzero for k=j
for j in range(1, 9):
    c = []
    for l in range(j+1):
        p = 1
        for lp in range(j+1):
            if lp != l: p *= (l-lp)
        c.append(Fr(1,p))
    for k in range(j):
        assert sum(c[l]*Fr(l)**k for l in range(j+1)) == 0
    assert sum(c[l]*Fr(l)**j for l in range(j+1)) == 1
    # t_l = (l,...,l^{j-1}) affinely span R^{j-1}: rank of differences t_l - t_0 is j-1
    import sympy
    if j >= 2:
        Mtx = sympy.Matrix([[Fr(l)**e - 0**e for e in range(1,j)] for l in range(1,j+1)])
        assert Mtx.rank() == j-1
print("divided differences / Vandermonde: OK")
