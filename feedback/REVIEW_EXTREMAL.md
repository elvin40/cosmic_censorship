# Referee report on EXTREMAL.md

31 December 2026. One referee (AI). Context read: ESTABLISHED.md (1.1–1.3, 6.2, 6.3), DEGENERATE.md. Checks: `review_extremal/check.py`, `check.log`.
[E] = EXTREMAL.md, [Deg] = DEGENERATE.md. [R] = I read the passage in the source. Units G = c = 1.

## 0. Decision

| claim | verdict |
|---|---|
| (1) Theorem B, horizon data | **holds after a small repair** (corner compatibility). The content is modest: the extremal set is thin because (M,a) is a coordinate of the data space |
| (2) Criterion, Propositions 1, 2 | **holds**, after two small repairs (invariant mass; choice of the slice). Not circular. It covers one final hole only. The mechanism is in print: Reiris, arXiv:1311.3156 (not cited in [E]) |
| (3) Theorem A | **holds as an outline**. Step 5 is correct: the linear gain in area is real. But the class ℰ_ex contains only data that send **no radiation at all** to null infinity |
| (4) Statement (R) | **must be withdrawn as the remaining statement.** Its analog in the neutral scalar model is **false**, by Theorem IV(1) of arXiv:2603.10378. In vacuum it is incompatible with one radiating extremal datum. (R′) gives no reduction for the same reason |
| "A1 not needed" | true as logic (ℰ ⊂ closure(𝒪) is sufficient). At radiating extremal data it needs the Bondi-mass set 𝒪_B, whose openness is not proved |

**Implication:** the area argument is correct, but it proves thinness only for a small part of the extremal set, and the proposed bridge to the rest does not exist. **Verdict: good for the criterion and Theorem A; bad for the reduction to (R).**

---

## 1. The criterion (Propositions 1 and 2)

### 1.1 Proposition 1: holds
- Kerr area: 8πM(M+√(M²−a²)); at |a| = M it is 8πM². Confirmed (check 1). For fixed M_f, A_f > 8πM_f² if and only if the state is subextremal.
- **Area theorem.** Chruściel–Delay–Galloway–Howard, Theorem 1.1 [R]. Let 𝓗 be a black hole event horizon in a smooth spacetime. One of these must hold:
  a) globally hyperbolic, with a conformal completion with "𝓗-regular" scri, and the null energy condition on I⁻(scri);
  b) "the generators of 𝓗 are future complete and the null energy condition holds on 𝓗";
  c) a globally hyperbolic conformal completion, with the null energy condition on I⁻(scri).
  For achronal spacelike C² hypersurfaces with S₁ ⊂ J⁻(S₂) the area of S₂ is at least that of S₁. No separate predictability assumption, and no piecewise smoothness.
- *Which case applies.* [E] does not say. Use b): if the horizon settles to Kerr, the generators are complete. This should be added to (E1). For data of finite regularity (Czimek) the theorem is stated for smooth metrics. There the horizon part that is used is smooth, so this does no harm to Theorem A.
- *Monotonicity up to the final state:* correct. Each section lies in the past of a late section, since the sections are compact.

### 1.2 Proposition 2: the trapped surface step is correct
The concern was: a trapped surface has no general area relation to the event horizon. This is right in general, and it can fail badly. Hexagon 2612.05468 (abstract read) claims vacuum data with an outermost marginally outer trapped surface of area above (21/20)·16πM². [E] does not use such a relation. It uses condition (b):
- E = BH∩Σ_T together with a collar of S. With ν the outward unit normal of the mean-convex foliation, ∫_E div ν = ∫_{∂E}⟨ν,n⟩ − Area(S) ≥ 0. So Area(∂E) ≥ Area(S). The signs are right.
- So S is outward minimizing, and *every* set that contains S, in particular BH∩Σ_T, has at least its area. **Condition (b) cannot be dropped.**
- *Repair 1 (regularity of ∂E).* "Lipschitz hypersurface, so finite perimeter" is not a proof: a Lipschitz function can have a bad level set. Move Σ_T slightly. (a)–(c) are open conditions, and almost every level is good by the coarea formula. Proposition 3.4 of the paper above also gives rectifiability of the section.
- Openness: correct. M_ADM is continuous on constraint-satisfying weighted data, and the mean curvature perturbation is o(1/r).

### 1.3 The mass: a needed repair
[E] notes that the Bondi *energy* tends to M_f cosh χ, with χ the recoil boost. But it then claims "𝒮 ⊂ 𝒪_B" with lim M_B = M_f. **This fails for a hole with recoil.** One needs 1+√(1−a²/M²) > cosh²χ. For a/M = 0.99, χ = 0.5 the ratio A/(8πE²) is 0.897 (check 5).
*Repair:* use the invariant mass m = √(E²−|P|²), both for ADM and for Bondi. The emitted four-momentum is future causal. By the reversed triangle inequality m is nonincreasing in retarded time, and its limit is M_f. Then M_f ≤ m_B(u) ≤ m_ADM ≤ M_ADM, and 𝒮 ⊂ 𝒪_B holds as claimed (for late settling as assumed there).

### 1.4 Is (E3) circular?
No. M_f ≤ M_ADM concerns mass only. The conclusion |a_f| < M_f comes from the area. But the definition restricts the theorem. The reduction in [Deg] needs (N): *every* end with zero surface gravity. ℰ omits:
1. **Several final holes.** This is a real gap, not a formality. The criterion bounds the component that encloses S. A small extremal hole next to a larger hole is not seen: with masses 0.1 (extremal) and 0.9 (Schwarzschild) the total area is 1.63·8πM_ADM² (check 7). No mass bound for *one component* in terms of data is available. A small pulse into the small hole does not help, because M_ADM is much larger than its mass.
2. Ends that settle to extremal Kerr near the horizon while complete null infinity, or settling up to null infinity, is not known. There M_f ≤ M_ADM needs a proof. The Penrose inequality, if it were known, gives only M_f² ≤ 2M_ADM², which is not sufficient.

So "data not in ℰ" is weaker than (N). [E] 1.1 mentions item 1 but the decision table does not. **It must be in the table.**

### 1.5 𝒪_B can be made much closer to a theorem
[E] asks for continuity of the Bondi mass at finite u. Less is sufficient:
- Only **upper semicontinuity** is needed, because (c) has the form Area(S) > 8πm_B(u)².
- P_B(u) = P_ADM − (1/8π)∫|N|²(1,ω) up to normalization of the news N. If N depends on the data only *weakly* continuously for finite u, then Fatou's lemma shows that the emitted density can only drop in the limit. With 1.3, m_B(u) is upper semicontinuous.
- So the input is: (W) null infinity exists up to retarded time u for nearby data, and the news depends weakly continuously on the data. I know no reference in this form. Status: CONDITIONAL on (W), expected.
- Σ_T need not lie to the future of the cut. Area(S) ≤ A_∞ = 8πM_f² ≤ 8πm_B(u)² for extremal data, whatever the position of the cut.

---

## 2. Theorem A

### 2.1 The central question: how can the area gain be linear in ε?
By Raychaudhuri the area change *across the pulse* is O(ε²). [E] does not claim otherwise. The linear gain has another source: at extremality A = 8πM²+8πM√(M²−a²), and √ of an O(ε²) quantity is O(ε). Geometrically:
1. The surface r = M+εx in extremal Kerr has θ_out = O(ε²), because |H|² = g^{rr}(∂_r log √D)² ∝ (r−M)² (check 2), with θ_in ≠ 0.
2. Its area is 8πM²+8πMxε (check 1: c₁ = 8πM > 0).
3. The pulse contributes −ε²F to θ_out. So it makes a surface trapped at distance *of order ε* outside the old horizon.
4. The new event horizon lies outside this surface already *before* the pulse arrives. It is fixed teleologically.

*Independent exact check.* Extremal Reissner–Nordström plus neutral ingoing null dust of mass βε² (check 3): g^{rr}(1+εx) = ε²(x²−2β) exactly, so trapped for x < √(2β). The area minus 4πM_final² is 8πxε+O(ε²). The event horizon is at distance 1.415ε after the pulse and 1.396ε at 20M before it (ε = 10⁻³, β = 1) (check 4). **So no coefficient comparison at second order is needed. The first-order gain is correct.**

### 2.2 Line by line
| step | verdict |
|---|---|
| 1. perturbation, gluing | holds. Compactly supported solutions of the linearized constraints have zero pairing with all Killing data, so δM = δJ = 0 at first order. The support is outside the hole at r₀. The parameters (M_ε,a_ε) may be superextremal by O(ε²); this is harmless, since only M_ADM = M+O(ε²) is used |
| 2. finite time | holds. No uniformity in T is used. Note that the usual Kerr coordinate v has a spacelike gradient off the axis, so the optical function named there is needed; or take r₀ large |
| 3. θ on 𝓗_ε | holds. 𝓗_ε starts from an *unperturbed* section, where θ = σ = 0. Then σ = O(ε), θ = O(ε²) |
| 4. F ≢ 0 | holds. Cleaner proof: the linearized Ψ₀ is gauge invariant on Kerr, and on the horizon ∂_vσ₁ = −Ψ₀ (κ₊ = 0). A packet with Ψ₀ ≠ 0 at one point of the horizon gives F ≢ 0 |
| **5. no first-order term** | **holds.** The first-order terms are (i) displacement by a constant εx: zero, since ∂_rθ_out = 0 at r = M; (ii) change of the metric at r = M: this is δθ of 𝓗_ε, zero by step 3, in the gauge 𝓗_ε = {r = M}. At second order: cx² (background), qx (mixed), −F, and 𝓛g. 𝓛 is the stability operator; it annihilates constants (∂_r normalization). Its adjoint kernel ψ₀ is positive. The choice of small x, then g by the Fredholm alternative, is correct |
| 6. area | holds: ∂_rD > 0 for r ≥ M, and the first-order metric term vanishes, because sections of 𝓗_ε have area 8πM²+O(ε²) |
| 7. foliation | holds: ⟨H,ν⟩ = dr(ν)∂_r log √D > 0 up to and including r = M on a horizon-penetrating slice |
| 8. topology | holds: ℰ_ex ⊂ ∂𝒪, and the boundary of an open set is closed and nowhere dense |

The level "PROVED, OUTLINE" is right. What must still be written: smooth dependence on ε of the glued data, and the packet construction.

### 2.3 What ℰ_ex contains: the main objection
By definition, {v ≥ v₁} of the exterior is exactly Kerr. Every point close to null infinity has v ≥ v₁. **So the news vanishes on all of null infinity, and M_ADM = M_f: the hole emits nothing to infinity at any time.** The sources agree:
- Czimek, Theorem 13.3 and its proof [R]: Σ far out is a Kerr slice, and "this gives the full late Kerr ingoing region in D(Σ) and the complete Kerr 𝓘⁺". Theorem 13.3(iii): "𝓜 contains a full extremal Kerr exterior and its future horizon beyond a finite ingoing optical level. After a sufficiently late Cauchy level, the whole escaping region and the whole event horizon are the corresponding Kerr regions."
- Kehle–Unger, 2211.15742, introduction, remark after the first figure [R]: the examples are "isometric to extremal Reissner–Nordström for all sufficiently late advanced times and all retarded times to the past of the event horizon, in particular near spatial infinity".

So both constructions do satisfy the hypothesis (Kehle–Unger for the charged scalar analog). They do not contain a radiating example. (Kehle–Unger add that a scattering argument could make their examples subextremal near i⁰. Such data would not be in ℰ_ex.)

*Consequence.* Under (W), the set {news ≡ 0} is closed. If its interior is empty, which is expected, ℰ_ex is nowhere dense for that trivial reason. The nontrivial content of Theorem A is the other half: 𝒪 comes arbitrarily close to these data.

### 2.4 Extension that I would accept
Let **ℰ′_ex** = data in ℰ whose exterior is exactly extremal Kerr in {v ≥ v₁, u ≥ u₁}, so arbitrary radiation is allowed before u₁. Steps 3–6 use only the region near the horizon and are unchanged. The far end changes: the pulse meets the radiation, so m_B(u₁) = M+εℓ(h)+O(ε²), with ℓ linear in h. Replace h by −h if ℓ(h) > 0. F is quadratic, so it is unaffected. Then Area(S) − 8πm_B(u₁)² ≥ c₁xε+O(ε²) > 0. Use slices that reach null infinity after u₁, since outgoing radiation of finite amplitude can destroy mean convexity on asymptotically flat slices. Result: ℰ′_ex ⊂ closure(𝒪_B). CONDITIONAL on (W), and OUTLINE.

---

## 3. Statement (R)

### 3.1 The analog is false in the neutral scalar model
Model: Einstein–Maxwell–neutral scalar field, spherical symmetry, near Reissner–Nordström. [E] uses it as a control.
1. Theorem IV(1) of 2603.10378 [R]: with H₀[φ] = lim_{v→∞} Yψ on the horizon, the sets 𝔥_h = {H₀ = h} form a C¹ foliation of the extremal leaf, and the complement of 𝔥₀ in the extremal leaf "is open and dense" in that leaf.
2. If the exterior with its horizon is exactly extremal Reissner–Nordström after finite advanced time, then ψ = 0 for r ≥ M there. So Yψ = 0 on the late horizon, and H₀ = 0.
3. So all data of type ℰ_ex, **and also of type ℰ′_ex**, lie in the closed set 𝔥₀. Their closure misses an open dense part of the extremal set.

This refutes (R) in the model, by a published statement (a preprint), and without any use of null infinity. The set covered by Theorem A there has codimension at least two in the data space.

### 3.2 The cited linear theorem does not support (R)
[E] derives density from the bijection in 1910.07975. The norm of 𝓔_{n;Σ₀} is, in the authors' words, "a *degenerate* higher-order energy space" [R]. The Aretakis charge ∂_r(rφ)|_{r=M} is not continuous in it. In C¹ up to the horizon the charge is continuous and conserved, and it is zero for solutions that vanish late. So density fails in every topology that controls one transversal derivative. The topology of X does this: the horizon section is at finite time, so C^k data norms transport to it by Cauchy stability. [E] says only "The norms are not those of X". This is the point where the inference fails. Also, C_c^∞ data at null infinity *do* radiate. So the linear theorem speaks about ℰ′_ex, not about ℰ_ex.

### 3.3 Vacuum
> **Lemma (CONDITIONAL on (W)).** *If d ∈ closure(ℰ_ex), then the news of d vanishes identically and m_B(u) = m_ADM for all u.*

*Proof.* The news of each approximating datum is zero. Weak limits of zero are zero. ∎

So (R) says that no extremal hole ever radiates to infinity. No example of a radiating extremal vacuum hole is a theorem, so this does not refute (R) unconditionally. But (R) is not a reasonable target. For (R) with ℰ′_ex the obstruction is 3.1: any late-time coefficient that is continuous in X and nonzero at some extremal datum excludes density. For axisymmetric perturbations of extremal Kerr the conserved Aretakis charges are such coefficients at the linear level.

### 3.4 (R′)
Suppose ℰ_K contains an open set U. By 3.3, after shrinking, U contains no datum of closure(ℰ_ex), if zero news has empty interior. Then (R′) only says "U meets 𝒪 or contains a datum outside ∪ℰ_K", that is, U is not a set of bad data. This is the statement to be proved. **No reduction.**

*Proposition 4 itself* is acceptable as an outline (the limit surface {r = M} bounds the past of null infinity, because chronological relations are open). One warning: it asks for decay of derivatives up to a fixed order. Transversal derivatives at an extremal horizon do not decay generically. So ∪ℰ_K misses the expected generic extremal data, unless only tangential derivatives are required.

### 3.5 Is (R) strictly weaker than decay on extremal Kerr?
No. The two are not comparable. Decay does not imply (R); in the model decay is a theorem and (R) is false. (R) does not imply decay either.

### 3.6 Section 4.1 of [E]
The condition η_n ≪ ε_n² is stated correctly. It excludes the expected tails, as [E] says. This remains the correct description of the obstacle: **the pulse must be compared with the remaining radiation of the hole.** This comparison, and not (R), is the open statement. In direct form: *ℰ ⊂ closure(𝒪_B)*.

---

## 4. Theorem B

- **Lemma 3 holds.** φ′(v) = ½∫_v^∞ e^{−κ(v′−v)}|σ|²φ solves φ″ = κφ′−½|σ|²φ. The kernel of the Volterra equation is bounded by ½(v′−v)|σ|² for all κ ≥ 0. ∫v|σ|² < ∞ needs |∂_vh| ≲ v^{−s} with s > 1, which holds. Dominated convergence gives continuity at κ = 0, uniformly in v. The torsion equation has no κ term when κ is constant on H. The author's numbers (0.048 to 0.0004) are consistent.
- **Repair (corner).** y contains the conformal class on the ingoing cone. At the corner it must agree with γ̂(v₀), which depends on (M,a,h). So x_n = (M+1/n,±M,h,y) is not admissible with the *same* y. Parametrize y relative to the corner value. Then all statements hold.
- (M,a) ↦ r₊ is only Hölder-½ at |a| = M. Continuity is sufficient here.
- *Class too narrow.* The condition includes i = 0: |h| ≲ v^{−s}, s > 1. Expected decay on the extremal Kerr horizon is v^{−1/2} for nonaxisymmetric perturbations. Lemma 3 needs only the condition on ∂_vh together with h → 0. Weaken it.
- *Meaning.* "Extremal" here means that the prescribed limit has |a| = M. It is not derived from an evolution. H is not shown to be the event horizon of a spacetime with a null infinity, and x_n does not come from Cauchy data near those of x. Thinness is then immediate, as [E] itself says. Part 3 has constants that degenerate as n → ∞, correctly stated.
- *Strong censorship in this class* still needs the unwritten step of [E] 3.2 (the pulse changes the earlier horizon). The entry "A1, A2 close" is right; "strong censorship for horizon data" is not closed.

---

## 5. What I would sign

> **S1.** Let d be vacuum data with complete null infinity and one final hole that settles to Kerr(M_f,a_f), with complete horizon generators, section areas tending to the Kerr area, and M_f ≤ m_ADM. If some spacelike slice contains an outer trapped surface S that bounds a mean-convex foliation of the exterior, with Area(S) > 8πm_ADM², then |a_f| < M_f. The set 𝒪 of data with such a slice is open. *Inputs:* the area theorem, case b); Cauchy stability; continuity of the ADM four-momentum. **PROVED.**

> **S2.** ℰ_ex, the data whose exterior is exactly extremal Kerr after a finite advanced time and which therefore send no radiation to infinity, lies in ∂𝒪, so it is nowhere dense. *Inputs:* Corvino–Schoen and Chruściel–Delay gluing; Cauchy stability for finite time; Raychaudhuri; S1. **PROVED, OUTLINE.** Nonempty by Czimek (PREPRINT), in H^s×H^{s−1}, 5/2 < s < 7/2.

> **S3.** ℰ′_ex ⊂ closure(𝒪_B). **OUTLINE, CONDITIONAL on (W).**

> **S4.** In the space 𝒟_char of horizon data with prescribed limit, {|a| = M} is closed and nowhere dense, with convergence of (γ,θ,ζ) uniform up to κ = 0. **PROVED** (with the corner repair).

| item | decision |
|---|---|
| extremal item, horizon formulation | **closes** (S4), as a statement on prescribed limits |
| A1 no longer needed | **closes as logic** for ℰ with one final hole. For radiating extremal data it is conditional on (W). Does not close for several final holes |
| Cauchy formulation modulo (R) | **does not close.** The implication (R) ⇒ thin is correct, but (R) is false in the model and should not be used. Open statement: ℰ ⊂ closure(𝒪_B), plus the case of several holes |

**Changes that I request in EXTREMAL.md:** remove (R), (R′), Corollary 5 as "the remaining statement"; state in 0.3 that ℰ_ex has no radiation; add the several-holes restriction to Section 6; use invariant masses; cite Reiris; correct 4.2 (linear analog). In ESTABLISHED.md do **not** add "remaining statement (R)".

---

## 6. Prior work

| source | relation |
|---|---|
| **Reiris, "Instability of the extreme Kerr–Newman black-holes", arXiv:1311.3156** (Ann. Henri Poincaré) [R, theorem and proof] | **Same mechanism, 2013.** Small electrovacuum perturbations of extremal Reissner–Nordström data contain a marginally outer trapped surface; it is a barrier for the event horizon; each separating surface has area > 4π; the area theorem of Chruściel et al. then excludes decay to any extremal Kerr–Newman hole. "one should be able to prove that there are arbitrarily small perturbations of any EKN that cannot decay in any way into an EKN black-hole". Differences: he uses conserved Q and J = 0 instead of the total mass, time-symmetric data, exact extremal background, and states no open set. [E] is new, as far as I found, in the use of M_ADM, the openness of 𝒪, the finite-time pulse, and dynamical vacuum data. **[E] must cite this paper** |
| 2603.10378, Theorems I–IV [R in part] | in the neutral scalar model the extremal set is a C¹ hypersurface. Stronger than thinness, model only |
| 2606.29956 (Fang–Giorgi–Wan, abstract) | first decay for scalar waves without symmetry on rotating extremal holes (slowly rotating extremal Kerr–Newman). Not cited in [E] or [Deg] |
| Zenodo 25398891 (Yao, 19 December 2026; abstract and introduction) | CLAIMS boundedness and decay for scalar waves and linearized vacuum gravity on **extremal Kerr**, all azimuthal modes: τ⁻¹ on exterior shells, τ^{−1/2} on the horizon. Not refereed, not checked. If correct, "no decay result on extremal Kerr exists" in [Deg] 0.7 is out of date at the linear level |
| 2602.11256 (search summary only) | states that generic charged perturbations of extremal holes lead to subextremal holes; details deferred |
| Hexagon 2612.05468 (Tanaka, abstract) | marginally outer trapped surfaces alone give no area bound; condition (b) is needed |

*Channels.* arXiv (4 queries), web search (6), Hexagon search page (6 queries: extremal Kerr, black hole, censorship, area), Zenodo (6 queries), GitHub (3): no paper with an open set defined by area against total mass, and no genericity theorem for extremal holes in vacuum. Physics Commons: no reachable site found. Forward citations of Reiris: blocked by a rate limit, **not checked**. No priority claim is safe before that check.

## 7. Not checked
Czimek's proof; the proofs in 2603.10378; the packet and gluing details of Theorem A, steps 1 and 4; (W); the outline 4.1 with its reference to SLAB_INPUTS Lemma 4, which REVIEW_SLAB.md found to fail as written at its error estimate.
