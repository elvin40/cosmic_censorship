# Referee report on VACUUM_BRIDGE.md (2026-12-31)

One referee (AI), one session. The referee did not write VACUUM_BRIDGE. Repairs in this file are new and have one reader.
Scripts and logs: `review_vacuum_bridge/` (`sym.py`, `partner.py`, `nums.py`). The four scripts of the author were rerun; the output is identical to the logs.
Verdicts: **holds**; **holds after stated repair**; **fails** (line named); **not checked**.
[VB] = VACUUM_BRIDGE, [CL] = CSIGMA_LINEAR, [CN] = CSIGMA_NEAR, [RC] = REVIEW_CLAIMED, [KM] = KASNER_MODE, [OE] = ONE_EXIT, [ROE] = REVIEW_ONE_EXIT, [FS] = FAMILY_SPHERES.

**Link to WCC/SCC.** Both chains need N > m at each collapse whose tip is not enclosed: more smooth physical growing modes than symmetries that move the tip. [VB] claims the linear framework in which N is defined and counted in vacuum. This report checks that framework. It proves nothing on N > m for an unenclosed vertex.

## 0. Verdict

**One line: yes, the linear framework for N in vacuum is sound, under (H1), (H2), and a smooth background metric, after the repairs below. Statement (G) is proved equivalent to N > m; it is a reformulation and not a reduction.**

| no. | item | verdict |
|---|---|---|
| 1 | Theorem 1, ω(k) = sup_μ{1−(k−½)(1−κ_μ)}, all real k | **holds after repair** (written details for negative orders; no microlocal analysis at ∂Σ is necessary) |
| 2 | ω(k) for the scalar wave on Kasner, derived by another method | **agrees**, every Kasner solution, every dimension (2) |
| 3 | Corollary 1, smooth eigenfunctions | **holds after repair** of one inequality |
| 4 | "Coordinate modes have rates ≤ 1" is refuted | **holds**. The list in [VB] 2 is incomplete: t^{−1}∂_t has rate 2 on every Kasner solution, and ∂_t is not in wave gauge |
| 5 | Theorem 2, exterior perturbations | **holds after repair**. New: valid for all Kasner vertices and all F(ε,c), 0 ≤ c < c\*, without regularity of N. The sentence "covers Christodoulou, Li–Liu, and An" **fails** |
| 6 | Corollary 2, singular partners are never above ω(k) | **holds** |
| 7 | Table of partners in [VB] 3.2 item 4 | **fails** (exponents and orders wrong). Correct values in 4.3; the conclusion does not change |
| 8 | Theorem 3 | **holds** |
| 9 | (G) ⇔ N > m | **holds, proved** |
| 10 | Table of tests | **numbers hold**. "The energy norm sees none" **fails as worded** |
| 11 | "The rough-instability route to (G) is refuted" | **fails as worded**: refuted for perturbations that vanish in P only |
| 12 | Proposition 4 | **not signed**; a further obstacle is named in 4.5 |

**Plain meaning.** One can now say exactly what "number of growing disturbances" means for a vacuum collapse, and the number does not depend on coordinates or on how rough the disturbances are. The statement that is needed for censorship is unchanged and open.
**Implication:** later proofs or disproofs of N > m may use this framework. **Verdict: good for the linear theory, neutral for the conjectures.**

---

## 1. Theorem 1

### 1.1 Exact statement
- *Operator:* □h+2Rm·h = 0, principal part scalar, coefficients smooth and independent of τ (periodic in the echoing case).
- *Section:* Σ = Σ_{w₀}, a closed ball that contains P̄∩Σ in its interior. **The boundary of Σ is spacelike and outgoing. It is not the cone N.** N is in the interior, and the metric is smooth there. The center is an interior point. So no boundary condition occurs at N or at the center.
- *Spaces:* H^k(Σ) = restrictions of H^k(ℝ³), a Hilbert space for each real k.
- *Quotient:* X_k = V_k/𝒢_k, 𝒢_k = {L_Yg : □Y = 0}.

### 1.2 The quotient norm is the right one [new, PROVED]
[VB] does not say why the residual gauge □Y = 0 is sufficient.
> **Lemma Q.** *The map h ↦ (h̄,k̄) (first variation of the data of Σ) induces an isomorphism of X_k onto {solutions of the linearized constraints in H^k×H^{k−1}} / {variations (h̄,k̄) of L_Yg, Y ∈ H^{k+1}, ∂_τY ∈ H^k}.*

*Proof.* Onto: put h_{0a} = 0 and determine ∂_τh_{0a} by the gauge condition. This is algebraic in first derivatives, so no order is lost. One-to-one: let (h̄,k̄) = 0 (after subtraction of a gauge field). Take Y = 0 on Σ and ∂_τY = the algebraic expression in h_{0a} ∈ H^k that gives L_Yg the same h_{0a}. Solve □Y = 0. h−L_Yg has zero data (h̄,k̄), zero h_{0a}, and zero ∂_τh_{0a} by the gauge condition. So it is 0. ∎

So X_k does not depend on the wave gauge, and N and ω(k) do not either.
*Independence of w₀ for the discrete part.* A mode on Σ_b extends to a larger Σ_a, because its data at an earlier time determine it on the larger domain, and it is homogeneous. The same argument extends "gauge on Σ_b" to "gauge on Σ_a". So N does not depend on the choice of Σ.

### 1.3 Steps of the proof

| step | verdict | reason or repair |
|---|---|---|
| 1, dimensions 6, 4, 2; Q_p = trace-free tensors on p^⊥/p | holds | rederived: h(p,p) = 0, h(p,m) = 0 for m ⊥ p, then the screen trace is 0 |
| 2, transport; "2\|κ\| is pure gauge" | **holds** | parallel transport preserves p, so it acts on p^⊥/p as an isometry. h restricted to p^⊥ has boost weight 0. The scale of p does not enter. `quotient.py` confirms an algebraic identity |
| 2, density factor s^{−2}(sω)^{2k−1} | holds | rederived; independent check in Section 2 |
| 3, weight m, only an additive cocycle | holds | weak limits of time averages suffice. For k < ½ the same construction works with the largest value of 1−(k−½)(1−κ_μ) |
| 3, (1.2) with R\*C+C\*R | holds | a quadratic form that is 0 on ker C has this form, since C has constant rank |
| 4, no Gårding inequality | holds | the excess is a positive scalar times A\*A |
| 4, Op(C)U of lower order | holds | the gauge vector and its τ-derivative are 0, so this is true on each half-wave |
| **5, splitting "near the boundary of Σ" (weak point of the author)** | **holds; there is no boundary problem** | The cutoff is supported inside Σ at the start and is 1 on a neighborhood of Σ̄ at the end, because it moves outward. At the end h is determined on Σ_{w₀+c′T}. So U = half-waves of ζh, ζ = 1 near Σ̄, and all operators act in the interior. ξ and the Cauchy data of Y are defined on ℝ³ and are then restricted to Σ. The norm on Σ is the restriction norm |
| 5, (1.4), C₁ independent of T | holds | m, A, ζ are fixed before T. L_Yg satisfies the gauge condition since □Y = 0 and Ric = 0. Its half-waves are p_±⊙ξ_± up to one order less |
| 6, compactness and Nussbaum's formula | holds | the representative of least norm depends linearly on the class; E_k ⊂ E_{k−½} is compact on a ball for every real k |
| Equality | **holds** | [RC] 2.4 rechecked for every real k. The gauge part is tested with a cutoff at frequency ~N: if ‖L_Yg‖ ≤ 2, then ‖Y‖_{H^{k+1}} ≤ C, and the operator that annihilates p⊙ξ gains N^{−1}. For a compact map V: V[h_N] → 0, since [h_N] → 0 weakly |

*Formula used, text read (Hennion, math/0606680, Theorem II.1, attributed to Nussbaum):* "Let 𝒦(𝓑) be the ideal of compact operators on 𝓑. For any Q ∈ 𝓛(𝓑), we have r_e(Q) = lim_n (inf{‖Qⁿ−V‖ : V ∈ 𝒦(𝓑)})^{1/n}." Q acts on a Banach space without further hypothesis. X_k is a Hilbert space, so the hypothesis holds.

### 1.4 Repair: orders k < 1, negative included
Four facts are needed. None is written in [VB].
1. *Evolution.* On ℝ³ a linear wave equation with smooth coefficients is well posed in H^k×H^{k−1} for every real k. On Σ: extend, solve, restrict. The result does not depend on the extension (outgoing boundary).
2. *Closed range of Y ↦ L_Yg.* From ∇∇Y = Rm·Y+∇(L_Yg): on a smooth domain, u ∈ H^{s−1} and ∇u ∈ H^{s−1} imply u ∈ H^s with an estimate, for every real s (Lions–Nečas; use an extension by reflections that commutes with ∇ up to a second such extension). So [RC] 2.3 holds for each real k. The data (h,∂_τh) on Σ are sufficient for this.
3. *Right inverse of the constraint map 𝒫.* The dual space consists of distributions on ℝ³ supported in Σ̄. 𝒫\* is overdetermined elliptic there, so no estimate at ∂Σ is needed. A kernel element is 0, because it is 0 on an open set and 𝒫\*u = 0 is of finite type. So 𝒫 is onto for each real k.
4. *Density of smooth elements.* "Approximate, then correct with the right inverse" needs one inverse for two orders. Proof without it: let ℓ ∈ E_k\* vanish on V_K, K > k. Then ℓ = 𝒫\*u with u in the dual space of order K. By item 3 (ellipticity) u has the order that corresponds to k. So ℓ = 0 on V_k. ∎ (Include the gauge condition in 𝒫.)

### 1.5 Corollary 1 and the undecided orders
- **Corollary 1: holds after repair.** The proof takes k′ so large that the wave gauge bound γ_{k′} is negative. For ρ < 0, permitted by the statement, one needs γ_{k′} < ρ. This holds for large k′. Then the projection of S on V_{k′} induces the projection of S̄ on X_{k′}, and its range consists of smooth tensors.
- **"Eigenfunctions above ω(k) are smooth": holds** in this sense: the *class* has a smooth representative.
- **[VB] 1.4: holds.** ω(k) = 0 at k = 2+σ_c, σ_c = κ̄/(1−κ̄)−½. This agrees with [CL] (2.3) and [RC] Theorem B. The orders between σ_c and k\*−2 are decided. At σ = σ_c nothing is stated. If ‖S̄(jT)[h]‖ → 0 with representatives h_j = S(jT)h−L_{Y_j}g, then S(T)h_j−h_{j+1} is a gauge field with bounded norm. So the condition on Y_{j+1}−Y_j in [CL] 1 is satisfied.
- *Scalar field:* [VB] 4 item 2 marks it OUTLINE. It holds: δRic contains ∂_aφ∂_bδφ+∂_bφ∂_aδφ, with symbol p⊙∂φ·δφ, which is gauge; in wave gauge the equation for δφ contains h without derivatives; Y·∂φ is one order smoother than L_Yg.

---

## 2. Independent derivation of ω(k) for the scalar wave on Kasner
This does not use packets, photon numbers, or parallel frames. Any Kasner solution, c_i = 1−p_i > 0, q = Σc_i = D−2.
1. Let u = t^{−ρ}v(y), y_i = x_i/t^{c_i}. Then t²□u = 0 is equivalent to
  (2.1) P_ρv = [(ρ+E)²−Δ]v = 0, E = Σc_iy_i∂_i.
2. The transpose of E is −(E+q). So **the transpose of P_ρ is P_{q−ρ}**, and P_ρ is formally self-adjoint at ρ = q/2 [SYMBOLIC: wP_ρv−vP_{q−ρ}w is a divergence].
3. Characteristic set (c·yη)² = |η|². Radial points: η ∥ e_i, y_i = ±1/c_i. These are the invariant generators of N. There H log|η| = 2c_iη_i [SYMBOLIC], and the subprincipal part is 2(ρ−q/2)(c·yη) = 2(ρ−q/2)η_i.
4. The threshold order k at this point is given by the balance (2k−1)c_iη_i+2(ρ−q/2)η_i = 0:
  (2.2) **ρ = (D−2)/2−(k−½)(1−p_i).**
 In D = 4 this is 1−(k−½)(1−κ_μ), κ_μ ∈ {p₁,p₂,p₃}. **It agrees with [VB] (1.1) and with the formula for general D in [VB] 4.**

*Theorem on radial points, text read (Vasy, 1012.4391, Propositions on Λ_±):* regularity H^s at Λ_± follows if u is in H^m there with "s ≥ m > (k−1−β Im σ)/2", k = the order of the operator. Below this number regularity must be propagated from outside. Here the order is 2, so the threshold is ½ plus the shift (2.2).
*At (−1,2,2)/3:* equator 1−(k−½)/3, poles 1−(4/3)(k−½). So ω(1) = 5/6, and for k < ½ the poles decide.

**Pointwise rates are different.** For waves that depend on y_i only, the exponents at y_i = 1/c_i are 0 and α = ½−ρ/c_i [SYMBOLIC], so ρ = (½−α)c_i and not 1−αc_i. In general a term y₊^α on a generator has the pointwise rate
  (2.3) ½a−α(1−κ), a = the exponent of the area of a thin bundle of generators of N, area ~ s^a.
a = 2 gives the number in [VB]; this is the round case. On N of Kasner (−1,2,2)/3, generators near the equator have a = 3. The H^k bound does not change, because the bundle becomes narrow in the rescaled picture.

---

## 3. Gauge rates

### 3.1 Verification
Own code, □ computed from second covariant derivatives (`sym.log`).

| field on Kasner | □X = 0 | rate at u = 1 | rate, general u |
|---|---|---|---|
| t^{−2p₃}∂_z | yes | **5/3** | 1+p₃ |
| z∂_x | yes | 1 | (u²+2u)/(1+u+u²) > 1 for u > 1, maximum 2/√3 at u = 1+√3 |
| **t^{−1}∂_t (not in [VB])** | yes, on every Kasner solution (uses Σp_i = Σp_i² = 1) | **2** | **2** |
| t∂_t | yes | 0 | 0 |
| ∂_t | **no**, □∂_t = t^{−2}∂_t | – | – |

None is an isometry. **The refutation of "coordinate modes have rates ≤ 1" holds.**
**Repair of [VB] 2, first line of the table:** the shift of O in time is not a field in wave gauge on Kasner. Brought to wave gauge with the data of ∂_t at t = 1 it is ½(t+1/t)∂_t, that is a sum of the rates 0 and 2. "Rate 1" is correct for the field ∂_t without the gauge condition.

### 3.2 Earlier statements that need the words "modulo gauge"

| place | present text | needed |
|---|---|---|
| NO_MODE 7 | "I assume that all coordinate modes have rates ≤ 1"; (V′) | hypothesis false in wave gauge. State (V′) for the class in X_k, with threshold ω(k) |
| RADIATED 7 | "The threshold is again 1, since translations have rate 1"; "coordinate modes with rates above 1 must be excluded or counted" | the first reason is wrong. In X_k nothing must be excluded |
| KASNER_MODE 2 (row "faster than the shift of O"), 3 (rows (a)), 5.3 | "The only modes that every vertex has are the four shifts of O with rate 1" | false as a statement on rates of gauge fields. Read: no mode that is nonzero modulo gauge is known for every vertex |
| CSIGMA_LINEAR 3, "Gauge modes" | "The shift of O has rate 1 … Other growing gauge modes are removed in the same way" | they are removed by a field X that is smooth in D, but not by a shift of the tower: t^{−1}∂_t is singular at O |
| ONE_EXIT 0 (definition of N), 5.2 | "Shifts of O that are not isometries are gauge and are not counted" | add: all of M^g, with rates up to at least 2 |
| REVIEW_ONE_EXIT 2.1, last remark | "If a gauge shift of O has multiplier e^Δ" | an example, not the list |
| STABLE_HIDDEN 2.1 (vacuum use), TWO_PLUS_TWO (criterion "rates ≥ 1") | same list, or the canonical energy of a general h | the relevant lines only were read; check when they are used in vacuum |

**No proof in [OE] or [ROE] fails.** There P, Q, λ₁, and N are defined in W = E_k/M^g, M^g contains every smooth L_Xg₀ with □X = 0, and the M^g component is set to 0 at each stage. [KM] Theorem 1 speaks about physical modes. The spherical statements (rates 1−κ, 0, 1) concern a frame with no residual gauge of this type.

---

## 4. Section 3 of [VB]

### 4.1 Theorem 2

| step | verdict | reason or repair |
|---|---|---|
| 1, density of smooth elements of V⁰, right inverse with support in w ≥ 0 | holds after repair | shift outward by ε, mollify. The support is then at a positive distance from P, so a smooth inner surface can be put between them. No regularity of N is needed. For the correction use 1.4 item 4 on the collar: dual elements are supported at the outer side, so the kernel is 0; at the inner side the estimate of 1.4 item 2 is sufficient |
| 2, Π preserves V⁰ | holds | Neumann series, then continuation in a connected set. Take K with γ_K < ρ |
| 3, weight w^{−2M} | holds if N is C² | −∇w is timelike with square of size w, so T(−∇w,·) ≥ cw·e. "a < 0 everywhere" needs [CL] Lemma 1 step 2, and for N of class C² the smoothing in [RC] 2.1 |
| 3, N of finite regularity | **gap in [VB], closed here** | 4.2 |
| 4 | holds | the projection of S on E_K induces the projection on X_K |

- **Consequence that [VB] does not state [PROVED].** *A mode that is gauge in P is gauge in D.* Let h = L_Yg in P. Y extends smoothly over N (finite type). Extend its Cauchy data to Σ and solve □Y = 0. h−L_Yg vanishes in P, so by Theorem 2 the class of h has no component above ω(k), and it is 0. **So N can be counted on P̄ alone.** This also closes the short step of [OE] Proposition 2.
- **Scope. The sentence in 0.4, "This covers the perturbations used by Christodoulou, Li–Liu, and An", fails.** Theorem 2 is for the vacuum equations and a background that is smooth across N. Their theorems are for the scalar field, and the singular solutions of Christodoulou that they use have finite regularity at the cone (ledger 3.5 (a), 3.9). Correct: "it is the vacuum analog for perturbations of the same type, zero in P". The texts of Li–Liu (1710.02422) and An (2401.02003) were compared: the quotations are correct in content.

### 4.2 Step 3 without regularity of N [new, PROVED for the two families]
Let h be a finite sum of smooth modes that vanishes in P. Then h vanishes to infinite order at ∂P, whatever the regularity of ∂P is.
> **Lemma U.** *Let q ∈ D. Suppose that J⁻(q)∩Σ_{s₁} is contained in a neighborhood of P̄ of rescaled width ≤ C(q)s₁^{−η}, η > 0, for s₁ → ∞ (toward the past). Then h = 0 at q.*

*Proof.* On J⁻(q)∩Σ_{s₁} all derivatives of h up to a fixed order are ≤ C_Ms₁^{−ηM+C}. The energy inequality from s₁ to q costs at most a power of s₁ that does not depend on M. Let M be large and s₁ → ∞. ∎
- **Kasner, all p_i < 1.** The set that light reaches between t₀ and t₁ is contained in the set between 0 and t₁. So J⁻(t₀,x₀) ⊂ P+x₀, and the rescaled shift is x_{0,i}/t₁^{c_i} → 0. Lemma U applies at every q ∈ D. So Theorem 2 holds for every nonflat Kasner vertex.
- **F(ε,c), 0 ≤ c < c\*.** (i) {r > u₊(x)} is the union of the translates of P along ∂_σ. Reason: along a generator of r = u₊ the difference δr satisfies δr′ = −δr, and |x|² decays like e^{−2Re μ t} with 2Re μ > 1. So a point with r > u₊ reaches the region near the center, and then a point (0,0,a). A shift by a has the rescaled size a·s₁^{−4/3}. Lemma U gives h = 0 on {r > u₊}. (ii) Near r = u₊ and inside D one has x ≠ 0. Write r = xᵀA_{t}x and w = 1−t. From [RC] 1.4 (D·g^{−1}(df_A,df_A) = −4(f_A+xᵀΔ(A)x), Δ(A_t) = t(1−t)G²):
  g^{−1}(dw,dw) = −4t(1−t)|Gx|²/(D·(xᵀGx)²) ≤ −c·w.
 w is smooth there. So the weight w^{−2M} applies. ∎

This removes the restriction in [VB] 3.1, "Scope".

### 4.3 Partners: Corollary 2 holds, the table fails
**Corollary 2: holds.** If ρ > ω(k), the class of q is an eigenvector outside the essential disk, so it has a smooth representative.

**Item 4 and its table fail.** The author puts κ = 2/3 (equator) into α = −(1−λ₀)/(1−κ). Two errors:
1. The pointwise relation is (2.3), and it contains the area of the bundle.
2. The worst singularity of the partner is at the poles (κ = −1/3), not at the equator.

*Exact computation.* The mode 2/3 is in the odd sector. I derived from the linearized Einstein equations, with h = 2(H₀dt+H₁dx)dy·e^{iKz} and r = t^{2/3} [SYMBOLIC]:
  (4.1) Ψ_{r\*r\*}−(4/9)Ψ_xx+(4/9)(K²/r³)Ψ−(16/27)r^{−4}Ψ = 0,
the Regge–Wheeler equation with planar symmetry. Near r = 0: Ψ ~ r^{−1} (the mode 2/3) or r³. The coefficient of the mode for a wave of unit amplitude at t = 1 is L(k) = K²|c₋|. NUMERICAL (`partner.log`): L ~ |k|^{−3/2} in general directions (exponents −1.519, −1.488, −1.503, −1.502); L ~ |k|⁰ for K ~ |k_x|^{1/4}; ∫L²K dK ~ k_x^{1/2} (exponents 0.493, 0.497, 0.499).
So the coefficient functional of the mode is bounded on H^k×H^{k−1} exactly for k > ¾, and the partner is in H^{k′} exactly for k′ < ¼.

| partner of | rate | in H^{k′} for, [VB] | in H^{k′} for, corrected | ω at the corrected order |
|---|---|---|---|---|
| mode 2/3 | 4/3 | k′ < −½ | **k′ < ¼** | **4/3**, equality |
| modes 1/3 | 5/3 | k′ < −3/2 | **k′ < 0** | **5/3**, equality |
| neutral twist modes, quadratic | 2 | k′ < −5/2 | **k′ < −1** | 3 |

(The last two rows follow from the scaling of L with one and two factors K.)
- *Consistency:* integrated over x, the order y^{1/2} at general points of N becomes y¹. This is the Lipschitz partner of [KM] (2.1). The value α = −1 in [VB] would give y^{−1/2}.
- **The conclusion of item 4 survives**, and the first two rows show that Corollary 2 cannot be improved there. This is also a test of Theorem 1 for k < ½, where the poles decide: with κ = 2/3 alone, ω(¼⁻) would be 13/12 < 4/3, a contradiction.

### 4.4 Theorem 3 and the open remark
- **Theorem 3: holds.** Define the growth rate of a class as lim sup T^{−1}log‖S̄(T)[h]‖. Then X_k^{<ρ} = ker Π_ρ, since the remaining spectrum has rate < ρ. A subspace as in (i) is mapped injectively by Π_ρ.
- **"Symmetry modes have no partner": holds** among solutions of the constraints supported in P̄. Reason: such a solution pairs to 0 with L_Xg for every smooth X.
- **"A smooth mode that is gauge outside P is not excluded": the remark is correct and harmless.** Such a mode would be counted in N and would grow. It does not enter Theorems 1 to 4. At Kasner it does not occur, up to one step: by [KM] Theorem 1 the gauge-invariant curvature components of a mode are polynomials in x, so they cannot vanish on an open set [the step from "these components vanish" to "gauge" is not written].
- 3.4, "Which support is possible": OUTLINE in [VB]; not signed.

### 4.5 Section 3.3 and Proposition 4
- **Repair of the final line of [VB].** "The rough-instability route to (G) is refuted" must read: "Perturbations that vanish in P, singular partners, and the corner functional do not give (G)." Rough perturbations in the interior are not excluded. By Theorem 3 they are equivalent to smooth ones.
- **Proposition 4 is not signed.** In addition to the unwritten corner terms: the form ω cut at N is not gauge invariant, and gauge fields in wave gauge grow with rates 5/3 and 2. With the factor e^{−2τ} a product of a gauge corner term and a slow solution need not tend to 0. So the corner terms are the main step and not a detail.

---

## 5. Tests

| test | verdict | recomputed |
|---|---|---|
| Kasner (−1,2,2)/3 | holds | κ̄ = 2/3, ω(1) = 5/6, ω = 0 at 7/2; 2/3 > ω(k) for k > 3/2; 1/3 > ω(k) for k > 5/2 |
| N = 3 there | holds | [KM] Theorem 1 rechecked for D = 4. One case is not written there: with a rotation, [K,V_j]+(λ+c_j)V_j can be a Killing field that cannot be removed. This needs λ = −c_j < 0, so it adds no growing mode. (B) is supplied by Theorem 1. The odd sector (4.1) gives 2/3, 1/3, 1/3 and then 0 |
| m = 3 | holds | ∂_x, ∂_y, ∂_z; the rotation has weight 0 |
| Kasner u = 2 | holds | 4/7: k > 7/2. Rates 4/7, 3/7, 2/7, 1/7, so N ≥ 4; all four are above ω(k) for k > 13/2 |
| F(2,0.5), F(5,0.8) | holds, given FAMILY | κ̄ = 0.69624, 0.75522; second rate 0.05433, 0.13993; k > 3.613, 4.014. Re μ = (1+k_F)/2 only for ε ≥ ½ |
| (7,1,1)/9 | holds | ω(1) = 8/9, zero at k = 5, algebra rate −2/9 |
| D = 5 | holds | ω(1) = 5/4, zero at 7/2, mode ½ for k > 5/2 |
| D = 50 | holds | ω(1) = 165/7, zero at 57/2, algebra rate −4/7 |
| 0.7 (Kasner refutes a forced mode above ω(1)) | holds | 2/3 < 5/6 |

**"The energy norm sees none" fails as worded.** By 4.3 the coefficient functional of the mode 2/3 is bounded for k > ¾, so on the energy space too. What is true: at k = 1 this mode is not an *isolated* eigenvalue, because its rate is below ω(1). For ¾ < k ≤ 3/2 it is an eigenvalue inside the essential disk with a bounded coefficient functional. This is why the data with a jump in `twist.py` have a well-defined coefficient.

---

## 6. Statement (G)
**Wording to use.** *There are k ∈ ℝ, ρ > max(0,ω(k)), and an (m+1)-dimensional subspace of X_k (linearized vacuum data in H^k×H^{k−1} modulo gauge, Lemma Q) whose nonzero elements all satisfy lim sup T^{−1}log‖S̄(T)[h]‖_{X_k} ≥ ρ.* Hypotheses: regular center, metric smooth across N, (H1), (H2). (H3′) is needed only for the exit theorem.

**(G) ⇔ N > m: proved.**
- (G) ⇒ N > m: Π_ρ is injective on the subspace, so m+1 ≤ N(ρ) ≤ N, because ρ > 0.
- N > m ⇒ (G): let ρ be the smallest positive rate. (H2) gives 1−κ_μ ≥ ϱ > 0, so ω(k) → −∞. For each k with ω(k) < ρ the space of growing modes is embedded in X_k, and each nonzero element has rate ≥ ρ. "For all large k" is correct.
- *Content.* The equivalence is a consequence of the spectral theorem. (G) assumes no less than N > m. Its use is that a test perturbation may be rough and that any gauge may be used.

**Theorem 4: holds, conditional** on [ROE] 2.4 and its inputs.

---

## 7. What I sign

> **Theorem S1.** *Let g be a vacuum vertex with regular center, metric smooth across N, homothetic with (H1), (H2), or echoing with (H1_Λ), (H2_Λ). For every real k the essential growth rate of the linearized evolution on X_k (data in H^k×H^{k−1} modulo gauge) is ω(k) = sup_μ{1−(k−½)(1−κ_μ)}. Above it the spectrum consists of isolated eigenvalues of finite multiplicity, whose classes have smooth representatives, independent of k and of Σ.*
> **Theorem S2.** *Modulo gauge and finitely many smooth modes, solutions with data in H^{2+σ} are bounded for σ > σ_c, and not for σ < σ_c, σ_c = κ̄/(1−κ̄)−½. Linear equation only.*
> **Theorem S3.** *If N is C², or g is a Kasner vertex or F(ε,c), 0 ≤ c < c\*: a perturbation that vanishes in P has no component on a mode with rate > ω(k), and a mode that is gauge in P is gauge.*
> **Theorem S4.** *A solution of rate ρ supported in P̄ that is not smooth modulo gauge is in H^k only if ρ ≤ ω(k).*
> **Theorem S5.** *For ρ > ω(k), codim X_k^{<ρ} = N(ρ). (G) in the form of Section 6 is equivalent to N > m.*
> **Fact S6.** *On Kasner, fields X with □X = 0 that are not isometries have rates 1+p₃ and 2. So rates of h in wave gauge must not be compared with the number 1.*

**Ledger.**

| statement | level |
|---|---|
| S1, S2 (replaces "undecided" in 5.9 (a)), S4, S5 | [B]: [VB] and this check. The formula ω(k) for scalar waves on Kasner has a second derivation by another method (Section 2) |
| S3 for N of class C² | [B] |
| S3 for Kasner u > 1 and F(ε,c) without C²; Lemma Q; 1.4; "gauge in P ⇒ gauge" | [C], new here |
| S6: rates 1+p₃ and (u²+2u)/(1+u+u²) | [B]; the rate 2 of t^{−1}∂_t: [C] |
| N = 3 at Kasner (−1,2,2)/3 | [B]: [KM] Theorem 1 and the check in Section 5 |
| corrected orders of the partners (4.3) | [C], in part num |
| Rows F(ε,c) of the table | as FAMILY |
| *Not to enter:* [VB] 3.2 item 4 with its table; "covers the perturbations used by Christodoulou, Li–Liu, and An"; "the energy norm sees none"; the last sentence of [VB]; Proposition 4; "which support is possible" | – |

## 8. Where this report is most likely wrong
1. 4.2 (i), the claim that the translates of P fill {r > u₊} in F(ε,c). It uses the normalization of the generators in FAMILY 2.3.
2. 1.4 item 4 on the collar with one-sided support, in negative orders.
3. 4.3: the size of L near the poles is numerical, for three values of K/k_x^{1/4} and k_x ≤ 10⁴; rows 2 and 3 use scaling only.

**Not checked:** inputs FAMILY, [FS] Lemma 6, [ROE] 2.4 beyond the lines used; the proofs of the cited published theorems; [VB] Proposition 4 and the outlines; Li 2508.07655 and 1912.08478. The Lions–Nečas estimate is quoted from memory with the reason given.
**Limits.** Four arXiv sources were read in the parts quoted (math/0606680, 1012.4391, 1710.02422, 2401.02003). No search for prior work was made. **No claim of novelty.** Every script used at most 0.08 GB (measured) and less than 20 s, one process at a time. No existing file was changed, and no git command was run.

**The linear framework for N in vacuum is sound under (H1), (H2), and smoothness of the metric across N. It decides nothing on N > m at unenclosed vertices, which stays OPEN.**
