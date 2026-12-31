# Stability of a black hole exterior for the Einstein–massless scalar field system, Λ = 0, no symmetry. Version 2 (2026-12-30)

This file replaces BH_SCALAR_FLAT.md (version 1, unchanged). It contains the repairs of REVIEW_BH_SCALAR_FLAT.md and complete proofs. Checks: `bh_scalar_flat_v2/check.py` and `bh_scalar_flat/check.py` (seconds, all pass); the referee's independent checks: `review_bh_scalar_flat/ref_check.py`.

**Marks.** PROVED: the argument is written here, given the cited statements that are named. PROOF OUTLINED: the structure is written, details are missing. CONDITIONAL: needs a named unproved statement.

**Sources.** H1 = Hintz arXiv:2606.28253, version 2 (3 August 2026). H2 = Hintz arXiv:2606.28008, version 1. KU = Kehle–Unger 2211.15742, version 2. CD = Chruściel–Delay gr-qc/0301073, version 2. Numbers such as "H1 11.69" come from auxiliary files in the arXiv sources and can differ by a few units from the PDF. The complete input list is Section 10.

## 0. Results

| no. | statement | status |
|---|---|---|
| 0.1 | **Theorem A.** All subextremal Kerr exteriors are stable for Ric(g) = 2dφ⊗dφ, □_gφ = 0, without symmetry. Data: finite expansion with exponents **Re z > 3/2** plus O(r^{−3−ε₀}) | **PROVED as an implication** from the statements of H1 (for the repaired operator (1.5)) and H2 listed in Section 10 |
| 0.2 | Theorem A for exponents Re z > 1, the range of H1 | PROOF OUTLINED (Section 6). No failing line was found |
| 0.3 | **Theorem B.** A nonempty open set of regular one-ended data, no trapped surface at the start, φ ≠ 0, that form a black hole and have complete future null infinity. The total linear momentum can be nonzero. The set contains data with no symmetry at all | **PROVED**, given Theorem A, KU, CD |
| 0.4 | Lemma 1.2: the operator used in H1 from Section 11.4 on has no scalar principal symbol, so H2 does not apply to it as H1 says | PROVED, and confirmed by the referee with an independent 10×10 computation |
| 0.5 | **Theorem C.** A neighborhood of *every* spherical collapse datum with compactly supported scalar field | CONDITIONAL on four named statements (Section 8). **The obstruction reported in version 1 does not exist.** It came from an unnecessary translation of time |

**Changes against version 1.**
1. The early solution (𝔱\* ≤ 2) is not a vacuum solution. The nonlinear operator is changed (1.6), and each later step is checked (1.5, Section 5).
2. Lemma 1.3 is proved use by use, not by a count.
3. The threshold is 3/2 and not 7/4. The parameters are now chosen in two steps (Theorem 5.2).
4. Lemma 4.1 has one hypothesis less.
5. Theorem B: boosted data at infinity are allowed, the late surface is {t = T}, and data without symmetry are constructed.
6. Section 8 corrects item 6.4 of version 1.

**Plain meaning.** If Hintz's vacuum theorem is correct after one correction, a black hole with a small scalar field around it settles down, with no symmetry assumed. Then there is an open set of collapsing matter configurations for which weak cosmic censorship holds.

---

# 1. The coupled system

## 1.1 Notation
Signature (−,+,+,+), □_g = −∇^μ∇_μ, G_g h = h−½g tr_g h, (δ_g h)_μ = −∇^νh_{μν}, δ_g\* = symmetric gradient. M is the compactification of H1 with boundary hypersurfaces I⁰ (space-like infinity), 𝓘⁺, ι⁺ (punctured future time-like infinity), 𝓚⁺ (late times, r bounded), with defining functions ρ₀, ρ_𝓘, ρ₊, ρ_𝓚. Near 𝓚⁺: ρ₊ = 1/r, ρ_𝓚 = r/t\*. Near 𝓘⁺, t\* ≥ 1: ρ_𝓘 = t\*/r, ρ₊ = 1/t\*.

H_b^k(a,b,c) is the weighted Sobolev space on Ω\* = {𝔱\* ≥ 1} with orders a at 𝓘⁺, b at ι⁺, c at 𝓚⁺, regularity k under t\*∂_{t\*} and r∂_x, unweighted b-density, **and vanishing for 𝔱\* < 1**. An order (𝓔,a) means a finite expansion with index set 𝓔 and a remainder of order a. "c−" means "every c′ < c".

From H1: x⁰ ≈ t+r, x¹ = t−r; components h₀₀, h₀ₐ, … in the frame dx⁰, dx¹, r·(sphere). 0 < ε_𝓚 < ε₊ < ε_𝓘 are small. 𝓔^C, 𝓔₊ are the index sets of H1, Definitions 5.3 and 11.3; ⟨𝓔^C⟩ is the collection of index sets of the components at 𝓘⁺; ⟨𝓔^C+1⟩′ is that of source terms (H1, Definition 5.13): exponents 𝓔^C+1 for all components, except 1+(𝓔^C∪(1,0)∪…) for the (11) component. 𝓔^tot ⊃ (1,0) is the union of the exponents of all components. The source space of H1 (its (11.233)) is
- (1.1) 𝓕^k := H_b^k( (⟨𝓔^C+1⟩′,4+ε_𝓘), 5+ε₊, 4+ε_𝓚 ).

## 1.2 Equations
- (1.2) Ric(g)−2dφ⊗dφ−δ\*_{g⁰,E^C}(gauge 1-form) = 0,
- (1.3) ½□_gφ = 0.

**Lemma 1.1 (constraint propagation) [PROVED].** *Let η be the gauge 1-form. If (1.2), (1.3) hold, then δ_gG_gδ\*_{g⁰,E^C}η = 0. If the data satisfy the Einstein–scalar constraints and η = 0 on the initial surface, then η = 0 and Ric(g) = 2dφ⊗dφ.*
*Proof.* δ_gG_g(2dφ⊗dφ) = −2(∇²φ)dφ−2∇^νφ∇_νdφ+2∇^νφ∇_νdφ = 2(□_gφ)dφ = 0, and δ_gG_gRic(g) = 0. The constraints are [G_g(Ric−2dφ⊗dφ)](ν,·) = 0. So (G_gδ\*_{g⁰,E^C}η)(ν,·) = 0 initially. With η = 0 there, this gives a vanishing normal derivative of η, as in H1, Step 4 of the proof of Theorem 13.1. The equation for η is a linear homogeneous wave equation. ∎

The initial gauge data of H1, Proposition 5.25, contain only (γ,k). They do not change.

## 1.3 The operator of H1, a gap, and its repair
H1 (Definitions 11.28, 11.59, and 11.66, equation (12.15)) uses
- (1.4) P(h,p,q) = Ric(g)−δ\*_{g⁰,E^C}( Υ(g−h_tot(p),g⁰)−ϑ_tot(p) ), g = g⁰+h_tot(p)+h_rem(q)+χ₋h_{−s}+h.

p is a finite-dimensional parameter (final black hole b, boost s, gauge modifications), q contains decaying functions of t\*. h_tot(p) is supported in the transition region supp dχ_𝓚 and has size t\*^{−1}log t\*. h_{−s} is the early solution on 𝔱\* ≤ 2, and χ₋ = χ₋(𝔱\*) is 1 for 𝔱\* ≤ 7/4 and 0 for 𝔱\* ≥ 2.

H1 says after Definition 11.28: "the operator L_{h,s,b} is thus admissible (i.e., Corollary 11.11 holds verbatim)". Admissibility in H2 (Definition 5.18, item 1) demands: "The principal symbol of P is scalar".

**Lemma 1.2 [PROVED].** *Let g′ = g−h_tot(p). The principal symbol of the linearization of (1.4) in h, at a covector ξ, is u ↦ ½g^{−1}(ξ,ξ)u−ξ⊗_s v_g(u)+ξ⊗_s v_{g′}(u), v_g(u) = ι_{ξ^♯g}G_gu. On u = ξ⊗_sω it is ½g′^{−1}(ξ,ξ)u, and on the quotient it is ½g^{−1}(ξ,ξ). So it is not scalar where h_tot(p) ≠ 0.*
*Proof.* D_gRic = ½□_g−δ_g\*δ_gG_g+(order 0), and D₁Υ|_{g′} = −δ_{g′}G_{g′}+(order 0). The symbols of δ_g\* and δ_{g⁰}\* are equal. And v_g(ξ⊗_sω) = ½(g^{−1}(ξ,ξ)ω+g^{−1}(ξ,ω)ξ)−½g^{−1}(ξ,ω)ξ = ½g^{−1}(ξ,ξ)ω. The range of the last two terms is in {ξ⊗_sω}, so on the quotient only the first term remains. ∎

So two light cones appear. The referee adds: the terms of h_tot have the form dχ_𝓚⊗_sω, and there are covectors that are null for both metrics. There the symbol is not zero and its square is zero. So the operator is only weakly hyperbolic there, and H2 does not cover it.

**Repair.** H1, Remark 11.29 (`RmkD2Alt`), gives it, as an aesthetic alternative: put the full metric in the gauge term and subtract a counterterm. Define
- (1.5) P(h,p,q) := Ric(g)−δ\*_{g⁰,E^C}( Υ(g,g⁰)−ϑ_tot(p)−κ(p) ), κ(p) := D₁Υ|_{(g_{b₀},g_{b₀})}(h_tot(p)).

The difference of (1.4) and (1.5) is δ\*_{g⁰,E^C}𝒯 up to sign, with
𝒯 = Υ(g,g⁰)−Υ(g−h_tot,g⁰)−κ(p) = ∫₀¹( D₁Υ|_{(g−(1−τ)h_tot,g⁰)}−D₁Υ|_{(g_{b₀},g_{b₀})} )(h_tot)dτ.

**Lemma 1.3 [PROVED, given H1].** *Replace (1.4) by (1.5). Then the statements (i)–(viii) hold as H1 states them for (1.4).*
*(i) L := D_hP is L_{g,g⁰} of H1 (4.10), with principal symbol ½g^{−1}·Id, and H1, Propositions 11.6 and 11.9, Corollary 11.11, and Theorem 11.13 hold for it.*
*(ii) At (h,p,q) = 0 the derivatives of P in all parameters are those of H1.*
*(iii) The orders of D_pP: H1, Lemmas 11.31, 11.44, 11.52, 11.60, 11.68.*
*(iv) H1, Proposition 11.33(ii), Lemma 11.48, Corollary 11.49, Proposition 11.54, Theorem 11.62, and Corollary 11.69.*
*(v) H1, Theorem 12.3 with Lemma 12.2. (vi) Lemma 12.7. (vii) Theorem 12.8. (viii) Step 4 of the proof of Theorem 13.1.*
*Proof.* **Observation.** The coefficients of D₁Υ|_{(g₁,g⁰)}−D₁Υ|_{(g_{b₀},g_{b₀})} are those of g₁−g_{b₀} and g⁰−g_{b₀}, with one derivative in total. So δ\*𝒯 has the same number of derivatives, the same type of coefficients, the same support, and the same index sets as the terms (D_gRic−D_{g_{b₀}}Ric)(h_tot) and their quadratic remainders. H1 already carries these Ricci terms through every step. All terms of 𝒯 contain h_tot, so 𝒯 is supported in supp dχ_𝓚, which does not meet 𝓘⁺ or 𝓚⁺, and vanishes for 𝔱\* ≤ 10.
1. (i) The first part is the definition of L_{g,g⁰}. The propositions are stated for L_{g,g⁰} with g−g⁰ of ι⁺-order (𝓔₊,3+ε₊). Here the index set is 𝓔₊∪(1,1). H1 makes this enlargement itself (condition (11.88)), and by its Remark 11.12 admissibility needs only positive decay at ι⁺ and more than two orders at 𝓚⁺.
2. (ii) 𝒯 vanishes to second order at (h,p,q) = 0.
3. (iii) The derivative of δ\*𝒯 in p has at ι⁺ the order 2+(order of g−g_{b₀}, at least 1−)+(order of ∂_ph_tot), so one order (up to logarithms) better than the leading order of D_pP. The terms that start at t\*^{−1} give order ≥ 4−. The exponents, for example (2,2)+2 from two factors t\*^{−1}log t\*, already occur in the Ricci term. H1 permits "any other index set with min Re(𝓔̃₊∖{(1,0)}) > 1" (Proposition 11.35). The absence of t\*^{−3}log t\* in D_pP is a statement on the linear part at the Minkowski metric; there the linear part Υ(h_tot) is cancelled by κ. Near 𝓚⁺ nothing changes, so the order 4+ε_𝓚 in Lemma 11.68 remains.
4. (iv) The maps from parameters to asymptotic coefficients are the identity at the base point by (ii), depend continuously on (h,p,q) by Theorem 11.13, and act on finite-dimensional spaces. The decay steps use only L_bu = f−(L−L_b)u with the orders of (i), and the sources D_pP with the orders of (iii).
5. (v) The construction reads off the t\*^{−λ−2}-coefficients of P. At λ = 1 only linear terms at the Minkowski metric enter; 𝒯 does not contribute. At later steps δ\*𝒯 is a nonlinear interaction of terms that are already fixed, has infinite order at 𝓚⁺, and satisfies Lemma 12.2.
6. (vi) 𝒯 = 0 for 𝔱\* ≤ 10. (vii) The proof compares leading coefficients at ι⁺ of D P(h′,p′,q′) with those of the construction (v). Both change by the same terms. (viii) η = Υ(g,g⁰)−ϑ_tot(p)−κ(p), and κ = 0 near the initial surface. ∎

I did not re-derive the estimates inside H1's proofs; the lemma says that they are applied to the same objects.

## 1.4 The early solution and the nonlinear map
In H1 the early solution h_{−s} solves the *vacuum* gauge-fixed equation. Here (h_{−s},φ_{−s}) solves (1.2), (1.3) on 1 ≤ 𝔱\* ≤ 2, with g = φ_{−s}\*g_{b₀}+h_{−s} and the gauge of (1.5) (Theorem 3.2). Write φ^e := χ₋φ_{−s}. Define
- (1.6) P^♯(h,p,q) := P(h,p,q)−2dφ^e⊗dφ^e. (φ^e depends on p through the boost s.)

**Lemma 1.4 [PROVED].** *Lemma 1.3 holds with P^♯ in place of P, if the vacuum equation for h_{−s} (H1 (11.94b), Definition 11.66, and the condition on the family h_s before Lemma 12.7) is replaced by (1.2), (1.3) for (h_{−s},φ_{−s}), and if φ_{−s} is small.*
*Proof.* The term 2dφ^e⊗dφ^e is smooth in s, independent of (h,q) and of the other parameters, and supported in 𝔱\* ≤ 2. So D_hP^♯ = D_hP, and all orders at ι⁺ and 𝓚⁺ are unchanged. At 𝓘⁺ it has the orders (⟨𝓔^C+1⟩′,4+ε_𝓘) (proof of Lemma 1.5.1). H1 uses the vacuum equation of h_{−s} for one purpose: "Since for 𝔱\* ≤ 7/4 we have P′(0,s,b) = 0, … if h vanishes for 𝔱\* ≤ c ∈ [1,7/4], then so does P′(h,s,b). The linearizations … have the same structure … including, crucially, their property of being supported in 𝔱\* ≥ 1". For P^♯ this holds because (h_{−s},φ_{−s}) solves (1.2): where 𝔱\* ≤ 7/4 and h = 0, P^♯ = Ric(g)−2dφ_{−s}⊗dφ_{−s}−δ\*(…) = 0, for all s. So D_sP^♯ also vanishes there. On 7/4 ≤ 𝔱\* ≤ 2, D_sP^♯−D_sP is small with φ, and it is a source term in 𝓕. So the parameter maps in Lemma 1.3(iv) stay close to the identity. ∎

**Unknowns.** U in the data space 𝔇 of H1 (Definition 12.1), and a scalar perturbation φ̃ that vanishes for 𝔱\* < 1. Ψ(U) = (h,p,q) is the map of H1, Theorem 12.3 and Lemma 12.7. g(U) is the metric in (1.4). φ := φ^e+φ̃. The nonlinear map is
- (1.7) 𝒫(U,φ̃) := ( P^♯(Ψ(U))−4dφ^e⊗_s dφ̃−2dφ̃⊗dφ̃, ½□_{g(U)}φ ).

The first component equals P(Ψ(U))−2dφ⊗dφ. **Support:** if h and φ̃ vanish for 𝔱\* ≤ c ∈ [1,7/4], then 𝒫(U,φ̃) = 0 for 𝔱\* ≤ c.

**Linearization** in the direction (U′,ψ), with g′ = D_Ug(U′) and φ^{e}′ = χ₋∂_sφ_{−s}(s′):
- (1.8) first component: DP^♯(D_UΨ(U′))−4dφ⊗_s dψ−4dφ̃⊗_s dφ^{e}′,
- (1.9) second component: ½□_gψ+½(D_g□)(g′)φ+½□_gφ^{e}′, (D_g□)(u)φ = u^{μν}∇_μ∂_νφ+(∇^μu_{μν}−½∂_ν tr_g u)∂^νφ.

(D_g□)(g′)φ and □_gφ^{e}′ do not vanish separately for 𝔱\* < 1, but the parts of their sum that do not contain h′, ψ do, by the support property. I always use the sum.

On E = S²T\*⊕ℝ the wave operator of the coupled system is
- (1.10) 𝓛(u,ψ) = ( L_{g,g⁰}u−4dφ⊗_s dψ, ½□_gψ+½(D_g□)(u)φ ).

At φ = 0 it is block diagonal. The off-diagonal terms have order ≤ 1, so its principal symbol is ½g^{−1}·Id. This needs the repair 1.3.

**The constant.** Only dφ occurs in the equations. The data are normalized so that φ → 0 at space-like infinity. No constant remains at late time, because □_g has no zero energy state in the decaying class (Lemma 2.1).

## 1.5 Weights for the scalar field
Let 𝓔₀ be the index set of the data and z\* = min(2, min Re 𝓔₀). Assume
- (1.11) min Re 𝓔₀ > 3/2.

The smallest 𝓔^C that the exterior construction needs satisfies min Re 𝓔^C = z\*: the conditions in H1, Definition 5.3 and `EqExPhgEscri` add only (2,0), 𝓔₀, multiples j𝓔^tot with j ≥ 2 (Re ≥ 2), and 𝓔^C+(𝓔^tot−1).

Fix β with 3/2 < β < z\*. Fix η₀ ∈ (0,¼(β−1)) with β−½−η₀ ≠ 1, and
- (1.12) κ := β+1−η₀.

Then κ ∈ (β,β+1), κ > 2, and 2κ−3/2 > 5/2. Take ε_𝓚, ε₊ so small that 2β+2 > 5+ε₊, κ > 2+ε_𝓚. (`check.py` 1)

Let 𝓔^φ = 𝓔^C∪(1,0). **Space for φ̃:** Y^k = all
- (1.13) φ̃ = χ_𝓚c(t\*)+w, c ∈ H_b^k([1,∞]) of order β, w ∈ H_b^k( (𝓔^φ,3+ε_𝓘), β, κ ).

**Source space for (1.9):** Z^k = H_b^k( (𝓔^C+1,4+ε_𝓘), β+2, κ ).

For φ of the form (1.13) each derivative of φ has order β+1 at ι⁺ and **order κ at 𝓚⁺** (c′ has order β+1 > κ; ∂_xw has order κ). Second derivatives and Γ·∂φ have orders β+2 and κ. φ^e has compact support in time, so at ι⁺ and 𝓚⁺ it has every order.

**Lemma 1.5 (sizes of the coupling terms) [PROVED].** *Let φ, φ₁ ∈ Y^∞+{φ^e} and g as above.*
1. *dφ⊗_s dφ₁ has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 2β+2 > 5+ε₊, 2κ > 4+ε_𝓚. If φ₁ = 0 for 𝔱\* < 1, it is in 𝓕^∞.*
2. *□_gφ ∈ Z^∞ for φ ∈ Y^∞.*
3. *If u has orders (⟨𝓔^C⟩,3+ε_𝓘), a₊, a_𝓚, then (D_g□)(u)φ has orders (𝓔^C+1,4+ε_𝓘), a₊+β+2, a_𝓚+κ.*
4. *If φ₁ is only known to have orders (𝓔^φ,3+ε_𝓘), m₊, m_𝓚, then dφ⊗_s dφ₁ has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), β+m₊+2, κ+m_𝓚.*

*Proof.* Orders of products add (one factor in L^∞ by Sobolev embedding, H2, Lemma 3.27 for tame bounds).
*At ι⁺ and 𝓚⁺:* 1, 3 and 4: count as stated before the lemma. 2: near 𝓚⁺, □_gw has order κ. □_g(χ_𝓚c) consists of r^{−1}c′ and c″ with bounded coefficients, of order β+1 > κ at 𝓚⁺ and β+2 at ι⁺, and commutators with χ_𝓚, of order β+2 at ι⁺.
*At 𝓘⁺:* ∂₀ and r^{−1}∂_a gain one power of ρ_𝓘, ∂₁ gains none (H1, (3.33)). So (dφ⊗dφ₁)₁₁ = ∂₁φ∂₁φ₁ has exponents in 2𝓔^φ ⊂ (2,0)∪(𝓔^C+1), which is allowed for the (11) component. Every other component has one more power at least: exponents in 2𝓔^φ+1 ⊂ 𝓔^C+1, because (2,0) ⊂ 𝓔^C and 𝓔^C+(𝓔^tot−1) ⊂ 𝓔^C. The remainder has order 1+3+ε_𝓘 = 4+ε_𝓘. For 2: the leading part of ½□_g at 𝓘⁺ is −ρ_𝓘ρ₊²(ρ_𝓘∂_{ρ_𝓘}−1)(ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊}) (H1, Corollary 5.10). It annihilates the ρ_𝓘¹ term. The error has coefficients with exponents in (2,0)∪𝓔^C, so it maps 𝓔^φ into 𝓔^C+1. For 3: by `bh_scalar/check.py` 3 the only term without an additional power is a multiple of ∂₁φ∂₁u₀₀+∂₁²φ u₀₀, and u₀₀ has exponents in 𝓔^C. All other terms have exponents in 𝓔^tot+𝓔^φ+1 ⊂ 𝓔^C+1. ∎

**Structure at 𝓘⁺.** In the splitting (00),(0a),trace,(01),(1a),trace-free,φ,(11) the matrices A_h, B_h of H1, Proposition 5.11, get the new entries
- (1.14) A_{φ,00} = 2∂₁(rφ), B_{φ,00} = 2∂₁²(rφ), A_{11,φ} = −4∂₁(rφ), diagonal entry A_{φφ} = 0.

They are strictly lower triangular. (½□_g = 2∂₁r^{−1}∂₀r+… has the same normalization as L_{g,g⁰}.) The entries A_{φ,00}, B_{φ,00} are equal in form to the trace-free entries of H1.

---

# 2. Model operators of the scalar block

**Lemma 2.1 [PROVED, given the cited statements].** *Let g_b be a subextremal Kerr metric.*
1. ***Null infinity.*** *The model operator of ½□ is −ρ_𝓘ρ₊²(ρ_𝓘∂_{ρ_𝓘}−1)(ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊}). The only indicial root of the radiation factor is 1.*
2. ***Zero energy operator*** *□̂(0). Its indicial roots at r = ∞ are −l and l+1, l ∈ ℕ₀, with solutions r^lY_l and r^{−l−1}Y_l. The interval (0,1) contains no root. On functions of size r^{−s}, s ∈ (0,1), smooth across the horizon, the kernel is zero and □̂(0) is invertible.*
3. *For s ∈ (−1,0), □̂(0): {u : size r^{−s}} → {f : size r^{−s−2}} is surjective, and its kernel is spanned by the constant 1. There is a bounded right inverse R, H̄_b^{∞,s+2} → H̄_b^{∞,s}, with a fixed finite loss of derivatives, normalized by zero mean over a fixed sphere.*
4. ***Transition from zero to nonzero frequency.*** *□ is tf-admissible for each weight in (0,1) (H2, Proposition 9.40).*
5. ***Time-like infinity.*** *On functions t\*^{−λ}u(R,ω), R = r/t\*, the model operator is R²N(λ) = −(R∂_R)²−R∂_R+Δ_{S²}−2R(R∂_R+λ)(R∂_R+1). Its inverse on sources that vanish to infinite order at R = 0 and R = ∞ extends from Re λ ≪ 0 to an **entire** function of λ. So there is no pure resonance.*
6. ***Nonzero frequencies.*** *□̂(σ) is invertible for Im σ ≥ 0, σ ≠ 0 (H2, proof of Theorem 12.2; it cites Shlapentokh-Rothman 2015 and Andersson–Ma–Paganini–Whiting 2017 for real σ ≠ 0, and Whiting 1989 or a continuity argument of Hintz for Im σ > 0; not read by me).*

*Proof.* 1: (1.14). 2: roots: □̂(0) = Δ_{ℝ³}+lower order. Kernel zero: H2, proof of Theorem 12.2 ("the triviality of ker □̂_g(0) … was checked in [Hintz, Lemma 3.19]"); index 0 by H2, Theorem 9.36 and its footnote. For Schwarzschild it is elementary: the mode equation is Legendre's equation in z = (r−m)/m (`check.py` 5), and for l = 0 the solutions are 1 and log(1−2m/r). 3: *Kernel.* Let □̂(0)u = 0, u of size r^{−s}, s ∈ (−1,0). The normal operator argument at r = ∞ (H2, proof of Theorem 9.36) gives u = c+u₁, where c comes from the root 0 (l = 0) and u₁ has size r^{−s′}, s′ ∈ (0,1). Since □̂(0)1 = 0, 2 gives u₁ = 0. *Surjectivity.* The operator is Fredholm (H2, Theorem 9.36, for each interval without roots). An element of the cokernel is in the kernel of the adjoint on the dual space. The dual space for s is contained in the dual space for s′ ∈ (0,1), where the kernel is zero by 2. *Regularity:* the estimates of H2, Theorem 9.36 hold in the strong form (H2, Remark 9.37). 5: formula: `check.py` 4. For Re λ ≪ 0 the inverse picks the forward solution. For λ ∈ ℂ and F = t\*^{−λ−2}f₀(R,ω), supported in the forward cone of the origin, the retarded formula u(t,x) = ∫F(t−|x−y|,y)/(4π|x−y|)dy, at a point (t,x) inside the cone, integrates over a part of the backward light cone of (t,x) that has a positive distance from the origin. F vanishes to infinite order at the boundary of the cone. So the integral converges and is holomorphic in λ, for all λ. It agrees with the inverse for Re λ ≪ 0 by uniqueness. ∎

- 2.2 **Large zero energy states.** The solutions r^lY_l of 2 give late-time terms t\*^{−λ−l}(r^lY_l+…). For Theorem A they are not needed: all of them are in the class (1.13). The state 1 is c(t\*), and r^lY_l with l ≥ 1 is part of w.
- 2.3 **Direct sum.** L_b⊕½□_{g_b} has the matrix S⊕0 at 𝓘⁺ (H1: min spec S = 0), and (0,ε_ind) lies in the indicial gap of both blocks.

**Lemma 2.4 (admissibility of the direct sum) [PROVED, given H1 Theorem 10.1 and H2 Theorem 12.2].** *Let α+3/2 ∈ (0,ε_ind), δ > α+3/2. Then 2L_b⊕□_{g_b} is 2-admissible in the relaxed sense of H2, Remark 5.14, with weight α, loss δ, and margin 2.*
*Proof.* H1, Theorem 10.1: L_b is "2-admissible with sf-weight α, sf-loss δ, and margin 1". Let 𝗌 be an order function that is admissible for the direct sum with weights α, −2 and margin 2 (H2, Definition 5.11). It is admissible for each block, because the threshold quantities of the sum are the sup or inf over the blocks. The tensor block is done. For the scalar block, the condition at the incoming radial set reads 𝗌+α > ½(−1+ϑ)−2+2, which is the condition for the weight 0 at 𝓚⁺ with margin 0. The condition at the outgoing radial set, 𝗌+α < ½(−1+ϑ)−2−2, is stronger than the one for weight 0. The horizon condition does not depend on the weight. So 𝗌 is admissible for □ with weights α, 0. H2, Theorem 12.2 ("□_g is 0-admissible with any sf-weight in (−3/2,−1/2) and sf-loss 0") gives u ∈ H^{(𝗌;k),(α,0)} ⊂ H^{(𝗌−2;k),(α−δ,−2)}. Trapping: the skew-adjoint part of □ is zero, so take the inner product of H1 plus the standard one. tf-admissibility: both blocks, 2.3. ∎

---

# 3. The exterior region

Domain Ω_ext of H1, Lemma 5.16: r ≥ r₀ large, bounded by a space-like surface in the past, and by Σ_fut = {t = r+2r^{1−ℓ_𝓘}−const} in the future. Weights ℓ₀ > 1, 1 < ℓ_𝓘 < min(ℓ₀,1+(1−e^Υ)γ^Υ,3/2) as in H1.

## 3.1 The energy estimate, written in full
**Proposition 3.1 [PROVED].** *Let 𝓛 be an operator on Ω_ext on the bundle S²T\*⊕ℝ, split as in 1.5, with derivatives defined by a fixed smooth connection that is the pullback of a connection over the sphere, such that*
- *(3.1) 2𝓛 ≡ 4∂₁r^{−1}∂₀r+r^{−2}Δ_{S²}+2r^{−1}A∂₁+2r^{−1}B modulo ρ₀²x²(x C^∞+𝒞)Diff²_eb, x = ρ_𝓘^{1/2},*

*with scalar principal symbol equal to that of a metric g as in H1, Lemma 5.16, A lower triangular with diagonal entries ≥ 0, B strictly lower triangular, |A| ≤ C, |B| ≤ Cρ₀, and 𝒞 a space of functions that are small with one derivative. Let α₀ > 1, η ∈ (0,1). Then for small ‖𝒞‖ and large r₀, solutions of 𝓛u = f with data u₀, u₁ satisfy*
- *(3.2) ‖u‖_{H_b^k(ρ₀^{α₀}ρ_𝓘^{1−η/2})} ≤ C_k( ‖f‖_{H_b^{k}(ρ₀^{α₀+2}ρ_𝓘^{2−η/2})}+‖(u₀,u₁)‖_{H_b^{k+1,α₀}} ), with tame dependence on the coefficients.*

*The coupled operator (1.10) satisfies the hypotheses.* (H1, `EqExOpLineb`, and (1.14). The diagonal entries are those of H1 and 0. The components in 1-forms and trace-free tensors on the sphere are sections of nontrivial bundles. A change of the connection changes the operator by terms of order ≤ 1 with a factor x relative to ρ₀²x², so it only changes the error class.)

*Proof.* **Step 1: |t| ≤ (1−c)r.** Here ρ₀ = 1/r, and in the coordinates τ = t/r, ρ₀, ω the operator ρ₀^{−2}𝓛 is a b-operator with bounded coefficients, τ is a time function, and the level sets of τ are uniformly space-like. The multiplier ρ₀^{−2α₀}e^{−Nτ}∂_τu and N large give the estimate on this region for each α₀. All terms of order ≤ 1, also those with large coefficients, are absorbed by the bulk term N·energy. Commuting with ρ₀∂_{ρ₀}, ∂_ω and using the equation for ∂_τ² gives k derivatives.

**Step 2: near 𝓘⁺.** Let q = 3−x¹ ~ ρ₀^{−1}, D = {q ≤ c₁r}∩Ω_ext with small c₁. So x² ~ q/r ≤ c₁ on D. Put w = ru, α = α₀−½ and
- a = q^{2α}(q/r)^η, b = a r/q, W = a∂₁+b∂₀, ϖ = a r^{−1}q^{−2}, Zw = (r∂₀w, q∂₁w, (q/r)^{1/2}∂_ωw).

For the free operator P₀ = 4∂₀∂₁+r^{−2}Δ_{S²} one has (`check.py` 1, for one component; add the components with constant weights)
(One has r·4∂₁r^{−1}∂₀w = 4∂₀∂₁w+2r^{−1}(1−2𝔪/r)∂₀w. The last term is ρ₀²x²·O(x²)·(r∂₀w), so it belongs to the error in (3.1).)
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
1. *Linear estimate.* Start with (3.2). Then integrate the leading part at 𝓘⁺ component by component, as in H1, proof of Theorem 5.21, Step 2, in the order of the splitting in 1.5. The φ-component reads −(ρ_𝓘∂_{ρ_𝓘}−1)(ρ₀∂_{ρ₀}−ρ_𝓘∂_{ρ_𝓘})ψ = (terms with u₀₀ from (1.14))+(source)+(error with one more power). This is the equation of the trace-free part, H1 Step 2.4, with 2∂₁(rh_{ab}) replaced by 2∂₁(rφ). H1, Lemmas 2.12 and 2.23 give a ρ_𝓘¹ term plus exponents in 𝓔^C. Then the (11) component has the new term −4∂₁(rφ)∂₁ψ on the right side. It has exponents in (1,0)∪𝓔^C after division by ρ₀²ρ_𝓘, as the term with the trace-free part in H1 Step 2.5. This gives the tame estimate in the spaces of H1 with one component more.
2. *Nonlinear problem.* The map (h,φ) ↦ (P(g_{b₀}+h)−2dφ⊗dφ, ½□_gφ) maps these spaces into the source spaces (H1, Corollary 5.15; for the new terms the 𝓘⁺ part of Lemma 1.5). It is a smooth tame map. The iteration of Saint-Raymond applies as in H1.
3. *Expansion at I⁰.* H1, Step 1, uses only that ρ₀^{−2}(operator) commutes with ρ₀∂_{ρ₀} up to one more power of ρ₀ and that nonlinear terms gain more than one power. Here dφ⊗dφ has exponents 2𝓔₀+2 ⊂ 𝓔₀+3, since min Re 𝓔₀ > 1. The same for (D□)(h)φ.
4. *Expansion at 𝓘⁺.* As in H1, Step 2: subtract the ρ_𝓘¹ terms of h₁₁, of the trace-free part, and of φ first. The remaining φ has exponents in 𝓔^C, and the component-wise integration of 1 improves the remainder by a fixed amount per step.
5. *Boosts.* Pull back the scalar field with the metric. □ and dφ⊗dφ are natural under diffeomorphisms. Near the initial surface the gauge is the pure wave map gauge Υ₀ (H1, Section 5.6), which is natural too. The background φ_s\*g_{b₀} is allowed by H1, Remark 5.20. Differentiate the coupled equation in s: the derivative solves the linear coupled equation with a source in the class of 2, so 1 gives smooth dependence, as in H1, proof of Theorem 5.23. ∎

In the compact region between the initial surface and 𝔱\* = 2 use local existence for the quasilinear system.

**Order of constants in Proposition 3.1:** first α₀ and η, then ϑ, then ν, then c₁ and the bound on ‖𝒞‖, then r₀.

---

# 4. The scalar equation on the dynamical exterior

**Lemma 4.1 (Kerr) [PROVED, given H1 Proposition 11.17 and H2].** *Let β_𝓚 ∈ (0,2)∖{1}, β′ ∈ (β_𝓚,β_𝓚+1), β′ < z\*. If f has orders (𝓔^C+1,4+ε_𝓘), β′+2, β_𝓚 and is supported in t\* ≥ 1, then the forward solution of ½□_{g_b}ψ = f has orders (𝓔^φ,3+ε_𝓘), β′, β_𝓚. The loss of derivatives is finite, and the bound is uniform for b near b₀.*
*Proof.*
1. *At 𝓘⁺.* Apply the construction of H1, Proposition 11.17, to ½□_{g_b}. It is the case of one component with A₀ = 0. The only spectral condition is that the exponents z ∈ 𝓔^C are not equal to 1. It gives ψ_𝓘 with support near 𝓘⁺, orders (𝓔^C,3+ε_𝓘) at 𝓘⁺, and at ι⁺ the conormal order β′ (the exponents that are created at ι⁺ are those of 𝓔^C, with real part ≥ z\* > β′). The rest f_♭ = f−½□ψ_𝓘 has orders 4+ε_𝓘, β′+2, β_𝓚, with no expansion at 𝓘⁺.
2. *At late time.* Follow H2, proof of Theorem 13.21 and Remark 13.22. Split in high and low frequency. High: arbitrary decay (H2, Corollary 13.17). Low: H2, Proposition 13.9, gives f̂_♭ of orders γ, β′+1, ((0,0),β_𝓚−1). Its condition is 4+ε_𝓘 ≥ (β′+2)−min(β_𝓚,1−ε), which is true since β′ < 2. If β_𝓚 < 1 there is no expansion term, and H2, Proposition 13.18, applies since β′−β_𝓚 ∈ (0,1) lies in the interval without indicial roots. If β_𝓚 > 1, then β′−1 ∈ (0,1). First solve □̂(0)ψ̂(0) = 2f̂_♭(0) in the weight β′−1 (Lemma 2.1.2). Then apply Proposition 13.18 to the rest. Invert the Fourier transform with H2, Proposition 13.11. The result has orders γ, β′, β_𝓚 for some γ.
3. *Back to 𝓘⁺.* Integrate the leading part as in H1, Proposition 11.15 (one component, conormal order β′ at ι⁺). This gives (𝓔^φ,3+ε_𝓘) without loss at ι⁺. ∎

**Lemma 4.2 (the state 1 and the better decay of derivatives) [PROVED].** *In Lemma 4.1 let β′ = β, β_𝓚 > κ−1, and let f have order κ at 𝓚⁺. Then ψ = χ_𝓚c(t\*)+w, with c of order β, and w of order β at ι⁺ and κ at 𝓚⁺.*
*Proof.* Write □_{g_b} = □̂(0)+Q₁∂_{t\*}+Q₂∂_{t\*}², Q₁ ∈ ρDiff_b¹(X), Q₂ ∈ ρ²C^∞(X) (H2, (5.1a)). Let χ₁ = χ(r/t\*) with support in r ≤ t\*/4, χ₁ = 1 for r ≤ t\*/8. v = χ₁ψ. Then
□̂(0)v = F := 2χ₁f−χ₁(Q₁∂_{t\*}+Q₂∂_{t\*}²)ψ+[□̂(0),χ₁]ψ.
Orders of F at (ι⁺,𝓚⁺): (β+2,κ), (β+2,β_𝓚+1), (β+2,∞). Since β_𝓚+1 > κ, F has orders (β+2,κ). On supp χ₁ the weight ρ₊^{β+2}ρ_𝓚^κ is t\*^{−κ}ρ^{β+2−κ}. So F is a function of t\* of order κ with values in H̄_b^{∞,s+2}(X), s = β−κ ∈ (−1,0) (H2, Lemma 13.8). Let w₀ = RF with R from Lemma 2.1.3. R commutes with t\*∂_{t\*}. So w₀ has order κ in t\* with values in H̄_b^{∞,s}, that is, orders (β,κ). For each t\*, v is compactly supported in r, so it is in the space of Lemma 2.1.3, and v−w₀ is in the kernel. So v−w₀ = c(t\*). On t\*/16 ≤ r ≤ t\*/8 both v and w₀ have size t\*^{−β} (weighted L² sense, with derivatives), so c has order β. Put w = ψ−χ_𝓚c. For r ≤ t\*/8, w = w₀. For r ≥ t\*/16 the order at ι⁺ is β. For t\* ≤ 1 everything vanishes. ∎

**Proposition 4.3 (dynamical metrics) [PROVED, given H1 and H2].** *Let g = g(U) with U small. Let ψ be the forward solution of ½□_gψ = f, and suppose that ψ is known to have orders (𝓔^φ,3+ε_𝓘), ½−, −3/2.*
1. *If f has orders (𝓔^C+1,4+ε_𝓘), β+2, κ−3/2, then ψ has orders (𝓔^φ,3+ε_𝓘), β, κ−3/2.*
2. *If f ∈ Z^∞, then ψ ∈ Y^∞.*

*Tame estimates hold.*
*Proof.* ½□_{g_b}ψ = f−½(□_g−□_{g_b})ψ. The coefficients of □_g−□_{g_b} have order 1− at ι⁺ and 2+ε_𝓚 at 𝓚⁺ relative to □ (H1, Proposition 11.6, for the scalar operator). At 𝓘⁺ the right side has orders (𝓔^C+1,4+ε_𝓘) (proof of Lemma 1.5.2).
*First application.* The right side has order ≥ min(β+2, 7/2−) at ι⁺ and min(κ−3/2,½+ε_𝓚) = ½+ε_𝓚 at 𝓚⁺ (κ > 2). Use Lemma 4.1 with β′ = min(β,5/4), β_𝓚 = ½+½ε_𝓚. So ψ has orders β′ and ½+½ε_𝓚.
*Second application.* Now the right side has order ≥ min(β+2,β′+3−) = β+2 at ι⁺, since β′ ≥ β−¾. At 𝓚⁺ it has order min(κ−3/2,5/2) = κ−3/2 = β−½−η₀ ∈ (½,3/2)∖{1} in case 1. Use Lemma 4.1 with (β,κ−3/2): β−(κ−3/2) = ½+η₀ ∈ (0,1). This is 1.
*Case 2.* In the second application the order at 𝓚⁺ can be any β_𝓚 ∈ (κ−1,β) = (β−η₀,β), β_𝓚 ≠ 1. Once more: the right side now has order κ at 𝓚⁺, since β_𝓚+2 > κ. Lemma 4.2 gives (1.13). Near 𝓘⁺, w = ψ since χ_𝓚 = 0 there.
Each step loses finitely many derivatives, and H2, Remark 13.22 and Lemma 3.27 give tame bounds. ∎

- 4.4 **Rates needed and rates available.**

| | rate of φ for bounded r | source |
|---|---|---|
| needed by the iteration | t\*^{−β}, β > 3/2, and t\*^{−κ}, κ > 2, for dφ | (1.12) |
| supplied by the argument | every β < z\* ≤ 2, κ < β+1 | Lemmas 4.1, 4.2; H2, Remark 13.22: "almost-t\*^{−2} pointwise decay" |
| sharp for compactly supported data on Kerr, linear | t\*^{−3} | Price's law; cited in H2; not used |

- 4.5 **Leading terms.** At 𝓘⁺: φ = r^{−1}F(t\*,ω)+…, F = O(t\*^{−(β−1)}). F is part of the unknown w through the element (1,0) ∈ 𝓔^φ. At ι⁺ and 𝓚⁺ no expansion of φ is needed. This is the parametrization of the scalar field: (U,c,w), with U exactly as in H1. The reason is Lemma 1.5.1: the scalar stress is in 𝓕 there, so it does not disturb the expansion at ι⁺ that H1 computes.

---

# 5. The coupled linear problem

Fix small U, φ̃ and (h,p,q) = Ψ(U). Let 𝔓 ∋ p′ be the finite-dimensional parameter space of H1 (Definition 11.59). Let D_pg(p′) be the derivative of g in p. It contains D_bg⁰, the boost direction, h_tot(p′), and χ₋∂_sh_{−s}(s′). Its orders are: ⟨𝓔^C⟩ at 𝓘⁺, 1− at ι⁺, 0 at 𝓚⁺ (H1, Lemmas 11.27 and 11.41, Definition 11.58).

Write p′ = (a,e): a = p′^{≤0} contains the boost, the change of the black hole parameters, and the two center-of-mass parameters (H1, Definition 11.45 ff.), and e = p′^{>0} contains all others.

**Lemma 5.1 [PROVED, given H1 and H2].** *Let f ∈ 𝓕^∞, f_φ ∈ Z^∞, p′ ∈ 𝔓. Let (u,ψ) be the forward solution of*
- *(5.1) 𝓛(u,ψ) = ( f−D_pP^♯(p′)+4dφ̃⊗_s dφ^{e}′, f_φ−½(D_g□)(D_pg(p′))φ−½□_gφ^{e}′ ).*

*Then u, ψ exist, vanish for 𝔱\* < 1, have all derivatives, and have orders (⟨𝓔^C⟩,3+ε_𝓘) and (𝓔^φ,3+ε_𝓘) at 𝓘⁺, ½− at ι⁺, −3/2 at 𝓚⁺. Moreover ψ has orders β, κ−3/2 at ι⁺, 𝓚⁺, and*
- *(5.2) G := 4dφ⊗_s dψ+4dφ̃⊗_s dφ^{e}′ vanishes for 𝔱\* < 1 and has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 2β+2, 2κ−3/2.*

*The norm of G is ≤ C‖φ‖(‖f‖+‖f_φ‖+|p′|), with a fixed loss of derivatives and in tame form.*
*Proof.*
1. *Support.* The right side of (5.1) vanishes for 𝔱\* < 1: f and f_φ by definition, D_pP^♯(p′) by Lemma 1.4, φ̃ by definition, and the sum of the last two terms of the second component by the remark after (1.9).
2. *Admissibility.* 2𝓛 is admissible relative to 2L_b⊕□_{g_b} (H2, Definition 5.18). Its principal symbol is the dual metric of g (Lemma 1.3(i)). The entries (1.14), restricted to 𝓘⁺, have positive order at ι⁺ and are strictly lower triangular. The other coefficients of the coupling are dφ, ∂dφ, Γ·dφ, with orders β+1, β+2 at ι⁺ and κ > 2 at 𝓚⁺. This is H2's condition with ℓ₊ < 1, ℓ_𝓚 = 2+ε_𝓚 > 2, and the norms are small. The metric entries are H1, Corollary 11.11.
3. *Existence.* H2, Theorem 11.1, in the relaxed form (Remark 11.2), with Lemma 2.4. The weights are those of H1, Theorem 11.13. The right side of (5.1) has orders ≥ 2 at 𝓘⁺, ≥ 3− at ι⁺, ≥ ½ at 𝓚⁺, as required. The result has orders 1−, ½−, −3/2, with tame estimates.
4. *At 𝓘⁺.* H1, Proposition 11.15, for the coupled operator: component-wise integration with (1.14), as in 3.2.1. The proof in H1 uses only the triangular form and the exponents of the coefficients.
5. *The scalar equation.* ½□_gψ = f_φ−½(D_g□)(u+D_pg(p′))φ−½□_gφ^{e}′. By Lemma 1.5.3 the second term has orders ≥ (½−)+β+2 at ι⁺ and ≥ κ−3/2 at 𝓚⁺, and orders (𝓔^C+1,4+ε_𝓘) at 𝓘⁺. The third is supported in 𝔱\* ≤ 2. So Proposition 4.3.1 gives the orders of ψ.
6. Lemma 1.5.4 gives (5.2). The term with φ^{e}′ is supported in 𝔱\* ≤ 2, and φ̃ has the exponents of Y at 𝓘⁺. ∎

Now 2κ−3/2 > 5/2 only. So G is in general *not* in 𝓕. (In version 1, β > 7/4 was assumed at this place to have 2κ−3/2 > 4.) The next lemma removes this.

**Lemma 5.2 (first choice of parameters) [PROVED, given H1, Corollary 11.49].** *For each e there is exactly one a = a(e) such that for p′ = (a,e) the solution u of (5.1) has a positive order δ₁ > 0 at 𝓚⁺ and order 1− at ι⁺. The map e ↦ a(e) is affine and bounded. For this choice ψ ∈ Y^∞ and G ∈ 𝓕^∞.*
*Proof.*
1. *What H1 gives.* H1, Corollary 11.49: for sources of the class (11.120), that is f₁+f₂ with f₁ of orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 4−, α_𝓚, f₂ of orders 4+ε_𝓘, 𝓔̃₊+2, α_𝓚, with α_𝓚 ∈ (2,2+ε_𝓚), "there exists a unique" a such that the forward solution of Lu = f−D_pP(a) has neither the boost nor the other nondecaying terms, "and therefore" u has orders (⟨𝓔^C⟩,3+ε_𝓘), 1−, α_𝓚−2. In the proof of Theorem 11.62, Step 1.1, H1 states this with free parameters e: "consider arbitrary parameters p′^{>0}; these determine p′^{≤0} = p′^{≤0}(f,p′^{>0})", since D_pP(e) is of the class of f₂ (Lemma 11.60). Let a₀(F,e) be this affine map. It is bounded in a fixed norm, uniformly for small U.
2. *Our source.* u solves Lu = (f+G)−D_pP^♯(a,e). f ∈ 𝓕 and G has orders 2β+2 > 4 at ι⁺ and 2κ−3/2 > 5/2 > 2+ε_𝓚 at 𝓚⁺. So f+G is of the class f₁.
3. *Fixed point.* We need a = a₀(f+G_{(a,e)},e). G_{(a,e)} is affine in (a,e), and by (5.2) the part that is linear in a has norm ≤ C‖φ‖. So this is a linear equation on a finite-dimensional space with a small perturbation of the identity. It has exactly one solution. It is affine in e. Conversely, if u has positive order at 𝓚⁺ then it has no nondecaying terms, so a satisfies the equation.
4. *Consequence.* u+D_pg(p′) has orders ≥ 1− at ι⁺ and ≥ 0 at 𝓚⁺. By Lemma 1.5.3 the right side of the scalar equation is in Z^∞ (with support by Lemma 5.1.1). Proposition 4.3.2 gives ψ ∈ Y^∞. Lemma 1.5.1 gives G ∈ 𝓕^∞. ∎

**Theorem 5.3 (coupled linear problem) [PROVED, given H1 and H2].** *Let U and φ̃ be small in a fixed high norm. For all (f,f_φ) ∈ 𝓕^∞×Z^∞ there are U′ ∈ 𝔇^∞ and ψ ∈ Y^∞ with D𝒫_{(U,φ̃)}(U′,ψ) = (f,f_φ), and tame estimates*
*‖(U′,ψ)‖_k ≤ C_k( ‖(f,f_φ)‖_{k+d}+‖(U,φ̃)‖_{k+d}‖(f,f_φ)‖_d ).*
*Proof.*
1. *Second choice of parameters.* For e let u_e, ψ_e, G_e ∈ 𝓕^∞ be the solution of (5.1) with p′ = (a(e),e). H1, Corollary 11.69 (with Theorem 11.62): for each F ∈ 𝓕^∞ there is a unique p_H(F) = (a_H(F),e_H(F)) for which the forward solution of Lu = F−D_pP^♯(p_H(F)) has the form u = h_rem(q′)+h′. p_H is linear and bounded in a fixed norm, uniformly for small U. We need
- (5.3) (a(e),e) = p_H(f+G_e).

 First solve e = e_H(f+G_e). G_e is affine in e, and its linear part is ≤ C‖φ‖. So there is exactly one solution e. For it, let u¹ be the forward solution of Lu = (f+G_e)−D_pP^♯(p_H(f+G_e)). It has order 2+ε_𝓚 > 0 at 𝓚⁺. Its parameters are (a_H,e) with the same e. By the uniqueness in Lemma 5.2.1, a_H = a₀(f+G_e,e) = a(e). So (5.3) holds and u¹ = u_e.
2. *The metric.* So u_e = h_rem(q′)+h′, and (h′,p′,q′) is the solution of H1, Corollary 11.69, for the source F = f+G_e. H1, Theorem 12.8, and Remark 12.9 (the particular solution constructed by Corollary 11.69 is of the form D_UΦ(U′); the same for Ψ) give U′ ∈ 𝔇^∞ with D_UΨ(U′) = (h′,p′,q′). So DP^♯(D_UΨ(U′)) = f+G_e. This is the first component, by (1.8) and (5.2).
3. *The scalar field.* ψ = ψ_e ∈ Y^∞ satisfies the second component with g′ = u_e+D_pg(p′) = D_Ug(U′).
4. *Tame estimates.* H2, Theorem 11.1, H1, Corollary 11.69 and Theorem 12.8, Proposition 4.3, and product estimates. The number of steps is fixed. ∎

*Why no infinite iteration with loss of derivatives occurs.* If one solves the metric equation with G as a perturbation and repeats, each step loses d derivatives. Here G is computed from the solution of the coupled equation (5.1), which H2 treats as one operator. Only finite-dimensional equations are solved by perturbation.

---

# 6. The range 1 < Re z ≤ 3/2 [PROOF OUTLINED]

**Where the proof above stops.** Let 1 < β < z\* ≤ 3/2. Lemmas 4.1 to 5.1 hold. In Lemma 5.2, items 1 to 3 hold, since they need only 2β+2 > 4, κ > 2, and 2κ−3/2 > 2+ε_𝓚. So ψ ∈ Y^∞. **First line that fails:** "G ∈ 𝓕^∞", because G has the order 2β+2 ≤ 5 at ι⁺ and 𝓕 demands 5+ε₊. The order at 𝓚⁺ is sufficient (2κ > 4+ε_𝓚).

**How it closes.** One needs the expansion of φ at ι⁺ up to an order ā with ā+β+2 > 5+ε₊, so ā ∈ (3−β,2). This range is below 2, and this makes it simple.
1. *Expansion of φ.* A term t\*^{−z}(log t\*)^ju(R,ω), z ∈ 𝓔^C, Re z ≤ ā, must be a solution of the model operator of Lemma 2.1.5. The coupling (D_g□)(h)φ and □_g−□_{g_b} change the exponent by at least 1−, so they enter at Re ≥ z\*+1− > ā. So **up to order ā the expansion of φ is that of a free wave on Minkowski space.** There are no pure resonances (Lemma 2.1.5). So the terms are parametrized by their coefficients at 𝓘⁺ (z,ω), as in H1, Definition 9.19 and Proposition 9.22, for the scalar operator (S = 0). At R = 0 such a term is t\*^{−z}(c+O(R)). Its constant part belongs to c(t\*), and the rest has order z+1 > κ at 𝓚⁺ (choose κ < z\*+1). New unknowns: finitely many functions on the sphere for each z.
2. *The linear problem.* G now has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), (𝓖+2,5+ε₊), 4+ε_𝓚, with 𝓖 = sums z₁+z₂ of exponents of φ, Re > 2. This is of the form (11.195) of H1, f₁ ∈ (𝓔₊+3,5+ε₊), after 𝓔₊ is enlarged by 𝓖−1 (Re > 1). H1, Theorem 11.62, is stated for this class. So steps 1 of Theorem 5.3 hold.
3. *Approximate solutions.* H1, Theorem 12.3, must be repeated with the additional source −2dφ⊗dφ. Its t\*^{−λ−2} terms, λ = z₁+z₂ ∈ (2,3], are quadratic in the new unknowns. In the construction (H1, Section 12.2.1, Step 2) they are added to f^{(λ₀+2)}. The condition of Lemma 12.2 (order > 4+ε_𝓚 at 𝓚⁺) holds: each factor ∂φ is O(t\*^{−z−1}) as R → 0, so the product is O(t\*^{−λ−2}), λ+2 > 4 (reduce ε_𝓚). Step 1 (λ = 1) does not change. The result is a map Ψ̃(U,φ̃) with P^♯(Ψ̃)−(scalar stress) ∈ 𝓕.
4. *Surjectivity.* Given the solution (h′,p′,q′,ψ) of the linear problem, subtract D_{φ̃}Ψ̃(ψ). The difference solves DP^♯(·) ∈ 𝓕. The proof of H1, Theorem 12.8, uses only this and the index sets (12.34) ("The only properties we need to use are …"). So it gives U′.

*What is not written:* the scalar versions of H1, Section 9.1.3, the estimates of Ψ̃, and the repetition of the proofs of Theorems 12.3 and 12.8 with the extra source. I found no line that fails. With 1–4 Theorem A holds for the exponents of H1.

---

# 7. The theorems

## 7.1 Theorem A
Let b₀ = (𝔪₀,𝔞₀), |𝔞₀| < 𝔪₀, Σ = {t_IVP = 0, r ≥ 𝔪₀} as in H1, Ω = {t_IVP ≥ 0, r ≥ 𝔪₀}. *Data:* smooth (γ,k,φ₀,φ₁) on Σ, φ₁ = νφ, that satisfy
scal_γ−|k|²+(tr k)² = 2(φ₁²+|dφ₀|²), and the momentum constraint with source 2φ₁dφ₀.

**Theorem A [PROVED, given the statements of H1 and H2 in Section 10].** *Let ε₀ > 0 and let 𝓔₀ be an index set with min Re 𝓔₀ > 3/2 and j𝓔₀ ⊂ 𝓔₀ (𝓔₀ = ∅ is permitted). Let 3/2 < β < min(2,min Re 𝓔₀). There are d, ε > 0 such that the following holds. Let b₁ be Kerr parameters with |b₁−b₀| < ε and*
- *(7.1) γ−γ_{b₁}, φ₀ ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₁}, φ₁ ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}, with norms < ε for d derivatives.*

*(Finite sums of r^{−z}(log r)^m a(ω), Re z > 3/2, plus O(r^{−3−ε₀}), and one power more for k and φ₁.) Then there are b near b₀, a small boost s, a metric g, and a function φ on φ_s(Ω) with*
1. *Ric(g) = 2dφ⊗dφ, □_gφ = 0, with the given data (moved by the boost φ_s) on φ_s(Σ);*
2. *g−g_b = O(t\*^{−2−ε_𝓚}) for bounded r, O(r^{−1}(t\*/r)^{−2−ε_𝓚}) for r ≤ t\*/4, O(t\*^{−1}log t\*) in between, O(r^{−1}) for r ≥ 3t\*/4, with derivatives along t\*∂_{t\*} and r∂_x;*
3. *|φ| ≤ C r^{−1}(1+t\*)^{−(β−1)} for r ≥ t\*/4, |φ| ≤ Ct\*^{−β} for r ≤ t\*/4, and |∂φ| ≤ Ct\*^{−κ}, κ > 2, for bounded r; rφ has a limit at null infinity;*
4. *future null infinity is complete, in the sense: future null geodesics that start ingoing at t\* = 1, r = r₁, normalized by g(γ̇,∂_t) = −1, exist in φ_s(Ω) for an affine length ≥ r₁/8, for all large r₁;*
5. *there is a nonempty black hole region, with closed trapped surfaces.*

*Proof.* We may take b₁ = b₀ (H1, Remark 13.2: replace b₀ by b₁ in the proof).
1. *Up to 𝔱\* = 2.* H1, Proposition 5.25 (gauge data) and Theorem 3.2 give the family (h_{−s},φ_{−s}), and local existence gives it for bounded r.
2. *Nash–Moser.* Apply the theorem of Saint-Raymond, as in H1, to 𝒫 from (1.7), from a neighborhood of 0 in 𝔇^∞×Y^∞ to 𝓕^∞×Z^∞.
 (a) *Mapping.* P^♯(Ψ(U)) ∈ 𝓕^∞: H1, Theorem 12.3 and Lemma 12.7, with Lemmas 1.3 and 1.4. The other terms: Lemma 1.5 and the support property in 1.4. The map is C² and tame, by product estimates.
 (b) *Starting error.* 𝒫(0,0) is supported in 7/4 ≤ 𝔱\* ≤ 2 (support property) and small.
 (c) *Right inverse:* Theorem 5.3.
 (d) *Smoothing operators:* on 𝔇 those of H1; on Y separately for c and w, of the same type.
 (e) *Supports:* as in H1. If (f,f_φ), h, φ̃ vanish for 𝔱\* ≤ c ∈ [3/2,7/4], so do h′ and ψ, by finite propagation speed.
 So there is (U,φ̃) with 𝒫(U,φ̃) = 0.
3. *Constraints.* Lemma 1.1, with η = Υ(g,g⁰)−ϑ_tot−κ for 𝔱\* ≥ 1 and the gauge form of Theorem 3.2 for 𝔱\* ≤ 3/2. So 1 holds.
4. *Rates.* 2: H1. 3: (1.13) and Sobolev embedding.
5. *Null infinity.* (This statement is not in H1.) In the frame ∂_t, ∂_{x^i} the Christoffel symbols satisfy |Γ| ≤ C r^{−2}+C r^{−1}(1+t\*)^{−1} for r ≥ t\*/2: the first term is Kerr, the second is h. The components of h have order 1 at 𝓘⁺ without a logarithm, by the index sets of H1, and each derivative gains a factor (1+t\*)^{−1} or r^{−1}. Let γ start ingoing at r₁. As long as γ̇ is within 1/10 of its initial value and the affine parameter λ ≤ r₁/8, one has r ≥ r₁/2, 1+t\* ≥ 1+cλ, and t\* ≤ r₁/2. So the change of γ̇ is ≤ C∫₀^{r₁/8}(r₁^{−2}+r₁^{−1}(1+cλ)^{−1})dλ ≤ C r₁^{−1}(1+log r₁). For large r₁ this is < 1/10. So γ exists for λ ≤ r₁/8, and r₁/8 → ∞. The bound of Γ is needed for all t\* ≤ r₁/2, so the global solution is used.
6. *Black hole.* Near r = 𝔪₀ the function r is time-like for g_{b₀} and for small perturbations, and decreases along future causal curves (H2, Lemma 5.16(1)). So such curves leave Ω through r = 𝔪₀ and do not reach null infinity. The spheres t\*, r = const there are trapped for g_{b₀}, 𝔞₀ = 0, and for 𝔞₀ ≠ 0 up to a small deformation. This is an open condition uniformly in t\*. ∎

## 7.2 The data space of Theorem B
Fix, in this order: 𝔪₀ > 0; ε₀ > 0 and an index set 𝓔₀ with min Re 𝓔₀ > 3/2, j𝓔₀ ⊂ 𝓔₀. To admit tails of multipole type, let 𝓔₀ contain (2,k) and (3,k) for some k. Then d from Theorem A (applied with 𝓔₀+{(j,l): l ≤ j}, see 7.3.1); then k₀ ≥ d+4; then the reference datum x₀, T, and ε.

*Boosted reference data.* For a small vector v let φ_v be the boost of H1, Lemma 3.17 (the exact Lorentz boost of the coordinates (t,x) near space-like infinity). For Kerr parameters b₁ let (γ_{b₁,v},k_{b₁,v}) be the data that the vacuum metric φ_v\*g_{b₁} induces near infinity on a level set of the Boyer–Lindquist time.

**𝒳** := all smooth solutions (γ,k,φ₀,φ₁) of the constraints on ℝ³ such that for some b₁, v and some R, for r ≥ R,
- (7.2) γ−γ_{b₁,v}, φ₀ ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₁,v}, φ₁ ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}.

*Topology:* x′ is ε-close to x if both are close in H^d on compact sets, and (7.2) holds with |b₁′−b₁|+|v′−v| < ε and differences < ε in the norms with d derivatives.

**What this space is.** v = 0 gives data with total linear momentum zero (k has no r^{−2} term). With v the momentum is free: P ≈ 𝔪₁v. The center of mass and the angular momentum enter at r^{−2} and are free through 𝓔₀ and b₁. *Relative to all asymptotically flat data* 𝒳 is restricted: the r^{−1} part of γ and the r^{−2} part of k must be those of a boosted Kerr metric in the given coordinates, there are no exponents in (1,3/2], and there is an expansion up to O(r^{−3−ε₀}). In the space of all data with differences O(r^{−1−δ}) or O(r^{−3/2−δ}) without expansion, 𝒳 has empty interior. A set that is open in 𝒳 is not open there.

## 7.3 Three lemmas
**Lemma 7.1 (removal of the boost) [PROVED, given H1 Sections 3.4, 5.4, 5.7.1 and Theorem 3.2].** *There are v₀, δ > 0 such that for x ∈ 𝒳 with |v| ≤ v₀ and small differences in (7.2) the development of x contains, for r ≥ R′, the surfaces {t_IVP = T′}, |T′| ≤ T, of coordinates in which the metric is g_{b₁}+h̃ and h̃, φ have small data of the class (7.1) with v = 0 and index set 𝓔₀+{(j,l): l ≤ j}.*
*Proof.* H1, Section 5.7.1, solves the gauge-fixed equation in a cone |𝔱| < δr, r > R, with expansions at I⁰ preserved. Use it with the background g⁰ = φ_v\*g_{b₁}. This is allowed because Ric(g⁰) = 0 and g⁰ has the asymptotics required in H1, Remark 5.20 (which names this case). The scalar field is added as in Theorem 3.2, items 1–3. So g = φ_v\*g_{b₁}+h with h, φ of orders (𝓔₀,3+ε₀) at I⁰, small. Apply (φ_v^{−1})\*. The metric becomes g_{b₁}+(φ_v^{−1})\*h. φ_v is a diffeomorphism of the compactification M, smooth up to I⁰, so it preserves orders and index sets (H1, (3.42) and Section 5.6). For small v₀ the image of the cone contains |t_IVP| ≤ T for r ≥ R′. The passage from 𝔱 to t_IVP = 𝔱+O(log r) adds the logarithms (H1, (5.85b); the same Taylor expansion for φ). ∎

**Lemma 7.2 (the late surface) [PROVED, given WCC_NEAR.md Lemma 3.1].** *Let x₀ be the datum of WCC_NEAR.md, Lemma 3.1, of class C^{k₀} with k₀ large: spherical, regular center, one end, no trapped surface, φ ≠ 0 inside, exactly the static Schwarzschild slice with φ = 0 for r ≥ R₁, development exactly Schwarzschild with φ = 0 on {v ≥ v₁, u ≤ u\*}, u\* > u_H. For large T the surface Σ_T = {t_IVP = T, r ≥ 𝔪₀} lies in this Schwarzschild region.*
*Proof.* t_IVP = t\* for r ≤ 5𝔪₀ and v = t\*+(bounded function of r) there, and v−T is bounded below for all r ≥ 𝔪₀. So v ≥ v₁ on Σ_T for large T. In Kruskal coordinates UV = (1−r/2𝔪₀)e^{r/2𝔪₀} and V = e^{v/4𝔪₀}. On Σ_T∩{𝔪₀ ≤ r ≤ 2𝔪₀}, V → ∞, so U → 0. So u ≤ u\* there for large T. For r > 2𝔪₀, u < u_H. ∎

**Lemma 7.3 (elements of 𝒳 near x₀, and elements without symmetry) [PROVED, given CD, Theorem 6.9 (label `theor:6.9`) and its smooth version, Corollary `C6.11`].** *Each neighborhood of x₀ contains (a) smooth spherical elements of 𝒳, (b) elements of 𝒳 with no symmetry: the only diffeomorphism F with F\*γ = γ and (F\*k,F\*φ₀,F\*φ₁) ∈ {(k,±φ₀,±φ₁),(−k,±φ₀,∓φ₁)} is the identity. These elements are exactly Kerr outside a compact set, with φ = 0 there.*
*Proof.*
1. *(a).* On Σ₀ one has r′ > 0, since Σ₀ lies in the region r_v > 0, r_u < 0. Mollify the free functions φ′, π, k_T of WCC_NEAR.md (1.1), (1.2), keep them zero for r ≥ R₁+1, and solve the two ordinary differential equations from the center (k_s loses one derivative). The result x_s is smooth, spherical, exactly static Schwarzschild for r ≥ R₁+1 with mass near 𝔪₀, and close to x₀ in C^{k₀−2}.
2. *Choice of the scalar field.* |φ₀| of x_s attains its positive maximum on a sphere or at the center (if φ₀ ≡ 0, start with 0). Choose a point p in the ball r < R₁, on that sphere. Add to φ₀, φ₁ small smooth functions with support near p such that: |φ₀| has a unique maximum point p₁; the Hessian of φ₀ at p₁ has three different eigenvalues relative to γ, all nonzero; φ₁(p₁) ≠ 0; and dφ₁(p₁) has a nonzero component along each eigenvector. These conditions are stable under small C² changes of γ.
3. *Constraints on ℝ³.* Keep φ₀, φ₁ fixed and vary (γ,k). In the weighted spaces of WCC_NEAR.md, Lemma 1.2, the linearized constraint map in (γ,k) at x_s is onto: an element λ of the cokernel satisfies the adjoint equations of the variations of γ and k, which express all second derivatives of λ by λ and ∇λ, and it tends to zero at infinity, so λ = 0. (The proof of Lemma 1.2 uses only these equations.) The implicit function theorem gives a solution (γ₁,k₁) near (γ_s,k_s). It is smooth: use a right inverse built from the elliptic variations γ′ = vγ, k′ = 𝕃W and finitely many smooth, compactly supported variations.
4. *Kerr end.* Let R > R₁+2 and 𝒜 = {R ≤ r ≤ 2R}. On 𝒜 the data (γ₁,k₁) are vacuum and close to static Schwarzschild of mass 𝔪. For λ = (𝔪′,𝔞′) ∈ ℝ×ℝ³ near (𝔪,0) let K_λ be the Kerr data on a Boyer–Lindquist slice and x_λ = (1−θ)(γ₁,k₁)+θK_λ, θ a cut-off, 0 near r = R and 1 near r = 2R. CD, Theorem 6.9: there is a small correction y_λ on 𝒜, which extends smoothly by zero across ∂𝒜, such that the constraints of x_λ+y_λ vanish up to an element of a finite-dimensional space that is isomorphic to the kernel 𝒦 of the adjoint linearized constraint map at the Schwarzschild data. 𝒦 corresponds to the Killing fields of Schwarzschild space: the static lapse and three rotations, dimension 4. So one gets a C¹ map p(λ;γ₁,k₁) ∈ ℝ⁴, and p = 0 means that the constraints hold. At (γ₁,k₁) = (γ_s,k_s) and λ = (𝔪,0) one has p = 0. The derivative ∂_λp(λ′) is the pairing of the linearized constraints of θK̇_{λ′} with 𝒦. By partial integration it is the flux of K̇_{λ′} at r = 2R, which is a nonzero multiple of 𝔪′ for the lapse and of 𝔪𝔞′ for the rotations. So it is invertible. The implicit function theorem gives λ near (𝔪,0) with p = 0. The new data are (γ₁,k₁) for r ≤ R and K_λ for r ≥ 2R. They are in 𝒳 with v = 0 and difference zero in (7.2).
5. *No symmetry.* The data are unchanged near p₁. Let F be as in the statement. F preserves |φ₀|, so F(p₁) = p₁. Since φ₀(p₁) ≠ 0 and φ₁(p₁) ≠ 0, the signs in front of φ₀, φ₁ are +, and then k ↦ k. dF(p₁) preserves γ and the Hessian of φ₀. So it is diagonal with entries ±1 in the basis of eigenvectors. It preserves dφ₁(p₁), whose components are not zero. So dF(p₁) = 1 (`check.py` 4). An isometry of a connected Riemannian manifold with F(p₁) = p₁, dF(p₁) = 1 is the identity. ∎

(The linear momentum of the perturbation in item 3 does not have to vanish. The Kerr end in item 4 has v = 0 all the same. There is no contradiction: on a Schwarzschild background with 𝔪 > 0 the translations are not Killing fields, so the momentum of a linear perturbation is not a conserved flux.)

## 7.4 Theorem B
**Theorem B [PROVED, given Theorem A, WCC_NEAR.md Lemma 3.1 (KU method), and CD].** *Let 𝒳 be as in 7.2. There is a nonempty set 𝒰 ⊂ 𝒳, open in 𝒳, such that each x ∈ 𝒰 has these properties.*
1. *x is a smooth, regular, complete, one-ended datum on ℝ³ with φ not identically zero. It contains no closed trapped surface.*
2. *The maximal development contains a nonempty black hole region with closed trapped surfaces, and it is future null geodesically incomplete. The initial surface is in the past of null infinity. So the black hole forms in the evolution.*
3. *Future null infinity is complete (Theorem A.4).*
4. *After a finite time the exterior is defined for all later times. The metric converges to a slowly rotating Kerr metric (moved by a small boost if v ≠ 0), and φ → 0, at the rates of Theorem A.*

*No symmetry is assumed. Metric and scalar field are perturbed independently, inside and outside. 𝒰 is a neighborhood in 𝒳 of smooth spherical data and contains data with no symmetry (Lemma 7.3).*

*Proof.* Let x_s be a smooth element of Lemma 7.3(a) that is so close to x₀ that items 1–3 below work for x_s with a fixed margin. Let 𝒰 be an ε-ball in 𝒳 around x_s.
1. *Near infinity:* Lemma 7.1 gives, for x ∈ 𝒰, the surfaces {t_IVP = T′}, 0 ≤ T′ ≤ T, for r ≥ R′, and data on {t_IVP = T} that are small in the class (7.1) relative to g_{b₁}. T is that of Lemma 7.2.
2. *Compact part:* the region of the development of x₀ between Σ₀ and Σ_T, r ≤ R′+1, is compact. By Cauchy stability x induces on Σ_T, r ≤ R′+1, data that are Cε′-close in H^d to exact Schwarzschild data with φ = 0. (x₀ is only C^{k₀}. d derivatives are stable since k₀ ≥ d+4. The data of x are smooth.) The coordinate change φ_v is close to the identity on compact sets.
3. *Theorem A* with b₀ = (𝔪₀,0) applies to the data on Σ_T, translated in time by the fixed number T. No comparison of decay rates is made: the class at infinity is that of the data.
4. *Same null infinity.* The exterior J⁻(𝓘⁺) near 𝓘⁺ is in the domain of dependence of Σ_T, because Σ_T starts at a trapped sphere and curves through r = 𝔪₀ do not return. So 𝓘⁺ belongs to the development of x.
5. *Black hole:* Theorem A.5. Null energy condition: Ric(L,L) = 2(Lφ)² ≥ 0. Σ₀ is noncompact. So Penrose's theorem gives incompleteness.
6. *Initial surface.* For x₀, Σ₀ ⊂ I⁻(𝓘⁺). For large r this persists. The rest is a compact subset of an open set I⁻(a compact part of the exterior), so it persists for small ε. A closed trapped surface does not meet J⁻(𝓘⁺) when 𝓘⁺ is complete in the sense of Theorem A.4 (focusing along the generators of the boundary of its future; REVIEW_WCC_NEAR.md 3.5). So Σ₀ contains none.
7. φ ≢ 0 is an open condition. ∎

- 7.4.1 *Late in the process.* Σ₀ contains a sphere with r slightly larger than 2𝔪₀. The black hole forms in the evolution, but the initial data are close to its formation.
- 7.4.2 *The decay mismatch of REVIEW_WCC_NEAR.md 4.3* does not occur, by item 3.

---

# 8. Toward all spherical collapse data

Let x₀ be spherical with compactly supported φ and a trapped surface in the development, final mass M_f. Version 1, item 6.4, reported this obstruction: the late initial family is not small, since the tail has size T^{−3} at r ~ T. **This obstruction is an artifact of version 1.**

## 8.1 Which late surface, and which weights
| late surface and norm | size of the initial family | verdict |
|---|---|---|
| space-like, to space-like infinity | the mass changes by a fixed amount across the outgoing radiation | fails for each T |
| 𝔱\* = T, then time translated to 𝔱\* = 1 (version 1) | φ = Dt/(t²−r²)²+… has at t\* = T the coefficients D/(4T²), 0, −D/16, DT/16 of r^{−1},…,r^{−4} (`check.py` 2). The remainder order 3+ε_𝓘 costs T^{ε_𝓘} | not small: the size is between 1 and T^{ε_𝓘} |
| **𝔱\* = T, without translation, weights of H1 on {𝔱\* ≥ T}** | φ ~ T^{−3}Φ(r/t\*) has norm ~T^{β−3} | **small** |
| Bondi–Sachs layer {T ≤ u ≤ T+3} | the same region near 𝓘⁺, other coordinates | no advantage; needs a change of gauge |

The point: Kerr is stationary, and version 1 used this to move the slab to 𝔱\* ≈ 1. But the weights of H1 are not invariant under translation. They are adapted to the scaling (t,r) → (λt,λr), as the tail is. A forward problem with sources in {𝔱\* ≥ T} is a special case of the forward problem in {𝔱\* ≥ 1}.

**Lemma 8.1 [PROVED].** *Let χ_T = χ₋(𝔱\*/T). Suppose that for 𝔱\* ≥ 1 a function φ has orders (𝓔^φ,3+ε_𝓘), β₁, and derivatives of order κ₁ at 𝓚⁺ (class (1.13)) with β₁ > β, κ₁ > κ, and that h = g−g_{M_f} has orders (⟨𝓔^C⟩,3+ε_𝓘), a₁ > 3+ε₊, b₁ > 3+ε_𝓚. Then φ, h cut off to T ≤ 𝔱\* ≤ 2T, and the error terms [P,χ_T]h and [□,χ_T]φ, 2d(χ_Tφ)⊗d(χ_Tφ)−2χ_Tdφ⊗dφ have norms ≤ C T^{−δ₂}, δ₂ > 0, in the spaces of Sections 1–5.*
*Proof.* χ_T is bounded with all b-derivatives, uniformly in T. On the support ρ₊ρ_𝓚 ~ 1/t\* ≤ C/T. If the orders at ι⁺ and 𝓚⁺ are larger than required by at least δ₂, the weight gains (ρ₊ρ_𝓚)^{δ₂} ≤ CT^{−δ₂}; ρ_𝓘 is not affected, since 1/t\* = ρ₊ there. [P,χ_T] contains at least one derivative of χ_T, which gains one order at 𝓚⁺ and is part of the two orders at ι⁺. So [P,χ_T]h has orders a₁+2 > 5+ε₊ and b₁+1 > 4+ε_𝓚. ∎

**The role of dφ.** That only dφ enters the metric equation is not needed for Lemma 8.1. In the translated version it would also help: the stress (∂₁φ)² has on the slab the coefficients T^{−6+j}r^{−2−j} (`check.py` 3), so it is small up to j = 2+ε_𝓘, and φ occurs linearly in its own equation. So even there only products of φ must be small.

**How much decay of x₀ is needed.** β₁ > 3/2 and κ₁ > 2. For the metric, the mass outside u = const is M_f plus ∫_u^∞|∂_uF|², F = O(u^{−(β₁−1)}). So (m−M_f)/r has order 2β₁ > 3 at ι⁺. This is again β₁ > 3/2. The sharp rate t^{−3} is much better than needed.

## 8.2 What remains
**Theorem C [CONDITIONAL on (D), (F), (G), (N); the implication is PROOF OUTLINED].** *Let x₀ be a smooth spherical datum with compactly supported φ, exactly static Schwarzschild outside a compact set, whose development contains a trapped surface. Then a neighborhood of x₀ in 𝒳 has the properties 2–4 of Theorem B (item 1: no trapped surface initially, if x₀ has this property).*
- **(D) Decay of x₀.** *In a gauge as in (G) the solution x₀ has for 𝔱\* ≥ 1 the orders in Lemma 8.1, with d b-derivatives and the expansion at 𝓘⁺ up to the order 3+ε_𝓘.* Known: Dafermos–Rodnianski gr-qc/0309115, for φ and first derivatives (quoted in WCC_NEAR.md 3.4: |rφ| ≤ C u^{−2}, |∂_u(rφ)| ≤ C u^{−3+ε}, |φ|+|∂_vφ| ≤ C v^{−3+ε} on the horizon). These rates are larger than needed. Missing: higher b-derivatives and the expansion. A route: H2, Theorem 11.1, for □_g on the spherical metric, with the metric coefficients obtained from φ by the spherical constraint equations.
- **(F) Stability up to 𝓘⁺ for bounded retarded time.** *Perturbations of size ε in 𝒳 of x₀ stay O_T(ε)-close, in the orders (⟨𝓔^C⟩,3+ε_𝓘), on {𝔱\* ≤ 2T} up to 𝓘⁺.* This is a perturbation of a large solution. For the energy estimate: near 𝓘⁺ the large coefficients enter A strictly below the diagonal, so the scaled inner product in Proposition 3.1 makes them small for each fixed size; for bounded t\* an additional weight e^{−Nx¹} absorbs all other terms. I expect no difficulty, but the background must be in the form of (G) for all t\* ≤ 2T.
- **(G) Gauge.** *The solution near 𝔱\* = T is written as g_{M_f}+h with the gauge condition of H1, for each small boost s, with h in H1's class.* H1 obtains this family only from a Cauchy surface that ends at space-like infinity, where the gauge can be switched on away from 𝓘⁺ (its Section 5.6). Here the surface {𝔱\* = T} meets 𝓘⁺. One needs a hyperboloidal initial value problem for the gauge-fixed equation in the spaces of H1, and gauge data on this surface with the index sets ⟨𝓔^C⟩. The energy identity (3.3) has a positive flux through {𝔱\* = T}, so the estimate is available.
- **(N) Uniformity in T.** *The constants in H1 and Sections 4–5 are uniform in T, if the cut-offs χ_𝓚 and the parameter-dependent terms are switched on at 𝔱\* ≥ 10T in place of 10.* This change is necessary, since for 𝔱\* < T the solution is prescribed. The problem: χ(t\*/T)t\*^{−z}, as an element of a space with expansions, has a remainder of size T^{a−z}. So the norms must be defined relative to the cut-off at T (expansion terms χ(t\*/T)t\*^{−z}). The maps on the parameter space are still close to the identity, because this follows from smallness of (h,p). I did not check each constant.

*Outline of the implication.* Choose T by Lemma 8.1 and (D). By (F) and (G) a perturbation gives a small initial family (h_{−s},φ_{−s}) on T ≤ 𝔱\* ≤ 2T. Then Sections 4, 5 and the Nash–Moser step of Theorem A apply with 𝔱\* ≥ T in place of 𝔱\* ≥ 1, by (N).

## 8.3 What H1 would need to allow
1. An initial family given on a slab {T ≤ 𝔱\* ≤ 2T} that reaches 𝓘⁺, in place of one that comes from space-like infinity. H1's Step 3 uses only such a family. Its construction (G) is the new part.
2. Cut-offs at time T with norms adapted to T (N).
3. No change of the weights and no weaker remainder order.

So the first line that is not proved is now: "the solution near 𝔱\* = T is of the form g_{M_f}+h in the gauge of H1, with h in its class" (G). It is a question of an initial value problem, and not of smallness.

---

# 9. What kind of weak cosmic censorship statement Theorem B is, and is not

**It is:** the conclusion of weak cosmic censorship for an open set of collapse data in a natural but restricted space, with matter, with no symmetry assumed, and with Λ = 0, where null infinity exists. Matter and metric are perturbed together. The set contains data without any symmetry and with nonzero total momentum. Compared with Theorem 3 of WCC_NEAR.md the set has no infinite codimension in its space.

**It is not:**
1. a proof of weak cosmic censorship. The conjecture concerns *generic* data among all asymptotically flat data, also large data and data near the threshold of black hole formation. Theorem B concerns a small neighborhood of special data.
2. a result on the mechanism that prevents naked singularities. The reference solution is exactly Schwarzschild after a finite time, and the rest is stability.
3. open in the usual spaces of asymptotically flat data (7.2).
4. a statement on the interior of the black hole.
5. an unconditional theorem. It rests on unrefereed preprints, and one of them needs the correction 1.3.

I made no new search for prior work, so I make no statement on novelty.

**Comparison with the Λ > 0 statement (BH_SCALAR.md, Theorem 3, with the repairs of REVIEW_BH_SCALAR.md).**

| | Λ > 0 | Λ = 0, this file |
|---|---|---|
| support | **better**: Hintz–Vasy (published), and a published treatment of Einstein–Maxwell by the same method | weaker: recent preprints, one with a gap, and a new argument for the coupling |
| content | weaker: no null infinity, only observers between two horizons | **stronger**: completeness of future null infinity, the whole exterior, all subextremal Kerr metrics in Theorem A |
| data space | **better**: open among constrained data on a compact ball | restricted at infinity (7.2) |
| data without symmetry | outline in the review | proved (Lemma 7.3) |
| decay of φ | exponential | a power |

The Λ > 0 theorem is the better supported one. The Λ = 0 theorem is the only one of the two that speaks about weak cosmic censorship in its usual form.

---

# 10. Inputs

## 10.1 Sources
| source | role | read |
|---|---|---|
| H1 = arXiv:2606.28253v2 | vacuum stability of Kerr | TeX read: Sections 1, 4, 5, 9.1, 11.1–11.3, 12, 13, the proof of Theorem 11.62, all definitions and statements of 11.4–11.7. Statements only: Sections 6–8, 9.2, 10. Unrefereed |
| H2 = arXiv:2606.28008v1 | linear waves on perturbations of Kerr | TeX read: Section 5 (definitions), Theorem 9.36, Theorem 11.1 with proof, Section 12.1, Section 13. Not read: Sections 3, 4, 6–8, 10. Unrefereed |
| Hintz arXiv:2606.27658 | constraint damping, used by H1 | not read |
| Andersson–Häfner–Whiting | mode stability of linearized gravity, used by H1 | not read |
| Shlapentokh-Rothman 2015; Andersson–Ma–Paganini–Whiting 2017; Whiting 1989; Hintz (zero energy) | scalar mode stability, used by H2 | not read |
| KU = arXiv:2211.15742v2 | gluing | statements read earlier (WCC_NEAR.md); the version needed is WCC_NEAR.md, Lemma 3.1 |
| CD = arXiv:gr-qc/0301073v2 | gluing of a Kerr end on an annulus | the statements of Theorem 6.9 and Corollary C6.11 and of Theorem `Tkerrio` read today; proofs not read |
| Saint-Raymond | Nash–Moser theorem | not read; used as in H1 |
| Dafermos–Rodnianski gr-qc/0309115 | only for Section 8 | statement as quoted in WCC_NEAR.md |

## 10.2 Statements of H1 that are used
A reader who accepts these statements for the operator P^♯ of (1.6) can check the implication without H1's proofs.
1. *Exterior:* Lemmas 2.12, 2.23; 3.17, 3.18 (boosts); Corollary 5.10, Proposition 5.11 (structure at 𝓘⁺); Lemma 5.16; Theorems 5.17, 5.21, 5.23 (only their method, Theorem 3.2 here); Remark 5.20; Proposition 5.25; Section 5.7.1.
2. *Stationary operator:* Theorem 10.1 (2-admissibility of L_b, margin 1).
3. *Dynamical operator:* Propositions 11.6, 11.9, Corollary 11.11, Theorem 11.13, Propositions 11.15, 11.17.
4. *Decay:* Corollary 11.49, also with free parameters p^{>0} as in Step 1.1 of the proof of Theorem 11.62; Theorem 11.62; Corollary 11.69. From each: existence, **uniqueness** of the parameters, and boundedness in a fixed norm.
5. *Parametrization:* Definition 12.1, Theorem 12.3, Lemma 12.7, Theorem 12.8 with Remark 12.9.
6. *Final steps:* Remark 13.2 and the proof of Theorem 13.1 (smoothing operators, supports, step 4).

## 10.3 Statements of H2 that are used
Definition 5.18; Remark 5.14; Lemma 5.16; Theorem 9.36, Remark 9.37; Proposition 9.40; Theorem 11.1 with Remark 11.2; Theorem 12.2; Lemmas 3.27, 13.8; Propositions 13.9, 13.11, 13.18; Corollary 13.17; the proof of Theorem 13.21 and Remark 13.22.

## 10.4 Vacuum equation in H1
H1 uses the vacuum equation in these places only: the Bianchi identity (here Lemma 1.1); the early solution (Lemma 1.4); P(g⁰,g⁰) = Ric(g⁰) supported in supp dχ_𝓚, where g⁰ is a vacuum background also here; and D_{g_b}Ric∘δ\* = 0 on the exact Kerr metric. H1 stresses that metrics in the iteration do not satisfy Ric = 0.

---

# 11. Open items, in order of weight
1. **H1 and H2 are unrefereed.** The gap of 1.3 should be confirmed by the author of H1 or a specialist. The repair was checked use by use by two automated readers, not inside each estimate of H1.
2. Exponents 1 < Re z ≤ 3/2: outline, Section 6.
3. Theorem C: (G), (N), (F), (D), Section 8.
4. Data without expansion (O(r^{−1−ε}), O(r^{−3/2−δ})): the obstruction of H1, infinite-dimensional gauge freedom.
5. Data near the threshold of black hole formation, and generic data: not touched.

# 12. What a referee should check first
1. Lemma 5.2 and step 1 of Theorem 5.3: the two-step choice of parameters, and the use of the uniqueness in H1, Corollary 11.49, with free parameters p^{>0}.
2. Lemma 1.4: that H1 uses the vacuum equation of the early solution only for the support property.
3. Lemma 7.3, step 4: that the space of obstructions on the annulus has dimension 4 and that the derivative in (𝔪′,𝔞′) is invertible.
4. Lemma 7.1: boosted background in H1, Section 5.7.1.
5. Lemma 4.2, as before (the referee found it correct).

**Relative confidence, most to least:** the gap 1.2 is real; the repair 1.3 suffices; Theorem B given Theorem A; Theorem A as an implication for Re z > 3/2; the range Re z > 1; Theorem C; all preprint inputs are correct in every statement used.
