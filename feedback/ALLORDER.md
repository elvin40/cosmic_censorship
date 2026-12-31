# Positivity at all orders in the amplitude, and the sharp inequality at finite amplitude (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts: `allorder/`.
Labels: PROVED (all steps are here or in a cited section), EXACT (rational arithmetic by computer), NUMERICAL (double precision, not certified), CONJECTURE, REFUTED (numerically), CITED, OPEN.

## 1. Results

Notation: K(V;s) is the blueshift integral at arrival for the data s·h, λ = e^{−K}, W = 1 − λ. K₂(h) is the coefficient of s² of W. The interval is scaled to V = 1. P₀(u) = ∫_u^1(h − mean of h on [u,1])²dv, K₂ = ∫₀¹P₀(1−u)^{−2}du, and S(h) = ½∫₀¹P₀²(1−u)^{−2}du.

| no. | statement | label |
|---|---|---|
| 1.1 | **The goal is not reached.** Nonnegativity of all Taylor coefficients of W is neither proved nor refuted. | OPEN |
| 1.2 | **Theorem 1 (sharp inequality at finite amplitude, small slope).** There is a universal q₀ > 0 with this property. If h ∈ C¹ and V·sup abs(h′) ≤ q₀, then ½s∂_sK ≥ e^K − 1 + S(h) at s = 1. So s∂_sK > 2(e^K − 1) if h is not constant. q₀ is not computed. | PROVED (Section 5) |
| 1.3 | Consequence: W(s)/s² is strictly increasing for 0 < s ≤ q₀/(V·sup abs(h′)). Before, the range s₀(h) had no uniform lower bound. | PROVED |
| 1.4 | **Theorem 2 (explicit constant).** If V·sup abs(h′) ≤ 0.037, then W ≥ K₂(h) + S(h). | PROVED (Section 4) |
| 1.5 | An exact formula, linear in the metric factor, for the rate of K₂ + S on one cone at any field strength (3.2, 3.3). | PROVED, checked |
| 1.6 | **Conjecture (I):** an explicit inequality on one cone, without evolution (6.1). It has a margin of 28 % in all searches, also for very strong fields. | CONJECTURE, NUMERICAL |
| 1.7 | (I) implies, for **every** regular solution: K₂(h) + S(h) < 1 and W ≥ K₂ + S. So K₂(h) ≥ 1 would exclude dispersal without any other assumption. | implication PROVED (6.2) |
| 1.8 | **Conjecture (M):** for n independent fields f₁,…,f_n with weights a_i, the coefficient of a₁⋯a_n in W is ≥ c_n·ΠK₂(f_i), c_n > 0. It contains 1.1. Tested for n = 2, 3, 4. | CONJECTURE, NUMERICAL (7.1) |
| 1.9 | "W is a Pick function of s²" is false. W₄ is not convex as a function of the covariance of the fields. | REFUTED (7.2, 7.3) |

1.10 Theorem 1 does not give nonnegative coefficients, and it does not give concavity of λ in s². It gives the inequality that the chain needs, but only for weak slopes. The threshold is far outside this range.

## 2. Notation and facts used

2.1 **Flow.** Take x = r/r_V ∈ [0,1] on an outgoing cone and s = −log r_V (from here s is this time, and the amplitude is written as t = (amplitude)²). For a function f on [0,1]: φ_f = x^{−1}∫₀^xf, θ_f = f − φ_f. θ = θ_h, A = ∫₀^xθ²dx/x, B_x = x^{−2}∫₀^xe^Aθ² / ∫₀¹e^A, B(1) = 1. CONVEX_PROOF_2.md Proposition 1:
 (2.1) h_s = X(h) = (B−x)h_x + B_xθ, K_s = k(h) = B_x(1), K(h) = ∫₀^∞k(h(s))ds.
If q = sup abs(h_x) and q² ≤ 0.05, the solution is regular and the slope decreases (same file, 4.3).

2.2 **Variables on one cone.** For x = v ∈ [0,1): τ = v/(1−v) ∈ [0,∞), γ_f(τ) = (1−v)(f(v) − mean of f on [v,1]). For d > 0 (index f omitted):
 J = ∫₀^dγ, U = J/d, 𝖡 = ∫₀^dJ, N = ∫₀^dJ², S₁ = ∫₀^dτγ², S₂ = ∫₀^dτ²γ², β = γ − U, P = ∫₀^dβ² = ∫₀^dγ² − J²/d,
 E = ∫₀^∞γ² = P(∞), e(d) = ∫_d^∞γ², ℒ = E − P = e + J²/d.
At v = d/(1+d): θ = (1+d)β, and P(d) = ∫₀^vθ²dx (W4_PROOF.md 2.4 with a = 1). Also ∫₀^∞e dτ = ∫₀^∞τγ² = K₂ =: κ.

2.3 **Metric factor.** 𝗀 = e^A. So 𝗀′ = 𝗀P′(1+1/d). Let Q = ∫₀^d𝗀P′ and z = Q/d². Then ḡ₁ := ∫₀¹e^Adx = 𝗀_∞ − Q_∞, k = Q_∞/ḡ₁, and P ≤ Q ≤ 𝗀_∞P. From (Q/d)′ and 𝗀′: ∫₀^∞z dd = ∫𝗀P′/d = 𝗀_∞ − 1 − Q_∞.

2.4 **Hardy inequalities.** For every f:
- ∫U² ≤ 4E. ∫(𝖡/d²)² ≤ (16/9)E, since 𝖡/d² = ∫₀¹ρU(ρd)dρ and ∫₀¹ρ^{1/2}dρ = 2/3.
- J² ≤ dE. ∫S₁d^{−2} = E. ∫S₂d^{−2} = κ.
- ∫J⁴d^{−2} ≤ 16∫J²γ² ≤ 16Eκ, since (J²)′ = 2Jγ. ∫(N/d²)² ≤ (4/9)∫J⁴d^{−2}.

2.5 **Small slope.** If abs(h_x) ≤ q, then abs(θ) ≤ qx/2, and with b = 1+d:
 abs(γ) ≤ q/(2b²), abs(β) ≤ qd/(2b²), P ≤ q²d³/(12b³), abs(J) ≤ q/2, A ≤ q²/8, κ + E ≤ Cq².
C denotes universal constants.

## 3. Exact formulas on one cone

3.1 **An added field on a given background.** Let X⁰[f] = (B−x)f_x + B_xθ_f, with B from h. Let K₂(f,f′) be the bilinear form of K₂.
 (3.1) **ḡ₁·2K₂(f,X⁰[f]) = −E_f(1+∫z) + ∫₀^∞z·𝒬[f]dd, 𝒬[f] = dβ_f²(1+d)² + P_f + 2S₁_f + S₂_f − 2U_f𝖡_f − N_f.**
- *Proof.* Use labels, with r_V = 1 and C = 1 on the cone, and k(r) = r^{−2}∫₀^rθ²𝗀dr. Along rays f changes by kθ_f, and dr changes by −k dr. For the vertex v let P₀(v) = ∫_v^1(f−m_v)²dr and ρ = 1−v, m_v = mean on [v,1].
 - The mean minimizes the square. So P₀(v) changes by ∫_v^1[2(f−m_v)kθ_f − k(f−m_v)²]dr = ∫_v^1k[θ_f² − (φ_f−m_v)²]dr.
 - dρ/ρ² changes by the factor 2k̄_v − k(v), k̄_v = mean of k on [v,1]. The cone moves its vertex, and this gives −P₀(0) = −E_f.
 - Put x′ = 1/ρ = 1+τ, k dr = z dd, θ_f = bβ_f, φ_f − m_v = U_f(d) + J_f(τ). Exchange the order of integration. The term with 2k̄ is ∫z∫₀^d2(1+τ)e_f dτdd = ∫z[b²e_f(d) − E_f + ∫₀^d(1+τ)²γ_f²]. The first part cancels the term with −k(v).
 - The result is ∫z{−E_f + ∫₀^d[b²β_f² + (1+τ)²γ_f² − (U_f+J_f(τ))²]dτ}. Expand, with ∫₀^dγ_f² = P_f + U_f²d. K₂ is scale invariant, and ds = ḡ₁dy. ∎
- *Check* (`chk_field.py`, four random pairs, ḡ₁ up to 14): formula and direct quadrature agree to 1e−5 relative (example −0.291576, −0.291576).

3.2 **The rate of K₂.** Let I₀ = ḡ₁(k + DK₂(h)[X(h)]). Then
 (3.2) **I₀ = ∫𝗀ℒP′ + 2∫QP′/d + 2∫QP′ + 2∫Qd^{−2}(S₁−U𝖡) + ∫Q(dγ² + S₂d^{−2}) + ∫𝗀P′(J² − N/d).**
- *Proof.* (3.1) with f = h and 2.3 give I₀ = −𝗀_∞E + Q_∞(1+E) + ∫z𝒬. Here Q_∞ − 𝗀_∞E = −∫P d𝗀 = −∫𝗀PP′(1+1/d), and Q_∞E − ∫𝗀PP′ = ∫𝗀ℒP′. Integration by parts gives ∫zP = ∫QP′/d + ∫𝗀PP′/d.
 - The remaining terms with weight Q are dβ² + d^{−2}(S₂−N). Use dβ² − N/d² = dγ² − (J²)′ + (N/d)′. Integrate by parts with Q′ = 𝗀P′. The boundary terms cancel, because N/d and J² have the same limit. ∎
- The same integration by parts holds in (3.1) for f ≠ h: replace Q(dγ²+S₂d^{−2}) and P′(J²−N/d) by the quantities of f, with the weights Q and 𝗀P′ of the background.
- Check (`i0.py`): 6.27391 from (3.2), 6.27265 from a separate discretization on 6401 points, for a field with Q_∞ = 4.28.

3.3 **The rate of G = K₂ + S.** Note S = ½∫₀^∞e²dτ. Put E₂ = ∫e² = 2S. By the same computation with e replaced by e + ½e² in the weights,
 (3.3) **I := ḡ₁(k(1−G) + DG(h)[X(h)]) = I₀ − κQ_∞ − ½E²(𝗀_∞−Q_∞) + ½E₂(𝗀_∞−2Q_∞) + ∫z𝒬_e dd,**
 𝒬_e(d) = ∫₀^de(τ)[b²β(d)² + (1+τ)²γ(τ)² − (U(d)+J(τ))²]dτ.
S has one additional term ½ḡ₁E₂, because of its factor 1/r_V in dimensional form. Check (`zform.py`): 0.0024365 and 0.0024360; 4.9038 and 4.9026. The code of `onecone.py` agrees with evolution for a small step.

3.4 **The quartic part.** With 𝗀 = 1 and Q = P, (3.2) becomes a form Z⁰ of degree 4 in h, and (3.3) becomes Φ = Z⁰ − κE − ½E² + ½E₂. This Φ is the quantity Φ(1) of W4_PROOF.md (3.5) (checked on 12 random profiles to 1e−6).

3.5 **Lemma 1 [PROVED, EXACT].** Let Y = ∫P²d^{−2}dd. Then **Φ ≥ κE/60 + E²/400 + (9/2000)Y.**
- *Proof.* Take the function V of W4_PROOF.md 4.2 and replace P² in V₁ by (1−1/400)P². The limit at infinity changes by −E²/400. T₁ changes by −(1/200)pβ². The form q_P − β²/200 is still positive definite. In T₂ = 2pβ² keep (9/1000)pβ² aside. It integrates to (9/2000)Y. The rest is nonnegative, because (11/4)² = 7.5625 < 4·(19/20)·(2−9/1000) = 7.5658. `surplus.py` checks this in rational arithmetic, after all assertions of the original certificate. ∎

3.6 Put Π = κE + E² + Y. Lemma 1 says Φ ≥ c₀Π, c₀ = 1/400. Also Π ≤ Cq²E, since P/d² ≤ Cq²d/b³.

## 4. Theorem 2: explicit constant

4.1 **Statement [PROVED].** Let h ∈ C¹ and V·sup abs(h′) ≤ 0.037. Then W(h) ≥ K₂(h) + S(h).

4.2 *Proof.* It is enough to show I ≥ 0 on every cone, for smooth h. Then d/ds[λ(1−G)] = −λ[k(1−G) + DG[X]] ≤ 0. At the end λ(1−G) → λ(∞), since G → 0. At the start its value is 1 − G(h). So λ(∞) ≤ 1 − G(h). The slope does not increase along the flow. C¹ data follow by approximation.
- Let ε = 𝗀_∞ − 1. Since A ≤ q²/8 ≤ 1.712e−4, ε ≤ 1.713e−4. Also E ≤ A(1) ≤ ε, and P/d ≤ ∫₀^dP′/t ≤ ε.
- *I₀ − Z⁰.* All terms of (3.2) increase with 𝗀, except those with U𝖡 and N.
 - ∫Pd^{−2}·2abs(U𝖡) ≤ 2E·2E^{1/2}·(4/3)E^{1/2} = (16/3)E².
 - ∫P′N/d ≤ 2∫γ²N/d + 2∫J²N/d³ ≤ κE + (4/3)·16κE ≤ 22.4κE, by 2.4 and N ≤ d²E/2.
 - So I₀ − Z⁰ ≥ −ε(5.34E² + 22.4κE).
- *Other terms of I − Φ.* −κ(Q_∞−E) ≥ −εκE. −½E²(𝗀_∞−1) ≥ −½εE². ½E²Q_∞ ≥ 0. ½E₂(𝗀_∞−1) ≥ 0. −E₂Q_∞ ≥ −(1+ε)E·κE ≥ −(1+ε)εκE.
- ∫z𝒬_e ≥ −2(1+ε)∫Pd^{−2}[U²dE + ∫₀^deJ²].
 - First part: 2(1+ε)E∫(P/d)U² ≤ 8(1+ε)εE².
 - Second part: 2(1+ε)∫eJ²(τ)∫_τ^∞Pd^{−2} ≤ 2(1+ε)∫eJ²E/τ ≤ 2(1+ε)E²κ ≤ 2(1+ε)εκE.
- Sum: the coefficient of κE is at least 1/60 − 27ε > 0.012. The coefficient of E² is at least 0.0025 − 13.9ε > 1e−4. ∎

## 5. Theorem 1: the sharp inequality for the derivative

5.1 **Statement [PROVED].** There is a universal q₀ > 0 such that for h ∈ C¹ with q = V·sup abs(h′) ≤ q₀:
 (5.1) ½DK(h)[h] − (e^{K(h)} − 1) ≥ S(h).
Here DK(h)[h] is the amplitude derivative of K. For 0 < s ≤ 1 apply this to s·h.

5.2 **Setup.** Let h be smooth. Let h(s;t) be the solution with data t^{1/2}h, and ḣ = 2t∂_th(s;t) at fixed x, at t = 1. Then ḣ = h at s = 0. Put η = ḣ − h. By (2.1), with X(h) = X⁰[h],
 (5.2) η_s = X⁰[η] + Y, Y = f h_x + f_xθ, f = DB(h)[h+η], f(1) = 0, η(0) = 0.
Let 𝓡(h) = k + DK₂(h)[X(h)] = I₀/ḡ₁. Then K(h) = K₂(h) + ∫₀^∞𝓡(h(s))ds. K₂ is homogeneous of degree 1 in t. So
 (5.3) ½DK[h] − K = ∫₀^∞{½D𝓡(h)[h+η] − 𝓡(h)}ds. Also ½K² = ∫₀^∞k(h(s))K(h(s))ds, since K(h(s)) = ∫_s^∞k.
- *Passage to s = ∞.* The solution is C¹ in t with values in C¹ of the closed triangle (ANALYTIC.md Theorem 1). For a finite end time s₁ the remainder is ∂_t[K(h(s₁;t))] with K(h(s₁)) = K(V,V) − K(y,V), y = y(s₁,t) → V. Both ∂_t[K(V,V)−K(y,V)] and K_y∂_ty tend to 0. The slopes of h and ḣ in x are O(e^{−s}). So K₂(h,ḣ) and K₂(η) tend to 0.

5.3 **Lemma 2 (bound of the derivative of 𝓡) [PROVED].** For q ≤ q₁ (universal), each δ > 0, and each smooth f:
- (i) abs(𝓡 − Z⁰) ≤ Cq²Π, and abs(½D𝓡(h)[h] − 𝓡 − Z⁰) ≤ Cq²Π,
- (ii) abs(D𝓡(h)[f]) ≤ δΠ + C_δ(q²E_f + Eκ_f), κ_f = K₂(f).
- *Proof.* Write I₀ = ∫𝗀w₁ + ∫Qw₂, w₁ = ℒP′ + P′(J²−N/d), w₂ = 2P′/d + 2P′ + 2d^{−2}(S₁−U𝖡) + dγ² + S₂d^{−2}. Let ŵ_i be the same with all signs positive (abs(U𝖡) for U𝖡).
 - *Majorants.* ∫ŵ₁ + ∫Pŵ₂ ≤ CΠ. Indeed ∫PP′/d = ½Y. ∫PP′ = ∫ℒP′ = ½E². ∫PS₁d^{−2} ≤ E². ∫Pabs(U𝖡)d^{−2} ≤ CE². ∫Pdγ² and ∫PS₂d^{−2} are ≤ κE. ∫P′(J²+N/d) ≤ CκE as in 4.2.
 - Since abs(𝗀−1) ≤ Cq², 0 ≤ Q−P ≤ Cq²P, and abs(ḡ₁−1) ≤ Cq², the first part of (i) follows.
 - *Variation of 𝗀 and Q.* Ȧ_f(d) = 2∫₀^dββ_f(1+1/τ). As β²(1+1/τ)² ≤ q²/(4b²), abs(Ȧ_f) ≤ qP_f(d)^{1/2}. So abs(Q̇_f) ≤ C(PP_f)^{1/2}. For f = h this is a relative error Cq² to the homogeneous value. Z⁰ has degree 4, so ½DZ⁰[h] = 2Z⁰. This gives (i).
 - *(ii), terms with 𝗀̇ and ḡ̇₁:* at most CqE_f^{1/2}Π ≤ δΠ + C_δq²E_f, since Π ≤ C.
 - *Terms with Q̇:* C∫(PP_f)^{1/2}ŵ₂ ≤ δ∫Pŵ₂ + C_δ∫P_fŵ₂, and ∫ŵ₂ ≤ Cq². Indeed ∫P′/d ≤ A(1), ∫S₁d^{−2} = E, ∫abs(U𝖡)d^{−2} ≤ CE, ∫dγ² = ∫S₂d^{−2} = κ. So this is at most δCΠ + C_δq²E_f.
 - *Terms with ẇ₂, weight Q ≤ 2P.* Use Cauchy–Schwarz for each quadratic quantity and P/d + P/d² + P ≤ Cq². 4Pabs(ββ_f)(1+1/d) ≤ δPP′(1+1/d) + C_δq²β_f². Pd^{−2}(S₁S₁_f)^{1/2} ≤ δPS₁d^{−2} + C_δq²S₁_fd^{−2}. Pd^{−2}abs(U_f𝖡) ≤ δP𝖡²d^{−4} + C_δPU_f², and the same with U𝖡_f. Pdabs(γγ_f) ≤ δPdγ² + C_δE dγ_f². Pd^{−2}(S₂S₂_f)^{1/2} ≤ δPS₂d^{−2} + C_δES₂_fd^{−2}. The integrals of the last terms are at most C_δ(q²E_f + Eκ_f) by 2.4.
 - *Terms with ẇ₁.* abs(ℒ̇_f) ≤ 2(ℒℒ_f)^{1/2} ≤ 2(EE_f)^{1/2}. So ∫abs(ℒ̇_f)P′ ≤ δE² + C_δEE_f, and ∫ℒabs(ββ_f) ≤ δE² + C_δEE_f. E ≤ Cq².
 - abs(ββ_f)(J²+N/d) ≤ δP′(J²+N/d) + C_δq²β_f². P′abs(JJ_f) ≤ δP′J² + C_δq²b^{−2}J_f², and ∫b^{−2}J_f² ≤ ∫U_f². P′(NN_f)^{1/2}/d ≤ δP′N/d + C_δq²N_f/(db²). Here ∫N_f/(db²) ≤ CE_f: for d ≤ 1 use N_f ≤ d²E_f/2. For d ≥ 1 exchange the integrals in ∫₁^∞N_fd^{−3} and use J_f² ≤ τE_f for τ ≤ 1 and ∫U_f² ≤ 4E_f. ∎

5.4 **Lemma 3 (rate of S) [PROVED].** Along the flow, S_s = ½E₂ − ½E² + ρ, abs(ρ) ≤ Cq²Π.
- *Proof.* By the computation of 3.3, ḡ₁S_s = ½ḡ₁E₂ − ½E²(1+∫z) + ∫z𝒬_e. ∫z ≤ Cq². It remains to bound ∫zabs(𝒬_e). Use z ≤ 2Pd^{−2} and ∫₀^de ≤ min(dE,κ).
 - Part b²β²: for d ≤ 1 at most C(P/d)Eβ², with integral ≤ Cq²E². For d ≥ 1 at most CPβ²κ, with integral ≤ CκE² ≤ Cq²κE.
 - Part (1+τ)²γ² ≤ 2γ² + 2τ²γ²: at most 4E∫Pd^{−2}(P + U²d + S₂) ≤ 4EY + Cq²E² + 4E·κE.
 - Part (U+J)²: at most C∫(P/d)EU² + CE²κ, as in 4.2. ∎

5.5 **Lemma 4 (source term) [PROVED].** Let 𝔉(Y) = ∫₀^∞τ²γ_Y²dτ = ∫₀¹v²(1−v)^{−2}(Y−m_v)²dv, m_v = mean of Y on [v,1]. For Y in (5.2), 𝔉(Y) ≤ Cq²E(E+E_η).
- *Proof.* Let u = h+η and M² = E_u ≤ 2E+2E_η. Here P(x) = ∫₀^xθ². Differentiate B_x = x^{−2}ḡ₁^{−1}∫₀^xe^Aθ². By 5.3, abs(Ȧ_u) ≤ qP_u^{1/2}. So
 (5.4) abs(f_x) ≤ Cx^{−2}P(x)^{1/2}M.
- *Part Y₁ = f h_x.* Let f̂(v) = ∫_v^1abs(f_x). It is nonincreasing, so abs(Y₁−m_v) ≤ 2qf̂(v). Hardy's inequality with f̂(1) = 0 gives ∫₀¹v²f̂² ≤ (4/9)∫₀¹v⁴f_x², and ∫_{1/2}^1f̂²(1−v)^{−2} ≤ 4∫_{1/2}^1f_x². So 𝔉(Y₁) ≤ Cq²∫₀¹x⁴f_x² ≤ Cq²M²∫₀¹P dx ≤ Cq²EM².
- *Part Y₂ = f_xθ, v ≥ ½.* abs(Y₂−m_v) ≤ ∫_v^1abs(Y₂′). Hardy's inequality gives the bound 4∫_{1/2}^1(Y₂′)². There abs(θ_x) ≤ 1.5q and abs(f_xx) ≤ C[abs(f_x) + abs(θθ_u) + θ²qM]. So the bound is Cq²EM² + C sup(θ⁴)M².
 - θ(0) = 0 and abs(θ_x) ≤ 1.5q imply sup abs(θ)³ ≤ CqE. So sup θ⁴ ≤ C(qE)^{4/3} = Cq²E(E/q²)^{1/3} ≤ Cq²E.
- *Part Y₂, v ≤ ½.* The bound is C∫v²Y₂² + C(∫₀¹abs(Y₂))². First, v²Y₂² ≤ CM²Pθ²v^{−2} ≤ Cq²M²P. Second, ∫abs(Y₂) ≤ CM∫x^{−2}P^{1/2}abs(θ)dx. Put x₀ = (E/q²)^{1/3} ≤ 1.
 - For x ≤ x₀ use P ≤ q²x³ and abs(θ) ≤ qx. This gives Cq²x₀^{3/2} = CqE^{1/2}.
 - For x ≥ x₀ use P ≤ E and Cauchy–Schwarz. This gives E^{1/2}·E^{1/2}(∫_{x₀}x^{−4})^{1/2} ≤ CEx₀^{−3/2} = CqE^{1/2}.
 So (∫abs(Y₂))² ≤ Cq²EM². ∎

5.6 **Lemma 5 (size of η) [PROVED].** For small q: sup_sκ_η + ∫₀^∞E_ηds ≤ Cq²∫₀^∞E(h(s))²ds, and ∫_{s}^∞E(h)ds′ ≤ 4κ(h(s)).
- *Proof.* (κ_η)_s = 2K₂(η,X⁰[η]) + 2K₂(η,Y). In (3.1), after the integration by parts of 3.2, all positive terms are at most Cq²E_η + CEκ_η: use zd(1+2d) + ∫z ≤ Cq², ∫zS₁_η ≤ Cq²E_η, ∫zabs(U_η𝖡_η) ≤ Cq²E_η, ∫Q(dγ_η²+S₂_ηd^{−2}) ≤ CEκ_η, ∫𝗀P′J_η² ≤ Cq²∫U_η². So 2K₂(η,X⁰[η]) ≤ −(1−Cq²)E_η + CEκ_η.
 - 2K₂(η,Y) = 2∫τγ_ηγ_Y ≤ 2E_η^{1/2}𝔉(Y)^{1/2} ≤ ¼E_η + Cq²E(E+E_η).
 - So (κ_η)_s ≤ −½E_η + CEκ_η + Cq²E². For h itself, (3.1) with f = h gives κ_s ≤ −½E + CEκ ≤ −¼E. This gives the second claim, and ∫E ds ≤ Cq². Gronwall's inequality with κ_η(0) = 0 gives the first. ∎

5.7 **End of the proof.** All integrals are over s ∈ [0,∞).
- By (5.3) and Lemma 2, ½DK[h] − K ≥ ∫{Z⁰ − (δ+C_δq²)CΠ − C_δ(q²E_η + Eκ_η)}ds.
- By Lemma 5, ∫q²E_η ≤ Cq⁴∫E², and ∫Eκ_η ≤ sup κ_η·∫E ds ≤ Cq⁴∫E². Both are ≤ Cq⁴∫Π.
- k ≤ (1+Cq²)E. K(h(s)) = κ + ∫_s^∞𝓡 ≤ κ + C∫_s^∞Π ≤ κ + Cq²∫_s^∞E ≤ (1+Cq²)κ. So ½K² = ∫kK ≤ ∫(1+Cq²)κE.
- e^K − 1 − K − ½K² ≤ K³ ≤ Cq²K² ≤ Cq²∫κE.
- Z⁰ − κE = Φ + ½E² − ½E₂ = Φ − S_s + ρ, by 3.4 and Lemma 3. ∫(−S_s)ds = S(h).
- So ½DK[h] − (e^K−1) ≥ S(h) + ∫{c₀Π − (δ+C_δq²)CΠ}ds. Choose δ, and then q₀. The integral is ≥ 0. This is (5.1) for smooth h.
- For h ∈ C¹ approximate in C¹ by smooth data with slope ≤ q. Both sides are continuous in C¹. If the slope bound must be strict, decrease q₀ slightly. S(h) > 0 for nonconstant h. ∎

5.8 **Why this works and the quartic theorem alone does not.** The remainder of order 6 must be small compared with the quartic form Φ, and not only compared with q⁶. For data with K₂ ≪ q² this is a different statement. The estimates above keep a factor Π in every error term.

5.9 **Test [NUMERICAL]** (`final_test.py`, 36 random profiles, 401 and 1601 rays). Smallest value of [½s∂_sK − (e^K−1) − S]/K²: 0.515 for q = 0.1, 0.515 for 0.374, 0.516 for 1, 0.519 for 2. So (5.1) holds far outside the proved range in these tests.

## 6. The inequality on one cone at any strength

6.1 **Conjecture (I).** For every nonconstant h ∈ C¹([0,1]) with G(h) = K₂(h) + S(h) ≤ 1:
 (6.1) k(h)(1−G(h)) + DG(h)[X(h)] > 0.
All quantities are explicit integrals of h on [0,1] by (3.3). There is no evolution.

6.2 **Proposition [PROVED].** Assume (I). Let h ∈ C¹ be nonconstant data for which all rays up to V arrive at a regular center. Then G(h) < 1 and W(h) ≥ G(h) > K₂(h).
- *Proof.* Γ(s) = G(h(s)) → 0. Suppose that Γ ≥ 1 at some time. Let s₂ be the last time with Γ(s₂) = 1. Then Γ_s(s₂) ≤ 0. But (6.1) at G = 1 is Γ_s(s₂) > 0. This is a contradiction. So Γ < 1 always. Then d/ds[λ(1−Γ)] < 0, and λ(∞) ≤ 1 − G(h). ∎
- So data with K₂(h) ≥ 1 on some ray would not disperse. This uses no ordering, no extension theorem, and no smallness.

6.3 **Tests [NUMERICAL]** (`opt4.py`; local search, 14 functions, 5 bases, 6 starts each, 161 points, last value on 641 points). Smallest value of the left side of (6.1) divided by kG, with a lower bound on A(1) = ∫θ²dr/r:

| A(1) at least | 0 | 0.1 | 1 | 5 | 30 |
|---|---|---|---|---|---|
| minimum | 0.289 | 0.330 | 0.629 | 0.845 | 0.847 |

- The smallest value occurs for weak fields that vary slowly in the logarithm of the distance to the last ray. There the quartic form Φ decides, and Lemma 1 applies. **Strong fields have a larger margin.**
- With G = K₂ + 2S the smallest value is 0.560 (`opt4.log`, μ = 2), so the constant in front of S is not critical. Lemma 1 was proved for K₂ + S only.
- With K₂ in place of K₂ + S the margin is almost zero (0.001). By ORDER_PROOF.md 6.4 this version is false in the limit of infinitely many scales. So S is necessary.
- The condition G ≤ 1 is necessary: for G ≫ 1 the left side is negative.

6.4 **What a proof of (I) needs.** (3.3) is linear in 𝗀. For A(1) ≤ 1.79e−4 it is proved (4.2 uses only this bound). The open range is A(1) of order 1 and larger, with G ≤ 1. I tried a semidefinite program with storage functions of degree 4 in the variables of 2.2, for the weaker inequality with I₀ (`sdp.py`). The solver did not converge, and the log suggests infeasibility. I have a formal reason: the cost of a change of 𝗀 at large d is a rational function of Q/P, and polynomials of degree 4 do not represent it.

6.5 (I) gives W ≥ s²K₂. This is (E) integrated from amplitude 0. It does not give (E) between two positive amplitudes. For that, the pair (h,ḣ) of Section 5 must be controlled at any strength.

## 7. Structure of all orders: tests

7.1 **Conjecture (M) [NUMERICAL]** (`mser.py`, `mixed3.py`: exact power series of the discrete scheme for several fields). The data are a_i^{1/2}f_i for n independent fields. Smallest value found of (coefficient of a₁⋯a_n in W)/ΠK₂(f_i):

| functions | n = 2 | n = 3 | n = 4 |
|---|---|---|---|
| cosines | 1.07 | 3.00 | 18.4 |
| powers | 1.03 | 3.34 | 18.3 |
| steps | 0.95 | 2.87 | 17.0 |
| logarithmic scale at the last ray | 0.73 | 1.94 | 10.1 |
| logarithmic scale at the center | 2.41 | 9.8 | 71.9 |

- 20 searches for each n, 8 functions per field. The value 1.94 is 1.9425, 1.9357, 1.9359 at 61, 121, 241 rays. For n = 4 the searches are short (60 steps, 41 rays), so the minimum is lower than shown.
- For one field, W_{2n} = Σ of these coefficients /n! with f_i = h. So (M) implies 1.1. It also contains (F) of ORDER_PROOF.md for small h. For n = 2, Theorem C of W4_PROOF.md proves it.
- (M) is natural, because it separates the fields. It says that W is absolutely monotone in the directions f⊗f of the covariance Σh_i⊗h_i.

7.2 **W is not a Pick function of t = s² [REFUTED, NUMERICAL]** (`hankel.py`, 28 lines of ANALYTIC.md, 219 rays, two grids). A Pick function, analytic off [t*,∞), would have positive semidefinite Hankel matrices (W_{i+j}). Already the 2×2 matrix is negative on 2 rays (normalized eigenvalue −0.0013 and −0.0023 at 151 and 301 rays). The 3×3 matrix is negative on 9 rays (−0.0131, −0.0132). For K the 2×2 test holds and the 3×3 test fails on 6 rays (−0.0068, −0.0070). So a proof by the sign of Im W for complex amplitudes is excluded.

7.3 **W₄ is not convex in the covariance [REFUTED, NUMERICAL]** (`conv.py`, `refine.py`). For W₄ = E₁₁a² + 2E₁₂ab + E₂₂b², convexity requires E₁₂² ≤ E₁₁E₂₂. One pair has E₁₂²/(E₁₁E₂₂) = 1.187, 1.231, 1.242 at 81, 161, 321 rays. So λ is not an infimum of functions that are affine in the covariance. Only directions f⊗f can have a sign.

7.4 **Sixth order.** I did not derive a closed form of W₆. The rate of K₂ + S contains an explicit sixth-order part by (3.3), but W₆ also needs the third-order change of h along the flow. No recursion was found.

## 8. Hostile pass

- 8.1 The first version of the plan bounded the remainder by q⁶. This is not enough for data with small K₂ (5.8).
- 8.2 In 5.5 the simple bound for ∫abs(Y₂) has a logarithmic loss at the center. The split at x₀ removes it.
- 8.3 In 3.2 and 5.3 single terms such as ∫PN/d² diverge logarithmically if J(∞) ≠ 0. Only the combination dβ² − N/d² converges. The integration by parts is necessary.
- 8.4 The bound Eκ_η in Lemma 2 is not small compared with the dissipation E_η. It is controlled only by the supremum of κ_η and ∫E ds ≤ Cq².
- 8.5 Theorem 1 is for arrival at the center (y = V). Interior labels are not treated.

## 9. Prior work

Two web searches (2026-12-30), and the notes PRIOR_WORK_3.md and ORDER_PROOF.md. I found no statement on the sign of amplitude coefficients, and no explicit quadratic lower bound of the blueshift. Christodoulou's sufficient conditions for trapped spheres use the mass ratio on an annulus (PRIOR_WORK_3.md). This is a short check. No novelty is claimed.

## 10. Results table

| object | range | status |
|---|---|---|
| all Taylor coefficients of W ≥ 0 | all data | OPEN |
| s∂_sK ≥ 2(e^K−1), with gain 2S | V·sup abs(sh′) ≤ q₀, q₀ universal, not computed | PROVED (needs a second reader) |
| W ≥ K₂ + S | V·sup abs(h′) ≤ 0.037 | PROVED (needs a second reader) |
| exact one-cone formulas (3.1) to (3.3) | any strength | PROVED, checked |
| Φ ≥ κE/60 + E²/400 + 9Y/2000 | every cone | PROVED, EXACT |
| (I), and then W ≥ K₂ + S, and K₂ < 1 for regular data | all data | CONJECTURE; implication PROVED |
| (M) | n = 2 proved at zero background; n = 3, 4 tested | CONJECTURE |
| Pick property; convexity of W₄ in the covariance | | REFUTED, NUMERICAL |

## 11. What is open

- 11.1 **(I) for A(1) ≥ 1.8e−4 and G ≤ 1.** This is the best next target: one explicit inequality, linear in 𝗀, with margin.
- 11.2 (E) for large slopes. The method needs (I) for the pair (h,ḣ).
- 11.3 Concavity of λ in s² for small slopes. The method of Section 5 needs the second variation. Its source contains η_x, for which I have no bound without h_xx.
- 11.4 (M), and 1.1. No mechanism that works at all orders is known.
- 11.5 An explicit q₀ in Theorem 1.

## 12. What a reader should check first

- 12.1 The derivation of (3.1), and the integration by parts in (3.2).
- 12.2 Lemma 2 (ii) and Lemma 4. Theorem 1 depends on them.
- 12.3 The passage to s = ∞ in 5.2, and the C¹ approximation in 5.7.
- 12.4 The constants in 4.2.

**Not checked.** No second reader. CONVEX_PROOF_2.md Section 2 and 4.3, ANALYTIC.md Theorem 1, and the certificate of W4_PROOF.md are used as stated. (The certificate script was run again here, and it passes.) All searches are local.

## 13. Plain meaning

For waves that vary slowly enough, we now have a proof that more amplitude always strengthens the gravitational slowing of light by at least the simple quadratic law, with one limit on the slope that is the same for all shapes. For strong waves this is still unproved, but we reduced one important part of it to a single explicit inequality that passed all tests, also for very strong fields.

## 14. Files (`allorder/`)

opt4.log, mser.py, mixed3.py (7.1), hankel.py (7.2), conv.py, refine.py (7.3), onecone.py, zform.py, i0.py, chk_field.py, chk_quartic.py (checks of Section 3), surplus.py (3.5, exact), opt1.py, opt4.py (6.3), psi.py (search with K₂ alone), sdp.py (6.4, inconclusive), final_test.py (5.9), env.sh, requirements.txt. The virtual environment was deleted. To restore: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`. The numba scripts use the interpreter named in env.sh.
