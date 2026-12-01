# Certificate: uniform improvement of Bang's bound (Paper I, Proposition prop:uniform)

Exact rational arithmetic (Python `fractions.Fraction`); no floating point enters any decision.

- `check_uniform_bang.py` — the numerical conditions in the proof of Proposition prop:uniform, for a = 9/10, h = 1/100,
  r = 2/5, s0 = 1/2, gamma = 1/50, d0 = 12, with c0 = sqrt(3)/2 replaced by certified rational bounds
  433/500 <= c0 <= 8661/10000 (checked by squaring): (a+h)^2 + r^2 <= 1; c0 a - s0(1+r) > (1+gamma)/(d0+1);
  gamma f_B < 1 with f_B = 1/(r s0 (1-c0)); beta = h c0 (1 - gamma f_B)/(2(1+gamma)) > 2^{-d0}; and the Theorem A side
  (c_d > 0.075/sqrt d > gamma for d <= 12; c_2, c_3 > gamma). Both d-dependent conditions get easier as d grows.
  Command: `python3 check_uniform_bang.py`; exit status 0 means all checks passed.
- Log: `check_uniform_bang.log.txt`, written by `python3 ../run_logged.py --log ... check_uniform_bang.py` (header with
  command, parameters, date, Python version, base commit, script status, sha256, wall time, exit status).
The constants were chosen with the floating-point exploration in `experiments/lower_bound/`.
