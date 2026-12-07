"""Floating-point sanity check of the parametrisation in proof_new.tex (Lemma lem:B-lemma2-flats (i), (ii)).
For random t_i in R^{j-1}, a_i in R^m: the image of B_s equals span{y_i - y_0}, and
max_{|x|<=1} |dist(x, M_s) - dist(x, L_w)| -> 0 as s -> 0. Floating point only."""
import numpy as np
rng = np.random.default_rng(1)
def proj(B):
    return B @ np.linalg.solve(B.T @ B, B.T)
worst_span = 0.0
for d in range(2, 7):
    for j in range(1, d):
        m = d - j + 1
        for _ in range(20):
            t = rng.normal(size=(j + 1, j - 1)); a = rng.normal(size=(j + 1, m))
            M = np.vstack([np.ones(j + 1), t.T])          # (j) x (j+1)
            c = np.linalg.svd(M)[2][-1]                     # kernel: affine dependency
            w = c @ a
            # right inverse T of lambda -> sum lambda_i t_i on Lambda: least-norm solution with sum = 0
            Tm = np.linalg.pinv(M)[:, 1:]                   # (j+1) x (j-1): sum T(u) = 0, sum T(u)_i t_i = u
            Cm = a.T @ Tm                                   # m x (j-1)
            xs = rng.normal(size=(200, d)); xs /= np.maximum(1, np.linalg.norm(xs, axis=1))[:, None]
            prev = None
            for s in [1e-1, 1e-2, 1e-3]:
                Bs = np.zeros((d, j)); Bs[: j - 1, : j - 1] = np.eye(j - 1)
                Bs[j - 1 :, : j - 1] = s * Cm; Bs[j - 1 :, j - 1] = w
                y = np.hstack([t, s * a])
                D = (y[1:] - y[0]).T
                worst_span = max(worst_span, np.abs(proj(Bs) - proj(D)).max())
                B0 = Bs.copy(); B0[j - 1 :, : j - 1] = 0
                p = np.concatenate([t[0], np.zeros(m)])
                dm = np.linalg.norm((xs - y[0]) @ (np.eye(d) - proj(Bs)), axis=1)
                dl = np.linalg.norm((xs - p) @ (np.eye(d) - proj(B0)), axis=1)
                err = np.abs(dm - dl).max()
                assert prev is None or err < prev * 0.5 + 1e-12, (d, j, s, err, prev)
                prev = err
print("max |proj(B_s) - proj(span(y_i - y_0))| =", worst_span)
print("distance error decreases with s in all cases: OK")
