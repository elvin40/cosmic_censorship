# Reflection at the center, the frequency window, and a conditional theorem on growing modes (2026-12-31)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. This file proves no case of either conjecture.

**Result.**
1. *Core.* The bounds of CONE_UNIFORM on N for x < x₀ depend on the label of C. At fixed label the core receives a source that grows with log(1/x₀) (Proposition 2, PROVED). The mode values grow accordingly in solutions 2 to 5, so a uniform constant −3.5 is not to be expected. Divergence is not proved. Modulo the shift mode the problem disappears. There a cone given by one inequality S ≥ 0 is invariant on plateau and core together, if the background satisfies a sign condition on an explicit kernel at each time (Theorem 1, PROVED). No bound on the core in terms of e = JN(x₀) is needed.
2. *Front.* On the exact transition the condition for "the mass perturbation keeps its sign" is one linear inequality E ≥ 0 on the data before the front. It is propagated by the evolution (Theorem 2, PROVED). The bound N ≤ 2.2 JN does not imply it.
3. *Growth.* A lower bound of the gain on the whole cone is not needed. One test function suffices (Theorem 3, PROVED). An explicit one gives rates 2.56, 2.96, 3.14, 3.08 for solutions 2 to 5 (true: 2.877, 3.092, 3.212, 3.153) [NUMERICAL].
4. *Not proved.* The passage of the front, including its arrival at the center, enters Theorem 3 as a hypothesis on the half-period map (H3). It is tested numerically and is not reduced to pointwise inequalities of the background.

**Implication:** the core reflection is no longer the step without an argument. The remaining step is one time interval: from the arrival of the front at C until the zero of θ has left through the center.
**Verdict: good for the method, neutral for the conjecture.** The target "pointwise background inequalities imply a growing mode" is not reached.

One author (AI), no second reader. Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**. Scripts and logs: `core_reflection/`.

---

## 1. Exact linearized equations

Notation of OPEN_PROBLEM: h, θ = h−h̄, a, B, ζ, f = θ²−ζ². Put σ = x h_x, so xθ_x = σ−θ. Perturbations: ψ = δh, τ = ψ−ψ̄, p = ψ_x, m = δlog(1+a), N = (xm)_x = 2θτ−am, z = δζ, b = δlog B. D = ∂_t−(B−x)∂_x is the derivative along ingoing rays.

Background on each cone: x(log(1+a))_x = θ²−a, x(log B)_x = a, xζ_x = −θ−aζ. Along ingoing rays: Dθ = (B/x)(aθ+ζ).

> **Lemma 1 [PROVED].** *For every background,*
> (1.1) Dp = (2aB/x−1)p + (B/x²){ 3[(1+a)θ²−a]τ + (1+a)(2σ−3θ+θ³)m + Q b },
> (1.2) DN = (B/x){ (2a+ζ/θ)N + A m + (θ+aζ)(2z+m/θ) + R b } where θ ≠ 0,
> *with* A = (1+a)(2θ²+ζ²)−1−2a, R = a(θ²+ζ²)+2θ(σ−θ+ζ),
> Q = (a−1)(σ+aθ)+xσ_x+a(σ−θ)+(1+a)(θ²−a)θ,
> x b_x = (1+a)m, (Bz)_x = −(B/x)(τ+(1+a)ζm), (xBm)_x = 2θτB.

*Proof.* The linearized equation is ψ_t = (B−x)ψ_x+(aB/x)τ+(B/x)(σ+aθ)b+(B/x)θ(1+a)m. Differentiate in x. Use xτ_x = xp−τ, xm_x = 2θτ−(1+a)m, and the background equations. This gives (1.1). For (1.2) linearize Dlog(1+a) = (B/x)(a−ζ²):
Dm = (B/x){(1+a)m+f b−2ζz}. Then N = m+xm_x and D(xm) = −(B−x)m+xDm. Differentiate in x; the terms with xθ_x that multiply m cancel. ∎
*Check* (`verify.py`): both equations against the stored full linearization, solutions 2 to 4, two phases, two test functions. Relative errors 4·10⁻⁶ to 2·10⁻² for (1.1) and 1·10⁻⁴ to 1·10⁻² for (1.2). The larger values belong to solutions 3 and 4.

**Remarks.** (1.1) has no singularity where θ = 0. On a plateau (a = θ = 1, ζ = −1, σ = 1) all coefficients of m and b vanish, and (1.1) is D(xp) = xp+3J(xp).

## 2. The core

### 2.1 The label
b is fixed only up to a function of t. b(1) = 0 is the fixed label of C. b = b_c := ∫₀^x(1+a)m dy/y is the proper time at the center. Let L and L_c be the two generators. Then L_c−L = b_c(1)·V, with V = (B/x)(σ+aθ) = h_t+xh_x.

**Fact (L3).** w = E(t)V with E′ = (1−a_C)E solves w_t = Lw. It is the shift mode, of rate 1−κ. So V spans an invariant line, and the evolution acts on the space modulo V. The multipliers there are the others, unchanged. In the quotient any choice of label is permitted.

> **Proposition 2 [PROVED].** *Let ψ solve ψ_t = Lψ, and let ψ̂ solve ψ̂_t = L_cψ̂ with the same data at time s. Then ψ = ψ̂+Gw with G(s) = 0, G′ = −E^{−1}∫₀¹(1+a)m[ψ̂]dy/y. If m[ψ̂] ≥ 0, and m[ψ̂] is nondecreasing on [x₀,1], then |G′| ≥ E^{−1} m[ψ̂](x₀) log(1/x₀).*
> *Proof.* Insert ψ̂ = ψ−Gw: ψ̂_t = Lψ̂−G′EV = L_cψ̂−(b_c[ψ̂](1)+G′E)V. For the bound use a ≥ 0. ∎

**Consequence.** At fixed label of C the core contains the extra term G·N[w]. Its source is at least e·log(1/x₀), and log(1/x₀) grows like 0.6H (CONE_UNIFORM 2.2). N[V] is of order 1 in the core and changes sign there.
- [NUMERICAL] (`label.py`) For the modes, |b(x₀)|/e = 2.9, 6.0, 9.6, 12.7 for solutions 2 to 5. These are nearly equal steps in H.
- [NUMERICAL] Core range of N/(e x/x₀), before and after removal of the best multiple of the shift:

| solution | shift 0.9, fixed label | modulo shift | shift 1.3, fixed label | modulo shift |
|---|---|---|---|---|
| 2 | −0.20 to 3.20 | −0.01 to 2.85 | −1.19 to 4.01 | 0.00 to 3.01 |
| 3 | −0.74 to 3.25 | −0.04 to 2.79 | −2.04 to 3.96 | 0.00 to 2.80 |
| 4 | −2.08 to 3.51 | −0.40 to 2.83 | −3.18 to 4.27 | 0.00 to 2.80 |
| 5 | −2.84 to 4.21 | −0.88 to 3.04 | −5.29 to 5.08 | −0.02 to 2.77 |

- **So no uniform lower constant is to be expected at fixed label [HEURISTIC; the source term is PROVED].** I did not prove divergence, because G could in principle remain bounded by cancellation in time; for m[ψ̂] ≥ 0 it is monotone, so only a decay of e/E into the past can bound it. The better replacement is not another weight than x/x₀. It is the quotient by the shift.

### 2.2 The cone and its invariance
Let e₀ = sign θ and let λ(t,x) ≥ 0 be smooth, λ = 0 near x = 0. Put
> (2.1) **S(ψ) = e₀{ 2θ·xψ_x + λN }**.

For the shift direction, xV_x = (B/x)Q and N[V] = (B/x)R. So S(V) = (B/x)S_b with S_b = e₀(2θQ+λR).

For θ ≠ 0 on (0,X], S determines ψ on (0,X] up to constants, by a Volterra equation. S ≥ 0 implies θτ ≥ 0 and m ≥ 0 (write 2θ((xτ)_x+λτ) = e₀S+λam and iterate from the center).
By Lemma 1, with central label,
> (2.2) D S = c(t,x)S+(B/x)∫₀^x K(t,x,y)S(y)dy.

K(t,·,·) is computed from a, θ, ζ, σ, σ_x, B, λ at the time t alone. No evolution in t is needed. For λ = 0 and I(x,y) = B(x)^{−1}∫_y^x2|θ|B ds/s, it is, up to positive factors,
3[(1+a)θ²−a]+e₀(1+a)(2σ−3θ+θ³)I(x,y)+e₀Q·(x/y)∫_y^x(1+a)(y/s)I(s,y)ds/s.

> **Theorem 1 [PROVED].** *Let x_b(t), t₀ ≤ t ≤ t₁, be an ingoing ray, or a curve with ẋ_b ≤ x_b−B. Let Ω = {t₀ ≤ t ≤ t₁, 0 < x ≤ x_b(t)}. Assume*
> *(H1) θ ≠ 0 in Ω, and θ/x is bounded away from 0 at x = 0;*
> *(H2) for every t and y there is a number β(t,y), bounded, with K(t,x,y)1_{y<x}+β(t,y)S_b(t,x) ≥ 0 for all x ≠ y in (0,x_b(t)].*
> *Then the cone K_core = {ψ : S(ψ−cV) ≥ 0 on (0,x_b) for some c} is mapped into itself from t₀ to t for each t ≤ t₁.*
> *Proof.* Define β_t(ψ) = ∫₀^{x_b}β(t,y)S(ψ)(y)dy. Replace L_c by L′ = L_c+V⊗β_t. By 2.1 this does not change the evolution modulo V. For L′, DS = cS+(B/x)∫(K+βS_b)S dy. The kernel is nonnegative off the diagonal, and the diagonal part is in c. Integrate along ingoing rays. No ray enters Ω through x = x_b. All rays leave at x = 0. The Picard series for S has only nonnegative terms, after the factor exp∫c. At x = 0: λ = 0, θ/x is bounded, and (1.1) has bounded coefficients, since (1+a)θ²−a and Q are O(x²) (V is smooth), and θ, τ are O(x), m is O(x²). The sum of the series is the solution, by uniqueness. ∎

> **Corollary [PROVED].** *(2.3) (1+a)θ² ≥ a, e₀(2σ−3θ+θ³) ≥ 0, e₀Q ≥ 0 on (0,X) imply (H2) with λ = 0, β = 0.*

These three conditions are pointwise and explicit. They hold on a plateau with equality in the last two. Near a regular center with h_x(t,0) ≠ 0, the first two are strict: the ratios tend to (1+a)−a/θ² → 2/3 and 2σ/θ−3 → 1.

> **Two-sided bounds in the core [PROVED].** *If S(ψ) ≥ 0, then for x ≤ x₀, e = m(x₀): 0 ≤ m(x) ≤ (x₀B(x₀)/(xB(x)))e and N(x) ≥ −C(x/x₀)e, C = sup_{x≤x₀} a x₀²B(x₀)/(x²B(x)).*
> *Proof.* (xBm)_x = 2θτB ≥ 0 and N = 2θτ−am. ∎

- C = 12.6, 17.3, 21.4, 20.2 for solutions 2 to 5 (x₀ = 1.7ρ_c, shift 0.65; `ray.log`). This is 4 to 6 times weaker than −3.5, but it holds modulo the shift and for the whole cone. The modes have −0.9 to 0 there.
- *There is no upper bound N ≤ β(x/x₀)e on this cone.* Counterexample: S concentrated at y → 0 gives (N x₀/(x e)) → ∞ near x = y. The constant 5 of CONE_UNIFORM is a property of images. Theorem 3 does not need it.

### 2.3 Do the backgrounds satisfy (H1) and (H2)?
λ_A = 4s(log X), X = x/ρ_c, s the smoothstep from 0 at −0.7 to 1 at 0.3. Phases: shift after argmin ρ_c.
- **(H1) [NUMERICAL].** θ has one sign on (0,1] from shift 0.5 until the next front reaches C, in all stored solutions with a plateau. At shift 0.25 a zero is still in the core. Shift 0.9 of CONE_UNIFORM was found by trial. This explains it.
- **(H2) [NUMERICAL]** (`slack_*.log`, `exploratory/coop2_scan.log`). With λ_A the largest x for which (H2) holds, at the tolerance 10⁻³ of the scan:

| solution | shift 0.5 | 1.0 | 1.5 | 2.0 | 3.0 | 4.0 |
|---|---|---|---|---|---|---|
| 5 | 1 | 1 | 1 | 1 | 0.93 | 0.76 |
| 4 | 1 | 1 | 0.90 | 0.81 | 0.65 | 0.51 |
| 3 | 0.82 | 0.73 | 0.67 | 0.59 | 0.44 | 0.15 |
| 2 | 0.59 | 0.57 | 0.50 | 0.25 | – | – |

So for solutions 4 and 5 one local inequality covers core and plateau up to C at the start. Later the next front enters from C, and the region ends in front of it.
- *Margins.* A separate test at shifts 0.65, 1.0, and 1.5, on two radial grids and up to x = 0.5 (solution 2), 0.65 (3), and 0.9 (4, 5), finds no violation for solutions 3 to 5. For solution 2 the largest one is 3·10⁻⁵ relative. The margin is zero, not positive: for x < y the kernel vanishes identically where S_b = 0, and on a plateau several coefficients vanish. The proof needs "≥ 0" only, but an enclosure cannot verify an equality. A certified test must treat the plateau part analytically.
- *Inside one ray (Theorem 1 as stated)* (`ray.log`, longest time): time 1.15, 2.64, 4.13, 5.06 for solutions 2 to 5, that is 0.30, 0.47, 0.55, 0.54 of H. For (5,1) and (6,1) my search found no ray from shift 0.65 with this λ_A. There (H2) up to C ends near shift 1.0 to 1.5.
- The pointwise form (2.3) holds only for x ≤ 0.2ρ_c at shift 0.65, and up to 0.8 to 0.97ρ_c from about shift 0.8 on (`bg.py`). Outside, the overshoot of θ violates it. The term λN in S is what repairs this.

## 3. The front

### 3.1 Theorem
Exact transition (LADDER 4.1), y = 2q/√3, x̂ = q+ξ, ŵ = q−ξ null, 𝒱 = ¼sech²y. The invariant variable Z satisfies 4Z_{x̂ŵ} = (2+(4/3)𝒱)Z (MODECOUNT 3.1). For exponentials e^{κξ}, `verify.py` gives, by exact algebra,
> (3.1) rδμ = K(κ)(∂_y+3/2)Z before the front, rδμ = K(κ)(3/2−∂_y)Z after it, **with the same K = −4/(3κ(κ−2))** and up to the common transformation of ξ. So after the redefinition Z → K(∂_ξ)Z both signs are +. At κ = 0 and 2 (coordinate modes) Z is not defined.

Let W solve W′ = 𝒱+9/4−W², W(−∞) = 3/2. Put **E = WZ−Z_y**.

> **Theorem 2 [PROVED for the exact transition].** *W > 3/2 for finite y and W → 3/2 at +∞. E satisfies 4E_{x̂ŵ} = ĉE with ĉ = 2+(4/3)(𝒱−2W′) ≥ 5/3. If E ≥ 0 on the two characteristic data lines, then E ≥ 0 in their domain. E tends to (3/2−∂_y)Z on both sides. So the mass perturbation after the front is nonnegative.*
> *Proof.* At W = 3/2, W′ = 𝒱 > 0, so W cannot return to 3/2; for y → ∞, 𝒱 → 0 and 3/2 is the attracting point. Let W = φ′/φ, φ″ = (𝒱+9/4)φ. With 𝒜 = ∂_y−W: 𝒜(∂_y²−𝒱) = (∂_y²−𝒱+2W′)𝒜. Since 4∂_{x̂}∂_ŵ = (4/3)∂_y²−∂_ξ², E = −𝒜Z satisfies the stated equation. 𝒱−2W′ = 2W²−𝒱−9/2 ≥ −¼. Positivity follows from the Picard series of the Goursat problem. ∎

W ≤ 1.576 (`verify.log`). So the sign reversal has a precise source: the operators on both sides are the two first-order factors of one second-order operator.

### 3.2 The condition in terms of the data
On an outgoing cone before the front, V = 2log x, Y = xm, α = √3/2, β = Lα, L = 2+√3. By (3.1), E = −(∂_V−α)(∂_V−β)(∂_V+α)^{−1}(∂_V+β)^{−1}Y, that is
> (3.2) **E(V) = −Y(V)+2√3∫_{−∞}^V[βe^{−β(V−V′)}−αe^{−α(V−V′)}]Y(V′)dV′ ≥ 0.**

- For Y = e^{pV}: E ≥ 0 if and only if α ≤ p ≤ β. In the cone variable N/m = 2p this is **1.732 ≤ N/m ≤ 6.464**. In U-frequency it is (0.232, 0.866), as in CONE_UNIFORM 2.3.
- > **Lemma 3 [PROVED].** *If p₁Y ≤ Y′ ≤ p₂Y, Y ≥ 0, p₁ > α, and 2β(p₁−α)(p₂+α) ≥ (p₂+β)(p₁+α)(p₂−α), then E ≥ 0.*
 *Proof.* Y₁ = Y−2α(∂+α)^{−1}Y lies between Y(p_i−α)/(p_i+α). The same bounds for (∂+β)^{−1} give the claim. ∎
- **The upper bound alone does not give (3.2).** N ≥ 0 and N ≤ M m allow N/m < 1.73 for every M. So the additional condition is a lower bound of the logarithmic slope at the arrival of the front, or (3.2) itself. A front slope below 1.73 is raised during the plateau: a point mass at depth ℓ = log(1/y) has after time T the slope √(3T/ℓ) for large argument, so the window is 1/L² < ℓ/T < 1 [HEURISTIC].
- *Test on point masses* (`window.log`): masses near C give a negative q after the front in all solutions. Where a threshold in ℓ was found, it is 0.6 to 1.5 in most cases, larger than T/L² = 0.1 to 0.5. So (3.2) on one cone is not a sharp criterion there.
- *Test on the modes* (`modeE.log`), 1.6 before the front, where 1−a_C = 0.20: E/Y at C is −0.11, −0.02, +0.01, +0.05 for solutions 2 to 5. For solution 5, E ≥ 0.01Y for all x ≥ 0.2. For solutions 2 and 3 the condition of the exact model fails although q keeps its sign. The plateau there is short. So Theorem 2 can apply only to long periods, with an error term.
- **Missing inequality [OPEN].** Let 𝓔 be the difference between E of the true flow and of the exact transition. One needs |𝓔| ≤ ηY and E ≥ ηY with the same η at the arrival of the front, for all data in the cone. I have no bound of 𝓔 in terms of the plateau defect 1−a.

## 4. Theorem on growing modes

Fix t₀ and H (half period for zero drift, period for drift). Let σ̂ be the sign of the leading multiplier, and
> **K = {ψ : for some c, ψ′ = ψ−cV satisfies S(ψ′) ≥ 0 on (0,1] and N(ψ′) ≤ M m(ψ′) for x ≥ x₁}** (N, m with the sign of θ_C).

> **Theorem 3 [PROVED; input L5].** *Assume (H1) at t₀ on (0,1], and*
> *(H3) σ̂S_H maps K into K;*
> *(H4) S_V = S(V) is positive on one open interval I₊ and negative on another I₋ at t₀;*
> *(H5) there are ψ₀ and g with log g/H > 1, σ̂S_Hψ₀−gψ₀ ∈ K, and ℓ(ψ₀) > 0, where ℓ(ψ) = A₊(ψ)|A₋(V)|+A₋(ψ)A₊(V), A_± = ∫χ_±S dx, χ_± ≥ 0 smooth with support in I_±.*
> *Then a smooth physical growing mode of rate ≥ log g/H exists, so N₁ ≥ 1.*
> *Proof.* A_± integrates ψ_x against a smooth weight with compact support in (0,1). So ℓ is bounded on L^p. ℓ(V) = 0 and ℓ ≥ 0 on K. By induction with (H3), (σ̂S_H)^jψ₀−g^jψ₀ ∈ K. So ℓ((σ̂S_H)^jψ₀) ≥ g^jℓ(ψ₀), and the spectral radius of S_H on L^p is at least g. Its rate is above 1 > ρ_p. By L5 there is a smooth eigenvector with rate ≥ log g/H > 1. The coordinate modes have rates 0 and 1−κ < 1. ∎

**What Theorem 1 contributes.** On [t₀,t₁] and inside the ray, the first inequality of K is preserved by pointwise-in-time background inequalities. (H3) then concerns the passage [t₁,t₀+H] and the outer bound. I did not derive (H3) from background inequalities. **So the theorem is conditional on a property of the flow, and it is not the target of the task.**

**Lower bound of the growth (item d).**
- (H5) replaces the bound on the whole cone by one function.
- > **Lemma 4 [PROVED for an exact plateau].** *Let a = 1, θ = 1, ζ = −1, m ≥ 0 on (0,1], and N ≤ M m on [x₀,1], M ≥ 1. Then m_t ≥ [1+(3/M)(1−(x₀/x)^M)]m for x ≥ x₀.*
 *Proof.* m_t = m+3Jm. From xm_x = N−m ≤ (M−1)m, m(y) ≥ m(x)(y/x)^{M−1} for x₀ ≤ y ≤ x. Integrate. ∎
- For M = 1.35 and x ≫ x₀ this lower bound tends to 3.2. A loss at the front that is independent of H would therefore leave a rate above 1 for long H. That loss is not bounded here [OPEN]. L1 to L4 alone cannot give the bound, since the finite-dimensional systems satisfy them.

## 5. Numerical test of (H3) to (H5)

**Constants.** λ_B = 12s(log X; −1 to 1.5), M = 1.35, x₁ = 2.1ρ_c, shift 0.6 to 0.7. They were chosen on the first grids of solutions 2 to 5. Second grids and drift solutions were not used in the choice.
**Test** (`halfmap.py`): linear programs over nonnegative combinations of generators S/x = Gaussian of width w in log x. Every functional that defines K modulo V is minimized (210 to 2090 programs per case). Image constraints at x < 0.3ρ_c are omitted, because S is not resolved there.

| solution | w = 0.12 | w = 0.09 | w = 0.05 | w = 0.035 |
|---|---|---|---|---|
| 2, both grids | pass | pass | pass | pass |
| 3, both grids | pass | pass | pass | pass |
| 4, first grid | pass | pass | pass | fail (−0.01) |
| 4, second grid | fail at 0.60, pass at 0.65 and 0.70 | same | fail | fail |
| 5 (background not resolved) | pass | pass | pass | pass |
| (3,2), (5,1), (6,1), one grid | pass | pass | pass | pass |

"Pass" = no violated constraint at the shifts 0.60, 0.65, and 0.70 (`frozen.log`, `frozen_wide.log`; table by `tab2.py`).
- The node spacing in log x is up to 0.06 (solution 2), 0.075 (3), 0.16 and 0.13 (4), 0.29 (5). So widths below these values are not resolved. For solution 4 I cannot decide whether (H3) holds for the full cone.
- The failure in solution 4 has a clear form (`diag.py`): N/m at its upper bound for all x ≥ x₁. This moves mass toward C, where Section 3.2 predicts a loss of sign. Larger M (1.8 to 2.2) fails more often.
- With λ_A in place of λ_B, the function that satisfies (H2): solutions 2, 3, and 5 and the drift solutions pass at w = 0.09 and 0.05 (`lamA.log`). Solution 4 passes on the first grid at 0.60 and 0.65 with w = 0.09 and fails otherwise. **λ_B violates (H2) near the diagonal by up to 9 % (relative to the largest kernel value).** So for solution 4 no single λ is confirmed for both parts.
- With image constraints down to 0.15ρ_c, solution 5 fails at all three shifts and solution 2 at 0.60 and 0.65 (first grid), with the mode itself outside the cone. In solution 5 the offending place is the innermost tested node. This may be the unresolved second derivative of the background at the center. I did not confirm it.
- **(H5)** (`extra.log`). ψ₀ with N = X²/(1+X²), no input from the mode. Largest rate with σ̂S_Hψ₀−gψ₀ ∈ K at shift 0.7: 2.56, 2.96, 3.14, 3.08 (solutions 2 to 5). With ψ₀ replaced by its image: 2.86, 3.08, 3.18, 3.14. ℓ(ψ₀) > 0 in all four cases, and S(V) takes both signs between 0.4 and 2.5ρ_c (`ell.log`), which is (H4).

| hypothesis | 2 | 3 | 4 | 5 | (3,2) | (5,1), (6,1) |
|---|---|---|---|---|---|---|
| (H1) | yes | yes | yes | yes | yes | yes |
| (H2) up to C at shift 0.5 to 1.0, λ_A | up to x = 0.57 | up to 0.73 | yes | yes | λ_A inside a ray for time 1.66 | no ray found with λ_A; λ_B at tolerance 10⁻³ up to C to shift 0.5 or 1.0 |
| (H3) | yes | yes | undecided | yes, provisional | yes | yes |
| (H4) | yes | yes | yes | yes | not listed | not listed |
| (H5) | yes | yes | yes | yes, provisional | not tested | not tested |

All entries NUMERICAL, with the limits above. Solution 1 has no plateau. The mode is not in K, and the hypotheses fail.

## 6. Adversarial controls

**K = 1/3** (N = 0) (`extra.log`, `k13.log`).
- (H1), (H2), and even the pointwise conditions (2.3) hold on all of (0,1] for all times: min J₁/θ² = 0.67, min (2σ−3θ+θ³)/θ = 1.04, min Q/θ = 0.06 [NUMERICAL; closed-form background]. So Theorem 1 applies, and the core cone is invariant there.
- **(H4) fails:** S_V > 0 on all of (0,1). The cone modulo the shift is then not proper, and ℓ does not exist.
- (H5) fails also: the rates modulo the shift are 0, −0.96, −0.96, −1.82.
- *Meaning.* **Invariance of the cone does not imply growth.** A proof must use the sign change of S_V, which comes from the overshoot of θ outside the core, and a growth estimate.

**Finite-dimensional systems** (22 and 6 stored, all laws, no growing physical mode). They have no radial profile, so (H1), (H2), and S are not defined for them. That is a difference of structure and not a computed violation. What can be stated for any system with a cone and a functional ℓ as in Theorem 3: the conclusion is false there, so (H3) and (H5) cannot both hold. The rate in (H5) must be above 1, and their largest rate is the shift, 1−κ < 1. **So (H5) is violated in each of them**, for every cone. I did not run a new computation for them. CONE_UNIFORM Section 6 has the test on the response.

## 7. Prior work

Queries on 2026-12-31: five web searches (invariant cones and positivity in linearized critical collapse; instability of naked singularities and monotone h; first-order factorization of perturbation equations in critical collapse; sign of ∂_rh in Bondi coordinates), and the search of CONE_UNIFORM Section 7.
- Gundlach, gr-qc/9604019: one growing mode of solution 1, numerical. Used only as background.
- Frolov, gr-qc/9704040: exact perturbations of the Roberts solution, continuous spectrum. Another background. Seen in the search summary only.
- Christodoulou, math/9901147; Li and Liu, arXiv:1710.02922: instability of naked singularities in the round scalar model. I could not read the text of the second paper with the tool, and I read the first only in the summary. No statement here uses them.
- Reiterer and Trubowitz, arXiv:1203.3766: existence of solution 1. As cited in CONE_UNIFORM.
- Glampedakis, Johnson, and Kennefick, arXiv:1702.06459: Darboux transformations relate black hole perturbation equations. Theorem 2 uses this standard algebra for the front.
- The monotone class h_x ≥ 0 may be known in the nonlinear theory in Bondi coordinates. I did not find a statement, and I did not read Christodoulou's papers of 1986 to 1993. **No novelty is claimed.**

## 8. Weak points of these proofs

1. **(H3) is a hypothesis on the flow.** Theorem 3 moves the difficulty and does not remove it. The time interval without an argument is the front, from C to the center. There S degenerates, since its leading coefficient 2θ vanishes.
2. Theorem 1 needs (H2) with equality on plateaus. A small defect of the wrong sign destroys the hypothesis. A version with an error term (kernel ≥ −ε, compared with the growth) is not proved.
3. In (H2) β must be a bounded function of (t,y). The numerical test gives β at each y and does not check its regularity in t.
4. The numerical kernel omits a band of width 0.03 to 0.06 in log x around the diagonal. The kernel is bounded there, and a violation inside the band would not be seen. For λ_B a violation exists near the diagonal; it was found by a smaller band.
5. (3.1) is an identity for exponentials. Its use for general data needs Z in a class where K(∂_ξ) is invertible, that is modulo coordinate modes. This step is stated and not worked out. Section 3.2 also assumes an infinite plateau before the front and ignores the core.
6. Proposition 2 proves a growing source and not a growing constant.
7. The step "ℓ bounded on L^p" uses θ smooth and χ_± compactly supported. (H3) must be read for the closure of K in L^p.
8. *An error found during the run.* The first version of `halfmap.py` inverted a matrix with one spurious null vector, from the first element at the center. Results for solution 2 and the drift solutions were affected. The null vector is now removed. All numbers in Section 5 are from the corrected script. The logs in `exploratory/` are from before the correction, except the scans of (H2), and are kept only to show how the constants were chosen. The constants were not chosen again after the correction.
9. No interval arithmetic, no second reader. Solution 5 has a background that is not converged.

## 9. Next steps
1. (H3) for the interval in which the zero of θ moves from C to the center: find functionals with nonvanishing leading coefficient. On the exact front, E and (∂_y+3/2)Z are such a pair. A version on a general background is needed.
2. A bound of 𝓔 (3.2) by the plateau defect.
3. Solution 4 on a grid with node spacing below 0.05 in log x, to decide (H3) there.

## 10. Files (`core_reflection/`; run with `../.venv/bin/python`)
`verify.py` (Lemma 1, (3.1), W), `label.py` (shift), `bg.py` (pointwise conditions), `coop.py`, `coop2.py`, `slack.py`, `ray.py` (kernel inequality), `halfmap.py`, `frozen.sh`, `frozen_wide.sh`, `lamA.sh`, `tab2.py`, `diag.py` ((H3)), `extra.py`, `ell.py` ((H4), (H5), K = 1/3), `window.py`, `modeE.py` (Section 3.2), `gen.py` (images of single generators, first exploration). Logs: same names. `exploratory/`: earlier scans.
