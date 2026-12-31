# Referee report on BH_SCALAR_FLAT.md (2026-12-30)

One referee, one session. The reviewed file was not changed. "The report" = BH_SCALAR_FLAT.md. Agreement between two automated readers is weaker evidence than a reading by a human specialist.

**Sources opened (arXiv TeX).** All identifiers resolve to the described papers.
- H1 = Hintz 2606.28253, "Nonlinear stability of subextremal Kerr black holes", version 2 (Aug 2026). I read Sections 4, 5, 11.1, 11.4, 12, and 13, and the definitions and the statements in 11.5–11.7. I did not check Sections 6–10.
- H2 = Hintz 2606.28008, "(Non-)linear waves on asymptotically flat spacetimes. II", version 1. I read the hypotheses, the main theorem, Section 12.1, and Section 13. I did not check Sections 3–10.
- Hintz 2606.27658 (constraint damping): only the abstract. KU = Kehle–Unger 2211.15742, and 2304.08455: statements.
- "Label" means a TeX label.

**Reruns.** `bh_scalar_flat/check.py` passes in 1 second, and the output equals `check.log`. My own checks are in `review_bh_scalar_flat/ref_check.py` and `ref_check.log`; all pass.

## 0. Verdicts

| item | verdict |
|---|---|
| 1a. The gap in H1 | **The gap is real** in version 2. The report did not misread H1 |
| 1b. The repair, Lemma 1.3 | **CORRECT WITH REPAIR.** Part (b) was only a count. Section 1.4 below gives the missing argument |
| 2. Coupled operator, model operators, mode stability | **CORRECT** |
| 3. Theorem 5.2, step 1 | **CORRECT WITH REPAIR.** First failing line: "f+G_{p′} ∈ 𝓕^∞". The support condition fails, because H1's operator assumes that the early solution is vacuum |
| 4. Exterior energy estimate and boosts | **CORRECT**, with two small additions |
| 5. Lemma 4.2; completeness of null infinity | **CORRECT** |
| 6. Theorem B | **CORRECT WITH REPAIR**, given Theorem A. Two points: the late surface, and the hidden condition that the total linear momentum is zero |
| 6′. Members without symmetry | **GAP**, small. The outline gives only "no continuous symmetry". A short argument closes most of it (6.5) |
| 7. Constraint propagation | **CORRECT** |

I found no error that refutes Theorem A or Theorem B. Both remain implications from two unrefereed preprints, and one of these preprints needs a correction.

---

# 1. The gap in H1

## 1.1 What H1 defines
From Definition `DefD2EinsteinAug` (Section 11.4) to the final map `EqEfPMap` (Section 12), H1 uses
P = Ric(g⁰+h_tot+h) − δ\*_{g⁰,E^C}( Υ(g⁰+h, g⁰) − ϑ_tot ).
The metric in the Ricci tensor is g = g⁰+h_tot+h. The metric in the gauge 1-form is g′ = g−h_tot. H1 states this difference itself, in Remark `RmkD2Gauge` and in the gauge condition `EqStFurtherGauge` after the main theorem. So formula (1.4) of the report is correct.

## 1.2 The symbol, derived again
D_gRic = ½□_g − δ_g\*δ_gG_g + (order 0), and D₁Υ at g′ is −δ_{g′}G_{g′} + (order 0). The symbols of δ_g\* and δ_{g⁰}\* are equal. So the principal symbol is
u ↦ ½g^{−1}(ξ,ξ)u + ξ⊗_s( v_{g′}(u) − v_g(u) ).
- It is scalar for all u only if v_g = v_{g′}. This fails where h_tot ≠ 0.
- On the 4-dimensional space {ξ⊗_sω} it is ½g′^{−1}(ξ,ξ). On the quotient it is ½g^{−1}(ξ,ξ).
- I built the full 10×10 matrix numerically from the formula for D_gRic, without the report's code. The eigenvalues are ½g′^{−1}(ξ,ξ) four times and ½g^{−1}(ξ,ξ) six times.

## 1.3 What H2 demands, and what H1 says
- H2, Definition `DefSDWAdm`, item 1: "The principal symbol of P is scalar, and equal to the dual metric function of an asymptotically Kerr metric". This is the full second-order symbol on all of the domain, not a statement on a normal operator at infinity. The main theorem `ThmF` assumes it.
- H1 after `DefD2EinsteinAug`: "The term h^{(−1)}(s) only affects the linearization of the Ricci curvature and thus contributes a term of class 𝒜^{…+2}Diff_b² … the operator L_{h,s,b} is thus admissible (i.e., Corollary [`CorDAdm`] holds verbatim)". The size of the coefficients is right. Item 1 of the definition is not checked, and it is false.
- H1 repeats the claim for h_tot after `DefD4EinsteinAug` and in Remark `RmkD6Aug5Comm`. So the gap is present up to the main theorem.
- Remark `RmkD2Alt` says that for the alternative definition "Theorem [`ThmDAdmReg`] would be immediately applicable as stated. While slightly cleaner in this sense, it would unnecessarily complicate the expression for P". So H1 presents as cosmetic a change that is necessary for the cited theorem.

**The defect is not only formal.** All terms of h_tot have the form −dχ_𝓚⊗_sω. For such a difference there are covectors ξ that are null for both metrics. There the symbol is not zero, and its square is zero (`ref_check.py` 2). So the operator is only weakly hyperbolic at these covectors. In general such operators lose derivatives, and lower-order terms matter. No theorem of H2 covers this.

**Severity.** The gap is on the compact set supp dχ_𝓚 at time-like infinity, and it is quadratic in small quantities. It does not touch the ideas of H1. It is a wrong sentence with a repair in the next remark.

## 1.4 The repair: the work that the report leaves open
Definition (1.5) is the alternative of `RmkD2Alt`, extended from h^{(−1)} to all of h_tot. The linearization in h is then exactly L_{g,g⁰} of H1 (`Eq1LinEinGauged`), so its symbol is ½g^{−1}·Id. The new P differs from the old P by δ\*_{g⁰,E^C}T, up to sign, with
T = Υ(g,g⁰) − Υ(g−h_tot,g⁰) − D₁Υ|_{(g_{b₀},g_{b₀})}(h_tot).

*Observation that replaces the count.* T is the sum of terms (coefficient of g−g_{b₀}, or of g⁰−g_{b₀})·(h_tot, one derivative in total) and higher products. So δ\*T has the same form, the same number of derivatives, the same support, and the same index sets as the terms (D_gRic−D_{g_{b₀}}Ric)(h_tot). **H1 already carries these Ricci terms through every step.** I went through the places where P is used.

| place in H1 | what is needed | with (1.5) |
|---|---|---|
| `PropDAdmLin`, `PropDAdmFw`, `CorDAdm`, `ThmDAdmReg` | L = L_{g,g⁰}, g−g⁰ of order (𝓔₊∪(1,1), 3+ε₊) at ι⁺ | hold as stated, with ι⁺-index set 𝓔₊∪(1,1); H1 allows this and its remark `RmkDAdmRegh` needs only ℓ₊ > 0 |
| `EqD2BoostRewrite`, `EqD4ParNoRewrite`, and the later identities at (0,b₀,0) | the parameter derivative at the base point | unchanged: D(Υ(h_tot)−κ) = 0 there |
| `PropD2Boost2`(ii), `LemmaD4ModCond`, the maps in the proof of `ThmD6` | continuity in (h,p) and the identity at the base point | unchanged |
| `LemmaD2LinPar`, `LemmaD4LinPar`, `LemmaD5LinPar`, `LemmaD6LinPar` | orders of D_pP | new terms have ι⁺-order ≥ 4 for the terms that start at t\*^{−1}, and one order better than the leading order in general; infinite order at 𝓘⁺ and 𝓚⁺ |
| absence of the t\*^{−3}log t\* term (`EqD2CorrRich`) | leading order at ι⁺ | not affected, since the linear part of Υ(h_tot) is cancelled by κ |
| `LemmaD6Aug5Linb`, order 4+ε_𝓚 in the b-direction | region near 𝓚⁺ | not affected: supp dχ_𝓚 does not meet 𝓚⁺ |
| `ThmEfP`, step 1 | t\*^{−3} coefficient | unchanged |
| `ThmEfP`, step 2, `LemmaEfPCfjOrder` | nonlinear terms come only from earlier terms, with order > 4+ε_𝓚 at 𝓚⁺ | holds: products, infinite order at 𝓚⁺ |
| `ThmEfS` | the same leading-order identities on Minkowski space | unchanged |
| proof of `ThmSt`, step 4 | gauge form η with η = 0 at the start | holds with η = Υ(g,g⁰)−ϑ_tot−κ; h_tot and κ vanish for 𝔱\* ≤ 10 |

One detail: products of two (1,1) terms give the exponent (2,2). It is not literally in 𝓔̃₊ of `EqD2LinPartildeE`. The Ricci term already has the same exponent. H1 allows "any other index set with min Re(𝓔̃₊∖{(1,0)}) > 1". So nothing changes.

**Verdict on 1b.** Corollary `CorD6Impr` (11.69) and Theorem `ThmSt` keep their statements for the repaired operator, if the rest of H1 is correct. I checked structure and orders. I did not check each estimate in the proof of `ThmD6`.

---

# 2. The coupled operator

I derived the points below before I compared.
- *Coupling.* D(−2dφ⊗dφ)(ψ) = −4dφ⊗_s dψ. (D_g□)(u)φ = u^{μν}∇_μ∂_νφ+(∇^μu_{μν}−½∂_ν tr u)∂^νφ (checked with exact rational arithmetic, `ref_check.py` 4). Both have order ≤ 1 in the unknown. So the symbol is ½g^{−1}·Id after the repair.
- *Null infinity.* With g^{01} = −2: the entries are A_{φ,00} = 2∂₁(rφ), B_{φ,00} = 2∂₁²(rφ), A_{11,φ} = −4∂₁(rφ). The order (00),(0a),trace,(01),(1a),trace-free,φ,(11) makes A lower triangular and B strictly lower triangular. All other coupling terms have one more factor x = ρ_𝓘^{1/2}. This is H2's items 2 and 3.
- *Time-like infinity and 𝓚⁺.* Relative to ρ₊²Diff², the coupling has orders β and κ. H2 needs ℓ₊ > δ and ℓ_𝓚 > 2. True since κ > 11/4.
- *Horizon and trapped set.* The conditions concern only the stationary model, which is a direct sum. □ is symmetric, so its skew-adjoint part is zero. The inner product is the sum of H1's and the standard one.
- *Lemma 2.4 (2-admissible direct sum): correct.* H1 `ThmAdm` has margin 1. The sum has margin 2, which is permitted by H2 Remark `RmkSSAlephAdmRelax`. For an order function that is admissible for weight −2 with margin 2, both radial conditions of the scalar block for weight 0 follow.
- *Indicial roots of the scalar block:* −l and l+1. The interval (0,1) is free. It contains (0,ε_ind).
- *The constant.* The state 1 is in the kernel only for weights in (−1,0). Only dφ enters, and φ → 0 at space-like infinity fixes the constant.

**Citations for scalar mode stability.** H2 uses, for real σ ≠ 0: Shlapentokh-Rothman, Ann. Henri Poincaré 16 (2015), and Andersson–Ma–Paganini–Whiting, J. Math. Phys. 58 (2017). For Im σ > 0: Whiting, J. Math. Phys. 30 (1989), or a continuity argument of Hintz. For σ = 0: a lemma of Hintz. An independent published proof of decay for all |a| < M is Dafermos–Rodnianski–Shlapentokh-Rothman, Ann. of Math. 183 (2016); the proof here does not use it. For gravity H1 uses Andersson–Häfner–Whiting (J. Eur. Math. Soc., online 2024) as a black box.

**Verdict: CORRECT.**

---

# 3. Theorem 5.2, step 1, and the threshold 7/4

## 3.1 The main idea is correct
The class (1.1) is literally the source class `EqD6Imprf` of Corollary 11.69. The corollary holds for *arbitrary* small f in this class and does not use the constraints. So a term 4dφ⊗_s dψ may be a source. The fixed point (5.3) is a linear equation on a finite-dimensional space with a small operator, because Corollary 11.69 gives |p′| ≤ C‖f‖_d. The coupled system is solved once as one operator, so no derivative is lost in a loop. This is a good argument. It avoids the repetition of six decay steps.

## 3.2 The orders
- At 𝓚⁺, H2 gives u only of order −3/2. So G has order κ+(κ−3/2). The demand > 4 gives κ > 11/4. Lemma 4.2 needs κ < β+1. So β > 7/4. At ι⁺ the demand is only β > 3/2. **7/4 is derived correctly.** It is a limit of the method and not of the problem.
- H2 supplies almost t\*^{−2}: Remark `RmkDpLinear`, "we obtain almost-t\*^{−2} pointwise decay". It needs sources of order > β+1 at 𝓘⁺. For E₀ with min Re > 7/4 the source exponents are 𝓔^C+1 with min Re 𝓔^C = min(2, min Re 𝓔₀). I checked this against `DefExP` and `EqExPhgEscri`. So each β < min(2, min Re 𝓔₀) is available.
- Lemma 4.1 follows the proof of `ThmDp` with other numbers. The gap condition is β′−β_𝓚 ∈ (0,1). The three applications in Proposition 4.3 satisfy all conditions.

## 3.3 First failing line, and the repair
**First failing line:** "u_{p′} is the forward solution of Lu_{p′} = (f+G_{p′})−D_pP(p′), f+G_{p′} ∈ 𝓕^∞."
- 𝓕 consists of tensors that vanish for 𝔱\* < 1 (the symbol •,− in H1). But G_{p′} contains 4dφ⊗_s d(χ₋∂_sφ_{−s}), and this is not zero near 𝔱\* = 1.
- The same defect is in 1.6, 6.1(2a), and "Ψ is the map of H1 without any change". In H1 the early solution h_{−s} satisfies the *vacuum* gauge-fixed equation on 1 ≤ 𝔱\* ≤ 2 (`EqD6AbsExt`, `EqEfPIniEin`). Lemma `LemmaEfPPsi` uses this to show that P(Ψ(U)) vanishes for 𝔱\* ≤ 7/4. Here P(Ψ(U)) = 2dφ⊗dφ ≠ 0 there. So Corollary 11.69 and Lemma 12.7 do not apply as stated.

*Repair.* Put P^♯ := P − 2d(χ₋φ_{−s})⊗d(χ₋φ_{−s}), a smooth small function of s with support in 𝔱\* ≤ 2.
1. P^♯(Ψ(U)) = 0 for 𝔱\* ≤ 7/4, since (h_{−s},φ_{−s}) solves the coupled equation. The new term is in the class of H1 at 𝓘⁺ by Lemma 1.4.
2. The linearization in h does not change. The s-derivative changes by a small term with support in 7/4 ≤ 𝔱\* ≤ 2 after combination with D_sP. H1 uses the vacuum equation for h_{−s} only for this support property. The parameter maps stay close to the identity. So Corollary 11.69 holds for P^♯.
3. The remaining source is 4dφ⊗_s dψ+4dφ̃⊗_s d(χ₋∂_sφ_{−s}). It vanishes for 𝔱\* < 1, because φ̃ and ψ do.
4. In the scalar equation the two terms with ∂_sφ_{−s} and D_pg(p′) vanish only in the sum, for 𝔱\* ≤ 7/4. Use the sum.

**Verdict: CORRECT WITH REPAIR.** The defect is one of bookkeeping. All orders at 𝓘⁺, ι⁺, and 𝓚⁺ stay as in the report.

---

# 4. The exterior region

- The current identity and the bulk coefficients are correct (rerun, and signs checked by hand). All bulk terms are positive for α₀ > 1 and η ∈ (0,1).
- The A-term: with 2𝓛 ≡ …+2r^{−1}A∂₁ and nonnegative diagonal, the sign is the good one. A scaled inner product makes the lower triangular part small. The cross term A∂₁w·b∂₀w is 4ν|A|ϖ|q∂₁w||r∂₀w|. It is absorbed after the choice of small ν. The order of the constants (ϑ, ν, then c₁ and ‖𝒞‖) is consistent.
- *Addition 1.* r·4∂₁r^{−1}∂₀w contains the extra term 2r^{−1}∂₀w. It is of size x²·(main terms), so it belongs to the error. The text should say so.
- *Addition 2.* The bundle of 1-forms on the sphere is not trivial. "Fiber ℝ^N" must be replaced by the bundle of H1 with a fixed connection. Nothing else changes.
- The scalar stress has exponents (2,0)∪(𝓔^C+1) in the (11) component and 𝓔^C+1 in the others. This is `DefExFwSrc`.
- *Boosts.* This item was missing in the earlier list of checks. The report treats it: g and φ are pulled back together, near the initial surface H1 uses the pure wave map gauge, and smooth dependence on s follows by differentiation, as in `ThmExBoStab`. The background φ_s\*g_{b₀} is allowed by H1 Remark `RmkEx0BgMetric`.
- *Growing gauge terms.* The earlier review asked for them. They do not act on φ here. H1 encodes them in h_tot, h_rem, and D_pg(p′). These have order ≥ 1− at ι⁺ and ≥ 0 at 𝓚⁺, and (D_g□)(D_pg(p′))φ is in the source space Z.

**Verdict: CORRECT.** The metric part is H1's own citation; the scalar component adds no difficulty.

---

# 5. Lemma 4.2 and null infinity

**Lemma 4.2: CORRECT.**
- □̂(0) on functions of size r^{−s}, s ∈ (−1,0): between the weight s and the root-free interval (0,1) lies only the indicial root 0, with l = 0. The kernel is {1}. The cokernel is zero, because the dual weight 1−s ∈ (1,2) is stronger than the weights in (0,1), where the kernel is zero.
- F has order (β+2,κ), since β_𝓚+1 > κ. R commutes with t\*∂_{t\*}. v−RF is in the kernel for each t\*, so it is c(t\*). On r ~ t\*/10 both terms have size t\*^{−β}. So c has order β.

**Completeness: CORRECT.** In the region r ≥ t\*/2 the Christoffel symbols are bounded by C r^{−2}+C r^{−1}(1+t\*)^{−1}. H1's index set at 𝓘⁺ has no logarithm at order 1, so no factor is lost. An ingoing null geodesic from r = r₁ then changes its velocity by at most C r₁^{−1}(1+log r₁) for affine length r₁/8. This is the definition of Christodoulou (ingoing null geodesics with a fixed normalization, whose affine length tends to infinity). *Add to the text:* this statement is not in H1. It needs the bound for all t\* ≤ r₁/3, and so the global theorem.

---

# 6. Theorem B

## 6.1 The base datum: CORRECT
Lemma 3.1 of WCC_NEAR.md gives a slightly trapped final sphere, and exact Schwarzschild space for u ≤ u_\*, u_\* > u_H. For r ≥ R₁ the datum is the static slice with φ = 0. So it lies in the class (6.1) up to its finite regularity. KU's Theorem 2A is stated for the horizon sphere. The slightly trapped version is a small extension, which was reviewed before.

## 6.2 The late surface: repair
**First failing line:** step 1, "equals Σ₀ for r ≥ R₂", together with step 4, "Apply Theorem A to the data on Σ′". Theorem A is stated on the surface {t_IVP = 0}. Σ′ is not such a surface, and H1's Remark `RmkStDataCauchy` discusses the change of surface only through a local solution.

*Repair.* Use Σ_T = {t_IVP = T, r ≥ 𝔪₀} with T large. In the development of x₀, v = T+(a function of r that is bounded below), so v ≥ v₁. The Kruskal coordinate U of the spheres 𝔪₀ ≤ r ≤ 2𝔪₀ tends to zero as T → ∞, so u ≤ u_\*. So Σ_T lies in the exact Schwarzschild region, down to r = 𝔪₀. Translation in time maps it to {t_IVP = 0}. For the perturbed datum:
1. Near space-like infinity use H1's Section `SssExIBL`: the solution exists for |t| < δr with the same exponents. Σ_T lies there for large r, since T is fixed.
2. The rest is compact. Use Cauchy stability.
With this choice the artificial extension of data to r = 𝔪₀ in 6.3.1 is not needed.

## 6.3 The hidden condition: zero total linear momentum
- (6.1) demands k−k_{b₁} = O(r^{−1−z}), z > 7/4. A datum with ADM momentum P ≠ 0 has k ~ P r^{−2}. So **each element of 𝒳 has zero linear momentum**. The report does not say this. H1 has the same restriction, since it demands z > 1.
- A small, compactly supported change of φ₀ and φ₁ without symmetry has in general P ≠ 0. After the constraints are solved, the datum is not in 𝒳. So "arbitrary perturbations of the metric and of the scalar field" (6.2.2) is too strong. In the usual space of asymptotically flat data, 𝒳 lies in a set of codimension three, and it has empty interior.
- *Probable repair (not written):* for small P the development contains another surface, asymptotic to a boosted plane, on which P = 0. The boost theorem gives this surface near infinity. One must check that the expansion class is preserved and that the constants are uniform. Then 𝒳 can be enlarged by the boosts.

## 6.4 Topology and openness
- 𝓔₀, ε₀, and d must be fixed before 𝒳 is defined. To contain perturbations with multipole tails, 𝓔₀ must contain (2,k) and (3,k) for some k. The choice 𝓔₀ = ∅ is permitted but small, because r^{−3} quadrupole terms are then excluded.
- With this, 𝒳 is a well-defined set with a finite-order norm, and "open in 𝒳" has a clear meaning. The set is infinite-dimensional. It contains changes of both fields in the interior and in the exterior.
- It is not open in the space with O(r^{−1−δ}) or O(r^{−3/2−δ}) errors and no expansion. The report says this.
- Order of choices: Theorem A at mass 𝔪₀ gives d; then choose k₀ ≥ d+2; then x₀, T, and ε. No circle.

## 6.5 Nonempty, and members without symmetry
- *Nonempty: CORRECT.* The defect of the Λ > 0 text is not present. Step 6 smooths the free functions and solves the ordinary differential equations from the center. On Σ₀ one has r′ > 0. Outside a compact set the result is exactly static Schwarzschild. (k_s loses one derivative; take k₀ one larger.)
- *Members without symmetry: outline only.* Invariance under the octahedral rotation group removes linear and angular momentum. The multipole count is right: the correction of k starts at r^{−3}, and v = c/r is a change of the mass. But these data have a discrete symmetry. Line 0.2 of the table says "without any symmetry". The text gives only "without continuous symmetry".
- *A way to remove all symmetry.* In the space 𝓜 of WCC_NEAR.md, Lemma 1.2, the derivative of P at the smooth spherical datum is onto ℝ³. Otherwise there is a solution of the adjoint constraint system that tends to a translation at infinity. A Schwarzschild exterior with positive mass has none: its solutions are the static lapse and the rotations. So {P = 0} is near x₀ a submanifold of codimension three. A discrete or continuous symmetry is a further closed condition, and it can be destroyed inside {P = 0}. What must still be written: the expansion at infinity of the elliptic solutions, and smallness in the norm (6.1).

## 6.6 Black hole, incompleteness, no trapped surface at the start: CORRECT
- The theorem does claim that Σ₀ contains no trapped surface. The proof is: Σ₀ ⊂ J⁻(𝓘⁺) for x₀, this persists on the compact part, and a trapped surface does not meet J⁻(𝓘⁺) when null infinity is complete.
- Trapped spheres persist, Ric(L,L) = 2(Lφ)² ≥ 0, and Σ₀ is noncompact. So Penrose's theorem applies.
- As for Λ > 0, the base datum is close to the formation of the horizon: Σ₀ contains a sphere with r slightly larger than 2M. It is a black hole that forms in the evolution, but late in the process.

**Verdict: CORRECT WITH REPAIR, given Theorem A.** The proof uses no rate comparison at infinity. So the decay mismatch found in REVIEW_WCC_NEAR.md 4.3 does not occur.

---

# 7. Constraint propagation: CORRECT

δ_gG_g(2dφ⊗dφ) = −2(∇²φ)dφ−2∇^νφ∇_νdφ+2∇^νφ∇_νdφ = 2(□_gφ)dφ. The scalar equation is solved exactly. So δ_gG_gδ\*_{g⁰,E^C}η = 0, also with the new gauge form η = Υ(g,g⁰)−ϑ_tot−κ. κ vanishes near the initial surface. On the initial surface the constraints with matter give (G_gδ\*η)(ν,·) = 0. The rest is H1, step 4. The gauge data of H1 depend only on (γ,k).

---

# 8. The strongest statement that I would sign

**Theorem A′ (implication).** Assume that the statements of H1 and H2 listed below hold, with H1's operator replaced by (1.5). Let b₀ be subextremal Kerr parameters, 𝓔₀ an index set with min Re 𝓔₀ > 7/4 and j𝓔₀ ⊂ 𝓔₀, and β < min(2, min Re 𝓔₀). Einstein–massless scalar data, without symmetry, that satisfy the constraints and are small perturbations of Kerr data in the norm (6.1), have a solution on the exterior region for all time. The metric converges to a nearby Kerr metric, φ = O(t^{−β}) for bounded r, and future null infinity is complete.

**Theorem B′ (implication).** Assume Theorem A′ near Schwarzschild, and the Kehle–Unger gluing in the form of WCC_NEAR.md, Lemma 3.1. Fix 𝓔₀ ⊃ {(2,k),(3,k)} as in 6.4. In the space of smooth, one-ended Einstein–scalar data on ℝ³ that satisfy the constraints, have zero total linear momentum, and equal Kerr data plus a finite expansion with exponents in 𝓔₀ and an O(r^{−3−ε₀}) remainder, there is a nonempty open set with these properties: the data contain no trapped surface, φ is not zero, a black hole with closed trapped surfaces forms, future null infinity is complete, and the exterior converges to a slowly rotating Kerr metric with φ → 0. The set is defined without a symmetry assumption. That it contains data with no symmetry at all is an outline.

**Exact inputs.**
1. H1 (unrefereed): `ThmExPhg`, `ThmExBoStab`, `PropExID`, `ThmAdm`, `CorD6Impr`, `ThmEfP`, `ThmEfS`, for the operator (1.5) and with the change in 3.3. H1 rests on
 1.1 Hintz 2606.27658, constraint damping (unrefereed, not checked by me);
 1.2 Andersson–Häfner–Whiting, mode stability of linearized gravity.
2. H2 (unrefereed): `ThmF` with `RmkSSAlephAdmRelax`, `ThmA1Adm`, `ThmSp0`, `PropSptfAdm`, and Section 13. With the scalar mode stability papers of Section 2 above.
3. For B′: KU 2211.15742, the gluing method and the space-time construction.
4. Standard: the Nash–Moser theorem of Saint-Raymond, Cauchy stability, and the focusing argument.

# 9. Remaining gaps, in order of weight
1. **H1 and H2 are unrefereed**, together several hundred pages, and H1 has one false sentence that its main theorem uses. The repair is convincing in structure. The author of H1 or a specialist should confirm it.
2. Theorem 5.2 and the definition of the nonlinear map: H1's vacuum condition on the early solution fails (3.3). A repair is given here. It must be written into the text.
3. Theorem B: zero linear momentum is a hidden hypothesis (6.3). It can probably be removed with boosted surfaces. Not written.
4. Theorem B: data without any symmetry (6.5). The outline must be completed.
5. Theorem B: the late surface (6.2). Closed by the repair.
6. Exponents 1 < Re z ≤ 7/4, neighborhoods of general spherical collapse data, and data without expansion: open, as the report says.
7. Small additions in 3.1 and in the statement of the data space (Sections 4 and 6.4).

# 10. What kind of result Theorem B is, and is not

**It is:** the conclusion of weak cosmic censorship for an open set of collapse data in a natural but restricted space, with matter, with no symmetry assumed, and with Λ = 0, where null infinity exists. Matter and metric are perturbed together. Compared with Theorem 3 of WCC_NEAR.md, the set has no infinite codimension inside its space. It is conditional on H1 and H2.

**It is not:**
- a proof of weak cosmic censorship. That conjecture concerns *generic* data from all asymptotically flat data, including large data near the threshold of black hole formation. Theorem B concerns a small neighborhood of special data.
- a result on the mechanism that prevents naked singularities. No singularity is excluded by a new argument. The base solution is exactly Schwarzschild after a finite time, and the rest is stability.
- a result open in the usual space of asymptotically flat data.
- a result on the interior of the black hole.
- an unconditional theorem.
I made no new search for prior work, so I make no statement on novelty.

**Comparison with the Λ > 0 statement (REVIEW_BH_SCALAR.md, Theorem B).**

| | Λ > 0 | Λ = 0 (this report) |
|---|---|---|
| support | **better.** The input is Hintz–Vasy, with a published treatment of the coupled Einstein–Maxwell case by the same method, and a published remark on the scalar field | weaker. Three recent preprints, one with a gap; a new argument for the coupling |
| content | weaker. No null infinity; the statement is about observers between two horizons | **stronger.** Completeness of future null infinity, all of the exterior. Theorem A covers all subextremal Kerr metrics |
| data space | better: open among constrained data on a compact ball, no condition at infinity | restricted: finite expansion and zero momentum |
| decay of φ | exponential | a power, barely enough for the method |

So the Λ > 0 theorem is the better supported one. The Λ = 0 theorem is the stronger one, and the only one of the two that speaks about weak cosmic censorship in its usual form.

**Order of confidence (most to least).** The gap in H1 is real. Next: the repair (1.5) is sufficient. Next: Theorem B′ given A′. Next: Theorem A′ as an implication. Last: all inputs are correct.

**Plain meaning.** If Hintz's two long preprints are right after one correction, then some collapsing clouds of matter form a black hole and show no singularity to distant observers, and this stays true under all small disturbances of a certain natural kind. It is a real case of cosmic censorship. It is not the general conjecture.
