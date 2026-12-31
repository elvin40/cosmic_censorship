# Null infinity: the hypotheses (S), (K) removed; time separation of visible ends (2026-12-31)

One author (AI), no second reader. Script: `m1_cone/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, from named theorems, not refereed); **PUB**, **PRE**; **OUTLINE**; **OPEN**.
[P] = M1PRIME, [Sc] = M1_SCENARIOS, [Tr] = TRANSPORT, [W] = FULL_WCC_REDUCTION, [SW] = S1_WEAK, [SV] = S1_VACUUM, [C] = S1_CONFORMAL. TIP = terminal indecomposable past set. u⁺ = time of first loss, d = u⁺−u₁, T_v = incoming cones, C_u = outgoing cones ([P] 3.1).
**(H)** = [P] Section 2: x ∈ X_R, null infinity is lost, no visible TIP with compact trace.

## 0. Results

**M1′ does not close. The hypotheses (S) and (K) of [Tr] are removed.**

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** Under (H), near each direction of first loss, for every u₁ < u⁺, the scale-invariant strain is ≥ ε₀ (universal) in cells at arbitrarily large v. Strain = first derivatives of the metric in a wave chart that is constructed from the solution | PROVED, from [P] Theorem 1 |
| 0.2 | (S) is not a separate case: the chart exists as long as the strain is < ε₀. (K) as written in [Tr] is neither proved nor needed. Its replacement: on a block [V,MV] each transverse derivative gains M^{−1/2}, each v-derivative M^{−1}, with no loss of derivatives | PROVED (Proposition 2) |
| 0.3 | So "failure of (S) or (K)", item (3b) of [Tr] Section 6, is deleted. Crossings without focal point are covered too | PROVED |
| 0.4 | The strained cones recur: a run of blocks with strain < ε₀ has bounded logarithmic length | PROVED |
| 0.5 | **Theorem 2.** ∫_A(dτ/du(ω))²dω ≤ 4π for every observer and every set A of directions of null infinity that see him. So a TIP with compact trace that is seen from a set of directions of **positive measure** is near | PROVED, null energy condition |
| 0.6 | A visible TIP with compact trace that is not near can be seen only from directions of measure zero, through a window that closes faster than a stated power | PROVED; existence **OPEN**, no example |
| 0.7 | M1″ gets one more clause, (V). With it M1″ ⇒ M1′ holds | PROVED |

**Implication:** every failure of M1′ without the exceptional TIPs of 0.6 now has one common necessary condition, strain ≥ ε₀ on late cones. **Verdict: good for the reduction, neutral for the conjecture.**

---

## 1. Sources

- **Li–Zhu 1406.0048** (PUB, quoted in [P], [Sc]): "there exists an ε>0 depends on 𝒪₀, 𝓡₀, 𝓡̲₀ and a global optical function u such that the solution of vacuum Einstein equations exists in a global double null foliation 0 ≤ u̲ < +∞, 0 ≤ u ≤ ε". It enters only through [P] Theorem 1.
- **Shen 2405.00735** [TeX read now], Main theorem: if 𝓘₍₀₎ ≤ ε₀ on Σ₀∖K, then "(𝓜,𝐠) can be foliated by a double null foliation (u,u̲). Moreover, the outgoing cones C_u are complete for all u ≤ u₀", with norms 𝒪, 𝓡 ≲ ε₀. The same file quotes Klainerman–Nicolò: "(𝓜,𝐠) can be foliated by a double null foliation … whose outgoing leaves C_u are complete".
 *Use:* only for early u. In X_R the exterior is exactly Kerr there, so nothing more is needed. **These theorems say nothing at u near u⁺, because their region is the domain of dependence of Σ₀∖K.** So Θ cannot be taken from them. It comes from Section 3.
- Standard tools, used from memory: Gagliardo–Nirenberg inequalities on Lipschitz domains, energy identity for quasilinear wave equations, Raychaudhuri's equation, first variation of null geodesics.
- Search: two web queries, two arXiv abstract queries. Nothing on a continuation criterion at null infinity in first derivatives, and nothing on the inequality 0.5 (it is close to Etherington's reciprocity relation with focusing, so it can be known). Weak coverage, **no novelty claim**.

---

## 2. Cells, chart, strain

**2.1 Cells.** Cell (V,ω₀): boost toward ω₀ with λ² = V/d, lengths divided by (Vd)^{1/2}. The limit is exact Minkowski space
 (2.1) m = −4dU dv+|dX|² = −4du dv+v²|dy|², X = vy, U = u+v|y|²/4,
u ∈ [0,1] is the retarded time divided by d (from C_{u₁} to u⁺), v ∈ [1,2] the advanced time divided by V, y = (V/d)^{1/2}(ω−ω₀), |y| ≤ 1. The error of the limit is O(d/V) with all derivatives.
From cell V to cell MV: u′ = u, v′ = v/M, X′ = X/√M, y′ = √M y. Components of h = g−m:
 (2.2) h′_UU = h_UU/M, h′_UX = h_UX/√M, h′_UV = h_UV, h′_XX = h_XX, **h′_VX = √M h_VX, h′_VV = M h_VV**.
If the new center is y₀ ≠ 0, apply first the null rotation that moves y₀ to 0. It has coefficients ≤ C.

**2.2 The region.** P⁺ := ∪_{u₂<u⁺}I⁻(W(u₂)). By (H) and [W] 8.1, T_v∩P⁺ has compact closure in M for each v ≥ V(u₁). So all fields are smooth up to ∂P⁺ at finite v. ∂P⁺ is achronal, so it is Lipschitz and fluxes through it have a good sign.

**2.3 The chart.** Let O be a neighborhood of ω₀. Let x^a solve □_gx^a = 0 to the future of C_{u₁}∪T_{V₀} (directions in O), with the characteristic data that Cartesian coordinates of Minkowski space have as functions of (v,ω) on C_{u₁} and (u,ω) on T_{V₀}. This is a linear problem, so x^a exists in the whole domain of dependence. h = g−m in this chart.
> **Definition.** *str(V,ω) := sup over the cell, inside P⁺, of |∂h′| (all components and derivatives, cell units). str := ∞ if x^a is not a chart there with |h′| ≤ δ₀.* δ₀ is a small universal number.

**2.4 On C_{u₁}.** h_VV = h_VX = 0 there, since C_{u₁} is null and the data are flat functions.
> **Lemma 1 [PROVED].** *Let q(V) be the supremum over the cells at V of |∂^αh′| on C_{u₁}, |α| ≤ k+1, transversal derivatives included. Then q(V) → 0 as V → ∞, and q\*(V₀) := sup_{V≥V₀}q(V) → 0 as V₀ → ∞.*

*Proof.*
1. C_{u₁} lies in a regular segment: metric coefficients differ from flat ones by O(1/r) relative, with all (r∇,r∇₄,∇₃)-derivatives. Let F be a Cartesian function. Then □_gF = O(r⁻²).
2. δ(∂_ux^a) is 0 at the corner C_{u₁}∩T_{V₀} and solves ∂_v(rδ∂_ux^a) = O(r⁻¹). So it is O(r⁻¹log r).
3. So h_LL̲, h_AB, h_L̲A, h_L̲L̲ = O(r⁻¹log r) in the frame of X_R. In cells the weights (2.2) do not increase these four.
4. *Higher transversal derivatives.* The wave gauge condition gives ∂_Uh′_VX and ∂_Uh′_VV by tangential derivatives of the others, (3.3). The other components solve ∂_v(v∂_U^jh′) = (terms of lower order in ∂_U), which is integrated from V₀. The coefficient h′_VV of ∂_U² vanishes on C_{u₁}. This costs only logarithms. Induction in j. ∎

**2.5 The chart does not fail before the strain does.** Each point of a cell is joined to C_{u₁} by a line of length ≤ 1 in the direction ∂_U. So
 (2.3) |h′| ≤ q\*(V₀)+C·sup str.
If q\* and ε₀ are small compared with δ₀, then strict inequality |h′| < δ₀ holds. The set of v up to which x^a is an injective chart is open and closed. (Local invertibility from (2.3). Injectivity: the map is close to the identity in C¹ on each cell and equals the flat map on C_{u₁}.) **So "(S) fails" means "the strain reached ε₀". It is not a separate scenario.**

---

## 3. Task A: small strain excludes a loss

Norm, k = 12:
 (3.1) K(V)² := sup_{ω₀∈O}Σ_{a,b}Σ_{1≤|α|≤k}∫_{cell∩P⁺}|∂^αh′_ab|² (isotropic derivatives, cell units, integral over spacetime).
K(V) is finite for each V by 2.2. No smallness of K is assumed.

> **Proposition 2 [PROVED].** *There are C₀, and C(M) for each M, such that: if str < ε₀ on all cells over O with V₀ ≤ V′ ≤ 2MV, and C(M)(ε₀+q\*) ≤ 1, then over a neighborhood O′ smaller than O by C₀(d/V)^{1/2}*
> (3.2) **K(MV) ≤ [C₀M^{−1/2}+C(M)(ε₀+q\*)]·K(V)+C(M)q\*_V,** *q\*_V := sup_{V′≥V}q(V′). C₀ does not depend on M.*

*Proof.* Work in the units of cell V, 1 ≤ v ≤ 2M.
1. *Conformal box.* Put w = −1/v. Then m = v²(−4du dw+|dy|²). The flat wave equation □_mh = 0 is (−∂_u∂_w+Δ_y)Φ = 0 for Φ = vh. The block is the **bounded** box 0 ≤ u ≤ 1, −1 ≤ w ≤ −1/(2M). A null curve has |dy|² ≤ 4du dw. So the past of the new cell in the strip lies in |y| ≤ C₀ for all M.
2. *Equation.* In the chart, g^{ef}∂_e∂_fh = 𝒩(h)(∂h,∂h), with universal coefficients in each cell. So (−∂_u∂_w+Δ_y)Φ = (f·∂²Φ+f₁·∂Φ+f₂·Φ), where f, f₁, f₂ depend on h, ∂h, v, and |f|+|∂f|+|f₁|+|f₂| ≤ C(M)(ε₀+q\*).
3. *Energy, |α| ≤ k−1, derivatives in (u,w,y), multiplier ∂_u+∂_w.* Commutator terms are products ∂^a(∂f)·∂^b(∂Φ), a+b ≤ k−1, and the like. By Gagliardo–Nirenberg on the region (uniformly Lipschitz: ∂P⁺ is a graph near u = 1, the lateral boundary is chosen null or spacelike) each is ≤ C(M)(ε₀+q\*)·‖Φ‖_{H^k} in L². **This is linear in the top norm. The factor contains only first derivatives.** Undifferentiated Φ is bounded by ∫|∂_uΦ|du and its value on C_{u₁}. The initial energy at v ∈ [1,2] is introduced by a cutoff in v; this costs C₀K(V). The fluxes through ∂P⁺ have a good sign. C_{u₁} contributes q\*_V. Hence, after absorbing, with 𝓔 := sup of the energies,
 𝓔^{1/2} ≤ C₀K(V)+C(M)(ε₀+q\*)K(V)+C(M)q\*_V.
 The main term is the flat one, so C₀ does not depend on M.
4. *Fluxes.* On {w = const} the energy controls ∂_uΨ, ∂_yΨ, Ψ = ∂^αΦ, up to C(M)|h||∂_wΨ|² (averaged over the slab, this is absorbed as in 3). On {u = const} it controls ∂_wΨ, ∂_yΨ.
5. *Rescaling, components UU, UX, UV, XX.* With h = Φ/v, dy′ = M dy, dv′ ≈ M dw, ∂_{y′} = M^{−1/2}∂_y, ∂_{v′} ≈ M⁻¹∂_w:
 - a derivative with j factors ∂_u, i factors ∂_{y′}, l factors ∂_{v′}, i+j ≥ 1: squared norm ≤ C₀M^{−1−i−2l}𝓔;
 - only ∂_{v′}: from the flux on {u = const}, ≤ C₀M^{−2l}𝓔, l ≥ 1; terms in which ∂_{v′} meets 1/v: ≤ C₀M^{−1}𝓔.
 So each is ≤ C₀M^{−1/2}𝓔^{1/2} in norm.
6. *Components VX, VV.* By (2.2) the direct bound loses √M and M. Use the gauge condition (`checks.py`, part 2), in units of the **new** cell:
 (3.3) ∂_Uh′_{VA} = 2∂_Bh′_{AB}+∂_Ah′_{UV}−∂_Vh′_{UA}−∂_Atr h′_{XX}+O(h′∂h′), ∂_Uh′_{VV} = 2∂_Ah′_{VA}−∂_Vtr h′_{XX}+O(h′∂h′).
 So each derivative of h′_VA that contains ∂_U is bounded by derivatives of the same order of the components in 5; then the same for h′_VV. Without ∂_U and of order ≤ k−1: integrate in U from C_{u₁}. Without ∂_U and of order k: the direct bound, squared, is ≤ M²·M^{−1−k} or M²·M^{−2k}, which is ≤ M⁻¹ for k ≥ 2. The terms O(h′∂h′) are absorbed as in 3. ∎

**What this says on the opening angle.** A ray that stays in the strip between V and ∞ changes its direction by ≤ C(d/V)^{1/2} ([Sc] Proposition 1). So Θ(v) = C(d/v)^{1/2} for rays, without hypothesis. For the field, step 5 gives the peeling: i transverse derivatives gain M^{−i/2}, l derivatives along the incoming component gain M^{−l}. This is the one-sided form of (K). The two-sided form of [Tr], where h_AB alone must dominate, is not derived. It can fail for a component with small u-derivatives, and it is not used.

> **Theorem 1 [PROVED, from [P] Theorem 1].** *There is a universal ε₀ > 0. Assume (H), let ω₀ be lost at u⁺, O a neighborhood of ω₀, u₁ < u⁺. Then there is V_\* such that for* **every** *V₀ ≥ V_\* the chart that starts at T_{V₀} has* **str(V,ω) ≥ ε₀ for some V ≥ V₀, ω ∈ O.**

*Proof.*
1. Fix M with C₀M^{−1/2} ≤ ¼. Then fix ε₀ with C(M)ε₀ ≤ ⅛ and (2.3). Then V_\* with C(M)q\*(V_\*) ≤ ⅛ and C₀Σ_n(d/(M^nV_\*))^{1/2} ≤ ½·radius(O).
2. Suppose str < ε₀ for all V ≥ V₀, ω ∈ O. By 2.5 the chart exists for all v ≥ V₀ in P⁺. (3.2) gives K(M^{n+1}V₀) ≤ ½K(M^nV₀)+C(M)q\*_{M^nV₀}, over neighborhoods that contain a fixed O′ ∋ ω₀. K(V₀) < ∞. So K(M^nV₀) → 0. For V between M^nV₀ and M^{n+1}V₀, K(V) ≤ C(M)(K(M^nV₀)+q\*) → 0.
3. By Sobolev embedding in four dimensions h′ → 0 in C⁸ of the cells, up to ∂P⁺. The true cone T_v, its affine parameter, and its shear are then given by ordinary differential equations with coefficients that tend to flat ones in C⁷. So 𝒩(v,ω;u₁) → 0 uniformly for ω ∈ O′.
4. [P] Theorem 1 says that for every late v some ω ∈ O′ has 𝒩 ≥ ε₁. Contradiction. ∎

**Remarks.**
1. *Any chart.* The proof uses only: wave gauge, h′ → 0 on C_{u₁} in the sense of Lemma 1. So under (H) **no** such chart has strain < ε₀ for all late v. Since the statement is a lower bound in a chart, the strain can in principle be a gauge effect. The bound for curvature, |Riem|·s² ≥ c, is [C] Theorem B, still OUTLINE. Neither statement implies the other: small first derivatives permit large curvature at high frequency.
2. *Length of quiet runs.* If str < ε₀ for V₀ ≤ V ≤ V₁, V₀ ≥ V_\*, then log(V₁/V₀) ≤ C(1+log⁺(K(V₀)/ε₁)), since 𝒩 ≥ ε₁ holds on every late cone. (V_\* is enlarged so that the terms with q\* stay below cε₁.)
3. *Bounded strain, few strained blocks [PROVED under the stated bound].* Suppose the chart exists with |h′| ≤ δ(M) and str ≤ S < ∞ at all late v. The same estimate, on ≤ N(S,M) thin time slabs, gives K(MV) ≤ B(S,M)K(V)+Cq\*. So 𝒩 ≥ ε₁ for all late v requires that the lower density of blocks with str ≥ ε₀ is ≥ log 2/(log 2+log B(S,M)). So a loss with bounded strain needs strain ≥ ε₀ in a positive fraction of all dyadic scales.
4. *Relation to [Tr].* Theorem 3 (i) there has growth v^p against need v. Here the loss of constants at each block is harmless, because one large block gains M^{−1/2} first and ε₀ is chosen after M. The sharp factor 1+C(Θ²AV+μ) of [Tr] Theorem 1 is finer, and keeps its hypotheses.
5. *Control, null dust beam* ([Sc] Proposition 6): strain ~(d/ℓ)^{1/2}. For one smooth vacuum datum a beam with ℓ ≥ Cd cannot persist. For frequency ν its K(V₀) contains a power of ν, so Theorem 1 excludes it only beyond a v that depends on ν. This agrees with Touati's approximation theorem, where ν is chosen after the block.
6. *Control, plane wave.* It has no decay and does not contradict (3.2): the level sets U = const cross C_{u₁}, so q does not tend to 0.
7. *Matter (photon rocket).* The proof fails at step 2, because the equation has a source that K does not bound. The strain there is large as well.

**Does the bootstrap close? Yes, below the threshold ε₀.** It opens at one line only: *"str < ε₀ in all late cells"*. No bound of the strain from the data is known. The energy bound does not give it ([Sc] 4.1).

---

## 4. Task B: visible, compact trace, not near

**4.1 The gap, exactly.** M1″ assumes that generic near TIPs are enclosed. Its proof needs (H). (H) fails if x has a visible TIP P with compact trace. If P is near, then x ∈ E, since visible implies unenclosed. If sup_P d(Σ,·) = ∞, there is no contradiction. For u₂ < u⁺ the set J⁻(W(u₂))∩{v ≤ c} is compact, so d(Σ,·) is bounded on it, but the bound can grow as u₂ → u⁺.

**4.2 Setting.** In this section u = t−r near null infinity (rate 1 for an observer at rest). u\*(ω) = directional loss time ([SW] 3.1). For q ∈ M let u_q(ω) be the first retarded time at which J⁺(q) reaches the direction ω, and
 A(q) := {ω : u_q(ω) < u\*(ω)}: the directions that see q before they are lost.
A(q) decreases when q moves to the future. For a timelike curve η with proper time τ let D(ω) be the ratio (energy at null infinity)/(energy at η) of the ray that arrives first in the direction ω.

> **Lemma 3 (blueshift budget) [PROVED, null energy condition].** ∫_{A(q)}D(ω)²dω ≤ 4π.

*Proof.* Let A′ ⊂ A(q) be compact, with directional segments that contain the arrivals. The first points of J⁺(q) on the generators of T_c, ω ∈ A′, lie on null geodesics from q in ∂J⁺(q) without conjugate points before. With affine parameter s normalized at η, Raychaudhuri's equation gives: area element ≤ s² per solid angle at q. The energy along these geodesics converges uniformly ([W] Lemma 3.1, [SW] Proposition 4), so s = (c/D)(1+o(1)). The area of the section is c²dω(1+o(1)). So ∫_{A′}D²dω ≤ 4π+o(1). Let c → ∞, then A′ ↑ A(q). (All steps are done at finite c, so uniqueness of the limit ray is not needed.) ∎
(In Minkowski space there is equality for every observer: `checks.py`, part 4.)

> **Theorem 2 [PROVED, null energy condition].** *Let P be a TIP with compact trace, U < ∞, and A ⊂ S² of positive measure such that every q ∈ P has u_q(ω) < min(U,u\*(ω)) for ω ∈ A. Then*
> (4.1) **sup_P d(Σ,·) ≤ (4π/|A|)^{1/2}·(U−u_min),** *u_min := inf{u_z(ω) : z ∈ closure of the trace, ω ∈ A} > −∞. So P is near.*

*Proof.* Let η be timelike from Σ to q ∈ P, proper time from 0 to τ₀. For fixed ω the function τ ↦ u_{η(τ)}(ω) is nondecreasing. If the first ray from η(τ) is varied to start at η(τ−σ), it arrives earlier by σ/D+o(σ). So the derivative is ≥ 1/D where it exists. A monotone function increases by at least the integral of its derivative. Integrate over A. By Hölder's inequality |A| ≤ (∫_A1/D)^{2/3}(∫_AD²)^{1/3}, so ∫_A1/D ≥ |A|^{3/2}(4π)^{−1/2}. Hence τ₀|A|^{3/2}(4π)^{−1/2} ≤ |A|(U−u_min). ∎

In words: a source that is seen from a positive fraction of the sky during a bounded time has itself lived only a bounded time.

- *Compactness of the trace* is used for u_min. *Visibility* gives only "for each q some direction with u_q(ω) < u⁺". So the theorem needs the common set A. This is the remaining gap.
- *Spherical symmetry:* A(q) = S² for each q in the visible region. So **every visible TIP with compact trace is near [PROVED].**
- *Photon rocket:* D → ∞ in one direction, |A| = 0, infinite proper time. There the trace is not compact.

**4.3 When A shrinks to measure zero.** Let G(q) := ∫_{S²}(u\*−u_q)₊dω, with u\* cut off at U: the part of null infinity that still sees q. The proof of Theorem 2 gives dG/dτ ≤ −|A(q)|^{3/2}(4π)^{−1/2}. So:
> **Corollary 4 [PROVED].** *If |A(q)| ≥ κG(q)^β for all late q ∈ P with κ > 0, β < 2/3, then P is near.*

- *Smooth window.* If the window u\*−u_q has height δ and width ~δ^{1/2}, then |A| ~ δ, G ~ δ², β = ½. So P is near. This includes a pointlike end and the rim of an extended spacelike singular set in a background with bounded geometry in the far region.
- **Counter-scenario that remains.** P is visible, the trace is compact, and for each κ and β < 2/3 there are late q ∈ P with |A(q)| < κG(q)^β. So the window closes to a set of measure zero and is narrower than parabolic. D → ∞ is then permitted in it. Almost every direction is lost before it sees all of P. I have no example and no exclusion. A metric example without the null energy condition is easy (a conformal factor that is infinite at one point). With the condition, 4.2 excludes that example.

**4.4 Repair.** Two forms are possible:
1. *(chosen)* a clause in M1″, Section 5.
2. Count visible TIPs with compact trace as members of E. Then M1′ needs no clause, but (C_σ) and M4′ must treat these ends. This only moves content.

---

## 5. Task C: what remains, final wording

Version A of "enclosed" for weak censorship (REVIEW_ENCLOSED 5): *P is enclosed if for each q ∈ P an outer trapped region meets P∩I⁺(q).* E_A = data with a near TIP that is not enclosed.

**5.1 Christodoulou's Λ.**
> **M1′ (Λ) [ASSUMED].** *If 𝒪 ⊂ X_R is nonempty and open with Λ_R ≤ m on 𝒪 for some R, m, then E_A∩𝒪 is nonmeagre.*

> **M1″ (Λ) [ASSUMED], final.** *Let 𝒪 be as above, and let all near TIPs of generic x ∈ 𝒪 be enclosed. Then nonmeagre many x ∈ 𝒪 have both properties:*
> *(V) each visible TIP with compact trace satisfies the hypothesis of Theorem 2 or of Corollary 4;*
> *(R) for some direction ω₀ lost at u⁺, some neighborhood O of ω₀ and some u₁ < u⁺, one of these holds:*
> *(R1) for one late v each patch over O on T_v has 𝒩 < ε₁ or is weak about one center;*
> *(R2) for some V₀ ≥ V_\*(x,u₁,O) the chart of 2.3 has str < ε₀ in all cells over O with V ≥ V₀.*

> **Theorem 3 [PROVED; case (R1) with weak patches needs PRE 2611.36865].** *M1″ (Λ) implies M1′ (Λ).*

*Proof.* Suppose E_A∩𝒪 is meagre. Then generic x ∈ 𝒪 has all near TIPs enclosed. Take x with (V), (R) in this residual set. By (V) a visible TIP with compact trace is near, and it is not enclosed ([W] 3.3). This is impossible for x. So (H) holds. (R1) contradicts [P] Theorem 3 (or Theorem 1). (R2) contradicts Theorem 1 above. ∎
(M1″ stays logically equivalent to M1′, as in [P] Section 6: if M1′ holds, no such 𝒪 exists. The gain is the shorter list.)

**So M1″ is false only if, for generic x in an open set, one of these holds:**

> **(a)** *x has a visible TIP with compact trace that is not near. It is seen in the limit from directions of measure zero only (4.3).*
> **(b)** *for every direction ω₀ of first loss and every u₁ < u⁺:*
> *every late cone has a patch near ω₀ with 𝒩 ≥ ε₁ that is not weak about one center, **and** at arbitrarily late v there are cells near ω₀ with strain ≥ ε₀.* *This is realized by*
> *1. long-lived strong objects: infinitely many small black holes with inf m_j/γ_j = 0, or regular strong objects with lifetime/size → ∞;*
> *2. brief strong objects that use energy again: with unbounded regularity at their own scale, or in collisions with unbounded relative Lorentz factor, or with energy ≫ size in a larger ball ([Sc] Section 5; conditional reduction);*
> *3. diffuse waves with strain ≥ ε₀ on late cones.*

*Deleted against [Tr] Section 6:* "no wave chart (S)" and "no cone condition (K)". In addition, any realization needs Λ_R ≤ m, so loss in at least four directions that are not in one closed hemisphere ([SW] 3.5).

**5.2 Whole affine lifetime, Λ°.** Λ ≤ Λ°. So an open set with Λ°_R ≤ m has Λ_R ≤ m.
> **M1′ (Λ°)** *= the same statement with Λ°_R ≤ m.* **M1′ (Λ) implies M1′ (Λ°)** [PROVED]. **M1″ (Λ°)** *= M1″ with Λ°_R ≤ m in the hypothesis.* The same proof gives M1″ (Λ°) ⇒ M1′ (Λ°).

For Λ° a failure needs (a) or (b) and also ([SV] Proposition 6, [SW] Proposition 5):
> **(c)** *there are B_j → ∞ and incoming null geodesics from ∂B_j that are inextendible with affine length ≤ m+1/j. Infinitely many end in non-visible TIPs with compact trace, or they leave every compact set, and in that case their energy along each such ray exceeds every multiple of 1+(distance traveled), if that distance is infinite.*

So for Λ°, item 3 alone is not sufficient: waves that only focus the late cones, without incomplete rays, do no harm. For Λ they can.

**5.3 Position.** Number of assumed statements for weak censorship: 3, unchanged.

| | before | now |
|---|---|---|
| (S), (K) | hypotheses | removed |
| strain ≥ ε₀ | outcome only under (S), (K) | necessary for every failure of type (b) |
| visible TIP not near | unrestricted case | only measure-zero visibility with a narrow window |
| strain bound from data | OPEN | OPEN |

---

## 6. Three places where an error is most likely

1. **Proposition 2, step 6: the components h′_VX, h′_VV grow by √M and M.** A first version with only the energy gain M^{−1/2} would fail for them. *Checked:* (3.3) by symbolic computation. The gauge step uses derivatives of the same order, so no derivative is lost, and its constant does not depend on M, because it is applied in new units. The power count at top order holds for k ≥ 2. *Linear gain, numerical:* random solutions in the box, zero on u = 0, third-order cell norm: √M·N(M)/N(1) between 0.08 and 0.94 for M = 4, 16, 64, so it is bounded. This run tests the scalar equation, and not the gauge step. **Holds.**
2. **Constants: is ε₀ universal, and is there a circle?** Order: k, C₀, M, ε₀, then x, u₁, O, then V_\*. K(V₀) is large and unknown, but it enters (3.2) linearly. *Checked:* each error term has one factor of first derivatives and one top norm, by Gagliardo–Nirenberg; no power K² occurs. The domain is uniformly Lipschitz only because the full interval 0 ≤ u ≤ 1 is used and ∂P⁺ is an achronal graph near u = 1. **Holds.** A second reader should check Lemma 1 in full (logarithms, transversal derivatives at the corner), and injectivity of the chart.
3. **Lemma 3: energy, area, and the set A.** *Checked:* equality 4π in Minkowski space for velocities 0, 0.5, 0.9, 0.99; the direction of the inequality ∂_τu ≥ 1/D (an earlier start arrives not later than the varied ray); the test example, a conformal factor that is infinite at one point, violates the energy condition, as it must. The factor in u: here u = t−r, elsewhere in the project (t−r)/2; (4.1) changes only by a factor 2. **Holds.** The measure-zero case is not closed, and an argument with "every direction sees P" would be incorrect.

*Other limits.* Theorem 1 depends on [P] Theorem 1 with F1, F2 of [Sc] (one elliptic estimate quoted at higher order). It treats directions of the **first** loss only. Remark 3 is written briefly.

## 7. One line
**The null-infinity lemma M1′ does not close; the hypotheses (S) (wave chart with bounded first derivatives) and (K) (cone condition) were removed, and the case "visible, compact trace, not near" is reduced to visibility from a set of directions of measure zero.**

**Plain meaning.** Earlier we needed two assumptions to show that weak waves far away cannot destroy the future of distant observers: good coordinates, and waves that stay in a narrow cone. Both now follow from weakness itself. So trouble far away needs waves or objects that are strong at their own scale, again and again, at all distances. We also proved that something seen from a real part of the sky for a limited time cannot itself have lived forever.
**Implication:** the next target is one bound on the strain at late distances, or the case of many small black holes. **Verdict: good for the reduction; both conjectures stay open.**
