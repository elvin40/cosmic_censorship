# Growing directions of periodic, alternating interiors (2026-12-28)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `floquet_count/`.
Labels: PROVED (complete argument here), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED. Inputs from COUNTING.md are used in the form corrected by REVIEW_COUNTING.md.

## 1. Results

The target is: "a smooth interior that is periodic in T and whose field alternates has a growing direction that is not a symmetry." It is **not proved and not refuted** for this model. It is reduced to one lemma on an invariant cone (Section 7). I do not know an explicit cone.

Notation: T = −log(u* − u), P = period, H = P/2, a = μ/(1−μ). A = ⟨∇r,∇φ⟩, B = ⟨∇φ,∇φ⟩, N = 1 − 2m/r, D = A² − NB. λ = rate, w = multiplier over H with the reflection φ → −φ included. V = δm at fixed (r, φ) = δm − r²Aδφ + ½r²Bδr. X = δφ at fixed (r, m) = −V/(r²A). [f, k] = f₁k₂ − f₂k₁.
The variable W of REVIEW_COUNTING.md is −V in Bondi gauge (δr = 0). Two authors found it independently.

| no. | statement | label |
|---|---|---|
| 1.1 | V satisfies ∇ₐ(ρ∇ᵃV) = UρV with ρ = 1/(r²D) and U = −r²∂_r(B/r) at fixed φ. The coefficients are regular where A = 0. Only the curves φ_u = 0 stay singular. | PROVED (exact algebra) |
| 1.2 | At a simple, non-null curve φ_u = 0 the exponents of V are 0 and 3, with no logarithm. Every smooth perturbation continues through it. | PROVED (2.3) |
| 1.3 | The symplectic form of X is regular after an exact term is added. In Bondi gauge it is ∫r²[δφ, ∂_rδφ]dr, with no background function. | PROVED (3.1) |
| 1.4 | Pairing of rates: λ ↔ 2 − λ. The partner of a smooth mode vanishes on the past cone and has limited smoothness there. The partner of 2.674 has rate −0.674. | FORMAL; partly confirmed numerically (3.3) |
| 1.5 | The pairing forces a growing mode. | REFUTED (3.4) |
| 1.6 | On the threshold solution, V of the growing mode has no zero inside the cone at any time. V of the field shift changes sign at every time. | NUMERICAL ONLY (4.2) |
| 1.7 | If the half-echo map, modulo time translation, preserves a cone and is strongly positive on it, then an alternating smooth interior has a real, simple growing mode with λ > 0. | PROVED UNDER ASSUMPTIONS (7.2) |
| 1.8 | The cone {V ≥ 0}, and two smaller explicit cones, are preserved. | REFUTED, numerically (4.4) |
| 1.9 | "Scale invariance, time translation, a smooth interior, a periodic alternating field, and a variational principle imply a growing direction with λ > 0." | REFUTED by an explicit wave equation (Section 5) |
| 1.10 | The energy argument with nodal domains of φ_u gives a growing direction. | REFUTED as a method (4.1) |
| 1.11 | Smooth periodic interiors do not exist for P → 0. | FORMAL (Section 6) |

1.12 The strongest result is 1.9: it limits every general proof. The most useful result for a proof is 1.7 together with 1.6.

## 2. The singular curves of Z

2.1 **Equation for V.** Put M = r²A. The field shift is V = −M. Linearize 2D m_rφ + m_φD_r − 2m_rD_φ = 0 at fixed (r, φ).
- 2.1.1 On solutions the linear operator equals 2r²AD(∇·(ρ∇V) − UρV). `sym_regular.py` checks this in exact rational arithmetic at 6 random jets that satisfy the field equation. The ratio is 1 each time.
- 2.1.2 By hand: the terms without derivatives of V come from δD ∋ 2BV/r. The two m_rφ terms cancel, and 2r²A∂_r(B/r)V remains. This gives U.
- 2.1.3 U contains no division by A. The Lagrangian is ρ(⟨∇V,∇V⟩ + UV²)/2.

2.2 **Which curve is singular.** X is smooth at φ_u = 0 and diverges at A = 0 (REVIEW_COUNTING.md claim 8). V is smooth at both. The equation for V is singular only at φ_u = 0. So lemma 8.3 of COUNTING.md names the wrong curve, and no new variable is needed for smoothness.

2.3 **Proof of 1.2.** ω = (dr∧dφ)/√abs(g) is regular, and D = ω². In Bondi form ω = φ_u/g up to sign.
- 2.3.1 At a simple zero of ω, with defining function s, ρ ~ s⁻². ∂_r at fixed φ is a regular vector field divided by ω, so U has at most a simple pole. The indicial equation is α(α − 3) = 0.
- 2.3.2 A logarithm can appear only at order s³. Its coefficient is a linear differential operator applied to V on the curve.
- 2.3.3 On a non-null curve the data δφ and its normal derivative are free and smooth. Where A ≠ 0 they give arbitrary smooth V on the curve. The linearized solution is smooth, and V is a smooth expression in it. So the coefficient is zero for all data, and the operator is zero. ∎

2.4 **Geometry on the threshold solution** (`sympl.py`, two data families) [NUMERICAL ONLY]. The slope is (dr/du)/(ḡ/2). Below −1 is spacelike, above −1 is timelike.

| curve | slope inside the cone | type |
|---|---|---|
| φ_u = 0 (Z infinite) | −8.79 to −1.48 | spacelike everywhere |
| A = 0 (Z zero) | −3.58 to −0.94 | mostly spacelike, a short part slightly timelike |

- 2.4.1 The curves φ_u = 0 repeat each half period. Each one starts on the past cone and ends at the center. So it is a complete spacelike slice of the interior. It does not split space into intervals.
- 2.4.2 **First failing step of singular Sturm–Liouville theory:** that theory treats a singular point in the space variable. Here the singularity is at a moment of time. It adds no boundary condition and no bound state.

2.5 **A pole in each period does not force growth.** Model: Y_TT = Y_ξξ − (2/ξ²)Y + q(T)Y with q = 2℘(T) + e₃ and ℘ with real poles.
- 2.5.1 Separation gives τ″ = (2℘(T) + e₃ − k²)τ with k² ≥ 0. The Lamé multiplier depends only on the constant, not on a complex shift of T. So the bands are those of the regular Lamé potential, and k² ≥ 0 is the unbounded band.
- 2.5.2 So every multiplier has modulus 1, with one pole per period [PROVED, given the cited Lamé facts]. This model does not decay at the cone, and it does not come from a gravitational background.

## 3. Symplectic structure

3.1 **Identity.** Let f = δφ, n = δm at fixed (u, r), e = φ_u/g. Then
 (3.1) r²[f, f_r] = Z[X, X_r] + ∂_r([f, n]/e).
`sym_regular.py` verifies it exactly, with the constraint and the wave equation. So Ω = ∫r²[f, f_r]dr is the regular form of the symplectic form. The singular parts on the right cancel. This makes the finite-part sense of the referee's report precise for the symplectic form.

3.2 **Balance law.** Along the ingoing ray r = R(u):
 (3.2) d/du(Ω − [f, n]/e at R) = −Z[X, dX/du] at R.
It holds where φ_u and A are not zero on the ray.

| family, window in T | left side | right side | largest relative difference, 64 and 96 nodes |
|---|---|---|---|
| 1, 4.42 to 5.25 | 1.063014e−4 | 1.063046e−4 | 1.5e−4, 3.0e−5 |
| 1, 5.45 to 5.90 | 1.327735e−6 | 1.327933e−6 | 7.6e−4, 1.5e−4 |
| 2, 4.05 to 4.80 | 1.557845e−5 | 1.557946e−5 | 4.1e−4, 6.5e−5 |
| 2, 5.45 to 5.90 | 2.910086e−6 | 2.910621e−6 | 9.3e−4, 1.8e−4 |

- 3.2.1 Control: the opposite sign gives a relative difference of 2.0. All windows contain a singular curve inside the ray.

3.3 **Pairing.**
- 3.3.1 The half-echo map on [0, r_C] is **not** symplectic. The past cone has flux (3.2).
- 3.3.2 If X₂ = 0 on the cone, the flux is zero and Ω − [f, n]/e is conserved. Ω scales as e^{−2T}. So the partner of a smooth mode of rate λ has rate 2 − λ, or w₁w₂ = e^{2H} = 31.35.
- 3.3.3 The left eigenvector of the half-echo map is, up to a factor, r(δφ₂ − cφ_u). Here δφ₂ is the partner, and c makes the expression zero on the cone [FORMAL]. So the adjoint problem is the same equation with another condition on the cone.
- 3.3.4 Test: apply the half-echo map to the left eigenvector of the growing mode. Fit the result by the same function, translation, and the growing mode. The predicted multiplier is 0.313 to 0.316.

| family, T | measured, 64 nodes | measured, 96 nodes | residual, 96 nodes |
|---|---|---|---|
| 1, 4.0 | 0.2862 | 0.2872 | 0.41 |
| 1, 4.6 | 0.3114 | 0.3111 | 0.011 |
| 1, 5.2 | 0.3292 | 0.3305 | 0.20 |
| 2, 4.0 | 0.3134 | 0.3136 | 0.048 |
| 2, 4.6 | 0.3270 | 0.3248 | 0.095 |
| 2, 5.2 | 0.3046 | 0.3017 | 0.36 |

- 3.3.5 The multipliers agree to between 0.03 % and 9 %. At three phases the residual is large and does not fall with the resolution. I did not find the cause. So the test supports 3.3.3 but does not establish it.
- 3.3.6 A mean-rate argument predicts that the partner vanishes like (1 − r/r_C)^β, β = 1 + (λ − 2 + ⟨a⟩)/(1 − ⟨a⟩) = 2.73 [FORMAL]. Fits give 2.61 to 3.02. So the partner is not smooth at the cone.

3.4 **What the pairing implies.**
- 3.4.1 Rates: 2.674 ↔ −0.674, field shift 0 ↔ 2, and 1 ↔ 1.
- 3.4.2 Time translation is X = 0 in the gauge-invariant equation. It is not a solution there, so it forces no partner. The growing mode is not the partner of a symmetry.
- 3.4.3 A real pair w, 1/w (after e^T is removed) has no definite Krein signature. The pairing permits any number of real pairs. K = 1/3 and K = 0.57613 have the same structure, with zero pairs and one pair.
- 3.4.4 **First failing step of (b):** the sign of the determinant at λ = 1 gives only the parity of the number of real multipliers above e^H. The symplectic structure does not fix this sign.

## 4. The alternation

4.1 **Nodal domains.** The proposed argument has three failing steps.
- 4.1.1 Time translation gives X = V = 0. So φ_u is not a solution of the gauge-invariant equation. In the self-similar count the reference solution at λ = 1 is g₀ of COUNTING.md 3.2, not φ_u.
- 4.1.2 The quadratic form ∫ρ(⟨∇V,∇V⟩ + UV²) is hyperbolic. On every open set where ρ is finite, test functions with fast oscillation in time or in space give both signs, on spaces of infinite dimension. This includes homogeneous collapse, which is stable. So a negative direction does not imply growth. [PROVED]
- 4.1.3 The nodal curves of φ_u are spacelike (2.4). A nodal domain is a time interval, not a region of space.
- 4.1.4 Nodes are not necessary either. The smooth self-similar interiors n = 1, 2 have no zero of φ_u (at fixed r) inside the cone, and they have the rates 1.064 and 1.242. The control K = 1/3 has no zero and no growing mode.

4.2 **Sign of V** (`mode_sign.py`, `sign_test.py`).

| solution | V of the field shift | V of the leading mode | label |
|---|---|---|---|
| K = 1/3 | one sign | the shift itself is leading, λ = 0 | from COUNTING.md and SMOOTH_CASE.md |
| n = 1, 2 | one sign | one sign, λ = 1.064, 1.242 | A > 0 by COUNTING.md 2.6.3; the lowest bound state has no zero |
| threshold, two families | changes sign at every time | one sign at every time | NUMERICAL ONLY |

- 4.2.1 Threshold: over one half period, zeros of the computed V occur only below 0.0017 r_C, where V ~ r³ is at the rounding level. The sign of V at the cone is constant.
- 4.2.2 Center limit: V/r³ → ⅓(φ̇ δφ̇ − φ̈ δφ), dots for proper time at the center [PROVED by expansion: A = rφ̈/3 + O(r²), m = r³φ̇²/6 + O(r⁴)]. Check: 9251 at the smallest radius used, with values falling toward the center; the formula gives 9081.
- 4.2.3 So the sign of V at the center is the sign of d/dt(δφ/φ̇). If this sign is constant, and δφ ≠ 0 where φ̇ = 0, then δφ has exactly one zero between two zeros of φ̇. This is Sturm interlacing with the time translation φ̇. The threshold mode agrees: φ̇ = 0 near T = 4.76, δφ = 0 near T = 4.87.

4.3 **{V ≥ 0} is not preserved for n = 1.** Let V_s > 0 be the shift and V_m > 0 the growing mode, of rate λ > 0. The ratio V_m/V_s is bounded, so CV_s − V_m ≥ 0 for large C. V_s keeps its size relative to its profile, and V_m grows by e^{λT} relative to it. So the difference becomes negative. ∎ [PROVED, given that the rate 1.064 exists]
- 4.3.1 The argument uses that the shift has one sign. It does not apply to an alternating solution.

4.4 **Threshold solution.** Of 466 random data sets with one sign of V, 414 have one sign after a half echo.
- 4.4.1 `cone_lp.py` finds the worst case by linear programming over all polynomial data of degree 8 or 14. The three cones are: V ≥ 0; V ≥ 0 with V/r³ nonincreasing; and V ≥ 0 with V nondecreasing in r.
- 4.4.2 All three fail at all 11 phases, after one and after two half echoes. The violation is 0.5 to 210 in units of the growth factor.

## 5. An alternating smooth interior without growth, in another equation

5.1 **Equation.** x: ℝ^{3+1} → ℝ² \ {0}, x_tt − Δx = ∇ₓF, F(x) = U₀cosϑ/abs(x)², ϑ the polar angle. It is variational. It has time translation, the scaling x → κ^{1/2}x(t/κ, r/κ), and the reflection ϑ → −ϑ.

5.2 **Solution.** Homogeneous in space: abs(x)² = 2c(−t), and with ds = dt/abs(x)², ½ϑ_s² − U₀cosϑ = −c²/2.
- 5.2.1 For 0 < c² < 2U₀, ϑ swings between ±ϑ_max, cosϑ_max = c²/(2U₀). It is periodic in s, so also in T = 2cs.
- 5.2.2 It is smooth inside and on the past cone of O, except at O, and singular at O. The component x₂ alternates each half period.

5.3 **Theorem.** Let a smooth radial perturbation be given. Inside the past cone it is a sum of four explicit homogeneous solutions, with relative rates 1, 0, 0, −1, plus a remainder of relative size O(e^{−T}(1+T)^k). So only time translation has a rate λ > 0. PROVED:
- 5.3.1 Homogeneous perturbations: time translation has rate 1. Scaling has rate 0. abs(x)² = 2cτ + Eτ² (τ = −t) has rate −1. The change of c has rate 0, with at most linear growth in T, because the period depends on c.
- 5.3.2 Extend the data outside the cone (finite speed) and use Fourier modes: y″ + k²y + h(t)y = 0, abs(h) ≤ Cτ⁻². For kτ ≥ 1 the energy grows at most by exp(∫C/(kτ²)dτ) ≤ e^C. So at τ = 1/k the solution is bounded by a power of k times rapidly decaying data.
- 5.3.3 For kτ ≤ 1 the term k² has relative size k²τ². So y = Σ A_j(k)y_j + O(e^{−T}(1+T)^k′) times a power of k, with rapidly decaying A_j. Integrate the component of rate −1 from the start, and the others from T = ∞.
- 5.3.4 The inverse transform a_j(r) of A_j is smooth and even. In the cone r ≤ τ, a_j(r) = a_j(0) + O(e^{−2T}). This gives the claim. ∎

5.4 **Numerical check** (`model.py`, spectral map over a half period, 8 and 12 nodes).

| ϑ_max | half period in T | leading rates |
|---|---|---|
| 0.5 | 8.456 | 1.0000, 0.0000, 0.0000, then about −0.97 |
| 1.0 | 6.965 | 1.0000, ±0.0002, then −0.94 to −1.0 |
| 1.4 | 4.170 | 1.0000, ±0.0001, then −1.000 |

5.5 **With a field shift.** Add χ with χ_tt − Δχ = x₂/abs(x)⁵ (the full system is then not variational). χ_TT + χ_T = p(T), p odd over a half period, so an alternating periodic χ exists. The homogeneous multipliers at ϑ_max = 1.4 are 64.72 (translation), 1.0005, 0.9995, −1.0000 (shift), and ±0.0155. No new growth occurs (`small_checks.py`).

5.6 **Consequence.** A proof for gravity must use more than symmetries, smoothness, alternation, and the pairing.
- 5.6.1 The same construction is not available for the massless scalar field. In a homogeneous solution φ̇ is proportional to (scale factor)⁻³ and never changes sign.
- 5.6.2 The example has one nonsymmetry solution of rate 0 with at most linear growth in T. If "growing" includes growth like T, the example does not apply. A damping term could remove it; I did not test this.

## 6. High-oscillation limit

6.1 **On the cone.** If ⟨ζ₀⟩ = 0, then abs(θ₀) ≤ e^{⟨a₀⟩P}P√⟨a₀⟩. PROVED: ⟨a₀θ₀⟩ = −⟨ζ₀⟩ = 0 and a₀ ≥ 0, so θ₀ has a zero. Integrate θ₀′ = a₀θ₀ + ζ₀ from it, with ∫abs(ζ₀) ≤ P√⟨ζ₀²⟩ and ⟨ζ₀²⟩ = ⟨a₀⟩. In 60 random cases the largest ratio to the bound is 0.255. So for a short period almost no ingoing radiation is present on the cone.

6.2 **Inside.** After averaging, the field is two streams of null dust. Near the center they are nearly static and equal, because a regular center reflects all radiation.
- 6.2.1 With y = 8πr²p and l = ln r: y′ = −y(μ + y)/(1 − μ), μ′ = y − μ. So y → 1/(2l). From the core at r ~ Pr_C to the cone, a ~ 1/(2L) with L = log(1/P).

6.3 **Conflict [FORMAL].** On the cone the ingoing amplitude is O(P) times the outgoing one. At the center they are equal. At high frequency the streams are weakly coupled, so the gain must come from θ_t = w(aθ + ζ), at most exp∫a. The gain needed is about L.

| L | 3 | 10 | 30 | 100 | 1000 |
|---|---|---|---|---|---|
| ∫a, core value y = 0.3 | 0.47 | 1.02 | 1.50 | 2.07 | 3.20 |
| ∫a, core value y = 3 | 1.78 | 2.25 | 2.69 | 3.23 | 4.35 |

- 6.3.1 ∫a grows like ½log L. So smooth periodic interiors should not exist for P → 0, and P should have a positive lower bound.
- 6.3.2 This does not contradict Cicortas and Kehle. Their exteriors have a free period but no interior.
- 6.3.3 **First failing step:** the averaging is not justified where r is comparable to the wavelength, and the time-dependent part between core and cone is not controlled. I computed no growth rate, because the background probably does not exist.

## 7. Most promising lemma

7.1 **Lemma to prove.** Let S be the half-echo map with reflection, on perturbations modulo time translation, for a smooth alternating interior. There is a closed convex cone 𝒦 with nonempty interior and 𝒦 ∩ (−𝒦) = {0}, such that S𝒦 ⊂ 𝒦 and some power of S maps 𝒦 \ {0} into the interior.

7.2 **Why it is sufficient [PROVED UNDER ASSUMPTIONS].** Assumptions: 7.1, and an essential spectral radius of S below 1 in the chosen C^k class (expected for large k [FORMAL]).
- 7.2.1 Alternation means φ → −φ after a half period. So the shift δφ = 1 has multiplier exactly −1. It is not zero modulo translation, because A is not identically zero.
- 7.2.2 So the spectral radius R is at least 1, above the essential radius. By the Krein–Rutman theorem in Nussbaum's form, R is a simple eigenvalue with a positive eigenvector, and every other eigenvalue has abs(w) < R.
- 7.2.3 −1 is an eigenvalue and −1 ≠ R. So R > 1. The eigenvector is not a symmetry, because shift and scaling have abs(w) = 1. ∎

7.3 **Controls.**
- 7.3.1 K = 1/3: the shift has multiplier +1 and V of one sign. It can be the positive eigenvector, with R = 1. So no growth is predicted, which is correct.
- 7.3.2 Model 5.5: the multipliers +1, +1, and −1 have the same size. So no such cone exists there.
- 7.3.3 Threshold solution: the leading multiplier 99.8 is real, positive, and simple, as required.

7.4 **Limit of this reduction.** A map with a simple, positive, dominant eigenvalue always has some invariant cone. So 7.1 has content only if 𝒦 is defined from the background, without the spectrum. This definition is the failing step. Section 4.4 excludes three candidates.
- 7.4.1 Next candidate: impose the interlacing property 4.2.3 over a full period at the center, not a sign on one slice. I did not test it.

7.5 **Relevance of the class.** REVIEW_SMOOTH_NAKED.md reports that all sampled cone data with the half-period sign symmetry (period up to twice the echo period) have a naked smooth exterior. So multiplier −1 for the shift is available in the class that matters for nakedness.

## 8. Cheapest counter-scenario

8.1 A periodic, alternating, smooth interior with no real multiplier above 1 except translation.
8.2 Nothing in Sections 2 to 4 excludes it. The singular curves are removable, the pairing permits it, and Section 5 shows it in another equation.
8.3 Section 6 suggests that it cannot have a very short period.
8.4 I know one periodic smooth interior only. So I have no numerical test of the claim beyond that one case.

## 9. First failing step of each direction

| direction | failing step |
|---|---|
| (a) singular curves | they are removable and spacelike, so they give no count |
| (b) symplectic | the sign at λ = 1 is not fixed, and it gives parity only; the interior map has flux through the cone |
| (c) alternation | φ_u is zero in the gauge-invariant equation; the quadratic form is indefinite on every background |
| (d) short period | averaging near the center |
| (e) counter-scenario | no second periodic smooth interior is known |

## 10. Not checked

- 10.1 No second reader. Read first: 2.3.3, 5.3.2 to 5.3.4, and 7.2.
- 10.2 The essential spectral radius in 7.2, and the function space modulo translation.
- 10.3 The cause of the large residuals in 3.3.4. Statement 3.3.3 is not proved.
- 10.4 Left eigenvectors of translation and shift near the cone: the fits against log(1 − r/r_C) were not conclusive, and I use nothing from them.
- 10.5 Nonradial perturbations in Section 5, and all nonlinear statements.
- 10.6 The complex pair near abs(w) = 1.9 is taken as a grid artifact from the earlier files. I did not test it.
- 10.7 Null curves and double zeros of φ_u.
- 10.8 No literature search. The Lamé facts and the Krein–Rutman–Nussbaum theorem are cited from memory. 1.1 and 1.3 may be known.
- 10.9 A regular first-order system in V and a second invariant. The Bondi pair (δφ, δm) is regular, but it contains the time translation.

## 11. Files (`floquet_count/`, run with `../.venv/bin/python`)

sym_regular.py (2.1, 3.1), common.py (shared), sympl.py (2.4, 3.2, 3.3), sign_test.py and mode_sign.py (4.2, 4.4), cone_lp.py (4.4), model.py (5.4), small_checks.py (4.2.2, 5.5, 6). Logs have the same names.
