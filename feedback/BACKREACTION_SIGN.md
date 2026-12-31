# The sign of the back-reaction: referee report on AMPLITUDE_BRANCH.md, and what the sign can and cannot prove (2026-12-31)

One referee and author (AI), one session. The new statements have no second reader. Scripts and logs: `backreaction_sign/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of AMPLITUDE_BRANCH 1 and RADIATED 1.
Levels: **PROVED** (argument here, not refereed, from named inputs); **NUMERICAL** (double precision, no enclosure); **OUTLINE**; **CITED**; **OPEN**; **REFUTED**.
[AB] = AMPLITUDE_BRANCH, [RAD] = RADIATED, [BR] = BRIDGE, [NM] = NO_MODE, [2+2] = TWO_PLUS_TWO, [IF] = INDEX_FORMULA.

**Link to WCC/SCC.** Weak and strong censorship for generic smooth data both need that every collapse whose tip is not enclosed by trapped surfaces has a smooth growing mode. In the round model the back-reaction is a negative form with respect to a symplectic law. This file asks if that sign forces the mode. It does so for time-independent operators, with an exact count. It does not for pulsating ones: explicit two-dimensional systems have the same law, sign, and symmetry, and no growing mode. No case of either conjecture is proved.

## 0. Results

**One line: the two structural claims of [AB] hold. Without time dependence they give an exact count of the modes with rate above 1. With periodic coefficients they do not imply a growing mode, so the theorem is not proved.**

| no. | statement | level |
|---|---|---|
| 0.1 | [AB] Theorem 1 holds for every ε. A one-line formula (1.1) proves the ω-law in full; in [RAD] the law was an outline | PROVED (1.1) |
| 0.2 | The sign has a simple origin: 1−2m/r at C is a partition function ∫e^{−K}dx, and −Var is the variance term in the second variation of −log of it | PROVED (1.2) |
| 0.3 | Two corrections of wording. The form lives on the *outgoing* cones inside the past set, cut at C, not on the past cone. 𝓑 is symmetric with respect to ω only up to a trace term at C, and in no inner product | PROVED (1.3) |
| 0.4 | The branch of φ for solution 1 is confirmed with a second discretization: 2.6740 at ε = 1 on two x-grids and two time steps. Solution 2 also: 2.8774, real on 201 values of ε | NUMERICAL (1.4) |
| 0.5 | **Pairing.** On L^p, p > 1, every rate below ρ_p is an eigenvalue of infinite multiplicity. Modes with rate λ > 1 pair with perturbations of rate 2−λ that have *no flux through C*. The pairing never relates two isolated modes of the flow itself | first PROVED, second PROVED in one direction and OUTLINE in the other (2.1) |
| 0.6 | **Theorem 1.** If one nonzero ψ ∈ L^p, p > 1, has δφ_C ≡ 0 at all later times, a smooth physical mode with rate ≥ 1 exists | PROVED (2.2) |
| 0.7 | **Theorem 2.** For operators without time dependence, B > x: #(Re λ > 1) ≤ n₋(F_ε) ≤ #(Re λ ≥ 1), and n₋(F_ε) does not decrease in ε. A one-cone criterion follows | PROVED (2.3); NUMERICAL agreement in all 60 cases |
| 0.8 | **Theorem 3.** The abstract structure does not imply a growing mode: same ω-law for each ε, b ≤ 0, F₀ > 0, h alternating and neutral at ε = 0, h′ neutral at ε = 1, **and no growing mode at ε = 1** | exact construction; multipliers NUMERICAL (2.4) |
| 0.9 | "The number of multipliers with rate above 1 increases with ε": **REFUTED** for this abstract class; in the field computations it holds except at one step in solution 4 | NUMERICAL (2.4, 2.5) |
| 0.10 | Vacuum: per generator the same variance formula holds, with a weight 𝓚 from the cross-focusing equation. **𝓚 changes sign on Kasner (−1,2,2)/3** (exact: 𝓚 = 8u³−6u², u = t^{1/3}). So the form is not negative there in this foliation | PROVED, SYMBOLIC and NUMERICAL (3) |

**Plain meaning.** We checked the claim "gravity always lowers a certain energy". It is correct. If the background does not pulsate, this energy counts the fast-growing disturbances exactly. If the background pulsates, the pulsation can take the energy back. We built small explicit systems that share all these properties and have no growing disturbance.
**Implication:** a proof must use more of the field equations than this sign and this law. **Verdict: good for the structure and for non-pulsating solutions, bad for the proposed proof, neutral for the conjecture.**

---

# PART 1. Referee

## 1.1 The symplectic law
Write f = ∫₀^xψ = xψ̄, y = f(1), τ = ψ−ψ̄. Then ω(ψ₁,ψ₂) = ∫₀¹(f₁ψ₂−f₂ψ₁)dx. ω is antisymmetric, bounded on L^p for each p ≥ 1, and nondegenerate: ω(ψ₁,·) = 0 gives 2f₁ ≡ y₁, and f₁(0) = 0.
> **(1.1)** ω(L_εψ₁,ψ₂) − y₂·y[L_εψ₁] = 2∫₀¹(B−x)τ₁τ₂dx − 2∫₀¹x²ψ̄₂∂_xψ̄₁dx + ε b(ψ₁,ψ₂), b = −Cov_G(Γ₁,Γ₂).

*Proof.* For each χ, ω(χ,ψ₂)−y₂y[χ] = −2∫f₂χdx. For ε = 0, L₀ψ = ((B−x)τ)_x+Bτ/x, since B_x = (G−B)/x. Integrate by parts; the boundary terms vanish because B(1) = 1 and f₂(0) = 0. The result is 2∫ψ₂(B−x)τ₁−2∫ψ̄₂Bτ₁ = 2∫(B−x)τ₁τ₂−2∫xψ̄₂τ₁, and τ₁ = x∂_xψ̄₁. The ε-term is [AB] (1.1), whose steps 1 to 4 I checked line by line. ∎
- **The law.** Antisymmetrize (1.1). The first and third terms cancel, and the second gives 2ω. So for every real ε
 (1.2) **ω(L_εψ₁,ψ₂)+ω(ψ₁,L_εψ₂) = 2ω(ψ₁,ψ₂)−(y₁y₂′−y₂y₁′).**
 The constant is c = 2, the symmetric rate is 1. This closes the outline of [RAD] Proposition 2 (ii); no corner term is left.
- **The energy.** On the diagonal (1.1) gives F_ε(ψ) = ω(L_εψ,ψ)−yy′+y² = 2∫(B−x)τ²+2∫xψ̄²−εVar_G(Γ), as in [AB] (5.1).

## 1.2 Origin of the sign
With K(x) = ∫_x^1θ²ds/s, 1−μ_C = ∫₀¹e^{−K}dx (REVIEW_RETURN_MAP (2.1)). Replace h by h+sψ. Then ∂_sK = Γ(1)−Γ(x) and ∂_s²K = 2∫_x^1τ²ds/s, so
 (1.3) **∂_s²[−log(1−μ_C)] = 2∫₀¹Bτ²dx − Var_G(Γ[ψ]).**
The first term is the energy of the wave in the fixed geometry. The second is the change of the geometry. It is negative because log∫e^{−K} is convex. So b is symmetric because it is part of a Hessian. This is a second derivation of the sign.

## 1.3 Exact form of the two claims

| question | answer |
|---|---|
| On which cone? | the outgoing cone {u = const} from the center to C, 0 ≤ x ≤ 1. The past cone C of O enters only through the trace y. *On C itself the symplectic flux y₁y₂′−y₂y₁′ contains no back-reaction* |
| Symmetric in which sense? | b(ψ₁,ψ₂) = ω(𝓑ψ₁,ψ₂)−y₂y[𝓑ψ₁] is a symmetric bilinear form. For y₁ = y₂ = 0 it is the usual statement that 𝓑 is Hamiltonian for ω. 𝓑 is not symmetric in an inner product known to me |
| Sign relative to what? | ω ↦ −ω reverses it. The invariant statement: b has the sign opposite to F₀, which is ≥ 0 where B ≥ x |
| Kernel of b | Var_G(Γ) = 0 ⇔ Γ constant ⇔ θτ = 0 almost everywhere ⇔ τ = 0 on {θ ≠ 0}. If the zeros of θ(t,·) have measure zero, the kernel is the constants |
| Theorem 2 (ii) of [AB], case y = 0 | **holds.** F(v,ψ) = (1−λ)ω(v,ψ) follows from (1.1) with y_ψ = y′_ψ = 0 |
| Proposition 2 of [AB] (parity count) | **holds**, with the stated assumption that −1 is simple at ε = 1 |
| Formula (1.3) of [AB] for the slope | **holds** for rates > κ. At rate 0 it is a finite part, as stated there |

## 1.4 Second discretization [NUMERICAL] (`dg.py`)
Discontinuous Legendre elements with upwind flux, own integral operators, commutator-free exponential steps. Only the stored background h(t,x) is shared.

| run | unknowns; steps | rate of the branch at ε = 0, 0.25, 0.5, 0.75, 1 | [AB] |
|---|---|---|---|
| solution 1 | 80; 200 | 0.0000, 1.2350, 1.9049, 2.3640, 2.6740 | 2.6740; 1.235, 1.905, 2.364 in PUMP 2.5 |
| solution 1 | 144; 200 | the same to 4 digits | |
| solution 1 | 80; 400 | the same to 4 digits | |
| solution 2 | 168; 200; 201 values of ε | 0.0000, 1.415, 2.259, 2.730, 2.8774; no complex value | 2.8772 |
| K = 1/3, closed-form background | 240 | 0.66666 at ε = 1 | 0.6667 |

- *Resolution warning.* With 21 values of ε and no step control my continuation for solution 2 jumps at ε ≈ 0.2 and ends at 1.113. With 201 values it does not. The identification needs the fine step, as [AB] 8 says.
- Defect of b = −Cov and of (1.2) at ε = 1: 5e−9 to 1e−6, at size 0.007 to 0.04.

---

# PART 2. Use of the sign

## 2.1 The pairing with flux
**Eigenvectors.** Let ψ_i = e^{λ_it}p_i(t) with traces Y_i. The mean of (1.2) over a period is
 (2.1) **(2−λ₁−λ₂)⟨ω(p₁,p₂)⟩ = (λ₂−λ₁)⟨Y₁Y₂⟩+2⟨Y₁Y₂′⟩.**
The right side is the defect. For ψ₂ = ψ̄₁ (complex conjugate) and frequencies ν_n of ψ₁ it is a sum of −2iν_n|Y_n|². The ν_n have both signs. **So the boundary correction has no definite sign for periodic coefficients.** For constant coefficients there is one frequency, and it has a sign.

> **Proposition 1 [PROVED; inputs [RAD] Theorem 1, [RAD] 3.1 (SR = 1), [NM] Proposition 1].** *On L^p(0,1), 1 < p < ∞, each z with 0 < |z| < e^{ρ_pP} is an eigenvalue of S of infinite multiplicity.*

*Proof.* S−z = S(1−zR). R has essential radius ≤ e^{−ρ_pP}, so 1−zR is Fredholm, with range of finite codimension. ker S is infinite-dimensional: it contains the perturbations that vanish within one period. So ker(S−z) = {ψ : (1−zR)ψ ∈ ker S} is infinite-dimensional. ∎

| rate λ of a smooth mode | partner, rate 2−λ | where the partner lives |
|---|---|---|
| λ > 2−ρ_p | ω(·,ψ\*), y\* ≡ 0 | ψ\* ∈ L^p, inside the essential disk of S; isolated only for the flow R without flux |
| 1 < λ ≤ 2−ρ_p | the same | f\* is a function that vanishes at C in the mean ([BR] Proposition B); ψ\* is in L^{p₁} for p₁ closer to 1 |
| ρ_p < λ < 1, shift 1−κ included | rate 2−λ > 1 | f\* ~ (1−x)^{(λ−1)/(1−κ)} is unbounded; ψ\* is a distribution. **It is not an eigenvector of S.** For the shift this is 1+κ |
| essential part | rates ≥ 2−ρ_p | dual objects only |

- **So the proposed argument "each mode below 1 has an isolated partner above 1" fails.** Its first false line is "the partner lies in the space". The partner is a zero-trace solution, or a distribution at C. Controls: at K = 1/3 the shift has rate 2/3, and 4/3 is not an eigenvalue. In solution 1: 0.614 and no 1.386.
- *Check* for the leading mode of solution 1: the left eigenvector has a density that vanishes at C (1.3e−4 and 2.5e−5 of its maximum on the two grids). It satisfies the flow equation for f\* up to 2e−3 with 400 steps, and up to 8e−3 and 3e−2 with 200. The size of this defect comes from numerical differentiation of the density.

## 2.2 What remains true: zero flux forces a rate ≥ 1
> **Theorem 1 [PROVED; input [RAD] Theorem 1].** *Let Z be smooth, echoing or self-similar, regular center, untrapped up to C. Suppose that a nonzero ψ₀ ∈ L^p(0,1), p > 1, has y(t) = δφ_C(t) = 0 for all t ≥ t₀. Then a smooth physical mode with rate ≥ 1 exists. If in addition ψ₀ is an eigenvector with rate μ < 1, then 2−μ is the rate of a mode.*

*Proof.* By (1.2) with y₀ ≡ 0, ω(Sⁿψ₀,Sⁿv) = e^{2nP}ω(ψ₀,v) for every v ∈ L^p. Choose v with ω(ψ₀,v) ≠ 0. ω is bounded on L^p, so ‖Sⁿψ₀‖‖Sⁿv‖ ≥ ce^{2nP}. If all multipliers have rate < 1, then both norms are O(e^{(1−δ)nP}), since ρ_p < 1. Contradiction. The mode is smooth by [RAD] Theorem 1, and physical since 1 > 1−κ. For the last statement ω(ψ₀,·) is a left eigenvector with rate 2−μ > 1 > ρ_p, so 2−μ is an isolated eigenvalue. ∎
- **Converse [OUTLINE].** A mode with λ > 1 gives ψ\* with y\* ≡ 0 and ψ\* ∈ L^p for p close to 1. Missing detail: L^p regularity of ψ\* at C from the averaged bound of [BR] Proposition B.
- So "a mode above rate 1 exists" means "some interior perturbation in L^p is never seen in δφ on C". For K = 1/3 the map ψ ↦ y is injective. This is an equivalent form, not a weaker statement. It is close to [RAD] (4.2).

## 2.3 Time-independent operators: an exact count
> **Theorem 2 [PROVED; input: the essential rate on L² is (1+κ)/2 < 1].** *Let B, G, θ in L_ε be independent of t, smooth, with B > x on [0,1) and simple contact at x = 1. Let n₋(ε) be the maximal dimension of a subspace on which F_ε < 0. Then n₋(ε) is finite and*
> (2.2) **#{Re λ > 1} ≤ n₋(ε) ≤ #{Re λ ≥ 1}** *(algebraic multiplicity),*
> *and n₋(ε) does not decrease in ε ≥ 0. ker F_ε = ker(L_ε−1). At ε = 1 nonreal modes with Re λ = 1 do not exist. So both sides agree if 1 is not an eigenvalue.*

*Proof.*
1. *Finite index.* F₀ controls ∫(1−x)τ²+∫xψ̄². Var_G(Γ) is compact relative to F₀, since Γ integrates 2θτ/x and G is bounded.
2. *Decay.* (e^{−2t}F)′ = −2e^{−2t}(y′−y)², from (1.1) applied to the pair (ψ′,ψ).
3. *Kernel.* The bilinear form is F(v,ψ) = ω((L−1)ψ,v)−y_v·y[(L−1)ψ] = −2∫f_v(L−1)ψ dx. It vanishes for all v if and only if (L−1)ψ = 0.
4. *Upper bound.* Let W be the span of the generalized modes with Re λ > 1. For ψ ∈ W, e^{−2t}F → 0 as t → −∞, so F(ψ) = −2∫_{−∞}^0e^{−2t}(y′−y)²dt ≤ 0. Equality means y′ = y, so e^{−t}y is constant. Its limit at −∞ is 0, so y ≡ 0. Let W₀ be the space of such ψ. By polarization W₀ is F-orthogonal to W. W₀ does not meet ker F. So a linear map T from W₀ to the full space exists with F(Tψ,ψ) < 0 for ψ ≠ 0. For small δ > 0, F is negative on {w+ψ+δTψ : w in a complement of W₀ in W, ψ ∈ W₀}. So dim W ≤ n₋.
5. *Lower bound.* Let N be negative for F, dim N > #{Re λ ≥ 1}. Some 0 ≠ ψ ∈ N has no component on these modes. Then e^{−t}ψ(t) → 0, but e^{−2t}F(ψ(t)) ≤ F(ψ) < 0. Contradiction.
6. *Monotone:* F_ε = F₀−εVar. *Rate 1+iσ, σ ≠ 0:* step 2 gives |y|² = 0, and [BR] Lemma V then requires the rate 1+κ. ∎
- **One-cone criterion.** Let M = max_ψVar_G(Γ[ψ])/F₀(ψ). At ε = 1, a rate above 1 implies M > 1, and M > 1 implies a rate ≥ 1. The threshold is ε_c = 1/M.
- *Prior statements.* For smooth self-similar solutions the count of rates above 1 is [IF] Theorem 3, obtained by a Sturm argument, and the existence of a mode with 1 < λ < 2 for each K ≠ 0, 1/3 is AMPLITUDE_CONE 1.6. New here: every ε, no Sturm structure, both inequalities, monotonicity.

**Numerical comparison** (`static.py`): number of rates above 1 = n₋(F_ε) in all 60 cases.

| operator | ε_c | number of rates above 1 |
|---|---|---|
| K = 1/3 | 2.1690 ([AB] 2.169) | 0 for ε ≤ 2.1, 1 at 2.2 and 3. **The control escapes: 1 < ε_c** |
| K = 0.576 | 0.8652 | 1 at ε = 1, 2 at ε = 3 |
| solution 1, averaged | 0.547 | 1 at ε = 1 |
| solution 2, averaged | 0.365 | 2 at ε = 1 |
| solution 3, averaged | 0.326 | 4 at ε = 1 |

The largest *rate* is not monotone in ε (averaged solution 2: 1.971, 1.780, 1.918 at ε = 0.7, 0.8, 0.9). The *count* is.

**Cited theorems, compared with the use.**
- Lin–Zeng, [arXiv:1703.04016](https://arxiv.org/abs/1703.04016), Theorem 2.3 (iii), text read: *"The indices satisfy k_r + 2k_c + 2k_i^{≤0} + k_0^{≤0} = n⁻(L)"*, for u_t = JLu with J anti-self-dual and n⁻(L) < ∞. *Not applicable directly:* flux through C, so the flow is not Hamiltonian.
- Cheng–Lin–Wang, [arXiv:2609.10098](https://arxiv.org/abs/2609.10098) (preprint), Theorem 2.2, text read: for J u_tt+Du_t+Gu_t+Ku = 0, *"N₊(𝒜) = n⁻(k)"*. *Not applicable:* it needs the coercive damping d[u,u] ≥ d₀‖u‖². The damping here is (y′−y)², of rank one. In step 4 the space W₀ and the tilt replace coercivity.
- Kollár–Miller, [arXiv:1209.3185](https://arxiv.org/abs/1209.3185), Section 1.3, text read: *"for bifurcation to occur, it is necessary that the colliding points have opposite Krein signatures."* This is for JL without flux. Here an eigenvector on the circle of rate 1 has the signature iω(ψ,ψ̄), and flux through C moves it off the circle without a collision.

## 2.4 Periodic coefficients: the structure is not sufficient
**The exact place.** Put u = e^{−t}ψ on loops u(t+H) = e^{iα}u(t). Then
 (2.3) 𝒬_ε(u,v) := −2∫∫f_v·(u′−(L_ε−1)u)dx dt = {∫ω(u′,v)−F_{ε,t}(u,v)dt} − ∫y_vy_u′dt.
The brace is symmetric and increases with ε, by the sign of b. The last term is antisymmetric. A multiplier of rate 1 is a kernel vector of 𝒬_ε. For constant coefficients one frequency remains, and the kernel condition splits into both parts. For periodic coefficients the frequencies mix. The brace also has infinitely many directions of both signs. So neither a minimum–maximum principle nor a spectral flow counts the kernel. Theorem 3 shows that this is not only a defect of the method.

> **Theorem 3 [construction PROVED; multipliers NUMERICAL].** *There are 2×2 periodic families L_ε(t) = L₀(t)+ε𝓑(t), a trace y, and an alternating smooth curve h(t+H) = −h(t) with:*
> *(i) the law (1.2) for each ε; (ii) b(ψ,ψ) = −(ℓ_t·ψ)² ≤ 0; (iii) F₀ > 0 for each t; (iv) L₀h = h′ (h is neutral at ε = 0, multiplier −1, zero drift); (v) L₁h′ = h″ (time translation is neutral at ε = 1); (vi) at ε = 1 no multiplier has modulus above 1.*

*Construction* (`toy.py`, `toy2.py`, `toy3.py`). Let ω(u,v) = u₁v₂−u₂v₁ and y(ψ) = Y·ψ. A symmetric form F and y determine L by F(v,ψ) = ω((L−1)ψ,v)−y_vy[(L−1)ψ]. The matrix to invert has determinant 1. Then (1.2) holds by the symmetry of F. (iv) prescribes F₀(·,h). The value g(t) = F₀(h′,h′) is free. If (iv) holds, then (v) is equivalent to b(h′,·) = (∂_tF₀)(h,·) =: ℓ. So take b = ℓ⊗ℓ/b(h′,h′). It is ≤ 0 if b(h′,h′) = ∂_tF₀(h,h′) < 0. A direct computation gives b(h′,h′) = ω(h″−h′,h′)−y′(y″−y′)−g(t), so (ii) holds for g large enough. (iii) and (vi) are then tested. ∎

*Examples.* H = π, h = (cos t+a₃cos 3t, a₁sin t+b₃sin 3t), y = Y(cosϑ, sinϑ)·ψ, g = g₀+g₁cos(2t+p):

| (a₁, a₃, b₃; Y, ϑ; g₀, g₁, p) | max b(h′,h′); min F₀ | rate of the branch of h at ε = 0.25, 0.5, 0.75, 0.9 | rates at ε = 1 |
|---|---|---|---|
| (−1.0493, −0.0245, −0.0052; 1.6021, 2.4192; 4.8934, −1.6151, 5.2347) | −0.80; 0.49 | 0.052, 0.116, 0.171, 0.152 | **0, −0.542** |
| (−0.5879, −0.0038, 0.0360; 2.3509, 1.5149; 5.7507, −2.1029, 3.2448) | −1.23; 0.21 | 0.109, 0.325, 0.734, **1.029** | **0, −0.303** |
| (−0.8086, −0.0272, −0.0449; 1.3452, 2.8839; 4.2758, 2.5914, 2.0270) | −1.07; 0.50 | **−0.015, −0.060**, −0.129, about −0.12 to −0.49 | **0, −0.368** |

Structure defects ≤ 7e−7. In a random search with all sign conditions and F₀ > 0, 152 of 704 systems have no growing mode at ε = 1.
- *Second example:* the branch of h rises above rate 1 and returns. **So "the count above rate 1 does not decrease in ε" is false for this class**, although it is true without time dependence.
- *Third example:* the slope at ε = 0 is negative. So b ≤ 0 does not give the sign (A1) of [AB].
- **What the examples do not contain:** the shift mode with rate 1−κ; the law q′ = (1+a)q−2ζδζ; Γ[h] = 2 log g; and that b comes from the density G. So Theorem 3 refutes the implication from (i) to (v), and not the statement on echoing solutions. A proof must use one of the omitted facts.
- *Related example in the project:* FLOQUET_COUNT 5.3, a variational wave equation with an alternating solution and no growth except time translation. It has no ε-family.

## 2.5 Decision between (a), (b), (c)

| route | result | failing line |
|---|---|---|
| (a) Krein signature on the circle of rate 1 | no protection | flux through C moves simple multipliers across the circle; the flux form (2.1) has both signs |
| (b) counting by the pairing | only Theorem 1 and its converse | the partner is a zero-trace solution or a distribution |
| (c) comparison by b ≤ 0 | exact for constant coefficients (Theorem 2) | **"n₋ or a relative index at rate 1 does not decrease in ε" for periodic coefficients; false in the abstract class** |

**What the field computations show** (`count1.py`, from the stored logs of [AB]) [NUMERICAL]. The number of multipliers with rate above 1 is 0 at ε = 0 in every solution. Values of ε at which it changes:

| solution | changes | number at ε = 1 |
|---|---|---|
| 1 | 0.185 | 1 |
| 2 | 0.185, 0.72 (+2) | 3 |
| 3 | 0.21, 0.36, 0.47, 0.96 | 4 |
| 4 | 0.19, **back to 0 at 0.21**, then 0.225, 0.29, 0.39, 0.76 (+2) | 5 |
| (3,2); (5,1); (6,1), one grid | 0.2, 0.7, 0.85; 0.2, 0.65; 0.2, 0.55 | 3; 2; 2 |
| K = 1/3 | none | 0 |

- In solution 4 a positive real multiplier reaches 1.035 near ε = 0.2 and falls below 1 at 0.213. The fine ε-steps exist on one grid only. So strict monotonicity of the count is doubtful for echoing solutions also.
- "Zero at ε = 0" is not proved for unknown Z: F₀ > 0 can fail where B < x (solutions 2, 3), and ∂_tF₀ has no sign.

**Controls.** K = 1/3: ε_c = 2.169 > 1, so Theorem 2 gives no mode above 1; the map ψ ↦ y is injective, so Theorem 1 is silent. K = 0.576: ε_c = 0.865 < 1, mode 1.064. Stable naked sigma-model solution: not in this class, since the test-field start (iv) is absent there [not checked further].

---

# PART 3. Vacuum

## 3.1 On the past cone itself: no back-reaction term
On N, with the area 𝒟² of a generator as parameter, the symplectic form is (1/16π)∫𝒟²(ζ₁·Dζ₂−ζ₂·Dζ₁) with *free* ζ ([2+2] Theorem 5). The linearized Raychaudhuri equation is already solved there. So the form restricted to N contains no back-reaction, as in the round model (1.3). **The question as posed for the past cone has the answer "zero, not negative".** The analog of b belongs to a null cone transversal to N, with a regular vertex on the axis.

## 3.2 Variance formula per generator
On one generator, λ affine, σ = log 𝒟, γ = −log 𝒟′. Raychaudhuri's equation is dγ/dσ = ¼|X_σ|². For a chosen family of sections and g(L,L̲) = −2 define 𝓚 by L(𝒟²trχ̲) = −𝓚. On round cones 𝓚 = 2. In general 𝓚 = 𝒟²(2K_Gauss − 2 div η − 2|η|²), with the sign of the div η term depending on the convention. With γ₁ = γ at the end sphere,
 (3.1) Z := 𝒟′₁·(−𝒟²trχ̲)₁ = ½(−𝒟³trχ trχ̲)₁ = ∫𝓚e^{−(γ₁−γ)}d𝒟.
> **Proposition 2 [PROVED, one generator, 𝓚 held fixed].** *Let Γ = δγ, a linear functional of ζ at fixed area, and G = 𝓚e^{−(γ₁−γ)}/Z. Then*
> (3.2) δ²(−log Z) = ⟨δ²(γ₁−γ)⟩_G − Var_G(Γ).
> *The first term is the energy of the wave; δ²(γ₁−γ) ≥ 0, because X takes values in the hyperbolic plane. If 𝓚 > 0 on the generator, the back-reaction −Var_G is ≤ 0.*

- This is (1.3) for each angle, with the weight 2 replaced by 𝓚. If 𝓚 is also varied, Γ becomes δ(γ−γ₁+log𝓚), and a term −⟨δ²log𝓚⟩ appears. 𝓚 depends on angular derivatives of the shear and on the sections.
- **Not derived:** that the integral of (3.2) over angles is the pairing Ω(𝓑ζ,ζ) for a linearized flow. In the round model this step is (1.1). It needs the ingoing normalization at each angle and corner terms [OPEN].

## 3.3 Check on Kasner (−1,2,2)/3 (`kasner.py`), sections t = const
g = −dt²+t^{−2/3}dx²+t^{4/3}(dy²+dz²). Collapse is at t → 0. q = p_x/p_⊥ labels the generators.

| cone | generator | 𝓚 | level |
|---|---|---|---|
| N (past cone of O) | equator q = 0 | 𝒟²(−trχ̲) = 3t^{8/3} (𝒟² per dq dφ), **𝓚 = 8t > 0** | SYMBOLIC |
| N | general | depends on qt only up to scale; positive for qt < 0.99, **negative for qt ≥ 1** | NUMERICAL |
| outgoing cone of the axis point t = 1 | equator | 𝒟²(−trχ̲) = 3/7+(18/7)u⁷−3u⁸, **𝓚 = 8u³−6u²**, u = t^{1/3} | SYMBOLIC |
| the same | q = 0.2 to 100 | 2 at the vertex, negative before trχ changes sign | NUMERICAL |

- On the equator 𝓚 = 2 at the vertex and 𝓚 < 0 for t < 27/64 = 0.42. The generator stays untrapped (trχ > 0) down to t = 0.116. **So the weight changes sign inside the untrapped part.** Then G is not a probability density. For one test perturbation "Var_G" = −0.0008, so the back-reaction term is *positive*. Formula (3.2) agrees with the difference quotient (0.048105 both).
- The equation 𝒟″ = −¼|X′|²𝒟 and L log𝒟² = trχ were verified on both equators.
- **Conclusion.** The part that comes from Raychaudhuri's equation is a variance on every generator. Its sign needs 𝓚 > 0 in the cross-focusing equation, which the constraints do not give. It fails on Kasner for the sections t = const.
- *Limits.* 𝓚 depends on the sections. I did not search for sections with 𝓚 > 0. This cone reaches a hidden vertex. No unenclosed vacuum vertex is known.

> **(V_B) [OPEN].** *At an echoing vacuum vertex, not enclosed, with regular center, metric smooth across N, the transversal cones have sections with 𝓚 > 0, and the angular integral of (3.2) is the back-reaction form of the linearized flow.*

Even (V_B) would give only the structure of Part 2. By Theorem 3 that structure does not imply growth for an echoing vertex. For a homothetic vertex an analog of Theorem 2 would need flux of one sign through N, and [2+2] Theorem 8 (iv) shows that this fails for each nonflat homothetic vacuum vertex.

---

# 4. Conclusion

| question | answer |
|---|---|
| Are the two structural claims correct? | yes, with the wording of 1.3 |
| Does the pairing give the mode? | no; it relates modes above rate 1 to perturbations without flux |
| Does the sign give the mode? | yes, with an exact count, without time dependence. No for periodic coefficients |
| First failing line for unknown Z | "the count at rate 1 does not decrease along ε". It is false for systems with the same law, sign, and symmetry |
| What a proof must add | one of: the shift mode, the law of q on C, Γ[h] = 2 log g, or the origin of b in the density G |

**Next step with a definite output:** add the shift mode and the law of q to the systems of Theorem 3 (dimension 4 or more) and repeat the search. If examples without growth persist, no argument on C and ω can work. If they disappear, the missing fact is identified.

## 5. Weak points

| place | risk | check |
|---|---|---|
| Theorem 2, step 4 (tilt) | W₀ ≠ 0 is probably empty in practice, so numerics do not test it | algebra only; a second reader should check it |
| Theorem 2, step 1 | relative compactness at x = 1, where F₀ controls only (1−x)τ² | Γ then grows at most like a root of log(1/(1−x)); G is bounded |
| Theorem 3 | multipliers from an ODE solver, no enclosure | margins 0.3 to 0.5 in the rate; one multiplier is −1 by construction, found to 1e−5 |
| 3.2 | identification with a flow is not derived | stated as OPEN |

## 6. Files and limits
- `dg.py` (`s1_a.log`, `s1_b.log`, `s1_c.log`, `s2_a.log` (coarse, jumps), `s2_b.log`, `k13_a.log`), `static.py`, `toy.py`, `toy2.py`, `toy3.py`, `count1.py`, `kasner.py`, with logs of the same names. In `toy.py` the damped Hill part is a first test and is not used. The 240-unknown run for K = 1/3 was printed and not stored.
- Memory: 0.58 GB or less where measured (`dg.py`); not measured for `static.py`, the toy scripts, and `kasner.py`. One process at a time. Each run took less than one minute. No checkpoints were needed.
- *This file was written after the computations, not incrementally as the task asked.*
- *Read:* ESTABLISHED_2, AMPLITUDE_BRANCH, PUMP, RADIATED, BRIDGE, REVIEW_RETURN_MAP, NO_MODE in full; PARITY, TWO_PLUS_TWO almost in full; IDEA_DYNAMICS, INDEX_FORMULA, STRUCTURAL_CONE, CONE_SEARCH in part.
- *External:* two web searches on Krein signature and index theorems, one on damping. The three preprints were read only at the quoted places. **No claim of novelty.**
- No existing file was changed. No git command was run.

**Model stability statement for zero-drift echoing solutions: reduced to [some nonzero ψ ∈ L^p(0,1), p > 1, has δφ_C ≡ 0 at all later times; sufficient for a physical mode with rate ≥ 1, and equivalent in outline to a rate above 1], which is OPEN; the sign of the back-reaction with the symplectic law does not imply it.**
