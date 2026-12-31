# Referee report on AMPLITUDE_CONE.md

Date: 2026-12-29. One referee. My hand arguments have no second reader. Labels: [P] hand proof, [C] interval or ball arithmetic, [N] floating point.
Scripts and logs: `review_amplitude/`. I changed no existing file.

Notation. K = k², q = 1 − K, κ = K/q. R = r/(u*−u). T = −log(u*−u). ξ is the similarity coordinate: ξ = 0 is the center and ξ = ∞ is the past cone. w = kθ, P = d(log R)/dξ, G = R(w(1+P)−K)/(w+K). Subscript c means the value on the cone. X = δφ at fixed (r, m). λ is the growth rate per unit of T, and ν = λ − 1.

## 1. Verdicts

| claim | verdict |
|---|---|
| 1. Main theorem | CORRECT AFTER REPAIR. It holds for 0 < K < 1. The certificate had a gap in its center step; I closed it and ran the full cover again |
| 2. Energy identity | CORRECT. Rederived. Direct evolution agrees to 3e−11. The statement on negative directions is correct |
| 3. Criterion with σ | CORRECT AFTER REPAIR. "σ(0) = 0" does not select one solution. With this condition alone the criterion is false |
| 4.1 Barrier, 1/2 < K ≤ 0.55 | CORRECT AFTER REPAIR (center step only). The inequality is correct |
| 4.2 Tail bound | CORRECT |
| 4.3 Cover of 0.55 ≤ K ≤ 1 | CORRECT AFTER REPAIR. As coded, `center` does not prove its enclosure. The corrected code certifies the same 3392 boxes |
| 5. Source formula for the amplitude | CORRECT |
| 6. Zero-order multiplier | CORRECT AFTER REPAIR. The written proof omits a possible cancellation. I closed it |
| 6. Norm-only closure fails | CORRECT as a numerical statement. It is not a proof, and the file does not label it as one |
| 7. Phase-dependent circular cones | CORRECT [N]. I obtain δ = 0.023 and 0.071, converged in the polynomial degree |

1.1 **The main theorem stands**, with this exact statement:

> Let 0 < K < 1, K ≠ 1/3, and let the center-regular self-similar interior with k² = K be smooth up to and across its past cone. Then the spherically symmetric linearized equations have a solution e^{λT}F(r/(u*−u)) with real λ, 1 < λ < 2, F smooth at the center and at the cone. It is not a combination of time translation, field shift, scaling, and coordinate changes. For 0.55 ≤ K < 1 a mode with 1 < λ < 2 and X bounded at the cone exists even if the interior is not smooth at the cone.

1.2 **Weakest point.** The range 1/2 < K ≤ 0.55. For 0.5 < K < 0.5345 no rate above 1 exists numerically. So the theorem there depends only on the exclusion of smooth interiors. That exclusion is one barrier inequality plus 64 boxes. I checked the inequality by hand and 4 of the 64 boxes with a second library.

## 2. Claim 1: chain and scope

2.1 **Same set of interiors: yes.** COUNTING.md 1.7 and 2.6 use the center-regular orbit for 0 < K < 1. "Smooth" means that the coefficient of p^κ at the cone is zero, with integer κ excluded. Section 4.5 of the file uses the same definition. Both identify smoothness with analyticity in p.

2.2 **The range of K must be in the theorem.** The file writes "k² ≠ 0, 1/3". COUNTING.md 2.6 covers 0 < K < 1 only. For K ≥ 1 I find no cone at finite R [P, short]: at K = 1, P decays like 1/(4ξ), so R → ∞. At K > 1, P tends to a positive constant, so R → ∞.

2.3 **No circular step.** The proof uses COUNTING.md 1.2, 1.3, 2.6, 3.4.2, and 4.1. It does not use 1.6 or 1.8, which are numerical. The numerical references in 3.2.3, 3.3, and 4.2 are not part of the proof.

2.4 **Smoothness of the perturbation.** The file shows it only for X at the cone. The rest [P]:
- Cone: the exponents of X in t are 0 and −ν/q. The second is negative, so the series for exponent 0 has no resonance and no logarithm. It is analytic if the background is analytic there.
- From X to the fields: use δφ = X + δm/(r²A) with A = ⟨∇r,∇φ⟩ in the linearized equation for m_r. This gives a linear first-order equation in r for δm. The coefficient of ∂_rδm is −φ_u/(gA). It is finite and not zero on 0 < r ≤ r_c, because Z has no zero and no pole there (COUNTING.md 2.6). So the fields are as smooth as X at the cone.
- Center: this equation has the exponent 3 at r = 0, and the source starts at order r³ in ∂_rδm − 3δm/r. So no logarithm occurs. The free r³ term is the normalization of the time coordinate.
- Check [N]: the polynomial spectrum of the Bondi equations contains 1.06396 (n = 1) and 1.24205 (n = 2).

2.5 **Not a symmetry.** Time translation and coordinate changes have X = 0. Shift and scaling have X constant, λ = 0. A change of k is linear in T and not an exponential. The mode has X ≠ 0 and 1 < λ < 2.

2.6 **Nakedness.** The theorem is linear, spherically symmetric, and restricted to the interior. It says nothing about the exterior, trapped surfaces, or nonlinear evolution. By the reviewed result in COUNTING.md 7.2, every naked member has K < 1/3 and is not smooth at the cone. So the theorem applies to no naked member.

2.7 **Literature.** I ran one web search and opened no paper. It showed no proof for general n. The numerical result for n = 0 and n = 1 is in gr-qc/0207096, as REVIEW_COUNTING.md 8.1 reports. AMPLITUDE_CONE.md does not cite it and must. One search is not evidence of novelty.

## 3. Claim 2: energy identity

3.1 **Derivation: CORRECT [P].** Put U = T, V = T + 2ξ, and ψ = e^{−U}GX. Then ψ_UV = −¼𝒱ψ with 𝒱 = (G_ξξ+2G_ξ)/G. The divergence is (ψ_U+ψ_V)(2ψ_UV+½𝒱ψ) + ¼ψ²(∂_U+∂_V)𝒱 = 0.
- On a slice, ½∫(ψ_ξ²+𝒱ψ²)dξ = e^{−2T}E. The boundary term GG_ξX² is zero at the center (G ~ ξ²) and at the cone (G_ξ → 0).
- Center flux: ψ = O(ξ²) and 𝒱ψ² = O(ξ²), so it is 0. Cone flux: ψ_U² = e^{−2T}G_c²(∂_TX_c−X_c)². This is (3.2).
- Convergence: X_ξ and (G²)_ξ decay like e^{−2qξ} for smooth data and backgrounds. For other backgrounds (G²)_ξ also decays like e^{−2Kξ}.

3.2 **Class.** The file proves the identity for X smooth and bounded up to the cone. The same proof holds for X that is Hölder continuous at the cone with X_ξ = O(e^{−aξ}), a > 0, if ψ_U has a limit there. In the form class ∫G²X_ξ²dξ < ∞, X can grow like ξ^{1/2}, so a value X_c need not exist. There I expect only the integrated identity, with the flux as an L² limit. I did not prove that.

3.3 **Negative directions: CORRECT [P].** E in the variable GX is the quadratic form of −d²/dξ² + 𝒱. A bounded X is not in L² of the half-line. A cutoff at ξ ~ N changes E by O(1/N) and terms that vanish as N → ∞, so the maximal negative dimension is the same. It equals the number of negative eigenvalues, that is, the number of rates above 1.

3.4 **Numerical test** (`energy.py`). I evolved δh for ΔT = 1 with the exponential of the complex-step linearization of `evo.py`, on my own background. I compared the change of e^{−2T}E with the time integral of the flux.

| case | relative mismatch, 4 data sets, 48 and 64 nodes |
|---|---|
| K = 1/3 | at most 7e−12 |
| n = 1 | at most 2e−11 |
| n = 2 | at most 3e−11 |
| wrong weight G²/x, same cases | 4e−2 to 4e−1 |

- E is −3.3e−4 and −2.1e−3 on the growing modes of n = 1 and n = 2. The relation 2νE + G_c²ν²X_c² = 0 holds to 6e−15.

## 4. Claim 3: criterion

4.1 **Riccati step: CORRECT.** With ρ = g₀′/g₀ and σ = G²(1−ρ), σ_ξ = G²ρ² = (G²−σ)²/G².

4.2 **Error: σ(0) = 0 is not an initial condition that selects a solution.** G² ~ aξ⁴ at the center, so the equation is singular there. The second solution of the linear equation is ~ ξ^{−3}. It gives σ ~ 3aξ³, which also tends to 0.
- For g = g₀ − bξ^{−3}(1+…) with small b > 0, g has a zero near the center. Then σ becomes infinite for every K, also at K = 1/3, where no rate above 1 exists. `sigma_center.py` shows this at K = 1/3, 0.4, and 0.5.
- **Repair:** require σ = O(ξ⁴). Equivalently, take the smallest nonnegative solution. This is the solution of g₀.
- The certificate is not affected. It starts from 0 at ξ ≥ 0.35, where the equation is regular. The correct σ is ≥ 0 there, and order is preserved.

4.3 **"If": CORRECT.** Q[f] = g₀(ξ₁)²(G_c²−σ(ξ₁)). The cutoff costs vanish: O(ε³) at the center and O(1/N) at the cone. If g₀ has a zero, Sturm oscillation applies.

4.4 **"Only if": CORRECT.** A rate above 1 gives a zero of g₀ at finite ξ. There g₀′/g₀ → −∞, so σ → +∞.

4.5 Item 4.3 of the file is correct: Q[f] = G_c² − ¾∫₀^{ξ₀}G²e^{ξ−ξ₀}dξ.

## 5. Claim 4: certificate

5.1 **Arithmetic.** It is ball arithmetic with outward rounding (python-flint, 80 bits). I read `cert.py` line by line.

| part | result |
|---|---|
| `step`: a priori box | rigorous (the box is mapped into itself) |
| `step`: Taylor remainder | rigorous. Coefficient 13 is evaluated on the a priori box |
| `taylorvar` | rigorous. Each term of the iterated-integral series is an average of products, so it lies in the interval product. The tail is bounded by z¹⁴e^z/14! |
| `taylor` | correct orders. 228 containment tests against 35-digit solutions: 0 failures, largest error/radius 0.999 (`unit_cert.py`) |
| start of σ̂ | rigorous lower bound |
| `crit`, `barrier` | the endpoints of K, P, q, and c are taken in the safe direction |
| `cover` | integer endpoints. The boxes are adjacent and cover [0.5, 0.55] and [0.55, 1] |
| `center` | **not rigorous as coded** (5.2) |

5.2 **Error in `center`.** The function needs the exact Taylor coefficients of w and 1/P up to order 9. Its loop makes N+2 = 11 passes. Each pass uses old values, so two passes are needed for one order. Order 9 needs 17 passes.
- In exact rational arithmetic the coefficients of orders 7, 8, and 9 are wrong after 11 passes (`center_orders.py`). So the set is not mapped into itself, and the fixed-point argument does not apply.
- The effect is small: 4e−15 to 7e−14 at ξ = 1/16, against radii of 1e−12 or more. At the three values of K that I tested, the enclosures still contain the true values (`center_radius.py`). So the published output is not known to be wrong, but it was not proved.
- This is not the truncation error that the author reports. A comparison with scipy cannot find it.
- **Repair:** `range(N+2)` becomes `range(2*N+4)`. This is the only change in `cert_fixed.py`.
- **Full run again** (`run_fixed.log`): all 64 barrier boxes and all 3392 growth boxes are certified, with the same largest ξ₁ = 3.92.
- Controls: K = 1/3, 0.4, 0.5, 0.53, 0.534, and 0.5345 are not certified. K = 0.5347 is certified.

5.3 **Second library** (`ivcheck.py`). I wrote a separate program with `mpmath.iv` at 90 bits, with its own center expansion, recursions, derivative matrix, and steps.
- 25 random boxes of the author's cover, and the last box [0.9984375, 1]: all 26 certified. Four random barrier boxes: all certified.
- Controls: K = 1/3, 0.5, and 0.5345 are not certified for growth. K = 0.5347 is. The barrier test at the smooth interior K = 0.5761319 fails, as it must.
- My first two versions did not decide many boxes. The causes were a missing test for infinite intervals and the use of 1/P as the state. Neither version certified a control that must fail.

5.4 **K → 1: covered.** No asymptotic argument is needed. In ξ, the system for (w, P, σ/R²) is regular at K = 1. The right side of (4.2) is increasing in q and tends to 0 as q → 0, because 2 − 2/c > 0. So the last box includes K = 1 and applies to all infinitely many smooth interiors in it.

5.5 **Tail bound: CORRECT [P].** At w = 1, w_ξ = P(1+1/K) > 0. For w ≥ 1, P_ξ ≤ −2qP − cP², c = 3 + 1/K. The comparison solution has ∫P dξ = (1/c)log(1+cP/(2q)). This gives (4.2).

5.6 **Barrier: CORRECT [P].** With p = P/(2q), y = (w−1)/p, u = py: y′ = N(u) + uQ(u) − εy, and N + uQ = N₀ + (4/K+6)u + (5/K+4)u² + (2/K)u³.
- A₁, A₂, b(0), and b′(0) are correct. The slope condition is 40 > 18.
- I rederived the constants A = 3.427, B = 0.958, and C = 3.305. The step ε − N₀/b ≥ −40εp − N₀·20p³b uses √(a²+s²) − a ≤ s²/√(a²+s²). 4AB − C² = 2.208 > 0.
- The text does not show this derivation. It must be added.

## 6. Claim 5: source formula

CORRECT [P]. The frame equation, ṁ, γ̇, the lower bound for ṁ, and γ̇_x follow as stated. On 200 random profiles the formula agrees with L(h) − h_t to 1.3e−10, and ṁ ≥ 0.
- 6.1 In 2.4 the equation for f⊥′ omits −⟨ê′,f⊥⟩ê. The projected equation is correct.
- 6.2 In 1.10, "necessary for an instantaneous amplitude cone" must read "necessary for one with forced rate s > 0". The proof 2.5 gives only s ≤ a₁.

## 7. Claim 6: negative results

7.1 **Zero-order multiplier: CORRECT AFTER REPAIR.** The file argues that the coefficient of X_v² is kZ, so the flux is infinite. But the terms αXX_v and βX², with singular α and β, could cancel it where X = 0. Closure [P]:
- On the curve the relation s_uX_v + s_vX_u = 0 fixes X_v by the derivative of X along the curve. So the values X and X_v at one point are independent.
- Take X ≠ 0, X_v = 0: β must be integrable. Then mixed data: α must be integrable. Then αXX_v and βX² cannot cancel kZX_v² where X = 0. So kc₀/s² must be integrable, and a smooth k is O(s²).
- The 1/s part of the bulk term for a double zero is 0 (`misc.py`).
- The result covers local quadratic currents of this form only.

7.2 **Norm-only closure.** With my own code the difference in 5.2 is −0.719 for n = 1 and x²(1−x) at degree 40 (file: −0.71). It is negative for n = 0 to 3 at three resolutions. I did not repeat n = 4 or the threshold phases.

## 8. Claim 7: circular cones on the threshold solution

8.1 I took the time derivative of the form by central differences of the matrix, without (2.1). At six phases, 96 nodes, and four values of c, my margins agree with the author's to 0.002, except near T = 5.29 and 5.44 at c = 0.65 and 0.72. There the difference is up to 0.022, because the margin still falls with the degree.

8.2 Periodic c(T), family 1 only, 72 phases:

| weight | 96 nodes, degree 36 | 128, 60 | 160, 90 | file |
|---|---|---|---|---|
| x(1−x) | 0.030 | 0.023 | 0.023 | 0.024 |
| x^{3/2}(1−x)² | 0.076 | 0.071 | 0.071 | 0.072 |

- c(T) runs from 0.44 to 0.72 and from 0.40 to 0.73. The mean of s is 1.92 and 2.04.
- The margin can only fall when the polynomial space grows, so values at low degree are too large. My 64-node values are 0.075 and 0.120. The converged values stay positive. This closes the doubt in 8.5 of the file about the degree. The number of phases was not raised above 72.
- With constant c the best margin is negative at 44 percent of the phases, not "about one third".

## 9. Errors by severity

| severity | item | section |
|---|---|---|
| high for the proof, no change in the result | `center` uses wrong coefficients of orders 7 to 9 | 5.2 |
| medium | the criterion is false with σ(0) = 0 only | 4.2 |
| medium | 0 < K < 1 is missing in the theorem | 2.2 |
| small | smoothness of the fields shown only for X at the cone | 2.4 |
| small | possible cancellation not excluded in 6.3.1 | 7.1 |
| small | derivation of the barrier constants not shown | 5.6 |
| small | "s > 0" missing in 1.10; a term missing in (2.1); "one third" | 6, 8.2 |
| small | no citation of gr-qc/0207096 | 2.7 |

## 10. Not checked

- 10.1 I did not prove COUNTING.md 1.2, 1.3, 2.6, 3.4.2, and 4.1 again, apart from the formulas used here.
- 10.2 The second library covers 26 of 3392 growth boxes and 4 of 64 barrier boxes. The full cover rests on python-flint.
- 10.3 The identity in the form class (3.2).
- 10.4 Table 3.4 for n ≥ 3, table 4.7, the interior margins 5.3, the two-axis cones 5.5, the weight scan, and the second data family.
- 10.5 Section 6.1 of the file. It needs a function space in which the period map has a spectral gap; the file does not name one.
- 10.6 The signs in 2.6, apart from a₁ for n = 0 to 3 with the weight x²(1−x).
- 10.7 Uniqueness of the smooth interior in each interval. The theorem does not need it.
