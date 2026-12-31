# Stability of black hole exteriors for the Einstein–massless scalar field system with Λ = 0, and open sets of collapse data. Version 3 (2026-12-30)

This text replaces BH_SCALAR_FLAT_V2.md and GAUGE_IVP.md. It is self-contained up to the cited statements of Section 2. It answers REVIEW_BH_SCALAR_FLAT_V2_ASTRA.md ("the report") and REVIEW_GAUGE_IVP.md ("the second report"). Algebra checks: `bh_scalar_flat_v3/check.py`, output `check.log` (seconds, all pass). They test identities and inequalities only, no analytic implication.

**Status words.** *Proved*: the full argument is here, given the cited statements that are named. *Conditional on X*: X is a precisely named statement that is not proved here. *Not resolved*: no proof.

## 0.1 Every item of the two reports

"Report 2.3" means Section 2.3 of the report. "Second 4.2" means Section 4.2 of the second report.

| item | verdict there | what was done | status |
|---|---|---|---|
| Report 2.3: double insertion of the early metric | WRONG | The operator P̂ (3.2) contains no early solution. The early solution enters only through Ψ̂ (6.4). Every later step uses this convention | proved (6.2, 6.7) |
| Report 2.4: early cut-off at null infinity | WRONG | χ₋ is a smooth function on M that depends only on t\* near 𝓘⁺ (1.7). No half-integer exponent occurs | proved (1.7, 5.3) |
| Report 1.5.1: background linear estimate of the modified operator | accepted | H1 Definition 11.3 allows (1,1) in the index set, so H1 Section 11.1–11.3 applies as stated | proved, given H1 (3.4) |
| Report 1.5.2: parameter elimination for the modified operator | GAP | Theorem 3.6, with exact source spaces, no critical weight, and a separate lemma on continuity (3.5) | proved, **conditional on Statement 2.6** |
| Report 1.5.3: parametrization theorem for the modified operator | GAP | Theorem 3.7 (replaces H1 Theorem 12.3) and Theorem 3.8 (replaces H1 Theorem 12.8), with the recursion at each exponent | proved, given the H1 statements 2.3–2.5 on the Minkowski model |
| Report 1.2: universal claim of weak hyperbolicity | repair | The claim is removed. Only the principal symbol is used (3.1) | done |
| Report 1.4, 3.2, 9.4(12): index sets | repair | The false inclusion 2𝓔₀+2 ⊂ 𝓔₀+3 is removed (4.3.1). Closed index sets are defined at each place (3.1, 3.3, 3.7) | proved |
| Report 3.7, 9.4(11): uniqueness of q′ | repair | Only p′ is unique. q′ is a selected, linear, tame choice (3.6) | proved, as 3.6 |
| Report 4.2: exact and indicial zero-energy solutions | repair | Distinguished in 5.5 | done |
| Report 4.4: Lemma 4.1 of V2 | repair | 5.6, with the two-direction integration at 𝓘⁺ and the strong trapping admissibility | proved, given H2 |
| Report 4.5: norm of (c,w) | repair | Lemma 5.1: a linear projection makes c unique | proved |
| Report 4.7: coefficient remainder bound of H2 Definition 5.18 | repair | Written term by term (6.4.1) | proved |
| Report 4.8: tame exterior estimate of high order | GAP | Theorem 4.2: commuted estimate in which the principal part is separated from the high-regularity coefficients; the loss is independent of k | proved |
| Report 4.9: passage to the whole early slab | GAP | Theorem 4.2 holds on {𝔱\* ≤ T′} for each finite T′ | proved |
| Report 4.10: supported spaces, tame inverse, Nash–Moser | GAP | Smoothing operators that do not enlarge supports (6.5). So H2 Theorem 12.4 needs no support condition | proved |
| Report 5.2: gauge data | repair | 4.5.1, with the conversion of the scalar data | proved |
| Report 6.1: affine length | repair | Contained in Theorem 7.1 | proved |
| Report 6.2: completeness in Christodoulou's definition | GAP | Theorem 7.1: both null hypersurfaces are constructed, cut points are excluded, the normalization is his | **proved** |
| Report 6.3: trapped surfaces for all subextremal spins | repair | Lemma 7.3: the spheres t\*, r = const between the horizons are trapped in Kerr; Lemma 7.4 for the development | proved |
| Report 7.1–7.5, 7.10–7.12 | repairs | Section 9 | proved, given Theorem A and the gluing method of KU |
| Report 7.6: global constraint deformation | GAP | Not used any more. Data without symmetry are constructed by a change of the initial surface (9.4), as the report proposes | proved for *data* |
| Absence of Killing fields in the *development* | open there | Not claimed | **not resolved** |
| Report 8.4: Theorem C of V2 | GAP | Replaced by Theorem C (Section 10) | see next rows |
| Report 9.1: pointwise and Sobolev remainders | repair | Only Sobolev spaces are used in the hypotheses | done |
| Report 9.2: which norms decide smallness | repair | 6.7, step 2 | done |
| Report 0.3: reference numbers | – | All numbers are those of the PDF of H1, version 2, and H2, version 1 | done |
| Second 5.1: x₀ need not lie in the data space | failing line | Hypothesis added: static slice near infinity | done |
| Second 3.3: argument inside the horizon | failing step | Replaced (Lemma 10.1, part (b)): the region is described by u, and r ≥ M_f on the whole past of a ray follows without the false monotonicity | proved, given DR and the extension principle |
| Second 4.2: Lemma 6.1.4 | failing step | First application with β′ = β−½ (5.8) | proved |
| Second 2.4: linear theorem for bounded retarded time | repair | Theorems 4.2 and 4.3 (linear, with tame estimates), 4.4 (nonlinear), 10.2 (application) | proved |
| Second 4.4: one smoothing operator for all weights | repair | 6.5 | proved |
| Second 0: marginally outer trapped surfaces | not checked | Not used any more. Replaced by the foliation argument 9.6 | proved |
| Range 1 < Re z ≤ 3/2 | outline | Not claimed | **not resolved** |

## 0.2 Results

1. **Theorem A** (Section 8, final form 12.1). All subextremal Kerr exteriors are stable for Ric(g) = 2dφ⊗dφ, □_gφ = 0, for data with a finite expansion with exponents Re z > 3/2 and a remainder of order 3+ε₀. Null infinity is complete in the sense of Christodoulou. *Proved, given H1, H2, and Statement 2.6.*
2. **Theorem B** (Section 9, 12.2). A nonempty open set, in a stated restricted topology, of regular one-ended data with φ ≠ 0 that contain no closed trapped surface, form a black hole, and have a complete future null infinity. *Proved, given Theorem A and the gluing method of KU.*
3. **Theorem C** (Section 10, 12.3). The same conclusion for a neighborhood of each smooth round datum with compactly supported scalar field that is static near infinity and whose development contains a trapped sphere. *Proved, given Theorem A's inputs, DR, and the extension principle for round solutions.*

**The one condition.** Statement 2.6 says that certain asymptotic statements, which H1 formulates for its own operator, hold for each operator L_{g,g⁰} with g in the class of H1 Definition 11.3. H1 itself writes that this class of operators makes its Theorem 11.12 "immediately applicable as stated" (Remark 11.27). I read the proofs of these statements for the places where the operator enters; the list is in 3.4.2. I did not re-derive their estimates.

## 0.3 Sources

| short name | source | how it was used |
|---|---|---|
| H1 | Hintz, arXiv:2606.28253v2 | retrieved today (TeX and PDF). Read today: Sections 5.4–5.8 (part), 9.1.3, 11.1–11.7, 12, 13.1. Unrefereed |
| H2 | Hintz, arXiv:2606.28008v1 | retrieved today. Read today: Definition 5.18, Remark 5.14 (statement), Theorem 9.36, Theorem 11.1 (statement), Section 12.1–12.2, Section 13.2–13.5 (part). Unrefereed |
| KU | Kehle–Unger, arXiv:2211.15742v2 | retrieved today: Theorem 2A, Corollaries 1 and 2, Remarks 5.2 and 5.3 |
| DR | Dafermos–Rodnianski, gr-qc/0309115 | retrieved today: Theorem 1.1. The decay theorems are used as quoted in GAUGE_IVP.md and confirmed in the second report |
| Chr | Christodoulou, *Class. Quantum Grav.* 16 (1999) A23 | the definition on p. A26, read today |
| Kommemi 1107.0949, with Christodoulou's work cited there | extension principle for round solutions | not read by me; confirmed in the second report |
| Saint-Raymond's theorem | in the form of H2 Theorem 12.4 | statement read |

I made no search for prior work, so I make no statement on novelty.

---

# 1. Notation

**1.1 Conventions.** Signature (−,+,+,+). □_g = −∇^μ∇_μ, 𝖦_gh = h−½g tr_gh, (δ_gh)_μ = −∇^νh_{μν}, δ\*_g = symmetric gradient. The system is

- (1.1) Ric(g) = 2dφ⊗dφ, □_gφ = 0.

Only dφ occurs. φ is normalized by φ → 0 at space-like infinity.

**1.2 The manifold.** M is the compactification of H1 with the boundary hypersurfaces I⁰, 𝓘⁺, ι⁺, 𝓚⁺ and defining functions ρ₀, ρ_𝓘, ρ₊, ρ_𝓚. t\* = t−r. Near 𝓘⁺, x¹ = t\* and x⁰ = t+r up to a logarithm, ∂₀r = −∂₁r = ½(1−2𝔪/r). For t\* ≥ 1 near 𝓘⁺: ρ_𝓘 = t\*/r, ρ₊ = 1/t\*. Near 𝓚⁺: ρ₊ = 1/r, ρ_𝓚 = r/t\*. On (ι⁺)° use R = r/t\*. 𝔱\* is the function of H1 (11.3): 𝔱\* = t\*(1−(t\*/r)^{1/2}) near 𝓘⁺, 𝔱\* ≤ t\*, with space-like level sets. Ω\* = {𝔱\* ≥ 1}. 𝒯\* denotes the scattering cotangent bundle; tensor components refer to the frame dx⁰, dx¹, r·(sphere).

**1.3 Index sets.** An index set 𝓔 ⊂ ℂ×ℕ₀ contains with (z,k) also (z+1,k) and (z,k−1), and has finitely many elements in each half plane Re z < C. We write 𝓔₁+𝓔₂ for the set of sums, j𝓔 for j-fold sums, and "min Re". An order (𝓔,a) means a finite expansion with index set 𝓔 and a remainder of order a. "a−" means "each a′ < a".

**1.4 Spaces.** H_b^k with orders at 𝓘⁺, ι⁺, 𝓚⁺ is the weighted Sobolev space with k derivatives along t\*∂_{t\*}, r∂_x, and an unweighted b-density. The sign • means: supported in Ω\*. At 𝓘⁺ the index sets of H1 are used: 𝓔^C, 𝓔^tot ⊃ (1,0) (H1 Definition 5.3), the collection ⟨𝓔^C⟩, and for sources ⟨𝓔^C+1⟩′ (H1 Definition 5.13: 𝓔^C+1 in all components except (11), and 1+(𝓔^C∪(1,0)∪(1+(1−e^Υ)γ^Υ,0)) in the (11) component). H1 Definition 5.3 gives

- (1.2) j𝓔^tot ⊂ 𝓔^C for j ≥ 2, and 𝓔^C+(𝓔^tot−1) ⊂ 𝓔^C.

**1.5 Constants.** 0 < ε_𝓚 < ε₊ < min(ε_ind,ε_𝓘) as in H1 (11.9). The final source space is

- (1.3) 𝓕^k = H_b^k( (⟨𝓔^C+1⟩′,4+ε_𝓘), 5+ε₊, 4+ε_𝓚 )^•.

**1.6 Data exponents.** 𝓔₀ is an index set with j𝓔₀ ⊂ 𝓔₀ and

- (1.4) min Re 𝓔₀ > 3/2. (𝓔₀ = ∅ is allowed.)

Put z\* = min(2,min Re 𝓔₀) and choose γ^Υ with 1+2γ^Υ < z\*. H1 Theorem 5.21 gives a smallest 𝓔^C (H1 (5.70) and Definition 5.3); its additional elements come from (2,0), from 𝓔₀ (extended union), from j𝓔^tot with j ≥ 2, and from 𝓔^C+(𝓔^tot−1). So **min Re 𝓔^C = z\***.

**1.7 The early cut-off.** Near 𝓘⁺ one has 0 ≤ t\*−𝔱\* = t\*^{3/2}r^{−1/2}. Fix ρ₁ so small that t\*−𝔱\* ≤ 1/16 for t\* ≤ 3, r ≥ 1/ρ₁. Let χ̂ ∈ C^∞(ℝ) be 1 on (−∞,3/2] and 0 on [13/8,∞). Choose χ₋ ∈ C^∞(M) with

- (1.5) χ₋ = χ̂(t\*) for r ≥ 1/ρ₁, χ₋ = 1 on {𝔱\* ≤ 5/4}, χ₋ = 0 on {𝔱\* ≥ 7/4}.

The conditions are compatible: for r ≥ 1/ρ₁, 𝔱\* ≤ 5/4 implies t\* ≤ 21/16 < 3/2, and 𝔱\* ≥ 7/4 implies t\* ≥ 7/4 > 13/8. χ₋ is smooth up to 𝓘⁺. So multiplication by χ₋ maps each space with an expansion at 𝓘⁺ into itself. (The function χ₋(𝔱\*) of V2, and of H1 (12.34), does not have this property: it produces the exponent z+½ from z.)

---

# 2. Cited statements

Numbers are those of the PDF files. Formulas are transcribed from the TeX sources; words in quotation marks are verbatim.

**2.1 (H1 Definition 11.3, Propositions 11.6, 11.8, Corollary 11.10, Theorem 11.12, Proposition 11.14.)** Let 𝓔₊ be an index set with

- (2.1) "(1,0) ∈ 𝓔₊, min Re 𝓔₊ ≥ 1, j𝓔₊ ⊂ 𝓔₊ ∀ j ∈ ℕ" (H1 (11.6)).

Let g⁰ = g_{b₀,b,−s} and g = g⁰+h, where h is small of orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔₊,3+ε₊), 2+ε_𝓚. Let L = L_{g,g⁰} be the linearization of g ↦ Ric(g)−δ\*_{g⁰,E^C}Υ_{E^Υ}(g,g⁰). Then
1. "for all ε > 0, L_{g,g⁰}−L_b" maps orders (⟨𝓔^C⟩,ℓ_𝓘), (𝓔₊,ℓ₊), ℓ_𝓚 to orders (⟨𝓔^C+1⟩′,ℓ_𝓘+1), (2𝓔₊+2,ℓ₊+3−ε), ℓ_𝓚+2+ε_𝓚 (Proposition 11.8, (11.19)).
2. "the operator L_{g,g⁰} … is *admissible (relative to L_b)*" (Corollary 11.10). Remark 11.11: "it would suffice that h ∈ H_b^{k,(⟨𝓔^C⟩,ℓ_𝓘),ℓ₊,ℓ_𝓚} where ℓ_𝓘 < min(2γ^Υ,½), 0 < ℓ₊ < 1, and ℓ_𝓚 > 2."
3. The forward solution of Lu = f with f of orders β_𝓘+1, β₊+2, ½ has orders β_𝓘, β₊−δ, −3/2, with the tame estimate (11.23).
4. If Lu = f, u and f vanish for 𝔱\* ≤ 1, f has 𝓘⁺-order (⟨𝓔^C+1⟩′,ℓ_𝓘+1), and u has some 𝓘⁺-order, then u has 𝓘⁺-order (⟨𝓔^C⟩,ℓ_𝓘) and keeps its ι⁺-order (Proposition 11.14).

**2.2 (H1 Remark 11.27, verbatim.)** "One could alternatively include h^{(−1)}(S) also as a summand in the first argument of Υ_{E^Υ} in (11.83), which would moreover necessitate adding to ϑ^{(−1)}(S) the counterterm D_{g_{b₀},g_{b₀}}Υ_{E^Υ}(h^{(−1)}(S),0). The linearization of the resulting operator in h would be equal to L_{g,g⁰} where g = g⁰+h^{(−1)}(S)+h, and thus Theorem 11.12 would be immediately applicable as stated."

**2.3 (H1 Corollary 9.18.)** L̲ is the Minkowski model operator. Let λ₀ ∈ ℂ, Re λ₀ < ℓ_𝓘, ℓ_𝓚 ∈ (−ε_ind,3+ε_ind) outside a discrete set. For f = Σ_{j≤J}t\*^{−λ₀−2}(log t\*)^jf_j(R,ω) with f_j of orders (⟨𝓔^C+1⟩′,ℓ_𝓘+1), ℓ_𝓚−2 on ι⁺, "[t]here exists a solution of L̲u = f, depending linearly on f, of the form" u = Σ_{j≤J+K}t\*^{−λ₀}(log t\*)^ju_j(R,ω), u_j of orders (⟨𝓔^C⟩,ℓ_𝓘), (𝓔_𝓚,ℓ_𝓚). Here K is the order of the pole of N_{ι⁺}(L̲,λ)^{−1} at λ₀. u has an expansion at R = 0 by the explicit tensors of H1 (9.32).

**2.4 (H1 Definitions 9.16, 9.19, Proposition 9.22.)** Res_{ι⁺}(L̲,𝓔^C,λ) is the space of quasi-homogeneous solutions of L̲u = 0 of degree −λ in the class of 2.3. spec is the discrete set of λ for which it is not zero; 1 ∈ spec, and "1 ≠ λ ∈ spec_{ι⁺}(L̲,𝓔^C) ⟹ Re λ > 1". There is a parametrization (u⁰,f) ↦ Res(L̲,𝓔^C,λ)(u⁰,f) of this space with a continuous right inverse (finite loss of derivatives).

**2.5 (H1 Section 11, algebraic part.)** p denotes the finite-dimensional parameter (12.14), q the tuple (12.15), h_tot(p), ϑ_tot(p), h_{b,rem}(q) the expressions after (12.16). They are linear in p, q. From H1 Lemmas 11.24 and 11.38, Definitions 11.47 and 11.55:
1. h_tot(p) is supported in supp dχ_𝓚 and is polyhomogeneous at ι⁺ with index set (1,1)∪(1+𝓔_ind)∪𝓔̃′₊₊, min Re 𝓔_ind ≥ ε_ind, min Re 𝓔̃′₊₊ ≥ 1+ε_ind.
2. ϑ_tot(p) has ι⁺-index set (2,0)∪(2+𝓔_ind)∪(𝓔̃′₊₊+1) and 𝓚⁺-order > 4. "D_{g⁰}Ric(h)" has no t\*^{−3}log t\* term for each of the terms h of h_tot (H1 (11.80), (11.140), (11.191)).
3. For each parameter p′_j there is a tensor h_b(p′_j) = χ_𝓚·(pure gauge or Kerr tensor), supported in 𝔱\* ≥ 10, that gives the asymptotic term that p′_j removes, with
 - (2.2) L_{b₀}(h_{b₀}(p′_j)) = D_{(0,0,0)}P^{H1}(p′_j) (H1 (11.78b), (11.134b), (11.135b), (11.137), (11.187)–(11.189)).
4. L_b h_{b,rem}(q) has 𝓚⁺-order 4+ε_𝓚 (H1 (11.232)).
5. The operator of H1 (12.16) is
 - (2.3) P^{H1}(h,p,q) = Ric(g)−δ\*_{g⁰,E^C}( Υ_{E^Υ}(g−h_tot(p),g⁰)−ϑ_tot(p) ), g = g⁰+h_tot(p)+h_{b,rem}(q)+h, g⁰ = g_{b₀,b,−s}.

**2.6 Statement (used, not proved here).** *Let 𝓔₊ satisfy (2.1) and let L = L_{g,g⁰} be as in 2.1, with g−g⁰ small in a fixed high norm. Then the following assertions of H1 on forward solutions of Lu = f hold for this L, with bounds that are uniform for small g−g⁰, with a fixed finite loss of derivatives, and in tame form:*
1. *Proposition 11.20 and Proposition 11.30(1): extraction of the coefficient of t\*h_{b,s1} (boost);*
2. *Proposition 11.32, and Proposition 11.34 with (11.117): if the boost coefficient is zero, extraction of the coefficients of t\*⁰ and log t\*;*
3. *Part 1 of the proof of Proposition 11.51 (result (11.178)), and Steps 1.2, 2.A, Part 3, and Part 4 of the proof of Theorem 11.59 (results (11.204), (11.219), (11.222)): if the coefficients of all previous orders vanish, extraction of the coefficients of t\*^{−α}(log t\*)^k, 0 < Re α ≤ 2, the partial expansion at ι⁺ up to the order 3+ε₊, and the decomposition u = χ_𝓚u_exp+ũ with (11.196a–d).*

*Comment.* H1 formulates these assertions for its operator L_{h,p}, whose principal symbol is not scalar if h_tot(p) ≠ 0 (3.1). For p = 0 they are formulated for operators L_{g,g⁰}. Statement 2.6 is the version for all g in the class of 2.1. See 3.4.2 for how the proofs in H1 use the operator.

**2.7 (H1 Theorem 10.1.)** "L_b is 2-admissible with sf-weight α, sf-loss δ, and margin 1", α+3/2 ∈ (0,ε_ind), δ > α+3/2.

**2.8 (H2 Definition 5.18, first condition, verbatim.)** "The principal symbol of P is scalar, and equal to the dual metric function of an asymptotically Kerr metric". The second and third conditions are recalled in 6.4.1.

**2.9 (H2 Theorem 11.1.)** For an admissible P relative to P₀, close to P₀ in a fixed norm, the forward solution of Pu = f exists uniquely, with the tame estimate (11.3), and depends continuously on (P,f). Remark 11.2 extends this to the relaxed admissibility of Remark 5.14.

**2.10 (H2, scalar waves.)** Theorem 12.2 (□_g on subextremal Kerr "is 0-admissible with any sf-weight α_sf ∈ (−3/2,−1/2) and sf-loss 0"; its proof uses scalar mode stability, and the skew-adjoint part at the trapped set is zero), Theorem 9.36 with Remark 9.37 (zero energy operator), Propositions 13.9, 13.11, 13.16, 13.18, Corollary 13.17, Remark 13.22.

**2.11 (H2 Theorem 12.4, Nash–Moser.)** The hypotheses are smoothing operators S_θ with (12.9)–(12.10), a C² map Φ with the bounds (12.11), and a right inverse of Φ′(u) for all small u with the tame bound (12.12). The theorem also has linear subspaces B_η^k ⊂ B^k; "let B_η^k ⊂ B^k be a linear subspace, with B_η^k ⊆ B_{η′}^k when η ≥ η′ and B_0^k = B^k". **The choice B_η^k = B^k, 𝐁_η^k = 𝐁^k for all η is allowed**, and then all conditions on subspaces are empty. Conclusion: if Φ(0) is small in one fixed norm, there is u ∈ B^∞, small in a fixed norm, with Φ(u) = 0.

---

# 3. The metric operator

## 3.1 The principal symbol of H1's operator
Let g′ = g−h_tot(p). The linearization of (2.3) in h has at ξ the principal symbol u ↦ ½g^{−1}(ξ,ξ)u−ξ⊗_sι_{ξ^{♯g}}𝖦_gu+ξ⊗_sι_{ξ^{♯g′}}𝖦_{g′}u. On the 4-dimensional space {ξ⊗_sω} it is ½g′^{−1}(ξ,ξ), and on the quotient it is ½g^{−1}(ξ,ξ). (Direct contraction: ι_{ξ^{♯g}}𝖦_g(ξ⊗_sω) = ½g^{−1}(ξ,ξ)ω.) If h_tot(p) ≠ 0 the two quadratic forms differ in general, and then the symbol is not scalar. The condition 2.8 fails. The same holds for (11.228) and (12.16) of H1. So the sentence after H1 (11.85), that L_{h,s,b} "is thus admissible (i.e., Corollary 11.10 holds verbatim)", does not follow from H2 as it stands. The operator below removes this problem in the way that H1 itself indicates (2.2). No statement on weak hyperbolicity is needed or made.

## 3.2 The modified operator
Put

- (3.1) κ(p) := D₁Υ_{E^Υ}|_{(g_{b₀},g_{b₀})}(h_tot(p)),
- (3.2) P̂(h,p,q) := Ric(g)−δ\*_{g⁰,E^C}( Υ_{E^Υ}(g,g⁰)−ϑ_tot(p)−κ(p) ), g, g⁰ as in (2.3).

**P̂ contains no early solution.** The map P̂ is defined for every small h, also if h does not vanish for 𝔱\* < 1. Put

- (3.3) E := P̂−P^{H1} = −δ\*_{g⁰,E^C}𝒯, 𝒯 := Υ_{E^Υ}(g,g⁰)−Υ_{E^Υ}(g−h_tot(p),g⁰)−κ(p).

**Lemma 3.1 (the additional term) [proved].** *Let h have ι⁺-order (𝓔₊,3+ε₊), and let 𝓚 be an index set with min Re 𝓚 ≥ 1, 𝓚+𝓚 ⊂ 𝓚, that contains 𝓔₊, (1,1), 1+𝓔_ind, and 𝓔̃′₊₊.*
1. *E(h,p,q) is supported in supp dχ_𝓚. This set is disjoint from 𝓘⁺ and 𝓚⁺, and E = 0 for 𝔱\* ≤ 10.*
2. *E has the ι⁺-order (2𝓚+2,6+ε₊−ε) for each ε > 0. All coefficients of its expansion have compact support in (ι⁺)°.*
3. *Let X = (h,p,q), and let X′ = (h′,p′,q′) be such that h′, h_tot(p′), h_{b,rem}(q′), D g⁰(p′) have near supp dχ_𝓚 the ι⁺-order a. Then D_XE(X′) has the ι⁺-order a+3−ε for each ε > 0. The same holds for E(X+X′)−E(X).*
4. *E and all its derivatives vanish at X = 0 to second order: E(0) = 0, D₀E = 0.*
5. *E is a smooth map with tame bounds.*

*Proof.* Υ_{E^Υ}(·,g⁰) is a first-order differential operator in its first argument. In the frame of 𝒯\* near (ι⁺)° it has the form ρ₊·F(G,G⁰,VG,VG⁰), where G, G⁰ are the component matrices, V runs over b-vector fields, and F is a rational function that is linear in (VG,VG⁰,G−G⁰). By the fundamental theorem of calculus
𝒯 = ∫₀¹( D₁Υ|_{(g−(1−τ)h_tot,g⁰)}−D₁Υ|_{(g_{b₀},g_{b₀})} )(h_tot(p))dτ.
The operator in the bracket is ρ₊ times a b-operator of order 1 whose coefficients are smooth functions of the components of g−(1−τ)h_tot−g_{b₀} and g⁰−g_{b₀} and of their first b-derivatives, and vanish if these are zero. These components have the order (𝓚,3+ε₊), since h_{b,rem}(q) also has the ι⁺-order (𝓔₊,3+ε₊) (H1 Remark 11.64), and g⁰−g_{b₀} ∈ ρ₊C^∞.
1: Each term has the factor h_tot(p) or one of its derivatives.
2: h_tot(p) is polyhomogeneous with index set in 𝓚. So the bracket times h_tot has the index set 1+𝓚+𝓚, and the remainder has the order 1+(3+ε₊)+(1−ε), because h_tot = O(ρ₊^{1−ε}). δ\* adds one order. Products of index sets of more factors are in 𝓚+𝓚 since 𝓚 is closed under sums. The support statement follows from 1.
3: Differentiate 𝒯. Each term contains one factor X′-quantity of order a and at least one other factor of order 1−ε: either h_tot(p), or a coefficient difference that multiplies h_tot(p′). The total number of derivatives gives two orders.
4: 𝒯 is a sum of products of h_tot(p) with a factor that vanishes at X = 0.
5: F is smooth, and the Moser estimates H2 Lemma 12.8 apply; for expansions one applies them to each coefficient and to the remainder. ∎

*Remark.* The order 6+ε₊−ε in 2 is larger than 5+ε₊. So a loss of ε, which comes from logarithms, never reaches the weight that is needed in 𝓕. No space with a critical weight and a logarithm is used in the following.

**Lemma 3.2 (what is the same as in H1) [proved].**
1. D_hP̂ = L_{g,g⁰}. Its principal symbol is ½g^{−1}·Id.
2. D_{(0,0,0)}P̂ = D_{(0,0,0)}P^{H1}.
3. P̂ = P^{H1} near 𝓘⁺, near 𝓚⁺, and for 𝔱\* ≤ 10.
4. P̂(0,0,0) = 0, and P̂(g⁰-part only) = Ric(g⁰) is supported in supp dχ_𝓚.

*Proof.* 1: ϑ_tot and κ do not depend on h. The symbol: D_gRic has the symbol ½g^{−1}(ξ,ξ)−ξ⊗_sι𝖦_g, and −δ\*D₁Υ has the symbol +ξ⊗_sι𝖦_g. 2, 3: Lemma 3.1. 4: Ric(g_{b₀}) = 0 and Υ(g⁰,g⁰) = 0. ∎

## 3.3 The linearized operator belongs to the class of H1
**Lemma 3.3 [proved].** *Let 𝓔₊ satisfy (2.1). Let 𝓔₊^♮ be the smallest index set with (2.1) that contains 𝓔₊, (1,1), 1+𝓔_ind, 𝓔̃′₊₊. Then h^♮ := h_tot(p)+h_{b,rem}(q)+h has the orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔₊^♮,3+ε₊), 2+ε_𝓚, and it is small if X is small. So 2.1.1–2.1.4 hold for L = L_{g,g⁰} = L_{g⁰+h^♮,g⁰}, uniformly, with the index set 𝓔₊^♮. The same is true if h contains χ₋h^e with h^e small of order (⟨𝓔^C⟩,3+ε_𝓘) on {𝔱\* ≤ 2}.*

*Proof.* (2.1) allows logarithms: only (1,0) ∈ 𝓔₊, min Re ≥ 1, and closedness are required. (j,j) ∈ 𝓔₊^♮ follows. h_tot vanishes near 𝓘⁺ and 𝓚⁺, h_{b,rem} has 𝓚⁺-order 2+ε_𝓚 (H1 Remark 11.64). By 1.7, χ₋h^e is of the class at 𝓘⁺, and it is supported in bounded t\*. H1 Corollary 11.10 is stated for h in H_b^{k,…}(Ω\*) without a support condition. ∎

## 3.4 Elimination of the parameters
**3.4.1 The linear problem.** Fix a small X = (h,p,q). For a parameter p′ let

- (3.4) M(p′) := D_pP̂(p′)+D_hP̂(h^{(s)}(s′))+m(s′),

where s′ is the boost component of p′, and h^{(s)}(s′), m(s′) come from the early family (Section 6.2): h^{(s)}(s′) is small of order (⟨𝓔^C⟩,3+ε_𝓘), m(s′) is small of order (⟨𝓔^C+1⟩′,4+ε_𝓘), both vanish for 𝔱\* ≥ 7/4, and M(p′) = 0 for 𝔱\* < 1. (In the vacuum case with trivial early family h^{(s)} = m = 0.) δ(X) denotes the size of X and of the early family in a fixed high norm.

**Lemma 3.4 (source terms from parameters) [proved].** *Let p′_j run over the components of p′. With H1's grouping, M(p′_j) = M₁+M₂, with*
- *M₁ of orders (⟨𝓔^C+1⟩′,4+ε_𝓘), (𝓔₊^♮+3,6+ε₊−ε), 4+ε_𝓚 (only for the boost; M₁ is supported away from 𝓚⁺),*
- *M₂ of orders 4+ε_𝓘 (support away from 𝓘⁺), (𝓔̃+2,6+ε₊−ε), 4+ε_𝓚, 𝓔̃ an index set with (1,0) ∈ 𝓔̃ and min Re(𝓔̃∖{(1,0)}) ≥ 1+ε_ind.*

*If p′_j belongs to an ι⁺-exponent (λ,k) with Re λ > 1 (H1 Definitions 11.47, 11.55), then M(p′_j) has the ι⁺-order ((λ+2,k),Re λ+2+ε_ind−ε), and*
- *(3.5) M(p′_j)−L(h_b(p′_j)) has the ι⁺-order Re λ+2+ε_ind−ε and a 𝓚⁺-order of at least min(4+ε_ind−ε, (𝓚⁺-order of h_b(p′_j))+2+ε_𝓚), as in H1 after (11.182).*

*For all j,*
- *(3.6) M(p′_j) = L_b(h_b(p′_j))+E_X(p′_j), ‖E_X(p′_j)‖ ≤ Cδ(X)|p′_j|, in the source space of M₁+M₂ with 6+ε₊−ε replaced by 5+ε₊ and 4+ε_𝓚 kept.*

*Proof.* M(p′) = [D_pP^{H1}(p′)]+D_pE(p′)+D_hP̂(h^{(s)})+m. The first term is described in H1 Lemmas 11.28, 11.41, 11.49, 11.57, 11.65, where g and all other quantities are those of (2.3). *These lemmas are statements on explicit expressions and do not use the principal symbol of the operator.* The second term: Lemma 3.1.3. The ι⁺-order of h_tot(p′_j), Dg⁰(p′_j) is 1 up to a logarithm, so D_pE(p′_j) has index set in 2𝓚+2 (min Re = 4) and remainder order 6+ε₊−ε; for Re λ > 1 it is Re λ+3−ε. So D_pE never changes the leading coefficient and satisfies the bounds for M₂. The absence of a t\*^{−3}log t\* term is 2.5.2, and D_pE does not contribute to it. The 𝓚⁺-order: E = 0 there; for the parameter b it is H1 Lemma 11.65, which uses 2.5.4. The third and fourth terms: 2.1.1 applied near 𝓘⁺, and the choice of h^{(s)}, m; they are supported in bounded t\*, so they are of the type M₁.
(3.5): H1 (11.154) and (11.194), and the bound for D_pE.
(3.6): Both sides are continuous in X as elements of the stated space (the coefficients are smooth functions of finitely many derivatives of g and b; the reduction of the weight from 6+ε₊−ε to 5+ε₊ makes the dependence of the terms t\*^{−z} on X continuous also for the remainders). For X = 0 the difference is zero by (2.2) and Lemma 3.2.2. The dependence on X is Lipschitz since the expressions are smooth in X. ∎

**3.4.2 How H1's proofs use the operator.** I went through the proofs of Propositions 11.20, 11.30(1), 11.32, 11.34, 11.51 (Part 1), and Theorem 11.59 (Steps 1.2, 2.A, Parts 3, 4). L occurs only in these places: (i) the starting estimate, Theorem 11.12; (ii) the rewriting L_bu = f−(L−L_b)u with the orders of (11.19), where H1 allows "additional logarithms in the ι⁺-index set"; (iii) the recovery of the 𝓘⁺-order, Proposition 11.14. All other steps concern L_b, L̲, the resolvent of L_b, and Fourier transforms. By Lemma 3.3, (i)–(iii) hold for L = L_{g,g⁰} with g as in (3.2). This is the reason for Statement 2.6. It remains a statement on the correctness of H1's proofs, which I did not verify in full.

**Lemma 3.5 (continuity of the extraction) [proved, given 2.6].** *Consider one extraction step of Statement 2.6. Let 𝒮 be its source space, V the finite-dimensional space of coefficients, 𝒮₀ ⊂ 𝒮 the subspace of sources for which all previous coefficients vanish, c_L: 𝒮₀ → V the coefficient map, and T_L the forward solution operator into the solution space of the previous step. Then*
- *(3.7) c_L(f) = c_{L_b}( f−(L−L_b)T_Lf ), |c_L(f)−c_{L_b}(f)| ≤ Cδ(X)‖f‖ if the right sides are defined.*

*Moreover c_{L_b}(L_b h_b(p′)) is the component of p′ that belongs to this step.*
*Proof.* u = T_Lf solves L_bu = f−(L−L_b)u and is the forward solution of this equation. So its coefficient is given by the first formula. By 2.1.1 with small coefficients, (L−L_b)T_L: 𝒮₀ → 𝒮 has norm ≤ Cδ(X): the 𝓚⁺-order increases by 2+ε_𝓚, and H1's steps are chosen such that this is sufficient; T_L is bounded, uniformly, by Statement 2.6 for the previous step. No derivative loss matters, since V is finite-dimensional and only a fixed high norm enters. The last claim: h_b(p′) vanishes for 𝔱\* < 10, so it is *the* forward solution with the source L_bh_b(p′), and its expansion is known. ∎

This argument does not use the weak continuity statement of H1 Theorem 11.12. It uses only uniform bounds.

Split p′ = (a,e), a = p′^{≤0} (boost, b′, s₁^{(0)}′, s₁^{(0,1)}′), e = p′^{>0} (all others).

**Theorem 3.6 (elimination) [proved, conditional on Statement 2.6].** *Let X and the early family be small.*
1. *Let α_𝓚 ∈ (2,2+ε_𝓚) and let F = F₁+F₂ be supported in Ω\*, F₁ of orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 4−ε for each ε > 0, α_𝓚, and F₂ of orders 4+ε_𝓘, 𝓔̃+2, α_𝓚, with 𝓔̃ as in 3.4. For each e there is exactly one a = a₀(F,e) such that the forward solution u of*
 - *(3.8) Lu = F−M(a,e)*

 *has a positive order at 𝓚⁺. Then u has the orders (⟨𝓔^C⟩,3+ε_𝓘), 1−, α_𝓚−2. The map a₀ is linear in (F,e) and bounded: |a₀(F,e)| ≤ C(‖F‖_d+|e|).*
2. *Let F ∈ 𝓕^∞. There is exactly one p_H(F) = (a_H(F),e_H(F)) such that the forward solution u of Lu = F−M(p_H(F)) has the 𝓚⁺-order 2+ε_𝓚. It is linear and bounded, |p_H(F)| ≤ C‖F‖_d. One has a_H(F) = a₀(F,e_H(F)).*
3. *There is a linear map F ↦ (h′,q′), with tame bounds and a fixed loss of derivatives, such that u = h_{b,rem}(q′)+h′, where h′ has the orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔̃_♯,3+ε₊), 4+ε_𝓚, q′ is as in H1 Definition 11.63 with 𝓔̃_♯ in place of 𝓔₊, and (1,0) ∈ 𝓔̃_♯, min Re(𝓔̃_♯∖{(1,0)}) > 1.*

*(h′,q′) is a selected decomposition of u. It is not unique: a term of q′ that decays fast can be moved to h′ (H1 Remark 12.9). H1 Corollary 11.66 states uniqueness of q′; that part is not true and is not used.*

*Proof.* **1.** By Lemma 3.4, M(p′) is an admissible source in this item for each p′: the remainders of order 5+ε₊ > 4−ε are put into F₁. Write a = (a₋,a_•), a₋ the boost, a_• the parameters of order 0. *Boost.* c₋(F−M(a,e)) = 0 is the equation c₋(M(a₋)) = c₋(F−M(a_•,e)). By (3.6) and Lemma 3.5, a₋ ↦ c₋(M(a₋)) is Id+O(δ). So there is one solution a₋(F,a_•,e), linear in its arguments, and by (3.6) again its derivative in a_• is O(δ). *Coefficients of order 0.* With this a₋, c_•(F−M(a₋,a_•,e)) is defined, and its derivative in a_• is −(Id+O(δ)). So there is exactly one a_• with value 0. If u has a positive 𝓚⁺-order, all these coefficients vanish, so a is this solution. The orders of u: H1 (11.117).
**2.** Continue with the finitely many coefficients of orders 0 < Re α ≤ 2 in increasing order of decay at 𝓚⁺. Suppose that the parameters p′_{<α} are linear functions of (F,p′_{≥α}) such that all coefficients of order < α vanish, for each F ∈ 𝓕 and each p′_{≥α}. For the parameters of order α consider u_Σ = u+h_b(p′_{=α}). It solves
 L u_Σ = F−M(p′_{<α},p′_{>α})−( M(p′_{=α})−L h_b(p′_{=α}) ).
By (3.5) the last bracket has a larger ι⁺-order than M(p′_{=α}). So the index sets in the extraction step do not grow by more logarithms when the parameters change; this is H1's observation after (11.182). By (3.6) the bracket is O(δ)|p′_{=α}| in the source space, since L_b h_b−L h_b = −(L−L_b)h_b is also O(δ). So the coefficient of u of order α is c(F,p′_{>α})−(Id+O(δ))p′_{=α}, and one can solve for p′_{=α}. The index set of the parameters is finite and is fixed step by step, as in H1 after (11.183): the parameters of order α do not change the index set of the terms of order < α. After finitely many steps all parameters are determined, uniquely, since at each step the vanishing of the coefficient is necessary for the 𝓚⁺-order 2+ε_𝓚. The equality a_H(F) = a₀(F,e_H(F)) is the uniqueness in 1.
**3.** Statement 2.6.3 (Part 4 of the proof of H1 Theorem 11.59) gives u = χ_𝓚u_exp+ũ. The terms of u_exp are the inverse Fourier transforms of explicit linear expressions in F, and D P̂(0,0,q′) = D_hP̂(h_{b,rem}(q′)), so they define q′ linearly. Tameness: H1 Remark 11.13, and D_pP̂, D_hP̂ are applied a fixed number of times. ∎

## 3.5 The parametrization of approximate solutions
𝔇^k is the data space of H1 Definition 12.1, U = (b−b₀,s,s₁^{(0)},(u⁰_λ,f_λ)_λ,s_rem,b_rem,…,h̃). 𝔓, 𝔔 are the spaces of p, q.

**Theorem 3.7 (replaces H1 Theorem 12.3) [proved, given 2.3–2.5].** *There are an index set 𝓔̂₊ with (1,0) ∈ 𝓔̂₊, min Re(𝓔̂₊∖{(1,0)}) > 1, small weights, d ∈ ℕ, and a map Φ̂, C^N for each fixed N, tame, defined for small U ∈ 𝔇^∞, Φ̂(U) = (h,p,q), Φ̂(0) = 0, with h of orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔̂₊,3+ε₊), 4+ε_𝓚, supported in Ω\*, such that*
- *(3.9) P̂(Φ̂(U)) ∈ 𝓕^∞,*

*and such that the properties (1), (2), (3) of H1 Theorem 12.3 hold for Φ̂: the components b−b₀, s, s₁^{(0)} of p are those of U; the conormal parts of q are those of U; a change of h̃ by h̃′ changes h by h̃′; and a change of (u⁰_{λ₀},f_{λ₀}) by (u′⁰,f′) changes h at order t\*^{−λ₀} by u′_{λ₀}−ũ, where u′_{λ₀} = Res(L̲,𝓔^C,λ₀)(u′⁰,f′) and ũ is the t\*^{−λ₀}-part of the change of h_tot(p)+h_{b,rem}(q), while all parameters that enter at lower ι⁺-orders do not change.*

*Proof.* The proof is a recursion on the exponent at ι⁺. Write X_{[i]} = (h_{[i]},p_{[i]},q_{[i]}). Let 𝔉(λ) denote the quasi-homogeneous part of degree −λ−2 of P̂(X_{[i]}) in the expansion at (ι⁺)°.

*Start.* As in H1 Section 12.2.1: h_{[0]} = χ_ιΣ_λu_λ+h̃ with u_λ = Res(L̲,𝓔^C,λ)(u⁰_λ,f_λ), p_{[0]} = (s,b−b₀,s₁^{(0)},0,…), q_{[0]} the "rem" components. By H1 (12.18), P^{H1}(X_{[0]}) has the ι⁺-index set (3,0)∪(3+𝓖), min Re 𝓖 ≥ ε_ind, the 𝓘⁺-order (⟨𝓔^C+1⟩′,4+ε_𝓘), and the 𝓚⁺-order 1−. By Lemma 3.1, E(X_{[0]}) has ι⁺-order 4− and vanishes near 𝓘⁺ and 𝓚⁺. So P̂(X_{[0]}) has the same description.

*Exponent 1.* E does not contribute to 𝔉(1), by Lemma 3.1.2. So 𝔉(1) is the tensor f^{(3,0)} of H1 (12.20), and H1's Step 1 applies word for word: solve N_{ι⁺}(L̲,1)h^{(1,0)} = −f^{(3,0)}; read off from the expansion of u₁+t\*^{−1}h^{(1,0)} at R = 0 the parameters s₁^{(0,1)}, v₁^{(1,0)}, … of p and the t\*^{−1−μ}-coefficients of q. A change of a parameter p_j of this level changes 𝔉(1) by the t\*^{−3}-part of L̲(χ_𝓚δ̲\*ω̲(…)) (H1 (12.22)); here again E is of order 4−. The result X_{[1]} has: the t\*^{−1}-coefficient of h_{[1]} has the order 3+ε_𝓚 at R = 0, and 𝔉(1) = 0. So
- (3.10) P̂(X_{[1]}) has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), (𝓖₁+2,5+ε₊), α₁−, with min Re 𝓖₁ ≥ α₁ := 1+ε_ind.

*Induction hypothesis, for α ∈ [1+ε_ind,3+ε₊).* X_{[i]} is constructed such that
- (a) h_{[i]} = χ_ιΣu_λ+h̃+χ_ιΣ_{λ′}h̃_{λ′}, a finite sum with λ′ = 1 or 1 < Re λ′ < α, h̃_{λ′} quasi-homogeneous of degree −λ′, and each term t\*^{−λ′}(log t\*)^k of h_{[i]} with Re λ′ < α has the 𝓚⁺-order 4+ε_𝓚;
- (b) the components of p_{[i]}, q_{[i]} that contribute to the metric at ι⁺-orders with real part ≥ α, except the conormal ones, are zero;
- (c) P̂(X_{[i]}) has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), (𝓖_i+2,5+ε₊), α′ with min Re 𝓖_i ≥ α and α′ = α− if α < 3, α′ = 4+ε_𝓚 if α ≥ 3.

If α ≥ 3 we stop. Otherwise let λ₀ ∈ π₁𝓖_i with Re λ₀ ∈ [α,α+ε_ind); if there are several such λ₀, treat them one after the other: two terms with Re λ ≥ α interact at order ≥ 2α+2 > α+2+ε_ind.

*Order of 𝔉(λ₀) at R = 0.* Write 𝔉(λ₀) = Σ_jt\*^{−λ₀−2}(log t\*)^jf_j(R,ω). Claim:
- (3.11) f_j has orders (⟨𝓔^C+1⟩′,4+ε_𝓘) at R = ∞ and 4+ε_ind−ε−(Re λ₀+2) at R = 0.

Contributions of P^{H1}: H1 Lemma 12.2, whose proof counts three types of terms: u_{λ₀}, which contributes L̲u_{λ₀} = 0; products of terms with exponent < Re λ₀, each of which has 𝓚⁺-order ≥ 4+ε_𝓚 (by (a)) or is one of the terms h_tot, h_{b,rem}, ϑ_tot; and linear terms of h_tot, ϑ_tot, h_{b,rem}, with 𝓚⁺-order 4+ε_ind−ε after application of the operator. *These arguments use only (a), (b), and 2.5.* Contribution of E: by Lemma 3.1.2 its coefficients have compact support in R ∈ (0,∞). So they satisfy (3.11) trivially.

*Correction.* Apply 2.3 with −𝔉(λ₀), ℓ_𝓚 = 4+ε_ind−2ε−Re λ₀, ℓ_𝓘 = 3+ε_𝓘. It gives h^{(λ₀)} with L̲h^{(λ₀)} = −𝔉(λ₀). The t\*^{−λ₀}-part of h_{[i]}+χ_ιh^{(λ₀)} is Z := u_{λ₀}+h^{(λ₀)} (u_{λ₀} = 0 if λ₀ ∉ spec). It has an expansion at R = 0 by the tensors of H1 (9.32) up to R^{ℓ_𝓚}.
 (i) The terms R^μ(log R)^k with Re(λ₀+μ) ≤ 2 are pure gauge. They are removed by the components of p of the level λ₀: changing such a component by p̃ changes 𝔉(λ₀) by the leading part of L̲(χ_𝓚δ̲\*ω̲(p̃)) and nothing else at this order. Indeed for P^{H1} this is H1 (12.28), and E changes only at orders ≥ Re λ₀+3−ε > Re λ₀+2+ε_ind (Lemma 3.1.3). So h^{(λ₀)} changes by −χ_𝓚δ̲\*ω̲(p̃). Start with the highest power of log t\* and go down.
 (ii) The terms with 2 < Re(λ₀+μ) ≤ 4+ε_𝓚 are put into h_{b,rem} by the corresponding coefficients of q; this subtracts χ_𝓚h̲(…) from the t\*^{−λ₀}-part of h and leaves the total metric unchanged at this order.
 (iii) The other terms already have the 𝓚⁺-order 4+ε_𝓚.
Let p̃, q̃ be these parameters, 𝔉^{new}(λ₀) the new coefficient, and h̃_{λ₀} the solution of 2.3 for −𝔉^{new}(λ₀) minus the part (ii). Put X_{[i+1]} = X_{[i]}+(χ_ιh̃_{λ₀},p̃,q̃). Then the t\*^{−λ₀−2}-part of P̂(X_{[i+1]}) is zero: the linear part at the Minkowski metric is 𝔉^{new}(λ₀)+L̲(…) = 0, and nonlinear terms that contain a new term have orders ≥ Re λ₀+1+2−ε. This last statement holds for P^{H1} because all metric differences have ι⁺-order ≥ 1−, and for E by Lemma 3.1.3. So (a), (b), (c) hold with α+ε_ind. In (c) the index set 𝓖_{i+1} is contained in the index set that 𝓖_i, 𝓚, and the new pairs (λ₀,j) generate by finite sums; each half plane contains finitely many of its elements. The index set of h grows by the finitely many pairs (λ₀,j), j ≤ J+K. *The logarithmic products t\*^{−4}(log t\*)² etc. from E enter 𝓖_i from Re λ = 2 on, and are removed in this step like all other terms.*

*End.* After I ≤ 3/ε_ind+1 steps α ≥ 3. Choose ε₊ so small that no exponent has real part in (3,3+ε₊]. This is possible since the number of steps and all index sets with Re ≤ 3+ε_ind do not depend on ε₊. The 𝓚⁺-order is then 4+ε_𝓚: all terms of h have it, and P̂ = P^{H1} near 𝓚⁺, where 2.5.4 applies. Put Φ̂(U) = X_{[I]}.

*Residual and total index sets.* 𝓔̂₊ is the index set of the component h, that is, of the residual metric. It does not contain (1,1): at Re λ = 1 only u₁ and t\*^{−1}h^{(1,0)} occur. Neither has a logarithm: H1 states before (12.18) that u₁ does not have "any factors of log t\*", and h^{(1,0)} = −N_{ι⁺}(L̲,1)^{−1}f^{(3,0)} depends only on (R,ω) (H1 (12.21)). The logarithmic term t\*^{−1}log t\* of the entire metric is in h_tot(p). For the entire metric use 𝓔̂₊^♮ from Lemma 3.3.

*Smoothness and tameness.* Φ̂ is a composition of finitely many maps: products and smooth functions of the unknowns, extraction of coefficients at ι⁺, the linear maps of 2.3 with a fixed loss of derivatives, and the finite-dimensional linear maps in (i), (ii). *Properties (1)–(3)*: b−b₀, s, s₁^{(0)} are never changed; the corrections are independent of the conormal parts, since these do not enter 𝔉(λ₀), Re λ₀ ≤ 3; the change at order λ₀ is the change of Z minus the terms (i), (ii). ∎

**Theorem 3.8 (replaces H1 Theorem 12.8) [proved, given 2.3–2.5 and Theorem 3.6].** *Let U be small, X = Φ̂(U), possibly plus an early term as in Lemma 3.3. Let (h′,p′,q′) be as in Theorem 3.6.3, that is, D_XP̂(h′,p′,q′) = F ∈ 𝓕^∞ [with M(p′) in place of D_pP̂(p′) if there is an early family]. Then there is U′ ∈ 𝔇^∞, constructed linearly from (h′,p′,q′) with tame bounds, such that D_UΦ̂(U′) = (h′,p′,q′).*

*Proof.* The terms h^{(s)}, m are supported in bounded t\*, so they do not enter the analysis at ι⁺. By (3.9), for every U′
- (3.12) D_XP̂(D_UΦ̂(U′)) ∈ 𝓕^∞.

*Level 1.* The t\*^{−1}- and t\*^{−1}log t\*-parts of h′, h_tot(p′), h_{b,rem}(q′), Dg⁰(p′) enter D_XP̂(h′,p′,q′) at order t\*^{−3}. D_XE(h′,p′,q′) has order ≥ 4− (Lemma 3.1.3 with a = 1−). So the t\*^{−3}-part of the equation is the identity H1 (12.44), L̲(t\*^{−1}h^{(1,0)}+h^{(1)}′)+t\*^{−3}f_{cp}^{(3,0)}(s′,b′,…) = 0, with the same definitions. The t\*^{−3}-part of (3.12) for U′ = (b′,s′,s₁^{(0)}′,0,…,0) is the same identity with the quantities of D_UΦ̂. The difference u₁ is in Res(L̲,𝓔^C,1), so u₁ = Res(L̲,𝓔^C,1)(0,f′₁) by 2.4. By property (3) of Theorem 3.7, (h′,p′,q′)−D_UΦ̂(b′,s′,s₁^{(0)}′,(0,f′₁),0,…) has no term of level 1. By (3.12) it solves an equation of the same form with a new right side in 𝓕^∞.
*Level λ₀.* Suppose that all terms of (h′,p′,q′) of ι⁺-order < Re λ₀ vanish, Re λ₀ ∈ [1+ε_ind,3]. Then D_XP̂(h′,p′,q′) has the t\*^{−λ₀−2}-part L̲(h^{(λ₀)}+h^{(λ₀)}′), as in H1 (12.48): coefficients of D_XP^{H1}−(its Minkowski part) have order ≥ 1−, and D_XE(h′,p′,q′) has order ≥ Re λ₀+3−ε by Lemma 3.1.3. So u_{λ₀} := h^{(λ₀)}+h^{(λ₀)}′ ∈ Res(L̲,𝓔^C,λ₀).
 If λ₀ ∉ spec, then u_{λ₀} = 0. h^{(λ₀)} has the 𝓚⁺-order 4+ε_𝓚, and h^{(λ₀)}′ is a sum of terms with leading powers R^μ, Re(λ₀+μ) < 4+ε_𝓚, with linearly independent coefficients. So both vanish, and with them all parameters of this level.
 If λ₀ ∈ spec, write u_{λ₀} = Res(L̲,𝓔^C,λ₀)(u⁰,f′) by 2.4 and subtract D_UΦ̂(0,0,0,(u⁰,f′),0,…). By property (3) this removes all terms of the level λ₀, up to terms of higher order.
*End.* After finitely many steps p′ = 0, h′ is conormal of ι⁺-order 3+ε₊, and q′ has only conormal components. Then (h′,0,q′) = D_UΦ̂(0,…,0,s′_rem,b′_rem,…,h′) by property (2). U′ is the sum of all subtracted arguments. Each step is linear and tame. ∎

**3.6 Conclusion for the vacuum operator.** Theorems 3.6, 3.7, 3.8 are the versions of H1 Corollary 11.46, Theorem 11.59, Corollary 11.66, Theorem 12.3, and Theorem 12.8 for an operator that satisfies the condition 2.8. The first condition in Section 10.2.2 of the report is met, conditional on Statement 2.6.

---

# 4. Bounded retarded time

This section gives existence and tame estimates on {𝔱\* ≤ T′} for each finite T′, up to 𝓘⁺ and I⁰. It covers small perturbations of Kerr data (Theorem A) and small perturbations of a *large* round solution (Theorem C). H1 Theorem 5.17 refers for the tame estimate to an earlier paper and treats only small perturbations and an exterior domain whose future boundary depends on r₀. I give the proof.

## 4.1 Setting
(𝒟,g⁰,φ⁰) is a background: 𝒟 is a region J⁺(Σ)∩{𝔱 ≤ T′} of a globally hyperbolic manifold, 𝔱 a time function, g⁰ smooth, φ⁰ smooth. (If 𝒟 has an inner boundary {r = const}, it is space-like and is crossed only toward the future.) For large R₁, 𝒟∩{r ≤ R₁} is compact, and for r ≥ R₁ there are coordinates (t\*,r,ω) as in 1.2, Σ = {t\*+r = const}, 𝔱 = 𝔱\* (or 𝔱\* applied to a translated t\*). Orders at I⁰ are written before those at 𝓘⁺. Assume

- (4.1) g⁰−g_𝔪 has the orders ((1,0),∞), (⟨(2,0)⟩₀,∞) for some 𝔪 (H1 Definition 5.4: smooth at 𝓘⁺, exponents ≥ 1 in the (11) and trace-free components and ≥ 2 in the others); φ⁰ has the orders (𝓔₀,∞), ((1,0),∞).

*g⁰−g_𝔪 and φ⁰ need not be small, and g⁰ need not be a vacuum metric.* Examples: φ_s\*g_b (H1 Lemma 3.19), and the metrics of 10.3. For (h,f) put g = g⁰+h, φ = φ⁰+f, and

- (4.2) 𝒬(h,f) := ( Ric(g)−2dφ⊗dφ−δ\*_{g⁰,E^C}Υ_{χ₀E^Υ}(g,g⁰), ½□_gφ ),

where χ₀ ∈ C^∞(M) is 0 near Σ and 1 on {𝔱\* ≥ 1} and near 𝓘⁺. (Such χ₀ exists, H1 (5.76): Σ meets I⁰ away from 𝓘⁺, and {𝔱\* ≥ 1} does not meet I⁰.)

*Spaces.* 𝓔^φ := 𝓔^C∪(1,0). 𝒜^k: pairs (h,f), h of orders (𝓔₀,3+ε₀), (⟨𝓔^C⟩,3+ε_𝓘), f of orders (𝓔₀,3+ε₀), (𝓔^φ,3+ε_𝓘), with k b-derivatives. 𝒮^k: pairs with orders (𝓔₀+2,5+ε₀), (⟨𝓔^C+1⟩′,4+ε_𝓘) and (𝓔₀+2,5+ε₀), (𝓔^C+1,4+ε_𝓘). 𝒞^k: Cauchy data (u₀,u₁) = (u,r∂_tu)|_Σ of order (𝓔₀,3+ε₀).

**The linearization** at (h,f) on the bundle S²𝒯\*⊕ℝ is
- (4.3) 𝓛(u,ψ) = ( L_{g,g⁰}u−4dφ⊗_sdψ, ½□_gψ+½(D_g□)(u)φ ), (D_g□)(u)φ = u^{μν}∇_μ∂_νφ+(∇^μu_{μν}−½∂_νtr_gu)∂^νφ.

(δ\* and 𝒯 of Section 3 do not occur here.)

**Lemma 4.1 (structure) [proved, given H1 Proposition 5.11].** *Order the components as (00),(0a),tr̸,(01),(1a),trace-free,φ,(11). With w = r·(u,ψ),*
- *(4.4) 2r𝓛r^{−1}w = 4∂₀∂₁w+r^{−2}Δ̸w+2r^{−1}A∂₁w+2r^{−1}Bw+𝓡w,*

*where A is lower triangular with constant diagonal entries ≥ 0, B is strictly lower triangular, and, with q := T″−x¹ (T″ such that q ≥ 1 on 𝒟∩{r ≥ R₁}), |V^αA| ≤ C_α, |V^αB| ≤ C_αq^{−1} for V ∈ {r∂₀,q∂₁,∂_ω}. 𝓡 is (rq)^{−1} times an operator of order 2 in the fields r∂₀, q∂₁, (q/r)^{1/2}∂_ω, whose coefficients and their V-derivatives are ≤ C(q/r)^{b₀}, b₀ > 0. The constants depend on finitely many derivatives of (h,f), and high derivatives enter linearly.*

*Proof.* For the block (u,u) this is H1 (5.26b), (5.28)–(5.29), with ρ₀ ~ 1/q, ρ_𝓘 ~ q/r, x_𝓘 = ρ_𝓘^{1/2}, and ρ₀²x_𝓘² ~ (rq)^{−1}. The error coefficients there are in x_𝓘C^∞+H_b^{ℓ₀^♭,2(ℓ_𝓘^♭−1)} with ℓ₀^♭ > 0, ℓ_𝓘^♭ > 1. (In H1 (5.26b) the term r^{−2}Δ̸ belongs to 2L, as in H1 (11.17b). Only its sign is used.) A_h, B_h contain ∂₁(rh_{…}), ∂₁²(rh_{…}) = O(q^{−1}), O(q^{−2}). New entries: −4∂₁φ∂₁ψ in the (11) row, 2∂₁(rφ)∂₁u₀₀+2∂₁²(rφ)u₀₀ in the φ row:
- (4.5) A_{11,φ} = −4∂₁(rφ), A_{φ,00} = 2∂₁(rφ), B_{φ,00} = 2∂₁²(rφ), A_{φφ} = 0.

They are strictly lower triangular in the given order. All other coupling terms contain ∂₀ or r^{−1}∂_ω at least once, or a component of u other than u₀₀ with one more such derivative or a Christoffel symbol; in the fields r∂₀, q∂₁, (q/r)^{1/2}∂_ω this is a factor (q/r)^{1/2} at least. The components are sections of bundles over 𝕊²; a change of the connection changes the operator only in 𝓡. ∎

## 4.2 The energy estimate at all orders
For α₀ > 1 and η ∈ (0,1) let ‖u‖_{k;α₀} be the norm of H_b^k(𝒟) with weights ρ₀^{α₀}ρ_𝓘^{1−η/2}, and ‖F‖′_{k;α₀} that with ρ₀^{α₀+2}ρ_𝓘^{2−η/2}.

**Theorem 4.2 [proved].** *Let K₀ < ∞. There is d₀, and for each k a constant C_k, such that for all small (h,f) ∈ 𝒜^∞ (small in 𝒜^{d₀}, relative to the fixed background, so that the level sets of 𝔱 and Σ stay space-like) each solution of 𝓛(u,ψ) = F with Cauchy data (u₀,u₁) satisfies*
- *(4.6) ‖(u,ψ)‖_{k;α₀} ≤ C_k( ‖F‖′_{k;α₀}+‖(u₀,u₁)‖_{H_b^{k+1,α₀}}+‖(h,f)‖_{𝒜^{k+d₀}}(‖F‖′_{d₀;α₀}+‖(u₀,u₁)‖_{H_b^{d₀+1,α₀}}) ).*

*C_k depends on k, T′, α₀, η, and the background. The loss d₀ does not depend on k.*

*Proof.* For c ∈ (0,c₀] split 𝒟 = I_c∪N_c, N_c = {q ≤ cr, r ≥ R₁}, I_c = closure of the rest. On I_c, for large r, t\*+r ≤ (1−c)r+T″. So the common boundary S_c = {q = cr} is space-like, and I_c contains the past in 𝒟 of each of its points.

**Step 1: I_c, each k, each c.** Choose a time function σ ∈ [0,1] on I_c with space-like level sets, Σ = {σ = 0}, that for large r is (t\*+r+const)/((1−c)r+T″). In the coordinates (σ,1/r,ω) the operator r²𝓛 is a hyperbolic b-operator with bounded coefficients, uniformly as r → ∞. Let 𝖤_k(σ)² be the sum of the L²-norms (weight r^{α₀}, b-density) of V^αu, ∂_σV^αu, |α| ≤ k, V ∈ {r∂_r,∂_ω, and in the compact part a frame}, over the level set. The energy identity gives
 d𝖤_k/dσ ≤ C𝖤_k+C‖r²F‖_{k}+C‖[r²𝓛,V^k]u‖.
In the commutator let a be a coefficient. The terms (Va)∂²V^{k−1}u are of top order; they are bounded by k·sup|Va|·𝖤_k. *They are not small and need not be*: they go into the Gronwall constant, which may depend on k, c, and T′. The other terms are bounded by the Moser estimate Σ_{2≤j≤k}‖(V^ja)∂²V^{k−j}u‖ ≤ C_k( ‖a‖_{C_b^2}‖∂²u‖_{k−2}+‖a‖_{H_b^{k}}sup|∂²u| ), where sup|∂²u| ≤ C𝖤_{d₀}. ∂_σ²u is expressed by the equation. Gronwall's inequality, first for k ≤ d₀ and then for all k, gives (4.6) on I_c and the same bound for the energy flux of V^αu, |α| ≤ k, through S_c.

**Step 2: N_c, k = 0.** Let α = α₀−½ > ½, s = 2α+η > 1,
 a = q^sr^{−η}, b = νar/q, W = a∂₁+b∂₀, ϖ = a/(rq²), Zw = (r∂₀w,q∂₁w,(q/r)^{1/2}∂_ωw).
On the fiber use the inner product Σ_jϑ^{2j}w_jv_j, j the number of the component. For flat r (`check.py` 2; the factors 1−2𝔪/r go into 𝓡)
- (4.7) 2⟨4∂₀∂₁w+r^{−2}Δ̸w,Ww⟩ = div J+K, J⁰ = 4a|∂₁w|²+br^{−2}|∂_ωw|², J¹ = 4b|∂₀w|²+ar^{−2}|∂_ωw|²,
 K = 2ηϖ|q∂₁w|²+(4(s−1)+2(1−η)q/r)νϖ|r∂₀w|²+( s−(1+η/2)q/r+ν(1+η)/2 )ϖ(q/r)|∂_ωw|².

So K ≥ 2ηϖ|q∂₁w|²+4(s−1)νϖ|r∂₀w|²+½ϖ|(q/r)^{1/2}∂_ωw|² for c ≤ ½. Integration of ∂₁(q^{s−1}r^{−1−η}|w|²) gives, since s > 1 and q/r ≤ c is small,
- (4.8) ∫ϖ|w|² ≤ C_s∫ϖ|q∂₁w|²+(flux through S_c), and the term on the future boundary has the good sign.

The constants are now chosen in this order.
 (i) *ϑ.* 2r^{−1}⟨A∂₁w,2a∂₁w⟩ ≥ −Cϑϖ|q∂₁w|², since the diagonal of A is ≥ 0 and an entry (i,j), i > j, gets the factor ϑ^{i−j}. 2r^{−1}⟨Bw,2a∂₁w⟩ ≤ Cϑϖ|w||q∂₁w|, since |B| ≤ C/q and B is strictly lower triangular. With (4.8) both are ≤ ¼ηϖ|q∂₁w|² after integration for small ϑ, **for each size of A and B**.
 (ii) *ν.* 2r^{−1}⟨A∂₁w,2b∂₀w⟩ ≤ C_ϑνϖ|q∂₁w||r∂₀w| ≤ ¼ηϖ|q∂₁w|²+C_ϑη^{−1}ν²ϖ|r∂₀w|². The last term is ≤ (s−1)νϖ|r∂₀w|² for small ν. The same for B with (4.8).
 (iii) *c.* Replace the flat current by J^i = −2G^{ij}⟨∂_jw,Ww⟩+W^iG(dw,dw) for the exact dual metric G. The fluxes through S_c and {𝔱 = T′} are ≥ 0 resp. known, because W is time-like: g(W,W) = −ab(1+O(c^{b₀}))+a²O(1/r) < 0. The change of the bulk term and all terms from 𝓡 are ≤ C_{ϑ,ν}c^{b₀}ϖ(|Zw|²+|w|²). They are absorbed for small c. This c = c(0) depends only on the bounds in Lemma 4.1 with one derivative.
 (iv) *Source.* 2|⟨2rF,Ww⟩| ≤ ϖ(δ|Zw|²+Cδ^{−1}(rq)²|rF|²).
Since dx⁰dx¹ ~ rq·(b-density) and w = ru, ϖ|w|²dx⁰dx¹dω ~ |ρ₀^{−α₀}ρ_𝓘^{−1+η/2}u|²·(b-density) and ϖ(rq)²|rF|²dx⁰dx¹dω ~ |ρ₀^{−α₀−2}ρ_𝓘^{−2+η/2}F|²·(b-density). This is (4.6) for k = 0.

**Step 3: N_c, higher orders.** The fields r∂₀, q∂₁, ∂_ω (rotations) span the b-vector fields on N_c. For P_A = 4∂₀∂₁+r^{−2}Δ̸+2r^{−1}A∂₁ (`check.py` 3, A constant):
- (4.9) [P_A,r∂₀] = ½P_A+½r^{−2}Δ̸−2∂₀²−r^{−1}A∂₀, [P_A,q∂₁] = −P_A+(1−q/r)r^{−2}Δ̸−qr^{−2}A∂₁.

Let |α| = k and apply Step 2 to V^αw. The function 𝒫V^αw−V^α(𝒫w), 𝒫 = 2r𝓛r^{−1}, consists of the following terms. I list rq times each of them.
 1. Multiples of V^β(𝒫w), |β| ≤ k: sources.
 2. From (4.9): rq·r^{−2}Δ̸V^βw = (q/r)^{1/2}·((q/r)^{1/2}∂_ω)∂_ωV^βw, rq∂₀²V^βw = (q/r)((r∂₀)²−½r∂₀)V^βw, and similar, |β| = k−1. They are ≤ C_kc^{1/2}Σ_{|γ|≤k}|ZV^γw|.
 3. Derivatives of A and B: rq·r^{−1}(V^jA)∂₁V^{k−j}w = (V^jA)·q∂₁V^{k−j}w, j ≥ 1. This contains Z of at most k−1 derivatives. **It is of lower order, and its coefficient may be large.** Similarly for B.
 4. Derivatives of the coefficients e of 𝓡, one derivative on e: (Ve)Z′Z″V^{k−1}w, Z′, Z″ ∈ {r∂₀,q∂₁,(q/r)^{1/2}∂_ω}. Since Z″V^{k−1} is a combination of V^γ, |γ| ≤ k, with bounded coefficients, this is ≤ C_kc^{b₀}Σ_{|γ|≤k}|ZV^γw|. **It is of top order. It is absorbed because c may depend on k**, not by interpolation.
 5. More derivatives on coefficients: Moser estimates in the weighted b-Sobolev spaces on N_c: ≤ C_k(‖(h,f)‖_{𝒜^{d₀}}Σ_{|γ|≤k−1}‖ZV^γw‖+‖(h,f)‖_{𝒜^{k+d₀}}sup-norms of ≤ d₀/2 derivatives of w).
Choose c = c(k) so small that the terms 2 and 4 are absorbed by the bulk term of Step 2 for V^αw, |α| = k. The terms 3 and 5 are bounded by the estimate of order k−1 and the low-order estimate. The flux through S_{c(k)} is bounded by Step 1 with c = c(k). Induction on k gives (4.6). The number of derivatives of (h,f) that enter with the highest order is k plus a constant from Sobolev embedding, so d₀ does not depend on k. ∎

*Remark.* The two places where a weak argument would fail are 2(i) and 3.4. In 2(i) a large background is allowed because A and B are triangular. In 3.4 one needs either smallness that depends on k, or the gain c^{b₀}. Here the smallness assumption on (h,f) and all domains are fixed; only the splitting of 𝒟 depends on k.

## 4.3 Expansions
**Theorem 4.3 (linear problem in the spaces with expansions) [proved].** *Under the assumptions of Theorem 4.2, the solution of 𝓛(u,ψ) = F ∈ 𝒮^∞ with data in 𝒞^∞ is in 𝒜^∞, and*
 ‖(u,ψ)‖_{𝒜^k} ≤ C_k( ‖F‖_{𝒮^{k+d}}+‖data‖_{𝒞^{k+d}}+‖(h,f)‖_{𝒜^{k+d}}(‖F‖_{𝒮^d}+‖data‖_{𝒞^d}) ).

*Proof.* **4.3.1 At I⁰.** Fix α₀ with 1 < α₀ < min(min Re 𝓔₀,3+ε₀). Theorem 4.2 gives order α₀ at I⁰. Let L_∞ be the operator 𝓛 for the Minkowski metric and φ = 0. ρ₀^{−2}L_∞ commutes with ρ₀∂_{ρ₀} (dilations), in coordinates in which the other variables are t/r, ω. By (4.1) and the definition of 𝒜, ρ₀^{−2}(𝓛−L_∞) has coefficients with the I⁰-order ((1,0)∪𝓔₀,3+ε₀). So it maps the order (𝓔₀,α₀) to ((𝓔₀+1)∪2𝓔₀,α₀+1) ⊂ (𝓔₀,α₀+1), because index sets are closed under +1 and 2𝓔₀ ⊂ 𝓔₀. Put 𝓡₀ = Π(ρ₀∂_{ρ₀}−z)^{m_z}, the product over the finitely many z ∈ π₁𝓔₀ with Re z ≤ α₀+1, with m_z = 1+max{k: (z,k) ∈ 𝓔₀}. 𝓡₀ removes all these terms from the source, from the data, and from (𝓛−L_∞)(u,ψ). So L_∞𝓡₀(u,ψ) has the order min(α₀+1,3+ε₀)+2, with data of order min(α₀+1,3+ε₀). Theorem 4.2 for L_∞ gives this order for 𝓡₀(u,ψ), and H1 Lemma 2.11 gives the expansion of (u,ψ). Repeat.

*This replaces the inclusion 2𝓔₀+2 ⊂ 𝓔₀+3, used in V2 and also in H1 after (5.59). It is false in general: if 𝓔₀ is generated by 1.6, then 3.2 ∈ 2𝓔₀, but 2.2 ∉ 𝓔₀* (`check.py` 8).

**4.3.2 At 𝓘⁺.** Near 𝓘⁺ write ρ₀^{−2}ρ_𝓘^{−1}𝓛 = −(ρ_𝓘∂_{ρ_𝓘}−(1+A))(ρ₀∂_{ρ₀}−ρ_𝓘∂_{ρ_𝓘})+ρ₀^{−1}B+𝓛̃, where the coefficients of 𝓛̃ ∈ Diff_b² have positive 𝓘⁺-order min Re 𝓔^C−1 (H1 (5.26a) and Lemma 4.1). Take the equations in the order of the components of Lemma 4.1. For each component integrate first ρ_𝓘∂_{ρ_𝓘}−(1+A_{jj}) (H1 Lemma 2.12), then ρ₀∂_{ρ₀}−ρ_𝓘∂_{ρ_𝓘} from S_c toward 𝓘⁺ (H1 Lemma 2.23; the range of integration in t\* is bounded above, so no weight at late times occurs). Each round improves the remainder at 𝓘⁺ by a fixed amount. The exponents: for the metric components see H1, proof of Theorem 5.21, Step 2, and H1 (5.70). For ψ: the right side contains A_{φ,00}, B_{φ,00} times u₀₀, with exponents in (𝓔^φ−1)+𝓔^C ⊂ 𝓔^C, and F_φ/(ρ₀²ρ_𝓘) with exponents in 𝓔^C. The root 1 of ρ_𝓘∂_{ρ_𝓘}−1 gives the term ρ_𝓘¹. So ψ has the index set 𝓔^φ. For u₁₁: the new term is −4∂₁(rφ)∂₁ψ, with exponents in 2𝓔^φ−1 ⊂ (1,0)∪𝓔^C, as the term with the trace-free part in H1. The remainder order 3+ε_𝓘 is reached since 3+ε_𝓘 < 3+ε₀ and 1+(1−e^C)(1−v^C)γ^C > 3+ε_𝓘 (H1 Theorem 5.21).
Each step uses a fixed number of derivatives, and products are estimated by H2 Lemma 12.8. So the estimate is tame. ∎

## 4.4 The nonlinear problem
**Theorem 4.4 [proved].** *Let (𝒟,g⁰,φ⁰) be as in 4.1. For each k there are d (not dependent on the background if the background varies in a set in which the constants of Theorem 4.2 are bounded for finitely many k), ε, and C such that the following holds. If 𝒬(0,0) ∈ 𝒮^∞ and data (h₀,h₁,f₀,f₁) ∈ 𝒞^∞ have norms < ε′ ≤ ε in 𝒮^d, 𝒞^d, there is exactly one solution (h,f) ∈ 𝒜^∞ of 𝒬(h,f) = 0 on 𝒟 with these data that is small in 𝒜^k, and its norm in 𝒜^k is ≤ Cε′. If the background and the data depend smoothly on a parameter, so does the solution.*

*Proof.* Apply H2 Theorem 12.4 to Φ(h,f) = (𝒬(h,f), traces of (h,f)−data), B^k = 𝒜^k, 𝐁^k = 𝒮^k⊕𝒞^k, with trivial subspaces B_η^k = B^k. *Mapping:* 𝒬(h,f)−𝒬(0,0) = ∫₀¹𝓛_{(τh,τf)}(h,f)dτ, and 𝓛 maps 𝒜 to 𝒮: for L this is H1 Proposition 5.14; for the scalar terms Lemma 5.3 below (its part at 𝓘⁺). At I⁰ products have exponents in 2𝓔₀+2 ⊂ 𝓔₀+2. Tame bounds: H2 Lemma 12.8. *Right inverse:* Theorem 4.3. *Smoothing operators:* extend a function across Σ and {𝔱 = T′} by an operator of Seeley type that acts in the variable transversal to these surfaces; it preserves expansions at I⁰ and 𝓘⁺. Then convolve in the coordinates (log ρ₀,log ρ_𝓘,ω), resp. in standard charts in the compact part, with the kernels of H2, Step 1 of the proof of Proposition 12.6. On ρ_𝓘^z(log ρ_𝓘)^jc(ρ₀,ω) such a convolution acts within the same finite-dimensional space of exponents, and the numerical factors are 1+O(θ^{−N}) for each N. So the smoothing estimates hold in 𝒜^k. *Uniqueness* and *smooth dependence:* the difference of two solutions, and the derivative in a parameter, satisfy linear equations of the type in Theorem 4.3 (H1, proof of Theorem 5.23). ∎

**Corollary 4.5 (constraints and gauge) [proved].** *Let η := Υ_{χ₀E^Υ}(g,g⁰). If 𝒬(h,f) = 0, then δ_g𝖦_gδ\*_{g⁰,E^C}η = 0. If the induced data on Σ satisfy the Einstein–scalar constraints and η = 0 on Σ, then η = 0 and (1.1) holds.*

*Proof.* δ_g𝖦_g(2dφ⊗dφ) = −2(∇²φ)dφ−2∇^νφ∇_νdφ+2∇^νφ∇_νdφ = 2(□_gφ)dφ = 0 (the Hessian is symmetric), and δ_g𝖦_gRic(g) = 0. So the equation for η is a homogeneous linear wave equation. On Σ the constraints are (𝖦_g(Ric(g)−2dφ⊗dφ))(ν,·) = 0, hence (𝖦_gδ\*_{g⁰,E^C}η)(ν,·) = 0. With η = 0 on Σ the tangential derivatives vanish, and this relation gives a vanishing normal derivative. Uniqueness gives η = 0. ∎

## 4.5 Data and boosts for perturbations of Kerr
**4.5.1 Cauchy data.** H1 Proposition 5.25 constructs from (γ,k) the data (h₀,h₁) of order (𝓔₀,3+ε₀) with Υ₀(g,g_{b₀}) = 0 on Σ. The construction is algebraic at each point and does not use the constraints. It holds for each background g⁰. The metric at Σ has the lapse N and shift β of g⁰+h₀. The scalar data are f₀ = φ₀, r∂_tf = r(Nφ₁+β(φ₀)). They have the order (𝓔₀,3+ε₀).

**4.5.2 The family.** Let (γ,k,φ₀,φ₁) be data near those of g_{b₀} as in Theorem A. Theorem 4.4 (g⁰ = g_{b₀}, φ⁰ = 0) gives a solution (g_{b₀}+h,φ) on {𝔱\* ≤ 3}∩{t_IVP ≥ 0}, and near I⁰ also for −r/4 ≤ t_IVP ≤ 0 by Step 1 of Theorem 4.2 for the reversed time. For small s ∈ 𝐒₁ the surface φ_s(Σ) lies in this region. Pull back the Cauchy data of φ_s\*h, φ_s\*φ to Σ and solve (4.2) with g⁰ = φ_s\*g_{b₀}, φ⁰ = 0 on {𝔱\* ≤ 3}. (H1 (5.76)–(5.77): Υ₀ is natural under diffeomorphisms, and χ₀ = 0 near Σ for all small s.) The result is

- (4.10) (h_s,φ_s) ∈ 𝒜^∞, smooth in s, norm ≤ Cε, with Ric(φ_s\*g_{b₀}+h_s) = 2dφ_s⊗dφ_s, □φ_s = 0, Υ_{E^Υ}(φ_s\*g_{b₀}+h_s,φ_s\*g_{b₀}) = 0 on {1 ≤ 𝔱\* ≤ 3},

and near Σ, h_s = φ_s\*h, φ_s = φ∘φ_s. (On {𝔱\* ≥ 1}, χ₀ = 1.) By uniqueness of the maximal development all these solutions are regions of the same development.

---

# 5. The scalar field at late times

## 5.1 Spaces
Fix β with 3/2 < β < z\*, 0 < η₀ < min(⅛(β−1),½(β−3/2)), and

- (5.1) κ := β+1−η₀.

Then κ ∈ (β,β+1), κ > 2, and κ−3/2 = β−½−η₀ ∈ (1,3/2). Reduce η₀, ε_𝓚, ε₊ such that 2κ−3/2 > 2+ε_𝓚, κ > 2+ε_𝓚, 2β+2 > 5+ε₊ (`check.py` 1). These are the only inequalities that couple the weights. The last one is where β > 3/2 is needed.

**A family of remainder orders.** Fix γ₋ ∈ (β,z\*) and a finite set Γ ⊂ [γ₋,3+ε_𝓘] with γ₋, 3+ε_𝓘 ∈ Γ, Γ∩Re π₁𝓔^φ = ∅, such that each gap of Γ contains at most one real part of an exponent and has a length ≤ s₀ (small). For a parameter T ≥ 1 put

- (5.2) a(γ) := ½−(γ−γ₋)/(3+ε_𝓘−γ₋), so a(γ₋) = ½, a(3+ε_𝓘) = −½.

*Space Y.* φ̃ = χ_𝓚c(t\*)+w, supported in Ω\*, c of order β on [1,∞], w of orders (𝓔^φ,3+ε_𝓘), β, κ. For γ ∈ Γ let N_{γ,k}(φ̃) be the norm with remainder order γ in place of 3+ε_𝓘, and

- (5.3) ‖φ̃‖_{Y^k} := max_{γ∈Γ}T^{a(γ)}N_{γ,k}(φ̃).

*Source space Z.* f_φ supported in Ω\* with orders (𝓔^C+1,γ+1), β+2, κ, and the norm max_γT^{a(γ)}(…). For T = 1 these are equivalent to the norms with γ = 3+ε_𝓘 only. T = 1 is used for Theorems A and B, large T for Theorem C. **All constants in Sections 5 and 6 are independent of T.**

**Lemma 5.1 (unique representation) [proved].** *Let ζ ∈ C_c^∞((4𝔪₀,5𝔪₀)) be a radial weight with integral 1 in r, ω, and χ_+(t\*) a cut-off that is 1 for t\* ≥ T₀+3 and 0 for t\* ≤ T₀+2 (T₀ as in the definition of χ_𝓚). For φ̃ ∈ Y put c(t\*) := χ_+(t\*)∫φ̃(t\*,r,ω)ζ dr dω and w := φ̃−χ_𝓚c. This defines a linear projection, and Σ of the norms of c and w is an equivalent norm, without loss of derivatives.*
*Proof.* If φ̃ = χ_𝓚c₁+w₁, then for t\* ≥ T₀+3, c = c₁+⟨w₁,ζ⟩, and ⟨w₁,ζ⟩ has order κ > β in t\*. χ_𝓚⟨w₁,ζ⟩ has order κ at 𝓚⁺ and at ι⁺. So it can be moved from c to w. For bounded t\* all weights are equivalent. ∎

For φ ∈ Y each first derivative has the order β+1 at ι⁺ and κ at 𝓚⁺ (c′ has order β+1 > κ). Second derivatives and Γ·∂φ have orders β+2, κ.

## 5.2 Products
**Lemma 5.3 [proved].** *Let φ, φ₁ ∈ Y^∞, let g = g⁰+h^♮ be as in Lemma 3.3, and u of orders (⟨𝓔^C⟩,3+ε_𝓘), a₊, a_𝓚.*
1. *dφ⊗_sdφ₁ has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 2β+2, 2κ, and ‖dφ⊗_sdφ₁‖_{𝓕} ≤ C‖φ‖_Y‖φ₁‖_Y.*
2. *If φ₁ has orders (𝓔^φ,·), m₊, m_𝓚 with the 𝓘⁺-norms (5.3), then dφ⊗_sdφ₁ has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), β+m₊+2, κ+m_𝓚, with the same bound.*
3. *□_gφ ∈ Z^∞, ‖□_gφ‖_Z ≤ C‖φ‖_Y.*
4. *(D_g□)(u)φ has orders (𝓔^C+1,γ+1), a₊+β+2, a_𝓚+κ, with norm ≤ C‖u‖‖φ‖_Y in the norms max_γT^{a(γ)}(…).*

*All bounds have a tame form.*

*Proof.* At ι⁺ and 𝓚⁺ count orders as after Lemma 5.1; for 3 at 𝓚⁺: □_gw has order κ, and □_g(χ_𝓚c) consists of c′/r, c″ with bounded coefficients, of order β+1 > κ, and of commutators with χ_𝓚 at ι⁺ of order β+2.
*Exponents at 𝓘⁺.* ∂₀ and r^{−1}∂_ω gain one power of ρ_𝓘, ∂₁ gains none. So (dφ⊗dφ₁)₁₁ has exponents in 2𝓔^φ ⊂ (2,0)∪(𝓔^C+1), which are allowed in the (11) component, and each other component has exponents in 2𝓔^φ+1 ⊂ 𝓔^C+1 by (1.2). For 3: the leading part of ½□ is −ρ_𝓘ρ₊²(ρ_𝓘∂_{ρ_𝓘}−1)(ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊}); it annihilates the ρ_𝓘¹ term, and the error has coefficients with exponents in (2,0)∪𝓔^C. For 4: the only terms without an additional power are 2∂₁(rφ)∂₁u₀₀+2∂₁²(rφ)u₀₀ (times r^{−2}), and u₀₀ has exponents in 𝓔^C; all other terms have exponents in 𝓔^tot+𝓔^φ+1 ⊂ 𝓔^C+1.
*Weights in T.* In 1 and 2 let e = 4+ε_𝓘 be the required order in the (11) component. Expand ∂₁φ first; the coefficient of ρ_𝓘^z is ≤ CN_γ(φ) for each γ ∈ Γ, γ > z; expand φ₁ up to the order ≥ e−z. The remainder of φ of order 3+ε_𝓘 is multiplied by φ₁ = O(ρ_𝓘)N_{γ₋}(φ₁). So the product is bounded by a sum of N_γ(φ)N_{γ′}(φ₁) with γ+γ′ ≤ e+2s₀, where exponents below γ₋ are controlled by γ₋. For these pairs a(γ)+a(γ′) ≥ 0: if one of them is γ₋ this is clear. If both exceed γ₋, the sum is 1−(γ+γ′−2γ₋)/(3+ε_𝓘−γ₋), which is ≥ 0 iff γ₋ ≥ γ+γ′−3−ε_𝓘, and the right side is ≤ 1+2s₀ < 3/2 < γ₋. In the other components the required sum of orders is smaller by 1. In 3 and 4, for the source order γ+1 the field φ enters with an order ≤ γ, and a is non-increasing; the remainder of u or of the coefficients is multiplied by φ = O(ρ_𝓘)N_{γ₋}, and a(γ₋) = max a. ∎

## 5.3 The early scalar field
Let φ^e be a function on {𝔱\* ≤ 2} with an expansion of order (𝓔^φ,3+ε_𝓘) at 𝓘⁺. By 1.7, χ₋φ^e has the same orders at 𝓘⁺ and, being supported in bounded t\*, every order at ι⁺ and 𝓚⁺. Lemma 5.3 holds for φ, φ₁ ∈ Y+{χ₋φ^e}, with the norm (5.3) for χ₋φ^e (without the condition on the support).

## 5.4 Lemma (null infinity and ι⁺)
The indicial root at 𝓘⁺ for the scalar equation is 1. No model solution at ι⁺ is needed, because by (5.1) the scalar stress has more than 5+ε₊ orders at ι⁺. This is the reason why Φ̂ depends on U only.

## 5.5 Zero energy
**Lemma 5.4 [proved, given 2.10].** *Let g_b be subextremal Kerr, □̂(0) the zero energy operator.*
1. *Its indicial roots at r = ∞ are −l and l+1, l ∈ ℕ₀, with the indicial solutions r^lY_l and r^{−l−1}Y_l. (These are solutions of the model operator at infinity, not of □̂(0): for l = 0 on Schwarzschild the exact solutions are 1 and log(1−2𝔪/r).) There is no root in (0,1).*
2. *On functions of size r^{−s}, s ∈ (0,1), that extend smoothly across the horizon, □̂(0) is invertible.*
3. *For s ∈ (−1,0), □̂(0): {size r^{−s}} → {size r^{−s−2}} is surjective with kernel ℝ·1. There is a right inverse R: H̄_b^{∞,s+2} → H̄_b^{∞,s}, bounded with a finite loss, unique with the normalization of zero mean on a fixed sphere, and R commutes with t\*∂_{t\*}.*

*Proof.* 1: □̂(0) = Δ_{ℝ³}+lower order terms. 2: H2, proof of Theorem 12.2 (trivial kernel), Theorem 9.36 (Fredholm property, index zero in the gap (0,1)). 3: Weight s in H2's unweighted b-density corresponds to α+3/2 = s in Theorem 9.36. *Kernel.* Let u have size r^{−s}. Shifting the contour in the Mellin transform across the simple root 0 gives u = c+u₁, u₁ of size r^{−s′} with s′ ∈ (0,1). Since □̂(0)1 = 0, 2 gives u₁ = 0. *Cokernel.* By Theorem 9.36 the range is closed, and its annihilator is the kernel of □̂(0)\* on the space of supported distributions Ḣ_b^{·,−α−2} (weights with respect to the metric density; for the b-density one adds 3/2). This space decreases if s decreases, so for s ∈ (−1,0) it is contained in that for s′ ∈ (0,1), where the kernel is zero because □̂(0) is surjective by 2. The regularity statement is Remark 9.37. R acts in x only. ∎

## 5.6 The scalar equation on Kerr
**Lemma 5.5 [proved, given 2.10].** *Let β_𝓚 ∈ (0,2)∖{1}, β′ ∈ (β_𝓚,β_𝓚+1), β′ < z\*, γ ∈ Γ, and*
- *(5.4) γ+1 ≥ β′+2−min(β_𝓚,1−ε) for a small ε > 0.*

*If f is supported in Ω\* and has orders (𝓔^C+1,γ+1), β′+2, β_𝓚, then the forward solution of ½□_{g_b}ψ = f has orders (𝓔^φ,γ), β′, β_𝓚, with a finite loss of derivatives, uniformly for b near b₀.*

*Proof.* 1. *Formal solution at 𝓘⁺.* Follow H1 Proposition 11.16 for one component with A₀ = 0. A term ρ_𝓘^{z}(log ρ_𝓘)^jf_z(ρ₊,ω) of ρ_𝓘^{−1}ρ₊^{−2}f, z ∈ 𝓔^C, z ≠ 1, is removed by ρ_𝓘^z(…)u_z, where −(z−1)(z−ρ₊∂_{ρ₊})u_z = f_z up to lower powers of the logarithm. Integrate from ρ₊ = 1 toward ρ₊ = 0. The homogeneous solution ρ₊^z has Re z ≥ z\* > β′. So u_z has order β′. The exponent 1 at ι⁺, which occurs in H1 from the (11) component, does not occur here, because the source starts with 𝓔^C+1. This gives ψ_𝓘, supported near 𝓘⁺, with orders (𝓔^C,γ), β′, and f_♭ = f−½□ψ_𝓘 with orders γ+1, β′+2, β_𝓚 without expansion.
2. *Late time.* Follow H2, proof of Theorem 13.21, part "Improved decay at ι⁺∪𝓚⁺". *High frequencies:* Corollary 13.17. □_g is symmetric, so δ_Γ(−ε) ≤ ε, and with ε = 1/(k+1) the loss kδ_Γ is bounded independently of k (H2, after Proposition 13.16). *Low frequencies:* by (5.4), H2 (13.17) holds, and Proposition 13.9 gives f̂_♭ of orders ·, β′+1, ((0,0),β_𝓚−1).
 If β_𝓚 < 1 there is no expansion term at zero energy (the order β_𝓚−1 is negative), and Proposition 13.18 applies since (β′+1)−(β_𝓚−1) = 2+(β′−β_𝓚) ∈ 2+(0,1).
 If β_𝓚 > 1, then β′−1 ∈ (0,1). Let ψ̂(0) = 2□̂(0)^{−1}f̂_♭(0) (Lemma 5.4.2), with a cut-off as in H2 (13.43b). The error vanishes at zero energy and has the same orders, and Proposition 13.18 applies.
 The two one-sided limits at σ = 0 agree: f̂_♭ is continuous at 0 by Proposition 13.9, and the inverse at zero energy is the same. So Proposition 13.11 gives the orders β′, β_𝓚 at ι⁺, 𝓚⁺, with some order at 𝓘⁺.
3. *Back to 𝓘⁺.* Apply the argument of H1 Proposition 11.14 to one component. It has two parts, and both are needed: first integrate ρ_𝓘∂_{ρ_𝓘}−ρ₊∂_{ρ₊} from an interior hypersurface toward 𝓘⁺, which keeps the ι⁺-order β′ and gives 𝓘⁺-orders below β′; then integrate from ρ₊ = 1 forward, which gives the full expansion (𝓔^φ,γ). A single forward integration would lose the ι⁺-order. ∎

**Lemma 5.6 (constant state) [proved].** *In Lemma 5.5 let β′ = β, β_𝓚 > κ−1, and let f have order κ at 𝓚⁺. Then ψ = χ_𝓚c+w ∈ Y (with remainder order γ).*
*Proof.* □_{g_b} = □̂(0)+Q₁∂_{t\*}+Q₂∂_{t\*}², Q₁ ∈ r^{−1}Diff_b¹(X), Q₂ ∈ r^{−2}C^∞(X). Let χ₁ = χ(r/t\*), 1 for r ≤ t\*/8, 0 for r ≥ t\*/4, v = χ₁ψ. Then
 □̂(0)v = F := 2χ₁f−χ₁(Q₁∂_{t\*}+Q₂∂_{t\*}²)ψ+[□̂(0),χ₁]ψ,
with orders at (ι⁺,𝓚⁺): (β+2,κ), (β+2,β_𝓚+1), (β+2,∞). So F has orders (β+2,κ). On supp χ₁, ρ₊^{β+2}ρ_𝓚^κ = t\*^{−κ}r^{−(β+2−κ)}. So F is of order κ in t\* with values in H̄_b^{∞,s+2}(X), s = β−κ ∈ (−1,0). Let w₀ = RF. It has orders (β,κ). For fixed t\*, v has compact support in r, so v−w₀ is in the kernel in Lemma 5.4.3: v−w₀ = c(t\*). On t\*/16 ≤ r ≤ t\*/8 both v and w₀ have the size t\*^{−β}. So c has order β. Put w = ψ−χ_𝓚c. For r ≤ t\*/8, w = w₀. ∎

## 5.7 Conditions on the weights
| application | β′ | β_𝓚 | (5.4) with γ ≥ γ₋ > β |
|---|---|---|---|
| first | β−½ | ½+½ε_𝓚 | γ ≥ β−½ε_𝓚 |
| second | β | κ−3/2 ∈ (1,3/2) | γ ≥ β+ε |
| third | β | in (κ−1,β) = (β−η₀,β) | γ ≥ β+ε |

All three hold for ε ≤ γ₋−β and β_𝓚 > 1−ε in the third line (`check.py` 1). In the first line V2 used min(β,5/4). With γ near γ₋ this violates (5.4), as the second report shows.

## 5.8 The scalar equation on the dynamical metric
**Proposition 5.7 [proved, given 2.10].** *Let g = g⁰+h^♮ be as in Lemma 3.3, small. Let ψ be the forward solution of ½□_gψ = f, supported in Ω\*, and suppose that ψ is known to have orders (𝓔^φ,·), ½−, −3/2.*
1. *If f has orders (𝓔^C+1,γ+1), β+2, κ−3/2 for γ ∈ Γ, then ψ has orders (𝓔^φ,γ), β, κ−3/2, with bounds in the norms max_γT^{a(γ)}(…).*
2. *If f ∈ Z^∞, then ψ ∈ Y^∞, ‖ψ‖_{Y^k} ≤ C_k(‖f‖_{Z^{k+d}}+‖h^♮‖_{k+d}‖f‖_{Z^d}).*

*Proof.* ½□_{g_b}ψ = f−½(□_g−□_{g_b})ψ. The coefficients of □_g−□_{g_b} have orders 1− at ι⁺ and 2+ε_𝓚 at 𝓚⁺ relative to □; at 𝓘⁺ the right side has the orders of Z by Lemma 5.3.3.
*First application.* The perturbation has the order (½−)+(1−)+2 = 7/2− at ι⁺ and ½+ε_𝓚 at 𝓚⁺. Use Lemma 5.5 with β′ = β−½ ∈ (1,3/2), β_𝓚 = ½+½ε_𝓚: β′+2 = β+3/2 < 7/2, and β_𝓚 < β′ < β_𝓚+1.
*Second application.* The perturbation has the order β′+3− = β+5/2− > β+2 at ι⁺ and 5/2 > κ−3/2 at 𝓚⁺. Use Lemma 5.5 with (β,κ−3/2); β−(κ−3/2) = ½+η₀. This is 1.
*Case 2.* In the second application take β_𝓚 ∈ (κ−1,β), β_𝓚 ≠ 1 (possible, since the perturbation has 𝓚⁺-order 5/2 > β). Then the right side has order min(κ,β_𝓚+2) = κ at 𝓚⁺, and Lemma 5.6 applies.
The solution is the same for all γ ∈ Γ, so the bounds hold for the maximum over Γ. Γ is finite. Each step loses finitely many derivatives; tameness: H1 Remark 11.13 and H2 Lemma 12.8. ∎

---

# 6. The coupled problem and the global theorem

## 6.1 Algebra
On S²𝒯\*⊕ℝ the wave operator of the coupled system is 𝓛 of (4.3) with L = L_{g,g⁰}. At φ = 0 it is L⊕½□. Its principal symbol is ½g^{−1}·Id, by Lemma 3.2.1.

## 6.2 Early families
**Definition 6.1.** *An early family of size ε₁ (with parameter T ≥ 1) is a family (h^e_s,φ^e_s), |s| ≤ s₁, C^N in s, on a neighborhood of {1 ≤ 𝔱\* ≤ 2} in {𝔱\* ≤ 2}, up to 𝓘⁺, with the following properties. Write g^e_s := φ_{−s}\*g_{b₀}+h^e_s.*
1. *(6.1) Ric(g^e_s) = 2dφ^e_s⊗dφ^e_s, □_{g^e_s}φ^e_s = 0.*
2. *h^e_s has the order (⟨𝓔^C⟩,3+ε_𝓘), and χ₋φ^e_s has the order (𝓔^φ,3+ε_𝓘).*
3. *(6.2) ϑ^e_s := Υ_{E^Υ}(g^e_s,φ_{−s}\*g_{b₀}) has the orders (𝓔^C+1,4+ε_𝓘) in the components 0 and a, and ((2,0)∪(𝓔^C+1),4+ε_𝓘) in the component 1.*
4. *The norms of h^e_s, ϑ^e_s, the norm (5.3) of χ₋φ^e_s, and those of the s-derivatives up to order N, are ≤ ε₁, in a fixed high regularity; all higher norms are finite.*

For Theorem A, ϑ^e = 0. A nonzero ϑ^e occurs in Theorem C.

**The operator with sources.** For X = (h,p,q) and s (the boost component of p) put φ^e = χ₋φ^e_s and
- (6.3) P^♯(X) := P̂(X)+δ\*_{g⁰,E^C}(χ₋ϑ^e_s)−2dφ^e⊗dφ^e.

**The metric is inserted once.** P̂ in (3.2) contains no early solution. Define
- (6.4) Ψ̂(U) := (χ₋h^e_s,0,0)+Φ̂(U), s = s(U); g(U) := g⁰+h_tot(p)+h_{b,rem}(q)+[h-component of Ψ̂(U)]; φ := φ^e+φ̃;
- (6.5) 𝒫(U,φ̃) := ( P^♯(Ψ̂(U))−4dφ^e⊗_sdφ̃−2dφ̃⊗dφ̃, ½□_{g(U)}φ ).

The first component equals P̂(Ψ̂(U))+δ\*(χ₋ϑ^e)−2dφ⊗dφ. The unknowns are U ∈ 𝔇^∞ and φ̃ ∈ Y^∞.

**Lemma 6.2 [proved].**
1. *On {𝔱\* ≤ 5/4}, if the component h of Φ̂(U) and φ̃ vanish, then g(U) = g^e_s and 𝒫(U,φ̃) = 0, for all values of the other components of U.*
2. *𝒫 maps a neighborhood of 0 in 𝔇^∞⊕Y^∞ into 𝓕^∞⊕Z^∞. It is C² and tame, with constants that are independent of T.*
3. *𝒫(0,0) is supported in {5/4 ≤ 𝔱\* ≤ 7/4}, with norm ≤ C_kε₁ for the k in Definition 6.1.4.*

*Proof.* 1. For 𝔱\* ≤ 10, h_tot = h_{b,rem} = 0, g⁰ = φ_{−s}\*g_{b₀}. For 𝔱\* ≤ 5/4, χ₋ = 1. So g(U) = φ_{−s}\*g_{b₀}+h^e_s, once. The first component of 𝒫 is Ric(g^e_s)−δ\*ϑ^e_s+δ\*ϑ^e_s−2dφ^e_s⊗dφ^e_s = 0, and the second is ½□φ^e_s = 0.
2. *Support:* 𝒫 is a differential operator in (h,φ̃), and h, φ̃ are supported in {𝔱\* ≥ 1}. By 1, 𝒫 vanishes in {𝔱\* < 1} and has the support property •. *𝔱\* ≥ 7/4:* P^♯ = P̂∘Φ̂ ∈ 𝓕 by Theorem 3.7, and Lemma 5.3 for the scalar terms. *1 ≤ 𝔱\* ≤ 2 near 𝓘⁺:* the h-component of Ψ̂(U) has the order (⟨𝓔^C⟩,3+ε_𝓘), because χ₋ is smooth at 𝓘⁺ (1.7). H1 Corollaries 5.15(1) and 11.9 give P̂ ∈ (⟨𝓔^C+1⟩′,4+ε_𝓘). The term δ\*(χ₋ϑ^e): ∂₀, r^{−1}∂_a and the zeroth order terms gain one power, ∂₁ gains none. So the (01) and (1a) components have exponents 𝓔^C+1, the (11) component has (2,0)∪(𝓔^C+1), and all others have (3,0)∪(𝓔^C+2) ⊂ 𝓔^C+1. This is in ⟨𝓔^C+1⟩′. χ₋φ^e: 5.3. *Regularity of the map:* composition of smooth maps with tame bounds; the dependence on s is C^N.
3. For 𝔱\* ≥ 7/4, 𝒫(0,0) = (P̂(0),0) = 0. For 𝔱\* ≤ 5/4 use 1. ∎

**Linearization.** For U′ with s′ = s(U′) put φ^e′ := χ₋D_sφ^e_s(s′), h^{(s)}(s′) := χ₋D_sh^e_s(s′), m(s′) := D_s[δ\*_{g⁰}(χ₋ϑ^e_s)−2dφ^e⊗dφ^e](s′). With M(p′) from (3.4) and g′ := D_Ug(U′),
- (6.6) first component: D_XP̂(h′,0,q′)+M(p′)−4dφ⊗_sdψ−4dφ̃⊗_sdφ^e′, (h′,p′,q′) = D_UΦ̂(U′),
- (6.7) second component: ½□_gψ+½(D_g□)(g′)φ+½□_gφ^e′.

By Lemma 6.2.1, M(p′) = 0 for 𝔱\* < 1, and the terms of (6.7) that do not contain h′, q′, ψ vanish together for 𝔱\* < 1. I always use their sum. So the assumptions of 3.4.1 hold with δ(X) = O(‖U‖+ε₁).

## 6.3 The stationary direct sum
**Lemma 6.3 [proved, given 2.7 and 2.10].** *Let α+3/2 ∈ (0,ε_ind), δ > α+3/2. Then 2L_b⊕□_{g_b} is 2-admissible in the relaxed sense of H2 Remark 5.14 with weight α, loss δ, and margin 2.*
*Proof.* Let 𝗌 be an order function that is admissible for the sum with the 𝓚⁺-weight −2 and margin 2. The threshold quantities of the sum are the sup or inf over the blocks, so 𝗌 is admissible for each block. The tensor block is 2.7. For the scalar block, the condition at the incoming radial set, 𝗌+α > ½(−1+ϑ)−2+2, is the condition for weight 0 with margin 0; the condition at the outgoing set, 𝗌+α < ½(−1+ϑ)−2−2, is stronger than that for weight 0; the horizon condition does not contain the weight. So H2 Theorem 12.2 gives u ∈ H^{(𝗌;k),(α,0)} ⊂ H^{(𝗌−2;k),(α−δ,−2)}. Trapping: take the inner product of H1 plus the standard one; the skew-adjoint part of □ is zero. tf-admissibility: the matrix at 𝓘⁺ is S⊕0, min spec S = 0, and (0,ε_ind) lies in the indicial gap of both blocks. ∎

## 6.4 The coupled linear problem
**6.4.1 Admissibility.** H2 (5.25) requires that
 P−[P₀+χ_𝓘½x_𝓘²ρ₊²(2p̃₁(x_𝓘∂_{x_𝓘}−2ρ₊∂_{ρ₊})+p₀)] has coefficients in x_𝓘²ρ₊²𝒞_b^{(2ℓ_𝓘,ℓ₊,ℓ_𝓚)} as an operator in Diff²_{e3b}, with ℓ_𝓘 ∈ (0,½], ℓ₊ > δ, ℓ_𝓚 > 2, and that p₁ = S+p̃₁ is lower triangular with real diagonal spectrum, p₀ strictly lower triangular.
For P = 2𝓛, P₀ = 2L_b⊕□_{g_b}: the block (u,u) is H1 (11.17b), (11.18b) with Lemma 3.3. For the coupling use ∂₀ = x_𝓘²ρ₊V, ∂₁ = ρ₊V, r^{−1}∂_ω = x_𝓘ρ₊V with e3b-fields V (H1 (11.12)), φ = O(x_𝓘²ρ₊^β) with all b-derivatives (∂_ω is a b-derivative of φ):
| term | size relative to x_𝓘²ρ₊²·Diff_{e3b} | place |
|---|---|---|
| ∂₁φ∂₁ψ in (11) | ρ₊^β | p̃₁ |
| ∂₁φ·r^{−1}∂_ωψ | x_𝓘ρ₊^β | error, 2ℓ_𝓘 ≤ 1 |
| ∂₁φ∂₀ψ, r^{−1}∂_ωφ∂₁ψ, ∂₀φ∂₁ψ | x_𝓘²ρ₊^β | error |
| ∂₁²φ u₀₀, ∂₁φ∂₁u₀₀ | ρ₊^β | p₀, p̃₁ |
| u₀ₐ, u₀₁, … times ∂∂φ, and ∂φ∂u with a derivative ∂₀ or r^{−1}∂_ω | x_𝓘ρ₊^β or better | error |
| all terms near 𝓚⁺ | ρ₊^βρ_𝓚^κ | error, κ > 2+ε_𝓚 |

So the bound holds with ℓ₊ < 1 < β, ℓ_𝓚 = 2+ε_𝓚. The new entries of p̃₁, p₀ are (4.5), strictly lower triangular. The norms involve φ only with the 𝓘⁺-remainder order γ₋: they are ≤ CN_{γ₋}(φ) ≤ CT^{−1/2}‖φ‖_Y. The first condition is Lemma 3.2.1. **So 2𝓛 is admissible relative to 2L_b⊕□_{g_b}, close to it, uniformly in T.**

**Lemma 6.4 [proved, given 2.7–2.10].** *Let U, φ̃, ε₁ be small. Let F ∈ 𝓕^∞, F_φ ∈ Z^∞, p′ ∈ 𝔓. The forward solution (u,ψ) of*
- *(6.8) 𝓛(u,ψ) = ( F−M(p′)+4dφ̃⊗_sdφ^e′, F_φ−½(D_g□)(D_pg(p′)+h^{(s)}(s′))φ−½□_gφ^e′ )*

*exists and is unique, is supported in Ω\*, and has the orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔^φ,3+ε_𝓘) at 𝓘⁺, ½− at ι⁺, −3/2 at 𝓚⁺. Moreover ψ has the orders β, κ−3/2, and*
- *(6.9) G := 4dφ⊗_sdψ+4dφ̃⊗_sdφ^e′ is supported in Ω\* and has orders (⟨𝓔^C+1⟩′,4+ε_𝓘), 2β+2, 2κ−3/2, with ‖G‖ ≤ C(‖φ̃‖_Y+ε₁)(‖F‖+‖F_φ‖_Z+|p′|),*

*with a fixed loss of derivatives, tame, uniformly in T.*
*Proof.* The right side is supported in Ω\* (end of 6.2). It has orders ≥ β_𝓘+1, β₊+2, ½. Existence, uniqueness, and the weak orders: 2.9 with Lemma 6.3 and 6.4.1. *𝓘⁺-orders:* the argument of H1 Proposition 11.14 for the splitting of Lemma 4.1: the first six metric components do not contain φ in their leading equations; then ψ, with source terms bounded by Lemma 5.3.4; then u₁₁ with −4∂₁(rφ)∂₁ψ, bounded by Lemma 5.3.2. *ψ:* it solves ½□_gψ = F_φ−½(D_g□)(u+D_pg(p′)+h^{(s)})φ−½□_gφ^e′. By Lemma 5.3.4 the second term has orders ≥ (½−)+β+2 and ≥ κ−3/2 at ι⁺, 𝓚⁺ (D_pg(p′) has orders 1−, 0). The last term is supported in bounded t\*. Proposition 5.7.1 gives the orders of ψ, and Lemma 5.3.2 gives (6.9). ∎

**Theorem 6.5 (coupled linear theorem) [proved, conditional on Statement 2.6].** *Let U, φ̃, ε₁ be small in fixed high norms, uniformly in T. For all (F,F_φ) ∈ 𝓕^∞⊕Z^∞ there are U′ ∈ 𝔇^∞, ψ ∈ Y^∞ with D𝒫_{(U,φ̃)}(U′,ψ) = (F,F_φ), linear in (F,F_φ), and with a fixed d*
 ‖(U′,ψ)‖_k ≤ C_k( ‖(F,F_φ)‖_{k+d}+‖(U,φ̃)‖_{k+d}‖(F,F_φ)‖_d ).

*Proof.* Write p′ = (a,e) as in 3.4 and let u, ψ, G be the quantities of Lemma 6.4, which are linear in (F,F_φ,a,e). u is the forward solution of Lu = F+G−M(a,e).
1. *First choice.* By (6.9), 2β+2 > 4 and 2κ−3/2 > 2+ε_𝓚. So F+G is a source as F₁ in Theorem 3.6.1. By Theorem 3.6.1, u has a positive 𝓚⁺-order iff
 - (6.10) a = a₀(F+G(a,e),e).
 G is affine-linear in a, with linear part of norm ≤ Cδ, δ = ‖φ̃‖_Y+ε₁. So (6.10) is a linear equation in a finite-dimensional space with matrix Id+O(δ). It has exactly one solution a(e), affine-linear in e. For it, u+D_pg(p′)+h^{(s)} has orders 1− at ι⁺ and ≥ 0 at 𝓚⁺, so by Lemma 5.3.4 the right side of the scalar equation is in Z^∞. Proposition 5.7.2: ψ ∈ Y^∞. Lemma 5.3.1: **G ∈ 𝓕^∞**, since 2β+2 > 5+ε₊ and 2κ > 4+ε_𝓚.
2. *Second choice.* Let G_e be G for (a(e),e). Solve e = e_H(F+G_e), again Id+O(δ). Let u^♭ be the forward solution of Lu^♭ = F+G_e−M(p_H(F+G_e)); it has 𝓚⁺-order 2+ε_𝓚 and e-component e. By the uniqueness in Theorem 3.6.1 for the source F+G_e and this e, a_H(F+G_e) = a₀(F+G_e,e) = a(e). So u^♭ = u and p′ = p_H(F+G_e).
3. *Metric.* Theorem 3.6.3 with the source F+G_e gives (h′,q′), and D_XP̂(h′,0,q′)+M(p′) = F+G_e. Theorem 3.8 gives U′ with D_UΦ̂(U′) = (h′,p′,q′). By (6.6) the first component of D𝒫(U′,ψ) is F.
4. *Scalar.* g′ = D_Ug(U′) = u+D_pg(p′)+h^{(s)}(s′), so (6.7) equals F_φ.
5. *Tameness.* The number of steps is fixed. Each step is an application of 2.9, 3.6, 3.8, 5.7, 5.3, or the solution of a linear equation in a fixed finite-dimensional space. ∎

**No iteration with loss of derivatives** occurs: G is computed from the solution of the coupled system (6.8), which 2.9 treats as one operator. Only finite-dimensional equations are solved by perturbation.

## 6.5 Smoothing operators that do not enlarge supports
**Lemma 6.6 [proved].**
1. *There is a real ψ₀ ∈ 𝒮(ℝ), supported in [0,∞), with ∫ψ₀ = 1 and ∫y^jψ₀dy = 0 for all j ≥ 1.*
2. *On the spaces B^k = 𝔇^k⊕Y^k there are linear operators S_θ, θ > 1, that map B^0 to B^∞, preserve the support in {𝔱\* ≥ c} for each c ≥ 1, and satisfy |S_θv|_s ≤ C_{s,t}θ^{s−t}|v|_t for s ≥ t, |v−S_θv|_s ≤ C_{s,t}θ^{s−t}|v|_t for s ≤ t, with constants that do not depend on T.*

*Proof.* 1. For ξ ∈ ℝ, ξ ≠ 0, put W = iξ and ψ̂₀(ξ) = exp(−W^{1/2}exp(−W^{−1/2})), principal branch, ψ̂₀(0) = 1. In Re W > 0, arg W^{±1/2} ∈ (−π/4,π/4), so exp(−W^{−1/2}) is holomorphic, bounded, and flat at W = 0, and tends to 1 as |W| → ∞ with an error O(|W|^{−1/2}). So ψ̂₀−1 is flat at 0, and for large |W| the exponent has the real part −Re W^{1/2}+O(1) ≤ −c|W|^{1/2}+C. The same bounds hold for all derivatives (Cauchy's estimate in sectors, and the formula on the axis). So ψ̂₀ ∈ 𝒮, it extends to a bounded holomorphic function in {Re W > 0} = {Im ξ < 0}, and by the Paley–Wiener theorem ψ₀ is supported in [0,∞). Flatness at 0 gives the moments. ψ̂₀(−ξ) is the complex conjugate of ψ̂₀(ξ). (`check.py` 4 confirms the support and the reality numerically.)
2. *Kernels.* Let φ₀ ∈ C_c^∞(ℝ), φ₀ = 1 near 0. In one variable use K_θ(y) = φ₀(θ^{1/2}y)θψ₀(θy) if a direction is restricted, and the kernel of H2 (proof of Proposition 12.6, Step 1) otherwise. The localization changes the operators by O(θ^{−N}) for every N. Since the multiplier is 1+O(|ξ|^N) at 0 for all N, both estimates hold on Sobolev spaces on ℝⁿ.
 *Charts.* (i) Near 𝓘⁺, 1 ≤ t\*, ρ = 1/r, t\*ρ small: convolve in log t\* and log ρ **one-sidedly in both**: (S_θv)(t\*,ρ,ω) = ∬K_θ(y₁)K_θ(y₂)v(t\*e^{−y₁},ρe^{y₂},ω)dy₁dy₂, and in ω as usual. If the integrand is nonzero, 𝔱\*(t\*e^{−y₁},ρe^{y₂}) ≥ c. The function 𝔱\* = t\*(1−(t\*ρ)^{1/2}) increases in t\* for t\*ρ < 4/9 and decreases in ρ. So 𝔱\*(t\*,ρ) ≥ c. **Supports are preserved, although 𝔱\* is not smooth at 𝓘⁺.** On ρ^z(log ρ)^jc(t\*,ω) the operator acts within the finite-dimensional space of the exponents (z,j′), j′ ≤ j, with matrix 1+O(θ^{−N}). So it preserves expansions and is bounded for each remainder order γ ∈ Γ at the same time. A cut-off v ↦ χv, χ smooth on M, preserves expansions.
 (ii) Near {𝔱\* = 1}, r bounded: coordinates (𝔱\*,x), one-sided in 𝔱\*, two-sided in x at fixed 𝔱\*. Near the surface r = 𝔪₀ use an extension operator in r first.
 (iii) Away from {𝔱\* ≤ 2}: b-type charts as in H2; for c > 2 supports near {𝔱\* = c} are not needed; I use only c ∈ [1,5/4].
 S_θv = Σ_jχ̃_jS_θ^{(j)}(χ_jv) with a partition of unity χ_j. Since v−S_θv = Σχ̃_j(1−S_θ^{(j)})(χ_jv), the estimates hold.
 *Components.* h̃ and w: as above, component by component. c(t\*), and the functions s_rem, b_rem, … ∈ Ḣ_b([1,∞]): one-sided convolution in log t\*. f_λ: smoothing on 𝕊² of each coefficient. Finite-dimensional components: S_θ = 1. For Y use Lemma 5.1: S_θφ̃ = χ_𝓚S_θc+S_θw. The T-weights are constants in each N_{γ}, so the constants do not depend on T. ∎

So all supports are fixed in the iteration, and H2 Theorem 12.4 is used with B_η^k = B^k, 𝐁_η^k = 𝐁^k (2.11). No statement on the support of the right inverse for an iterate with a smaller support is necessary.

## 6.6 Global theorem
**Theorem 6.7 [proved, conditional on Statement 2.6].** *Let b₀ be subextremal, 𝓔₀ as in 1.6, and β, κ, Γ as in 5.1. There are ε₁ > 0 and N, d₁ ∈ ℕ, independent of T ≥ 1, such that for each early family of size ε₁ (Definition 6.1, regularity d₁) there are U ∈ 𝔇^∞ and φ̃ ∈ Y^∞, small, such that with s = s(U), (h,p,q) = Φ̂(U):*
1. *h = 0 and φ̃ = 0 on {𝔱\* ≤ 5/4}. So (g,φ) := (g(U),χ₋φ^e_s+φ̃) equals (g^e_s,φ^e_s) there.*
2. *Ric(g) = 2dφ⊗dφ, □_gφ = 0 on {𝔱\* ≥ 1}.*
3. *g−g⁰ has the orders (⟨𝓔^C⟩,3+ε_𝓘), (𝓔̂₊^♮,3+ε₊), 2+ε_𝓚, g⁰ = g_b near 𝓚⁺, and the t\*^{−1}log t\* term at ι⁺ is supported in supp dχ_𝓚. φ ∈ Y for 𝔱\* ≥ 2.*

*Proof.* **Step 1. Nash–Moser.** Apply 2.11 to 𝒫 with B^k = 𝔇^k⊕Y^k, 𝐁^k = 𝓕^k⊕Z^k. (12.9)–(12.10): Lemma 6.6. (12.11): Lemma 6.2.2. Right inverse and (12.12): Theorem 6.5. Starting error: Lemma 6.2.3.
**Step 2. Which norms decide.** The threshold in H2 Theorem 12.4 depends on δ and on the constants C_s, C_{s,t} with s, t ≤ 16d²+43d+24. These depend on b₀, the weights, and on the norm of the early family with a fixed number d₁ of derivatives, through the coefficients of the linearized operators. For ε₁ ≤ 1 they are bounded. So a condition on one fixed norm of the early family is sufficient. Higher norms only have to be finite.
**Step 3. Support.** On {1 ≤ 𝔱\* ≤ 5/4}, (h,φ̃) solves a quasilinear system of wave equations, 𝒫(U,φ̃) = 0, in which the other components of U enter only through s, and (0,0) is a solution for the same s by Lemma 6.2.1. The difference of the two solutions satisfies a homogeneous linear wave equation with smooth coefficients, principal part g, and support in {𝔱\* ≥ 1}. For a point z with 𝔱\*(z) ≤ 5/4 the set J⁻(z)∩{𝔱\* ≥ 1} is compact, since the level sets of 𝔱\* are space-like and z is not on 𝓘⁺. The energy estimate gives zero.
**Step 4. Einstein equations.** Put η := Υ_{E^Υ}(g,g⁰)−ϑ_tot(p)−κ(p)−χ₋ϑ^e_s. Then Ric(g)−2dφ⊗dφ = δ\*_{g⁰,E^C}η and □_gφ = 0. By the Bianchi identity (Corollary 4.5), η solves a linear homogeneous wave equation. On {1 ≤ 𝔱\* ≤ 5/4}, η = Υ(g^e_s,φ_{−s}\*g_{b₀})−ϑ^e_s = 0 identically. So η and its normal derivative vanish on {𝔱\* = 1}, and η = 0 on {𝔱\* ≥ 1}. No constraint equation has to be solved here.
3: Theorem 3.7 and Lemma 3.3. ∎

---

# 7. Null infinity and the black hole region

## 7.1 Christodoulou's definition
Chr, p. A26 (H is the initial hypersurface, B₀ a domain with compact closure such that the boundary C₀⁺ of the causal future of B₀ "has null geodesic generators which are future complete"):

> "We say that the maximal future development (M,g) of given asymptotically flat initial data (H,g,k) possesses a complete future null infinity if for any positive real number A we can find a domain B on H, containing B₀, such that the boundary C⁻ of the domain of dependence of B in (M,g) has the property that each of its null geodesic generators has an affine length, measured from C⁻∩C₀⁺, of at least A. In this definition, the null geodesic tangent field L⁻ corresponding to C⁻ is normalized on ∂B … by the condition that L⁻ = T−N on ∂B, where N is the outward unit normal to ∂B in H and T is the future-directed unit normal to H in M. The affine parameter function of L⁻ is then set equal to zero on the intersection C⁻∩C₀⁺, it being required that every null geodesic generator of C⁻ intersects C₀⁺."

## 7.2 Assumption on the metric
Let x⁰, x¹ = u = t\* be the null coordinates of g_𝔪 for large r, t̂ = ½(x⁰+x¹), r̂ = ½(x⁰−x¹) = r+O(log r), and use the Cartesian coordinates (t̂,r̂ω) and η = −dt̂²+|d(r̂ω)|². Put ⟨u⟩ = 1+|u|, k^{μν} := g^{μν}−η^{μν}. D̸ denotes ∂₀ or r^{−1}∂_ω. **(7.1)** *On 𝒰 := J⁺(Σ)∩{r ≥ r₁, u ≤ r/2}, for i+j ≤ 2,*
 |∂₁^jD̸^ik| ≤ C r^{−1}log r · r^{−i}⟨u⟩^{−j}, and on 𝒰∩{u ≤ −1} also |∂₁^jD̸^ik^{11}|+|∂₁^jD̸^ik^{1A}| ≤ C r^{−3/2}·r^{−i}⟨u⟩^{−j} (A: angular frame components).
*Outside 𝒰 only global hyperbolicity is used. Near infinity, Σ contains spheres 𝖲_R, R ≥ R₁, that bound domains B_R, and R^{−1}𝖲_R differs in C² by O(R^{−1}log R) from Λ(𝕊²), Λ a fixed Lorentz transformation with |Λ−1| ≤ 10^{−3}, and likewise Σ from Λ{t = 0} near 𝖲_R.*

**Lemma 7.1 [proved].** *The solutions of Theorem 6.7, together with their early parts from Section 4, satisfy (7.1), if |s| is small.*
*Proof.* g_𝔪 = −(1−2𝔪/r)dx⁰dx¹+r²g_{𝕊²} has g_𝔪^{11} = g_𝔪^{1A} = 0 and satisfies the first bound. For the difference h = g−g_𝔪 use the orders and Sobolev embedding. b-derivatives are r∂₀, ⟨u⟩∂₁, ∂_ω. At 𝓘⁺ the orders are ≥ 1 for all components and > 3/2 for h₀₀, h₀ₐ (1.6). At I⁰ and ι⁺ they are ≥ 1. The t\*^{−1}log t\* term at ι⁺ is supported in {r ≤ t\*/2} (H1 Section 13.1), outside 𝒰. Near I⁰∩𝓘⁺ and 𝓘⁺∩ι⁺, ρ_𝓘ρ₀ ~ ρ_𝓘ρ₊ ~ 1/r. So |h| ≤ C/r, and for u ≤ −1, |h₀₀|, |h₀ₐ| ≤ C(ρ₀ρ_𝓘)^{3/2} = Cr^{−3/2}. The derivatives gain the stated factors. Up to constant factors and quadratic terms, which are O(r^{−2}log²r), k^{11} is h₀₀ and k^{1A} is h₀ₐ. φ_s\*g_b−g_𝔪 is in the same class (H1 Lemma 3.19). The spheres 𝖲_R are the images of the round spheres under φ_s, which is the flow of a b-vector field that equals an infinitesimal Lorentz boost in (t\*+r,rω) near Σ (H1 (3.39)). ∎

**Theorem 7.2 (completeness) [proved].** *Assume (7.1). There is R₀ such that with B₀ = B_{R₀}:*
1. *C₀⁺ = ∂J⁺(B₀) is a C¹ null hypersurface {u = τ(x⁰,ω)}, r̂ ≥ R₀−C, with −2R₀ ≤ τ ≤ 0. Its generators are the outgoing null geodesics normal to 𝖲_{R₀}, and they are future complete.*
2. *There is C such that for R ≥ C the set C⁻ = ∂D⁺(B_R) contains the ingoing null hypersurface generated by the null geodesics normal to 𝖲_R with initial tangent L⁻ = T−N, up to the time t̂ = t₁(R) ≥ R/2. Every generator of C⁻ is one of these. Each of them meets C₀⁺ exactly once, and its affine length measured from C⁻∩C₀⁺ is at least R/200.*

*So the development has a complete future null infinity in the sense of 7.1.*

*Proof.* Geodesics are the projections of the solutions of ẋ^μ = g^{μν}p_ν, ṗ_μ = −½∂_μk^{αβ}p_αp_β, H = ½g^{μν}p_μp_ν = 0.

**Step 1: flat comparison for C⁻.** In Minkowski space the ingoing cone of Λ({t = 0, |x| = R}) is {t̂+|x−x_v| = t_v}, (t_v,x_v) = Λ(R,0), |t_v−R|+|x_v| ≤ R/500. Along its generators, with the normalization L⁻ = T−N, x̄ = x̄(0)+λℓ, |ℓ⁰−1| ≤ 1/500. While λ ≤ 0.53R one has r̂ ≥ 0.45R, and du/dλ ∈ [1.99,2.01], u(0) ∈ [−1.004R,−0.996R]. So {u = R/20} is reached with r̂ ≥ 0.45R; there u ≤ r̂/8.

**Step 2: the ingoing hypersurface.** *(a) From 𝖲_R to {u = −R/20}.* In the variables x/R all derivatives of k up to order 2 are O(R^{−1}log R), since ⟨u⟩ ≥ R/20. So the flow and its first variation are O(R^{−1}log R)-close to the flat ones in the scaled variables.
*(b) From u = −R/20 to u = R/20.* Use u as parameter: dx/du = ẋ/ẋ¹, dp/du = ṗ/ẋ¹; ẋ¹ ≥ 1.9 as long as p is close to the flat value p̄. By (7.1), |dp/du| ≤ CR^{−1}log R(⟨u⟩^{−1}+R^{−1}). So |p−p̄| ≤ CR^{−1}log²R, |x−x̄| ≤ C log²R, where x̄, p̄ is the flat solution with the same angular parameter θ ∈ 𝕊².
*(c) First variation at fixed u.* Let Y = ∂_θx, Q = ∂_θp, derivatives at fixed u. Then **dx¹(Y) = 0**, so Y·∂ is a combination of the derivatives D̸ only, with coefficients ≤ C|Y|, |Y| ≤ CR. Hence
 |Y·∂(∂_μk)| ≤ CR·R^{−2}log R(⟨u⟩^{−1}+R^{−1}), |Y·∂k| ≤ CR·R^{−2}log R, |∂k||Q| ≤ CR^{−1}log R(⟨u⟩^{−1}+R^{−1}).
So |Q−Q̄| ≤ CR^{−1}log²R, and then |Y−Ȳ| ≤ C log²R. (If one varies at fixed affine parameter, terms Y¹∂₁²k ~ |Y|R^{−1}⟨u⟩^{−2} occur, and they are not small relative to the flat variation. At fixed u they do not occur.)
So in the variables x/R the surface 𝖭 := {x(u,θ)} is O(R^{−1}log²R)-close in C¹ to the flat cone in the region r̂ ≥ 0.45R−o(R). The flat cone is embedded there and uniformly transversal to ∂_{t̂}. So 𝖭 is an embedded C¹ hypersurface, a graph {v_c := t̂+|x−x_v|−t_v = ν(x)}, |ν| ≤ C log²R. It is null: p(ẋ) = 2H = 0, and p(Y) is constant along the flow (d/dλ(p_μ∂_θx^μ) = ∂_θ(2H)−∂_θH = 0) and zero on 𝖲_R, because L⁻ is normal to 𝖲_R; for the variation at fixed u add a multiple of ẋ.

**Step 3: 𝖭 ⊂ ∂D⁺(B_R).** Let t₁ be the minimum of t̂ on 𝖭∩{u = R/20}. By Step 1 the values of t̂ there differ by at most 0.014R+o(R), so t₁ ≥ R/2, and each generator reaches {t̂ = t₁} at a point with u ≥ R/20−2.02·0.014R−o(R) ≥ R/50. t̂ is a time function on 𝒰 for large r. Let 𝒢 be the slab between Σ and {t̂ = t₁} and 𝒢_e ⊂ 𝒢 the set {r̂ ≥ R/3, f := v_c−ν > 0}. Its boundary in 𝒢 consists of parts of Σ and {t̂ = t₁} and of 𝖭; f = 0 implies r̂ ≥ 0.4R, so {r̂ = R/3} is not reached. On 𝖭, df = −c·g(ẋ,·) with a function c > 0: both are conormal to 𝖭, and the sign is that of the flat case, where dv_c(∂_{t̂}) = 1 and −g(ẋ,∂_{t̂}) > 0. So df(X) > 0 for each future-directed time-like X at 𝖭. Therefore a future-directed time-like curve cannot enter {f ≤ 0} from 𝒢_e through 𝖭. Every point of Σ∖B_R near infinity has f ≥ 0, and a time-like curve that starts on Σ∖B_R enters 𝒢_e at once. So I⁺(Σ∖B_R)∩𝖭∩{t̂ ≤ t₁} = ∅. On the other hand 𝖭 ⊂ J⁺(𝖲_R). So 𝖭∩{t̂ ≤ t₁} ⊂ ∂I⁺(Σ∖B_R). Σ is a Cauchy surface, so ∂D⁺(B_R)∩I⁺(Σ) = ∂I⁺(Σ∖B_R)∩I⁺(Σ), and its generators, followed to the past, end on ∂B_R = 𝖲_R and are normal to it there; the ones that go inward are those of 𝖭, and the outgoing ones are in I⁺(Σ∖B_R). (If Σ has an inner boundary where causal curves only leave, replace D⁺(B_R) by its part in 𝒟; the argument is the same.)

**Step 4: C₀⁺.** Use v = x⁰ as parameter for the outgoing null geodesics normal to 𝖲_{R₀} with tangent T+N. The flat ones lie on {t̂−|x−x_v⁰| = t_v⁰}, |x_v⁰| ≤ R₀/500, and have u ∈ [−1.1R₀,−0.9R₀] for all v. As long as u ∈ [−2R₀,−½R₀], (7.1) gives |∂^ik| ≤ Cr^{−1}log r·R₀^{−i} and |∂^ik^{11}|+|∂^ik^{1A}| ≤ Cr^{−3/2}R₀^{−i} for i ≤ 2, where ∂₁ costs R₀^{−1} and D̸ costs r^{−1}. (Here ⟨u⟩ ~ R₀. The decay at I⁰ gives the constants without dependence on R₀, since |h₀₀| ≤ C(ρ₀ρ_𝓘)^{3/2} = Cr^{−3/2} for u ≤ −1.) Let p_ω be the angular part of p as a covector on 𝕊², so |p̸| = r^{−1}|p_ω|.
 From p_ω′ = −½∂_ωk^{αβ}p_αp_β/ẋ⁰: |p_ω−p̄_ω| ≤ C∫_{R₀}^∞(r^{−3/2}+r^{−2}log r·R₀)dr ≤ C log R₀, |p̄_ω| ≤ R₀/400. From H = 0: |p₀| ≤ C(|p̸|²+r^{−3/2}). From p₁′ = −½∂₁k^{αβ}p_αp_β/ẋ⁰: |p₁−p̄₁| ≤ CR₀^{−1}log R₀. So du/dv = ẋ¹/ẋ⁰ = O(|p₀|+r^{−3/2}), and
 |u−ū| ≤ C∫_{R₀}^∞(|p₀−p̄₀|+r^{−3/2}+r^{−1}log r|p̸|²+…)dv ≤ C log²R₀.
 So the assumption u ∈ [−2R₀,−½R₀] holds for all v if R₀ is large. dv/dλ = ẋ⁰ is between two positive constants. So these geodesics exist for all λ ≥ 0, and v → ∞ iff λ → ∞. **They are future complete.**
 *First variation at fixed v:* dx⁰(Y) = 0, Y = (Y¹,Y^ω) with |Y¹| ≤ CR₀, |Y^ω| ≤ C, and Y·∂ applied to k and its first derivatives costs at most a constant factor: Y¹∂₁ costs R₀·R₀^{−1}, Y^ω∂_ω costs 1. So the same integrals bound the variation: ∂_θ(ω,u) differs from the flat value by O(R₀^{−1}log²R₀) in ω and O(log²R₀) in u. (The coupling of δω to δp_ω is ω′ = r^{−2}p_ω+k^{1A}-terms, whose integrals are ≤ CR₀^{−1}log²R₀.) So θ ↦ ω(v,θ) is a diffeomorphism of 𝕊² for each v, and the hypersurface is a graph {u = τ(v,ω)} with |∂_ωτ| ≤ R₀/100. It is null as in Step 2.
 *Separation.* Let f₀ := u−τ. For future-directed time-like X at the graph, df₀(X) > 0 (flat case: du(∂_{t̂}) = 1). So time-like curves cross the graph only from f₀ < 0 to f₀ > 0. Hence I⁺(B₀) does not meet {f₀ ≤ 0}, and the graph is in J⁺(𝖲_{R₀}). So it is C₀⁺. If z ∈ 𝒰 has f₀(z) > 0, then the line r̂ω = const through z meets the graph in the past of z, and ∂_{t̂} is time-like. So z ∈ I⁺(B₀).

**Step 5: conclusion.** Let R ≫ R₀. A generator γ of C⁻ starts at u ≤ −0.99R < −2R₀, where f₀ < 0, and it reaches {t̂ = t₁} at u ≥ R/50 > 0 ≥ τ, where f₀ > 0. γ is a future-directed causal curve, so f₀ changes its sign exactly once: at the graph df₀(γ̇) ≥ 0, and df₀(γ̇) = 0 only if γ̇ is parallel to the generator of C₀⁺, which is excluded since γ̇ is close to the ingoing direction. The intersection has u = τ ≤ 0. Until t̂ = t₁ the generator stays in C⁻. Since du/dλ ≤ 2.05, the affine length from the intersection is ≥ (R/50)/2.05 ≥ R/200. Given A, take R ≥ 200A. ∎

## 7.3 Black hole region, trapped surfaces, development
**Definition.** A point z is *visible* if there is a future-directed causal curve from z on which r → ∞ while t\* stays bounded. The black hole region is the set of points that are not visible.

**Lemma 7.3 [proved].** *Let (g,φ) be as in Theorem 6.7, and r₋ < 𝔪₀ < r₊ the radii of the horizons of g_{b₀}.*
1. *There is r₂ ∈ (𝔪₀,r₊) such that r decreases along each future-directed causal curve in {𝔪₀ ≤ r ≤ r₂}.*
2. *For each t\* ≥ 3 the sphere {t\* = const, r = r₂} is a closed trapped surface.*

*Proof.* 1: g^{−1}(dr,dr) = Δ_b/Σ_b < 0 for g_{b₀} between the horizons, and dr is past time-like there; both persist for small perturbations uniformly in t\* (H2 Lemma 5.16(1)). 2: For Kerr, in ingoing coordinates (v,r,θ,φ_\*), t\* = v+f(r) for bounded r. Let S = {v, r = const}. g_{rθ} = g_{vθ} = 0, so the tangential parts of ∂_v, ∂_r on S are multiples (depending on θ) of ∂_{φ\*} and are divergence-free on S by the axial symmetry. The first variation of the area density, sin θ·D^{1/2} with D = (r²+a²)²−Δ a²sin²θ, is zero for ∂_v and
 ∂_rD = 4r(r²+a²)−2(r−𝔪)a²sin²θ > 0 for ∂_r (`check.py` 5).
So the mean curvature vector is −(∂_r log D^{1/2})∇r. ∇r is time-like for r₋ < r < r₊, and both null expansions are negative, because r decreases to the future. So S is trapped, with a margin for r = r₂. The condition is open in C¹, uniformly in t\*. ∎

**Lemma 7.4 (development) [proved].** *Let 𝓜 be the maximal development of data on a complete surface Σ̂. Let Σ′ ⊂ 𝓜 be a closed part, with boundary, of a Cauchy surface Σ̂′ of 𝓜. Suppose that a solution (𝓔,g,φ) on a region with past boundary Σ′ and with the inner boundary {r = 𝔪₀}, which is space-like and is crossed by causal curves only toward smaller r, i.e. out of 𝓔 to the future, induces on Σ′ the data of 𝓜. Then 𝓔 embeds isometrically into D⁺(Σ′) ⊂ 𝓜. If z ∈ 𝓔 and r(z) ≤ r₂, then z is in the black hole region of 𝓜.*
*Proof.* Let γ be a past-inextendible causal curve in 𝓔 from z ∈ 𝓔. It cannot leave 𝓔 through {r = 𝔪₀}, since toward the past r increases there. J⁻(z)∩𝓔 is compact: 𝔱\* ≥ const on 𝓔 and the level sets of 𝔱\* are space-like. So γ meets Σ′. So 𝓔 is a globally hyperbolic development of the data on Σ′, and by the uniqueness of maximal developments it embeds into D⁺(Σ′).
 Let γ be a future-directed causal curve in 𝓜 from z, r(z) ≤ r₂. In 𝓔 r decreases along γ, so γ either stays in {r ≤ r₂} or leaves 𝓔 through {r = 𝔪₀}. After it leaves, it cannot return to 𝓔: the boundary of 𝓔 in 𝓜 consists of Σ′ and {r = 𝔪₀}. A causal curve meets the Cauchy surface Σ̂′ only once and is already in its future, and {r = 𝔪₀} is crossed only outward. The complement of 𝓔 in J⁺(Σ̂′) contains no points with r → ∞, t\* bounded, since a neighborhood of infinity is in 𝓔. So z is not visible. ∎

---

# 8. Theorem A
**Data.** b₀ = (𝔪₀,𝔞₀) subextremal, Σ = {t_IVP = 0, r ≥ 𝔪₀}, Ω = {t_IVP ≥ 0, r ≥ 𝔪₀} as in H1 Theorem 13.1. (γ,k,φ₀,φ₁) smooth, φ₁ = νφ, satisfy

- (8.1) scal_γ−|k|²+(tr k)² = 2(φ₁²+|dφ₀|²), div k−d tr k = 2φ₁dφ₀ with k(X,Y) = g(∇_Xν,Y). (H1 uses the opposite sign of k; this has no influence.)

The precise statement is 12.1.

**Proof [conditional on Statement 2.6].**
1. *Parameters.* Replace b₀ by b₁ in all constructions (H1 Remark 13.2); all constants are uniform for b₁ near b₀.
2. *Early family.* 4.5 gives (h_s,φ_s) on {𝔱\* ≤ 3} with (4.10), norm ≤ Cε. Put h^e_s := h_{−s}, φ^e_s := φ_{−s}. This is an early family of size Cε with T = 1 and ϑ^e = 0. Property (6.1) holds by Corollary 4.5: the constraints hold on Σ and η = 0 there.
3. *Global solution.* Theorem 6.7. With s = s(U), the metric g on {𝔱\* ≥ 1} and φ_{−s}\*g_{b₀}+h_{−s} on {𝔱\* ≤ 5/4} agree on the overlap and define a solution on φ_s(Ω). Near φ_s(Σ) it is the push-forward of the solution with the given data. By Lemma 7.4 it is a region of the development.
4. *Rates.* Theorem 6.7.3, the definition of Y, and Sobolev embedding.
5. *Null infinity, black hole.* Lemma 7.1, Theorem 7.2, Lemma 7.3. In Theorem 7.2 the inner boundary {r = 𝔪₀} is of the type allowed there. ∎

---

# 9. Theorem B

## 9.1 The data space
Fix 𝔪₀ > 0, ε₀ > 0, and an index set 𝓔₀ with j𝓔₀ ⊂ 𝓔₀, min Re 𝓔₀ > 3/2, containing (2,k), (3,k) for some k. Let 𝓔₀′ := smallest index set containing 𝓔₀+{(j,l): 0 ≤ l ≤ j} and closed under sums; min Re 𝓔₀′ = min Re 𝓔₀. Let D₀ be the number of derivatives in Theorem A for 𝓔₀′ near (𝔪₀,0), and D := D₀+d₂, where d₂ is the finite number of derivatives lost in Lemma 9.2 below.

*Reference ends.* For b₁ near (𝔪₀,0) and a small v ∈ ℝ³ let φ_v be the boost of H1 Lemma 3.18, exact in the coordinates (t,x), t = t\*+r, near Σ. Let t_{BL} = t+c(r) be the Boyer–Lindquist time, c(r) = O(log r). (γ_{b₁,v},k_{b₁,v}) are the data that φ_v\*g_{b₁} induces on {t_{BL} = 0} for large r. *The boost is exact in t, not in t_{BL}*; since the slice is given by the coordinates of H1, no other choice is made.

*Definition.* **Fix an exterior radius R_\*.** 𝒳 is the set of all smooth solutions x = (γ,k,φ₀,φ₁) of (8.1) on ℝ³ for which there are b₁, v such that on {r ≥ R_\*}
- (9.1) γ−γ_{b₁,v}, φ₀ ∈ H_b^{∞,(𝓔₀,3+ε₀)}, k−k_{b₁,v}, φ₁ ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}.

*Topology.* dist(x,x′) = norm of x−x′ in H^D({r ≤ 2R_\*})+|b₁−b₁′|+|v−v′|+norms of the differences of (9.1) with D derivatives on the **fixed** set {r ≥ R_\*}. (b₁, v are determined by x up to the ambiguity in the index set at order r^{−2}; take the infimum over the choices.)

*What this space is.* The r^{−1} part of γ and the r^{−2} part of k are those of a boosted Kerr metric in the given coordinates. No exponents in (1,3/2], and an expansion up to 3+ε₀. **In the spaces of data with differences O(r^{−1−δ}) or O(r^{−3/2−δ}) without expansion, 𝒳 has empty interior.**

## 9.2 The reference solution
**Lemma 9.1 [proved by the method of KU Theorem 2A and Corollaries 1, 2, Remarks 5.2, 5.3].** *For each k₀ there is a round one-ended datum x₀ on ℝ³ of class C^{k₀} with regular center, φ ≠ 0, with these properties. (a) For r ≥ R₁ it is a static Schwarzschild slice of mass 𝔪₀ with φ = 0. (b) All round spheres have positive outward and negative inward null expansion. (c) In double null coordinates there are v₁ and u_H < u_\* such that {v ≥ v₁, u ≤ u_\*} is exactly Schwarzschild with φ = 0, with event horizon u = u_H. (d) Σ₀ lies in the past of {u < u_H, v ≥ v₁}.*
*Proof.* On an outgoing cone v ∈ [0,1], Ω² = 1, let φ_α = Σ_{j≤k₀+3}α_jχ_j with disjoint bumps, |α| = δ. Solve r_vv = −r(∂_vφ_α)² backward from r(1) = 2𝔪₀, r_v(1) = −ζ, ζ ≥ 0. For ζ = 0, r_v(0) = ∫r(∂_vφ_α)² ≥ c(δ) > 0 on the sphere |α| = δ, by compactness; so r_v(0) > 0 also for ζ ≤ ζ₀(δ). Start with Minkowski sphere data at v = 0. r and Ω and their transversal derivatives are even in α, φ and its derivatives odd. By the Borsuk–Ulam theorem there is α_\* such that all transversal derivatives of φ up to order k₀+2 vanish at v = 1. So the last sphere is a round sphere of a Schwarzschild metric with 1−2𝔪/r = −4r_ur_v < 0 of size O(ζ), a sphere slightly inside the horizon. Attach the Schwarzschild metric for v ≥ 1 and the Minkowski metric for v ≤ 0 along the cone u = u_\*, and solve the characteristic problem toward the past of the cone in a strip {u_\*−e < u ≤ u_\*} up to the center, as KU in the proof of Corollary 1. The width e is uniform for ζ ≤ ζ₀, since the data vary in a compact set (KU, proof of Corollary 2). u_\*−u_H = O(ζ). For small ζ the horizon lies in the strip. r_u < 0 by (r r_u)_v = −¼. Choose Σ₀ in the strip, in {u < u_H}, where r_v > 0, equal to the static slice for large r. (KU state the version with the last sphere on the horizon for real scalar fields, Theorem 2A and Remark 5.2, and an interior piece in Remark 5.3.) One derivative is lost at the center, KU, footnote in the proof of Corollary 1. ∎

**Lemma 9.2 (late surface) [proved].** *Let k₀ ≥ D+5. For large T the surface Σ_T = {t_IVP = T, r ≥ 𝔪₀} of the Schwarzschild metric lies in {v ≥ v₁, u ≤ u_\*}. There are ε, C such that for each x ∈ 𝒳 with dist(x,x_s) < ε, x_s a smooth round datum of 9.3 that is C^{D+3}-close to x₀, the maximal development of x contains a surface Σ_T^x, a closed part of a Cauchy surface, with coordinates in which the induced data satisfy the hypothesis of Theorem A with b₀ = (𝔪₀,0), index set 𝓔₀′, and norm ≤ C(ε+dist(x_s,x₀)) with D₀ derivatives.*
*Proof.* *First claim.* t_IVP = t\* for r ≤ 5𝔪₀, and there the advanced time v̂ satisfies v̂−T = O(1) from below for all r ≥ 𝔪₀. In Kruskal coordinates UV = (1−r/2𝔪₀)e^{r/2𝔪₀} is bounded on 𝔪₀ ≤ r ≤ 2𝔪₀ and V → ∞, so U → 0 uniformly. For r > 2𝔪₀, u < u_H.
 *Near infinity.* Use the background g⁰ = φ_v\*g_{b₁}. It is a vacuum metric with (4.1) (H1 Lemma 3.19 and Remark 5.20). As in H1 Section 5.7.1, construct gauge data on {t_{BL} = 0} (4.5.1) and solve in the two-sided cone {|t_{BL}| ≤ δr, r ≥ R′}. Step 1 of the proof of Theorem 4.2 and 4.3.1 apply for both time directions, since this cone does not meet 𝓘^±. So the development of x contains there g = φ_v\*g_{b₁}+h, φ, with h, φ of order (𝓔₀,3+ε₀). Apply (φ_v^{−1})\*: φ_v is a diffeomorphism that is smooth up to I⁰, so the orders are preserved (H1 (3.42), Section 5.6), and the metric is g_{b₁}+(φ_v^{−1})\*h. For small v the image of the cone contains {|t_IVP| ≤ 2T, r ≥ R″}. The inverse boost moves part of the initial slice to t < 0; this is why the two-sided cone is used. Restrict to {t_IVP = T}. The passage from t_{BL} to t_IVP adds logarithms: exponents 𝓔₀+{(j,l): l ≤ j} (H1 (5.83b); the same Taylor expansion for φ). The fixed translation by T maps the class into itself. The loss is finite.
 *Compact part.* The region between Σ₀ and Σ_T, r ≤ R″+1, is a compact subset of the development of x₀. In the reduced equations relative to the metric of x₀, Cauchy stability in H^{D+1} gives data on Σ_T that are close to those of Schwarzschild with φ = 0. This needs the background in C^{D+3}, hence k₀ ≥ D+5.
 *Agreement.* Both constructions give parts of the same maximal development. On the annulus R″ ≤ r ≤ R″+1 the two coordinate systems differ by a diffeomorphism that is close to φ_v^{−1}, hence to the identity, in the norms used; interpolate it with a cut-off in r. The surface obtained is space-like, and it extends to a Cauchy surface by a small perturbation of a Cauchy surface of the development of x₀ through Σ_T. d₂ is the sum of the losses. ∎

## 9.3 Smooth round data near x₀
**Lemma 9.3 [proved].** *Each C^{D+3}-neighborhood of x₀ contains smooth round data x_s that are exactly static Schwarzschild with φ = 0 for r ≥ R₁+1, with mass near 𝔪₀, and with 9.1(b).*
*Proof.* Write the slice metric as ds²+r(s)²g_{𝕊²}, second fundamental form k_sds²+k_Tr²g_{𝕊²}. The constraints are r″ = (1−r′²)/(2r)+rk_sk_T+½rk_T²−½r(π²+φ′²), k_T′ = (r′/r)(k_s−k_T)−πφ′. Free functions: φ, π, k_T as even functions of s. Extend them to s < 0 by evenness, mollify with an even kernel, keep φ, π, k_T zero for s beyond the support plus ½. The mollified functions are even, so they define smooth rotationally symmetric functions on ℝ³. Solve k_s = k_T+(r/r′)(k_T′+πφ′) and the equation for r from r(0) = 0, r′(0) = 1. The solution is odd in s and smooth. Since r′ > 0 on Σ₀ (9.1(b)), this is a regular perturbation. Where φ = π = k_T = 0 the solution is a static Schwarzschild slice. Compare the data in the coordinate r (areal radius) for large r. ∎

## 9.4 Data without symmetry, and data with nonzero momentum
A *symmetry* of x is a diffeomorphism F of ℝ³ with F\*γ = γ, F\*k = ±k, F\*φ₀ = ±φ₀, F\*φ₁ = ±φ₁ for some signs.

**Lemma 9.4 [proved].** *Each neighborhood of x_s in 𝒳 contains (a) data whose only symmetry is the identity, (b) data with v ≠ 0, that is, with nonzero total linear momentum, (c) data with both properties. In all cases φ ≠ 0.*
*Proof.* The data are induced on other space-like surfaces in the development of x_s, so they satisfy (8.1).
 (a) In the static region r > R₁+2 replace {t_{BL} = 0} by the graph t_{BL} = f(x), f = δΣ_jexp(−1/(ϱ_j²−|x−x_j|²)) on three disjoint coordinate balls 𝖡_j = {|x−x_j| < ϱ_j} with different radii ϱ_j and linearly independent centers x_j, and f = 0 elsewhere. For small δ the graph is space-like. On 𝖡_j the tensor k is real analytic, and it is not identically zero, since its linearization in δ, a nonzero multiple of N∇²f+dN⊗df+df⊗dN, is not zero. So k vanishes on no open subset of 𝖡_j. On 𝒵₁ := {r > R₁+1}∖∪closure(𝖡_j) the data are the static slice, k = 0. 𝒵₁ is connected.
 Let F be a symmetry. It preserves the interior 𝒵 of {k = 0} and the unbounded component 𝒵_∞ ⊃ 𝒵₁ of 𝒵. For the static slice |Ric_γ|² = 6𝔪_s²r^{−6}. F maps a neighborhood of infinity to a neighborhood of infinity. So there r∘F = r, and F coincides with an element O ∈ O(3), because isometries between open subsets of the slice that preserve r are given by O(3). The set of all y ∈ 𝒵₁ with F = O near y is closed in 𝒵₁. It is also open: F(y) = O(y) has r(F(y)) = r(y) > R₁+1 and F(y) ∈ 𝒵_∞, so the metric near F(y) is the static one, and two isometries that agree to first order at y agree near y. So F = O on 𝒵₁, and O(𝒵₁) = 𝒵₁. So O permutes the closed balls. They have different radii, so O fixes each of them, hence the vectors x_j. So O = 1, F = id on an open set, and F = id because ℝ³ is connected.
 (b) Let Σ_v be a space-like surface that agrees with {t_{BL} = 0} for r ≤ R₃ and with the slice of the reference end for v for r ≥ 2R₃: join the two graphs t_{BL} = 0 and t_{BL} = f_v(x), f_v = O(|v|r)+O(log r) with ∇f_v = O(|v|), by a cut-off; the gradient of the result is O(|v|), so it is space-like for small |v|. The metric there is exactly Schwarzschild. So for r ≥ 2R₃ the induced data are (γ_{b₁,v},k_{b₁,v}) with b₁ = (𝔪_s,0). (One may take 2R₃ ≥ R_\* arbitrary: on [R_\*,2R₃] the difference in (9.1) is smooth with compact support and small.) As |v| → 0 the data converge to x_s in 𝒳. The total four-momentum is the image of (𝔪_s,0) under the asymptotic Lorentz transformation. Its spatial part is not zero.
 (c) Use (a) with balls in R₁+2 < r < R₃ and (b), with a cut-off in (b) that is of the type exp(−1/(·)), so that k vanishes on no open subset of {r > R₃} (k is analytic there on two shells and not zero). Let F be a symmetry. The components of 𝒵 are the one that contains 𝒵₂ := {R₁+1 < r < R₃}∖∪closure(𝖡_j), and others in {r ≤ R₁+1}, whose total volume is bounded by a constant V₁ independent of R₃. For large R₃ the first has a larger volume, so F preserves it. The shell R₃−1 < r < R₃ has a volume > V₁, so F maps some open subset of it into 𝒵₂. There r∘F = r, and F is locally given by an O ∈ O(3). The rest is as in (a). ∎

*This is a statement on data. It does not say that the developments have no Killing field: a surface without symmetry can lie in a symmetric space-time. For (a), (b), and (c) the development is in fact that of x_s, which is round.* An open neighborhood of x_s in 𝒳 contains many other data; whether some have developments without Killing fields is not shown here.

## 9.5 Openness of visibility
**Lemma 9.5 [proved].** *For x near x_s all points of the initial surface are visible.*
*Proof.* *Large r.* Start at a point of the initial surface with r ≥ R₅, or at a point with r = R₅, u ≤ C. Consider the curve with constant ω and du/dr = C₁r^{−3/2}. For its tangent X, g(X,X) ≤ −C₁r^{−3/2}+C|h₀₀|+(smaller terms) < 0 for large C₁, R₅, since |h₀₀| ≤ C′r^{−3/2} for bounded u by the order > 3/2 at 𝓘⁺. u stays bounded. So all these points are visible, for each x near x_s.
 *Compact part.* For x₀, each point of Σ₀∩{r ≤ R₅} has a future-directed time-like curve to a point with r = R₅ and bounded u: first to the exact Schwarzschild exterior, by 9.1(d), and from there outward. Finitely many of the open sets I⁻(z_j), z_j points with r > R₅, cover this compact set. By Cauchy stability on a compact region this persists for x near x₀. ∎

## 9.6 No trapped surface at the start
**Lemma 9.6 [proved].** *Let x be a one-ended datum on ℝ³ with a foliation of ℝ³∖{0} by smooth spheres 𝖲_ϱ, ϱ > 0, that shrink to the point 0, each with positive outward null expansion. Then x contains no closed trapped surface. The hypothesis holds for all data near a round datum whose round spheres have positive outward null expansion.*
*Proof.* Let S be a closed trapped surface, ϱ₀ the maximum of ϱ on S, attained at z. At z, S is tangent to 𝖲_{ϱ₀} and lies inside. With the outward normal N, the mean curvatures satisfy H_S(z) ≥ H_{𝖲_{ϱ₀}}(z), and tr_Sk = tr_{𝖲_{ϱ₀}}k at z because the tangent planes agree. So the null expansion of S at z in the direction T+N is at least that of 𝖲_{ϱ₀}, which is positive. But both null expansions of S are negative.
 *Second claim.* Use the coordinate spheres of the round datum. Their outward expansion is ϑ ≥ c/ϱ with c > 0: near 0 and near infinity it is (2+o(1))/ϱ, and in between use compactness. For a perturbation of size ε in the topology of 𝒳 (which controls C¹ of γ and C⁰ of k, with weights at infinity) the change is ≤ Cε/ϱ. ∎

(Only maxima of ϱ on S are used, so S may have any topology and position. The completeness of null infinity is not used.)

## 9.7 Proof of Theorem B
The statement is 12.2. Let k₀ ≥ D+5, x₀ as in Lemma 9.1, T as in Lemma 9.2, x_s as in Lemma 9.3 so close to x₀ that C·dist(x_s,x₀) is half of the threshold of Theorem A, and 𝒰 the ball of radius ε around x_s in 𝒳. Order of choices: 𝔪₀, 𝓔₀, ε₀, β; then D₀, D; then k₀, x₀, R_\*; then T; then x_s; then ε.
1. φ ≢ 0 is an open condition. No closed trapped surface: Lemma 9.6 with 9.1(b).
2. By Lemma 9.2, Theorem A applies to Σ_T^x. By Lemma 7.4 the solution is a part of the maximal development of x. It contains trapped surfaces and a black hole region by Lemmas 7.3, 7.4. The initial surface is visible by Lemma 9.5. The null energy condition holds, Ric(L,L) = 2(Lφ)² ≥ 0, and the initial surface is a noncompact Cauchy surface. So Penrose's theorem gives a future incomplete null geodesic.
3. *Completeness of null infinity.* Apply Theorem 7.2 to the initial surface of x. Use the coordinates of the global solution of Theorem A for the late surface. In them (7.1) holds in 𝒰∩J⁺(Σ_T^x), by Lemma 7.1. The part of 𝒰 between the initial surface and Σ_T^x lies, for large r₁, in the two-sided cone of Lemma 9.2, where u ≤ −r/2 and the metric is, in the same coordinates, the pull-back under φ_s of g_{b₁}+(φ_v^{−1})\*h with h of order (𝓔₀,3+ε₀) at I⁰. So (7.1) holds there. In these coordinates the initial surface is near infinity the image of {t_{BL} = 0} under a composition of φ_v^{±1}, φ_s, and a translation by T. So it is, in the scaled sense of 7.2, close to Λ{t = 0} with Λ close to 1, and the images of large round spheres are the 𝖲_R.
4. Rates: Theorem A.
5. Data without symmetry and with nonzero momentum: Lemma 9.4. ∎

---

# 10. Theorem C: neighborhoods of round collapse data

## 10.1 Setting and strategy
Let x₀ be a smooth, one-ended, asymptotically flat, round datum on ℝ³ with these properties.
- (C1) φ₀, φ₁ have compact support, and **near infinity x₀ is a static Schwarzschild slice**, of mass M_i > 0.
- (C2) The development of x₀ contains a round closed trapped surface.

By (C1), x₀ ∈ 𝒳 (Section 9.1 with 𝔪₀ replaced by M_i in the reference ends), if R_\* is large. *Without the assumption on the slice, x₀ need not belong to 𝒳.* Let (ḡ,φ̄) be the development of x₀, M_f > 0 its final mass, b₀ := (M_f,0). M_f < M_i in general, by a fixed amount. So the late solution is not close to Kerr on a surface that ends at space-like infinity. The strategy: choose a late retarded time T; translate time; show that (g,φ) on a slab near τ = 0 is a small early family in the sense of Definition 6.1, with the parameter T in the norm (5.3); apply Theorem 6.7.

*Translation.* τ := t\*−T. The construction of Section 6, with all its cut-offs and with 𝔱\*, is applied with τ in place of t\*. g_{b₀} is stationary. So all constants are those of Theorem 6.7 for b₀; T enters only through (5.3). The slab {1 ≤ 𝔱\*(τ,·) ≤ 2} is contained in S_T := {0 ≤ τ ≤ τ₁, r ≥ M_f}, τ₁ fixed.

## 10.2 The round solution on one late slab
**Cited, DR.** Theorem 1.1, case 1 has the hypotheses "the scalar field and its gradient have compact support on the initial hypersurface" and "contains a trapped surface". In null coordinates (u,v), with ν = ∂_ur, λ = ∂_vr = κ̃(1−μ), μ = 2ϖ/r, θ = r∂_vφ, ζ = r∂_uφ, ψ = rφ, for each ε > 0 and some δ > 0:
- (10.1) r ≤ δv, up to the event horizon: |φ|, |θ|, |∂_vψ| ≤ C(v^{−3+ε}r^{−1}+v^{−3});
- (10.2) r ≥ δv: |θ| ≤ Cv^{−1}u^{−2+ε}, |ζ| ≤ Cu^{−3+ε}, |ψ| ≤ Cu^{−2};
- (10.3) |∂_vψ| ≤ Cr^{−3}, 0 < ĉ ≤ κ̃ ≤ 1, |ζ/ν| ≤ C, ϖ₊−ϖ(∞,v) ≤ Cv^{−5}. M_f = ϖ₊.

(DR, decay theorems with ω = 3, as identified in the second report, 3.1.)

**Cited, extension principle** (Kommemi 1107.0949 and Christodoulou, for the uncharged massless field): a first singularity of a round development with a regular past set of finite volume and 0 < r₀ ≤ r does not occur; no Cauchy horizon emanates from i⁺. So for large v each ingoing ray in the black hole reaches r = 0.

**Lemma 10.1 [proved, given the cited statements].** *Let ε′ > 0. For large T there are coordinates (τ,r,ω) on S_T in which, with constants independent of T:*
1. *M_f ≤ r ≤ 2R: |∂^αφ̄| ≤ C_αT^{−3+ε′}, |∂^α(ḡ−g_{M_f})| ≤ C_αT^{−5+ε′}, all derivatives in τ, r;*
2. *r ≥ R: |(r∂_r)^k∂_τ^nφ̄| ≤ CT^{−3+ε′}(1+r/T)^{−1};*
3. *r ≥ R: ḡ = −γ̂²(1−2m/r)dU²−2γ̂dUdr+r²g_{𝕊²}, U = t\*+const+O(1/r), smooth in ρ = 1/r. For r ≥ δT, |∂_ρ^k∂_τ^n(rφ̄)| ≤ CT^{k−2}, |∂_ρ^k∂_τ^n(m−M_f)| ≤ CT^{k−5+ε′}, |∂_ρ^k∂_τ^n(γ̂−1)| ≤ CT^{k−6+ε′}. For R ≤ r ≤ δT, (r∂_r)^k∂_τ^n of m−M_f and γ̂−1 are ≤ CT^{−5+ε′}.*

*Proof.* (Identities: `gauge_ivp/check.py` 2, 2b.)
**(a) Transversal derivatives, exterior, r ≤ R.** Y := ν^{−1}∂_u, F_n := Y^n(ζ/ν), c̃ := 2κ̃ϖ/r². [∂_v,Y] = −c̃Y, and ∂_vF_n = −(n+1)c̃F_n+G_n, G_n a polynomial in F₀,…,F_{n−1}, φ, θ, κ̃, ϖ, 1/r without constant term in (F,θ), since Yθ = −r^{−1}(ζ/ν)λ, Yκ̃ = r^{−1}(ζ/ν)²κ̃, Yϖ = ½(1−μ)(ζ/ν)². c̃ ≥ c₀ > 0 for r ≤ R. An outgoing ray in {r ≤ R} of the exterior, followed to the past, stays in {r ≤ R} until a fixed v = v_I. So F_n = O(v^{−3+ε}) by induction and (10.1).

**(b) Inside the event horizon, M_f ≤ r.** *Between the event horizon and the apparent horizon 1−μ > 0, so r increases to the future there. GAUGE_IVP.md claims that r increases to the past along outgoing rays inside the black hole. This is true only in the trapped part.* Replace the argument as follows. Let u = u_𝓗 be the event horizon. On it r is non-decreasing with limit 2M_f, ϖ → M_f, and |F₀|, |θ| ≤ C_𝓗v^{−3+ε}.
 *Choice of the region.* Let δ₁, δ₂ > 0 be small. Choose v₁ such that on the horizon, for v ≥ v₁, r ≥ 2M_f−δ₁, ϖ ≥ M_f−δ₁, |F₀|+|θ| ≤ δ₂. Then choose u₂ > u_𝓗 so close to u_𝓗 that on the segment {v = v₁, u_𝓗 ≤ u ≤ u₂}, which is a compact set of regular points, r ≥ 2M_f−2δ₁, ϖ ≥ ½M_f, |F₀| ≤ 2δ₂. Let 𝒲 := {u_𝓗 ≤ u ≤ u₂, v ≥ v₁, r ≥ M_f}.
 *Rays.* Follow an outgoing ray from (u,v) ∈ 𝒲 to the past until v₁. By Raychaudhuri's equation a ray that is trapped at one point is trapped at all later points. So the ray has first (from v₁ on) a part with λ > 0, where r ≥ r(u,v₁) ≥ 2M_f−2δ₁, and then a part with λ ≤ 0, where r is non-increasing in v, so r ≥ r(u,v). Hence on the whole ray r ≥ min(r(u,v),2M_f−2δ₁) ≥ M_f: **the ray stays in 𝒲.** Since ∂_vϖ = θ²/(2κ̃) ≥ 0, ϖ ≥ ϖ(u,v₁) ≥ ½M_f in 𝒲.
 *Bootstrap.* Suppose |F₀| ≤ 1 on 𝒲∩{r ≥ ϱ}. There κ̃ ≥ c, since ∂_r log κ̃ = r^{−1}F₀² at fixed v. So c̃ = 2κ̃ϖ/r² ≥ c₀ > 0, and |λ| ≤ C. From ∂_vF₀ = −c̃F₀−θ/r and ∂_rθ|_v = −r^{−1}F₀λ,
 |F₀(u,v)| ≤ e^{−c₀(v−v₁)}|F₀(u,v₁)|+C∫_{v₁}^ve^{−c₀(v−v′)}|θ(u,v′)|dv′, |θ(u,v′)| ≤ |θ(u_𝓗,v′)|+C∫_{r(u,v′)}^{r(u_𝓗,v′)}|F₀|dr′.
 Let 𝒜(ϱ) be the supremum of |F₀| on 𝒲∩{r ≥ ϱ}. By the statement on rays, 𝒜(ϱ) ≤ Cδ₂+C∫_{min(ϱ,2M_f−2δ₁)}^{2M_f}𝒜(ϱ′)dϱ′. For ϱ = 2M_f−2δ₁ the integral is ≤ 2δ₁𝒜(ϱ), which is absorbed. For smaller ϱ use Gronwall's inequality. So 𝒜(ϱ) ≤ C′δ₂ ≤ ½, with C′ independent of ϱ ≥ M_f. By continuity in ϱ the bootstrap closes, since the solution is regular as long as r ≥ M_f (extension principle) and, for bounded v, 𝒲 is compact. (For unbounded v: apply the argument on {v ≤ V} with constants independent of V.) The same inequality with the weight v^{3−ε} (note e^{−c₀(v−v′)}v^{3−ε} ≤ C(v′)^{3−ε}e^{−c₀(v−v′)/2}) gives |F₀|, |θ| ≤ Cv^{−3+ε} on 𝒲. The equations for F_n, n ≥ 1, are linear in F_n and are treated in the same way, with |F_n(u,v₁)| ≤ C_n.
 *All late points.* ∂_vlog(−ν) = c̃ ≥ c₀ on 𝒲, so −ν ≥ c e^{c₀(v−v₁)} there. If r(u₂,v) ≥ M_f for all v, then r(u_𝓗,v)−r(u₂,v) = ∫(−ν)du → ∞, a contradiction. So there is v₂ with r(u₂,v₂) < M_f. The ray u₂ is then trapped, so r(u₂,v) < M_f for v ≥ v₂, and since r decreases in u, each point of the black hole region with v ≥ v₂, r ≥ M_f is in 𝒲. The slab S_T has v ≥ v₂ for large T.

**(c) u-derivatives, r ≥ R.** ∂_u∂_vψ = 2νκ̃ϖr^{−3}ψ. ∂_u^nψ, n ≥ 1, is its value at r = R, O(u^{−3+ε}) by (a), plus ∫O(r^{−3})(|ψ|+…+|∂_u^{n−1}ψ|)dv = O(u^{−3+ε}) by (10.1), (10.2).

**(d) v-derivatives, r ≥ R.** For k ≥ 1, r^k|∂_v^kψ| ≤ C(v^{−3+ε}+rv^{−3}) for r ≤ δv and ≤ Cr^{−2} for r ≥ δv: k = 1 is (10.1), (10.3). For k ≥ 2 integrate ∂_u(∂_v^kψ) = ∂_v^{k−1}(2νκ̃ϖr^{−3}ψ) at fixed v from the initial cone, where φ = 0; each ∂_v on the coefficient gains r^{−1}; the main term is ∫r^{−2−k}|ψ|du′, with ∫_r^{δv}r′^{−2−k}(v^{−3+ε}+r′v^{−3})dr′ ≤ C(r^{−1−k}v^{−3+ε}+r^{−k}v^{−3}) for r ≤ δv.

**(e) Expansion at 𝓘⁺.** Z := r²λ^{−1}∂_v = −∂_ρ at fixed u, y_k := Z^kψ. ∂_uy₁ = (2ν/r)(1−ϖ/(r(1−μ)))y₁+2νϖ(r(1−μ))^{−1}ψ. Apply Z (Zρ = −1): ∂_uy_k = O(ρ)y_k+O(1)(|y_{k−1}|+…+|y₀|), with an additional factor ρ in front of |y₀| if k = 1. The coefficients contain Z^jϖ, Z^jγ̂, which are products of y_i. At fixed v, r ≥ δv, ∫ρdu ≤ C and φ = 0 initially. By Gronwall |y₀| ≤ Cu^{−2}, |y₁| ≤ Cu^{−1}, |y_k| ≤ Cu^{k−2}. For bounded u the same argument gives smoothness in ρ.

**(f) Metric.** For r ≥ R: dU = 2du, γ̂ = −ν/(1−μ), ∂_vlog γ̂ = θ²/(rλ), γ̂ → 1. So 1−γ̂ = O(u^{−4+2ε}r^{−2}) for r ≥ δv and O(v^{−6+3ε}) for r ≥ R; ϖ(u,∞)−M_f ≤ Cu^{−5+2ε}, ϖ(u,∞)−ϖ(u,v) ≤ Cu^{−5+2ε}. For r ≤ 2R: dv̂ = 2κ̃|_{r=R}dv, ḡ = −κ̂²(1−2ϖ/r)dv̂²+2κ̂dv̂dr+r²g_{𝕊²}, κ̂ = exp∫_R^rr′^{−1}(ζ/ν)²dr′ = 1+O(T^{−6+2ε}). On R ≤ r ≤ 2R, v̂−U−2r_\*(r;M_f) is constant on the slab up to O(T^{−5+ε′}), since the slab has a bounded length. So the two coordinate systems are glued with an error of this size. H1's t\* differs from U by a smooth function of ρ and a constant. ∎

**10.2.1 Norms on the slab.** For 1 < γ ≤ 3+ε_𝓘, N_γ(χ₋φ̄) ≤ CT^{γ−3+ε′}: for r ≥ T by Taylor's formula in ρ with 10.1.3 (the coefficient of ρ^j is ≤ CT^{j−3}, the remainder after ρ³ is ≤ CTρ⁴ ≤ CT^{ε_𝓘}ρ^{3+ε_𝓘}), and for r ≤ T each term and φ̄ are ≤ CT^{γ−3+ε′}ρ^γ. The metric: ḡ−g_{b₀} has the orders (⟨(2,0)⟩₀,3+ε_𝓘) with norm ≤ CT^{−3+ε_𝓘+ε′}. The same holds after pull-back by φ_{−s}, |s| ≤ s₁, with s-derivatives. Therefore, with (5.2),
- (10.4) ‖χ₋φ̄∘φ_{−s}‖ in the norm (5.3) ≤ CT^{−ε₂}, ε₂ := min(5/2−γ₋,½−ε_𝓘)−ε′ > 0,

since γ−3+ε′+a(γ) is linear in γ, with the values γ₋−5/2+ε′ and ε_𝓘−½+ε′ at the ends, and γ₋ < 2. *In the unweighted norm with remainder order 3+ε_𝓘 the field φ̄ is not small (it has the size T^{ε_𝓘+ε′}). This is the reason for the family of norms in 5.1.*

## 10.3 Perturbations up to the slab
**The background with the correct mass at infinity.** Let x ∈ 𝒳, dist(x,x₀) = ε, with the parameters b₁ = (𝔪₁,𝔞₁), v. *Normal form.* Apply φ_v^{−1} near infinity as in Lemma 9.2 and extend it to a diffeomorphism that is O(ε)-close to the identity on compact sets. So we may take v = 0. Since (2,k), (3,k) ∈ 𝓔₀, the 𝔞₁-part of the data is of the class of the perturbation. So relative to g_{𝔪₁}, |𝔪₁−M_i| ≤ ε, the perturbation is O(ε) with orders (𝓔₀′,3+ε₀) at I⁰.
 Let u₀ be such that φ̄ = 0 and ḡ = g_{M_i} for t\* ≤ u₀, r large; u₀ may be replaced by any smaller number. Put 𝔤 := ḡ+2χ₁(𝔪₁−M_i)r^{−1}dU², χ₁ = 1 on {U ≤ u₀−1, r ≥ R′+1}, χ₁ = 0 for U ≥ u₀−½ or r ≤ R′. So 𝔤 = g_{𝔪₁} near infinity for U ≤ u₀−1. For large r the transition region is an outgoing Vaidya metric. Its Ricci tensor is there a multiple of (𝔪₁−M_i)∂_Uχ₁r^{−2}dU². So
- (10.5) Ric(𝔤)−2dφ̄⊗dφ̄ = O(ε), in the class (⟨𝓔^C+1⟩′,∞) at 𝓘⁺ (exponent 2 in the (11) component only), and zero near I⁰; □_𝔤φ̄ = O(ε), zero for large r.

**Boosts.** Let Θ_s, |s| ≤ s₁, be diffeomorphisms of {τ ≤ τ₁+2}, smooth in s, Θ₀ = id, equal to φ_{−s} (constructed with τ) on S_T, given near I⁰∪𝓘⁺ by the flow of the same vector field, and arbitrary for bounded r in the past of S_T. Near I⁰∪𝓘⁺ the field is a boost about the event τ = 0, r = 0, that is a boost about t = 0 plus T times a translation, both cut off. It is a b-vector field tangent to 𝓘⁺∩{r^{−1} = 0 = t\*/r}, and an isometry of the Minkowski metric where the cut-offs are 1. These are the only properties used in the proofs of H1 Lemmas 3.18 and 3.19. So g⁰ := Θ_s\*𝔤 and φ⁰ := φ̄∘Θ_s satisfy (4.1): at 𝓘⁺, ḡ−g_{M_i} is smooth in ρ, of order 1 in the (11) component and 2 in the others, by Lemma 10.1.3 for bounded U, whose proof for bounded u does not use decay.

**Theorem 10.2 [proved].** *Fix x₀ and T. There are ε_T, C_T and a number d₃, which does not depend on x₀ and T, such that for each x ∈ 𝒳 with dist(x,x₀) = ε < ε_T (in the topology with D ≥ d₃ derivatives) and |s| ≤ s₁ there are solutions (g_s,φ_s) of (1.1) on {𝔱\*(τ,·) ≤ 3}, isometric to regions of the maximal development of x by isometries that are compatible for different s, with*
- *(10.6) g_s = Θ_s\*𝔤+k_s, φ_s = φ̄∘Θ_s+f_s, (k_s,f_s) ∈ 𝒜^∞, norm ≤ C_Tε with a fixed number of derivatives, smooth in s, Υ_{E^Υ}(g_s,Θ_s\*𝔤) = 0 on {𝔱\* ≥ 1}.*

*Proof.* Apply Theorem 4.4 with 𝒟 = Θ_s^{−1}(J⁺(Σ₀)∩{𝔱\*(τ,·) ≤ 3}), Σ = Θ_s^{−1}(Σ₀), g⁰ = Θ_s\*𝔤, φ⁰ = φ̄∘Θ_s. The assumptions of 4.1: 𝒟∩{r ≤ R₁} is a compact subset of the globally hyperbolic development of x₀, for each R₁; r is not a coordinate near the center, but there only the compact part of the argument is used; the 1-forms in E^C, E^Υ are extended smoothly by zero toward the center. For r ≤ M_f in the late part, cut 𝒟 at the space-like surface {r = M_f}. 𝒬(0,0) is (10.5), O(ε) in 𝒮. Cauchy data: pull back the data of x and use 4.5.1 with the background Θ_s\*𝔤. (A, B in Lemma 4.1 are bounded but not small: ∂₁(rφ̄) and the (11) component of ḡ−g_{M_i} are of size O(1), O(r^{−1}). Theorem 4.2 allows this.) Corollary 4.5 gives (1.1) and the gauge condition for Υ_{χ₀E^Υ}. For different s the solutions are regions of the same maximal development.
 *The number of derivatives.* The losses in Theorems 4.2–4.4 come from Sobolev embeddings, the fixed number of integrations at 𝓘⁺ and I⁰, and H2 Theorem 12.4. They depend on the weights only, not on x₀ or T. This matters, because the topology of 𝒳 is fixed before x₀. ∎

## 10.4 The gauge 1-form of the late solution
**Lemma 10.3 [proved].** *Let g_s = φ_{−s}\*ḡ+k_s on S_T as in Theorem 10.2 (there 𝔤 = ḡ, Θ_s = φ_{−s}). Then h^e_s := g_s−φ_{−s}\*g_{b₀} has the order (⟨𝓔^C⟩,3+ε_𝓘), and ϑ^e_s = Υ_{E^Υ}(g_s,φ_{−s}\*g_{b₀}) has the orders (6.2).*
*Proof.* 1. By Lemma 10.1.3, ḡ−g_{b₀} = 𝖠dU²+𝖡dUdr, 𝖠 = 2(m−M_f)/r+O(ρ²), 𝖡 = O(ρ²), dU = dx¹+O(ρ²). So it has the orders ⟨(2,0)⟩₀, and φ_{−s}\* preserves this class (H1 (3.42), (3.44)).
2. H1 (4.4): Υ₀(g,g₁)_λ = g_{λκ}g^{μν}(Γ(g)−Γ(g₁))^κ_{μν}. With g₂ = φ_{−s}\*ḡ, g₁ = φ_{−s}\*g_{b₀}, 𝖢 = Γ(g₂)−Γ(g₁),
- (10.7) Υ₀(g_s,g₁)_λ−Υ₀(g_s,g₂)_λ = (g_s)_{λκ}g_s^{μν}𝖢^κ_{μν}. **No derivative of k_s occurs.**

 (An arbitrary metric of class ⟨𝓔^C⟩ does not satisfy (6.2): ∂₁h₀₀ has only the order 𝓔^C.)
3. For s = 0 and k_s = 0 the right side is O(ρ²)dU+O(ρ³)dr, and in the frame 𝖢_{λμν} has order 1 only for λ = μ = ν = 1, and order ≥ 2 otherwise (`gauge_ivp/check.py` 1). Pull back by φ_{−s}: dU ↦ a(ω)dx¹+O(ρ) with components of order ≥ 1 in the other directions (second report 1.5). So the trace is O(ρ²)dx¹+O(ρ³), and 𝖢 has order 1 only in (111).
4. Terms with k_s: the order-1 part of 𝖢 is contracted with k_s^{11} ~ (k_s)₀₀, exponents 𝓔^C+1, and it contributes to λ = 1. All other terms have exponents in 𝓔^tot+2 ⊂ 𝓔^C+1, because 𝓔^tot+1 ⊂ 2𝓔^tot ⊂ 𝓔^C.
5. The zeroth order part of Υ_{E^Υ}: −E^Υ𝖦(g₂−g₁) plus products of ρ, g₂−g₁, k_s. The leading part of g₂−g₁ is a multiple of ρ(dx¹)²; its trace is O(ρ²) relative to it, and the contraction with 𝔠^Υ = r^{−1}dt gives a multiple of ρ²dx¹. The rest has order ≥ 3, with exponents in 𝓔^C+1.
6. Υ_{E^Υ}(g_s,g₂) = 0. ∎

*Remark.* One cannot use φ_{−s}\*g₀ for the family, because φ_{−s}\* maps an r^{−1} trace-free part to a tensor with an r^{−1} part in the (1a) component. So Theorem 10.2 is solved for each s.

## 10.5 Proof of Theorem C
The statement is 12.3.
1. *Constants.* x₀ determines M_f, b₀, u₀. Fix β, κ, γ₋, Γ, and ε₁ from Theorem 6.7 for b₀. **ε₁ does not depend on T.**
2. *Choice of T.* By 10.2.1 fix T so large that (φ_{−s}\*(ḡ−g_{b₀}), φ̄∘φ_{−s}) and its ϑ have norms ≤ ½ε₁ in the sense of Definition 6.1 (with the parameter T in (5.3)). The norm of ϑ is bounded by that of φ_{−s}\*(ḡ−g_{b₀}) by (10.7) with k_s = 0.
3. *Choice of ε.* By Theorem 10.2 and Lemma 10.3, (h^e_s,φ_s) is an early family of size ½ε₁+C_T′ε. For fixed T the norms (5.3) and the unweighted norms are equivalent. Take ε so small that this is ≤ ε₁.
4. Theorem 6.7 gives the solution for 𝔱\* ≥ 1 (in τ). By Lemma 7.4 it is a region of the maximal development of x. (6.1) holds by Theorem 10.2.
5. *Conclusions.* Black hole, trapped surfaces, incompleteness: Lemmas 7.3, 7.4, and Penrose's theorem, as in 9.7. Rates: Theorem 6.7.3. Convergence to a subextremal Kerr metric near (M_f,0), in the boosted sense of Theorem A.
6. *Completeness of null infinity.* Theorem 7.2 with the initial surface of x. (7.1) for the region up to the slab: Theorem 10.2 with s = s(U) gives a metric Θ_s\*𝔤+k_s in coordinates that agree on the slab with those of Theorem 6.7. Θ_s\*𝔤 satisfies (7.1) relative to g_{M_i}: 𝔤−g_{M_i} has the (11) component 2(M_i−m)/r with m a function of (U,ρ), ∂_Um and ∂_U²m decaying like O(⟨U⟩^{−2}) and faster, and the other components O(ρ²). k_s: orders at I⁰, 𝓘⁺, with a constant that depends on T. For the late region: Theorem 6.7.3 relative to φ_{−s}\*g_{b₀}, whose difference from g_{M_i} is again in the first class of (7.1), and the bound for u ≤ −1 concerns only the first region. In the translated coordinate τ the factors ⟨τ⟩ and ⟨u⟩ are comparable with constants that depend on T. The initial surface is close to Λ{t = 0} with Λ close to 1 (boost s and v, small), after a translation by T.
7. *No trapped surface at the start.* If all round spheres of x₀ have positive outward null expansion, use Lemma 9.6.
8. *Data without symmetry and with momentum.* Lemma 9.4 applies to x₀ in place of x_s, since x₀ is static with φ = 0 near infinity. ∎

---

# 11. Not resolved, and limits

1. **Statement 2.6.** It is used in Theorem 3.6 and hence in all three theorems. What must be done: write H1 Sections 11.4–11.7 for the operator P̂ and check each estimate. I found no step in these proofs that uses more than 3.4.2 (i)–(iii).
2. **H1 and H2 are unrefereed preprints.** The verification of their estimates, in particular H1 Theorem 10.1 (which uses other preprints on constraint damping and mode stability), H2 Theorem 11.1, and the low-energy analysis, is outside this text.
3. Exponents 1 < Re z ≤ 3/2 (the range of H1 for vacuum). The scalar stress then has fewer than 5+ε₊ orders at ι⁺, and Φ̂ would have to depend on φ̃. Not done.
4. Developments without Killing fields in the neighborhoods 𝒰 of Theorems B and C. Only data without symmetry are constructed (9.4). A proof could use the scalar-jet construction of V2, which needs the surjectivity of the linearized constraint map with prescribed scalar field in weighted spaces, with the Fredholm argument and the exact Kerr end. Not done.
5. Lemma 9.1 is proved by the method of KU, with the last sphere slightly inside the horizon. KU state the Schwarzschild version in Remarks 5.2 and 5.3 without a detailed proof.
6. The estimates of DR are quoted. The extension principle (10.2) was not read by me.
7. The radius of 𝒰 in Theorem C depends on x₀ and has no lower bound here near the threshold of black hole formation.
8. 𝒳 is a restricted class (9.1). The theorems say nothing on data with slower or less regular decay, on generic data, or on threshold data. **They are not a proof of weak cosmic censorship.** They give its conclusion on open sets of the space 𝒳.
9. The interior of the black hole is not described.
10. This text was not refereed.

---

# 12. Final statements

Common hypotheses: **(H)** the statements 2.1–2.5 and 2.7–2.11 of H1 and H2 are correct; **Statement 2.6** holds.

## 12.1 Theorem A
*Assume (H) and Statement 2.6. Let b₀ = (𝔪₀,𝔞₀), |𝔞₀| < 𝔪₀. Let ε₀ > 0 and let 𝓔₀ ⊂ ℂ×ℕ₀ be an index set with j𝓔₀ ⊂ 𝓔₀ for all j ∈ ℕ and min Re 𝓔₀ > 3/2 (𝓔₀ = ∅ is allowed). Let 3/2 < β < min(2,min Re 𝓔₀). There are ε > 0, D₀ ∈ ℕ, 0 < ε_𝓚 < ε₊ < ε_𝓘 < ε₀, κ ∈ (2,β+1), and C such that the following holds. Let |b₁−b₀| < ε, and let (γ,k,φ₀,φ₁) be smooth data on Σ = {t_IVP = 0, r ≥ 𝔪₀} that satisfy (8.1) and*
- *γ−γ_{b₁}, φ₀ ∈ H_b^{∞,(𝓔₀,3+ε₀)}(Σ), k−k_{b₁}, φ₁ ∈ H_b^{∞,(𝓔₀+1,4+ε₀)}(Σ), with norms < ε for D₀ derivatives.*

*Then there are Kerr parameters b with |b−b₀| ≤ Cε, a boost s with |s| ≤ Cε, a metric g, and a function φ on φ_s(Ω), Ω = {t_IVP ≥ 0, r ≥ 𝔪₀}, such that:*
1. *Ric(g) = 2dφ⊗dφ, □_gφ = 0, and (g,φ) induces the given data, transported by φ_s, on φ_s(Σ).*
2. *g converges to g_b: g−g_b = O(t\*^{−2−ε_𝓚}) for bounded r, O(r^{−1}(t\*/r)^{−2−ε_𝓚}) for r ≤ ct\*, O(t\*^{−1}log t\*) for ct\* ≤ r ≤ c^{−1}t\*, O(r^{−1}) for r ≥ c^{−1}t\*, t\* ≥ 1, relative to the reference metric (1−χ_𝓚)φ_{−s}\*g_{b₀}+χ_𝓚g_b (b₁ in place of b₀), for a fixed small c > 0, with all derivatives along t\*∂_{t\*}, r∂_x.*
3. *|φ| ≤ Cr^{−1}(1+t\*)^{−(β−1)} for r ≥ ct\*, |φ| ≤ Ct\*^{−β} for r ≤ ct\*, |∂φ| ≤ Ct\*^{−κ} for bounded r, t\* ≥ 1; rφ has a limit at 𝓘⁺ for each fixed t\*, ω.*
4. *(Completeness.) The conclusions 1 and 2 of Theorem 7.2 hold, for domains B in φ_s(Σ) bounded by large spheres. If the data are the restriction of data on a complete surface, then the maximal development possesses a complete future null infinity in the sense of Christodoulou (7.1).*
5. *There is r₂ > 𝔪₀ such that the spheres {t\* = const ≥ 3, r = r₂} are closed trapped surfaces, and no future-directed causal curve from {r ≤ r₂} reaches r → ∞ with bounded t\* in φ_s(Ω).*

## 12.2 Theorem B
*Assume (H) and Statement 2.6. Let 𝔪₀ > 0, ε₀ > 0, and let 𝓔₀ be as in 9.1. Let 𝒳 be the space of 9.1 with its topology (fixed exterior radius R_\*, D derivatives, D from 9.1). Then there is a nonempty open set 𝒰 ⊂ 𝒳 such that each x ∈ 𝒰 has the following properties.*
1. *x is a smooth, complete, one-ended datum on ℝ³ with φ not identically zero. It contains no closed trapped surface, of any shape, and every point of the initial surface is visible.*
2. *The maximal development contains closed trapped surfaces and a nonempty black hole region, and it is future null geodesically incomplete.*
3. *Future null infinity is complete in the sense of Christodoulou.*
4. *After a finite time the exterior satisfies 12.1.2 and 12.1.3 with a Kerr metric near Schwarzschild of mass 𝔪₀.*

*No symmetry is assumed. 𝒰 contains data whose only symmetry is the identity, and data with nonzero total linear momentum. (Nothing is claimed on Killing fields of the developments.)*

## 12.3 Theorem C
*Assume (H), Statement 2.6, the decay theorems of DR in the form (10.1)–(10.3), and the extension principle of 10.2. Let x₀ be a smooth, one-ended, asymptotically flat, spherically symmetric datum on ℝ³ for (1.1), of any size, such that*
- *φ₀, φ₁ have compact support, and outside a compact set x₀ is a static Schwarzschild slice;*
- *the maximal development contains a round closed trapped surface.*

*Let 𝒳 be the space of 9.1 with reference ends near the Schwarzschild metric of the mass of x₀ at infinity, with a large fixed exterior radius. Then x₀ ∈ 𝒳, and x₀ has a neighborhood 𝒰 in 𝒳 such that each x ∈ 𝒰, without any symmetry assumption, has the properties 2, 3, and 4 of Theorem B, where the final Kerr metric is near the Schwarzschild metric of mass M_f, the final mass of x₀. If all round spheres of x₀ have positive outward null expansion, then no x ∈ 𝒰 contains a closed trapped surface. 𝒰 contains data whose only symmetry is the identity.*

## 12.4 What is proved without Statement 2.6
Theorems 3.7, 4.2, 4.3, 4.4, 7.2, Lemmas 3.1, 6.2, 6.6, 7.3, 7.4, 9.3, 9.4, 9.6, 10.3, and Theorem 10.2 do not use it (they use the parts of H1 and H2 that are named there). Theorem 3.8 and everything after 6.5 uses it.

---

# 13. Evidence

| part | basis |
|---|---|
| Lemma 3.1, Theorems 3.7, 3.8 | proof here; the model statements 2.3, 2.4 are from H1 Section 9 |
| Theorem 3.6 | proof here; Statement 2.6 is assumed, supported by reading H1's proofs for the uses of the operator |
| Section 4 | proof here; structure of L from H1 Proposition 5.11; algebra by computer (`check.py` 2, 3) |
| Section 5 | proof here, H2 Section 13; weights by computer on random parameters (`check.py` 1) |
| Section 6 | proof here, given 2.6–2.11; kernel by numerical test (`check.py` 4) |
| Section 7 | proof here, no input from H1 except the asymptotics |
| Section 9 | proof here, except the gluing step, which follows KU |
| Section 10 | proof here, given DR and the extension principle; identities in `gauge_ivp/check.py` |
| numerical evidence for the theorems | none |

**What a referee should check first.** (1) Statement 2.6 and 3.4.2. (2) Lemma 3.1.3 and the induction in Theorem 3.7. (3) Theorem 4.2, Step 3, item 4: the choice of c(k). (4) Theorem 7.2, Step 2(c): variation at fixed u. (5) Lemma 6.6.2(i). (6) Lemma 10.1(b).

**Differences to the numbering of V2.** H1 11.11 → 11.10, 11.12 → 11.11, 11.13 → 11.12, 11.15 → 11.14, 11.17 → 11.16, 11.28 → 11.25, 11.29 → 11.27, 11.31 → 11.28, 11.44 → 11.41, 11.49 (Cor.) → 11.46, 11.52 → 11.49, 11.59 → 11.56, 11.60 → 11.57, 11.62 → 11.59, 11.66 → 11.63, 11.68 → 11.65, 11.69 → 11.66; Sections 12 and 13 unchanged; Lemmas 3.17, 3.18 → 3.18, 3.19. Equation numbers were computed from the TeX source and compared with the PDF.
