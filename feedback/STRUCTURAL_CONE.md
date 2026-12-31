# A quadratic cone derived from the mass response (2026-12-28)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `structural_cone/`.
Labels: PROVED (argument here), PROVED UNDER ASSUMPTIONS, FORMAL, NUMERICAL ONLY, REFUTED. "Numerical" means floating point, no interval bounds.

## 1. Results

1.1 **The cone.** Let x = r/r_C, ξ = −log(1−x), h = ∂_r(rφ), f = δh. Put θ̄(x) = −log(1−x)/x − 1, K(ξ) = y∫_y¹ θ̄ dx/x at y = 1 − e^{−ξ}, and ω(ξ) = ∫₀^ξ K. Then K ≥ 0 and ∫₀^∞K = 1. Define
 (1.1) ⟨f, g⟩ = ∫₀¹ (1−x) ω(x) f_x g_x dx, N(f) = ⟨f, f⟩, q_c(f) = ⟨h, f⟩²/N(h) − c² N(f), 𝒞_c = {q_c ≥ 0, ⟨h, f⟩ ≥ 0}.
- 1.1.1 𝒞_c is the circular cone of half-angle arccos c about the amplitude perturbation δφ = φ. The field shift has norm 0.
- 1.1.2 If time translation has finite norm (background smooth at the cone), all quantities are projected on the N-orthogonal complement of translation. If it has infinite norm (rough background), no projection is made.
- 1.1.3 The weight (1−x)ω is not fitted. It comes from the proof in Section 2: K is the kernel of the mass response, δ(μ/(1−μ)) on the cone = 2w(0)∫Kδw dξ + …, w = h_ξ.
- 1.1.4 The angle c is the only free number.

| no. | statement | label |
|---|---|---|
| 1.2 | Weak, slowly varying singular points (H1–H3 of INEQUALITY.md), which include the k-family for small k: for ε small enough, depending on the initial angle, a perturbation with ⟨h, f⟩ ≠ 0 turns toward the axis, and ⟨h, f⟩ grows like e^{2A}. For the k-family 𝒞_c is invariant at every instant for each fixed 0 < c < 1 and k < k₀(c), and this forces the rate 2k²(1 + O(k)). | PROVED UNDER ASSUMPTIONS H1–H3 (Section 2). For the k-family H1–H3 are proved in INEQUALITY.md 3.11 |
| 1.3 | The same inequality holds at finite k: k² = 0.01 to 0.3, c = 0.3 to 0.8. | NUMERICAL ONLY |
| 1.4 | The same inequality holds at every instant on the smooth self-similar interiors n = 1, 2, 3, 4 at c = 0.5. | NUMERICAL ONLY |
| 1.5 | On homogeneous collapse (k² = 1/3) it fails for every c, modulo translation. | NUMERICAL ONLY; it must fail, because no growth exists there |
| 1.6 | On the threshold solution the half-echo map sends 𝒞_c strictly into itself at all 36 tested phases (two data families), for a range of c that depends on the phase. It gives a rate ≥ 2.20 at every phase and ≥ 2.53 at 21 phases. The measured rate is 2.67. | NUMERICAL ONLY |
| 1.7 | On the threshold solution the inequality holds at every instant, with constant or phase-dependent c. | REFUTED, numerically |
| 1.8 | A scalar inequality with four numbers, (4.2), implies growth. It holds on the threshold solution at all 22 tested phases, with rate ≥ 2.58. | implication PROVED; inequality NUMERICAL ONLY |
| 1.9 | A conformal multiplier gives a bulk term with one sign on a background where φ_u changes sign at fixed r. | REFUTED (PROVED, Section 5) |
| 1.10 | A combination of the discrete canonical energies Ω(f, S^j f) has cone flux of one sign. | REFUTED (PROVED in the flat model, Section 6) |

1.11 What is new against CONE_SEARCH.md: one formula covers the rough family, the smooth self-similar interiors, and the threshold solution. It needs no selected radius and no selected phase. It fails on the control.
1.12 What is not done: the invariance on the threshold solution is computed, not derived from a sign in the equations. The missing step is (4.2).

## 2. Theorem for weak singular points

2.1 **Setting** (INEQUALITY.md, Section 2). Time t = −log r_C, w = h_ξ, a = μ/(1−μ) on the cone, A = ∫a dt. H1: abs(w) ≤ Fε. H2: abs(w_ξ) ≤ Fε³. H3: ∫a ≥ cε²(t₂−t₁) − C₀. Let G = δw at fixed (t, ξ). Then
 (2.1) G_t = (1−ρ)G_ξ + aG + ȧw − ρ̇w_ξ + 𝓔̇.
Put L = ∫ωwG, N = ∫ωG², g = ∫KG, D² = ∫KG², r = N/L², w₀ = w(t,0). In 𝒞_c, r ≤ 1/(c²∫ωw²).

2.2 **Theorem.** Let N(G(0)) < ∞, L(G(0)) ≠ 0, and r(0) ≤ R. There are ε₀ and C, depending only on F, c, C₀, and R, such that for ε < ε₀ and all t ≥ 0:
- (i) r′ ≤ −2a(r − 2) + Cε³, so r(t) ≤ 2 + (r(0) − 2)₊e^{−2A(t)} + Cε;
- (ii) abs(log(L(t)/L(0)) − 2A(t)) ≤ Cε(1 + A(t));
- (iii) r ≥ 2 − Cε². So the angle between G and the axis is O(ε^{1/2}) after a time with e^{2A} ≥ 1/ε.

2.3 **Main terms.** Three facts give the structure.
- 2.3.1 The mass on the cone is quadratic: a = w₀² + O(ε⁴) and ȧ = 2w₀g + O(ε³D). The kernel K is that of INEQUALITY.md 3.5.3.
- 2.3.2 Transport to the center gives N the loss −∫ω′G² = −D², and L the loss −∫ω′wG = −w₀g + O(ε³D), because w is slowly varying.
- 2.3.3 On the threshold ∫ωw² = ½ + O(ε²) (INEQUALITY.md 3.4, and ∫(1−ω)w² = O(ε²)). So the mass response ȧw contributes 2w₀g·½ to L′. It cancels the transport loss.
- 2.3.4 Therefore, without the error terms: L′ = 2aL and N′ = −D² + 2aN + 4w₀gL. With β > 0 and Q = L² − βN this is the identity
 (2.2) **Q′ = 2aQ + β(D² − g²) + β(g − 2w₀L)² + (2 − 4β)aL².**
 D² ≥ g² because K ≥ 0 and ∫K = 1. So for β ≤ ½ every term after 2aQ is ≥ 0. β = c²/2 gives exactly the cones 0 < c ≤ 1. (`weakcheck.py` confirms the identity and the kernel facts.)

2.4 **Error terms.** ‖·‖ is not needed; all bounds use D and N.
- 2.4.1 From θ̇ = x⁻¹∫yG dξ′ with y² /K ≤ C(1 + e^{ξ}): abs(θ̇) ≤ Ce^{ξ/2}D. Since abs(θ) ≤ Fεθ̄ with θ̄ = O(x) at the center: ġ-type terms, ṁ, ṗ, and ρ̇ are ≤ CεD, and ṗ_ξθ ≤ Cε²Db̃ with b̃ = (1+ξ)^je^{−ξ/2}.
- 2.4.2 So abs(𝓔̇) ≤ Cε²(b abs(G) + Db̃), b = (1+ξ)³e^{−ξ}.
- 2.4.3 ε²∫ωbG² ≤ CεD² + Cε⁵N: use ωb ≤ C(1+ξ)²K where ξ ≤ ε^{−1/2}, and the decay of b beyond it. ε²D∫ωb̃abs(G) ≤ Cε²DN^{1/2} ≤ εD² + Cε³N.
- 2.4.4 The coefficient 1 − ρ changes the losses by O(ε²)D² and O(ε²)∫ωbG².
- 2.4.5 ∫w_ξ² ≤ Cε⁴ and ∫abs(w) ≤ C/ε, by the argument of INEQUALITY.md 3.2 and 3.6 applied to w_ξ and w. So the term ρ̇w_ξ contributes at most Cε³DN^{1/2} to N′ and Cε³D to L′.
- 2.4.6 Result: L′ = 2aL + O(ε³)(D + N^{1/2}) and N′ ≤ −(1 − Cε)D² + 2aN + 4w₀gL + Cε³(N + D abs(L)).

2.5 **End of the proof.** Put d = D/abs(L). Then
 r′ ≤ −(1 − Cε)d² + 4abs(w₀)d − 2ar + Cε³(1 + d)(1 + r)^{3/2}.
The maximum over d of the first two terms is 4a(1 + Cε). This gives (i) while r ≤ R + 1, and H3 closes the bound: ∫Cε³e^{−2(A(t)−A(s))}ds ≤ C′ε. Keep half of d²: ∫₀ᵗd² ≤ C(1 + ε²t). So ∫₀ᵗε³(d + r^{1/2}) ≤ Cε(1 + ε²t), and H3 gives (ii). (iii) is the Cauchy–Schwarz inequality and 2.3.3. ∎
- 2.5.1 For the k-family a = k² = ε² at every time. Then r′ < 0 for 2 + Cε < r ≤ R. So each cone 𝒞_c with fixed c < 1 is invariant for small k.
- 2.5.2 Function space: N(G) < ∞, that is ∫(1−x)ω(δh_x)² dx < ∞. The background is in it. Time translation is not (REVIEW_INEQUALITY.md 2.5). So the growth is not a symmetry, and no quotient is needed.
- 2.5.3 The growth rate was known from INEQUALITY.md. New here: one explicit quadratic form, at every instant, without time windows.

2.6 **Why the axis is the amplitude.** The mass is quadratic in the field. Its first variation, multiplied by the blueshift, returns a multiple of w itself: the mass response term is ȧw, of rank one, with output direction w. So the amplitude is the output direction of the only amplifying term. The functional L is the first variation of the energy ½∫ωw² along the field.

## 3. The same cone on all test cases

3.1 **Instantaneous form.** Largest margin m(c) with q_c′ − 2s q_c ≥ m N for some s. For the k-family m is divided by k². The limit k → 0 of (2.2) predicts m/k² = 2c²(1−c²).

| case | c = 0.3 | 0.5 | 0.7 | 0.9 | s at c = 0.5 | known rate |
|---|---|---|---|---|---|---|
| prediction for k → 0 | 0.16 | 0.38 | 0.50 | 0.31 | | |
| k² = 0.01 | 0.14 | 0.34 | 0.46 | 0.28 | 1.74 k² | 2.02 k² |
| k² = 0.05 | 0.15 | 0.39 | 0.52 | 0.26 | 1.79 k² | 2.07 k² |
| k² = 0.1 | 0.15 | 0.39 | 0.51 | 0.22 | 1.81 k² | 2.10 k² |
| k² = 0.2 | 0.14 | 0.39 | 0.45 | 0.02 | 1.78 k² | 2.08 k² |
| k² = 0.3 | 0.10 | 0.35 | 0.28 | −0.28 | 1.70 k² | 2.02 k² |
| **control k² = 1/3, modulo translation** | −0.62 | −0.80 | −0.75 | −0.37 | none | no growth |
| n = 1, k² = 0.57613 | +0.026 | +0.129 | +0.041 | −0.294 | 0.857 | 1.064 |
| n = 2, k² = 0.69688 | −0.057 | +0.113 | +0.075 | −0.245 | 0.994 | 1.242 |
| n = 3, k² = 0.76559 | −0.109 | +0.057 | −0.001 | −0.303 | 1.052 | 1.339 |
| n = 4, k² = 0.80935 | −0.144 | +0.006 | −0.073 | −0.367 | 1.078 | 1.399 |

- 3.1.1 If m > 0, then q_c(t) ≥ e^{2st}q_c(0). So N^{1/2} grows at least at the rate s. No assumption on the spectrum is needed.
- 3.1.2 Convergence: from 32 to 60 polynomial degrees the margins for n = 1 to 4 change by less than 2e−4.
- 3.1.3 **The quotient is essential on smooth backgrounds.** Without it the control k² = 1/3 has a positive margin (+0.116 at c = 0.5, s = 0.54). The growing direction is then time translation, with rate 1 − a = 2/3 in this frame. The k-family rate 2k² also tends to 2/3 at k² = 1/3. So the cone on the control detects only a symmetry.

3.2 **Map form.** P = flow over H = 1.7227 (one half echo, with φ → −φ for the threshold solution). Criterion: q_c(Pf) − t q_c(f) > 0 for some t > 1.

| case | range of c | best margin | rate forced | measured |
|---|---|---|---|---|
| control k² = 1/3 | none | −0.115 | none | no growth |
| n = 1 | 0.22 to 0.78 | +0.220 | 1.04 | 1.064 |
| n = 2 | 0.32 to 0.80 | +0.215 | 1.18 | 1.242 |
| n = 3 | 0.36 to 0.70 | +0.126 | 1.23 | 1.339 |
| n = 4 | 0.38 to 0.60 | +0.059 | 1.23 | 1.399 |
| n = 5 (not converged) | 0.42 to 0.48 | +0.008 | 1.18 | 1.440 |
| n = 6, 7 | none | −0.011, −0.024 | none | 1.470, 1.492 |
| threshold, family 1, T = 4.0 to 4.7 | contains 0.46 to 0.74 | +0.37 to +0.53 | 2.53 | 2.67 |
| threshold, family 1, T = 4.8 to 5.7 | contains 0.74 to 0.78 | +0.126 to +0.413 | 2.20 to 2.53 | 2.67 |
| threshold, family 2, 18 phases | all phases positive | +0.125 to +0.523 | 2.20 to 2.53 | 2.67 |

- 3.2.1 The single value c = 1/2 works for n = 1 to 4 and at 20 of the 36 phases of the threshold solution. One phase is sufficient for the conclusion, because the maps at different phases are similar.
- 3.2.2 No tested c works at all phases. The best worst-case margin is −0.004 at c = 0.72 and 0.74 (grid step 0.02).
- 3.2.3 Convergence: with 32, 48, and 64 degrees (64 to 128 nodes) the margins at five phases agree to 0.001.
- 3.2.4 Orientation: ⟨axis, P axis⟩ is +109 to +148 on the threshold solution, in units N(axis) = 1.
- 3.2.5 For n = 6, 7 there are two or more rates close to or above 1. A cone with one positive direction needs a larger gap.

3.3 **Is the choice special?** (`axes.log`, `circ.log`)
- 3.3.1 I tested other norms with the amplitude axis. ∫h_x² works at all phases and for n = 1, 2, not for n = 3, 4. ∫(1−x)h_x² without ω fails for n = 1, 2, 3. ∫θ² and ∫gθ² fail at about half of the phases. The weight (1−x)ω was the only one that worked in all cases. I tested about 12 weights in total, before and after this one.
- 3.3.2 I tested other axes in the norm ∫h_x²: x, x², x³, and 6 random polynomials all fail at every phase of the threshold solution. Some of them work for n = 1 to 4. The axis θ = h − φ works at 12 of 15 phases.
- 3.3.3 So on the threshold solution the amplitude axis is not a generic choice. For n = 1 to 4 many axes work.

## 4. Mechanism on the threshold solution, and the proposed inequality

4.1 **Mass response.** Let P₀ be the half-echo map with the mass-response term (δg − δḡ)θ/(2r) removed. In the norm (1.1), modulo translation, at T = 4.17, 4.60, 4.85, 5.02, and 5.36:
- 4.1.1 P − P₀ has a first singular value between 160 and 244 and a second one between 2.1 and 3.5. So it has rank one to about 2 %.
- 4.1.2 Its output direction has cosine 0.78 to 0.87 with the amplitude axis.
- 4.1.3 The rest P₀ has norm 5.7 to 12.7.
- 4.1.4 This is the structure of 2.6, outside the weak regime.
- 4.1.5 With the mass response multiplied by 0.75 the cone still exists at the five phases. With 0.5, 0.25, or 0 it does not. At these three values the leading multipliers are complex. (For a changed equation translation is not a symmetry; I used the compressed map, so this test is only an indication.)

4.2 **Proposition [PROVED].** Let P = σ u⟨m,·⟩ + R on a Hilbert space, ‖u‖ = ‖m‖ = 1. Put p = ‖R‖ and p₁ = ‖R*m‖. If
 (4.2) **σ⟨m,u⟩ > p and (σ⟨m,u⟩ − p)² > 4p₁σ,**
then for κ between the roots of p₁κ² − (σ⟨m,u⟩ − p)κ + σ = 0 the cone {‖f‖ ≤ κ⟨m,f⟩} is mapped into its interior, and ⟨m,f⟩ grows by at least σ⟨m,u⟩ − p₁κ > 1 if this number exceeds 1.
- Proof: ⟨m,Pf⟩ ≥ (σ⟨m,u⟩ − p₁κ)⟨m,f⟩ and ‖Pf‖ ≤ (σ + pκ)⟨m,f⟩. The condition σ + pκ < κ(σ⟨m,u⟩ − p₁κ) is the quadratic inequality. ∎

4.3 **Status of (4.2)** (`rankone.log`). σu⟨m,·⟩ is the leading singular part of P − P₀. The ratio is (σ⟨m,u⟩ − p)²/(4p₁σ). It must exceed 1.

| case | σ | ⟨m,u⟩ | p | p₁ | ratio | rate forced |
|---|---|---|---|---|---|---|
| threshold, 22 phases, two families | 153 to 244 | 0.43 to 0.67 | 5.2 to 12.4 | 2.3 to 6.9 | **1.49 to 6.47: holds at all phases** | 2.58 to 2.66 |
| control k² = 1/3, time H to 5H | 0.3 to 38 | sign − from 2H on | 1.6 to 38 | 0.8 to 29 | fails at all five times | none |
| n = 1, time H, 2H, 3H, 4H, 5H | 9 to 12886 | 0.56 to 0.76 | 3.0 to 337 | 1.6 to 254 | 0.08, 0.23, 0.60, 2.14, 6.74 | 1.06 from 4H |
| n = 2, time H, 2H, 3H | 13 to 861 | 0.61 to 0.75 | 3.9 to 66 | 1.8 to 38 | 0.15, 0.62, 2.60 | 1.23 from 3H |
| n = 3, time H, 2H, 3H | 15 to 1456 | 0.62 to 0.71 | 5.0 to 91 | 1.8 to 26 | 0.16, 0.95, 6.05 | 1.34 from 3H |
| n = 4, time H, 2H, 3H | 17 to 2167 | 0.63 to 0.68 | 5.9 to 116 | 1.8 to 21 | 0.17, 1.28, 9.21 | 1.35 from 2H |
| k-family | not computed | | | | | see 3.1 |

- 4.3.1 Convergence: ratio 6.47, 6.46, 6.46 at T = 4.51 and 1.49, 1.48, 1.48 at T = 5.19 for degrees 24, 48, and 64.
- 4.3.2 For a long time any map with one simple dominant positive multiplier satisfies an inequality of this type. The content is that one half echo is sufficient on the threshold solution.
- 4.3.3 σ, u, m, p, and p₁ are numbers of the linear flow on the given background. They are not yet expressed by the background alone. **This is the step that is missing.** In the weak regime they are explicit: u and m are parallel to w, and (4.2) is replaced by the identity (2.2).

4.4 **Most promising inequality.** Over one half echo of a smooth alternating interior, the mass response is larger than the rest of the flow in the sense of (4.2), in the norm (1.1) modulo translation. To prove it, the following is sufficient.
- 4.4.1 An upper bound for the flow without mass response (p, p₁). An energy estimate can give this. The measured p is 5.2 to 12.4.
- 4.4.2 A lower bound for σ⟨m,u⟩, the mass response of its own output. It is quadratic in the background. The measured value is about 100.
- 4.4.3 A bound for the second singular value of the mass response (2 to 4). It is included in p here.

## 5. Direction 1: multipliers

5.1 **Identity.** In double-null coordinates ψ = √ρV obeys ψ_uv = Φψ. For Y = f(u)∂_u + k(v)∂_v:
 (5.1) ∂_u(kψ_v² − fΦψ²) + ∂_v(fψ_u² − kΦψ²) = −[∂_u(fΦ) + ∂_v(kΦ)]ψ².
- 5.1.1 On a self-similar background the scaling field makes the right side zero. This is claim (a) of CONE_SEARCH.md.
- 5.1.2 The inequality needed on a periodic background is ∂_u(fΦ) + ∂_v(kΦ) ≤ 0 with periodic f, k ≥ 0.

5.2 **Obstruction [PROVED].** Let s = 0 be a simple spacelike curve φ_u = 0 (φ_u at fixed r) inside the cone. ψ has the exponents −1 and 2 there, so Φ = 2s_us_v/s² + O(1/s). The bracket in (5.1) is −4s_us_v(fs_u + ks_v)/s³ + O(s⁻²). On a spacelike curve s_u and s_v have the same strict sign. So the bracket changes sign across the curve for all f, k ≥ 0 that are not both zero there. ∎
- 5.2.1 The threshold solution has one such curve per half echo. The curve crosses every slice between the cone and the center. So no conformal multiplier gives a sign over a half period. **This is the first failing step.**
- 5.2.2 A general field Y adds terms f_vψ_u² and k_uψ_v². They do not remove the s⁻³ term unless Y vanishes on the curve.
- 5.2.3 The norm (1.1) avoids this problem. It uses δh, which is regular at φ_u = 0.

5.3 **The form q_c at every instant on the threshold solution** (`main_cone.log`). For each phase and c I computed the largest allowed d(c²)/dt. It is positive only for T ≈ 4.5 to 5.2 and some c. At T = 4.17 it is −0.68 to −1.22. The scalar equation for c² then gives negative c² after one half echo, from c = 0.5, 0.7, 0.8, and 0.9. So 1.7 is refuted for this family of cones. The half-echo statement 1.6 does not follow from a sign at each instant.

## 6. Direction 3: symplectic form

6.1 Let Ω(f,g) = ∫r²[δφ_f, ∂_rδφ_g]dr − [δφ, δm]g/φ_u at the cone (FLOQUET_COUNT.md 3.1 and 3.2). It vanishes on translation (relative size 3e−7 to 9e−5).
6.2 **Self-similar case.** −(Ω(f, f_T) + ψψ_T at the cone) is proportional to the energy E of CONE_SEARCH.md 5.1. The relative difference is 7e−12, 5e−11, and 1.5e−9 at k² = 1/3, 0.576, and 0.697. The numbers of negative directions are 0, 1, and 1. So E is the canonical energy of the scaling field, up to a boundary term. [Derivation: integrate ∫ψψ_xT by parts and use κψ_xT = (αψ_x)_x + Fψ.]
6.3 **Discrete case.** With the half-echo map S in place of the scaling field, Q_S(f) = Ω(f, Sf) is the natural candidate. On the threshold solution, degrees 12, 20, and 28, its inertia is (6 to 7, 5 to 6), (10 to 11, 9 to 10), and (14 to 16, 11 to 13). Its change over a half echo has both signs in similar numbers. So the number of wrong-sign directions grows with the resolution. The Lorentz count fails.
6.4 **Reason [PROVED in the flat model ψ_uv = 0 with reflection at the center; FORMAL for the threshold solution].** The trace b(T) of ψ on the cone is arbitrary. The mean flux of Σc_jΩ(f, S^jf) for a frequency ν is νp(νH), with p(z) = Σc_j sin(jz). p is odd and 2π-periodic, so p(2π−z) = −p(z). So νp(νH) ≥ 0 for all ν > 0 implies p = 0. Boundary terms do not change the mean flux. ∎
- 6.4.1 The infinitesimal generator gives the flux ν² ≥ 0. A discrete symmetry does not determine its generator. **This is the first failing step.**

## 7. Warning example of FLOQUET_COUNT.md, Section 5

7.1 In that equation every perturbation modulo translation grows at most like a power of T. A strictly invariant cone with s > 0 would force exponential growth. So no such cone exists there. PROVED, given FLOQUET_COUNT.md 5.3. I ran no computation for it.
7.2 The property that is used here and absent there: a quadratic quantity with one sign (the mass) that multiplies the field in its own equation. The response of this quantity has rank one and returns to the amplitude direction.

## 8. Cheapest counter-scenario

8.1 A smooth alternating interior with a weak mass response. In (4.2) σ⟨m,u⟩ falls and p stays. The scaled test 4.1.5 shows the behavior: with one half of the mass response the leading multipliers are complex and the cone is absent. That test changes the equation, so it is not a solution of the model.
8.2 A second possibility: two growing directions with similar rates, as for n = 6, 7. Then growth exists, but a cone with one positive direction does not. So the general statement must allow forms with several positive directions.

## 9. First failing step of each direction

| direction | failing step |
|---|---|
| 1 multipliers | the bulk term has an s⁻³ singularity of both signs at φ_u = 0; the form q_c has no sign at each instant on the threshold solution |
| 2 mass functional | works in the weak regime (proof) and numerically elsewhere; no bound for σ⟨m,u⟩ and p in terms of the background |
| 3 symplectic form | a discrete symmetry gives a flux without a sign, and the number of wrong-sign directions is not finite |
| 4 unification | no single c for all phases; no cone for n ≥ 6 |

## 10. Not checked

- 10.1 No second reader. Read first: 2.4 (error terms, written briefly), 2.5, 5.2, and 6.4.
- 10.2 No interval bounds for the background, the map, or the margins.
- 10.3 The two data families lead to the same threshold solution. They test the code, not a second solution. No other smooth alternating interior is known, so class (iv) has no test.
- 10.4 Self-similar interiors that are rough at the cone with 1/3 < k² < 0.576.
- 10.5 (4.2) for the k-family, and a cone with several positive directions for n ≥ 6.
- 10.6 The spectra for n ≥ 5 are not converged in this code (1.447 against 1.440 at n = 5).
- 10.7 k₀(c) in 1.2 is not explicit. The error in the rate is O(k) here; INEQUALITY.md has O(k²).
- 10.8 The threshold cone in ranges of c was tested with step 0.02. A c near 0.73 that works at all phases is not excluded.
- 10.9 No literature search. The weight ω and identity (2.2) may be known.
- 10.10 Nonlinear statements and nonspherical perturbations.

- 10.11 The folder `review_cone/` appeared during this work. I did not read it.

## 11. Files (`structural_cone/`, run with `../.venv/bin/python`)

sc.py (shared), circ.py and conv.py (first scan of norms, 3.3), axes.py (other axes, definition of ω), main_cone.py (3.2, 5.3), noquot.py and rankconv.py (3.1, convergence), kfam.py (3.1, k-family), rankone.py (4.3), mech.py (4.1, 6.2, 6.3), gen.py (instantaneous form, other norms), weakcheck.py (2.3). Logs have the same names.
