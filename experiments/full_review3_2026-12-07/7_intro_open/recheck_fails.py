# Re-run of two checks whose first version failed only because sympy did not simplify (exact).
import sympy as sp
ok = lambda c, msg: print(("OK  " if c else "FAIL"), msg)
n = sp.symbols('n', positive=True)
for d in (2, 3, 4, 5):
    K = sp.prod([n - i for i in range(d)]) / sp.factorial(d)
    L = sp.limit(n**d * sp.sin(sp.pi / (2*K)), n, sp.oo)
    ok(sp.simplify(L - sp.pi/2*sp.factorial(d)) == 0, f"d={d}: n^d sin(pi/(2K)) -> pi/2 d!  (limit {L})")
s, th = sp.symbols('s theta', real=True)
y = s/(sp.I + sp.cot(th))
# y*(cos th + i sin th) = s sin th  <=>  y = s sin th e^{-i th}
expr = sp.simplify(sp.expand(y*(sp.cos(th) + sp.I*sp.sin(th))*(sp.I + sp.cot(th))) - s*sp.sin(th)*(sp.I + sp.cot(th)))
ok(sp.simplify(sp.expand_trig(expr.rewrite(sp.sin))) == 0, "y = s sin(th) e^{-i th}  (cleared denominators)")
