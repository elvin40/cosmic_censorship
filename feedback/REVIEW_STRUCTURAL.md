# Referee report on STRUCTURAL_CONE.md

Date: 2026-12-28. One referee. My hand arguments have no second reader. Labels: [P] hand proof, [N] floating point, no interval bounds.
Scripts and logs: `review_structural/`. I did not modify any existing file.

Notation, as in the reviewed file: x = r/r_C, ξ = −log(1−x), h = ∂_r(rφ), f = δh, w = h_ξ, G = δw, a = μ/(1−μ) on the cone, A = ∫a dt, K(ξ) = y∫_y¹θ̄ dx/x at y = 1−e^{−ξ} with θ̄ = −log(1−x)/x − 1, ω = ∫₀^ξK. For a weight v(x), the norm is N_v(f) = ∫v f_x² dx, taken modulo translation: N_v(f) = min over s of N_v(f + s·translation). The author's weight is v = (1−x)ω. The amplitude axis is f = h. The cone with number c is {⟨h,f⟩² ≥ c²N(h)N(f), ⟨h,f⟩ ≥ 0}. H = 1.7227 is the half echo. P is the map over H. "Phase" means the start time T of the half echo.

## 1. Verdicts

| claim | verdict |
|---|---|
| 1. Identity (2.2), signs for β ≤ 1/2, error terms 2.4, theorem 2.2 | CORRECT. I rederived each step. The error in (ii) is O(ε²), not only O(ε) (2.4) |
| 2. k-family: invariant cone at every instant for small k; forced rate 2k²(1+O(k)); finite-k table | CORRECT [P] for small k under H1–H3, and [N] for the table. The column "s" is not the largest forced rate (3.2) |
| 3. Control k² = 1/3 has no cone modulo translation | CORRECT, but it is not a test. A stable solution excludes every cone, with every weight and axis (3.4) |
| 4. Smooth interiors n = 1–4 at every instant, n = 5 marginal, n = 6, 7 none | CORRECT AFTER REPAIR. The numbers for the author's weight are right and converged for n = 1–4. The result "none for n = 6, 7" belongs to the weight. With the weights x(1−x) and x²(1−x) the map cone exists for all n = 1–7 (4.3) |
| 5. Threshold solution: strict invariance at 36 phases, rate 2.20–2.53 | CORRECT AFTER REPAIR [N]. The value 2.53 is the end of the author's search grid, not a property of the cone (5.2) |
| 6. The mass response has rank one, output along the amplitude | CORRECT as numbers. WRONG as evidence for a mechanism: the full map P has the same property (6.2) |
| 7. Proposition 4.2 and the ratios | CORRECT. The proof is complete. The inequality depends on the norm (7.3) |
| 8. No conformal multiplier; no symplectic flux with a sign | CORRECT AFTER REPAIR. The first holds only for multipliers without a zero-order term. One statement in 5.2.1 is WRONG (8.1) |

1.1 **Weakest point.** The weight ω is derived only in the weak limit. On the smooth solutions it has no special role. Elementary weights give the same cones or better ones (Section 9). So the numerical success in Sections 3 and 4 of the file does not support the claim that the weak-field mechanism explains the threshold solution.

1.2 I tried to show that the cones are artifacts of truncation. I failed. Two independent discretizations confirm them.

## 2. Claim 1

2.1 **Identity: CORRECT [P].** Use w_t = (1−ρ)w_ξ + aw, equation (2.1), a = w₀², ȧ = 2w₀g, ∫ωw² = 1/2, and ω′ = K.
- L′ = −∫K w G + 2aL + ȧ∫ωw² = −w₀g + 2aL + w₀g = 2aL.
- N′ = −∫K G² + 2aN + 2ȧL = −D² + 2aN + 4w₀gL.
- Q′ − 2aQ = 2aL² + βD² − 4βw₀gL. This equals β(D²−g²) + β(g−2w₀L)² + (2−4β)aL².
- D² ≥ g² is the Cauchy–Schwarz inequality for the probability density K. The last term is ≥ 0 exactly for β ≤ 1/2. β = c²/2 gives c ≤ 1.
- The boundary terms vanish: ω = 0 at the center, and ω(1−ρ)G² → 0 along a sequence ξ → ∞ for smooth data that are dense in the space.

2.2 **Error terms of 2.4: CORRECT [P].** The text is brief, but each bound holds.
- 2.4.1: y²/K = O(y) at the center and O(e^ξ/(1+ξ)) at large ξ. So abs(θ̇) ≤ Ce^{ξ/2}D. The integrals for ṁ, γ̇, ṗ, and ρ̇ converge, because e^{−ξ}e^{ξ/2}(1+ξ) is integrable. ∂_ξṗ has a factor 1/x at the center. The factor θ = O(εx) removes it. This step is not written in the file.
- 2.4.2: 2ṗ − ρ̇ − ȧ tends to zero at the cone like (1+ξ)^je^{−ξ/2}, because γ̇ = 0 there. This is needed for the decay factor b̃ and is not written.
- 2.4.3: ωb ≤ C(1+ξ)²K holds at both ends. The split at ξ = ε^{−1/2} gives the stated bound.
- 2.4.5: differentiate (2.3) once. The source stays O(ε³b), so w_ξ = O(ε³e^{−(A(t′)−A(t))}) along rays. With H3 this gives ∫w_ξ² ≤ Cε⁴ and ∫abs(w) ≤ C/ε.

2.3 **End of the proof 2.5: CORRECT.** r′ = −d² + 4w₀(g/L) − 2ar plus errors. The maximum is 4a. H3 closes the bound. ∫d² ≤ C(1+ε²t) follows.

2.4 **Improvement [P].** The error in L′ contains only D: L′ = 2aL + O(ε³D). The term N^{1/2} in 2.4.6 is not needed, because ∫ωb abs(G) ≤ CD. Then ε³∫d dt ≤ Cε²(1+A). So (ii) holds with error Cε²(1+A), and the k-family rate is 2k²(1+O(k²)). This closes item 10.7 of the file for the rate.

2.5 **The space.** D is not bounded by N^{1/2}, because K/ω → ∞ at the center. So the generator is unbounded on the space. This causes no error: D² enters N′ with the good sign, and N′ ≤ −D²/2 + CN. So the flow is bounded for the norm N in the weak regime. On smooth backgrounds the same terms appear, and the ray computation (5.3) shows bounded singular values.

2.6 The weight ω is special in this regime. For another weight v, the loss in L is w₀∫v′G and not w₀g, so the cancellation in 2.3.3 is not exact.

## 3. Claims 2 and 3

3.1 **k-family [N]** (`kf.py`, author's routine with other domains, grids, and knots). At k² = 0.05 the margins do not change in two decimals. At k² = 0.01 a longer domain gives 0.16, 0.37, 0.49, 0.30 in place of 0.14, 0.34, 0.46, 0.28. This is closer to the prediction.

3.2 **Meaning of s.** The table lists the s with the largest margin. The weak limit of that s is (2−c²)k², that is 1.75k² at c = 0.5 [P]. This explains the values 1.70 to 1.81. The largest s that the form permits is 2k² in the limit, for every c < 1 [P]. So statement 1.2 is right, but the column does not show the rate that the cone forces. For the smooth interiors at c = 0.5 the largest s is 1.03, 1.13, 1.14, 1.11 for n = 1 to 4, against 0.86, 0.99, 1.05, 1.08 in the table.

3.3 **Control.** Reproduced with two discretizations: −0.617, −0.803, −0.752, −0.370 at c = 0.3, 0.5, 0.7, 0.9. Without the quotient a cone exists, with s = 0.54. The rate of translation is 2/3.

3.4 **The control has no power to discriminate [P].** A cone with t > 1 implies growth modulo translation. The solution k² = 1/3 has none. So every weight and every axis must fail. All of about 190 weights and all axes that I tried fail on it. "It fails on the control" (1.11 of the file) is therefore not evidence for this cone. The author says in 1.5 that it must fail, but then lists it as a merit.

3.5 **The quotient rule decides the control.** Without the quotient, 77 % of 60 random weights give a cone on the control, and the growing direction is translation. The k-family is treated without the quotient. This is legitimate, because translation has infinite norm there. But the k-family mode approaches translation inside the cone when k² → 1/3 [N] (`last.py`):

| k² | rate of the mode | rate of translation | cosine mode–translation for ξ < 4 | for ξ < 15 |
|---|---|---|---|---|
| 0.05 | 0.104 | 0.95 | 0.83 | 0.28 |
| 0.2 | 0.417 | 0.80 | 0.91 | 0.05 |
| 0.3 | 0.607 | 0.70 | 0.986 | 0.015 |
| 0.32 | 0.643 | 0.68 | 0.997 | 0.03 |

- The mode is not translation: the rates differ, and the two differ near the cone. But the row k² = 0.3 is weak evidence for a mechanism that is separate from translation.

3.6 **Is the amplitude a symmetry direction? No [N].**
- Field shift: zero norm. Scaling: δh = ∂_th is a constant on self-similar solutions, so also zero norm.
- Translation: cosine with the amplitude 0.90 at k² = 1/3, and 0.22, 0.15, 0.11, 0.08 for n = 1 to 4. The quotient removes it.
- Change of k in the k-family: cosine −0.009, −0.022, −0.009, 0.043, 0.084 at k² = 0.01, 0.05, 0.1, 0.2, 0.3. The reason: ∫ωw² = 1/2 + O(k²) on the whole family, so its derivative along the family vanishes at leading order. This direction has rate 0. The smooth interiors have discrete k.
- The forced growth is in the quotient. So it is not growth of a symmetry.

## 4. Claim 4

4.1 **Instantaneous form.** I used cubic splines in ξ with finite differences and the complex-step linearization of `inequality/sim.py` (`xispline.py`). The three resolutions agree for n = 1 to 4.

| n | c = 0.3 | 0.5 | 0.55 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| 1 | +0.0252 | +0.1285 | +0.1300 | +0.0407 | −0.294 |
| 2 | −0.0572 | +0.1133 | +0.1274 | +0.0750 | −0.245 |
| 3 | −0.1089 | +0.0566 | +0.0643 | −0.0010 | −0.303 |
| 4 | −0.1445 | +0.0060 | +0.0084 | −0.0730 | −0.367 |
| 5 | −0.18 | −0.04 to −0.06 | −0.04 to −0.06 | −0.14 | −0.43 |

- The margin of n = 4 is small but stable: 0.0060 in both methods. For n = 5 the form fails at the five tested values of c, on a background that is not converged.

4.2 **Map form, author's weight** (`repro.py`, my own code, degrees 24, 40, 60). Best margins: +0.2195, +0.2158, +0.1261, +0.058 for n = 1 to 4. n = 5: +0.034 at 64 nodes, +0.0077 and +0.0075 at 96 and 128 nodes. The background for n = 5 and 6 is solved only to 1e−4 to 8e−4. So the sign for n = 5 is not established.

4.3 **Other weights** (`last.py`, `circ2.py`; map over H, amplitude axis, 128 nodes) [N]:

| n | author's weight | x²(1−x) | x(1−x) | rate forced with x(1−x) |
|---|---|---|---|---|
| 4 | +0.059 | +0.096 | +0.104 | 1.26 |
| 5 | +0.007 | +0.046 | +0.072 | 1.30 |
| 6 | −0.011 | +0.029 | +0.061 | 1.30 |
| 7 | −0.031 | +0.007 | +0.047 | 1.30 |

- So 3.2.5 of the file ("a cone with one positive direction needs a larger gap") is not the reason for the failure at n = 6, 7. The last row of its Section 9 and the example 8.2 must be corrected in the same way. For n = 6 and 7 the Newton residuals are up to 2e−3, so the third digit is not reliable.

## 5. Claim 5

5.1 **Reproduction** (`repro.py`). Eight phases of family 1 and two of family 2, two resolutions each. All are invariant. Examples of the best margin: T = 4.0: 0.421 and 0.418; 4.3: 0.373 and 0.368; 4.6: 0.529 and 0.529; 4.9: 0.263 and 0.263; 5.2: 0.126 and 0.125; 5.6: 0.361 and 0.354.
- Computation note: the data must be made orthogonal to translation before the flow is applied. If only the image is projected, polynomials close to translation amplify the background error, and the margin becomes negative at degree 48. My first version had this fault. The author's code does not.

5.2 **Rates.** The author's t grid ends at 6000, and log(6000)/(2H) = 2.525. So "≥ 2.53 at 21 phases" is the end of the grid. With a longer grid the forced rate runs from 2.21 to 2.64 over the phases. The measured rate is 2.67.

5.3 **No truncation effect** (`raycone.py`). Data: all piecewise linear functions on 200 and 400 rays, no polynomials. Best margins: +0.406, +0.369, +0.529, +0.263, +0.125, +0.188 at T = 4.0, 4.3, 4.6, 4.9, 5.2, 5.4. P has one large singular value (157 to 232). The others are at most 5.0. So rough data do not affect the result.

5.4 The two families are one solution, and the 36 phases sample one half echo twice.

5.5 **A single c works at all phases.** This corrects 3.2.2 of the file.
- Author's weight: c = 0.73 works at all 35 phases that I tested, with a margin below 0.03. The author's grid step 0.02 missed it (his item 10.8). At c = 0.74 the margin is slightly negative near T = 4.38 and 4.42.
- Weight x(1−x): every c from 0.52 to 0.78 works at all phases. The worst margin at c = 0.76 is +0.29 (64 nodes), +0.28 (96 nodes), and +0.28 (300 rays, 9 phases). The forced rate is at least 2.5 at each of 18 phases.

5.6 Statement 1.7 (no invariance at every instant for the author's weight): confirmed at T = 4.17, 4.69, 5.20 with two resolutions, for c = 0.3 to 0.9. I did not test other weights at every instant.

## 6. Claim 6

6.1 **Numbers: reproduced.** Norm: N with the author's weight, modulo translation, polynomials of degree 24 and 48. Let P₀ be the map without the mass response.

| norm | first singular value of P − P₀ | second | norm of P₀ | cosine of output with amplitude |
|---|---|---|---|---|
| author | 156 to 243 | 2.1 to 3.8 | 5.3 to 12.5 | 0.77 to 0.87 |
| ∫f_x² | 127 to 200 | 3.7 to 6.2 | 7.9 to 15.1 | 0.68 to 0.90 |
| ∫(1−x)f_x² | 120 to 210 | 4.7 to 7.0 | 8.4 to 17.9 | 0.68 to 0.92 |
| ∫x²f_x² | 157 to 267 | 1.8 to 3.8 | 5.1 to 13.3 | 0.75 to 0.87 |
| ∫(1−x)²ωf_x² | 141 to 214 | 2.6 to 4.1 | 5.8 to 11.9 | 0.80 to 0.85 |
| L² of δh modulo constants | 105 to 118 | 5.3 to 6.1 | 7.7 to 8.4 | 0.71 to 0.90 |

- So the statement "rank one to 2 to 6 %" does not depend on the norm. The table covers five phases. The author's range 2.1 to 3.5 becomes 2.1 to 3.8 when T = 4.51 is included.

6.2 **The interpretation is wrong.** The full map P has rank one to the same accuracy: second singular value 2.9 to 4.3 in the author's norm. P has one large multiplier (100) and P₀ is small. So P − P₀ must be close to rank one.
- The output direction u equals the growing mode: cosine 1.00 in all norms and at all five phases. So "cosine with the amplitude 0.77 to 0.87" restates that the mode makes an angle of 28° to 41° with the amplitude. It is not an independent fact about the mass response.
- The same split for the scattering term gives 106 to 149 and then 3.0 to 4.6. For the ray displacement term it gives 74 to 105 and then 3.2 to 6.3. Both look like rank one too.

6.3 **What is specific to the mass response** (`misc.py`, T = 4.17, 4.85, 5.36):

| term removed | norm of the map | largest multiplier | cone (author's weight) |
|---|---|---|---|
| none | 163 to 209 | 100 | yes |
| mass response | 9.3 to 12.7 | 2.0 to 3.7 | no |
| scattering | 47 to 80 | 33 to 36 | yes |
| ray displacement | 82 to 141 | 65 to 66 | yes |

- So the correct statement is: only without the mass response does the large growth disappear. This supports the author's view that the mass response is necessary. It does not show that the growth has the structure of the weak regime. These modified equations do not preserve translation, so the test is only an indication.

## 7. Claim 7

7.1 **Proof: CORRECT [P].** On ‖f‖ ≤ κ⟨m,f⟩: ⟨m,Pf⟩ ≥ (σ⟨m,u⟩ − p₁κ)⟨m,f⟩ and ‖Pf‖ ≤ (σ + pκ)⟨m,f⟩. The required inequality is p₁κ² − (σ⟨m,u⟩−p)κ + σ < 0. Its discriminant is positive by (4.2).
- Two points to add. For κ ≤ 1 the left side is ≥ p₁κ² + pκ + σ(1−κ) > 0, so every admissible κ exceeds 1 and the cone is not empty. The inequality also gives σ⟨m,u⟩ − p₁κ > 0. For p₁ = 0 the upper root is replaced by ∞.

7.2 **Ratios: reproduced** at five phases: 2.36, 6.47, 2.27, 1.49, 1.83. Degree 48 gives 2.30 at T = 4.17 and 1.48 at T = 5.19. The control fails.

7.3 **Dependence on the norm.** Smallest ratio over the five phases:

| author | ∫f_x² | ∫(1−x)f_x² | ∫x²f_x² | ∫(1−x)²ωf_x² | L² of δh |
|---|---|---|---|---|---|
| 1.48 | 1.11 | **0.83, fails** | 1.32 | 1.72 | **2.84** |

- So the inequality is not independent of the norm. The plain L² norm of δh is better than the author's norm at the worst phase, and its ratio is almost constant (2.84 to 3.19).

7.4 **The mass response is not needed in (4.2).** Take σu⟨m,·⟩ as the leading singular part of P itself. Then the ratio is 6.9 to 20.6 in the author's norm and 9.0 to 21.9 in L², at every phase. The proposition uses only P. So (4.2) is a property of a map with one dominant singular value. The split by the mass response makes the inequality weaker. Its only possible use is an estimate by hand. For such a proof, the L² norm is the better start.

7.5 The conclusion is a sufficient criterion for a computed matrix. REVIEW_CONE.md 6.2 (resolvent bound) gives the same conclusion with fewer requirements.

## 8. Claim 8

8.1 **Multipliers.**
- Identity (5.1): CORRECT [P]. The exponents −1 and 2 give Φ = 2s_us_v/s² + O(1/s). They require a simple zero of φ_u. The bracket is −4s_us_v(fs_u+ks_v)/s³ + O(s⁻²). It changes sign across the curve.
- The curve is spacelike [N] (`curve.py`): its dr/du is 1.48 to 6 times that of the ingoing null ray.
- WRONG in 5.2.1: "The curve crosses every slice between the cone and the center." It enters at the cone at T ≈ 5.35 and reaches the center at T ≈ 6.47. Slices with T from about 4.75 to 5.35 have no zero, which is one third of each half echo. The conclusion over a half period is not affected.
- REPAIR of 1.9: the proof covers currents (5.1) with f, k ≥ 0. It does not cover a multiplier with a zero-order term, fψ_u + kψ_v + qψ, or an added divergence ∂_u(Aψ²) + ∂_v(Bψ²). These are standard and can change the coefficient of ψ² at order s⁻³. Also ψ ~ 1/s for a smooth perturbation, so the integrals in (5.1) diverge at the curve before any sign is considered. State the result as "no pure conformal multiplier".

8.2 **Symplectic form.** The proof in the flat model is CORRECT [P]: p is odd and 2π-periodic, so p ≥ 0 on (0, ∞) implies p = 0. It covers constant coefficients c_j. It does not cover coefficients that depend on the phase. For the threshold solution the statement is formal, as the author says. Table row 1.10 should say so.
- Inertia of Ω(f, Sf) with 96 nodes and degrees 12, 20, 28, 40: (7,5), (10,10), (16,12), (21,18) at T = 4.60 and (7,5), (10,10), (14,12), (16,14) at T = 5.02. Its change over a half echo has both signs in similar numbers. The author's counts are confirmed.

## 9. Is the cone circular?

9.1 **Weights** (`circ2.py`; map form, amplitude axis, degree 20; six phases of the threshold solution). A weight counts if some c works.

| weights | n = 1 to 4, all | threshold, all phases | both | control |
|---|---|---|---|---|
| author; x(1−x); x²(1−x); x(1−x)^{1/2}; (1−x)(1−e^{−ξ})²; (1−x)ξ²/(1+ξ²) | yes | yes | yes | no |
| 1; x; (1−x); x²(1−x)^{1/2}; x²(1−x)² | no | yes | no | no |
| x³(1−x) | no | no | no | no |
| author × exp(random spline), standard deviation 0.3, 40 samples | 80 % | 95 % | 75 % | 0 |
| same, 0.7 | 40 % | 65 % | 30 % | 0 |
| same, 1.5 | 20 % | 38 % | 17 % | 0 |
| x^p(1−x)^q, p in [0,4], q in [0,2] random, 60 samples | 47 % | 65 % | 33 % | 0 |

- So 3.3.1 of the file ("the only one that worked in all cases") is true for the author's list, but the list did not contain x(1−x) or x²(1−x). The needed property is approximate: a zero of order about 1 to 2 at the center and a factor near (1−x) at the cone. The formula for K is not needed.
- The weight was not tuned to the result. It has no fitted number. But it was the choice kept after about 12 trials, and the test cannot distinguish it from simple weights.

9.2 **Axes** (author's norm; 30 random directions at a fixed angle from the amplitude). Fraction that gives a cone:

| angle | n = 1, 2, 3, 4 | threshold, six phases |
|---|---|---|
| 10° | 1.00, 1.00, 1.00, 0.77 | 0.93 to 1.00 |
| 20° | 0.80, 0.87, 0.47, 0.50 | 0.40 to 1.00 |
| 30° | 0.17, 0.27, 0.20, 0.20 | 0.07 to 0.97 |
| 45° | 0, 0, 0, 0.07 | 0 to 0.03 |

- The amplitude makes an angle of 11°, 17°, 19°, 21° with the left leading vector of P for n = 1 to 4, and 18° to 46° on the threshold solution. Its angle to the growing mode is 32° to 51° and 28° to 41°.
- The amplitude is often a better axis than the exact mode or the exact left vector. So the amplitude is a good choice, and an explicit one. This is the real content of the file.
- The author's test with 6 random polynomials says little. Such axes are far from the amplitude, and all axes at 45° or more fail in almost all cases.

9.3 **Answer.** The implication is not circular: the cone uses no computed eigenvector, and invariance implies growth. The axis carries information. The weight carries little. The control carries none.

## 10. Dependence on the published stability theorem

- Claim 2 and the k-family rows of the table contradict Singh–Zheng (arXiv:2605.16095) as earlier reports describe it. I did not examine that conflict.
- Claim 1 is a linear theorem under H1–H3. If the k-family result is false, then either Lemma 3.11 of INEQUALITY.md or the proof in Section 2 contains an error. So Claim 1 is affected indirectly.
- Claims 3 to 8 concern smooth solutions or abstract statements. They do not depend on it.

## 11. Corrections by severity

| severity | item | section |
|---|---|---|
| major, interpretation | 4.1 and 2.6: rank one and output direction are properties of P itself, not evidence for the weak mechanism | 6.2 |
| major, interpretation | (1−x)ω is not special outside the weak regime | 4.3, 9.1 |
| medium | "no cone for n ≥ 6" holds for this weight only | 4.3 |
| medium | the control cannot discriminate between cones | 3.4 |
| medium | the scalar inequality depends on the norm; L² is better | 7.3 |
| medium | 1.9 excludes only multipliers without zero-order terms | 8.1 |
| small | a single c does work at all phases | 5.5 |
| small | 2.53 is the end of the search grid | 5.2 |
| small | 5.2.1: the curve does not cross every slice | 8.1 |
| small | the column "s" is not the forced rate; the error in (ii) can be O(ε²) | 3.2, 2.4 |

## 12. Not checked

- 12.1 No interval bounds. The threshold background is the library's evolution in all tests; the ray code replaces only the linear flow.
- 12.2 The constants ε₀, k₀(c), and the background facts of FEEDBACK.md 3.2.1 to 3.2.4.
- 12.3 Item 6.2 of the file (canonical energy equals E), the scalar equation for c² in 5.3, and Section 7.
- 12.4 Whether x(1−x) gives a form with a sign at every instant, on the interiors or on the threshold solution.
- 12.5 Whether a multiplier with a zero-order term works. I only state that 5.2 does not exclude it.
- 12.6 A converged background for n ≥ 5.
- 12.7 No literature search.

## 13. Files (`review_structural/`, run with `../.venv/bin/python`)

rs.py (shared), repro.py (4.2, 5.1), cutoff.py (5.1 note), raycone.py and raysx.py (5.3, 5.5), xispline.py (4.1, 3.3), kf.py (3.1, 3.6), inequality_.py and last.py (3.5, 4.3, 5.6, 8.2), rank.py (6.1, 6.2, 7), misc.py (3.2, 3.6, 6.3), circ2.py (9), onec.py, onec2.py, and edge.py (5.5), curve.py (8.1). Logs have the same names.
