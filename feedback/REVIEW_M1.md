# Referee report: null infinity (M1PRIME Theorem 1, M1_CONE, TRANSPORT, M1_SCENARIOS) (2026-12-31)

One referee (AI), one session. Read in full: ESTABLISHED, TOP_DOWN_4, REVIEW_ENCLOSED, M1PRIME, M1_SCENARIOS, M1_CONE, TRANSPORT, with the logs of their scripts. In part: FULL_WCC_REDUCTION (1, 3, 8), S1_WEAK (3 to 5), S1_VACUUM (7).
External sources, TeX opened: Li–Zhu 1406.0048 (statement, lemmas, structure, 4.2, 4.5); Luk–Rodnianski 2009.08968 (Theorems `ext.thm`, `thm:ext.est`, equations).
Script: `review_m1/check.py`, `check.log`. [P] = M1PRIME, [Sc] = M1_SCENARIOS, [MC] = M1_CONE, [Tr] = TRANSPORT, [W] = FULL_WCC_REDUCTION, [SW] = S1_WEAK.
"Holds" = I followed the argument and found no error. It is not a refereed proof.

## 0. Result

| item | verdict |
|---|---|
| 1. [P] Theorem 1 with F1, F2 | **holds after repair.** Three repairs: the end of the interval on T_v (a gap in the written proof), a convention for irregular cones, and more derivatives in u. One elliptic step (2.3) not checked |
| Li–Zhu's lower bound | **not used; it is a misprint-type error of the paper** (Section 1.2) |
| 2. [MC] Part A | **holds after small repairs.** Constants are not circular. Conclusion must be worded as "no wave chart with strain < ε₀ exists" |
| [MC] Part B | **holds**, with one clause added to Corollary 4 |
| [MC] Part C | **holds**, with changed wording |
| 3. [Tr] Theorem A | **holds**, no further hypothesis |
| [Tr] Theorems 1 to 3 | hold as conditional statements. [MC] does **not** prove (S), (K); it makes them unnecessary for M1′ |
| 4. [Sc] Theorem 3 | **the constant 2 is false; 4 is correct** for u = (t−r)/2. One hypothesis on the size of the objects is also needed |
| [Sc] Proposition 6 | **holds** as a local exact solution |

M1′ is not proved. Number of assumed statements for weak censorship: 3, unchanged.

---

## 1. M1PRIME Theorem 1

### 1.1 Steps

| step | verdict | reason or repair |
|---|---|---|
| definition of u⁺, 𝒩 | **repair A** | below |
| 1, late cones are compact | holds after repair A | [W] 8.1 gives compact closure. It does not give that T_v has no focal point before the loss: for fixed v the number V(u₂) of the segments can exceed v when u₂ → u⁺. So "𝒩 is finite" is not shown |
| 2, boost and scaling | holds | with λ² = ε₀v/d the exponents k/2+b/2−p agree with the table; α (p = 5, b = 2) gives v^{−3} |
| 3, incoming norm | holds | dimensions of (3.1) checked: scaled ‖·‖² = v^{−1}∫∫\|Ξ\|²du dω for i = j = 0 |
| F1, sphere and outgoing cone | holds | α is the right free quantity. Codazzi, Bianchi, and the rates of the table in [Sc] 2.1 are correct; all sources r^p·(…) are O(r^{−2}) |
| F1, reference data | holds, one formula wrong | the scaled original normals give r = K₀(1+s) and trχ = 2/(1+s), not 2/(s+K₀). The difference is O(s^{−2}), so the condition of the theorem holds (`check.py` 4) |
| F1, extension in u | **gap, repair B** | the reflection starts at a constant affine value u_e′. The loss does not occur at a constant affine value |
| order of constants | holds | D, ε(D), ε₀, c₁, ε₁, V. C₀ depends on ε₀ (universal). ε of Li–Zhu depends also on the isoperimetric constant of S₀,₀, which their list omits. It is universal here |
| return to M | holds | the pasted development is a globally hyperbolic extension. It is not needed that T_v is achronal in M: the argument is applied to the immersed patch |
| F2 | holds except (2.3) | the four weights cancel the trχ terms (W+2−2p = 0). The two Gronwall steps close. The top-order Hodge estimate (2.3) is quoted by the author and **not checked** by me |
| 6, contradiction | holds after repair B | |

### 1.2 Li–Zhu: the lower bound
The quoted lemma ("Gronwall type estimates", label `evolution`) in fact contains **two** lower bounds:
 outgoing: "C^{-1}r^{-3/2} ≤ Ω|χ̂| + |Ωtrχ − mean| ≤ Cr^{-3/2}"; incoming: "C^{-1} ≤ Ω|χ̲̂| + |Ωtrχ̲| ≤ C".
1. The outgoing one is false on a Minkowski light cone, where the left side is 0. It also contradicts the rate p(χ̂) = 2 of the paper and the paper's own example, in which "χ̂ ≡ 0" on C₀.
2. A third lower bound of the same type, "C^{-1} ≤ r(Ω−1) ≤ C", occurs in 4.2 and is false in Minkowski space.
3. The inequality needs upper bounds only. For a (0,s) tensor, |D̲|φ|| ≤ |D̲φ|+s|Ωχ̲||φ|, and the area element changes at rate Ωtrχ̲. An older version of the lemma, left as a comment in the TeX file, has no such hypothesis.
4. When the paper verifies the hypotheses (after its first lemma in 4.2) it quotes only the bootstrap **upper** bound 𝒪 ≤ Δ₁, r ~ 1+u̲, and the bounds for Λ, λ.

**So the reading of [Sc] is correct.** T_v may be nearly a null plane.
Main theorem as quoted: "Then there exists an ε>0 depends on 𝒪₀, 𝓡₀, 𝓡̲₀ and a global optical function u such that the solution of vacuum Einstein equations exists in a global double null foliation 0 ≤ u̲ < +∞, 0 ≤ u ≤ ε." It is stated for complete spheres, so F1 is necessary.

### 1.3 Repair A (convention)
Put P⁺ = ∪_{u₂<u⁺}I⁻(W(u₂)), as in [MC] 2.2. 𝒩(v,ω;u₁) is the norm over the generators of T_v in the patch, from C_{u₁} up to the exit from P⁺. **𝒩 := ∞ if this piece is not a smooth immersed null hypersurface.** Then Theorem 1 is meaningful for every late v. The compactness argument of [W] 8.1 applies to all these generators, also after they leave ∂D⁺(B).

### 1.4 Repair B (the end of the interval)
**The gap.** u⁺ is a value of the retarded time at null infinity. On T_v the author uses the affine parameter and identifies the two. Li–Zhu say themselves: "the global optical function u is not coincide with the function s̲ on the initial incoming null cone C̲₀ in general". In scaled units the two differ by up to C(D)ε₀². But the original cone may be regular only a very small amount beyond ∂P⁺. A cut at one affine value then stops too early in some directions, and the solution does not reach u⁺ there.

**The repair [argument here, not refereed].** Assume 𝒩 < ε₁ for all ω ∈ O at one v ≥ V.
1. Let 0 ≤ β ≤ 1 be smooth, β = 1 on O′, β = 0 near ∂O. For τ ∈ [u₁,u⁺) let N_τ be the outgoing null hypersurface that ends at the cut u = U_τ(ω) := u₁+(τ−u₁)β(ω) of null infinity. In scaled angles β varies by O((d/v)^{1/2}), so N_τ is a small change of a cone u = const.
2. Claim: N_τ meets T_v over O in a graph {affine parameter = φ_τ(ω)} with ‖φ_τ−(U_τ−u₁)‖ ≤ ε₀^{5/4} in scaled units, in N₀ derivatives. This holds for τ = u₁, and near ∂O it is trivial. So no domain is lost during the argument.
3. *Closing.* Cut the data of T_v along φ_τ (or φ_τ+δ′ with small δ′), extend by reflection, and use F1. In the new solution |logΩ| ≤ C(D)ε₀ on T_v, with angular derivatives, from D̲logΩ = ω̲ and Ω → 1. Hence ‖φ_τ−(U_τ−u₁)‖ ≤ C(D)ε₀^{3/2}, which is better than the claim for small ε₀. The set of τ is open and closed.
4. The bounds are uniform for τ → u⁺. So φ_{u⁺} is a smooth graph. T_v is regular beyond it by a positive amount (compactness). One more use of F1, cut at φ_{u⁺}+δ′, gives a segment beyond u⁺ over O′. ∎

**Price.** An extension across a graph turns angular derivatives into u-derivatives. So the norm with j ≤ 3 is not sufficient for this proof. Replace (3.1) by
 𝒩 := Σ_{i+j≤N₀} d^jv^{−1/2}(d/v)^{i/2}‖∂_u^j∇_ω^iΞ‖, N₀ universal, no separate limit on j.
The words "up to 3 derivatives in u" in [P] 0.2 are not confirmed. The numbers 6, 3, 12, and 1/6 in [P] 3.2 and [Sc] 4.1 change; no conclusion that uses only "finitely many derivatives" changes.

### 1.5 The statement I sign
> **Theorem 1 of [P], repaired.** *There are universal ε₁ > 0, C₀, N₀. Let x ∈ X_R, null infinity lost, no visible TIP with compact trace. For each direction ω₀ lost at u⁺, each neighborhood O of ω₀, and each u₁ < u⁺ there is V such that for every v ≥ V some ω ∈ O has 𝒩(v,ω;u₁) ≥ ε₁, with 𝒩 as in 1.3, 1.4.*

Conditions: Li–Zhu 1406.0048 as published (I did not check its proof), and the elliptic step (2.3). It is a statement on the **first** loss, and "lost" means loss of a segment with the strong regularity in the definition of u⁺.
Not checked: [P] Theorem 3 (preprint 2611.36865). [P] Theorem 2: steps (i), (ii) read, hold.

---

## 2. M1_CONE

### 2.1 Part A, step by step

| step | verdict | reason or repair |
|---|---|---|
| 2.1, limit metric and weights (2.2) | holds | recomputed (`check.py` 5) |
| 2.2, region P⁺ | holds | for the 4-dimensional cells use the argument of [W] 8.1 with causal curves in place of generators: a sequence without limit in M gives an inextendible curve in the closure of P⁺ with compact trace, against (H) |
| 2.4, h_VV = h_VX = 0 on C_{u₁} | repair of wording | exact for the generator direction L at each point (h_LL = h_LA = 0). In the fixed frame of a cell it holds at the center; elsewhere h_VV, h_VX are O(1) combinations of the other four components, which are small. No consequence |
| Lemma 1 | **holds** (2.2) | |
| 2.5, injectivity | **holds** (2.3) | |
| Prop. 2, step 1 | holds | vh solves the flat equation, since □ of v²·m̃ on scalars is v^{−3}□̃(v·) and both metrics have scalar curvature zero |
| step 2 | holds | the h_ab are treated as scalars in the fixed Cartesian frame |
| step 3 | holds | each error term has one factor ‖∂h‖_∞ or ‖h‖_∞ and one top norm. Gagliardo–Nirenberg is used on a region with uniform Lipschitz constant. For this ∂P⁺ must be a graph over (w,y) with bounded slope: it is generated by null geodesics that stay in the strip, and in a cell of small strain they have slope ≤ C |
| step 4 | holds | the sign error of the slices w = const is C(M)\|h\|\|∂_wΨ\|², controlled by the flux on u = const after integration in u |
| step 5 | holds | measure and weights recomputed: M^{−1−i−2l} on w = const, M^{−2l} on u = const |
| step 6 | holds | (3.3) re-derived (`check.py` 6). The new cell must be recentered **in the old cell** (null rotation ≤ C), before the scaling. The text says so |
| Theorem 1 | **holds**, given the repaired [P] Theorem 1 | k = 12 must be replaced by k ≥ N₀+4. k is free in Proposition 2, so this has no cost |
| Remark 1 | holds, and is essential (2.4) | |
| Remark 2, and 0.4 "bounded logarithmic length" | **repair of wording** | the bound is C(1+log⁺(K(V₀)/ε₁)). K(V₀) is not bounded in V₀. So each quiet run is finite, and its length has no uniform bound |
| Remark 3 | holds in outline | the q\*-terms must be carried through the product. Written too briefly to sign |
| Remarks 5, 6 | hold | |

### 2.2 Lemma 1 (second reading, as the author asked)
1. *Source.* On C_{u₁} the functions F are Cartesian functions of (v,ω). The area radius differs from the flat one by O(M log v). So □_gF = O(r^{−2}log r), not O(r^{−2}). The transport equation ∂_v(rδ∂_ux^a) = O(r^{−1}log r) then gives **δ∂_ux^a = O(r^{−1}log²r)**. The lemma needs only a limit 0. *Repair: one more logarithm.*
2. *Corner.* On T_{V₀} the x^a are flat functions of (u,ω) with u affine and g(∂_u,∂_v) normalized at the corner. So δ∂_ux^a = 0 there. There is no compatibility condition beyond continuity, since □_gx^a = 0 is a linear characteristic problem and all transversal derivatives at the corner follow from the equation.
3. *The size of T_{V₀}.* On T_{V₀} away from the corner nothing is small. This is correct in the text: K(V₀) is only finite.
4. *Higher derivatives in U.* g^{UU} vanishes on C_{u₁} because the cone is null. In conformal form ∂_w(∂_U^jΦ) = Δ_yΦ_{j−1}+…, integrated over a bounded w-interval. So Φ = vh′ stays bounded up to logarithms, and h′ → 0. The starting values at the corner in the cell at V₀ are derivatives of the geometry on C_{u₁}, which are O(d/V₀) up to logarithms.
5. *Uniformity in V₀.* All constants depend on C_{u₁} only. So q\*(V₀) → 0. The lemma needs that all mixed derivatives up to order k+1 are bounded at their rates on C_{u₁}. F2 gives this.

### 2.3 Injectivity of the chart (the argument that is missing)
"Close to the identity in C¹" has no meaning without a second chart. Use this:
1. |h′| ≤ δ₀ means that the matrix g(dx^a,dx^b) is invertible. So the map is a local diffeomorphism.
2. From each point follow the curve of flat ∂_u (fixed flat v, ω) to the past. It is transversal to ∂P⁺ and enters P⁺. It is tangent to T_{V₀} in the flat picture, so it does not leave through T_{V₀}. It reaches C_{u₁} after u-length ≤ 1+Cδ₀.
3. Two points with the same chart value have curves that end at the same point of C_{u₁}, where the chart is injective, with the same length. So they are equal. ∎
With (2.3) of [MC] the set of good u on each cone is open and closed. **So "the chart fails first" does not occur below the strain threshold.** Holds.

### 2.4 Circularity, and "large strain could be a gauge effect"
**Constants.** Order: N₀ and ε₁ (from [P]); k; C₀; M; ε₀, δ₀; then x, u₁, O; then V_\*. K(V₀) is large and depends on x, but it enters linearly. ε₀ does not depend on it, and not on ε₁. **No circle.**

**Gauge.** The objection is correct for the phrase "the strain is ≥ ε₀". It does not make the theorem empty.
- *What is invariant.* The proof uses only: wave coordinates, and h′ → 0 on C_{u₁}. So the conclusion is: **no** wave chart of this class has strain < ε₀ in all late cells. This is a statement on the spacetime.
- *It separates.* If null infinity extends regularly beyond u⁺ near ω₀, the charts with large V₀ have strain → 0. So the condition holds for losses and fails for regular segments.
- *What does not follow.* It is not shown that a curvature or an energy is large at the scale of a cell. A solution with small invariants in each cell, but without a good chart that joins the cells, is not excluded. The missing statement is: *if s²|Riem| ≤ ε in all late cells, then there is a wave chart with strain ≤ C·ε^θ* (outline only: [C] Theorem B).
- So these sentences must be weakened: "trouble far away needs waves or objects that are strong at their own scale" (Plain meaning), and "strained cones recur".

### 2.5 The statement I sign for Part A
> **Theorem A1.** *There is a universal ε₀ > 0. Let x ∈ X_R, null infinity lost, no visible TIP with compact trace, ω₀ lost at u⁺, O ∋ ω₀, u₁ < u⁺. For all large V₀ the chart of [MC] 2.3 that starts at T_{V₀} does not have strain < ε₀ in all cells over O with V ≥ V₀. The same holds for every wave chart over O whose cell components tend to 0 on C_{u₁} with k+1 derivatives.*
>
> **Proposition A2** *= [MC] Proposition 2, with k ≥ N₀+4.*

Conditions: as for [P] Theorem 1. First loss only.

### 2.6 Part B

| item | verdict | reason or repair |
|---|---|---|
| Lemma 3, ∫_{A(q)}D²dω ≤ 4π | **holds** | the area of the section of T_c by ∂J⁺(q) does not depend on the shape of the section. The Jacobian from directions at q is ≤ s². With s = c/D this is D²dω ≤ dΩ_q. Overlaps have the good sign |
| Theorem 2 | **holds** | first variation: δu = σ/D. The derivative of a monotone function integrates to at most the increase. ω ∈ A sees all earlier points of η. Hölder checked, also numerically (`check.py` 8) |
| Corollary 4 | **holds after repair** | "for all late q" must read **"for all q ∈ P outside a compact subset K of M"**. Curves from Σ have bounded length in J⁻(K). After that dG/dτ ≤ −cG^{3β/2}, 3β/2 < 1, and G > 0 as long as q is seen: A(q) is open and nonempty. Also U > u\* must be fixed |
| spherical symmetry | holds | A(q) = S² |
| "smooth window", "pointlike end", "rim" | heuristic | the powers give β = ½, correct; that such ends have such windows is not proved |
| 4.4, remaining case | holds | the set A_∞ = ∩_qA(q) has measure zero (countable cofinal chain) |

> **Signed.** *(Null energy condition.) A TIP with compact trace for which a set A of directions of positive measure satisfies u_q(ω) < min(U,u\*(ω)) for all q ∈ P, ω ∈ A, is near, with sup_Pd(Σ,·) ≤ (4π/|A|)^{1/2}(U−u_min), u = t−r. The same conclusion holds, without this bound, under the repaired Corollary 4.*

Lemma 3 is close to known area comparison along light cones. No novelty statement can be made from the searches in the files.

### 2.7 Part C

| item | verdict | reason or repair |
|---|---|---|
| M1″(Λ) ⇒ M1′(Λ) | **holds** | Λ_R ≤ m gives u⁺ < ∞. (V) and "visible ⇒ unenclosed" (version A) give (H). (R1), (R2) contradict [P] Theorems 1, 3 and Theorem A1. This closes the gap that REVIEW_ENCLOSED found (clause on ends that are not near) |
| case (R1), "weak about one center" | conditional | needs preprint 2611.36865, not checked. Without it delete these words; the implication then needs no preprint |
| M1″ equivalent to M1′ | holds | as the author says. No content is removed |
| "false only if (a) or (b)" | holds | correct negation of (V), (R) for generic x |
| "realized by 1, 2, 3" | classification only | strong/diffuse is exhaustive by definition. The subdivision of 2 is conditional ([Sc] 3.4) |
| "at least four directions that are not in one closed hemisphere" | **repair** | [SW] 3.5 proves: at least four directions, and the lost set violates (ℋ). A closed set in a closed hemisphere that meets every antipodal pair of the boundary circle is undecided |
| M1′(Λ) ⇒ M1′(Λ°) | holds | Λ ≤ Λ° |
| clause (c) for Λ° | holds as a dichotomy | from S1_VACUUM Proposition 6 (read, holds). The energy clause from [SW] Proposition 5 was not checked |

---

## 3. TRANSPORT

### 3.1 The unconditional result (Theorem A)

| step | verdict | reason |
|---|---|---|
| source | holds | the estimates quoted from 2009.08968 agree with the TeX (`thm:ext.est`): ∂_uη̲ in C⁰_vL²_uW^{2,2}; ∂_utrχ in L²_uC⁰_vW^{2,2}; ∂_utrχ̲ in C⁰_vL¹_uW^{3,2}; ∂_uχ̂ in L²_uL²_vW^{2,2}. Equation for ∇₄χ̲̂, ω = −½e₄logΩ, e₄ = Ω^{−1}∂_v also agree |
| 1, equation (3.1) | holds | Ω removes ω. χ·χ̲̂+χ̲̂·χ = trχχ̲̂+(χ̂·χ̲̂)γ in dimension two, so −½trχ+trχ = +½trχ (`check.py` 3) |
| 2, one u-derivative on 𝒜 and B | holds | the worst term χ̂∂_utrχ̲ is in L²_vL¹_uL²(S) |
| 3, commutator and N^{−1/2} | holds | L¹_u → L²_u for the high part costs N^{−1/2} |
| 4, Gronwall | holds | ∫‖𝒜‖_∞dv ≤ Cv^{1/2} |
| gain N^{−1} "if \|χ̲̂\| is bounded" | repair | the sources then lie in H¹_u because ∂_utrχ̲ ∈ L²_u; this uses ω̲ ∈ L²_u also, which holds in the class |
| remark on weights Θ² | not a theorem | it assumes the weights |

> **Signed.** *Theorem A as stated: for data with the Luk–Rodnianski norms ≤ D₀ and v ≤ ε(D₀,I), ‖Π_N(χ₀Ωχ̲̂)(v)‖ ≤ e^{Cv^{1/2}}(‖Π_N(χ₀Ωχ̲̂)(0)‖+Cv^{1/2}N^{−1/2}), C = C(D₀,I,χ₀).*

*Scope.* Bounded angular derivatives, one block that is thin in v. It says nothing on many blocks or on angular scales that shrink. "No further hypothesis" is correct in this sense only.

### 3.2 The conditional results

| statement | verdict |
|---|---|
| Theorem 1 | **holds under (S), (K).** Current, sign of J, and the interpolations checked: each remainder term is ≤ CΛ³A₁·(top norm), and A₁·ΘV = Θ²AV |
| Theorem 2 | **holds under (S), (K′).** The kernel of [P_N,f]∂_u is ≤ CA₁N(1+N\|u−u″\|)^{−3} |
| Corollary 4 | holds under (S), (K). The bound φAW ≤ C(E/v)^{1/2} needs in addition that the beam has amplitude comparable to its supremum on a fixed part of its volume; a supremum alone does not bound E from below |
| sum over blocks with finite Bondi mass | outline, as marked |
| Lemma 5, Theorem 3 | hold under (S), (K), x ∈ ℝ². The sphere version is an outline |

### 3.3 What M1_CONE replaces
- [MC] does **not** derive (S) or (K) for a general solution. Below strain ε₀ the first part of (S) follows. The two-sided condition (K) is not derived, and [MC] says so.
- It replaces the *use* of (S), (K) in M1′: Proposition 2 needs no cone condition, and it covers crossings without focal point, lost regularity, and the sphere.
- The sharp factor 1+C(Θ²AV+μ) is not recovered. Theorems 1 to 3 of [Tr] stay conditional and are no longer in the main chain.
- So items (3a), (3b) of [Tr] Section 6 become one item: *no wave chart of the class of Theorem A1 has strain < ε₀ in all late cells.* The words "(S) and (K) are removed" are acceptable for M1′ only.

---

## 4. M1_SCENARIOS

### 4.1 Theorem 3: the inequality Σ(rest mass × lifetime) ≤ 2dE
1. *Current and (3.1).* grad u = −½L, div J = −½T(L,∂_t) ≤ 0, the weight is ≤ d. **(3.1) holds.** Σe_jΔu_j ≤ dE holds, with e_jΔu_j defined as the integral of ½T(L,∂_t) over region j.
2. *The constant.* **Fails at the line "du/dτ ≥ 1/(2γ_j)".** For u = (t−r)/2 one has du/dτ ≥ γ(1−|v|)/2 = 1/(2γ(1+|v|)) ≥ 1/(4γ). So e_jΔu_j ≥ m_jτ_j/4.
 *Counterexample to the constant 2:* one particle that moves radially outward and crosses the strip has mτ = 2(1+|v|)·dE, which tends to 4dE for |v| → 1 (`check.py` 1).
 **Repair: Σm_jτ_j ≤ 4dE.** If u and d are measured in t−r, the constant 2 is correct. [P] 5.2 uses t−r, [Sc] uses (t−r)/2.
3. *Extended objects.* The proof replaces T(L,∂_t) by E_P−P_r with one radial direction. This fails for objects with large angular extent: a piece of a radially expanding null shell with half-angle a has rest mass ≈ aE/√2, and T(L,∂_t) = 0 on it (`check.py` 2). **Repair:** require angular extent s_j/r ≤ c₀/γ_j. For objects with m_j ≥ c·s_j this holds at late v, since γ_js_j ≤ E/c and r ~ v.
4. *Consequence 2* becomes Σs_j² ≤ 4dE/c. Consequences 1 and 3 are not changed in content.

> **Signed (flat space, dominant energy condition).** *Σ_je_jΔu_j ≤ dE for disjoint regions in the strip. For objects with m_j ≥ c·s_j in v ≥ V(E,c) also Σ_jm_jτ_j ≤ (4+o(1))·dE, u = (t−r)/2.*

It is not a statement on vacuum. (E_u) is an assumption: total flux bound in outline, lower bound per object assumed.

### 4.2 Proposition 6: the null dust beam
- Ric(L̲,L̲) = 8π·4μ, E = 2πW²dμ, V = 8E/(W²d), focus at ℓ ≤ d+W²/(8E): **holds** (`check.py` 7).
- The profile H is not bounded: it grows like log|x_⊥|. This is slower than quadratic, so the solution is globally hyperbolic by known results on plane-fronted waves (from memory, not opened). The density has a jump, which can be smoothed.
- "No trapped surface": there is a parallel null vector field, so no closed trapped surface. Holds.
- It is a local solution with parallel rays and is not asymptotically flat. The global version (four beams, Λ finite, Λ° infinite) and the vacuum version are outlines. They must not be used as examples of data.
- Correct use: energy, mass/size, and the absence of trapped surfaces do not exclude focusing of all late cones, if frequency is not limited.

### 4.3 Not checked
[Sc] Propositions 1, 2, 5 and Theorem 4 (model): read, no error seen, not verified line by line.

---

## 5. The null-infinity lemma: remaining content, final wording

Version A of "enclosed". E_A = data with a near TIP that no outer trapped region meets finally. **Class 𝒲** = wave charts over O as in Theorem A1.

> **M1′ (Λ) [ASSUMED].** *If 𝒪 ⊂ X_R is nonempty and open and Λ_R ≤ m on 𝒪 for some R, m, then E_A∩𝒪 is nonmeagre.*
> **M1′ (Λ°) [ASSUMED].** *The same with Λ°_R in place of Λ_R.* It follows from M1′ (Λ).

> **M1″ (equivalent target).** *Let 𝒪 be as above, and let all near TIPs of generic x ∈ 𝒪 be enclosed. Then nonmeagre many x ∈ 𝒪 satisfy both:*
> *(V) each visible TIP with compact trace is seen in the limit from a set of directions of positive measure, or satisfies the repaired Corollary 4;*
> *(R) for some ω₀ lost at u⁺, some O ∋ ω₀, some u₁ < u⁺: either one cone T_v, v ≥ V(x,u₁,O), has 𝒩 < ε₁ on every patch over O; or some chart of the class 𝒲 has strain < ε₀ in all late cells over O.*

(If preprint 2611.36865 is accepted, "or is weak about one center" can be added to the first alternative of (R).)

**What must be excluded.** For generic x in an open set with bounded Λ_R:
1. a visible TIP with compact trace and unbounded time separation, seen in the limit only from directions of measure zero; or
2. near every direction of first loss: every late cone has a patch with 𝒩 ≥ ε₁, **and** no chart of the class 𝒲 has small strain at all late cells. Known possible forms: infinitely many small black holes or other long-lived strong objects; brief strong objects that use energy again; waves without strong balls.

**For Λ:** in addition the lost directions violate (ℋ), so there are at least four.
**For Λ°:** the same, and there are domains B_j → ∞ with incoming null geodesics from ∂B_j that are inextendible with affine length ≤ m+1/j; they end in infinitely many different TIPs with compact trace that are not visible, or they leave every compact set in finite affine length. Focusing of late cones alone does not make Λ° finite.
**Per-direction definition (M10′):** if u⁺ = ∞, every direction is complete. So a lost direction in the sense of W″ gives a first loss, and 1, 2 apply. The condition (ℋ) is then not available, and one direction is sufficient.

---

## 6. Ledger

| result | may enter? | wording |
|---|---|---|
| [P] Theorem 1 | **yes**, conditional on Li–Zhu and step (2.3) | Section 1.5, with N₀ derivatives |
| [MC] Theorem 1, Proposition 2 | **yes**, same conditions | Theorem A1: "no wave chart with strain < ε₀". Not: "curvature or waves are strong" |
| [MC] Theorem 2, Corollary 4 | **yes** | Section 2.6 |
| M1″ ⇒ M1′ for Λ and Λ° | **yes** | Section 5. Count stays 3 |
| [Tr] Theorem A | **yes** | with its scope: angularly regular class, one thin block |
| [Tr] Theorems 1 to 3 | only as conditional on (S), (K) | – |
| [Sc] Theorem 3 | **yes**, as a flat-space result | constant 4, small angular extent |
| [Sc] Proposition 6 | **yes**, as an obstruction to a method | local, null dust |
| [P] Theorem 3; [Sc] Theorem 4; (E_u); global beam; exclusion of scenario 2 | **no** | not checked, model, or outline |

Entry 1.5 of the ledger needs no change.

**Lines of older files to change.** [P] (3.1), 0.2, 3.2 step 1; [P] 3.2 "Scales" and [Sc] 4.1 (exponents 6, 3, 12). [Sc] 0.4, 3.3, Section 5 item 1 (2dE → 4dE), 2.1 (trχ formula; F1 step 5). [MC] Lemma 1 (log²), 0.4, 2.5 (injectivity), Corollary 4 ("late"), 5.1 ("closed hemisphere"; strain wording), k = 12. TOP_DOWN_4 lines 252, 255.

## 7. Where an error in this report is most likely
1. **Repair B.** The continuity argument is short. It uses that angular derivatives of logΩ up to order N₀ are small on T_v. For orders ≤ 3 this is in Li–Zhu. For higher orders it needs F2 with constants that depend only on the size of the data.
2. **Step (2.3) of F2**, not checked. If it fails, all statements that use [P] Theorem 1 return to "conditional".
3. **∂P⁺ as a uniform Lipschitz graph** ([MC] step 3): I argued with generators in cells of small strain. A full proof must include the points of ∂P⁺ where several generators meet.

**Plain meaning.** The main chain on null infinity is correct after repairs. If distant observers lose their future without a visible singularity, no good coordinates with small gravity-wave strength can exist far out. It is not proved that the waves there are strong in an invariant sense. One inequality on lumps in our own files had a constant that was too small by a factor 2.
**Implication:** the target for M1′ is now one clear alternative, and the next step is a link from small curvature to a good chart. **Verdict: good for the reduction, neutral for the conjecture.**
