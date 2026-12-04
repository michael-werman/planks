#!/usr/bin/env python3
"""Point-set families for the near-pencil experiments (all FLOATING POINT). Every generator returns an (n,2) array
inside the closed unit disc. Seeds are explicit arguments."""
import math
import numpy as np


def two_ap_basis(n):
    """b_k in Z_N, N = a(n-a+1), a = floor((n+1)/2): A = {0..a-1} u {a j: j = 1..n-a}.
    Every residue mod N is a sum of two distinct elements (proof in NOTES.md, Section 3.1)."""
    a = (n + 1) // 2
    b = list(range(a)) + [a * j for j in range(1, n - a + 1)]
    return np.array(b), a * (n - a + 1)


def largest_gap_sums(b, N):
    """largest gap (in units of pi/N) of the pair sums b_k+b_l (k<l) mod N."""
    s = np.unique((b[:, None] + b[None, :])[np.triu_indices(len(b), 1)] % N)
    g = np.diff(np.concatenate([s, [s[0] + N]]))
    return int(g.max())


def ring(n, R, centre=(0.0, 0.0), phase=0.0):
    t = phase + 2 * math.pi * np.arange(n) / n
    return np.stack([centre[0] + R * np.cos(t), centre[1] + R * np.sin(t)], 1)


def additive_cluster(n, r, centre=(0.0, 0.0)):
    """Construction of the paper (d=2): points r sin(th) e^{-i th}, th_k = pi (b_k + 1/2)/N (two-AP basis):
    the line through points k,l has normal direction pi/2 - (th_k + th_l) exactly, for every r."""
    b, N = two_ap_basis(n)
    th = math.pi * (b + 0.5) / N
    z = r * np.sin(th) * np.exp(-1j * th)
    return np.stack([centre[0] + z.real, centre[1] + z.imag], 1)


def additive_circle(n, R):
    """Points on the circle of radius R about the centre at angles 2 th_k (two-AP basis): chord kl has direction
    th_k + th_l + pi/2 (all K directions equally spaced mod pi) but offset R cos(th_k - th_l), spread over [0, R]."""
    b, N = two_ap_basis(n)
    th = math.pi * (b + 0.5) / N
    return np.stack([R * np.cos(2 * th), R * np.sin(2 * th)], 1)


def random_disc(n, seed, R=1.0, centre=(0.0, 0.0)):
    rng = np.random.default_rng(seed)
    r = R * np.sqrt(rng.random(n)); t = 2 * math.pi * rng.random(n)
    return np.stack([centre[0] + r * np.cos(t), centre[1] + r * np.sin(t)], 1)


def grid(n, Rmax=0.95, shift=(0.1234, 0.0567)):
    """the n points of h Z^2 nearest the origin, with h chosen so that they fill the disc of radius ~Rmax."""
    h = Rmax * math.sqrt(math.pi / n)
    m = int(2 / h) + 3
    i, j = np.meshgrid(np.arange(-m, m + 1), np.arange(-m, m + 1), indexing='ij')
    Z = np.stack([i.ravel(), j.ravel()], 1).astype(float)
    d = np.hypot(Z[:, 0] + shift[0], Z[:, 1] + shift[1])
    Z = Z[np.argsort(d, kind='stable')][:n] * h
    if np.hypot(Z[:, 0], Z[:, 1]).max() > 1:
        Z /= np.hypot(Z[:, 0], Z[:, 1]).max()
    return Z


def jittered_grid(n, sigma_rel, seed):
    Z = grid(n)
    h = 0.95 * math.sqrt(math.pi / n)
    rng = np.random.default_rng(seed)
    Z = Z + sigma_rel * h * rng.normal(size=Z.shape)
    r = np.hypot(Z[:, 0], Z[:, 1]); Z[r > 1] /= r[r > 1, None]
    return Z


def noisy_segment(n, seed, half_length=0.5, sigma=0.02):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-half_length, half_length, n); y = sigma * rng.normal(size=n)
    return np.stack([x, y], 1)


def arc(n, R, span, seed=None):
    t = np.linspace(0, span, n) if seed is None else np.sort(np.random.default_rng(seed).uniform(0, span, n))
    return np.stack([R * np.cos(t), R * np.sin(t)], 1)


def tiny_clusters(n, k, r, centres):
    """k additive clusters of radius r (sizes as equal as possible) at the given centres."""
    sizes = [n // k + (1 if j < n % k else 0) for j in range(k)]
    return np.vstack([additive_cluster(sizes[j], r, centres[j]) for j in range(k)])


def mixed(n, f, seed, r=1e-9):
    """ceil(f n) points in a tiny additive cluster at the centre, the rest uniform in B."""
    m = max(3, int(math.ceil(f * n)))
    return np.vstack([additive_cluster(m, r), random_disc(n - m, seed)])


def concentration(P, radii):
    """for each radius r: max over p in P of #{q in P: |q - p| <= r}, divided by n. (The max over all disc centres of
    the number of points in a disc of radius r lies between this and the value for radius 2r.)"""
    D = np.hypot(P[:, None, 0] - P[None, :, 0], P[:, None, 1] - P[None, :, 1])
    return [float((D <= r).sum(axis=1).max()) / len(P) for r in radii]


if __name__ == '__main__':
    for n in (8, 16, 32, 64, 128):
        b, N = two_ap_basis(n)
        print(n, N, largest_gap_sums(b, N), 'limit n^2 sin(pi/(2N)) =', n * n * math.sin(math.pi / (2 * N)))
