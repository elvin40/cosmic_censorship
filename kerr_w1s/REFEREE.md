# Referee report on VERIFY.md Section 3 (2026-12-27)

Verdicts: CORRECT, ERROR, GAP, NOT CHECKED. A verdict CORRECT means that I derived the step again by hand. No Lean check was made.
Source for comparison: preprint of family 264, extracted text. Read: Sections 1, 3, 6.2, 6.3, 7, Lemma 2.4, the statements of Prop. 4.1, Theorem 5.1, Prop. 6.1, and Section 5.4.

## 1. Summary
1. Lemma 3.2: CORRECT. I found no error in the statement, the constants, or the proof.
2. Corollary 3.3: CORRECT.
3. Remark 3.5.1: one wrong attribution, cosmetic (Section 3.4 below).
4. Assembly 3.6: items 1, 2, 4, 5 CORRECT as reductions to the preprint. Item 3 (Sections 4-6 with smaller alpha) is only partly checked, and it carries the risk.
5. The final claim stays conditional on three unrefereed preprints.

## 2. Lemma 3.2, line by line

### 2.1 Hypotheses and (3.1): CORRECT
F1 = r^{-1} d_v scales one row and one column, so det G = r^{-2} det g_coord. |det G^{-1}| <= |G^{-1}|^4 <= C0^4. So |det g_coord|^{1/2} >= r C0^{-2}, and dx <= C0^2 r^{-1} dvol.

### 2.2 Step 1: CORRECT
1. K(G,U) = G + 2(GU)(GU)^t. On aU + Z with g(U,Z) = 0 the value is -a^2 + g(Z,Z) + 2a^2. Z is spacelike or zero, so K > 0.
2. det K = det G (1 + 2 U^t G U) = -det G >= C0^{-4}. |K| <= C0 + 2 (C0 * C0)^2 = C0 + 2 C0^4. The smallest eigenvalue is at least det K / |K|^3.
3. GU = M^t g_c U_c, so K(G,U) = M^t K_c M.
4. |M|^2 <= |K| / min(K_c) <= (C0 + 2C0^4) B^4 (B + 2B^4)^3. |M^{-1}|^2 <= |K_c| / min(K) <= (B + 2B^4) C0^4 (C0 + 2C0^4)^3. These are the two entries of C1^2.

### 2.3 Step 2: CORRECT
1. Loop length l_j (2 + 2r|X|) <= l_j (2 + 2 sqrt2) < 5 N l. Each loop point is in the closed rho0-neighborhood of x, so it is in E'.
2. F-velocity: l_j d_v = l_j r F1 and l_j r X, so f = l_j r V with |V| <= sqrt2.
3. The admissible sets are Borel, and the least index is a finite Borel selection.
4. Stop rule. Use the condition: for each rational s' < s, the supremum over rational times in [0,s'] is strictly below each threshold, and the positions at these times are in U_c. The path cannot leave U_c at an irrational time only: the nearby rational positions are in psi_c^{-1}(closed ball of radius 1/(2B)), which is compact, thus closed in the Hausdorff space M~. So the pre-stop set is Borel. The text gives the same argument in short form.

### 2.4 Step 3: CORRECT
1. For fixed (edge, X, j, sigma), c_e(sigma) does not depend on (x,m). The map x -> psi_c(iota(x + c_e(sigma))) is a composition of three injective maps, and its derivative is invertible. Injectivity is used only here, and correctly: the integral over x is at most one integral over V_c. Injectivity of (x,m) -> state is not used.
2. dx <= C0^2 r^{-1} dvol and dvol = |det g_c|^{1/2} dy <= B^2 dy. The translated point is in E', so (3.1) applies there.
3. Power of B: B charts, B^2 from the volume, B^s from the norm. Total B^{3+s}. Correct. The m-integral gives q0.
4. The selected chart depends on m. The integrand is nonnegative, so the enlargement to all m and all x with position in U_c is allowed.
5. Jensen: (int_0^1 f)^s <= int_0^1 f^s for s >= 1.
6. Weak array. g~ is smooth on the open set iota(E'). There the weak derivatives are the classical derivatives, so the two arrays agree almost everywhere. The exceptional null set has a null preimage for each sigma. Fubini gives the claim for almost every (x,m).
7. Transport ODE. The ODE on each path uses the smooth interior array, which is continuous along the path. So (3.5) is a classical ODE with smooth coefficients. Only the bound of the coefficient is an L^1 bound. No Caratheodory theory and no trace of a W^{1,s} function is needed. I recommend that the text says this directly. Severity: cosmetic.

### 2.5 Step 4 and (3.2): CORRECT
nu{I_e > R} <= R^{-s} q0 C0^2 B^{3+s} r^{-1}. The count is 4 edges x 3 fields x (N-1) sizes = 12(N-1).

### 2.6 Step 5: CORRECT
1. The F_i commute, because r is constant. Koszul: g(nabla_i F_j, F_h) = (1/2)(F_i G_jh + F_j G_ih - F_h G_ij). Contraction with W = V^i r F_i gives the formula in the text.
2. Each r F_i has coordinate length at most 1. Each of the three terms has operator norm at most 2 sqrt2 Q. So |A(W)| <= 3 sqrt2 C0 Q <= 3 sqrt2 Q^2. C2 = 3 sqrt2 is a valid universal value.
3. nabla_{gamma'} F_j has chart components M_j' + Gamma(y') M_j, and it equals (M A)_j. So M' = M A(l_j W) - Gamma(M f) M.
4. Integration over 4 edges: 4 K N l C2 Q^2 <= 1/2 by (S1), and 4 sqrt2 K^2 N l r R <= 1/2 by (S2). So |M| <= C1 + 1 < 2 C1 + 1 = K. The position moves at most 4 sqrt2 K N l r < 1/(2B) by (S3). Both improvements are strict.

### 2.7 Step 6: CORRECT
tau = 4 sqrt2 K N l r R <= 1/(2K) <= 1/2. e^tau - 1 <= 2 tau there. The loop closes, so the frame matrix at the end is M(0). A frame column a has chart column M(0)a, so H = M(0)^{-1} P M(0). |H - Id| <= C1^2 * 2 tau = 8 sqrt2 C1^2 K N l r R.

### 2.8 Step 7: CORRECT
1. A_e = lambda A(+-W)(x + c_e(sigma, lambda)), c_e linear in lambda. d_lambda^k A_e = lambda (k-th derivative) + k ((k-1)-th derivative), and lambda <= N. Each derivative of A(W) is a sum of products (derivative of G^{-1})(derivative of G), so it is at most C(N) Q^2. The order of G is at most N+1.
2. Power of Q. |A_e| integrates to at most C2 N l Q^2 <= 1/(8K) by (S1). Let p_k bound d_lambda^k P. Then p_k <= C sum_{j=1..k} Q^2 p_{k-j}, so p_k <= C Q^{2k}. The Leibniz rule for four edges gives Q^{2N}. The power is correct. C3 can depend on N only, because Q >= C0.
3. Vandermonde: l^2 C_2 = sum_j (W^{-1})_{2j} [H(jl) - Id - Rem(jl)], |Rem(jl)| <= C3 Q^{2N} (N l)^N. This gives the displayed bound. N >= 3 is needed and is assumed.
4. Curvature. In a frame with zero connection form at x, the boundary integral is O(lambda^2), and the second-order term is O(lambda^4). Stokes gives C_2 = -R(d_v, rX) for the convention R(X,Y) = [nabla_X, nabla_Y] and the first edge d_v. Test A confirms the sign. C_1 = 0.
5. Powers of r. C_2 F1 = -+ r * r^{-1} R(d_v, X) d_v. So g(C_2 F1, X) = -+ D(X,X), with no power of r. The estimate |X^t G C_2 e_1| <= sqrt2 C0 |C_2| is correct.
6. Polarization. D(X,Y) = R(d_v,X,d_v,Y) is symmetric by pair symmetry. |D_12| <= (1/2)(3 max_X |D(X,X)|). This gives 3/2.
7. Collection of the factors gives (3.3) exactly: (3/2) sqrt2 C0 v_N l^{-2} {8 sqrt2 C1^2 K N l r R + C3 N^N Q^{2N} l^N}.

## 3. Corollary 3.3

### 3.1 Rates: CORRECT
1. nu(Z): r^{-1} R^{-s} = r^{-1 + 1 + s delta} = r^{s delta}.
2. First term: r R / l = r^{1 - 1/s - delta - delta'} = r^{omega - delta - delta'}, and the exponent is > a.
3. Second term: Q^{2N} l^{N-2} <= C_eps^{2N} r^{(N-2) delta' - 2N eps}. This is o(r^a) for small eps. So Q <= C_eps r^{-eps} for every eps is sufficient. The eps in the text means 2N eps; this is only a new name.
4. (S1) needs 2 eps < delta'. (S2) has the exponent delta' + omega - delta > 0. (S0) and (S3) are clear.

### 3.2 Uniform choice: CORRECT
a = delta = delta' = omega/4, N = 4. delta + delta' = omega/2 < 3 omega/4 = omega - a. (N-2) delta' = omega/2 > a. s delta = (s-1)/4. N+1 = 5 derivatives.

### 3.3 Comparison with s = 2: CORRECT
N = 18, delta = 1/32, delta' = 1/16 gives 1/16 and 13/32, and l^{16} = r. These are (7.13) and (7.14) of the preprint.

### 3.4 "Compatible if and only if s > 1": statement CORRECT, attribution ERROR (cosmetic)
r^{-1} R^{-s} -> 0 means R >> r^{-1/s}. r R -> 0 means R << r^{-1}. Both hold for some R if and only if s > 1.
But Remark 3.5.1 names (S2). (S2) bounds l r R, not r R. At s = 1 the pair (S2), (3.2) is compatible: take l = r^{delta'}, R = r^{-1-delta}, 0 < delta < delta'. The condition that fails at s = 1 is the first term of (3.3), r R / l -> 0.
Corrected remark: "The place where s > 1 is necessary is the pair (3.2) and the first term of (3.3)." The proof does not use the wrong attribution.

## 4. Numerical tests
Code: <repo>/kerr_w1s/referee/holonomy_test.py and example_test.py (run with referee/.venv/bin/python). Both scripts finish with all assertions true.

### 4.1 Test A: second-order coefficient on a random metric: PASS
Random non-diagonal Lorentzian Gram matrix G(x) in the frame F with ordinary jets of order 1; r = 1, 1e-1, 1e-3, 1e-6; three fields X. The transport uses the Step 5 formula for A(W). The comparison tensor is the Riemann tensor from the coordinate Christoffel symbols, computed separately.
1. The full matrix C_2 agrees with -R(d_v, rX) in F. Relative error at l = 0.01: 8e-8 to 1.2e-5.
2. The error decreases by a factor of 11 to 22 when l is halved, for N = 6. The expected factor is 2^{N-2} = 16. This confirms the power l^{N-2}.
3. g(C_2 F1, X) = -D(X,X) to 1e-7 for r <= 0.1 and 1.4e-5 for r = 1. No factor of r remains.
4. My first version had a fixed tolerance of 1e-5 at one value of l and stopped at relative error 2.4e-5. The cause was the interpolation error. I replaced it by the convergence test above, with tolerance 1e-4.

### 4.2 Test B: explicit metric with a null singularity: PASS
g = -2 du dV + f(V)^2 (dth1^2 + dth2^2), f = 1 + |V|^b, 0 < b < 1, V = -e^{-v}, r = e^{-T}. The metric is continuous across V = 0. |Gamma| ~ |V|^{b-1}, so Gamma is in L^s near V = 0 if and only if b > omega = 1 - 1/s. In the frame F, G and its jets are bounded, so Q is constant. Sympy gives D(d_1,d_1) = -b(1-b) f |V|^b exactly. So |D| ~ r^b. The metric is not vacuum; the lemma does not need vacuum.
1. Consistency. If Gamma is in L^s, then omega < b, and |D| ~ r^b is smaller than r^{omega - delta - delta'}. The inequality holds in all 10 tested cases with finite norm.
2. Contrapositive. If omega > b (and delta + delta' < omega - b), the ratio |D| / r^{omega - delta - delta'} tends to infinity, and the L^s norm is infinite. All 7 such cases agree. In the borderline case b = omega = 1/2 the norm is infinite and the ratio is small; this is not a contradiction.
3. Sharpness. The supremum of permitted omega is b. So the exponent omega in the lemma cannot be increased.
4. Step 6. The measured ratio |H - Id| / (l r I_e) is constant in r (0.077, 0.049, 0.020 for b = 0.2, 0.5, 0.8), for T = 4 to 16. Fitted exponents: |H - Id| 0.227, 0.510, 0.803; I_e -0.773, -0.491, -0.197. The expected values are b and b - 1 up to the factor f.
5. Limit of the test: the constants in (3.3) were not evaluated, because C3 is not explicit.

## 5. Assembly 3.6

### 5.1 Definition 3.5 and Props. 3.4, 3.6 with L^s: CORRECT
1. Lemma 3.3 uses only absolute continuity of the L^1 integral. (3.7) and (3.8) are linear in Gamma. The Jacobian (3.4) uses no metric derivative.
2. Prop. 3.4(i): g~^{-1} is continuous, so Gamma~ is in L^s_loc, and its norm on a precompact chart is finite.
3. Prop. 3.6 uses Lebesgue density, Lemma 2.4, and corner nullity. None of them contains the extension or s.
4. The cross-reference "Section 2.11, item 4" is correct.

### 5.2 (H1)-(H3) against the preprint: CORRECT
| Hypothesis | Source in the preprint | Result |
|---|---|---|
| Frame, |G| + |G^{-1}| <= C0 | (6.11), (6.15), (7.6) | Same. For the nearby datum: Prop. 6.3, finite persistence. |
| Jets of order N+1 <= Q | (7.6), order 30, Q = e^{o(T)} on the larger box | Order 5 is sufficient for N = 4. Take Q >= C0. e^{o(T)} is the same as "<= C_eps r^{-eps} for every eps". |
| Margin rho0 | "with a fixed margin", Lemma 2.4(ii) | Same. |
| Charts, bound B, margin 1/B | Def. 3.5(i), "on the whole of every V_j" | Same. "At most B" charts is sufficient. |
| Parameters | (7.4): dv du d^2theta dpi_u d^2P, fixed momentum box | Same. P_T is compact, so it is Borel. |
| Tangent bound, unit timelike | Prop. 6.3, (6.14) | Same. |
| Good set | G_T, before (7.13) | The set in (7.26) is only measurable, but it is a subset of the Borel set P_g of each metric. Sufficient. |

### 5.3 Use of the conclusion in Theorem 7.4: CORRECT
The proof uses only this: outside a set of measure o(1), |D(g_d)| and |D(g_hat_T)| are o(A_T), with constants that depend on B and the observation bounds. The extension of the second datum changes with T, but B is fixed. The constants in Lemma 3.2 do not depend on the extension. (7.26) and (7.27) contain no s and no alpha.
With alpha = kappa omega/4, A_T = r^{omega/4} = r^a. Corollary 3.3 gives |D| = o(r^a). This is the required statement.

### 5.4 Countable union: CORRECT
L^s_loc is contained in L^{s_n}_loc for s_n <= s. For each s > 1 some s_n = 1 + 1/n is <= s. alpha may depend on n, because U_eps is fixed in Prop. 2.2 before alpha. Each E_{s_n}(O,B) is nowhere dense, so the union over (n,O,B) is meagre.
Cosmetic: item 1 fixes s in (1,2), but s_1 = 2. Use n >= 2, or delete the restriction. Lemma 3.2 holds for all s in (1, infinity).

### 5.5 Item 3, Sections 4-6 with alpha = kappa omega/4: NOT CHECKED in full (GAP in this review)
1. I searched for each printed occurrence of alpha in the text and read the lines. The visible conditions are zeta P < alpha/2, 2 alpha - eta > alpha, 2 alpha (1 - theta) > (1 + c1) alpha, and T e^{-alpha T/2} -> 0. Each can be satisfied for every alpha > 0, with zeta and eta chosen after alpha. The only place that needs an upper bound on alpha is (7.14)/(7.22). This agrees with VERIFY.md Section 1.2.
2. Prop. 6.2 is homogeneous. The signal is A_T lambda^2 e^{-o(T)}. The errors are A_T lambda e^{o(T)}, A_T^2 lambda^P e^{o(T)}, and e^{-(1+c) alpha T} e^{o(T)}. It holds for every alpha > 0 if zeta P < alpha.
3. I did not check the proofs of Lemma 5.2, Prop. 5.3, or Sections 4.1-4.4. A dependence on alpha that is hidden in an estimate and not printed would not be found by my search. A smaller alpha is a larger packet, so this is the direction with risk.

## 6. Not checked
1. The proofs of Prop. 4.1, Lemma 4.2, Lemma 5.2, Prop. 5.3 (Section 5.5 above).
2. The two companion papers. This includes the claim "any fixed alpha > 0" for C1 Cor. 4.8 and Cor. 5.3, and the independence of the launch patch from alpha.
3. The correctness of Theorem 1.2 and of its imported inputs.
4. Prop. 2.2, Prop. 2.3, and the causal homotopy arguments of Section 3, beyond their independence from s.
5. The formulas of the preprint were read as extracted text, not as page images.
6. VERIFY.md Section 4 (novelty) and the quoted external sources.
7. An explicit value of C3, and a numerical test of (3.3) with all constants.
8. No Lean formalization.
