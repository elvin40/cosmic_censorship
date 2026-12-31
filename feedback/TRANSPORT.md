# (Tr): high frequency is transported, not created — parallel waves in one block (2026-12-31)

One author (AI), no second reader. Script: `transport/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, not refereed); **PUB**; **PROVED under (S), (K)** (these two hypotheses on the solution are assumed, Section 2); **OUTLINE**; **HEURISTIC**; **NUMERICAL**; **OPEN**.
[G] = GAS_LIMIT, [Sc] = M1_SCENARIOS, [P] = M1PRIME, [CL] = CSIGMA_LINEAR, [M] = M3A, [C] = S1_CONFORMAL, [LR] = Luk–Rodnianski 2009.08968.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem A.** In the angularly regular class of [LR] (large amplitude, any u-frequency, waves in both null directions), the part of the shear above frequency N on a later cone is ≤ e^{Cε^{1/2}}·(incoming part) + Cε^{1/2}N^{−1/2}. With shear bounded in L^∞ the gain is N^{−1}. This includes the collision of two beams | PROVED from PUB estimates; no further hypothesis |
| 0.2 | **Theorem 1 (cone of opening Θ, any frequency).** Let V be the block length, A = sup of the first derivative ∂_uh. The energy with two extra u-derivatives grows across the block by a factor 1+C(Λ)(Θ²AV+μ). **So the exponent is a = 2**, and the factor is 1 for exactly parallel waves | PROVED under (S), (K) |
| 0.3 | **Theorem 2.** For every N, with one constant: the energy above N changes by at most C(Λ)(Θ²AV+μ)·(total energy) | PROVED under (S), (K′), for waves defined for all u |
| 0.4 | **Two beams of width W that cross at angle φ:** factor 1+C(φAW+μ) ≤ 1+C(E/v)^{1/2}+Cμ. This is summable over dyadic blocks for a bounded number of crossings per block | PROVED under (S), (K) |
| 0.5 | **Theorem 3. Summability over blocks is not needed.** A focal point on T_v requires the energy of 0.2 to grow at least like v (v² if the energy is bounded). A uniform bound C(Λ)(d·A+μ) ≤ ε₀ in all late blocks permits only growth v^{p}, p < 1. So waves with small, not decaying, strain do not focus late cones | PROVED under (S), (K) in a plane chart; OUTLINE on the sphere |
| 0.6 | **A parallel beam that keeps its width** has Θ ≤ CW/v. Then Σ_blocks < ∞ and no late cone focuses, for any amplitude | the same |
| 0.7 | General (Tr) | **OPEN**: strain d·A ≥ ε₀ at late v; (S) and (K) are not derived |

**Implication:** the null-dust beam of [Sc] Proposition 6 with ℓ ≥ C₀d is not a limit scenario for **one** smooth vacuum solution in the class (S), (K): frequency cannot grow fast enough. **Verdict: good. Scenario 3 becomes smaller. M1′ does not close.**

---

## 1. Sources

- **[LR] 2009.08968 [TeX read].** Existence theorem (Theorem 3 of an earlier paper of the same authors, as quoted there): characteristic data with ‖(χ̲̂,ω̲)‖_{L²_uW^{3,2}(S)}+‖(χ̂,ω)‖_{L²_vW^{3,2}(S)} ≤ D₀, η, η̲, trχ, trχ̲ in L^∞W^{3,2}, K in L^∞W^{2,2}. "Then there exists ε>0 (sufficiently small) depending only on D₀ and I such that … Given u_* ∈ (0,I] and u̲_* ∈ (0,ε], there exists a unique smooth solution … in the domain [0,u_*]×[0,u̲_*]×S²." The estimates (Theorem "thm:ext.est") bound, by C̃(D₀,I): ∂_u(γ,b,logΩ) in L²_uL^∞_vW^{2,2}; χ̂ in L²_vC⁰_uW^{2,2}; ∂_uη̲ in C⁰_vL²_uW^{2,2}; ∂_utrχ in L²_uC⁰_vW^{2,2}; ∂_utrχ̲ in C⁰_vL¹_uW^{3,2}; ∂_uχ̂ in L²_uL²_vW^{2,2}.
 Equation: ∇₄χ̲̂+½trχχ̲̂ = ∇⊗̂η̲+2ωχ̲̂−½trχ̲χ̂+η̲⊗̂η̲.
- **Huneau–Luk 2403.03470 [TeX read].** Wave-coordinate setting with |∂g_n| ≲ 1, |∂²g_n| ≲ λ_n^{−1}. "It remains an open problem to prove (or disprove) Burnett's conjecture in generalized wave coordinates without any assumptions on the second derivatives." So (S) below is the usual first-derivative bound.
- **Luk–Rodnianski 1301.1072 [abstract].** Collision of two impulsive waves: "the spacetime still remains smooth away from the continuing propagating individual waves". This is Theorem A for curvature that is a delta function.
- **Weak turbulence of gravitational waves.** Galtier–Nazarenko 1703.09069 [abstract]: "resonant three-wave interactions are absent"; "Both direct and inverse cascades are found". 2607.15170 [abstract]: numerical spectra with "energy cascades … toward both longer and shorter wavelengths", with four-wave scaling. **So exact (Tr) with no transfer is false for general non-parallel waves in a long time.** Only a bound of the rate can hold.
- Search: 6 arXiv queries. No statement of type (Tr) for vacuum near null infinity found. Weak coverage, **no novelty claim**. Zenodo skipped.

---

## 2. Exact statement

**Block.** Chart (u,v,x), x ∈ ℝ² or a flat torus, m = −2du dv+|dx|², u ∈ [u₁,u₂], d = u₂−u₁, v ∈ [V,2V] (or an interval of length V). h = g−m. Outgoing waves move along ∂_v. A wave of direction angle ≤ Θ has k_A ~ Θk_u, k_v ~ Θ²k_u.

**Boosted coordinates.** u′ = u/Θ, v′ = Θv, x′ = x. m keeps its form. Components: h′_{ab} = Θ^{s(a)+s(b)}h_ab, s(u) = 1, s(A) = 0, s(v) = −1. The block has v′-length ΘV and u′-length d′ = d/Θ. *All norms with a prime are isotropic, so they are the scale- and boost-invariant norms for a cone of opening Θ.*

**Hypotheses on the solution in the block.**
> **(S)** *Wave coordinates; |h′| ≤ δ (δ small, depending on Λ); |∂′h′| ≤ A₁ := ΘA for all components and derivatives; g^{uu} ≤ 0 on u = u₂. Put μ := sup|h′_uu| = Θ²sup|h_uu| ≤ δ.*
> **(K) (cone of opening Θ)** *For (j,p) ∈ {(3,2),(2,4),(2,3),(1,6),(1,2)}, on each T_v = {v = const}, all components a, b, all derivatives of order j:*
>  ‖∂′^jh′_{ab}‖_{L^p} ≤ Λ·Σ_{AB}(‖∂_{u′}^jh_{AB}‖_{L^p}+(d′)^{−(j−1)}‖∂_{u′}h_{AB}‖_{L^p}).

- For A, B components h′ = h. So A = sup|∂_uh_AB| in the block, and the other components may be larger: |∂_uh_uu| ≤ Θ^{−2}A is permitted.
- (K) says: transverse derivatives cost ≤ ΛΘ∂_u, and v-derivatives ≤ ΛΘ²∂_u. It gives no bound of the frequency, and no bound of growth.
- (S) is the case (c) of [G] 1.3. The standing bounds of [P] do not give a uniform A. In [P] each block has finite norms only.

**Measured quantity.**
 (2.1) 𝓗(v)² := Σ_{AB}(‖∂_uh_AB‖²+d⁴‖∂_u³h_AB‖²), 𝓔(v)² := Σ_{AB}‖∂_uh_AB‖², norms in L²(T_v ∩ {u₁ ≤ u ≤ u₂}).
It depends on the chart, but not on Θ. So it can be compared from block to block.

> **(Tr), general form.** *There are summable or uniformly small ε_k with: for each N ≥ N₀, on the block V_k = 2^kV₀*
>  high part above N at the end ≤ (1+ε_k)·(high part above N₀ at the start) + (lower part)·(N₀/N)^{δ_\*}.

---

## 3. Parallel waves

### 3.1 Angularly regular waves, no assumption beyond the data
Let P_N be convolution in u with Nk(N·), k Schwartz, k̂ = 1 near 0; Π_N = 1−P_N; χ₀ ∈ C_c^∞(0,u_\*). X = Ωχ̲̂ in coordinates (u,v,ϑ).
> **Theorem A [PROVED].** *In the setting of [LR], for v ≤ ε and all N ≥ 1,*
>  ‖Π_N(χ₀X)(v)‖_{L²_uL²(S)} ≤ e^{Cv^{1/2}}(‖Π_N(χ₀X)(0)‖+C v^{1/2}N^{−1/2}), *C = C(D₀,I,χ₀).*

*Proof.*
1. Since ω = −½∇₄logΩ, the factor Ω removes ω. In components, with (∇₄φ)_{AB} = Ω^{−1}∂_vφ_{AB}−χ_A^Cφ_{CB}−χ_B^Cφ_{AC},
 (3.1) ∂_vX = 𝒜X+B, 𝒜X = Ω(½trχX+(χ̂·X)γ), B = Ω²(∇⊗̂η̲+η̲⊗̂η̲−½trχ̲χ̂).
 No u-derivative and no angular derivative of X occurs. ∂_v commutes with P_N.
2. *Regularity in u.* From the list in Section 1 and Sobolev on S: ∫‖𝒜‖_{L^∞}dv ≤ Cv^{1/2}; ∂_u𝒜 ∈ L²_uL²_vL^∞(S); ∂_uB is a sum of terms in L²_vL²_uL²(S) and of Ω²χ̂∂_utrχ̲ ∈ L²_vL¹_uL²(S).
3. For Y = χ₀X: ∂_vΠY = 𝒜ΠY−[P,𝒜]Y+Π(χ₀B). Since |𝒜(u)−𝒜(u′)| ≤ |u−u′|^{1/2}‖∂_u𝒜‖_{L²_u}, Schur's test gives ‖[P_N,𝒜]Y‖ ≤ CN^{−1/2}‖∂_u𝒜‖_{L²_u}‖Y‖. And ‖Πf‖_{L²_u} ≤ CN^{−1/2}‖∂_uf‖_{L¹_u}.
4. Integrate in v and use Gronwall. ∎

- **Reason:** the equation is a transport equation in v with coefficients that have one u-derivative more than X. The self-interaction of the outgoing wave does not occur in it. For exact plane waves χ = η̲ = 0 and X does not depend on v.
- *If also |χ̲̂| ≤ C in L^∞_u,* all sources have ∂_u in L²_u and the gain is N^{−1}.
- *Weights.* If |∇^i| ~ Θ^i, η, η̲ ~ ΘA, χ ~ Θ²A, with the same weights for ∂_u of them, then 𝒜, B = O(Θ²). So the exponential and the created part carry Θ² also.
- *Limit.* The class has bounded angular derivatives for all u-frequencies ν. So the true opening angle is ≤ C/ν. The next theorem removes this.

### 3.2 A cone of opening Θ, all frequencies
> **Theorem 1 [PROVED under (S), (K)].** *There are C₁ = CΛ⁴ and c₁ > 0 such that, if ε := Θ²AV+μ ≤ c₁/C₁, then on the block*
>  *the flux Q⁰ of (3.4) satisfies |Q⁰−𝓗²| ≤ ½𝓗² and*
>  (3.2) **Q⁰(v) ≤ (1+C₁(Θ²AV+μ))·(Q⁰(V)+𝓘)**.
> *𝓘 ≥ 0 is the inflow of the same energy through u = u₁ and through a lateral boundary, if there is one.*

*Proof.* Primed coordinates, primes omitted. τ = ΘV is the length in v, A₁ = ΘA.
1. *Equation.* 𝗀^{ef} = √|g|g^{ef} = m^{ef}+f^{ef}, |f| ≤ Cδ, |∂f| ≤ CA₁, ∂_e𝗀^{ef} = 0. Ric = 0 is 𝗀^{ef}∂_e∂_fh_ab = 𝒩_ab(h)(∂h,∂h). **𝒩 has universal coefficients in boosted coordinates also, because the equation is covariant under the boost. This replaces the null condition.** In original coordinates it says 𝒩_{AB} ~ Θ²A².
2. *Current.* For φ ∈ {h_AB, ∂_u²h_AB}, 𝗀^{ef}∂_e∂_fφ = R. X = ∂_u+c∂_v, c = Cμ (c → 0 if μ = 0). So X is timelike. J^e = 𝗀^{ef}φ_fXφ−½X^e𝗀^{cd}φ_cφ_d has
  (3.3) ∂_eJ^e = R·Xφ−½(X𝗀^{cd})φ_cφ_d.
 For f = 0: J^v = −φ_u²−½c|∇φ|², J^u = −½|∇φ|²−cφ_v². −J is future causal, so the flux through u = u₂ has a good sign, by g^{uu} ≤ 0.
3. *Flux.* Q⁰ := −∫_{T_v}𝗀^{vf}φ_f∂_uφ, summed over A, B and over the two φ, with weight d⁴ for the second. (3.4)
 In original coordinates it is Θ-independent up to one common factor. By (K), |Q⁰−𝓗²| ≤ CδΛ²𝓗² ≤ ½𝓗², and the flux Q of X satisfies |Q−Q⁰| ≤ CcΛ²𝓗². So
  Q⁰(v) ≤ Q⁰(V)+𝓘+CμΛ²sup𝓗²+C∫(‖R‖Λ𝓗+A₁Λ²𝓗²)dv.
4. *The terms R.* For φ = h: |R| ≤ CA₁|∂h|. For φ = ∂_u²h:
  |R| ≤ C(|∂h||∂³h|+|∂²h|²+|∂h|²|∂²h|+|∂h|⁴),
 from ∂_u²𝒩, 2∂_u𝗀·∂∂∂_uh, ∂_u²𝗀·∂∂h. Interpolation in u only, on an interval of length d, for ψ = ∂_uh_AB and for h_AB minus its u-mean:
  ‖∂_uψ‖²_{L⁴} ≤ C‖ψ‖_∞(‖∂_u²ψ‖+d^{−2}‖ψ‖), ‖∂_uh‖³_{L⁶} ≤ Cδ²(…), ‖∂_u²h‖³_{L³} ≤ Cδ(…)²,
 where (…) stands for ‖∂_u³h‖+d^{−2}‖∂_uh‖. (First on each u-line, then integrate in x. No x-derivative is used.) With (K): ‖|∂²h|²‖ ≤ CΛ²A₁(…); ‖|∂h|²|∂²h|‖ ≤ A₁‖∂h‖_{L⁶}‖∂²h‖_{L³} ≤ CΛ²δA₁(…); ‖|∂h|⁴‖ ≤ A₁‖∂h‖³_{L⁶} ≤ CΛ³δ²A₁(…). **So ‖R‖ ≤ CΛ³A₁(…): linear in the top norm, one factor A₁, and no other norm.**
5. A₁τ = Θ²AV. So Q⁰(v) ≤ Q⁰(V)+𝓘+CΛ⁴(μ+Θ²AV)sup𝓗², sup𝓗² ≤ 2supQ⁰. Absorb. ∎

- **Exponent:** a = 2: one Θ is the amplitude in the boosted frame, one Θ is the duration.
- **Frequency form.** For N₀ < N, by Chebyshev's inequality,
 (3.5) ‖Π_N∂_uh(v)‖ ≤ N^{−2}‖∂_u³h(v)‖ ≤ C(1+C₁ε)[N^{−2}‖∂_u²(∂_uh)_{>N₀}(V)‖+((N₀/N)²+(Nd)^{−2})𝓔(V)] (𝓘 = 0, u-cutoff understood).
 This is (Tr) with δ_\* = 2, the high part measured with two u-derivatives. The constant C comes from Q⁰ ~ 𝓗². It appears once and is not multiplied over blocks.

### 3.3 One bound for all N
> **Theorem 2 [PROVED under (S), (K′)].** *Let u ∈ ℝ, no inflow. (K′): ‖∂′h′‖_{L²(T_v)} ≤ Λ𝓔′, and there are G_ef with ∂′_e∂′_fh′ = ∂_{u′}G_ef, ‖G_ef‖_{L²(T_v)} ≤ Λ𝓔′. Then for every N > 0 the flux Q⁰ of Π_Nh_AB changes across the block by ≤ CΛ²(Θ²AV+μ)·sup𝓔².*

*Proof.* Primed coordinates. φ = Πh satisfies 𝗀∂∂φ = Π𝒩+[P,f^{ef}]∂_uG_ef. The kernel of [P,f]∂_u is −∂_{u″}[Nk(N(u−u″))(f(u″)−f(u))]. It is ≤ CA₁(1+N|u−u″|)^{−3}N. So its norm on L² is ≤ CA₁, **uniformly in N**. ‖Π𝒩‖ ≤ CA₁Λ𝓔. ‖∂φ‖ ≤ CΛ𝓔. Then (3.3). ∎
So at most the fraction CΛ²(Θ²AV+μ) of the energy crosses any given frequency N, in either direction.

---

## 4. Two beams that cross

Beams of width W, u-length ≤ d, amplitude A, directions at angle φ ≤ 1. For fixed u they overlap in x only for a v-interval ≤ CW/φ. The cone has Θ = φ.
> **Corollary 4 [PROVED under (S), (K) with Θ = φ].** *In one collision the energy (2.1) grows by a factor ≤ 1+C₁(φAW+φ²sup|h_uu|).*

- **Size.** One beam has flux E ≥ cW²dA², so AW ≤ C(E/d)^{1/2}. In the strip φ ≤ C(d/v)^{1/2} ([Sc] Proposition 1). So **φAW ≤ C(E/v)^{1/2}**: the square root of the energy in cell units.
- *Unconditional version.* In the frame where the beams are opposite, the collision has the form of Theorem A, with χ̂ of the second beam in 𝒜. Created part ≤ CN^{−1/2} for large amplitude, on the strip of [LR], if each beam is angularly regular at scale W.
- **Before and after the collision** each beam is parallel: Theorem 1 with Θ ≤ CW/v, if the beams are disjoint (lateral inflow zero).
- **Sum over blocks.** n_k collisions in block k: Σ_kn_k(E/V_k)^{1/2} < ∞ if n_k ≤ CV_k^{1/2−c}, c > 0.
 *Use of finite Bondi mass [OUTLINE].* Suppose the partners j of one beam are distinct, with ΣE_j ≤ CM, and that the amplitude of the partner alone enters (a bilinear form of Theorem 1, not written). Then Σ_j(E_j/v_j)^{1/2} ≤ (CM)^{1/2}(Σ_kn_k/V_k)^{1/2}. Equal widths W give n_k ≤ C(V_kd)^{1/2}/W, so the sum is finite. **This fails if the same energy focuses again and again**, as in the countermodel [Sc] 3.2.
- *Border case.* With n_k = (V_kd)^{1/2}/W collisions, all with energy E, the block total is (E/d)^{1/2}d/W ~ d·A. It does not decrease with k.

---

## 5. Many blocks

### 5.1 What a focal point needs
> **Lemma 5 [PROVED under (S), (K), x ∈ ℝ²].** *If a generator of T_v has a focal point at length ℓ ≤ v/2, then 𝓗(v)·𝓔(v) ≥ c(Λ)·d²/(ℓΘ²). With Θ² = d/v:* **𝓗𝓔 ≥ c(Λ)·d·v/ℓ.**

*Proof.* [P] Theorem 2 (i) gives ∫|χ̲̂|²du ≥ 1/(4ℓ) on the generator. χ̲̂′ is a sum of components of ∂′h′ (up to factors 1+O(δ)). In two dimensions, for functions with values in L²_u, sup_x‖F‖²_{L²_u} ≤ C‖F‖‖Δ_xF‖ (x ∈ ℝ²; on a torus a term C‖F‖² is added, and the lemma fails for uniform waves). Take F = ∂′h′ along the generator. The generator has slope O(δ) in primed coordinates; the shift keeps (K). (K) with j = 1, 3 gives, in original units, ‖F‖ ≤ CΛ𝓔 and ‖Δ_xF‖ ≤ CΛΘ²d^{−2}𝓗. ∎
(Here {v = const} stands for T_v. If T_v is a graph over it with slope ≤ δ, Q⁰ changes by O(δ) and the statements hold. That T_v is such a graph is part of the chart hypothesis.)

### 5.2 Growth against need
> **Theorem 3 [PROVED under (S), (K) in one plane chart, x ∈ ℝ², for all v ≥ V₀].** *Let block k have Θ_k, A_k, μ_k, ε_k = Θ_k²A_kV_k+μ_k, C₁ε_k ≤ c₁, Σ𝓘_k < ∞. Then 𝓗(V_n)² ≤ C(𝓗(V₀)²+Σ𝓘_k)Π_{k<n}(1+C₁ε_k). If*
>  (5.1) **Θ_n²·Π_{k<n}(1+C₁ε_k) → 0,**
> *no late T_v has a focal point at length ≤ ℓ, for any fixed ℓ. In particular:*
> *(i) Θ_k² = d/V_k, and C₁(d·A_k+μ_k) ≤ ε₀ < 2^p−1 for one p < 1 and all large k. No decay is needed.*
> *(ii) a beam of constant width: Θ_k ≤ CW/V_k, sup A_k < ∞, sup|h_uu| < ∞. Then Σε_k < ∞ (ε_k ≤ C W²A/V_k+CW²|h_uu|/V_k²), and 𝓗 is bounded.*

*Proof.* Iterate (3.2). Q⁰ is one functional on the common cone of two blocks, so no constant is lost at the junctions. Lemma 5 with 𝓔 ≤ 𝓗 needs Θ_n²𝓗² ≥ c(Λ)d²/ℓ. In (ii) the finitely many blocks with C₁ε_k > c₁ have finite growth (smooth solution). ∎

- **Correction of [G] 4.3 item 3 and [Sc] 4.4:** they ask that the transfer is *summable*. This is sufficient but not necessary. The need grows like a power of v. The growth is also a power of v, with an exponent proportional to the strain. So a small constant strain is sufficient.
- *Test with null dust.* The beam of [Sc] Proposition 6 has d·A ~ (d/ℓ)^{1/2}. For ℓ ≥ C(Λ)d, (i) excludes it for one smooth datum, and (ii) excludes it without a condition on ℓ. There is no conflict with Touati's approximation theorem: there the initial frequency is chosen after V₁. Here 𝓗(V₀) is fixed.
- *Sphere [OUTLINE].* For cones over a set of directions use rh and r²γ̊. New terms: ∂_u(r^{−2})|∇̊φ|² and [∂_u,Δ̸] ~ (1/r)Δ̸, and the rotation of the frame ~h/r. Each contributes O(d/V_k) per block, which is summable. If only a part of the directions is regular, the lateral inflow is O((d/V_k)^{1/2}) times the energy in a larger set; the passage from the smaller to the larger set is not written.

### 5.3 What general (Tr) still needs
1. **(S): a wave chart with bounded first derivatives.** In [P] nothing gives this. Without it one has the cases (b), (d) of [G] 1.3.
2. **(K): the cone condition on the solution.** For data it is natural. Its propagation is proved only in the class of Theorem A. For geometric optics directions change by O(d·A) per block [HEURISTIC].
3. **Large strain.** If d·A_k ≥ ε₀ in infinitely many blocks, Theorem 1 permits any power of v. *First failing line:* step 3 of Theorem 1 with ε ≥ c₁/C₁. A gain from oscillation ([M]: ν^{−1/300}) can improve only the oscillating part of ∂g. The slow part, produced by the mean energy, stays. It has strain (d·A)² per block.
4. **Is one block + finite Bondi mass sufficient?** The mean strain in a cell is (E/v)^{1/2}, which is summable. Only the supremum matters. Finite mass does not bound the supremum, because a tube of fixed width carries the same energy at all v. **So: one block + finite mass gives summability for parallel beams and for crossings of distinct beams, not for repeated focusing of the same energy.** By 5.2 repeated focusing is still excluded while the strain is < ε₀.

---

## 6. Consequence for M1′

| scenario ([Sc] Section 5) | now |
|---|---|
| 1. long-lived strong objects | unchanged, OPEN |
| 2.1 brief strong objects that emit beams | unchanged. The beam itself, after emission, cannot refine (5.2 (ii)) |
| 2.2, 2.3 | unchanged |
| 3. diffuse waves, frequency ≥ c·v^{1/2} to c·v | **reduced** to: (3a) scale-invariant strain d·sup\|∂_uh\| ≥ ε₀ at points on late cones; or (3b) no wave chart (S), or no cone condition (K) |

- For a focal point, scenario 3 with small strain is excluded [under (S), (K)]. Failures by crossing of generators without a focal point ([P] 3.3) are not covered.
- (3a) agrees with [C] Theorem B (outline): scale-invariant *curvature* ≥ c at late observers. Here first derivatives appear, which is a stronger condition on the failure. In (3a) the energy per cell can still tend to 0.
- (C_σ): no change. At an end the scale changes by a fixed factor per block, and Θ ~ 1. Then Theorem 1 gives growth with exponent C₁·(strain), against the contraction exponent of [CL] (2.2). This agrees with [CL] Proposition 4 and adds nothing for strain ~1.

**Count of assumed statements: 3 before, 3 after.**

---

## 7. Three places where an error is most likely

1. **The exponent 2: does every component of the quadratic term have the weight that covariance gives?** A single term (∂_uh)² in 𝒩_AB would destroy the theorem. *Checked [NUMERICAL]:* quadratic part of the exact Ricci tensor for 200 pairs of harmonic waves in a cone. Fitted exponents: uu 0.000, uA 1.000, AB 2.000, uv 2.000, vA 3.000. Predicted: 0, 1, 2, 2, 3. The uu-term has no smallness. This is the energy of the waves, and (S) permits it. **Holds.**
2. **Theorem 1: signs, and closing in one norm.** *Checked:* symbolic J^v = −φ_u²−½c|∇φ|², J^u = −½|∇φ|²−cφ_v². The hypersurfaces v = const need not be null: h_uu changes only the comparison of Q with Q⁰, which is the reason for μ in ε. *Hypothesis (S) on an exact solution:* plane wave in its harmonic chart ([M] 7.1), ν = V/W², Θ = W/V, |x| ≤ W: weighted first derivatives ≤ 2.3·ΘA for V = 10, 40, 160, and μ = 2·10⁻⁵ to 8·10⁻⁸. *Not checked numerically:* (K) for a wave that is not plane. By hand: the static part of a beam field (h_uu ~ A²W²) satisfies (K) only because high-frequency content ν ≥ V/W² is present. **Holds, conditional on (S), (K).**
3. **Theorem A: is the created part really O(N^{−1}) or O(N^{−1/2})?** *Checked* on exact colliding polarized plane waves (V_uv = ½(U_uV_v+U_vV_u), amplitude 2, min e^{−U} ≈ 0.81 in the equal-frequency run). Created content above 1.5ν, with smooth cutoff in u: ×ν = 3.69, 3.35, 3.20, 3.18·10⁻³ for ν = 40, 80, 160, 320: rate N^{−1}. With a sharp end in u: ×ν^{1/2} = 2.86, 2.82, 2.80, 2.79·10⁻³: rate N^{−1/2}, caused by the jump at the end. For V_u with jumps, outgoing/incoming content above N = 25 to 200 is 0.9998 to 1.0001. A head-on collision of amplitude 0.05 to 0.8 changes ∫|∂_u³h|² by ≤ 4·10⁻⁵ relative. **Holds.** *Limit:* plane symmetry tests no angular derivatives. The bound of Corollary 4 is not tested for sharpness.

*Other limits.* The interval interpolation inequalities and Agmon's inequality are standard and used from memory. Theorem numbers of [LR] are from the TeX source.

## 8. One line
**M1′ does not close. (Tr) is proved in its first case: unconditionally for angularly regular waves, and for cones of opening Θ with constant O(Θ²AV+μ) under (S), (K). Scenario 3 is weakened to strain ≥ ε₀ on late cones, or failure of (S) or (K). No assumed statement is removed.**

**Plain meaning.** Gravity waves that travel in almost the same direction hardly disturb each other. We proved a formula for this: the possible refinement falls with the square of the angle between the waves. Far away, waves would have to become finer in proportion to a power of the distance to cause harm. Weak waves cannot do this fast enough. The proof assumes good coordinates and waves that stay in a narrow cone of directions.
**Implication:** the danger from fine weak waves far away is now limited to spots where the waves are not weak at their own scale. **Verdict: good for the proof, but conditional.**
**Next steps.** (a) Derive (K) from data by commuting with ∂_v in a gauge with g^{vv} = 0. (b) Write the sphere version of 5.2. (c) Strain ≥ ε₀.
