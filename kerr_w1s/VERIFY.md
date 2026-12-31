# Verification: W^{1,s} extension of family 264 for all s > 1 (2026-12-27)

Labels. [P] = checked against the text of the main paper. [C1], [C2] = companion papers. [D] = derived here. [U] = unverified.
"Main paper" = "Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime", 59 pp. I read all 59 pages as extracted text, and pages 20, 54, 55 as images.
Notation: r = e^{-kappa T}, A_T = e^{-alpha T}, omega = 1 - 1/s.

## 1. Independent trace (completed before I read LIT.md Section 7.1)

### 1.1 Places where the exponent 2 of the connection appears

| Place | Quote | Role |
|---|---|---|
| Def. 1.1, Sec. 1.1 | "whose components belong to W^{1,2}_loc in smooth charts" | Definition. Change to s. |
| Sec. 1.1, after Def. 1.1 | "Raising or lowering the first index therefore preserves L2" | Needs only that g and g^{-1} are bounded. Holds for every s >= 1. |
| Sec. 1.1 | "the forward implication from W^{1,2}_loc to an L2_loc Levi-Civita connection is stated in [16, Proposition 4.4]" | Context (distributional curvature). No later step uses distributional curvature. |
| Sec. 3, opening | "its Christoffel array belongs to L2_loc in every smooth chart" | Setup. |
| Lemma 3.3, proof | "On the compact chart region, L2 integrability implies L1 integrability." | Only L^1 and absolute continuity of the L^1 integral are used. |
| Prop. 3.4, (3.7) | "int I(x) dx <= C int_{Q_l(z_c)} \|Gamma\| ds dz = o(l^3)" | Linear in Gamma. L^1 only. |
| Prop. 3.4(i) | "\|\|Gamma_j\|\|_{L^2(V_j)} <= C" | Recorded output, not an input. Finite for L^s, because each chart is precompact in a larger chart. |
| Def. 3.5(i) | "each of the metric norm, inverse metric norm, and Christoffel L2 norm is at most B" | Definition of the test. Change to L^s. |
| Sec. 7.2, preamble | "position averaging will leave exceptional measure O((rR^2)^{-1})"; "R = r^{-17/32}" | Depends on 2. |
| Prop. 7.3, (7.16) | "int \|Gamma_c(y_c(x + c_e(s,l)))\|^2 dnu_T <= (C_B\|Q\|/r) int_c \|Gamma_c(y)\|^2 dy" | Change of variables. Holds for any power. |
| Prop. 7.3, (7.17) | "Cauchy-Schwarz and the chart L2 bounds imply int I_e^2 dnu_T <= C/r" | Depends on 2. |
| Prop. 7.3, (7.18) | "Set R_T = r^{-1/2} e^{kappa T/32}. Markov's inequality applied to I_e^2" | Depends on 2. |
| Prop. 7.3, (7.20)-(7.22) | "l r R_T <= 17 e^{-17 kappa T/32}"; "C r^{1/2} l_T e^{kappa T/32}"; "C e^{-13 kappa T/32} + Q_T e^{-kappa T}" | Consequences of the choice of R_T. |
| Thm 7.4, Thm 1.2 | uses Prop. 7.3 as a black box | No new use. |

The L^2 norms in Sections 4 and 5 are energy norms of the vacuum solution. They have no relation to the exponent of the extension.

### 1.2 Places where alpha appears

| Place | Quote | Needs the value kappa/4? |
|---|---|---|
| Sec. 1.2 table | "The double-null nonlinear comparison at A_T = e^{-kappa T/4}" | Statement only. |
| Sec. 1.3 | "This is larger than sqrt(a)." | Descriptive. True for all alpha < kappa/2. |
| (4.2) | "alpha = kappa/4, A_T = e^{-alpha T}, lambda = e^{zeta T}" | Definition. |
| Sec. 4, after Prop. 4.1 | "choose an internal loss 0 < eta < min{eta_out, alpha/4}" | No. alpha > 0. |
| Sec. 4.1, end | "Linearity makes them valid at the amplitude (4.2)." | No. |
| (4.8) and next lines | "Choosing zeta P_* < alpha/2 makes it small." | No. alpha > 0. |
| end of constraint step | "at most poly(T) A_T lambda^{m+5/2} e^{o(T)}" | No. (m + 5/2) zeta < alpha. |
| after (4.9) | "bootstrap sufficiently high mixed lab-coordinate error energies by e^{-alpha T}" | No. |
| (4.12), next line | "int r_e dt_e <= eta' T for any prescribed eta' > 0" | No. The rate is arbitrary, so it can be a small fraction of alpha. |
| after (4.13) | "It strictly improves the bootstrap since 2 alpha - eta > alpha" | No. alpha > eta. |
| (4.23) | "A_T lambda^{-M} e^{C_N T + o(T)} + A_T^2 lambda^{P_N} e^{o(T)}"; "fixed inverse-q losses have been allowed on the first, linear term only" | No. M is chosen after zeta. |
| Sec. 5, header | "alpha = kappa/4, A_T = e^{-alpha T}" | Definition. |
| (5.2) | "<= e^{-(1+c) alpha T}" | No. Homogeneous in alpha. |
| (5.8), (5.9), (5.11) | "e_T = e^{-alpha T/2}"; "sup (T+1) e^{-alpha T/2} -> 0" | No. Needs T e^{-alpha T/2} -> 0 only. |
| after (5.10) | "once zeta P_N < alpha/2" | No. |
| (5.48)-(5.49) | "exp{C rho_* T + C_* nu T/2 + O(1)} <= A_T^2 e^{eta_2 T}" | No. C_* does not depend on alpha (e_T <= 1), and rho_*, then nu, are free. |
| (5.50) | "2 alpha (1 - theta) > (1 + c_1) alpha for some 0 < c < c_1 < 1/2" | No. alpha cancels. |
| Sec. 5.4 | "at most e^{-(alpha - eta_0)T} with eta_0 < alpha/2" | No. |
| (6.4), (6.7) | "Choose zeta small enough that this term is o(A_T)" | No. zeta P < alpha. |
| Prop. 6.3, proof | "relative coefficient differences ... are exponentially small" | No. |
| (7.1), Sec. 7.2 preamble | "A_T = e^{-kappa T/4}", "A_T = r^{1/4}" | Definition. |
| (7.14), (7.22) | "= o(A_T)"; "Both exponents have a strict gain over -kappa/4." | YES. This is the only use of the value, and it is an upper bound on alpha. |

### 1.3 Result of the trace [P]
No step in the main paper needs a lower bound on alpha other than alpha > 0. The only upper bound comes from (7.22). Smaller alpha means a larger packet, so the nonlinear steps are the ones at risk. They all compare A_T^2 e^{eta T} with A_T, with eta chosen after alpha.

### 1.4 A constraint in the C1 companion that must not be imported [C1]
The C1 paper propagates in a wave gauge and needs a large alpha. Its (6.2) has the error "e^{(kappa - 2 alpha + delta)T}" and its (6.3) needs "e^{-(kappa/2 + c)T}". That argument fails for alpha <= kappa/2. The main paper replaces it with the double-null comparison of Section 5. The main paper imports only: Prop. 4.6, Cor. 4.8 and Cor. 5.3 (linear and exterior steps), Remark 7.2 (attachment), and background facts. Remark 7.2 says: "The stronger estimate H = o(sqrt a) is first used in the adaptive observer construction below; it is not a geometric gluing hypothesis." So the import is consistent for small alpha.
The C2 paper gives the same warning: "Those uses require their own nonlinear amplitude estimates".

## 2. Verdict on each claim of LIT.md Section 7.1

| Item | Claim | Verdict | Deciding evidence |
|---|---|---|---|
| 2.1 | Section 3 needs only L^1 | HOLDS, s >= 1 | "L2 integrability implies L1 integrability"; (3.7) is linear in Gamma. |
| 2.2 | Exponent 2 enters only in Prop. 7.3 | HOLDS, with a correction | Definitions 1.1 and 3.5 and Prop. 3.4(i) must also change to L^s. (7.15) contains no exponent. (7.16) does. |
| 2.3 | Markov step: R = r^{-1/s} e^{delta kappa T}, measure e^{-s delta kappa T} | HOLDS | Lemma 3.2 below, step 4. |
| 2.4 | Coefficient bound r^{1-1/s-delta-delta'} + e^{o(T)} l^{N-2} | HOLDS | Lemma 3.2, step 7. At s = 2, delta = 1/32, delta' = 1/16 it gives 13/32, the value in (7.22). |
| 2.5 | Condition alpha/kappa < 1 - 1/s - delta - delta' | HOLDS, with an addition | The condition delta'(N-2) > alpha/kappa is also necessary. LIT uses it for N but omits it from the condition. |
| 2.6 | The packet alpha = kappa/4 covers s > 4/3 | HOLDS, with a correction | For s near 4/3, delta' -> 0 and N > 2 + 1/(4 delta') exceeds 18. The "thirty" jets in (7.6) and Prop. 6.3 must increase. Theorem 5.1 permits "every finite m, s". |
| 2.7 | alpha is free elsewhere | HOLDS at the level of the main paper | Section 1.2. The parts that LIT marks as only searched (Secs. 4.1-4.3, 5.2) are now read. |
| 2.8 | s near 1: alpha = kappa omega/2, delta = delta' = omega/8, N >= 7 | HOLDS | First exponent 3 omega/4 > omega/2. Second 5 omega/8 > omega/2. N = 6 gives equality and fails. |
| 2.9 | C1 Cor. 4.8 and Cor. 5.3 hold for any alpha > 0 | HOLDS; I read C1 Sections 4.5 and 5 with proofs | "Fix any alpha > 0 and put A_T = e^{-alpha T}. With this substitution, all linear conclusions of Proposition 4.6 hold". "Fix any alpha > 0. Replace the amplitude in this section by A_T = e^{-alpha T}". |
| 2.10 | Same U_eps for all s, then countable union | HOLDS | "Neither the constants below nor the orders chosen below require a further reduction of the fixed neighborhood U_eps." (Sec. 5) |

### 2.11 Attempts to refute
1. Hoelder with s < 2. Cauchy-Schwarz in (7.17) bounds (int_0^1 f)^2 by int_0^1 f^2. Jensen gives the same for each s >= 1. There is no duality step and no pairing of two extension quantities. HOLDS.
2. Holonomy ODE. (7.19) is M' = M A - Gamma(M f) M. It is linear in Gamma. M is bounded by the stopping rule. No product Gamma * Gamma occurs. L^1 along the edge is sufficient. HOLDS.
3. Curvature. The curvature is that of the smooth interior metric. No weak curvature is formed, so the failure of Gamma * Gamma in L^1 for s < 2 has no effect. HOLDS.
4. Geodesic family. All geodesics are geodesics of the smooth metric inside M. "Nothing here solves an ambient geodesic equation at the boundary." No ambient existence or uniqueness is used. The measure of the family uses exact canonical volume and the L^1 bound. HOLDS for s >= 1.
5. Nonlinear error, constraint correction, bootstrap. No lower bound on alpha except alpha > 0. HOLDS.
6. Consistency as s -> 1. For each fixed s > 1 take alpha = kappa omega/4, delta = delta' = omega/4, N = 4. Both exponents equal or exceed omega/2 > omega/4. N does not grow as s -> 1. All constants and T thresholds can diverge as s -> 1. This is harmless, because the union over s_n is countable. HOLDS.
7. Independent scaling test [D], heuristic. A packet with metric size A_T and frequency lambda in v has d_V(metric) of size A_T lambda/r on a set of V-length r, where V is a regular coordinate with dV = r dv. So its connection satisfies int |Gamma|^s ~ (A_T lambda)^s r^{1-s}. This diverges if and only if alpha/kappa < 1 - 1/s (up to zeta). This is the same threshold as Lemma 3.2. So the exponent in Lemma 3.2 is the natural one, and no smaller amplitude restriction is hidden in the packet size. This is a consistency check, not a proof.

### 2.12 The endpoint s = 1
The argument fails at s = 1, for each alpha > 0. It also fails for L log^p L: that class gives r R of size T^{-p} at best, and A_T is exponentially small. This agrees with the expectation that W^{1,1} extensions exist (Zenodo 25110872 and 25620798 state this for their classes). For the data of Theorem 1.2 the existence of a W^{1,1} extension is [U].

## 3. The general-s lemma [D]

### 3.1 Hypotheses
Fix s in (1, infinity), an integer N >= 3, and constants C0, B, Q >= 1 with B an integer and Q >= C0, and numbers 0 < r <= 1, rho0 > 0, q0 > 0. |.| is the Euclidean or operator norm. A constant called "universal" is a pure number.

(H1) Box, frame, jets. E is a Borel subset of R^4 with coordinates x = (v, u, theta1, theta2). E' is an open set that contains the closed rho0-neighborhood of E. g is a smooth Lorentzian metric on E'. The frame is F0 = d_u, F1 = r^{-1} d_v, F2 = d_theta1, F3 = d_theta2, and G_ij = g(F_i, F_j). On E':
|G| + |G^{-1}| <= C0, and |d^beta G| + |d^beta G^{-1}| <= Q for 1 <= |beta| <= N+1 (ordinary coordinate derivatives).

(H2) Extension. M~ is a smooth Hausdorff 4-manifold with a continuous Lorentzian metric g~ in W^{1,s}_loc. iota is a smooth isometric embedding of (E', g) onto an open subset of M~. There are B charts psi_c : U_c -> V_c, V_c open in R^4, with |g~_c| <= B, |g~_c^{-1}| <= B, and ||Gamma~_c||_{L^s(V_c)} <= B on all of V_c. Here |Gamma| at a point is the supremum of the operator norm of the matrix (Gamma(xi))^a_b = Gamma^a_{kb} xi^k over |xi| <= 1, and Gamma~_c is a fixed Borel representative of the weak Christoffel array.

(H3) Parameters. P is a Borel subset of E x Q0, where Q0 in R^3 is a Borel set with |Q0| <= q0. nu is Lebesgue measure on P. U : P -> R^4 is Borel. U(x,m) is the F-component column of a g-unit timelike vector at x, and |U| <= C0. The good set P_g is the set of (x,m) in P for which some c satisfies: iota(x) in U_c, dist(psi_c(iota(x)), R^4 \ V_c) >= 1/B, and the chart column U_c of the vector U satisfies |U_c| <= B.

Volume factor. No separate hypothesis is needed. det G = r^{-2} det g_coord and |det G^{-1}| <= C0^4, so |det g_coord|^{1/2} >= r C0^{-2}. Hence
dx <= C0^2 r^{-1} d vol_g on E'.   (3.1)

Set D(X,Y) = g(R(d_v, X) d_v, Y) for X, Y in span(d_theta1, d_theta2), and |D| = max_{A,B} |D(d_thetaA, d_thetaB)|.
Set C1^2 = max{ (C0 + 2 C0^4) B^4 (B + 2 B^4)^3 , (B + 2 B^4) C0^4 (C0 + 2 C0^4)^3 } and K = 2 C1 + 1.

### 3.2 Lemma (averaged holonomy obstruction in L^s)
There are constants C2 (universal), C3 = C3(N, C0) and v_N (depends on N only) with the following property. Let 0 < l <= 1 and R > 0 satisfy
(S0) 5 N l <= rho0,
(S1) 4 C2 K N l Q^2 <= 1/2,
(S2) 4 sqrt2 K^2 N l r R <= 1/2,
(S3) 4 sqrt2 K N l r < 1/(2B).
Then there is a measurable set Z in P_g with
nu(Z) <= 12 (N-1) q0 C0^2 B^{3+s} r^{-1} R^{-s},   (3.2)
and for every (x,m) in P_g \ Z
|D(x)| <= (3/2) sqrt2 C0 v_N { 8 sqrt2 C1^2 K N r R / l + C3 N^N Q^{2N} l^{N-2} }.   (3.3)

### 3.3 Corollary (rates)
Suppose (H1)-(H3) hold for a family r -> 0 with C0, B, N, rho0, q0 fixed and Q = Q(r) <= C_eps r^{-eps} for every eps > 0. Let omega = 1 - 1/s and 0 < a < omega. Choose delta, delta' > 0 with delta + delta' < omega - a, and N with (N-2) delta' > a. Put l = r^{delta'} and R = r^{-1/s - delta}. Then
nu(Z) <= C r^{s delta} -> 0, and |D| <= C r^{omega - delta - delta'} + C_eps r^{(N-2) delta' - eps} = o(r^a) on P_g \ Z.
Proof. (S0), (S1), (S3) hold for small r. (S2) holds because l r R = r^{delta' + omega - delta} and delta < omega. Insert in (3.2) and (3.3).
Choice that is uniform in s: a = omega/4, delta = delta' = omega/4, N = 4. Then both exponents are omega/2 (minus eps), and nu(Z) <= C r^{(s-1)/4}. Only five derivatives of G are used, for every s > 1.

### 3.4 Proof of Lemma 3.2
Step 1 (base frame bound). For a Lorentzian Gram matrix G and a unit timelike column U put K(G,U) = G + 2 (GU)(GU)^t. K(G,U) is positive definite: for the vector aU + Z with g(U,Z) = 0 its value is -a^2 + g(Z,Z) + 2a^2 = a^2 + g(Z,Z). By the determinant lemma, det K = det G (1 + 2 U^t G U) = -det G >= C0^{-4}. Also |K| <= C0 + 2 C0^4. So the smallest eigenvalue of K is at least C0^{-4} (C0 + 2 C0^4)^{-3}. The same holds in the chart, with B in place of C0. Let M be the matrix whose columns are the chart components of F_i. Then G = M^t g~_c M and U_c = M U, so K(G,U) = M^t K(g~_c, U_c) M. Comparison of the largest and smallest eigenvalues gives |M|, |M^{-1}| <= C1 at a good base point.

Step 2 (loops). For (x,m) in P_g let c be the least admissible index. This is a Borel selection. For X in {d_theta1, d_theta2, d_theta1 + d_theta2} and l_j = j l, 1 <= j <= N-1, take the closed coordinate rectangle from x with displacements l_j d_v, l_j r X, -l_j d_v, -l_j r X, each edge with parameter sigma in [0,1]. The total Euclidean length is at most l_j (2 + 2 sqrt2) <= 5 N l <= rho0, so the loop is in E'. The F-velocity on each edge is f = l_j r V with V constant and |V| <= sqrt2, because d_v = r F1.
Stop at the first time at which |M| = K or the chart position has moved the distance 1/(2B). Before the stop the chart position stays in a compact subset of V_c. The path cannot leave U_c first: psi_c^{-1} of that compact set is compact, so it is closed in the Hausdorff space M~. The pre-stop condition uses suprema over rational earlier times of continuous functions, so it is Borel.

Step 3 (change of variables). For an edge e and fixed sigma, the position is x + c_e(sigma), with c_e independent of (x,m). The map x -> psi_c(iota(x + c_e(sigma))) is smooth and injective where it is defined. Isometry, (3.1), and |det g~_c|^{1/2} <= B^2 give dx <= C0^2 B^2 r^{-1} dy. No bound on the Jacobian matrix is used. Put
I_e(x,m) = int_0^1 1{before the stop} |Gamma~_c(y_e(sigma))| d sigma.
Jensen's inequality on [0,1] (s >= 1) and Tonelli give, after enlargement of the nonnegative integrand to all m in Q0 and all x with position in U_c,
int_{P_g} I_e^s dnu <= sum_{c <= B} q0 C0^2 B^2 r^{-1} int_{V_c} |Gamma~_c|^s dy <= q0 C0^2 B^{3+s} r^{-1}.   (3.4)
On the open set iota(E') the weak array equals the smooth Christoffel array almost everywhere. For fixed sigma the preimage of the exceptional null set is null, so by Fubini, for almost every (x,m), I_e is the integral of the smooth array.

Step 4 (exceptional set). Let Z be the union of the sets {I_e > R} over 4 edges, 3 fields X and N-1 sizes, together with the null sets of Step 3. Chebyshev's inequality with exponent s and (3.4) give (3.2).

Step 5 (no stop). The fields F_i commute. Koszul's formula for W = V^i r F_i gives the connection matrix
A(W)^k_j = (1/2) G^{kh} { V^i (r F_i) G_jh + (r F_j) V^i G_ih - (r F_h) V^i G_ij }.
Each r F_i is r d_u, d_v or r d_thetaA, so its coefficients are at most 1. Hence |A(W)| <= C2 Q^2 for |V| <= sqrt2. (This is why loops with sides d_v and r X are used. The factor r^{-1} in F1 is cancelled.) Along an edge the identity
M' = M A(l_j W) - Gamma~_c(M f) M   (3.5)
holds, because the columns of M are the frame vectors and the chart velocity is y' = M f. It is linear in Gamma~. Outside Z, before the stop,
|M - M(0)| <= 4 K N l C2 Q^2 + sqrt2 K^2 N l r * 4R <= 1 < K - C1, and |y - y(0)| <= 4 sqrt2 K N l r < 1/(2B),
by (S1), (S2), (S3). So neither threshold is reached, and the whole loop is in the chart with |M| < K.

Step 6 (holonomy bound). Chart parallel transport solves P' = -Gamma~_c(M f) P. The total integral of its coefficient is at most tau = 4 sqrt2 K N l r R <= 1/2. So |P - Id| <= e^tau - 1 <= 2 tau. The loop closes, so its holonomy in the frame F(x) is H = M(0)^{-1} P M(0), and
|H_{x,X}(j l) - Id| <= 8 sqrt2 C1^2 K N l r R, 0 <= j <= N-1.   (3.6)

Step 7 (extraction of the curvature). H_{x,X}(lambda) is smooth in lambda on [0, (N-1) l]. On each edge the transport matrix in F solves P_e' = -A_e P_e with A_e(sigma, lambda) = lambda A(±W)(x + c_e(sigma, lambda)) and c_e linear in lambda. By (S1), int |A_e| d sigma <= 1. A derivative d_lambda^k A_e, k <= N, uses at most N ordinary derivatives of A(W), so at most N+1 of G. It is bounded by C(N,C0) Q^2. Differentiate the equation k times, use Gronwall with the undifferentiated coefficient only, and use induction on k. This gives |d_lambda^N H| <= C3 Q^{2N}.
Write H(lambda) - Id = sum_{k<N} C_k lambda^k + Rem, |Rem(j l)| <= C3 Q^{2N} (N l)^N. The Vandermonde matrix (j^k), 0 <= j,k <= N-1, is invertible. Let v_N be the l^1 norm of the row of its inverse for k = 2. Then
|C_2| <= v_N l^{-2} { max_j |H(jl) - Id| + C3 N^N Q^{2N} l^N }.
The coefficient C_2 is the matrix of ±R(d_v, r X) in F(x): choose a frame that agrees with F at x and whose connection form vanishes at x. Its connection form is O(lambda) on the rectangle. The transport is Id minus the boundary integral of the form up to O(lambda^4), and Stokes' theorem gives the curvature. The two holonomy matrices are equal, because the loop closes at x and the two frames agree at x.
Multilinearity gives g(C_2 F1, X) = ± g(R(d_v, r X) r^{-1} d_v, X) = ± D(X,X), with no factor of r. So |D(X,X)| <= sqrt2 C0 |C_2|. Pair symmetry of R makes D symmetric, and 2 D_12 = D(X_3,X_3) - D_11 - D_22 with X_3 = d_theta1 + d_theta2. This gives the factor 3/2 and (3.3). QED.

### 3.5 Remarks
1. The proof closes for every s in (1, infinity). The place where s > 1 is necessary is the pair (S2) and (3.2): r^{-1} R^{-s} -> 0 and r R -> 0 are compatible if and only if s > 1.
2. Einstein's equations are not used. Kerr is not used.
3. At s = 2 and N = 18, delta = 1/32, delta' = 1/16, the corollary gives Prop. 7.3 with its exponents 1/16 and 13/32.
4. The conclusion holds on all of P_g \ Z with constants that depend only on the listed bounds. This uniformity is needed, because the second datum in Theorem 7.4 changes with T and has its own extension.

### 3.6 Assembly of the theorem for s > 1 (conditional on family 264)
Claim. With the same U_eps as Theorem 1.2, the set of d in U_eps whose development has a future extension of class C^0 with W^{1,s}_loc metric for some s > 1 is meagre.
1. Fix s in (1,2). (For s >= 2 the class is contained in W^{1,2}_loc.) Define E_s(O,B) as Definition 3.5 with L^s in place of L^2.
2. Prop. 3.4 and Prop. 3.6 hold with L^s, by Section 2.11, item 4. So the extendible set is contained in the union of E_s(O,B).
3. Put alpha = kappa omega/4. Run Prop. 4.1, Theorem 5.1, Props. 6.1-6.3 with this alpha. The order of choices is: alpha; then m, output orders and the interpolation ratio; then the losses eta, rho_*, nu as fractions of alpha; then zeta; then the accuracy M; then T. All conditions in Section 1.2 are satisfied.
4. In the proof of Theorem 7.4 replace Prop. 7.3 by Corollary 3.3 with a = omega/4, applied separately to g_d and to the nearby datum. The measure count (7.26)-(7.27) does not involve s. So E_s(O,B) is nowhere dense.
5. Take s_n = 1 + 1/n. Since C^0 with W^{1,s}_loc is contained in W^{1,s_n}_loc for s_n <= s, a countable union gives the claim. eps does not depend on s.

### 3.7 Weakest steps
1. The imported 278 pages. The lemma is elementary. The packet, exterior, and interior estimates are unrefereed.
2. Inside the assembly, the weakest step is item 3: Theorem 5.1 with a larger packet (Lemma 5.2 and Prop. 5.3). I traced alpha through these proofs. I did not re-derive each commutator and current estimate. The claims with the largest load are: no inverse lapse in the quadratic defect (4.23), no reverse arrow in (5.46), and independence of C_* in (5.48) from the packet. If one of them fails, it also endangers the case s = 2, because these three claims are used in the same form for alpha = kappa/4.

## 4. Novelty

### 4.1 Findings
| Source | Content | Effect |
|---|---|---|
| Main paper, C1, C2 | No remark on exponents other than 2. The main paper cites Cameron-Sbierski for "s > 1, in the strongly spherically symmetric category". | Does not preempt. |
| https://zenodo.org/records/25620798 (Iarochkin, Mamleev, Solganik, Yurov, 22-25 Dec 2026). LIT.md does not mention it. | Vacuum interiors of Luk-Sbierski, no symmetry. Conditional on that preprint and on 12 estimates. "No p > 1 allows a p-integrable connection; p = 1 is attained." On family 264: "it does not treat 1 < p < 2 and says nothing about individual data". "None of the results is a form of strong cosmic censorship for generic data." | Closest result. It does not cover Kerr Cauchy data. It confirms the gap, and it shows that competitors know the gap. |
| https://zenodo.org/records/25110872 (Li, 12 Dec 2026); also https://hexagonmath.org/abs/2612.01346 | Characteristic data of Luk's class, 1 < p <= 2. "We do not claim that the actual Kerr Cauchy development is represented by this product". | Does not preempt. |
| https://zenodo.org/records/25084916 (Li, 11 Dec 2026) | Spherical Einstein-Maxwell-scalar, sharp threshold p > 1. "not general nonspherical or Kerr data" | Does not preempt. |
| https://zenodo.org/records/25243096 and https://zenodo.org/records/25267147 (Li) | Plane waves; T^2-symmetric vacuum. | Abstracts only. Does not preempt. |
| https://arxiv.org/abs/2609.05167 (Cameron-Sbierski) | s > 1, spherically symmetric extensions. | Does not preempt. |
| https://arxiv.org/abs/2610.35012 , https://arxiv.org/abs/2612.08523 | C^0-inextendibility of exact Kerr or Kerr-Newman realizations. | Different question. Abstracts only. |

### 4.2 Reported errors in family 264
None found. Checked: history.md of openai/math and of mathcommunity/oai-math-revised (no entry for 264 or Kerr; the 7 Oct withdrawals concern Weil classes and K3 surfaces); AGENT_NOTES.md of the three papers in oai-math-revised (collected 21 Oct: "Comments and discussion - None found"); GitHub issue search; https://postcutoff.com/e/2026-10-06-openai-strong-cosmic-censorship-near-kerr/ (25 Dec: "no error has been reported"); https://aiprovedwhat.com/episodes/264-strong-cosmic-censorship-kerr/ (26 Dec: "The preprints have not been revised"). The last two are AI-assisted trackers.
Sung-Jin Oh (Berkeley) organizes a reading group on the claim (https://math.berkeley.edu/~sjoh/pdfs/understanding-essay.pdf, as reported by postcutoff). No verdict was found. All sources that comment name the Haefner-Hintz-Vasy input (arXiv:2506.21183) as the dependency that most needs an expert check.

### 4.3 Status
I found no result or remark that gives generic W^{1,s} inextendibility, 1 < s < 2, for Kerr Cauchy data. The extension is short (one changed proposition and one changed parameter). An expert or an AI system that reads the paper with this question can find it fast. The priority risk is high.

## 5. Not read or not checked
1. C2 companion (151 pp.): I read the introduction in part and searched for amplitude conditions. I did not read its Props. 7.3-7.7, 8.1-8.2, 9.6-9.10, D.1, D.2, nor its use of Haefner-Hintz-Vasy.
2. C1 companion: I read Section 1 in part, Sections 4.5 and 5, and Remark 7.2. I did not read Prop. 3.10, Prop. 4.2, Prop. 4.4, Lemma 4.3, Lemma 4.5, Section 6, the proof of Prop. 7.1, or Section 8.
3. Main paper: I followed the logic of every section and all alpha conditions. I did not re-derive Lemma 5.2, Prop. 5.3, (4.16), (4.18), or (6.5)-(6.7) line by line.
4. The correctness of Theorem 1.2 itself is [U].
5. Existence of W^{1,1} extensions for the data of Theorem 1.2 is [U].
6. The Zenodo and Hexagon papers: I read abstracts, scope sections, and introductions in part. I did not check their proofs.
7. The Zenodo, arXiv, Hexagon, and GitHub searches used keywords. Papers with other terms, private work, and results of the reading group can be missing. arXiv listings after about 20 Dec 2026 were covered only by the API queries.
8. No Lean check and no independent second reader of Lemma 3.2.
