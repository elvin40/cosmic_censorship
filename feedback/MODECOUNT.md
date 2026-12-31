# The number of growing spherical modes of the echoing solutions (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, D = 4. One author, no second reader. Code: `modecount/`.
Labels: PROVED, FORMAL (derivation with unproved steps), NUMERICAL (double precision, no enclosure), FAILS.

**Notation.** As in LADDER.md. P = 2H = period, L = 2+√3, k₀ = 1/√3, C = past light cone, rates per unit of t = −log r_C. Plateau: μ = 1/2, φ = T, ds² = r²[2(−dT²+dρ²) + dΩ²], r = e^ρ. U = T−ρ, V = T+ρ, C = {V = 0}, inside is V < 0.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | At leading order the frequency change at the transitions disappears. The two plateaus fit together into one flat (U,V) plane. One half period is a Lorentz boost of that plane. | FORMAL (Section 3) |
| 1.2 | **Quantization condition: J_ν(Z) = 0, rate λ = 1 + ν log(2+√3)/H.** J_ν is the Bessel function. Z = √(3U·abs(V)) is measured on the curve of the core. | FORMAL |
| 1.3 | On the computed solutions Z is almost constant along the core: relative spread 6, 4, 3, 3 % for n = 2, 3, 4, 5. I have no derivation of this. | NUMERICAL |
| 1.4 | With Z read from the background and no fitted number, the condition gives the rates of n = 2, 3, 4 with mean errors 0.34, 0.20, 0.14. All rates are predicted too low. The error times H is about constant (1.30, 1.15, 1.08), as expected for a neglected phase of order one. | NUMERICAL |
| 1.5 | The condition gives exactly 4, 6, 8 positive rates for n = 2, 3, 4. One of them is identified with the time shift, which is not physical. This leaves **3, 5, 7 = 2n−1**. | NUMERICAL + FORMAL |
| 1.6 | All zeros ν of J_ν(Z) are real and simple for Z > 0. This explains why all measured growing modes are real. | PROVED for the condition 1.2 only |
| 1.7 | The number of zeros above rate 0 rises by 2.02 and 2.02 from n = 2 to 4. An argument why the step is 2 is in Section 6. | NUMERICAL; FORMAL |
| 1.8 | "Two zeros per solution" gives the period step 3.75, 3.70, 3.69 (from the data of n = 2, 3, 4). Measured: 3.629, 3.687, 3.72 (candidate). | FORMAL, compared |
| 1.9 | Solution 5: ten positive zeros, so nine growing modes. The tenth is at 0.03, too close to 0 to be decisive. | NUMERICAL, candidate background |
| 1.10 | A correction for the phase of the transitions was derived in closed form. My use of it did not give a solvable condition. | FAILS (Section 7) |

**Plain meaning.** A growing mode is a standing wave between the core and the past light cone. Each longer plateau makes room for two more waves. The count 2n−1 now has a mechanism that also gives the rates approximately. It is not a proof. The size Z of the region is read from the numerical background and is not derived.

## 2. Prior work

Repository nmoinvaz/choptuik-large-d, commit 6fd60f0 (2026-12-29), written by AI agents, not refereed. I cloned it, searched it, and deleted the clone. **It must be credited for the count 2n−1.**
- 2.1 It counts 2n−1 modes at D = ∞ for n = 1 to 11 (certified there for n = 1, 2), and for n = 2 to 5 at finite D (9 modes for n = 5, for example at D = 35.5 to 49.8 and 104.6 to 2174). README, F1217, F1244, F1277.
- 2.2 At D = 4 it lists the same five rates of solution 3, as a lower bound (F1176).
- 2.3 **Closest result** (`notes/MODE_TONES.md`, F1265): at D = ∞ the rates are eigenvalues of the background averaged over the echo. No fitted number; errors 0.07 to 0.15, and 0.005 to 0.064 with a second-order term. The note says that no quantization condition was derived and that the reason for n−1 pairs is a conjecture. `MODE_TONES_FINITE_D.md`: the method does not reproduce the real pairs at low D.
- 2.4 Its README states about the count: "Why, and whether it goes on, is not known."
- 2.5 It has the plateau state and the exponents (LADDER.md 3.4). I found there no boost construction, no condition J_ν(Z) = 0, and no constant U·V along the core. I searched for Bessel, hyperbola, Sturm, and Maslov.
- 2.6 At D = ∞ the modes are complex pairs. At n = 2 to 5 the lowest pair becomes real as D falls (D = 19.2, 25.7, 32.3, 39.0). So the present condition, which has only real rates, can describe low D only.
- 2.7 Web: three queries. They returned no published source for 2n−1 or for an explanation. Bizoń–Chmaj–Schmidt (gr-qc/0608102) have a second echoing solution with two growing modes in another model. This search is short. No novelty is claimed.

## 3. Formulation without frequency coupling

- 3.1 On a plateau the gauge-invariant perturbation δμ = Y/r obeys **Y_UV = (3/4) Y** (this is (4.6) of LADDER.md). Elementary waves: e^{pV+qU}, pq = 3/4.
- 3.2 At a transition, (4.8) in null coordinates x = q+ξ, w = q−ξ and with Z̃ = e^{−ξ}cosh(2q/√3)^{1/2}D reads
 (3.1) 4Z̃_xw = (2 + ⅓ sech²(2q/√3)) Z̃. [PROVED from (4.8)]
 Both adjacent plateaus have the same constant 2. So the transition is only a localized bump of size 1/3, plus a change of coordinates.
- 3.3 On the two sides V = (1∓k₀)w and U = (1±k₀)x. So the change is V → LV, U → U/L, and dU dV is preserved. All plateaus are pieces of one flat plane with one wave equation.
- 3.4 **Why the first attempt failed.** It used the frequency p, which changes to p/L. The boost maps p to p/L and also moves the plane. The correct quantum number is the boost weight ν: Y(LU, V/L) = L^ν Y(U,V). It is conserved. [PROVED on the flat plane without the bumps]
- 3.5 The echo symmetry is the boost about the point V = 0, U = U*. If U_a, U_b = U_a + 2H are the places where two fronts meet C, then U_a − U* = 2H/(L−1). Below, U is measured from U*.
- 3.6 Since r falls by e^{−H} in one half period, **λ = 1 + ν log L/H**. [FORMAL: it neglects the factor of 7]

## 4. The quantization condition

- 4.1 The solutions of weight ν that are smooth on C are Y = (U/abs(V))^{ν/2} J_ν(√(3U·abs(V))). The general solution adds the weights ν + 2πij/log L.
- 4.2 The regular core reflects the wave. In self-similar cores with constant drift k = 1.5 to 4, I computed the node of δμ for rates λ = 1 and 2: log X_eff = −0.02 to 0.20, with X = 2r/abs(u) (`core2.py`). I use one value, 0.12, for all solutions. A change by ±0.12 changes the predicted rates by about ±0.05 (up to 0.1 for n = 2).
- 4.3 If U·abs(V) is constant on the core curve, then the condition is **J_ν(Z) = 0** with no approximation in the boundary shape. For the true curve I solved Y = 0 with three weights (`predict.py x 0`). The rates differ from the Bessel zeros by 0.1 or less.
- 4.4 **For large H.** Put Z = cH. The rates λ_j = 1 + cos θ_j·c·log L satisfy
 (4.1) cH(sin θ − θ cos θ) = π(j − 1/4).
 So the growing rates fill the interval from 0 to 1 + c·log L, with spacing of order 1/H. For c = 1.97 to 2.07 the upper end is 3.6 to 3.7. **The largest rate stays bounded if c stays bounded.** [FORMAL]
- 4.5 **Reality [PROVED].** Put v_j = J_{ν+j}(Z). The Bessel recurrence gives j v_j − (Z/2)(v_{j+1}+v_{j−1}) = −ν v_j for j ≥ 1. If J_ν(Z) = 0, then −ν is an eigenvalue of a self-adjoint Jacobi matrix with discrete simple spectrum. The converse holds because J_{ν+j} is the only square-summable solution. So all ν are real and simple. Check: `jacobi.py`.
- 4.6 The growth needs the reaction of the metric. A test field has Y_UV = −(1/4)Y and gives I_ν in place of J_ν. Then there is no growing mode in this approximation.

## 5. Predicted against measured rates

Input: the core curve and H from the computed background. No rate is used. "Predicted" = zeros of J_ν(Z), Z = time mean on the core curve.

| n | H | Z | predicted | measured |
|---|---|---|---|---|
| 2 | 3.848 | 7.74 | 2.41, 1.52, 0.81; 0.19 | 2.877, 1.761, 1.113; time shift 0.339 |
| 3 | 5.662 | 11.67 | 2.75, 2.04, 1.47, 0.98, 0.54; 0.14 | 3.093, 2.191, 1.679, 1.128, 0.713; time shift 0.232 |
| 4 | 7.506 | 15.57 | 2.93, 2.34, 1.86, 1.45, 1.07, 0.73, 0.41; 0.11 | 3.213, 2.442, 2.014, 1.558, 1.204, 0.828, 0.528; time shift 0.175 |
| 5 (candidate) | 9.366 | 18.43 | 2.91, 2.41, 2.00, 1.65, 1.33, 1.03, 0.76, 0.50, 0.26; 0.03 | 3.148, 2.471, 2.121, 1.722, 1.432, 1.10, 0.85, 0.55, (0.42 to 0.44) |

- 5.1 Mean error times H: 1.30, 1.15, 1.08, 0.95. A constant phase explains this. Its value is not derived.
- 5.2 Diagnostic with **one fitted number** Z per solution (9.12, 12.89, 16.76, 19.44): root mean square errors 0.069, 0.057, 0.048, 0.047. So one number reproduces 3, 5, 7, and 8 rates. The fitted Z exceeds the measured Z by 1.0 to 1.4 for every n.
- 5.3 The input is not independent of n: the background "knows" its own n. The test is that a curve of the background fixes a whole list of rates.

## 6. The count

- 6.1 Number of zeros with rate above λ = 0: N = (1/π)[√(Z²−s²) + s arccos(−s/Z)] + 1/4, with s = H/log L. With the measured Z (node 0.12): 4.35, 6.37, 8.39, 10.12 for n = 2 to 5. For nodes between 0.00 and 0.24 the integer part is 4, 6, 8, 10.
- 6.2 **Two of the eigenvalues must be the trivial ones.** The time derivative of the background has rate 0 (weight −s). The time shift has the rate 1−⟨a⟩, which tends to log L/H (weight −s+1), by Theorem B of LADDER.md. The derivative ∂_U raises the Bessel order by one, which agrees. On the plateau both are solutions of the wave equation, made from the deviation of the background from the plateau. [FORMAL]
- 6.3 The time shift is identified with the last positive zero (0.19, 0.14, 0.11 against 0.339, 0.232, 0.175). So the physical count is 2n−1 for n = 2, 3, 4. This identification is by position only. The lower end is the weakest part, because (4.8) is singular at κ = 0 and κ = 2.
- 6.4 **Why the step is an integer [FORMAL].** Rate 0 is an exact eigenvalue of every echoing solution. So the phase at rate 0 is a multiple of π, up to a fixed constant, for every solution. The number of eigenvalues above it changes by an integer.
- 6.5 **Why the integer is 2 and not 1 [FORMAL].** A phase advance of π reverses the sign of the deviation that arrives at the next front. By Theorem A only one sign leads to the next transition. The other branch leaves the strip abs(θ) < 1. So the phase must advance by 2π. This is two half waves, hence two modes. The step does not assume a value of Z.
- 6.6 Consequence: ΔP = 4H/(N − 1/4) = 3.75, 3.70, 3.69 for n = 2, 3, 4. The measured steps are 3.629, 3.687, 3.72. This replaces the formula 2π/√3 of LADDER.md 1.7. It uses c = Z/H from the background, so it does not predict the step from first principles.
- 6.7 **FAILS:** a count of nodes along single outgoing cones. The number of sign changes of δμ increases roughly with the mode number but not in order (`nodes.py`). There is no oscillation theorem in this form.

## 7. The neglected phase

- 7.1 For δμ the exact transition multiplies a transmitted wave by −g, with
 g = (m−3/2)/(m+3/2) · Γ(1+m)Γ(m)/Γ(m+½)², m = (√3/2)[p(1−k₀) + q(1+k₀)]. [FORMAL: algebra by script `front.py`; the final simplification by hand]
- 7.2 g has zeros at q = 0.232 and q = 0.866, the values that belong to κ = 0 and κ = 2. Their ratio is L. For complex q the argument of −g changes by 2π between small and large q. So the phase is of order one. It changes the rates at relative order 1/H and not at leading order.
- 7.3 **FAILS:** with this factor (`predict.py x 1`) the boundary condition has no clear zeros. The transmitted waves alone are not complete: at κ = 0 and κ = 2 the perturbation has a part with D = 0. The reflected wave was also neglected. I did not solve this. It is the next step for accurate rates.

## 8. Statement and missing steps

**Conditional statement [FORMAL].** Assume for large n: (a) one transition per half period and H → ∞; (b) the core curve satisfies 3U·abs(V) = Z²(1+o(1)) with Z/H → c > 0; (c) the core reflects each wave with a bounded phase; (d) the transitions change phases by a bounded amount. Then the growing rates have the asymptotic density of (4.1), and they are bounded. If in addition consecutive solutions differ by one phase advance of 2π at rate 0, the count rises by 2. With the count 3 at n = 2, this gives 2n−1.

A proof needs:
- 8.1 a construction of the backgrounds, with a derivation of (b). I see no reason yet why U·V is constant;
- 8.2 the full matching at the transition, including κ = 0 and κ = 2;
- 8.3 control of complex rates. 4.5 covers only the leading condition;
- 8.4 for finite n, an enclosure of the background and a certified count of zeros of a determinant. This does not need the asymptotic theory and is the realistic route for n = 2 and 3.

**Is it certain that solution 5 has 9 modes? No.** The condition supports 9: its ninth zero is 0.26, and the usual shift of about +0.1 brings it near the unconverged value 0.42 to 0.44. The next zero is the candidate for the time shift. The background of n = 5 is not converged, and its step in N is 1.7 and not 2.0. The repository counts 9 at higher D. My estimate that 9 is correct: 90 %.

## 9. Non-spherical modes

- 9.1 For a test field with angular number ℓ on the plateau, Y_UV = −¼(1+2ℓ(ℓ+1))Y. This gives I_ν and no growing mode for any n. [FORMAL]
- 9.2 **Axial modes** decouple from the scalar field. The Gerlach–Sengupta equation ∇_a(r^{−2}∇^a(rχ)) = (ℓ−1)(ℓ+2)r^{−3}χ gives on the plateau χ_UV = −¼(1+2(ℓ−1)(ℓ+2))χ. The constant is negative, so the plateau gives no growing axial mode. [FORMAL, equation quoted from memory] But ROUTE_NEAR.md finds growing axial modes on solutions 2 and 3 (+0.570 for ℓ = 2, n = 3). **So the plateau mechanism does not explain them.** They must come from the core or the transitions.
- 9.3 **Polar modes** (+0.606 and +0.271 for ℓ = 2, n = 2) couple to the metric. I did not derive the coupled equations. If the coupled plateau problem has a constant M_ℓ > 0 in Y_UV = M_ℓ Y, the same condition holds with Z_ℓ = Z√(4M_ℓ/3), and the count grows linearly in H. If all M_ℓ ≤ 0, the plateau gives no growth. The sign of M_2 decides whether the plateau contributes. This was not computed.

## 10. Not checked

- 10.1 No second reader. The derivation of Sections 3 and 4 has one author.
- 10.2 Other dimensions. The condition can be tested there, with 3/4 and L replaced, on the data of the repository.
- 10.3 Solution 1 has no plateau, so the condition does not apply. Its count 1 is only consistent with 2n−1.
- 10.4 The measured list of n = 4 is complete only above rate 0.2.

## 11. Files (`modecount/`; run there with `../.venv/bin/python`)

`table.py` (Sections 5 and 6, log in `table.log`), `bessel.py` (fit of Z), `geom.py` (core curve), `core2.py` (node of the core), `predict.py` (true core curve; second argument 1 = failed version of 7.3), `front.py` (factor g), `jacobi.py` (4.5), `nodes.py` (6.7), `nodes_n.py` (formula N), `p1.py` (abandoned: Z from the index of rate 0).
