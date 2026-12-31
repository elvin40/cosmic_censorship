# Search for an explicit invariant cone of the half-echo map (2026-12-28)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `cone_search/`.
Labels: PROVED (argument here, one author), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED.

## 1. Results

Notation: T = −log(u* − u), H = 1.7227 (half echo), x = r/r_C, r_C = radius of the past cone. P = half-echo map with φ → −φ and rescaling. h = ∂_r(rφ), f = δh at fixed (u, r). φ_u is taken at fixed r. V = δm at fixed (r, φ).

| no. | statement | label |
|---|---|---|
| 1.1 | An explicit quadratic cone is mapped into its interior by P, modulo time translation, in both data families. It is built from the background and three fixed constants (Section 4). It needs a slice close to an extremum of the central field. | NUMERICAL ONLY |
| 1.2 | This cone alone gives a real, simple, dominant multiplier. Its size is at least 43 (rate ≥ 2.18) at the extremum of the central field, and at least 54 (rate ≥ 2.32) at the best phase. The measured value is 99.8 (rate 2.67). | PROVED UNDER ASSUMPTIONS (1.1) |
| 1.3 | On an alternating background, no cone of one-sided sign conditions is invariant if its highest-order condition has a coefficient that is not zero near the past cone (Section 3). This includes {V ≥ 0}, {V_r ≥ 0}, and {δh_r ≥ 0, δh_rr ≥ 0}. | PROVED |
| 1.4 | 19 linear cones from the structure of the equations and 2 cones on characteristic data fail for P and for P². For all of them no power of P can map the cone into itself. | REFUTED, numerically |
| 1.5 | P, or P in any changed variable, is totally positive. | REFUTED (from the multiplier −1) |
| 1.6 | On a smooth self-similar interior with φ_u ≠ 0, the natural energy form E is nonincreasing. If E has a negative direction, a perturbation with rate λ > 1 exists. If E has one negative direction, {E ≤ 0} gives an invariant cone (Section 5). | PROVED (invariance); see 5.3 for the assumption on the rate |
| 1.7 | On the threshold solution the same form E gives an invariant cone. | REFUTED, numerically |
| 1.8 | The invariance in 1.1 follows from the equations. | OPEN. The exact missing inequality is (4.3). |

1.9 What 1.1 does not do. The invariance is a computed property of P. I did not derive it from a sign in the equations. A map with one dominant multiplier has some invariant cone, so the content of 1.1 is only this: the axis and the functional are simple background quantities, and the margin is large.

## 2. Map and variables

2.1 **Construction.** P comes from `hmap` in `delay_direction/spectrum.py` (exact linearization, sign −1). Data are values of δh at Chebyshev nodes on [0, r_C]. Resolutions: 48, 64, 96, and 128 nodes.

2.2 **Quotient by time translation.** Two equivalent forms are used.
- 2.2.1 Gauge: f = δh − c ∂_u h, with c chosen so that δφ(r_C) = 0. It needs φ_u(r_C) ≠ 0.
- 2.2.2 Invariant variable: w = φ_u ∂_rδφ − (∂_rφ_u) δφ. It is zero exactly for time translations.

2.3 **Identity [PROVED].** (gV)_r = r² w. So gV(r) = ∫₀^r s² [φ_u, δφ] ds, with [a, b] = a b_r − a_r b.
- 2.3.1 Proof: δm_r = r²Nφ_rδφ_r − rφ_r²δm and V = δm − r²Aδφ give (gV)_r = r²φ_uδφ_r − (r²gA)_rδφ. The wave equation (r²ḡφ_r)_r = 2r(rφ_u)_r gives (r²gA)_r = r²φ_ur. ∎
- 2.3.2 So V is the symplectic product of the perturbation with the time translation.

2.4 **Multipliers** (`spec.log`): 99.2 to 100.05, 5.55 to 5.65, −1.000, and about 1. After the quotient, 5.6 is absent and the others stay. The pair with modulus about 1.9 changes with the resolution, as reported before.
- 2.4.1 The pair does not affect Section 4. There the data are polynomials of degree below n (16 to 64), and their images are not projected.

2.5 **The left leading vector changes sign.** Its density in w has 2 to 4 sign changes at each phase that I tested with φ_u ≠ 0 on the slice. w and V of the growing mode have one sign at many phases, V at all phases.

## 3. Why one-sided sign conditions fail

3.1 **Theorem [PROVED].** Let the background be smooth up to the past cone and let φ → −φ after H. Let the slice have φ_u(r_C) ≠ 0. Then {w ≥ 0} and {V ≥ 0} are not invariant under P.

3.2 Proof.
- 3.2.1 Let D = ∂_u − (ḡ/2)∂_r and Φ = rδφ. From Dδh = q(δh − δφ) + ½δḡ h′ + (δg − δḡ)(h − φ)/(2r), with q = ḡ′/2, and ∂_rDΦ = Dδh − qδh, all terms of ∂_rDΦ are multiplied by smooth functions or integrated from the center. So abs(DΦ) ≤ C‖Φ‖_{L¹} in a region r ≥ r₁ > 0.
- 3.2.2 Take data with support in a short interval of length ε next to r_C. The solution is zero inside the inner ray of this interval. All rays used stay at r ≥ r₁ for a half echo.
- 3.2.3 Choose V = b with b ≥ 0, max b = 1. gV = rφ_uΦ + (integral from the center of Φ). So Φ = gb/(rφ_u) + O(ε). After a half echo Φ is Φ on the same ray plus O(ε).
- 3.2.4 So the image of V on the ray is b times rφ_u/g (end) over rφ_u/g (start), plus O(ε). Close to the past cone φ_u has the opposite sign at the end. The image is negative for small ε. V is quadratic in the pair (background, perturbation), so the two reflections in P cancel in V. ∎
- 3.2.5 For w the same argument uses δh. It is carried by the positive factor exp∫q du plus terms bounded in L¹, and w = φ_uδh/r + (integral terms).

3.3 **Extension [PROVED].** Let a cone be given by finitely many conditions F_i f ≥ 0. Let one condition have the highest order, with a principal coefficient that is continuous and not zero near r_C, and let the other conditions be strict at some interior point f₀ of the cone. Add to f₀ a narrow bump of fixed large height in the highest-order condition. The other conditions change by O(ε). The image violates the highest-order condition. ∎
- 3.3.1 For a condition on ∂_r^k δh, the principal part is carried by the positive factor exp∫(q − kq)du. The sign argument is the same.
- 3.3.2 Consequence: an invariant cone must bound the highest-order quantity from **both** sides near the past cone. Cones of the form abs(f − axis) ≤ (functional) do this. Quadratic cones do this.
- 3.3.3 The theorem does not exclude P². For P² the exclusion is numerical (Section 3.5).

3.4 **Check** (`obstruction.log`, 96 and 128 nodes). A bump V ≥ 0 of height 1 at x = 0.93, width 0.02 to 0.08, has the image −6.1 to −7.0 at x = 0.81. The largest positive value of the image is 0.001. The estimate from 3.2.4 is about −6.

3.5 **Linear cones: violation measures** (`linear_cones.py`).
- 3.5.1 Test: write each row of F P as Σ M_ij F_j with M ≥ 0. r₁ is the largest relative residual over the rows, r₂ is the same for P². r_∞ is the residual for the left leading vector. If r_∞ > 0, no power of P can map the cone into itself. Zero means invariant.
- 3.5.2 Table: family 1, T = 4.86, polynomials of degree below 20. "Mode" says if the growing mode is in the cone. The last column is the smallest r_∞ over 5 phases of family 1 and one phase of family 2.

| cone | r₁ | r₂ | r_∞ | mode | min r_∞ |
|---|---|---|---|---|---|
| V ≥ 0 | 0.379 | 0.377 | 0.376 | yes | 0.376 |
| V_r ≥ 0 (outgoing null derivative of gV) | 0.983 | 0.220 | 0.220 | yes | 0.220 |
| V ≥ 0, ingoing null derivative ≥ 0 | 0.995 | 0.991 | 0.349 | no | 0.040 |
| V ≥ 0, ingoing null derivative ≤ 0 | 0.972 | 0.958 | 0.376 | no | 0.376 |
| V_r ≥ 0, ingoing null derivative ≥ 0 | 0.984 | 0.987 | 0.202 | no | 0.019 |
| V_r ≥ 0, ingoing null derivative ≤ 0 | 0.983 | 0.950 | 0.220 | no | 0.220 |
| V ≥ 0, V/r nondecreasing | 0.788 | 0.785 | 0.097 | no | 0.097 |
| V ≥ 0, V/r² nondecreasing | 0.501 | 0.327 | 0.071 | no | 0.038 |
| V ≥ 0, V/r³ nondecreasing | 0.326 | 0.142 | 0.046 | no | 0.008 |
| V ≥ 0, V/r³ nonincreasing | 0.978 | 0.936 | 0.360 | no | 0.360 |
| ψ ≥ 0, ψ_r ≥ 0 (ψ of 5.1; regular slices only) | 0.655 | 0.104 | 0.102 | yes | 0.102 |
| w ≥ 0, w/φ_u² nondecreasing (regular slices only) | 0.931 | 0.549 | 0.058 | no | 0.058 |
| center line: w(0) ≥ 0 over a half period | 0.410 | 0.192 | 0.183 | yes | 0.183 |
| past cone: V ≥ 0 over a half period | 0.073 | 0.074 | 0.074 | yes | 0.074 |
| δm ≥ 0, ∂_rδm ≥ 0 | 0.942 | 0.942 | 0.121 | no | 0.020 |
| δμ ≥ 0 | 0.813 | 0.420 | 0.382 | yes | 0.286 |
| (1−μ)δ(θ²) ≥ 0 | 0.974 | 0.972 | 0.228 | no | 0.036 |
| (1−μ)-weighted δ(θ² + ζ²) ≥ 0 | 0.988 | 0.986 | 0.948 | no | 0.523 |
| δ(ζ²) ≥ 0 | 1.000 | 1.000 | 0.948 | no | 0.393 |
| δh_r ≥ 0 | 0.729 | 0.727 | 0.069 | no | 0.024 |
| δh_r ≥ 0, δh_rr ≥ 0 (convex class of ORDERING.md) | 0.503 | 0.227 | 0.028 | no | 0.006 |

- 3.5.3 The best one-sided cone uses V along the past cone. With 24, 72, and 216 samples in time, r₁ is 0.073, 0.064, and 0.062. So it seems to converge to a positive value. This cone does not work.
- 3.5.4 The center-line cone is the candidate 7.4.1 of FLOQUET_COUNT.md. With 216 samples r₁ = 0.81. It is refuted.
- 3.5.5 Positive control: on homogeneous collapse (k² = 1/3) the same test gives r₁ = 1.5e−11 for {δh_r ≥ 0, δh_rr ≥ 0}, and 5e−9 for {δh_r ≥ 0}. So the test finds invariant cones when they exist. The first one agrees with Theorem B of ORDERING.md. At k² = 0.57613 both fail (0.49 and 0.61).
- 3.5.6 With degree below 30 the values change by at most 0.12 for r₁ and by at most 0.03 for r_∞.

3.6 **The equation for ψ** explains the failure. With √ρ = g/(r abs(φ_u)) and ψ = √ρ V:
 (3.1) Dψ_r − (ḡ′/2)ψ_r = Fψ, F = (D∂_r√ρ − (ḡ′/2)∂_r√ρ)/√ρ − gU/2.
- 3.6.1 The equation holds to 1e−5 in the interior (64 nodes).
- 3.6.2 F ~ −1/r² at the center (bad sign for positivity). F > 0 for x > 0.15 to 0.25, with x²F between 2 and 6 at T = 4.86.
- 3.6.3 F → +∞ like a double pole at the curves φ_u = 0. A local signal changes sign when it crosses such a curve (exponent 3 of FLOQUET_COUNT.md 1.2). Every ray near the past cone crosses one curve in each half echo.

3.7 **Total positivity and sign changes.**
- 3.7.1 A totally positive matrix has real nonnegative eigenvalues (Gantmacher–Krein). P has the exact multiplier −1. A change of variables does not change it. So P is not totally positive in any variable. −P is excluded by −99.8. Complex pairs are also present.
- 3.7.2 Number of sign changes of V, 400 random data of degree 12: the mean falls from 2.49 to 0.14 at T = 4.86, with no increase. At T = 4.3 it increases in 8 of 400 cases.
- 3.7.3 A positive bump at x = 0.6 (no sign change) has an image with both signs (−6.5 and +13.8). So P does not diminish the number of sign changes. The fall in 3.7.2 comes from the dominant mode.

## 4. Best candidate

4.1 **Statement.** Take the slice where the central field has an extremum (∂_uφ = 0 at r = 0; family 1: T = 4.755, family 2: T = 4.245). Put
- x₀ = h, the amplitude perturbation δφ = φ, in the gauge δφ(r_C) = 0;
- ℓ(f) = V_f(0.45 r_C)/V_{x₀}(0.45 r_C), so ℓ(x₀) = 1;
- ‖f‖² = ∫₀¹ f² dx, and γ = 1.5.

 (4.1) K = { f : ℓ(f) ≥ 0 and ‖f‖² ≤ γ ‖x₀‖² ℓ(f)² }.

In words: K contains perturbations whose L² size is controlled by V at 0.45 r_C, with the size ratio of an amplitude change of the background as the reference.
- 4.1.1 The slice, x₀, and V come from the background only. The constants 0.45 and 1.5 and the choice of phase were found by a search. They are not derived.
- 4.1.2 K is closed, convex, and has an interior. It contains no line. ℓ is bounded in L² where φ_u(r_C) ≠ 0.

4.2 **Criterion.** With Q(f) = ℓ(f)² − ‖f‖²/(γ‖x₀‖²), P maps K∖{0} into the interior of ±K if, for some t > 0,
 (4.2) Q(Pf) − t Q(f) > 0 for all f ≠ 0.
The sign is + because K is connected and ℓ(Px₀) = 94 > 0.
- 4.2.1 Then Q(P^j f) ≥ t^j Q(f), so the growth factor is at least √t. Use the largest t that is allowed.
- 4.2.2 With a uniform margin, (4.2) also separates one direction from the rest. So no bound on the essential spectral radius is needed. The assumption in FLOQUET_COUNT.md 7.2 is not needed here.
- 4.2.3 The multiplier −1 of the field shift is also not needed.

4.3 **Evidence** (`best.log`, `sdp.log`). Margin = smallest eigenvalue of (4.2), divided by t‖Q‖. Positive means invariant and strict.

| case | γ | margin | allowed t | growth ≥ | rate ≥ |
|---|---|---|---|---|---|
| family 1, T = 4.755, degree < 32 | 1.5 | +0.359 | 322 to 2127 | 46 | 2.22 |
| same, degree < 48, 96 nodes | 1.5 | +0.330 | 322 to 1818 | 43 | 2.18 |
| family 2, T = 4.245 | 1.5 | +0.360 | 322 to 2127 | 46 | 2.22 |
| family 1, one half echo later | 1.8 | +0.367 | 201 to 2914 | 54 | 2.32 |
| family 1, T = 4.86, degree < 16, 32, 48, 64 | 1.24 | +0.388, 0.339, 0.323, 0.312 | 377 to 2914 | 54 | 2.32 |
| family 2, T = 4.36, degree < 24, 48 | 1.16 | +0.337, 0.306 | 377 to 2914 | 54 | 2.32 |

- 4.3.1 Inertia of Q modulo translation: one positive eigenvalue, all others negative.
- 4.3.2 Sampling: 84,689 random data in K at T = 4.86 (γ = 1.24). No image is outside K. The smallest ℓ(Pf)/ℓ(f) is 69.7.
- 4.3.3 The field shift is outside ±K (Q = −5.6), as it must be.
- 4.3.4 High-frequency data satisfy (4.2) without computation. The local factor of P in L² is at most 5.0, so its square 25 is below t = 322. The slow fall of the margin with the degree is compatible with convergence near 0.3. I did not prove convergence.
- 4.3.5 A pointwise version also works: abs(f(x) − ℓ(f)x₀(x)) ≤ 0.67 max abs(x₀) ℓ(f)/(1 + (x/0.7)²), at T = 4.86 and 4.36. Margin +0.087, +0.068 (64, 96 nodes) and +0.107, +0.096. Growth ≥ 29 (`amp.log`).

4.4 **Dependence on the phase.**

| | family 1 | family 2 |
|---|---|---|
| extremum of the central field | 4.755 | 4.245 |
| window with positive margin, point 0.45, γ fitted | 4.60 to 4.95 | 4.10 to 4.45 |
| other tested phases | fails from 4.0 to 4.55 and 5.05 to 5.7, margin to −0.7 | tested 4.0 to 4.65 only; fails outside the window, margin to −0.8 |

- 4.4.1 If the point is moved to r_C, the window reaches 5.00. For points 0.40 to 1.0 r_C the cone works at T = 4.86. For 0.30 it fails (−0.83).
- 4.4.2 One phase is enough for the lemma, because the maps at different phases are similar to each other. At other phases the invariant cone is the image of K under the flow. I have no short formula for it.
- 4.4.3 The amplitude direction has most of its growing component at this phase: excitation 0.98 at T = 4.60, 0.59 at 4.90, 0.18 at 5.20 (per unit maximum norm).

4.5 **Controls.**
- 4.5.1 Homogeneous collapse (sign +1, multipliers 1, 0.10, ...): the same formula with h replaced by h + const, 7 constants and 6 points, gives no invariant cone. A cone with allowed t > 1 cannot exist there, because it would force a multiplier above 1.
- 4.5.2 k² = 0.57613 (multipliers 6.25, 1, 0.41): the formula also fails, although growth exists. So the amplitude axis is not a universal choice. The energy cone of Section 5 works there.

4.6 **Semidefinite search** (`sdp.py`, Clarabel, −1 ≤ Q ≤ 1, degree < 16, t = 1000).

| phase | margin, any Q | margin, Q = ∫(−a f² + b (V/r³)²), a ≥ 0 | margin, Q = ∫(−a w² + b (V/r³)²) |
|---|---|---|---|
| 4.00 | 0.54 | 0.044 | 0.001 |
| 4.30 | 0.68 | 0.007 | 0.026 |
| 4.60 | 0.90 | 0.33 | 0.10 |
| 4.86 | 0.84 | 0.67 | 0.40 |
| 5.05 | 0.68 | 0.56 | 0.12 |
| 5.20 | 0.37 | 0.33 | 0.0004 |
| 5.60 | 0.49 | 0.11 | 0.0002 |
| family 2, 4.36 | 0.83 | 0.66 | 0.38 |

- 4.6.1 The best forms have one positive eigenvalue and 14 negative ones. One entry of the third form (5.60) has inertia (2, 13) at tolerance 1e−6 and is not significant.
- 4.6.2 So a local form in V and w, with coefficient functions a(x) and b(x), exists at the tested phases. Close to T = 4.86, b is largest at the past cone. At the other phases b oscillates, and I see no simple formula.
- 4.6.3 That some Q exists has no content by itself: it follows from the gap between 99.8 and the rest. The content is the size of the margin for simple forms.

4.7 **What a proof needs.** The exact missing inequality is (4.2) with fixed numbers: for t = 900, γ = 1.24, T = 4.86 (or t = 700, γ = 1.5 at the extremum),
 (4.3) ℓ(Pf)² − ‖Pf‖²/(γ‖x₀‖²) − t[ℓ(f)² − ‖f‖²/(γ‖x₀‖²)] ≥ m ‖f‖²/‖x₀‖², m > 0, for all f in L² modulo translation.
- 4.7.1 I checked it numerically for polynomials of degree below 64.
- 4.7.2 ‖P‖ in L² is 138. An error of P of about 1.0 in operator norm (0.8 %) does not destroy (4.3), to first order.
- 4.7.3 So a computer-assisted proof needs two items: a verified enclosure of the periodic background, and an enclosure of the linear evolution over one half echo with an operator error below 1.0. This is a finite task. It is not a derivation from a sign in the equations.
- 4.7.4 The four-number version (blocks of P along x₀ and on ℓ = 0) is not sufficient: a = 94, c = 47, B = 51, D = 28 at T = 4.755. The ball about x₀ fails for every radius. The coupling in (4.2) is necessary.

## 5. A sub-case with a derivation from the equations

5.1 **Energy form.** Let ξ be the vector ∂_T at fixed x. In units r_C = 1, with κ = ḡ(1)/2 and α(x) = (ḡ − xḡ(1))/2 ≥ 0, α(1) = 0:
 (5.1) E[ψ] = ∫₀¹ (α ψ_x² − F ψ²) dx.

5.2 **Theorem [PROVED].** On a smooth self-similar interior with φ_u ≠ 0 up to the past cone, every smooth perturbation satisfies
 (5.2) dE/dT = −κ (ψ_T at x = 1)² ≤ 0 (ψ in fixed units, not rescaled).
- 5.2.1 Proof: ∂_u = (κ/r_C)(∂_T + x∂_x), so (3.1) becomes κψ_xT = (αψ_x)_x + Fψ. Here ḡ and r_C²F depend on x only. Multiply by ψ_T and integrate. α(1) = 0, and ψ = O(r²) at the center. ∎
- 5.2.2 Check: at k² = 1/3, 0.57613, and 0.69688 both sides agree to 8 or more digits (`energy_trial.log`).

5.3 **Consequences.**
- 5.3.1 {E ≤ 0} is preserved. If E has exactly one negative direction, one half of {E ≤ 0} is a closed convex invariant cone. The two halves meet only at 0, and E(T) ≤ E(0) < 0 keeps a solution in its half.
- 5.3.2 If E[ψ] < 0 for one trial perturbation, ψ in fixed units does not tend to 0. So its size relative to the background grows at least like e^T. If the smooth spectrum is discrete at rates ≥ 1, then a mode with λ > 1 exists: at λ = 1, ψ_T = 0 gives E = 0. PROVED UNDER ASSUMPTIONS (discreteness).
- 5.3.3 Number of negative directions, computed: 0 at k² = 1/3, 1 at 0.57613, 1 at 0.69688. The numbers of rates above 1 in REVIEW_COUNTING.md are 0, 1, and 1.
- 5.3.4 At k² = 0.69688 the amplitude perturbation itself has E < 0. At 0.57613 it has E > 0 for every constant tested.
- 5.3.5 So homogeneous collapse has no such cone, and the next smooth interiors have one. This is the behavior that was asked for. For these interiors the growth itself was already known from COUNTING.md.

5.4 **Threshold solution.** The same form fails.
- 5.4.1 For a periodic background the time dependence of the coefficients adds a term:
 (5.3) dE/dT = −κ ψ_T(1)² + ∫(α_T ψ_x² − (r_C²F)_T ψ²) dx (κ in the units of 5.1, constant κ assumed) [FORMAL].
 The sign of the last integral is not fixed. This is the first failing step.
- 5.4.2 F has a double pole at φ_u = 0. So E is finite only at phases with no zero of φ_u on the slice (family 1: about 4.8 to 5.35, that is about one third of the half echo).
- 5.4.3 Inertia at these phases: 2 to 6 negative directions modulo translation. The count increases when the next zero of φ_u enters at the cone. Only one multiplier is above e^H = 5.6. So the count of 5.3.3 does not extend.
- 5.4.4 After the quotient by the field shift (E(shift) < 0), exactly one negative direction remains at T = 4.86, 4.95, 5.05, and 4.36 of family 2. At T = 4.80 there are 2.
- 5.4.5 The half-echo map does not preserve this cone. The best margins are −0.20, −0.13, −0.09, and −0.19. Without the quotient the best margin is −0.23.
- 5.4.6 The growing mode and the amplitude perturbation both have E < 0 on the threshold solution. So the form gives the correct direction, but not an invariant set.

## 6. Role of the alternation

6.1 The alternation excludes one-sided cones (Section 3). This is an essential effect, and it is negative. On homogeneous collapse, where φ does not alternate, a one-sided cone is invariant (3.5.5).
6.2 The cone (4.1) uses the alternation only for consistency: x₀ = h changes sign after H, and P contains the same change of sign. The growth bound comes from t, not from the multiplier −1.
6.3 So the argument "no positive leading vector can have multiplier −1, therefore growth" is correct, but it is not needed for (4.1).

## 7. Not checked

- 7.1 No second reader. Read first: 3.2, 3.3, 4.2, and 5.2.
- 7.2 The background, u*, and P are floating point. No interval bounds.
- 7.3 The limit of the margin for infinite degree. I have degrees 16 to 64.
- 7.4 The two families give the same threshold solution. So they test the code and the background, not a second solution.
- 7.5 The nonzero limits of the smallest residuals in 3.5.2 (0.006 to 0.04). The conditions are sampled at 51 radii. The proof in 3.3 covers them for P, not for P². In 3.3 the interior point f₀ is assumed, not constructed for each cone.
- 7.6 The search over constants in 4.1 used the same background as the test. A different alternating smooth interior is not known.
- 7.7 The variables δh and the L² norm depend on the Bondi gauge and on the choice δφ(r_C) = 0. I did not look for an invariant form of (4.1).
- 7.8 The complex pair near 1.9 is treated as unresolved. The cone (4.1) does not depend on it, because 1.9² is far below t.
- 7.9 No literature search. The Gantmacher–Krein and Krein–Rutman facts and the S-lemma are used from memory.
- 7.10 Near the endpoint x = 1, F has a differentiation error (0.05 % at T = 4.86, 2 % at T = 5.20 with 64 nodes). The counts in 5.4.3 at T ≥ 5.2 are less certain.

## 8. Files (`cone_search/`, run with `../.venv/bin/python`)

base.py (w, quotient), spec.py (2.4, 2.5), linear_cones.py (3.5), obstruction.py (3.4, 3.5.3 to 3.5.5, 3.7, 4.3.4), energy.py and res.py (3.6, 5.4.3), quadratic.py (5.3.3, 5.4.5, first scan of quadratic forms), energy_trial.py (5.2.2, 5.3.4, 5.4.6), energy_shift.py (5.4.4), best.py (4.3, 4.4, 4.5), sdp.py (4.6, 4.3.2, 4.7.2), twosided.py, amp.py, scan1.py, scan2.py (4.3.5 and the first scans). Logs have the same names; `quad.log` and `quad_thr.log` belong to quadratic.py.
