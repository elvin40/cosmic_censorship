# The sign of the determinant D (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `signD/`.
Labels: PROVED (argument here, given the cited files), PROVED UNDER ASSUMPTIONS, FORMAL (leading order, no error bound), NUMERICAL ONLY (floating point), REFUTED.

## 1. Results

1.1 **Status.** The lemma stays OPEN. The target of BARRIER.md 6.1 becomes easier: the number G is not needed for existence. The sign is then correct over one half period in every tested case with top rate above C_E. No lower bound of the top rate is proved for strong alternating interiors.

1.2 **Notation** (BARRIER.md 1.2).
- C = past cone, r_C = its radius, t = −log r_C, x = r/r_C, ξ = −log(1−x). h = ∂_r(rφ), θ = h − h̄ (h̄ = mean over [0,x]), w = h_ξ. m = μ/(1−μ), a = m on C, ⟨·⟩ = time mean, γ = exp(−∫ₓ¹m dy/y), p = γ_x.
- H = half period (H = 1 for self-similar interiors). 𝒫 = linearized flow over H, then φ → −φ. A multiplier z has rate log|z|/H. r₁ = top rate.
- 𝒯 = generator of the test field (wave equation on the unperturbed metric), 𝒫₀ = its half-period map. 𝓜 = metric response. 𝓜f = (1/x)∂_x(xγ̇θ).
- E_β: norm² = ∫γ(1−x)^{−β}Θ²dx, 0 ≤ β < 1, Θ = f − f̄. E = E₀. C_E = proved bound for the test-field rate in E.
- V_zF = 𝓜u, where u_t = 𝒯u + F and −u(H) = z u(0). D(z) = det₂(1−V_z). κ_j = eigenvalues of V_z. G_n = log(s₁s₂(𝒫ⁿ))/(2nH), s_j = singular values.
- S = 𝓜h. For a quadratic form N: λ_N = ⟨N(h,S)⟩/⟨N(h,h)⟩, a number computed from the background only. λ_E uses the norm of E. λ_Q uses the form Q of ECHOING.md (1.1).

| no. | statement | label |
|---|---|---|
| 1.3 | **G can be removed.** If D(e^{cH}) < 0 for one c ≥ max(C_E, 1−⟨a⟩), the interior has a growing direction that is not a symmetry. Conversely, if 𝒫 has a real positive simple multiplier with rate above that maximum, some such c exists. | PROVED for class (B) of BARRIER.md (2.1) |
| 1.4 | At c = 1.02 max(C_E, 1−⟨a⟩) the threshold solution has D = −118 and largest κ = 4.7. BARRIER.md had −0.84 and 1.41 at c = 1.01G. | NUMERICAL ONLY (2.2) |
| 1.5 | "D < 0 at c just above max(C_E, 1−⟨a⟩), for every smooth interior except k² = 1/3." | REFUTED numerically by the self-similar interiors n = 5, 6: there two real rates are above that c (2.3) |
| 1.6 | For every smooth self-similar interior with 0 < k² < 1, k² ≠ 1/3, there is c ≥ 1 > max(C_E, 1−⟨a⟩) with D(e^c) < 0. For c ≥ 1 the sign of D(e^c) is (−1)^{number of rates above c}. | PROVED, given AMPLITUDE_CONE.md with its referee repairs (5.2) |
| 1.7 | **Finite test without sign or eigenvectors.** Let R = e^{cH}, and L = max of ½‖V_z‖² (Hilbert–Schmidt) on \|z\| = R. If one coefficient of z^{−k} in log D exceeds 2L·R^k in absolute value, 𝒫 has a multiplier outside \|z\| = R. | PROVED (2.4). It passes at k = 3 for the threshold solution and never for the control [N] |
| 1.8 | D_n(zⁿ) = ∏ D(ωz) over ωⁿ = 1. So for real z more half periods never repair the sign of D. They only lower G_n. | PROVED (4.1) |
| 1.9 | G_n ≥ ⟨a⟩ + (1−⟨a⟩)(1−β)/2 for every n in E_β. So in E (β = 0) no n works when r₁ ≤ (1+⟨a⟩)/2. This includes all weak interiors. | PROVED (4.2) |
| 1.10 | Exact trial relation: V((∂_t + c − 𝒯)u) = 𝓜u for every u. In particular V h = S/c. | PROVED (3.1) |
| 1.11 | ⟨h,S⟩ in E equals ½∫₀¹(ṁ/x)[γ²θ² + K(1)² − (K(1)−K(x))²]dx, K = ∫₀ˣγθ dy/y, ṁ ≥ 0. It is positive when θ has one sign. | PROVED (3.2) |
| 1.12 | No sign pattern σ(ξ) = ±1 gives a cone {σW ≥ 0} that 𝒫₀ preserves, under one condition on C. | PROVED UNDER ASSUMPTIONS (6.1) |
| 1.13 | V_z at real z preserves some closed cone with dense span, on every alternating interior. | REFUTED numerically (6.2). Not refuted for the threshold solution |
| 1.14 | Weak limit: the largest eigenvalue of V is 2⟨a⟩/c, all others are O(⟨a⟩). | FORMAL (5.1), confirmed [N] |
| 1.15 | A norm built from the background alone gives half the sum of the two largest values of the generator's form at 2.57 on the threshold solution. This is below r₁ = 2.67. BARRIER.md 4.2 had 3.0 to 3.4. | NUMERICAL ONLY (7) |
| 1.16 | r₁(1+⟨a⟩) ≥ λ_Q | OPEN, a numerical guess. It holds on all resolved backgrounds, with smallest ratio 1.035 (one exception is a short-domain error) (8.2) |

1.17 **Plain meaning.** The earlier test asked for a mode that is faster than a large number G. That number only serves to show that the mode is unique. For existence, it is enough to compare with the speed that waves reach without gravity's response. This comparison has a large margin. The missing step is still a lower bound for the growth rate from the background alone.

## 2. The criterion without G

2.1 **Proof of 1.3.** Assume c ≥ C_E. For |z| > e^{cH}, z is outside the spectrum of 𝒫₀. So V_z exists, is Hilbert–Schmidt, and D is analytic there (BARRIER.md 3.2). On the real axis D is real, and D → 1 as z → ∞. If D(e^{cH}) < 0, D has a zero z* > e^{cH}. It is a multiplier of 𝒫 with rate above c ≥ 1−⟨a⟩. The symmetries have rates 0 and 1−⟨a⟩. So its eigenvector is not a symmetry. The left eigenvector is bounded on E, and smooth functions supported inside C are dense, so a smooth perturbation grows. Weyl's inequality is not used.
- Conversely, D changes sign at a real multiplier of odd multiplicity. ∎
- c = C_E itself: use a slightly larger c. D is continuous there, or replace C_E by the spectral radius of 𝒫₀.
- G keeps one use: for c > G there is at most one multiplier outside. So G gives uniqueness and simplicity.
- The condition c ≥ 1−⟨a⟩ cannot be omitted. For the control in E_{0.6}, G₂ = 0.659 is below 1−⟨a⟩ = 0.667, and D < 0 between them: the counted mode is the time translation [N].

2.2 **Values at c₀ = 1.02 max(C_E, (1+⟨a⟩)/2, 1−⟨a⟩ if ⟨a⟩ > 1/3)** (`survey.jsonl`). Steps 0.05 / 0.035. "Second" = next eigenvalue by modulus.

| background | r₁ | c₀ | largest κ | second | sign of D |
|---|---|---|---|---|---|
| path s = 0.3 | 0.25 | 0.58 | 0.34 / 0.34 | 0.12 | + (r₁ < c₀) |
| s = 0.4 | 0.46 | 0.63 | 0.64 / 0.64 | 0.19 | + (r₁ < c₀) |
| s = 0.5 | 0.73 | 0.69 | 1.08 / 1.08 | 0.27 | − |
| s = 0.6 | 1.06 | 0.76 | 1.67 / 1.67 | 0.35 | − |
| s = 0.7 | 1.43 | 0.85 | 2.41 / 2.41 | 0.42 | − |
| s = 0.8 | 1.83 | 0.93 | 3.24 / 3.26 | 0.55 (pair) | − |
| s = 0.9 | 2.24 | 1.01 | 4.08 / 4.11 | 0.76 (pair) | − |
| **threshold, s = 1** | 2.67 | 1.09 | **4.73 / 4.77** | 1.0 (pair) | − |
| rough, seeds 8, 11, 22 | 0.80, 1.28, 1.53 | 0.77, 0.87, 0.95 | 1.10, 2.29, 2.38 | 0.74, 0.90, 0.68 | − |
| rough, seed 20 | 0.87 | 0.76 | 1.30 / 1.31 | 0.52 (pair) | − |
| rough, seeds 32, 35 | 0.86, 1.48 | 0.78, 0.95 | 1.15, 2.81 (0.05 only) | 0.50, 1.1 (pair) | − |
| rough, seeds 1, 4, 16 | 0.11, 0.50, 0.49 | 0.55, 0.75, 0.72 | complex pair, modulus 0.11, 0.47, 0.54 | – | + (r₁ < c₀) |
| period 3P₀, two cases | 0.73, 0.80 | 0.72, 0.74 | 1.04, 1.19 (0.05 only) | 0.5, 0.6 (pair) | − |
| k² = 0.57613, 0.69688, 0.76559 | 1.064, 1.242, 1.339 | 0.80, 0.87, 0.90 | 1.86, 2.45, 2.85 (both steps) | 0.41, 0.61, 0.79 | − |
| **control k² = 1/3** | 0.667 | 0.680 | 0.97 / 0.97 | 0.19 | **+** |

- The top rate in the first column is the resolved value of the earlier files.
- One half period now gives the sign at s = 0.5, 0.6, 0.7 and for 6 rough interiors, where BARRIER.md had no information.

2.3 **A fixed c is not enough in general** (`css5.py`, steps 0.05 and 0.03 agree). n = 5 (k² = 0.83951, C_E = 0.920): at c = 0.94 the real eigenvalues 3.32 and 1.10 are above 1, so D > 0. At c = 1.2 only 1.81 is above 1, so D < 0. n = 6 (k² = 0.86151): 3.08 and 1.05 at c = 1.002. The cause is a second real rate (0.972 and 1.020, COUNTING.md 4.2). So "there is c" cannot be replaced by "at c = max(C_E, 1−⟨a⟩)", unless two rates above it are excluded.

2.4 **Proof of 1.7.** Suppose that D has no zero for |z| > R. Put g(ζ) = log D(R/ζ) for |ζ| < 1, g(0) = 0. It is analytic. |det₂(1−V)| ≤ exp(½‖V‖²), so Re g ≤ L by the maximum principle. Carathéodory's inequality gives |g_k| ≤ 2L for all Taylor coefficients. g_k is R^{−k} times the coefficient of z^{−k} in log D. ∎
- Conversely, if r₁ > c, some k violates the bound, because −Σ_j (z_j/R)^k/k is unbounded in k. So r₁ > max(C_E, 1−⟨a⟩), which implies the lemma, is equivalent to a violation for some k at some c ≥ this maximum.
- A multiplier found in this way can be negative or not real. This does no harm: its modulus excludes the symmetries.
- L can be bounded by the background: ‖V_z‖ ≤ ‖𝓜‖ (Hilbert–Schmidt) × resolvent bound from C_E. The coefficient needs the flow over k half periods.
- Test (`circle.log`, `circle2.log`), coefficient divided by R^k:

| background | step | c₀ | 2L | coefficients, k = 1, 2, 3, 4, 5 | first k above 2L |
|---|---|---|---|---|---|
| threshold | 0.05 | 1.088 | 185 | −12.7, −106, −1028, −1.1e4, −1.3e5 | **3** |
| threshold | 0.035 | 1.090 | 185 | −12.8, −107, −1053, −1.2e4, −1.4e5 | **3** |
| path 0.8 | 0.05 | 0.933 | 123 | −2.8, −10, −32, −112, −412 | 5 |
| path 0.6, 0.5, seed 8 | 0.05 | 0.76, 0.69, 0.77 | 61, 33, 60 | all below 3 | none up to 8 |
| control | 0.05 | 0.680 | 2.2 | −0.05, −0.09, −0.14, −0.17, −0.17 | none (no multiplier outside) |

## 3. Trial vectors

3.1 **Proof of 1.10.** If u is antiperiodic in the frame e^{ct}, the forcing (∂_t + c − 𝒯)u has the solution u. Apply 𝓜. For u = h, (∂_t − 𝒯)h = 0. ∎ So κ is an eigenvalue exactly when 𝓜u = κ(∂_t + c − 𝒯)u. Numerical check: relative error 0.016 at step 0.05 on the threshold solution.

3.2 **Proof of 1.11.** Put q = γ̇θ, γ̇ = −γΛ, Λ = ∫ₓ¹ṁ dy/y ≥ 0. Then S = q′ + q/x and S − S̄ = q′ − (1/x)∫₀ˣq dy/y.
- First term: ∫γθq′ = −∫(pθ+γθ′)q (boundary terms vanish, γ̇(1) = 0) = ½∫(pγΛ + γγ̇_x)θ²dx. Since γ̇_x = −pΛ + γṁ/x, this is ½∫γ²ṁθ²dx/x. The terms with p cancel.
- Second term: ∫K′(x)∫₀ˣΛK′dy dx = ½∬K′(x)K′(y)Λ(min(x,y))dxdy. Insert Λ(min) = ∫(ṁ/s)(1 − 1_{x>s}1_{y>s})ds. ∎
- Check (`quot.log`): relative error at most 1.5e−3 at step 0.025, except on the path for s ≥ 0.8 and for seed 22. At the threshold solution it is 0.71 at step 0.05 and 0.028 at 0.025 (worst phase).
- The bracket is negative at some points on alternating interiors. The total was positive at every phase of every background.

3.3 **Quotients.** ⟨h,Vh⟩/⟨h,h⟩ = λ_N/c in every norm N. This compares two background functions, S and h, as in the self-similar case.

| | path 0.3 | 0.5 | 0.8 | 1 | k² = 1/3 | 0.576 | 0.697 | 0.766 |
|---|---|---|---|---|---|---|---|---|
| r₁ | 0.250 | 0.729 | 1.83 | 2.67 | 0.667 | 1.064 | 1.242 | 1.339 |
| λ_E | 0.161 | 0.523 | 1.65 | 2.43 | 0.259 | 0.524 | 0.710 | 0.851 |
| λ_Q | 0.253 | 0.789 | 2.33 | 3.26 | 0.706 | 1.217 | 1.522 | 1.739 |

- Steps 0.05 and 0.025 agree to 1 %.
- λ_E > c is not necessary for D < 0: n = 1, 2, 3 have λ_E < C_E. Neither quotient is a bound of r₁: λ_E > r₁ for seeds 4, 11, and 16, and λ_Q < r₁ for seed 7 (0.86 against 1.44).
- In the weak class λ_Q = 2⟨a⟩(1+O(ε²)) (PROVED, ECHOING.md 2.8), equal to r₁ at leading order.

3.4 **First failing step.** V is not symmetric, so a quotient above 1 proves nothing. I tested the four-number condition of ECHOING.md 5.2 on V, with the explicit axes h and D₁ = h − (1−x)h_x. It needs g > p, where g = quotient and p = norm of V on the complement. On the threshold solution g = 2.2 and p = 9.8 at c₀, and g = 1.07 and p = 3.0 at 1.01G. It fails for every background. The singular values of V at c₀ are 11.5, 4.8, 4.2, 2.0, against eigenvalues 4.8, 1.0, 1.0. V is far from normal in E.

## 4. Several half periods

4.1 **Proof of 1.8.** det(zⁿ − 𝒫ⁿ) = ∏ det(ωz − 𝒫) up to a sign that cancels in the quotient with 𝒫₀. Factors with nonreal ω occur in conjugate pairs. So for real z the sign of D_n(zⁿ) is the sign of D(z) for odd n and of D(z)D(−z) for even n. ∎ Numerically D(−z) > 0 in every case, so D_n and D have the same sign.
- 4.1.1 Correct criterion with n half periods: D(e^{cH}) < 0 for one c ≥ max(G_n, 1−⟨a⟩), c above the test-field rate. Then exactly one multiplier is above c.
- 4.1.2 Limit: G_n tends to the mean of the two largest rates, essential rate included. So this criterion holds for some n exactly when the top multiplier is real, positive, and simple, all other rates are smaller, and r₁ > 1−⟨a⟩. This is stronger than the lemma. "r₁ > G_n for some n" alone means only r₁ > second rate; the control in a weighted norm satisfies it, with the symmetry as the top mode.

4.2 **Proof of 1.9.** Take bumps f_j supported in 1−x ∈ [δ_j, 2δ_j], δ_j → 0. Over nH a bump stays near C, is stretched by e^{(1−⟨a⟩)nH}, and is multiplied by e^{⟨a⟩nH}. So its norm in E_β grows by exp(nH[⟨a⟩ + (1−⟨a⟩)(1−β)/2])(1+o(1)). The sequence is weakly null, and the metric response is compact. So the essential norm of 𝒫ⁿ is at least this number, and s₂ is at least the essential norm. ∎
- So the norm must have β close to 1 for weak fields: (1−⟨a⟩)(1−β)/2 < r₁ − ⟨a⟩.

4.3 **Signs of D_n at c = 1.01 max(G_n, T_n)**, T_n = log‖𝒫₀ⁿ‖/(nH) (`dn_table.log`, steps 0.055 and 0.04 give the same sign except where marked "?"). "." = the numerical domain is too short.

| background | β = 0, n = 1, 2, 4, 8, 16 | β = 0.9, same n | smallest n found, over β = 0, 0.6, 0.9 |
|---|---|---|---|
| path s = 0.3 | + + + + . | + + + + . | 12 (r₁ > G_n on a longer domain, `weakn.py`) |
| s = 0.4 | + + + + . | + + + − . | 8 |
| s = 0.5 | + + + + . | + + − − . | 4 |
| s = 0.6 | + + − − − | + − − − − | 2 |
| s = 0.7 | + − − − − | − − − − − | 1 |
| s = 0.8, 0.9, 0.95, 1 | − − − − − | − − − − − | 1 |
| seed 1 | + + + + . | + + + + . | none up to 8 |
| seeds 4, 16 | + + + + . | + + + − . | 8 |
| seed 8 | + + + − . | + − − − . | 2 |
| seed 11 | + − − − . | + − − − . | 1 (β = 0.6) |
| seeds 20, 32 | + + − − . | + − − − . | 2 |
| seeds 22, 35 | + − − − − | + − − − − | 2 |
| period 3P₀: 1.4; 1.8; 1.8 with harmonic | + + + . .; + + + . .; + + − . . | + − − . .; + − − . .; − − − . . | 2; 1; 1 |
| period 4P₀: 1.4; 1.8 | + + . . .; + + . . . | + + . . .; + − . . . | none up to 2; 2 |
| n = 1, 2, 3 (self-similar) | − − − − − | + + − − − | 1 |
| **control k² = 1/3** | **+ + + + +** | + + − − − | the minus signs count the translation; with c ≥ 1−⟨a⟩ the sign is + |

- For the 1.01 margin at s = 0.3 and 0.2 only G_n < r₁ was tested, not D.
- Without G (Section 2), n = 1 is sufficient whenever r₁ > C_E.
- 4.3.1 Growth of n for weak fields. G_n < r₁ first holds near n = 2, 4, 8, 12 for s = 0.6, 0.5, 0.4, 0.3, and between 33 and 48 for s = 0.2 (β = 0.95, step 0.12 only). So n⟨a⟩H is 1 to 4 and n grows like 1/⟨a⟩ ~ ε^{−2} [N]. Reason: the gap r₁ − ⟨a⟩ is about ⟨a⟩, and the norm constants of 𝒫ⁿ do not tend to 1. n of order ε^{−2} is sufficient for β close to 1 [FORMAL, from ECHOING.md 2.6].

## 5. Two models

5.1 **Weak limit.** By ECHOING.md 2.5 and REVIEW_THREE.md 2.5, in the space Y there: for fixed δ > 0, ⟨a⟩(1+δ) < c < 2⟨a⟩(1−δ), and ε small, 𝒫 has exactly one multiplier with rate above c, and it is positive and simple. The same estimates without 𝓜 give none for 𝒫₀. So the parity is odd for one half period [PROVED, given those files].
- Leading order: multiply 𝓜 by e. A mode has ẇ = eȦ(w − w_ξ) and Ȧ′ = e(2a − a′ + 2a²)Ȧ. So its rate is 2e⟨a⟩. Since κ = 1/e, κ = 2⟨a⟩/c [FORMAL].
- Test (`weak.log`), c = 1.6⟨a⟩, prediction 1.25: 1.280 (s = 0.15), 1.333 (0.2), 1.466 (0.3). Relative error 2.4 %, 6.6 %, 17 %, proportional to ⟨a⟩ = 0.030, 0.052, 0.112. All other |κ| ≤ 1.3⟨a⟩. Two steps agree to 1 %.
- No strong-field version: the other terms of V are then of order 1.

5.2 **Self-similar interiors, proof of 1.6.** Here γ_t = 0, and m ≤ k² inside C (CHRISTODOULOU_1994.md), so C_E = (1+k²)/2 < 1. For c ≥ 1 the multipliers e^λ with rate above c come from the scalar equation for X, which is self-adjoint. So these λ are real and simple, and D(e^c) has the sign (−1)^{number of λ > c}. AMPLITUDE_CONE.md 1.6 gives a rate λ₁ > 1 for each smooth interior with k² ≠ 1/3. Take c below λ₁ and above all other rates. ∎
- In terms of the Sturm function: let g₀ solve (G₀²g₀′)′ = (G₀²)′g₀, regular at the center (G₀ = the function G of AMPLITUDE_CONE.md). For c slightly above 1, D < 0 exactly when g₀ has an odd number of zeros. For n = 1 to 5 the count is 1, for n = 6 to 13 it is 2, for n = 14 it is 3 (COUNTING.md 4.2). This agrees with 2.3.
- For k² ≤ 1/3 no rate is above 1, so D(e^c) > 0 for c ≥ 1.

## 6. Positivity

6.1 **Pointwise cones for 𝒫₀.** Let W = f_ξ. The off-diagonal kernel of 𝒯 in W is x′(p/x)_ξ. It is nonnegative exactly where θ² ≥ 3μ. On an alternating interior θ(·,x) has a zero in t for each x while μ > 0, so this fails.
- **Statement.** Let J = ∫₀^H e^{−∫_s^H(1−a)}(θ₀²(1+a) − 3a)ds ≠ 0, θ₀ = θ on C. Then 𝒫₀ preserves no set {σW ≥ 0} with a measurable σ(ξ) = ±1.
- Proof. Take a narrow bump of integral 1 at large ξ₁, with sign σ(ξ₁). It is carried to ξ₁′ < ξ₁ with a positive factor. The reflection changes the sign, so σ(ξ₁′) = −σ(ξ₁) for almost all large ξ₁. So both signs occur on sets of positive measure at arbitrarily large ξ. For ξ > ξ₁′ the image also has the smooth part −σ(ξ₁)e^{A−ξ}J(1+o(1)), A = ∫₀^Ha, because (p/x)_ξ = e^{−ξ}(θ₀²(1+a) − 3a)(1+o(1)) near C. At one far ξ its sign must be σ(ξ) for bumps of both signs. This is a contradiction. ∎
- J ≠ 0 holds on the 5 alternating interiors tested: θ₀²(1+a) − 3a is negative at all 48 phases (−1.45 to −0.05). On self-similar interiors it is positive (3.00, 1.01, 0.35).
- Dividing by a background solution does not help: a factor that changes sign must change sign along rays, which is the case σ above.

6.2 **V itself.** (`kernel.log`)
- 6.2.1 In the variable ṁ and in the frame of the cone, 3 % to 13 % of the kernel weight is negative, both with and without the return through 𝒫₀, on all 8 backgrounds. The control also has 9 %. ECHOING2.md 4.3 had the frame of the center.
- 6.2.2 A compact operator that preserves a closed cone with dense span has its spectral radius as an eigenvalue (Krein–Rutman). For seed 16 at c = 1.0 the dominant eigenvalues are 0.38 ± 0.21i, and for seed 8 at c = 0.95 they are 0.69 ± 0.28i. Two steps agree. So V_z preserves no such cone there, in any variables.
- 6.2.3 If all terms of the expansion of V_z in 1/z preserved a cone, the largest |κ| on |z| = const would be at z > 0. For k² = 0.69688, c = 1.254 it is 0.972 at z > 0 and 0.999 at argument π/8. Two steps agree.
- 6.2.4 On the threshold solution at c₀ the largest κ is real and is 4.7 times the next one. So a cone is possible there. It must use strong field and cannot be pointwise in the variables tested. **First failing step:** I have no such cone.

## 7. Norms from the background only

7.1 I used the norms ∫γqΘ²dx + Σ_j k_j⟨u_j,Θ⟩², u_j ∈ {h, D₁}, with q = exp(polynomial in x and ξ) and coefficients 1, cos, sin of period H: 15 parameters for alternating and 5 for self-similar interiors. The new part is the reduced weight along D₁. Λ = ½⟨λ₁+λ₂⟩, λ₁ ≥ λ₂ the largest values of the form. Each λ_j was replaced by its maximum with the local rate sup_x ½[1 + m + ∂_t log(γq) − (γ−x)q_x/q]. This is the limit for narrow bumps.

| | r₁ | Λ, no weight | Λ, optimized, at four refinements |
|---|---|---|---|
| threshold | 2.67 | 3.10 → 3.41 | 2.44, 2.51, 2.56, **2.57** |
| path 0.8 | 1.83 | 2.25 → 2.36 | 1.82, 1.84, 1.86, 1.86 (**not** below r₁) |
| k² = 0.57613 | 1.064 | 1.04 → 1.06 | 0.95, 0.95, 0.99, 1.02 (still increasing) |
| k² = 0.69688 | 1.242 | 1.19 → 1.20 | 1.08, 1.08, 1.11, 1.14 |
| k² = 0.76559 | 1.339 | 1.29 → 1.30 | 1.15, 1.15, 1.15, 1.16 |
| control | 0.667 | 0.82 → 0.84 | 0.63 to 0.65 |

7.2 **What it means.** It gives "at most one rate above 2.57" for the threshold solution without solving the flow. It does **not** give the lemma. Λ is an upper bound for the second rate, and existence needs a lower bound for the first. So a pointwise-in-time inequality for Λ would not prove the lemma.
7.3 The control has Λ < r₁ too. There r₁ is the symmetry. So Λ < r₁ separates nothing by itself.
7.4 The values for step 0.05 with spacing below 4 steps in `normconv.log` are grid errors at the center. They are not used.

## 8. Which background quantity controls the sign

8.1 78 backgrounds: 66 alternating and 12 self-similar (`table.py`). Two steps agree to 3 % for the scanned ones. 27 further interiors were not resolved and are left out. Spearman rank correlation with r₁:

| ⟨a⟩ = ⟨ζ²⟩ | sup μ | amplitude of the central field | C_E | λ_Q |
|---|---|---|---|---|
| 0.72 | 0.91 | 0.72 | 0.98 | 0.97 |

(alternating interiors only)

- 2a − a′ is positive on all of them (ECHOING2.md 3.1), the control included. So it does not decide the sign. ⟨2a − a′⟩ = 2⟨a⟩.
- ⟨a⟩ alone is wrong in 8 of 78 cases (⟨a⟩ > 1/3 as a test for r₁ > max(C_E, 1−⟨a⟩)).
- C_E has the highest rank correlation but gives no number for r₁. **λ_Q is the best predictor:** it equals r₁ in the weak limit, and r₁/λ_Q is between 0.58 and 1.67. "λ_Q > max(C_E, 1−⟨a⟩)" predicts r₁ > max(C_E, 1−⟨a⟩) in 74 of 78 cases. One of the 3 false positives is the control (0.706 against 0.667). "λ_Q > (1+⟨a⟩)max(C_E, 1−⟨a⟩)" has no false positive and 8 missed cases.

8.2 **The guess r₁(1+⟨a⟩) ≥ λ_Q.** The factor was chosen after looking at the data. "r₁ ≥ ⅔λ_Q" was my first guess; it is REFUTED numerically (0.604 for φ = 2.4cos + 0.96cos(3·) with period 3P₀, k² = 0.934 gives 0.580). I then tried 24 more strong interiors with periods 1.5 to 6P₀; 6 of them were not resolved. The smallest ratio r₁(1+⟨a⟩)/λ_Q is 1.035. The table entry 0.952 at s = 0.3 comes from a short domain; the resolved r₁ = 0.250 gives 1.10.
- Such a small margin after a small search is weak evidence.

## 9. First failing step of each approach

| approach | gain | first failing step |
|---|---|---|
| 1. Trial vector and positivity | exact relation 1.10; pointwise cones excluded | 6.2: the kernel has both signs, and on some alternating interiors no cone exists at all |
| 2. Explicit direction | identity 1.11; λ_Q | 3.4: V is not symmetric, and its norm on the complement of the axis is 9.8 against a quotient of 2.2 |
| 3. Several half periods | 1.8, 1.9; G removed | 4.1: D_n has the same sign as D. The essential rate (1+⟨a⟩)/2 in E is above r₁ for weak fields |
| 4. Strong field and alternation | weak limit and self-similar case agree with the criterion | 8: no implication from λ_Q to r₁ is proved. At order ε² the weak analysis does not fix the correction |
| 5. Background-only norm | Λ = 2.57 < 2.67 | 7.2: it is an upper bound. The direction is wrong for existence |

## 10. Most promising remaining target

10.1 For a smooth alternating periodic interior prove, with λ_Q = ⟨Q(w,S_ξ)⟩/⟨Q(w,w)⟩ and w = h_ξ:
 (10.1) **r₁ ≥ λ_Q/(1+⟨a⟩)** and (10.2) **λ_Q > 1 − ⟨a⟩².**
Together they give r₁ > 1−⟨a⟩, which is the lemma. (10.2) contains the background only.
- Threshold solution: λ_Q = 3.26, r₁(1+⟨a⟩) = 3.70, 1−⟨a⟩² = 0.85. n = 1: 1.22 against 0.67. **Control: 0.706 against 0.889, so (10.2) fails, as it must.**
- (10.1) is the difficult part. It is a lower bound for a map that is not symmetric.
10.2 For one given interior the shortest rigorous way is 1.7: enclose the coefficient of z^{−3} in log D (three half periods) and bound ‖V_z‖ on one circle. For the threshold solution the margin at k = 3 is a factor of about 5.

## 11. Not checked

- 11.1 No second reader. Read first: 2.1, 2.4, 4.2, and 6.1.
- 11.2 No interval bounds. Norms of V are computed on spline data (spacing 0.1 to 0.15 near the center), so they are lower bounds of the true norms.
- 11.3 2.1 uses the Hilbert–Schmidt property and D(∞) = 1 from BARRIER.md 2.5 and 3.2, which have no referee.
- 11.4 Whether 𝒫₀ has no multiplier above ⟨a⟩ is still unproved. With a proof, C_E could be replaced by ⟨a⟩ in 1.3.
- 11.5 In 2.2 the rows for seeds 32, 35 and period 3P₀ have one step. I stopped `survey.py` before its second step was complete; `second.py` gives the self-similar rows. In 2.4 only the threshold solution has two steps.
- 11.6 4.3.1 for s = 0.2 has one step. The estimate n ~ ε^{−2} has no proof.
- 11.7 In 7.1 the last refinement still changes by up to 0.03. The optimum is local.
- 11.8 Only one smooth alternating interior is known. So (10.1) and (10.2) are tested on one example of the class that matters. No literature search was made. Carathéodory's inequality and the Krein–Rutman theorem are cited from memory.

## 12. Files (`signD/`, run with `../.venv/bin/python`)

core.py (V as a matrix; check against volt.py), survey.py, second.py, and show2.py (2.2, 3.4), css5.py (2.3), circle.py (2.4), quot.py (3.2, λ_E), qnorm.py (λ_Q), powers.py and show.py, dn_table.log (4.3), weakn.py (4.3.1, output in 4.3.1 only), weak.py (5.1), kernel.py (6), norms2.py (7; norms.py is an earlier version), normconv.py (7.4), corr.py, strong.py, attack.py, attack2.py, table.py (8). t0.py and t0b.py are diagnostics.
