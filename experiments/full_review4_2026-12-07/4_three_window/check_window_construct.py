"""FLOATING POINT: follow the construction in the proof of lem:caps for random instances of prop:window
(at the extreme M+alpha = bound) and check the produced x has dist >= s to all K hyperplanes.
Run: python3 -I -B check_window_construct.py"""
import math, random
def normv(v): n = math.sqrt(sum(a*a for a in v)); return [a/n for a in v]
def dot(u, v): return sum(a*b for a, b in zip(u, v))
random.seed(11)
worst = 9; nfail = 0
for it in range(50000):
    d = random.choice([2, 3, 4, 5]); K = d+1; s = math.sin(math.pi/(2*K)); cc = math.cos(math.pi/K)
    B = s*cc/(1+cc); M = random.uniform(0, B); al = B - M
    e1 = normv([random.gauss(0, 1) for _ in range(d)])
    e2 = [random.gauss(0, 1) for _ in range(d)]; pr = dot(e1, e2); e2 = normv([a - pr*b for a, b in zip(e2, e1)])
    us, ms, zs = [], [], []
    for k in range(K):
        q = [math.cos(k*math.pi/K)*a + math.sin(k*math.pi/K)*b for a, b in zip(e1, e2)]
        # unit vector at chord distance exactly <= al from q
        p = [random.gauss(0, 1) for _ in range(d)]; pr = dot(p, q); p = normv([a - pr*b for a, b in zip(p, q)])
        ang = 2*math.asin(min(1, al/2)) * random.choice([1, 1, random.random()]) * 0.999999
        zq = [math.cos(ang)*a + math.sin(ang)*b for a, b in zip(q, p)]
        z = random.choice([1, -1])
        us.append([z*a for a in zq]); zs.append(z)
        ms.append(z*random.choice([M, -M, random.uniform(-M, M)]))
    # c_k, t_k for k in Z_2K
    c = [[(zs[k % K]*(1 if k < K else -1))*a for a in us[k % K]] for k in range(2*K)]
    tt = [s + (zs[k % K]*(1 if k < K else -1))*ms[k % K] for k in range(2*K)]
    beta = [math.asin(v) for v in tt]
    ell = [math.acos(max(-1, min(1, dot(c[j], c[(j+1) % (2*K)])))) for j in range(2*K)]
    phi = [ell[j] - beta[j] - beta[(j+K+1) % (2*K)] for j in range(2*K)]
    j = max(range(2*K), key=lambda i: phi[i])
    if phi[j] < 0:
        nfail += 1; continue
    k = (j+K+1) % (2*K)
    a, b = c[k], c[j]  # x in C_k cap C_j
    r = math.pi/2 - beta[k]
    om = math.acos(max(-1, min(1, dot(a, b))))
    w = [bb - dot(a, b)*aa for aa, bb in zip(a, b)]
    w = normv(w)
    th = min(r, om)
    x = [math.cos(th)*aa + math.sin(th)*ww for aa, ww in zip(a, w)]
    md = min(abs(dot(x, us[i]) - ms[i]) for i in range(K))
    worst = min(worst, md - s)
print("FLOAT: Phi failures:", nfail, " min (min-dist of constructed x) - s:", worst)
