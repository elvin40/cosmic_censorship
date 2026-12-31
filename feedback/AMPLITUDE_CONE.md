# The amplitude direction and invariant quadratic cones (2026-12-29)

Referee note (2026-12-29, see `REVIEW_AMPLITUDE.md`): the main theorem stands after repair. `amplitude_cone/cert.py` has an error in `center` (loop needs `range(2*N+4)`); use `review_amplitude/cert_fixed.py`, which certifies all boxes. The criterion needs σ = O(ξ⁴) at the center, not only σ(0) = 0. The theorem needs 0 < K < 1, K ≠ 1/3. Cite gr-qc/0207096.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `amplitude_cone/`.
Labels: PROVED, PROVED (computer-assisted: ball arithmetic plus the written argument), PROVED UNDER ASSUMPTIONS, NUMERICAL ONLY (floating point), REFUTED.

## 1. Results

1.1 Notation. x = r/r_C on a slice u = const, r_C = radius of the past cone. t = −log r_C. h = ∂_r(rφ), an overbar is the average (1/x)∫₀ˣ, θ = h − h̄. g = exp∫₀ˣθ²dy/y, m = μ/(1−μ) = g/ḡ − 1, γ = ḡ(x)/ḡ(1), p = γ_x. v = ∂_u h at fixed r (time translation). For a weight w(x): ⟨f,f′⟩ = ∫₀¹ w f_x f′_x dx, N(f) = ⟨f,f⟩. "Modulo v" means projection on the ⟨,⟩-orthogonal complement of v, written ĥ. K = k² for self-similar interiors, q = 1−K, κ = K/q. λ = growth rate per unit of T = −log(u*−u).

| no. | statement | label |
|---|---|---|
| 1.2 | Exact source: L h − h_t = S, S = γ̇h_x + γ̇_xθ, γ̇ = −γ∫ₓ¹ṁ dy/y, ṁ = (2(1+m)/(xḡ))∫₀ˣ ḡθ²dy ≥ 0 | PROVED (Section 2) |
| 1.3 | On self-similar interiors there is an exact invariant quadratic cone {E ≤ 0}, E = ½∫(Z X_ξ² + Z_ξ X²)dξ on a Bondi slice. E′ = 2E − (a square) at every instant | PROVED (Section 3) |
| 1.4 | Criterion on the background: let σ_ξ = (G²−σ)²/G², σ(0) = 0, G² the background weight (3.1). A rate λ > 1 exists exactly when σ exceeds G²(cone) | PROVED (Section 4) |
| 1.5 | The criterion holds for every 0.55 ≤ K < 1 | PROVED (computer-assisted) |
| 1.6 | **Every smooth self-similar interior with k² ≠ 0, 1/3 has a growing smooth perturbation with real rate 1 < λ < 2.** | PROVED (computer-assisted), given COUNTING.md 1.2, 1.3, 2.6, 4.1 (refereed) |
| 1.7 | The criterion fails for K ≤ 1/3 | PROVED (COUNTING.md 3.5: G is increasing) |
| 1.8 | The amplitude perturbation (plus a constant shift) lies in {E < 0} for n = 2 to 7, not for n = 1, not on the control | NUMERICAL ONLY |
| 1.9 | Threshold solution: the circular cone about the amplitude is invariant **at every instant** when its angle c depends on the phase, for w = x(1−x) and for w = x^{3/2}(1−x)² | NUMERICAL ONLY. This limits the refutation 1.7 of STRUCTURAL_CONE.md to its weight |
| 1.10 | ⟨ĥ,S⟩ > 0 is necessary for an instantaneous amplitude cone on a self-similar interior. It is negative on the control and positive on n = 1 to 7 and at all sampled phases of the threshold solution | necessity PROVED; signs NUMERICAL ONLY |
| 1.11 | ⟨h,S⟩ > 0 for every profile h | REFUTED (random profiles) |
| 1.12 | An inequality for periodic interiors, from the equations alone | NOT OBTAINED. First failing step: 6.3 |

1.13 Statement 1.6 proves lemma 8.1 of COUNTING.md. It uses the energy cone 1.3, not the circular cone q_c.

## 2. Why the amplitude is special (task 1)

2.1 In the frame (t, x): h_t = 𝓣h, 𝓣f = (γ−x)f_x + p(f − f̄). γ and p depend on h only through θ². The linearized flow is L = 𝓣 + 𝓜, where 𝓜f = γ̇[f]h_x + γ̇[f]_xθ is the mass response.
2.2 [PROVED] The family (1+ε)h has first derivative h, and d/dε of log g is 2 log g. So L h − h_t = 𝓜h = S.
- Differentiate g/ḡ: ṁ = 2(1+m)(log g − ∫₀ˣ g log g/∫₀ˣ g). Integrate by parts, with ∫₀ˣg = xḡ. This gives 1.2.
- Signs: ṁ ≥ 0, and ṁ ≥ 2m(1+m)/(1 + sup_{y≤x} m), because ḡ ≥ g/(1+m). So γ̇ ≤ 0, γ̇(1) = 0, and γ̇_x = ṁ ≥ 0 at the cone.
- γ̇_x = (γ/x)(ṁ − m∫ₓ¹ṁdy/y) has no fixed sign inside.
2.3 [PROVED] The amplitude equation: h(t₂) + ∫P(t₂,s)S(s)ds = P(t₂,t₁)h(t₁), with P the linear flow. On a self-similar background h_t is constant, so Lh = S modulo constants.
2.4 [PROVED] Let ê = ĥ/N(ĥ)^{1/2}, and let f = αê + f⊥ modulo v. Then
 (2.1) α′ = (½(log N(ĥ))′ + ⟨ĥ,S⟩/N(ĥ))α + ⟨ℓ,f⊥⟩, f⊥′ = α S⊥/N(ĥ)^{1/2} + (L f⊥)⊥,
 where ℓ is the functional [⟨Lĥ−S,·⟩ + ⟨ĥ,L·⟩]/N(ĥ)^{1/2}.
 The mean growth rate of the axis over a period is the mean of a₁ := ⟨ĥ,S⟩/N(ĥ). The only term that rotates the axis is S⊥. This is the exact form of the missing lemma: the self-amplification of the amplitude is ⟨ĥ,S⟩.
2.5 [PROVED] If q_c′ ≥ 2s q_c on a self-similar background with c < 1, put f = ĥ. This gives s ≤ a₁. So growth from an amplitude cone needs a₁ > 0.
2.6 **Sign of the source** (`t10.log`). a₁N = ⟨h,S⟩ − ⟨h,v⟩⟨v,S⟩/N(v). Values for w = x(1−x), divided by N(h):

| case | ⟨h,S⟩ | translation part | difference |
|---|---|---|---|
| **control K = 1/3** | +0.496 | +0.617 | **−0.121** |
| n = 1 | +0.710 | −0.154 | +0.864 |
| n = 2 | +0.801 | −0.320 | +1.121 |
| n = 3 | +0.853 | −0.393 | +1.246 |
| n = 4 | +0.888 | −0.435 | +1.323 |
| threshold, 12 phases | +2.40 to +3.20 | −0.77 to +1.26 | +1.38 to +3.98 |

- The same signs hold for the weights x²(1−x), 1−x, and (1−x)ω. Two resolutions agree in the printed digits.
- So the direct term does not change sign on the control. **The translation part changes sign**: ⟨h,v⟩⟨v,S⟩ is positive and larger than ⟨h,S⟩N(v).
- The threshold solution also has a positive translation part at some phases, but there it is smaller than ⟨h,S⟩.
- ⟨h,S⟩ is not positive in general: 2.3 % of 3000 random profiles give ≤ 0 with x(1−x) (`t11.log`). The density w h_xS_x also has both signs. So a proof needs more than the monotone mass.

## 3. An exact invariant cone on self-similar interiors (task 3.1)

3.1 **Variables** (COUNTING.md 2.6, 2.7, in the coordinate ξ). ξ = 0 is the center, ξ = ∞ the cone. w = kθ here (not the weight), P = d(log R)/dξ with R = r/(u*−u):
 w_ξ = 2K(1−w) + Pw(w²/K+2w−1), P_ξ = −2qP − P²(1+2w+w²/K), G = R(w(1+P)−K)/(w+K).
 X = δφ at fixed (r, m) = δφ − δm/(r²⟨∇r,∇φ⟩). ∇ₐ(Z∇ᵃX) = 0, Z = (u*−u)²G². Time translation has X = 0.
3.2 **Theorem [PROVED].** For a perturbation with X smooth and bounded up to the cone, put
 (3.1) E(T) = ½∫₀^∞ (G²X_ξ² + (G²)_ξX²)dξ on the slice u = const.
 Then
 (3.2) **dE/dT = 2E − G²_c (∂_TX_c − X_c)²**, subscript c = value on the cone.
 So E(T) ≤ e^{2(T−T₀)}E(T₀). The cone {E ≤ 0} is mapped into itself at every instant.
 Proof. Let U = T, V = −(1/q)log(−v), and ψ = e^{−U}GX. The equation is 4ψ_UV = −𝒱ψ, 𝒱 = (G_ξξ+2G_ξ)/G, ξ = (V−U)/2. Because 𝒱 depends on ξ only,
 ∂_U(ψ_V² + ¼𝒱ψ²) + ∂_V(ψ_U² + ¼𝒱ψ²) = 0.
 Integrate over V from the center to the cone. At the center ψ = O(ξ²), so the center gives 0. At the cone 𝒱 → 0. So the integral decreases at the rate ψ_U²(cone). On the slice, ψ_V = ½ψ_ξ, and ∫(ψ_ξ²+𝒱ψ²)dξ = e^{−2U}∫(G²X_ξ²+(G²)_ξX²)dξ; the boundary term GG_ξX² vanishes at both ends. ∎
- 3.2.1 If E(T₀) < 0, then abs(E) ≥ e^{2(T−T₀)}abs(E(T₀)). So the perturbation grows modulo translation at least like e^T. No spectrum is used.
- 3.2.2 The number of negative directions of E equals the number of rates λ > 1, because E is the form of the self-adjoint operator of COUNTING.md 3.2. So the correct cone for n = 6, 7 has two such directions. This answers task 6 on the self-similar class.
- 3.2.3 CONE_SEARCH.md 5.1 has an energy with the same signature on these backgrounds. I did not compare the two expressions. The slice form (3.1) and its use in Section 4 are the new part here.
3.3 **Check** (`t8.log`). I evaluated (3.2) with the exact linearized Bondi flow, for δh = x, …, x⁵ and δh = h. This code does not use Section 3. Relative errors fall with the fit degree 24, 36, 48. At 48 they are at most 6e−9 (n = 0), at most 1e−5 (n = 1), and at most 2e−2 (n = 7, worst profile δh = x). The control with Z/x in place of Z stays between 9e−4 and 2e−1. For n ≤ 4 the computed inertia of E is 0, 1, 1, 1, 1 (`t7.log`). For n ≥ 5 the matrix has spurious negative values from division near the center; there I rely on COUNTING.md.
3.4 **The amplitude in this cone** (`t5.log`). X[h] + constant, with the best constant (a field shift, rate 0):

| n | 0 (control) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 2E | +0.0103 | +0.0083 | −0.0267 | −0.143 | −0.343 | −0.617 | −0.953 | −1.343 |

- So from n = 2 on, the amplitude is an explicit member of the invariant cone. For n = 1 it is not. There the binding is weak (λ − 1 = 0.064).
- Backgrounds: I computed h from the ODE with K to 50 digits, without Newton iteration. The residual is below 2e−10 for all n ≤ 7 at 72 and 96 nodes. This removes the convergence problem for n ≥ 5.

## 4. The background criterion (tasks 3.1 and 4)

4.1 **Theorem [PROVED].** Let σ solve
 (4.1) **σ_ξ = (G² − σ)²/G², σ(0) = 0.**
 A rate λ > 1 exists if and only if σ(ξ) > G_∞² for some ξ, or σ becomes infinite.
 Proof. Let g₀ be the center-regular solution of (G²g₀′)′ = (G²)′g₀. Put σ = G²(1 − g₀′/g₀). The equation gives (4.1). σ is nondecreasing. Let Q[f] = ∫(G²f′² + (G²)′f²)dξ.
 - If: take f = g₀ up to ξ₁ and f = g₀(ξ₁) beyond. Then Q[f] = g₀(ξ₁)²(G_∞² − σ(ξ₁)) < 0. A cutoff far from ξ₁ keeps the sign. COUNTING.md 3.4.2 gives λ > 1. If σ becomes infinite, g₀ has a zero, and Sturm oscillation gives the same result.
 - Only if: a rate λ > 1 means that g₀ has a zero, so σ becomes infinite. ∎
4.2 **What changes sign on the control.** The term (G²)_ξX² in E. For K ≤ 1/3, G² is increasing [PROVED], every term of E is ≥ 0, and σ ≤ G² ≤ G_∞² always. For K > 0.5345, G² has an interior maximum above its cone value: max G²/G_∞² = 1.58, 2.59, 3.86, 5.35 for n = 1 to 4 (NUMERICAL ONLY). A decrease of G is necessary, not sufficient: it holds at K = 0.4, and no rate above 1 exists there.
4.3 **Simple sufficient form [PROVED].** With f = e^{(ξ−ξ₀)/2} for ξ < ξ₀ and 1 beyond: if ¾∫₀^{ξ₀}G²e^{ξ−ξ₀}dξ > G_∞² for some ξ₀, then λ > 1. The largest ratio of the two sides is 1.012, 1.54, 2.21, 3.00, 3.88, 4.86, 5.91 for n = 1 to 7 (`t2.log`).
4.4 **Certified range.** Write σ̂ = σ/R². Then σ̂_ξ = (Ĝ²−σ̂)²/Ĝ² − 2Pσ̂, with Ĝ = G/R. The system (w, P, σ̂) is regular up to K = 1.
- 4.4.1 Tail bound. {w ≥ 1} is preserved, because w_ξ = P(1+1/K) > 0 at w = 1. There P_ξ ≤ −2qP − cP² with c = 3+1/K. So R_∞/R(ξ₁) ≤ (1 + cP/(2q))^{1/c}. It is sufficient that w > 1 and
 (4.2) σ̂(1+K)² > q²(1 + cP/(2q))^{2/c} at one ξ₁.
- 4.4.2 `cert.py` encloses (w, P, σ̂) for boxes of K. Near the center it uses a power series and a self-mapped set for the remainder. Then it uses Taylor steps with a priori boxes. σ̂ starts at ξ ≥ 0.35 from the lower bound 0, which is allowed because (4.1) preserves order.
- 4.4.3 Result (`cert_run.log`): (4.2) holds on every box of a cover of 0.55 ≤ K ≤ 1. There are 3392 boxes, and ξ₁ ≤ 3.92.
- 4.4.4 Controls. The enclosures agree with scipy to 4e−10. An earlier version of the code had a truncation error, and this comparison found it. The program does not certify K = 1/3, 0.4, 0.5, 0.53, 0.534, 0.5345. It certifies K = 0.5347. The Sturm count of COUNTING.md changes at 0.53452.
4.5 **No smooth interior with 1/2 < K ≤ 0.55 [PROVED, computer-assisted].** Here p = P/(2q), y = (w−1)/p, ε = κ−1 ∈ (0, 2/9], N₀ = 1+1/K.
- 4.5.1 An orbit that is smooth at the cone has y = A₁ + A₂p + …, A₁ = N₀/ε, A₂ = −(4/K+6)A₁/(1−ε).
- 4.5.2 Barrier: b(p) = [(ε(1+40p)/N₀)² + 20p³]^{−1/2}. For 0 < p ≤ 0.013, y − b decreases toward the cone wherever y = b. After division by b the inequality has the lower bound 3.42p + 0.957ϑ − 3.31√(pϑ) > 0, ϑ = 20p³b² (`barrier.py`).
- 4.5.3 b(0) = A₁ and b′(0) = −40A₁ < A₂. So the smooth orbit starts above b, and it cannot be below b at any p ≤ 0.013.
- 4.5.4 `cert_run.py` ("bar") shows that the center-regular orbit is below b at some p ≤ 0.013, for all K in [0.5, 0.55]. ∎
4.6 **Proof of 1.6.** K = 1/3 is the only smooth interior with 0 < K ≤ 1/2 (COUNTING.md 4.1). 4.5 excludes (1/2, 0.55]. 4.4 and 4.1 give λ > 1 for all others. λ is real and below 2 (COUNTING.md 1.2, 1.3). At the cone the exponents of X are 0 and −ν/q < 0 with ν = λ−1, so the bounded solution is smooth there. ∎
4.7 **The first rate from trial functions** (`t7.log`, NUMERICAL ONLY). f = e^{b(ξ−ξ₀)} below ξ₀ and e^{−ν(ξ−ξ₀)} above gives a lower bound for λ:

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| bound | 1.023 | 1.196 | 1.295 | 1.357 | 1.399 | 1.429 | 1.453 |
| Sturm count | 1.064 | 1.242 | 1.339 | 1.399 | 1.440 | 1.470 | 1.492 |

## 5. The circular cone q_c (tasks 2 and 5)

5.1 By (2.1), q_c′ − 2s q_c is an explicit quadratic form whose coefficients are integrals over the background. Its sign was computed, not proved.
5.2 **First failing step of a hand proof.** Replace the terms in (2.1) by their norms. Closing needs a₁ − β > 2(abs(ℓ)·abs(S⊥)/N(ĥ)^{1/2})^{1/2}, β = top of L on the complement. For w = x²(1−x) and n = 1: a₁ = 1.155, β = 0.57, abs(ℓ) = 0.37, and the third factor is 1.12, so the difference is −0.71. It is negative for n = 0 to 4 and at all phases, for the three weights tested (`t1.log`). So norms are not sufficient. The relative direction of ℓ and S⊥ is needed, and I have no bound for it.
5.3 **Interiors, constant c, every instant** (`t9.log`, 64 and 96 nodes agree to 0.001). Largest margin:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| x²(1−x) | −0.208 | +0.115 | +0.136 | +0.092 | +0.049 | +0.014 | −0.014 | −0.037 |
| x(1−x) | −0.202 | −0.005 | +0.025 | +0.030 | +0.015 | +0.004 | −0.005 | −0.012 |

- So the map-form result of the referee for x(1−x) does not hold at every instant for n = 1, 6, 7.
5.4 **Threshold solution, phase-dependent c** (`t9.log`). The condition q_c′ ≥ 2s q_c with c = c(T) is (c²)′ ≤ M(c, T), M = margin at fixed c. I solved (c²)′ = M − δ and looked for a periodic c(T) with δ > 0.

| weight | nodes, degree, phases | δ, family 1 | δ, family 2 | range of c(T) | mean of s |
|---|---|---|---|---|---|
| x(1−x) | 48, 16, 36 | 0.053 | 0.052 | 0.43 to 0.73 | 1.90 |
| | 64, 24, 72 | 0.029 | 0.030 | 0.44 to 0.72 | 1.92 |
| | 96, 36, 72 | 0.024 | 0.024 | 0.43 to 0.72 | 1.93 |
| x^{3/2}(1−x)² | 48, 16, 36 | 0.093 | 0.094 | 0.41 to 0.74 | 2.03 |
| | 64, 24, 72 | 0.075 | 0.075 | 0.40 to 0.73 | 2.04 |
| | 96, 36, 72 | 0.072 | 0.072 | 0.40 to 0.73 | 2.05 |

- Mean of s is a lower bound for the rate per unit of t. The measured rate is 2.67.
- With constant c the best margin is negative at about one third of the phases. The phase dependence is necessary for these weights.
- 42 weights xᵃ(1−x)ᵇ were scanned at low resolution (`t4.log`). Nine close: a = 1 with b = 0.25 to 2, and a = 1.5 with b = 1 to 2. So the two weights are selected, and the result is a search result.
- No single weight in my tests works at every instant for n = 1 to 5 and for the threshold solution: x²(1−x) fails on the threshold, and x^{3/2}(1−x)² fails on n = 1 to 7.
5.5 **Circular cones with two axes** (`t11.log`). Amplitude plus S, plus x, or plus x³: all margins are negative for n = 0 to 7. REFUTED as an improvement for these choices. The useful form with two directions for n = 6, 7 is E.

## 6. Periodic interiors (tasks 3.2 and 3.3)

6.1 **Close to a self-similar interior [PROVED UNDER ASSUMPTIONS].** Assume a periodic smooth interior whose period map, modulo translation, is close in operator norm to that of a smooth self-similar interior with n ≥ 1. Then it has a growing direction with a rate close to λ₁. Reason: λ₁ is an isolated simple eigenvalue, and isolated eigenvalues are stable. The size of the allowed perturbation is not explicit. I do not know that such periodic interiors exist; SMOOTH_NAKED.md 2.4 suggests that smooth interiors are isolated. So the statement may be empty.
6.2 **General periodic alternating interiors.** The derivation of (3.2) uses two facts: 𝒱 depends on one variable, and Z has no zero or pole inside. Both fail.
6.3 **First failing step, and multipliers with a zero-order term [PROVED].** Let φ_u = 0 (at fixed r) on a non-null curve s = 0, simple zero, so Z = c₀/s² with c₀ ≠ 0. X is smooth there, and s_uX_v + s_vX_u = 0 on the curve. Take any current with a first-order multiplier part fψ_u + kψ_v, ψ = √Z X, plus a zero-order part, plus divergence terms ∂_u(Aψ²) + ∂_v(Bψ²).
- 6.3.1 The coefficient of X_v² in the flux through u = const is kZ. The zero-order part and the divergence terms contain no X_v². X_v ≠ 0 on the curve is allowed. So the flux is infinite unless k = O(s²).
- 6.3.2 So a zero-order correction does **not** repair the multiplier method. This answers the open point 8.1 of the referee report.
- 6.3.3 If f = s²f₂ and k = s²k₂, the flux is finite. The bulk term is k_uZX_v² + f_vZX_u² − (kZ_v+fZ_u)X_uX_v. Its 1/s part is (2c₀/s)X_v²(s_uk₂ + f₂s_u²/s_v − k₂s_u − f₂s_u²/s_v) = 0. So a multiplier with a double zero on the curve gives a regular identity. But the form then gives no control of X_u, X_v on the curve, and the rest of the bulk has no known sign. At ⟨∇r,∇φ⟩ = 0, X itself diverges, and a second degenerate factor is needed. I did not find a sign.
6.4 What must be bounded for a proof at general phase: the periodic solution c(T) of 5.4, that is, the sign of one explicit quadratic form per phase. ⟨a⟩, sup μ, and the cone data ζ alone do not determine it. K = 1/3 has ⟨a⟩ = 1/3 and sup μ = 1/4, and the form fails there.

## 7. The resulting criterion (task 4)

7.1 Self-similar interiors: σ from (4.1) exceeds G²(cone). Exact, computable, holds for all smooth interiors except the control, fails on the control. PROVED.
7.2 General smooth interiors: no criterion is proved. Candidate, NUMERICAL ONLY: ⟨h,S⟩N(v) > ⟨h,v⟩⟨v,S⟩ at every phase. It holds for n = 1 to 7 and for the threshold solution, and it fails on the control. It is necessary for an amplitude cone in the self-similar class (2.5). It is **not** known to be sufficient. A positive value of ⟨ĥ,Lĥ⟩ does not imply growth for a non-symmetric L.
7.3 The control must fail for every valid cone. So agreement on the control is a consistency test, not evidence.

## 8. Not checked

- 8.1 No second reader. Read first: 4.5 (barrier), 4.4.1, `cert.py` functions `center`, `step`, and `taylorvar`, and then 3.2.
- 8.2 1.6 depends on COUNTING.md 1.2, 1.3, 2.6, and 4.1. REVIEW_COUNTING.md found them correct. I did not prove them again.
- 8.3 Theorem 1.6 is for the linear problem inside the cone. It says nothing about nakedness. By COUNTING.md 7.2 no smooth self-similar interior is naked.
- 8.4 1.6 gives at least one rate above 1. The number of rates stays numerical.
- 8.5 The results of 5.3 and 5.4 are floating point. The phase dependence was sampled at 72 phases with linear interpolation. The threshold margin 0.024 for x(1−x) decreases with resolution; 0.072 is more stable.
- 8.6 The signs in 2.6 are not certified. For K = 1/3 closed formulas exist, and a certified integral is possible.
- 8.7 I did not use the k-family rows.
- 8.8 No literature search. The σ-equation is a Riccati form of a standard Sturm argument.
- 8.9 The regularized multiplier 6.3.3 was not tested numerically.

## 9. Files (`amplitude_cone/`)

ac.py (shared), t1.py (2.4, 5.2), t2.py (4.3), t3.py and t5.py (3.4; t5 has the ODE backgrounds), t4.py and t9.py (5.3, 5.4), t6.py (floating check of 4.4), t7.py (inertia, 4.7), t8.py (3.3), t10.py (2.6), t11.py (5.5, 1.11): run with `../.venv/bin/python`. cert.py, cert_run.py, negctl.py (4.4, 4.5.4), barrier.py (4.5.2): run with `.venv/bin/python` (python-flint). Logs have the same names. t3.log and the matrix errors for n ≥ 5 in t7.log are superseded by t5.log and t8.log.
