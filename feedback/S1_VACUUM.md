# S1 in vacuum: the bound (6.1'), what the news controls, and a weaker statement that is sufficient (2026-12-31)

One author (AI), no second reader. Script: `s1_vacuum/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, from named theorems); **OUTLINE** (all steps stated, routine parts not written); **CITED** [R] = read at the source, [M] = from memory; **NUMERICAL**; **HEURISTIC**; **OPEN**.
Notation of S1_SCRI.md ([S]), S1_CONFORMAL.md ([C]), FULL_WCC_REDUCTION.md ([W]). Ξ = rχ̲̂ (news at null infinity 𝓘), d = u*−u₁, F(ω) = ∫|Ξ|²du over the strip, cells of [C] 5.1: λ = (v/d)^{1/2}, s = (vd)^{1/2}, angular radius (d/v)^{1/2} (constants ε₀ omitted). TIP = terminal indecomposable past set.

## 0. Results

**S1 in vacuum: does not close.** (6.1') is not proved and not refuted.

| no. | statement | level |
|---|---|---|
| 0.1 | Which component is dangerous: Ψ₀ (incoming) is enlarged by the outward boost, Ψ₄ (outgoing) is reduced. Violation of (6.1') needs \|Ψ_n\| ≥ c·d^{−n/2}v^{n/2−2} | PROVED (weights) |
| 0.2 | (a) Far data g−δ = O(r^{−q}) contribute v^{−q} to the scaled curvature. This is small for every q > 0. The critical rate is q = 0. This source closes for q > 1/2 | scaling PROVED; closure by cited theorems |
| 0.3 | (b) **The L² bound of the news is not sufficient, also without derivatives.** All linear and quadratic sources of Ψ₀,…,Ψ₃ have exactly the same weight in a cell, so no power of v is gained. The mass controls only the mean over a cell, by E/v | PROVED (weights); insufficiency PROVED from a published theorem |
| 0.4 | **Proposition 1.** If T_v has no focal point, its scaled shear flux is ≤ 8 for every generator. No energy bound and no derivative is used | PROVED |
| 0.5 | **Proposition 2.** With bounded energy E, the generators with scaled flux ≥ ε fill a transverse area ≤ E·d/ε at distance v, independent of v | PROVED |
| 0.6 | **Theorem 3.** With bounded energy on T_v, S1 holds if ‖∇^kΞ‖_{L²} ≤ c·v^{3k/5} for one k ≥ 5 along one sequence v_j → ∞. A failure needs angular scales ≲ v^{−3/5} (before: v^{−1/2}) | OUTLINE, from Theorem 2 of [S] |
| 0.7 | **Theorem 4.** No nonflat solution that is self-similar (continuous or discrete) about a point of 𝓘 has a finite Bondi momentum. This closes the "smaller problem" in [S] 6.4 | PROVED, for the class in Section 5 |
| 0.8 | **Theorem 5. S1 can be replaced by a weaker statement S1° in the reduction [W].** S1° counts the affine lifetime of incoming light rays, not regularity of 𝓘. The photon rocket violates S1 but not S1° | implication PROVED; rocket: OUTLINE and NUMERICAL |
| 0.9 | S1° can fail only if there are infinitely many different singular ends, arbitrarily far out and all hidden, or incomplete rays that run to infinity | PROVED (Prop. 6) |

**Implication:** the item stays open, but the project needs less than S1. A failure of S1 without singularities can be harmless for weak censorship.
**Verdict: mixed.** Good: 0.6 to 0.9. Bad: the main new possibility of the task, mass loss plus the criterion without derivatives, fails (0.3).

---

## 1. Prior work

| channel | result |
|---|---|
| INSPIRE, forward citations: 1406.0048 (14), 1502.06257 (1), 2405.00735 (13), 2104.14948 (4), all titles read | no continuation criterion at 𝓘, no use of mass loss to bound curvature |
| web (4 searches; one names Physics Commons and Hexagon) | nothing on the question. 2209.00090: interior criterion in constant mean curvature foliation (extract) |
| Zenodo (2 queries), GitHub (1) | no evidence: one Zenodo query failed, the other matched loosely; GitHub hits not relevant by title |

Physics Commons and Hexagon were not opened directly. Absence is weak evidence. **No novelty claim.**

Statements used:
- **Li–Zhu 1406.0048, main theorem [R]:** "there exists an ε > 0 depends on 𝒪₀, 𝓡₀, 𝓡̲₀ and a global optical function u such that the solution of vacuum Einstein equations exists in a global double null foliation 0 ≤ u̲ < +∞, 0 ≤ u ≤ ε."
- **Li–Zhu 1502.06257 [R: abstract]:** the same "when the data is assumed to decay slower, like that in Bieri's work".
- **Shen 2405.00735 [R: Definition, main theorem]:** (s,q)-asymptotically flat means g = δ+o(r^{−(s−1)/2}), k = o(r^{−(s+1)/2}), 1 ≤ s < 3. For s = 1 and small data outside K: "the outgoing cones C_u are complete for all u ≤ u₀".
- **Chruściel–Jezierski–Łęski gr-qc/0307109, Theorems on positivity [R]:** for a complete hypersurface with a hyperboloidal end (their regularity) and dominant energy, "p_μ is timelike future directed or vanishes, in the following sense: p₀ ≥ √Σp_i². Further, equality holds if and only if there exists a ∇-covariantly constant spinor field". A vacuum version is stated also.
- **Ashtekar–Horowitz, Phys. Lett. A 89 (1982) [title and search extract]:** the Bondi momentum of an isolated system cannot be null.

---

## 2. The complete proof with assumed lemmas

Suppose u* < ∞ and there is no visible TIP with compact trace.
1. Each T_v is regular up to u* ([W] 8.1, with the repair in REVIEW_WCC_REDUCTIONS 5.2). **PROVED.**
2. Data on C_{u₁} are small in all cells for v ≥ V(u₁). **PROVED** (Section 3a).
3. *Lemma E.* For some sequence v_j → ∞, energy through T_{v_j}∩[u₁,u*) is ≤ E. **OPEN.** For [u₁,u₂], u₂ < u*, it holds for v ≥ V(u₂), by mass loss and positivity. The limits need not commute.
4. *Lemma D.* On the same sequence, ‖∇^kΞ‖_{L²} ≤ c·v_j^{3k/5} for one k ≥ 5. **OPEN. S1 depends mainly on this lemma.**
5. E and D exclude both alternatives in Theorem 2 of [S] (Theorem 3 here). So 𝓘 extends beyond u*. Contradiction. **OUTLINE.**

Lemma D is the current minimal form of (6.1'): a bound against transfer to fine angular scales, not a smallness statement.

---

## 3. Where a concentration can come from

**Weights.** e₃′ = λ^{−1}e₃, e₄′ = λe₄. So Ψ_n′ = λ^{2−n}Ψ_n, and s²Ψ_n′ = d^{n/2}v^{2−n/2}Ψ_n.

| component | meaning | violation of (6.1') needs |
|---|---|---|
| Ψ₀ = α | incoming radiation | \|α\| ≥ c·v^{−2} |
| Ψ₁ = β | | c·d^{−1/2}v^{−3/2} |
| Ψ₂ = ρ,σ | mass, frame dragging | c·d^{−1}v^{−1} |
| Ψ₃ = β̲ | angular derivative of news | c·d^{−3/2}v^{−1/2} |
| Ψ₄ = α̲ | outgoing radiation | c·d^{−2}, that is \|∂_uΞ\| ≥ c·v/d² |

Outgoing radiation is redshifted for these observers. Incoming radiation at late advanced time is blueshifted. But α cannot be large alone: by the hierarchy below it is produced inside the strip from Ψ₁,…,Ψ₄, with equal weights.

**(a) The initial data.** g−δ ~ r^{−q} gives α ~ v^{−2−q} on C_{u₁}, so scaled size v^{−q}. The other components give v^{−q} or less. Every q > 0 is sufficient, and q = 0 is critical.
- Exterior region (early u₁): Shen treats even the borderline s = 1, that is q = 0 with o(1), and small weighted norms.
- Later u₁ and continuation: Li–Zhu 1502.06257 has the decay of Bieri, q = 1/2. The Bondi mass, used in Lemma E, also needs about q ≥ 1/2.
- **So (a) closes for X_R and for q > 1/2 with derivatives** (all known inputs apply). For 0 < q ≤ 1/2 only the scaling is favorable.

**(b) Nonlinear production in the strip.** Leading coefficients Ψ_n⁰ = lim r^{5−n}Ψ_n [M]:
 Ψ₄⁰ = −∂_uN̄, Ψ₃⁰ = −ðN̄, ∂_uΨ₂⁰ = ðΨ₃⁰+σ⁰Ψ₄⁰, ∂_uΨ₁⁰ = ðΨ₂⁰+2σ⁰Ψ₃⁰, ∂_uΨ₀⁰ = ðΨ₁⁰+3σ⁰Ψ₂⁰.
Put n′ = dN/v, the news in cell units. Then ð ~ (v/d)^{1/2}, σ⁰ ~ v·n′, ∂_u ~ 1/d.
> **Weights [PROVED, `checks.py` part 1].** *In a cell every linear term has scaled size n′ and every quadratic term has scaled size n′², for all n = 0,…,4. No factor of v remains.*

So the source is small only if n′ is. What the mass gives:
- *Mean over a cell:* d·v^{−2}·⟨F⟩ = E_P/v, with E_P the energy in the patch. The part of ρ from ∫|N|² has scaled mean ≤ E/v → 0. This is good.
- *Pointwise:* let a wave have scale ℓ < 1 in cell units and energy E/v. Then its curvature is up to ℓ^{−5/2}(E/v)^{1/2} (Bernstein). This is ≥ c if ℓ ≲ (E/v)^{1/5}.
> **The L² bound does not imply (6.1').** *Vacuum counterexample to the local implication [PROVED from An–Luk 1409.6270, as used in CRITICAL_REG Prop. 1]:* on a unit region the normalized energy can be as small as one wants at every scale, while a trapped surface forms.

So neither the null structure (ESTABLISHED 5.4) nor the removal of derivatives in [C] helps here: a bounded L² norm of n′ is below the critical level. An estimate in one cell that uses only energy is impossible in vacuum too. The history of the solution, back to regular data on a fixed T_V, must be used.

**(c) The interior.** For fixed V the data on T_V are smooth up to u*, hence bounded. In the *linear* theory this is sufficient: the scaled norm satisfies K(Mv) ≤ CM^{−1/2}K(v) ([C] 5.1, step 4), so K → 0. In the nonlinear theory it is not sufficient. The bounded data must also be small in units of V at one V: K(V) ≤ ε. K(V) is finite for each V, with no bound known as V → ∞. **A fixed solution gives finiteness, not smallness.** The proposal "(c) contributes a bounded amount, so it is harmless" is therefore incorrect as an argument.

---

## 4. What holds automatically, and Theorem 3

> **Proposition 1 [PROVED].** *Let Ric(X,X) ≥ 0 for null X. Let a generator of T_v be without focal point on [u₁,u₂], affine parameter u, area element decreasing at u₁. With d′ = u₂−u₁:* d′∫_{u₁}^{(u₁+u₂)/2}(|χ̲̂|²+Ric(L̲,L̲))du ≤ 8.

*Proof.* Let a² be the area element, m the midpoint. a″ = −½(|χ̲̂|²+Ric)a ≤ 0 and a > 0. Concavity gives a(m) ≥ a(u₁)/2 and −a′(m) ≤ a(m)/(u₂−m) ≤ 2a(u₁)/d′. On the first half a ≥ a(u₁)/2. So ½·(a(u₁)/2)·∫ ≤ −a′(m) ≤ 2a(u₁)/d′. ∎ (Random tests: maximum 3.07.)

- d·∫|χ̲̂|²du = d·F/v² is exactly the scaled flux that enters condition (2.2) of [S] after the boost, without derivatives. So for each u₂ < u* and v ≥ V(u₂) it is **bounded by a universal constant on every generator**, on the first half of the interval, and similarly on dyadic intervals toward u₂. It is not small.
- This uses no mass. It holds also for the rocket, as long as the cones have no focal point.

> **Proposition 2 [PROVED].** *Let ∫F dω ≤ E. Then the set {ω : d·F(ω)/v² ≥ ε} has measure ≤ E·d/(εv²), so transverse area ≤ E·d/ε at distance v.*

*Proof.* Chebyshev. ∎ A cell has transverse area ~vd. So the bad part is a fraction ≤ E/(εv) of one cell.

> **Theorem 3 [OUTLINE, from Theorem 2 of [S]].** *Vacuum, x ∈ X_R, no visible TIP with compact trace, u* < ∞. For every u₁ < u*, k ≥ 5, E, there is c > 0 such that the following is impossible: for a sequence v_j → ∞ the energy through T_{v_j}∩[u₁,u*) is ≤ E and* ‖∇^k_ωΞ‖_{L²([u₁,u*)×S²)} ≤ c·v_j^{3k/5}.

*Proof.* In the unit patch let f = Ξ in scaled variables. Then ‖∇^if‖ = v^{−1/2}(d/v)^{i/2}‖∇^iΞ‖_{L²}, by [S] 3.1. So ‖f‖ ≤ (E/v)^{1/2}. Gagliardo–Nirenberg on the patch: ‖∇⁵f‖ ≤ C‖f‖^{1−5/k}‖∇^kf‖^{5/k}+C‖f‖. This is ≤ ε if ‖∇^kf‖ ≤ c(v/E)^{(k−5)/10}. In original variables the exponent of v is (k+1)/2+(k−5)/10 = 3k/5. So both alternatives of (3.1) in [S] fail for large v_j. ∎
- For k = 5 this is [S]. For large k it says: *angular scales larger than C·v^{−3/5}, transverse size C·v^{2/5}, are harmless.*
- If the energy is allowed to grow like v^{1−η}, the same proof gives exponent k/2+½+η(k−5)/10. So a slow growth in Lemma E is acceptable.
- *Limit of the method:* a version of [S] with minimal angular regularity would give the scale v^{−1}, transverse size O(1), as in Proposition 2. A compact object of energy M has rest mass ≤ M(d/v)^{1/2} and lies below this limit. So better interpolation alone cannot prove S1.

---

## 5. Theorem 4: no self-similar loss at a point of null infinity

**Class.** φ is a diffeomorphism of (M,g) with φ*g = e^{−2σ}g, σ > 0 (one map, so discrete self-similarity is included). 𝓘 is regular on a segment that contains cuts S, φ(S), φ²(S),…. φ acts on 𝓘 by a conformal Bondi–Metzner–Sachs map whose Lorentz part is a boost of rapidity b > 0 toward ω₀, possibly with a rotation about the axis. φ(S) lies to the future of S. Each cut bounds a complete hypersurface that satisfies the hypotheses of the positivity theorem.
*Kinematics.* Toward ω₀, retarded time scales by e^{−σ−b} and advanced time by e^{−σ+b}. If b < σ, the flow contracts to a point at finite distance: the usual vertex. **A self-similar object reaches 𝓘 exactly if b ≥ σ** (for b = σ with a translation in v; flat model −2u∂_u−x_⊥∂_⊥+c∂_v).

> **Theorem 4 [PROVED in this class].** *If b ≥ σ and the dominant energy condition holds, then the Bondi momentum is zero, and the domains of dependence of these hypersurfaces are flat.*

*Proof.* Let P(S) be the momentum, p₊ = E+P_z, z = ω₀. The momentum does not depend on supertranslations of the frame.
1. *Scaling:* masses scale like lengths, so p₊(φ(S)) = e^{b−σ}p₊(S) ≥ p₊(S), since P is future causal.
2. *Loss:* the flux of p₊ is c∫(1+cosθ)(|N|²+matter) ≥ 0, so p₊(φ(S)) ≤ p₊(S).
3. *b > σ:* p₊ = 0. So P is null or zero.
4. *b = σ:* the flux is zero, so N = 0 for θ ≠ π, by continuity everywhere, and P(φ(S)) = P(S). But p₋ scales by e^{−2σ} and P_⊥ by e^{−σ} (with a rotation). So p₋ = 0, P_⊥ = 0. P is null or zero.
5. Equality in the positivity theorem gives a parallel spinor. A nonzero null P is excluded (Ashtekar–Horowitz). If P = 0, the Witten argument gives a parallel spinor for each asymptotic value, so the curvature vanishes. ∎

- *Why the rocket is no contradiction:* its mass is ~e^{−3n} and its radius ~e^{−n}. So mass/radius ~ e^{−2n} → 0. It is not self-similar. ESTABLISHED 4.2 is respected: energy arguments exclude the self-similar case only.
- *Limit of the theorem:* a rescaled limit at (u*,ω₀) can have infinite momentum, or no self-similar limit exists. So this does not prove S1.
- *Consequence for a compact accelerating object [HEURISTIC]:* p₊ = m·e^{n} decreases strictly, since real beams have positive width. A **vacuum** object that keeps mass/radius ≥ ε and changes on time ~m then reaches only v ~ Σe^{n}m < ∞. To reach 𝓘 it must live much longer than its own size, with lifetime/size → ∞. Only black holes are expected to do this. A failure then needs an infinite cascade of new objects.

---

## 6. The photon rocket: where matter fails

| step | rocket |
|---|---|
| Lemma E | holds, total energy ≤ m₀ |
| Propositions 1, 2 | hold (null energy condition, mass) |
| Theorem 4 | holds, the rocket is not in the class |
| Lemma D | **fails:** transverse size ~v^{−1}, far below v^{2/5} |
| tame estimate in [C] 5.1, step 3 | **fails:** ∇·Riem = derivatives of T, not controlled by curvature |
| linear decay K(Mv) ≤ CM^{−1/2}K(v) | **fails:** a body does not disperse |

**Exact place of the vacuum equations.** In units of its own radius the rocket has potential m/R ~ e^{−2n} → 0, with all derivatives, on one scale. In vacuum, data on a slice that are small in this sense give a global dispersing solution (stability of Minkowski space). So a vacuum object with the rocket's profile spreads after a time ~R. Matter keeps it together. *Vacuum enters through dispersion of weak concentrations.* It excludes weak long-lived objects. It does not exclude strong objects (m/R ≥ ε), and these are the open case.

---

## 7. S1 is stronger than what censorship needs

**7.1 Definition.** Let B, B₀, C₀⁺, B_R, X be as in [W] 1.2. γ_z = the future null geodesic from z ∈ ∂B with tangent T−N, *maximal in M*, not stopped at focal points. L_B(x) = infimum over z of its affine length after C₀⁺. Λ°_R = sup{L_B : B ⊃ B_R}, Λ° = lim_{R→∞}Λ°_R. Complete° means Λ° = ∞. This counts the whole lifetime of rays, as Shlapentokh-Rothman's Definition 1.2 does, with Christodoulou's quantifier (one B for each length). This is version 1.2.2 in REVIEW_WCC_REDUCTIONS.
Relations: u* ≤ Λ ≤ Λ°.

> **S1°.** *If Λ°(x) < ∞, then x has a visible TIP with compact trace.*

S1 implies S1°, since Λ° < ∞ gives u* < ∞. The converse is not expected (7.4).

> **Theorem 5 [PROVED].** *(X1)–(X3), S1°, and S\* (with Λ° in place of Λ) imply Λ° = ∞ on a residual set of data.*

*Proof.*
1. {Λ°_R > A} is open: if L_B(x₀) > A′ > A, the segments of length A′ form a compact set in M. By Cauchy stability they exist up to length A″ ∈ (A,A′) for data near x₀. (This is simpler than Lemma 2.1 of [W]. Focal points need no treatment.) So Theorem A and Corollary 2.2 of [W] hold with Λ°.
2. Let x be in the set F of [W], formed with Λ°, and x′_k → x, δ as in S\*. Suppose Λ°(x′_k) < Λ°(x)+δ. S1° gives a visible TIP Q of x′_k with compact trace. Q lies in ∪_{u₁<u*}I⁻(W(u₁)), and u*(x′_k) ≤ Λ°(x′_k) < Λ°(x)+δ. So S\* applies to Q: it meets an outer trapped enclosure Ω. By Proposition 3.2 of [W], Ω∩𝓘(x′_k) = ∅. Contradiction.
3. So Λ°(x′_k) ≥ Λ°(x)+δ for infinitely many k. Corollary 2.2 excludes this. ∎

**7.2 What is lost.** The conclusion is for Λ°, not for C99Q's Λ. A bounded Λ with Λ° = ∞ means only that every incoming cone develops focal points early, while light rays live long. Regular 𝓘 for all time is also not obtained.

> **Proposition 6 [PROVED].** *If Λ°(x) = A < ∞ and there is no visible TIP with compact trace, then there are B_j → ∞ and z_j ∈ ∂B_j such that γ_{z_j} is future inextendible in M, with length ≤ A+1/j after C₀⁺. The TIPs P_j = I⁻(γ_{z_j}) satisfy one of these for infinitely many j: (i) compact trace; then P_j is not visible, and infinitely many P_j are different; (ii) noncompact trace: the ray leaves every compact set in finite affine length.*

*Proof.* L_{B_j} ≤ A. The lifetime is lower semicontinuous on the compact set ∂B_j, so its infimum is attained at some z_j. The length is finite, so the ray is inextendible. (i) The closure of the trace of P_j contains z_j → ∞. So one P with compact trace occurs for finitely many j only. "Not visible" is the hypothesis. ∎

**7.3 Meaning.** One hidden singularity, or finitely many, cannot violate S1°. A regular self-accelerating object cannot violate it either, unless it makes rays incomplete.

**7.4 The rocket.** It has no TIP with compact trace, so only (ii) is possible.
- *Rays are complete [OUTLINE].* Let E be the lab energy. The metric perturbation (2M/r)k⊗k is ≤ C·m₀/R₀ in the lab frame, since M/r ≤ C(m₀/R₀)e^{−2n} and |k| ≤ 2e^{n}. So dt/d(affine) ≤ CE, and bounded E gives infinite affine length. In units of R(τ) the body is nearly static with potential ~e^{−2n}. One passage changes log E by O(m₀/R₀), and later passages are summable. This last step is not written in detail.
- *[NUMERICAL]* Rays from balls of radius c = 20, 50, 100 through and near the body (closest approach 0.6 to 5.7 body radii) reach affine length 20c. E stays between 0.98 and 1.01 of its initial value (`checks.py`, part 4b).
- So the rocket violates S1 and, at this level of evidence, satisfies S1°. **The photon rocket is an obstruction to S1, not to the reduction.**

**7.5 S1° is not soft either [HEURISTIC].** A rocket that drops infinitely many small clumps, each of which later collapses, has black holes that cross every late incoming cone at bounded affine length, with finite total energy. This is case (i). So for general matter S1° also needs more than energy. In vacuum the missing statement is: *smooth compact data do not produce infinitely many separate black holes, or incomplete rays, that approach 𝓘 within a bounded retarded time.*

---

## 8. Consequences

| item | effect |
|---|---|
| Completeness under (T), (L) of TRAPPED_TO_SCRI | If S1 holds, (L) is not needed: (T) excludes visible TIPs in W (Proposition 4 there), so u* = ∞, and Theorem 6 follows with its assumptions (A1)–(A4). Now (L) can be replaced by Lemmas E and D along one sequence of cones. (T) with S1° gives Λ° = ∞ directly |
| SLAB_CAUCHY (settling for data with r^{−1} tails) | **no help.** S1 concerns finite u and gives no decay as u → ∞. It would supply only the precondition that 𝓘 exists for all u |
| NECK2 (shear integrable in normalized time) | **no help.** That estimate concerns a bounded region near a horizon at finite v. S1 concerns v → ∞. The common point is only the type of difficulty: L² flux is known and a stronger norm is needed |
| [W], Theorem B | S1 can be replaced by S1° if the project accepts Λ° as the definition of completeness |
| Extremal case | statement (W) in REVIEW_EXTREMAL is about existence of 𝓘 and continuity of the news for nearby data. S1 gives existence at most, not continuity |

**First failing line:** Lemma D of Section 2, together with Lemma E. For the weaker route: exclusion of (i) and (ii) in Proposition 6.
**Next step in reach:** Lemma E (energy through T_v∩[u₁,u*) for finite v), by a Witten-type identity on T_v. It has no critical obstacle that I can see. It would make Theorem 3 depend on Lemma D only.

---

## 9. Three places where an error is most likely

1. **Normalization of the scaled energy (Sections 3, 4).** Direct: d·F/v², mean over a cell of angular area d/v, gives E_P/v. By boost: energy E/λ divided by s gives E/(λs) = E/v. Both agree, and they agree with (3.1) of [S]. *Holds.*
2. **Theorem 4, signs and cuts.** For b = σ the flow is not contracting near −ω₀: there only a translation acts. So "φ(S) to the future of S" is a hypothesis. It holds in the flat model for cuts of light cones of points on the orbit, if c > 0. The momentum flux has no term linear in N for l ≤ 1. *Holds in the stated class.* Points for a second reader: regularity of the hypersurfaces in the positivity theorem; the null case, for which I read only the title and an extract.
3. **Theorem 5, step 2.** S\* refers to TIPs in the past of W(u₁) with u₁ < min(u*, Λ+δ). It is needed that u* ≤ Λ°. This follows from (R4) in [W] and ℓ_B ≤ L_B. *Holds.* Visibility in S1° is defined by regular segments, as in [W], so Proposition 3.2 applies.

*Other limits.* Theorem 3 depends on Theorems 1 and 2 of [S], which are outlines without a second reader. The equations for Ψ_n⁰ are from memory; only their weights are checked. The rocket has no field equations for its matter.

**S1 in vacuum: does not close.**

**Plain meaning.** The energy that a system can radiate does not stop gravity from concentrating in very narrow directions far away. So the loss of null infinity without a singularity is still not excluded. Two things are new. First, such a loss cannot repeat itself exactly on smaller and smaller scales, because momentum would not be conserved. Second, the censorship argument does not need regular null infinity. It needs only that light rays from far away live long, and the known matter counterexample does not violate this.
