# Referee report P7 (final fix pass)

Source: rd/referee/P7_final.txt (line numbers below refer to that file). Checks script:
scratchpad/p7chk/chk.py, run with `python3 -I -B` (exact Fractions where marked; the rest is floating point).

## Verdict: ACCEPT WITH FIXES

There are no FATAL issues. One item could not be checked because its text is not in the excerpt (5b). Bullet IV
(item 3b) is also absent from P7_final.txt, so I checked it in the P4_sec51.txt version. The other points are
COSMETIC.

## Per item

**1. cor:bang-large-n (l.89-109): CORRECT.**
- g(d)=(d-1)/(6(2d-1)) has g' = 6/(12d-6)^2 > 0. It increases to 1/12, and g(2)=1/18 (exact check for d<=500, plus
  the derivative).
- x-1/x is increasing on (0,inf). So kappa_d=(g+sqrt(g^2+4))/2 increases strictly in d, and kappa_d >= kappa_2.
- Exact checks: g(2)^2+4=1297/324, which gives kappa_2=(1+sqrt1297)/36. Also (1/12)^2+4=577/144. Then 1297>36^2,
  577>24^2, 37/36>46/45, and kappa_2>46/45 directly (1297*45^2>1611^2).
- Floating point: kappa_2=1.02816, kappa_3=1.03389 and kappa_inf=1.04253.
- Proof steps:
  - 6(2+1/(d-1))=1/g holds.
  - For K>=4 the factor 1-4/K^2-16/K^3 is >=1/2 (equality at K=4).
  - eps<2/K gives eps^2+2eps^3<4/K^2+16/K^3.
  - c_K<g<1/12<3/2 gives x_K<2.
  - The infimum gives ">=", and x_K tends to kappa_d.
- Lemma second-moment and theta_{n,d}<1/(d-1) are used as cited; their text is not in the excerpt, so I did not
  check them.

**2. rem:barrier-contra (l.111-142): CORRECT, non-vacuous.**
- Last sentence: it needs (1-eps1)/(1-eps1/2)<1 and K sin(pi/2K) -> pi/2. Both hold. Numerically (floating point)
  it holds from K=2, 3 and 10 for eps1=0.5, 0.1 and 0.01. Also eps0=eps1/2 lies in (0,1/2), inside the allowed range.
- One-hyperplane step:
  - The negation is quantified correctly. An empty H_P gives rho=inf, which excludes it.
  - The split "some n' repeats infinitely often / else n_i -> inf" is valid.
  - The "(b) with delta=0 in its form for delta_i" is the extension stated after the Barrier Theorem (P3 text,
    "limsup delta_i <= delta, the conclusion of (b) still holds"). So it is justified only if that sentence is
    proved somewhere.
  - COSMETIC: to avoid relying on that sentence, apply (b) itself with a fixed delta>0 with
    sqrt(1-delta^2)>1-eps0. Eventually 1/i<delta, so no hyperplanes are farther than delta.
- Many-hyperplanes step:
  - c=1/i and n1=i give o(n_i^{d/2}).
  - delta0<1 is ensured by sqrt(1-delta0^2)>1-eps0>0.
  - "liminf >= A > B >= each term" is a contradiction, as claimed.

**3. prop:three (l.151-209): CORRECT.**
- (a) "No point lies on all three side lines" is valid: the pairwise intersections are the three distinct vertices.
  E=D' could only happen at A or A' (the arcs share only those two points), and that point would lie on all three
  lines. So E≠D' and E'≠D hold.
- (b) COSMETIC: in the D≠E case, the assumption "D' after E'" already forces E≠D' and E'≠D. Here D≠A', E≠A,
  E'≠A and D'≠A'. So the new clause is true but not needed for the "open arc" step (l.164-167). The open-arc step
  and the conclusion "chords would not meet" are correct: the open arc lies in an open half-plane of line DD'.
- (c) Bullet IV (taken from P4_sec51.txt l.146-148, because P7_final.txt does not contain it):
  - v=p+q+z.
  - From q+r>=p+y+z: v<=2q+r-y<=3r, using q<=r and y>=0.
  - From q+r+x>=2p+y+z: v<=2q+r+x-p-y. This is <=2r+x+y iff 2q<=p+r+2y. That follows from 2q<=p+r (q<=r<=p) and
    y>=0.
  - So the justification "2q<=p+r and y>=0" is exactly what is needed. The P4 wording ("since 2q<=p+r" alone)
    omitted y>=0.
  - Floating-point check: 1370 random points of piece IV, all of the above inequalities held, 0 failures.

**4. prop:window (l.211-272): CORRECT; sharpness justification adequate with COSMETIC fixes.**
- Admissibility chain:
  - cos/(1+cos)<1/2 holds.
  - sin x<=x holds.
  - Exact: 41^2=1681<1728=3*24^2.
  - Floating point: 12pi=37.70<41.
  - The derivative 12sqrtK-3pi>0. Also min_{3<=K<2000}(8K^{3/2}-3pi(K+1))=3.87>0.
  - Lemma W(a) and the step "so is max|m_k|" depend on text not in the excerpt; I did not check them.
- Values: 1/6, (sqrt2-1)sin(pi/8)=0.1585 and (5-sqrt5)/20=0.1382 all match s_K cos/(1+cos) for K=3,4,5.
- Identities checked: gamma_i, gamma'_i, the K=4 case, g_i=sin((2i+1)pi/2K)/sin(pi/2K) >= g = 3-4s_K^2 =
  1+2cos(pi/K), and the final algebra.
- Sharpness sentence (l.226-228). The logic holds: if P_s meet the hypotheses with mbar,alpha -> 0 and
  limsup rho(P_s) <= s_K, then no s'>s_K can replace s_K for any window. Two COSMETIC points:
  - (i) cor:simplex gives limsup rho(P_s) <= s_K, not rho(P_s) -> s_K. The convergence also needs this proposition
    (rho(P_s) >= s_K for small s). Either say so, or state only the limsup, which is all the argument needs.
  - (ii) "regular" pencil: the reason is that the K=d+1 limit directions have largest gap pi/K mod pi (since
    p_d(d+1)=d+1), and K directions with largest gap pi/K are equally spaced. The pencil is central because the
    offsets tend to 0 (Lemma B-lemma2-flats(ii)). One clause would make this explicit.

**5. thm:flats(c) (l.285-291, 329-350): CORRECT. The Table-1 sentence: GAP (not supplied).**
- (c) upper bound: lambda <= rho(Psi(P_s)) for every s, hence lambda <= liminf <= limsup. The limsup form is valid
  and needs no limit to exist.
- From sin x <= x and p_d(n)/K -> sigma_d we get limsup K lambda <= pi R/(2 sigma_d). This is valid as a limsup.
- Lower bound: rho>0 (nonempty interior); at most K planks of width 2rho; Bang. Correct, including n=d (one
  hyperplane, 2rho >= W).
- The sentence relating (b) at j=d-1 (n^d normalisation) to K / Table 1 is NOT in P7_final.txt (the excerpt stops
  at l.365, mid-sentence), so I could not check it.
- For whoever checks it: at j=d-1, U_{d,d-1}=(2d)^d. So (b) gives limsup K lambda <= (2d)^d R/d!. That is 8, 36
  and 170.7 for d=2,3,4, weaker than (c)'s pi R(d+1)^{d-1}/(2 d!) = 2.36, 4.19 and 8.18. Any claim that (b) matches
  or improves the K-normalised entries is wrong.

**6. Section 1, l.54-87: CORRECT.**
- kappa_d >= kappa_2 > 46/45 = 1+1/45 is consistent with (a), and it is a strict asymptotic improvement.
- The d=2 seed: pi/(2 sigma) with sigma >= 56*2!/12^2 = 7/9 gives 9pi/14 = 2.0196. The (d+1,d+1) seed gives
  pi(d+1)^{d-1}/(2d!). Both are consistent with sigma_d >= p*d!/m^d. That formula is inferred, because
  Prop B-blowup is not in the excerpt.
- "If sigma_d=1 and Conj. asymp, then lim = pi/2" follows from (b) together with the conjecture.
- "(2,3) only known attained case with n>d": the equilateral triangle attains lambda_2(3). lambda_3(4) comes from a
  limiting construction, so no conflict.
- I did not check "(pi+o(1)) d log d", because its source is not in the excerpt.
