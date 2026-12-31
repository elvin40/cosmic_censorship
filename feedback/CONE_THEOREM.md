# A cone criterion for a growing mode of one echoing solution: statement and complete proof (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. This file proves no case of either conjecture.

**Result.**
1. *The proof with the corrected hypothesis (K1′) closes.* Theorem 1 below is stated and proved in full. The logarithmic singularity of w_χ at t₀ is integrable at each place where w_χ enters. The constants are given (Lemma 4, Section 5).
2. *R2 Corollary 4 holds, and L5 holds.* Both are proved here again (Section 3), by shorter arguments that use neither the compactness theorems of NOLIMIT nor Nussbaum's formula.
3. *The margins do not change.* Between the old grid value at t₀ and the treatment of the logarithm in (K1′), (K3) and (K2) change by at most 5·10⁻⁵ and the rate by at most 10⁻⁴, for seven solutions and two time resolutions [NUMERICAL].
4. *For a computed background* a perturbation theorem holds (Theorem 2, PROVED). The norm X is a weighted supremum of ∂_x of the difference of h, plus the difference of the logarithms of the periods. The constant C is finite, but no enclosure of it is computed.
5. *What the theorem is.* It is a sufficient criterion that can be checked for one solution at a time: an approximate growing mode plus shrinking errors gives an exact growing mode. (K1′) and (K2) are hypotheses on the linear flow in the core. **It must not be cited as "background conditions imply a growing mode", and not for an infinite family.**

**Implication:** the criterion can now be used and cited without the five earlier reports. No growing mode is proved by it yet: for solutions 2 to 5 and the drift solutions the existence of the exact solution is not proved, and no hypothesis is verified with error bounds.
**Verdict: good for the method, neutral for the conjecture.**

One author (AI), no second reader. Labels: **PROVED** (argument here, not refereed), **CITED**, **NUMERICAL** (double precision, no enclosure), **OPEN**. Scripts and logs: `cone_theorem/`.

---

## 1. The model and its exact equations

**Background.** Ric = 2dφ⊗dφ, spherical symmetry, 3+1 dimensions, regular center. C is the past light cone of the first singular point, r_C its area radius, t = −log r_C, x = r/r_C ∈ [0,1]. The state is h = ∂_r(rφ), a function of (t,x). A bar is the average over (0,x). Put

- θ = h−h̄, σ = x h_x;
- a: x∂_x log(1+a) = θ²−a, a(t,0) = 0 (a = μ/(1−μ), μ = 2m/r);
- B: x∂_x log B = a, B(t,1) = 1;
- κ = B⁻¹∫₀^x Bθ dy/y, which is equivalent to xκ_x = θ−aκ, κ(t,0) = 0.

The field equation is
> (1.1) h_t = (B−x)h_x+(aB/x)θ.

Let D = ∂_t−(B−x)∂_x. It is the derivative along ingoing rays ẋ = −(B−x). Let L = x∂_x and 𝒦 = (x/B)D. B is nondecreasing in x, so B ≤ 1. The line x = 1 is a ray.

**Hypothesis (B1), the exact background.** h is a smooth, nonconstant solution of (1.1) on ℝ×[0,1], C included, with B > 0, and h(t+H) = σ_b h(t)+const with σ_b ∈ {1,−1}. Here H is the half period for zero drift (σ_b = −1), or the period (σ_b = 1). *Existence is a hypothesis.* In D = 4 it is proved only for solution 1 (Reiterer and Trubowitz, arXiv:1203.3766, CITED).

By smoothness θ, κ, σ = O(x) and a = O(x²), uniformly in t.

> **Lemma 1 [PROVED].** (i) Dθ = (B/x)(aθ−κ), Dh̄ = (B/x)κ. (ii) 𝒦log(1+a) = a−κ².

*Proof.* (i) Use aB/y = B_y. Then
∂_t∫₀^x h dy = ∫₀^x[(B−y)h_y+B_yθ]dy = (B−x)h−B(t,0)h(t,0)+xh̄−∫₀^xB_yh̄ dy = (B−x)θ+Bκ.
The last step is an integration by parts with h̄_y = θ/y. So Dh̄ = Bκ/x. Subtract this from Dh = aBθ/x.
(ii) L commutes with ∂_t+L, and L(x/B) = (x/B)(1−a). Since L+𝒦 = (x/B)(∂_t+L), this gives [L,𝒦] = (1−a)(L+𝒦). Put E = 𝒦log(1+a)−(a−κ²). By (i) and the equations on the cone, LE = −2aE (`check.py`). E is bounded and vanishes at x = 0. So E = 0. ∎

**Perturbations.** Let ψ = δh, τ = ψ−ψ̄, m = δlog(1+a), κ̂ = δκ, b = δlog B. Varying the equations on the cone gives, with regular center,
> (1.2) Lm = 2θτ−(1+a)m, Lκ̂ = τ−aκ̂−(1+a)κm, Lb = (1+a)m, b(t,1) = 0,

so xBm = ∫₀^x2θτB dy and Bκ̂ = ∫₀^xB(τ−(1+a)κm)dy/y. Put V = (B/x)(σ+aθ) = h_t+xh_x, Tθ = σ−θ+aθ−κ, P₂ = θ²−κ². The linearization of (1.1) is ψ_t = 𝓛ψ+Vb, where
> (1.3) 𝓛ψ = (B−x)ψ_x+(aB/x)τ+(B/x)θ(1+a)m.

**Shift mode.** *If E′ = (1−a_C)E, then E(t)V(t,·) solves the linearized equation.* Proof: let x = 1+εE(t)+O(ε²) be a ray next to C (E < 0). Expressed with the area radius of this ray, the same solution is h(t+εE, xe^{εE})+O(ε²). It satisfies (1.1). Its derivative in ε is EV. The ray equation gives E′ = (1−B_x(t,1))E. ∎ The mode has rate 1−κ_m, κ_m = mean of a_C over a period.

**Moving label.** Let c(t) be a function and ψ′ = ψ−cV. By the shift mode,
> (1.4) Dψ′ = 𝓛₀ψ′−Vk, Lk = −(1+a)m[ψ′], 𝓛₀ψ = (aB/x)τ+(B/x)θ(1+a)m,

where k is fixed up to a function of t. **Label rule:** x_g: [t₀,t₀+H] → [0,1] is a given function that is piecewise continuous, and k(t,x_g(t)) = 0. This means c′ = (1−a_C)c−∫_{x_g}^1(1+a)m[ψ′]dy/y. So c is Lipschitz, ψ′ is continuous in t and smooth in x, and k can jump where x_g jumps.

> **Lemma 2 [PROVED].** In every label,
> (1.5) 𝒦τ = aτ−κ̂+(1+a)θm−(Tθ)k, 𝒦ψ̄ = κ̂−(θ+κ)k, 𝒦m = (1+a)m−2κκ̂−P₂k.
> Where m > 0, the ratios ρ = τ/m, χ = κ̂/m, η = k/m satisfy
> (1.6) Lχ = ρ−2θρχ+χ−(1+a)κ, Lη = −(1+a)+(1+a)η−2θρη,
> (1.7) 𝒦ρ = −ρ−χ+2κρχ+(1+a)θ−ηTθ+P₂ρη, 𝒦log m = (1+a)−2κχ−P₂η, L log m = 2θρ−(1+a).

*Proof.* A variation of B by the factor 1−k changes D by +(B/x)k L, and changes each factor B/x by −(B/x)k. Insert this into Lemma 1. For example, Dτ+(B/x)k(σ−θ) = (B/x)[aτ+(1+a)θm−κ̂−k(aθ−κ)]. (1.6) and (1.7) are the quotient rule (`check.py`). ∎

**Sign.** The linearized operator depends on h only through even expressions. So it has period H. Let S_H be the evolution over [t₀,t₀+H] at the fixed label of C. If h is replaced by −h, then τ and κ̂ are unchanged, and m and k change sign. So ρ and χ change sign, and η does not.

---

## 2. Definitions and the theorem

**Curves.** x_i: [t₀,t₀+H] → (0,1) is Lipschitz, x_i(t₀+H) = x_i(t₀), x̲ = min x_i. The set 0 < x ≤ x_i(t) is the **core**. An index i means the value at x = x_i(t). Put s = (ẋ_i−x_i+B_i)/x_i.

**Comparison trajectory.** ψ₁ is a smooth function on [0,1]. ψ\* is the solution of (1.4) with ψ\*(t₀) = ψ₁. A star marks its functions. Explicit choice, used in all computations: ψ₁ = σ_bS_Hψ₀−c₀V, where ψ₀ is defined by (xm[ψ₀])_x = X²/(1+X²), X = x/ρ_c(t₀), ρ_c(t) = ½e^t∫_t^∞B(s,0)e^{−s}ds. By (1.2) this means τ₀ = (N₀+am₀)/(2θ) with N₀ = X²/(1+X²).

**Hypothesis (B2).** θ(t₀,x) ≠ 0 for 0 < x ≤ 1, and h_x(t₀,0) ≠ 0. *It is used only to define ψ₀.* Then N₀/θ is a quotient of smooth functions with a simple zero of the denominator at x = 0, so ψ₀ is smooth. For another smooth ψ₁, (B2) is not needed.

**Cone.** Fix w₀ > 0 and β > 0. K′ is the set of ψ′ with m = m[ψ′] and, at t = t₀,
> m_i ≥ 0; |τ−ρ\*m| ≤ w₀m on [x_i,1]; |τ−(τ\*/m\*_i)m_i| ≤ βw₀m_i on (0,x_i).

**Core problem.** Data: a function τ₀ on (0,x_i(t₀)), and functions r(t), e(t). Find Ξ on the core with
> (2.1) DΞ = 𝓛₀Ξ−Vk−g_1ψ\*, m_i[Ξ] = 0, τ[Ξ](t₀) = τ₀, τ_i[Ξ] = m\*_i r where s > 0;
> k_i = m\*_i e if x_g > x_i; k(x_g) = 0 if x_g ≤ x_i;
> (2.2) g_1 = (B_i/x_i)(−2κ_iκ̂_i[Ξ]/m\*_i−P₂k_i/m\*_i)+2θ_i s r.

By Lemma 4 it has one solution, linear in the data, and κ̂_i[Ξ](t)/m\*_i(t) = ∫K_ρ(t,ds)r(s)+∫K_η(t,s)e(s)ds+K₀(t)[τ₀/m\*_i(t₀)]. K_ρ(t,·) is a finite signed measure on [t₀,t], |K_ρ| its total variation, K_η is bounded, and ‖K₀(t)‖ is the norm with respect to sup|·|. For x_g ≤ x_i, k_i[Ξ]/m\*_i has a representation of the same form with kernels K^η. At t₀+H, τ[Ξ](x)/m\*_i has one with kernels K^x, for each x < x_i.

**Widths.** w_ρ is continuous on {x ≥ x_i(t)}, absolutely continuous along rays, w_ρ(t₀,·) = w₀. w_χ, w_η ≥ 0 are defined for t > t₀, piecewise continuous in t, absolutely continuous in x. Put
> **ℓ(t) = 1+log⁺(1/(t−t₀))**, ∫_{t₀}^{t₀+η}ℓ dt = η(2+log(1/η)) for η ≤ 1, ∫_{t₀}^{t₀+H}ℓ dt ≤ H+1.
> γ̄ = (B_i/x_i)(2|κ_i|w_χ+|P₂|w_η)_i+2|θ_i|s w_ρ,i, Γ(s,t) = ∫_s^tγ̄.

**Hypotheses.** For t₀ < t ≤ t₀+H (at all but finitely many t where a derivative occurs):

- **(P)** m\* > 0 on x ≥ x_i(t), t₀ ≤ t ≤ t₀+H.
- **(J0)** ẋ_i ≥ x_i−B_i, that is s ≥ 0.
- **(J1)** Lw_χ ≥ (1−2θρ\*+2|θ|w_ρ)w_χ+|1−2θχ\*|w_ρ on [x_i,1].
- **(J2)** Lw_η ≥ (1+a−2θρ\*+2|θ|w_ρ)w_η+2|θη\*|w_ρ for x > max(x_g,x_i); −Lw_η ≥ −(1+a−2θρ\*−2|θ|w_ρ)w_η+2|θη\*|w_ρ for x_i ≤ x < x_g; w_η(x_g) = 0 if x_g ≥ x_i.
- **(J3)** 𝒦w_ρ ≥ (−1+2κχ\*+P₂η\*+2|κ|w_χ+|P₂|w_η)w_ρ+|2κρ\*−1|w_χ+|P₂ρ\*−Tθ|w_η on [x_i,1].
- **(K1′)** There is C_w with w_χ(t,x)+w_η(t,x) ≤ C_wℓ(t) on [x_i,1], and
 w_χ(t,x_i) ≥ ∫|K_ρ|(t,ds)e^{Γ(s,t)}w_ρ(s,x_i(s))+∫|K_η(t,s)|e^{Γ(s,t)}w_η(s,x_i(s))ds+βw₀e^{Γ(t₀,t)}‖K₀(t)‖.
 Where x_g < x_i, w_η(t,x_i) satisfies the same inequality with the kernels K^η.
- **(K2)** For each x < x_i: the same right side at t = t₀+H with the kernels K^x, plus d_in, is ≤ βw₀, where d_in = sup_{x<x_i}|σ_b(τ\*/m\*_i)(t₀+H,x)−(τ\*/m\*_i)(t₀,x)|.
- **(K3)** w_ρ(t₀+H,x)+d_out ≤ w₀ on [x_i,1], where d_out = sup_{[x_i,1]}|σ_bρ\*(t₀+H,·)−ρ\*(t₀,·)|.
- **(K4)** log[m\*(t₀+H,1)/m\*(t₀,1)]−∫_{t₀}^{t₀+H}(2|κ|w_χ+|P₂|w_η)_{x=1}dt ≥ log G₀, with **G₀ > e^H**.
- **(K5)** At t₀, m[V] takes both signs on [x_i,1], or at some x ∈ [x_i,1] m[V] ≠ 0 and |τ[V]/m[V]−ρ\*| > w₀.

> **Theorem 1 [PROVED].** *Let (B1), (B2), (P), (J0) to (J3), (K1′), and (K2) to (K5) hold for one t₀. Then:*
> *(a) Each smooth ψ′ ∈ K′ with m_i > 0 satisfies m[ψ′](t₀+H,1) ≥ G₀m[ψ′](t₀,1), and σ_bS_Hψ′ ∈ K′+ℝV. So its mass response at C, in the label of the rule, grows at least like G₀ⁿ over n steps.*
> *(b) S_H has an eigenvalue z with |z| ≥ G₀ and a smooth (possibly complex) eigenvector. Its rate is log|z|/H ≥ log G₀/H > 1. It is not a coordinate mode.*

The theorem gives no upper bound on the number of modes, no simplicity, and no sign of z. If z is not real, "mode" means a real two-dimensional invariant space.

**Which hypothesis uses what.** (J0): background. (J1) to (J3), (P), (K4), (K5): background and one computed perturbation ψ\* on (0,1]. (K1′), (K2): the solution operator of the linearized equations on the core, for all data. (K2), (K3): also the return of ψ\* under the full flow.

**Why (K1) of CORE_RESPONSE had to be changed [PROVED].** By (4.3), ‖K₀(t)‖ = q(t)log(1/(t−t₀))+O(1) as t → t₀, q(t) → B(t₀,0)/B_i(t₀) > 0. So ‖K₀(t₀)‖ is infinite, and no finite w_χ(t₀,x_i) satisfies the printed inequality at t₀.

---

## 3. The two inputs on rays and on the essential rate

> **Proposition 1 (R2 Corollary 4) [PROVED].** *Let (B1) hold. Then κ_m < 1, and every ray that starts at some x < 1 reaches x = 0 in finite time. For each d > 0 the time is bounded by τ(d) for all starts with 1−x ≥ d and all starting times.*

*Proof.* Let y = log x, W = B/x. Then W_y = −W(1−a), and rays satisfy ẏ = 1−W. Two adjacent rays separate by the factor e^{β}, β′ = W(1−a) on the ray. On C, β′ = 1−a_C.
1. *Identity.* For two rays y₁(t) < y₂(t) ≤ 0 with exponents β₁, β₂ (zero at time 0) let F = 2θ²+4/(1+a), I = ∫_{y₁}^{y₂}F dy. For any f, d/dt∫f dy = ∫W[𝒦f+(1−a)f]dy. By Lemma 1, 𝒦F+(1−a)F = 𝒲+Q with 𝒲 = (1−a)²+a_y, a_y = (1+a)(θ²−a), and Q = 3(1−a)²/(1+a)+(1+a)(θ−2κ/(1+a))² ≥ 0 (`check.py`). Also (W(1−a))_y = −W𝒲. So d/dt[I−(β₁−β₂)] = ∫WQ dy ≥ 0. With θ² = ∂_y log(1+a)+a and 0 ≤ a ≤ A this gives, for s ≤ t,
 (3.1) [β₁−β₂]_s^t ≤ I(t) ≤ ω(y₂(t)−y₁(t)), ω(l) = (4+2A)l+2log(1+A).
2. *No long plateau.* a is bounded, and a ≤ ½ for y ≤ −l₀, uniformly in t, by smoothness at the center and periodicity. So there is Λ with ∫_{y}^{0}(1−a) ≥ log 2 for y ≤ −Λ, and the same for each interval of length Λ. So W ≥ 2^j for y ≤ −jΛ. A ray that reaches y ≤ −Λ has ẏ ≤ −1 from then on, and ẏ ≤ 1−2^j below −jΛ. It reaches x = 0 in finite time.
3. Let T be the set of y ≤ 0 whose ray from time 0 never reaches x = 0. These are the rays with y(t) ≥ −Λ for all t. T is closed and ordered, so T = [y_\*,0]. Suppose y_\* < 0. The distance of the rays y_\* and 0 is ∫_{y_\*}^0e^{β_y(t)}dy ≤ Λ. By (3.1), β_{y_\*} ≤ β_y+ω(Λ). So |y_\*|exp(β_{y_\*}−ω(Λ)) ≤ Λ, and β_{y_\*}(t) ≤ β₀ for all t.
4. *A ray with β ≤ β₀ for all times that never leaves has neighbors on its inner side that never leave.* Take y₀ < y_\*. While the distance δ(t) of the two rays is ≤ 1, (3.1) gives β_y ≤ β₀+ω(1) for y₀ ≤ y ≤ y_\*, so δ ≤ (y_\*−y₀)e^{β₀+ω(1)}. If y_\*−y₀ is small, δ ≤ ½ for all times. So the ray y₀ stays in y ≥ −Λ−½ and never leaves. This contradicts the definition of y_\*. So T = {0}.
5. If κ_m ≥ 1, then β on C is bounded above for all t ≥ 0. Step 4 with C in place of y_\* contradicts T = {0}. So κ_m < 1.
6. The ray from (t,−d) passes −Λ−1 at a finite time. This is an open condition in (t,d), and t can be restricted to one period. Rays further in are ahead of it. This gives τ(d). ∎

> **Proposition 2 (L5) [PROVED; the analytic Fredholm theorem is CITED as standard].** *Let (B1) hold, 1 < p < ∞, ρ_p = κ_m+(1−κ_m)/p < 1. In {|z| > e^{ρ_pH}} the spectrum of S_H on L^p(0,1) consists of isolated eigenvalues of finite multiplicity. Their eigenvectors are smooth on [0,1].*

*Proof.*
1. *Compact terms.* For j ≥ 0 let X_j = W^{j,p}(0,1). The average f ↦ f̄ = ∫₀¹f(λx)dλ and f ↦ ∫₀¹λf(λx)dλ are bounded on X_j since p > 1. a/x² and θ/x are smooth in x. (aB/x)ψ̄ = (aB/x²)∫₀^xψ is bounded X_j → X_{j+1}. By (1.2), m = (x/B)∫₀¹λF(λx)dλ with F = 2(θ/x)Bτ ∈ X_j. So xBm = ∫₀^xyF dy gives (Bm)_x = F−∫₀¹λF(λx)dλ ∈ X_j, and b_x = (1+a)m/x ∈ X_j. So ψ ↦ m, b are bounded X_j → X_{j+1}. The embedding X_{j+1} → X_j is compact. Hence ψ_t = (B−x)ψ_x+(aB/x)ψ+Q(t)ψ with Q(t) compact on X_j and strongly continuous in t. By Duhamel's formula S_H^n = W^n+compact on X_j, where W^n is the weighted transport over time nH.
2. *Transport on L^p.* (W_tψ)(x) = w ψ(X), X the start of the ray, w = exp∫(aB/x)dt. So ‖W_tψ‖_p^p = ∫w^p(dx/dX)|ψ(X)|^pdX. On C, w = exp∫a_C and dx/dX = exp∫(1−a_C). By Proposition 1, a ray that is present at time t was in 1−x < d except for a time ≤ τ(d), and for 1−x < d the coefficients differ from those on C by ε(d) → 0. So ‖W_t‖ ≤ C_ε exp((ρ_p+ε)t).
3. *Transport on X_j.* The j-th derivative of W_tψ is w X_x^jψ^{(j)}(X) plus terms with lower derivatives, which are compact from X_j to L^p. X_x ≤ C_ε exp(−(1−κ_m−ε)t) on rays near C, and bounded otherwise after the time τ(d). So W_t on X_j is an operator of norm ≤ C_ε exp((ρ_p−j(1−κ_m)+ε)t) plus a compact one.
4. For |z| > e^{ρ_pH} and n large, S_H^n−z^n is an invertible operator plus a compact one on each X_j. The analytic Fredholm theorem gives the first claim on each X_j. The set {|z| > e^{ρ_pH}} is connected, and for large |z| the resolvents on X_j and on L^p agree on X_j. So they agree there, and so do the spectral projections Π at an eigenvalue. Π has finite rank and X_j is dense in L^p, so ΠL^p = ΠX_j for all j. So ΠL^p ⊂ C^∞([0,1]). ∎

*For one given solution Proposition 1 can be replaced by a check:* κ_m < 1, and the ray map over the time H satisfies X(x) < x for 0 < x < 1. Then every orbit decreases to a fixed point, and the only one in [0,1) is 0. Both hold for the seven solutions (Section 6).

### 3.1 Line-by-line check of R2 Corollary 4 and L5

| step | verdict | remark |
|---|---|---|
| R2 Theorem 1: derivative of ∫f, (W(1−a))_σ, (2.3), (2.1) | holds | algebra checked with sympy |
| R2 (2.2) | holds | I(s) ≥ 0 and θ² = ∂_σlog(1+a)+a |
| Corollary 4: condition (N) | holds | bound: ½(\|σ\|−log(1/η))−A log(1/η), as printed |
| Theorem 2, steps 1 to 3 (rays that never leave) | holds | step 3 needs (2.2) for all rays between σ₀ and σ_\*; it is used so |
| step 4 (uniform time) | holds | for a periodic solution compactness is trivial; [NL] 3.4 is not needed |
| steps 5, 6 (κ < 1) | holds with a shorter proof | for a periodic solution mean ≥ 1 gives a bounded exponent on C directly; the maximum-point argument and passage to limits are not needed |
| dependence on NOLIMIT 3.1 to 3.4 | removed for echoing solutions | a ≤ A and a ≤ ½ near the center follow from smoothness and periodicity |
| L5 (RADIATED Theorem 1, BRIDGE 1.1): compact terms, weight, factor pκ+1−κ | holds | |
| L5: smooth eigenvectors | holds; one input made explicit | RADIATED cites another report for C^j. Steps 1, 3, and 4 above prove it on W^{j,p} |
| L5: period P or half period H | holds | the linearized operator is even in h, so it has period H |

**R2 Corollary 4: holds. L5: holds.** No correction of a statement is needed. Both proofs assume (B1), including smoothness of h up to C for L5.

---

## 4. The core problem

Put, for each t, with all functions of the background taken on the core:
- M(x) = (2/(xB))∫₀^x2|θ|B dy, k̂ = ∫₀^{x_i}(1+a)M dy/y, c₁ = 2+B_i⁻¹∫₀^{x_i}B(1+a)|κ|M dy/y;
- Ψ = sup_core|ψ\*|, G₁ = (B_i/x_i)(2|κ_i|c₁+|P₂|k̂)/m\*_i;
- α(t) = ΨG₁+max{sup_x[2aB/x+|V|k̂+(B/x)|θ|(1+a)M], (B_i/x_i)(c₁+(|θ_i|+|κ_i|)k̂)};
- 𝒜 = ∫_{t₀}^{t₀+H}α dt, ᾱ = sup α, b₀ = min_tB(t,0), c_Z = 1+log⁺(2x_i(t₀)/b₀).

α is bounded: M = O(x), a = O(x²), θ = O(x).

> **Lemma 3 [PROVED].** *Let ψ′ be a smooth solution of (1.4) with m′_i > 0 on [t₀,T]. Put g = m′_i/m\*_i, Ξ = ψ′−gψ\*, and δρ = ρ′−ρ\*, δχ, δη in the same way. Then Ξ solves the core problem with r = gδρ_i, e = gδη_i, τ₀ = τ[Ξ](t₀), g_1 = g′, and κ̂_i[Ξ]/m\*_i = gδχ_i, k_i[Ξ]/m\*_i = gδη_i. Moreover*
> (4.1) (log g)′ = (B_i/x_i)(−2κ_iδχ_i−P₂δη_i)+2θ_i s δρ_i.

*Proof.* Subtract g times (1.4) for ψ\* from (1.4) for ψ′. m_i[Ξ] = m′_i−gm\*_i = 0. For Q = τ, κ̂, k: Q_i[Ξ] = m′_iQ′_i/m′_i−gm\*_iQ\*_i/m\*_i, which gives the ratios. If x_g ≤ x_i, both k vanish at x_g. Along x_i(t), d/dt = D+sL. So (1.7) gives (log m_i)′ = (B_i/x_i)(1+a−2κχ−P₂η)+s(2θρ−1−a) for both solutions. Subtract. ∎

> **Lemma 4 [PROVED].** *(i) The core problem has one solution for r continuous, e piecewise continuous, and τ₀ = τ[Ξ₀] with Ξ₀ smooth and m_i[Ξ₀] = 0.*
> *(ii) With τ₀ only:* (4.2) ‖K₀(t)‖ ≤ [m\*_i(t₀)/m\*_i(t)]c₁(t)c_Z[ℓ(t)+ᾱe^{𝒜}(H+1)] ≤ C_Kℓ(t), *and*
> (4.3) ‖K₀(t)‖ = q(t)log(1/(t−t₀))+O(1), q(t) → B(t₀,0)/B_i(t₀).
> *(iii) |K_ρ|(t,[t₀,t]) ≤ C_K and |K_η(t,s)| ≤ C_K.*
> *(iv) There are δ₀ > 0 and C_a with |K_ρ|(t,[t−d,t]) ≤ C_a d for 0 < d ≤ δ₀. So K_ρ(t,·) has no atom near s = t, uniformly in t.*
> *(v) (ii), (iii), and (iv) hold also for K^η. For each x < x_i the kernels K^x are finite.*

*Proof.*

**Step 1: bounded operators.** Let u(t) = sup_core|Ξ(t,·)|. Then |τ| ≤ 2u. By (1.2), |m| ≤ M u. For x_g ≤ x_i, |k| ≤ k̂u. For x_g > x_i, |k| ≤ m\*_i|e|+k̂u. For κ̂_i use τ/y = Ξ̄_y and integrate by parts:
> (4.4) B_iκ̂_i = B_iΞ̄_i−B(t,0)Ξ(t,0)−∫₀^{x_i}(aB/y)Ξ̄dy−∫₀^{x_i}B(1+a)κm dy/y.

Since ∫₀^{x_i}aB/y dy = B_i−B(t,0), the first three terms are ≤ 2B_iu. So |κ̂_i| ≤ c₁u. (4.4) defines κ̂_i for bounded Ξ. Here Ξ(t,0) is the limit along the ray that arrives at the center at time t. So
|g_1| ≤ G₁u+(B_i/x_i)|P₂||e|+2|θ_i|s|r|.

**Step 2: Volterra equation.** By (J0) no ray leaves the core through x_i. So each point (t,x) of the core lies on a ray that started in the core at t₀, or that entered through x_i at a time ε(t,x) ≤ t. By (1.5), Ξ̄_i satisfies along x_i(t)
> (4.5) (Ξ̄_i)′ = (B_i/x_i)(κ̂_i−(θ_i+κ_i)k_i)+s m\*_ir−g_1ψ̄\*_i,

and at entry Ξ(t,x_i) = Ξ̄_i+m\*_ir. Constants play no role, so take Ξ̄_i(t₀) = 0. Then the core problem is a system of integral equations along rays and along x_i, with sources bounded by αu+f, f = C(|e|+s|r|). If the system is solved with the variable Z_i of (4.5) in place of the average Ξ̄_i, then (Z_i−Ξ̄_i)′ = −s(Z_i−Ξ̄_i), so Z_i = Ξ̄_i. By (1.5) and (2.2), m_i[Ξ] solves (m_i)′ = [(B_i/x_i)−s](1+a_i)m_i, so m_i[Ξ] = 0 stays true. Therefore the integral system and the core problem are equivalent. It has the form
> (4.6) u(t) ≤ Z(t)+sup_{s≤t}m\*_i|r|+∫_{t₀}^t(αu+f)ds, Z(t) = sup{|Ξ₀(y)| : the ray from y is present at time t}.

**Step 3: the initial data.** Let |τ₀| ≤ M₀. From ψ̄_y = τ/y, Ξ₀(y) = τ₀(y)−∫_y^{x_i}τ₀dz/z, so |Ξ₀(y)| ≤ M₀(1+log(x_i(t₀)/y)). A ray with start y satisfies ẋ ≤ x−b₀. It is absorbed at the latest when y = b₀(1−e^{−(t−t₀)}). So a ray that is present at t has y ≥ (b₀/2)min(1,t−t₀), and
> (4.7) Z(t) ≤ M₀c_Zℓ(t).

The Picard iteration for (4.6) converges in the norm sup_t(sup_x|Ξ|)/ℓ(t), because ℓ is integrable. This proves (i), linearity, and uniqueness. Gronwall's inequality with r = e = 0 gives u ≤ M₀c_Z[ℓ(t)+∫α ℓ e^{𝒜}ds]. With |κ̂_i| ≤ c₁u and M₀ = m\*_i(t₀) this is (4.2).

**Step 4: the coefficient of the logarithm.** In (4.4) all terms except B(t,0)Ξ(t,0) are bounded as t → t₀. Indeed Ξ̄_i(t₀) = 0, the sources in (4.6) have a finite integral, a = O(y²), and κm = O(y²)u with |Ξ₀| ≤ C(1+log(1/y)) integrable against y dy. For the same reason Ξ(t,0) = −∫_{y(t)}^{x_i}τ₀dz/z+O(1), where y(t) = B(t₀,0)(t−t₀)(1+o(1)) is the start of the ray that arrives at time t. The supremum over |τ₀| ≤ M₀ is M₀log(1/(t−t₀))+O(1). The constraint m_i[Ξ₀] = 0 is met by a change of τ₀ on a fixed interval away from 0, which costs O(1). This is (4.3).

**Step 5: (iii).** With τ₀ = 0, (4.6) gives u ≤ C(sup|r|+∫|e|). So κ̂_i/m\*_i is bounded on C([t₀,t]) in r, and the Riesz theorem gives K_ρ(t,ds). It is bounded in the L¹ norm of e, so K_η is a bounded function.

**Step 6: (iv).** Let d ≤ δ₀ = min(1,x̲/2) and let r vanish outside [t−d,t], e = 0, τ₀ = 0. Then Ξ = 0 before t−d. Since B ≤ 1, rays that entered in [t−d,t] are at x ≥ x̲/2 until time t. Write Ξ = J+Ξ₁, where J = m\*_ir(ε)exp∫_ε(aB/x)ds on these rays and J = 0 on the others. The position x(s,ε) of the ray that entered at ε satisfies |∂x/∂ε| ≤ e x_is(ε). So
 ‖J(s)‖_{L¹(dx)} ≤ C_J∫_{t−d}^t|r|dε, C_J = e^{1+A₁}sup(m\*_ix_is), A₁ = sup_core aB/x.
J vanishes for x < x̲/2, so |J̄| ≤ (2/x̲)‖J‖₁, J(s,0) = 0, and each of |m[J]|, |k[J]|, |κ̂_i[J]| is an integral of J and J̄ over [x̲/2,x_i] with bounded weights. So all are ≤ C‖J‖₁. The function Ξ₁ satisfies the integral system with the entry value Ξ̄_i in place of Ξ̄_i+m\*_ir, and with sources ≤ α sup|Ξ₁|+C(‖J‖₁+|r|). So sup|Ξ₁(t)| ≤ C∫_{t−d}^t|r|dε, and |κ̂_i[Ξ](t)| ≤ C∫_{t−d}^t|r|dε ≤ Cd sup|r|.

**Step 7: (v).** k_i[Ξ] = −∫_{x_g}^{x_i}(1+a)m dy/y is bounded by k̂u and, for r as in Step 6, by C∫|r|. The bound for τ[Ξ](t₀+H,x) is |τ| ≤ 2u at the time t₀+H > t₀. ∎

*Size of the constants.* 𝒜 is between 389 and 1025 in the seven cases (`bgcheck.log`), so e^{𝒜} is finite and has no practical use. The computed value of sup_t‖K₀(t)‖/ℓ(t) is 0.42 to 0.50. A verified computation must bound ‖K₀(t)‖ from the kernel, with (4.3) for t near t₀.

---

## 5. Proof of Theorem 1

### 5.1 Exact equations of the deviations
From (1.6) and (1.7) for ψ′ and ψ\* (`check.py`):
> (5.1) Lδχ = (1−2θρ\*)δχ+(1−2θχ\*)δρ−2θδρδχ, Lδη = (1+a−2θρ\*)δη−2θη\*δρ−2θδρδη,
> (5.2) 𝒦δρ = (−1+2κχ\*+P₂η\*)δρ+(2κρ\*−1)δχ+(P₂ρ\*−Tθ)δη+2κδρδχ+P₂δρδη.

### 5.2 Invariance on one step
> **Proposition 3 [PROVED].** *Let ψ′ be smooth, ψ′(t₀) ∈ K′, m′_i(t₀) > 0. Then on t₀ < t ≤ t₀+H: m′ > 0 and |δρ| ≤ w_ρ, |δχ| ≤ w_χ, |δη| ≤ w_η on [x_i,1].*

*Proof.*

**Comparison function.** For C₀ ≥ 1 and ε ∈ (0,1] put
> (5.3) E(t) = exp(C₀∫_{t₀}^tℓ ds).

Because ℓ ≥ 1:
> (5.4) ∫_{t₀}^tE ds ≤ ∫_{t₀}^tℓE ds ≤ E(t)/C₀, E(s) ≤ E(t)e^{−C₀(t−s)}.

By Lemma 4 (iii), (iv) with d = min(δ₀,C₀^{−1/2}):
> (5.5) ∫|K_ρ|(t,ds)E(s) ≤ ν₀E(t), ν₀ = C_ad+C_Ke^{−C₀d} → 0 as C₀ → ∞.

Let t_\* be the supremum of all T ≤ t₀+H such that m′ > 0 and |δρ| < w_ρ+εE on {t₀ ≤ t ≤ T, x_i ≤ x ≤ 1}. At t₀, m′ > 0 on [x_i,1], because L log m′ is bounded where m′ > 0, and |δρ| ≤ w₀ < w₀+ε. So t_\* > t₀. C₁, C₂, … depend on the background, ψ\*, the widths, C_w, and C_K, and not on C₀ and ε.

**Step 1: the edge of the core.** For t₀ < t < t_\* let p = (|δχ_i|−w_χ,i)⁺ and q = (|δη_i|−w_η,i)⁺.
- *If x_g > x_i:* Gronwall's inequality for (5.1) and (J2), started at x_g where both functions vanish, gives |δη|−w_η ≤ C₁ℓεE on [x_i,x_g]. (The additional source is (2|θη\*|+2|θ|w_η)εE, and w_η ≤ C_wℓ.)
- By (4.1), |(log g)′| ≤ γ̄+C₂(p+q+εE). Put Y(t) = ∫_{t₀}^t(p+q+εE)ds. While C₂Y ≤ 1, for s ≤ t:
 (5.6) g(s)/g(t) ≤ e^{Γ(s,t)}(1+2C₂Y(t)) ≤ 3e^{Γ(s,t)}.
- By Lemma 3, δχ_i(t) = ∫K_ρ(t,ds)(g(s)/g(t))δρ_i+∫K_η(g(s)/g(t))δη_ids+(g(t₀)/g(t))K₀(t)[·], and in the last term the argument is ≤ βw₀, because ψ′ ∈ K′ gives |τ[Ξ](t₀)| ≤ βw₀g(t₀)m\*_i(t₀). Insert (5.6) and (K1′). Γ is finite because ℓ is integrable. This gives
 (5.7) p(t) ≤ C₃ℓ(t)Y(t)+C₃ν₀εE(t)+C₃∫_{t₀}^tq ds.
 *The factor ℓ(t) is that of ‖K₀(t)‖, by (4.2).* For x_g < x_i, q satisfies the same inequality.
- Let S = sup_{(t₀,T]}(p+q)/(ℓεE). It is finite for T < t_\*, because δχ_i and δη_i are bounded there and w_χ, w_η ≥ 0. By (5.4), Y ≤ (S+1)εE/C₀ and ∫q ≤ SεE/C₀.
 *Times with x_g ≤ x_i:* p+q ≤ C₄[(S+1)/C₀+ν₀]ℓεE. *Times with x_g > x_i:* the same for p, and q ≤ C₁ℓεE. So S ≤ C₁+C₄[(S+1)/C₀+ν₀], and for C₀ ≥ 2C₄:
 (5.8) p+q ≤ C₅ℓεE on (t₀,T], C₅ independent of C₀ and ε.
- So C₂Y ≤ C₂(C₅+1)εE(t₀+H)/C₀. For fixed C₀ and ε small this is < 1. By continuity C₂Y ≤ 1 is never violated, and (5.8) holds on (t₀,t_\*).

**Step 2: the outer region.** Put Δ = |δχ|−w_χ. By (5.1), (J1), and |δρ| ≤ w_ρ+εE,
LΔ ≤ (1−2θρ\*+2|θ|(w_ρ+εE))Δ+(2|θ|w_χ+|1−2θχ\*|)εE. For εE ≤ 1, Gronwall's inequality from x_i, with (5.8) and w_χ ≤ C_wℓ, gives Δ ≤ C₆ℓεE. The same holds for δη. So
> (5.9) |δχ| ≤ w_χ+C₆ℓεE, |δη| ≤ w_η+C₆ℓεE on [x_i,1], t₀ < t < t_\*.

**Step 3: m′ stays positive.** By (4.1), (5.9), and integrability of ℓ, log(m′_i/m\*_i) is bounded on (t₀,t_\*). L log m′ = 2θρ′−1−a is bounded. So m′(t_\*,·) > 0 on [x_i,1], and ρ′, χ′, η′ are continuous up to t_\*.

**Step 4: first contact.** Suppose |δρ| = w_ρ+εE at (t_\*,x_\*). By (J0) the ray through this point stays in x ≥ x_i back to t₀. On it let z = w_ρ+εE∓δρ with the sign for which z(t_\*) = 0. Then z ≥ 0 before. 𝒦(εE) = (x/B)C₀ℓεE ≥ x̲C₀ℓεE, because B ≤ 1. By (J3), (5.2), and (5.9)
> (5.10) 𝒦z ≥ (−1+2κχ\*+P₂η\*)z+(x̲C₀−C₇)ℓεE−C₇ℓε²E².

C₇ does not depend on C₀. *This is the step in which the singular widths are used: every additional term is at most a constant times ℓ, and (5.3) supplies C₀ℓ on the left.* Take C₀ > 2C₇/x̲, and then ε so small that εE(t₀+H) ≤ ½. Then dz/dt ≥ −C z+(positive function). So z(t_\*) > 0, a contradiction. Hence t_\* = t₀+H, and the inequalities hold up to t₀+H. For fixed C₀ let ε → 0. ∎

### 5.3 Return and growth
Let ψ′ be as in Proposition 3, and ψ″ = σ_bψ′(t₀+H). The background at t₀+H is σ_bh(t₀)+const. So with the background at t₀, m[ψ″] equals m′(t₀+H) > 0 and τ[ψ″] = σ_bτ′(t₀+H).
- *Outer condition.* τ[ψ″]/m[ψ″] = σ_bρ′(t₀+H). It differs from ρ\*(t₀) by at most w_ρ(t₀+H)+d_out ≤ w₀ on [x_i,1], by (K3).
- *Core condition.* τ′/m′_i−τ\*/m\*_i = τ[Ξ]/(gm\*_i) at t₀+H. By the representation with K^x, |g(s)/g(t)| ≤ e^{Γ(s,t)}, and (K2), it is at most βw₀−d_in in absolute value.
So ψ″ ∈ K′, smooth, m_i[ψ″] > 0. ψ″ and σ_bS_Hψ′(t₀) differ by a multiple of V, since the label rule changes ψ only by multiples of V.
- *Growth.* At x = 1, 𝒦 = d/dt. By (1.7), d/dt log(m′/m\*) = −2κδχ−P₂δη ≥ −(2|κ|w_χ+|P₂|w_η). The right side is integrable, since w ≤ C_wℓ. By (K4), m[ψ″](1) ≥ G₀m[ψ′(t₀)](1).

Repeat from t₀ with ψ″. This proves (a): there are ψ′_n ∈ K′, ψ′_n−(σ_bS_H)ⁿψ′₀ ∈ ℝV, with m[ψ′_n](1) ≥ G₀ⁿm[ψ′₀](1). Such ψ′₀ exist: ψ₁ is smooth and lies in K′, with m\*_i > 0.

### 5.4 From growth to an eigenvector
Take p = 2 and the space L²(0,1)/constants.
- *Functionals.* By Hardy's inequality ψ ↦ τ is bounded on L². For each x > 0, m[ψ](x) = (xB)⁻¹∫₀^x2θBτ dy is a bounded functional, continuous in x.
- *Distance from the shift.* **There is δ > 0 with inf_c‖ψ′−cV‖ ≥ δm[ψ′](1) for ψ′ ∈ K′.** If not, there are ψ_n ∈ K′ with m[ψ_n](1) = 1 and c_n with ψ_n−c_nV → 0. If a subsequence of c_n converges to c, then ψ_n → cV, m[cV](1) = 1, so c ≠ 0. If |c_n| → ∞, then ψ_n/|c_n| → ±V along a subsequence. The inequalities of K′ are homogeneous and pass to L² limits almost everywhere. So c′V satisfies them for some c′ ≠ 0. Then |τ−ρ\*m| ≤ w₀m implies that m[c′V] ≥ 0 on [x_i,1], and |τ[V]/m[V]−ρ\*| ≤ w₀ where m[V] ≠ 0. This contradicts (K5).
- *Spectral radius.* So ‖S_Hⁿψ′₀‖ in L²/(constants, V) is ≥ δG₀ⁿm[ψ′₀](1). V spans an invariant line. So the spectral radius of S_H on this quotient is at least G₀. By Proposition 2, G₀ > e^H > e^{ρ₂H}. So there is an eigenvalue z of the quotient operator with |z| ≥ G₀, and it is an eigenvalue of S_H on L², because the constants and V span an invariant space of finite dimension. By Proposition 2 the eigenvector is smooth.
- *Not a coordinate mode.* At fixed label the coordinate modes are the constant (rate 0), h_t (rate 0), and the shift (rate 1−κ_m < 1, since κ_m = mean of κ_C² > 0). At fixed singular time the shift has rate 1. The rate log|z|/H is above 1. ∎

*Remark on κ_m > 0.* By Lemma 1 at x = 1, (log(1+a_C))′ = a_C−κ_C². The mean over a period gives κ_m = ⟨κ_C²⟩. If it is 0, then a_C = 0, so θ = 0 and h is constant.

### 5.5 Where w_χ enters, and why the singularity is harmless

| place | form | bound |
|---|---|---|
| (K1′) at time t | the value itself | allowed: ≤ C_wℓ(t), t > t₀ |
| Γ, e^Γ | ∫γ̄dt | ≤ C C_w(H+1) |
| (J1), (J2) at time t | linear ODE in x | w_χ(t,x) ≤ e^{C}(w_χ(t,x_i)+C) ≤ Cℓ(t) |
| (J3) along rays | ∫(…)w_χdt | the part from [t₀,t₀+η] is ≤ C η(2+log(1/η)) |
| (K4) at x = 1 | ∫w_χdt | the same |
| (K2), (K3) | values at t₀+H | finite |
| proof, (5.7) | ‖K₀(t)‖Y(t) ≤ Cℓ(t)εE/C₀ | absorbed by (5.3) |
| proof, (5.10) | Cℓ(t)εE | absorbed by x̲C₀ℓεE |

The referee's outline used the comparison function exp(C∫(1+w_χ,i)). It omits the first of the two proof rows: the excess of Γ is multiplied by ‖K₀(t)‖. The function (5.3) covers it.

---

## 6. Numerical margins under (K1′) [NUMERICAL]

`marg1.py`, constants g = 3, γ = 6, β = 0.5, w₀ = 0.05, that is x_i = the minimal curve with (J0) above min(3ρ_c,0.95), and x_g = zero of θ, or min(1,6ρ_c). All inequalities are solved with equality.
**Treatment of the logarithm.** On the first time step w_χ,i(t) = w_χ,i(t₁)+ν log(Δt/(t−t₀)), ν = βw₀B(t₀,0)/B_i, by (4.3). Its integral is Δt(w_χ,i(t₁)+ν).

| solution | time steps n | (K3), needed < 1 | (K2), needed < 1 | rate from (K4), needed > 1 | change against the grid value at t₀ | (K3), (K2) with ‖K₀‖ doubled on the first 10 steps |
|---|---|---|---|---|---|---|
| 2 | 200; 400 | 0.3237; 0.3355 | 0.3135; 0.3176 | 2.839; 2.839 | 5·10⁻⁵ | 0.330, 0.316 |
| 3 | 250; 500 | 0.1045; 0.1040 | 0.1166; 0.1136 | 3.036; 3.037 | 5·10⁻⁵ | 0.109, 0.120 |
| 4 | 350; 700 | 0.0657; 0.0656 | 0.0528; 0.0518 | 3.138; 3.140 | 3·10⁻⁵ | 0.070, 0.055 |
| 5 | 500; 1000 | 0.0683; 0.0678 | 0.0348; 0.0378 | 3.190; 3.191 | 3·10⁻⁵ | 0.074, 0.036 |
| (3,2) | 200; 400 | 0.0015; 0.0015 | 0.0024; 0.0022 | 2.541; 2.546 | < 10⁻⁵ | 0.002, 0.002 |
| (5,1) | 200; 400 | 0.1295; 0.1322 | 0.1927; 0.1963 | 2.302; 2.303 | < 10⁻⁵ | 0.130, 0.193 |
| (6,1) | 200; 400 | 0.1661; 0.1687 | 0.2522; 0.2570 | 2.261; 2.263 | 10⁻⁵ | 0.167, 0.253 |

- **The statement of the referee (at most 10⁻⁴) is confirmed.** With 200 and 400 nodes in the core at t₀, (K3) and (K2) differ by at most 10⁻⁴.
- The second backgrounds (A) give (K3) 0.314, 0.104, 0.066, 0.068, 0.0014, 0.129, 0.177 and (K2) 0.310, 0.114, 0.052, 0.048, 0.0021, 0.191, 0.270.
- *Other hypotheses.* (P): min m\*/m\*(t,1) = 1.00, 0.70, 0.39, 0.21, 0.86, 0.75, 0.73 for solutions 2 to 5, (3,2), (5,1), (6,1) at the finer time step. (K5): m[V] changes sign for solutions 3 to 5; for the others |ρ_V−ρ\*| reaches 1.2 to 4.6. (J0): by construction.
- *(B2)* (`bgcheck.log`): θ(t₀,·) has one sign on (0,1] in all seven cases. min|θ|/x = 0.78 (solution 2) and 0.97 to 1.00 (others). |h_x(t₀,0)| = 13.8, 30.2, 87.8, 283, 15.7, 6.1, 7.1.
- *Conclusions of Proposition 1:* κ_m = 0.661, 0.768, 0.825, 0.859, 0.730, 0.806, 0.838. The ray map over H satisfies X(x) < x at all 360 tested starts, and near C the factor agrees with e^{(1−κ_m)H}.
- *Surplus.* If (J1), (J2), (J3), and (K1′) get the additional term μℓ(t) on the right side, and (K2), (K3) the term μ, all hypotheses still close up to μ/w₀ = 0.145, 0.171, 0.098, 0.049 for solutions 2 to 5, and 0.498, 0.347, 0.306 for (3,2), (5,1), (6,1).

---

## 7. A background that is only computed

**In plain words.** A computer gives a function h⁰ that solves the equation up to a small error. The criterion for h⁰ alone proves nothing, since a mode is a property of an exact solution. Suppose that someone proves that an exact solution lies within a known small distance of h⁰. Then the criterion transfers to it, if the inequalities for h⁰ hold with room that exceeds a constant times this distance.

**Norm X.** Let h¹ be exact with (B1) and H¹, σ_b. Let h⁰ be C² in x, continuous in t, h⁰(t+H⁰) = σ_bh⁰(t)+const. Put ϖ = H¹/H⁰ and ĥ(t,x) = h¹(t₀+ϖ(t−t₀),x). With a fixed positive weight ω(t,x) = x+ρ_c⁰(t),
> (7.1) **dist_X = |log(H¹/H⁰)|+sup_{t,x} ω|∂_x(ĥ−h⁰)|.**

No t-derivative and no second x-derivative of the difference is needed. The weight is a normalization: ω|h_x| ≤ 12.4 for all seven backgrounds, while |h_x| reaches 1875 for solution 5.

**Hypotheses for h⁰ with surplus μ.** Let ψ\*⁰ be a C¹ function with e\* = D⁰ψ\*⁰−𝓛₀⁰ψ\*⁰+V⁰k\*⁰, |e\*| ≤ μ_\*. Let the kernels of h⁰ be defined by the integral system of Lemma 4, Step 2. (For a background that is not exact, m_i[Ξ] = 0 is not preserved. This does not matter, because the system defines the kernels.) The hypotheses hold *with surplus μ* if (J0) holds; (J1) to (J3) hold with +μℓ(t) on the right side, on x ≥ x_i(t)−μ; (K1′) holds with +μℓ(t); (K2) and (K3) hold with +μ; (K4) holds with log G₀ ≥ H⁰+μ after subtraction of a further μ; (K5) holds with w₀+μ, or with sign change of m[V] of size μ; m\* ≥ m̲ > 0 on x ≥ x_i−μ; and the widths are Lipschitz in x with constant ≤ C_wℓ(t).

> **Theorem 2 [PROVED].** *There are C and μ₀ > 0 such that: if the hypotheses hold for h⁰ with surplus μ ≤ μ₀, if h¹ is an exact solution with (B1), and if*
> (7.2) **C(dist_X(h¹,h⁰)+μ_\*) ≤ μ,**
> *then h¹ has a smooth physical growing mode of rate above 1.* *C depends on: H⁰, sup|h⁰_x|, sup|h⁰_xx|, min B⁰(t,0), min and max x_i (max x_i < 1), m̲, sup of ψ\*⁰ and ψ\*⁰_x, the Lipschitz constant of x_i, C_w, C_K, and the propagator norms of Step 3. These are all quantities of the computed objects.*

*Proof.* Write δ for dist_X+μ_\*. O(δ) means ≤ Cδ with C as stated. By rescaling time the equations of h¹ have the factor ϖ = 1+O(δ) in front of D-velocities and sources.
1. *Coefficients.* On each cone θ/x, a/x², κ/x, B, and V are Lipschitz functions of ĥ_x in the supremum norm (Gronwall in x for a and κ). So they differ by O(δ). As functions of x, θ, a, κ, B, and B_x have Lipschitz constants that depend on sup|h_x| only. For V⁰ the constant needs sup|h⁰_xx|.
2. *Coordinates that carry rays to rays.* Let A_j(t,x) be the time at which the ray of h^j through (t,x) reaches x = 0. On x ≤ x̄ with max x_i < x̄ < 1 it is finite, by Proposition 1 for h¹, or by continuity from h⁰. Define φ_t by A₁(t,φ_t(x)) = A₀(t,x). In terms of the position X_j(t;A) of the ray that arrives at time A, ∂_AX_j = B_j(A,0)exp∫_t^A(∂_xB_j−1)ds. The velocities differ by O(δ), and ∂_xB_j is Lipschitz in x. So φ_t(x)/x = 1+O(δ) and ∂_xφ_t = 1+O(δ). For h¹ use the curve x_i¹ = φ_t(x_i) and x_g¹ = φ_t(x_g) for x_g ≤ x̄, x_g¹ = x_g otherwise. Both backgrounds have the period H⁰ up to sign in the rescaled time, so x_i¹ returns after H⁰. **(J0) for x_i¹ holds exactly**, because it says that A₀(t,x_i(t)) does not decrease. The factor s changes by O(δ).
 *Why this is necessary.* K_ρ(t,ds) has an atom at the entry time of the ray that arrives at the center at time t. In fixed coordinates this atom moves with the background, and the total variation of the difference of the kernels does not tend to 0. With φ_t entry and arrival times agree.
3. *Kernels.* If Ξ solves the core problem of h¹, let Ξ̃(t,x) = Ξ(t,φ_t(x)). Then D⁰Ξ̃ = (DΞ)∘φ_t. All other terms are bounded functions times integrals ∫₀^x(·)dy. By Steps 1 and 2 the operators of the two systems differ by O(δ) in norm on bounded functions, and the data r and e are the same functions of t. For the initial data, ∫τ₀dφ/φ−∫τ₀dx/x = O(δ)(1+log(1/y))sup|τ₀|. By Duhamel's formula the solutions differ by at most O(δ)ℓ(t) times the norm of the data, where the constant is the product of the propagator norms of the system for the interior source, for the boundary data, and for the evaluation of κ̂_i. So for bounded weights ∫|K¹_ρ−K⁰_ρ|(t,ds)W(s) ≤ O(δ) sup W, and the right side of (K1′) changes by O(δ)ℓ(t). The same holds for (K2).
4. *Comparison trajectory.* Let ψ\*¹ be the exact trajectory for h¹ with ψ\*¹(t₀) = ψ\*⁰(t₀). The difference solves the linear equation of h¹ with the source O(δ)(|ψ\*⁰_x|+|ψ\*⁰|)+e\*. This equation is a Volterra equation with bounded operators on bounded functions on [0,1]. So the difference is O(δ). Since m\* ≥ m̲, ρ\*, χ\*, η\* change by O(δ) on x ≥ x_i−μ.
5. *Conclusion.* (J1) to (J3) are pointwise. Their two sides change by O(δ)ℓ(t); in 𝒦w_ρ the change of the velocity multiplies ∂_xw_ρ, and this is the reason for the Lipschitz condition on the widths. The passage from x_i to x_i¹ changes the edge values of the widths by O(δ)ℓ(t). So with (7.2) all hypotheses of Theorem 1 hold for h¹, with the same widths. (B2) is not needed, since ψ₁ = ψ\*⁰(t₀) is given (smooth it by a change of size O(δ) if necessary). Theorem 1 gives the claim. ∎

**What C is, and what is missing.**
1. *Structure.* C is a sum of products (Lipschitz constant of the coefficients)×(propagator norms of the core problem and of the flow on [0,1])×(1/m̲ and bounds of the widths). If one replaces the propagator norms by Gronwall's bound, C contains e^{𝒜} with 𝒜 = 389 to 1025. That is of no use. The propagator norms must be enclosed by computation. *This is not done, so no number C is available.*
2. *Observed sensitivity [NUMERICAL]* (`sens.sh`, `logs/p_*.log`). I replaced h⁰ by h⁰+δ·cos(πqt/H)sin(wx)/w, w ∈ {3,30}, two values of q, with δ in {0.001, ±0.01, 0.1}. The maximum of |change|/|δ| over the runs with |δ| ≤ 0.01 (one time resolution):

 | solution | (K3) | (K2) | rate | surplus μ/w₀ | at \|δ\| = 0.1 |
 |---|---|---|---|---|---|
 | 2 | 2.8 | 3.2 | 2.1 | 0.7 | all four tested directions pass; (K2) up to 0.89 |
 | 3 | 2.0 | 5.3 | 5.2 | 1.2 | three pass, **one fails** (m\* changes sign at C) |
 | 4 | 2.2 | 4.1 | 10 | 2.0 | all four pass |

 These numbers are lower bounds of C for a few directions. They are not an estimate of the supremum.
3. *Distance of the two stored backgrounds* (A against B) in X (`abdist.log`): 0.001, 0.016, 0.13, 0.039 for solutions 2 to 5, and 0.029, 0.26, 2.9 for (3,2), (5,1), (6,1). The A grids are the coarse ones. The residuals of the B backgrounds are 3·10⁻⁷ to 1.3·10⁻⁵ between time nodes (CONE_LONG_PERIOD), but a residual is not a distance.
4. *Missing for a computer-assisted proof:* (a) existence of the exact solution with a bound of dist_X, for example by a Newton-Kantorovich argument with an enclosure of the inverse of the linearized periodic problem; for solutions 2 to 5 and the drift solutions this does not exist; (b) enclosures of ψ\* over two half periods, of the kernels as total variations, and of ‖K₀(t)‖ with (4.3) near t₀; (c) widths with a positive surplus, for which the values of Section 6 show room; (d) enclosures of the propagator norms in C. *Item (d) can be avoided:* evaluate all hypotheses directly in interval arithmetic on the ball {dist_X ≤ δ} around h⁰. In that form Theorem 1 is sufficient, and Theorem 2 serves only to show that the procedure ends if δ is small.

---

## 8. Comparison with Gonçalves, Zenodo 25547669

Source: `../papers/ZENODO_THRESHOLD.md` and LIT.md 3.2, 3.3. I did not read the record again. **Its claim:** for solution 1, the spherically symmetric physical Floquet modes with positive rate, modulo gauge, form a one-dimensional space. The rate is in [2.674040, 2.674115]. The method is an operator form of Rouché's theorem and Newton-Kantorovich enclosures. It is a preprint without human peer review. It "asserts nothing about the linearized evolution semigroup". Three other works (Hernanz; Matuzas, Zenodo 25566023; Kuang) claim mode counts of the half-period map for solution 1, and nonlinear threshold theorems.

| question | Gonçalves, solution 1 | cone theorem |
|---|---|---|
| solution 1 | claimed theorem | not covered. The cone of CONE_UNIFORM is not invariant for it. The present cone was not tested for it: no background in the format of `cone_theorem/` exists |
| solutions 2 to 5, (3,2), (5,1), (6,1) | nothing | would give at least one growing mode of rate above 1, after existence and enclosures. Both are missing |
| existence of the background | imported from Reiterer and Trubowitz | hypothesis (B1) |
| upper bound on the number of modes | exactly one | **not given.** For example solution 2 has three growing modes numerically; the theorem says "at least one" |
| simplicity, real multiplier | yes | not given |
| precision of the rate | about 10⁻⁵ relative | one-sided: 2.84 against the computed 2.875 for solution 2, 2.26 against 2.275 for (6,1) |
| statement on the evolution | excluded by its author for that paper; the three other works have it | yes: each smooth element of K′ with m_i > 0 grows at least like G₀ⁿ. The set is explicit |
| exact constraint and gauge treatment | yes | only the list of coordinate modes at rate ≤ 1 |
| nonspherical perturbations, nonlinear dynamics | no | no |

**What the cone would add:** existence of one growing mode for solutions other than solution 1, and an explicit set of growing data. **What it would not add:** anything on solution 1 as a mode count, an upper bound for any solution, or a statement for a family. The Rouché technique also applies to other single solutions once they are enclosed, and it gives more there (a count). So for single solutions the cone is the weaker tool, with fewer objects to enclose. I did not compare the costs.
The sentence "open even in the spherically symmetric model" concerns the general statement. For solution 1 computer-assisted proofs are claimed.

---

## 9. Weak points

1. One author, no second reader. Steps to check first: Lemma 4 (iv), inequality (5.7), and Theorem 2, Steps 2 and 3.
2. Nothing is verified with error bounds. In Section 6 the inequalities are solved with equality; the surplus is a separate computation.
3. (K1′) and (K2) are hypotheses on the linear flow in the core, for all data. For the drift solutions the core covers up to 95 % of the cone at some times. There the gain over a statement on the full flow is small.
4. An approximate growing mode enters through (K3) and (K4). The theorem does not explain why a mode exists.
5. The constants g, γ, β, w₀ were chosen after computations on the same seven solutions.
6. Lemma 4 gives constants that are explicit and too large for use (e^{𝒜}).
7. Theorem 2 has no numerical C. The perturbation test covers few directions, and solutions 2, 3, and 4 only.
8. The first time steps have a discretization error of order one in ‖K₀(t)‖, because the data are singular. Doubling the kernel on ten steps changes (K3) and (K2) by at most 0.007 and leaves every hypothesis satisfied.
9. L5 needs smoothness of h up to C. The theorem does not apply to solutions of finite regularity at C.
10. No literature search was made in this run. The ingredients (Volterra equations, comparison, Fredholm theory) are standard, and no novelty is claimed.

## 10. Statements of the earlier reports that are withdrawn or corrected

| report | statement | status |
|---|---|---|
| CORE_RESPONSE | (K1), at t = t₀ | **withdrawn**; replaced by (K1′) |
| CORE_RESPONSE | Theorem 1 as printed | **withdrawn** (empty hypothesis); replaced by Theorem 1 here |
| CORE_RESPONSE | "All hypotheses hold numerically" | corrected: true for (K1′), in double precision, without enclosure |
| CORE_RESPONSE | title and text "background hypotheses only"; "the existence of a growing mode now follows from finitely many inequalities on the background" | **withdrawn**; correct: conditions for one solution, including the linear flow in the core and an approximate mode |
| CORE_RESPONSE | Lemma 1: "bounded operators on bounded functions" for the data at t₀ | corrected: the data ψ′ have a logarithm at x = 0; Lemma 4 here |
| CORE_RESPONSE | proof of Theorem 1, comparison function εe^{Ct} | corrected: (5.3) |
| CORE_RESPONSE | hypotheses θ(t₀,·) ≠ 0, h_x(t₀,0) ≠ 0, and existence of the background, not listed | added: (B1), (B2) |
| CORE_RESPONSE | point 4 of its Section 10 (jumps of x_g in the kernels not written out) | settled: Section 1 (c Lipschitz) and Lemma 4 (e piecewise continuous) |
| CORE_RESPONSE | Lemma 4 (error term) "coordinates in which their ingoing rays coincide" | holds; such coordinates are constructed in Theorem 2, Step 2 |
| FRONT_PASSAGE | Theorem C | **withdrawn** (its (J6) is never true for the cone with the quotient; its (C2) fails for narrow perturbations) |
| FRONT_PASSAGE | condition (C2) with the weight x/x_i, and "(C2) holds" in its Section 6 | **withdrawn** (CORE_RESPONSE Proposition 3) |
| FRONT_PASSAGE | Theorem B | holds; to be read with widths ≤ C_wℓ(t) at t₀. Its proof is contained in Proposition 3 here |
| CORE_REFLECTION | 2.2: "S ≥ 0 implies θτ ≥ 0 and m ≥ 0" | corrected: e₀θτ ≥ 0 and e₀m ≥ 0, e₀ = sign θ. The same factor belongs in the two-sided bounds after its Corollary and in Theorem 1 |
| CORE_REFLECTION | Theorem 3 | logically valid; **empty** for zero drift with negative multiplier (FRONT_PASSAGE Theorem A). Not to be cited |
| CORE_REFLECTION | (H3) "tested numerically" for zero drift | **withdrawn** as evidence: (H3) is false there, and the tests had finite width |
| CONE_UNIFORM | rate 3.15 and period of solution 5; rows marked "background not resolved" | superseded: rate 3.290, P = 18.685 (CONE_LONG_PERIOD, REVIEW_CONE_CHAIN) |
| CONE_UNIFORM | criterion of its Section 3 | holds; add "some element of K\* has q > 0" |
| CONE_UNIFORM | conjecture with constants independent of the period, at the fixed label | not expected to hold (CORE_REFLECTION Proposition 2, CONE_LONG_PERIOD); to be stated modulo the shift |
| THREE_INPUTS 3 | criterion 3.2 and the bound with I₀ | hold. The tables use a background of solution 5 that was not converged |
| OPEN_PROBLEM | L5; L-list 3.12 (R2 Corollary 4) | hold; second derivation in Section 3 here |
| REVIEW_CONE_CHAIN | outline of the repair, item 3 | conclusion correct; one term omitted (Section 5.5) |
| all five | "open even in the spherically symmetric model" | keep for the general statement; add that for solution 1 a computer-assisted proof is claimed (Section 8) |

**For the ledger.** Theorem 1: one report, no second reader. R2 Corollary 4 and L5: two derivations. Permitted citation: "a sufficient criterion for a growing mode of one exact echoing solution, verified numerically without error bounds on seven computed backgrounds".

## 11. Files (`cone_theorem/`; run with `../.venv/bin/python`)
`check.py` (exact identities), `marg1.py`, `run1.sh` (Section 6; logs `m_*`, name_resolution_core nodes), `bgcheck.py` ((B2), Proposition 1, constants of Lemma 4), `sens.sh`, `abdist.py` (Section 7). Copies with changes from `core_response/` and `front_passage/`: `base.py`, `state.py` (perturbed background), `resp.py` (number of core nodes), `kern.py` (logarithm at t₀, surplus), `margins.py`. `data/`: cache, can be deleted.
