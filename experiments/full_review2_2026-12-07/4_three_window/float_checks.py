# FLOATING-POINT exploratory checks (not certificates) for packet 4_three_window.
import math, random
random.seed(1)
TWO_PI = 2 * math.pi

def line_circle(P, Q):
    dx, dy = Q[0]-P[0], Q[1]-P[1]
    a = dx*dx + dy*dy; b = 2*(P[0]*dx + P[1]*dy); c = P[0]**2 + P[1]**2 - 1
    D = math.sqrt(max(b*b - 4*a*c, 0))
    return [math.atan2(P[1]+tt*dy, P[0]+tt*dx) % TWO_PI for tt in ((-b-D)/(2*a), (-b+D)/(2*a))]

def dist_line(X, P, Q):
    dx, dy = Q[0]-P[0], Q[1]-P[1]
    return abs((X[0]-P[0])*dy - (X[1]-P[1])*dx) / math.hypot(dx, dy)

def rand_pt(on_circle=False):
    if on_circle:
        a = random.uniform(0, TWO_PI); return (math.cos(a), math.sin(a))
    while True:
        p = (random.uniform(-1, 1), random.uniform(-1, 1))
        if p[0]**2 + p[1]**2 <= 1: return p

def sixarc(V):
    lines = [(V[0], V[1]), (V[1], V[2]), (V[2], V[0])]
    chords = [line_circle(*L) for L in lines]
    A, Ap = chords[0]
    L = (Ap - A) % TWO_PI
    pos = lambda th: (th - A) % TWO_PI
    eps = 1e-9
    oth = []
    for ch in chords[1:]:
        a, b = ch
        pa, pb = pos(a), pos(b)
        # one endpoint on first closed arc [0,L], other on second [L,2pi]
        if pa > TWO_PI - eps: pa = 0.0
        if pb > TWO_PI - eps: pb = 0.0
        # an endpoint at A (position 0) also sits at the end (2pi) of the second closed arc
        if pa < eps and not pb < eps and pb <= L + eps: pa = TWO_PI
        if pb < eps and not pa < eps and pa <= L + eps: pb = TWO_PI
        if pa <= L + eps and pb >= L - eps: d, dp = pa, pb
        elif pb <= L + eps and pa >= L - eps: d, dp = pb, pa
        else: return None, 'chord endpoints on same side'
        oth.append((d, dp))
    oth.sort()
    if abs(oth[0][0] - oth[1][0]) < 1e-9 and oth[0][1] > oth[1][1]:  # D=E: order by second endpoint
        oth.reverse()
    (D, Dp), (E, Ep) = oth
    seq = [0, D, E, L, Dp, Ep, TWO_PI]
    if any(seq[i] > seq[i+1] + 1e-9 for i in range(6)):
        return None, ('not weakly ordered', seq)
    t = [(seq[i+1]-seq[i]) / TWO_PI for i in range(6)]
    pts = [A + x for x in seq[:6]]
    best = 0
    for k in range(6):
        m = pts[k] + math.pi * t[k]
        X = (math.cos(m), math.sin(m))
        best = max(best, min(dist_line(X, *Ln) for Ln in lines))
    return best, t

worst = 10; fails = 0
for trial in range(200000):
    mode = trial % 4
    V = [rand_pt(on_circle=(mode == 1 or (mode == 2 and i == 0))) for i in range(3)]
    if mode == 3:  # tiny triangles near a random point
        c = rand_pt(); r = 10**random.uniform(-4, -1)
        V = [(c[0] + r*random.uniform(-1,1), c[1] + r*random.uniform(-1,1)) for _ in range(3)]
        if any(v[0]**2+v[1]**2 > 1 for v in V): continue
    area = (V[1][0]-V[0][0])*(V[2][1]-V[0][1]) - (V[2][0]-V[0][0])*(V[1][1]-V[0][1])
    if abs(area) < 1e-10: continue
    best, info = sixarc(V)
    if best is None:
        fails += 1
        if fails < 5: print("labelling failure", V, info)
        continue
    worst = min(worst, best)
print(f"[float] random triangles: labelling failures={fails}, min over triangles of best midpoint distance = {worst:.6f} (claim >= 0.5)")

# random t in simplex: max_k min_j F^j_k >= 1/4
sig = lambda u: math.sin(math.pi*u)
def Fs(t, k):
    a = t[k % 6]
    return [sig(a/2)*sig(a/2 + t[(k+1)%6] + t[(k+2)%6]), sig(a/2)*sig(a/2 + t[(k-1)%6] + t[(k-2)%6]),
            sig(a/2 + t[(k-1)%6])*sig(a/2 + t[(k+1)%6])]
worst = 10
for _ in range(300000):
    e = [random.expovariate(1) ** random.choice([1, 3]) for _ in range(6)]
    for i in range(6):
        if random.random() < 0.3: e[i] = 0
    S = sum(e)
    if S == 0: continue
    t = [x/S for x in e]
    worst = min(worst, max(min(Fs(t, k)) for k in range(6)))
print(f"[float] random t in Delta: min_t max_k min_j F^j_k = {worst:.6f} (claim >= 0.25)")

# Lemma W(b): W_4 on [0, 3/5], root tau, W(3/5)
s = math.sin(math.pi/8)
W4 = lambda t: math.pi - 3*math.asin(s+t) - 5*math.asin(s-t)
print(f"[float] W_4(3/5) = {W4(0.6):.6f}, min W_4 on [0,0.6] grid = {min(W4(0.6*i/10000) for i in range(10001)):.3e}, tau = {(math.sqrt(64+225*s*s)-17*s)/8:.6f}")
# largest admissible mu for K=4 (float)
t = 0.0
while t < 1 - s - 1e-4 and W4(t) >= -1e-15: t += 1e-4
print(f"[float] K=4: W_4 >= 0 up to about t = {t:.4f} (1-s = {1-s:.4f})")
for K in (3, 4, 5, 6, 10):
    sK = math.sin(math.pi/(2*K)); mu = 2*math.sqrt(K)/(K+1) - sK
    WK = lambda t: math.pi - (K-1)*math.asin(min(1, sK+t)) - (K+1)*math.asin(sK-t)
    print(f"[float] Lemma W(a) K={K}: mu={mu:.4f}, min W_K on [0,mu] = {min(WK(mu*i/2000) for i in range(2001)):.3e}")

# Lemma opposite-caps: random test
def opp_test(K, trials=20000):
    sK = math.sin(math.pi/(2*K))
    mu = 2*math.sqrt(K)/(K+1) - sK
    worst = 1e9
    for _ in range(trials):
        iota = list(range(K)); random.shuffle(iota)
        zeta = [random.choice([1, -1]) for _ in range(K)]
        m = [random.uniform(-mu, mu) for _ in range(K)]
        ell = [random.random() for _ in range(K)]; Sl = sum(ell); ell = [x*math.pi/Sl for x in ell]
        z = lambda k: zeta[k % K] * (1 if (k % (2*K)) < K else -1)
        beta = lambda k: math.asin(sK + z(k)*m[iota[k % K]])
        Phi = [ell[j % K] - beta(j) - beta(j+K+1) for j in range(2*K)]
        worst = min(worst, max(Phi))
    return worst
for K in (3, 4, 5):
    print(f"[float] Lemma opposite-caps K={K}: min over trials of max_j Phi_j = {opp_test(K):.3e} (claim >= 0)")

# Prop window: random admissible perturbations, verify proof's point x exists (search over sphere)
def normalize(v):
    n = math.sqrt(sum(x*x for x in v)); return [x/n for x in v]
def prop_window_test(d, trials=300, samples=20000):
    K = d + 1; sK = math.sin(math.pi/(2*K)); cK = math.cos(math.pi/K)
    B = sK*cK/(1+cK)
    worst = 1e9
    for _ in range(trials):
        M = random.uniform(0, B); alpha = B - M
        us, ms = [], []
        for k in range(K):
            q = [math.cos(k*math.pi/K), math.sin(k*math.pi/K)] + [0]*(d-2)
            # perturb so |zeta u - q| <= alpha exactly-ish
            while True:
                pvec = [random.gauss(0, 1) for _ in range(d)]
                pvec = [x*alpha*random.random()/math.sqrt(sum(y*y for y in pvec)) for x in pvec]
                u = normalize([q[i]+pvec[i] for i in range(d)])
                if math.sqrt(sum((u[i]-q[i])**2 for i in range(d))) <= alpha: break
            zeta = random.choice([1, -1])
            us.append([zeta*x for x in u]); ms.append(random.uniform(-M, M))
        best = 0
        for _ in range(samples):
            x = normalize([random.gauss(0, 1) for _ in range(d)])
            best = max(best, min(abs(sum(x[i]*us[k][i] for i in range(d)) - ms[k]) for k in range(K)))
        worst = min(worst, best - sK)
    return worst
for d in (2, 3):
    print(f"[float] Prop window d={d}: min over random instances of (sampled max_x min_k dist - s) = {prop_window_test(d):.3e} (claim >= 0 up to sampling error)")
