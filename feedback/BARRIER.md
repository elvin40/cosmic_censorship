# The spectral gap along a path of echoing interiors (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `barrier/`.
Labels: PROVED (argument here), PROVED UNDER ASSUMPTIONS, NUMERICAL ONLY (floating point), REFUTED.

## 1. Results

1.1 **Status.** The gap is not proved for strong fields. The condition of ECHOING2.md 2.2 ("no multiplier on a circle, for every interior on a path") is replaced by a weaker one: one real number, for one interior, must have a sign (1.6). The path is not needed. The sign itself is OPEN. It holds numerically where I tested it at strong field.

1.2 **Notation.**
- C = past cone of the singular point, r_C = its radius, t = −log r_C, x = r/r_C, ξ = −log(1−x). h = ∂_r(rφ), θ = h − h̄ (h̄ = mean of h over [0,x]), w = h_ξ. m = μ/(1−μ), a = m on C, ⟨·⟩ = time mean. γ = ḡ(x)/ḡ(1) = exp(−∫ₓ¹m dy/y), p = γm/x = γ_x, ρ = (1−γ)/(1−x).
- H = half period. 𝒫 = linear flow over H, then φ → −φ. A multiplier z has rate log|z|/H. For self-similar interiors H = 1 and there is no reflection.
- Perturbation: f = δh modulo constants, W = f_ξ, Θ = f − f̄ = (1/x)∫₀^ξ x′W dξ′. A dot is the response of a background quantity.
- **Test field** = the linear wave equation on the unperturbed metric. 𝒫₀ = its half-period map. **Metric response** = all other terms.
- **Space E** = {Θ ∈ L²(0,1)}, norm² = ∫γΘ²dx. s₁ ≥ s₂ ≥ … = singular values of 𝒫 in this norm at the start time. **G = log(s₁s₂)/(2H).**
- Background class (B): alternating periodic interior (or self-similar), regular center, 1−μ ≥ const > 0, w and w_ξ bounded and continuous, ⟨a⟩ > 0.

| no. | statement | label |
|---|---|---|
| 1.3 | Exact splitting. Test field: f_t = (γ−x)f_x + pΘ. Metric response: (1/x)∂_x(xγ̇θ). The response enters only through one function γ̇(t,·). | PROVED (2.1) |
| 1.4 | The rate of the test field in E is at most C_E = ⟨sup_x ½(1 + m + ∂_t log γ)⟩. In the norm ∫abs(W)dξ it is at most c₀ = ⟨sup_x(p + x·V(x))⟩, V(x) = total variation of p/x on [x,1]. If θ² ≥ 3μ everywhere, c₀ = ⟨a⟩ and this is sharp. | PROVED (2.2, 2.3) |
| 1.5 | At most one multiplier of 𝒫 has rate above G. | PROVED (3.1) |
| 1.6 | **Criterion.** Let c > max(G, C_E). Then 𝒫 has exactly one multiplier with rate above c, and it is real, positive, and simple, if D(e^{cH}) < 0. If D(e^{cH}) > 0 there is no positive one. D is the determinant in 3.2. Equivalent to D < 0: a compact operator V, made from the background at the one real value z = e^{cH}, has an odd number of real eigenvalues above 1. If also c > 1−⟨a⟩, this multiplier is not a symmetry, and smooth perturbations supported inside C grow at its rate. | PROVED for class (B) (3.3) |
| 1.7 | Along a path the circle condition reduces to one point: if c(s) > G(s) and e^{c(s)H} is not a multiplier for any s, the number (0 or 1) of positive multipliers above c(s) is constant. | PROVED UNDER ASSUMPTIONS (continuity in s, 3.4) |
| 1.8 | Sum rule: Σ (rate_j − c)H over all multipliers above c = mean of log abs(D) on the circle ≤ ½·mean of ‖V‖² (Hilbert–Schmidt norm). | PROVED (3.5); tested to 1e−4 |
| 1.9 | The test for 1.6 passes on the threshold solution (G = 2.28, top rate 2.67), on its path for s ≥ 0.8, and on the self-similar smooth interiors n = 1 to 3. It gives D > 0 for the control k² = 1/3. | NUMERICAL ONLY (4.1) |
| 1.10 | "c = 1.8⟨a⟩ separates the first two rates on every alternating interior." | REFUTED numerically: central field 1.05 × threshold has rates 2.89 and 0.880, and 1.8⟨a⟩ = 0.687 (4.3) |
| 1.11 | The second rate near s = 0.9 to 1 is resolved. It is a real second multiplier, and it becomes the time translation at s = 1. It does not approach the top rate. | NUMERICAL ONLY (4.3) |
| 1.12 | When the metric response is multiplied by ε and ε goes from 0 to 1, exactly one multiplier leaves the circle, through the positive real axis, and then its modulus increases. | NUMERICAL ONLY (4.4) |

1.13 **Plain meaning.** Without the response of the metric nothing grows faster than an explicit background rate. With it, at most one mode can grow faster than a number G that is computed from the size of the linear map, not from its spectrum. So the lemma needs one lower bound: the top rate is larger than G. Counting modes is no longer the difficulty.

## 2. The splitting and the test field

2.1 **Splitting [PROVED].** The field equation is h_t = (γ−x)h_x + pθ at fixed x (INEQUALITY.md 2.3). Linearize. The terms with γ̇ are γ̇h_x + γ̇_xθ. Since h_x = θ_x + θ/x, their sum is (1/x)∂_x(xγ̇θ). Also γ̇ = −γ∫ₓ¹ṁ dy/y, ṁ = (1+m)(Ġ₁ − (log ḡ)˙), Ġ₁ = 2∫₀ˣθΘdy/y.
- In this frame the displacement of the rays is part of the metric response. The frame of switches.py keeps r fixed and separates it. So "no mass response" there (multipliers 2 to 4) is not the test field here.
- h itself solves the test-field equation. After reflection its multiplier is 1.

2.2 **Energy bound [PROVED].** Take the mean of the test-field equation over [0,x] and subtract:
 (2.1) Θ_t = (γ−x)Θ_x + pΘ − Y/x, Y(x) = ∫₀ˣγΘ dy/y.
Let E = ½∫₀¹γΘ²dx. The transport term gives −½∫∂_x(γ(γ−x))Θ²dx, with no boundary terms: Θ = 0 at the center and γ = x = 1 on C. Use γ_x = p and px = γm. Then −½∂_x(γ²−γx) + γp = ½γ(1+m). The last term gives −∫Y_xY dx = −½Y(1)². So
 (2.2) **dE/dt = ½∫γ(1 + m + ∂_t log γ)Θ²dx − ½Y(1)².**
γ is quadratic in φ, so the norm returns after a half period. Hence ‖𝒫₀‖ ≤ e^{C_E H}. ∎
- Check of (2.2): relative error 1e−6 to 2e−3 at step 0.04, 1e−6 to 2e−4 at 0.025, on 27 interiors (`energy.log`).
- On rough data near C the local rate is ½(1+a), so the bound has the correct form there.

2.3 **Variation bound [PROVED].** W_t = (1−ρ)W_ξ + (2p−ρ)W + (p/x)_ξ∫₀^ξx′W dξ′, and (1−ρ)_ξ = p − ρ. Multiply by the sign of W and integrate. The center boundary term has the good sign. The local part leaves p. The integral term gives at most ∫abs(W(ξ′))·x′V(x′)dξ′. This is c₀. ∎
- A positive periodic weight ω(t,ξ), bounded above and below, gives the rate ⟨sup_ξ[p + ω_t/ω − (1−ρ)ω_ξ/ω + (x/ω)∫_ξ^∞ω abs((p/x)_η)dη]⟩. Let χ be the growth rate of the same equation with (p/x)_ξ replaced by its absolute value. By comparison χ is also an upper bound.
- x∂_x log(p/x) = θ²/μ − 3. So p/x is nondecreasing exactly when θ² ≥ 3μ. Then p + xV = p + x(a − p/x) = ax ≤ a.
- Numbers: c₀/⟨a⟩ = 1.000 on all self-similar interiors tested, 1.003 to 1.14 on interiors of period 3 to 6 P₀, 5.93 on the threshold solution. χ/⟨a⟩ = 1.00 on the path for s ≤ 0.6, 1.89 at s = 0.8, 3.29 at s = 1.

2.4 **What is true and not proved.** In every resolved case the test field has no multiplier with rate above ⟨a⟩ in the space {∫abs(W)dξ < ∞}. NUMERICAL ONLY. On the threshold solution the bounds are C_E = 1.07 and χ = 1.27, and ⟨a⟩ = 0.386. A proof of the sharp bound must use the sign of (p/x)_ξ; replacing it by its absolute value loses the factor 3.3.

2.5 **Is the metric response of finite rank? No, but it is compact [PROVED].** Under (B), follow a ray to finite ξ: w and w_ξ are at most Ce^{−bξ}, with some b > 0. So θ is continuous up to C and abs(h_x) ≤ C(1−x)^{b−1}. For ‖Θ‖ ≤ 1: Ġ₁ and ṁ are bounded, equicontinuous, and O(x^{1/2}) at the center, and abs(γ̇) ≤ C(1−x). So the images (1/x)∂_x(xγ̇θ) are bounded and equicontinuous. The operator M(t) that gives them is compact on E. It has a kernel k with sup_x∫k²dy < ∞, so it is Hilbert–Schmidt.
- 𝒫 − 𝒫₀ = ∫U₀(H,s)M(s)U(s,0)ds (with reflection) is a strong integral of compact operators, so it is compact. U₀, U = flows of the test field and of the full equation. So 𝒫 and 𝒫₀ have the same essential spectrum (Weyl).
- In the weak regime γ̇ reduces to the scalar ȧ. At strong field the whole function γ̇(t,·) enters.

## 3. Counting

3.1 **At most one [PROVED].** Weyl's inequality for bounded operators: if z₁, z₂ are two discrete multipliers (with multiplicity), abs(z₁z₂) ≤ s₁s₂. The essential radius is at most lim s_n ≤ s₂. So at most one multiplier has modulus above (s₁s₂)^{1/2} = e^{GH}. ∎
- The same holds with 𝒫^m: G_m = log(s₁s₂(𝒫^m))/(2mH). As m → ∞, G_m tends to the mean of the two largest rates (essential rate included). So a gap between the top rate and the second rate is always visible for some m. The converse use is what matters: G is computed without spectral information.
- A bound without solving the linear flow: G ≤ ½⟨λ₁+λ₂⟩, where λ₁, λ₂ are the two largest values of the quadratic form of the generator in E. This is a form in the background only.

3.2 **Characteristic equation [PROVED].** Let abs(z) > e^{C_E H}. For a forcing F(t) in L²([0,H];E) let u solve u_t = (test field)u + F with −u(H) = z u(0). It exists, because z is outside the spectrum of 𝒫₀. Put V_zF = M u. Then z is a multiplier of the flow (test field) + εM exactly when 1/ε is an eigenvalue of V_z. The coupling ε enters linearly.
- V_z is Hilbert–Schmidt, depends analytically on z, is real for real z, and tends to the Volterra part as abs(z) → ∞, which has no nonzero eigenvalue. Put D(z) = det₂(1−V_z) = ∏(1−κ_j)e^{κ_j} over the eigenvalues κ_j of V_z. (The regularizing factor is positive for real z.) D(∞) is not zero; D > 0 for large real z. The zeros of D are the multipliers, with multiplicity (Gohberg–Sigal).

3.3 **Proof of 1.6 [PROVED].** R = e^{cH}. By 3.1 there is at most one multiplier outside the circle. It is real and simple if it exists, because 𝒫 is real. D is real on (R,∞) and positive for large z. If D(R) < 0, D has a zero above R. This is the multiplier. If D(R) > 0 the number of zeros above R is even, so it is 0. The sign of D(R) is (−1)^n, n = number of real κ_j > 1. The symmetries have rates 0 and 1−⟨a⟩ (ECHOING2.md 2.3). The left eigenvector is bounded on E, and smooth functions with support inside C are dense, so one of them has a nonzero component. ∎

3.4 **Proof of 1.7.** The count above c(s) is at most 1. A single multiplier outside the circle is real and never 0. So a positive one can leave only at +e^{cH}. Continuity in s of the discrete multipliers is assumed as in ECHOING2.md 2.2.3 (the argument there is for another norm). ∎

3.5 **Sum rule [PROVED].** The quotient D(z)/D(∞) is analytic outside the circle and nonzero at infinity. Jensen's formula gives Σlog(abs(z_j)/R) = mean of log abs(D(z)/D(∞)). The Volterra part has det₂ = 1, so D(∞) = 1. And abs(det₂(1−V)) ≤ exp(½‖V‖²). ∎
- Test with D = det(z−𝒫)/det(z−𝒫₀) of the matrices (the same zeros, value 1 at infinity), 256 points: both sides agree to four decimals in every resolved case, for example 2.2859 and 2.2859 at s = 1. The winding number gives the count. This is a check of the count. It gives no new information about the rate, because D is computed from the same maps.

## 4. Numbers

4.1 **Criterion 1.6** (`crit.log`, `window.log`, `energy.log`). E-norm, H = 1.7227 on the path. κ₁ is the largest eigenvalue of V at c = 1.01G. Values at step 0.03 (0.05 in brackets).

| background | top rate | G | C_E | 1−⟨a⟩ | κ₁ | D (matrix quotient) | criterion |
|---|---|---|---|---|---|---|---|
| path s = 0.6 | 1.056 | 1.173 (1.167) | 0.75 | 0.669 | 0.80 | +0.22 | no information |
| s = 0.7 | 1.426 | 1.427 (1.417) | 0.83 | 0.625 | 0.98 | +0.03 | no information |
| s = 0.8 | 1.826 | 1.693 (1.677) | 0.91 | 0.606 | 1.16 | −0.23 | exactly one |
| s = 0.9 | 2.240 | 1.971 (1.947) | 1.00 | 0.606 | 1.31 | −0.53 | exactly one |
| s = 0.95 | 2.450 | 2.119 (2.085) | 1.03 | 0.610 | 1.37 | −0.69 | exactly one |
| **threshold, s = 1** | 2.659 | **2.271** (2.241) | 1.07 | 0.614 | **1.41** (1.42) | **−0.84** (−0.88) | exactly one |
| smooth, k² = 0.57613 | 1.064 | 0.955 (0.952) | 0.79 | 0.424 | 1.26 | −0.15 | exactly one |
| k² = 0.69688 | 1.242 | 1.088 (1.086) | 0.85 | 0.303 | 1.39 | −0.16 | exactly one |
| k² = 0.76559 | 1.339 | 1.180 (1.179) | 0.88 | 0.234 | 1.42 | −0.13 | exactly one |
| control k² = 1/3 | 0.667 (translation) | 0.745 (0.741) | 0.67 | 0.667 | 0.81 | +0.16 | none above c: correct |

- The other κ_j at these points are below 0.66 or not real.
- At step 0.02 and finer data G = 2.278 for s = 1. The data are cubic splines in ξ < 8, spacing 0.2 and 0.1. So the computed s₁s₂ are lower bounds of the true ones; the change between the two spacings is about 1 %.
- Rough interiors, one half period: G is above the top rate in all 9 cases tested (for example 0.944 against 0.802). With 𝒫² or 𝒫⁴ or the weight e^{0.6ξ}, G_m falls below it in 8 of 9. Ratio-1.84 cases: 0.533 against 0.733 (period 3P₀) and 0.38 against 0.50 (4P₀). The exception is seed 16 (0.596 against 0.486 at m = 4). At s = 0.4: 0.511 against 0.454, not enough at m = 4.

4.2 **The bound without solving the flow.** ½⟨λ₁+λ₂⟩ in E: 3.0 to 3.4 for the threshold solution with nine-parameter weights or none, against the top rate 2.67. It fails there. With 8 windows per half period: 2.90; 4: 2.67; 2: 2.45; 1: 2.28. For k² = 0.57613 eight windows per unit time give 1.005 against 1.064. The instantaneous form there gives 1.00 to 1.04 and still increases with refinement; I do not claim it.
- In weighted L² norms of W instead of Θ the same sum is above 9 (`major.log`). So the choice of Θ matters.

4.3 **The second rate** (`second.log`, `survey.log`). Method: dense matrix of 𝒫 in ξ, 9 to 20 units long, steps 0.03, 0.02, 0.014, two weights at C. Space {∫abs(W)dξ < ∞}.

| s | 0.90 | 0.94 | 0.95 | 0.96 | 0.97 | 0.98 | 0.99 | 1 | 1.02 | 1.05 | 1.1 | 1.2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| second rate | 0.12 | 0.18 | 0.21 | 0.24 | 0.375 | 0.473 | 0.55 | 0.614 | 0.729 | 0.880 | 1.12 | 1.48 |
| complex? | pair, ±0.44i | ±0.24i | ±0.18i | ±0.10i | real | real | real | real | real | real | real | real |
| 1−⟨a⟩ | 0.606 | 0.609 | 0.610 | 0.610 | 0.611 | 0.612 | 0.613 | 0.614 | 0.616 | 0.618 | 0.622 | 0.628 |

- Steps for s ≤ 0.98 and s = 1, 1.02, 1.05: 0.014. For 0.99: 0.02. For 1.1 and 1.2: 0.03 only. The imaginary parts change by up to 0.05 with the grid. From 0.03 to 0.014 the real parts change by at most 0.03.
- What it is. A complex pair below the essential rate ⟨a⟩ meets on the real axis near s = 0.96 to 0.97. One member rises, passes ⟨a⟩ near s = 0.97, and at s = 1 it is the time translation: rate 0.6142 against 1−⟨a⟩ = 0.6138, cosine with the translation 1.0000. For s ≠ 1 it is not a symmetry, although its cosine with the translation (region 0.1 < ξ < 5) is above 0.999. The exact translation has ∫abs(W)dξ = ∞ there. In E it is a member when ⟨a⟩ > 1/3, with rate 1−⟨a⟩; this is below G for s ≥ 0.8.
- So for 0.97 < s < 1 a second real multiplier exists above ⟨a⟩. The barrier 1.8⟨a⟩ stays free on 0 < s ≤ 1, but it is crossed between s = 1.01 and 1.02. The reason is general: near a smooth interior the second rate is near 1−⟨a⟩. A barrier must be above 1−⟨a⟩, not only above a multiple of ⟨a⟩.
- At n = 2, 3 the second rates are 0.670 and 0.814 (not the translation rate 0.303, 0.234).
- Controls: scaling has rate −0.003 at step 0.02 (exact 0); top rate at s = 1: 2.6590, 2.6704, 2.6734 (known 2.67); k² = 1/3 gives 0.6667.

4.4 **Coupling from 0 to 1** (`homot.log`, 21 values of ε; `homot2.log`, `homot3.log`; `volt.log`). Circle: rate 1.05χ, a background number. At ε = 0 there is nothing outside (this is 2.3).
- In all resolved cases one multiplier leaves, through the positive real axis, at ε between 0.2 and 0.65 (0.3 for the threshold solution). After that the modulus increases at every step. At ε = 1 exactly one is outside. Exception: k² = 0.76559 has two (0.814 is above 1.05χ = 0.805). There G is the correct choice, not χ.
- The second rate is at most 0.84χ on the path up to s = 1.2.
- Not resolved: s = 0.1, seeds 0, 12, 13, 24, 25 (⟨a⟩ ≤ 0.053, the needed domain is too long). For small ⟨a⟩ a short domain produces false negative multipliers near rate ⟨a⟩; they disappear when the domain grows (seeds 3, 27).
- On the circle V_z has a second eigenvalue of modulus up to 3.0, never real and above 1. So a norm bound on V_z cannot exclude crossings at nonreal z. This is why 3.1 is needed.

## 5. First failing step of each approach

| approach | result | first failing step |
|---|---|---|
| test field plus metric response, bounds from the background | 1.3, 1.4, 1.6 proved | the sign of D(e^{GH}): V_z has no sign (ECHOING2.md 4.3), its norm is above 1 at every relevant z, and I have no lower bound for κ₁ (largest eigenvalue of V) |
| finite rank | compact and Hilbert–Schmidt, same essential spectrum | finite rank is false; the whole function γ̇(t,·) enters |
| homotopy in the coupling | nothing outside at ε = 0 is proved; parity is proved | monotonicity in ε: dz/dε = ε⁻¹ × (pairing of left and right mode with M), and M has no sign on the left vector (ECHOING2.md 4.4). Exclusion of nonreal crossings for 0 < ε < 1 is not proved; 1.6 avoids it |
| sum rule | exact and proved | it is an identity for D, and D is not available from the background without the flow. The upper bound by ‖V‖² has the wrong direction for existence |
| failure of the barrier | second rate resolved | 1.8⟨a⟩ is not a possible universal barrier. G is not violated in any case |

## 6. The remaining gap

6.1 For a smooth alternating periodic interior prove
 (6.1) **D(e^{cH}) < 0 for one c > max(G, C_E, 1−⟨a⟩),**
that is: V at z = e^{cH} has an odd number of eigenvalues above 1. By 1.6 this gives the lemma for that interior. For the threshold solution κ₁ = 1.41 at c = 2.29.
6.2 Equivalent form: top rate > G. A sufficient form without the flow is top rate > ½⟨λ₁+λ₂⟩; it is false for the threshold solution in the norms tested (4.2).
6.3 (6.1) cannot follow from a statement true for all interiors. It fails for k² = 1/3, with κ₁ = 0.81. At one half period it also fails at s ≤ 0.7. So a proof must use that a smooth alternating interior is strong (ECHOING.md 3.1), or 𝒫^m with m large.
6.4 The weak theorem of ECHOING.md covers small s with another norm. For one half period, 1.6 begins at s between 0.7 and 0.8.

## 7. Not checked

- 7.1 No second reader. Read first: 2.2, 2.5 (compactness on E at C), 3.2 (det₂, multiplicities, D(∞) = 1), and 3.3.
- 7.2 No interval bounds. G is computed from below (4.1).
- 7.3 The decay of w and w_ξ used in 2.5 is argued in one line from (2.3) of INEQUALITY.md.
- 7.4 G depends on the start time through the norm. I used one start time per interior.
- 7.5 The threshold central field comes from a tuned run. Only one path was used.
- 7.6 Why the second rate at s < 0.97 is a pair with a slowly changing imaginary part: no explanation.
- 7.7 The bound in 2.4 (test-field rate at most ⟨a⟩) has no proof. Self-similar interiors: I did not prove θ² ≥ 3μ; it holds on the grid.
- 7.8 Weyl's inequality, Jensen's formula, and Gohberg–Sigal are cited from memory. No literature search was made.

## 8. Files (`barrier/`, run inside the folder with `../.venv/bin/python`)

gen.py (matrix of the map; check against the complex-step code), t1.py (resolution), cases.py (backgrounds), survey.py (rates on all backgrounds), second.py (4.3), major.py (χ, weights for W), energy.py (2.2; its columns for degrees 10 and 14 are polluted by the grid at the center, use window.py), two.py and opt2.py (4.2), window.py (G by windows), crit.py (4.1), volt.py (eigenvalues of V on circles), homot.py, homot2.py, homot3.py (4.4). Logs have the same names. homot2.log has lost the line for seed 3 (partly overwritten); homot3.log replaces the short-period seeds.
