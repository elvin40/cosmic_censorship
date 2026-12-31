# The middle zone: Christodoulou's mechanism, two trapping criteria for arbitrary slices, and what they do not give (2026-12-31)

One author (AI), one session, no second reader. Script, log: `core/checks.py`, `core/checks.log`.
Levels: **PROVED** (argument here, not refereed); **CITED**; **SYMBOLIC**; **NUMERICAL**; **CONDITIONAL**; **OUTLINE**; **OPEN**; **REFUTED**.
[T4] = TOP_DOWN_4, [Nos] = NOSYM_INSTABILITY, [Unc] = UNCERTAINTY, [Ext] = EXTERIOR, [ST] = STRAIN_TRAP, [Exit] = ONE_EXIT, [Mar] = MARGIN, [Conc] = CONCENTRATION, [Rate] = RATE_ONE, [Chr] = Christodoulou, math/9901147 (local text read: Theorems 2.1, 3.1, 4.1).
Conventions: k > 0 for contraction; for a closed surface S = ∂E with normal out of E, θ⁺ = H_S − tr_S k.

## 0. Results

**The core does not close. No assumed statement is removed, and none is logically weakened.** The new content is on the trapping side of the middle zone.

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1 (volume criterion).** Let λ = sum of the two smallest eigenvalues of k. If one region Ω in a spacelike slice has ∫_Ω λ dV > Area(∂Ω), then every neighborhood of Ω contains an outer trapped region. No field equation, symmetry, bound on derivatives, or condition on the boundary. The constant 1 is sharp | PROVED (2.2) |
| 0.2 | So on slices in the late part of an unenclosed end, **∫_Ω λ ≤ Area(∂Ω) for every Ω**. This needs no limit, no tower, and no smallness | PROVED (2.3) |
| 0.3 | The criterion is stable under C⁰ convergence of h and L¹ convergence of k. The earlier persistence theorems need one derivative more | PROVED (2.3) |
| 0.4 | **Theorem 2 (many scales).** If a slice has no apparent horizon, its Jang solution satisfies a one-dimensional inequality in log ρ with the operator −∂²+¼−q. This is the same operator, with the same number ¼, as for one light ray in [Unc] | PROVED, given the cited existence theorem (2.4) |
| 0.5 | **Accumulation over scales is refuted as a source of trapping.** On N, on tubes in the exterior, and on slices, each scale brings its own budget (8π, or ¼). Moderate strain on infinitely many scales stays below it | PROVED in three forms (2.1, 2.4) |
| 0.6 | Christodoulou's logarithm is not a sum over scales. It is the price for one thin annulus without upper bounds | from [Chr] (1.2) |
| 0.7 | For continuous data his limit condition is **automatic** when the rescaled field on N is bounded. It costs one condition only if the data may jump at N | PROVED (1.3) |
| 0.8 | The same holds for vacuum shear, for each generator of N | PROVED (2.5) |
| 0.9 | Conditional theorem for vertices; its assumed estimate has content only for vertices that pass Theorem 1 on every slice | CONDITIONAL (3) |

**Plain meaning.** We asked whether waves of medium strength, repeated at every size, must finally trap light. The answer is no: at every size the geometry supplies a new amount of outward spreading, and the waves must beat that amount at that size. We found a simple new test for a trapped region: contraction in the volume against the area of the boundary. It works for any slice and has the best constant.
**Implication:** the range between "regular" and "hidden" now has an explicit upper edge on slices, but medium waves below this edge remain untouched. **Verdict: good for tools, neutral for the conjecture, bad for the accumulation idea.**

---

## 1. Christodoulou's mechanism, and smooth data

### 1.1 Logical structure [CITED: Chr]
Round model. t = −log r on the singular cone N, μ = 2m/r, a = μ/(1−μ), γ(t) = ∫₀ᵗa, θ = r∂_rφ, ζ = the ingoing derivative, index 0 = value on N.
1. *Transport on N:* dθ₀/dt = aθ₀+ζ₀. So θ₀(t) = e^{γ(t)}(θ₀(0) − I(t)), I(t) = −∫₀ᵗe^{−γ}ζ₀.
2. *Criterion of 1991 (one annulus).* For two spheres on one outgoing cone, δ = r₂/r₁−1 ≤ c₀: if 2(m₂−m₁)/r₂ > c₁δ log(1/δ), a trapped sphere forms later.
3. *Theorem 2.1.* If γ is unbounded and not (I(t) → θ₀(0)), an apparent horizon starts at O. *Reason:* without a horizon, item 2 bounds the mean square of θ near N by C log(1/δ), but θ₀ grows like e^γ.
4. *Theorem 3.1.* If I(t) → θ₀(0), the same conclusion holds if the mean square of the exterior part of θ exceeds a gauge function g along a sequence, g(s) = e^{−γ(t)/4} at s = e^{−t−5γ(t)}.
5. *Theorem 4.1.* f₁ has a jump at N and changes θ₀(0). f₂ vanishes at N and violates item 4. Both vanish inside N, so N, γ, and I do not change. Each exceptional datum is the only exceptional point of its plane.

So the structure is: *no horizon ⇒ one equation on N and one smallness condition outside N; two exterior directions violate them.* A lower bound on size is not used. The middle zone is not closed by size.

### 1.2 The logarithm
- It occurs in item 2 for **one** annulus and δ → 0. It replaces the missing upper bound on θ inside the annulus. For δ ~ 1 there is no gain.
- It does not say that annuli of many scales add up. The self-similar solutions with 0 < k² < 1/3 have constant 2m/r = k²/(1+k²) on N on infinitely many scales, and no trapped sphere. **So "sub-threshold concentration, summed over scales, traps" is false in the solved model.** This corrects the premise of the task.

### 1.3 Which part is a codimension
> **Proposition 1 [PROVED].** *Let the datum be continuous at N, γ → ∞, and θ₀(t_j) bounded along a sequence t_j → ∞. Then I(t_j) → θ₀(0). In particular every one-parameter family of such data, each with its own cone N, satisfies the limit condition for all parameters.*

*Proof.* θ₀(0)−I(t_j) = e^{−γ(t_j)}θ₀(t_j) → 0. By continuity θ₀(0) is the limit from inside N, so it is fixed by the interior. ∎
- In BV one can change θ₀(0) from outside and keep N. Then the condition is one equation. For continuous data the outer value is not free, and an interior change moves N. **So the equation gives no codimension for continuous data.** What remains is item 4.
- *Item 4 for a rate γ = κt:* g(s) = s^{κ/(4(1+5κ))}. A perturbation that vanishes at N faster than this power, in particular each smooth exterior one, is not covered. The sharp power in the collar is κ/(1−κ) (TRANSFER_2P1 Theorems A, B; Li 2508.07655 for self-similar cones).

### 1.4 Literature state for smooth data

| result | class | source and level |
|---|---|---|
| exceptional set has codimension ≥ 1 | BV, exterior directions; γ = ∞ is a hypothesis | [Chr] |
| the hypothesis γ = ∞ at a singular point | absolutely continuous data | An–Chen–He 2612.33501, preprint. The source was read as a tool summary only |
| charged field, codimension ≥ 1 | absolutely continuous | An–Tan 2402.16250, preprint, through ROUTE_TRAP |
| instability of the k-family from outside and from inside | C^{p/(1−p)}, p < k² only | Li 2508.07655, Theorems 1.1, 1.2 [text read]. Interior BV version for general singular data: his Theorem 1.3 |
| stability of the k-family for small k | the regularity of the background, C^{1,k²/(1−k²)}; "particularly implies" stability under small smooth perturbations | Zheng 2605.16235 [text read]; the linear input is disputed in SZ_CONFLICT |
| trapped surface from one smooth exterior perturbation | small in BV, **large** in the threshold norm | Zheng 2605.16235, appendix |
| generic C^k data have no naked singularity | **2+1** dimensions, Λ < 0, each k ≥ 2 | Cicortas 2605.19143. The blueshift rate is ≥ 2 there; in 3+1 its lower limit is at most 1 ([Rate]) |

**So for smooth spherical data in 3+1 the genericity statement is open, and so is the rigorous existence of a smooth naked example.** The search was short (three web searches, six sources). The published direction "smooth perturbation, small in C^∞, destroys a smooth naked solution" was not found for the scalar field.

---

## 2. The vacuum analog

### 2.1 No accumulation on N or on tubes
**On N.** Use [Nos] Section 3: J = area element along a generator, t = −½log J, B = accumulated incoming shear (dB/dt = a ≥ 0), A = −¼Jθ_Lθ_k (= 1−2m/r in the round case, up to a constant). Put 𝒦 = J(K_S−div ζ−|ζ|²) for the foliation by J. Then [Nos] (3.3), (3.4) give
 (2.1) **dA/dt = (1+a)A − 𝒦**.
*Check:* in the round case A = 1/κ, a = ζ₀², 𝒦 = 1, and (2.1) is equation (1.20a) of [Chr]. ∎
> **Proposition 2 [PROVED].** *If e^{−t−B}A → 0 along a sequence on a generator, then*
>  (2.2) A(t) = lim ∫_t^{t_j}e^{−(t′−t)−(B(t′)−B(t))}𝒦(t′)dt′.

*Proof.* Multiply (2.1) by e^{−t−B} and integrate. ∎
- The memory has length at most one unit of log scale. **Incoming shear of mean rate κ on infinitely many scales only divides A by about 1+κ.** It never changes the sign. A ≤ 0 needs 𝒦 ≤ 0 in the weighted mean, that is torsion (or negative curvature of sections), in the current scale.

**On tubes in the exterior.** Let S_τ, 0 ≤ τ ≤ T, be spheres with normal velocity V = aL−L̲, g(L,L̲) = −2, and q = ½g(∇_VL,L̲) (the q of [Ext] 2.1).
> **Proposition 3 [PROVED].** *In vacuum, with no homothety,*
>  (2.3) d/dτ ∮θ_L dA = 8π − 2∮|ζ|² − ∮a|χ̂|² + ∮(½aθ_L²−qθ_L).
> *∮θ_L dA is invariant under scaling. If it stays in [−C,C] for T units of log scale,*
>  (2.4) mean over τ of ∮(2|ζ|²+a|χ̂|²) = 8π + mean of ∮(½aθ_L²−qθ_L) + O(2C/T).

*Proof.* The proof of [Ext] Theorem 1 computes δ_Vθ_L pointwise, and it holds for each tube. Homothety is used there only to put the left side equal to zero. Along L̲ the coefficient is constant, so no derivative of a coefficient occurs. ∎
*Check:* Schwarzschild, arbitrary tube, inside or outside the horizon: residual 0 [SYMBOLIC]. The terms with ζ, χ̂ were tested in [Ext] to 9 digits in the homothetic case.
- **Exact answer to the accumulation question.** Gauss–Bonnet supplies 8π *per unit of log scale*. Shear and torsion are compared with 8π in each unit. The deficit is not carried to the next scale. T enters only through the boundary term 1/T.
- An outgoing ray outside N crosses each value of the similarity variable once. A ray on an incoming cone just outside N crosses about log(1/v)/(1−κ) scales, but it obeys (2.1) with its own a, so the memory is short. The difference of A between this cone and N grows like e^{t+B}; this is the known threshold of [Nos], and it needs flux ≥ e^{−t−B}A. So nothing new occurs.

### 2.2 A trapping criterion with a sharp constant
Let (Σ,h) be a smooth Riemannian 3-manifold, k a smooth symmetric tensor with eigenvalues k₁ ≤ k₂ ≤ k₃, **λ := k₁+k₂**. Then tr_Πk ≥ λ for each tangent plane Π.
> **Theorem 1 [PROVED].** *Let Ω ⊂ Σ be compact with finite perimeter, and ∫_Ωλ dV > Area(∂Ω). Let U be a relatively compact open set with smooth boundary that contains Ω. Then there are ε > 0 and a nonempty compact region E ⊂ U with C^{2,α} boundary and θ⁺ ≤ −ε on all of ∂E. Moreover Area(∂E) < ∫_Eλ dV.*

*Proof.*
1. Choose ε with ∫_Ω(λ−ε) > Area(∂Ω). λ is Lipschitz. Let d = distance to ∂U, smooth for d < d₀. Choose a bounded Lipschitz function λ′ ≤ λ−ε on U with λ′ = λ−ε on Ω and λ′ < −sup|Δd|−1 on {d < d₁}.
2. Minimize F(E) = Per(E)−∫_Eλ′ over sets of finite perimeter in U. A minimizer exists by compactness. F(Ω) < 0 = F(∅), so it is not empty.
3. *It stays away from ∂U.* For s < d₁ the divergence theorem for ∇d on E∩{d < s} gives Area(E∩{d = s}) ≤ Per(E;{d < s})+∫_{E∩{d<s}}|Δd|. So F(E∩{d > s})−F(E) ≤ ∫_{E∩{d<s}}(|Δd|+λ′) < 0 unless E∩{d < s} has measure zero.
4. The boundary is C^{2,α}, since the dimension is less than 8 and λ′ is Lipschitz. The first variation is H = λ′. So θ⁺ = λ′−tr_Sk ≤ λ−ε−tr_Sk ≤ −ε.
5. F(E) < 0 and λ′ ≤ λ give the last claim. ∎

- **Not used:** field equations, energy conditions, slices of a special type, boundary conditions. The past type (H = −tr k) does not occur in the conclusion. The proof is short, and I expect that it is known in some form; one web search found nothing. No claim of novelty.
- *Difference from Schoen–Yau and its later versions* (table in [Conc]): those need μ−|J| > 0, which is 0 in vacuum, or a large mean curvature of the boundary.
- *It is a detector.* It finds a trapped region in the given slice. It does not predict one. For a fixed end this is sufficient, since all late slices are available.
- *Sharp.* Flat space, slice t = −√(1+r²): h hyperbolic, k = h, λ = 2, and Area−2·Vol = 4πχ−2π+2πe^{−2χ} > 0 for balls of radius χ, with 2Vol/Area → 1.
- *Limits.* On maximal slices λ = −k₃ ≤ 0, and the criterion is empty. So it sees contraction in all planes, not pure shear. The slice must be chosen.

### 2.3 Consequences
> **Corollary 1 [PROVED].** *Let P be unenclosed in the sense of version A (REVIEW_ENCLOSED): no outer trapped region meets P∩I⁺(q). Then for each smooth acausal slice U ⊂ P∩I⁺(q) and each Ω compact in U:*
>  (2.5) **∫_Ωλ dV ≤ Area(∂Ω).**
> *If P is visible, the same holds for slices in the past of the regular segment of null infinity.*

For a slice that leaves P the region E of Theorem 1 can lie outside P. Then (2.5) follows for Ω only if E meets P. A sufficient condition: (2.5) holds for all regions of U that do not meet P. By the last claim of Theorem 1, E is then not one of them.

> **Corollary 2 (persistence) [PROVED].** *Let h_j → h in C⁰ and k_j → k in L¹ on a neighborhood of Ω, with smooth h_j, k_j. If ∫_Ωλ > Area(∂Ω) in the limit, each late (h_j,k_j) has an outer trapped region near Ω.*

*Proof.* λ is a Lipschitz function of k, and depends continuously on h. Area(∂Ω) is continuous under C⁰ convergence. Apply Theorem 1 to each j. ∎
- [Mar] Theorem 1 needs weak H²×H¹, GAS_LIMIT Theorem 1 needs bounded first derivatives. Here neither is needed, but the limit must satisfy the integral inequality and not only contain a trapped surface. With only weak convergence of k the statement fails in general: λ is concave, so ∫λ can be smaller before the limit.
- The quality number of Definition 1 in [T4] is not controlled. So Corollary 2 serves version A (weak censorship) and not Definition 2.

> **Corollary 3 (Kasner, every dimension) [PROVED].** *In a Kasner metric of dimension D with largest exponent p_max < 1, each ball of radius R > (D−1)t/(1−p_max) in a slice t = const is, up to an arbitrarily small enlargement, a set that contains an outer trapped region.* (λ = (1−p_max)/t; Vol/Area = R/(D−1); the proof of Theorem 1 holds up to the dimension limit of the regularity theorem, slices of dimension ≤ 7. In higher dimensions spheres of radius R > (D−2)t/(1−p_max) are trapped directly.)

- D = 4: R > 3Δt, Δ = 1+u+u², against R > 2Δt in [Mar]. The loss is the factor 3/2. For (−1,2,2)/3: 9t against 6t.

> **Corollary 4 [PROVED].** *Let a slice Σ have λ ≥ c > 0 outside a compact set and contain compact sets Ω_i with ∫_{Ω_i}λ → ∞ and Area(∂Ω_i)/Vol(Ω_i) → 0. Then it contains an outer trapped region.* So a slice of a visible end that contracts in all planes at a fixed rate must have exponential volume growth, as the hyperboloid does.

### 2.4 Many scales
> **Theorem 2 [PROVED, given (J)].** *Let U be a compact slice, smooth data with μ ≥ |J|, H_{∂U} > |tr_{∂U}k|, and no closed embedded surface with H = tr k or H = −tr k. Let 𝒜 ⊂ U be diffeomorphic to S²×(0,T), with a smooth proper function ρ = r₁e^τ, |∇ρ|_h ≤ 1, and let ∫_Sρ^{−2}dA ≥ α for each connected closed surface S that separates the ends of 𝒜. Let f be the solution of Jang's equation with f = 0 on ∂U, A its second fundamental form, and h̄ = h+df². Let c(τ) be continuous with*
>  c(τ) ≤ ρ²[2(μ−|J|)+|A−k|²_{h̄}] on {ρ = r₁e^τ}, q := ⅓(c−8π/α) > 0.
> *Then −∂_τ²+¼−q ≥ 0 on (0,T) with Dirichlet conditions. For constant c:*
>  (2.6) **c ≤ 8π/α + 3/4 + 3π²/T².**

(J) *Existence* [CITED]: "Then there exists a regular solution to the Dirichlet problem for the Jang equation" if there is no apparent horizon (Hirsch–Kazaras–Khuri–Zhang 2301.08270, Section 6, after Schoen–Yau 1983 and Yau 2001). The same section gives R̄ = 2(μ−J(v))+|A−k|²+2|X|²−2div X and
 (2.7) ∫(|∇̄φ|²+½R̄φ²) ≥ ∫(μ−|J|+½|A−k|²)φ².

*Proof.*
1. Let ½P be the density on the right of (2.7). Let u > 0 be the first Dirichlet eigenfunction of −Δ̄+½R̄−½P on U. The eigenvalue is ≥ 0, so Δ̄u ≤ ½(R̄−P)u.
2. Suppose that the operator has a negative direction. Then for a small δ > 0 there is a compact subinterval with a positive solution z of z″+((1−δ)q−¼)z = 0 that vanishes at its ends. Put y = e^{τ/2}z, β = (3/2)y′/y. Then β′−β = −(⅔β²+D), D = (3/2)(1−δ)q > 0, and β → ±∞ at the ends [SYMBOLIC].
3. Put H₀ = β/ρ. Since |∇̄ρ| ≤ |∇ρ| ≤ 1, |∇̄H₀| ≤ (⅔β²+D)ρ^{−2}.
4. Minimize the weighted functional ∫_{∂*E}u−∫(χ_E−χ_{E₀})H₀u (existence and regularity: the same paper, its Section 4 and appendix, after Chodosh–Li and Zhu). The boundary satisfies H+u_ν/u = H₀. One component S separates the ends.
5. Second variation on S with test function u^{−1/2}, Ric(ν,ν)+|A_S|² ≥ ½(R̄−R_S)+¾H², and H = H₀−w, w = u_ν/u, give
  0 ≤ ∫_S[½R_S−½P−(¾H²+Hw+w²)−∂_νH₀], ¾H²+Hw+w² ≥ ⅔H₀² [SYMBOLIC].
  So ∫_S(½P+⅔H₀²−|∇̄H₀|) ≤ 4π.
6. The integrand is ≥ (½c−D)ρ^{−2} = (4π/α+(3/2)δq)ρ^{−2}, and q has a positive minimum on the subinterval. Areas in h̄ are at least the areas in h, so ∫_Sρ^{−2}dĀ ≥ α. The left side is > 4π. Contradiction. (2.6) is the case of constant q: q ≤ ¼+π²/T². ∎

- **Meaning.** The operator −∂²+¼−q in log scale is the one of [Unc] Theorem 1 for one ray (𝒟 = s^{1/2}f, f″ = (¼−q)f). So the criterion for a ray has a counterpart for closed surfaces. Its consequences transfer: "spread over T units of log scale" changes the threshold from order 1 to ¼+π²/T², and **not lower**.
- *Numbers.* Areas as in flat space (α = 4π): c ≤ 11/4+3π²/T². Example without trapping: cones dr²/(1−m₀)+r²dω² reach c = 2 as m₀ → 1. So 11/4 is not known to be sharp, and the sharp number is at least 2.
- *Control:* flat slices of a collapsing homogeneous universe (k = ηh, 2μ = 6η²): the bound is violated from ηr = 2.669 on; the first trapped sphere is at ηr = 1. Consistent.
- **Limits.** (i) In vacuum c depends on |A−k|, and f is not known before Jang's equation is solved. For isotropic k (hyperboloids) one can have A = k. So |A−k| measures the part of k that no graph can remove. For nonflat data with bounds, a compactness argument gives a positive lower bound of its mean on each scale [OUTLINE], but this number is small and stays below 11/4. (ii) The conclusion "apparent horizon" contains the type H = −tr k. It cannot occur if tr_Πk ≥ 0 for each plane and the slice has a foliation by surfaces with H > 0.

### 2.5 The limit condition on N in vacuum
Let L be fixed by g(L,∂_λ) = −2, λ affine on N, 𝒟 = J^{1/2}. In vacuum 𝒟χ̂ satisfies along a generator a linear transport equation with a source 𝒮 without χ̂ and no other zeroth-order term (projected parallel transport). By [Nos] (3.2), |𝒟′| = β₀e^B. So the scale-invariant shear σ := 𝒟|𝒟′|χ̂ is
 (2.8) σ(t) = β₀e^{B(t)}·(parallel transport of)[X₀−I(t)], X₀ = 𝒟χ̂ at t = 0, I = −∫𝒮.
> **Proposition 4 [PROVED].** *If B(t_j,ω) → ∞ and σ(t_j,ω) is bounded, then I(t_j,ω) → X₀(ω).*

- This is the exact analog of Theorem 2.1 of [Chr]: a tensor equation for each generator. If exterior shear may jump at N, it is destroyed by an open dense set of jumps, an infinite-dimensional family. The next step, "large σ gives a trapped surface", needs existence in the collar ((Q_ℓ) of [Nos], OPEN in general).
- As in 1.3, **it is automatic for metrics that are C² across N.** χ̂ on N is then fixed by the interior, and N moves with the datum. So the condition is no equation on smooth data.
- Exterior perturbations that vanish to order n at N need a blueshift rate that beats n. In vacuum the rate relative to area is at most 3−2√2 at nonrotating fixed generators, and the corrected rate is at most 1 at attracting ones ([Rate], one step in outline). So no vertex is known at which a smooth exterior perturbation changes the limit quantity. The border case, corrected rate = 1, is the only possible exception.

### 2.6 Table of ingredients

| ingredient in the round model | vacuum analog | status |
|---|---|---|
| transport law and limit equation | (2.8), Proposition 4 | PROVED |
| one annulus with logarithm, no upper bound | none on null cones | OPEN |
| – | Theorem 1: slice, integral, constant 1 | PROVED |
| – | Theorem 2: slice, all scales, constant 11/4 | PROVED given (J) |
| perturbation with fixed N | shear outside N | rough only |
| smooth perturbation | growing modes with N > m ([Exit]) | open for general limit sets |

---

## 3. Conditional theorem

Let 𝒱 be the set of nonflat homothetic vacuum vertices g₀ with regular center and metric smooth across the past cone, for which **(2.5) holds on every acausal slice in the past of O.** Let N(g₀) = number of growing smooth modes modulo gauge, m(g₀) = number of Killing fields that move O outward ([Exit]).
> **(A) [ASSUMED].** *Every g₀ ∈ 𝒱 satisfies (H1), (H2), (H3) of [Exit], and N(g₀) > m(g₀).*

> **Theorem 3 [CONDITIONAL on (A); inputs: Exit Theorem 1, Corollary 1].** *The data in 𝒟 that have an unenclosed end (version A) with towers of every order σ, whose limit sets consist of towers of one homothetic vertex, form a meagre set.*

*Proof.* The end is unenclosed, so (2.5) holds on its slices. (2.5) is closed under the convergence of towers: if a limit slice violates it, Corollary 2 gives an outer trapped region in late slices, inside P since Ω is compact in the open set P. So g₀ ∈ 𝒱. Fix an integer σ and consider the g₀ whose order k₁(g₀) of [Exit] is ≤ σ. By [Exit] Theorem 1 there is an open V(g₀) in the space of towers that contains the towers of g₀. The space of towers is compact and metrizable for each parameter 𝐩, so countably many smaller sets V′ (closure in V(g₀)) cover the towers of all g₀ ∈ 𝒱 for this 𝐩. By [Exit] Corollary 1 each gives a meagre set. There are countably many 𝐩 and σ. ∎

**What it does not contain.** Limit sets that are not one vertex; ends without towers ((C_σ)); null infinity (M1′). For the full chain one still needs M1′, (C_σ), M4′. Theorem 3 is M4′ for one type of limit set. By ledger 1.3 a list of types is not a proof.

**Form of M4′.** One may add the hypothesis "(2.5) holds on every slice of the tower inside P" to M4′. This does not weaken M4′ logically, since every unenclosed end satisfies it. It gives an explicit property that a proof can use.

---

## 4. Progress on (A)

1. *Members of 𝒱.* On slices inside P the known vertices are not excluded, since their trapped spheres lie outside the past cone (ledger 3.2). With slices beyond P: each Kasner vertex violates (2.5) with an explicit radius (Corollary 3); by homogeneity a trapped region can be placed so that it contains the axis x = 0. For g_ε and F(ε,c) I did not search for a slice.
2. *Mode count.* [Exit]: N ≥ 4 > 3 = m for Kasner with u > 1; N = m = 3 for (−1,2,2)/3. So **(A) without the hidden condition is false at (−1,2,2)/3.** The definition of 𝒱 should therefore use slices beyond P, with the addition of 2.3. Theorem 3 holds with this smaller 𝒱 too, if the towers include slices of that size. This is a condition on the tower (width in units of the scale), as in [Mar] hypothesis (E).
3. *No general source of a growing mode was found.* I tried to use (2.5) with the balance law. On an invariant slice div β = 3−|t|nH ([ST] (2.1)), and by duality (2.5) is equivalent to the existence of a field Y, |Y| ≤ 1, with div Y ≥ λ in the weak sense. The two fields are not related: β is fixed by the homothety, Y is not unique, and on maximal slices λ ≤ 0. **First failing line:** *no inequality is known that turns "strain ≥ 1 and (2.5) on all slices" into a statement on the spectrum of the linearized operator.*
4. *Size of the gap after this file* (different functionals, compare in order of size only): strain ≥ 1 is necessary; |A−k|²ρ² = 11/4 on all scales is sufficient for an apparent horizon if areas are as in flat space; (2.5) has the sharp constant 1 for contraction in all planes. Earlier the general sufficient condition was An–Luk with a constant that is not explicit and a flat past cone.

---

## 5. What a successful proof must look like

| control | what this file says about it | forced feature |
|---|---|---|
| scalar solutions, 0 < k² < 1/3 | (2.1) gives A = 1/(1+k²) > 0 on every scale. They satisfy (2.5) and (2.6), since they are untrapped | no proof by accumulation, and no proof from a threshold on size |
| stable naked vertex of the sigma model | Theorems 1, 2 hold there (the energy condition holds) and only say that (2.5), (2.6) are satisfied. Proposition 3 gets a matter term. **Theorem 3 fails at (A):** N = m = 0 | (A) must use the vacuum equations. The trapping criteria do not separate the two theories |
| Rodnianski–Shlapentokh-Rothman | untrapped, so (2.5) holds. Proposition 4 applies formally (rate ~ε²), and rough jumps violate it. (A) does not concern them: the metric is not C² across N | smoothness must enter in (A), not in the trapping step |
| Kasner (−1,2,2)/3 | N = m, no exit by Theorem 1 of [Exit]; hidden by Corollary 3 | hidden vertices must be removed by trapping, not by growth |
| Kasner, D = 50 | no growing mode, hidden: Corollary 3 | a proof of growth must assume "not hidden" |
| flat space | equality in (2.5) in the limit of large balls | the volume criterion has no margin near flat space |
| threshold solutions (expected) | permitted: naked, N = 1 > m = 0 | "all vertices are hidden" must not be the target |

**Necessary features.**
1. The gain must come from one scale, not from a sum over scales.
2. The perturbation must be interior and follow a growing mode. The limit equation on N does not help for smooth data.
3. "Not hidden" must be used in the proof of growth. (2.5) and (2.6) are the first explicit forms of "not hidden" that hold on whole slices.
4. Vacuum must be used in the linear operator, not only in the trapping step.

**One line:** does not close; none of M1′, (C_σ), M4′ is removed or weakened; M4′ gets one explicit additional property of the end, (2.5).

---

## 6. Three places where an error is most likely

| place | check | result |
|---|---|---|
| Theorem 1: signs, and the absence of a boundary condition | flat hyperboloid must never violate (2.5); Kasner must violate it only where spheres are trapped | min(Area−2Vol) > 0, ratio → 1 from below; 9t > 6t, and the same order for u = 1.41, 1.62, 3. The truncation argument is by hand |
| Theorem 2: constant ⅔ and the passage to −∂²+¼−q | symbolic minimization; symbolic Riccati identity; cones and the homogeneous universe | 2H₀²/3; residual 0; 2 < 11/4; 2.669 > 1. The second variation formula is standard and was written by hand |
| Proposition 3: no hidden use of homothety, and the sign of q | Schwarzschild with an arbitrary tube, `checks.py` part 5. The surface-gravity term is ½f′ times dv/dτ (by hand: L₀ = 2∂_v+f∂_r has ∇_{L₀}L₀ = f′L₀); two other factors were run as negative controls | residual 0 for the correct factor, not 0 for the two others. Torsion and shear terms are tested only through [Ext] |

Weak points besides these: Theorem 3 uses [Exit], which has no review; the source term statement in 2.5 is quoted from the standard structure equations and was not recomputed; (J) was read in a secondary source.

## 7. Prior work
Searched 31 December 2026: five web searches; TeX read in part of 2301.08270, 1006.4601, 2605.16235, 2508.07655, 2605.19143, 1912.01581; abstract summaries of 2612.33501, 2605.19143, 2605.16235. Zenodo skipped.
- 1006.4601 (Andersson–Eichmair–Metzger), Section on condensation of matter: the method "no horizon ⇒ Jang solvable ⇒ contradiction". Theorem 2 uses this method with a scale-invariant weight.
- 2511.09508, 2609.02311 (Mondal–Yau; Dey–Mondal–Yau): apparent horizons in vacuum through Yau's boundary criterion. Different hypothesis (mean curvature of the boundary).
- Theorem 1: one search on this formulation, no hit. **No claim of novelty for any statement here.**
