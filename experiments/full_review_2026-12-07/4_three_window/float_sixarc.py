# FLOATING-POINT exploration for prop:three and rem:boundary (not a certificate).
import math, random
random.seed(0)
def chord(a, b):
    # line through points a,b: return (point, unit direction)
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); return a, (dx/L, dy/L)
def dist(x, line):
    (px, py), (ux, uy) = line; return abs((x[0]-px)*uy - (x[1]-py)*ux)
def endpoints(a, b):
    (px, py), (ux, uy) = chord(a, b)
    # solve |p + s u| = 1
    B = px*ux+py*uy; C = px*px+py*py-1; D = math.sqrt(B*B-C)
    return [math.atan2(py+(s)*uy, px+(s)*ux) % (2*math.pi) for s in (-B-D, -B+D)]
def rand_disc():
    while True:
        x, y = random.uniform(-1,1), random.uniform(-1,1)
        if x*x+y*y <= 1: return (x, y)
worst = 9; maxerr = 0
for trial in range(20000):
    V = [rand_disc() for _ in range(3)]
    lines = [chord(V[i], V[(i+1)%3]) for i in range(3)]
    angs = sorted(a for i in range(3) for a in endpoints(V[i], V[(i+1)%3]))
    best = 0
    for i in range(6):
        a0, a1 = angs[i], angs[(i+1)%6] + (2*math.pi if i == 5 else 0)
        m = (a0+a1)/2; X = (math.cos(m), math.sin(m))
        best = max(best, min(dist(X, L) for L in lines))
    worst = min(worst, best)
    # check dist formula 0.5|XP||XQ| for a random X
    m = random.uniform(0, 2*math.pi); X = (math.cos(m), math.sin(m))
    e = endpoints(V[0], V[1]); P = [(math.cos(a), math.sin(a)) for a in e]
    f = 0.5*math.dist(X, P[0])*math.dist(X, P[1])
    maxerr = max(maxerr, abs(f - dist(X, lines[0])))
print("min over random triangles of max_k min-dist at arc midpoints:", worst)
print("max error of dist(X,PQ)=|XP||XQ|/2:", maxerr)

# rho(T_l) over the disc (grid), compare with 1/2 + l/2
def rho_lines(lines, n=500):
    best = 0
    for i in range(n+1):
        for j in range(n+1):
            x, y = -1+2*i/n, -1+2*j/n
            if x*x+y*y <= 1: best = max(best, min(dist((x, y), L) for L in lines))
    # also circle
    for i in range(20000):
        m = 2*math.pi*i/20000; X = (math.cos(m), math.sin(m)); best = max(best, min(dist(X, L) for L in lines))
    return best
for l in [0.0, 0.01, 0.1, 0.3, 1.0]:
    B = (1-l, 0); q = (1.0, 0.0); C = (1-l/2, l/(2*math.sqrt(3)))
    if l == 0:
        lines = [((1,0),(1,0)), ((1,0),(math.cos(math.pi/6), math.sin(math.pi/6))), ((1,0),(math.cos(-math.pi/6), math.sin(-math.pi/6)))]
    else:
        lines = [chord(B, q), chord(q, C), chord(B, C)]
    print(f"l={l}: rho approx {rho_lines(lines):.6f}  (1/2+l/2={0.5+l/2})")
