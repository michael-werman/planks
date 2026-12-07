# EXACT (sympy, gamma at half-integers is exact) checks for Remark rem:flats-lower and Theorem (a)/(b) constants.
import sympy as sp
pi = sp.pi
def omega(k): return pi**sp.Rational(k,2)/sp.gamma(sp.Rational(k,2)+1)
def gexpr(d,j): return sp.gamma(sp.Rational(j,2))*sp.gamma(sp.Rational(d-j,2)+1)/sp.gamma(sp.Rational(d,2))
bad=[]
for d in range(2,41):
    for j in range(1,d):
        # omega_d/(omega_j omega_{d-j}) == (j/d) * gexpr  (claimed for 2<=j<=d-2; check all j)
        assert sp.simplify(omega(d)/(omega(j)*omega(d-j)) - sp.Rational(j,d)*gexpr(d,j)) == 0
        g = sp.nsimplify(gexpr(d,j))
        if j==1:
            assert sp.simplify(g-1) > 0, (d,j)          # "for j=1 the Gamma expression exceeds 1"
        if j==d-1 and d>=4:
            assert sp.simplify(g-1) < 0, (d,j)          # "for j=d-1, d>=4, below 1"
        if 2<=j<=d-2:
            if not sp.simplify(g-1) <= 0: bad.append((d,j,g))  # beta<=1 forced by one central flat with rho=1
        # constant of (a) for the ball is < beta (improvement) for every j
        beta = 1 if j in (1,d-1) else g
        assert sp.simplify(omega(d)/(omega(j)*omega(d-j)) - beta) < 0, (d,j)
print("gexpr at d=3,j=2:", gexpr(3,2))
print("beta>1 cases for 2<=j<=d-2 (should be none):", bad)
# U_{d,d-1} = (2d)^d
for d in range(2,12):
    j=d-1; U = sp.sqrt(d-j)*((d-j+1)*(j+1))**sp.Rational(j+1,d-j)
    assert U == (2*d)**d
print("U_{d,d-1}=(2d)^d: OK")
# lower-bound constants in eq:flats-bounds vs U (sanity: lower <= upper), d<=12
for d in range(3,13):
    for j in range(1,d-1):
        beta = 1 if j==1 else gexpr(d,j)
        lo = (sp.factorial(j+1)*beta)**sp.Rational(1,d-j)
        U = sp.sqrt(d-j)*((d-j+1)*(j+1))**sp.Rational(j+1,d-j)
        assert sp.N(lo,30) < sp.N(U,30)
print("lower<=upper in (flats-bounds): OK (numerical comparison at 30 digits of exact expressions)")
