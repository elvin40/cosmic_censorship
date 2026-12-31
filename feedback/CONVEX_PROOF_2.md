# Convexity of K in the data: second attempt, other routes (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. Notation of PAIRING.md. The label interval is scaled to [0,1], so V = 1. One author, no second reader. Scripts and logs: `convex_proof_2/`.
Labels: PROVED (every step is written here), FORMAL (a step is not justified), NUMERICAL (double precision, not certified), OPEN, REFUTED.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Convexity of K on all regular data is not proved.** No counterexample was found. | OPEN |
| 1.2 | In scale-invariant variables the evolution is an autonomous flow h_s = X(h), and K(h) = ∫₀^∞k(h(s))ds with an explicit k ≥ 0 (Section 2). | PROVED |
| 1.3 | Exact formulas D²K = ∫Q ds and s∂_sK = ∫R ds. Q and R are explicit on each cone, up to the gradient DK (Section 3). | PROVED |
| 1.4 | **R ≥ 2∫θ²dx in all tests**, up to 0.99 of the threshold. If R ≥ 0 for all regular data, then K increases with the amplitude (M3). | sign NUMERICAL; implication PROVED |
| 1.5 | R is a part that is ≥ 0 (PROVED) plus one term DK(h)[Z_h]. So (M3) is reduced to **one inequality, DK(h)[Z_h] ≥ 0** (3.6). It holds in all 150 random tests. | reduction PROVED, inequality OPEN |
| 1.6 | **Explicit constants.** If q = V·sup abs(h′) ≤ 0.2236, then abs(DK(h)[f]) ≤ 4q∫ω abs(f), R ≥ 0.3∫θ², and K(sh) is strictly increasing on [0,1] for nonconstant h (Section 4). | PROVED |
| 1.7 | The same method does not give convexity. Q has negative values on some profiles above about half of the threshold. A second choice of variables also fails (Section 5). | NUMERICAL |
| 1.8 | **e^K is the mean of g along the ingoing ray.** So K is a convex function of the field on the ingoing ray. The map from initial data to ray data is an involution (Section 6). | PROVED |
| 1.9 | Convexity up to a ray, with the standard threshold structure, implies that the mass exponent satisfies **γ ≤ 1/2** (Section 7). The known value is 0.374. | PROVED UNDER ASSUMPTIONS |
| 1.10 | "All Taylor kernels of K, or of 1 − e^{−K}, are nonnegative on increasing steps" is false at fourth order (Section 8). Two codes agree. | REFUTED, NUMERICAL |
| 1.11 | New tests down to distance 1e−8 from the threshold, with local directions, and near the second echoing solution: Hess K > 0 on all resolved rays (Section 9). | NUMERICAL |

1.12 **Plain meaning.** The full convexity statement is still open. The weaker statement "more amplitude always gives more blueshift" now has a simple candidate for a proof: each outgoing cone seems to contribute with the correct sign separately. This is proved with explicit numbers for weak data only.

## 2. Autonomous form

2.1 **Variables.** r_V = radius of the last ray on an outgoing cone, x = r/r_V in [0,1], s = −log r_V. For a function h on [0,1] put
- φ(x) = x^{−1}∫₀^xh, θ = h − φ, A(x) = ∫₀^xθ²dt/t, g = e^A, ḡ(x) = x^{−1}∫₀^xg,
- B(x) = ḡ(x)/ḡ(1). Then B(1) = 1 and B_x = (g−ḡ)/(xḡ(1)) = x^{−2}ḡ(1)^{−1}∫₀^xgθ²dt ≥ 0.

2.2 **Proposition 1 [PROVED].** Along a regular solution, with h(s,x) the data on the cone,
 (2.1) h_s = X(h), X(h) = (B − x)h_x + B_xθ,
 (2.2) K_s = k(h), k(h) = B_x(1) = g(1)/ḡ(1) − 1 = μ/(1−μ) at x = 1.
 So K(h) = ∫₀^∞k(h(s))ds ≥ 0 at the arrival of the last ray.
- *Proof.* In Bondi coordinates a ray satisfies dr/du = −ḡ/2, dh/du = (g−ḡ)θ/(2r), dK/du = (g−ḡ)/(2r). For the last ray, ds = −dr_V/r_V = ḡ(1)du/(2r_V). So along a ray dx/ds = x − ḡ/ḡ(1) = x − B, and dh/ds = (g−ḡ)θ/(xḡ(1)) = B_xθ. Hence h_s = B_xθ − (x−B)h_x. At x = 1, dK/ds = (g(1)−ḡ(1))/ḡ(1). The last ray arrives as s → ∞. ∎
- X and k are explicit and do not depend on s.

2.3 **Consequence.** For a smooth regular h, K(h(s)) = K(h) − ∫₀^sk. The derivative at s = 0 gives
 (2.3) DK(h)[X(h)] = −k(h). PROVED.
- Check (`flow.log`): the residual falls by 4 per refinement (control, 0.9: 6.2e−4 and 1.6e−4 at 201 and 401 points).

2.4 **Where masslessness is used.** (2.2) uses T_uv = 0: the rate of log ∂_vr is μ/(1−μ). The flow is autonomous because the field equation has no length scale. A mass term destroys both. So this route does not apply to the massive field, for which convexity fails (SHARP.md 15.5).

## 3. Two exact formulas

3.1 **First variation.** Let f(s) solve f_s = DX(h(s))[f], f(0) = f₀. Then
 (3.1) DK(h)[f₀] = ∫₀^∞Dk(h(s))[f(s)]ds.
All data in this section are smooth. The derivatives exist by ANALYTIC.md Theorem 1.

3.2 **Theorem 1 [PROVED].** Let h be smooth and regular, δ smooth, δ(s) the first variation with δ(0) = δ. Then
 (3.2) D²K(h)[δ,δ] = ∫₀^∞Q_{h(s)}[δ(s)]ds, Q_h[δ] = D²k(h)[δ,δ] + DK(h)[D²X(h)[δ,δ]].
- *Proof.* Let β(s) be the second variation. β_s = DX(h)[β] + D²X(h)[δ,δ] and β(0) = 0. D²K = ∫(D²k[δ,δ] + Dk[β])ds. By Duhamel's formula β(s) is the integral over s′ < s of the solutions of f_s = DX[f] that start at s′ with D²X(h(s′))[δ(s′),δ(s′)]. Exchange the integrals and use (3.1) for the solution that starts at s′. ∎
- So: if Q ≥ 0 at every regular datum, then K is convex along segments of regular data. Q contains first variations only.

3.3 **Theorem 2 [PROVED].** Let Ḃ = DB(h)[h] (amplitude derivative) and
 (3.3) Z_h = Ḃh_x + Ḃ_xθ, R(h) = Dk(h)[h] + DK(h)[Z_h].
 Then κ := DK(h)[h] = s∂_sK(sh) at s = 1 is ∫₀^∞R(h(s))ds.
- *Proof.* Let ḣ(s) be the first variation with ḣ(0) = h(0), and η(s) = ḣ(s) − h(s). Then η(0) = 0 and η_s = DX(h)[η] + DX(h)[h] − X(h). X is linear in (h_x, θ) at fixed B, so DX(h)[h] − X(h) = Z_h. Also κ = ∫(Dk[h] + Dk[η])ds. Use Duhamel's formula as in 3.2. ∎
- Check (`ray_sign.log`): ∫R ds = 0.21606 from 39 resampled cones up to y = 0.95. κ = 0.21640 from the evolution.

3.4 **Corollary [PROVED].** If R(h) ≥ 0 for every smooth regular h, then K(sh) is nondecreasing in s as long as all rays arrive. This is (M3) for smooth data, and by density for C¹ data. With the extension theorem (REDSHIFT.md 3.2), the dispersing set is then star-shaped about 0.

3.5 **The first part of R is nonnegative [PROVED].** log(1+k) = A(1) − log ḡ(1), and the amplitude derivative of A is 2A. So
 (3.4) Dk[h] = 2(1+k)·∫₀¹(A(1) − A(x))g dx/ḡ(1) ≥ 0,
since A is nondecreasing.

3.6 **The open inequality.** (M3) follows from
 (S) DK(h)[Z_h] ≥ 0 for every regular h. OPEN.
- Z_h is the change of X that comes only from the change of the geometry B with the amplitude.
- With p = gradient of K (DK[f] = ∫pf dx), Ḃ(x) = −∫_x^1Ḃ_t dt gives
 (3.5) DK(h)[Z_h] = ∫₀¹Ḃ_t(t)[p(t)θ(t) − ∫₀^tp h_x dx]dt. PROVED.

3.7 **Tests of the sign of R [NUMERICAL].** T = ∫₀¹θ²dx.
- `ray_sign.log`: 15 profiles at s/s* = 0.3, 0.6, 0.9, 0.99. Smallest R/(2T) is 1.050. At 0.99 it is between 10 and 110. 150 random data at 0.5, 0.8, 0.95: 0 negative values, minimum 1.220.
- `zpart.log`: 150 other random data. DK[Z]/(2T) is at least 0.044 (0.3 of threshold), 0.76 (0.8), and 3.7 (0.97). Dk[h]/(2T) is between 0.74 and 1.38.
- `ray_attack.log`: local search, 36 chains, 14 coefficients, three bases, 250 steps each, refined to 201 and 401 points. Half of the chains use R of the label variables (5.2). No value below 1 was found. Smallest refined R/(2T): 1.031 and 1.034 at K = 0.0013. This is near the weak-field limit 1.
- So the suggested sharp form is **R ≥ 2T**. It would give κ ≥ 2∫₀^∞T ds.

3.8 **Contrast with the earlier obstruction.** REDSHIFT.md 4.4 compares two solutions at fixed labels (y,v). There κ_y takes negative values. Here the comparison starts again from the current data on each cone. The clock and the relabeling are then inside X.

## 4. Theorem with explicit constants for small slopes

4.1 **Statement [PROVED].** Let λ(x) = 1 − log x and ω(x) = ∫₀^xλ(t)/(1−t)dt. Let h be smooth on [0,1], q = max abs(h_x), and q² ≤ 0.05. Then the solution is regular up to the last ray, and
- (i) abs(DK(h)[f]) ≤ 4q∫₀¹ω abs(f)dx for all smooth f,
- (ii) R(h) ≥ 0.3∫₀¹θ²dx,
- (iii) κ ≥ 0.3∫₀^∞∫₀¹θ²dx ds. So K(sh) is strictly increasing for 0 ≤ s ≤ 1, for every nonconstant h ∈ C¹ with q² ≤ 0.05,
- (iv) abs(K(h₁) − K(h₂)) ≤ 4q∫₀¹ω abs(h₁−h₂)dx for h₁, h₂ with slopes at most q.

4.2 *Constants of ω.* Exchange the order of integration.
- ∫₀¹ω = ∫₀¹λ = 2. ∫₀¹log(1/x)ω dx ≤ 2, since ∫_t^1log(1/x)dx = 1 − t + t log t ≤ 1 − t.
- ∫₀¹ω/x = ∫₀¹(1+ℒ)ℒ/(1−t)dt with ℒ = −log t. This is π²/6 + 2ζ(3) < 4.05.
- ∫₀¹x^{−2}∫₀^xω dt dx = −2 + ∫₀¹ω/x < 2.05, by parts.
- Numerical integration confirms the four values (2.000, 0.951, 4.049, 2.049).

4.3 *Background.* θ = x^{−1}∫₀^x(h(x)−h(t))dt, so abs(θ) ≤ qx/2. Then A ≤ q²x²/8. For q ≤ 1, g ≤ 1.134. Therefore
 (4.1) 0 ≤ B_x ≤ 0.0945q²x, 0 ≤ 1 − B ≤ q²(1−x)/10.
- *Decay of the slope.* B_xx = gθ²/(x²ḡ(1)) − 2B_x/x. It is a difference of two nonnegative terms, so abs(B_xx) ≤ 0.284q². Differentiate (2.1) and use θ_x = h_x − θ/x:
 (h_x)_s = (B−x)h_xx − h_x + 2B_xh_x − B_xθ/x + B_xxθ.
- The last three terms are at most (0.189 + 0.048 + 0.142)q³ ≤ 0.4q³. The characteristics satisfy dx/ds = x − B ≤ 0, and x = 1 is fixed. So no boundary value enters. The maximum q(s) satisfies q′ ≤ −(1−0.4q²)q. With q² ≤ 0.05 this gives
 (4.2) q(s) ≤ 1.02q e^{−s}.
- So the solution exists for all s with bounded slope, and k ≤ 0.0945q(s)² is integrable.

4.4 *First variation of the geometry.* Let F(x) = ∫₀^xabs(f), L = ∫₀¹λabs(f). Write φ_f, θ_f for the average and the difference formed from f, and a dot for the derivative in direction f. In 4.4 and 4.5, q = q(s).
- abs(φ_f) ≤ F/x and abs(θ_f) ≤ abs(f) + F/x.
- Ȧ(x) = 2∫₀^xθθ_f/t. So abs(Ȧ) ≤ q(F(x) + ∫₀^xF/t dt) = q∫₀^x(1 + log(x/w))abs(f(w))dw ≤ qL.
- Let I = ∫₀^xgθ². İ = ∫₀^xg(2θθ_f + θ²Ȧ). The first part is at most 1.134q∫₀^x(t abs(f) + F)dt ≤ 1.134·2qxF. The second is at most 1.134q³x³L/12. So abs(İ) ≤ 2.28qxL + 0.1q³x³L.
- B_x = I/(x²ḡ(1)), and the logarithmic derivative of ḡ(1) is a weighted mean of Ȧ. With q² ≤ 0.05,
 (4.3) abs(Ḃ_x) ≤ 2.3qL/x, abs(Ḃ) ≤ 2.3qL log(1/x), abs(Dk[f]) = abs(Ḃ_x(1)) ≤ 2.3qL.

4.5 *Weighted estimate.* f_s = (B−x)f_x + B_xf + E, E = −B_xφ_f + Ḃh_x + Ḃ_xθ. Let 𝓛 = ∫₀¹ωabs(f). Integrate by parts. The boundary terms vanish: ω(0) = 0, and (B−x)ω → 0 at x = 1. Since −((B−x)ω)_x + B_xω − ω = −(B−x)ω_x, the terms with B_xω cancel:
 (e^{−s}𝓛)′ ≤ e^{−s}[−∫abs(f)(B−x)ω_x + ∫ωabs(E)].
- (B−x)ω_x = (B−x)λ/(1−x) ≥ (1 − q²/10)λ, by (4.1).
- ∫ωabs(E) ≤ 0.0945q²L∫ω + 2.3q²L∫log(1/x)ω + 1.15q²L∫ω ≤ (0.19 + 4.6 + 2.3)q²L ≤ 7.1q²L.
- So (e^{−s}𝓛)′ ≤ −(1 − 7.2q²)e^{−s}L ≤ −0.64e^{−s}L. Integrate: ∫₀^∞e^{−s}L ds ≤ 1.57𝓛(0).

4.6 *Proof of (i).* By (3.1), (4.2), and (4.3), abs(DK(h)[f]) ≤ ∫₀^∞2.3·1.02q e^{−s}L ds ≤ 2.35·1.57q𝓛(0) ≤ 4q𝓛(0). (iv) follows by integration along the segment, whose slopes are at most q. ∎

4.7 *Proof of (ii).* Let E₂(x) = ∫₀^xθ² ≤ T.
- *First part.* In (3.4) use g ≥ 1, ḡ(1) ≤ e^{q²/8}, and ∫₀¹(A(1)−A(x))dx = ∫₀¹xA_x = T. So Dk[h] ≥ 2e^{−q²/8}T ≥ 1.98T.
- *Second part.* For f = h, Ȧ = 2A ≤ 0.0125 and 0 ≤ İ = ∫₀^xgθ²(2+2A) ≤ 2.04E₂. B_x times the logarithmic derivative of ḡ(1) is between 0 and 0.013E₂/x². So abs(Ḃ_x) ≤ 2.04E₂/x². Then abs(Z_h) ≤ q[2.04∫_x^1E₂t^{−2}dt + 1.02E₂/x].
- By (i) and 4.2, abs(DK[Z_h]) ≤ 4q·qT·[2.04·2.05 + 1.02·4.05] ≤ 33.4q²T ≤ 1.67T.
- So R ≥ (1.98 − 1.67)T ≥ 0.3T. ∎

4.8 *Proof of (iii).* The class is preserved by the flow: the slope does not increase, by 4.3. Use Theorem 2. sh is in the class for s ≤ 1. For C¹ data approximate h in C¹ by smooth data. The inequality K(s₂h) − K(s₁h) ≥ 0.3∫_{s₁}^{s₂}∫₀^S T dτ ds/s passes to the limit for each finite S, by continuous dependence (ANALYTIC.md Theorem 1). T > 0 for nonconstant h. ∎

4.9 **Check** (`final.log`, part (A); `zpart.log`). The largest abs(p)/(4qω) at q = 0.2236 is 0.120 over 15 profiles. So (i) holds with a factor 8 to spare. R/T is at least 2.0001 at this slope, and (ii) gives 0.3.

4.10 **Comparison.** Theorem 2 of CONVEX_PROOF.md has an absolute constant that is not computed, and it is a stronger statement (convexity). Here all steps are written, and the constant is explicit. The range is far from the threshold: h = q·v is still regular at q = 2, and not at q = 4.

4.11 **Why the same proof does not give convexity.** D²X[δ,δ] contains 2DB[δ]·δ_x. To remove the derivative one integrates by parts, and then the derivative of the gradient p is needed. (i) bounds p and not p_x. Near the center p_x contains the singular integral of (h_x(x+t) − h_x(x))/t. This is not bounded by q alone [FORMAL]. In Z_h the factor is h_x, not δ_x, so (ii) does not have this problem.

## 5. The sign of Q

5.1 **Variables of Section 2.** `flow.log`, 401 points, 16 cubic splines. Smallest eigenvalue of Q relative to 2∫θ_δ² [NUMERICAL]:

| profile | s/s* = 0.1 | 0.5 | 0.9 | 0.99 |
|---|---|---|---|---|
| control | 0.985 | 0.470 | −6.70 | −68.1 |
| pair | 0.985 | 0.518 | −5.06 | −68.7 |
| rand1 | 0.987 | 0.509 | −9.26 | −174.9 |
| rand3 | 0.976 | 0.285 | −6.04 | −66.0 |
| v² | 1.007 | 1.225 | 3.16 | 23.7 |

- **First failing step: Q ≥ 0 is false.** It holds at 0.5 of the threshold on 15 profiles, and it is false at 0.9 on 9 of them. So Theorem 1 does not give convexity directly.
- For v, v², v⁶, (v+0.01)^{1/2}, and e^{6(v−1)}, Q is positive up to 0.99. These data stay nondecreasing in the label on every cone. For tanh(12(v−½)) this property is lost, and Q becomes negative (`qsign.log`). Whether "nondecreasing on all cones" implies Q ≥ 0 is OPEN.
- At 0.999 the profiles v⁶ and e^{6(v−1)} are not resolved (K > 400 on the last ray). These entries are not used.

5.2 **Second choice: labels.** State (h(w), K(w)) on a cone y. Then D²K = ∫₀¹q_y dy, where q_y has the same form as Q, with X replaced by (K_yθ, K_y). Check: control, 0.39434 for ∫q_y dy and 0.39431 for D²K.
- On the first cone (`qcone_201.log`, 15 profiles) q₀ is positive on all profiles at 0.5. At 0.9 it is positive on 14. The exception is (v+0.01)^{1/2}, with −9.1. At 0.99 it has one negative eigenvalue on 6 profiles.
- On later cones the first variation of K is not zero. There q_y has a negative direction on most profiles, also at 0.5 (control, y = 0.25 and 0.5). The reference form is degenerate there, so only the sign has a meaning.
- The two forms Q and q_y differ by a total derivative along the flow. **The missing object is a third choice, for which the form is ≥ 0 on every cone.** I did not find one. OPEN.

5.3 **Sufficient condition [PROVED].** Let W_h[δ] be a quadratic form such that W_{h(s)}[δ(s)] → 0 as s → ∞ and d/ds W_{h(s)}[δ(s)] + Q_{h(s)}[δ(s)] ≥ 0. Then D²K ≥ W. Proof: integrate. So a proof needs one such W ≥ 0. Section 9 suggests W near c·e^{2K(h)}D²K₂. Not tested.

## 6. The ingoing ray: reflection and a convex formula (routes 2 and 3)

6.1 **Theorem 3 [PROVED].** Let H(r) = d(rφ)/dr on the last ingoing ray, as a function of r ∈ [0,1]. Let Θ = H − r^{−1}∫₀^rH. Then
 (6.1) e^K = ∫₀¹exp(∫₀^rΘ²dt/t)dr.
- *Proof.* On the ray, N = 1−μ satisfies (rN)_r = 1 − NΘ², since 2m_r = (1−μ)(rφ_r)². This is the same equation as on an outgoing cone. With G = exp∫₀^rΘ²dt/t it becomes (rNG)_r = G. So 1−μ at r = 1 is ∫₀¹G dr/G(1). PAIRING.md (4.1) says K = log G(1) + log(1−μ) at r = 1. ∎

6.2 **Corollary [PROVED].** K is a convex function of the field on the ingoing ray, as a function of r. *Proof.* ∫₀^rΘ²dt/t is a convex quadratic form in H for each r. The logarithm of a mean of exponentials is convex and nondecreasing in the exponents. ∎

6.3 **Involution [PROVED].** The map S: h → H satisfies S∘S = identity. *Proof.* The system is invariant under exchange of u and v. This exchange maps the triangle between the initial cone, the ray, and the center to a triangle of the same kind, with the roles of h and H exchanged. ∎ Also ∫₀¹H = ∫₀¹h, and ∫₀¹rΘ dr = −∫₀¹rθ dr (the current r²∂φ).
- Checks (`ray.log`, control, 1201 points): (6.1) to 2.4e−6 at 0.95. Involution to 2.5e−5 at 0.6 and 2.7e−4 at 0.95. All errors fall by about 4 per refinement.

6.4 **Corollary: a lower bound at any amplitude [PROVED].** Let ℓ = ∫₀¹rθ₀dr on the initial cone. If all rays arrive,
 (6.2) K ≥ 4ℓ² + log(1−μ₀).
 *Proof.* ℓ² = (∫rΘ)² ≤ ∫Θ²dr/r·∫r³dr = ¼log G(1). Use K = log G(1) + log(1−μ₀). ∎ Values: for h = v at 0.9 of the threshold, 0.236, and K = 0.717. For the oscillating profiles tested the bound is negative and gives nothing.

6.5 **Failing step.** So K = 𝒢∘S, with 𝒢 convex and S nonlinear. D²K = D²𝒢[DS δ,DS δ] + D𝒢[D²S[δ,δ]]. The first term is ≥ 0. **The second has no sign.** Relative to Hess K its eigenvalues are −1.00 to 0.71 at 0.6 and −6.8 to 0.93 at 0.95 (control). For v² they are positive (0.12 to 0.51 and 0.48 to 0.94) [NUMERICAL, `final.log`, part (C), 8 cosines].

6.6 **The null dust proof on the unfolded domain.** That proof needs a flux whose square root is a norm of the data on a v-interval. After reflection, the outgoing flux is part of the ingoing flux of earlier labels. But the field equation (rφ)_uv = (r_uv/r)rφ couples all labels. So the flux on [y,v] is not a function of the data on [y,v] alone. CONVEX_PROOF.md 3.5 shows that the square root of b·2m is not convex. I found no other norm. OPEN.
- Dust that bounces at the center is not a usable model: an ingoing dust shell of mass m > 0 is trapped when it reaches r = 2m.

6.7 **Convex Lagrangian or Hopf–Lax formula.** Put a = re^φ, b = re^{−φ}, ω = log Ω. Then r² = ab, and
 L = ½(a_ub_v + a_vb_u) + r(r_uω_v + r_vω_u) − Ω²/4. PROVED (expand the products).
- The kinetic form in (a,b) is indefinite. So L is not convex, and K is not obtained as a minimum of the action.
- (2.3) is a Hamilton–Jacobi equation, ⟨DK, X(h)⟩ + k(h) = 0. It is linear in DK. There is no control variable, so the Hopf–Lax formula and the usual convexity theorem do not apply. Section 3 is the exact form of this route.

## 7. A consequence of convexity for the threshold

7.1 **Assumptions.** Take a two-parameter plane of smooth data with a threshold datum at the origin. Let p and x be C² functions on it with independent differentials at 0 and p(0) = x(0) = 0. p < 0 is dispersal. x = v* − V is the distance of the singular ray v* from V. Suppose that the data regular up to V are, near 0,
 D = {p < 0} ∪ {p ≥ 0, x > c(p)p^γ}, 0 < c₁ ≤ c(p) ≤ c₂.
This is the usual scaling picture: slightly above the threshold the trapped region starts at a distance of order p^γ before v*.

7.2 **Theorem 4 [PROVED].** If D is convex near 0, then γ ≤ 1/2, and D²p[e,e] ≥ 0 for the direction e with Dp[e] = 0, Dx[e] = 1.
- *Proof.* 0 is not in D, and D is open and convex. So there is a linear ℓ with ℓ < 0 on D. D contains {p < 0}, so ℓ is a positive multiple of Dp(0). Take ℓ = Dp(0).
- For small x > 0 choose the point z with this x and p = ½(x/c₂)^{1/γ}. It is in D, since c₂p^γ < x. z = xe + O(x² + p), so ℓ(z) = p − ½D²p[e,e]x² + o(x²) + o(p).
- ℓ(z) < 0 gives ½(x/c₂)^{1/γ}(1+o(1)) < ½D²p[e,e]x² + o(x²). If 1/γ < 2, the left side is larger for small x. This is a contradiction. If 1/γ ≥ 2, divide by x² and let x → 0. ∎

7.3 **Meaning.** Convexity requires that a shift of the singular ray be weaker than the growing mode at second order. The known solution has γ = 0.374 and passes. Published values in higher dimensions also stay below 1/2: a fit with limit 0.466, and a maximum near 11 to 13 dimensions [search summaries, 10.2]. A model with this threshold structure and γ > 1/2 cannot have a convex set of data regular up to a ray.

7.4 **Second echoing solution.** Its rates are 2.877, 1.761, 1.113 (SECOND.md). Let the dispersing set be p₁ < F(p₂) in the plane of the first two modes, with F homogeneous of degree 2.877/1.761 = 1.634 up to a periodic factor. This degree is below 2. The argument of 7.2 then requires F ≤ 0 on both sides. FORMAL.
- *Test* (`cusp.log`). S₂ = 1/s*(b) + 1/s*(−b) − 2/s*(0), s* = threshold of h₂ + be. Two phases, three directions, eight values of b, 401 and 801 points: positive in all cases, as convexity requires.
- The datum is not tuned well enough: its threshold is at 1.0003 in place of 1 (801 points). For small b the exponent is 2, and the coefficient grows with resolution. So the degree 1.634 is not confirmed. The run at 1601 points was stopped before it finished.

## 8. Positive kernels (route 4) and the comparison principle (route 1)

8.1 **What holds [PROVED].** Θ, k, and X depend only on differences of h and on h_x. K₂ has a positive difference kernel (PAIRING.md (6.1)). So with steps H_a(v) = 1 for v > a, K₂ on a general function is ∬P₂(a,b)dh(a)dh(b) with P₂ ≥ 0.

8.2 **What fails [REFUTED, NUMERICAL].** The polarized fourth-order form P₄(a,b,c,d) of K on steps has negative entries. `steps.py`: 8 steps with ramps of length 1/8, 20 of 330 entries are negative. The lowest is P₄(2,2,2,7) = −2.77e−4, −2.76e−4, −2.75e−4 at 81, 161, 321 points.
- *Second code* (`kern4.log`): the coefficient of a³b in K(aH₂ + bH₇) from `dn.py` is −1.1050e−3, −1.1010e−3, −1.0998e−3 at 161, 321, 641 points. The expected value is 4P₄ = −1.10e−3.
- For W = 1 − e^{−K} the same coefficient is −1.476e−3, −1.472e−3, −1.471e−3.

8.3 **Consequence for ANALYTIC.md.** The conjecture there (all coefficients of W in the amplitude are ≥ 0 on each line) cannot come from a tree expansion in which every term is a nonnegative kernel applied to dh. This is true even for increasing data. So the Jordan decomposition of dh does not reduce the problem to a positive case.
- The conjecture itself is not contradicted. The full quartic form of W on H₂ + zH₇ is positive for z = 0.2, 0.5, 1, 2, 5 (`kern4.log`).
- A representation must use squares of signed quantities, as in K₂. Iteration of Theorem 2 in powers of the amplitude is one candidate for a generating structure. OPEN.
- *Reason for the sign [FORMAL].* A larger early step slows the central clock and changes φ on later rays. These effects can enter the product with the late step with a negative sign.
- The heat equation loses star-shapedness by cancellation of positive and negative parts. Here a cancellation exists already for increasing data. It does not change the sign of R in the tests of 3.7, which include data of both signs.

8.4 **Route 1.** r and rφ solve the same linear equation Y_yv = (r_yv/r)Y. This uses T_uv = 0 and zero mass. The coefficient is ≤ 0.
- On the initial cone and at the center r is fixed. So r = v − y + ∬r_yv, and r would be concave if −r_yv were convex in the data at each (y,v). **This is the first failing step.** `final.log`, part (D), 13 tents, 145 and 289 points: the Hessian of −r_yv at (0.3,1) has a negative eigenvalue, relative size −0.139 and −0.138 (v², 0.9 of threshold), and −0.010 at both resolutions (rand1, 0.3). The Hessian of the potential −r_yv/r also has both signs (−0.072, −0.071 for v²).
- r itself passes all earlier tests (CONVEX_PROOF.md 2.2). So the sign appears only after integration in y. I found no control problem with linear dynamics whose value is r. OPEN.

## 9. New numerical tests of convexity

9.1 **Near the threshold** (`near.py`, `near2.py`). Theorem 4 shows that the critical case is a direction concentrated within |p|^γ of the singular ray. The earlier tests did not resolve it. New: 41 and 61 tents clustered at the singular ray, up to 12 rays per case, 321 and 481 points.

| data | 1 − s/s* down to | smallest eigenvalue of Hess K relative to Hess K₂ | smallest value divided by e^{2K} |
|---|---|---|---|
| the 11 lines of PAIRING.md | 1e−8 | 1.036 | 0.456 |
| second echoing solution, 6 of 8 phases | 1e−6 (3 phases: 1e−8) | 1.440 | 0.774 |
| six data near the end point of LEAD.md | 1e−6 | 1.525 | 0.613 |

- No negative value on a resolved ray. The concavity of e^{−K} holds too: the smallest eigenvalue of Hess K − dK dK is 1.036.
- Near the known threshold the ratio to e^{2K} goes to about 0.5. A bound Hess K ≥ c·e^{2K}Hess K₂ with c near 0.45 fits these data. OPEN.
- *Excluded ray.* Second solution, phase 4, 1e−8, last ray: K = 3.6e5, so the grid did not resolve the threshold. There Hess K − dK dK is negative. This is not evidence in either direction.

9.2 These tests use one scheme (`jet.py`, exact derivatives of `dn.py`). No violation appeared, so no comparison of codes was necessary.

9.3 **Null dust response.** `../review_pairing/dust.log` lists negative responses of K to dust near the center. That file precedes a correction of the self term in the same folder. A direct packet at w = 0.02 on h = v² gives a positive second variation that grows with resolution (ratio 4.4, 7.7, 8.8 at 601, 1201, 2401 points). So this is not a counterexample.

## 10. Literature (three searches, no paper opened)

- 10.1 Derivatives of value functions satisfy Lyapunov-type equations: [arXiv:1706.05341](https://arxiv.org/pdf/1706.05341), and for systems without control [arXiv:2509.20122](https://www.arxiv.org/pdf/2509.20122) [search summaries]. So the method of Section 3 is standard. The search found no convexity theorem for the case without control.
- 10.2 γ in higher dimensions: [gr-qc/0507088](https://arxiv.org/pdf/gr-qc/0507088) and [hep-th/0502034](https://www.arxiv.org/pdf/hep-th/0502034) [search summaries]. They disagree on the behavior for large dimension. No bound 1/2 was found.
- 10.3 I found no source for (6.1), the involution, or R. The blueshift integral itself is Christodoulou's γ, as described in [arXiv:2402.16250](https://arxiv.org/pdf/2402.16250) [search summary]. The search was short. No novelty is claimed.
- 10.4 Duhamel's formula, supporting hyperplanes, and convexity of the logarithm of a mean of exponentials are textbook facts, used from memory.

## 11. What this gives, and what it does not give

- 11.1 (S) in 3.6 implies (M3). With the extension theorem it gives star-shapedness about 0. By SHARP.md 15.6 the later theorems need star-shapedness about each point of a small ball, or a rate such as (E). (S) gives neither.
- 11.2 Neither (M3) nor convexity excludes an interval of naked data (SHARP.md 3.6). Theorem 4 does not change this.
- 11.3 **Use of the two model properties.** Sections 2 to 5: T_uv = 0 in (2.2), zero mass in the scale invariance. Section 6: T_uv = 0 in (4.1) of PAIRING.md, zero mass in the current. Route 1: both, in the common linear equation. Section 7 uses only the scaling picture, so it is not special to this model. Section 8 is a computation in this model.

## 12. Next steps

- 12.1 Prove (S) at lowest order: ∫₀¹E₂(t)t^{−2}[pθ − ∫₀^tp h_x]dt ≥ 0, with p(w) = ½∫J(w,w′)(h(w)−h(w′))dw′ and E₂ = ∫₀^tθ². This is one quartic form.
- 12.2 Bound p by an estimate that does not use a small slope. Then 4.7 can be repeated for stronger data.
- 12.3 Search for W in 5.3 with a few free coefficients.

## 13. Not checked

- 13.1 No second reader. Read first: 3.3, then 4.4, 4.5, and 4.7. They are short, and 4.1 depends on them.
- 13.2 ANALYTIC.md Theorem 1 and the extension theorem are used as stated.
- 13.3 R was tested with one evolution scheme. The gradient DK is the derivative of the discrete K, and X is discretized separately. Their consistency was checked by (2.3).
- 13.4 The search in 3.7 is local, with 14 coefficients. Data very close to the threshold (beyond 0.99) were not tested for R.
- 13.5 Process note: one `kill` by process id also stopped my own shell, because a name filter matched it. No process of another author was stopped.

## 14. Files (`convex_proof_2/`, run after `. ./env.sh` with `$PY`)

flow.py (2.3, 5.1), qsign.py (5.1), qlab.py and qcone.py (5.2), ray_sign.py, zpart.py, ray_attack.py (3.7), ray.py (6.3), final.py (4.9, 6.4, 6.5, 8.4), steps.py and kern4.py (8.2, 8.3), near.py, near2.py, summ.py (9.1), cusp.py (7.4), packet.py (9.3, first case only). Logs have the names of the scripts. near1, near1c, and near1d belong to near.py. near2, near2b, and near2c belong to near2.py.
