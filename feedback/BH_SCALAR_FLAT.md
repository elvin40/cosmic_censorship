# Stability of a black hole exterior for the Einstein–massless scalar field system, Λ = 0, no symmetry (2026-12-30)

One author, one session, no second reader. Symbolic checks: `bh_scalar_flat/check.py`, `check.log` (2 seconds, all pass; item 7 checks Lemma 1.2), and `bh_scalar/check.py`.

**Marks.** PROVED: the argument is written here, given the cited statements that are named. PROOF OUTLINED: the structure is written, details are missing. CONDITIONAL: needs a named unproved statement.

**Sources.** H1 = Hintz 2606.28253 (nonlinear stability of subextremal Kerr), H2 = Hintz 2606.28008 (linear waves). Both identifiers resolve to what BH_SCALAR.md describes. I read the TeX of both. H1 also uses Hintz 2606.27658 (constraint damping), which I did not read. "KU" = Kehle–Unger 2211.15742. Numbers such as "H1 11.69" come from the `.aux` files in the arXiv sources. They can differ by a few units from the PDF, so I also give TeX labels. H1 and H2 are unrefereed preprints.

## 0. Results

| no. | statement | status |
|---|---|---|
| 0.1 | **Theorem A.** Kerr (all subextremal parameters) is stable as a solution of Ric(g) = 2dφ⊗dφ, □_gφ = 0, without symmetry, Λ = 0, for data with a finite expansion with exponents Re z > 7/4 plus an O(r^{−3−ε₀}) remainder. φ → 0, g → Kerr, null infinity is complete | **PROVED as an implication** from the statements of H1 (for the repaired operator, 0.4) and H2 |
| 0.2 | **Theorem B.** There is a nonempty open set of regular one-ended data (open in the data space of Theorem A), without a symmetry assumption, with matter and metric both perturbed, that form a black hole and have complete future null infinity | **PROVED, given Theorem A, KU, and the gluing Lemma 3.1 of WCC_NEAR.md.** That the set also contains data without any symmetry: PROOF OUTLINED |
| 0.3 | A neighborhood of *every* spherical collapse datum | **Not obtained.** First failing line: 6.4 |
| 0.4 | **A gap in H1 (arXiv version read today), with a repair that H1 itself suggests.** The linearized operator used from H1 Section 11.4 on does not have a scalar principal symbol, so H2 does not apply to it as written | gap PROVED (Lemma 1.2), repair: Lemma 1.3, part (b) OUTLINED |

- 0.5 **The main idea: the scalar field does not have to enter the hard part of H1 at all.** The coupled equation is solved once with the general theory of H2 (this gives regularity without loss in the coupling). Then the term 4dφ⊗_s dψ is already so small that it belongs to the space of source terms in H1, Corollary 11.69. From there H1 is used as a closed statement. So the six decay steps of H1 (BH_SCALAR.md, check 5) and the parametrization of approximate solutions (check 6) do **not** have to be repeated.
- 0.6 **Price.** The scalar field must decay faster than r^{−7/4} toward spatial infinity, and the exponents of the metric data must also be > 7/4. In H1 it is enough that they are > 1. Data that are smooth in 1/r with first term r^{−2}, and data that are exactly Kerr outside a compact set, are included.
- 0.7 **Plain meaning.** If Hintz's vacuum theorem is correct, then a black hole with a small scalar field around it settles down, with no symmetry assumed. It also follows that there is an open set of collapsing matter configurations for which weak cosmic censorship holds.

---

# 1. The coupled system

## 1.1 Notation
Signature (−,+,+,+), □_g = −∇^μ∇_μ, G_g h = h−½g tr_g h, (δ_g h)_μ = −∇^νh_{μν}, δ_g\* = symmetric gradient. M is the compactification of H1 with boundary hypersurfaces I⁰ (space-like infinity), 𝓘⁺, ι⁺ (punctured future time-like infinity), 𝓚⁺ (late times, r bounded), with defining functions ρ₀, ρ_𝓘, ρ₊, ρ_𝓚. Near 𝓚⁺: ρ₊ = 1/r, ρ_𝓚 = r/t\*. Near 𝓘⁺, t\* ≥ 1: ρ_𝓘 = t\*/r, ρ₊ = 1/t\*.

H_b^k(a,b,c) is the weighted Sobolev space on Ω\* = {𝔱\* ≥ 1} with orders a at 𝓘⁺, b at ι⁺, c at 𝓚⁺, regularity k under t\*∂_{t\*} and r∂_x, unweighted b-density, support in 𝔱\* ≥ 1. An order (𝓔,a) means a finite expansion with index set 𝓔 and a remainder of order a. "c−" means "every c′ < c".

From H1: x⁰ ≈ t+r, x¹ = t−r; components h₀₀, h₀ₐ, … in the frame dx⁰, dx¹, r·(sphere). 0 < ε_𝓚 < ε₊ < ε_𝓘 are small. 𝓔^C, 𝓔₊ are the index sets of H1, Definitions 5.3 and 11.3; ⟨𝓔^C⟩ is the collection of index sets of the components at 𝓘⁺; ⟨𝓔^C+1⟩′ is that of source terms (H1, Definition 5.13): exponents 𝓔^C+1 for all components, except 1+(𝓔^C∪(1,0)∪…) for the (11) component. The source space of H1 is
- (1.1) 𝓕^k := H_b^k( (⟨𝓔^C+1⟩′,4+ε_𝓘), 5+ε₊, 4+ε_𝓚 ).

## 1.2 Equations
- (1.2) Ric(g)−2dφ⊗dφ−δ\*_{g⁰,E^C}(gauge 1-form) = 0,
- (1.3) ½□_gφ = 0.

**Lemma 1.1 (constraint propagation) [PROVED].** *Let η be the gauge 1-form. If (1.2), (1.3) hold, then δ_gG_gδ\*_{g⁰,E^C}η = 0. If the data satisfy the Einstein–scalar constraints and η = 0 on the initial surface, then η = 0 and Ric(g) = 2dφ⊗dφ.*
*Proof.* δ_gG_g(2dφ⊗dφ) = 2(□_gφ)dφ = 0 (`bh_scalar/check.py` 2; both sides are even or odd in the same way under g → −g) and δ_gG_gRic(g) = 0. The constraints are [G_g(Ric−2dφ⊗dφ)](ν,·) = 0. So (G_gδ\*_{g⁰,E^C}η)(ν,·) = 0 initially. With η = 0 there, this gives a vanishing normal derivative of η, as in H1, Step 4 of the proof of Theorem 13.1. The equation for η is a linear homogeneous wave equation. ∎

The initial gauge data of H1, Proposition 5.25, contain only (γ,k). They do not change.

## 1.3 The operator of H1, a gap, and its repair
H1 (Definitions 11.28, 11.59, and 11.66, equation (12.15)) uses
- (1.4) P(h,p,q) = Ric(g)−δ\*_{g⁰,E^C}( Υ(g−h_tot(p),g⁰)−ϑ_tot(p) ), g = g⁰+h_tot(p)+h_rem(q)+h.

p is a finite-dimensional parameter (final black hole b, boost s, gauge modifications), q contains decaying functions of t\*. h_tot(p) is supported in the transition region supp dχ_𝓚 and has size t\*^{−1}log t\*.

**The gap.** H1 says after Definition 11.28: "the operator L_{h,s,b} is thus admissible (i.e., Corollary 11.11 holds verbatim)". Admissibility in H2 (Definition 5.18, item 1) demands: "The principal symbol of P is scalar".

**Lemma 1.2 [PROVED].** *Let g′ = g−h_tot(p). The principal symbol of the linearization of (1.4) in h, at a covector ξ, is u ↦ ½g^{−1}(ξ,ξ)u−ξ⊗_s v_g(u)+ξ⊗_s v_{g′}(u), v_g(u) = ι_{ξ^♯g}G_gu. On u = ξ⊗_sω it is ½g′^{−1}(ξ,ξ)u. So it is not scalar where h_tot(p) ≠ 0.*
*Proof.* D_gRic = ½□_g−δ_g\*δ_gG_g+(order 0), and D₁Υ|_{g′} = −δ_{g′}G_{g′}+(order 0). The symbols of δ_g\* and δ_{g⁰}\* are equal. And v_g(ξ⊗_sω) = ½(g^{−1}(ξ,ξ)ω+g^{−1}(ξ,ω)ξ)−½g^{−1}(ξ,ω)ξ = ½g^{−1}(ξ,ξ)ω. ∎

So two light cones appear, and the microlocal theory of H2 is not available as stated.

**Repair.** H1, Remark 11.29 (`RmkD2Alt`), gives it, as an aesthetic alternative: put the full metric in the gauge term and subtract a counterterm. Define
- (1.5) P(h,p,q) := Ric(g)−δ\*_{g⁰,E^C}( Υ(g,g⁰)−ϑ_tot(p)−κ(p) ), κ(p) := D₁Υ|_{(g_{b₀},g_{b₀})}(h_tot(p)).

**Lemma 1.3.** *(a) [PROVED] With (1.5), the linearization in h is exactly the operator L_{g,g⁰} of H1 (4.10), with g the full space-time metric, so its principal symbol is ½g^{−1}. (b) [PROOF OUTLINED: count of index sets, not a new reading of each line of H1] H1, Theorems 11.62, 12.3, 12.8, and Corollary 11.69 keep their statements.*
*Proof.* (a) is the definition of L_{g,g⁰}. (b) Compare (1.5) with (1.4). The difference is δ\*_{g⁰,E^C} applied to
Υ(g,g⁰)−Υ(g−h_tot,g⁰)−κ(p) = ∫₀¹( D₁Υ|_{g−(1−s)h_tot}−D₁Υ|_{(g_{b₀},g_{b₀})} )(h_tot)ds.
1. It vanishes to second order at (h,p,q) = 0 and is supported in supp dχ_𝓚, away from 𝓘⁺ and 𝓚⁺. So all identities of H1 that are evaluated at (h,p,q) = 0 are unchanged (these are the inputs of all "close to the identity" arguments).
2. Size at ι⁺. The coefficients of D₁Υ|_{g₁}−D₁Υ|_{g₂} are those of g₁−g₂ (index set 𝓔₊∪(1,1)∪(1+𝓔_ind)) times one derivative. With h_tot ∈ (1,1)∪(1+𝓔_ind), the difference in P has the index set 2+(𝓔₊∪(1,1)∪(1+𝓔_ind))+((1,1)∪(1+𝓔_ind)), all exponents have Re ≥ 4. Terms of this kind are already in the index sets 𝓔̃₊+2 of H1 (`EqD2LinPartildeE`) after 𝓔₊ is enlarged under the closure condition (`EqD2EplusCond`), which H1 imposes. In particular the t\*^{−3} coefficients of P and of D_pP do not change, and in the iterative construction of H1, Theorem 12.3, the new terms enter as nonlinear interactions at later steps, on supp dχ_𝓚, with trivial order at 𝓚⁺.
3. The proofs of H1 use P only through (a) admissibility of L, (b) the structure of L−L_b (H1, Proposition 11.6), which holds for L_{g,g⁰} with g−g⁰ in the larger class, (c) the sizes of D_pP, and (d) the identities at the base point. ∎

From here on P is (1.5). The final gauge condition is Υ(g,g⁰) = ϑ_tot(p)+κ(p). Lemma 1.1 applies to it.

## 1.4 The nonlinear map and its linearization
Unknowns: U in the data space 𝔇 of H1 (Definition 12.1), and a scalar perturbation φ̃. Ψ(U) = (h,p,q) is the map of H1, Theorem 12.3 and Lemma 12.7, *without any change*. g = g(U) is the metric in (1.5). In 𝔱\* ≤ 2 let (h_{−s},φ_{−s}) be the exterior solution of Section 3, a smooth family in the boost parameter s. Put φ = χ₋(𝔱\*)φ_{−s}+φ̃ and
- (1.6) 𝒫(U,φ̃) = ( P(Ψ(U))−2dφ⊗dφ, ½□_{g(U)}φ ).

In the direction (U′,ψ), with g′ = D_Ug(U′) and φ′ = ψ+χ₋∂_sφ_{−s}(s′):
- (1.7) first component: D_{Ψ(U)}P(D_UΨ(U′))−4dφ⊗_s dφ′,
- (1.8) second component: ½□_gφ′+½(D_g□)(g′)φ, (D_g□)(u)φ = u^{μν}∇_μ∂_νφ+(∇^μu_{μν}−½∂_ν tr_g u)∂^νφ.

On the bundle E = S²T\*⊕ℝ the wave operator of the coupled system, at (g,φ), is
- (1.9) 𝓛(u,ψ) = ( L_{g,g⁰}u−4dφ⊗_s dψ, ½□_gψ+½(D_g□)(u)φ ).

At φ = 0 it is block diagonal. Its principal symbol is ½g^{−1}·Id, because the off-diagonal terms have order ≤ 1. (This needs the repair 1.3.)

**The constant.** Only dφ occurs in the equations. The data are normalized so that φ → 0 at space-like infinity. Then no constant remains at late time, because □_g has no zero energy state in the decaying class (Lemma 2.1). No parameter c is needed.

## 1.5 Weights for the scalar field
Let 𝓔₀ be the index set of the data and z\* = min(2, min Re 𝓔₀). Assume
- (1.10) min Re 𝓔₀ > 7/4.

The smallest 𝓔^C that the exterior construction needs satisfies min Re 𝓔^C = min(2,min Re 𝓔₀) = z\*: the conditions in H1, Definition 5.3 and `EqExPhgEscri` add only (2,0), 𝓔₀, multiples j𝓔^tot with j ≥ 2 (Re ≥ 2), and 𝓔^C+(𝓔^tot−1). (𝓔^tot ⊃ (1,0) is the union of the exponents of all components.)

Fix, in this order,
- (1.11) 7/4 < β < β_𝓘 < z\*, and κ with 11/4 < κ < β+1, β+½ < κ,

and then ε_𝓚, ε₊ so small that 2β+2 > 5+ε₊ and 2κ−3/2 > 4+ε_𝓚. This is possible: κ can be taken as close to β+1 as wanted, and β+1 > 11/4 (`check.py` 6).

Let 𝓔^φ = 𝓔^C∪(1,0). **Space for φ̃:** Y^k = all
- (1.12) φ̃ = χ_𝓚c(t\*)+w, c ∈ H_b^k([1,∞]) of order β, w ∈ H_b^k( (𝓔^φ,3+ε_𝓘), β, κ ).

**Source space for (1.8):** Z^k = H_b^k( (𝓔^C+1,4+ε_𝓘), β+2, κ ).

For φ of the form (1.12): each derivative of φ has order β+1 at ι⁺ and **order κ at 𝓚⁺** (c′ has order β+1 > κ; ∂_xw has order κ). Second derivatives and Γ·∂φ have orders β+2 and κ.

**Lemma 1.4 (sizes of the coupling terms) [PROVED].** *Let φ, φ₁ ∈ Y^∞ and g as above.*
1. *dφ⊗_s dφ₁ ∈ 𝓕^∞.*
2. *□_gφ ∈ Z^∞.*
3. *If u has orders (⟨𝓔^C⟩,3+ε_𝓘), a₊, a_𝓚, then (D_g□)(u)φ has orders (𝓔^C+1,4+ε_𝓘), a₊+β+2, a_𝓚+κ.*
4. *If φ₁ is only known to have orders (𝓔^φ,3+ε_𝓘), m₊, m_𝓚, then dφ⊗_s dφ₁ has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), β+m₊+2, κ+m_𝓚.*

*Proof.* Orders of products add (one factor in L^∞ by Sobolev embedding, H2, Lemma 3.27 for tame bounds).
*At ι⁺ and 𝓚⁺:* 1: 2β+2 > 5+ε₊ and 2κ > 4+ε_𝓚. 3 and 4: count as stated before the lemma. 2: near 𝓚⁺, □_gw has order κ. □_g(χ_𝓚c) consists of r^{−1}c′ and c″ with bounded coefficients, of order β+1 > κ at 𝓚⁺ and β+2 at ι⁺, and commutators with χ_𝓚, of order β+2 at ι⁺.
*At 𝓘⁺:* ∂₀ and r^{−1}∂_a gain one power of ρ_𝓘, ∂₁ gains none (H1, (3.33)). So (dφ⊗dφ₁)₁₁ = ∂₁φ∂₁φ₁ has exponents in 2𝓔^φ ⊂ (2,0)∪(𝓔^C+1), which is allowed for the (11) component. Every other component has one more power at least: exponents in 2𝓔^φ+1 ⊂ 𝓔^C+1, because (2,0) ⊂ 𝓔^C and 𝓔^C+(𝓔^tot−1) ⊂ 𝓔^C. The remainder has order min(1+3+ε_𝓘) = 4+ε_𝓘. For 2: the leading part of ½□_g at 𝓘⁺ is −ρ_𝓘ρ₊²(ρ_𝓘∂_{ρ_𝓘}−1)(ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊}) (H1, Corollary 5.10). It annihilates the ρ_𝓘¹ term. The error has coefficients with exponents in (2,0)∪𝓔^C, so it maps 𝓔^φ into 𝓔^C+1. For 3: by `bh_scalar/check.py` 3 the only term without an additional power is 4(∂₁φ∂₁u₀₀+∂₁²φ u₀₀)·(−1), and u₀₀ has exponents in 𝓔^C. All other terms have exponents in 𝓔^tot+𝓔^φ+1 ⊂ 𝓔^C+1. ∎

**Structure at 𝓘⁺.** In the splitting (00),(0a),trace,(01),(1a),trace-free,φ,(11) the matrices A_h, B_h of H1, Proposition 5.11, get the new entries
- (1.13) A_{φ,00} = 2∂₁(rφ), B_{φ,00} = 2∂₁²(rφ), A_{11,φ} = −4∂₁(rφ), diagonal entry A_{φφ} = 0.

They are strictly lower triangular. This is Lemma 5.1 of BH_SCALAR.md, with the normalization now fixed: ½□_g = 2∂₁r^{−1}∂₀r+… has the same normalization as L_{g,g⁰}, and ½·(−1)·(−4) = 2. The entries A_{φ,00}, B_{φ,00} are equal in form to the trace-free entries of H1.

---

# 2. Model operators of the scalar block

**Lemma 2.1 [PROVED, given the cited statements].** *Let g_b be a subextremal Kerr metric.*
1. ***Null infinity.*** *The model operator of ½□ is −ρ_𝓘ρ₊²(ρ_𝓘∂_{ρ_𝓘}−1)(ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊}). The only indicial root of the radiation factor is 1.*
2. ***Zero energy operator*** *□̂(0). Its indicial roots at r = ∞ are −l and l+1, l ∈ ℕ₀, with solutions r^lY_l and r^{−l−1}Y_l. The interval (0,1) contains no root. On functions of size r^{−s}, s ∈ (0,1), smooth across the horizon, the kernel is zero and □̂(0) is invertible.*
3. *For s ∈ (−1,0), □̂(0): {u : size r^{−s}} → {f : size r^{−s−2}} is surjective, and its kernel is spanned by the constant 1. There is a bounded right inverse R, H̄_b^{∞,s+2} → H̄_b^{∞,s}, with a fixed finite loss of derivatives, normalized by zero mean over a fixed sphere.*
4. ***Transition from zero to nonzero frequency.*** *□ is tf-admissible for each weight in (0,1) (H2, Proposition 9.40).*
5. ***Time-like infinity.*** *On functions t\*^{−λ}u(R,ω), R = r/t\*, the model operator is R²N(λ) = −(R∂_R)²−R∂_R+Δ_{S²}−2R(R∂_R+λ)(R∂_R+1). Its inverse on sources that vanish to infinite order at R = 0 and R = ∞ extends from Re λ ≪ 0 to an **entire** function of λ. So there is no pure resonance.*
6. ***Nonzero frequencies.*** *□̂(σ) is invertible for Im σ ≥ 0, σ ≠ 0 (H2, proof of Theorem 12.2, with references to Whiting, Shlapentokh-Rothman, and Andersson–Ma–Paganini–Whiting).*

*Proof.* 1: (1.13). 2: roots: □̂(0) = Δ_{ℝ³}+lower order. Kernel zero: H2, proof of Theorem 12.2 ("the triviality of ker □̂_g(0) … was checked in [Hintz, Lemma 3.19]"); index 0 by H2, Theorem 9.36 and its footnote. For Schwarzschild it is elementary: the mode equation is Legendre's equation in z = (r−m)/m (`check.py` 5), and for l = 0 the solutions are 1 and log(1−2m/r). 3: *Kernel.* Let □̂(0)u = 0, u of size r^{−s}, s ∈ (−1,0). The normal operator argument at r = ∞ (H2, proof of Theorem 9.36) gives u = c+u₁, where c comes from the root 0 (l = 0) and u₁ has size r^{−s′}, s′ ∈ (0,1). Since □̂(0)1 = 0, 2 gives u₁ = 0. *Surjectivity.* The operator is Fredholm (H2, Theorem 9.36, for each interval without roots). An element of the cokernel is in the kernel of the adjoint on the dual space. The dual space for s is contained in the dual space for s′ ∈ (0,1), where the kernel is zero by 2. *Regularity:* the estimates of H2, Theorem 9.36 hold in the strong form (H2, Remark 9.37). 5: formula: `check.py` 4. For Re λ ≪ 0 the inverse picks the forward solution. For λ ∈ ℂ and F = t\*^{−λ−2}f₀(R,ω), supported in the forward cone of the origin, the retarded formula u(t,x) = ∫F(t−|x−y|,y)/(4π|x−y|)dy, at a point (t,x) inside the cone, integrates over a part of the backward light cone of (t,x) that has a positive distance from the origin. F vanishes to infinite order at the boundary of the cone. So the integral converges and is holomorphic in λ, for all λ. It agrees with the inverse for Re λ ≪ 0 by uniqueness. ∎

- 2.2 **Large zero energy states.** The solutions r^lY_l of 2 give late-time terms t\*^{−λ−l}(r^lY_l+…). For Theorem A they are not needed: all of them are in the class (1.12). The state 1 is c(t\*), and r^lY_l with l ≥ 1 is part of w.
- 2.3 **Direct sum.** L_b⊕½□_{g_b} has the matrix S⊕0 at 𝓘⁺ (H1: min spec S = 0), and (0,ε_ind) lies in the indicial gap of both blocks.

**Lemma 2.4 (admissibility of the direct sum) [PROVED, given H1 Theorem 10.1 and H2 Theorem 12.2].** *Let α+3/2 ∈ (0,ε_ind), δ > α+3/2. Then 2L_b⊕□_{g_b} is 2-admissible in the relaxed sense of H2, Remark 5.14, with weight α, loss δ, and margin 2.*
*Proof.* H1, Theorem 10.1: L_b is "2-admissible with sf-weight α, sf-loss δ, and margin 1". Let 𝗌 be an order function that is admissible for the direct sum with weights α, −2 and margin 2 (H2, Definition 5.11). It is admissible for each block, because the threshold quantities of the sum are the sup or inf over the blocks. The tensor block is done. For the scalar block, the condition at the incoming radial set reads 𝗌+α > ½(−1+ϑ)−2+2, which is the condition for the weight 0 at 𝓚⁺ with margin 0. The condition at the outgoing radial set, 𝗌+α < ½(−1+ϑ)−2−2, is stronger than the one for weight 0. The horizon condition does not depend on the weight. So 𝗌 is admissible for □ with weights α, 0. H2, Theorem 12.2 ("□_g is 0-admissible with any sf-weight in (−3/2,−1/2) and sf-loss 0") gives u ∈ H^{(𝗌;k),(α,0)} ⊂ H^{(𝗌−2;k),(α−δ,−2)}. Trapping: the skew-adjoint part of □ is zero, so take the inner product of H1 plus the standard one. tf-admissibility: both blocks, 2.3. ∎

---

# 3. The exterior region

Domain Ω_ext of H1, Lemma 5.16: r ≥ r₀ large, bounded by a space-like surface in the past, and by Σ_fut = {t = r+2r^{1−ℓ_𝓘}−const} in the future. Weights ℓ₀ > 1, 1 < ℓ_𝓘 < min(ℓ₀,1+(1−e^Υ)γ^Υ,3/2) as in H1.

## 3.1 The energy estimate, written in full
**Proposition 3.1 [PROVED].** *Let 𝓛 be an operator on a trivial bundle with fiber ℝ^N, on Ω_ext, such that*
- *(3.1) 2𝓛 ≡ 4∂₁r^{−1}∂₀r+r^{−2}Δ_{S²}+2r^{−1}A∂₁+2r^{−1}B modulo ρ₀²x²(x C^∞+𝒞)Diff²_eb, x = ρ_𝓘^{1/2},*

*with scalar principal symbol equal to that of a metric g as in H1, Lemma 5.16, A lower triangular with diagonal entries ≥ 0, B strictly lower triangular, |A| ≤ C, |B| ≤ Cρ₀, and 𝒞 a space of functions that are small with one derivative. Let α₀ > 1, η ∈ (0,1). Then for small ‖𝒞‖ and large r₀, solutions of 𝓛u = f with data u₀, u₁ satisfy*
- *(3.2) ‖u‖_{H_b^k(ρ₀^{α₀}ρ_𝓘^{1−η/2})} ≤ C_k( ‖f‖_{H_b^{k}(ρ₀^{α₀+2}ρ_𝓘^{2−η/2})}+‖(u₀,u₁)‖_{H_b^{k+1,α₀}} ), with tame dependence on the coefficients.*

*The coupled operator (1.9) satisfies the hypotheses.* (H1, `EqExOpLineb`, and (1.13). The diagonal entries are those of H1 and 0.)

*Proof.* **Step 1: |t| ≤ (1−c)r.** Here ρ₀ = 1/r, and in the coordinates τ = t/r, ρ₀, ω the operator ρ₀^{−2}𝓛 is a b-operator with bounded coefficients, τ is a time function, and the level sets of τ are uniformly space-like. The multiplier ρ₀^{−2α₀}e^{−Nτ}∂_τu and N large give the estimate on this region for each α₀. All terms of order ≤ 1, also those with large coefficients, are absorbed by the bulk term N·energy. Commuting with ρ₀∂_{ρ₀}, ∂_ω and using the equation for ∂_τ² gives k derivatives.

**Step 2: near 𝓘⁺.** Let q = 3−x¹ ~ ρ₀^{−1}, D = {q ≤ c₁r}∩Ω_ext with small c₁. So x² ~ q/r ≤ c₁ on D. Put w = ru, α = α₀−½ and
- a = q^{2α}(q/r)^η, b = a r/q, W = a∂₁+b∂₀, ϖ = a r^{−1}q^{−2}, Zw = (r∂₀w, q∂₁w, (q/r)^{1/2}∂_ωw).

For the free operator P₀ = 4∂₀∂₁+r^{−2}Δ_{S²} one has (`check.py` 1, for one component; add the components with constant weights)
- (3.3) 2P₀w·Ww = div J+K, J⁰ = 4a|∂₁w|²+b r^{−2}|∂_ωw|², J¹ = 4b|∂₀w|²+a r^{−2}|∂_ωw|²,
- (3.4) K = −4(∂₀a)|∂₁w|²−4(∂₁b)|∂₀w|²−(∂₁(ar^{−2})+∂₀(br^{−2}))|∂_ωw|²,
- (3.5) −4∂₀a = 2ηa/r, −4∂₁b ≥ 4(2α−1+η)b/q, −∂₀(br^{−2}) = ½(1+η)b r^{−3}, −∂₁(ar^{−2}) = (2α+η−(2+η)q/(2r))·a/(r²q)

(up to factors 1+O(1/r) from r versus r\*). Since 2α > 1 and q/r ≤ c₁, K ≥ c₀ϖ|Zw|² with c₀ = c₀(α,η) > 0.
1. *The A-term.* 2r^{−1}⟨A∂₁w,2a∂₁w⟩. Use the inner product Σ_jϑ^{2j}w_j² on the fiber. Then ⟨Av,v⟩ ≥ −Cϑ|v|², because the diagonal is ≥ 0 and the entry (i,j), i > j, gets the factor ϑ^{i−j}. The term is ≥ −4Cϑ a r^{−1}|∂₁w|². By (3.5) it is absorbed by 2ηa r^{−1}|∂₁w|² if ϑ ≤ η/(4C). (This is the only place where the rate at 𝓘⁺ is weakened from 1 to 1−η/2.) The product of A∂₁w with b∂₀w is 4r^{−1}b⟨A∂₁w,∂₀w⟩, at most 4|A|ϖ|q∂₁w||r∂₀w|. **This term is not small.** To absorb it, replace b by νb with a small constant ν. The term is then ≤ 4ν|A|ϖ|q∂₁w||r∂₀w| ≤ 2ν^{1/2}|A|ϖ(|q∂₁w|²+ν|r∂₀w|²). The bulk terms are ηϖ|q∂₁w|² and 4(2α−1+η)νϖ|r∂₀w|². For small ν both parts are absorbed. The angular bulk terms stay positive. Fix ν now; c₁ and ‖𝒞‖ are chosen small after ν.
2. *The B-term.* |B| ≤ Cρ₀, strictly lower triangular, small with 𝒞. So it is ≤ ϖ·small·|w||Zw|.
3. *The function itself.* Integrate ∂₀(f|w|²) with f = q^{2α−2}(q/r)^η, ∂₀f = −ηf/(2r), f r^{−1} = ϖ. This gives (η/2)∫ϖ|w|² ≤ 2∫ϖ|w||r∂₀w|+(past boundary term). The future boundary term has the good sign.
4. *Metric errors.* Let G be the dual metric of g in the coordinates x⁰, x¹, ω. Use the current J^i = −2G^{ij}∂_jw·Ww+W^iG(dw,dw) for the exact G. Its flux through a surface that is space-like for g is ≥ 0, because W is time-like and future directed for g (g(W,W) = −ab(1+small)+a²h₁₁, and |h₁₁| ≪ r/q). Σ_fut is space-like for g by H1, Lemma 5.16. The bulk differs from K by at most C(x+‖𝒞‖)ϖ|Zw|², since each b- or eb-derivative of the coefficients of G−G₀ has the same size. First-order errors have the same bound. All are absorbed for small c₁ and ‖𝒞‖.
5. *Source.* 4r|f||Ww| ≤ ϖ(δ|Zw|²+Cδ^{−1}(r q)²|r f|²).

Together: ∫_Dϖ(|Zw|²+|w|²) ≤ C∫_Dϖ(r q)²|r f|²+(flux at q = c₁r, controlled by Step 1). Since dx⁰dx¹ ~ r q·(b-density) and w = ru, ϖ|w|²dx⁰dx¹dω = q^{2α+1}(q/r)^{η−2}|u|²·(b-density). So the weights are α₀ = α+½ and 1−η/2. This is (3.2) for k = 0.

**Higher derivatives near 𝓘⁺.** The fields x⁰∂₀+x¹∂₁, r∂₀, and rotations span the b-vector fields. For P_A = P₀+2r^{−1}A∂₁ with constant A (`check.py` 3):
- (3.6) [P_A,x⁰∂₀+x¹∂₁] = 2P_A, [P_A,r∂₀] = ½P_A+½r^{−2}Δ_{S²}−2∂₀²−r^{−1}A∂₀, and rotations (as Lie derivatives) commute.

The terms r^{−2}Δ_{S²}w, ∂₀²w, r^{−1}∂₀w are ρ₀²x²·O(x)·Z(w or a b-derivative of w). So they are small near 𝓘⁺ and absorbed at the same order. Derivatives that fall on the non-constant parts of A, B, G give terms with at most k derivatives of w in total and one power less on w at top order; interpolation and Moser estimates bound them by ε·(top order)+C_ε(lower order), with the tame form. Induct on k. ∎

- 3.1.1 The same estimate for the operator without φ is H1, reference [Mink4Gauge, Propositions 3.32 and Theorem 3.35]. The proof above makes no use of the meaning of the components. So the scalar component costs nothing.

## 3.2 Exterior solution
**Theorem 3.2 [PROVED, given H1 Section 5].** *H1, Theorems 5.17, 5.21, and 5.23 hold for the coupled system (1.2), (1.3), with data (h₀,h₁,φ₀,rφ₁) in H_b^{∞,(𝓔₀,3+ε₀)}, small in a finite norm. The solution has h of orders (𝓔₀,3+ε₀) at I⁰, (⟨𝓔^C⟩,3+ε_𝓘) at 𝓘⁺, and φ of orders (𝓔₀,3+ε₀), (𝓔^φ,3+ε_𝓘). The boosted family (h_s,φ_s), φ_s = φ∘(boost) near the initial surface, exists and is smooth in s.*
*Proof.*
1. *Linear estimate.* Start with (3.2). Then integrate the leading part at 𝓘⁺ component by component, as in H1, proof of Theorem 5.21, Step 2, in the order of 1.5. The φ-component reads −(ρ_𝓘∂_{ρ_𝓘}−1)(ρ₀∂_{ρ₀}−ρ_𝓘∂_{ρ_𝓘})ψ = (terms with u₀₀ from (1.13))+(source)+(error with one more power). This is the equation of the trace-free part, H1 Step 2.4, with 2∂₁(rh_{ab}) replaced by 2∂₁(rφ). H1, Lemmas 2.12 and 2.23 give a ρ_𝓘¹ term plus exponents in 𝓔^C. Then the (11) component has the new term −4∂₁(rφ)∂₁ψ on the right side. It has exponents in (1,0)∪𝓔^C after division by ρ₀²ρ_𝓘, as the term with the trace-free part in H1 Step 2.5. This gives the tame estimate in the spaces of H1 with one component more.
2. *Nonlinear problem.* The map (h,φ) ↦ (P(g_{b₀}+h)−2dφ⊗dφ, ½□_gφ) maps these spaces into the source spaces (H1, Corollary 5.15; for the new terms the 𝓘⁺ part of Lemma 1.4). It is a smooth tame map. The iteration of Saint-Raymond applies as in H1.
3. *Expansion at I⁰.* H1, Step 1, uses only that ρ₀^{−2}(operator) commutes with ρ₀∂_{ρ₀} up to one more power of ρ₀ and that nonlinear terms gain more than one power. Here dφ⊗dφ has exponents 2𝓔₀+2 ⊂ 𝓔₀+3, since min Re 𝓔₀ > 1. The same for (D□)(h)φ.
4. *Expansion at 𝓘⁺.* As in H1, Step 2: subtract the ρ_𝓘¹ terms of h₁₁, of the trace-free part, and of φ first. The remaining φ has exponents in 𝓔^C, and the component-wise integration of 1 improves the remainder by a fixed amount per step.
5. *Boosts.* Pull back the scalar field with the metric. □ and dφ⊗dφ are natural under diffeomorphisms. The rest of H1, proof of Theorem 5.23, is unchanged. ∎

In the compact region between the initial surface and 𝔱\* = 2 use local existence for the quasilinear system.

---

# 4. The scalar equation on the dynamical exterior

**Lemma 4.1 (Kerr) [PROVED, given H2].** *Let β_𝓚 ∈ (0,2)∖{1}, β′ ∈ (β_𝓚,β_𝓚+1), β′ < 2, β_𝓘 ∈ (β′,2) with β_𝓘 ≥ β′+1−min(β_𝓚,1−ε) for some ε > 0. If f has orders β_𝓘+1, β′+2, β_𝓚 and is supported in t\* ≥ 1, then the forward solution of ½□_{g_b}ψ = f has orders γ, β′, β_𝓚 for some γ ∈ ℝ. The loss of derivatives is finite, and the bound is uniform for b near b₀.*
*Proof.* This is H2, Remark 13.22 and the proof of Theorem 13.21, with the numbers as stated. Split ψ in high and low frequency. High: arbitrary decay (H2, Corollary 13.17). Low: H2, Proposition 13.9 gives f̂ of orders γ, β′+1, ((0,0),β_𝓚−1) (its condition is β_𝓘+1 ≥ (β′+2)−min(β_𝓚,1−ε)). If β_𝓚 < 1 there is no expansion term, and H2, Proposition 13.18 applies since β′−β_𝓚 ∈ (0,1) lies in the indicial gap. If β_𝓚 > 1, then β′ > 1. First solve □̂(0)ψ̂(0) = f̂(0), with weight β′−1 ∈ (0,1) (Lemma 2.1.2). Then apply Proposition 13.18 to the rest. Invert the Fourier transform with H2, Proposition 13.11. ∎

**Lemma 4.2 (the state 1 and the better decay of derivatives) [PROVED].** *In Lemma 4.1 let β_𝓚 > κ−1 and β < κ < β+1 with β′ = β, and let f have order κ at 𝓚⁺. Then ψ = χ_𝓚c(t\*)+w, with c of order β, and w of order β at ι⁺ and κ at 𝓚⁺.*
*Proof.* Write □_{g_b} = □̂(0)+Q₁∂_{t\*}+Q₂∂_{t\*}², Q₁ ∈ ρDiff_b¹(X), Q₂ ∈ ρ²C^∞(X) (H2, (5.1a)). Let χ₁ = χ(r/t\*) with support in r ≤ t\*/4, χ₁ = 1 for r ≤ t\*/8. v = χ₁ψ. Then
□̂(0)v = F := 2χ₁f−χ₁(Q₁∂_{t\*}+Q₂∂_{t\*}²)ψ+[□̂(0),χ₁]ψ.
Orders of F at (ι⁺,𝓚⁺): (β+2,κ), (β+2,β_𝓚+1), (β+2,∞). Since β_𝓚+1 > κ, F has orders (β+2,κ). On supp χ₁ the weight ρ₊^{β+2}ρ_𝓚^κ is t\*^{−κ}ρ^{β+2−κ}. So F is a function of t\* of order κ with values in H̄_b^{∞,s+2}(X), s = β−κ ∈ (−1,0) (H2, Lemma 13.8). Let w₀ = RF with R from Lemma 2.1.3. R commutes with t\*∂_{t\*}. So w₀ has order κ in t\* with values in H̄_b^{∞,s}, that is, orders (β,κ). For each t\*, v is compactly supported in r, so it is in the space of Lemma 2.1.3, and v−w₀ is in the kernel. So v−w₀ = c(t\*). On t\*/16 ≤ r ≤ t\*/8 both v and w₀ have size t\*^{−β} (weighted L² sense, with derivatives), so c has order β. Put w = ψ−χ_𝓚c. For r ≤ t\*/8, w = w₀. For r ≥ t\*/16 the order at ι⁺ is β. For t\* ≤ 1 everything vanishes. ∎

**Proposition 4.3 (dynamical metrics) [PROVED, given H2].** *Let g = g(U) with U small, and f ∈ Z^∞. Let ψ be the forward solution of ½□_gψ = f, and suppose that ψ is known to have orders (𝓔^φ,3+ε_𝓘), ½−, −3/2.*
1. *If f only has order κ−3/2 at 𝓚⁺ (and order β+2 at ι⁺), then ψ has orders (𝓔^φ,3+ε_𝓘), β, κ−3/2.*
2. *If f ∈ Z^∞, then ψ ∈ Y^∞. Tame estimates hold.*

*Proof.* ½□_{g_b}ψ = f−½(□_g−□_{g_b})ψ. The coefficients of □_g−□_{g_b} have order 1− at ι⁺ and 2+ε_𝓚 at 𝓚⁺ relative to □ (H1, Proposition 11.6, for the scalar operator). At 𝓘⁺ the right side has exponents in 𝓔^C+1 (proof of Lemma 1.4.2), hence order > β_𝓘+1, because β_𝓘 < z\* ≤ min Re 𝓔^C.
*First application.* The right side has order at least min(β+2, 7/2−) at ι⁺ and min(κ−3/2,½+ε_𝓚) = ½+ε_𝓚 at 𝓚⁺. Use Lemma 4.1 with (β′,β_𝓚) = (6/5,½+½ε_𝓚). The condition on β_𝓘 is β_𝓘 ≥ 1.7−½ε_𝓚, true since β_𝓘 > 7/4. So ψ has orders 6/5 and ½+½ε_𝓚.
*Second application.* Now the right side has order β+2 < 4 < 6/5+3− at ι⁺, and min(κ−3/2,5/2) = κ−3/2 ∈ (5/4,3/2) at 𝓚⁺ in case 1. Use Lemma 4.1 with (β,κ−3/2): β−(κ−3/2) ∈ (½,1) by (1.11). This is 1, except at 𝓘⁺.
*Case 2.* In case 2, use the second application with β_𝓚 ∈ (κ−1,β), β_𝓚 > 1. Then ψ has orders β, β_𝓚. Once more: the right side now has order κ at 𝓚⁺ (β_𝓚+2 > κ). Lemma 4.2 gives (1.12).
*At 𝓘⁺* after each application: integrate the leading part, as in H1, Proposition 11.15 (here only the φ-component, with 𝓔₊ = ∅ and remainder order β or 6/5 at ι⁺). It recovers the orders (𝓔^φ,3+ε_𝓘) without loss at ι⁺. In case 2, w inherits them since χ_𝓚 = 0 near 𝓘⁺. Each step loses finitely many derivatives, and H2, Remark 13.22 and Lemma 3.27 give tame bounds. ∎

- 4.4 **Rates needed and rates available.**

| | rate of φ for bounded r | source |
|---|---|---|
| needed by the iteration here | t\*^{−β}, β > 7/4, and t\*^{−κ}, κ > 11/4, for dφ | (1.11) |
| supplied by the argument | every β < z\* ≤ 2, κ < β+1 | H2, Remark 13.22: "almost-t\*^{−2} pointwise decay", and Lemma 4.2 |
| sharp for compactly supported data on Kerr, linear | t\*^{−3} | Price's law; cited in H2 ([Tataru], [Hintz]); not used |

- 4.5 **Leading terms.** At 𝓘⁺: φ = r^{−1}F(t\*,ω)+…, F = O(t\*^{−(β−1)}), F is part of the unknown w through the element (1,0) ∈ 𝓔^φ. At ι⁺ and 𝓚⁺ no expansion of φ is needed. This is the parametrization of the scalar field: (U,c,w), with U exactly as in H1. The reason is Lemma 1.4.1: 2dφ⊗dφ is in 𝓕, so it does not disturb the expansion at ι⁺ that H1 computes.

---

# 5. The coupled linear problem

Fix small U, φ̃ and (h,p,q) = Ψ(U). Let D_pg(p′) be the derivative of g in p. It contains D_bg⁰, the boost direction, h_tot(p′), and χ₋∂_sh_{−s}(s′). Its orders are: ⟨𝓔^C⟩ at 𝓘⁺, 1− at ι⁺, 0 at 𝓚⁺ (H1, Lemmas 11.27 and 11.41, Definition 11.58).

**Lemma 5.1 [PROVED, given H1 and H2].** *Let f ∈ 𝓕^∞, f_φ ∈ Z^∞ and p′ in the finite-dimensional parameter space 𝔓. Let (u,ψ) be the forward solution of*
- *(5.1) 𝓛(u,ψ) = ( f−D_pP(p′)+4dφ⊗_s d(χ₋∂_sφ_{−s}(s′)), f_φ−½(D_g□)(D_pg(p′))φ−½□_g(χ₋∂_sφ_{−s}(s′)) ).*

*Then u, ψ exist, have all derivatives, and have orders (⟨𝓔^C⟩,3+ε_𝓘) and (𝓔^φ,3+ε_𝓘) at 𝓘⁺, ½− at ι⁺, −3/2 at 𝓚⁺. Moreover*
- *(5.2) G := 4dφ⊗_s d(ψ+χ₋∂_sφ_{−s}(s′)) ∈ 𝓕^∞,*

*and ‖G‖_{𝓕^k} ≤ C‖φ‖(‖f‖+‖f_φ‖+|p′|) with a fixed loss of derivatives and in tame form.*
*Proof.*
1. *Admissibility.* 2𝓛 is admissible relative to 2L_b⊕□_{g_b} (H2, Definition 5.18). Its principal symbol is the dual metric of g (1.4). The entries (1.13), restricted to 𝓘⁺, have order β at ι⁺ and are strictly lower triangular in the splitting of 1.5. The other coefficients of the coupling are dφ, ∂dφ, Γ·dφ, with orders β+1, β+2 at ι⁺ and κ > 2 at 𝓚⁺; this is H2's condition with ℓ₊ < 1, ℓ_𝓚 = 2+ε_𝓚 > 2, and the norms are small. The metric entries are H1, Corollary 11.11, with 1.3.
2. *Existence.* H2, Theorem 11.1, in the relaxed form (Remark 11.2), with Lemma 2.4. The weights are those of H1, Theorem 11.13. The right side of (5.1) has orders > 2 at 𝓘⁺, ≥ 3− at ι⁺, ≥ ½ at 𝓚⁺, as required. The result has orders 1−, ½−, −3/2, with tame estimates.
3. *At 𝓘⁺.* H1, Proposition 11.15, for the coupled operator: component-wise integration with (1.13), as in 3.2.1. The proof in H1 uses only the triangular form and the exponents of the coefficients.
4. *The scalar equation.* ½□_gψ = f_φ−½(D_g□)(u+D_pg(p′))φ−½□_g(χ₋…). By Lemma 1.4.3 the second term has orders ≥ min(½−,1−)+β+2 > β+2 at ι⁺ and ≥ κ−3/2 at 𝓚⁺, exponents in 𝓔^C+1 at 𝓘⁺. The third is supported in 𝔱\* ≤ 2. So Proposition 4.3.1 gives ψ of orders β, κ−3/2.
5. By Lemma 1.4.4, G has orders 2β+2 > 5+ε₊ at ι⁺ and κ+κ−3/2 > 4+ε_𝓚 at 𝓚⁺, and the right exponents at 𝓘⁺. ∎

**Remark.** Step 5 is the place where β > 7/4 is used. With β ≤ 7/4 the term G is not in 𝓕, and one has to go through the steps of H1, Section 11, with G improving together with u.

**Theorem 5.2 (coupled linear problem) [PROVED, given H1 and H2].** *Let U and φ̃ be small in a fixed high norm. For all (f,f_φ) ∈ 𝓕^∞×Z^∞ there are U′ ∈ 𝔇^∞ and ψ ∈ Y^∞ with D𝒫_{(U,φ̃)}(U′,ψ) = (f,f_φ), and tame estimates*
*‖(U′,ψ)‖_k ≤ C_k( ‖(f,f_φ)‖_{k+d}+‖(U,φ̃)‖_{k+d}‖(f,f_φ)‖_d ).*
*Proof.*
1. *Choice of p′.* For p′ ∈ 𝔓 let (u_{p′},ψ_{p′}) and G_{p′} be as in Lemma 5.1. Then u_{p′} is the forward solution of
 L u_{p′} = (f+G_{p′})−D_pP(p′), f+G_{p′} ∈ 𝓕^∞.
 H1, Corollary 11.69 (with Theorem 11.62): for each F ∈ 𝓕^∞ there is a **unique** p_H(F) ∈ 𝔓 for which the forward solution of Lu = F−D_pP(p_H(F)) has the decaying form u = h_rem(q′)+h′. p_H is linear and bounded in a fixed norm, uniformly for small U. So one needs
- (5.3) p′ = p_H(f+G_{p′}).

 G_{p′} is affine in p′: G_{p′} = G₀+G₁p′, ‖G₁‖ ≤ C‖φ‖ by (5.2). So p_H∘G₁ is a small linear map on the finite-dimensional space 𝔓. (5.3) has exactly one solution, and |p′| ≤ C‖(f,f_φ)‖_d.
2. *The metric.* With this p′, u_{p′} = h_rem(q′)+h′, and (h′,p′,q′) is the solution that H1, Corollary 11.69, produces for the source F = f+G_{p′}. H1, Theorem 12.8, and its proof ("the *particular* solution (h′,p′,q′) constructed by Corollary 11.69 … is of the form D_UΦ(U′)", Remark 12.9; the same for Ψ) give U′ ∈ 𝔇^∞ with D_UΨ(U′) = (h′,p′,q′). So D_{Ψ(U)}P(D_UΨ(U′)) = f+G_{p′}, which is the first component of the equation.
3. *The scalar field.* Now g′ = u_{p′}+D_pg(p′) has orders ≥ 1− at ι⁺ and ≥ 0 at 𝓚⁺. By Lemma 1.4.3, (D_g□)(g′)φ ∈ Z^∞. Proposition 4.3.2 gives ψ ∈ Y^∞. Then φ′ = ψ+χ₋∂_sφ_{−s}(s′), and the second component holds.
4. *Tame estimates.* H2, Theorem 11.1, H1, Corollary 11.69 and Theorem 12.8, Proposition 4.3, and product estimates. The number of steps is fixed. ∎

*Why no infinite iteration with loss of derivatives occurs.* One could try to solve the metric equation with G as a perturbation. Each step would lose d derivatives, and the series would not converge. Here G is computed from the solution of the coupled equation (5.1), which the theory of H2 treats as one operator. Only the finite-dimensional equation (5.3) is solved by perturbation.

---

# 6. The theorems

## 6.1 Theorem A
Let b₀ = (𝔪₀,𝔞₀), |𝔞₀| < 𝔪₀, Σ = {t_IVP = 0, r ≥ 𝔪₀} as in H1, Ω = {t_IVP ≥ 0, r ≥ 𝔪₀}. *Data:* smooth (γ,k,φ₀,φ₁) on Σ, φ₁ = νφ, that satisfy
scal_γ−|k|²+(tr k)² = 2(φ₁²+|dφ₀|²), δ_γk+d tr_γk = −2φ₁dφ₀ (sign according to the convention for k).

**Theorem A [PROVED, given H1 (Theorems 5.21, 5.23, 10.1, 11.62, 12.3, 12.8, Corollary 11.69, for the operator (1.5), Lemma 1.3(b)) and H2 (Theorems 9.36, 11.1, 12.2, Section 13)].** *Let ε₀ > 0 and let 𝓔₀ be an index set with min Re 𝓔₀ > 7/4 and j𝓔₀ ⊂ 𝓔₀ (𝓔₀ = ∅ is permitted). Let 7/4 < β < min(2,min Re 𝓔₀). There are d, ε > 0 (depending on β) such that the following holds. Let b₁ be Kerr parameters with |b₁−b₀| < ε and*
- *(6.1) γ−γ_{b₁}, φ₀ ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₁}, φ₁ ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}, with norms < ε for d derivatives.*

*(That is: finite sums of r^{−z}(log r)^m a(ω), Re z > 7/4, plus O(r^{−3−ε₀}), and one power more for k and φ₁.) Then there are b near b₀, a small boost s, a metric g, and a function φ on φ_s(Ω) with*
1. *Ric(g) = 2dφ⊗dφ, □_gφ = 0, with the given data (moved by the boost φ_s) on φ_s(Σ);*
2. *g−g_b = O(t\*^{−2−ε_𝓚}) for bounded r, O(r^{−1}(t\*/r)^{−2−ε_𝓚}) for r ≤ t\*/4, O(t\*^{−1}log t\*) in between, O(r^{−1}) for r ≥ 3t\*/4, with derivatives along t\*∂_{t\*} and r∂_x;*
3. *|φ| ≤ C r^{−1}(1+t\*)^{−(β−1)} for r ≥ t\*/4 and |φ| ≤ Ct\*^{−β} for r ≤ t\*/4; for bounded r, |∂φ| ≤ Ct\*^{−β−1+δ} for each δ > 0; rφ has a limit at null infinity;*
4. *future null infinity is complete, in the sense: future null geodesics that start ingoing at t\* = 1, r = r₁, normalized by g(γ̇,∂_t) = −1, exist in φ_s(Ω) for an affine length ≥ r₁/8, for all large r₁;*
5. *there is a nonempty black hole region, with closed trapped surfaces.*

*Proof.* We may take b₁ = b₀ (H1, Remark 13.2: replace b₀ by b₁ in the proof).
1. *Up to 𝔱\* = 2.* H1, Proposition 5.25 (gauge data) and Theorem 3.2 give the family (h_{−s},φ_{−s}).
2. *Nash–Moser.* Apply the theorem of Saint-Raymond, as in H1, to 𝒫 from (1.6), from a neighborhood of 0 in 𝔇^∞×Y^∞ to 𝓕^∞×Z^∞.
 (a) *Mapping.* P(Ψ(U)) ∈ 𝓕^∞: H1, Theorem 12.3 and Lemma 12.7. dφ⊗dφ ∈ 𝓕^∞ and □_gφ ∈ Z^∞: Lemma 1.4 (for χ₋φ_{−s} only 𝓘⁺ matters, Theorem 3.2). The map is C² and tame, by product estimates.
 (b) *Starting error.* 𝒫(0,0) is supported in 7/4 ≤ 𝔱\* ≤ 2 and small, because (h₀,φ₀-part) solves the equations for 𝔱\* ≤ 7/4.
 (c) *Right inverse:* Theorem 5.2.
 (d) *Smoothing operators:* on 𝔇 those of H1; on Y separately for c and w, of the same type.
 (e) *Supports:* as in H1, by finite propagation speed and smoothing with small increase of supports.
 So there is (U,φ̃) with 𝒫(U,φ̃) = 0.
3. *Constraints.* Lemma 1.1. So 1 holds.
4. *Rates.* 2: H1. 3: (1.12) and Sobolev embedding.
5. *Null infinity.* In the frame ∂_t, ∂_{x^i} the Christoffel symbols satisfy |Γ| ≤ C r^{−2}+C r^{−1}(1+t\*)^{−1} for r ≥ t\*/2: the first term is Kerr, the second is h (order 1 at 𝓘⁺, and each derivative gains a factor ρ₊ ~ (1+t\*)^{−1} or r^{−1}). Let γ start ingoing at r₁. As long as γ̇ is within 1/10 of its initial value and the affine parameter λ ≤ r₁/8, one has r ≥ r₁/2, 1+t\* ≥ 1+cλ, and t\* ≤ r₁/2. So the change of γ̇ is ≤ C∫₀^{r₁/8}(r₁^{−2}+r₁^{−1}(1+cλ)^{−1})dλ ≤ C r₁^{−1}(1+log r₁). For large r₁ this is < 1/10. So γ exists for λ ≤ r₁/8, and r₁/8 → ∞.
6. *Black hole.* Near r = 𝔪₀ the function r is time-like for g_{b₀} and for small perturbations, and decreases along future causal curves (H2, Lemma 5.16(1)). So such curves leave Ω through r = 𝔪₀ and do not reach null infinity. The spheres t\*, r = const there are trapped for g_{b₀} up to a small deformation, and this is an open condition uniformly in t\*. ∎

**Unproved hypotheses hidden in "given H1":** H1 rests on the constraint damping paper of Hintz and on the mode stability theorem of Andersson–Häfner–Whiting. I did not check them.

## 6.2 Theorem B (collapse)
**Data space.** Σ₀ ≅ ℝ³. 𝒳 = smooth solutions (γ,k,φ₀,φ₁) of the constraints on ℝ³ such that, for some Kerr parameters b₁, (6.1) holds for r ≥ R, where γ_{b₁}, k_{b₁} are the data of g_{b₁} on a level set of the Boyer–Lindquist time near infinity. *Topology:* H^d on compact sets, |b₁|, and the norm (6.1).

**Reference datum.** WCC_NEAR.md, Lemma 3.1 (KU method; reviewed as correct): for each finite k₀ a spherical datum x₀ of class C^{k₀}, regular center, one end, no trapped surface, φ ≠ 0 inside, **exactly the static Schwarzschild slice with φ = 0 for r ≥ R₁**, whose development contains exact Schwarzschild space {v ≥ v₁, u ≤ u\*}, u\* > u_H.

**Theorem B [PROVED, given Theorem A, KU, and Lemma 3.1 of WCC_NEAR.md].** *Let k₀ be large. There is ε > 0 such that for each x ∈ 𝒳 with distance < ε from x₀, the maximal development has a complete future null infinity 𝓘⁺ (as in Theorem A.4), a nonempty black hole region with closed trapped surfaces, and is future geodesically incomplete. Σ₀ lies in J⁻(𝓘⁺) and contains no trapped surface. In the exterior, g converges to a slowly rotating Kerr metric and φ to zero. This set 𝒰 is open in 𝒳 and nonempty. No symmetry is assumed.*
*Proof.*
1. *The late surface.* Choose a space-like surface Σ′ in the development of x₀ that starts at a sphere r = 𝔪₀ inside the exact Schwarzschild region (extend it there; u\* > u_H gives a trapped sphere, and the surface {r slightly less than 2𝔪₀} may be used as inner boundary instead of r = 𝔪₀, see 6.3.1), lies in {v ≥ v₁}, and equals Σ₀ for r ≥ R₂. On Σ′ the data are exactly Schwarzschild and φ = 0.
2. *Cauchy stability.* The region between Σ₀ and Σ′ is compact. So x induces on Σ′ data that are Cε-close, for r ≤ R₂, and equal to the given data for r ≥ R₂. **So the class (6.1) at infinity is preserved exactly.** No comparison of rates is needed.
3. *Slice.* Σ₀ is a level set of the static time near infinity, and H1 uses t_IVP = t+O(log r). H1, Section 5.7.1, solves the equation in a neighborhood |t|/r < δ of space-like infinity and restricts it to t_IVP = 0. The exponents get additional logarithms of the form 𝓔₀+{(j,k): k ≤ j}. min Re 𝓔₀ does not change. For φ the same Taylor expansion applies.
4. Apply Theorem A to the data on Σ′. J⁻(𝓘⁺) near 𝓘⁺ lies in the domain of dependence of Σ′.
5. Trapped spheres near the inner boundary: Theorem A.5. Incompleteness: Penrose, with Ric(L,L) = 2(Lφ)² ≥ 0. Σ₀ ⊂ J⁻(𝓘⁺): true for x₀; for r large it is clear, and the rest is compact in an open set. A trapped surface does not meet J⁻(𝓘⁺) (REVIEW_WCC_NEAR.md 3.5), so Σ₀ contains none.
6. *Nonempty.* x₀ has finite regularity. A smooth element: on Σ₀ one has r′ > 0. Mollify the free functions φ′, π, k_T of WCC_NEAR.md (1.1), (1.2), keep them equal to zero for r ≥ R₁+1, and solve the two ordinary differential equations from the center. The result is a smooth spherical datum, exactly static Schwarzschild (mass close to that of x₀) outside a compact set, close to x₀ in C^{k₀−1}. ∎

- 6.2.1 **Data without symmetry in 𝒰 [PROOF OUTLINED].** Take a smooth spherical element. Add to φ₀, φ₁ small compactly supported functions that are invariant under the rotation group of the octahedron but not under any continuous group. Solve the constraints by γ′ = vγ, k′ = 𝕃W (WCC_NEAR.md, Lemma 1.2), in the class of invariant tensors. There is no invariant vector, so the total linear and angular momentum vanish. Outside a compact set the corrections have expansions in integer powers of 1/r with logarithms: v = c/r+O(r^{−2}log r), where c/r is a change of the mass after a change of the radius, and k′ = O(r^{−3}). So (6.1) holds with min Re 𝓔₀ = 2 > 7/4. To write: the expansion of solutions of the elliptic system, and the smallness in H_b^{d,(𝓔₀,3+ε₀)}. H1, Example 5.27, points to the same facts for vacuum.
- 6.2.2 **What 𝒰 contains.** Perturbations of the metric and of the scalar field, inside and outside, at the same time, with compact support or with tails r^{−2}, r^{−2}log r, …, r^{−3}, and arbitrary O(r^{−3−ε₀}). It is a neighborhood in 𝒳. It is not a neighborhood in the larger space of all asymptotically flat data with O(r^{−1−δ}) or O(r^{−3/2−δ}) differences.

## 6.3 The mismatch of rates found by the referee
REVIEW_WCC_NEAR.md 4.3 found: perturbations of size r^{−1−γ} (Luk–Oh) do not satisfy the hypothesis r^{−3/2−δ} (Klainerman–Szeftel).
- 6.3.1 *For the open set near x₀ the question does not arise.* The class at space-like infinity is that of the data, and it is not changed by the evolution between Σ₀ and Σ′. For x₀ itself the difference to Schwarzschild is **zero** for r ≥ R₁. This is stronger than O(r^{−3−ε₀}), so x₀ fits. (Inner boundary: Theorem A is stated on r ≥ 𝔪₀. By domain of dependence any space-like sphere r = r₁ ∈ (𝔪₀,2𝔪₀) of the Schwarzschild interior can replace r = 𝔪₀; H1 says "the particular choice r = 𝔪₀ of the interior spacelike boundary hypersurface of Ω is inconsequential". Extend the data from r₁ inward to r = 𝔪₀ arbitrarily close to Schwarzschild data, for example without the constraints; the gauge argument is then used only in the domain of dependence of the part where the constraints hold.)
- 6.3.2 *Compactly supported scalar data plus Schwarzschild exterior fit the data space:* yes. On each surface Σ′ that agrees with Σ₀ for large r, the solution is exactly static Schwarzschild with the ADM mass for large r, by finite propagation speed and Birkhoff's theorem.

## 6.4 Neighborhoods of general spherical collapse data: first failing line
Let x₀ be spherical, φ compactly supported, with a trapped surface in the development. The perturbed solution must be compared with a Kerr metric in the norm (6.1), or with the exterior family on 1 ≤ 𝔱\*−T ≤ 2, for late T.
1. *On a surface to space-like infinity:* the difference is not small, because the surface crosses the outgoing radiation, and the mass changes by a fixed amount (WCC_NEAR.md 3.4). No choice of T helps.
2. *From a late surface 𝔱\* = T that reaches 𝓘⁺.* This is the natural formulation, since the forward problem of Sections 4–6 starts from such a surface. **First failing line:** "the initial family (h,φ) on 1 ≤ 𝔱\*−T ≤ 2 is small in the space with remainder order 3+ε_𝓘 at 𝓘⁺". On this slab the relevant weight is r^{3+ε_𝓘}. But for r ~ T a tail of Price type has size φ ~ T^{−3}, so r³|φ| does not tend to zero as T → ∞. Also the coefficients of r^{−2}, r^{−3} in the expansion of rφ at 𝓘⁺ contain integrals such as m∫F du, which do not tend to zero in general.
3. *What would close it:* a version of H1 with the initial surface at 𝔱\* = T and norms that are invariant under the scaling T (weights in r/T for r ≥ T), and convergence of spherical collapse solutions in this norm with d derivatives. Neither is written.

So statement 4(b) of WCC_NEAR.md stays open. Statement 4(a) is now a theorem relative to H1 and H2, in the topology of 𝒳.

---

# 7. List of steps

## 7.1 Used verbatim (statement only)

| source | where |
|---|---|
| H1 5.25 (gauged Cauchy data) | 1.2, 6.1 |
| H1 2.12, 2.23 (integration of the model operators at 𝓘⁺) | 3.2, 4.3, 5.1 |
| H1 5.16 (domains) | 3.1 |
| H1 10.1 (2-admissibility of L_b) | 2.4 |
| H1 11.69 with 11.62 (decay after a unique choice of p′) | 5.2 |
| H1 12.3, 12.7 (approximate solutions), 12.8 (surjectivity of the parametrization) | 5.2, 6.1 |
| H1 Remark 13.2, Section 5.7.1 (nearby parameters, Boyer–Lindquist slice) | 6.1, 6.2 |
| H2 11.1 with Remark 11.2 (forward solutions, tame estimates, any bundle) | 5.1 |
| H2 12.2 (□ is 0-admissible), 9.36, 9.40 | 2.1, 2.4 |
| H2 13.8, 13.9, 13.11, 13.17, 13.18, 13.22 | 4.1, 4.2 |

H1 uses the vacuum equation at these places only: the Bianchi identity (replaced by Lemma 1.1), P(g⁰,g⁰) = Ric(g⁰) supported in supp dχ_𝓚 (g⁰ is a vacuum metric also here), and D_{g_b}Ric∘δ\* = 0 on the exact Kerr metric (unchanged). H1 stresses that metrics in the iteration do not satisfy Ric = 0.

## 7.2 Modified

| step | modification |
|---|---|
| H1 definition of P | (1.5), Lemma 1.3. This repairs a gap that is also in the vacuum argument |
| H1 5.11, 11.6 (structure at 𝓘⁺) | one more row and column, (1.13) |
| H1 5.17, 5.21, 5.23 | Theorem 3.2; energy estimate written: Proposition 3.1 |
| H1 11.11, 11.13, 11.15 | Lemma 5.1, coupled operator |
| H2 13.22 | dynamical metrics, and the splitting c+w: Lemma 4.2, Proposition 4.3 |
| H1 proof of 13.1 | one more unknown (c,w); one more finite-dimensional fixed point (5.3) |

## 7.3 Not needed any more
Checks 5 and 6 of BH_SCALAR.md (the six decay steps with the scalar expansion; the parametrization with φ at ι⁺).

## 7.4 Not completed
1. Exponents 1 < Re z ≤ 7/4. First failing line: "G ∈ 𝓕" in Lemma 5.1. One would have to include G in H1, Section 11, and the terms of dφ⊗dφ at ι⁺ in H1, Theorem 12.3. I see no obstruction, but it is not written.
2. Data without expansion, O(r^{−1−ε}) or O(r^{−3/2−δ}). The obstruction is the one of H1 (infinite-dimensional gauge freedom).
3. 6.4 (general spherical collapse).
4. 6.2.1 in full detail.

# 8. What a referee should check first
1. **Lemma 1.2 and 1.3.** If the gap is real, H1 needs the change also in vacuum. If I misread (1.4), nothing changes here, since (1.5) can be used in any case.
2. **Theorem 5.2, step 1**: that H1, Corollary 11.69, applies to the source f+G_{p′}, and that p_H is bounded in a fixed norm. The argument depends on this point more than on any other.
3. **Lemma 5.1, step 1**: that H2, Theorem 11.1, has no hidden restriction on the bundle. H2 says: "We allow for P₀ to act on sections of arbitrary vector bundles" (quoted in BH_SCALAR.md), and Definition 5.18 is for a bundle.
4. **Lemma 4.2**: the use of the kernel {1} in the weight interval (−1,0).
5. Proposition 3.1, step 2, item 1: the product A∂₁w·b∂₀w.

# 9. Two questions

| step | what must be true for it to hold? | if it held, what would it imply? |
|---|---|---|
| Theorem A | H1 and H2 correct; (1.5) works | Theorem B |
| exponents > 1 | G improves together with u in each of H1's steps | the same data class as H1 |
| 6.4 | stability in norms that are invariant under T | an open neighborhood of every spherical datum that forms a black hole |

# 10. Probabilities (my judgment)

| statement | probability |
|---|---|
| Lemma 1.2 describes a real gap in the text of H1 | 88 % |
| the repair (1.5) is sufficient | 92 % |
| Theorem A as an implication from H1 and H2 | 85 % |
| Theorem B as an implication from Theorem A and KU | 90 % |
| H1 and H2 correct in the statements used, after repair | 85 % |
| Theorem B, all inputs included | 65 % |

# 11. Not checked
1. The proofs of H1 Sections 6–10 and most of Section 11.5 (statements read), the constraint damping paper, and the proofs of H2 Sections 3–10.
2. The arguments of H1 inside Theorem 11.62 for the changed P: Lemma 1.3 item 2 is a count of index sets, not a new reading of each line.
3. Lin's repository (GitHub LeoLam233/kerr-newman-stability) was not read. It is not used.
4. No new literature search was made today. The search in BH_SCALAR.md Section 6 found no earlier proof.
