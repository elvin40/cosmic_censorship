# M1′: scenarios 2 and 3, and the two routine facts (2026-12-31)

One author (AI), no second reader. Script: `m1_scenarios/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, from named theorems); **MODEL** (proved for a stated model, not for vacuum); **OUTLINE**; **CONDITIONAL**; **HEURISTIC**; **ASSUMED**; **OPEN**.
[P] = M1PRIME, [SW] = S1_WEAK, [SV] = S1_VACUUM, [S] = S1_SCRI, [C] = S1_CONFORMAL. Notation of [P]: strip u₁ ≤ u < u⁺, d = u⁺−u₁, T_v = incoming cones, C_u = outgoing cones, Ξ = rχ̲̂. Object j: own size s_j, rest mass m_j ≥ c·s_j, Lorentz factor γ_j, energy e_j = γ_jm_j, own lifetime τ_j.

## 0. Results

**M1′ does not close. No assumed statement is removed.**

| no. | statement | level |
|---|---|---|
| 0.1 | F1 (localization) and F2 (persistence) are written. Theorem 1 of [P] no longer depends on unwritten facts. Two details of [P] needed repair: the reference data are not small, and the data must be extended beyond the last regular point of T_v | PROVED, F2 with Li–Zhu's elliptic estimates repeated at higher order |
| 0.2 | **No return.** Energy that leaves the strip does not come back, and directions cannot change by more than C(d/v)^{1/2}. This is true and **not sufficient**: reused energy never leaves the strip | PROVED |
| 0.3 | **Energy counted once does not follow from flat kinematics.** Free massless particles from a compact core, with finite energy, can form brief objects with rest mass/size ≥ c on **every** late cone | MODEL (explicit countermodel) |
| 0.4 | **Replacement that is true:** Σ_j e_jΔu_j ≤ E·d, so Σ_j m_jτ_j ≤ 2E·d, summed over all late cones. Reuse is allowed in this sum | PROVED in flat space for any matter with dominant energy; CONDITIONAL in vacuum |
| 0.5 | Scenario 2 is excluded if each strong object sends a fixed fraction of its energy away with bounded angular density. So scenario 2 reduces to scenario 1 (long life), to fine structure, or to collisions with unbounded relative Lorentz factor | MODEL; OUTLINE for vacuum |
| 0.6 | **The count per patch does not close scenario 3.** One packet that moves along an outgoing cone crosses every late T_v with the same energy. The required energies are not additive in v | PROVED |
| 0.7 | A focal point needs the energy density per solid angle to exceed the mean by a factor ≥ c·v²/(Eℓ). The average energy never reaches the threshold | PROVED, given energy ≤ E on T_v |
| 0.8 | **Obstruction.** A parallel beam of null dust focuses every late cone at bounded length, with energy/size as small as one wants in the frame of X_R, and with no singularity. Null dust is a high-frequency limit of vacuum | exact local solution PROVED; global and vacuum versions OUTLINE |

**Implication:** energy and causality alone cannot close scenario 2 or 3. What remains is to show that vacuum evolution does not create ever finer structure at late v.
**Verdict: mixed.** Good: 0.1, 0.4, 0.5. Bad: 0.3, 0.6, 0.8.

---

## 1. Sources

- **Li–Zhu 1406.0048, Main Theorem [TeX read].** Norms as in Section 2.1 below. "Then there exists an ε>0 depends on 𝒪₀, 𝓡₀, 𝓡̲₀ and a global optical function u such that the solution of vacuum Einstein equations exists in a global double null foliation 0 ≤ u̲ < +∞, 0 ≤ u ≤ ε. In addition, Ω→1 uniformly on every C_u". It is a large-data theorem.
- **Touati 2402.17530 [abstract, main theorem read].** "Given a regular solution g₀ of the Einstein-null dusts system without restriction on the number of dusts, we construct families of solutions (g_λ) of the Einstein vacuum equations such that g_λ−g₀ and ∂(g_λ−g₀) converges respectively strongly and weakly to 0". The theorem is local in time, for small backgrounds.
- **Luk–Rodnianski 2009.08968 [abstract].** Regular Einstein–null dust solutions in a double null gauge "arise locally as weak limits of solutions to the Einstein vacuum system".
- **2611.36865, sharpness theorem [proof read now].** Its proof takes known data with trapped surfaces and rescales them. So it is **not** evidence for loss of null infinity through weak waves. The use in [P] Section 2 ("a control") should be read with this limit.
- Prior work: one web search, two arXiv abstract queries. Nothing that joins null dust beams to completeness of null infinity. Weak coverage, **no novelty claim**. Zenodo skipped as instructed.

---

## 2. The two routine facts (part C)

### 2.1 F1: localization

**Setting.** [P] 3.2 step 2: boost λ, λ² = ε₀v/d, and scaling s = v/λ. Let z ∈ ℝ² be the stereographic coordinate of the boosted sphere around ω₀, |z| ≤ 4 on the patch (C₀ in [P] is chosen for this). C = C_{u₁} with affine parameter s ≥ 0 from S = C∩T_v. T = T_v, with affine parameter u ∈ [0,ε₀) for u₁ ≤ u < u⁺.

**Reference data.** For λ → ∞ the section S tends to r = 1+|z|² on a Minkowski light cone, and T_v tends to a null **plane**. So S is not nearly round. Let K₀(z) be a fixed smooth positive function, = 1+|z|² for |z| ≤ 2, constant for |z| ≥ 3. Let S° = {r = K₀} on the Minkowski cone, C° the cone beyond S°, T° the incoming cone from S° for 0 ≤ u ≤ ū, where ū is universal and small enough that T° has no focal point. The null normals on S° are the scaled original ones for |z| ≤ 2, extended smoothly. Then all Li–Zhu norms of (C°,T°) are ≤ D₀, D₀ universal. They are not small. The theorem permits this.
On C°: trχ = 2/(s+K₀) in this normalization, and trχ minus its mean is O(s⁻²), as required.

> **Lemma F1 [PROVED].** *There are universal D, c₁ with the following property. Suppose that on |z| ≤ 1 the scaled data on C differ from the reference by ≤ c₁ in the norms (2.1), and that the scaled shear of T has 𝒩 ≤ c₁. Then there are vacuum characteristic data on complete C^♯∪T^♯ that equal the original data for |z| ≤ ½ (up to a given u < end of T), equal the reference data for |z| ≥ 1, and have Li–Zhu norms ≤ D on 0 ≤ u ≤ 2ε₀, for each ε₀ ≤ ū/2.*
> (2.1) sup r⁵|(r∇,r∇₄)^{≤N}α| on C, and N derivatives of all data on S, N = 10.

*Proof.*
1. *Sphere.* On S one can prescribe freely γ, ζ, χ, χ̲ (trace and trace-free parts; Codazzi and Gauss then define β, β̲, ρ, σ). Let φ(z) be a cutoff, 1 for |z| ≤ ½, 0 for |z| ≥ 1. Put q^♯ = φq+(1−φ)q° for these four tensors.
2. *Outgoing cone.* In coordinates transported along generators,
 (2.2) ∂_sγ = 2χ, ∂_sχ_{AB} = χ_A^Cχ_{CB} − α_{AB}, tr_γα = 0.
 The trace part is Raychaudhuri's equation, the only constraint on the free data. Define α^♯ := φ·(α − ½γ^♯tr_{γ^♯}α) and solve (2.2) for (γ^♯,χ^♯) on each generator. This is a closed ordinary differential equation. For |z| ≤ ½ it is the original equation with the original initial values, so the solution is the original one. For |z| ≥ 1, α^♯ = 0 and the solution is the reference.
 *Bounds.* With mixed components χ = χ°+Y: ∂_sY = −(2/r)Y − Y² − α^♯ up to bounded factors. So |(r²Y)′| ≤ C(r⁻²|r²Y|²+c₁r⁻³), and |Y| ≤ Cc₁r⁻². The metric changes by O(c₁) after division by r². Derivatives in z satisfy the linearized equation with the same weights. (The factors K₀ and their derivatives are bounded.)
3. *The other quantities on C^♯.* Codazzi defines β; ζ solves ∂_sζ_A = −χ_A^Bζ_B−β_A. The Bianchi equations along C follow from the constraints. In the order below each source is integrable, since r^pΨ_p (frame norm) has an s-derivative of the stated size:

 | quantity, rate p | leading source in (r^pΨ)′ | size |
 |---|---|---|
 | β, 4 | r⁴(div α+ζ·α) | r⁻² |
 | ζ, 2 | r²β | r⁻² |
 | ρ, σ, 3 | r³(div β, ζβ, χ̲̂α) | r⁻² |
 | trχ̲ − reference, 1 | r(ρ, div ζ, \|ζ\|², χ̂χ̲̂, trχ̲·Y) | r⁻² |
 | χ̲̂, 1 | r(∇ζ, ζζ, trχ̲χ̂) | r⁻² |
 | β̲, 2 | r²(∇ρ, ζρ, χ̲̂β) | r⁻² |
 | α̲, 1 | r(∇β̲, ζβ̲, χ̲̂ρ) | r⁻² |
 | ∇₃α̲, 1; ∇₃β̲, 2 | ∇₃ of the last two rows, commutator 4ζ·∇ | r⁻² |

 ∇₃²β̲ = O(r⁻²) by Bianchi. Then ∫_C|∇₃²β̲|² ≤ C∫r⁻⁴r²dr < ∞. Each row loses one angular derivative. N = 10 is sufficient. So 𝒪₀+𝓡₀ ≤ D.
 *Why α must be cut off:* with α ~ r⁻⁴ the first row has size r⁻¹, so r⁴β grows like log r (`checks.py` part 4). A cutoff of the conformal metric gives this in general.
4. *Incoming cone.* The same construction with ∇₃χ̲ = −χ̲·χ̲−α̲. The hypothesis 𝒩 ≤ c₁ bounds α̲ = −∇₃χ̲̂ + (quadratic) in L²_u: up to 4 angular derivatives with ∂_u^{≤1}, and one angular derivative with ∂_u², and ∂_u³χ̲̂. This covers 𝓡̲₀: ∇^{≤2}α̲, ∇^{≤1}∇₃α̲, ∇₃²α̲; ∇^{≤2}β̲ by Codazzi (3 derivatives of χ̲̂); ∇^{≤2}(ρ,σ) from ∇₃ρ ~ div β̲ (4 derivatives).
5. *Extension in u.* The original cone T_v is regular only up to some u_e slightly beyond ε₀, with u_e−ε₀ → 0 possible as v → ∞. Fix u_e′ < u_e, u_e′ > ε₀, so close that 𝒩 on [0,u_e′] is ≤ 2c₁. Extend α̲ from [0,u_e′] to [0,2ε₀] by reflection of finite order (Seeley), which is bounded in H²_u with a constant depending on ε₀ only. Then apply the cutoff and the trace projection, and solve the ordinary differential equation. Do **not** use a cutoff in u: it has scale u_e−ε₀, and ∇₃²α̲ would not be bounded.
6. *Smoothness at S.* Data on two transversal null cones need only agree on S (metric, torsion, both null second fundamental forms). All transversal derivatives on S are defined by the constraints. ∎

**Order of constants.** D is universal and valid for all ε₀ ≤ ū/2. Li–Zhu gives ε(D). Then fix ε₀ ≤ ε(D)/2. Then c₁, ε₁, which may depend on ε₀. Then V. There is no circle.

**Return to the original solution.** In the solution M^♯ a causal curve satisfies |dz|² ≤ C du dv′/r′². So z changes by ≤ Cε₀^{1/2} < ¼. Hence {|z| < ¼, 0 ≤ u < u_e′, all v′} lies in the domain of dependence of the part |z| < ½ of the data. That part of C∪T_v lies in M. By uniqueness for the characteristic problem and maximality of M, the region is isometric to a part of M. ∎

*One point to check in Li–Zhu:* their Gronwall lemma on incoming cones is stated with a **lower** bound C⁻¹ ≤ Ω|χ̲̂|+|Ωtrχ̲|. T is nearly a null plane for |z| ≤ 2, so this bound fails there. The conclusion of the lemma uses only the upper bound: |d/du log‖φ‖_{L^q}| ≤ C|Ωχ̲| + ‖∇₃φ‖/‖φ‖. So I read the lower bound as not needed.

### 2.2 F2: persistence

> **Lemma F2 [PROVED, with the elliptic estimates of 1406.0048 repeated at order k ≥ 3].** *Let M^♯ be the solution on 0 ≤ u ≤ ε, v ≥ 1 from Lemma F1, with smooth data, all derivatives of which have the rates of 2.1. Then for each k: sup_{strip} |(r∇,r∇₄,∇₃)^k(r⁵α, r⁴β, r³ρ, r³σ, r²β̲, rα̲)| < ∞, and the same for the connection coefficients at their rates.*

*Proof.*
1. *Energies.* For k ≥ 3 let 𝓔_k(u,v) = Σ_P∫_{C_u, ≤v}r^{W_P}|(r∇)^{≤k}Ψ_P|², 𝓕_k(u,v) = Σ_P∫_{T_v, ≤u}r^{W_P}|(r∇)^{≤k}Ψ′_P|², for the four pairs (Ψ_P;Ψ′_P) and weights
 (α;β), W = 6; (β;ρ,σ), W = 4; (ρ,σ;β̲), W = 2; (β̲;α̲), W = 0.
 α is included, because r⁵α is bounded on the initial cone. So the renormalization of ρ, σ in 1406.0048 is not needed here.
2. *Principal terms.* The terms with one more derivative form a divergence in each pair. The term with trχ for Ψ′ of rate p has the coefficient (W+2−2p)/r = 0 in all four pairs, up to trχ − mean = O(r⁻²).
3. *Error terms with Γ undifferentiated.* For Γ of rate a (known from the theorem, for k ≤ 2) each term is bounded by C·r^{e}·(product of two flux densities) with e ≤ 0 on C_u, or e ≤ −2 on T_v. `checks.py` part 5 checks all 28 terms of the Bianchi equations. Example: r⁴ρ·χ̲̂·α gives e = 4−1−1−3 = −1.
4. *Commutators.* [∇₄,r∇] has the factors χ̂, trχ − mean, β: extra weight ≥ 2. [∇₃,r∇] has χ̲̂, trχ̲, β̲, bounded. K-terms are of lower order.
5. *Terms with derivatives on Γ.* Middle orders 1 ≤ i ≤ k−1 on Γ: both factors are known from order k−1, by L⁴(S)·L⁴(S). Order k on Γ: Ψ is bounded in L^∞(S) at its rate, and
 (2.3) ‖(r∇)^kΓ‖_{L²(S)}, and (r∇)^{k+1}Γ in L² of the cones, are ≤ C_k(1+𝓔_k^{1/2}+𝓕_k^{1/2}).
 (2.3) is linear, since all products contain at most one factor of top order. It uses: the ∇₃-equations for η̲, χ̂, trχ, ω (finite interval, source of at least the same rate); the ∇₄-equations for χ̲̂, trχ̲ from v = 1 (source rate ≥ p+2); the ∇₄-equations for η and ω̲ **from v = ∞**, where rη and ω̲ tend to 0 with all angular derivatives; and the Hodge systems of 1406.0048, Lemma "hodgesystems", for the top order. I did not rewrite the Hodge part.
6. *Gronwall.* So
 (2.4) 𝓔_k+𝓕_k ≤ A_k + C_k∫₀^u𝓔_k(u′,v)du′ + C_k∫₁^v𝓕_k(u,v′)v′⁻²dv′.
 𝓔_k is nondecreasing in v and 𝓕_k in u. Gronwall in u for fixed v gives 𝓔_k+𝓕_k ≤ e^{C_ku}(A_k+C_k∫𝓕_kv′⁻²dv′). Gronwall in v gives a bound independent of v, since v⁻² is integrable. (For finite v the quantities are finite by the classical theorem; the bound then permits continuation.)
7. *Pointwise rates.* All angular derivatives are now finite in L^∞(S), but with weights that are lower by one half power. Integrate in u at fixed v, on the finite interval, in this order: α̲ (∇₄-equation from v = 1, source r·∇β̲); then the ∇₃-equations
 ∇₃(r²β̲) ~ r²div α̲ = O(1), ∇₃(r³ρ) ~ r³(div β̲, χ̂α̲) = O(1), ∇₃(r⁴β) ~ r⁴(∇ρ, χ̂β̲, ηρ) = O(1), ∇₃(r⁵α) ~ r⁵(∇β, ηβ, χ̂ρ) = O(1).
 Start with the half-power loss in all of them. One pass of this chain, with β̲ first improved by its ∇₃-equation, restores the full rates, because every angular derivative is available. Linear terms trχ̲·Ψ and ω̲Ψ are bounded in u.
8. *Mixed derivatives.* ∇₃ of β, ρ, σ, β̲ and r∇₄ of β, ρ, σ, β̲, α̲ are given by the Bianchi equations through angular derivatives. ∇₃^mα̲ solves the ∇₄-equation for α̲ commuted with ∇₃^m: source rate 3. (r∇₄)^mα solves the ∇₃-equation for α commuted with (r∇₄)^m; the source contains (r∇₄)^mβ, which contains at most (r∇₄)^{m−1} of α with one angular derivative. Induction in m. ∎

**Consequence.** On the inner patch C_u, u ≤ u_e′, satisfies again the conditions in the definition of u⁺, also (R3) of FULL_WCC_REDUCTION 1.4. In overlaps of two patches the two functions u agree: both are the affine parameter of T_v, counted from C_{u₁}, in the limit v → ∞ (Ω → 1), and a regular outgoing null hypersurface is determined by its limiting cut. So step 6 of Theorem 1 in [P] holds. **Theorem 1 and Theorem 3 of [P] change from PROVED\* to PROVED, with the reservation on (2.3); Theorem 3 still needs the preprint 2611.36865.**

---

## 3. Scenario 2: brief strong objects that reuse energy (part A)

### 3.1 What finite speed gives
> **Proposition 1 [PROVED].** *In a regular segment up to u₂ < u⁺: (a) a future causal curve that leaves the strip through u = u₂ does not return; (b) in v ≥ V its direction ω changes by ≤ C(d/V)^{1/2} while it is in the strip.*
*Proof.* (a) du(k) ≥ 0 for future causal k, (R1). (b) [SW] Proposition 4. ∎

This uses only the region before the loss, so it is local as the task requires. It is the exact form of "outgoing radiation does not return". **It does not give (E).** Energy that is used again on many cones T_v stays inside the strip all the time. It moves almost along C_u. Nothing in (a) or (b) forbids that it concentrates again at larger v.

### 3.2 (E) does not follow: countermodel
> **Proposition 2 [MODEL: free massless particles in Minkowski space].** *Let R₀, E, c₀ > 0, c₀ small. There is a finite-energy distribution of free massless particles, total energy ≤ E, all of which start in a ball of radius O(R₀) at t = 0, such that every T_v with v ≥ V₀ meets a ball of own size s_v with rest mass/s_v ≥ c₀ in its own frame, and each such object has own lifetime ≤ Cs_v. The retarded time of all objects stays in a bounded interval.*

*Proof.*
1. Block V = 2^k. Let n₁, n₂ be unit vectors at angle θ = R₀/V, k_i = (1,n_i). Take 2L narrow beams of energy e, L in each direction, E_k = 2Le = 2^{−k}E.
2. Two crossing beams have rest mass m = e(2(1−cosθ))^{1/2} ≈ eθ, γ = 2e/m ≈ 2/θ. Let the beams have own-frame size s = m/c₀. Then the crossing is an object with ratio c₀ and duration ~γs = 2e/c₀.
3. Let crossing (i,j), 0 ≤ i, j < L, lie at (V,Vn₀)+a_ik₁+b_jk₂ with a_i = i·γs, b_j = j·Lγs. The times a_i+b_j fill an interval of length L²γs ≥ V without gaps, if L ≥ C·c₀V/E_k. So each T_v of the block meets a crossing.
4. A particle line through (V,Vn₀)+b_jk₂ with direction k₁ is at x = V(n₀−n₁)+b_j(n₂−n₁) at time 0, so |x| ≤ CR₀. The retarded time at the crossings is O(R₀²/V).
5. Total energy ΣE_k ≤ E. ∎
(`checks.py` part 1: V = 16, 64, 256, 1024; coverage/V ≥ 1; |x| ≤ 1.5R₀.)

Energy is conserved, each cone carries energy ≤ E, no energy returns from outside, and pairs of rays obey every Morawetz-type identity, since this is an exact free solution. **So no argument that uses only finite speed, energy flux, and Morawetz identities of flat space can prove (E).** Each beam is used L ~ V/E_k times per block.
*Limit of the model:* the beams have singular density in momentum space. With a bounded smooth density the free solution has no such objects at late v. So the model shows what the method cannot give. It is not a candidate vacuum solution. In gravity a crossing with ratio ≥ c₀ deflects by an angle ~c₀ in the own frame, and spreads the beam. This is used in 3.4.

### 3.3 The count that is true
> **Theorem 3 [PROVED in Minkowski space, for any T_{μν} with the dominant energy condition].** *Let E be the energy that enters the strip {u₁ ≤ u ≤ u⁺, v ≥ V}, u = (t−r)/2, L = ∂_t+∂_r. Then*
> (3.1) ∫_{strip}½T(L,∂_t) dvol ≤ d·E.
> *For objects that occupy disjoint spacetime regions:* **Σ_je_jΔu_j ≤ d·E**, *and* **Σ_jm_jτ_j ≤ 2d·E.** *Here Δu_j is the retarded time that object j spends in the strip. The sums run over all objects on all late cones, with no condition on reuse.*

*Proof.* X = (u⁺−u)∂_t is future causal in the strip and zero at u = u⁺. The current J^μ = −T^μ_νX^ν is future causal. grad u = −½L, so div J = −½T(L,∂_t) ≤ 0. Integrate: the inflow is ≤ d·E, the outflow is ≥ 0. For an object with momentum P the integral over its region is ½∫(E_P−P_r)dt = ∫e_jdu = e_jΔu_j. The integrand is ≥ 0 elsewhere. And du/dτ ≥ 1/(2γ_j), so e_jΔu_j ≥ m_jτ_j/2. ∎

*Meaning.* Energy that is met again and again on later T_v is paid for in retarded time. All objects that cross one outgoing cone C_u are disjoint, so their energies add: this is the correct form of "energy is counted once".

**Consequences** (same level as 3.1):
1. Objects that spend at least the fraction η of the strip satisfy Σe_j ≤ E/η. For them (E) holds.
2. Brief objects, τ_j ≥ s_j: **Σ_js_j² ≤ 2dE/c.** So sizes tend to 0, for any reuse.
3. Σ_{j on T_v}m_j/γ_j is integrable in v. The extent of an object in u is ~s_j/γ_j. **So the extent in u of strong objects is integrable in v**: along a sequence of cones it is o(1/v). Every failure by strong objects needs unbounded frequency in u. This gain comes from integration over cones, not from a power in one cell.
4. This does not contradict covering all v, since the length in v is γ_js_j, and γ_j is not bounded. The countermodel has Σe_jΔu_j ~ ΣE_k²R₀²/V_k² < ∞.

**In vacuum [CONDITIONAL].** The statement needed is
> **(E_u)** *For almost every u ∈ (u₁,u⁺) the objects that cross C_u∩{v ≥ V} satisfy Σe_j ≤ CM, where e_j is measured by the null flux density on C_u.*

For u < u⁺, C_u is a regular complete cone. The spinor energy with positivity, as in [SW] Theorem 2 but on outgoing cones, bounds the total flux by CM [OUTLINE]. The lower bound per object is assumed, as for (5.1) of [P]. Integration in u gives Σe_jΔu_j ≤ CMd. (E_u) is much weaker than (E), and it uses only cones before the loss.

### 3.4 When reuse is impossible
Let a *ray portion* be the energy that travels from its last strong object p to the next strong object q. Portions of distinct (p,q) are disjoint. Assume, with constants independent of the objects:
- **(a) spreading:** the energy that leaves p moves on straight lines, with energy per solid angle ≤ C_F·(energy of p), measured in the frame of q;
- **(b) no larger compact ball:** for each D ≥ s_q the energy, in the frame of q, on the past cone of q (thickened by s_q) within distance D is ≤ C_HD;
- **(c) no immediate recapture:** for each K there is η = η(K) > 0 such that each p sends at most the fraction 1−η of its energy to objects q with distance ≤ Ks_q; and η(K₀) ≥ 4C′Γ²/K₀ for one K₀ (C′ from step 1, Γ from (d));
- **(d)** Lorentz factors of all objects of one block, relative to the cell frame, are ≤ Γ.

> **Theorem 4 [MODEL].** *Under (a) to (d), Σe_j ≤ 2E/η, counted over all objects. So (E) holds up to a factor, and by [P] Theorem 4 brief strong objects meet only cones T_v with v in a set of finite measure.*

*Proof.*
1. *Far sources give little.* Let E_p be the energy of p in the frame of q. A source at distance D_p > Ks_q contributes ≤ C·C_FE_p(s_q/D_p)². By (b), with 𝓔(D) the energy within D,
 Σ_pE_p/D_p² ≤ 2∫_{Ks_q}^∞𝓔(D)D⁻³dD ≤ 2C_H/(Ks_q).
 So far sources give ≤ C·C_FC_Hs_q/K ≤ (C′/K)m_q.
2. Change to lab energies: the ratio of energies of a ray in two frames of one block varies by a factor ≤ CΓ². So the far part of e_q is ≤ (C′Γ²/K)e_q ≤ (η/4)e_q for K = K₀.
3. Sum over all q: Σe_q ≤ (fresh energy, ≤ E) + (1−η)Σe_p + (η/4)Σe_q. The middle term uses that each portion of p is counted for one next object only. For finite partial sums ordered in time this gives Σe_q ≤ E/(3η/4). ∎

**Which hypothesis can fail in vacuum?**
| hypothesis | status |
|---|---|
| (a) | for an object with bounded regularity at its own scale (H^N norm ≤ A) the outgoing field has angular density ≤ C(A)·energy, by linear peeling: OUTLINE. It **fails** if the object emits a beam of angle ϑ → 0. This needs frequency ≥ 1/(ϑs), so fine structure, as in scenario 3. The countermodel 3.2 violates exactly (a). Weak lenses between objects with mass/size ≤ μ recapture at most a fraction of order μ [HEURISTIC] |
| (b) | a violation with large C_H is a ball with energy ≫ size. One expects a black hole of size D (hoop conjecture; no theorem in this generality). Then scenario 1 |
| (c) | a violation for every η is a chain of near objects that keeps all its energy. This is a strong object with lifetime/size → ∞: scenario 1. The relation η(K₀) ≥ C/K₀ is stronger than η > 0 |
| (d) | not derived. Two lumps with large relative Lorentz factor can carry all their energy into one collision. **OPEN** |

**Decision for A.** (E) as stated in [P]: **not provable** from finite speed and flux identities (3.2). Its replacement (3.1) is proved in flat space and conditional in vacuum. Exclusion of scenario 2: **conditional** on (a) to (d). **First failing line:** *"the energy that leaves a strong vacuum object has angular density bounded by C times its energy"*, that is, bounded regularity at the scale of the object.

---

## 4. Scenario 3: diffuse weak waves (part B)

### 4.1 Average energy against threshold
Cell units: length (vd)^{1/2}, boost (v/d)^{1/2}. The energy of the whole wave in one cell is ≤ κ := E/v. There are ~v/d patches.

| quantity | average over patches | all energy in one patch | threshold |
|---|---|---|---|
| ∫∫_P\|Ξ\|² | E·d/v | E | ε₁²v, if angular scale ~(d/v)^{1/2} and time scale ~d |
| the same, frequencies ν (angle) and ν (time) in cell units, i+j ≤ 6, j ≤ 3 | E·d/v | E | ≥ c·ε₁²v·ν^{−12} |
| energy per solid angle F on one generator | ~E | – | v²/(4ℓ)−v/2 for a focal point at length ℓ ([P] Theorem 2) |

- **At the scale of the patch the threshold is never reached, not even if all energy is in one patch.** The missing factor is E/v.
- With fine structure the norm 𝒩 of [P] reaches ε₁ with energy that tends to 0: ν ≥ c(ε₁²v/E)^{1/12} is sufficient for this. So "energy per late cone" has **no positive lower bound**. The same for a critical norm (half a derivative beyond energy): ν ≥ ε²v/E, energy κ in cell units, the energy E in total.
- Which sums occur? By interpolation, for a threshold with k derivatives beyond energy: ν ≥ (ε²v/E)^{1/(2k)}. All cases need ν → ∞ with v.

> **Proposition 5 [PROVED].** *Let the energy through T_v be ≤ E and let a generator have a focal point at length ℓ ≤ v/4. Then F ≥ v²/(8ℓ) there, which exceeds the mean E/4π by a factor ≥ πv²/(2Eℓ), and F falls to half this value within angle ≤ C(Eℓ)^{1/2}/v.*
*Proof.* [P] Theorem 2 (ii). The set F ≥ v²/(16ℓ) has solid angle ≤ 16Eℓ/v². ∎
With only the unconditional bound of [SW] 4.2 on the exceptional set (energy ≤ CMv/d) the angle is ≤ C(Mℓ/(vd))^{1/2}.
The transverse width at distance v is (Eℓ)^{1/2}, **independent of v**.

### 4.2 Does the sum over late cones diverge?
**No.** The energy flux through T_v and through T_{v′} is the flux of the same waves. A packet that moves along C_u crosses every T_v, v ≥ V, with unchanged energy. So the requirement on a continuum of cones is met by one packet, if it keeps its width. What is additive in v is not energy but e·Δu (Theorem 3), and for a packet that moves along C_u, Δu = 0.
So the count in the number of cones gives:
- a bound for objects with rest mass (3.3, consequences 1 to 3);
- **nothing** for waves with all momenta parallel.

It also does not close scenario 1: with m_j = 2^{−j}M, γ_j = 1, τ_j ~ 4d ([P] 5.3) one has Σm_jτ_j ~ 4Md. (3.1) permits this up to the constant.

### 4.3 Obstruction: a parallel beam
> **Proposition 6 [PROVED, exact solution].** *For E, W, d > 0 let null dust of constant density fill the tube |x_⊥| < W, 0 < u < d, all momenta parallel to ∂_v. (Plane-fronted wave: ds² = −4du dv+H(u,x_⊥)du²+|dx_⊥|², ΔH ∝ density.) Let E be the energy in the tube. Then the parallel incoming null geodesics in the tube, x_⊥″ = −V x_⊥ with V = 8E/(W²d), all focus at affine length ℓ ≤ d+W²/(8E), for every v. There is no trapped surface and no singularity, and the beam does not spread.*
*Proof.* a″ = −½Ric(L̲,L̲)a, L̲ = ∂_t−∂_z, T(L̲,L̲) = 4μ, μ = E/(2πW²d). So V = 16πμ. If V^{1/2}d ≥ π/2 the focus is inside the tube. Otherwise ℓ = d+V^{−1/2}cot(V^{1/2}d) ≤ d+1/(Vd). Density and H do not depend on v. The spacetime is a pp-wave with bounded profile: globally hyperbolic on the region considered, no trapped surface. ∎ (`checks.py` part 3.)

- *Energy/size.* In the frame of X_R each ball has ratio ≤ C·E/d. In every other frame it is ≤ C·max(E/d, Ed/W²), and Ed/W² ~ d/(8ℓ) for W²/(8E) ≫ d. So with ℓ ≫ d and E ≪ d the beam is **diffuse in the sense of [P] 4.5, in every frame**, and every late cone still focuses at length ℓ.
- *Global version [OUTLINE].* Four such beams, emitted by a body in directions that are not in one closed hemisphere, would give finite Λ: by [SW] Lemma 3.3 each domain B has a generator that enters one of the beams with bounded obliqueness. The body, its recoil, and the asymptotics are not written. Λ° stays infinite, since light rays continue after a focus. So this concerns the definition with Λ, which M1′ uses.
- *Vacuum approximation [OUTLINE].* By 2402.17530 and 2009.08968 regular null dust solutions are limits of vacuum metrics, uniform for g and weak for ∂g. On a bounded region V₀ ≤ v ≤ V₁ this suggests smooth vacuum waves of frequency ω(V₁) with the same focusing. Both theorems are local, and the first needs a small smooth background. So I claim only: *no estimate that is uniform in frequency, and uses only energy and mass/size, can exclude scenario 3.* An estimate must use the frequency content of the fixed smooth datum.
- *One fixed smooth wave does not do this.* A beam of width W and frequency ω spreads by v/(ωW). It keeps the width W ~ (Eℓ)^{1/2} only for v ≤ C·ωEℓ. **So on T_v one needs ω ≥ c·v/(Eℓ)** [PROVED for linear waves, by the angular expansion of the radiation field; HEURISTIC for vacuum]. For strong objects 3.3 gives the same or stronger: u-extent o(1/v) along a sequence.

### 4.4 Can many weak pulses add?
Yes, for one cone, and energy does not forbid it: N pulses, each with small norm on its own ball, on one tube of width (Eℓ)^{1/2} give ½∫|χ̲̂|² = Σ of the single fluxes, since Raychaudhuri's equation has a sign. The total can reach ¼/ℓ while each pulse is weak. The difficulty is the next cones. Pulses with different directions separate after Δv ~ (width)/(angle). Then new pulses must arrive in the same tube, or the frequency must increase. In linear theory smooth data from a compact set cannot supply them for all v (𝒩 ≤ Kv^{−1/2}, [P] 4.2). So a failure is a **nonlinear and permanent transfer to frequency ≥ c·v**. [C] Theorem B (outline) adds: this needs scale-invariant curvature ≥ c at a point in cells at arbitrarily large v; small energy is not enough to exclude it.
*Weakness of the interaction [HEURISTIC].* Exactly parallel gravitational waves do not interact. Waves in the strip have angles ≤ C(d/v)^{1/2}, and energy κ = E/v per cell, whose sum over dyadic blocks converges. If one could prove that the frequency grows per block by a factor ≤ 1+Cκ^θ, θ > 0, scenario 3 would be excluded. The usual energy estimate gives only exp(C·sup|∂g|·cell length), and sup|∂g| is not controlled by κ.

**Decision for B.** Not closed. **First failing line:** *"in a cell of energy κ → 0 with no ball of mass/size ≥ c, the transfer of energy to frequency 2ν is summable over dyadic blocks."*

---

## 5. What remains of M1′ (part D)

> **M1″ is unchanged as an assumption** ([P] Section 6), and Theorem 5 of [P] (M1″ implies M1′) now holds without F1, F2 as open points.

M1″ is false only if, for generic x in an open set, every late cone near every direction of first loss carries one of:
1. **Long-lived strong objects.** Infinitely many small black holes, or regular objects with lifetime/size → ∞. New constraint: Σm_jτ_j ≤ 2dE (flat; CONDITIONAL on (E_u) in vacuum). No method excludes them.
2. **Brief strong objects that reuse energy**, but only of one of these kinds [conditional reduction, 3.4]:
 2.1 with unbounded regularity at their own scale, so that they emit beams;
 2.2 collisions with relative Lorentz factor → ∞;
 2.3 with energy ≫ size in a larger ball, or without a fixed loss: expected to be item 1.
 In all cases Σs_j² ≤ 2dE/c, and the u-extent on T_v is integrable in v (same level).
3. **Diffuse waves with frequency growing at least like v:** transverse structure of width ~(Eℓ)^{1/2} at all distances when there is a focal point, or structure at cell frequency ν(v) → ∞ otherwise.

Items 2.1 and 3 are one difficulty: creation of frequency without bound along late cones. It has the type of ESTABLISHED 5.2. I have no derivation from (C_σ).

| part | before | now |
|---|---|---|
| F1, F2 | stated, not written | written; (2.3) cites the elliptic part |
| (E) | hypothesis, no substitute | shown not to follow from flat identities; weaker (3.1)/(E_u) in its place |
| scenario 2 | open | conditional reduction to items 1, 2.2, 3 |
| scenario 3 | open | open; counting excluded as a method |
| scenario 1 | open | open; one more constraint |

**Next steps.** (a) Write (E_u): the spinor flux of [SW] Theorem 2 on outgoing cones. (b) Frequency transfer in one cell with energy κ: is it ≤ Cκ^θ for waves without strong balls? Test in plane-symmetric or U(1) vacuum. (c) Decide whether weak censorship should be stated with Λ or Λ°. A diffuse beam makes Λ finite and leaves Λ° infinite.

---

## 6. Three places where an error is most likely

1. **F1, reference data and the incoming cone.** T_v becomes a null plane in the scaled picture, S is a paraboloid. [P] compared with twice the Minkowski values "plus 1", and [S] with "a finite change of the starting sphere". *Checked:* r = 1+|z|² follows from the boost (a null vector (1+|z|², 2z, 1−|z|²) scaled so that the advanced time is constant), closing the section at |z| ≥ 3 keeps all norms finite, and the order of constants has no circle. *Remaining risk:* the lower bound on Ω|χ̲| in one lemma of 1406.0048, which I read as unused; and (2.3). **Holds, with these two reservations.**
2. **Theorem 3 and Proposition 2: do they contradict each other?** No. In the countermodel Σe_jΔu_j per block is L²·e·(eθ²/c₀) ~ E_k²R₀²/(c₀V²), far below dE. *Checked:* sign of div J (grad u = −½L), and for one particle the integral equals e·Δu. *Limit:* flat space. In vacuum there is no local T, and (E_u) replaces it. **Holds as stated.**
3. **Proposition 6: is the beam diffuse and is the normalization right?** *Checked:* u = (t−z)/2, so the tube has length 2d on a slice and E = 2πW²dμ; T(L̲,L̲) = 4μ; V = 8E/(W²d). The ratio must be tested in all frames: a frame moving against the beam increases it to ~Ed/W² when the tube length equals W. So a beam with ℓ ~ d is strong in some frame, and only ℓ ≫ d is diffuse. **Holds for ℓ ≥ Cd.** Dust is not vacuum, so this is an obstruction to a method, not to M1′.

*Other limits.* Theorem 4 is a model with four hypotheses. "Rest mass" of a vacuum object is not defined here beyond [P] Section 5. 3.3 uses u = (t−r)/2 of flat space.

---

**M1′ does not close. No assumed statement is weakened logically; the hypothesis (E) in [P] Theorem 4 is replaced by the weaker (E_u) for the size bounds, and by (a) to (d) of 3.4 for the exclusion of scenario 2.**

**Plain meaning.** Can far observers lose their future because brief strong lumps or fine weak waves keep forming near the edge of space? We tried to exclude this by counting energy. The count fails, because the same energy can travel outward together with the light cone and be met again at every distance. A weaker count is true: lumps can recur, but their sizes must shrink so that the sum of the squares is finite. An example with idealized light beams shows that even very thin energy can focus all far light cones. So the missing fact is about vacuum gravity itself: it must not make ever finer waves far away.
**Implication:** the remaining task is one estimate on creation of fine structure, plus the case of ever-lighter black holes. **Verdict: neutral for the conjecture, good for the foundation of [P], bad for energy counting as a method.**
