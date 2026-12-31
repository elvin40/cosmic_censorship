# Referee report and completed proof: towers, Lemma A, Theorem L (TOP_DOWN_3 Section 2.2) (2026-12-31)

One referee (AI), one session. Read: ESTABLISHED, TOP_DOWN_3, UNCERTAINTY, MARGIN, REVIEW_TWO_LINKS 3 to 5, TOP_DOWN_2 Sections 1 to 3 (M1 to M11), COMBINE 2.3 to 3.5 and Sections 5 to 8, TOP_DOWN 7.2 to 7.6, EPS_REGULARITY 1 to 3, 6 to 8, M3A 5 and 9, FULL_WCC_REDUCTION 1 to 4. Script: `review_towers/check.py`, `check.log`.
Labels: **PROVED** (argument here, not refereed), **CITED** (text quoted in Section 6), **OUTLINE**, **NUMERICAL**, **ASSUMED**. [TD3] = TOP_DOWN_3, [TD2] = TOP_DOWN_2, [Mar] = MARGIN, [Comb] = COMBINE, [RTL] = REVIEW_TWO_LINKS, [Red] = FULL_WCC_REDUCTION.

## 0. Result

1. **Lemma A and Theorem L hold after repair**, for σ ≥ 1 with quoted theorems. For ½ < σ < 1 one uniqueness statement is needed that I found quoted only in part (Section 6). For 0 < σ ≤ ½ nothing is proved.
2. **Five lines fail as written.** Each has a repair that adds no hypothesis on the solution:
 - (T5): the start box must contain the whole slice U₀⁺, not only q₀, s₀, and the normal. Otherwise F_n is not shown to be closed.
 - (T1) to (T3): one number n controls the bound, the margins, the diameter, and θ. The conditions then compete. Independent parameters are necessary.
 - (T1): slices of smooth regularity are not a closed class. The slices must have the regularity of the norm.
 - (T4): it can fail for finitely many early j. The start of the tower must be moved.
 - **M4 in the wording of [TD3] 2.3 is too strong.** Its analog is false for the Einstein–scalar field at *hidden* ends (3.6). Add the hypothesis "P is finally unenclosed".
3. **Main risk: (C_σ) is not void.** Every nonflat Kasner vertex has a tower, with every σ (3.1, PROVED). Generic oscillating (Bianchi IX type) ends whose Kasner parameter u is unbounded have **no** tower (3.2, PROVED for the stated class). This does not refute (C_σ), because these ends are enclosed by trapped spheres and (C_σ) speaks only about finally unenclosed ends.
4. **Exact logical place of (C_σ)** (Proposition 4): Theorem L ⇔ (C_σ) ∧ "data that have a finally unenclosed end with a tower are meagre". So (C_σ) is *necessary* for Theorem L. It does not contain M4. It is false only if Theorem L is false.
5. **(C_σ) contains more than a derivative bound.** It also asserts that (a) the past set has bounded width in units of s_j, so the limit set has no flat germ; (b) the end is not a regular point of a Cauchy horizon; (c) domains of dependence are nested with a margin. [TD3] names (c) only.
6. **Count.** Weak censorship (Definition W): **3** assumed statements, M1′, (C_σ), M4 (repaired). Strong censorship, class X: **6**, (C_σ), M4, M6, M7′, M8′, M9. Both: 7.

**Plain meaning.** The new short argument is correct after some corrections. It removes one assumed statement (M3). The statement that remains in its place, (C_σ), is not contradicted by any known example. But it says more than its name suggests.
**Implication:** Section 2.2 of [TD3] can be used in the repaired form. **Verdict: good for the structure, neutral for the conjectures.**

---

## 1. Table of steps

| no. | step of [TD3] | verdict | reason or repair |
|---|---|---|---|
| 1 | (T1), "bounded in H^{2+σ}×H^{1+σ} in at most n harmonic charts of radius 1/n" | **holds after repair** | Compactness up to the boundary of U⁺ and "a limit of balls is a ball" are not clear with charts. Use one parametrization of U⁺ by the ball B̄₂. Harmonic coordinates are not needed, since the bound is assumed and not derived from curvature |
| 2 | (T1), slices "spacelike", regularity not stated; data x smooth | **fails if slices must be smooth** | A limit of slices with bounded norm is only of class C^{2,α} ∩ H^{3+σ}. Permit such slices in the smooth development |
| 3 | (T1) to (T3), one n | **not shown to be consistent** | Slices need radius ≥ C·margin/(1−θ), and 1−θ ≤ C·(existence time for the bound n). With margin 1/n and radius ≤ n this restricts constants, and nothing guarantees a solution, also for exact self-similar ends. Repair: parameters (n,m,θ,ρ), Section 2.1. They are countable, so the category step is not changed |
| 4 | (T2), "the region that the local existence theorem gives" | **holds after repair** | It depends on a gauge. Fix one reduced solution G[h,k] (2.2) |
| 5 | (T4) | **holds after repair** | closed condition. "For all j" is false in Lemma A (i): only for j ≥ j₀. Shift the start |
| 6 | (T5) | **fails** at "q₀, s₀, and the normal … lie in … compact start boxes" | see 2.4 and proof of (iii). Repair: U₀⁺ in the image of a fixed compact set. Countability is proved in Lemma 2; it was asserted |
| 7 | Dependence on choices | **clear after repair** | Slices, scales, and parametrizations are parts of the tower. "x has a tower with parameters 𝐩 in the box β" is an existence statement on M(x), invariant under isometry. No choice enters F |
| 8 | Lemma A, proof 1 (compactness) | **holds after repair** | Rellich on B₂ is correct for every σ > σ′. **Missing:** compactness of the *position* of U_{j+1}⁺ in the development of U_j⁺, that is a bound of the relative boost. Proved here (Lemma 3) |
| 9 | Lemma A (iv) | **holds** | X̂ is a closed subset of a countable product. The shift deletes one factor |
| 10 | "The limit is still vacuum" | **holds** | the limit of G[h_k,k_k] is G[h,k], and the constraints pass to the limit in H²×H¹ already |
| 11 | "Strict inclusions can degenerate in the limit" | **no** | with closed margins and D⁺ of closed sets (Lemma 1 (c)) |
| 12 | Lemma A (iii), "the initial normals are bounded, so U₀ converges to a slice in M(y)" | **fails** | A part of U₀⁺ in M(y_k) can lie to the future of a region in which the y_k become singular for k → ∞. The local theorem at U₀⁺ does not control its past. Repair as in no. 6 |
| 13 | Lemma A (iii), "M(y) contains the region … uniformly in k" | **holds**, proof was missing | persistence of regularity and maximality: Lemma 1 (d) |
| 14 | U_j acausal in the limit | **holds after repair** | limits of acausal sets are achronal. Demand U⁺ achronal (closed), and derive U acausal |
| 15 | Lemma A (ii), "size … comparable to \|w_j\|, also if … more and more boosted" | **true, proof incomplete** | a bound of w_j in the frame of U_j is not proved in the text. Section 2.4 (ii) uses the single step q_{j+1}−q_j |
| 16 | Lemma A (ii), compact trace, TIP | **holds** | |
| 17 | Lemma A (i), compactness of D⁺ for flat data | **holds**, was an outline | needs that U⁺ is simply connected, and that U ⊂ int U⁺. Written in 2.4 (i) |
| 18 | Lemma A (i), which theorem | **clear** | Cauchy stability in H^{s′}, s′ = 2+σ′ > 5/2, over a fixed compact region. **No continuation criterion and no curvature theorem is used** |
| 19 | Theorem L, step 1 | **holds after rewording** | F contains also towers of enclosed ends. One must take the nonmeagre set A of data with a tower of an *unenclosed* end, A ⊂ F (2.6) |
| 20 | Theorem L, step 2: [Comb] 3.1 for towers | **holds** | the "end points" are the towers with their start. (i) and (ii) of "M3 part (d)" follow from Lemma A. The countability facts for one continuous map are proved in 2.5 |
| 21 | Theorem L, step 3 | **holds** | for σ > ½ the convergence is C¹×C⁰. The word "diameter" must mean diameter in the slice |
| 22 | Theorem L, step 4 | **holds with M4 repaired** | |
| 23 | "For 0 < σ ≤ ½ use the theorems of Klainerman–Rodnianski and Smith–Tataru" | **not proved** | see 2.7 |
| 24 | [TD3] 2.5, T-W; 2.6, type 2 | **hold**, given Theorem L | |
| 25 | [TD3] 2.4: given Theorem L, M1′ ⇔ generic censorship in Definition W | **holds** | |

---

## 2. Completed statements and proofs

### 2.1 Definitions
Fix ½ < σ′ < σ (σ ≥ 1 for the quoted theorems) and B_r = open ball of radius r in ℝ³.
**𝒟_n** = pairs (h,k) on B̄₂ that satisfy the vacuum constraints, with n⁻¹δ ≤ h ≤ nδ and ‖h‖_{H^{2+σ}(B₂)}+‖k‖_{H^{1+σ}(B₂)} ≤ n.
*Topology:* H^{2+σ′}×H^{1+σ′}. By Rellich and weak lower semicontinuity 𝒟_n is **compact**, and 𝒟_n ⊂ C^{1,α}×C^{0,α} with compact inclusion, 0 < α < min(σ−½,1).

**Reduced solution.** Extend (h,k) to ℝ³ by a fixed continuous extension that equals (δ,0) for large |x| and keeps h positive (cutoff at a distance that depends on n). Let G = G[h,k] be the solution of the reduced equations in wave gauge with lapse 1 and shift 0 at t = 0, on [0,τ]×ℝ³, τ = τ(n) small. D⁺_G(A) for closed A ⊂ {t = 0}: the points p of the slab such that each past inextendible *timelike* curve from p meets A.

**Parameters** 𝐩 = (n,m,θ,ρ): n, m ∈ ℕ, θ ∈ ℚ∩(0,1), ρ ∈ ℚ∩(1,2).

> **Definition (tower).** *Let M(x) be the maximal development. A 𝐩-tower of x is a sequence s_j = θ^js₀, C² embeddings Φ_j: B̄₂ → M(x), b_j ∈ B̄_ρ, with U_j⁺ = Φ_j(B̄₂), U_j = Φ_j(B̄_ρ), q_j = Φ_j(b_j), such that*
> *(T1) U_j⁺ is spacelike and achronal, and its data, rescaled by s_j and pulled back, are (h_j,k_j) ∈ 𝒟_n;*
> *(T2) Φ_{j+1} = ι_j∘φ_{j+1}, where ι_j is the isometric embedding of Lemma 1 (d) for U_j⁺, φ_{j+1}: B̄₂ → [0,τ]×ℝ³, φ_{j+1}(B̄₂) ⊂ D⁺_{G_j}(B̄_ρ);*
> *(T3) the closed coordinate ball of radius 1/m about φ_{j+1}(b_{j+1}) lies in J⁺_{G_j}((0,b_j));*
> *(T4) ‖Rm(h_j,k_j)‖_{L²(B₂)} ≥ 1/m, Rm = all components of the spacetime curvature, given by the Gauss–Codazzi equations and Ric = 0;*
> *(T5) U₀⁺ and s₀ lie in a start box β (Lemma 2).*

- (T4) is equivalent to the distance condition of [TD3], up to a change of m: Rm: 𝒟_n → L² is continuous, 𝒟_n is compact, and the flat data are the zeros of Rm.
- D⁺ is the true domain of dependence, not one estimated by coordinate speeds. This matters: with crude speeds the Kasner example (3.1) would not be a tower for one n.
- ρ < 2 is close to 2 when θ is close to 1. n does not depend on θ and ρ. This is the repair of no. 3.

### 2.2 Lemma 1 (local theory)
> **(a)** *G[h,k] exists on [0,τ(n)]×ℝ³, is Lorentzian with constants C(n), is vacuum on D⁺_G(B̄₂), and is bounded in C^{1,α}.* **(b)** *(h,k) ↦ G is continuous from 𝒟_n to C¹.* **(c)** *If (h_k,k_k) → (h,k), p_k ∈ D⁺_{G_k}(B̄_ρ), p_k → p, then p ∈ D⁺_G(B̄_ρ). The same holds for J⁺.* **(d)** *Let Φ: B̄₂ → M(x) be a C² spacelike achronal embedding with data in 𝒟_n, x smooth. Then there is a unique isometric embedding ι of int D⁺_G(B̄₂), and so of a neighborhood of D⁺_G(B̄_ρ) in t ≥ 0, into M(x) that extends Φ. Its image lies in D⁺(Φ(B̄₂)).*

*Proof.*
- (a), (b): the classical theorem for quasilinear wave equations in H^s, s = 2+σ > 5/2 (Section 6, [HKM]). The hypotheses are: Lorentzian data in H^s×H^{s−1}, which is (T1). The time depends on n only. The gauge condition propagates in D⁺ of the set where the constraints hold. Continuous dependence in H^{s′}, s′ = 2+σ′ > 5/2, gives C¹.
- (c): If a past timelike curve from p reaches t = 0 outside B̄_ρ, a small change of it does the same for G_k and p_k. J⁺: limit curves.
- (d): U = Φ(int B₂) is acausal (achronal, spacelike, without edge points). Compact parts are parts of Cauchy hypersurfaces of M(x) (Bernal–Sánchez, as in [Mar] 1.3). Glue D⁺_G to M(x) along Φ. The result is a globally hyperbolic vacuum H^s development of x. The maximal development of smooth data does not depend on s (Section 6, [Chr]; integer s > 5/2, so s = 3 and σ ≥ 1). So the glued region is already in M(x). ∎

So (C_σ) with (T1) is strong enough to apply local existence uniformly. **Comparison with the L² curvature theorem.** That theorem has no σ. It needs an asymptotically flat solution with a *maximal* foliation, bounds of ‖Ric‖_{L²}, ‖∇k‖_{L²}, and the volume radius. It gives a time of existence of classical solutions and propagation of higher norms. It gives no continuous dependence and no compactness in the topology of the bound. So it cannot replace (b) here, and at σ = 0 condition (T4) is not closed (curvature can be lost in weak limits).

### 2.3 Start boxes and relative positions
> **Lemma 2 (start boxes) [PROVED].** *Let X be X_R or 𝒟. There are countably many boxes β = (𝒰_β, Z_β), 𝒰_β ⊂ X closed, such that: (1) for y ∈ 𝒰_β a compact set Z_β(y) ⊂ M(y) is given, which depends continuously on y with the metric on a neighborhood of it (C^∞, in coordinates that depend continuously on y); (2) for each x, each compact K ⊂ M(x), and s₀ > 0 there is β with x ∈ int 𝒰_β, K ⊂ int Z_β(x), and s₀ in the compact range of scales of β.*

*Proof.* Each point of M(x) after the initial slice H is exp_z(tN), z ∈ H, N the unit normal, on a longest geodesic to H. The past part is similar; here only J⁺(H) is needed. Let r: X → X_i be the restriction of data to B̄_i ⊂ H. X_i (C^∞ on a compact ball) is separable and metrizable. Let W_i ⊂ X_i×H×ℝ be the set of (y,z,t) for which exp_z(tN) exists in the development of B̄_i. By Cauchy stability W_i is open, and exp is continuous on it with values in the bundle of developments. A subset of a separable metrizable space is Lindelöf. So countably many closed product neighborhoods, on which Cauchy stability holds uniformly, have interiors that cover W_i. A box = a finite union of such neighborhoods for one i, with 𝒰_β the intersection of their data parts, and a range [1/i,i] for s₀. There are countably many finite unions. K is compact, so finitely many cover it. ∎
*Remark.* 𝒟 with weighted norms O(r^{−1}) is not separable. The restriction r removes this problem.

> **Lemma 3 (relative boosts) [PROVED].** *In a tower the φ_{j+1} lie in a compact subset 𝒞(𝐩) of C²(B̄₂).*

*Proof.*
1. *Boost.* Let N_φ be the unit normal of φ(B̄₂) at φ(z), with rapidity β against ∂_t/|∂_t|. An adapted frame F = (e_a,N_φ) along a straight segment from z of h-length ℓ satisfies F′ = (Γ(G)·φ′+Γ(h)+k)F. So F differs from its start value by a Lorentz matrix Λ with |Λ−1| ≤ C(ℓ+∫|φ′|). Suppose e^β is large. Choose a direction in B₂ (possible also at the boundary, since B₂ is convex) with a fixed positive part along the boost direction. As long as ℓ+∫|φ′| ≤ c, c = c(n) small, the height t along the curve changes at the rate ≥ c′e^β, and |φ′| ≤ Ce^β. So the height changes by ≥ c″ before the length in coordinates is c, or the change is ≥ c″e^βℓ for ℓ ≤ c. The height is ≤ τ. Choose τ(n) < c″ at the start. So e^β ≤ C(n).
2. *C^{2,α}.* ∂_a∂_bφ^μ = Γ(h)^c_{ab}∂_cφ^μ−Γ(G)^μ_{αβ}∂_aφ^α∂_bφ^β ± θ-rescaled k_{ab}N^μ. By step 1 ∂φ is bounded. Γ(h), k, Γ(G)∘φ are bounded in C^{0,α} (σ > ½). So φ is bounded in C^{2,α}. Arzelà–Ascoli. ∎

### 2.4 Lemma A
**X̂ = X̂_𝐩** = all sequences ((h_j,k_j),b_j,φ_{j+1})_{j≥0} with (h_j,k_j) ∈ 𝒟_n, (T2) to (T4), and (h_{j+1},k_{j+1}) = the data that φ_{j+1} induces from θ^{−2}G[h_j,k_j]. No datum x and no space M(x) occur here. S = shift.
**F_{𝐩,β}** = {y ∈ 𝒰_β : y has a 𝐩-tower with start in β}. **Γ(y)** = the set of these towers, as elements (Φ₀,s₀,ξ) ∈ 𝒫 := (compact set of starts in β)×X̂.

> **Lemma A [PROVED, given the theorems of Section 6].**
> *(i) If (T1), (T2), (T3) hold for all j and P = ∪I⁻(q_j) is a TIP, then there are m′ and j₀ such that (T4) holds with m′ for j ≥ j₀.*
> *(ii) In a tower q_j has no limit point in M. P is a TIP with compact trace.*
> *(iii) The graph {(y,𝒯): y ∈ 𝒰_β, 𝒯 ∈ Γ(y)} is closed in X×𝒫, and 𝒫 is compact. So F_{𝐩,β} is closed.*
> *(iv) X̂ is a compact metric space, S: X̂ → X̂ is continuous, and the projection 𝒫 → X̂ is continuous.*

*Proof of (iv).* X̂ is a subset of the product of the compact spaces 𝒟_n×B̄_ρ×𝒞(𝐩). (T2), (T3) are closed by Lemma 1 (b), (c); (T4) by continuity of Rm. The relation between stages j and j+1 is closed, since G_k → G in C¹ and φ_k → φ in C². S deletes the first factor.

*Proof of (iii).* Let y_k → y, with towers 𝒯_k.
1. *Start.* Φ₀^k(B̄₂) ⊂ Z_β(y_k). By Lemma 2 these sets and their metrics converge smoothly. As in Lemma 3 a subsequence of Φ₀^k converges in C² to an embedding Φ₀ into Z_β(y) ⊂ M(y). (The boost is bounded because Z_β is compact and the slice contains a rescaled ball of fixed size. Injectivity: the limit is locally spacelike and achronal, see 3; two parameters with one image point would give, by transport along the two sheets, points of the sheets in chronological relation, or two sheets that coincide locally. The second case would give a closed or folded slice. It is excluded since a compact achronal spacelike set is locally a graph over a Cauchy hypersurface, and the C¹ limits of graphs over it are graphs.)
2. *Induction.* Suppose Φ_j^k → Φ_j in C², in regions of M(y_k) that converge smoothly to a region of M(y). By lower semicontinuity (h_j,k_j) ∈ 𝒟_n. Lemma 1 (d) for y gives ι_j into M(y). Its image on D⁺_G(B̄_ρ) is compact in M(y). Cauchy stability for the data y_k → y on this compact set gives smooth convergence of the M(y_k) near it. ι_j^k → ι_j in C¹, because an isometry is determined by its values and derivatives on the slice. So Φ_{j+1}^k = ι_j^k∘φ_{j+1}^k → Φ_{j+1} := ι_j∘φ_{j+1}. (T1) to (T4) pass to the limit. A diagonal subsequence serves all j.
3. *Achronal.* If two points of Φ_j(B̄₂) are joined by a timelike curve in M(y), this curve is compact. So nearby points of Φ_j^k(B̄₂) are joined by a timelike curve in M(y_k). Contradiction. ∎

*Why (T5) of [TD3] is not sufficient.* M(y) contains the *future* of U₀⁺ near it once U₀⁺ ⊂ M(y), by Lemma 1 (d). Nothing gives U₀⁺ ⊂ M(y). For j ≥ 1 the problem does not occur, since U_{j+1}⁺ ⊂ D⁺(U_j).

*Proof of (ii).* Suppose that q_j → q ∈ M for a subsequence. q_j is increasing and M is strongly causal, so the sequence converges. Use a normal coordinate ball O at q with time function T. β_j = rapidity of the normal of U_j⁺ at q_j in O.
1. By (T3) and the bounds of G_j there is a timelike curve in D⁺(U_j) from q_j to q_{j+1} of length ≥ c s_j. The longest geodesic γ_j between them (D⁺(U_j) is globally hyperbolic) has length in [c s_j, C s_j]. Its coordinate length in the slab of G_j is ≤ C, and the Christoffel symbols of G_j are bounded. So the rapidity of γ_j against the normal of U_j at q_j is ≤ C.
2. γ_j lies in J⁺(q_j)∩J⁻(q_{j+1}). This set shrinks to q by strong causality. In O parallel transport changes rapidities by o(1). So T(q_{j+1})−T(q_j) ≥ c e^{β_j−C}s_j. The left side tends to 0. **So e^{β_j}s_j → 0.**
3. A curve in U_j⁺ from q_j has length ≤ C s_j, and |k| ≤ C/s_j. So the normals along it have rapidity ≤ β_j+C as long as the curve is in O. Its coordinate length is ≤ C e^{β_j}s_j → 0. So U_j⁺ ⊂ O for large j.
4. In the frame of U_j⁺ the rescaled curvature is ≤ C s_j²e^{2(β_j+C)}sup_O|Rm| → 0. This contradicts (T4).

So the broken timelike curve through the q_j has no end point, and P is a TIP. q_i ∈ D⁺(U₀) for all i. So P∩H ⊂ J⁻(U₀)∩H, which is compact. ∎

*Proof of (i).* Suppose ‖Rm(h_j,k_j)‖_{L²} → 0 for a subsequence. A further subsequence converges in H^{2+σ′}×H^{1+σ′} to flat data on B̄₂. Let M_∞ be the maximal development of these flat data on B₂ (flat, since Rm = 0 propagates). B₂ is simply connected, so there is a developing map dev: M_∞ → ℝ^{1,3}, a local isometry.
1. **Claim: K := D⁺(B̄_r) is compact in M_∞, for r < 2.**
 - *Injectivity.* For p ∈ D⁺(B̄_r) each point of J⁻(p)∩J⁺(B₂) is exp_p of a causal vector (global hyperbolicity), and dev∘exp_p is affine. So dev is injective on J⁻(p)∩J⁺(B₂).
 - *Height.* The past light rays from p in directions ω and −ω (fixed frame of ℝ^{1,3}) meet dev(B̄_r) at horizontal distances r₁, r₂ from p, equal to the heights. r₁+r₂ ≤ diam dev(B̄_r) ≤ C. So the heights are bounded.
 - *Limits.* Let p_k ∈ K. Let z_k ∈ B̄_r be the point below p_k on the vertical line, z_k → z, heights → H. For t < H the point c(t) = dev-lift of dev(z)+t e₀ is in I⁻(p_k) for large k, so it is in K. Suppose c(t) leaves every compact set as t → H. The footprints J⁻(c(t))∩{slice} increase, and the end points of the null rays in direction ω converge to points z(ω) ∈ B̄_r, by transversality. The closure A of the union is the region bounded by {z(ω)}. dev is injective on A, since dev(z(ω)) lies on the past ray in direction ω from p := dev(z)+He₀. dev is a local homeomorphism, so it is injective on a neighborhood A′ ⊂ B₂ of the compact set A. dev(A′) is a spacelike graph over a neighborhood of the projection of A. So p has a neighborhood in the Minkowski domain of dependence of dev(A′). By maximality of M_∞, c extends to t = H. Contradiction. So p_k converges in M_∞, and the limit is in K, since D⁺ of a compact set is closed.
2. **Stability.** Take ρ < r < 2. By Cauchy stability in H^{2+σ′}×H^{1+σ′} over the compact set J⁻(K) ∩ J⁺(B̄_{r′}), r < r′ < 2 (finitely many local steps of Lemma 1), there are for large j embeddings ψ_j of a neighborhood of K in {t ≥ 0} into M(x), with s_j^{−2}ψ_j\*g → flat metric in C⁰, and ψ_j = Φ_j on the slice. *D⁺(U_j) ⊂ ψ_j(K):* otherwise go along a timelike curve from U_j to a point of D⁺(U_j) outside. It leaves ψ_j(K) at ψ_j(y_j), y_j in the frontier of K, and ψ_j(y_j) ∈ D⁺(U_j). A limit y of the y_j is in the frontier of K, and y ∈ D⁺(B̄_ρ) as in Lemma 1 (c). But D⁺(B̄_ρ) lies in the interior of K = D⁺(B̄_r), because the footprint of points near y stays in B_r. Contradiction.
3. All q_i, i > j, are in D⁺(U_j) ⊂ ψ_j(K), a compact subset of M(x). An increasing chain in a compact set of a strongly causal space converges. So P is not a TIP. Contradiction. ∎

> **Corollary (what a tower excludes) [PROVED].** *Let (T1) to (T3) hold. (1) No subsequence of the rescaled pieces converges to a flat germ. (2) If M is isometrically embedded in a C² spacetime M̂ that is strongly causal at p, then the q_j do not converge to p ∈ M̂.*

*Proof.* (1) is (i). (2) The proof of (ii) uses only a C² metric near q and strong causality. ∎

### 2.5 The stability theorem for one continuous map
[Comb] Theorem 2 was reviewed with the facts on attractors cited. For a continuous map S on a compact metric space 𝒦 they are short.
- For y ∈ 𝒦, ε > 0 let N_ε(y) be the set of end points of ε-chains of length ≥ 1 from y. It is open, and S(closure N_ε(y)) ⊂ N_ε(y). So it defines an attractor A ⊂ N_ε(y) with open basin W(A) ⊃ N_ε(y).
- An attractor is determined by a neighborhood that is a finite union of sets of a countable basis. So there are countably many, A₁, A₂, ….
- If z is chain recurrent and z ∈ W(A), then z ∈ A. So on the chain recurrent set A_k = W(A_k), closed and relatively open.
- If y, z are chain recurrent and not in one component, then for some ε either z ∉ N_ε(y) or y ∉ N_ε(z). The corresponding attractor contains exactly one of them.

> **Theorem 2′ [PROVED].** *Let 𝒪′ ⊂ X be open, 𝒪′ ⊂ F_{𝐩,β}. There is a residual G ⊂ 𝒪′: for x ∈ G, 𝒯 ∈ Γ(x), V a neighborhood in X̂ of the chain component C(𝒯) ⊃ ω(𝒯), and B a neighborhood of 𝒯 in 𝒫, every y near x has 𝒯′ ∈ Γ(y)∩B with ω(𝒯′) ⊂ V.*

*Proof.* As in [Comb] 3.2 with the correction [RTL] 3, step 4. "End point" = 𝒯 ∈ 𝒫 (compact metric); graph closed by Lemma A (iii); germ map = projection 𝒫 → X̂; semiflow = S. Z_{F,j} = {y : some 𝒯 ∈ Γ(y)∩B̄_j has its projection outside W(A_k) for all k ∈ F} is closed, because 𝒫 is compact. The other steps do not change. ∎
So **(i) and (ii) of "M3 part (d)" are properties of the construction**, and not assumptions.

### 2.6 Final statements and Theorem L
Let E = the set of data with a finally unenclosed singular TIP with compact trace ([TD3] 2.1). For a TIP P let "P has a 𝐩-tower" mean P = ∪I⁻(q_j).

> **(C_σ), final form [ASSUMED].** *Let 𝒪 ⊂ X be open and E∩𝒪 nonmeagre. Then for nonmeagre many x ∈ 𝒪 there is a finally unenclosed singular TIP P of x, with compact trace, that satisfies (T1), (T2), (T3) for some 𝐩 = 𝐩(x) and some start.* ((T4) follows by Lemma A (i).)

> **M4, repaired [ASSUMED].** *Let x ∈ X have a **finally unenclosed** singular TIP P with a 𝐩-tower 𝒯 with start in int β. Then there are a neighborhood V of C(𝒯) in X̂_𝐩, a neighborhood B of 𝒯 in 𝒫, and y_k → x in X such that no y_k has a tower 𝒯′ ∈ Γ(y_k)∩B with ω(𝒯′) ⊂ V.* One may assume in addition that x is in a given residual set, and that ω(𝒯) has no hidden germ.

> **Theorem L [PROVED, given (C_σ), M4, and Section 6].** *E is meagre. So for generic data every singular TIP with compact trace is enclosed at small scales.*

*Proof.* Suppose E is not meagre.
1. By (C_σ), Lemma A (i), and Lemma 2 the set ∪_{𝐩,β}A_{𝐩,β} is nonmeagre, A_{𝐩,β} = {x ∈ int 𝒰_β : a finally unenclosed P of x has a 𝐩-tower with start in β}. (Move the start to j₀ and take a β whose interior contains U₀⁺.) The union is countable. So one A = A_{𝐩,β} is nonmeagre. By the Banach category theorem there is a nonempty open 𝒪′ ⊂ 𝒰_β such that A is nonmeagre in every nonempty open subset of 𝒪′. A ⊂ F_{𝐩,β}, which is closed. So 𝒪′ ⊂ F_{𝐩,β}.
2. Theorem 2′ gives G residual in 𝒪′. A∩𝒪′ is nonmeagre, so there is x ∈ A∩G. Let 𝒯 be its tower, of the finally unenclosed P.
3. *(This step justifies the last sentence of M4.)* Suppose a stage-0 element (h,k,b) of ω(𝒯) contains a compact Ω ⊂ B₂ with smooth boundary, θ⁺ < 0 on ∂Ω, b ∈ int Ω. For a sequence j_i → ∞ the data converge in C¹×C⁰. So Ω_i = Φ_{j_i}(Ω) has θ⁺ < 0, q_{j_i} ∈ int Ω_i, and diameter ≤ C s_{j_i} in the slice. After a small smoothing it is a compact part of a smooth Cauchy hypersurface. For each q ∈ P, q_{j_i} ∈ I⁺(q)∩P for large i. So P is enclosed at small scales. Contradiction.
4. M4 at x contradicts Theorem 2′ at x. ∎

> **Proposition 4 (exact place of (C_σ)) [PROVED].** *Let L_t = "the set E_t of data with a finally unenclosed singular TIP with compact trace and a tower is meagre". Then Theorem L ⇔ (C_σ) ∧ L_t.*

*Proof.* If E is meagre, the hypothesis of (C_σ) never holds, and E_t ⊂ E. Conversely, if E is nonmeagre, (C_σ) with 𝒪 = X gives E_t nonmeagre. ∎

- **So (C_σ) is the weakest statement that reduces Theorem L to ends with towers.** It follows from the conclusion, so it is not "too strong" for this purpose. A counterexample to (C_σ) needs an open set 𝒪 in which E is nonmeagre and E_t is meagre. This refutes generic enclosure also.
- *It does not contain M4.* In the sigma model with a stable smooth naked vertex (ledger 3.1) the analog of a tower exists on an open set, if the nearby cones separate. There the analog of (C_σ) holds and L_t is false.
- *(C_σ) for one σ and one σ₁ < σ:* (C_σ) ⇒ (C_{σ₁}).

### 2.7 The range 0 < σ ≤ ½ [not proved]
1. k and the normals are not bounded pointwise by the norm. The proof of Lemma 3 must use ∂∂φ ∈ L^q, q > 3. The trace of Γ(G) on a slice is in H^{1/2+σ} ⊂ L^{3/(1−σ)}, if G is in H^{2+σ} locally in spacetime. So the scaling permits it [OUTLINE].
2. The theorem of math/0109173 bounds the time of existence of classical solutions. Continuous dependence and Cauchy stability in H^{2+σ′} must be quoted from another source. I did not find a statement for local data.
3. Step 3 of Theorem L then needs [Mar] Theorem 1.

**Consequence.** Take σ = 1. Then (C_σ) is a bound of curvature and one derivative of curvature in L², the statement (C) of [TD2] in a form without gauge and with nested slices. The gain "one derivative → any σ > 0" of UNCERTAINTY 0.11 is **not** proved; "→ any σ > ½" depends on the point in Section 6.

---

## 3. Test of (C_σ) on examples

(C_σ) is a statement on generic data. A single solution cannot refute it. The question below is: does the end of the example have a tower?

| example | tower? | level | consequence |
|---|---|---|---|
| **Kasner vertex, nonflat, any exponents** (also those with a past cone that is not smooth) | **yes, every σ** | PROVED (3.1) | (C_σ) does not exclude Kasner-type vertices |
| oscillating ends, u bounded (golden ratio) | yes, if the radius is large enough and the solution stays close to its limit set | OUTLINE: 3.1 and stability on finite log times | |
| **oscillating ends, u unbounded** | **no, for every 𝐩** | PROVED (3.2) | not in the scope of (C_σ), since hidden ([Mar] Corollary 2, given (E)) |
| stiff or FLRW-type scalar ends, all exponents positive | yes (analog with matter) | 3.6 | |
| smooth homothetic or echoing vertex | yes ⇔ a slice family with nested collars exists, 3.3 | PROVED for the stated criterion | true if nearby ingoing cones separate from N at a positive rate |
| Christodoulou's naked scalar solutions, 0 < k² < 1/3 | **no** (analog) | the field is C^{1,e}, e = k²/(1−k²) < ½. The class needs e > ½+σ | rough data; not in the smooth class |
| RSR vacuum solutions | **no** for small κ | metric w^{1+p} across N, p = 2κ/(1−2κ). H^{2+σ} needs p > ½+σ, so for σ > ½ it needs κ > ¼ | not smooth data. No contradiction. It proves that (C_σ) cannot follow from an argument that also holds for rough data |
| plane waves g_ν of UNCERTAINTY 3.1 | no question: smooth, no singular end. n is not uniform in ν | PROVED there | (C_σ) permits n = n(x). The family shows that n is not bounded by strain or by cell numbers. So no local proof exists |
| regular point p of a Cauchy horizon, extension C² and strongly causal at p | **no** | PROVED (Corollary, 2.4) | 3.4 |
| end with a flat germ in the limit set | **no** | PROVED | 3.4 |
| threshold solutions, echoing, smooth | yes if cones separate (W = 1−κ > 0 in the round case) | from ledger 5.7 rates 0.386 to 0.859 | permitted by (C_σ), as required |

### 3.1 Kasner
> **Proposition 5 [PROVED].** *g = −dt²+Σt^{2p_i}dx_i², Σp_i = Σp_i² = 1, all p_i < 1, end point t = 0, x = 0. Let a_i = 1−p_i and U⁺(t) = {Σ(x_i/(Lt^{a_i}))² ≤ 1}, L > √3/min a_i. Then the slices U⁺(θ^js₀), with q_j = (θ^js₀,0), form a tower, for each θ close to 1, with n = n(L), suitable m, ρ, and every σ.*

*Proof.* The homothety t → θt, x_i → θ^{a_i}x_i maps stage j to stage j+1. So one step is sufficient, s₀ = 1. The rescaled data in the coordinates x/L are constant: h = L²δ, k = diag with entries of size |p_i|L². So all norms are finite, for every σ. (T4): the curvature is a nonzero constant. (T3): clear. (T2): a causal curve from t = 1 to t = θ has x_i-displacement y_i with |y_i| ≤ d_i = (1−θ^{a_i})/a_i. So the norm |(x_i/L)| of a point below U⁺(θ) is ≤ max θ^{a_i}+√3max d_i/L = 1−(1−θ)(min a_i−√3/L)+O((1−θ)²) < 1. So U⁺(θ) ⊂ D⁺(B̄_ρ) for ρ < 2 close to 2 (ρ in the units in which U⁺ has radius 2). The time step 1−θ is below τ(n), since n does not depend on θ. ∎
NUMERICAL (`check.log`, null rays by quadrature, support functions): for u = 1, 1.618, 3, 10 and L = 1.2·√3/(1−p₃) the relative margin divided by 1−θ is 0.174, 0.100, 0.040, 0.0047. For L = 0.95/(1−p₃) it is negative (the slice does not contain the past set), as required.

**With one n for bound, margin, and diameter** the same example needs margins ≤ c(1−θ) and 1−θ ≤ τ(n). This is the reason for the independent parameters.

### 3.2 Oscillating ends with unbounded u
> **Proposition 6 [PROVED for the stated class].** *Let P be the end of a spatially homogeneous vacuum solution (types VIII, IX), t = proper time to the singularity along the normals. Suppose that along a sequence t_i → 0 the solutions rescaled by t_i converge, in C² on compact sets around the points of P, to the flat Kasner solution with exponents (0,0,1). Then P has no 𝐩-tower for any 𝐩.*

*Proof.* Suppose there is one. The remaining proper time from q_j is ≥ c s_j by (T3), and ≤ C s_j, because all later q_i are in the sets D⁺(U_j) of rescaled height ≤ C, and the chain is confined to J⁺(q_j)∩P. The longest curve in P from q_j has length between c·t(q_j) and t(q_j). So s_j ≤ C t(q_j). Conversely each point of P after q_j is in D⁺(U_j) (it is in J⁻(q_i) for some i), so c·t(q_j) ≤ C s_j. Take j with t(q_j) nearest to t_i. If the boost of U_j⁺ at q_j against the homogeneous slices is bounded, U_j⁺ stays in a compact part of the rescaled solution, and Rm → 0 there. This contradicts Lemma A (i). If it is unbounded, take a rescaled subsequence near q_j: within a small fixed rescaled radius U_j⁺ is close to a strongly boosted spacelike disc (the normals turn by a bounded amount). So its height function t changes by more than t(q_j) in both directions along the boost, that is, it reaches t = 0 inside M. Contradiction. ∎
- *Existence of such ends:* infinite Kasner sequences with arbitrarily long eras are given by continued fractions with unbounded partial quotients (almost all u₀). Vacuum Bianchi VIII and IX solutions that follow a class of such sequences are constructed in Reiterer–Trubowitz [1005.4908](https://arxiv.org/abs/1005.4908) (abstract read: "a generic class … vacuum spacetimes that exhibit the oscillatory BKL phenomenology"). That their class contains unbounded u, and C² convergence at the long eras, are not checked by me.
- *Simple reason:* P has width s/(1−p₃) = (1+u+u²)s, which is not ≤ C s, while the normalized curvature is ~1/u. (NUMERICAL: |E| = 0.544, 0.500, 0.362, 0.133 at u = 1, 1.618, 3, 10.)
- **Consequence.** "Generic collapse has a tower" is false in the expected picture. (C_σ) survives only because it is restricted to finally unenclosed ends. **Do not weaken this hypothesis.** The form of UNCERTAINTY 6, "singular end with compact trace", with a uniform width ≤ C s, would be false for such ends.

### 3.3 Homothetic vertices
With homothety flow H_λ (scale λ < 1), a tower with s_j = θ^js₀ and U_j⁺ = H_{θ^j}(U⁺) exists if and only if for some compact ball U⁺ ∋ q: H_θ(U⁺) ⊂ int D⁺(U⁺), H_θq ∈ I⁺(q), and the data of U⁺ are in H^{2+σ}×H^{1+σ}. This holds if a neighborhood of P∪N is foliated outside N by incoming cones that move away from N in rescaled variables. If the separation rate is 0 (corrected blueshift rate 1, equality case of ledger 5.7), (T2) with a margin fails in general. Smoothness of N as a surface is not needed (3.1).

### 3.4 Content of (C_σ) that [TD3] does not name
1. **Bounded width and no flat germ.** If an unenclosed end returned to nearly flat states with growing width (as the Taub-type states do), it would have no tower. Its limit set in the old sense would contain flat germs. Earlier, nonflatness in each window was a *consequence* of M2 and M3 (a). Now Lemma A (i) derives it from (T1) to (T3), so a part of the burden is moved into the width bound of (T1). M2 of [TD2] contains the condition "width of P ≤ Cs" also (conventions of [TD2] Section 3), so this is not a new assumption, but it must be written.
2. **Regular points of Cauchy horizons.** These are singular TIPs in the sense of the project (no end point in M). They have no towers. If generic data in 𝒪 had only such finally unenclosed ends, (C_σ) would fail. So (C_σ) contains the exclusion of these ends, unless the same datum has another unenclosed end with a tower, for example the vertex from which the horizon starts. In T-S the pieces with generators imprisoned in a compact set, which [TD2] lists under M8 (ii), are moved into (C_σ) if they are finally unenclosed.
3. **Nested collars**, named in [TD3].
4. **Not contained:** instability, existence of a trapped sphere, any statement on the limit set except "no flat germ".

### 3.5 Is (C_σ) plausible?
- *For all unenclosed ends:* no reason is known, and rough examples show that the smoothness of the data must be used.
- *For generic data:* it is open. It holds for each end with a smooth self-similar or echoing profile and separating cones. It is implied by Theorem L. There is no evidence against it. There is also no method for a proof.
- *It is not a statement only on "ends for which towers exist".* That would be empty. It asserts existence, for nonmeagre many data.

### 3.6 M4 as written in [TD3] 2.3 is too strong
[TD3] assumes of x only "an n-tower whose limit set contains no hidden germ". A tower with small balls can miss the trapped spheres of a *hidden* end.
**Control with matter [PROVED for the exact solution, CITED for stability].** Scalar field FLRW, a = t^{1/3}. Balls of radius R t are nested if and only if R > 3/2. The sphere of radius R t has θ⁺ = (2/R−2/3)/t, so it is trapped if and only if R > 3. For R = 2 the vertex has a tower without hidden germ, and it is hidden. The singularity is stable (Rodnianski–Speck [1407.6298](https://arxiv.org/abs/1407.6298): "stable singularity formation"), and the exponents of nearby solutions stay near 1/3. So the analog of M4 of [TD3] is false there, although nothing is visible. The same defect is possible for vacuum. [TD3] line 158 mentions the size of the balls but does not make it a hypothesis.
**Repair:** "P is finally unenclosed". It costs nothing: step 2 of Theorem L provides it.

---

## 4. Count

| conjecture | assumed statements | number |
|---|---|---|
| weak, Definition W | M1′, (C_σ), M4 repaired | **3** |
| weak, W″ / W′ | M10′, (C_σ), M4 / and M11 | 3 / 4 |
| strong, class X | (C_σ), M4, M6, M7′, M8′, M9 | **6** |
| strong, class C² | without M9 | 5 |
| both, W and class X | | 7 |

- *Honest reading.* (C_σ) is one logical statement (Proposition 4). It contains three parts: regularity bound, bounded width, nested collar. A proof must give all of them. With separate counting of the parts one obtains 5 for weak censorship. No independence of the parts is proved.
- *Compared with the list {M1, M2, M3 (a)–(d), M4}:* M3 (b), (c), (d) are removed by proofs in Section 2. M3 (a) is removed because of the stronger norm. M2 is replaced by a stronger statement. For σ = 1 this is the replacement by statement (C), which [TD2] 2.1 knew; new are the removal of (c), (d), the gauge, and maximal slices.
- The route through M2 in [TD3] 2.2 ("the same tower argument removes (b), (c), (d)") is **not checked**. At σ = 0 the proofs of Lemma 1 (b), Lemma 3, and the closedness of (T4) do not apply. That claim must not be used for the count.

**M3 removed: yes, all parts (a) to (d), on the route (C_σ) with σ ≥ 1 (for ½ < σ < 1: subject to one uniqueness statement); not on the route through M2.**
**Section 2.2 closes after repair. The conjectures do not close: M1′, (C_σ), M4 are assumed.**

---

## 5. Lines of TOP_DOWN_3.md that must change

| line | present | change |
|---|---|---|
| 13 (c), 151 | M4: "an n-tower whose limit set contains no hidden germ" | add "of a finally unenclosed singular TIP". Without this the matter analog is false (3.6) |
| 13 (a), 37 | M3 is not needed if M2 is replaced by (C_σ); "any σ > 0" | add "σ ≥ 1; ½ < σ < 1 subject to a uniqueness statement". Delete "any σ > 0" |
| 86 | (C_σ) makes M3 (a), (b), (c) unnecessary, "correct" | correct for σ as above |
| 101 | "For 0 < σ ≤ ½ use the theorems of …" | delete. Not proved (2.7) |
| 102 to 107 | definition | replace by 2.1: parameters (n,m,θ,ρ); one parametrization; slices of class C²; U⁺ achronal; (T5) contains U₀⁺ |
| 109 | "Different towers for one end are permitted" | add: slices and parametrizations are parts of the tower |
| 111 | (C_σ) | replace by 2.6. Name the bounded width and the exclusion of regular horizon points |
| 113 | (i) "(T4) holds for some n′" | "for j ≥ j₀" |
| 116 to 119 | proofs | replace by 2.2 to 2.4. In 117 the sentence "The initial normals are bounded, so U₀ converges to a slice in M(y)" is false as an inference |
| 124, 125 | steps 1, 2 | use A ⊂ F and Theorem 2′ |
| 133 | "all limits are nonflat, by (T4)" | "by Lemma A (i); the price is the bounded width in (T1)" |
| 141, 142 | price | add items 1 and 2 of 3.4. "(T2) … is the only part of M3 (d) that remains" is correct, but the width bound is a part of the old M2, M3 (a) |
| 143 | V must be understood up to the choice of slices | not necessary: V is a neighborhood of the chain component in X̂, and this component contains the choices that can be reached by small jumps |
| 144 | "until they are reviewed" | reviewed here, after repair |
| 146 | route through M2 removes (b), (c), (d) | mark as not proved |
| 148 | outline of UNCERTAINTY 6 is sound | only for σ as above |
| 158 | assumes large balls | superseded by the hypothesis "finally unenclosed" |
| 182, 205 | M8′ (ii), type 2 | state that finally unenclosed pieces with imprisoned generators are now under (C_σ) |
| 236 to 253 | count "if Section 2.2 holds" | holds after repair; keep 3, 6, 7; add the reading of Section 4 here |
| 261 | definitions of tower and stable | as 2.1; "stable" with the parameters 𝐩 and the box fixed |
| 263 | Problem O | "for a smooth vacuum datum, a stable limit set of a tower **of a finally unenclosed end** cannot exist". As written it is a stronger statement; the matter analog is false for small balls |
| 270 | "RSR solutions with small κ are excluded for every σ > 0" | correct. For σ > ½: all κ ≤ ¼ |
| 388 | plane waves | add: no contradiction, since n depends on x |
| 477 to 481 | Run 1 | done; remove "if and only if (T4) for some n′" or add "for j ≥ j₀" |
| 503 | (C_σ) | add the three parts of Section 4 |
| 515, 516 | not reviewed; places for errors | (1) and (3) hold after repair; (2) is part of (C_σ). New first place: Section 7 here |

UNCERTAINTY 0.11 and Section 6: Proposition 5 is proved only for σ as above, and (C_σ) there lacks the restriction to unenclosed ends in the sense of [TD3] 2.1; "visible, or case (2a)" is sufficient for this purpose.

---

## 6. Published statements used

- **[HKM]** Hughes, Kato, Marsden, Arch. Rational Mech. Anal. 63 (1977) 273. The original was not opened. As quoted in math/0109173 (TeX read): *"Considered the reduced equation … subject to the initial conditions … for some s > 5/2. Then there exists a time interval [0,T] and unique (Lorentz metric) solution … with T depending only on the size of the norm ‖∂g_{μν}(0)‖_{H^{s−1}}."* Continuous dependence: part of "well-posed" in the title and in the summary of the paper (search extract); standard, not quoted from the text.
- As quoted in 1204.1767, Theorem "Classical local existence" (TeX read): data *"(g,k) ∈ H^s_loc × H^{s−1}_loc with s > 5/2. Then there exists a unique (up to an isometry) globally hyperbolic development"*, with the footnote that uniqueness at the same regularity is due to Planchon–Rodnianski.
- **[Chr]** Chruściel [1112.5779](https://arxiv.org/abs/1112.5779) (TeX read): existence and uniqueness of maximal globally hyperbolic vacuum developments for *"ℕ ∋ s > n/2+1"*, and *"(M,g) is independent of s for s > n/2+1"*. He adds that there is *"little doubt"* that real s is possible. **This is the reason for σ ≥ 1.** For ½ < σ < 1 Lemma 1 (d) needs that the maximal development of smooth data is maximal also in the class H^{2+σ}. I expect it from persistence of regularity, and I did not find the sentence.
- **Klainerman–Rodnianski** [math/0109173](https://arxiv.org/abs/math/0109173): *"the time T of existence depends in fact only on the size of the norm ‖∂g_{μν}(0)‖_{H^{s−1}}, for any fixed s > 2"*, for classical solutions, with the footnote that uniqueness for the Einstein equations needs one more derivative.
- **L² curvature theorem** [1204.1767](https://arxiv.org/abs/1204.1767), main theorem: *"an asymptotically flat solution … together with a maximal foliation"*, time and bounds depend on ‖Ric‖_{L²}, ‖∇k‖_{L²}, r_vol(Σ₀,1). Not used here.
- Bernal–Sánchez gr-qc/0512095: as in [Mar] 1.3, not opened again.

## 7. Places where an error is most likely, and what was not checked
1. Lemma 1 (d): gluing of D⁺_G to M(x) along a C² slice, and the use of [Chr] for data on a hypersurface that is not smooth. For σ = 1 the induced data are in H³×H², which is the class of the quoted theorem.
2. Lemma 3, step 1: uniform constants for the order of choices (c(n), then τ(n)).
3. Lemma A (iii), step 1, injectivity of the limit embedding: short argument, written only in words.
4. Proposition 6: the case of unbounded boost, and its hypothesis for the published solutions.
5. Not checked: Smith–Tataru; all project files that are quoted through [TD3]; the claim that threshold or echoing vacuum solutions exist; Theorem A and Proposition 3.2 of [Red] (reviewed elsewhere). No search for prior work on the tower construction was made. No claim of novelty.
