# Radial modes of the relativistic Larson-Penston (RLP) solution: numerical evidence (2026-12-27)

Labels: [R] read verbatim in the source; [D] derived or computed here; [U] unverified.
Numerical evidence is not a proof. No interval arithmetic was used.

## 1. Result

1.1. [D] For all 28 sampled values eps in [0, 0.05], the only analytic radial mode with Re lambda >= 0 that the methods find is the gauge mode, lambda = (1-eps)/(1+eps). Region searched by the argument principle: 0 <= Re lambda <= 15, |Im lambda| <= 40. At eps = 0, 0.01, 0.05 the region was enlarged to Re lambda <= 60, |Im lambda| <= 150 with the same count.
1.2. [D] The next analytic mode is real and negative: lambda = -0.2582 (eps = 0), -0.2420 (0.01), -0.2047 (0.03), -0.1605 (0.05). It rises with eps.
1.3. [D] Beyond the requested range the count stays 1 up to eps = 0.105. At eps = 1/9 the RLP branch meets the exact Friedmann solution and that mode crosses zero. For the sampled eps = 0.1175 to 0.2 there is a second real mode with lambda > 0 (0.0172 at 0.1175, 0.2101 at 0.2). See 5.3.
1.4. [D] The C^1 kink exponent 1 - 2a crosses zero at eps = 0.03639. For eps above this value, "no analytic growing mode" does not mean stability: perturbations with a jump in the density gradient at the sonic point grow. This agrees with Harada's k = 0.036 [R].
1.5. The naked-singularity range in the older numerics is only 0 < k <~ 0.0105 [R, gr-qc/0101064]. The range eps in (0, 0.0105] is therefore the relevant one for weak cosmic censorship.

## 2. Verbatim extractions

### 2.1. Guo-Hadzic-Jang, arXiv:2112.10826 (identifiers and theorem numbers confirmed)
2.1.1. [R] Theorem 1.1: "For any sufficiently small 0<eps<<1 there exists a radially symmetric real-analytic self-similar solution to the Einstein-Euler system with a curvature singularity at the scaling origin and an outgoing null-geodesic emanating from it all the way to infinity." Theorem 1.2: "For sufficiently small 0<eps<<1 there exist radially symmetric asymptotically flat solutions to the Einstein-Euler system that form a naked singularity in the sense of [Definition 1.1, Rodnianski-Shlapentokh-Rothman]." No numerical value of eps_0 is given in the parts that I read.
2.1.2. [R] Comoving metric g = -e^{2mu} dtau^2 + e^{2lambda} dR^2 + r^2 gamma. Self-similar form (TeX labels E:SS1-E:SS6): rho = Sigma(y)/(2 pi tau^2), r = -sqrt(eps) tau rt(y), velocity = sqrt(eps) V(y), y = R/(-sqrt(eps) tau).
2.1.3. [R] D = Sigma^{(1-eps)/(1+eps)}, w = (1+eps)(e^mu V + rt)/rt - eps, x = rt(y), eta = 2 eps/(1-eps). ODE system (E:RODE), (E:WODE), (E:BDEF0):
  D' = -2x(1-eps) D (W+eps)(D-W)/B;  W' = (1-3W)/x + 2x(1+eps) W (W+eps)(D-W)/B;
  B = D^{-eta} - [(W+eps)^2 - eps(W-1)^2 + 4 eps D W] x^2.
  Gauge (E:GAUGENORM, E:MUFORMULASS2): e^mu = Sigma^{-eps/(1+eps)}/(1+eps). Local mean density (E:TILDEGLOCAL): Gt = 6 Sigma w.
2.1.4. [R] Sonic point: zero of B. Smoothness gives D_0 = W_0, and W_0 solves [(1+3eps)W^2 + 4 eps W + eps(eps-1)] W^eta = 1/x_*^2 (E:SC). W_1 is a root of a cubic; one root is a "ghost" root; the RLP root is the "+" root of the remaining quadratic (E:WONERLP), W_1 ~ (x_*-2)/x_* as eps -> 0 (coordinate x/x_*).
2.1.5. [R] Selection: x_* is found by shooting to W(0) = 1/3, D(0) > 1/3 (Friedmann connection). Exact solutions: Friedmann D = W = 1/3; far field W = 1. For every x_* in the sonic window the solution extends to x = infinity with B < 0, W -> 1.
2.1.6. [R] Continuation: Y = y^{-1/(1+eta)} through tau = 0, system (E:LDEQN2)-(E:CHIEQN), maximal extension to a massive singularity Y^{ms} < 0. Existence of outgoing radial null geodesics from the origin by an intermediate value argument (E:NS theorem).
2.1.7. [R] "Even though the smallness of eps is crucial for the validity of our estimates, we emphasise that we do not use perturbation theory to construct the relativistic solution". Stability remark: "Numerical investigation of the stability of the RLP-spacetimes can be found in [Ha1998, HaMa2001]". No future-work section was found by a word search.

### 2.2. Guo-Hadzic-Jang-Schrecker, arXiv:2509.12435 (Newtonian)
2.2.1. [R] Theorem 3.3: for m >= m_0 and Z > z_*, there is Lambda_0 > 0 with sigma(L) in {Re lambda >= -Lambda_0} equal to {1}, a simple eigenvalue. The following theorem (label T:SPECTRAL): "it has exactly one eigenvalue with non-negative real part given by lambda = 1". Lambda_0 is not given a value.
2.2.2. [R] Space: Lagrangian pair (theta, phi) in a weighted space equivalent to H^{m+1}_odd x H^m_odd on [0,Z], with 2m derivatives in the application; m >= 2 in the mode theorem.
2.2.3. [R] Eigenvalue equation (E:PSILA), number 3.31: d_y D_y psi + ((w' + 2(1-l) v)/w - rho'/rho) D_y psi + (2 rho + 2(1-l) v' - (2-l)(1-l))/w psi = 0, w = 1 - v^2, v = y omega.
2.2.4. [R] Regularity at the sonic point: indices 0 and (1-l)/(1-1/y_*). For Re l >= 0 an eigenfunction in the space is analytic on [0,y_*].
2.2.5. [R] Gauge mode: Lemma 3.2, l = 1, from time translation.
2.2.6. [R] Certification: Re l > 1 by a self-adjoint form and integration by parts; 0 <= Re l <= 1 with |Im l| >= 8 by a commuted energy estimate (Proposition 3.14); |Im l| <= 1/5 by a quotient with the gauge mode (Proposition 3.15); 1/5 <= |Im l| <= 8 by Taylor series and VNODE-LP interval integration (Proposition 3.16). The last three use interval arithmetic.
2.2.7. [R] Enclosures: y_* in [2.3411172805, 2.34111728062]; rho(0) between 0.832832036 and 0.83290811.

### 2.3. Harada-Maeda, gr-qc/0101064 (this partly answers the question)
2.3.1. [R] Comoving normal modes e^{lambda tau}, regular at the center and at the sonic point. "The eigenvalues of physical repulsive modes for k=0.001, 0.008, 0.01, and 0.03 are summarized in Table, where lambda in R is assumed. For the FF and GRLP, there exists no repulsive mode."
2.3.2. [R] Gauge mode lambda = (1-k)/(1+k) in their normalization.
2.3.3. [R] Table of D = 4 pi rho t^2 at the center, k = 0.001, 0.008, 0.01, 0.03: GRLP 1.640, 1.480, 1.439, 1.119; GRHA 1675, 1345, 1265, 720.4. Repulsive modes, GRHA: 9.39, 8.88, 8.75, 7.62; GRHB: two modes each; FF and GRLP: None.
2.3.4. [R] Time-dependent simulations at the same four k approach GRLP near the center (table: "GRLP?" at k = 0.001). GRLP exists for 0 < k <~ 0.036 in their text; naked for 0 < k <~ 0.0105.
2.3.5. Not covered by them [R/D]: complex lambda, other k, any count that excludes missed roots.
2.3.6. [D] Their "None" for FF is incomplete: Mitsuda-Tomimatsu 2007 and this work find a real mode 1/3 - (10/3)k + O(k^2) for Friedmann. So their "None" for GRLP needed an independent check. The check here agrees with it.

### 2.4. Harada, gr-qc/0109042 (kink mode, not a general mode analysis)
2.4.1. [R] "if V' >= V/2 at the sonic point, then the solution is unstable". "the Larson-Penston (attractor) solution is stable for this mode for 0<k<~0.036, while it is unstable for 0.036<~k". "no analytic unstable mode ... in general relativity at least for 0<k<=0.03" (citing 2.3).

### 2.5. Other sources
2.5.1. Maeda-Harada, gr-qc/0109095 (Newtonian) [R]: Larson-Penston "Nothing" (positive real eigenvalues only: "We have assumed that the eigenvalue is positive"); Hunter (A) 9.4637.
2.5.2. Mitsuda-Tomimatsu, gr-qc/0605064 [R]: one master equation for any self-similar background; sufficient conditions for no non-oscillatory modes with growth rate > 1. Gauge mode i(1-alpha)/(1+alpha). They write that the Newtonian result "strongly suggests" the condition holds for the relativistic version of Larson-Penston; they do not show it.
2.5.3. Mitsuda-Tomimatsu, gr-qc/0610042 [R]: Friedmann modes omega_n = i[(4-n)/3 + (-(2/3)(n-1) + 2(-1)^n) alpha] + O(alpha^2), n = 1, 3, 5, 6, ...; one unstable mode n = 3.
2.5.4. Maeda (Y.), Zenodo 24445536 [R]: Hunter-type solutions, exactly two mode eigenvalues with Re lambda >= -1/8, lambda_g = (1-eps)/(1+eps) and lambda_1, for eps < eps_S (existence only). In the normalization by central proper time lambda_g becomes 1. The author's hypotheses include W > 1 at the sonic point, so the theorem does not cover RLP (W = 0.427 there). The record depends on the author's own certificates; I did not check them.
2.5.5. "A Guide to the Critical Collapse of a Perfect Fluid", arXiv:2612.11898 (December 2026) [R]: "The absence of smooth spherical growing modes for GRLP has only been verified numerically at selected small values of w, extending to w=0.03". Also, on GRLP: "it becomes underdense compared to FLRW and difficult to track numerically. Its detailed construction will be discussed elsewhere." Its table reports the branch for 0 < w < 1/3 (from Harada 2003, a preliminary survey).
2.5.6. Li-Li-Zhu, arXiv:2609.23357, introduction [R]: "the instability of naked singularities of such Einstein-Euler system is not known in even in spherical symmetry"; stability or instability in spherical symmetry "is a delicate issue".

### 2.6. Future-work remarks
2.6.1. Maeda 24445536, Section 15.2 [R, shortened]: (1) extension beyond the sonic point; (2) explicit eps, for example 0.01, with computer assistance; (3) the strip Re lambda < -1/8; (4) other backgrounds and larger eps; (5) relation of modes to operator spectra and stability; (6) modes against regular perturbations of the spacetime.
2.6.2. Mitsuda-Tomimatsu 2007 [R]: the Friedmann mode at higher pressure (alpha = 1/3, 1) "is an interesting problem to be further studied in future works". 2006 [R]: absence of oscillatory modes for Friedmann "may be also shown in our analytical scheme".
2.6.3. Harada-Maeda and Harada [R]: no explicit list; Harada calls the stiff case k = 1 "very interesting".
2.6.4. arXiv:2509.12435: no future-work statement about the relativistic case was found by a word search.

## 3. Derivation [D]

3.1. Use the comoving-slicing time t and areal radius r. With U = e^{-mu} d_t r, Gamma^2 = 1 + U^2 - 2m/r, N = e^mu: m_r = 4 pi r^2 rho; m_t = -(1+eps) N U m_r; U_t + N U U_r = -N[Gamma^2 eps/(1+eps) rho_r/rho + m/r^2 + 4 pi eps r rho].
  Set s = -log(-t), x = r/(sqrt(eps)(-t)), rho = Sigma/(2 pi t^2), U = sqrt(eps) V, m = 2 eps^{3/2}(-t) M. Then
  M_s + x M_x - M + (1+eps) N V M_x = 0,
  V_s + x V_x + N V V_x + N[ G/(1+eps) Sigma_x/Sigma + 2M/x^2 + 2 eps x Sigma ] = 0,
  Sigma = M_x/x^2, N = Sigma^{-eps/(1+eps)}/(1+eps), G = 1 + eps V^2 - 4 eps M/x.
3.2. Steady state: M_0 = W x^3 Sigma, V_0 = x(W-1) D^{eta/2}. This reproduces the GHJ system.
3.3. Modes (m, v) e^{lambda s}; theta = m/(x^2 Sigma), sigma = m'/(x^2 Sigma) = relative density perturbation, c = x(W+eps)/(1+eps):
  v = -((lambda-1) theta + c sigma)/((1+eps)N);  theta' = sigma - (2/x + Sigma'/Sigma) theta;  b sigma' = (P0 + lambda P1 + lambda^2 P2) theta + (Q0 + lambda Q1) sigma.
  b is proportional to B. The coefficients are in rlp.coeffs.
3.4. Boundary conditions: center theta ~ x, sigma ~ 3, even series; sonic point: power series with theta = 1. The other sonic solution is sigma ~ |x-x_*|^r, r = -1 - (lambda-1)/a, with a from the background (a = 1 - 1/x_* at eps = 0).
3.5. Consequence: r = 1 is a jump in the density gradient and has lambda = 1 - 2a. This is the kink threshold a = 1/2.
3.6. Gauge mode: (m, v) = (x M_0' - M_0, x V_0'), lambda = (1-eps)/(1+eps) with the time normalization of 2.1.3; it is 1 in central proper time.
3.7. Checks (derive.py, 120-digit jets at random points, four eps plus eps = 0; identity tests, not symbolic proofs): steady state against GHJ; production coefficients against a difference quotient of 3.1; gauge mode; eps = 0 equation against (E:PSILA) with psi = m/x^2. All agree.
  Deviation from the brief: a sympy version was too slow, so the second derivation is the high-precision numerical linearization.

## 4. Methods and positive controls [D]

4.1. Profile: series at center (32 orders) and sonic point (30 orders), DOP853, damped Newton for (D0, x_*, W_0, D_1, W_1). Residuals <= 1e-13.
4.2. Method A: root of the matching determinant F. Method B: argument principle for F on the rectangle (F multiplied by j + (lambda-1)/a, j = 1, 2, 3, to remove its poles). Method C: Chebyshev collocation in x^2, a matrix eigenvalue problem from a separate hand reduction, no sonic boundary condition. A and B share F. C is the independent method.
4.3. (a) Profile at eps = 0: x_* = 2.34111728058, inside the enclosure 2.2.7; D(0) = 0.8329081, consistent with 2.2.7. PASS.
4.4. (b) Gauge eigenvalue: error <= 1.3e-12 for method A at every eps <= 0.05; <= 5e-12 for method C there. PASS.
4.5. (c) Newtonian spectrum: only lambda = 1 with Re lambda >= 0, as in 2.2.1. Hunter (A): 9.46369462, against 9.4637 (2.5.1) and the enclosure quoted in 2.5.4. PASS. Hanawa-Nakayama 1997 itself was not opened.
4.6. (c') Relativistic Hunter (A): 8.7487 (0.01), 7.6177 (0.03), against 8.75, 7.62; central D 1675.3, 1344.4, 1265.1, 720.4. Both counts give 2. The methods do detect a growing mode when there is one. PASS.
4.7. (c'') Friedmann: computed mode agrees with (1-9 eps)/(3(1+eps)) to about 1e-11 at the eps tested. The closed form is a fit to the numbers, not derived for general eps; its first-order expansion equals 2.5.3, n = 3. PASS.
4.8. (d) A, B, and C agree at every eps in scan.csv: same count, and the next mode agrees to about 1e-5 (C loses digits by roundoff). PASS.
4.9. (e) Changes of series order, tolerance (1e-9), matching radius, and matching point move the eigenvalues by <= 5e-11. PASS.
4.10. Mismatch: central D of GRLP. Here 1.6405, 1.4792, 1.4377, 1.1089; Harada-Maeda 1.640, 1.480, 1.439, 1.119. The difference is 0.9% at k = 0.03, while GRHA agrees to four digits. Test: an outward integration from their value reaches the sonic point with a W' that moves away from the analytic slope; from the value here it converges to the analytic slope. The crossing at eps = 1/9 (5.3) also supports the profile here. My reading: their GRLP values are slightly off the analytic solution. [D, not confirmed by a third source]
4.11. Error found and fixed: with matching radius 0.08 x_*, the count on large contours (|Im lambda| = 150) was wrong (57 to 87) because of cancellation in the sonic series. With radius 0.02 and with 0.01 the count is 1. All final numbers use 0.02.

## 5. Scan (scan.csv, 39 values of eps, 54 s in total, 1.1 to 3.5 s per eps)

| eps | D(0) | x_* | kink exponent 1-2a | gauge | next analytic mode | count Re >= 0 |
|---|---|---|---|---|---|---|
| 0 | 0.83291 | 2.34112 | -0.1457 | 1 | -0.2582 | 1 |
| 0.001 | 0.82189 | 2.34228 | -0.1411 | 0.99800 | -0.2566 | 1 |
| 0.005 | 0.78030 | 2.34721 | -0.1232 | 0.99005 | -0.2503 | 1 |
| 0.01 | 0.73331 | 2.35398 | -0.1016 | 0.98020 | -0.2420 | 1 |
| 0.0105 | 0.72889 | 2.35469 | -0.0994 | 0.97922 | -0.2412 | 1 |
| 0.02 | 0.65331 | 2.36934 | -0.0607 | 0.96078 | -0.2242 | 1 |
| 0.03 | 0.58821 | 2.38687 | -0.0228 | 0.94175 | -0.2047 | 1 |
| 0.036 | 0.55486 | 2.39832 | -0.0014 | 0.93050 | -0.1921 | 1 |
| 0.05 | 0.49012 | 2.42737 | +0.0451 | 0.90476 | -0.1605 | 1 |
| 0.1 | 0.35197 | 2.55090 | +0.1768 | 0.81818 | -0.0301 | 1 |
| 0.1175 | 0.32392 | 2.59894 | +0.2125 | 0.78971 | +0.0172 | 2 |
| 0.2 | 0.25749 | 2.83479 | +0.3263 | 0.66667 | +0.2101 | 2 |

5.1. For eps <= 0.105 the profile continues to x = 1000 with B < 0 (no second sonic point) and W -> 1.
5.2. For eps >= 0.1175 that outward integration did not finish. The global solution there is not established; only the region inside the sonic point was used.
5.3. The point eps = 1/9 [D]. Linearize the GHJ system about Friedmann with z = x^2/x_*^2 and D - W = (1-z) g. This gives z(1-z) g'' + [5/2 - z(9/2 - q)] g' + [(5/2)(q-1) - (3/2)C] g = 0, q = 2/(1+3 eps), C = (1+eps)/(1+3 eps). Polynomial solutions of degree n need n(7/2 - q + n) = 2q - 3. The case n = 0 gives q = 3/2, so eps = 1/9 exactly. Interpolation of the scan gives D(0) = 1/3 at eps = 0.1111114 and the zero of the next mode at 0.1111111. The two branches exchange stability there. One reader only.

## 6. Literature check for this method (2026-12-27)

6.1. Searches: arXiv listing for "Larson-Penston" in abstracts, Zenodo for the same term, and web searches. I found no complex-lambda count and no eps scan for RLP. Latest confirming source: 2.5.5.
6.2. Possible competitors: Y. Maeda (many Zenodo records in November 2026, including an l = 2 mode of the Newtonian Larson-Penston solution, 24466020), and the group of arXiv:2612.11898 (announces more work on GRLP).
6.3. URLs: https://arxiv.org/abs/2112.10826, https://arxiv.org/abs/2509.12435, https://arxiv.org/abs/2609.23357, https://arxiv.org/abs/gr-qc/0101064, https://arxiv.org/abs/gr-qc/0109042, https://arxiv.org/abs/gr-qc/0109095, https://arxiv.org/abs/gr-qc/0605064, https://arxiv.org/abs/gr-qc/0610042, https://arxiv.org/abs/2612.11898, https://zenodo.org/records/24445536, https://zenodo.org/records/24466020

## 7. Not verified

7.1. Absence of modes outside the searched rectangles, and between grid values of eps. No high-frequency estimate was made for eps > 0.
7.2. That the analytic modes give the spectrum of a closed operator on a Sobolev space for eps > 0. This is proved only for eps = 0 (2.2.1).
7.3. Any nonlinear or linear stability statement, and anything beyond the sonic point, up to the light cone, for the perturbations.
7.4. That the numerical profile is the solution of GHJ Theorem 1.1 (their eps_0 is not explicit).
7.5. The threshold k = 0.0105 for the naked singularity: read, not recomputed.
7.6. The next-mode value -0.2582 at eps = 0: no literature value was found to compare with.
7.7. 4.10, 5.3, and the closed form in 4.7: no second reader.
7.8. Ori-Piran 1987-1990, Hanawa-Nakayama 1997, Harada 1998, Snajdr 2005, and Harada 2003 (survey to k = 1/3) were not opened, or only searched for keywords.

## 8. How to run

`.venv/bin/python rlp.py check` (positive controls, about 6 s); `.venv/bin/python rlp.py scan` (resumes from scan.csv; delete the file to restart); `.venv/bin/python derive.py` (derivation checks, under 1 s).
