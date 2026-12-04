"""Circle / zone bounds for slabs around spanned hyperplanes.  FLOATING POINT throughout; nothing here is a certificate.

Run:  python3 -I circle_bound.py            (all sections, a few seconds)
      python3 -I circle_bound.py SECTION    (SECTION in: zones, tight, family, cluster, pole)

Notation: unit ball B^d, slab {x : |<x,u> - m| <= eps}, |u| = 1, m >= 0 the distance of its hyperplane from the centre.
"""
import math
import sys

import numpy as np
from scipy import integrate, special


# ---------------------------------------------------------------------------------------------------------------
# zones: measure of S^{d-1} cut by a slab, and the bound it gives (vs the width bound used in prop:nearcentral)
# ---------------------------------------------------------------------------------------------------------------
def c_d(d):
    """Density normaliser: <x,u> for x uniform on S^{d-1} has density c_d (1-t^2)^((d-3)/2) on (-1,1)."""
    return math.gamma(d / 2) / (math.sqrt(math.pi) * math.gamma((d - 1) / 2))


def zone_measure(d, m, eps):
    """Normalised measure of S^{d-1} ∩ {|<x,u> - m| <= eps}."""
    lo, hi = max(-1.0, m - eps), min(1.0, m + eps)
    if lo >= hi:
        return 0.0
    if d == 2:  # closed form: (arccos(lo) - arccos(hi)) / pi  (two arcs out of 2*pi)
        return (math.acos(lo) - math.acos(hi)) / math.pi
    f = lambda t: (1 - t * t) ** ((d - 3) / 2)
    return c_d(d) * integrate.quad(f, lo, hi)[0]


def width(m, eps):
    """Width of the spherical segment cut by the slab (GKP, as in prop:nearcentral), m >= 0."""
    return math.acos(max(-1.0, m - eps)) - math.acos(min(1.0, m + eps))


def sec_zones():
    print("== zones: per-slab measure of S^{d-1} divided by eps (eps = 1e-4), and the bound K*eps >= 1/max ==")
    eps = 1e-4
    ms = [0.0, 0.5, 0.771, 0.9, 0.99, 1 - eps]
    print("  d    c_d     " + "  ".join(f"m={m:<6.4g}" for m in ms) + "   measure bound (all m)   width bound (m<=0)")
    for d in range(2, 9):
        vals = [zone_measure(d, m, eps) / eps for m in ms]
        best = max(vals)
        print(f"  {d}  {c_d(d):.4f}  " + "  ".join(f"{v:8.3f}" for v in vals)
              + f"   K eps >= {1 / best:8.4f}      K eps >= {math.pi / width(0, eps) * eps:.4f} (=pi/2)")
    print("  d=2: measure = width/pi exactly (two arcs), so the measure bound IS the width bound (proposition E).")
    print("  d=3: Archimedes, measure = eps for every slab inside: K eps >= 1, i.e. Bang only, whatever the distances.")
    print("  d>=4: measure largest for central slabs (2 c_d eps > eps): weaker than Bang. Only the GKP width bound gains.")
    print("  Distribution form (all d, GKP): sum_H w(m_H) >= pi, w(m) ~ 2 eps/sqrt(1-m^2) for m < 1-eps,")
    print("  w <= 2 asin(sqrt eps) always, so K eps * E_H[(1-m_H^2)^(-1/2)] >= pi/2 (1-o(1)) if o(n^{d/2}) slabs are near-tangent.")
    # uniform distances on [0,1] (parallel equally spaced slabs) give E = pi/2, i.e. exactly Bang:
    E = integrate.quad(lambda m: 1 / math.sqrt(1 - m * m), 0, 1)[0]
    print(f"  E[(1-m^2)^(-1/2)] for m uniform on [0,1] (parallel family) = {E:.6f} (pi/2 = {math.pi / 2:.6f}) -> bound 1 = Bang")
    print("  threshold: the zone bound beats Bang iff E_H[(1-m_H^2)^(-1/2)] < pi/2; for all m_H <= delta iff "
          f"delta < sqrt(1-4/pi^2) = {math.sqrt(1 - 4 / math.pi ** 2):.4f}")


# ---------------------------------------------------------------------------------------------------------------
# tight: the arc (zone) bound is attained by the regular pencil AND by parallel equally spaced slabs
# ---------------------------------------------------------------------------------------------------------------
def arc_d2(m, eps):
    """Total length of S^1 ∩ slab (two arcs, or one when m + eps >= 1), m >= 0."""
    return 2 * width(m, eps)


def sec_tight():
    print("== tight: sum of arcs (d = 2) for exact covers ==")
    for K in (6, 50, 1000):
        eps = 1.0 / K  # parallel slabs centred at -1 + (2i-1) eps
        ms = [abs(-1 + (2 * i - 1) * eps) for i in range(1, K + 1)]
        s = sum(arc_d2(m, eps) for m in ms)
        ep = math.sin(math.pi / (2 * K))
        sp = K * arc_d2(0.0, ep)
        print(f"  K={K:5d}: parallel, K eps = 1:  sum arcs / 2pi = {s / (2 * math.pi):.12f};   "
              f"regular pencil, eps = sin(pi/2K): {sp / (2 * math.pi):.12f}")
    print("  So arc bound + Bang's bound (for arbitrary lines) give no gain over Bang: parallel slabs satisfy both with equality.")


# ---------------------------------------------------------------------------------------------------------------
# family: radial test measures on the disc, density ~ (1-|x|^2)^(beta-1/2), beta in (-1/2, 0]
#   beta -> -1/2: uniform measure on S^1 (proposition E);  beta = 0: projected S^2 measure (Archimedes; slab mass = eps)
#   1-d marginal along any u is ~ (1-s^2)^beta, so for slabs at distance <= delta (eps -> 0):
#   K eps >= B(1/2, beta+1) / (2 E_H[(1-m_H^2)^beta])
# ---------------------------------------------------------------------------------------------------------------
def family_bound(beta, ms, wts=None):
    ms = np.asarray(ms, float)
    wts = np.ones_like(ms) / len(ms) if wts is None else np.asarray(wts, float)
    if beta <= -0.5:
        return math.pi / 2 / float(np.sum(wts / np.sqrt(1 - ms ** 2)))
    return special.beta(0.5, beta + 1) / (2 * float(np.sum(wts * (1 - ms ** 2) ** beta)))


def sec_family():
    print("== family: radial test measures, bound for K eps as eps -> 0, maximised over beta in [-1/2, 0] ==")
    betas = np.linspace(-0.5, 0, 501)
    print("  (i) all slabs at the same distance delta: log-convex in beta, so the max is at an endpoint:")
    for delta in (0.0, 0.3, 0.6, 0.7, 0.771, 0.8, 0.9):
        vals = [family_bound(b, [delta]) for b in betas]
        i = int(np.argmax(vals))
        print(f"    delta={delta:5.3f}: best beta={betas[i]:+.3f}, bound={vals[i]:.4f}   "
              f"(endpoints: E-type {vals[0]:.4f}, Archimedes {vals[-1]:.4f})")
    print("  (ii) mixtures (fraction p of slabs at distance 0, the rest at distance 0.95):")
    for p in (0.5, 0.7, 0.8, 0.9):
        ms, w = [0.0, 0.95], [p, 1 - p]
        vals = [family_bound(b, ms, w) for b in betas]
        i = int(np.argmax(vals))
        print(f"    p={p}: best beta={betas[i]:+.3f}, bound={vals[i]:.4f} (endpoints {vals[0]:.4f}, {vals[-1]:.4f})")
    print("  Interior maxima exist for mixtures, but every bound of this family is <= 1 for some line family"
          " with K eps = 1 (parallel slabs): no gain without spanning information.")


# ---------------------------------------------------------------------------------------------------------------
# cluster: how cheaply can a near-Bang configuration satisfy the arc constraint?
#   L lines through one boundary point w (a tiny cluster of ~sqrt(2L) points at w), directions evenly spread.
#   If w is perpendicular to v (an end of the band of heights near m0 = 0), these points cost no height variance,
#   and their total tilt is about (1 - 2/pi) L, which the tilt budget allows if (1-2/pi) L <= eta K/(1+eta).
#   Remaining K - L lines central (each covers 4 eps of S^1).  Does sum of arcs reach 2 pi?
# ---------------------------------------------------------------------------------------------------------------
def cluster_sum(L, eps):
    phis = np.pi * (np.arange(1, L + 1) - 0.5) / L  # angle between line and tangent at w
    ms = np.abs(np.cos(phis))  # distance from centre
    lo = np.clip(ms - eps, -1, 1)
    hi = np.clip(ms + eps, -1, 1)
    return float(np.sum(2 * (np.arccos(lo) - np.arccos(hi))))


def cluster_integral(eps):
    """I(eps) = integral over phi in (0, pi) of the arc of the line through w at angle phi to the tangent.
    The sum over L evenly spread directions is (L/pi) I(eps) up to discretisation (fine when L sqrt(eps) >> 1).
    Numerically I(eps) = 4 eps (log(1/eps) + 3.08) for small eps."""
    s = math.sqrt(eps)
    f = lambda p: 2 * width(abs(math.cos(p)), eps)
    return 2 * integrate.quad(f, 0, math.pi / 2, points=[s, 10 * s, 100 * s], limit=500)[0]


def sec_cluster():
    print("== cluster: arc supplied by L lines through one boundary point, L = c K, c = (eta/(1+eta))/(1-2/pi) ==")
    for K, L in ((10 ** 6, 10 ** 4), (10 ** 8, 10 ** 6)):
        eps = 1 / K
        print(f"  check (L/pi) I(eps) against the exact sum: K={K}, L={L}: exact {cluster_sum(L, eps):.5f}, "
              f"integral {L / math.pi * cluster_integral(eps):.5f}; I/(4eps) - log(1/eps) = "
              f"{cluster_integral(eps) / (4 * eps) - math.log(1 / eps):.4f}")
    C = 3.08
    for eta in (1 / 600, 1 / 180, 1 / 20):
        c = eta / (1 + eta) / (1 - 2 / math.pi)
        print(f"  eta = {eta:.5f}, c = {c:.5f}")
        for n in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 6):
            K = n * (n - 1) // 2
            eps = (1 + eta) / K
            L = max(1, int(c * K))
            s = cluster_sum(L, eps) if L <= 2_000_000 else L / math.pi * cluster_integral(eps)
            total = s + (K - L) * 4 * eps
            print(f"    n={n:>8}: cluster arc sum = {s:7.4f}; with K-L central lines {total:7.4f}  (need 2pi = 6.2832)")
        # (4/pi) c (1+eta) (log(1/eps) + C) + 4 (1+eta)(1-c) = 2 pi,  eps = (1+eta)/K,  K ~ n^2/2
        log_inv_eps = (2 * math.pi - 4 * (1 + eta) * (1 - c)) / (4 / math.pi * c * (1 + eta)) - C
        logK = log_inv_eps + math.log(1 + eta)
        print(f"    sum of arcs reaches 2pi at log(1/eps) ~ {log_inv_eps:.1f}, i.e. log n ~ {(logK + math.log(2)) / 2:.1f}")
    print("  So the arc constraint can be met at a vanishing cost in the tilt budget and none in height variance"
          " as n -> oo (log growth): no asymptotic gain; for realistic n it is not met this way.")


# ---------------------------------------------------------------------------------------------------------------
# pole: arc version of lem:pole is much weaker than the ball version
# ---------------------------------------------------------------------------------------------------------------
def sec_pole():
    print("== pole: slabs needed to cover a ball D of radius r at the pole (Bang: r/eps) vs the polar arc of S^1 ==")
    for K in (100, 1000, 10 ** 4, 10 ** 6):
        eps = 1 / K
        r = 0.14
        alpha = math.acos(1 - 2 * r)  # polar arc of S^1 inside D: |theta| <= alpha
        n_ball = r / eps
        n_arc = 2 * alpha / (2 * math.acos(1 - 2 * eps))  # each slab covers at most 2 acos(1-2eps) ~ 4 sqrt(eps)
        print(f"  K={K:>8}: ball needs >= {n_ball:10.1f} slabs;  arc alone forces only >= {n_arc:8.1f}"
              f"  (ratio {n_ball / n_arc:8.1f})")
    print("  Far (near-tangent) lines cover MORE arc per unit width: per arc 2eps/sqrt(1-m^2), up to 4 asin(sqrt eps) in all.")


SECTIONS = {"zones": sec_zones, "tight": sec_tight, "family": sec_family, "cluster": sec_cluster, "pole": sec_pole}

if __name__ == "__main__":
    names = sys.argv[1:] or list(SECTIONS)
    for nm in names:
        SECTIONS[nm]()
        print()
