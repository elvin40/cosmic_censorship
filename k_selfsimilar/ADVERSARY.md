# Adversarial verification of the k-self-similar growing-mode claim

Date: 2026-12-27. Labels: [R] read verbatim in the source, [D] derived or computed by me, [U] unverified.
Sources read from arXiv HTML: Singh–Zheng arXiv:2605.16095v1 ("SZ"), Zheng arXiv:2605.16235v1 ("Z"). PDFs read: gr-qc/0207096, gr-qc/9409035.
All numbers are floating-point evidence. They are not a proof.

## 0 Result

1. Classification: **(d) the theorems fail as stated**, for SZ Theorems 3.1 and 3.2. The same follows for Z Theorem 3.1 by one more inference step (section 8). I found no agent error and no mismatch of definitions.
2. Every refutation attempt failed. An independent solver reproduces the agent's mode to all 9 printed digits at five values of k^2.
3. The error in the papers is located. SZ Proposition 5.38 states that the translation solution (0, ring r) is a multiple of the outgoing solution Psi_out at sigma = -1. SZ's own printed formulas (5.44) and (5.45) contradict this statement.
4. Both preprints are arXiv v1 only. They are not refereed publications. I found no erratum, no v2, and no comment.
5. Confidence: about 90% that the linear mode exists, lies in the stated data class, and contradicts SZ Theorems 3.1 and 3.2. About 80% that Z Theorem 3.1 is false as stated. Section 10 lists what would raise these numbers.

## 1 Normalization of growth — DOES NOT REFUTE

1. [R] SZ (2.14): "s:=-log(-u), z = v/(-u)^{q_k}". SZ (5.1): "hat r_p(sigma,z) := int_0^infty e^{-sigma s} r_p(s,z) ds". A mode is r_p = e^{sigma s} rho(z) = (-u)^{-sigma} rho(z).
2. [R] SZ Proposition 2.1: "r_k=(-u) ring r(z), ... m_k=(-u) ring m(z)". SZ (2.17): "Psi = r phi + k log(-u) r". So the background has rate e^{-s} in (r, Psi, m), and sigma > -1 is growth relative to the background.
3. [R] SZ Theorem 3.2: "For k != 0 sufficiently small, any alpha in (p_k, 3/2), and beta in (alpha+1/4, 2), let (r_p, phi_p, m_p) be the solution to the spherically symmetric Einstein-scalar field equations linearized around the k-self-similar naked singularity interior with the initial data (r_p, phi_p)|_{Sigma_{-1}^{(in)}} = (r_p^0, phi_p^0) in C_N^beta x C_N^alpha for N >= 5. Then there exist constants c_infty depending on the initial data and C depending on k, such that for any alpha' in (p_k, alpha), the solution (r_p, phi_p, m_p) satisfies the following bounds: sum_{0<=i+j<=1} |d_u^i d_v^j (phi_p - c_infty)| <= C(||r_p^0||_{C_N^beta} + ||phi_p^0||_{C_N^alpha}) (-u)^{alpha' q_k - 1 - i - q_k j}, sum |d_u^i d_v^j r_p| <= C(...) (-u)^{alpha' q_k - i - q_k j}, sum |d_u^i d_v^j m_p| <= C(...) (-u)^{alpha' q_k - i - q_k j}."
4. [D] alpha' > p_k = 1/q_k gives alpha' q_k > 1. The claimed rate for r_p is faster than (-u)^1. In sigma, the theorem requires sigma < -1 for every mode in the class, apart from the constant c_infty (translation, rate exactly -1) and, in Theorem 3.1, c_0 r_k (scaling, rate exactly -1).
5. [D] The agent's mode has r_p ~ (-u)^{1-2k^2}. This rate lies on the unstable side of the theorem's boundary. It is not a mode that grows relative to the background but stays below the theorem's threshold.
6. [R] SZ Theorem 4.1 gives only e^{(-q_k + k^{1/8}) s}. [D] Since k^{1/8} > 2k^2 - k^2, the mode does not contradict Theorem 4.1.
7. [R] SZ Remark 4.2 calls the rate sigma = -q_k the blue-shift rate. [D] sigma* = -1+2k^2 > -q_k = -1+k^2. The mode decays slower than the blue-shift rate.

## 2 Function space — DOES NOT REFUTE

1. [R] SZ Definition 2.2: "C^{alpha,delta}_N(I) := { f(z): I -> R | f in C_z^N(I\{0}) cap C_z^1(I), |z|^{j-alpha} d^j f/dz^j in C_z^{0,delta}, 2 <= j <= N }", I = [-1,0], alpha in (1,2). The class has no support condition and no vanishing condition. The only special point is z = 0.
2. [R] SZ section 2.5: "For perturbations above the threshold, the choice of the interior initial data will be (r_p^0, Psi_p^0) in C_N^{alpha'} x C_N^{alpha} with p_k < alpha < 3/2, alpha+1/4 <= alpha' < 2, and N >= 5."
3. [D] Center z = -1: the mode is a regular Taylor solution with rho(-1) = w(-1) = 0. Measured at x = 1+z = 1e-3 (k^2 = 0.01): rho/x = 0.1866, w/x = -0.9824, n/x^3 = -2.3e-4. So phi_p = (w - ring phi rho)/ring r is finite and m_p = O(x^3).
4. [D] Light cone z = 0: the ingoing exponents at sigma* are -(sigma+k^2)/q = 0.9796 and -sigma/q = 0.9897 (k^2 = 0.01). Both are below 1, so any ingoing part is not C^1. The mode has no ingoing part: the two scaled ingoing amplitudes are 1e-13 against a generic size of 1 (verify/diag.log). rho, rho_z, w, w_z converge, and z rho_zz, z w_zz tend to 0 in proportion to z, so rho_zz and w_zz are bounded.
5. [D] The first non-analytic term of an outgoing solution comes from z ring phi' ~ (-z)^{1+kappa}, kappa = k^2/q. It enters rho and w at order (-z)^{2+kappa}. So |z|^{j-alpha} d^j f is continuous for every alpha < 2. The mode data lie in C_N^beta x C_N^alpha for all admitted alpha and beta. [U] I did not prove the weighted bounds for j = 3..N; I infer them from the series structure.
6. [D] The class in Z is narrower: r is unperturbed on the initial cone. Section 8 shows that such data also excite the mode.

## 3 Family and gauge directions — DOES NOT REFUTE

1. [D] Translation phi -> phi + c: T = (0, ring r, 0), sigma = -1 exactly.
2. [D] Amplitude scaling: S = (ring r, ring r ring phi, ring m), sigma = -1 exactly. S contains (-z)^{1/q} through ring phi, so it has threshold regularity. This is the c_0 term of SZ Theorem 3.1.
3. [D] Coordinate changes xi = a(u) d_u + b(v) d_v that keep the center at z = -1, with a = (-u)^gamma, give an exact solution for every sigma = -gamma:
   - rho = ring nu + q (-z)^e ring r', e = -(sigma+k^2)/q,
   - w = ring r (k + q z ring phi' + q (-z)^e ring phi') + ring phi rho,
   - n = -ring m + q z ring m' + q (-z)^e ring m'.
   My linearization annihilates this family to 1e-11 at sigma = -1, -1+2k^2, -k^2, -0.5 (verify/checks.py).
4. [D] This family is C^1 at the cone only if e is a non-negative integer and the ring phi' term is harmless. For -1.3 < sigma < 0 this leaves sigma = -1 (it equals kT - S) and sigma = -k^2 (regularity exactly p_k, excluded by beta > p_k + 1/4). sigma* = -1+2k^2 is not one of these values. At sigma* the gauge solution has e = 0.98 and is not C^1.
5. [D] The time shift of the singular point is the member gamma = 0. It behaves as (-z)^{-k^2/q} at the cone. It is outside the class. This explains why the papers need no modulation of the blow-up point.
6. [D] d/dk of the background: z depends on k through (-u)^{q_k}, and phi_k contains -k log(-u). The tangent is s e^{-s} times a profile plus e^{-s} terms, with log(-z)(-z)^{p_k} terms at the cone. It is a generalized solution at sigma = -1. It is not an exponential at sigma*, and it is outside the class.
7. [D] Gauge-invariant test. mu and X = phi + k log r are scalars whose background values depend on z only. I = delta mu - (ring mu'/ring X') delta X vanishes for every coordinate change. Result: |I|/scale = 1e-14 on the exact gauge solution, and 0.997, 0.971, 0.896 on the mode at k^2 = 0.01, 0.05, 0.1. The mode is not pure gauge.
8. [D] A second-parameter family (Brady, Christodoulou) has no member regular at the center apart from the k-family; my background integration from the center has no free parameter after scaling. [U] I did not read Christodoulou 1994.
9. [R] How the papers treat these directions: Z Theorem 3.1 fixes "the gauge choice of the center Gamma = {(-v) = (-u)^{q_k}}" and "r(-1, .) = r_k(-1, .)". There is no modulation in k, no codimension, and no projection.

## 4 The stability statement — DOES NOT REFUTE

1. [R] Z Theorem 3.1: "For k != 0 sufficiently small, let (r, phi, m) be the solution ... with the initial data (r, phi)|_{Sigma_{-1}} = (r_k, phi_k + phi_p^0), where phi_p^0 in bar C_N^{p_k, delta} for N >= 6 and 0 < delta <= delta_0. ... Then there exists epsilon_0 sufficiently small depending on k, such that for any ||phi_p^0|| <= epsilon_0, the maximal globally hyperbolic development of this initial data is asymptotically flat, contains no trapped surface, and has incomplete future null infinity. Moreover, there exists a constant c_infty ... such that ... sum |d_u^i d_v^j (phi - phi_k - c_infty)| <~_k ||phi_p^0|| (-u)^{alpha q_k - 1 - i - q_k j}, ... sum |d_u^i d_v^j (mu - mu_k)| <~_k ||phi_p^0|| (-u)^{alpha q_k - 1 - i - q_k j}."
2. [R] SZ Theorem 1.3: "There exists a small open neighborhood U of phi_k ... such that for any initial data of phi in U, the maximal globally hyperbolic development ... terminates at a naked singularity ... Moreover, the spacetime asymptotes to (M_k, g_k, phi_k) when approaching the naked singularity."
3. [D] The statement is asymptotic stability of the solution itself on a full open neighborhood, with rates. It is not persistence of a naked singularity on a finite-codimension set. One growing mode in the class contradicts it.
4. [D] A corrected statement of codimension one (data with zero mode coefficient) is not excluded by my work. Neither paper states or proves it.

## 5 Proposition 5.38 and Lemma 5.36 by hand — DOES NOT REFUTE (the agent's objection is correct)

1. [R] SZ Lemma 5.36: "Fix sigma in I_{[-1-eta,-eta]} \ {-q_k}. Then (hat r_p, hat Psi_p) satisfies the outgoing boundary condition if and only if (hat r_p, hat Psi_p) in C_z^alpha up to z=0, where alpha is the smallest integer larger than -(sigma+k^2)/q_k." Its proof: "hat r_in = (-z)^{-(k^2+sigma)/q_k} [E_3; O_3], hat Psi_in = (-z)^{-sigma/q_k} [E_4; O_4] where E_i and O_i are C^2 functions ... if (hat r_p, hat Psi_p) has the ingoing branch, then due to the presence of (-z)^{-sigma/q_k}, the regularity ... will be strictly less than C_z^alpha."
2. [D] At sigma = -1 the exponent -(k^2+sigma)/q_k equals 1. Then r_in = (-z)^1 [E_3; O_3] is C^2. The proof names only the Psi_in exponent. The lemma is false at sigma = -1.
3. [R] SZ Proposition 5.38, proof: "Since ring r in C^2_z, we have that (0, ring r) also satisfies the outgoing boundary condition by Lemma 5.36. Then by our construction, [0; ring r(z)] is a multiple of hat Psi_{out,-1} and a multiple of hat Psi_{dir,-1}. ... Then we have W(-1,-1) = 0."
4. [R] SZ (5.42)–(5.45), for series in powers of (-z): "(1+sigma) a_1 = -(k^2 sigma + k^2(2+k^2)) lambda_0 (sigma+1)/(sigma-k^2) a_0 - 2k lambda_0 (1+k^2)/(sigma-k^2) (sigma+1) A_0", "(q_k+sigma) A_1 + k a_1 = k^2 lambda_0 A_0", "By (5.42), the dangerous coefficient 1+sigma will be canceled. Hence, we have a_1 = -(k^2 sigma + k^2(2+k^2)) lambda_0/(sigma-k^2) a_0 - 2k lambda_0(1+k^2)/(sigma-k^2) A_0, A_1 = lambda_0 (k^2 A_0 + k^3 a_0)/((sigma-k^2)(q_k+sigma)) (sigma+(2+k^2))." And: "To construct Psi_{+,sigma}, we take (a_0, A_0) = (0,1)".
5. [D] Put sigma = -1, (a_0, A_0) = (0,1) in (5.44)–(5.45): a_1 = 2k lambda_0 and A_1 = lambda_0. So Psi_out at sigma = -1 is (2k lambda_0 (-z) + ..., 1 - lambda_0 z + ...). The translation solution is (0, 1 + lambda_0 z + ...). They are not proportional. The step "is a multiple of hat Psi_{out,-1}" is false.
6. [D] Exact decomposition at sigma = -1: (0, ring r) = Psi_out + 2k lambda_0 r_in, with r_in = (-z)(1, 1/k)(1+...). Numerical check: the r_in amplitude of T under the continued outgoing family is 0.195485 = 2k lambda_0 at k^2 = 0.01, 0.399493 at 0.05, 0.506311 at 0.1, each equal to 2k lambda_0 to 6 digits (verify/diag.log).
7. [D] I derived d_1, d_2, d_3 of SZ (5.9)–(5.11) by hand from (5.2), (5.4), and (2.19) at z = 0. They agree with the printed values. Two exact solutions confirm the relation (1+sigma) rho'(0) + d_1 rho(0) + d_2 Psi(0) = 0: the scaling solution at sigma = -1 and the gauge solution at sigma = -k^2 (this uses ring phi'(0) = lambda_0/k). So (5.44) is correct. It is not a misprint, and the agent does not call it one; the agent uses it.
8. [D] A different reading does not rescue the proposition. For sigma near -1 and sigma != -1, every solution without ingoing parts obeys (5.44). The holomorphic continuation of this plane to sigma = -1 is unique. The translation solution is outside it. With W built from this family, W(-1) != 0.
9. [R] SZ Lemma 5.35: W(sigma,-1) = (1 + sigma/q_k) + O(k) on the boundary of the box, so W has exactly one zero in the box. [D] This lemma is consistent with the mode. The single zero is the mode, not sigma = -1. From (5.45): the second component of Psi_out at z = -1 is A_0 + A_1 = 0 when (sigma-k^2)(q_k+sigma) + lambda_0 k^2 (sigma+2+k^2) = 0, so sigma = -1 + (1+lambda_0) k^2 + higher order. The coupling term k a_1 = -2k^2 lambda_0 changes the sign of A_1 relative to the scalar wave equation; this moves the zero from tau = 1 - lambda_0 to tau = 1 + lambda_0, where sigma = -1 + tau k^2.
10. [D] The translation solution still exists and still has rate e^{-s}. Its pole at sigma = -1 must come from the kernel integrals of the resolvent (the r-sector exponent is an integer there), not from W. [U] I did not trace this in SZ section 5.9.
11. [D] Printed (5.2) is correct. Printed (5.3) and (5.4) contain typing errors, as the agent says. On exact solutions (S, gauge) the residual of printed (5.3) is 0.16 to 0.63 and of printed (5.4) is 0.007 to 0.06. With the agent's two corrections the residuals are 1e-12 and 1e-17 (verify/printed.log). The same sign error of k is in printed (2.23) and (2.27); (2.19) and (5.8) have the correct sign. These typing errors do not enter (5.9)–(5.11).

## 6 Independent numerics — DOES NOT REFUTE (reproduces the mode)

1. Code: verify/derive.py, modes.py, checks.py, diag.py, diag2.py, forced.py, printed.py. No agent code is imported. Run time: about 1 minute for five values of k^2.
2. Method [D]:
   - Linearization by sympy from the nonlinear system (2.18)–(2.21) with r = e^{-s}(R + eps e^{(sigma+1)s} rho), and the same for Psi and m. I checked (2.19) by hand from the wave equation.
   - m_p is algebraic from (2.20) - q z (2.21), as in SZ (5.4). State (rho, rho_z, w, w_z) in y = ln(-z).
   - Background: (R, R_z, Phi, Phi_z) in y from a second-order center series; no parameter after scaling.
   - Dirichlet side: two regular solutions from x = 1e-3 with self-consistent second-order Taylor terms.
   - Cone side: no series. I integrate the Dirichlet solutions to z = -e^{-40} and read the two ingoing amplitudes from the residuals of (5.42)–(5.43), scaled by (-z)^{1-e}. D(sigma) is the 2x2 determinant of these amplitudes. The residual of (5.42) is divided by (1+sigma); this is the continuation used by SZ.
3. Positive controls [D]: background residuals 1e-16; T, S, and the gauge family solve all four linearized equations (1e-11 or better); sigma* is stable to 9 digits under Y = 30, 40, 60, x0 = 1e-4, 1e-5, and start point 1e-3, 3e-4, 1e-4.
4. A first version had an absolute-tolerance error in the background near the cone. It gave sigma* wrong by 3e-5 and false zeros below -1. I found it by the Y-sensitivity test and removed it. The numbers below are from the corrected version.
5. Results [D]:

| k^2 | my sigma* | agent sigma* | (sigma*+1)/k^2 | real zeros in [-1.3, -0.12] |
|---|---|---|---|---|
| 0.0003 | -0.9993998203 | not run | 2.00060 | 1 (grid [-1.2, -0.5]) |
| 0.001 | -0.9979980100 | not run | 2.00199 | 1 (same grid) |
| 0.003 | -0.9939822710 | not run | 2.00591 | 1 (same grid) |
| 0.01 | -0.979810107 | -0.979810107 | 2.01899 | 1 |
| 0.05 | -0.896270201 | -0.896270201 | 2.07460 | 1 |
| 0.1 | -0.789627701 | -0.789627701 | 2.10372 | 1 |
| 0.2 | -0.583459642 | -0.583459642 | 2.08270 | 2 (second at -1.1919) |
| 0.3 | -0.393308012 | -0.393308011 | 2.02231 | 2 (second at -1.0491) |

6. [D] D(-1) is not 0: D(-1)/D(-1+4k^2) = -1.001, -1.002, -1.006 at k^2 = 0.0003, 0.001, 0.003. D is close to linear with its zero at -1+2k^2. The mode persists as k decreases; "k sufficiently small" does not remove it.
7. [D] The mode solves the full system, including the v-mass equation that the reduced system does not use: relative residual 1e-10 or less for y >= -10 (verify/diag2.log). The larger figure printed in diag.log comes from a finite difference of m_p divided by z at y < -20; it is noise.
8. Review of the agent's code [D]: kss.py uses a different state (5 variables with the v-mass equation integrated), a 50-term center series, and a double series in t^i (t^kappa)^j at the cone. Agreement to 9 digits with my code validates its linearization, its Frobenius starts, and its boundary conditions. I found no error. Its division of D by (sigma - V)(sigma - k^2) does not create or remove zeros in the strip.

## 7 Consistency with known results — DOES NOT REFUTE

1. [R] gr-qc/0207096: "In order to be regular in the past, say at u = -1, the threshold solution must be analytic at the origin and at the similarity horizon x = 1. This is impossible for general values of kappa, but we expect to find analytic solutions for isolated values of kappa." It treats only 4 pi kappa^2 = 1/3 and ~0.577. "For completeness, we also searched for unstable modes of the CSS solution with 4 pi kappa^2 = 1/3, but found only the two gauge modes as expected." It makes no statement on 0 < k^2 < 1/3.
2. [U, from the agent's notes; I computed only up to k^2 = 0.3] The agent's branch tends to sigma = -k^2 at k^2 = 1/3, where the background is analytic and the mode joins the pure-gauge solution of 3.4. This agrees with the quoted sentence. The mode at small k is not in that paper.
3. [R] gr-qc/9409035: whether the solutions "are stable to non-homothethic, not to mention non-spherical, perturbations is an open question". No mode analysis.
4. [R, from SZ section 1.2 only] Christodoulou 1999, Liu–Li, Li–Liu, An, Li 2025, and Singh 2024 prove instability for perturbations rougher than the background, and Singh 2024 proves stability for the scalar wave equation above the threshold. [D] None of these excludes a smooth growing mode of the coupled system. For the scalar wave equation the only ingoing exponent at sigma = -1 is 1/q, which is not an integer, so the step that fails in SZ does not fail there. [U] I did not read these papers.
5. [D] Instability of the k-solutions is the expected direction of all earlier results. The new content is that it also occurs for smooth interior data, at a rate slower than the blue-shift rate.
6. Erratum search [D]: arXiv abstract pages show v1 only for both papers (2026-05-15). An arXiv API listing of related titles shows no reply. One web search found no erratum or comment. [U] The Semantic Scholar citation query was rate-limited, so I did not read the list of citing papers. arXiv:2609.15107, 2609.04723, and 2607.07134 were seen by title only.

## 8 The nonlinear runs and the class of Z — DOES NOT REFUTE (weak support only)

1. [D] Data in nonlinear_check.py: r unperturbed, Psi_p = eps 30 (1+z) z^4. This is smooth, vanishes at the center, and is O(z^4) at the cone. With zero extension to v > 0 it lies in the class of Z Theorem 3.1 with c_0 = 0. The interior evolution does not depend on the extension.
2. [D] Measured quantity: 2m/r - k^2/(1+k^2) at the cone, which is mu - mu_k at z = 0. Z (3.5) bounds this quantity by (-u)^{alpha q_k - 1}, which decays. The growth is measured in a norm of the theorem.
3. [D] I reran the agent's code at k^2 = 0.1, n = 32: rates 0.209 to 0.211 for eps = +-1e-5 against sigma*+1 = 0.2104; the deviation is odd in eps. The agent's table is reproducible.
4. Weak points [D]:
   - The code prints "background residual (subtracted) 0.168". The polynomial discretization does not resolve the cone, and the code subtracts an O(0.17) residual. The runs test the linear regime of that discretization. They are weak evidence for the end states (2m/r above 1 or tending to 0).
   - The runs are at k^2 = 0.1, 0.2, 0.3 only, not at small k.
   - I wrote no nonlinear code of my own.
5. Independent linear test with r_p^0 = 0 [D] (verify/forced.py). The Laplace transform of the linearized evolution obeys (L0 + sigma L1) hat u = L1 u^0. Data: r_p^0 = 0, Psi_p^0 = a C-infinity function supported in (-0.8, -0.2), m_p^0 from the v-mass equation. I solve with the Dirichlet condition and no ingoing part. The coefficient vector c of the homogeneous solutions obeys |c| |sigma - sigma*| -> 0.290 (k^2 = 0.01) and 0.272 (k^2 = 0.1) as sigma -> sigma* from both sides. The transform has a simple pole at sigma* with non-zero residue. Smooth, compactly supported data of the class of Z excite the mode.
6. [D] Inference for Z Theorem 3.1. Its bounds are linear in the data norm. Divide by eps and let eps -> 0 at fixed (u,v): the linearized solution then obeys the same decaying bound. Item 5 contradicts this. So Z Theorem 3.1 is false as stated if the standard contour argument for item 5 holds. [U] I did not write out the contour argument or the differentiability of the data-to-solution map.

## 9 Final classification

1. (a) agent error: not found. The linearization, both boundary conditions, the gauge controls, the constraint, and the numbers are confirmed independently.
2. (b) mismatch of definitions: not found. sigma, the stability boundary, the gauge, the function class, and the norm are those of the papers.
3. (c) wrong as printed but true in corrected form: no. The typing errors in (2.23), (2.27), (5.3), and (5.4) are harmless. The error in Proposition 5.38 is not a typing error; the corrected resonance lies at sigma* > -1.
4. **(d) the theorem fails**: SZ Theorem 3.2 and Theorem 3.1 (and the rough Theorem 1.2) as stated, for every tested k^2 from 0.0003 to 0.3. Z Theorem 3.1 and Theorem 1.3 fail as stated subject to 8.6. A codimension-one stability statement can still be true; it is not what the papers claim.

## 10 Confidence and what would raise it

1. Linear claim: about 90%. Nonlinear claim: about 80%.
2. Remaining risk: a shared conceptual error that both codes and my hand derivation inherit from the paper's formulation (2.18)–(2.21) and its gauge; an unproved step in 2.5 or 8.6.
3. Steps that raise confidence:
   - A Lean check of the algebra in 5.4–5.5: from printed (5.44)–(5.45), Psi_out at sigma = -1 is not a multiple of (0, ring r). This is finite algebra.
   - Interval arithmetic for the zero of D at one k^2.
   - An independent nonlinear code that resolves (-z)^{1+kappa} at the cone, at k^2 = 0.01.
   - A written contour argument for 8.5–8.6.
   - Review by a specialist, and the citing-paper list.

## 11 Not checked

1. Complex zeros of D, and real zeros outside [-1.3, -0.12].
2. SZ sections 4, 5.2–5.6, 5.9, 6, 7, and the proof in Z, line by line.
3. Christodoulou 1994 and 1999, Singh 2024, Li 2025, An, Liu–Li: not read.
4. The weighted Hoelder bounds of the mode data for derivatives 3 to N (argued in 2.5).
5. The citing-paper list (rate-limited) and any non-arXiv erratum.
6. The agent's matrix_check.py and scan.py were read, not rerun. No nonlinear code of my own.

Sources: [arXiv:2605.16095](https://arxiv.org/abs/2605.16095), [arXiv:2605.16235](https://arxiv.org/abs/2605.16235), [gr-qc/0207096](https://arxiv.org/abs/gr-qc/0207096), [gr-qc/9409035](https://arxiv.org/abs/gr-qc/9409035), [arXiv:2508.07655](https://arxiv.org/abs/2508.07655), [arXiv:2402.00062](https://arxiv.org/abs/2402.00062).
