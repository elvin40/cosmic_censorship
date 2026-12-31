# M1′ for weak concentrations (2026-12-31)

One author (AI), no second reader. Script: `m1prime/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, from named theorems); **PROVED\*** (the same, with the two routine facts F1, F2 of 3.2 stated and not written); **PUB**/**PRE** (published / preprint, identifier); **OUTLINE**; **HEURISTIC**; **ASSUMED**; **OPEN**.
[T3] = TOP_DOWN_3, [W] = FULL_WCC_REDUCTION, [SW] = S1_WEAK, [SV] = S1_VACUUM, [S] = S1_SCRI, [Unc] = UNCERTAINTY. TIP = terminal indecomposable past set.

## 0. Results

**M1′ does not close. No assumed statement is removed. The set of cases that M1′ must exclude is smaller (Section 6).**

| no. | statement | level |
|---|---|---|
| 0.1 | **The hoped-for shortcut has the wrong direction.** M1′ asserts that a finally unenclosed end *exists*. Infinitely many small enclosed black holes near null infinity would be a counterexample to M1′. They are not a case that M1′ permits | PROVED (logic, Section 2) |
| 0.2 | **Theorem 1.** If null infinity is lost and no visible TIP with compact trace exists, then near **every** direction lost at the first loss, **every** late incoming cone has a patch of angular radius C(d/v)^{1/2} on which a scale-invariant norm is ≥ ε₁ (universal). It includes up to 3 derivatives in u | PROVED\* from PUB 1406.0048 |
| 0.3 | **Theorem 2.** A focal point at affine length ℓ on such a cone needs sup_x(ℓ−x)∫₀ˣ½\|χ̲̂\|²du ≥ ¼(1−ℓ/v) on that generator, and energy density F ≥ v²/(4ℓ)−v/2. The constant ¼ is sharp | PROVED |
| 0.4 | **Theorem 3.** A concentration that is weak **about one center**, at any scale and in any Lorentz frame, does not cause a loss | PROVED\* from PRE 2611.36865 |
| 0.5 | "Mass/size → 0" is covered if the concentration keeps bounded regularity at its own scale. "Mass/size small in every ball" is **not** covered. This is the first failing line | PROVED; OPEN |
| 0.6 | So two classes remain: **strong** objects, and **diffuse** weak ones (many weak centers, or high angular frequency). The task named only the first | PROVED (dichotomy) |
| 0.7 | **Theorem 4.** Strong objects with lifetime ≤ K × size and summable energy meet T_v only for a set of v of finite measure. So they cannot cause a loss alone | PROVED, given the energy hypothesis (E) |
| 0.8 | Bondi mass does **not** bound the number of late strong objects. It gives Σγ_j·size_j ≤ CM on one cone, so sizes can tend to 0. Long-lived small black holes remain | PROVED (one cone); arithmetic example |

**Implication:** a failure of M1′ needs, on every late cone, small long-lived strong objects, or repeated use of the same energy, or diffuse high-frequency waves.
**Verdict: mixed.** Good: 0.2, 0.4, 0.7. Bad: 0.1 and 0.5; the count of assumed statements does not change.

---

## 1. Prior work

| channel | result |
|---|---|
| arXiv (5 abstract queries), web (2) | no theorem on finitely many late black holes; none on dispersion of concentrations near null infinity. Chruściel–Mazzeo gr-qc/0210103: several horizon components, not a finiteness theorem |
| INSPIRE forward citations of 2506.16117, 2405.00735, 1406.0048 (titles) | gave 2611.36865, used below, and 2601.01517 |
| Zenodo | one query, code 200, only the status was read, so **no evidence** |
| GitHub issues | one query, no hit |

Weak coverage. **No novelty claim.** Sources read in TeX:

- **Li–Zhu 1406.0048, Main Theorem.** Data on a complete outgoing cone C₀ and an incoming cone C̲₀ with finite norms 𝒪₀, 𝓡₀, 𝓡̲₀. "Then there exists an ε>0 depends on 𝒪₀, 𝓡₀, 𝓡̲₀ and a global optical function u such that the solution … exists in a global double null foliation 0 ≤ u̲ < +∞, 0 ≤ u ≤ ε." Rates on C₀: β: r⁻⁴; ρ,σ: r⁻³; β̲: r⁻²; α̲: r⁻¹; χ̂, η, η̲: r⁻²; χ̲̂: r⁻¹. 𝓡̲₀ contains two angular derivatives of (ρ,σ,β̲,α̲), D̲α̲ with one, and D̲²α̲, in L² of the cone.
- **Shen 2405.00735, Main Theorem.** Data on Σ₀∖K, (1,3)-asymptotically flat, with 𝓘₍₀₎ ≤ ε₀. Here 𝓘₍₀₎ is a **supremum** over spheres of r‖(r∇)^{≤3}Γ‖_{L²(S)} and r²‖(r∇)^{≤2}(α,α̲)‖_{L²(S)}. Conclusion: outgoing cones "are complete for all u ≤ u₀". It is an exterior theorem and says nothing on the future of K.
- **2611.36865 (preprint), "Global stability of Minkowski spacetime with borderline decay".** Maximal data with
 (1.1) ‖g−e‖_{H_b^{3,−3/2}}+‖k‖_{H_b^{2,−1/2}}+‖g−e‖_{W_b^{3,∞,0}}+‖k‖_{W_b^{2,∞,1}} ≤ ε₀.
 Then the development "is future causally geodesically complete and admits a global maximal-null foliation (C_u,Σ_t)".
 *Sharpness (same paper):* for each s < 1 and ε₀ > 0 there are smooth complete asymptotically flat maximal data, small in the norm with s, whose development is "future null geodesically incomplete".
- **An–Luk 1409.6270** as quoted in [Unc] 1.6.

---

## 2. What M1′ says, and the shortcut

M1′ ([T3] 2.4): *let 𝒪 ⊂ X_R be nonempty and open with Λ_{R′} ≤ m on 𝒪. Then nonmeagre many x ∈ 𝒪 have a finally unenclosed singular TIP with compact trace.*
Contrapositive: *if for generic x ∈ 𝒪 every singular TIP with compact trace is enclosed by arbitrarily small outer trapped regions, then Λ_{R′} is not bounded on 𝒪.*

The task proposes: infinitely many strong objects have sizes → 0; they are then enclosed by small trapped regions, "which M1′ permits"; so M1′ may follow. **This does not hold.**
1. Suppose that null infinity is lost only because infinitely many small black holes cross all late incoming cones, and that each of their ends is enclosed. Then the hypothesis of M1′ holds and its conclusion is false.
2. So M1′ must exclude this scenario. "Enclosed" helps in Theorem L of [T3], which treats *local* ends. It is the harmful alternative in M1′.
3. No limit of these ends helps. The traces of the TIPs P_j leave every compact set ([SV] Proposition 6). A limit set has noncompact trace, so it is not a TIP that M1′ accepts.

The sharpness theorem in Section 1 is a control. Slowly decaying data, of any small size in the norm with s < 1, can have incomplete null geodesics. I did not read its proof, and its data are not in X_R. It shows that smallness of a norm that is weaker than critical at large distance does not exclude incompleteness.

**Working hypothesis from here on:**
> **(H)** *x ∈ X_R, null infinity is lost, and x has no visible TIP with compact trace.*

If x violates the conclusion of M1′, (H) holds, since visible implies finally unenclosed ([T3] 2.1).

---

## 3. The lower bound

**3.1 Definitions.** Let u⁺(x) be the supremum of all u₁ such that a regular segment W(u₁) exists ([W] 1.4) on which, uniformly for u ≤ u₁, the outgoing cones C_u have finite Li–Zhu norms, and r⁵α and its (r∇, r∇₄, ∇₃)-derivatives are bounded. So u⁺ ≤ u\* ≤ Λ, and Λ < ∞ gives u⁺ < ∞. A direction ω₀ is *lost at u⁺* if no such segment over a neighborhood of ω₀ goes beyond u⁺. By compactness of S² there is at least one.
For u₁ < u⁺ put d = u⁺−u₁, Ξ = rχ̲̂, and let P(ω,v) be the disc of radius C₀(d/v)^{1/2} around ω. Let
 (3.1) 𝒩(v,ω;u₁) = Σ_{i+j≤6, j≤3} d^j·v^{−1/2}(d/v)^{i/2}·‖∂_u^j∇_ω^iΞ‖_{L²([u₁,u⁺)×P(ω,v))}.
𝒩 is invariant under the scaling of the metric.

**3.2 Two routine facts, used and not written.**
- **F1 (localization).** Characteristic data on a patch, small in the scaled norms, can be changed to Minkowski data outside the patch, still small and with the rates of 1406.0048. *Method:* cut off α (not the conformal metric) on the outgoing cone and χ̲̂ on the incoming cone, cut off the data on the initial sphere, and solve the transport equations. α = O(r⁻⁵) is kept, so ∇₄β+2trχβ = div α+… keeps β = O(r⁻⁴). A cutoff of the conformal metric would in general give α ~ r⁻⁴, and then β = O(r⁻⁴) fails by a logarithm.
- **F2 (persistence).** In a strip in which the Li–Zhu theorem gives existence, higher norms and the bound of r⁵α stay finite (linear equations for the higher derivatives).

> **Theorem 1 [PROVED\*, from 1406.0048].** *There are universal ε₁ > 0, C₀. Assume (H). Then for each direction ω₀ lost at u⁺, each neighborhood O of ω₀, and each u₁ < u⁺, there is V such that for* **every** *v ≥ V some ω ∈ O has 𝒩(v,ω;u₁) ≥ ε₁.*

*Proof.*
1. *Late cones are regular.* For v ≥ V(u₁) the set T_v∩{u < u⁺} has compact closure in M. This is [W] 8.1, with u⁺ in place of u\*: a generator that ends before u⁺ gives a visible TIP with compact trace, against (H). So 𝒩 is finite, and T_v continues beyond u⁺ to u⁺+δ_v.
2. *Boost and scaling.* Let λ² = ε₀v/d, s = v/λ, u′ = λ(u−u₁)/s, v′ = (advanced time)/v. Then u′ runs through [0,ε₀] on [u₁,u⁺], and the patch gets radius ~1. For a component with rate r^{−p}, boost weight b, and k powers of length, the scaled size on C_{u₁} is s^kλ^b(vr′)^{−p}, so v^{k/2+b/2−p} up to constants of u₁:

 | β | ρ,σ | β̲ | α̲ | χ̂ | χ̲̂ | η |
 |---|---|---|---|---|---|---|
 | v^{−5/2} | v^{−2} | v^{−3/2} | v^{−1} | v^{−1} | v^{−1} | v^{−3/2} |

 (`checks.py`, part 2.) Each has the rate r′^{−p} that the theorem requires. Angular derivatives gain λ^{−1}. A derivative in u′ costs d/ε₀, which is constant. So the scaled data on C_{u₁} tend to Minkowski data as v → ∞.
3. *The incoming cone.* ∫|∂_{u′}^{j+1}h|²du′ = (s/λ)^{2j+1}∫|∂_u^{j+1}h|²du, with s/λ = d/ε₀ and ∂_uh ~ Ξ/v. A mean over P is v/d times an integral. So (3.1) is, up to constants of ε₀, the sum of the scaled L²-norms. It contains the shear, α̲, and D̲²α̲ in 𝓡̲₀. The other components follow by transport and Codazzi equations.
4. Suppose that for some v ≥ V all ω ∈ O have 𝒩 < ε₁. By F1 change each patch outside radius ½. All Li–Zhu norms are then below twice their Minkowski values plus 1. For such norms the theorem gives one width ε. Fix ε₀ = ε/2. So the solution exists for 0 ≤ u′ ≤ 2ε₀, or as far as T_v is regular, and for all v′ ≥ 1.
5. In this region a causal curve changes its scaled angle by at most C(∫du′)^{1/2}(∫dv′/r′²)^{1/2} ≤ Cε₀^{1/2}. So over the inner quarter of the patch the solution is the original one, by uniqueness.
6. Finitely many inner quarters cover a smaller neighborhood O′ of ω₀. With F2, a segment over O′ exists up to u⁺+δ, δ > 0. So ω₀ is not lost at u⁺. Contradiction. ∎

**Consequences.**
- *Every lost direction, all late cones.* A diagonal choice u₁ → u⁺ gives patches at ω_v → ω₀ for each lost ω₀.
- *Contrapositive with a weak requirement:* **one** late cone without a bad patch is sufficient for extension.
- *Comparison with [S] Theorem 2.* That statement needs no derivative in u, but it is an outline with a new weighted estimate. Theorem 1 uses a published theorem, at the price of up to 3 derivatives in u.
- *Scales.* Suppose the energy on the patch is ≤ E, and frequencies in ω and u are ≤ κ_ω and κ_u. Then 𝒩 ≤ C(E/v)^{1/2}(1+κ_ω(d/v)^{1/2})^6(1+dκ_u)^3. So a failure with bounded energy needs angular scale ≪ v^{−1/2}, or time scale ≲ d·v^{−1/6}. The second alternative is absent if [S] Theorem 1 holds. Hence "angular scale ≲ v^{−1/2}" alone, as in the task, stays **OUTLINE**.
- *Energy.* The bound by CM holds outside solid angle CM/v ([SW] Theorem 2). One patch has solid angle ~d/v, so it can lie in the exceptional set.

**3.3 The sharp one-ray criterion on incoming cones.** Let a² be the area element along a generator per solid angle, parameter x from C_{u₁}, a(0) = v, a′(0) = −1 (up to O(M/v)), and V = ½|χ̲̂|², a″ = −Va.
> **Theorem 2 [PROVED].** *Let the first zero of a be at ℓ. Then (i) B := sup_{0<x<ℓ}(ℓ−x)∫₀ˣV ≥ ¼(1−ℓ/v). (ii) F := ∫₀^ℓa²V ≥ v²/(4ℓ)−v/2. (iii) ¼ cannot be replaced by a larger number.*

*Proof.*
- (i) Multiply by a and integrate: ∫a′² = −a(0)a′(0)+∫Va² = v+∫Va². The Hardy inequality for functions that vanish at ℓ gives ∫Va² ≤ 4B∫a′². And ∫a′² ≥ v²/ℓ. So 1−4B ≤ v/∫a′² ≤ ℓ/v.
- (ii) Let a(x₀) = v/2. a is concave, so −a′(x₀) ≥ v/(2x₀) ≥ v/(2ℓ). So ∫₀^{x₀}Va ≥ v/(2ℓ)−1. On [0,x₀] a ≥ v/2.
- (iii) Put V = c(ℓ−x)^{−2} up to a small distance from ℓ, then 0, with c > ¼. Then B ≤ c, and a has a zero if the logarithmic length is large. This is [Unc] Theorem 1 (iii), reflected. ∎
(`checks.py`: 2252 random profiles with a focal point. Minimum of 4B/(1−ℓ/v): 1.905. Minimum of F divided by the bound: 4.29.)

**Where it applies.** Under Λ_{R′} ≤ m each cone T_v has a generator that leaves ∂D⁺(B) by affine length m+o(1). There are three possibilities:
- a focal point: Theorem 2 gives scaled shear ≥ ¼ on that ray;
- a crossing of two generators without a focal point: Theorem 2 does **not** apply. In a weak thin lens, focal points come first, since the lens map is a gradient; in general this is not shown;
- a generator that ends in M: Theorem 2 does not apply.

Theorem 1 covers all three together. So the one-ray criterion is not a proof of the lower bound by itself.

---

## 4. Dispersion

**4.1 The class.** (1.1) is scale-invariant if the weights use (s₀²+|x−p|²)^{1/2}. So the theorem holds with the same ε₀ for every center p and every core scale s₀ > 0.
> **Definition.** *A patch (v,ω) is* **weak about one center** *if there is an acausal spacelike U ⊂ M whose data embed isometrically into complete maximal data Σ̂ with (1.1) for some p, s₀, such that the part over P/4 of the strip u₁ ≤ u ≤ u⁺+δ, beyond T_v, lies in the domain of dependence of U in the development of Σ̂.*

No Lorentz frame is preferred, since U is any spacelike set. In words: around **one** point p the scale-invariant size of the field in each dyadic shell is small, and the squares are summable. The core can be as small as one wants.

> **Theorem 3 [PROVED\*, from PRE 2611.36865].** *Assume (H), and let ω₀ be lost at u⁺. For every u₁ and every late v there is a patch near ω₀ that has 𝒩 ≥ ε₁* **and** *is not weak about one center.*

*Proof.* Otherwise, for some v, each patch near ω₀ is good in the sense of Theorem 1 or weak about one center. In the second case the development of Σ̂ is complete with complete outgoing cones. The strip over P/4 lies in D⁺(U), so it is a part of M by uniqueness of the maximal development. On C_{u₁} the decay is that of the regular segment, and F2 carries it over the bounded interval of u. Finitely many patches give a segment beyond u⁺ over a neighborhood of ω₀. Contradiction. ∎

**4.2 Linear peeling, for orientation.** For a wave with fixed smooth radiation field Ξ, 𝒩(v) ≤ K·v^{−1/2} → 0. This agrees with [SV] 3(c). The nonlinear error is controlled by the global theorem on the class above. No separate far-region estimate is needed. Theorem 2405.00735 alone is not sufficient: it stops at the outgoing cone of the core.

**4.3 Ratio → 0.**
> **Corollary [PROVED, given extension of small data from a ball to complete small maximal data].** *Consider balls of own radius S_j with ratio μ_j = S_j^{−1}∫(|∂g|²+|k|²) → 0 and with scale-invariant H^{N}×H^{N−1} norm ≤ A for one N ≥ 6. For large j these balls embed in data with (1.1).*

*Proof.* Interpolation: the intermediate norms are ≤ C·μ^θA^{1−θ}, θ > 0. Sobolev embedding gives the supremum part. ∎
If A = A_j grows, A_j ≤ μ_j^{−β} with a small β is sufficient. The photon rocket's profile is of this type: ratio e^{−2n}, one scale ([SV] 6). So **a vacuum object with the rocket's profile cannot carry a loss.** This makes the heuristic remark in [SV] 6 a statement, given 2611.36865 and the extension of data.

**4.4 What is not covered; first failing line.**

| case | ratio in all balls small? | covered? |
|---|---|---|
| one profile, ratio → 0, bounded regularity at its own scale | yes | yes |
| one center, small shells at all scales, summable squares | yes | yes |
| two or more weak cores of size s₀ at distance D ≫ s₀ | yes | **no:** near the second core \|k\| ~ ε/s₀, and (1.1) about the first permits only ε/D |
| waves of high angular frequency, amplitude a/ν (plane-wave type, [Unc] Proposition 3) | yes, ≤ Ca² | **no:** norms with two or more derivatives grow with ν |
| An–Luk data, small energy on the unit ball | no at small scales in the evolution | no, and these can trap |
| ratio ≥ c in some ball | no | no |

> **First failing line of part (2):** *"mass/size ≤ c in every ball of the past of the patch, at every scale and in every frame, implies that the patch does not cause a loss."*

This is an ε-regularity statement with energy only. ESTABLISHED 5.3 records that weaker scale-invariant smallness does not give regularity: normalized energy at one time, and small flux at every scale for rough data. Under smooth data with the full history it is **OPEN**, neither proved nor refuted. So the "first theorem" of Run 2 in [T3] 6.1 (a ball with mass/radius ≥ c on every late cone) is **not proved**. Theorem 3 is the version that holds.

**4.5 Dichotomy.** Fix c > 0. A patch as in Theorem 3 is
- **strong**, if some ball in its past, in some frame, near T_v, has mass/size ≥ c; or
- **diffuse**, if no ball has this property.

This is exhaustive by definition. The content is that both classes exclude weak one-center concentrations.

---

## 5. Strong objects and the Bondi mass

An object j has own size s_j, Lorentz factor γ_j in the frame of X_R, rest mass m_j ≥ c·s_j, energy e_j = γ_jm_j, and I_j = the set of v at which it lies on T_v inside the strip of retarded length d.

**5.1 On one cone.** [SW] Theorem 2 (a) gives ∫f dω ≤ CM on T_v. So for objects on one T_v with disjoint generators and f-energy ≥ c′γ_js_j each:
 (5.1) Σ_jγ_js_j ≤ CM/c′. [PROVED, given that lower bound for each object]
This bounds the total size, not the number.

**5.2 Kinematics (flat, u = t−r).** Along the object dv/dτ ≤ 2γ_j and du/dτ ≥ 1/(2γ_j). So
- own lifetime ≤ Ks_j gives |I_j| ≤ 2(K+1)γ_js_j;
- an object that lives as long as it is in the strip has |I_j| ≤ 4γ_j²d.

> **Theorem 4 [PROVED].** *Let all strong objects in the strip have own lifetime ≤ Ks_j, energy e_j ≥ cγ_js_j, and*
> **(E)** *Σ_je_j ≤ E over all objects on all late cones.*
> *Then the set of v at which T_v meets a strong object has measure ≤ 2(K+1)E/c. In particular, under (H) there is a set of v of infinite measure on which the bad patches of Theorem 3 are all diffuse.*

*Proof.* Sum |I_j| ≤ 2(K+1)γ_js_j ≤ 2(K+1)e_j/c. ∎

- **When (E) holds.** If a pool of energy ≤ CM feeds all objects, and each object removes at least the fraction η of its energy from the pool for good, then E ≤ CM/η [PROVED]. If energy can be used again without loss, (E) can fail. The energy bound on each single cone does not give (E): waves that move exactly in the direction ω₀ stay in the strip. Backward radiation leaves the strip only after Δv ~ 4γ²d, which is much longer than one lifetime γs if s ≪ γd.
- **Near-critical lumps.** A lump that shrinks through sizes s, s/2, s/4, … has total lifetime ≤ 2Ks. So Theorem 4 applies to it. Only what it leaves behind matters: waves, or a small black hole.

**5.3 Black holes: what mass gives and does not give.**
> **Proposition 5 [PROVED, arithmetic with the kinematics of 5.2].** *Let objects that live forever meet T_v for all late v, with Σγ_jm_j ≤ E. Then Σγ_j² = ∞, there are infinitely many, and inf_jm_j/γ_j = 0. If the γ_j are bounded, inf_jm_j = 0.*

*Proof.* The I_j are bounded and cover a half-line. So there are infinitely many, and Σ4γ_j²d = ∞. If m_j ≥ κγ_j, then Σγ_j² ≤ E/κ. ∎
- So a positive lower bound for the masses would exclude this case. None is known ([SW] 5.3).
- **Mass does not exclude it:** γ_j = 1, m_j = 2^{−j}M, starting at v_j = 4dj. All sums are finite, and every cone is met. This is only arithmetic. It is not a vacuum solution.
- *One* black hole is excluded if its rest mass does not decrease (area law) and γm ≤ M: then γ is bounded and it leaves the strip [HEURISTIC, as [SW] 5.3].
- The area form of the Penrose inequality would bound Σm_j², which is weaker than (5.1).
- For each such black hole all ends can be enclosed by small trapped regions. By Section 2 this is the scenario that M1′ must exclude.

**5.4 Do the black holes make Λ finite?** Only if they obstruct every admissible domain B. By [SW] 3.5 this needs lost directions that are not in one closed hemisphere, at least four. So a failure needs four or more such infinite families (or their diffuse analogs) at the same bounded retarded time. Theorems 1 and 3 hold for each direction lost at the *first* loss; I did not extend them to directions lost later.

**5.5 Genericity.** M1′ may use that the scenario holds on an open set 𝒪. Small late black holes should be very sensitive to perturbation, since m_j → 0. I found no argument. Cauchy stability controls finitely many j only, and the data near x need not lose the tail j → ∞.

---

## 6. What is left

> **M1″ [ASSUMED].** *Let 𝒪 ⊂ X_R be nonempty and open with Λ_{R′} ≤ m on 𝒪, such that for generic x ∈ 𝒪 every singular TIP with compact trace is enclosed at small scales. Then for nonmeagre many x ∈ 𝒪 and some direction ω₀ lost at u⁺ there are u₁ < u⁺ and* **one** *late v such that each patch near ω₀ on T_v has 𝒩 < ε₁ or is weak about one center.*

> **Theorem 5 [PROVED\*].** *M1″ implies M1′.*

*Proof.* If M1′ fails on 𝒪, the hypothesis of M1″ holds, and (H) holds for generic x. The conclusion of M1″ contradicts Theorem 3. ∎

**Is M1″ weaker than M1′?** Not logically. If M1′ holds, no such 𝒪 exists, and M1″ is empty. So they are equivalent, given the inputs of Theorem 3. What becomes smaller is the list of things to exclude. M1″ is false only if, for generic x in an open set, **every** late cone near every direction of first loss carries one of these:
1. **long-lived strong objects:** infinitely many small black holes with inf m_j/γ_j = 0, or regular strong vacuum objects with lifetime/size → ∞ (none is known);
2. **short-lived strong objects without (E):** the same energy concentrates again and again;
3. **diffuse weak waves:** many weak centers, or angular structure ≪ v^{−1/2} without any ball of mass/size ≥ c.

Item 3 has the same type as the estimate (C_σ), creation of high frequency (ESTABLISHED 5.2). I have no derivation of it from (C_σ): (C_σ) speaks about towers at singular ends, and here no singular end exists. For item 1 there is no method.

| part of M1′ | status |
|---|---|
| loss carried by weak one-center concentrations | **excluded** [PROVED\*, needs PRE 2611.36865] |
| loss carried only by short-lived strong objects with (E) | **excluded** [PROVED\*, given (E)] |
| lost directions in one hemisphere (ℋ) | excluded before ([SW] Theorem 1) |
| items 1, 2, 3 | OPEN |

**Count for weak censorship (Definition W), as [T3] 2.9: unchanged.** Three: M1′ (in the form M1″), (C_σ), M4, if Section 2.2 of [T3] holds; otherwise four.

**Next steps.** (a) Write F1, F2. (b) Several weak centers: a stability theorem for data that are small about each of N centers, with constants independent of N, would remove a part of item 3. (c) (E): show that a strong lump gives a fixed fraction of its energy to directions that never return.

---

## 7. Three places where an error is most likely

1. **Theorem 1, step 2 and F1: the rates on C_{u₁}.** Li–Zhu require β = O(r⁻⁴). My first version cut off the conformal metric; this gives only α ~ r⁻⁴ and loses a logarithm in β. The repair is the cutoff of α. *Checked:* all scaled exponents are negative, by exact arithmetic. *Not checked:* F1 and F2 in full. If r⁵α is not bounded up to u⁺, the definition of u⁺ handles it, but then F2 must include this bound. *Holds, conditional on F1, F2.*
2. **Theorem 3: the domain of dependence.** The set U must be large enough that the whole strip to v = ∞ lies in D⁺(U). A compact ball is not sufficient, since it covers only bounded v. So U must reach the known region near C_{u₁} and go to infinity in the patch directions. This is part of the definition. Corollary 4.3 concerns balls only; to use it in Theorem 3 one must join the ball to the nearly flat data near C_{u₁}. *Holds as stated; the joining is standard for small data but not written.* The input is a preprint, and I read its statement, not its proof.
3. **Theorem 4: measure and energy.** Is the energy counted once? The bound CM holds on each cone, not over all cones. So (E) is a hypothesis and cannot be dropped: with reuse, |I_j| ~ γs can repeat without end at fixed γs. The definition of e_j needs a quasilocal mass for a strong ball; (5.1) uses the density f of [SW], for which the lower bound per object is assumed. *Holds with these hypotheses.*

*Other limits.* The kinematics in 5.2 is flat. "Mass/size" is used as a normalized first-derivative energy in 4.3 and as a rest mass in Section 5; the two agree only for weak fields. [SW] Theorem 2 and [W] 8.1 are used as proved there, by AI authors.

---

**M1′: does not close. No assumed lemma is removed; M1′ is reduced to M1″, which is logically equivalent but must exclude fewer scenarios.**

**Plain meaning.** We asked if distant observers can lose their future although every singularity is hidden. Weak lumps of gravity waves around one point spread out and cannot do this. Strong lumps that live only briefly cannot do it either, if they do not recycle their energy. Three dangers remain: an endless series of smaller and smaller black holes far away, brief strong lumps that reuse the same energy, and very finely structured weak waves. The total mass does not forbid the first, because the black holes can become arbitrarily light. The hope that hidden small black holes are harmless is wrong: they are exactly the danger.
**Implication:** the target is narrower, but the same three assumptions are still needed for weak censorship. **Verdict: neutral for the conjecture, good for precision.**
