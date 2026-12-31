# Top-down proofs of weak and strong censorship, fourth version (2026-12-31)

One author (AI), no second reader. This file is a consolidation and replaces TOP_DOWN_2.md and TOP_DOWN_3.md. A reader does not need them.
Vacuum, Λ = 0, 3+1 dimensions, smooth data, no symmetry, unless a line says otherwise.

**Neither conjecture is proved.**

**Marks**

| mark | meaning |
|---|---|
| [LEAN name] | the abstract statement builds in Lean 4 (axioms `propext`, `Classical.choice`, `Quot.sound`). Its hypotheses about gravity are not checked in Lean |
| [LEAN-X name] | type-checked in `review_reverse/Exit.lean` against the library, not a part of the library |
| [REV file; review] | project proof, read by one AI referee; repairs included |
| [PROJ file] | project proof by one author, no review. **A gain with this mark is "claimed"** |
| [OUT file] | outline |
| [PUB id], [PRE id] | published; unrefereed preprint. Not opened for this file |
| [NUM], [FORMAL], [HEUR], [MODEL] | numerical; formal series; heuristic; proved in a stated model only |
| [ASSUMED] | assumed statement of Section 3 |
| [HERE] | new in this file, **not reviewed** |

"Reviewed" never means refereed by a human expert.

---

## 0. Result in short

1. **Weak censorship** (Definition W) follows from three assumed statements: M1′, (C_σ), M4′. The logic between them and the conclusion is checked in Lean.
2. **Strong censorship** (continuous metric, L²_loc connection) follows from five listed statements, seven by parts: (C_σ), M4′, M6°, M7″, M8\*(i), (Enc), M8\*(iii).
3. **The definition of "enclosed" is repaired** (1.4): an enclosure must lie in a slice of bounded geometry of small size. All persistence theorems and the Lean chain stay valid with a changed instance [HERE, not reviewed].
4. **What the last runs moved.** (C_σ) is reduced near good limit sets to compactness at one order plus loss of frequency (claimed). M4′ asks for one exit from the limit set, at one datum. M1′ is reduced in the list of dangers to long-lived strong objects and creation of high frequency.
5. **The count did not fall in content** since version 3 (Section 4).
6. **Center of the problem:** solutions of moderate strength at every scale (Section 5). No method is known.

---

## 1. Definitions

### 1.1 Data spaces and genericity
Generic = the exceptional set is meagre. X denotes X_R or 𝒟.

| space | content |
|---|---|
| X_R | smooth vacuum data on ℝ³, equal to a slice of a Kerr metric outside the ball B_R, C^∞ topology (with the repairs of REVIEW_WCC_REDUCTIONS 2.4). Used for weak censorship |
| 𝒟 | weighted smooth data, h−h₀ = O(r^{−1}), k = O(r^{−2}) with derivatives; or closed Σ, C^∞ topology. Used for strong censorship |
| 𝒟_w, w = 3+ε₀ | Kerr plus tails of rate r^{−s}, all s < w. **Meagre in 𝒟** [REV SLAB_CAUCHY Lemma 8; REVIEW_TWO_LINKS] |
| 𝒟^{(ς)}, ½ < ς < 1 | tails o(r^{−ς}). An alternative to 𝒟 [PROJ SETTLING_SLOW]. 𝒟 is meagre in it, so results do not transfer |

M(x) = maximal development of x, Σ = the data slice. X_R and 𝒟 are Baire spaces with Cauchy stability on compact regions.

### 1.2 Complete future null infinity
- **Definition W** (Christodoulou 1999). C₀⁺ = an early outgoing cone. For each A > 0 there is a domain B ⊃ B₀ on Σ such that each null generator of the boundary of the domain of dependence of B has affine length ≥ A after C₀⁺. A generator counts until it leaves this boundary. Functional: Λ_R(x) = sup over B ⊃ B_R of the least length; complete if Λ_R(x) = ∞ for all R. *Variant Λ°:* the whole affine lifetime counts; Λ ≤ Λ°.
- **Definition W′** (per direction, Shlapentokh-Rothman). A(s,ω) = maximal affine length of the incoming null geodesic from parameter s on the generator ω of C₀⁺. Complete: lim_{s→∞}A(s,ω) = ∞ for every ω. **Version W″:** limsup in place of lim.
- *Differences.* The good sets for W and W″ are countable intersections of open sets, so there "generic" equals "dense" [REV FULL_WCC_REDUCTION, REVIEW_WCC_REDUCTIONS]. For W′ this fails in general. Λ and Λ° do not detect a loss that is confined to one hemisphere of directions [PROJ S1_WEAK Theorem 1]. W′ and W″ count one direction. No implication between W and W′ is proved.

### 1.3 Ends
- **TIP** = I⁻(η), η a future inextendible causal curve in M(x). Its trace is its intersection with Σ. The word "singular" adds nothing and is deleted ([REVIEW_REVERSE 1.2, REVIEW_STRONG 1.1]).
- **Near TIP:** the trace is relatively compact **and** sup_P d(Σ,·) < ∞, d = time separation. Without the second condition (C_σ) is false for some closed Σ: complete expanding vacuum universes near a rigid hyperbolic quotient [PROJ REVIEW_STRONG Proposition A, proof in the referee report, given PUB gr-qc/0303045]. An end with a tower is near (REVIEW_STRONG 1.2). For x ∈ X_R points of the inner horizon of a settled hole have unbounded trace, so they are not near.
- **Visible TIP:** contained in the past of a regular segment of null infinity over some open set of directions.

### 1.4 Enclosures: the defect and the repair [HERE, not reviewed]

**The defect** (REVIEW_STRONG Lemma B). Version 3 used "outer trapped regions Ω of diameter < ε", with the diameter measured in the slice of Ω. Wrinkling of the slice makes this diameter arbitrarily small, with ∂Ω unchanged. So "enclosed at arbitrarily small scales" meant only "enclosed late, by some region of any size".

**Three candidates that do not repair it.**
- *Area of ∂Ω.* In a one-ended collapse with Schwarzschild exterior let S = S_{u,v}, r < 2M. Along the outgoing cone of S the expansion stays negative and r decreases to 0. Each section of this cone is again trapped, it bounds a region that contains a given interior point a of the first region, and its area tends to 0. So small area does not mean a small region [HERE].
- *Radius of the smallest coordinate ball in tower charts.* It is not defined for an end without tower. Then E below, and so (C_σ), cannot be formulated.
- *"There is one n for all scales"* (version B of REVIEW_STRONG 1.4). It has content. But "unenclosed" then reads "for each n there is m", and E is no longer shown to be a countable union of closed sets. The category arguments of REVERSE_ORDER and REVIEW_REVERSE are lost.

**The repair.** Fix the function ν(s) = log log log(1/s) for small s, ν(s) = 0 for other s (unit of length fixed). Any function that tends to ∞ and is at most this one can be used.
> **Definition 1.** *An **enclosure of scale s** in M(x) is a pair (Φ,Ω): Φ: B̄₂ ⊂ ℝ³ → M(x)∩I⁺(Σ) a C² spacelike embedding with acausal image, Ω ⊂ B₂ compact with smooth boundary. (h,k) = induced metric and second fundamental form, rescaled by s and pulled back. Its **quality number** N(Φ,Ω;s) is the infimum of all n ≥ 1 with*
> *(e1) n⁻¹δ ≤ h ≤ nδ on B₂, ‖∂h‖_{L⁶(B₂)}+‖k‖_{L⁶(B₂)} ≤ n;*
> *(e2) rescaled outgoing expansion θ⁺ ≤ −1/n on ∂Ω, and Ω ⊂ B̄_{2−1/n}.*
> *It is **admissible** if N(Φ,Ω;s) < ν(s).*

> **Definition 2.** *A TIP P is **enclosed** if for each q ∈ P and ε > 0 an admissible enclosure of scale < ε has Φ(Ω)∩P∩I⁺(q) ≠ ∅. Otherwise P is **unenclosed** ("finally unenclosed" in older files): there are q ∈ P and m ∈ ℕ such that no admissible enclosure of scale < 1/m meets P∩I⁺(q).*

So the size of an enclosure is the size of a coordinate ball of bounded geometry that contains it. This is an extrinsic size: the embedded slice cannot be wrinkled, because h must be comparable to a flat ball of radius ~s and k must be of size 1/s. The number n may grow, but very slowly.

> **Lemma C (content) [HERE].** *Let K ⊂ M(x) be compact. There is s_K > 0 such that no admissible enclosure of scale s < s_K has Φ(B̄₂) ⊂ K.* So the wrinkled regions of Lemma B, which stay in one compact set, are not admissible for small s, and an enclosed TIP is enclosed by slices that leave every compact set.

*Proof (short form).* Let e be a smooth orthonormal frame near K, N the normal of the slice, β its rapidity against e₀, n < ν(s). C_K depends on K; p is a fixed power.
1. *Rapidity.* |dβ| ≤ n^p|k|+C_K n^p s e^β on B₂, for β ≥ 1. By Morrey's inequality (L⁶, dimension three) the first term changes β by at most n^p.
2. *s e^β ≤ exp(C_K n^p).* M is stably causal, so curves in K that are causal for a slightly wider cone field have e-length ≤ 2L_K. If s e^β were larger, a curve in the slice that follows the boost direction would be such a curve, and it would have e-length > 2L_K inside B₂.
3. *Position.* So β varies by at most exp(C_K n^p) ≤ ⅛log(1/s). Either Φ(B̄₂) has e-diameter ≤ s^{1/5}, or β ≥ ¼log(1/s) everywhere, and Φ(B̄₂) lies within s^{1/5} of one null geodesic segment of length ≤ 2L_K in a neighborhood of K.
4. *A null function.* On this neighborhood there is a function w with ∇w null and future directed, |tr_S Hess w| ≤ C_K for each spacelike 2-plane S ⊥ ∇w, and a := −⟨∇w,N⟩ ≥ exp(−n^p) on the slice. (Near a point: an optical function whose direction is opposite to the boost. Along a segment: solve the eikonal equation in a tube, with level sets transversal to the segment; compactness of the set of segments gives uniform constants.)
5. *Contact.* w has a maximum over Φ(Ω). It is on the boundary, since the tangential part of ∇w is not 0. There ∇w is normal to ∂Ω, null, future, and points outward, so ∇w = aℓ, ℓ = N+(outward normal). With H⃗ the mean curvature vector, 0 ≥ Δ_{∂Ω}w = tr Hess w+⟨H⃗,∇w⟩ = tr Hess w−aθ⁺. So θ⁺ ≥ −C_K/a, and the rescaled expansion is ≥ −C_K s·exp(n^p) > −1/n for small s. This contradicts (e2). ∎

*Limits.* Steps 2 to 4 are written briefly. The lemma says nothing on slices that run to the edge of M. In particular it is not shown that the spheres S_{u,v} of a hole at late v are inadmissible for ends at fixed r; they are not automatically admissible, because their scale is ~M.

**Relation to the older notion.** Let E = {x : M(x) has a near unenclosed TIP}, and E_A the same set with "any outer trapped region" (version A of REVIEW_STRONG, the content of versions 2 and 3). Admissible enclosures are outer trapped regions. So **E_A ⊂ E**.

### 1.5 Check of the repaired definition [HERE]

| item | valid? | what changes |
|---|---|---|
| Visible ⇒ unenclosed | yes | a visible TIP meets no outer trapped region at all [REV FULL_WCC_REDUCTION 3.2; directional form PROJ S1_WEAK Proposition 4]. Φ(Ω) is a compact part of a Cauchy hypersurface, since the image is acausal |
| MARGIN Theorems 1, 2 (weak H²×H¹) | yes | bounded H²×H¹ gives (e1) with one n by H¹ ⊂ L⁶. This is the reason for L⁶ in (e1). Theorem 1 gives margin δ/2. Its hypothesis (E3) gives acausality. Since ν(s_i) → ∞, the enclosures are admissible for large i. Use a ball chart around Ω |
| GAS_LIMIT Theorem 1, Corollary 3 (C⁰ convergence, \|∂h\|+\|k\| ≤ C) | yes | (e1) with n = n(C); margin δ/2; acausality from (E′) |
| Theorem L, step "a hidden limit piece encloses the end" | yes | tower slices have data in 𝒟_n, σ ≥ 1, so \|∂h\|+\|k\| ≤ C(n). The limit piece has some margin 1/κ. So the quality number is ≤ n′(n,κ) at all late stages. Restrict Φ_j to a slightly smaller ball for acausality |
| REVERSE_ORDER Theorem 1 (E is a countable union of closed sets) | yes | "no admissible enclosure of scale < 1/m" is a closed condition with **one** number m: N(Φ,Ω;s) is continuous under C² convergence of the metric on compact sets, and the condition N < ν(s) is strict |
| Closed graph of Γ_{l,m} (signed M4′) | yes | the same argument |
| M4, M4′, M1′, (C_σ), M10′, (Enc) | well posed | wordings in Section 3 |
| M1PRIME, M1_SCENARIOS | yes | they use only "visible ⇒ unenclosed" |
| Control FLRW (REVIEW_TOWERS 3.6), Kasner sequences (MARGIN Theorem 5) | yes | the trapped spheres have a fixed radius in units of the remaining time and a fixed margin, so they are admissible at late times. These ends stay "enclosed", given (E) |
| STRONG_REDUCTION Proposition 4 | valid, but further from (Enc) | it treats enclosures bounded in C² by one n, with condition (T). Admissible ones have only (e1) and n < ν(s) |

**Lean chain.** No theorem and no proof changes. The instance changes:
- `End x` := near TIPs of M(x).
- `Encl x` := all triples (s,Φ,Ω) with finite quality number. `diam` := s if N < ν(s), and 1 otherwise. Then `Enclosed` is equivalent to Definition 2 (only small ε matter).
- The index set becomes ι×ℕ ∋ (i,κ), still countable. `Hid (i,κ)` := towers whose stage 0 has an Ω around the base point with θ⁺ < −1/κ and N < κ. The field `enclosure` needs one constant C for each index: C = 1 at late stages, and a larger C for the stages with N ≥ ν(s_j), whose scale is bounded below. Without κ this field would fail, since the open set "θ⁺ < 0" has no uniform margin. The hypothesis "limit set disjoint from `Hid`" in the library form of M4 then has to be read for each κ; for an unenclosed end it always holds, so nothing is lost.
- In `Exit.lean` the field `closed_unenc` has the meaning above.

**What the repair costs and gains.** E is larger than E_A. So M1′ becomes weaker, the conclusion of Theorem L becomes stronger ("enclosed" now has content), and (Enc) covers fewer ends. The pair {(C_σ), M4′} is equivalent to "E is meagre", which implies "E_A is meagre". So this pair is stronger than before. The number of statements does not change. **This is an exchange of content between the statements, not a reduction.**
**Fallback.** The reviews of Sections 2 to 4 were made with version A (any outer trapped region). If Definition 2 fails a review, replace "admissible enclosure of scale < 1/m" by "outer trapped region" everywhere. The chain is then exactly the reviewed one, but "enclosed" says nothing about size.

### 1.6 Towers
From [REV TOP_DOWN_3; REVIEW_TOWERS 2.1 to 2.4]. Fix ½ < σ′ < σ, **σ ≥ 1** (needed for the quoted uniqueness theorem; ½ < σ < 1 needs one uniqueness statement; σ ≤ ½ is not proved).
- **𝒟_n** = pairs (h,k) on B̄₂ with the vacuum constraints, n⁻¹δ ≤ h ≤ nδ, ‖h‖_{H^{2+σ}}+‖k‖_{H^{1+σ}} ≤ n, topology H^{2+σ′}×H^{1+σ′}. 𝒟_n is compact.
- G[h,k] = the solution of the reduced equations in wave gauge on [0,τ(n)]×ℝ³ for a fixed extension of (h,k).
- Parameters 𝐩 = (n,m,θ,ρ), independent of each other: n, m ∈ ℕ, θ ∈ ℚ∩(0,1), ρ ∈ ℚ∩(1,2).

> **Definition 3 (tower).** *A 𝐩-tower of x: scales s_j = θ^js₀, C² embeddings Φ_j: B̄₂ → M(x), points b_j ∈ B̄_ρ, U_j⁺ = Φ_j(B̄₂), U_j = Φ_j(B̄_ρ), q_j = Φ_j(b_j), such that*
> *(T1) U_j⁺ is spacelike and achronal, with rescaled data (h_j,k_j) ∈ 𝒟_n;*
> *(T2) U_{j+1}⁺ lies in the true domain of dependence D⁺ of U_j, within the slab of G[h_j,k_j]: Φ_{j+1} = ι_j∘φ_{j+1};*
> *(T3) the coordinate ball of radius 1/m around φ_{j+1}(b_{j+1}) lies in J⁺ of b_j;*
> *(T4) ‖Rm(h_j,k_j)‖_{L²(B₂)} ≥ 1/m;*
> *(T5) U₀⁺ and s₀ lie in one of countably many start boxes β = (𝒰_β,Z_β), Z_β(y) ⊂ M(y) compact.*

*P has a 𝐩-tower* means P = ∪I⁻(q_j). X̂_𝐩 = compact space of rescaled towers, S = shift, 𝒫 = compact space of towers with their start, Γ(y) = towers of y, ω(𝒯) = limit set, C(𝒯) = its chain component. *Hidden germ* = a limit piece that contains an outer trapped ball around the base point.
**E_t** = {x : M(x) has a near unenclosed TIP with a tower}. For numbers l, m put Γ_{l,m}(y) = {𝒯 ∈ Γ(y) : no admissible enclosure of scale < 1/m meets P_𝒯∩I⁺(q_l)}. Its graph is closed.

### 1.7 Extensions and tidal functional
An extension of M is an isometric embedding onto a proper open subset of a connected Hausdorff 4-manifold. No equation is imposed outside M.

| class | metric |
|---|---|
| C² | C² or C^{1,1} |
| Lipschitz | locally Lipschitz |
| **class X** | continuous, Christoffel symbols in L²_loc (Christodoulou's class) |
| C⁰ | continuous. The conjecture is false near Kerr, given exterior stability [PUB 1710.01722] |

- *Seed* z = unit future timelike vector on Σ, ξ_z its geodesic, T its lifetime, μ a smooth positive measure on seeds. J(z) = max(T, ∫₀^T|∫₀^sR(E_i,ξ̇,E_j,ξ̇)dt|²ds) in a parallel frame. (d,z) ↦ J is lower semicontinuous.
- *Contact point* = a point of ∂M in an exit chart. Its past set P_z is a TIP.
- *Bad triple* (U,O,K): a nonempty open U ⊂ 𝒟, a seed ball O, K ∈ ℕ, such that the data d ∈ U with a class-X extension for which ≥ 99.5% of O has J_d ≤ K and ends on contacts of one given type are nonmeagre in every nonempty open subset of U. Then **every** d ∈ U has J_d ≤ K on ≥ 99.5% of O [REV SCC_WEAKFORM 4.1; REVIEW_SLAB].

### 1.8 Settling
v = advanced time, κ = surface gravity of the inner horizon.
- **(Set°)** at an end e of d, 0 < |a| < M: |∂^k(g−g_Kerr)| ≤ Cv^{−1−δ} for r₁ ≤ r ≤ R and all late v, k ≤ J_♯(a,M); and the far bounds (S′)(a) of SLAB_CAUCHY 2.1 (without the bound on ∂_tg, and with r^{−1}log r permitted) only in slabs |v−v_n| ≤ 2 along one sequence v_n → ∞, constants uniform in n.
- **(Comp):** timelike geodesics that stay in {v ≥ v₀, r ≥ r₁} are complete.
- **U_\*(d)** = supremum of the U for which the interior bounds (6.1) of BIFURCATION hold on {u < U}. U_\* = ∞ near two-ended Kerr.
- **Window property (P):** a small far pulse changes the tidal primitive in one late window by b_n with b_n² ≫ the frequency shift.
- **(Set₂):** a dense set of data near two-ended Kerr settles at both ends with small constants (BIFURCATION).

---

## 2. The proofs

### 2.1 Theorem L (local part, used by both conjectures)
> **Theorem L [given (C_σ), M4′].** *E is meagre in X. So for generic data every near TIP is enclosed (Definition 2).*

| step | statement | mark |
|---|---|---|
| L1 | E is a countable union of closed sets, by Cauchy stability alone. (Not needed for the proof. It gives: E is meagre ⇔ its complement is dense) | [REV REVERSE_ORDER Theorem 1; REVIEW_REVERSE 1]; with Definition 2 [HERE] |
| L2 | Suppose that E is not meagre. Then E_t is not meagre | [ASSUMED (C_σ)] |
| L3 | (T1) to (T3) imply (T4) from some stage on; countably many start boxes; each x ∈ E_t has a tower with start in the interior of a box | [REV REVIEW_TOWERS Lemma A (i), Lemma 2]; Lean field `tower_of_pre` |
| L4 | For each (𝐩,β): X̂ and 𝒫 are compact, the shift is continuous, the graph of Γ is closed | [REV REVIEW_TOWERS Lemma A (iii), (iv)], from cited local existence in H^s, s > 5/2, and uniqueness of the maximal development for integer s ([PUB Hughes–Kato–Marsden; 1112.5779]) |
| L5 | The graph of Γ_{l,m} is closed | [PROJ REVIEW_REVERSE 3.3, proof in the referee report]; with Definition 2 [HERE] |
| L6 | For residual x: if 𝒯 ∈ Γ_{l,m}(x) and S^j𝒯 ∈ V for j ≥ j₀, V open around ω(𝒯), then each y near x has 𝒯′ ∈ Γ_{l,m}(y) near 𝒯 with S^j𝒯′ ∈ V for all j ≥ j₀ | [LEAN-X `stable_closed`, `stable_tails`]. Older form with the chain component: [LEAN `stable_limit_sets`] |
| L7 | If ω(𝒯) contains a hidden germ, the end is enclosed. So the limit sets that remain have no hidden germ | abstract: [LEAN `enclosed_of_hidden`]; geometry: [REV REVIEW_TOWERS 2.6 step 3], Definition 2 [HERE] |
| L8 | Take x ∈ E_t in the residual set of L6. M4′ gives data y_k → x that contradict L6 | [ASSUMED M4′]; category step [LEAN `badTower_meagre`, `theoremL`; LEAN-X `badTower_meagre_of_exit`] ∎ |

### 2.2 Weak censorship, Definition W
> **Theorem T-W [given M1′, (C_σ), M4′].** *The data in X_R with complete future null infinity (Definition W) form a residual set.*

| step | statement | mark |
|---|---|---|
| W1 | {Λ_R > A} is open | [REV FULL_WCC_REDUCTION Lemma 2.1; REVIEW_WCC_REDUCTIONS 2.2] |
| W2 | If the conclusion is false, there are a nonempty open 𝒪 ⊂ X_R and R, m with Λ_R ≤ m on 𝒪 | [LEAN `complete_residual_of_no_open`] |
| W3 | E∩𝒪 is nonmeagre | [ASSUMED M1′] |
| W4 | E is meagre. Contradiction | Theorem L ∎ |

The whole implication: [LEAN `Lifetimes.weak_censorship`] with M4, [LEAN-X `weak_censorship_exit`] with M4′. The same conclusion holds for Λ°, since Λ ≤ Λ°.
*Remark.* W4 is a corrected form of Christodoulou's trapped-surface conjecture. M1′ is the missing part of his remark that this conjecture implies weak censorship.

### 2.3 Weak censorship, per direction
> **Theorem T-W″ [given M10′, (C_σ), M4′]:** *property W″ is generic in X_R.* **Theorem T-W′ [given also M11]:** *complete null infinity in the sense of Definition W′ is generic.*

| step | statement | mark |
|---|---|---|
| 1 | The set of data with W″ is a countable intersection of open sets | [PROJ REVIEW_WCC_REDUCTIONS 1.2, one referee] |
| 2 | If W″ is not generic, there is a nonempty open 𝒪 on which each x has a direction ω with limsup_s A(s,ω) < ∞ | from 1 |
| 3 | E∩𝒪 is nonmeagre | [ASSUMED M10′] |
| 4 | Contradiction with Theorem L. So W″ is generic | Theorem L |
| 5 | On a residual set, W″ implies W′. Intersect | [ASSUMED M11] ∎ |

*What changes against 2.2:* density does not give genericity for W′ (step 5 is needed); one lost direction counts, so the freedom in the choice of B does not help; the local part does not change. M1′ and M10′ are not comparable.

### 2.4 Strong censorship
> **Theorem T-S [given (C_σ), M4′ on 𝒟, M6°, M7″, M8\*].** *The data in 𝒟 whose maximal development has a future extension in class X form a meagre set.* (Past direction: (h,k) → (h,−k). The Lipschitz class is contained in class X.)

| step | statement | mark |
|---|---|---|
| S1 | A class-X extension gives J < ∞ on a positive-measure set of seeds that end on contacts | [REV SCC_DENSITY, SLAB_CAUCHY 4.1; REVIEW_SLAB 4.4, REVIEW_TWO_LINKS 1.11]; also in an external repository |
| S2 | If the theorem is false, there is a bad triple (U,O,K) of one type: (a) near contacts; (b) contacts with compact trace that are not near; (c) contacts with unbounded trace | [REV STRONG_REDUCTION 6.1 step 1; REVIEW_STRONG 6], from [PROJ FULL_SCC_REDUCTION Lemma 2.3], Lebesgue density, Baire |
| S3 | Then each d ∈ U has J_d ≤ K on ≥ 99.5% of O | [REV SCC_WEAKFORM 4.1; REVIEW_SLAB 4.2] |
| S4 | *Type (a).* At a differentiable spacelike contact point the past set is a near TIP. So Theorem L applies to spacelike and to null near contacts: for residual d ∈ U all of them are enclosed | [REV STRONG_REDUCTION Lemma 1, Theorem 1; REVIEW_STRONG 3], given Theorem L |
| S5 | Type (a) does not occur | [ASSUMED (Enc)] |
| S6 | Type (b) does not occur | [ASSUMED M8\*(iii)] |
| S7 | *Type (c).* Each nonempty open U′ ⊂ U gives a bad triple. M6° gives a settled end with 0 < \|a\| ≤ M | [ASSUMED M6°] |
| S8 | Some d ∈ U′ has 0 < \|a\| < M: otherwise M7″ gives a trapped surface with area > 8πm_B(u)², and the area criterion excludes an extremal final hole | [ASSUMED M7″]; criterion [REV EXTREMAL; REVIEW_EXTREMAL S1]; implication [REV STRONG_REDUCTION Proposition 5; REVIEW_STRONG 5]. One final hole; for several holes M7′ |
| S9 | For such d the seeds enter the hole, and their past contains points {r = r₁} with v → ∞ and the late exterior | [REV STRONG_REDUCTION Lemma 6, corrected form REVIEW_STRONG 4.1] |
| S10 | For one such d more than 1% of O ends on {v = ∞, u < U_\*(d)}, or some d′ ∈ U has J > K on more than 1% of O. The second contradicts S3 | [ASSUMED M8\*(i)] |
| S11 | At d the window property (P) holds for seeds that end on {v = ∞, u < U_\*(d)} | [REV SLAB_FULL, REVIEW_SLAB; SLAB_CAUCHY, REVIEW_TWO_LINKS; BIFURCATION Proposition 8, REVIEW_BIFURCATION]. No 2026 preprint, since settling is a hypothesis on d |
| S12 | (P) gives d_n[t] → d, t ∈ [−1,1], such that for almost every seed the set of t with J ≤ K has length → 0. By Fubini some d_n[t] ∈ U has J > K on more than 0.5% of O. Contradiction with S3 | [PROJ TOP_DOWN_2 Lemma 2.1], from KERR_INTERIOR 4.2 (reviewed); read and used in REVIEW_STRONG 6 ∎ |

**Class C².** The same proof. Spacelike contacts have no positive measure for every datum [PROJ FULL_SCC_REDUCTION Corollary 5, HORIZON_LOSS, from PUB 1204.1767, 1807.08306]. So (Enc) concerns null contacts only.
**Lean:** only the abstract form of Theorem L is used here. No other step of 2.4 has a Lean proof.

### 2.5 Dependence
```
(C_σ), M4′ ───────────────> Theorem L (near ends)              [LEAN / LEAN-X, given REV geometry]
Theorem L + M1′ ──────────> weak censorship, W                 [LEAN]
Theorem L + M10′ (+ M11) ─> W″ (W′)
Theorem L + (Enc) ────────> no bad triple, near contacts
M8*(iii) ─────────────────> no bad triple, compact trace, not near
M6° + M7″ + area criterion > settled, 0<|a|<M ─ + M8*(i) + (P) ─> no bad triple, unbounded trace
last three ───────────────> strong censorship, class X
Not proved: weak censorship ⇒ M6°;  M6° ⇒ M7″;  M1′ from the strong list;  Theorem L from weak censorship
```

---

## 3. The assumed statements

### 3.1 M1′ (null infinity, Definition W)
> **M1′ [ASSUMED].** *If 𝒪 ⊂ X_R is nonempty and open with Λ_R ≤ m on 𝒪 for some R, m, then E∩𝒪 is nonmeagre.*

In words: if generic data in 𝒪 have all near ends enclosed, null infinity is not lost in bounded time on 𝒪. **Enclosed small black holes near null infinity are therefore the danger, and not a permitted case** (M1PRIME 2).

- **Weakest sufficient form.** Given Theorem L, M1′ is equivalent to weak censorship [LEAN `m1'_iff`]. Equivalent form with fewer cases to exclude (M1PRIME, Theorem 5):
 > **M1″.** *Let 𝒪 be as above, and let all near TIPs of generic x ∈ 𝒪 be enclosed. Then for nonmeagre many x ∈ 𝒪 there are a direction ω₀ lost at the first loss time u⁺, u₁ < u⁺, and **one** late v such that each patch near ω₀ on the incoming cone T_v has 𝒩 < ε₁ or is weak about one center.*

 Patch = disc of angular radius ~(d/v)^{1/2}, d = u⁺−u₁. 𝒩 = scale-invariant L² norm of r·(incoming shear) with up to 6 angular and 3 u-derivatives.
- **Proved toward it.**

| statement | scope | mark |
|---|---|---|
| Λ < ∞ needs loss in at least four directions, not in one closed hemisphere | Definition W, Λ° | [PROJ S1_WEAK Theorem 1] |
| Energy through T_v is ≤ CM outside solid angle CM/v | up to the loss time | [PROJ S1_WEAK Theorem 2] |
| No loss that is self-similar about a point of null infinity | class of S1_VACUUM 5 | [PROJ S1_VACUUM Theorem 4] |
| If null infinity is lost without visible TIP of compact trace, then near every direction of first loss **every** late cone has a patch with 𝒩 ≥ ε₁ | uses PUB 1406.0048; two routine facts are now written | [PROJ M1PRIME Theorem 1; M1_SCENARIOS 2], one elliptic estimate quoted at higher order: claimed |
| Such a patch cannot be weak about one center | given PRE 2611.36865 | [PROJ M1PRIME Theorem 3]: claimed |
| Strong objects that live ≤ K × size, with summable energy (E), meet T_v only for v in a set of finite measure | (E) is a hypothesis; it does **not** follow from flat kinematics | [PROJ M1PRIME Theorem 4; countermodel M1_SCENARIOS 3.2] |
| Σ_j m_jτ_j ≤ 2dE over all late cones, so Σs_j² < ∞ for brief objects | Minkowski space, dominant energy; in vacuum conditional on (E_u): flux of the objects through almost every outgoing cone ≤ CM | [PROJ M1_SCENARIOS Theorem 3], [MODEL] |

- **Reduced to.** A failure needs, on every late cone near every direction of first loss, one of: (1) long-lived strong objects (infinitely many small black holes with inf m_j/γ_j = 0, or regular objects with lifetime/size → ∞); (2) brief strong objects that reuse energy, which needs beams, collisions with unbounded relative Lorentz factor, or case (1) (conditional reduction); (3) diffuse waves whose frequency grows at least like v. Cases (2) with beams and (3) are one question:
 > **(Tr) [OPEN].** *High normalized frequency in smooth vacuum solutions is transported along null geodesics and not created, uniformly over all scales (ends) or all dyadic blocks of v (late cones).*

 For case (1) no method is known.
- **Refuted routes.** Energy, mass, Bondi flux, and counting of energy per cone (GLOBAL_MONOTONE, S1_SCRI, M1_SCENARIOS 4.2). "Hidden small black holes are harmless" (M1PRIME 2). The energy hypothesis (E) from finite speed and flux identities (M1_SCENARIOS 3.2). A bound uniform in frequency: a parallel beam of null dust focuses every late cone (M1_SCENARIOS 4.3). The gas limit as a complete proof: it forgets the frequency (GAS_LIMIT 3.5). "Mass/size ≥ c on every late cone" as a proved lower bound (M1PRIME 4.4).
- **Controls.** Photon rocket: complete in the sense of W. Null dust beam: Λ finite, Λ° infinite (global version in outline). Minkowski: empty.

**M10′ (per direction) [ASSUMED].** *If 𝒪 ⊂ X_R is nonempty and open and each x ∈ 𝒪 has a direction ω with limsup_{s→∞}A(s,ω) < ∞, then E∩𝒪 is nonmeagre.* The hemisphere result does not help here. The other partial results on the first loss hold.
**M11 [ASSUMED].** *For residual x ∈ X_R and every ω: limsup_{s→∞}A(s,ω) = ∞ implies lim_{s→∞}A(s,ω) = ∞.* Necessary for T-W′. Known only under a logarithmic moment hypothesis (independent group, astra/ROUND8_ACTION). Refuted route: semicontinuity alone.

### 3.2 (C_σ) (critical estimate)
> **(C_σ), σ ≥ 1 [ASSUMED].** *If 𝒪 ⊂ X is open and E∩𝒪 is nonmeagre, then E_t∩𝒪 is nonmeagre.*

So nonmeagre many data in 𝒪 have one near unenclosed TIP with a tower: in slices of size s_j = θ^js₀ the rescaled data are bounded in H^{2+σ}×H^{1+σ}, with bounded width and nested collars.
- **Weakest sufficient form.** 𝒪 = X only: "E nonmeagre ⇒ E_t nonmeagre" (LEAN_TOWERS finding 3). By REVIEW_REVERSE 1.3 one may start from an open set in which every datum has an unenclosed end in one box with one number m.
- **Content by parts.** (1) Regularity bound, σ derivatives above L² curvature. (2) Bounded width, so no flat germ in the limit set. (3) Nested collars outside P. It also excludes, for generic data, that all unenclosed near ends are regular points of a Cauchy horizon (REVIEW_TOWERS 3.4). It does not contain an instability or a trapped sphere.
- *Do not extend it to all near ends.* Oscillating ends with unbounded Kasner parameter u have no tower (REVIEW_TOWERS Proposition 6). They are outside (C_σ) because they are enclosed (3.3).
- **Proved toward it.**

| statement | exact scope | mark |
|---|---|---|
| Nonflat Kasner vertices have towers, every σ | exact solutions | [REV REVIEW_TOWERS Proposition 5] |
| **Linear estimate.** On a homothetic vacuum vertex with (H1) (spacelike outgoing collar) and (H2) (mean of d log(sω)/dτ < 0 for every invariant measure of the trapped null flow), each smooth linearized solution = gauge + finitely many smooth modes + a part that tends to 0 in every H^k | all nonflat Kasner vertices, g_ε for small ε, F(ε,c) for small c; other vertices given (H1), (H2). True modulo a finite-dimensional space; literally "for generic data" it is false where a growing mode exists | [PROJ CSIGMA_LINEAR Theorem 1]: claimed |
| The bound does not propagate at fixed low regularity: for data only in H^{2+σ} it fails for σ < σ_c = κ̄/(1−κ̄)−½ | scalar waves on Kasner proved; gravity outline | [PROJ CSIGMA_LINEAR Theorem 2]: claimed |
| **Nonlinear, all orders from one order.** If the rescaled pieces of a smooth vacuum solution stay ε-close in C^{k₀} to such a vertex, or to a compact invariant set Λ on which (H1), (H2) hold uniformly, they are bounded in every H^k. k₀ depends on Λ (k₀ = 8 for Kasner (−1,2,2)/3), ε does not depend on k | no hyperbolicity of Λ is needed. (H2) is verified for every nonflat Kasner vertex and all F(ε,c), 0 ≤ c < c\*. For no nonhomothetic vacuum example is it verified | [PROJ CSIGMA_NEAR Theorems 1 to 4]: claimed; boundary terms of the calculus described, not written |
| Curvature with moderate first derivatives: a limit with a trapped piece hides the end, also for limits with a high-frequency gas | given (E′); no field equation | [PROJ GAS_LIMIT Theorem 1, Corollary 3]: claimed |

 *Honest scope:* all exact vacuum members of the verified class are hidden. So (C_σ) gains no known unenclosed example.
- **Reduced to** (for ends near a compact limit set Λ): **(R1)** compactness at **one** order k₀ > k\*(Λ), with width and collar; **(R2)** frequency loss (H1), (H2) on Λ. (R1) contains the middle zone and has no method. (R2) for homothetic germs: no invariant measure of trapped rays with p·K ≠ 0, and mean blueshift rate < 1 on N. (C_σ) does not logically require (R2). A bound at σ = 1 (3 derivatives) is below k\* = 7.5 at Kasner, so a tower at σ = 1 alone does not start this argument.
- **Refuted routes.** Boundedness by strain or by cell numbers in one window: plane waves (UNCERTAINTY 3.1, L2_L3). Propagation of the norm with σ = 1 only (CSIGMA_LINEAR 5.1). "All cells weak / one cell strong" (UNCERTAINTY 6). Smallness of normalized energy at one time (CRITICAL_REG). The gas limit as a proof: the limit does not contain the frequency (GAS_LIMIT 3.5). "Rescalings with L² curvature bounds give a gas": they give vacuum (GAS_LIMIT 1.3). "Trapped rays inside P are excluded by vacuum and a regular center": false in the static limit (CSIGMA_NEAR Proposition 4). "Any σ > 0": not proved; σ ≥ 1.
- **Controls.** Plane waves (the bound n must depend on the datum). RSR solutions with small κ (no tower, rough data). Sigma model (the analog holds and censorship fails, so (C_σ) does not contain M4′).

### 3.3 M4′ (the hardest statement)
> **M4′ [ASSUMED].** *Let x ∈ E_t. Then there are parameters (𝐩,β), numbers l, m, j₀, **one** tower 𝒯 ∈ Γ_{l,m}(x), an open V ⊃ ω(𝒯) with S^j𝒯 ∈ V for j ≥ j₀, a neighborhood B of 𝒯 in 𝒫, and data y_k → x such that each 𝒯′ ∈ Γ(y_k)∩B has one of these properties:*
> *(a) S^j𝒯′ ∉ V for at least one j ≥ j₀; or*
> *(b) an admissible enclosure of scale < 1/m meets P_{𝒯′}∩I⁺(q′_l).*

- **Weakest sufficient form.** This one. At every datum it is equivalent to "E_t is meagre", and also at a residual set [LEAN-X `exit_univ_iff`, `exists_exit_iff`]. One may assume that ω(𝒯) has no hidden germ, that x is in a given residual set, or that all data are in one dense Baire space with a finer topology (REVIEW_REVERSE 1.3).
- **Reduced to: one exit at each datum.** The perturbed end may return to V; its later fate is not needed. For generic data this is not a weaker statement (4.2).
- **Meaning (Problem O).** *A stable limit set of a tower of an unenclosed end does not exist.*
- **Proved toward it.**

| statement | exact scope | mark |
|---|---|---|
| One hidden germ hides the end; so such limit sets are outside M4′ | σ ≥ 1; also under weak H²×H¹ convergence, given (E) | [REV REVIEW_TOWERS 2.6]; [PROJ MARGIN Theorems 1, 2] |
| **Kasner sequences are hidden.** Every Bianchi II transition is hidden at every stage. Each infinite orbit of the Kasner map with irrational u₀ has infinitely many epochs with u ≤ (1+√5)/2, where round spheres of radius 11 × (remaining time) are trapped | exact solutions; actual ends given (E) on balls of this size for one epoch | [PROJ MARGIN Theorems 3, 5] |
| So no nonflat Kasner state, no Bianchi II solution, and no solution that tends to such a state occurs in a limit set of M4′ | given (E) | [PROJ MARGIN 2.4, Corollary 2] |
| Homothetic vertices with axis, regular center, and second Killing field: flat, g_ε, or g_j; nonflat ones hidden. The same for echoing vertices with twist-free rotation and commuting spacelike Killing fields | exact solutions | [PROJ HIDDEN; TWIST_MODE Theorem 1] |
| Every vertex of F(ε,c), c < c\*, is hidden | one Killing field, computer-assisted | [PROJ FAMILY_SPHERES] |
| No smooth or echoing vertex near flat space | regular center, metric smooth at N | [PROJ CENTER, VACUUM_VERTEX, BOTH_CONES]; ledger 3.3 |
| Kasner (−1,2,2)/3 has growing modes ⅔, ⅓, ⅓; a Killing field X with [K,X] = −cX, c > 1, gives a mode of rate 2c−2 | up to an explicit gauge exception | [PROJ KASNER_MODE] |

- **Refuted routes** (one line each).

| route | reason | file |
|---|---|---|
| "naked implies unstable" without vacuum | sigma model: stable smooth naked vertex | PARITY |
| interior alone, past cone N alone, outer side of N alone | hiding spheres lie outside N; equal data on N have different outcomes; formal untrapped exteriors with smooth metric exist | CENTER, CONE_HIDDEN, SHEAR_INEQUALITY |
| larger shear gap on N | it cannot exceed 3/√2, which is below an untrapped case 2.31 | SHEAR_INEQUALITY |
| smoothness quantizes the rate | smoothness removes a coefficient, the rate varies in F(ε,c) | SHEAR_INEQUALITY |
| strain ≥ 1 implies trapping | the constants differ by 18 to 90 | STRAIN_TRAP |
| strain ≥ 1 implies growth (buckling) | guaranteed load 1, local threshold 3; the local rate depends on the observers and is wrong on flat space | BUCKLING |
| Derrick argument, local functional | a local symmetrizer exists only if the homothety is twist-free, so only for flat space in D = 4 | BUCKLING |
| strain implies a growing twist mode | echoing scalar solution: rate −0.6732 | TWIST_MODE |
| shear, center, vacuum in all dimensions imply growth | Kasner in D = 50 has no growing mode | KASNER_MODE |
| expansion about flat space, in D−4, inversion | the examples become flat at D = 4 | CENTER, DIMENSION_DIAL, INVERSION |
| Hawking mass on light cones | 2m/r stays below 1 without torsion | CENTER_MASS |
| mass, energy, Kenig–Merle | no mass threshold in 3+1 | GLOBAL_MONOTONE, MINIMAL_CHAIN |
| strictly monotone functional, canonical energy, handedness, charges, symplectic form | homoclinic solutions; indefinite; controls satisfy the same laws | LYAPUNOV, MONOTONE_VACUUM, TWO_PLUS_TWO, INFORMATION, HIGHER_SPIN |
| "the one-ray interval (¼,1) is repelling" | stable naked hedgehog solutions have B = 0.307, 0.369 | REVERSE_ORDER 3.3 (say "not repelling") |
| short pulses, smooth exterior pulses, rough classes | a pulse loses 1−κ powers of s for each derivative; no local theory below H² | REVERSE_ORDER 2.3, FINITE_SMOOTHNESS |
| analytic data, probability, relaxation | analytic models contain stable naked solutions; an open bad set defeats each | REVERSE_ORDER 1.3, ledger 1.4 |
| "a growing mode suffices" for chaotic sets; order polarized/twisted; list of types | unstable direction inside the set; Ehlers transformation; completeness cannot be shown | COMBINE, INDEPENDENT, ledger 1.3 |

- **Controls that a proof must pass.**

| control | where the proof must fail or what it must say |
|---|---|
| stable naked vertex of the sigma model | must fail at a line that uses vacuum |
| RSR with regular interior | excluded by regularity of the metric across N |
| Kasner, D = 50 | a proof of growth must use D = 4 or smoothness of the surface N |
| threshold solutions (expected, no exact vacuum example) | permitted: naked, one growing mode, not generic. "Every vertex is hidden" could be false although weak censorship is true |
| Kasner (−1,2,2)/3, golden-ratio solution | must be "hidden" |
| FLRW scalar end with small balls | hidden and stable; so "unenclosed" is a necessary hypothesis |
| untrapped formal exteriors, sup\|χ̂\| = 2.31, 2.44 | a proof of hiding must use the regular center |

- Horizon necks (M5 of version 2) are a named part of (C_σ) and M4′, and not a separate statement.

### 3.4 M6° (settling)
> **M6° [ASSUMED].** *Let (U,O,K) be a bad triple whose contacts have unbounded trace. Then **one** d ∈ U has an end e with 0 < |a| ≤ M such that more than 1% of O consists of seeds with finite lifetime and trace unbounded in e, and:*
> *– there is a function v on {v ≥ v₀, r ≥ r₁}, nondecreasing on future causal curves, with {r = r₁} as the only future exit, and (Comp) holds;*
> *– if |a| < M: (Set°);*
> *– if |a| = M: complete null infinity, one final hole, complete horizon generators, section areas that tend to the Kerr area, and M_f ≤ m_B(u) for every retarded time u.*

- **Weakest form:** this one. It cannot be asked only near the horizon (the test pulse comes from r ≈ v_n), nor inside the hole only along a sequence.
- **Proved toward it.** Near Kerr in 𝒟_w: [PRE 2606.28253]; tails r^{−3/2−δ}: [PRE 2609.40068]; small |a|: [PUB 2104.11857]. Near two-ended Kerr M6° is replaced by (Set₂). *Claimed* [PROJ SETTLING_SLOW]: data that are Kerr outside a compact set are dense in 𝒟^{(ς)}, ½ < ς < 1, and not dense in 𝒟; no theorem with smallness in a stronger weight gives a dense settled set in an open set; in 𝒟^{(ς)} settling near Kerr follows from a finite-time statement (L_ς) (a small tail that ends at radius ρ is dispersed, with a threshold independent of ρ), [PRE 2609.40068], and an outline. (L_ς) is open.
- **Refuted.** Weak censorship implies settling. Transfer from 𝒟_w to 𝒟. Dense one-ended settling at each end implies (Set₂) (REVIEW_STRONG 4.4; claimed exception: cut both ends of one datum in 𝒟^{(ς)}, SETTLING_SLOW 4.1).
- **Controls.** Exact Kerr. a = 0: no Cauchy horizon.
- Large data: final state problem, no method.

### 3.5 M7″ (extremal holes)
> **M7″ [ASSUMED].** *Let (U,O,K) be a bad triple with unbounded trace such that every d ∈ U that satisfies the conclusion of M6° is extremal, with one final hole. Then there is a nonempty open U′ ⊂ U such that each d ∈ U′ has an outer trapped surface S that bounds a mean-convex foliation of the exterior in a slice, and a retarded time u, with Area(S) > 8πm_B(u)².* For several final holes: **M7′:** *there is no nonempty open U ⊂ 𝒟 in which the settled data of this kind are nonmeagre and all extremal.*

- **Proved toward it.** Area criterion (one hole) [REV EXTREMAL; REVIEW_EXTREMAL S1]. Near data without radiation to infinity that become exactly extremal Kerr outside, M7″ holds [OUT, same review S2]. *Claimed* [PROJ EXTREMAL_FIRST Theorem 1]: the same with arbitrary earlier radiation, for data with exact Kerr ends (space X_∞ = ∪X_R) and smooth null infinity up to one finite u. These data are nowhere dense there. No smooth member of the class is known. In 𝒟 openness is conditional on continuity up to null infinity at one finite u. An open set that contains one such datum satisfies the conclusion of M7″.
- **Exact obstruction.** A pulse of size ε raises the area by ~ε and costs mass ~ε². The remaining flux η_H through the horizon must satisfy η_H ≪ ε². The remaining mass loss must be only ≪ ε (claimed, conditional). For a late pulse of fixed wavelength, smallness in all derivatives requires η_H smaller than every power of v. Long pulses reduce this to about v^{−5}, but the expected tail is v^{−2} [HEUR]. So a late pulse does not give M7″. No decay theorem for linearized gravity on extremal Kerr was found by that file.
- **Refuted.** M7′ from M6. "Every extremal datum is a limit of exactly extremal exteriors".
- **Controls.** Neutral scalar model [PRE 2603.10378]. A small extremal hole near a large one is not seen by the criterion.

### 3.6 M8\* (other contacts), with (Enc)
> *(i) Let (U,O,K) be a bad triple with unbounded trace such that every nonempty open U′ ⊂ U contains a datum with the conclusion of M6° and 0 < |a| < M. Then for one such d more than 1% of O ends on {v = ∞, u < U_\*(d)}; or some d′ ∈ U has J > K on more than 1% of O.*
> *(ii) **(Enc):** there is no bad triple with near contacts such that for a residual set of d ∈ U every contact point has an enclosed past set (Definition 2).*
> *(iii) There is no bad triple whose contacts have compact trace and unbounded time separation from Σ.*

- **(i)** closed near two-ended subextremal Kerr, where U_\* = ∞ [REV BIFURCATION; REVIEW_BIFURCATION]. Open: one-ended holes, holes far from Kerr.
- **(Enc), toward it.** At a contact point of a continuous extension each rescaled limit with C²-bounded geometry along the exit curve is flat or has a repeated principal null direction along a null hypersurface without expansion and shear. This excludes Petrov type I and all nonflat Kasner limits [REV STRONG_REDUCTION Proposition 2, Corollary 3; REVIEW_STRONG 2]. A contact point is not enclosed by trapped regions with C²-bounded rescaled geometry that satisfy the localization condition (T) [REV Proposition 4]. **Left:** admissible enclosures with only (e1), with n → ∞ slowly, or without (T).
- **(iii)** For closed Σ this part contains the whole problem of holes. For ℝ³ no example and no exclusion is known.
- Compact Cauchy horizons of smooth Ricci-flat extensions: closed (6.1).
- **Refuted.** "Every nearby datum is inextendible". C⁰ stability at timelike infinity implies (i).

---

## 4. Honest counts

### 4.1 Number of assumed statements

| conjecture | listed statements | number | by parts, (C_σ) as one | by parts, (C_σ) as three |
|---|---|---|---|---|
| weak, Definition W | M1′, (C_σ), M4′ | **3** | 3 | 5 |
| weak, W″ | M10′, (C_σ), M4′ | 3 | 3 | 5 |
| weak, Definition W′ | M10′, M11, (C_σ), M4′ | 4 | 4 | 6 |
| strong, class X, and Lipschitz class | (C_σ), M4′, M6°, M7″, M8\* | **5** | **7** | 9 |
| strong, class C² | the same; (Enc) only for null contacts | 5 | 7 | 9 |
| strong, closed Σ, class X | (C_σ), M4′, (Enc), M8\*(iii) | 4 | 4 | 6 |
| both, W and class X | M1′, (C_σ), M4′, M6°, M7″, M8\* | 6 | 8 | 10 |
| strong, near two-ended Kerr, 𝒟 | (Set₂), or the residual one-ended form (Set₁ʳ) | 1 | 1 | – |
| strong, near two-ended Kerr, 𝒟_w | none; but [PRE 2606.28253] with its proof, and one outline (boosted ends) | 0 | 0 | – |

- M8\* has the parts (i), (ii) = (Enc), (iii). This gives 5 → 7 for strong censorship.
- (C_σ) has the parts: regularity bound, bounded width, nested collars. The last column is arithmetic of this file [HERE].
- (C_σ) and M4′ are used on two spaces, X_R and 𝒟. These are two instances, and neither implies the other.
- *Weak, W:* "3" is reviewed (REVIEW_TOWERS, REVIEW_REVERSE, REVIEW_STRONG). *Strong:* the referee signs 5 listed and 7 by parts, and does **not** sign "6 → 5" as a reduction.

### 4.2 Where a "reduction" was only a move of content

| step | what happened |
|---|---|
| M3 removed, (C_σ) in place of M2 | M3 (b), (c), (d) are removed by proofs. M3 (a) is removed because the norm is stronger, and a part of it (no flat limit) moved into the width bound of (C_σ). One lemma fewer, one lemma stronger |
| M4 → M4′ → signed form | easier target at one given datum. At a residual set of data all forms are equivalent to "E_t is meagre" [LEAN `exists_M4_iff`, LEAN-X `exists_exit_iff`, `exit_univ_iff`]. **No content removed** |
| {(C_σ), M4′} → one density statement (D) | a restatement of Theorem L. Not counted |
| M1′ → M1″ | logically equivalent. The list of scenarios to exclude is shorter |
| M9 → (Enc) | given (C_σ) and M4′, (Enc) is equivalent to M9 together with M8′(ii) for near contacts. The number falls by one, the content does not |
| M6 → M6° | weaker in three respects (one datum; a sequence of slabs; no bound on ∂_tg), stronger in one: the case "bad triple without a settled end" moved from M8(i) into M6°. Not comparable with M6 |
| M7′ → M7″ | given M6°, the same content on bad triples. M7″ is a finite-time statement, so a better target |
| (Set₂) → (Set₁ʳ) | sufficient, not weaker |
| (C_σ) → (C_w), with M4 → M4_w (GAS_LIMIT) | a different division of the same content [OUT] |
| "near" ends | a necessary correction. (C_σ) is slightly weaker, M1′ slightly stronger, and M8\*(iii) becomes visible |
| repaired "enclosed" (1.4) | exchange: M1′ and (Enc) weaker, {(C_σ), M4′} stronger |

### 4.3 The exact logical position
[LEAN `proposition4`, `m1'_iff`; LEAN-X `exit_univ_iff`; REVIEW_REVERSE Section 7]
- (C_σ) ∧ M4′ (signed) ⇔ E is meagre (Theorem L).
- Given Theorem L: M1′ ⇔ weak censorship for Definition W.
- So the three weak statements together are equivalent to "Theorem L and weak censorship". None is stronger than this conclusion. They are a **division** of the conclusion, with a proof that the parts suffice.
- Theorem L is not known to follow from weak censorship. It is the local part that strong censorship needs also.

---

## 5. The open core: the middle zone

**What is open, in one paragraph.** Take a smooth vacuum datum with an unenclosed near end. Zoom in. Three outcomes are understood. (i) The zoomed pieces become flat with bounded geometry: then the point is regular. (ii) One zoomed limit contains a trapped sphere: then the end is hidden. (iii) The normalized data are unbounded: (C_σ) must exclude this for generic data. The **middle zone** is the rest: gravitational waves of moderate strength at every scale, not weak enough for regularity, not strong enough for a trapped sphere, with a regular interior and a smooth past, and an open set of data that does the same. M4′ says that such an open set does not exist in vacuum. With matter (sigma model) it exists. So a proof must use a line that is special to vacuum, and (by the table) the regular center in strong fields.

**Two known half-steps.** (a) *One exit:* it suffices to push one given solution once out of a neighborhood of its limit set (3.3). (b) *Compactness:* near a compact limit set with frequency loss, bounds at one order give all orders (claimed, 3.2). What is missing between them: a source of instability or of trapping for solutions of moderate strength that are not near an exact example, and compactness itself.

### 5.1 Exact thresholds
Different rows measure different cones, slices, or equations. Compare them in order of size only. s = scale or remaining time; K = homothety field, L_Kg = 2g; N = past cone.

| no. | quantity and normalization | value | meaning | source and level |
|---|---|---|---|---|
| 1 | **One ray.** B = sup_{0<x<b} x∫_x^b½\|σ\|²ds, s affine, light cone with regular vertex | **≤ ¼** / **> 1** | no focusing before b / the expansion becomes negative. Both sharp | UNCERTAINTY Theorem 1 [PROJ] |
| 1a | the same for constant F = s²·½\|σ\|² over T units of log s | ¼+π²/T² (T large) | "spread over scales" lowers 1 to ¼, not lower | UNCERTAINTY 2.2 [PROJ] |
| 1b | incoming cone T_v, focal point at affine length ℓ: sup(ℓ−x)∫₀ˣ½\|χ̲̂\|² | ≥ ¼(1−ℓ/v), sharp ¼ | necessary for a focal point | M1PRIME Theorem 2 [PROJ] |
| 1c | B on hedgehog solutions | 0.307, 0.369 naked and stable; 0.430 switch; 0.485 to 0.633 trapped | the interval (¼,1) is not repelling | REVERSE_ORDER 3.3, REVIEW_REVERSE 5 [NUM, two methods] |
| 2 | **Strain.** s·sup n(H+√6\|k_tf\|+3\|∇log n\|), any invariant foliation, n = lapse | **≥ 1** | necessary for a nonflat vertex (gain = 1+loss). Maximal slices without lapse gradient: s²\|k\|² ≥ 1/6 | CENTER, STRAIN_TRAP (1.2); ledger 3.3 |
| 2a | mean over log s of s·sup n(√(2/3)\|k\|+\|∇log n\|), maximal, noncollapsed | ≥ ⅓ | at any first breakdown | EPS_REGULARITY Theorem 2 [PROJ] |
| 2b | mean of s²n\|k\|², no drift | 3 | mean outgoing expansion ≤ 0. Factor 18 above 1/6, about 90 above the proved mean bound 0.034·F₀ | STRAIN_TRAP (4.4), (2.3) [PROJ] |
| 3 | **Buckling load.** b = θ+√6\|σ\|, θ = Σp_i, p_i = s × eigenvalues of k, σ trace-free part | **> 3** growth of a local shape mode; ≤ 3/2 (θ ≥ 0) none | Kasner has b = 3 exactly. Row 2 guarantees only 1. Not a criterion for a general vertex | BUCKLING 2.2 to 2.4 [PROJ] |
| 4 | **Quadrupole.** u_tt−Δu = (M/t²)u on flat space, smooth at the center and across N, angular number l | M > l(l+1), so **6** for l = 2 | a shape mode grows. So positive load at the center does not suffice | BUCKLING Proposition 1 [PROJ] |
| 5 | **Torsion.** ∮\|ζ\|²+½∮a\|χ̂\|² on a marginal sphere outside N; ζ_A = ½g(∇_AL,L̲), g(L,L̲) = −2, g(K,L) = 2, a from K = aL−L̲+Y | **= 4π** | exact at each marginal sphere. Kasner: 18.24% torsion. On N (a = 0): ∮\|ζ\|² ≥ 4π and −κ̲ > 0 give θ ≤ 0 somewhere | EXTERIOR Theorem 1, STRAIN_TRAP Theorem 5 [PROJ] |
| 6 | **Shear on N.** sup\|χ̂\| on a section, units θ = 2 on a round section | **≥ 1.1846** | lower bound in the limit of small data without conformal part, metric C^{1,s} at N | SHEAR_INEQUALITY Theorem 1 [PROJ] |
| 6a | the same | **≤ 3/√2 = 2.121** | no argument on N alone can give more | SHEAR_INEQUALITY 5.3 [FORMAL] |
| 6b | the same | **2.310, 2.441** | untrapped exteriors, metric smooth at N, no center | SHEAR_INEQUALITY 6 [FORMAL, NUM to r = 10⁴] |
| 7 | **Blueshift.** κ\* = rate on N minus contraction rate of the generators | ≤ 1 at attracting hyperbolic generators | κ\* = 1 not excluded | RATE_ONE Theorem 4 [PROJ, one step outline] |
| 7a | mean rate κ of ω in log s on N | **< 1** needed for collars and frequency loss | exact: κ̄ = ⅔ for Kasner (−1,2,2)/3 and g_ε; (u+u²)/(1+u+u²) for Kasner; ⅓+1/(3Re μ) → 1 at c\* for F(ε,c) | CSIGMA_LINEAR, CSIGMA_NEAR Theorem 3: claimed |
| 7b | rate relative to area, fixed nonrotating vacuum generator | ≤ 3−2√2 = 0.172 | attained on a Kasner cone | RATE_ONE [PROJ, given row 7] |
| 7c | exterior pulse, κ < 1 | small in C^k only for k < 1/(1−κ) | no smooth pulse is amplified | ledger 2.1; REVERSE_ORDER 2.3 |
| 7d | mean blueshift a along rays that reach the end | a < ½: no gas of bounded phase-space density; a ≥ 1: needed for transported high frequency | the gas limit | GAS_LIMIT 3.3: claimed; second part conditional on (Tr) |
| 7e | ray in P with p·K ≠ 0 in a compact rescaled set | rate of sω exactly 0 | violates (H2). Not excluded for a general vertex | RATE_ONE Proposition 5; CSIGMA_NEAR Proposition 3 |
| 8 | **Regularity.** σ_c = κ̄/(1−κ̄)−½, data in H^{2+σ} | **3/2** at κ̄ = ⅔; u+u²−½ for Kasner u | below σ_c the norm does not propagate | CSIGMA_LINEAR Theorem 2: claimed (gravity: outline) |
| 8a | k\* = ½+sup(1+2\|κ\|)/(1−κ), order for the nonlinear theorem | 7.5 at κ̄ = ⅔ | orders between 2+σ_c and k\* undecided | CSIGMA_NEAR (1.1): claimed |
| 8b | continuous curvature: H^{2+σ} | σ > 3/2 | Sobolev embedding. **Equal to row 8 by coincidence only** (REVIEW_STRONG 2.6) | standard |
| 9 | growth rate λ of a smooth mode, symmetries removed | border 0; duality λ ↔ 2−λ | 1 is not a border | STABLE_HIDDEN, DIMENSION_DIAL |
| 10 | Hardy constant, trace-free divergence-free tensors on ℝ³ | 0.5907 (scalar 0.25) | narrows the gap of row 2b by at most 2.36 | UNCERTAINTY Proposition 4 [NUM value] |
| 11 | Kasner: round spheres of radius R × (remaining time) | trapped for R > 2/(1−p₃); R = 11 at u ≤ (1+√5)/2 | needed radius → ∞ at flat states | MARGIN Theorems 4, 5 [PROJ] |

**Conclusions from the table.** (1) Rows 2 and 3: the balance law gives 1, buckling independent of shape needs more than 3. (2) Rows 6a and 6b: a proof of "hidden" must use the regular center at finite distance from flat space. (3) Rows 7a and 8: the norm with σ = 1 is below the threshold at the simplest vertices, so a proof of (C_σ) must carry more derivatives, or use the smoothness of the data in another way. (4) No single number on a cone orders the examples: Kasner is hidden with equatorial flux F = 0.09 < ¼.

---

## 6. What is closed, and what is machine-checked

"Closed" = a theorem can be stated today with this scope and support. **No line is a case of a full conjecture for generic one-ended asymptotically flat vacuum data without symmetry.**

### 6.1 Strong censorship

| no. | scope | class | support |
|---|---|---|---|
| 6.1.1 | Vacuum T³ Gowdy: open dense set of smooth symmetric data, both time directions | C⁰ | independent group; [REV REVIEW_ASTRA_GOWDY] |
| 6.1.2 | Einstein–scalar field on S³, one open set without symmetry. Not vacuum | C⁰ | independent group; [REV REVIEW_ASTRA_S3] |
| 6.1.3 | One scalar potential, every closed 3-manifold, open sets. Not vacuum | C⁰ | independent group, internal checks only |
| 6.1.4 | Data given inside a rotating hole that approach Kerr, 0 < \|a\| < M: extendible data across {v = ∞, u < u_f} are meagre | X | [REV SLAB_FULL; REVIEW_SLAB], no 2026 preprint |
| 6.1.5 | Two-ended data on a slice inside the hole near two Kerr metrics: development controlled up to the bifurcation sphere of the inner horizon; almost no timelike geodesic ends there; extendible data meagre | X | [REV BIFURCATION; REVIEW_BIFURCATION], no 2026 preprint |
| 6.1.6 | Cauchy data in 𝒟_w near two-ended Kerr: data with any class-X extension are meagre | X | [REV same], conditional on [PRE 2606.28253] with its proof, and on one outline |
| 6.1.7 | Cauchy data in 𝒟_w near Kerr at one end, arbitrary elsewhere: part u < u_f | X | [REV SLAB_CAUCHY; REVIEW_TWO_LINKS], conditional on the same preprint |
| 6.1.8 | In 𝒟, among settled data, 0 < \|a\| < M: meagre for u < U_\*(d) | X | [REV SLAB_CAUCHY, BIFURCATION]. Content only if settled data are not meagre |
| 6.1.9 | Compact Cauchy horizons: nowhere dense for smooth Ricci-flat extensions on closed Σ; absent for asymptotically flat data | smooth | [PROJ DEGENERATE] with PUB |
| 6.1.10 | No spacelike contact of positive measure, every datum | C², C⁰∩W^{3,2}_loc | [PROJ] from PUB 1204.1767, 1807.08306 |
| 6.1.11 | Every datum: no extension through a point whose exit curve has a sequence of C²-bounded rescaled pieces with a limit that is nonflat Kasner or has no repeated principal null direction | C⁰ | [REV STRONG_REDUCTION Corollary 3; REVIEW_STRONG 2]; distinct Kasner exponents: algebra in Lean |
| 6.1.12 | Extremal holes: area criterion; horizon data with \|a\| = M nowhere dense; exactly extremal exteriors nowhere dense (outline without radiation; claimed with earlier radiation and exact Kerr ends, EXTREMAL_FIRST); one-ended axisymmetric data have a_f = 0 | – | [REV], [REV], [OUT], [PROJ] (EXTREMAL, REVIEW_EXTREMAL, DEGENERATE) |

### 6.2 Weak censorship, vacuum

| no. | statement and scope | support |
|---|---|---|
| 6.2.1 | Definition W: generic ⇔ dense ⇔ no open set with Λ_R bounded | [REV FULL_WCC_REDUCTION]; abstract part [LEAN] |
| 6.2.2 | An outer trapped surface hides the compact region that it bounds. No predictability assumed | [REV same, 3.2] |
| 6.2.3 | E is a countable union of closed sets | [REV REVERSE_ORDER; REVIEW_REVERSE], with Definition 2 [HERE] |
| 6.2.4 | Vertices with two Killing fields, and F(ε,c), c < c\*: hidden. Bianchi II transitions and nonterminating Kasner sequences: hidden | [PROJ HIDDEN, TWIST_MODE, FAMILY_SPHERES, MARGIN] |
| 6.2.5 | No smooth or echoing vertex near flat space | [PROJ], ledger 3.3 |
| 6.2.6 | Λ < ∞ needs loss in ≥ 4 directions not in a closed hemisphere; no self-similar loss at a point of null infinity | [PROJ S1_WEAK, S1_VACUUM] |
| 6.2.7 | No loss of null infinity by weak one-center concentrations when no visible near end exists | [PROJ M1PRIME, M1_SCENARIOS], given PRE 2611.36865: claimed |
| 6.2.8 | Open sets of complete data near known stable solutions; necks excluded under stated bounds | [PUB], [PRE]; [PROJ NECK2] |

### 6.3 Analytic statements

| statement | support |
|---|---|
| Lemma A (compactness of towers), Theorem 2 and its abstract form | [REV REVIEW_TOWERS, REVIEW_REVERSE]; second part [LEAN], [LEAN-X] |
| Linear critical estimate on vertices with (H1), (H2); nonlinear all-order bounds near compact sets with (H1), (H2) | [PROJ CSIGMA_LINEAR, CSIGMA_NEAR]: claimed |
| Trapped balls persist under weak H²×H¹ convergence, and under C⁰ convergence with bounded first derivatives | [PROJ MARGIN Theorem 1], [PROJ GAS_LIMIT Theorem 1]: claimed |
| Two-sided one-ray criterion; trilinear energy estimate near flat space | [PROJ UNCERTAINTY], [PROJ M3A] |

### 6.4 Machine-checked
Status from LEAN_TOWERS.md and REVIEW_REVERSE.md; I ran no build.
- **`lean/Towers`:** `stable_limit_sets`, `enclosed_of_hidden`, `badTower_meagre`, `exists_M4_iff`, `proposition4`, `theoremL`, `complete_residual_iff_dense`, `m1'_iff`, `weak_censorship`, `weak_censorship_dense`. Hypotheses: the fields of `TowerSetting` and `Lifetimes` (Lemma A, Lemma 2, openness of trapping, enclosure, openness of {Λ_R > A}), and M1′, (C_σ), M4.
- **`review_reverse/Exit.lean`, not in the library:** the same chain with M4′ (`stable_tails`, `exit_univ_iff`, `weak_censorship_exit`), with three further geometric fields.
- **Other parts:** abstract category step (`Reduction`), rigidity and Kasner algebra (`Rigidity`), round-model results.
- **Not in Lean:** every statement on the Einstein equations in Sections 2 and 3, Theorem T-S, Lemma C, and the check in 1.5. No theorem of 6.1 is completely machine-checked. The types for ends and enclosures carry no geometry.

---

## 7. Plan

The order follows two rules: first what other steps depend on, then what has a method.

| order | run | exact first theorem | method? |
|---|---|---|---|
| 1 | **Referee of 1.4 and 1.5** | *Lemma C; and: the set of (y,𝒯) such that no admissible enclosure of scale < 1/m meets P_𝒯∩I⁺(q_l) is closed.* Then change the instance in Lean and add `Exit.lean` to the library | **yes** |
| 2 | **Referees of the claimed results**: CSIGMA_NEAR and CSIGMA_LINEAR; M1PRIME with M1_SCENARIOS; GAS_LIMIT Theorem 1; MARGIN; SETTLING_SLOW; EXTREMAL_FIRST | *CSIGMA_NEAR Theorem 1 with the boundary terms of the paradifferential calculus written out* | **yes** |
| 3 | **One exit near a hyperbolic limit** (first positive case of M4′) | *Let Λ be one echoing or homothetic vacuum limit with (H1), (H2), and one simple growing smooth mode, no other nondecaying mode except symmetries. If the end of x stays near Λ, there are y_k → x for which every tower near that of x leaves a fixed neighborhood of Λ, for every choice of slices.* | **yes** (weights of CSIGMA_NEAR and the usual exit argument). Conditional class: no unenclosed vacuum example is known |
| 4 | **(Tr) in one direction** | *For vacuum with plane symmetry or U(1) symmetry, in one dyadic block with energy κ in scale-invariant units: the energy at frequency ≥ 2ν at the end is at most the energy transported from frequency ≥ ν, plus Cκ^θ, θ > 0.* | partial (null structure is strongest there). TRANSPORT.md (pending) treats this |
| 5 | **(E_u)** | *For almost every u ∈ (u₁,u⁺) the spinor energy flux through the outgoing cone C_u is ≤ CM.* This makes Σm_jτ_j ≤ 2dE a statement for vacuum | **yes** for the flux; the lower bound for each object is open |
| 6 | **M7″ after quiet holes.** The case "exactly extremal after a finite time, with earlier radiation" is claimed (EXTREMAL_FIRST), so first its referee | then: *for data in 𝒟, null infinity up to one finite retarded time u and m_B(u) depend continuously on the data.* After that the named missing statement: an early perturbation followed until the hole is quiet enough | first **yes**; last **none** (linear stability of extremal Kerr) |
| 7 | **(Enc) for admissible enclosures** | *Proposition 4 of STRONG_REDUCTION for enclosures with (e1), (T), and n < ν(s) in place of C² bounds* | partial (Lemma C uses the same contact argument) |
| 8 | **(L_ς)** | *Kerr is stable for finite time for data in 𝒟^{(ς)} that are Kerr outside radius ρ, with a threshold independent of ρ, until the solution is small in the norm of [PRE 2609.40068]* | yes in principle; it is a complete stability proof |
| 9 | **(R2) for a general vertex** | *A homothetic vacuum metric with regular center and smooth past cone has no invariant measure of trapped null geodesics with p·K ≠ 0* | **none** |
| 10 | **Problem O₁** | *For a homothetic vacuum vertex with regular center and metric smooth across N there is an identity over P that expresses ∮w\|χ̂\|² on a section of N, w > 0, by quantities with a sign.* Test first on Kasner, g_ε, the formal exteriors 2.31 and 2.44 (it must fail there), and the sigma model | **none** |
| 11 | **Long-lived small strong objects near null infinity** (M1′ case 1) | *For an open set of data in X_R the scenario "infinitely many black holes with masses → 0 cross every late cone" does not occur* | **none** |

**No method at present:** (R1) compactness in the middle zone; M4′ for general limit sets; M1′ case (1); M6° for large data; M8\*(i) for one-ended holes; (iii).
Runs 9 to 11 are justified because their statements occur in the main chain, and not because success is near.
Each assumed statement can be false. An open set of data with stable unenclosed ends with towers refutes M4′. If such ends are visible and end null infinity on an open set, it refutes weak censorship. No result here excludes it.

---

## 8. Limits of this file

### 8.1 Files
**Read in full:** ESTABLISHED, TOP_DOWN_2, TOP_DOWN_3, REVIEW_TOWERS, LEAN_TOWERS (with `Towers/Main.lean`, `Exit.lean`), M1PRIME, M1_SCENARIOS, CSIGMA_LINEAR, CSIGMA_NEAR, REVERSE_ORDER, REVIEW_REVERSE, STRONG_REDUCTION, REVIEW_STRONG, GAS_LIMIT, BUCKLING, UNCERTAINTY, MARGIN, FULL_WCC_REDUCTION, SETTLING_SLOW, EXTREMAL_FIRST. "Read" does not mean that I checked each proof.
**Read in part:** S1_WEAK, SHEAR_INEQUALITY, STRAIN_TRAP, EXTERIOR, RATE_ONE, M3A (result tables), BIFURCATION, REVIEW_BIFURCATION, SLAB_CAUCHY (statements), `lean/INDEX.md` (Section 5.5).
**Pending:** TRANSPORT.md contained only a list of section titles when this file was finished. SETTLING_SLOW.md and EXTREMAL_FIRST.md were complete but have no review; their statements are marked claimed.
**Not read:** all other files. Statements from them are quoted through the files above.
No external source was opened, no computation was made, no Lean build was run, and no existing file was changed.

### 8.2 Disagreements between files, and which one is followed

| point | files | followed |
|---|---|---|
| M4 needs only "no hidden germ" | TOP_DOWN_3 2.3; REVIEW_TOWERS 3.6 | review: "unenclosed" is a necessary hypothesis |
| (C_σ) for any σ > 0 | UNCERTAINTY, TOP_DOWN_3; REVIEW_TOWERS 2.7 | review: σ ≥ 1 |
| σ ≥ 2 for the whole list | STRONG_REDUCTION 1.2; REVIEW_STRONG 2.6 | review: σ ≥ 1; C² bounds only as a hypothesis of Propositions 2, 4 |
| route through M2 removes M3 (b) to (d) | TOP_DOWN_3; REVIEW_TOWERS 4 | review: not proved |
| M4′ makes one of the assumptions weaker | REVERSE_ORDER; REVIEW_REVERSE 3.2 | review: only at one datum, not in content |
| "the interior orbit alone decides hidden germs" | REVERSE_ORDER 4.2; REVIEW_REVERSE 4.2 | review: only with hypotheses (a) to (c) there |
| strong count 6 → 5 as a reduction; parts 7 → 6 | STRONG_REDUCTION; REVIEW_STRONG 6 | review: 5 listed, 7 by parts before and after |
| past set of an interior seed contains the whole late event horizon | STRONG_REDUCTION Lemma 6; REVIEW_STRONG 4.1 | review: the late exterior, and only a part of the horizon |
| (C_σ) with "compact trace" | REVIEW_TOWERS; STRONG_REDUCTION, REVIEW_STRONG | later: "near" |
| "enclosed" with intrinsic diameter; versions A, B | REVIEW_TOWERS row 21; REVIEW_STRONG 1.4 | the defect is accepted. In place of versions A and B: Definition 2 here |
| κ up to 0.774 in F(ε,c) | CSIGMA_LINEAR; CSIGMA_NEAR | later file: a value over a short window; the limit is 0.6800 |
| (H2) for F(ε,c) only for small c | CSIGMA_LINEAR; CSIGMA_NEAR | later file: all c < c\* (neither is reviewed) |
| the sharpness theorem of 2611.36865 as a control | M1PRIME 2; M1_SCENARIOS 1 | later file: it rescales trapped data, so it is no evidence for loss through weak waves |
| (Set₁ʳ) is needed near two-ended Kerr | STRONG_REDUCTION, REVIEW_STRONG; SETTLING_SLOW | not decided: the later file has no review, and its statement is for 𝒟^{(ς)} only |
| remaining radiation in the extremal case | STRONG_REDUCTION 3.2: one number η ≪ ε²; EXTREMAL_FIRST 3.1 | later file, marked claimed: ≪ ε² for the horizon flux, ≪ ε for the mass loss |
| F closed and nowhere dense | older summaries; LEAN_TOWERS 2 | Lean: closed, not nowhere dense in general |

### 8.3 New here and not reviewed
Definitions 1 and 2, Lemma C, the table in 1.5, the remark on area in 1.4, the last column of 4.1, the reading of L1, L5, L7 with Definition 2.

### 8.4 Places where an error is most likely
1. **Lemma C, steps 2 to 4:** slices with strong boosts. The constants must be at most exponential in a power of n. This decides the choice of ν. If it fails, a more slowly growing ν may be necessary.
2. **Definition 1 and the Lean field `enclosure`:** one constant for each index (i,κ) needs one quality number for all towers of the index. It uses compactness of 𝒟_n and a fixed margin 1/κ.
3. **Acausality** of slightly smaller tower slices, and openness of admissibility when a part of the slice lies near Σ. Definition 1 demands I⁺(Σ) for this reason.
4. The claimed inputs of 3.1 and 3.2 have no second reader. The counts of Section 4 do not depend on them.

**Plain meaning.** The proof plan for both conjectures is now exact. For the weak conjecture three unproved statements remain, for the strong one five, which contain seven different difficulties. A computer has checked that the three imply the weak conjecture. One definition was empty and is repaired here. The center has not moved: nobody can show that a collapse of pure gravity that repeats at moderate strength, and is not covered, is unstable.
**Implication:** the next useful work is the check of the repaired definition and of the newly claimed estimates, and then the first positive case of the instability statement. **Verdict: good for exactness, neutral for the conjectures.**
