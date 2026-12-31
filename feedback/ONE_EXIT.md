# One exit near a vertex with growing modes: first positive case of M4′ (2026-12-31)

One author (AI), one session, no second reader. Script, log: `one_exit/checks.py`, `checks.log`.
Levels: **PROVED** (argument here, not refereed; it uses project files that are themselves only "claimed"); **CITED**; **SYMBOLIC**; **NUMERICAL**; **OUTLINE**; **FORMAL**; **OPEN**; **REFUTED**.
[Near] = CSIGMA_NEAR.md, [Lin] = CSIGMA_LINEAR.md, [KM] = KASNER_MODE.md, [Fam] = FAMILY.md, [Cat] = EXACT_CATALOGUE.md, [RT] = REVIEW_TOWERS.md, [RR] = REVIEW_REVERSE.md, [T4] = TOP_DOWN_4.md.

## 0. Results

**Two numbers.** Let g₀ be a homothetic vacuum vertex, L_Kg₀ = 2g₀, with end point O.
- **N** = dimension of the space of growing smooth modes (Re λ > 0) modulo gauge. Shifts of O that are not isometries are gauge and are not counted.
- **m** = dimension of 𝔨₊ = the Killing fields Z of g₀ with [K,Z] = −cZ, Re c > 0. These isometries move O to another vertex of the same metric.

| no. | statement | level |
|---|---|---|
| 0.1 | **The theorem in the task text is not correct as stated.** "One physical growing mode" is not sufficient. The end can move along a Killing direction of g₀ to a place where the coefficient of the mode is zero. Condition needed for the proof: **N > m** | see 0.4, 0.5 |
| 0.2 | **Theorem 1.** Let g₀ satisfy (H1), (H2), (H3), and N > m. If x ∈ 𝒟 has an end with a tower whose limit set consists of towers of g₀, then M4′ holds at x, by alternative (a): there are y_k → x for which every tower near that of x leaves a fixed neighborhood V. V depends only on g₀ and the tower parameters | PROVED, given [Near], [Lin], and the cited theorems of Section 8 |
| 0.3 | **Corollary.** The data with an end that finally stays in V form a **meagre** set. Neutral modes are permitted. No hyperbolicity is needed | PROVED, same inputs |
| 0.4 | **For m = 0 one growing mode is sufficient** (the theorem of the task). For m ≥ 1 and N ≤ m the conclusion fails if the end is nondegenerate (3.2) | first part PROVED; second part OUTLINE |
| 0.5 | **Published instance of the failure, inside a symmetry class:** nondegenerate true spikes of T³-Gowdy solutions. There the limit is a Kasner solution with a growing mode, N = m = 1 in the class, and the set of data is open (Ringström 2009) | theorem CITED; translation into N and m PROVED for the rates |
| 0.6 | **Unconditional examples of Theorem 1:** every nonflat Kasner vertex except (−1,2,2)/3: N ≥ 4 > 3 = m. Also F(ε,c), 0 < c < c\*, where [Fam] gives N ≥ 3 > 1 = m | Kasner PROVED; F: as in [Fam] (symbolic at three exact pairs) |
| 0.7 | **Kasner (−1,2,2)/3 has N = m = 3**, so Theorem 1 does not apply to it. For g_ε, N ≥ 1 = m; equality is not proved. Whether an open set of data can keep its ends near these vertices is open (3.5) | PROVED (first); OPEN (last) |
| 0.8 | **"M4′ ⇔ a physical growing mode exists" is false in general.** It holds, as a statement on open sets of data, for vertices with m = 0 and no neutral physical mode | 4 |
| 0.9 | The adjoint problem of the task (growing coefficient as a functional on the first slice) is not needed. One perturbs on a late slice and evolves back over a **finite** time | PROVED (2.4) |
| 0.10 | In the space X_R the perturbation must fit in the ball B_R. Theorem 1 holds there only for ends whose trace has closure inside int B_R, and given one density statement. **This is a gap of the chain in [T4] 2.2** | 5.3 |

**Plain meaning.** Suppose a collapse settles to a self-repeating pattern, and the pattern has a growing disturbance. We proved that a small change of the data pushes the collapse away from the pattern, if there are more growing disturbances than directions along which the pattern can slide without change. If the pattern can slide, the singular point can move to a place where the disturbance is absent. Then the collapse survives every small change. This happens in a known class of solutions.
**Implication:** the first positive case of the instability statement is a theorem, with one corrected hypothesis. "Has a growing mode" must be replaced by "has more growing modes than sliding directions" in the plan. **Verdict: good for the method, bad for the simple criterion, neutral for the conjectures.**

---

## 1. Hypotheses and statement

(H1), (H2), D, Σ_a, τ, w: as in [Near] Section 1. S(T) = linearized evolution in wave gauge followed by the homothety, on E_k = H^k×H^{k−1}(Σ_{w₀}).
> **(H3)** *Every isometry of g₀, defined on D∩{τ ≥ τ₀} with values in a slightly larger D, that maps P (near O) into P commutes with K. These isometries form a compact group 𝒢.*

- (H3) excludes one item that [Near] named as open ("drift along isometries that do not commute with K"). *Kasner:* the Killing fields are ∂_i and, for equal exponents, one rotation. A map that fixes the end x = 0 is a rotation or a reflection. So (H3) holds. *F(ε,c), c < c\*:* the Killing algebra is spanned by ∂_σ (and a rotation for c = 0). ∂_σ moves O. A discrete isometry f preserves the homothety up to a multiple of ∂_σ, and this multiple is zero because f fixes O. So (H3) holds.
- (H3) implies that no Killing field has a weight with Re c < 0, and that those with Re c = 0 are in the Lie algebra of 𝒢.

**Orders.** Fix k with γ_k < 0 ([Lin] (2.1)), k ≥ k₀, and **k₁ = k+8**. Towers are taken with **σ ≥ k₁**.
- *Why.* The tower topology for σ = 1 controls fewer than 3 derivatives. [Near] needs k₀ > 7.5 at the simplest vertex. With σ = 1 a tower can stay in V while the solution is not close to g₀ in C^{k₀}. The proof has no start then.
- *Cost.* (C_σ) and M4′ must be used with the same σ. All results of [RT] hold for each integer σ ≥ 1. By REVERSE_ORDER Theorem 3 one may use all orders, and M4_∞ permits one level that depends on x. So the chain accepts this.

**Neighborhood V.** For parameters 𝐩 let 𝒦 ⊂ X̂_𝐩 be the set of rescaled 𝐩-towers that are realized in g₀ and end at O. **𝒦 is compact and invariant under S.** (Closed as in [RT] Lemma A. The slices of size 1 lie in a bounded range of τ: D⁺(U) contains the later part of P, so τ is bounded below; the curvature bound n and g₀ not flat bound it above.) "Limit set {g₀}" means **ω(𝒯) ⊂ 𝒦**. This is the correct reading, since slices and parametrizations are parts of a tower, and one geometry has many towers. Rotations in 𝒢, the choice of slices, and the choice of the base points q_j do not lead out of 𝒦. So leaving V is a statement on the geometry and not on the choices.

> **Theorem 1.** *Let g₀ be a nonflat homothetic vacuum vertex with regular center, with (H1), (H2), (H3), and N > m. For each 𝐩 with σ ≥ k₁ there is an open V ⊃ 𝒦 with this property. Let x ∈ 𝒟, 𝒯 ∈ Γ(x), S^j𝒯 ∈ V for all j ≥ j₀. Then there are a neighborhood B of 𝒯 and data y_k → x in 𝒟 such that **each** 𝒯′ ∈ Γ(y_k)∩B has S^j𝒯′ ∉ V for at least one j ≥ j₀. The y_k−x can be chosen with compact support.*

- *Stronger than asked:* ω(𝒯) ⊂ 𝒦 is not needed, only that the tower stays in V. If ω(𝒯) ⊂ 𝒦, such a j₀ exists.
- "Unenclosed" is not a hypothesis. So the theorem covers hidden ends too.

> **Corollary 1 [PROVED].** *Let F_V = the data in 𝒟 that have a 𝐩-tower with S^j𝒯 ∈ V′ for all late j, V′ open, closure of V′ in V. F_V is meagre.*

*Proof.* F_V is contained in the countable union of the sets Z = {y ∈ 𝒰_β : some 𝒯′ ∈ Γ(y)∩B̄_l has S^j𝒯′ ∈ closure V′ for all j ≥ j₀}, over β, j₀, and a countable basis B_l with arbitrarily small members. Z is closed ([RT] Lemma A). If x ∈ Z, 𝒯 its tower, choose a basis set B_l ∋ 𝒯 so small that B̄_l ⊂ B(𝒯). By Theorem 1 x is not in the interior of Z for this l. So let x be outside the meagre union of all boundaries ∂Z, and in F_V. Then x is in some Z with B̄_l ⊂ B(𝒯), so in its interior. Contradiction. ∎

---

## 2. Proof of Theorem 1

**Scheme.** Suppose that the conclusion is false for 𝒯, V, B, j₀. Then there is an open 𝒪 ∋ x such that every y ∈ 𝒪 has a tower in Γ(y)∩B that stays in V for all j ≥ j₀. Call these data and ends *good*. We construct an N-parameter family in 𝒪. We show that the good parameters are the image of a Lipschitz map from a subset of ℝ^m. For N > m this set has measure zero. Contradiction.

Order of constants: g₀, 𝐩, k → T → Λ (cone) → ε, r₁ → V → j₀, B (from x) → x′ → a₀.

### 2.1 From towers to charts
> **Lemma 1 [PROVED].** *For each ε there is V ⊃ 𝒦 such that S^j𝒯′ ∈ V for j ≥ j₀ implies closeness (N) of [Near] in C^{k₁} from stage j₀ on, for this end, on Σ_{2w₀}, with w₀ = w₀(𝐩).*

*Proof.*
1. By σ ≥ k₁ and interpolation, the data (h_j,k_j) are ε′-close in C^{k₁+1} to the data of a slice U of g₀. The reduced solutions are then close on the slab, and after finitely many stages on each fixed range of τ.
2. In g₀, P∩J⁺(U)∖O lies in D⁺(B̄_ρ) ⊂ int D⁺(B̄₂). By compactness of 𝒦 there is w₀(𝐩) such that D_{2w₀} over a fixed range [C,C+T+1] of later τ lies in int D⁺(U). (H1) is available for each small w₀. This gives (N1).
3. S^j𝒯′ is close to ξ ∈ 𝒦 and S^{j+1}𝒯′ to ξ′ ∈ 𝒦. So Sξ and ξ′ are close. In the limit they have equal data, so they differ by an isometry of g₀ that maps the end O to itself and P to P. By (H3) it is in 𝒢. This gives (N2). ∎

[Near] 2.6, run at base order k₁, replaces the charts by solutions in wave gauge on slabs of length T, with deviation ≤ Cε in E_{k₁}. *The all-order statement of [Near] is not needed. Only its contraction at one fixed order is used.* So the bounds hold from stage j₀ on, and not only after a time that depends on the datum. This is important for 2.5.

### 2.2 Spectral splitting
On E_k, S(T) has essential radius < 1 ([Lin] Proposition 2). Let δ > 0 be small, with no eigenvalue in −δ ≤ Re λ < 0. Let M be the finite-dimensional generalized eigenspace with Re λ ≥ −δ, and M^g ⊂ M the part that is pure gauge.
- *M^g consists of L_Xg₀ with X smooth.* The spectral projection of L_Xg₀ is L_{X′}g₀, X′ = the spectral projection of X for the vector equation □X = 0, since X ↦ L_Xg₀ intertwines the two semigroups. So the projection of the *closure* of gauge solutions is a finite-dimensional space of true gauge solutions. This closes the weak point (1) of [Lin] Section 6.
- X can be taken in a finite-dimensional space 𝒳 of smooth fields, invariant under ad K. The kernel of X ↦ L_Xg₀ on 𝒳 is 𝔨 = 𝔨₊ ⊕ Lie 𝒢. Let 𝒴 be a complement, 𝒴 ≅ M^g.
- W = E_k/M^g, S̄ the induced map. **P(w), Q(w)** = norms of the components of w in W with Re λ > 0 and with Re λ ≤ 0. After removal of constraint-violating modes (2.3, item 2) the first space has dimension N. Let λ₁ > 0 be its smallest real part. Choose T so large that
 (2.1) |S̄p| ≥ 8|p|, |S̄q| ≤ 2|q|, in norms adapted to one unit of length T.
 If the q-part has polynomial growth or is bounded with a large constant, use an equivalent norm in which its growth is at most e^{λ₁T/4}, and replace the constants 8, 2 by e^{3λ₁T/4}, e^{λ₁T/4}. Only the ratio is used. **Neutral modes and their Jordan blocks are in Q and do no harm.**

### 2.3 Charts of a good end, and the difference of two good ends
> **Lemma 2 (centered charts) [PROVED].** *A good end has charts Θ_j, j ≥ j₀, with deviations u_j in wave gauge, ‖u_j‖_{E_{k₁−2}} ≤ Cε, and*
>  (2.2) Θ_{j+1} = Θ_j∘H∘exp(Y_j), *H = the homothety by e^{−T}, Y_j ∈ 𝒴,*
>  (2.3) *the M^g component of u_j is zero for each j.*
> *There is no component of the transitions in 𝔨. Y_j = Y(u_j) is a smooth function of u_j. The first chart is (a chart of (N))∘R∘exp(ζ)∘exp(X), R ∈ 𝒢, ζ ∈ 𝔨₊, X ∈ 𝒴, |ζ|, |X| ≤ Cε.*

*Proof.*
1. Rotations R_j ∈ 𝒢 of the transitions in (N2) are absorbed: replace the chart j by its composition with the product of the earlier rotations. This is possible because 𝒢 commutes with H.
2. Start from Θ_{j₀} as described. Continue the solution in wave gauge, and define Y_j by (2.3) (implicit function theorem, since Y ↦ L_Yg₀ is an isomorphism 𝒴 → M^g). Let b_j be the transition from Θ_j to the chart of (N). While b_j is near the identity, b_j\*(g₀+u_j) = g₀+O(ε) gives b_j = exp(ζ_j)∘(1+O(ε+|u_j|)), ζ_j ∈ 𝔨 (estimate for the Killing operator on a ball). So the class of u_j in M/M^g is O(ε+|u_j|²). Its M^g component is 0. The rest contracts. With the contraction of the high norm ([Near] Lemma 2) one obtains |u_j| ≤ Cε as long as |ζ_j| ≤ r.
3. *The 𝔨₊ part.* H^{−1}exp(ζ)H = exp(e^{cT}ζ). So ζ_{j+1} = e^{cT}ζ_j+O(ε)+O(|ζ_j|(ε+|ζ_j|)): the map is expanding. By Brouwer's theorem for each J there is a start ζ_{j₀} with |ζ_j| ≤ Cε for j ≤ J. Compactness gives one start for all j. The Lie 𝒢 part of b_j can drift. It is an isometry that commutes with H, so it changes no estimate. ∎

**Meaning of step 3.** The position of the end relative to the Killing directions is fixed once, at the stage j₀. This is the usual choice of the blow-up point. The number ζ is the only trace of the Killing directions.

> **Lemma 3 (cone) [PROVED].** *Let Θ_j, Θ′_j be centered charts of two good ends of two solutions, w_j = u_j−u′_j. Put P_j = P(w_j), Q_j = Q(w_j), and H_j = the weighted norm of w_j in E_{k+2}. There is Λ = Λ(g₀,T) such that for small ε the conditions*
>  (2.4) Q ≤ P, H ≤ ΛP, P > 0
> *at one stage imply the same at the next stage, with P_{j+1} ≥ 4P_j. So they never hold for two good ends.*

*Proof.*
1. *Equation.* Both u and u′ solve (2.1) of [Near]. So w solves a linear equation with principal part ĝ(u) and coefficients that differ from those of g₀ by O(ε), with source terms ∂²u′·w. This needs u′ in an order ≤ k₁, which is available. So w(T) = S(T)w(0)+O(ε)‖w(0)‖_{E_{k+2}} in E_k. *The loss of derivatives of the quasilinear equation is put into the factor H.*
2. *Constraints.* u and u′ satisfy the nonlinear constraints and gauge condition. So w satisfies the linear ones up to O(ε)H_j. The linearized constraint map on a ball, without a boundary condition, has a bounded right inverse (Section 8). So w is a solution of the linear constraints plus O(ε)H_j, and constraint-violating modes enter only through this error.
3. *Change of chart.* |Y_j−Y′_j| ≤ C|w_j|. The new difference is changed by L_{Y−Y′}g₀ ∈ M^g, which is zero in W, and by O(ε)H_j. **Without (2.2) there would be a term ε·|ζ_j−ζ′_j| with ζ in 𝔨₊, which can grow faster than P. Lemma 2, step 3 removes it.**
4. *High norm.* [Near] Lemma 2 for this linear equation gives H_{j+1} ≤ ¼H_j+C₁‖w_j‖_{E_k}. The outflow boundary pays for the loss of domain, as in [Near] 2.4. The M^g component of w_j is 0 by (2.3), so ‖w_j‖_{E_k} ≤ C(P_j+Q_j).
5. *Closing.* P_{j+1} ≥ 8P_j−CεΛP_j ≥ 4P_j. Q_{j+1} ≤ 2P_j+CεΛP_j ≤ P_{j+1}. H_{j+1} ≤ (¼Λ+2C₁C)P_j ≤ ΛP_{j+1}, for Λ = 8C₁C and then ε small.
6. So P_j ≥ 4^{j−j₀}P_{j₀} → ∞. But P_j ≤ C(|u_j|+|u′_j|) ≤ Cε. Contradiction. ∎

### 2.4 The family of data
**Where the perturbation is made.** Not on the first slice. Let S₀ be a Cauchy hypersurface of M(x′) that contains the slice Σ_{2w₀} of the stage j₀ (Bernal–Sánchez, Section 8). **Time evolution between the first slice and S₀ goes in both directions, and the time is finite.** So each small smooth change of the vacuum data on S₀ with compact support is the development of data y on the first slice, y−x′ is smooth with compact support, and y → x′ in every C^k when the change tends to 0 in C^∞ (Cauchy stability on a compact region). The powers of s that a short pulse loses (REVERSE_ORDER 2.3) do not occur: the scale s_{j₀} is fixed, and only the amplitude tends to 0. This is the exact place where a smooth growing mode is better than a pulse.

> **Lemma 4 [PROVED, given the cited theorems].** *There is x′ ∈ 𝒪 without local Killing initial data on an annulus A ⊂ {w₁ < w < w₂} ⊂ S₀, w₀ < w₁. For a ∈ ℝ^N, |a| < a₀(x′), there are smooth vacuum data y_a ∈ 𝒪 whose difference from x′ on S₀ is supported in {w ≤ w₂} and equals on Σ_{w₁}*
>  (2.5) Σa_iφ_i+O(ε)|a|+O_{x′}(|a|²), *also for differences y_a−y_{a′}, with |a−a′|(O(ε)+O_{x′}(a₀)),*
> *in E_{k₁−2}. Here φ₁, …, φ_N are smooth modes with zero M^g component, whose classes are a basis of the growing space.*

*Proof.*
1. *x′.* Data without local Killing initial data near a given point are dense, with perturbations of small support (Beig–Chruściel–Schoen). Then use evolution between S₀ and the first slice. 𝒪 is open, so x′ ∈ 𝒪 is good. It need not converge to g₀. It only stays in V.
2. *Linear solutions near φ_i.* φ_i solves the linear constraints of g₀. For x′ the error is O(ε) on {w ≤ w₂}. Correct it with the right inverse on the ball, without boundary condition. The norm of this inverse depends on g₀ only, so the correction is O(ε).
3. *Compact support.* Multiply by a cutoff that is 1 on Σ_{w₁} and is supported in {w < w₂}. The error of the linear constraints is supported in A. Since A has no Killing initial data, it can be removed by a correction supported in A (Corvino–Schoen, Chruściel–Delay). **This correction can be very large, with a constant that depends on x′. It is zero on Σ_{w₁}, so it does not enter (2.5).**
4. *Nonlinear constraints.* The inverse function theorem in the same weighted spaces gives a correction O_{x′}(|a|²) with support in {w ≤ w₂}, C¹ in a. Choose a₀ small, dependent on x′. ∎

### 2.5 End of the proof
1. Let G ⊂ {|a| < a₀} be the set of parameters a for which y_a is good. By assumption G is the full ball. B is chosen so small, at the start, that at stage j₀ the charts of all towers in B are within r₁ of each other, for all data near x. *This is possible because j₀ is fixed by x.* So each good end of y_a has a first centered chart Ψ∘R∘exp(ζ(a))∘exp(X(a)), Ψ = one common chart of x′, ζ(a) ∈ 𝔨₊, |ζ(a)| ≤ 2r₁. Rotate so that R = 1.
2. exp(ζ) is an isometry of g₀. So ζ acts only on the deviation, which is O(ε) with derivatives. With (2.3) at j₀ the difference of two first deviations is
 (2.6) w_{j₀} = Σ(a−a′)_iφ_i+O(ε+r₁+C_{x′}a₀)|a−a′|+O(ε)|ζ(a)−ζ(a′)| (modulo M^g, which is normalized to 0).
3. If |ζ(a)−ζ(a′)| ≤ (c/ε)|a−a′| and a ≠ a′, then (2.4) holds at j₀. Lemma 3 forbids this. So for all a, a′ ∈ G
 (2.7) **|a−a′| ≤ (ε/c)·|ζ(a)−ζ(a′)|.**
4. So ζ is injective on G, and a is a Lipschitz function of ζ ∈ ζ(G) ⊂ ℝ^m. **G has Hausdorff dimension ≤ m < N, so measure zero.** (For m = 0: G has at most one point.) G is not a full ball. Contradiction. ∎

- *All towers of y in B are treated at once,* because ζ(a) can belong to any good end. This was the open item in [RR] 3.4 ("for every choice of slices").
- *Rates.* The exit occurs after about λ₁⁻¹log(ε/|a|) units of log scale.

---

## 3. Killing directions: why N > m, and what happens otherwise

### 3.1 The mechanism
Let Z ∈ 𝔨₊ have weight c, and φ a growing mode of rate λ. An antiderivative ψ, L_Zψ = φ, has rate λ−c. If λ < c, ψ **decays**. Let the end of x have the decaying part ψ in its deviation. A perturbation aφ is then equal, to first order, to the motion of the end by a along Z. The end moves, and the new end is as good as the old one.
- *Consequence for [KM] Theorem 4.* A Killing field X with weight c > 1 gives the mode of rate 2c−2. For c < 2 we have 2c−2 < c. **So the only known general source of a growing mode also supplies a direction that can absorb this mode.** This source alone (N = 1, m ≥ 1) never gives M4′ through Theorem 1.

### 3.2 Partial converse
> **Proposition 1 [OUTLINE].** *Let no neutral physical mode exist (or let all of them be tangent to a smooth family of vertices with the same N, m). Let x have a good end. Let Λ_x: 𝔨₊ → ℝ^N be the coefficient of the growing modes in L_Zu at stage j₀, followed to infinity with the linear evolution on x. If Λ_x is onto (so N ≤ m), every y near x has a good end near that of x.*

*Reason.* Lemma 2 leaves ζ ∈ ℝ^m free. The final growing coefficient is a map (y,ζ) ↦ ℝ^N with derivative Λ_x in ζ. Brouwer's theorem gives a zero for each y near x. The other components contract. *Not written:* existence and C¹ dependence of the final coefficient for the nonlinear equation.
- For N > m the map Λ_x is never onto. This agrees with Theorem 1. For N ≤ m and Λ_x not onto nothing is decided.

### 3.3 The published case: true spikes
Gowdy solution on T³, asymptotic velocity v at a point θ. Kasner exponents: p_θ = (v²−1)/(v²+3), p = 2(1∓v)/(v²+3) for the two Killing directions. The twist mode in the class has rate λ = −2p_min, and ∂_θ is a Killing field of the limit with weight c = 1−p_θ:
 (3.1) λ = 4(v−1)/(v²+3), c = 4/(v²+3), **λ−c = 4(v−2)/(v²+3)** [SYMBOLIC].
- λ > 0 ⇔ v > 1, and the antiderivative decays ⇔ v < 2. **So N = 1 = m, with absorption, exactly for 1 < v < 2.** This is the range in Ringström's definition of a nondegenerate true spike: *"Assume 1 < v_∞(θ₀) < 2 … If ∂_θq₂(θ₀) ≠ 0, then θ₀ is called a nondegenerate true spike."* The condition ∂_θq₂ ≠ 0 is "Λ_x is onto".
- *"Proposition 3. 𝒢_{l,m} is open in the C²×C¹-topology on initial data"*, 𝒢_{l,m} = solutions with l nondegenerate true and m false spikes.
- So in this class an open set of smooth data has an end at which the limit has a physical growing mode, and no perturbation in the class removes it. **The implication "one physical growing mode ⇒ exit" is REFUTED as an argument that uses only the mode, (H1), (H2).** *Scope:* the refutation is inside the symmetry class. In the full space the same Kasner limits have N ≥ 4 > 3 (3.4), so Theorem 1 removes these ends by perturbations without symmetry.

### 3.4 Table of vertices

| vertex | N | m | N > m? | result |
|---|---|---|---|---|
| Kasner, u > 1 | **≥ 4** | 3 | **yes** | Theorem 1 applies [PROVED] |
| Kasner (−1,2,2)/3, u = 1 | 3 ([KM] Theorem 1) | 3 | no | not covered |
| g_ε = F(ε,0) | ≥ 1; other growing modes not known | 1 | not known | not covered |
| F(ε,c), 0 < c < c\* | ≥ 3 ([Fam] 4.5: 2/3 and one complex pair) | 1 | yes | Theorem 1 applies at the three pairs where [Fam] is symbolic; elsewhere NUMERICAL |
| D = 50 Kasner of [KM] 4.2 | 0 | > 0 | no | correct: no exit expected |
| sigma model, stable naked vertex (analog) | 0 | 0 | no | correct: the theorem must not apply |
| vertex without Killing field of weight Re c > 0 | N | 0 | ⇔ N ≥ 1 | Theorem 1 |

*Kasner, u > 1.* p₁ = −u/D, c₁ = (1+u)²/D, c₂ = u²/D, c₃ = 1/D, λ = 2u/D, D = 1+u+u². For X = ∂₁ the twist potential ω(t,x₂,x₃) solves
 (3.2) t^{−1}∂_t(t^{1−4p₁}∂_tω) = t^{−4p₁}Σ_{i=2,3}t^{−2p_i}∂_i²ω.
For each polynomial q(x₂,x₃) there is a solution ω = t^{4p₁}q+(finitely many terms with ∂²q, ∂⁴q, …), smooth for t > 0 [SYMBOLIC, tested on monomials of degree ≤ 3]. The monomial x₂^bx₃^c gives the rate (2u−bu²−c)/D. The curvature component δR_{t123} is gauge invariant ([KM] 1.1), and its leading term is q times a power of t. So these modes are physical and linearly independent. Growing ones: 1, x₃, and x₃² for every u > 1. In addition x₂ if u < 2, and x₃³ if u > 3/2. **So N ≥ 4 for every u > 1.** At u = 1 only 1, x₂, x₃ grow.
- *Consequence [PROVED, given (H1), (H2) of [Lin] 0.6].* Cover u > 1 by countably many neighborhoods V. **In 𝒟, the data with an end that converges to a Kasner vertex with u > 1, in the sense of towers with σ ≥ k₁(u), are meagre.** These ends are hidden. So this is a test of the method and gives nothing for censorship.

### 3.5 A prediction at u = 1 [FORMAL]
Near (−1,2,2)/3 let n(x₁,x₂,x₃) be the amplitude of the twist mode. A good end is a point with n = ∂₂n = ∂₃n = 0: three equations for three coordinates. The solution is stable if ∂₁n ≠ 0 and the matrix (∂_i∂_jn), i, j = 2, 3, is invertible. ∂₁n belongs to a mode of rate −2/3. The matrix is the neutral deformation to F(ε,c) ([Cat] table, n = 2). So the limit is a member of F(ε,c) and not Kasner.
- For c ≠ 0 [Fam] gives an additional growing pair of small rate, which is not visible at Kasner to first order. Then N = 3 > 1, and these ends are removed by Theorem 1. For c = 0 the additional rates are 0 to first order.
- So the formal picture gives no stable open set if c ≠ 0 generically. **Whether an open set of vacuum data has ends that stay near (−1,2,2)/3 is OPEN.** All these ends are hidden, so M4′ (alternative (b)) is not in danger.

---

## 4. The proposed equivalence

> **Theorem 2.** *Let g₀ satisfy (H1), (H2), (H3), m = 0, and have no neutral physical mode. Let V be small. Equivalent are: (i) N ≥ 1; (ii) the data with an end that finally stays in V are meagre; (iii) no open set of data consists of such data.* [(i) ⇒ (ii) ⇒ (iii) PROVED, given that 𝒟 is a Baire space; (iii) ⇒ (i) OUTLINE, if at least one datum with such an end exists]

*Proof of (iii) ⇒ (i).* Let N = 0. In centered charts all components of u contract: |u_{j+1}| ≤ ½|u_j|+C|u_j|². So a solution that is ε-close at one stage stays ε-close and has an end. Closeness at one stage is open. *Not written:* the transfer from charts back to towers in V with fixed 𝐩. ∎

**Corrections to the equivalence in the task text.**
1. It is false without m = 0 (3.3). The correct sufficient condition is N > m.
2. *At a single datum it is false for a trivial reason.* M4′ asks for one tower. If the bound n of this tower is attained, nearby data may have no 𝐩-tower at all ([RR] 3.3). So M4′ can hold at a datum with a stable end. The equivalence must be stated for open sets, or for towers with strict bounds.
3. With N = 0, M4′ can still hold through alternative (b): the ends near g₀ are enclosed. So for a stable vertex M4′ ⇔ hidden.
4. STABLE_HIDDEN 8.1 ("the growing mode removes an open set") needs the same correction: N > m.

**Echoing limits [OUTLINE].** Replace S(T) by the map over one period Δ, T = a multiple of Δ, and [Near] Theorem 1 by its Theorem 2. Changes: (a) weights of Killing fields are defined by the discrete homothety; (b) the shift along the orbit is a neutral mode, equal to a constant rescaling of g. Two solutions can drift apart in phase. Let the scale of the charts be a further modulation parameter, so that this component is 0 as in (2.3); (c) r_ess of the period map: the proof of [Lin] Proposition 2 uses the flow only, but it is written for homothetic metrics. (H1), (H2) are not verified for any echoing vacuum example.

---

## 5. Questions of the task on supports and spaces

**5.1 Which object must be supported where.**

| object | support |
|---|---|
| growing mode φ | all of D, not contained in P̄. This is no obstacle. Only a cutoff of φ is used as data |
| perturbation of the data | compact, in J⁻({w ≤ w₂} at stage j₀) ∩ (first slice). It is in an arbitrarily small neighborhood of the closure of the trace of P, if j₀ is large and w₂ small, because ingoing surfaces {w = const} converge to N toward the past |
| coefficient functional ℓ of φ (the "partner") | **P̄** (Proposition 2) |

> **Proposition 2 [PROVED].** *ℓ vanishes on data that are zero on P̄∩Σ. ℓ is not zero.*

*Proof.* Let h vanish on P̄∩Σ. By domain of dependence h = 0 on P̄. Write h = Σℓ_iφ_i+(gauge)+(part of growth o(e^{λ₁τ})) on Σ_{w₀}, and restrict to P̄. So a combination φ of growing modes is gauge plus slower terms on P̄. Its gauge-invariant data on P̄ are therefore zero to all orders at N, since it is a homogeneous mode. Then φ is, modulo gauge, supported in w ≥ 0 and vanishes to infinite order at N. The weighted energy with the weight w^{−2M} on 0 < w < w₀ is finite, and it decays at a rate that tends to −∞ for M → ∞, because w increases at a positive mean rate along the rays near N. So φ = 0. Nonzero: ℓ_i(φ_i) = 1. ∎
- The step "slower part plus gauge" is short: the gauge field on P̄ must be extended smoothly over N. Theorem 1 does not use Proposition 2.
- So exterior perturbations of the data (outside P̄) never change ℓ. This is ledger 2.1 and 2.2 in linear form.
- *Support strictly inside P:* possible at Kasner u = 1, since the partner (2.1) of [KM] is a function that is positive in the interior. For general vertices ℓ could be supported on N alone; not excluded here, and not needed.
- The "Fredholm hypothesis" of [KM] 2.1 is not needed for M4′.

**5.2 Fixed neighborhood and symmetries.** V is fixed before x. Leaving V is meaningful modulo 𝒢, slices, and base points (Section 1). A shift of O that is not an isometry is in M^g and is removed by the choice of charts (2.3). A shift along 𝔨₊ is not visible in the metric. It is the parameter ζ.

**5.3 The space X_R (weak censorship) [gap].** Data in X_R are exact Kerr data outside B_R. Lemma 4 gives data in X_R only under two conditions:
- **(R)** the closure of the trace of P lies in int B_R. If the end forms late, its trace contains points outside B_R. Then Lemma 4 leads out of X_R. Perturbations inside B_R that evolve to a nonzero ℓ are not excluded, but a proof needs a unique continuation statement for the dual solution from the domain of dependence of B_R. I have none, and the domain is a double cone, so nothing forces it.
- **(K)** density in X_R of data without local Killing initial data on A. The cited theorems are for asymptotically flat data in weighted spaces, and for compact manifolds with boundary without global Killing initial data. For X_R I found no quotable statement.
- *Possible repair, not checked:* replace X_R by the space of data that differ from a Kerr slice by terms that decrease faster than every power of r. It is a Fréchet space condition, and compactly supported changes are permitted. The openness statements of [T4] W1, W2 must then be proved again. *For 𝒟 (strong censorship) no change is needed.*
- For closed Σ the cited density theorem needs a condition on the mean curvature. So Theorem 1 is conditional on (K) there.

---

## 6. What remains of M4′

| item | status after this file |
|---|---|
| limit set = one homothetic vertex with N > m | **theorem** (given (H1) to (H3), σ ≥ k₁) |
| the same, echoing | outline |
| (iii) neutral modes | **no obstacle if N > m.** For N = 0 with neutral modes: open |
| 0 < N ≤ m | open; the conclusion can fail in the presence of symmetry. *New case, not in the task list* |
| **(i) existence:** each unenclosed limit vertex or orbit has N > m | **open, no method.** This is the instability statement proper. For m = 0 it is "N ≥ 1" |
| (ii) limit sets that are not a single orbit | open. Lemma 3 is a cone argument and needs only a uniform splitting of the linear cocycle over Λ with an unstable part transversal to Λ, and [Near] Theorem 2. If the unstable direction is inside Λ, (2.7) gives nothing |
| ends outside (H1), (H2), or with towers of low order only | open ([Near], (R1), (R2)) |

**A useful special form.** An unenclosed vertex without Killing fields has m = 0. HIDDEN and FAMILY_SPHERES show that the known vertices with Killing fields are hidden. *If all vertices with m ≥ 1 are hidden* (OPEN), then for unenclosed vertices the task's criterion "one growing mode" is correct.

**One line: does not close M4′. The part "a growing mode of the limit produces an exit for nearby data, for every tower" is now a theorem in 𝒟 at homothetic limits with (H1) to (H3) and N > m, conditional on the claimed inputs [Near] and [Lin].**

---

## 7. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 7.1 Killing directions (Lemma 2 step 3, (2.7), N > m) | the simple theorem ignores them; a term ε\|ζ_j−ζ′_j\| can grow faster than P | First version of this proof compared one perturbed solution with x and failed at this term. The final version fixes ζ once at j₀. Test: the criterion reproduces the interval 1 < v < 2 of true spikes exactly (3.1). Model: with N = m = 1 all 200 random perturbations keep a good end; with N = 2, m = 1 none does (`checks.log`) |
| 7.2 Order of constants: B, r₁, j₀ against x′ and the start of high-order bounds | if the bounds held only after a stage j₁(x′), ends in B could be far apart at j₁, and φ would be placed near the wrong end | avoided: closeness is required in C^{k₁} with k₁ = k+8, so [Near] 2.6 gives the bounds from j₀ on. Price: σ ≥ k₁. The large constant of x′ enters only in a₀ and outside Σ_{w₁} |
| 7.3 Loss of derivatives and constraints in the difference (Lemma 3, items 1 to 4) | the solution map is not C¹ on E_k, and w is not a linear vacuum solution | two norms: error O(ε)H, and H contracts up to low norm. This uses [Near] Lemma 2 for a linear equation with coefficients close to g₀, whose boundary terms are described there but not written. **If [Near] Lemma 2 fails, Theorem 1 fails** |

Other weak points: (1) Lemma 1, step 2 and compactness of 𝒦 are short; (2) Lemma 4 for C^∞ smallness: the cited density theorem is in C^{ℓ,α} for each ℓ ≥ 6, and smoothness needs the version with exponential weights; (3) the semi-uniform ergodic theorem behind [Lin] Proposition 2 is cited there from memory; (4) Proposition 2, gauge step.

## 8. Theorems used, and prior work
- **Beig–Chruściel–Schoen**, [gr-qc/0403042](https://arxiv.org/abs/gr-qc/0403042) (TeX read). Theorem on compact manifolds with boundary: if 𝒦(M) = {0}, *"For any p ∈ M∖∂M and for any ε > 0 there exists r > 0 and an ε-small, in a C^{ℓ,α}×C^{ℓ,α} topology, vacuum perturbation … such that 𝒦(𝒰) = {0} for all 𝒰 such that 𝒰∩B(p,r) ≠ ∅. Further, (K_ε,g_ε) can be chosen to coincide with (K,g) in a neighborhood of ∂M."* And for data with an asymptotically flat region: *"the subset of vacuum initial data sets without global KIDs is open and dense."*
- **Corvino–Schoen**, [gr-qc/0301071](https://arxiv.org/abs/gr-qc/0301071) (TeX read): if DΦ has *"an injective formal L²-adjoint"* on Ω, small changes of Φ supported in the closure of Ω are realized by changes of the data with support there. **Chruściel–Delay**, [gr-qc/0301073](https://arxiv.org/abs/gr-qc/0301073) (abstract read): *"we study surjectivity properties of the constraint map in general relativity in a large class of weighted Sobolev spaces."*
- *Right inverse on a ball without boundary condition:* standard. The adjoint acts on fields with zero Cauchy data at the boundary, is overdetermined elliptic, and has no kernel there. Not quoted.
- **Bernal–Sánchez**, [gr-qc/0512095](https://arxiv.org/abs/gr-qc/0512095) (abstract read): *"Any compact spacelike acausal submanifold H with boundary can be extended to a spacelike Cauchy hypersurface S."*
- **Ringström**, *Strong cosmic censorship in T³-Gowdy spacetimes*, [Ann. of Math. 170 (2009) 1181](https://annals.math.princeton.edu/2009/170-3/p04) (Definitions 3, 4, Propositions 3, 4 read): quoted in 3.3. Spikes: Rendall–Weaver [gr-qc/0103102](https://arxiv.org/abs/gr-qc/0103102), Lim [0710.0628](https://arxiv.org/abs/0710.0628) (abstracts).
- **Same principle elsewhere.** Keller–Segel, [2609.06479](https://arxiv.org/abs/2609.06479) (abstract): *"When the blow-up center and scale are allowed to vary, the codimension of this manifold equals the number of intrinsic unstable radial modes."* There translations are not symmetries of the profile, so m = 0. Profiles that are constant in one direction: Merle–Raphaël–Szeftel, [1709.04939](https://arxiv.org/abs/1709.04939) (abstract). Codimension one for a semilinear wave equation: [2209.07905](https://arxiv.org/abs/2209.07905) (abstract).
- *Search:* two web searches and the texts above. Zenodo was not used. Not found: Theorem 1 for a quasilinear wave equation, or the criterion N > m for vacuum vertices. The search is short. **No claim of novelty.**

## 9. Files
`one_exit/checks.py`, `checks.log`: (3.2) on monomials; N against m for Kasner; (3.1); the model of 7.1. Run in that folder with `../.venv/bin/python checks.py`.
**Not read:** COMBINE, LOCAL_DENSITY, HIDDEN, FAMILY_SPHERES (quoted through other files). FAMILY and EXACT_CATALOGUE only in the parts on modes.
