# Three further devices for the amplitude ordering: homotopy, dual form, dimension (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. Data s·h. Notation of LINECONVEX.md: label (y,v), λ = ∂_v r = e^{−K}, w = 1 − λ, κ = s∂_sK, σ = s², ν = −∂_y r, a = μ/(1−μ), D = σ∂_σ.
- **(E)** κ ≥ 2(e^K−1), the target. Equivalent: DK ≥ e^K−1, or Dw ≥ w.
- **(L)** log w is convex in log s. (L) implies (E).
- **(P)** all Taylor coefficients of w in σ are ≥ 0. (P) implies (L).
- Margin **M = [κ/(e^K−1) − 2]/(2w)**. (E) ⇔ M ≥ 0. For s → 0, M → W₄/W₂².

Labels: PROVED (argument given here), NUMERICAL (double precision, not certified), REFUTED, FORMAL (a step is not justified). One author, no second reader. Files: `devices/`.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | (E) for the scalar field at all labels and any strength. | **OPEN** |
| 1.2 | **Theorem 1 (coupling homotopy).** Multiply K_y by f ∈ [0,1]. f = 0 is the free field on flat space, f = 1 is the field equations. For each datum and **each** amplitude bound s₁ there is f₀ > 0 such that (L) holds strictly for 0 < f ≤ f₀ at all labels, arrival included. f₀ is not explicit. | PROVED (3) |
| 1.3 | **Theorem 2.** In weak fields the same homotopy works on the **whole** interval. W₄(f) = f·[(1−f)a₄ + f·W₄(1)] with a₄ > 0. So (E) holds for 0 < s < s₀(h), with one s₀ for all f ∈ (0,1]. | PROVED, given SQRTS.md Theorem 1 and W4_PROOF.md Theorem A (3) |
| 1.4 | **Reflection homotopy.** Multiply the scattering terms by ε. This is an exact Einstein–matter system for every ε. ε = 1 is the scalar field. | PROVED (2) |
| 1.5 | At ε = 0 (null dust) the solution ends when the first matter reaches the center. So this homotopy, and a mixture of dust and field, has no starting point at arrival. | PROVED (2.4) |
| 1.6 | **Theorem 3 (null dust, data scaled on a finite cone).** (P) holds at any strength. LINECONVEX.md 3.3 uses another amplitude, see 2.5. | PROVED (2.5) |
| 1.7 | **Theorem 4.** If the field is constant for v < V₁, then for labels y ≤ y₁ < V₁ (L) holds strictly for 0 ≤ ε ≤ ε₀. ε₀ depends on the datum and on s₁. It is not explicit. | PROVED (2.6) |
| 1.8 | No maximum principle at the first zero of the margin. | first failing line: 4 |
| 1.9 | The limit ε → 0+ with X² ~ ε is solvable: λ² = 1 − s²/s*² at arrival. (E) and (P) hold there. | FORMAL; static case NUMERICAL (2.7) |
| 1.10 | **Dimension 3 without cosmological constant is solvable: K = 0 and the field equation is linear.** For D = 3+η, K = η·K₁ + O(η²), and K₁ has only positive Taylor coefficients in σ. | leading term PROVED; the remainder needs smooth dependence on D (6.2) |
| 1.11 | **In high dimension the ordering is false, already in weak fields.** For D = 20 there is an explicit polynomial datum with W₄ < 0, and even K₄ < 0. At the interior label (7/10, 1) the same holds for D = 18. | REFUTED for D = 18, 20, 50, exact rational arithmetic (6.4) |
| 1.12 | For 3.05 ≤ D ≤ 16 no negative W₄ was found among data φ_v of degree ≤ 5. So the sign of W₄ in D = 4 depends on the dimension, and a proof of (E) must use D = 4. | NUMERICAL (6.3); consequence PROVED from 1.11 |
| 1.13 | Dual form on the ray (Gibbs variational principle): it is **equivalent** to (G) of RAYMEAN.md, not a new route. | PROVED (5.1) |
| 1.14 | Dual form with a comparison solution: the map K ↦ (right side) does not preserve order, and the defect has no pointwise sign. | PROVED; NUMERICAL (5.2, 5.3) |
| 1.15 | The defect **integrated in y** is ≥ 0 in all tests. This is a new candidate, and it is proved in weak fields. | NUMERICAL, OPEN (5.4) |
| 1.16 | No violation of (E) along the coupling and reflection families, nor at finite amplitude for D ≤ 6. | NUMERICAL (2.8, 3.5, 6.5) |

1.17 **Plain meaning.** The ordering holds when gravity acts only weakly on the wave, for waves of any size. It also holds for any gravity strength when the waves are small. The missing part is waves of finite size with full gravity. Nothing in the numerical path between the two shows a sign change. But no argument was found that carries the sign along the path. The dimension gives a warning: in 20 dimensions the same statement is false. So an argument that would work in every dimension cannot be correct.

## 2. Homotopy (a): the reflection coefficient

2.1 **The family.** Put X = rφ_v and Z = rφ_y for the scalar field (ε = 1). Then X_y = −λZ/r and Z_v = νX/r. Define the model M_ε by

 (2.1) X_y = −ελZ/r, Z_v = ενX/r, λ_y = −λaν/r, ν_v = λaν/r,
 (2.2) ∂_v log c = X²/(rλ), c = ν/(1−μ); ∂_y log(λ/(1−μ)) = −Z²/(rν).

2.2 **Consistency [PROVED].** Impose the first equation of (2.2) on all cones. Let 𝒟 be the defect of the second equation. Differentiation gives 𝒟_v = −λ(1+a)𝒟/r. The matter terms are 2XX_y/(rλ) + 2ZZ_v/(rν) = −2εXZ/r² + 2εXZ/r² = 0, and the other terms cancel for every ε. 𝒟 = 0 at the center by regularity, so 𝒟 = 0. ∎
- So M_ε is an Einstein–matter system with T_uv = 0. The angular pressure is ε times the expression of the scalar field.
- *Meaning.* In flat space (2.1) is the radial wave equation in 2+2ε space-time dimensions. Gravity stays four-dimensional. ε = 0 means no scattering: two free null dusts.
- *More general.* Replace λ_y by −ηλaν/r and X²/(rλ) by X²/(r^ηλ), and the same for Z. The system is consistent for all real (η, ε). The proof is the same calculation with X̂ = r^{(1−η)/2}X. The scalar field in D dimensions is η = D−3, ε = (D−2)/2.

2.3 **What the three proposed choices give.**

| choice | closed and consistent | (E) at the start | verdict |
|---|---|---|---|
| (a) ε on the scattering | yes, for all ε > 0 with a regular center; ε = 0 only before arrival | PROVED before arrival (2.5) | useful |
| (b) mixture of dust and field | yes before the dust arrives. After that no regular center (2.4) | same | gives no more than (a) |
| (c) ε on the negative term of LOCALV.md (3.1) | no. It is an algebraic interpolation of an inequality and not a model | yes | tautological: the largest admissible ε is the quotient of the two sides of (3.3) there, 2.0 to 2.2 on the three rows of its table 3.3 |

2.4 **Dust at the center [PROVED].** Let the ingoing flux X² = F(v) be continuous with F(y) > 0, and let λ be continuous and positive on the cone y. Then r ≤ C(v−y), so ∫_y F/(rλ)dv = ∞ and c = ∞. No cone with a regular center exists. ∎ For the field X = O(r^ε), so the integral is of size 1/(2ε).

2.5 **Theorem 3 [PROVED].** Let ε = 0, X = 0 for v < V₁, and y ≤ V₁. Let the data be s·X₀ on the cone y = 0, with v = r there. Then (P) holds at each label, up to the first amplitude at which the ray is singular.
- *Correction of scope.* LINECONVEX.md 3.3 and ANALYTIC.md 4.4 write S_v = σA/(r̄−S), with the mass proportional to σ. This is the normalization of v at past null infinity. For data s·h on a finite cone the mass function is not linear in σ, and a₀ = g₀/ḡ₀ − 1 can have negative coefficients. Example: a₀ = tanh(σL/2) at v = 2t₀ behind a thin shell at t₀. So the old argument does not cover the data s·h. The statement survives with this proof.
- *Proof.* Without outgoing flux, 2m and λ/(1−μ) depend on v only. At y = 0, λ = 1. So 1−λ = a₀(v)(v−r)/r. Put R = v−r, so R_v = a₀R/(v−R) and R = y at v = V₁.
 - g₀ = e^{σL(v)}, L = ∫₀^vX₀²dr/r, and ḡ₀ is the mean of g₀ on [0,v]. Then (ḡ₀)_v = (g₀−ḡ₀)/v = a₀ḡ₀/v.
 - Write R = ḡ₀Y. The terms linear in Y cancel in part, and
 (2.3) Y_v = (g₀−ḡ₀)Y² / [v(v−ḡ₀Y)], Y(V₁) = y.
 - ḡ₀ and g₀−ḡ₀ = mean of (e^{σL(v)}−e^{σL(t)}) have coefficients ≥ 0, since L is nondecreasing. So the right side is a series in (σ,Y) with coefficients ≥ 0. By recursion Y, R, and w = R_v have coefficients ≥ 0. ∎
- *The first two coefficients of w are positive* where X₀ is not identically zero on [V₁,v]: the first is y(L−L̄)/(v−y). The second is at least y/(2(v−y))·mean(L(v)²−L(t)²).
- *Check* (`dustchk.py`): (2.3) and the code of M_ε at ε = 10⁻⁶ agree to 3·10⁻⁵ relative at v = 1. All coefficients of orders 1 to 8 are positive for a datum with two signs.

2.6 **Theorem 4 [PROVED].** Let X₀ be continuous, X₀ = 0 on [0,V₁], and not identically zero on [V₁,v₁] with v₁ > V₁. Let y₁ < V₁. Let s₁ be smaller than the first amplitude at which null dust has a singular ray at a label y ≤ y₁. Then there is ε₀ > 0 such that (L) holds strictly for M_ε, 0 ≤ ε ≤ ε₀, 0 < y ≤ y₁, v₁ ≤ v ≤ V, 0 < s ≤ s₁.
- *Proof.* For y ≤ y₁ the matter lies at r ≥ c > 0, and the center is flat with C = 1. So (2.1), (2.2) is a Volterra system with right sides that are analytic in the unknowns and in ε. The solution is holomorphic in (σ,ε) near [0,s₁²]×{0}. w/(yσ) depends continuously on ε and on the label, with all σ-derivatives, also for y → 0. At ε = 0 it is a series with coefficients ≥ 0 of which the first two are > 0 (2.5). So E[p] = (log p)′ + σ(log p)″ > 0 on a compact set (LINECONVEX.md 3.2). It stays positive for small ε. ∎
- By (2.1), Z = O(ε), so the change of X is O(ε²).
- *First failing line for an explicit ε₀:* the margin of dust has no positive lower bound that is uniform in the datum (many scales near the last ray, as in LINECONVEX.md 4.3).
- This is the class of LINECONVEX.md 7.2. (E) at ε = 1 is still open there.

2.7 **The limit ε → 0+ [FORMAL].** Take X² of size ε. The gravitational effect then lies in a layer near the center in the variable x = r^{2ε}. In this layer the solution is static to leading order, φ = ωt, and q = X²/(2ελ²) solves dq/d log x = q(1−2q). This gives
 (2.4) λ(y,v)² = 1 − 2α(1−ρ^{2ε}), 2α = s²X₀(v)²/ε, ρ = (v−y)/v.
- So λ is concave in σ, (P) holds, and λ² has a simple zero at the threshold. The margin is M = ½(1−2α)^{−1/2} at arrival. In weak fields M = ½.
- The law K = ½ log(1/(1−s²/s*²)) has the same rate ½ that RAYMEAN.md 20.2 finds numerically at ε = 1 for V < v_c. I have no argument that connects the two.
- *Check on the exact static solution* (`static.py`): K = 0.5457, 0.5482 and law 0.5567, 0.5515 for ε = 0.01, 0.003. The difference is O(ε).
- The evolution code does **not** resolve this layer for ε ≤ 0.1. With 201 rays, more than half of it lies inside the first cell. `eps0.log` must not be used as a test of (2.4).
- Not done: a proof of convergence, and an expansion in ε.

2.8 **Numerics along ε** (`fam.py`, `scan.py`, `core.py`).
- *Code.* `fam.py` integrates the family with parameters ε, η, and a factor f on K_y. It uses exact weights for powers of r and a complex step for κ. Second order. At ε = η = f = 1: W₄/W₂² = 1.23361 for h = v (exact 1.23333) and 0.92397 for h = v² (exact 0.92359) at 401 rays. K at one strong datum agrees with `refcode/ref.py` to 1·10⁻⁸ absolute (K = 0.0025).
- *Before arrival* (field constant for v < 0.4, labels y ≤ 0.4, four data, ε = 0.001 to 1.5, 0.03 to 0.99 of the threshold, 201 rays). The margin is positive and almost independent of ε. For three of the four data it falls slowly with ε, for example 0.2950, 0.2883, 0.2782 at ε = 0.001, 0.5, 1. The smallest value lies next to the corner y = v = V₁. It is a weak-field value, and it falls with the grid (0.40 at 101 rays, 0.30 at 201 rays). So the numbers are not converged, but the comparison between different ε is on the same grid.
- *At arrival* (six data, ε = 0.25 to 1). M at the last ray, s → 0, 201 rays:

| data | ε = 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|
| φ = v/2 | 0.827 | 1.000 | 1.125 | 1.233 |
| φ_v = 2v/3 | 0.718 | 0.794 | 0.857 | 0.924 |
| two pulses | 3.06 | 2.72 | 2.43 | 2.19 |
| rise at the last ray | 0.673 | 0.642 | 0.585 | 0.536 |

- So **the margin is not monotone in ε in one common direction**. All values are positive at 0.02, 0.5, 0.9, and 0.99 of the threshold, also at interior labels (smallest 0.30).

## 3. A second homotopy: the coupling

3.1 **The family.** Replace the equation of K by K_y = f·C(g−ḡ)/r, and keep h_y = K_yθ, λ = e^{−K}, r = ∫λ. For f = 1 these are the field equations. For f = 0, K = 0 and φ is the free wave on flat space. For 0 < f < 1 it is a closed system, but the constraints are not those of Einstein's equations. The dependence on f is polynomial at each order in σ.

3.2 **Theorem 1 [PROVED, with ANALYTIC.md Theorem 1].** Let h ∈ C¹([0,V]) be nonconstant on [0,v₁], and let s₁ < ∞. There is f₀ > 0 such that for 0 < f ≤ f₀ the solution is regular for 0 ≤ s ≤ s₁, and (L), (R), and strict (E) hold for 0 < s ≤ s₁, 0 < y ≤ v, v₁ ≤ v ≤ V.
- *Proof.* The proof of ANALYTIC.md Theorem 1 applies with f as an additional complex parameter. At f = 0 the solution K = 0, h = h₀(v) exists for every amplitude. So K is holomorphic in (σ,f) near [0,s₁²]×{0}, and K = fK₁ + O(f²) with
 (3.1) K₁(y,v) = ∫₀^y(v−u)^{−1}·mean_t[e^{σL(u,v)} − e^{σL(u,t)}]du, L(u,v) = ∫_u^vθ_u²dw/(w−u), θ_u = h − mean of h on [u,w], t uniform on [u,v].
 - L(u,·) is nondecreasing. So all Taylor coefficients of K₁ in σ are ≥ 0. For u near 0 they are > 0 when v ≥ v₁.
 - w/(fyσ) → K₁/(yσ) uniformly on the labels, with all σ-derivatives, also for y → 0. The limit is a power series with positive coefficients. So E[p] > 0 on a compact set, and this persists for small f. ∎
- This is the first statement here at arrival and at any strength. The first cone (LINECONVEX.md 3.1) is the special case y → 0.

3.3 **Theorem 2 [PROVED, given SQRTS.md Theorem 1 and W4_PROOF.md Theorem A].** W₄(f) = fa₄ + f²b₄ with
 a₄ = ½∫₀^y(v−u)^{−1}mean_t[L(u,v)² − L(u,t)²]du > 0. Hence W₄(f) = f[(1−f)a₄ + fW₄(1)] > 0 for 0 < f ≤ 1.
- *Proof.* At order σ² each term of w contains at most two factors K, and K is of order fσ. The term with one factor f is the σ² part of fK₁. At f = 1, W₄(1) > 0 at every label. ∎
- *Uniform amplitude.* w/f is holomorphic in (σ,f) near {0}×[0,1], and W₄(f)/f is bounded below on [0,1]. So (E) holds for 0 < s < s₀ with one s₀(h,y,v) for all f ∈ (0,1].
- W₄/W₂² = a₄/(fk²) + b₄/k², k = W₂/f. So in weak fields **the margin decreases strictly in f**. The scalar field f = 1 is the worst member of the family.

3.4 **Why f₀ is not uniform in the datum.** The first-order gain is ½σ²∫L²/ρ dρ, and the second-order loss contains ½(∫L/ρ dρ)²f²σ². The quotient of the two integrals has no positive lower bound, because L can be spread over many scales. This is the first failing line for an explicit f₀ at finite strength. In weak fields the other second-order terms repair it, which is W₄(1) > 0.

3.5 **Numerics** (`coup201.log`, 201 rays). Six data, f = 0.25, 0.5, 0.75, 1. The amplitude is a fixed fraction of the threshold of each model.

| data, last ray, s → 0 | f = 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|
| φ = v/2 | 3.933 | 2.133 | 1.533 | 1.233 |
| rise at the last ray | 1.179 | 0.750 | 0.608 | 0.536 |
| smallest value over all labels, step | 1.143 | 0.639 | 0.419 | 0.299 |

- The first row fits 0.900/f + 0.333, as 3.3 requires.
- At 0.5, 0.9, and 0.99 of the threshold the smallest margin over all labels also decreases in f for all six data, and it is positive. The smallest margin at f = 1 grows slightly with the amplitude.

## 4. The continuity argument: what a first zero looks like

4.1 Let 𝓔 = Dw − w, and suppose that along a homotopy 𝓔 ≥ 0 up to a first parameter value, where 𝓔 = 0 at an interior label with amplitude s₀ > 0. Then 𝓔_y = 𝓔_v = 𝓔_σ = 0 there. From w_y = λK_y,
 (4.1) 𝓔_y = λK_y(D log K_y − 1 − DK), and at a zero of 𝓔: 𝓔_y = λK_y(D log K_y − e^K). PROVED.
- So a first zero is excluded if D log K_y ≠ e^K at all labels where DK = e^K − 1.
- For K_y = C(g−ḡ)/r: D log K_y = D log(g−ḡ) − D log r − DK(y,y). For a frozen field the first term is ≥ 1. The second is ≥ 0 if the radii decrease. The clock term −DK(y,y) is negative.

4.2 **First failing line.** D log K_y − e^K has both signs [NUMERICAL] (`dual.log`, rows F): it is negative at up to 14.5 % of the labels (step, 0.99 of threshold), and already at 7 % of them in weak fields (pulse, 0.05). At those labels 𝓔 is positive in the runs. But no relation is known that connects "𝓔 = 0" with the sign of (4.1). 𝓔 satisfies no closed inequality.
- 𝓔_σ = 0 gives w_σσ = 0 at the touching point. This is no contradiction either.
- Before arrival the clock term is absent. The change of the field remains.

4.3 **What the homotopies still give.** The numerical margin stays away from 0 along both paths. A computer-assisted continuation for **one** datum is possible in principle. For all data the infimum of M over the data is 0 at interior labels (LINECONVEX.md 1.8) for ε = f = 1, so a compactness argument over all data must first remove the weak many-scale limit.

## 5. Dual formulation

5.1 **On the ray: the Gibbs variational principle [PROVED].** At arrival K(s) = log of the mean of e^{A_s} over dr/V, A_s = ∫₀^rζ²dr′/r′ (RAYMEAN.md 2). So
 (5.1) K(s) = max_ρ { ∫A_sρ − H(ρ) } over probability densities ρ, H = relative entropy.
- With the maximizer ρ₀ at s₀: K(s) ≥ ∫A_sρ₀ − T(s₀), with equality at s₀. This is an explicit support from below, and it needs only A_s, a first-order quantity.
- If ∫A_sρ₀ ≥ (s/s₀)²∫A_{s₀}ρ₀ for s slightly above s₀, then ½κ ≥ K + T.
- Conversely ½κ = ½∫(s∂_sA)ρ₀, and ∫A_{s₀}ρ₀ = K + T. **So this dual statement is (G) itself.** It is a clearer form, not a weaker one. The pointwise version ½s∂_sA ≥ A is refuted (RAYMEAN.md 6.2).

5.2 **Comparison principle for the evolution.** Let Ψ_s(K̂) = ∫₀^y(right side of K_y for the geometry K̂ and the field that solves h_y = K̂_yθ with data s·h)dy′. The solution is the fixed point K = Ψ_s(K). A model K̲ with K̲ ≤ Ψ_s(K̲) gives K̲ ≤ K if Ψ_s preserves order.
- **Null dust: this works [PROVED].** For S_v = σA/(r̄−S) the scaled solution S̲ = (σ/σ₀)S(σ₀), σ ≥ σ₀, satisfies S̲_v = σA/(r̄−S(σ₀)) ≤ σA/(r̄−S̲). So S̲ ≤ S and S̲_v ≤ S_v. This is (E) for dust, in the amplitude of the mass, without power series.
- **The field: Ψ_s does not preserve order [PROVED].** Take δK ≥ 0, equal to 1 on the diagonal for y in an interval [y₁,y₂], and supported where v−y < δ. The changes of r and h are O(δ), since θ = O(v−y). The factor C = e^{−K(y,y)} gives −∫_{y₁}^{y₂}K_ydy at labels away from the diagonal. For small δ the result is negative where K_y > 0. **This is the first failing line.**
- Without the clock, in the variables (I,b) of ORDER2.md, a comparison principle for general sources is the same as a nonnegative response to every point source. ORDER2.md 6.1 refutes that numerically.

5.3 **The sign of the defect** (`dual.py`). Model A: 1−λ is scaled linearly in σ from the solution at σ₀, and the field is evolved in this geometry. Model B: the field is only scaled (frozen geometry). Defect d = derivative in log σ of (right side − K̲_y) at σ₀. (E) would follow from d ≥ 0 and an order-preserving Ψ.

| | A: labels with d < 0 | A: smallest d/(e^KK_y) | B: labels with d < 0 | B: smallest ∫₀^yd/(e^K−1) |
|---|---|---|---|---|
| step, 0.05 | 8.2 % | −1.6 | 1.4 % | −0.0001 |
| pulse, 0.9 | 5.0 % | −13 | 40 % | −0.077 |
| step, 0.99 | 12.2 % | −1.7 | 36 % | −0.31 |
| φ_v = 2v/3, 0.99 | 0 | 0 | 49 % | −0.52 |

- 201 rays; 101 rays give the same picture. The ratios in the second column grow with resolution where K_y is almost zero.
- **Model B is not a subsolution, also after integration in y [REFUTED, NUMERICAL].** The change of the field beyond scaling is necessary.
- **Model A has no pointwise sign.** So the comparison form does not avoid the pointwise failure of LINECONVEX.md 6.1.

5.4 **New candidate (D):** for model A, 𝒟_c(y,v) = ∫₀^yd(y′,v)dy′ ≥ 0 at every label.
- *Weak fields [PROVED, given SQRTS.md Theorem 1].* DK − (e^K−1) is of order σ², and the linearization of Ψ − identity adds at least one factor σ. So 𝒟_c = W₄σ² + O(σ³) > 0.
- *Finite amplitude [NUMERICAL]* (`cum.py`). 400 random data in four classes, at 0.1, 0.6, and 0.95 of the threshold, 81 and 161 rays: always positive. Smallest value of 𝒟_c/(2w(e^K−1)): 0.1156, 0.1158, 0.1161 at the three amplitudes. These are weak-field values. They fall with the grid (0.145 at 81 rays). The search is random and not adversarial. The slow class of LOCALV.md was not tested.
- *What it would give.* The excess x = DK − (e^K−1) solves x = 𝒟_c + 𝒱x, with 𝒱 the derivative of Ψ. (D) alone does not give x ≥ 0, since 𝒱 has a negative part (5.2). One needs (D) and a bound of the clock part of 𝒱.

## 6. The dimension as a parameter

6.1 **The system.** With N = D−2 and η = D−3:
 K_y = ηaν/r, ν = r^{−η}∫c d(r^η), ∂_v log c = rφ_v²/λ, rφ_yv = (N/2)(νφ_v − λφ_y).

6.2 **D = 3, Λ = 0 [PROVED].** r_yv = 0, so K = 0, r = v−y, and φ solves the linear radial wave equation on flat 2+1 space. The metric follows by integration, with log c = σL, L(u,v) = ∫_u^v(w−u)φ_v²dw. This is the known reduction of Einstein–Rosen waves (Ashtekar–Pierri gr-qc/9606085). (E) reads 0 ≥ 0.
- *First order in η* (at fixed labels):
 (6.1) K = η∫₀^y(e^{σL(u,v)} − 1)/(v−u)du + O(η²).
 The derivation is one line, since a = c/ν − 1 = e^{σL} − 1 at η = 0. **All Taylor coefficients in σ are ≥ 0, at any amplitude.** So (P), (L), and (E) hold for the leading term.
- *What is missing for a theorem like Theorem 1:* existence and holomorphic dependence on (σ,η) at η = 0 for real D with a regular center. For noninteger N the variable h does not remove the loss of one derivative at the center. I did not prove this. So (E) for D = 3+η, 0 < η < η₀(h,s₁), is PROVED UNDER this hypothesis.
- *Check.* W₄/W₂² = ½·∫L²/ρ/(∫L/ρ)²·η^{−1} + O(1). For φ = v/2 this is 0.500/η. The exact algorithm gives 50.44 at η = 0.01.
- The expansion is singular in one sense: for D = 3 there is no threshold. For D slightly above 3 the threshold amplitude grows slowly. The critical-collapse literature reports that the echoing period and the exponent tend to 0 for D → 3 (arXiv:2602.10185, numerics for D ≥ 3.05, with a formal expansion in D−3). So the expansion cannot be uniform up to the threshold.
- *D = 3 with Λ < 0* was not treated. There K ≠ 0 already without matter, and the statement needs another formulation.

6.3 **Fourth order in all dimensions** (`w4d.py`, `w4min.py`). For polynomial data all fields at orders 1 to 4 are polynomials in (y, v−y), and D enters rationally. So W₄ is computed exactly for every rational D. Check at D = 4: 37/17280 and 4073/729000, equal to W4_PROOF.md 2.5.

| W₄/W₂² at arrival | D = 3.01 | 3.5 | 4 | 5 | 6 | 8 | 11 | 20 | 50 | 200 | 1000 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| φ_v = 1 | 50.4 | 1.601 | 1.233 | 1.191 | 1.262 | 1.411 | 1.572 | 1.809 | 2.014 | 2.127 | 2.159 |
| φ_v = v | 35.8 | 1.120 | 0.924 | 1.033 | 1.225 | 1.595 | 2.041 | 2.855 | 3.794 | 4.449 | 4.653 |
| φ_v = v² | 29.7 | 0.916 | 0.794 | 0.980 | 1.247 | 1.783 | 2.501 | 4.069 | 6.419 | 8.522 | 9.275 |

- These three data have positive values in all dimensions. **They are not representative** (see the minima).
- *Independent check* (`verifyD.py`). The ingoing constraint ∂_y log(λ/(1−μ)) = −rφ_y²/ν is not used in the algorithm. It holds as a polynomial identity at orders 2 and 4 for D = 7/2, 4, 5, 11, 20 (exact arithmetic). The evolution code `fam.py` also agrees at D = 5 and 6: 1.191 and 1.262 for φ_v = 1.
- *Minimum of W₄/W₂² over φ_v of degree ≤ 5* (local minimization with 60 starts, value at the minimizer in rational arithmetic; `w4min_exact.log`, `w4min6.log`):

| D | 3.05 | 3.2 | 3.5 | 4 | 5 | 6 | 8 | 11 | 12 | 14 | 16 | 18 | 20 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| arrival (1,1) | 2.698 | 0.694 | 0.412 | 0.505 | 0.820 | 1.062 | 1.361 | 1.233 | 1.174 | 1.062 | 0.963 | 0.491 | **−0.763** | **−9.49** |
| label (0.7,1) | 8.132 | 1.915 | 0.697 | 0.331 | 0.221 | 0.247 | 0.365 | 0.558 | 0.622 | 0.747 | 0.870 | **−1.353** | **−8.79** | **−20.0** |

- At D = 8, 10, 11 degree ≤ 7 gives the same minima at arrival (1.361, 1.290, 1.233). At the label (0.7,1) degree ≤ 7 lowers the minimum: 0.400 at D = 12 and 0.480 at D = 14 (`w4min8b.log`). Both are positive.
- The class has few scales near the last ray. At D = 4 it gives 0.505, and the true infimum is about 0.399. So the positive entries are not lower bounds for all data. **The smallest dimension with a violation is not known. It is at most 18.** A sign for all data is proved only for D = 4.

6.4 **Refutation in high dimension [REFUTED, exact].** D = 20, arrival at V = 1, data φ_v = Σ_{m=0}^{5}c_mv^m with
 1000·c = (−1170473, 5753728, −11038790, 10422185, −4868255, 903127).
Then W₄ = −0.76305·W₂² < 0 and K₄ = W₄ + ½W₂² = −0.26305·W₂² < 0. With integer coefficients c = (−1170, 5754, −11039, 10422, −4868, 903), W₄ = −0.1913 and W₂ = 1.0793.
- So for this datum κ < 2(e^K−1), and also κ < 2K, for small s > 0. K/s² decreases. (G), (R), (L), and (P) fail as well.
- *Used:* that the amplitude expansion is valid for small smooth data in D = 20 (standard local theory; not written here).
- *Second example:* D = 18, label (7/10, 1), `verifyD.log`: W₄/W₂² = −1.353, K₄/W₂² = −0.853.
- *Consequence for D = 4.* The structure of the equations is the same in every D: T_uv = 0, linear wave equation, positive flux, monotone mass. An argument for (E) that uses only these facts would also prove the false statement for D = 20. **A proof must use the exponents of D = 4**, as the certificate of W4_PROOF.md does. This excludes proofs by general positivity or by convex duality alone.
- *Mechanism [not established].* The minimizers oscillate. In high dimension the scattering coefficient N/2 is large, so the term with the change of the field (R_b in RAYMEAN.md 12.1) can dominate. I did not separate the terms.

6.5 **Finite amplitude** (`dim201.log`). D = 3.5, 5, 6, six data, 0.02 to 0.99 of the threshold, 201 rays: no violation for these six data. Smallest margins over all labels 0.427, 0.250, 0.249 (step). The code becomes unstable for ε = N/2 above about 2.5. All output for D = 10 and part of the output for D = 7 in `dim101.log` is wrong and is not used.

## 7. Prior work (short check)

7 web searches and 2 page reads, 2026-12-30. No query contained project details.
- Dimension: critical collapse in continuous dimension 3.05 ≤ D ≤ 5.5 with a formal expansion in D−3, in which the matter equations decouple and become linear at leading order: arXiv:2602.10185. **The idea of expanding around D = 3 must be credited to it.** Large D: arXiv:2601.14358, 2611.07007, 1807.10283. Higher dimensions: hep-th/0502034.
- D = 3 reduction to a flat linear wave: gr-qc/9606085 and gr-qc/0506093.
- Dust and field: high-frequency limits give null dust (arXiv:2009.08968, and Huneau–Luk). Faraoni and others show that a scalar field with null gradient does not give a Vaidya metric (PMC7976656). I found no family that joins null dust and the scalar field by a scattering coefficient, and no statement on the order in the amplitude.
- Titles and search extracts only, except for 2602.10185. The statement of 6.4 was not searched. This is not a novelty claim.

## 8. Summary per device

| device | proved | first failing line | next step |
|---|---|---|---|
| Reflection ε | consistent system; (P) at ε = 0 before arrival; small ε there | after arrival ε = 0 has no regular center; (4.1) has no sign | prove (2.4) as a limit theorem |
| Coupling f | small f at any strength; all f in weak fields | no uniform f₀ (3.4) and (4.1) | second order in f at any strength: sign of (1−f)·[first-order part] + f·(…) |
| Dual form | equivalent to (G); works for dust | clock factor makes Ψ not order-preserving | test (D) of 5.4 with an optimizer |
| Dimension | D = 3 solvable; leading term in D−3; (E) is false for D = 18 and 20 | smooth dependence on D at the center; for large D the statement itself | find the critical dimension; use D = 20 as a negative control |

8.1 **Recommendation.** The coupling homotopy is the most useful of the three. It has a proved starting point at arrival and at any strength, it is polynomial in f at each order, and in weak fields the whole path is proved. A concrete test: write w(f) = Σσⁿw_n(f), w_n a polynomial of degree n in f with positive linear coefficient. If f^{−1}w_n(f) is nonincreasing in some fixed combination, positivity at f = 1 reduces to a finite set of extreme points for each n. At n = 2 this is 3.3.
8.2 **Use D = 20 as a negative control.** Each proposed proof or stronger inequality for D = 4 can be tested by the question: which step fails for D = 20? It costs nothing and it has the same role as the mass term in ATOMS.md Section 6.
8.3 The next question in this device is the dimension at which the minimum of W₄/W₂² reaches 0, with data on many scales. If it is close to 4, the margin at D = 4 is accidental. The table suggests that it is far from 4, but the class is small.

## 9. Not checked

- 9.1 No second reader. Read first: 2.5, 3.2, 2.2.
- 9.2 Theorems 1 and 4 use the argument of ANALYTIC.md Theorem 1 with an additional parameter. I did not write out the Volterra estimate for M_ε.
- 9.3 No threshold run here uses a clustered grid. At 0.99 of the threshold the last cell is 0.005 on 201 rays, which is half of the relative distance and not one tenth. So the values at 0.99 on the last ray do not satisfy the grid rule. The interior minima are not on that ray. No run closer than 0.99 was made.
- 9.4 The refutation in 6.4 is for weak fields. No finite-amplitude run at D = 20 exists, because `fam.py` is unstable there.
- 9.5 The data of the scans are six fixed profiles. They are not adversarial.
- 9.6 The interior minima of the margin fall with the grid for "step" and "last" (0.379 to 0.299 for step at 101 and 201 rays).

## 10. Files (`devices/`, about 3 MB; run inside after `. ./env.sh` with `$PY`)

fam.py (the family), scan.py (2.8, 3.5, 6.4; coup\*.log, refl\*.log, dim\*.log, scan.jsonl), core.py (before arrival), dustchk.py (2.5), static.py (2.7), eps0.py (not resolved, see 2.7), dual.py (4.2, 5.3), cum.py (5.4), w4d.py, w4min.py, **verifyD.py** (6.3, 6.4).
