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

## Ball version (2026-12-03; used in the current paper1/main_short.tex)

The proofs of Propositions prop:alld and prop:uniform now use a small ball D = {|x - (1-r)v| <= r} near a pole,
counted with Bang's lemma, instead of a cylinder and Ball's plank theorem. Exact rational arithmetic (Fractions).

- `check_alld_ball.py` (prop:alld, eta = 1/600, s0 = 1/4, r = 1/10, t_min = 9/50, 968/1000 < c0 = sqrt(15)/4 < 9683/10000):
  t_* = c0(1-r) - r - s0 - eps >= 8429/45000 > 9/50 at eps <= 601/1800; gamma = (r - eta/(1-c0))/(1+eta) >= 9020/190517
  > 47/1000; q = (4 eta/(1+eta))(50/9)^2 = 10000/48681 < 0.206 and q^2 < 0.0425 < 0.047 < gamma. (The ball version
  improves the constant 1/800 of the cylinder version to 1/600.)
  Log: `check_alld_ball.log.txt`.
- `check_uniform_ball.py` (prop:uniform, eta = 1/50, d >= 11, s0 = 1/2, r = 3/20, 433/500 <= c0 = sqrt(3)/2 <= 8661/10000):
  t_* >= 11/10000 > 0 at eps <= 17/200; gamma >= 5/8034 > 2^{-11}. Log: `check_uniform_ball.log.txt`.
  (Until 2026-12-03 the threshold was d >= 12, with t_* >= 993/130000 at eps <= 51/650; same parameters. With eta = 1/50,
  a floating-point search over (s0, r), experiments/uniform_threshold/explore_params.py, finds no choice for d0 <= 10.)
- `check_uniform_small_d.py` (prop:uniform, second parameter set, added 2026-12-04: eta = 1/300, d >= 3, s0 = r = 6/25,
  97/100 < c0 = sqrt(589)/25 < 2427/2500): t_* >= 191/30000 > 0 at eps <= 301/1200; gamma >= 2756/21973 > 1/8; also each
  d = 3..10 explicitly. Log: `check_uniform_small_d.log.txt`. (Floating-point search over (s0, r):
  experiments/uniform_threshold/eta_max_small_d.py.)
- 2026-12-04: `check_alld_ball.log.txt` re-run at a commit containing the script (same SHA-256); the earlier log is
  `check_alld_ball.log.old.txt`.
- Command: `python3 ../run_logged.py --log LOG --params TEXT SCRIPT.py` from this folder; exit status 0 means all
  checks passed. Runtime well under a second each (see the logs).

`check_alld.py` and `check_uniform_bang.py` above certify the earlier cylinder version and are kept for the record.
