# Growing directions of echoing interiors, second attack (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `echoing2/`.
Labels: PROVED (argument here, given the cited files), PROVED UNDER ASSUMPTIONS, NUMERICAL ONLY (floating point), REFUTED (by proof or numerically, as stated).

## 1. Results

1.1 **Status.** The lemma stays OPEN. No unconditional statement about smooth echoing interiors is proved here. The main result is a reduction (1.4): the lemma follows if one number does not cross a barrier along a path of interiors. The barrier condition holds in all computed cases.

1.2 **Notation.** C = past cone of the singular point O, r_C = its radius, t = −log r_C, x = r/r_C, ξ = −log(1−x). φ_c = φ at the center. h = ∂_r(rφ), θ = h − φ = rφ_r, w = h_ξ. δ or a dot is a linear perturbation, ẇ = ∂_ξδh. μ = 2m/r, a = μ/(1−μ) on C, A = ∫a dt, ζ = −dφ/dt on C up to the sign convention of SMOOTH_NAKED.md 2.0, ⟨·⟩ = time mean, P = period in t, H = P/2. "Half-period map" 𝒫 = linear flow over H followed by φ → −φ. Rates are per unit t. In this frame the coordinates follow an ingoing ray. Time translation and a change of that ray are then one symmetry, with rate 1 − ⟨a⟩ (2.3). ECHOING.md quotes the same symmetry with rate 1 per unit of T = −log(u*−u), because it keeps r fixed.

| no. | statement | label |
|---|---|---|
| 1.3 | On C, 2a − a′ = a(1−a) + (1+a)ζ². So 2a − a′ > 0 wherever μ < 1/2 on C. For weak echoing interiors the mass response Ȧ = ∫ȧ satisfies Ȧ′ = F + (a+ζ²)Ȧ up to the errors of ECHOING.md 2.5. The feedback coefficient is positive and does not depend on the sign of φ. | PROVED (Section 3) |
| 1.4 | **Continuation theorem.** Let a continuous path of alternating interiors join a weak one to a smooth one. Let c(s) > ⟨a⟩ be continuous, below 2⟨a⟩ at the weak end and above 1 − ⟨a⟩ at the smooth end. If no multiplier of 𝒫 has modulus e^{c(s)H}, the smooth interior has exactly one rate above c(1). It is real and simple, and it is not a symmetry. | PROVED UNDER ASSUMPTIONS (2.2) |
| 1.5 | The hypothesis of 1.4 holds with c = 1.8⟨a⟩ at all sampled points of two paths to the threshold solution. The largest rate moves from 2.05⟨a⟩ to 6.9⟨a⟩ = 2.673. | NUMERICAL ONLY (2.4) |
| 1.6 | For self-similar interiors the same continuation from weak ones reaches the first smooth interior (k² = 1/3) with the largest rate exactly at 1 − ⟨a⟩ = 2/3. There the growing direction **is** the symmetry. | NUMERICAL ONLY; the two end values are exact |
| 1.7 | A one-sided pointwise condition on δm, δμ, or any local variable that is linear in the perturbation and odd in the background is not preserved by 𝒫, if its coefficient is not zero on C at the chosen time. | PROVED (4.1) |
| 1.8 | {δm ≥ 0 near the center} is not preserved over any time interval that contains a simple zero of φ_r at the center (equivalently of φ_u there). | PROVED (4.2) |
| 1.9 | The equation for the metric perturbation closes with coefficients quadratic in φ, but its kernel is not positive, even at zero delay, on any background with a nonzero central gradient. | PROVED (4.3), checked numerically |
| 1.10 | "The mass response acts with one sign on the neutral direction of the test-field flow." | REFUTED numerically (4.4) |
| 1.11 | An invariant cone with strict positivity gives a rate above the symmetry rate exactly when the symmetry is outside ± the cone. | PROVED (5.1) |
| 1.12 | A quadratic energy with boundary terms on C, as in the self-similar case, exists for the half-period map. | REFUTED (PROVED, 5.3) |
| 1.13 | (1+ε)h collapses for ε > 0 and disperses for ε < 0 at 12 of 12 phases of the threshold solution. | NUMERICAL ONLY (6.1) |
| 1.14 | The amplitude argument alone distinguishes the scalar field from a perfect fluid. | REFUTED (7.1) |

1.15 **Plain meaning.** For weak echoing collapse, the instability has a simple cause: extra mass on the past cone feeds itself, and the energy loss through the cone makes the feedback positive. The computations say that the growing mode of the threshold solution is this same mode, followed continuously to strong fields. What is missing is a proof that it does not fall to the barrier on the way.

## 2. The continuation theorem

2.1 **Setting.** Y = {ẇ continuous, e^{−δξ}ẇ → 0 as ξ → ∞}, δ > 0 small, norm sup e^{−δξ}abs(ẇ). Assumptions for s ∈ [0,1]:
- (A1) w_s is an alternating interior with a regular center. w and ∂_ξw are bounded and equicontinuous, uniformly in s. 1−μ ≥ const > 0. The background is continuous in s, uniformly on compact sets of ξ, and ⟨a_s⟩ is continuous.
- (A2) w_0 satisfies ECHOING.md 1.3 with small ε.
- (A3) c(s) is continuous, c(s) > ⟨a_s⟩, c(0) < 2⟨a_0⟩(1 − C₀ε²) with c(0)/⟨a_0⟩ fixed above 1, and c(1) > 1 − ⟨a_1⟩. No multiplier of 𝒫_s has modulus e^{c(s)H}.
- (A4) w_1 is smooth at C.

2.2 **Theorem [PROVED UNDER ASSUMPTIONS A1–A4].** 𝒫_1 has exactly one multiplier with modulus above e^{c(1)H}. It is real, positive, and simple. It is not a symmetry. Smooth perturbations supported strictly inside C grow at this rate.
Proof.
- 2.2.1 *Splitting.* Integrate ẇ_t = (1−ρ)ẇ_ξ + aẇ + (nonlocal terms) along rays. So 𝒫 = 𝒯 + 𝒦. 𝒯 carries ẇ along rays with a positive factor. 𝒦 contains integrals of ẇ against e^{−ξ}, multiplied by background functions. Its images are ȧw − ρ̇w_ξ plus decaying terms. They are bounded and equicontinuous, so 𝒦 is compact on Y (the weight controls large ξ).
- 2.2.2 *Transport part.* A ray that starts at a finite ξ leaves through the center in finite time. All other rays spend all but a bounded time where the coefficient is a + O((1+ξ)³e^{−ξ}). So ‖𝒯ⁿ‖ ≤ Ce^{n(⟨a⟩+δ)H}. The essential spectral radius is at most e^{(⟨a⟩+δ)H}. Take δ < min(c−⟨a⟩).
- 2.2.3 *Continuity in s.* 𝒯_s is only strongly continuous in s. 𝒦_s is norm continuous in Y and compact. For abs(z) ≥ e^{cH}, (z−𝒯_s)^{−1} exists and is strongly continuous, locally uniformly bounded. So (z−𝒯_s)^{−1}𝒦_s is norm continuous. z is a multiplier exactly when 1 − (z−𝒯_s)^{−1}𝒦_s is not invertible. So the number of multipliers outside the circle, with multiplicity, does not change while none is on the circle.
- 2.2.4 *Weak end.* An eigenfunction in Y with rate above ⟨a⟩+δ is bounded: iterate the transport formula. So ECHOING.md 2.6 applies. It gives one direction with rate 2⟨a⟩(1+O(ε²)) and a complement with rate at most ⟨a⟩(1+o(1)). The number is 1.
- 2.2.5 *Smooth end.* The number is still 1. 𝒫 is real, so this multiplier is real and simple. It never crosses 0 and starts positive, so it is positive. The symmetries have rates 0 (scaling), 1 − ⟨a⟩ (2.3), and ẇ = 0 (field shift). All are below c(1).
- 2.2.6 *Smooth data.* The left eigenvector is continuous on Y, and smooth functions with compact support are dense in Y. So one of them has a nonzero component. ∎

2.3 **The symmetry rate.** Rays near C satisfy ds/dt = (1−a)s + O(s²), s = log(r/r_C) (SMOOTH_NAKED.md 2.0). So a change of the reference ray grows at the rate 1 − ⟨a⟩. Its ẇ contains (1−x)∂_x(xh_x). This is in Y for a smooth cone and not for a rough one (small δ). PROVED. Numerical check: the second rate of the threshold solution is 0.614 at d = 0.01, and 1 − ⟨a⟩ = 0.614.
- 2.3.1 So the symmetry enters the space only at the smooth end. This is why c(1) > 1 − ⟨a⟩ is needed. "No multiplier ever crosses the rate ⟨a⟩" is false on these paths: near s = 1 a second rate appears.

2.4 **Test** (`path.log`, `path2.log`). Path 1: central field s·φ_c(threshold), 0.1 ≤ s ≤ 1. The interior is computed for each s; it is not a multiple of the threshold interior. Two starting functions, 9 half periods. Grid steps 0.04 and 0.02 agree to 0.3 % for s ≤ 1; step 0.01 at three values agrees.

| s | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 | 0.98 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ⟨a⟩ | 0.013 | 0.052 | 0.112 | 0.186 | 0.264 | 0.331 | 0.375 | 0.394 | 0.394 | 0.391 | 0.388 | 0.386 |
| largest rate | 0.027 | 0.109 | 0.251 | 0.458 | 0.729 | 1.056 | 1.426 | 1.826 | 2.244 | 2.457 | 2.586 | 2.673 |
| ratio to ⟨a⟩ | 2.05 | 2.11 | 2.25 | 2.46 | 2.76 | 3.19 | 3.80 | 4.63 | 5.70 | 6.29 | 6.67 | 6.92 |
| second rate | < 0 | < 0 | < 0 | < 0 | < 0 | < 0 | < 0 | < 0 | not resolved | not resolved | 0.47 | 0.614 |

- 2.4.1 Path 2: straight line of central fields from 0.3cos(2πU/P) to the threshold field. The largest rate rises from 0.070 to 2.23 at s = 0.9. The second one stays at or below about 0.19. The smallest ratio to ⟨a⟩ is 2.06.
- 2.4.2 12 of the rough interiors of `echoing/`: one real largest rate each, 0.107 to 1.542. The ratio to ⟨a⟩ is 2.17 to 7.36, and the second rate is at most 0.32. The claim "one rate above 1.8⟨a⟩" is expected to hold there and does.
- 2.4.3 ECHOING.md 4.4 has cases with ratio 1.84 (long periods). So c = 1.8⟨a⟩ is close to failure there. The factor 2 is refuted in general. A proof should let c depend on the path.
- 2.4.4 Limits of this test: finitely many s. The fit sees only directions that the two starting functions excite. A second rate below ⟨a⟩ is not meaningful, because the essential spectrum is there.

2.5 **Contrast: self-similar interiors** (`drift2.log`). φ_c = kU, K = k², ⟨a⟩ = K.

| K | 0.05 | 0.1 | 0.2 | 0.3 | 1/3 | 0.36 | 0.4 | 0.45 |
|---|---|---|---|---|---|---|---|---|
| largest rate | 0.1037 | 0.2104 | 0.4165 | 0.6067 | 0.6667 | 0.7135 | 0.7822 | 0.8653 |
| 1 − K | 0.95 | 0.90 | 0.80 | 0.70 | 0.6667 | 0.64 | 0.60 | 0.55 |

- 2.5.1 So the weak growing mode meets the symmetry rate exactly at K = 1/3, the first smooth interior. There (A3) cannot hold with one rate above c(1): c(1) must be above the symmetry rate 2/3 and below the largest rate, which is also 2/3. The theorem correctly says nothing about the control.
- 2.5.2 For alternating interiors the largest rate passes 1 − ⟨a⟩ near s = 0.5, where the interior is rough. It is far above it at the smooth end.
- 2.5.3 The smooth interiors n = 1 to 4 have rates 1.064 to 1.399 per unit T (COUNTING.md 4.2), above 1 − K. COUNTING.md 5.3 suggests that n = 1 is on the same branch. I did not compute the path from K = 0.45 to n = 1 to 4 with this code.

2.6 **First failing step.** (A3) is not proved for strong fields. Two inputs are missing: a lower bound c for the largest rate that is uniform on the path, and the existence of a path from an arbitrary smooth echoing interior to a weak one. For the threshold solution, multiplication of the central field by s gives such a path (numerically).

## 3. Why the feedback is positive for weak interiors

3.1 **Identity [PROVED].** On an ingoing ray, a′ = (1+a)(a−ζ²) (SMOOTH_NAKED.md 2.0). It is the loss of mass: ∂_um is minus a square. So 2a − a′ = a(1−a) + (1+a)ζ². It is positive for a < 1, that is μ < 1/2 on C. Check: on 36 rough interiors and on path 1 the minimum of 2a − a′ is 0.013 to 0.25, and the identity holds to between 1e−6 and 9e−3. The largest a is 0.92. For the threshold solution it is 0.503.
- Also ⟨a⟩ = ⟨ζ²⟩, because a′/(1+a) has mean zero.

3.2 **Weak interiors [PROVED, from ECHOING.md 2.5].** With a = e^{2A}q(z), ECHOING.md 2.5.1 reads ȧ = 2e^{2A}β₀ + (2a − a′ + 2a²)Ȧ + O_L(ε³M). By 3.1,
 (3.1) Ȧ′ = 2e^{2A}β₀ + (a + ζ²)Ȧ + O_L(ε³M).
- So the sign-insensitive variable Ȧ satisfies a closed scalar equation with a positive coefficient. Comparison holds. Its rate is ⟨a⟩ + ⟨ζ²⟩ = 2⟨a⟩: one half from the mass on C, one half from the radiation through C.
- This explains the rate 2⟨a⟩ of ECHOING.md 1.3. It is not a new rate.

3.3 **First failing step for strong fields.** (3.1) uses that the metric enters the field equation only through ȧ(t) on C, up to terms that decay in ξ and are smaller by a factor ε. At μ ~ 1/2 the full function δg(t,x) enters, and Section 4 shows that its kernel has no sign. Positivity of 2a − a′ itself does not fail.

3.4 **Exact flux relation on C [PROVED, by differentiation of 3.1].** ȧ′ = (1+2a−ζ²)ȧ − 2(1+a)ζζ̇. The homogeneous rate is 1 + ⟨a⟩. So for each perturbation there are two cases: ȧ grows at the rate 1+⟨a⟩ (or the source does), or the excess ȧ(0) equals a weighted integral of the future flux 2(1+a)ζζ̇ exactly. A decaying perturbation must be in the second case. I found no reason that excludes it.

## 4. Sign-insensitive variables

4.1 **Pointwise conditions fail because they are sign-insensitive [PROVED].** Let F f = b(t,x)∂_r^j(δh or rδφ) + lower-order terms, with b local and odd under φ → −φ. Examples: δm and δμ, with b = φ_r times a positive factor. Suppose b ≠ 0 on C at the start.
- Take a narrow nonnegative bump of F close to C, as in CONE_SEARCH.md 3.2 and 3.3. The perturbation is carried along the ray with a positive factor. The ray stays close to C for a half period. b returns with the opposite sign. The reflection acts on b and on f, so it cancels. The image is negative on the ray. ∎
- If b is even in φ, F f changes sign under the reflection, and the same argument applies.
- So the property that was the reason to choose these variables is the property that excludes the cone. It does not apply to self-similar exteriors, because there the background does not change sign.
- Check (`cones.log`), bump at x = 0.93, half a period later, 96 and 128 nodes: start 0 to +0.22, image −1.46 to 0.0000 at T = 4.57; start 0 to +0.025, image −0.456 to 0.0000 at T = 4.86. CONE_SEARCH.md 3.5 had this for δμ numerically. The proof for δm and δμ is new here.
- What is not excluded: conditions that are not pointwise, such as Ȧ ≥ 0 on C, and cones that are bounded from both sides.

4.2 **Center [PROVED].** Near r = 0 on an outgoing cone, φ_r = c₁(t) + O(r) and δφ_r = d₁(t) + O(r). c₁ is a nonzero multiple of φ_u at the center. m_r = ½r²(1−μ)φ_r² gives m = c₁²r³/6 + O(r⁴) and δm = c₁d₁r³/3 + O(r⁴). So δm has the sign of c₁d₁ for small r when both are nonzero. Let c₁ have a simple zero at t₁. If δm ≥ 0 near the center for all t near t₁, then d₁ changes sign at t₁, so d₁(t₁) = 0. This is one linear condition. A set with nonempty interior does not satisfy it. ∎ In a half period of an alternating interior such a zero occurs.

4.3 **Exact kernel at zero delay [PROVED].** Use proper time at the center. Let δlog g be a unit bump at radius y, with C = ∫δg dr. For r > y its rate of change in response is
 (4.1) (C/2)[f(r)² + f(y)² − (∫_y^r f ds/s)²], f = φ_r.
- Derivation: the source of δh is (C/2r)∂_r(θ·1_{r>y}). Integrate by parts.
- The kernel is quadratic in φ, so it does not depend on the sign. If f(0) ≠ 0, the last term grows like f(0)²log²(r/y) as y → 0. So the kernel is negative there, on every such background.
- Check (`kernel.log`): the operator and (4.1) agree to 1e−4 or better on n = 0 to 4, and to 0.003 to 0.026 on the threshold solution (bump of finite width). Fraction of pairs (y,r) with a negative kernel: 0.12 for the control, 0.13 to 0.17 for n = 1 to 4, 0.10 to 0.19 for 6 phases of the threshold solution (64 and 96 nodes).
- So Krein–Rutman does not apply to δlog g ≥ 0. This is the first failing step. Other weights or variables were not excluded in general.

4.4 **Projection on the neutral direction** (`testfield.log`). Switch the metric perturbation off. Then h itself is an exact solution of the linear wave equation, with multiplier 1. Let ℓ_t be the left vector of this multiplier, ℓ_t(h) = 1. Then d/dt ℓ_t(f) = ℓ_t(𝓜f) exactly, 𝓜 = mass response [PROVED, where ℓ exists]. For weak interiors ℓ_t = 2Q[w,·].
- ℓ_t(𝓜h) > 0: +1.56 on the control, +3.35, +5.64 on n = 1, 2, and +6.5 to +11.3 at 6 phases of the threshold solution. NUMERICAL ONLY. For n = 3, 4 the values depend on the resolution.
- The density of ℓ_t∘𝓜 in the mass variable has both signs in every case. So the positivity needed for a comparison is refuted.
- The number is also not a rate: its mean is 9.0 and the true rate is 2.67. The rest of the perturbation acts back with the opposite sign.
- h is not dominant for the test field: n = 1 has a test-field rate 0.326. On the threshold solution a pair with modulus about 1.7 depends on the resolution.

## 5. Role of the symmetry

5.1 **Proposition [PROVED].** Let P be a bounded linear map with essential spectral radius below its spectral radius R, and let K be a closed convex cone, K ∩ (−K) = {0}, with nonempty interior. Let P map K∖{0} into the interior of K. Let f* be a symmetry with multiplier μ* > 0. If f* is not in K ∪ (−K), then R > μ*. If f* is in K or −K, then R = μ*, and nothing grows faster than the symmetry.
Proof. Krein–Rutman: R is a simple eigenvalue with an eigenvector in the interior of K. K contains no other eigenvector, and all other spectrum has smaller modulus. ∎

5.2 **Which sign does the symmetry violate?** For time translation, δm = ∂_um at fixed r.

| background | sign changes of ∂_um at fixed r, inside | rate above the symmetry |
|---|---|---|
| echoing scalar field | near the center ∂_um changes sign in time, because m = c₁²r³/6 + O(r⁴) there and c₁ (4.2) has a zero [PROVED for simple zeros]. Threshold solution: 1 to 3 changes in x at 12 of 12 phases | yes |
| self-similar scalar field, every K | none [PROVED, COUNTING.md 2.6.2 and 2.6.3] | no for K ≤ 1/3; yes for n = 1 to 4 |
| fluid, Larson–Penston, k = 0 to 0.1 | none; ∂_tm = −(1+k)NUm_r, U < 0 | no [NUMERICAL ONLY] |
| fluid, Hunter type (k = 0 to 0.01) | one | yes, 9.46 to 8.75 |

- 5.2.1 So "∂_um changes sign ⇒ a rate above the symmetry" agrees with all smooth backgrounds in the table. It is a candidate, NUMERICAL ONLY. The converse is refuted by n = 1 to 4.
- 5.2.2 It fails for rough interiors in the form "rate above the symmetry": weak ones have ∂_um of both signs and a rate 2⟨a⟩ < 1 − ⟨a⟩.
- 5.2.3 The proposition needs a cone, and Section 4 excludes the direct choice δm ≥ 0.

5.3 **No energy with boundary terms on C [PROVED for a scalar equation ∇(Z∇X) = 0 with Z > 0 regular].** In the self-similar case E′ = 2E − square comes from the conserved product Ω(X, ∂_TX). The discrete form is Ω(X, 𝒫X). Its flux through one segment of C is ∫Z(F∂F⁺ − F⁺∂F)dt, with F and F⁺ the values on consecutive segments. Suppose a quadratic form B on the segment gives B(F⁺) − ϱB(F) − ϱ·flux ≤ 0 for all F, F⁺ (ϱ > 0 the scaling factor).
- F and F⁺ with support inside the segments are independent. F = 0 gives B ≤ 0, and F⁺ = 0 gives B ≥ 0. So B = 0 there. The flux is bilinear, so it must vanish. It does not. ∎
- Nonlocal corrections on the slice are not excluded. They are general quadratic cones, as in ECHOING.md 9.1.

## 6. The amplitude family

6.1 **Finite amplitude** (`amp.log`). (1+ε)h inside r ≤ 1.4r_C, 12 phases over one half period. ε = 0.001, 0.01, 0.1, 0.3: collapse in 48 of 48 runs. ε = −0.001, −0.01, −0.1: dispersal in 36 of 36 runs. ε = −0.3: dispersal at 4 phases; at 8 phases the program returns "undecided", because its dispersal test needs a previous maximum μ > 0.3.
- So the amplitude has a nonzero growing component at every sampled phase, with one sign.

6.2 **What can be proved.** On the initial cone, g and μ increase with ε at every r, because log g = (1+ε)²∫θ²dr/r. PROVED. Later in time the pointwise order is not preserved (4.1, 4.2).

6.3 **First failing step.** The sharp trapping criterion of 1991 needs a mass ratio η = 2(m₂−m₁)/r₂ above E(d) = d(1+d)^{−2}(log(1/(2d)) + 5 − d), d = r₂/r₁ − 1 [formula from memory, not checked in the source]. For the threshold solution the largest η/E is 0.18 to 0.29 at 12 phases, for r ≤ 1.4r_C. So the criterion is not close to being satisfied, and a small ε does not help. The dispersal criterion also needs a finite distance.
- Linear stability modulo symmetries makes the set of amplitudes that converge to the echoing solution open. Trapping and dispersal are open conditions too. These facts are compatible.

6.4 **Neutral behavior.** A neutral amplitude direction would be tangent to a one-parameter family of echoing solutions, if the family exists. What excludes it for smooth interiors is isolation of smooth echoing interiors. This is expected from the count in SMOOTH_NAKED.md 2.4 and not proved.
- **Missing input, exactly:** a strictly positive lower bound on the component of h along non-decaying directions modulo symmetries. No sign or conservation law found here gives it.

## 7. Comparison with a perfect fluid p = kρ

| property used | fluid |
|---|---|
| amplitude family with positive mass response (Section 6) | **Holds too.** T_ab is linear in ρ, so ρ → (1+ε)ρ at fixed velocity is a solution on a fixed metric and is valid data. Yet the Larson–Penston solution is reported without growing modes. So the amplitude argument alone cannot work |
| existence of weak self-similar or echoing interiors, where the growing mode is proved | **Fails.** At the center, ρ ~ t^{−2} and mass conservation fix the velocity gradient at 2/(3(1+k)) per unit time, for every density. The velocity is never small. For the scalar field, s·φ_c is an admissible central field for every small s |
| coupling to the metric only through μ | **Fails.** Pressure k∂_rρ/ρ and gravity m/r² are both of order one relative to each other, also when μ ~ k → 0. So small μ does not mean weak interaction |
| essential rate determined on the past light cone | **Fails.** The critical surface is the sonic surface inside C. The rough rate there is 1 − 2a_s (larson_penston/NOTES.md 3.5, a_s = background slope), and the mass loss identity 3.1 on C does not enter |
| the symmetry has a mass perturbation with both signs | **Fails** for Larson–Penston: pure inflow. Holds for Hunter type, and there a growing mode exists |

7.1 So Sections 4 and 6 do not distinguish the two models. Sections 2, 3, and 5.2 do.

## 8. First failing step of each approach

| approach | first failing step | reason |
|---|---|---|
| positive system for sign-insensitive variables | 4.1, 4.3 | the background factor changes sign along rays near C; the kernel of the metric response has a negative logarithmic part |
| amplitude family compared with collapse and dispersal | 6.3 | both criteria are open conditions at finite distance; no lower bound for the growing component |
| lower bound for the rate by the test-field projection | 4.4 | first-order gain 9.0 against 2.67; the complement acts back |
| lower bound by continuation from weak interiors | 2.6 | no uniform bound for the largest rate at strong field, and existence of the path |
| quadratic energy for the half-period map | 5.3 | flux between consecutive segments of C has no sign |

## 9. Most promising remaining target

9.1 **Statement.** Let φ_c be the central field of a smooth alternating interior. For 0 < s ≤ 1 let w_s be the interior with central field sφ_c. Prove: w_s exists for all s, and there is a continuous c(s) > ⟨a_s⟩ with c(1) > 1 − ⟨a_1⟩, such that the half-period map of w_s has no multiplier of modulus e^{c(s)H}.
- With 2.2 this proves the lemma for this interior. For the threshold solution c = 1.8⟨a_s⟩ passes at all sampled s.
9.2 It uses that the central field can be scaled freely (linearity of the wave equation), that the light cone carries the essential rate, that mass is only lost through C, and alternation (to separate the mode from the symmetry; see 2.5).
9.3 For one given interior, this can be done by a computer-assisted proof. For the threshold solution alone, a direct proof is shorter and exists elsewhere (papers/ZENODO_THRESHOLD.md). So the value of 9.1 is only in a general bound.

## 10. Not checked

- 10.1 No second reader. Read first: 2.2.1 to 2.2.4 (compactness in the weighted space, continuity in s, count at the weak end).
- 10.2 The exact threshold is not in the path test: the central field comes from a tuned run.
- 10.3 Only two paths, both to the same smooth interior. No second smooth echoing interior is known here.
- 10.4 No multiplier on the circle between the sampled s values; no complex search beyond two directions.
- 10.5 The 1991 criterion was quoted from memory. No literature search was made. The Larson–Penston statements depend on the project notes; I recomputed the rates with their code.
- 10.6 4.2 was not tested numerically. 3.4 was tested only for the background.
- 10.7 The candidate 5.2.1 was not tested for fluids with k > 0.01 on the Hunter branch, or for Larson–Penston with k > 0.1.

## 11. Files (`echoing2/`, run inside the folder with `../.venv/bin/python`)

testfield.py (4.4), cones.py (4.1, 5.2, 6.3; its last block was stopped and is replaced by amp.py), amp.py (6.1), kernel.py (4.3), path.py and path2.py (2.4, 3.1), drift2.py (2.5), fluidsign.py (5.2; run with `../../larson_penston/.venv/bin/python`). Logs have the same names.
