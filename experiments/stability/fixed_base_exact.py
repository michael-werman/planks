"""EXACT (sympy, symbolic), not a certificate: computation for Theorem E6.3(b) (NOTES.md 2.13): the fixed-base cluster
p_k = (b x_k, L Re 1/(i - x_k), L Im 1/(i - x_k)), x_k = -cot((2k+1)pi/8), k = 0..3, b > 0 fixed, L -> 0.

For each facet F (triple of vertices) it computes, exactly:
  * the unit normal U_F(L) (its sign is the orientation of the cross product (p_j - p_i) x (p_k - p_i); the sign is
    immaterial for the proof) and its limit U_F^0 = U_F(0);
  * the derivative dU_F/dL at L = 0 (finite, so |U_F(L) - U_F^0| = O(L));
  * the offset C_F(L) = <p_k, U_F(L)> and c_F^0 = lim C_F / L;
and ASSERTS (round 11): n/(bL) is a polynomial in L; n(0) != 0 and lies in E-perp; every vertex of F lies on the
plane of F; C_F(0) = 0 and C_F(L) = c_F^0 L + O(L^2) (series); and that the four limit normals U_F^0 lie in E-perp = span(e2, e3) and, up to sign and order, form a regular
4-pencil (consecutive angles pi/4), and that some c_F^0 is nonzero. Also checks the four vertices are affinely
independent for L != 0 (determinant is a nonzero multiple of L^2).
Command: python3 fixed_base_exact.py      (exact arithmetic; b is kept symbolic, b > 0)
"""
import itertools
import sympy as sp

L, b = sp.symbols('L b', positive=True)
cot = lambda t: sp.cos(t) / sp.sin(t)
xs = [sp.nsimplify(sp.simplify(-cot((2 * k + 1) * sp.pi / 8))) for k in range(4)]
xs = [sp.radsimp(sp.simplify(x)) for x in xs]
print("x_k =", xs)
P = []
for x in xs:
    w = sp.simplify(1 / (sp.I - x))
    P.append(sp.Matrix([b * x, L * sp.re(w), L * sp.im(w)]))

D = sp.Matrix([list(P[k] - P[0]) for k in (1, 2, 3)]).det()
D = sp.factor(sp.simplify(D))
print("affine independence: det =", D)
assert sp.simplify(D + 2 * b * L ** 2) == 0

rows = []
for F in itertools.combinations(range(4), 3):
    i, j, k = F
    n = (P[j] - P[i]).cross(P[k] - P[i])
    n = sp.simplify(n / (b * L))          # remove the common factor b L (nonzero for L != 0)
    polys = [sp.Poly(sp.expand(c), L) for c in n]   # raises PolificationFailed unless polynomial in L
    assert all(pp.degree() <= 1 for pp in polys)
    n0 = sp.simplify(n.subs(L, 0))
    assert sp.simplify(n0[0]) == 0
    assert sp.simplify(n0.dot(n0)) != 0 and sp.N(n0.dot(n0)) > 0
    nn = sp.sqrt(sp.simplify(n.dot(n)))
    U = n / nn
    U0 = sp.simplify(U.subs(L, 0))
    dU = sp.simplify(sp.diff(U, L).subs(L, 0))
    C = sp.simplify(P[i].dot(U))
    for m in F:                                       # every vertex of F lies on the plane of F (<p_m - p_i, n> = 0)
        assert sp.expand(sp.radsimp(sp.expand((P[m] - P[i]).dot(n)))) == 0
    c0 = sp.simplify(sp.limit(C / L, L, 0))
    assert sp.simplify(C.subs(L, 0)) == 0
    ser = sp.series(C, L, 0, 2).removeO()             # C_F(L) = c0 L + O(L^2)
    assert sp.simplify(ser - c0 * L) == 0
    assert sp.N(abs(c0)) > 0.05
    ang = sp.simplify(sp.atan2(U0[2], U0[1]))
    rows.append((F, U0, ang, dU, c0))
    print(f"F={F}: U0 = {list(U0)}, angle(U0) = {ang}, dU/dL(0) = {list(dU)}, c0 = lim C/L = {c0} ~ {sp.N(c0, 12)}")

angs = sorted([sp.Mod(r[2], sp.pi) for r in rows], key=lambda t: float(t))
print("line directions mod pi:", angs)
gaps = [sp.simplify(angs[(m + 1) % 4] - angs[m] + (sp.pi if m == 3 else 0)) for m in range(4)]
reg = all(sp.simplify(g - sp.pi / 4) == 0 for g in gaps)
print("consecutive gaps:", gaps, "-> regular pencil:", reg)
assert reg
print("max |c0| =", sp.N(max(abs(r[4]) for r in rows), 12), "(nonzero)")
print("all asserts passed")
