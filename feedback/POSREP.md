# Positivity of the amplitude expansion: a Laplace representation, and tests of the ordering (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, data s·h, σ = s². Notation of LINECONVEX.md and RAYMEAN.md: λ(y,v;σ) = e^{−K}, w = 1−λ = Σc_nσⁿ, κ = s∂_sK, σ* = first singular amplitude squared. ζ = rφ_r on an ingoing ray, A(r) = ∫₀^rζ²dr′/r′ on it.
Labels: PROVED, FORMAL, NUMERICAL (double precision, not certified), REFUTED, OPEN. One author, no second reader. Files: `posrep/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | c₁ to c₅ ≥ 0 at all labels, for all 14 of 16 data that are resolved at 961 rays. The other two: 2.2. | NUMERICAL |
| 1.2 | **Candidate (B): w/σ = ∫₀^∞e^{σl}dμ(l) with a positive measure μ = μ_{y,v} that does not depend on σ.** (B) is stronger than positivity of all c_n, and it implies the ordering κ ≥ 2(e^K−1). | implications PROVED (3.2); (B) OPEN |
| 1.3 | (B) holds on the first cone (y → 0) at any strength, with an explicit μ. | PROVED (3.3) |
| 1.4 | For null dust more is true: w/σ is a Stieltjes function, at every label and any strength. | PROVED (3.4) |
| 1.5 | (B) at interior labels and at arrival: no violation in the tests that converge. The searches approach its sharp bounds from above (0.5063 against 0.5). | NUMERICAL (3.5) |
| 1.6 | No proof of (B), of log-convexity, or of the ordering for the field at y > 0 was found. | OPEN |
| 1.7 | Removal of the central lapse by the use of central proper time destroys the positivity: c₃ < 0. | REFUTED, NUMERICAL (4.1) |
| 1.8 | **Exact charge law: ∫rζ dr over the ingoing ray V = −∫rθ dr over the first cone.** So this moment of the ray data is exactly linear in s. | PROVED, checked (5.1) |
| 1.9 | e^{K(V,V)} = (affine length of the ray)/V. The ordering is a comparison for r″ = −φ_ℓ²r. | PROVED (4.3) |
| 1.10 | "The potential φ_ℓ² increases with s at each point" is false. "A(r) increases with s at each radius r" is also false, but only near the center in the tests. | REFUTED, two grids (4.3) |
| 1.11 | An attempt to make K decrease in s on a late ray, outside a nearly critical core, failed. κ > 0 always. | NUMERICAL (5) |
| 1.12 | The supremum statement: exact formulation, and a sufficient condition weaker than κ ≥ 0. | PROVED UNDER (X) (6) |

1.13 **Plain meaning.** We looked for a formula that shows at once why more amplitude gives more blueshift. A candidate is found: the blueshift function is a sum of growing exponentials of the squared amplitude, with positive weights. This is a theorem near the center of the first cone and for dust. For the field it passed all tests, but it is not proved.

## 2. Taylor coefficients [NUMERICAL]

2.1 `taylor.py`, series arithmetic of `refcode/ref.py`, at least 10 cells of the coarsest grid between label and center line. Smallest value over labels of c_n/c₁ⁿ, 961 rays. This ratio does not depend on the scale of the data.

| data | arrival: n = 2, 3, 4, 5 | all labels: n = 2, 3, 4, 5 |
|---|---|---|
| h = v | 1.233, 1.842, 2.96, 5.24 | 1.236, 1.843, 2.949, 5.038 |
| v³ | 0.794, 0.848, 1.127, 1.741 | 0.789, 0.692, 0.615, 0.565 |
| 1−(1−v)⁶ | 1.343, 2.171, 3.70, 6.83 | 1.667, 3.009, 5.455, 10.22 |
| 1−(1−v)¹² | 1.503, 2.709, 5.04, 9.91 | 2.051, 4.394, 9.277, 19.9 |
| cos 4πv | 0.944, 1.119, 1.559, 2.509 | 1.007, 1.312, 1.533, 1.877 |
| sin 12v | 0.787, 0.852, 1.138, 1.747 | 0.788, 0.740, 0.747, 0.792 |
| pulse | 0.607, 0.595, 0.761, 1.109 | 0.483, 0.219, 0.0996, 0.0463 |
| two pulses, opposite signs | 0.637, 0.630, 0.811, 1.196 | 0.564, 0.290, 0.153, 0.0832 |
| step | 0.563, 0.548, 0.692, 0.991 | 0.373, 0.127, 0.0430, 0.0149 |
| log scales at the last ray | 0.625, 0.611, 0.771, 1.091 | 0.555, 0.341, 0.226, 0.157 |
| slow core over 25 e-folds and pulse (LOCALV.md class) | 0.647, 0.683, 0.948, 1.571 | 1.246, 1.309, 1.828, 4.17 |
| minimizer "last" of LINECONVEX.md | 0.453, 0.431, 0.520, 0.705 | 0.0476, 2.02e−3, 8.42e−5, 3.55e−6 |
| minimizer "two" | 0.485, 0.442, 0.507, 0.663 | 0.224, 0.0546, 0.0146, 4.20e−3 |
| minimizer "cos" | 0.488, 0.459, 0.543, 0.736 | 0.249, 0.0648, 0.0181, 5.38e−3 |

- The minima are taken over the labels allowed by the cut, so "all labels" can be larger than "arrival" (which includes rays nearer to the center).
2.2 *Not in the table.*
- "Thin shell at the last ray" (width 0.004): 961 rays give 0.0270, 5.8e−4, 1.1e−5, −3.1e−6 at interior labels. The negative number was −2.7e4 on 481 rays. So c₅ is not resolved there. At arrival all values are positive on 961 rays.
- Minimizer "step": only 241 and 481 rays were completed. All values are positive and agree to 5 %.
2.3 When c₂/c₁² = x is small, the later ratios are close to x^{n−1}. So w is close to a geometric series c₁σ/(1−xσ′), as for dust.
2.4 *Search for c₃ < 0 or c₄ < 0* (`advc.py`). Objectives c₁c₃/c₂² and c₁²c₄/c₂³, which do not become small only because c₂ is small. 16 short searches in four families, and one refined repeat (`stepref.py`).

| family | c₁c₃/c₂², 641 rays | c₁²c₄/c₂³, 641 rays |
|---|---|---|
| log scales at the last ray | 0.582 | 0.248 |
| cosines | 0.555 | 0.229 |
| core and outer pulses | 0.540 | 0.208 |
| steps on all logarithmic scales | **0.5063** | **0.1727** |
| lower bound that (B) predicts (3.2) | 0.5 | 0.1667 |

- The repeat gives 0.5073, 0.5067, 0.5065, 0.5063 on 241, 481, 961, 1921 rays. **The search comes within 1.3 % and 4 % of the two bounds of (B) and does not cross them.** This is the strongest evidence for (B).
- One run of the family "steps" gave −0.73 and 0.373 on 161 and 321 rays, at a label a few cells from the center, and 0.550 on 641 rays. It is a grid error.
2.5 **Which function has the cleanest positivity?**
- If w has coefficients ≥ 0, then K = Σwⁿ/n and e^K = Σwⁿ also have. So w is the strongest of the three.
- For 1−λ^p with p > 1 the second coefficient is ≥ 0 exactly if p ≤ 1+2c₂/c₁² (PROVED, algebra). The datum "last" gives p ≤ 1.095. By the formal limit c₂/c₁² → 0 of LINECONVEX.md 4.3, p = 1 is the largest possible exponent.
- The natural sequence is not c_n but **m_k = k!·c_{k+1}** (Section 3).

## 3. The Laplace representation

3.1 **(B)** at a label: w(σ)/σ = ∫₀^∞e^{σl}dμ(l), μ ≥ 0. Equivalent: m_k = k!c_{k+1} is the moment sequence of a positive measure on [0,∞). (c_n ≤ Cσ*^{−n} up to subexponential factors, so the moment problem is determinate and the series can be exchanged with the integral.) By Bernstein's theorem (B) says that w/σ, continued to σ < 0, is absolutely monotone there, and μ is supported in l ≥ 0.

3.2 **Consequences [PROVED].**
- c_n ≥ 0 for all n.
- f = w/σ is log-convex in σ (Cauchy–Schwarz), and f′ ≥ 0. So (σd/dσ)²log w = σf′/f + σ²(log f)″ ≥ 0. This is the log-convexity (L), and it gives κ ≥ 2(e^K−1) by LINECONVEX.md 2.2.
- c₁c₃ ≥ ½c₂², c₂c₄ ≥ (2/3)·c₃² (from m₁m₃ ≥ m₂²), and c₁²c₄ ≥ c₂³/6.
- Jensen: w ≥ c₁σ·exp(σc₂/c₁). So a regular solution would satisfy c₁σ·exp(σc₂/c₁) < 1. This is stronger than c₁σ < 1.

3.3 **Theorem 1 (first cone) [PROVED].** Let L(t) = ∫₀^tθ₀²dr/r and F(l) = v^{−2}·|{t ∈ [0,v] : L(t) < l}| for the data h. Then at y = 0
 w_y(0,v;σ) = σ∫₀^{L(v)}e^{σl}F(l)dl.
- *Proof.* w_y = v^{−2}∫₀^v(e^{σL(v)} − e^{σL(t)})dt, and e^{σL(v)} − e^{σL(t)} = σ∫_{L(t)}^{L(v)}e^{σl}dl. Exchange the integrals. ∎
- This contains Theorem 1 of LINECONVEX.md. The meaning of the measure: F(l) is the part of the cone on which the logarithmic energy is below l.

3.4 **Theorem 2 (null dust) [PROVED].** S_v = w = σA(v)/(r̄−S), A ≥ 0, r̄ > 0, S = 0 at the start. At every label where the solution is regular for 0 < σ < σ*, w/σ = c + ∫_{[σ*,∞)}dρ(t)/(t−σ), c ≥ 0, ρ ≥ 0. So (B) holds, since 1/(t−σ) = ∫₀^∞e^{−(t−σ)l}dl.
- *Proof.* Let Im σ > 0 and Z = S/σ. Then Z_v = A/(r̄−σZ). Consider the closed convex cone 𝒞 = {0 ≤ arg Z ≤ π−arg σ}.
 - If Z ∈ 𝒞, then arg(σZ) ∈ [arg σ, π]. So −σZ has argument in [arg σ−π, 0]. This is a convex cone that contains r̄ > 0. So R = r̄−σZ has argument in [arg σ−π, 0], and 1/R ∈ 𝒞.
 - So Z_v ∈ 𝒞 and Z stays in 𝒞. Also Im S = Im(σZ) is nondecreasing. It is positive as soon as A has acted, so R ≠ 0 and the solution exists at all labels.
 - Hence f = w/σ = Z_v satisfies Im f ≥ 0 and Im(σf) ≥ 0 in the upper half-plane. For σ < 0, S ≤ 0 and R ≥ r̄ > 0, so f ≥ 0 is analytic there, and it is analytic on (0,σ*). By the theorem of Stieltjes and Krein f has the stated form. ∎
- *Check* (`dustcone.py`): 300 random cases with complex σ, no violation.
- The field does not have this stronger property: ALLORDER.md 7.2, and e^{σl} in Theorem 1 is not a Pick function. (B) contains both cases.

3.5 **Tests of (B) for the field [NUMERICAL]** (`hank.py`). Smallest eigenvalue of the Hankel matrices (m_{i+j}) and (m_{i+j+1}), sizes 2 and 3, scaled to unit diagonal, with c₁ to c₆.
- 15 of 16 data: all four matrices are positive at arrival and at all tested labels, on 481 rays. Most values agree with 241 rays to 1 % (larger differences near the cut in "pulse", "two pulses", "step"). Example at arrival, h = v: 0.357, 0.0965, 0.213, 0.0432.
- "Thin shell" is not resolved at interior labels (strongly negative values without convergence). At arrival its values are positive on 481 rays.
- *Search* (`advB.py`, labels y ≥ 0.1, 18 searches, three families; `advslow.py`, slow data, all labels, 3 searches). Smallest values on the finest grid (641 or 1921 rays):

| matrix | y ≥ 0.1 | slow data, all labels |
|---|---|---|
| (m_{i+j}), size 2 | 0.085 | 8.8e−3 |
| (m_{i+j+1}), size 2 | 0.055 | 1.5e−3 |
| (m_{i+j}), size 3 | 0.0084 | 2.9e−4 |

- Five of the six searches for size 3 gave negative values on 161 rays, and two of them on 321 rays (−0.006 and −0.004). All six are positive on 641 rays. The size 3 values are not converged.
- The minima lie at the smallest y that is allowed. There μ can be close to one point mass, and the eigenvalue tends to 0. So there is no uniform margin.
- Dust, 1500 random cases (`dust.py`): smallest values 0.42, 0.096, 0.23, 0.040.
- *Limits.* Only orders up to 6 were tested, and the searches are short (25 to 60 seconds each).

3.6 **Attempts at a proof of (B) for y > 0, first failing line.**
- *Integration in y.* w_y = λ·C(y)·(g−ḡ)/r with C = e^{−K(y,y)}. The factors λ and C have negative first coefficients. w_y itself does not have the positivity (LINECONVEX.md 6.1). So the sign appears only after integration over y.
- *Closure.* Sums and positive integrals keep (B). Products do not: if f₁ = w₁/σ and f₂ = w₂/σ satisfy it, then w₁w₂/σ = σf₁f₂ is negative for σ < 0. So an iteration in the style of a branching process with positive terms proves c_n ≥ 0 for dust, but not (B).
- *Complex σ, the method of 3.4.* For the field g = exp(σ·…) rotates without bound, so no cone is invariant. This is consistent with the failure of the Pick property.

## 4. Structures that were proposed

4.1 **Central proper time.** Let u = ∫₀^yC dy′ (proper time at the center). Then K_u = (g−ḡ)/r and r_u = −ḡ, and C is gone.
- The second coefficient at fixed u is at least the one at fixed y: the change is d₁∂_yc₁ with d₁ ≥ 0 and ∂_yc₁ ≥ 0. PROVED.
- **The third coefficient can be negative [REFUTED, NUMERICAL]** (`gauge.py`). Minimizer "cos", u = 0.6833, v = 0.75: c₃ = −2.25e−7 and −2.09e−7 (241 and 481 rays), while c₃ = +6.5e−7 at fixed y. Independent check without series, 20 nonlinear runs and a polynomial fit, at the nearest even ray (`gaugechk2.py`): −2.19e−7 and −2.17e−7 (481 and 961 rays). Also negative for the minimizer "last" (both grids).
- So the central lapse is not only an obstacle. At fixed label y its decrease is needed for the positivity at higher order.
- The ordering at fixed u is weaker than the ordering at fixed y, since y(u;s) increases if K(y,y) does. The supremum over all rays is the same in both descriptions. So a proof at fixed u is sufficient for Section 6.

4.2 **Gibbs variational principle.** K(V,V) = sup_ρ{∫Aρ dr − ∫ρ log(Vρ)dr} over probability densities on [0,V]. PROVED (standard, with e^K = mean of e^A).
- *What it gives.* κ = ∫ρ*·s∂_sA dr with ρ* = e^A/∫e^A. For pure scaling A = s²A₁, K is a supremum of functions that are linear in s². So it is convex in s², and ½κ = K+T. This is a **partial proof**: it is the scaling part of RAYMEAN.md, Theorem 6.
- *First failing line with feedback.* One needs that A(r;s) is nondecreasing in s for each r, at least on average with ρ*. Pointwise this is false (4.3). On average it is κ ≥ 0 itself. The self-consistency condition is an evolution equation, not a stationarity condition of the same functional. So the envelope argument gives no information on the response.
- *Limit of the method.* A supremum of nondecreasing functions is nondecreasing. So any formula of this type at each ray is possible only if κ ≥ 0 on every ray.

4.3 **Focusing and Sturm comparison.** Let ℓ be the affine parameter on the ingoing ray, ℓ = 0 and dr/dℓ = 1 at the center. Raychaudhuri: r″ = −q r, q = φ_ℓ². The solution has dr/dℓ = e^{−A}.
- **Hence e^{K(V,V)} = V^{−1}∫₀^Ve^Adr = ℓ_V/V [PROVED].** The blueshift is the ratio of affine length to area radius. (Check: 0.7732 and 0.7732 for "two pulses", 0.99 of threshold.)
- **Exact response [PROVED].** κ = (V/(r′(ℓ_V)ℓ_V))·∫₀^{ℓ_V}r²(s∂_sq)(∫_ℓ^{ℓ_V}r^{−2}dℓ′)dℓ. *Proof.* (rδr′−r′δr)′ = −r²δq. So (δr/r)′ = −r^{−2}∫₀^ℓr²δq. At fixed V, δℓ_V = −δr/r′, and δK = δℓ_V/ℓ_V. ∎ The weight is positive. So Sturm comparison gives the ordering if q increases with s at each ℓ.
- *First failing line: s∂_sq ≥ 0.* It is false near each zero of φ_ℓ that moves with s. (Near a simple zero, q ≈ c(ℓ−ℓ₀(s))² and ∂_sq changes sign.) In area radius it fails for 7 of 10 data at 0.95 of threshold (`sturm.py`). For h = v and h = v³ it holds.
- *Integrated form: s∂_sA(r) ≥ 0 at each radius r.* This is weaker and still gives κ ≥ 0. For arrival at V = 1 it holds for all 10 data, for r/V ≥ 0.03: the smallest value of s∂_sA/A is 0.89. **It is false in general.** Near the center A ≈ ½r²(dφ_c/dV)², and the stationary points of the central field φ_c move with s. "Two pulses", 0.9 of threshold, V = 0.5567: s∂_sA/A = −17.0 and −16.3 at r/V = 0.02 (401 and 801 rays). V = 0.5667: −4.18 and −4.16 at r/V = 0.05. On these rays κ/K = 4.27 and 4.24, because the center has almost no weight in ρ* (`sturm4.py`).
- *Two directions.* The outgoing equation gives g by the same rule with the field on the cone. On the first cone its potential is s² times a fixed function, so the comparison holds there. On later cones the zeros move, and the same line fails.

## 5. Can K decrease in s on a late ray?

5.1 **Charge law [PROVED].** The wave equation is (r²φ_y)_v + (r²φ_v)_y = 0. It is the conservation law of the shift φ → φ + const. Integrate over the triangle; the center gives no term since r = 0:
 ∫₀^Vr²φ_y(y,V)dy = ∫₀^Vr²φ_v(0,v)dv, that is ∫₀^Vrζ dr = −∫₀^Vrθ₀dr.
- For data s·h the right side is s times a constant. So the change of the ray data beyond scaling has zero moment: ∫₀^Vr(s∂_sζ−ζ)dr = 0, with ∂_s at fixed r.
- *Check* (`chk.py`): 0.489292 and 0.489294 for h = v at 0.99 of threshold, 801 rays.
- I did not find this law in the project notes. No literature search was made. It is an elementary identity.

5.2 **The idea that was tested.** LINECONVEX.md 4.4 treats a nearly critical core as an extra mass only. The core also sends out a wave. With ε = 1−s/s*, its linear effect on a later ray has the size ε^{2γ}·(field difference c between outer region and core), the same power as the mass effect, and its sign alternates in log ε. For large c this would give κ < 0 on late rays, for arbitrarily small ε. It would refute the ordering, (L), and (B).

5.3 **Result: the linear effect cancels at leading order.**
- *Reason [FORMAL].* In flat space the linear effect on a distant ray is proportional to the time integral of the outgoing wave rφ. The charge law fixes this integral by the ingoing data. So it has no term ε^{2γ}.
- *Test* (`odd.py`): outer field with logarithmic slope x from the core outward. P = −∂K/∂ε·ε^{1−2γ}·z², with only the core amplitude varied, and z = distance of the ray. The odd part under x → −x, for x = 0.1, z = 10³, ε = 10^{−4.5}, 10^{−5.5}, …, 10^{−8.5}: −0.169, −0.089, −0.014, −0.000, 0.000. The even part stays at 4.1. For x = 0 it is 3.65, with a variation below 0.4 %.
- So a nearly critical core acts on distant rays like an added positive mass. This supports the untested point 8.4 of LINECONVEX.md.
- For steep outer fields (x = 0.4 to 0.8, c up to 7.6) the variation with ε is larger (up to about 45 % of the maximum), but P > 0 for all ε, x, and rays computed on resolved grids (`far.py`). Runs with outer scale 3·10⁶ and larger on 1201 rays gave negative values. They are truncation errors: the noise falls by about 20 per refinement (`noise.py`). I do not use them.

5.4 **Optimizer** (`opt2.py`): 9 parameters of the outer data, outer scales 30, 300, 1000, amplitudes 1−s/s* = 10^{−4.5} to 10^{−9}, true κ on the line s·h, all rays outside the core with K < 0.7. Three runs of about 700 to 1100 steps on 501 rays. The smallest value of (min over ε)/(mean over ε) of κε^{0.252} is positive in each run: 0.0135, 0.0347, 0.19. The small values come from a late ray that approaches its own threshold, not from a change of sign. Three selected profiles on 801 and 1601 rays, ε from 0.1 to 10^{−10}, four rays each: κ > 0 always, and the grids agree (`chkopt.py`).
- An asymptotic fit objective (`opt3.py`) is not used as evidence: the fit does not separate the decaying part.

5.5 **Conclusion.** The suspected configuration gives no decrease of K. The exact law 5.1 explains why its most dangerous part is absent. This is not a proof of κ ≥ 0.

## 6. The supremum statement

6.1 **Definitions.** Domain [0,R]. D = {s > 0 : all rays v ≤ R arrive}, open. 𝒦(s) = sup_{v≤R}K(v,v;s) for s ∈ D. Since K_y ≥ 0, 𝒦 is also the supremum over all labels. The chain needs: **(S) D is an interval (0,s_R).** Assumption (X) of SHARP.md: at the first singular ray V, K(y,V) → ∞ as y → V.

6.2 **Theorem 3 [PROVED UNDER (X)].** Let F > 0 be continuous with ∫^∞dx/F = ∞ (for example F(x) = M(1+x)). Suppose that on each component (a,b) of D with a > 0, for s near a, κ(v,v;s) ≥ −F(𝒦(s)) at some ray v that attains the supremum 𝒦(s). Then D is an interval (0,s_R).
- *Proof.* Suppose that D has a component (a,b), a > 0. Then a ∉ D. Let V = v_*(a) ≤ R. For y < V, K(y,V;s) → K(y,V;a) as s ↓ a (ANALYTIC.md Theorem 1; ray V is regular with ∂_vr > 0 up to y, SHARP.md 2.3). So liminf 𝒦(s) ≥ K(y,V;a) for each y < V, and by (X) 𝒦(s) → ∞.
 - K(v,v;s) is C¹ in s and continuous in v on [0,R], locally uniformly in s ∈ (a,b). So 𝒦 is locally Lipschitz. Where it is differentiable, s𝒦′(s) = κ(v,v;s) at every maximizing ray v (envelope theorem). So s𝒦′ ≥ −F(𝒦) almost everywhere near a.
 - For a < s < s₁: ∫_{𝒦(s₁)}^{𝒦(s)}dx/F ≤ log(s₁/s) ≤ log(s₁/a). The left side tends to ∞ as s ↓ a. Contradiction. ∎
- The condition is weaker than κ ≥ 0 in three ways: only a worst ray, only large 𝒦, and a negative lower bound is allowed.
- (S) alone gives star-shapedness about 0. The rate (E) is still needed where SHARP.md Theorem 1 uses it.

6.3 **Numerical status** (`worst.py`, 601 rays, 15 data, up to 0.999 of threshold). On the worst ray κ/(2(e^K−1)) increases with s in all cases: 1.02 to 1.05 at 0.3 of threshold, 1.6 to 2.4 at 0.9, 3.3 to 6.6 at 0.99, and 4.9 to 21 at 0.999. Over all rays the minimum is 1.00 to 1.06, at rays near the center. (The uniform grids are coarse for the value at 0.999 at the last ray.) So **the supremum statement has a large and growing margin, and the statement for all rays has none.** No line was found where the first holds and κ < 0 on another ray.

6.4 **Is it easier to prove? Not by the methods tried.**
- *Worst ray condition.* If the maximum is at an interior ray V, then ∂_v[K(v,v)] = 0 at V. By dilation this is DK(h)[v·h′] = 0. The claim concerns DK(h)[h]. No relation between the two directions was found. This is the first failing line.
- *Bound of |κ|.* Near the known threshold κ ≈ 0.145/ε and K ≈ 0.145·log(1/ε) (RAYMEAN.md 20.4). So κ ~ e^{6.9K}, and an upper bound of |κ| can never satisfy the condition on F. Only the sign can.
- *Meaning near a threshold with one growing mode [FORMAL].* The condition says that the coefficient of the growing mode increases as s crosses the threshold from below. So it is a transversality statement at the boundary of D, and nothing is needed for weak data.

## 7. Attempts and first failing line

| attempt | first failing line | label |
|---|---|---|
| Integrate positivity in y | factors λ, C have negative first coefficients | fails, PROVED |
| Branching or renewal series with positive terms | works for dust; for the field C(y) and h_y = K_yθ have no sign | fails for the field |
| Central proper time | c₃ < 0 | REFUTED, NUMERICAL |
| Pick or Stieltjes function | ALLORDER.md 7.2; true for dust (3.4) | REFUTED for the field |
| (B) by closure | products leave the class | fails, PROVED |
| Gibbs principle with feedback | s∂_sA(r) ≥ 0 at each r | REFUTED |
| Sturm comparison | s∂_sφ_ℓ² ≥ 0 at each ℓ | REFUTED |
| Counterexample by a nearly critical core | linear effect of the wave cancels by the charge law | no counterexample |
| Worst ray | no relation of DK[v·h′] = 0 to DK[h] | OPEN |

## 8. Next steps

- 8.1 Test (B) at order 8 to 12 in higher precision, and with longer searches at interior labels. A violation would remove the candidate at low cost.
- 8.2 Prove m₀m₂ ≥ m₁², that is c₁c₃ ≥ ½c₂², at arrival. It is a sixth-order statement and the constant ½ appears to be sharp near the first cone. At arrival the margin is large (c₁c₃/c₂² ≥ 1.19 for all data in 2.1).
- 8.3 Use the charge law in (7.3) of ORDER2.md: the unknown s∂_sζ − ζ has zero moment against r. One free multiple of r can therefore be subtracted from the weight in the cross term.
- 8.4 Prove the condition of Theorem 3 near one known threshold solution (sign of the coefficient of the growing mode).

## 9. Not checked

- 9.1 No second reader. Read first: 3.4, 5.1, 6.2.
- 9.2 (X) is used as cited in SHARP.md.
- 9.3 All searches are local and short. The family "steps" was not used in the Hankel searches of 3.5.
- 9.4 The exponent in 5.2 and the cancellation in 5.3 are formal. The numerical support is for one core profile.
- 9.5 No literature search was made. No novelty is claimed.

## 10. Files (`posrep/`, below 1 MB, run inside after `. ../refcode/env.sh` with `$PY`)

taylor.py (2.1), advc.py, advc_f.py, stepref.py (2.4), hank.py, advB.py, advslow.py, dust.py, dustcone.py (3), gauge.py, gaugeloc.py, gaugechk2.py (4.1), chk.py, sturm.py, sturm3.py, sturm4.py (4.3, 5.1), kick.py, slow.py, coef.py, coef2.py, odd.py, noise.py, far.py, opt2.py, opt3.py, chkopt.py (5), worst.py (6.3), logs. sturm2.py is a scan that found nothing.

---

# Continuation, 2026-12-30: high orders, the sixth-order inequality, the charge law, and a path measure

Same labels and notation. m_k = k!·c_{k+1}. (B) is the representation w/σ = ∫e^{σl}dμ(l), μ ≥ 0.

| no. | statement | label |
|---|---|---|
| 11.a | For polynomial data all c_n(y,v) are polynomials with rational coefficients. So Hankel tests are exact. | PROVED (12.1) |
| 11.b | (B) passed all tests at orders 6 to 14. No violation. | exact at finitely many labels for polynomial data; NUMERICAL for the other data (12) |
| 11.c | Closed form of the sixth-order coefficient W₆ = c₃ at arrival. | PROVED, checked exactly (13.1) |
| 11.d | **c₁c₃ > ½c₂² at arrival for every nonconstant polynomial h of degree ≤ 6.** Also c₁²c₄ > c₂³/6 and c₂c₄ > (2/3)c₃² for degree ≤ 4. | PROVED, exact computer certificate (13.2) |
| 11.e | c₁c₃ ≥ ½c₂² at arrival for all C¹ data. Smallest value found: c₁c₃/c₂² = 0.956. | OPEN |
| 11.f | It follows from an inequality on one cone, (13.4). That inequality has margin 1.34 in the search. The same statement for c₂ alone has margin 0.06 in the same family. | implication PROVED; (13.4) NUMERICAL |
| 11.g | The feedback term is a covariance: ½κ−K−T = ∫(ζΦ/r − cr)η dr for **every** constant c. | PROVED (14) |
| 11.h | The change η of the ray data beyond scaling has both signs, or it is zero. If it changes sign once in the right direction, then ½κ ≥ K+T. | PROVED (14) |
| 11.i | The natural path measure on later cones reproduces c₁ and c₂ but not c₃, and it is not supported in l ≥ 0. | first failing line, NUMERICAL and exact (15) |

**Plain meaning.** We tried to refute the exponential formula with much higher precision, and it survived. Its first new consequence at third order is now a theorem for all polynomial profiles up to degree 6. The general proof is reduced to one inequality on a single cone. The simplest probabilistic model for the formula on later cones fails at the third coefficient.

## 12. High-order test of (B)

12.1 **Exact engine** (`exactser.py`). Let x = v−y and (Mf)(y,x) = ∫₀¹f(y,τx)dτ. For polynomial h, M maps polynomials to polynomials, ρ = Mλ has constant term 1 in σ, θ is divisible by x, and θ²gλ by x². So each order of K and h is a polynomial in (y,x). All divisions are exact (asserted by the program). It reproduces 37/17280 (h = v) and 4073/729000 (h = v²) of W4_PROOF.md. For h = v order 12 needs 0.01 seconds.

12.2 **Polynomial data [exact arithmetic]** (`exacthank.py`, `exactrand.py`). All leading minors of (m_{i+j}) and (m_{i+j+1}), at arrival and at 120 rational labels:

| h | order | largest matrix | nonpositive minors |
|---|---|---|---|
| v | 14 | 7 | none |
| v², v³, 1−(1−v)³, T₃(2v−1) | 12 | 6 | none |
| T₅(2v−1) | 9 | 5 | none |
| v⁸, 1−(1−v)⁶ | 8 | 4 | none |
| T₈(2v−1) | 7 | 4 | none |
| 1−(1−v)¹² | 6 | 3 | none |

- 76 random polynomials of degree 3 to 6, orders 6 to 10, 1064 labels with y/v from 1/1000 to 1: no violation. The time limit stopped the four other listed polynomials of the script.

12.3 **Other data** (`spec.py`, `hp2.py`). A spectral element version of the same hierarchy with 200-bit arithmetic. Check against 12.1: relative error 10⁻⁴⁸ when resolved. *Criterion:* two resolutions agree to 1 % in every c_n and to 10 % in every scaled pivot of the Hankel matrices.

| data | order | labels | converged | violations | status |
|---|---|---|---|---|---|
| "steps", found by the search for small c₁c₃/c₂² | 12 | 55 | 53 | none | converged; the other two labels are converged up to order 11 |
| "steps", found by the search for small c₁²c₄/c₂³ | 10 | 55 | 53 | none | converged; other two up to order 9 |
| thin shell at 0.99, width 0.004 | 9 | 67 | 45 | none | the 22 others are **not converged** at order 9 (4 to 9 orders are). They lie on rays that enter only the edge of the shell, or have y close to the shell |
| pulse exp(−((v−0.4)/0.1)²) | 12 | 74 | 70 | none | converged; the other four up to order 10 to 12 |
| sin 12v | 8 | 30 | 27 | none | other three up to order 7 or 8 |

- So the thin-shell datum, which was unresolved in 2.2, is now resolved at arrival and at two thirds of the labels. At arrival all pivots up to size 5 are positive.
- The first datum has c₁c₃/c₂² = 0.5094 at the smallest y used here, 0.0003. The value 0.506 of 2.4 is at y ≈ 2·10⁻⁵, which is not a label of this test.
- A first version of the spectral code gave large negative values. They did not converge. The cause was the division by r² near the center. I built the zeros of the integrand into the quadrature and compared two resolutions at fixed labels.

12.4 **Conclusion.** (B) is not refuted. The values at size 3 in 3.5, which were not converged, are replaced by this section.

## 13. The inequality c₁c₃ ≥ ½c₂² at arrival

13.1 **Closed form of c₃ [PROVED].** Let x ∈ [0,1] on the cone, P = ∫₀^xθ², 𝖠 = ∫₀^xθ²dx′/x′, and ā = ∫₀¹𝖠. Put
 k₂ = P/x², k₄ = x^{−2}[∫₀^x𝖠θ² − āP], k₆ = x^{−2}[½∫₀^x𝖠²θ² − ā∫₀^x𝖠θ² + (ā² − ½∫₀¹𝖠²)P],
 X₃ = −(∫_x^1k₂)h_x + k₂θ, X₅ = −(∫_x^1k₄)h_x + k₄θ.
Let W_{2n} = c_n at arrival, and h_a(x) = h(1−(1−x)a), the restriction of h to [1−a,1]. Then
 (13.1) W₄(h) = ∫₀¹[k₄ − k₂W₂ + DW₂[X₃]](h_a)da/a,
 (13.2) **W₆(h) = ∫₀¹[k₆ − k₄W₂ − k₂W₄ + DW₂[X₅] + DW₄[X₃]](h_a)da/a,** with k_i at x = 1.
- *Proof.* On the restarted cones h_s = X(h) and K_s = k(h) (ALLORDER.md 2.1). So λ(h) = e^{−∫k}, and DW[X] = −k(1−W). Expand in degree of h: X = X₁+X₃+X₅+…, X₁ = (1−x)h_x, k = k₂+k₄+k₆+…. X₁ generates h_a with a = e^{−s}. Integrate. The boundary term at a = 0 is zero. ∎
- *Exact check* (`w6.py`): (13.1) and (13.2) agree with 12.1 for h = v, v², v−3v². Example: W₆(v) = 2417/18144000.

13.2 **Theorem 4 [PROVED, exact computer certificate]** (`certpoly.py`). For every nonconstant polynomial h of degree d, at arrival:

| inequality | degree d | boxes needed for the largest d |
|---|---|---|
| 2c₁c₃ > c₂² | 2 to 6 | 2032 |
| 6c₁²c₄ > c₂³ | 2 to 4 | 52 |
| 3c₂c₄ > 2c₃² | 2 to 4 | 82 |

- *Method.* c_n is a form of degree 2n in the d coefficients of h. The program finds it by exact rational interpolation and checks it at additional points. The three expressions are forms of even degree. They are positive on ℝ^d∖{0} if they are positive on the faces x_i = 1 of a cube. On each box all Bernstein coefficients are integers after scaling. If all are positive, the form is positive on the box. Otherwise the box is divided.
- Degree 1 is h = v, with c₁c₃/c₂² = 1.21. No smallness is used: c_n are the exact Taylor coefficients.
- Polynomials are dense, but the theorem covers a bounded degree only. So it does not give the inequality for all C¹ data.

13.3 **Size of the margin [NUMERICAL].** Smallest c₁c₃/c₂² at arrival: 1.060, 1.006, 0.957 for degrees 2, 3, 4 (`arrmin.py`), and 1.009, 0.988, 0.972, 0.956 in the four families of LINECONVEX.md, grids 161 to 1281 rays equal to four digits (`arradv.py`). The value needed is 0.5. Values below 1 show again that w is not a Pick function.

13.4 **Reduction to one cone.** Let Q = c₁c₃ − ½c₂², E = k₂(1) = ∫(h−mean)², and let r₄, r₆ be the brackets of (13.1), (13.2). Then −(d/ds)Q(h_a) = q(h_a) with
 (13.4) **q(h) := E·c₃ + c₁r₆ − c₂r₄ ≥ 0 for all h.**
- (13.4) implies c₁c₃ ≥ ½c₂² for all data, since Q(h_a) → 0 for a → 0. PROVED.
- Smallest q/(E·c₃) in the searches: 1.38 (polynomials, `mono.py`), 1.34 and 1.57 (13 logarithmic scales at the last ray, `monolog.py`, 201 to 801 rays equal to four digits). In the last family the analogous number for c₂ alone, r₄/(E·c₁), goes down to 0.063. It is known that this one can be negative (ORDER_PROOF.md 6.4).
- So, in these tests, the third-order inequality has a good margin on each cone without an exchange of cones. This was not the case for W₄ ≥ 0.

13.5 **Attempt with the method of W4_PROOF.md, first failing line.**
- c₁, c₂, and W₄ are double integrals of forms in the local variables (U,b,p,ε,m,σ₀,σ₁) of W4_PROOF.md 4.3. The term DW₄[X₃] in r₆ contains the derivative of (2.6) of that file in the direction X₃. X₃ contains h_x and ∫_x^1k₂, a tail integral.
- After integration by parts it is an integral over three nested distances. The storage function would have to be a form of degree 8 in the running integrals at three distances, not in one variable d. **No finite list of local variables that closes was found. This is the first failing line.** I did not set up a semidefinite program for it.

## 14. The charge law in the feedback term

14.1 **Setting.** On the ray V: Φ(r) = ∫_r^Ve^A/∫₀^Ve^A and η = s∂_sζ − ζ at fixed r. By RAYMEAN.md 1.2 and ORDER2.md 7.2 the gap is the cross term: ½κ−K−T = X. From K = log mean e^A and A = ∫ζ²dr/r:
 X = ∫₀^V(ζΦ/r)η dr. This is (7.3) of ORDER2.md in a shorter form.

14.2 **Theorem 5 [PROVED].** Let p = ζΦ/r². The charge law gives ∫₀^Vrη dr = 0. Hence:
- (i) X = ∫₀^V(p−c)η r dr for every constant c. So **X is the covariance of p and η with respect to r dr**.
- (ii) If η is not zero, it takes both signs. So no proof of X ≥ 0 can use a comparison in which the ray data grow faster (or slower) than by scaling at all radii.
- (iii) If η changes sign only at r₀, and (p−p(r₀))η ≥ 0 on the ray, then X ≥ 0, that is ½κ ≥ K+T, and so κ ≥ 2K.
- (iv) abs(X) ≤ min_c‖ζΦ/r − cr‖·‖η‖ in L²(dr).
- *Proof.* (ii): r > 0. (iii): take c = p(r₀) in (i). ∎

14.3 **Tests [NUMERICAL]** (`cross.py`, 401 and 801 rays, amplitudes 0.3 and 0.9 of threshold, 10 data). X and the gap agree to 0.6 % at 0.3 and 0.1 % at 0.9.

| h | sign changes of η | hypothesis of (iii) | cosine of the angle between ζΦ/r−cr and η, at 0.3 and 0.9 |
|---|---|---|---|
| v, v³ | 1 | holds | 0.77 and 0.89; 0.89 and 0.89 |
| 1−(1−v)⁶ | 2 | – | 0.75, 0.47 |
| 1−(1−v)¹² | 2 | – | 0.49, 0.31 |
| pulse | 3 | – | 0.21, 0.20 |
| two pulses, opposite | 6 | – | 0.14, 0.19 |
| cos 4πv, sin 12v | 4 or 5 | – | 0.24 to 0.46 |

14.4 **What it gives for RAYMEAN.md.** The feedback term is not a term of unknown size with a positive average. It is a pure covariance, and one free constant can be removed. For data with one sign change this explains the sign. **First failing line for general data:** η has several sign changes, and one linear constraint fixes only one constant. In oscillating data the correction with c removes only 0 to 2 % of ‖ζΦ/r‖².
- The hypothesis of (iii) is checked numerically for v and v³. It is not proved from the initial data.

## 15. A measure on paths for later cones

15.1 **Candidate.** A path is a triple (u,t,l): a cone u ≤ y, a point t on it, and a level l between L_u(t) and L_u(v), where L_u(x) = ∫_u^xθ_u²dw/(w−u) with θ_u = h − mean of h on [u,x]. The weight is du dt dl/(v−u)².
- *Naive exponent:* l. This is Theorem 1 on each cone.
- *Path exponent:* Λ = l + Ξ + β. Ξ = 2·mean_{[u,v]}c₁(u,·) − c₁(u,u) − c₁(u,t) − c₁(u,v) is the effect of the radii and of the central lapse, with c₁(u,x) = ∫₀^uq(u′,x)du′. So each earlier cone u′ contributes one factor exp(σ·[…]). β = (L¹(v)−L¹(t))/(L_u(v)−L_u(t)) is the change of the profile by the earlier cones, L¹ = coefficient of σ in L_u.
- μ_path = image of the weight under Λ. By construction ∫dμ_path = c₁ and ∫l dμ_path = c₂. PROVED (first-order expansion of w_y/σ = λ(y,v)C r^{−2}∫dt λ(y,t)∫_{L(t)}^{L(v)}e^{σl}dl). The test is the second moment against 2c₃.

15.2 **Moments** (`path.py`; exact values from 12.1). Parts of c₂ and quotients, target v = 1:

| h | y | c₂: naive + geometry + profile | second moment / 2c₃: naive | path | mass with Λ < 0 |
|---|---|---|---|---|---|
| v | 0.05 | 0.986 − 0.011 + 0.025 | 0.946 | 0.968 | 0 |
| v | 1 | 0.730 − 0.236 + 0.507 | 0.349 | 0.490 | 0 |
| v³ | 1 | 0.516 − 0.394 + 0.878 | 0.140 | 0.450 | 0 |
| v⁸ | 0.5 | 1.136 − 0.572 + 0.435 | 1.182 | 0.964 | 0.040 |
| v⁸ | 1 | 0.400 − 0.559 + 1.159 | 0.068 | 0.523 | 0.012 |
| 1−(1−v)³ | 1 | 1.038 − 0.059 + 0.021 | 0.736 | 0.808 | 0.114 |

15.3 **First failing lines.**
- *"Later cones only add positive exponents to the naive measure."* False: for h = v⁸, c₂ − (naive) < 0 at (½,1) and (¼,1), exact arithmetic (`pathx.py`).
- *"μ_path is supported in l ≥ 0."* False: up to 11 % of the mass has Λ < 0. The geometric part Ξ is negative in most cases, because of the central lapse.
- *"μ_path = μ."* False: the second moment is 0.45 to 0.97 of the exact one in most cases.
- *"The true exponent of a path is random with conditional mean Λ."* This would explain values below 1. By Jensen it requires path ≤ exact in the second moment. **It is false**: for v⁸ the quotient is 1.0013, 1.0033, 1.0062 at y = 0.02, 0.05, 0.1, stable under refinement of the quadrature by a factor of 16.
- So the correct weight on paths is not the product weight du dt dl/(v−u)². The reflection at the center enters through e^{−K(u,u)}, which gives negative exponents. A positive measure must combine this factor with the profile change before the image is taken. I have no such combination.

## 16. Next steps

- 16.1 Prove (13.4). It is the cleanest open inequality here, with a numerical margin of 1.3.
- 16.2 Extend the certificate to degree 7 and 8, and use the certified forms to look for a sum-of-squares pattern in d.
- 16.3 Prove the hypothesis of Theorem 5 (iii) for monotone data at fourth order, where η is explicit (h₃ of W4_PROOF.md 2.2).
- 16.4 More charge laws: for each solution χ of the wave equation on the same background, r²(χφ_y−φχ_y) gives a law. Only χ = 1 is explicit. A second explicit χ would remove a second constant.

## 17. Not checked in this part

- 17.1 No second reader. Read first: 13.1, 13.2, 14.2.
- 17.2 The certificate depends on `certpoly.py` and on the exact arithmetic of python-flint.
- 17.3 The Hankel tests cover finitely many labels and orders. Positivity between the labels is not certified.
- 17.4 No literature search. No novelty is claimed.

## 18. Files of this part (`posrep/`)

exactser.py, exacthank.py, exactrand.py (12.1, 12.2), spec.py, hp2.py, getx.py, stepx.json (12.3), w6.py, certpoly.py, arrmin.py, arradv.py, mono.py, monolog.py (13), cross.py (14), path.py, pathx.py (15), logs h_*.log, er*.log, cert*.log. The libraries were deleted. To restore: `uv pip install --python $PY --target lib gmpy2 python-flint`.
