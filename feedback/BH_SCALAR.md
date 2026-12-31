# Black hole stability for the Einstein–massless scalar field system without symmetry (2026-12-30)

One author, one session, no second reader. Symbolic checks: `bh_scalar/check.py`, `bh_scalar/check.log` (7 seconds, all pass).

**Marks.** PROVED: the argument is written here, given the cited theorems named in the statement. PROOF OUTLINED: the structure is written, and the remaining checks are listed. CONDITIONAL: needs a named unproved hypothesis. CITED (read): I read the statement in the arXiv TeX today. CITED (not read): known to me only through another source.

**Sources, short names.** HV = Hintz–Vasy 1606.04014. HKN = Hintz 1612.04489. HPV = Hintz–Petersen–Vasy 2508.06620. H1 = Hintz 2606.28253 (nonlinear stability of subextremal Kerr). H2 = Hintz 2606.28008 (linear waves, tame estimates). KU = Kehle–Unger 2211.15742. "Label" means the TeX label in the source.

## 0. Results

| no. | statement | status |
|---|---|---|
| 0.1 | **Theorem 1 (Λ > 0).** Small perturbations, without symmetry, of Schwarzschild–de Sitter data with a small scalar field converge exponentially to a slowly rotating Kerr–de Sitter black hole, and φ converges to a constant | **PROVED, given HV** (Sections 1–3) |
| 0.2 | **Theorem 2.** The same near each subextremal Kerr–de Sitter black hole | PROVED, given HPV, the mode stability of linearized gravity (claimed: Padhi, Zenodo 24146364), and Hintz 2608.25868 for the scalar field (3.6) |
| 0.3 | **Theorem 3 (collapse, Λ > 0).** There is a nonempty **open** set of regular Einstein–scalar data without symmetry that form a black hole. No point of the initial ball is in the black hole. The region up to and beyond the cosmological horizon exists for all future time and converges to Kerr–de Sitter | **PROVED, given HV and the KU construction** (Section 4) |
| 0.4 | **Λ = 0.** H1 uses a wave gauge and a Nash–Moser iteration, as HV does. The scalar field enters its linear structure as one more component of the metric | PROOF OUTLINED, six checks, of which I did two and a half (Section 5) |
| 0.5 | No proof of black hole stability with a scalar field and without symmetry was found, for Λ > 0 or Λ = 0, human or AI-written | search result, about 60 queries (Section 6) |

- 0.6 **Why 0.1 is short.** The linear theorem of HV (label `ThmAsyExpMain`) is stated for operators on *any* stationary vector bundle E. I apply it with E = S²T\*M ⊕ ℝ. At φ = 0 the linearized operator is block diagonal. So nothing in the hard part of HV is repeated.
- 0.7 **Plain meaning.** With a positive cosmological constant, the missing theorem is proved, if HV is correct. It gives the first item in this project with all four properties: collapse, matter, no symmetry, and an open set of data.
- 0.8 **What it is not.** It is not weak cosmic censorship for Λ = 0. For Λ > 0 there is no null infinity of the usual kind. The replacement is the completeness of the region seen by an observer who stays outside the black hole. Nothing is claimed far beyond the cosmological horizon.

---

# 1. The coupled system for Λ > 0

Conventions of HV: signature (+,−,−,−), □_g = −∇^μ∇_μ, G_g r = r−½(tr_g r)g, (δ_g r)_μ = −∇^ν r_{μν}, δ_g\* = symmetric gradient.

- (1.1) Ric(g)+Λg = 2dφ⊗dφ, □_gφ = 0.

The Ricci tensor with lower indices does not change under g → −g. So the matter term has the same sign as in signature (−,+,+,+).

Fix b₀ = parameters of a Schwarzschild–de Sitter metric, 9ΛM² < 1. From HV: metrics g_b for b near b₀ in the 4-dimensional parameter space B; Y = [r₋−ε_M, r₊+ε_M]×S²; Ω° = [0,∞)_{t\*}×Y; Σ₀ = {t\* = 0}; g_{b₀,b} = (1−χ)g_{b₀}+χg_b with χ(t\*) = 0 for t\* ≤ 1, = 1 for t\* ≥ 2; gauge 1-form Υ(g) = g g_{b₀}^{−1}δ_gG_g g_{b₀}; the modified symmetric gradient δ̃\* (constraint damping, label `EqKeySCPDeltaTilde`).

**Gauge-fixed system.** Unknowns g = g_{b₀,b}+g̃ and φ = c+φ̃, with c ∈ ℝ:
- (1.2) Ric(g)+Λg−2dφ̃⊗dφ̃−δ̃\*(Υ(g)−Υ(g_{b₀,b})−θ) = 0,
- (1.3) ½□_gφ̃ = 0.

The constant c is not in (1.2), (1.3). It enters only through the initial data of φ̃. This is the use of the exact symmetry φ → φ+c.

**Lemma 1.1 (constraint propagation) [PROVED].** *Let (1.2), (1.3) hold. Then η := Υ(g)−Υ(g_{b₀,b})−θ satisfies δ_gG_gδ̃\*η = 0. This is the same homogeneous equation as in vacuum.*
*Proof.* Apply δ_gG_g to (1.2). The Bianchi identity gives δ_gG_gRic(g) = 0, and δ_gG_g g = 0. A direct computation (`check.py` 2) gives
- (1.4) δ_gG_g(2dφ⊗dφ) = 2(□_gφ)dφ,

which is zero by (1.3). ∎

**Constraint equations.** Data are (h,k,φ₀,φ₁) on Σ₀, φ₁ = Nφ with N the unit normal. The constraints are (1.1) contracted with N after G_g:
- (1.5) [G_g(Ric+Λg−2dφ⊗dφ)](N,·) = 0.

They contain only (h,k,dφ₀,φ₁). For x = i_{b₀}(h,k) (label `PropKdSIn`, which does not use the constraints) one has η = 0 on Σ₀. Apply G_g to (1.2) and contract with N: by (1.5), (G_gδ̃\*η)(N,·) = 0 on Σ₀. With η = 0 on Σ₀ this gives the vanishing of the normal derivative of η, as in HV (proof of `ThmKdSStab`). By Lemma 1.1 and uniqueness, η = 0. So a solution of (1.2), (1.3) with constrained data solves (1.1).

# 2. The linearized system

Linearize (1.2), (1.3) in (g̃,φ̃) in the direction (r,ψ), around (b,g̃,φ̃), g = g_{b₀,b}+g̃:
- (2.1) 𝓛(r,ψ) = ( L_{b,g̃}r−4dφ̃⊗_s dψ, ½□_gψ+½(D_g□)(r)φ̃ ),

where L_{b,g̃} is the operator of HV (label `EqKdSStabLinP`), and
- (2.2) (D_g□)(r)φ̃ = r^{μν}∇_μ∂_νφ̃+(∇^μr_{μν}−½∂_ν tr r)∂^νφ̃.

(So it contains r with at most one derivative, and dφ̃ with at most one derivative.)

Put E = S²T\*M ⊕ ℝ, with trivial second factor. This is a stationary vector bundle in the sense of HV, Section 5.1.

**Lemma 2.1 [PROVED].** *2𝓛 satisfies the assumptions of HV on operators (labels `ItAsySm1Sym`, `EqAsySm2RadialSubpr`, `ItAsySm3Trapped`, `EqAsyExpOpFull`–`EqAsyExpDecTame`), with β̂ ≥ 0.*
*Proof.*
1. *Principal symbol.* Both diagonal entries have principal symbol G ⊗ Id after multiplication by 2. The off-diagonal entries of (2.1) have order at most 1. So the principal symbol is scalar.
2. *Stationary part.* At φ̃ = 0, g̃ = 0 the off-diagonal entries vanish. For t\* ≥ 2 the operator is L_b ⊕ ½□_{g_b}, stationary and smooth.
3. *Horizons (radial points).* HV write for the scalar operator: "The scalar wave operator □_{g_b} is the simplest example; one has β̂_± = 0". For the tensor block HV show β̂ ≥ 0 (their Section 9.2). For the direct sum β̂ is the minimum. So the threshold s > ½+α sup β−β̂ is the same as in vacuum. The scalar field needs no other condition at the horizons.
4. *Trapped set.* For the scalar block the left side of `EqAsySm3TrappedSubpr` is zero with Q = 1 (HV, the same sentence). For the tensor block use the Q of HV. Take Q ⊕ 1.
5. *Non-stationary part.* 𝓛−(L_b ⊕ ½□_{g_b}) has the coefficients of HV and in addition: dφ̃, ∂²φ̃, and Γ(g)·dφ̃. These are products of smooth functions of (g_{b₀,b}+g̃) with at most two derivatives of φ̃. So they are in H̄_b^{s,α} if (g̃,φ̃) ∈ H̄_b^{s+2,α}, and the tame Lipschitz bound `EqAsyExpDecTame` holds by the product estimates `LemmaAsyExpLocalHs`. The shift by 2 is the one that HV use for g̃. ∎

**Lemma 2.2 (non-decaying resonances of the scalar block) [PROVED here; also CITED].** *On Schwarzschild–de Sitter space, the generalized modes Σ_j e^{−iσt\*}t\*^ju_j(x), u_j ∈ C^∞(Y), Im σ ≥ 0, of □_{g_{b₀}} are the constants.*
*Proof.* Decompose in spherical harmonics. Let μ = 1−2M/r−Λr²/3, dr\* = dr/μ.
1. *Im σ > 0.* In the static region the mode is e^{−iσt}v(r)Y_l with −(μr²v′)′+l(l+1)v = σ²(r²/μ)v. Smoothness at the horizons gives v ~ e^{iσ|r\*|}, so v decays exponentially as |r\*| → ∞. Multiply by v̄ and integrate: ∫μr²|v′|²+l(l+1)∫|v|² = σ²∫(r²/μ)|v|². All integrals converge. The left side is ≥ 0. So v = 0, or σ² ≥ 0. The second is impossible for Im σ > 0.
2. *σ real, σ ≠ 0.* Im(μr²v′v̄) is constant in r. At r₊ it is σr₊²|v|², at r₋ it is −σr₋²|v|². So v vanishes to leading order at both horizons. The ordinary differential equation has a regular singular point there, so v = 0.
3. *σ = 0, no power of t\*.* v is smooth on [r₋,r₊]. Multiply (μr²v′)′ = l(l+1)v by v̄ and integrate. The boundary terms are zero, since μ(r_±) = 0. So v′ = 0, and l = 0.
4. *Powers of t\*.* The coefficient of the highest power is a mode. For σ ≠ 0 it is zero, by 1 and 2. For σ = 0 it is a constant C, and by differentiation in t\* it is enough to exclude Ct\*+f(r) (the part with l ≥ 1 is zero by 3). For such a function r²□ is the r-derivative of −r²μf′+r²μF·C up to sign, where t\* = t−∫F and μF = ±1 at the horizons with opposite signs (`check.py` 1). The flux at r₊ and r₋ must agree: r₊²C = −r₋²C. So C = 0.
5. *Outside the static region.* A smooth solution that vanishes in the static region has vanishing Frobenius data at the horizon, so it is zero in Y. ∎

Citations for the same fact: Bony–Häfner, Dyatlov, and Vasy (not read today); Hintz 2608.25868, Theorem `ThmI` (read): "the space of *generalized outgoing mode solutions at frequency* 0 is spanned by the constant function 1", for all subextremal Kerr–de Sitter spacetimes.

**The finite-dimensional space of modifications.** HV use, for the metric, the map z(b,g̃,(b′,b₁′,𝐜)) with 4+4+N_Θ parameters (label `EqKdSStabParamZ`). I add one real parameter c′ and define
- (2.3) z(b,(g̃,φ̃),(b′,b₁′,𝐜,c′)) = ( z_HV(b,g̃,(b′,b₁′,𝐜)), ½(D_g□)(χg_b′(b′))φ̃ ; Cauchy data (0,0) for r, (c′,0) for ψ ).

The second entry is the derivative of (1.3) in b. It is in H̄_b^{s,α}. Its values are in the data space D^{s,α}(Ω;E), which contains Cauchy data by definition (label `DefAsySmDataSpace`).

**Lemma 2.3 [PROVED].** *The map (2.3) satisfies the surjectivity hypothesis `EqAsyExpMainMod` at (b₀,0).*
*Proof.* At φ̃ = 0 everything is block diagonal, and the space of dual resonant states is the direct sum. For the tensor block HV prove surjectivity (proof of `ThmKdSStab`). For the scalar block, the space of dual resonant states with Im σ > −α is one-dimensional, by Lemma 2.2 (its dimension is the rank of the resonance). The Cauchy data (1,0) have the solution ψ = 1, which does not decay. So by `PropAsySmResNoAsy` their pairing with the dual state is not zero. ∎

Here α > 0 is chosen so small that both blocks have no resonance with −α ≤ Im σ < 0 and both satisfy the high energy estimate. This is `ThmAsySmMero` for E. Reducing α is permitted.

**Consequence.** `ThmAsyExpMain` of HV applies to 𝓛 on E. It gives, for each (b,g̃,φ̃) small in H̄_b^{16,α} and each data element d, a solution (r,ψ) ∈ H̄_b^{∞,α} and parameters (b′,b₁′,𝐜,c′), with the tame estimates of HV and the same losses. (Hypothesis β̂ ≥ −1: Lemma 2.1.) No smallness of the coupling beyond this is needed, because the theorem treats the coupled operator as one operator on E.

# 3. Theorem 1

**Theorem 1 [PROVED, given HV].** *Let Λ > 0, 9ΛM² < 1, c₀ ∈ ℝ. There are ε > 0 and α > 0 such that the following holds. Let (h,k,φ₀,φ₁) be smooth data on Σ₀ that satisfy the constraints (1.5), without any symmetry assumption, with*
*‖h−h_{b₀}‖_{H²¹}+‖k−k_{b₀}‖_{H²⁰}+‖φ₀−c₀‖_{H²¹}+‖φ₁‖_{H²⁰} < ε.*
*Then there are parameters b near b₀ of a Kerr–de Sitter black hole, a constant c near c₀, a 1-form θ in a fixed finite-dimensional space of compactly supported 1-forms, and (g̃,φ̃) ∈ H̄_b^{∞,α}(Ω;S²T\*⊕ℝ), such that*
- *g = g_{b₀,b}+g̃ and φ = c+φ̃ solve (1.1) on Ω° = [0,∞)_{t\*}×Y and attain the data on Σ₀,*
- *Υ(g)−Υ(g_{b₀,b})−θ = 0,*
- *abs(g−g_b)+abs(φ−c) ≤ C_j e^{−αt\*} for t\* ≥ 2, with all derivatives in t\* and x up to any order j.*

*The map from data to (b,c,θ,g̃,φ̃) is smooth and tame.*

*Proof.* Shift φ, so c₀ = 0. Let
- B^s = ℝ⁴×ℝ^{4+N_Θ}×ℝ×H̄_b^{s,α}(Ω;E), 𝐁^s = D^{s,α}(Ω;E),
- Φ(b,b₁′,𝐜,c,g̃,φ̃) = ( left side of (1.2) with θ = θ_χ(b₁′)+ϑ(𝐜), left side of (1.3); γ₀(g̃)−(i_{b₀}(h,k)−γ₀(g_{b₀})), γ₀(φ̃)−(φ₀−c,φ₁′) ).

(φ₁′ is the t\*-derivative that corresponds to φ₁ under i_{b₀}(h,k). It is small with φ₁ and dφ₀.)
1. *Linearization.* DΦ = d is 𝓛(r,ψ)+z(…) = d, with z from (2.3), up to signs of the parameters. By Section 2 there is a right inverse with the estimate `EqKdSStabNMTameSol`, d = 10, the same numbers as in HV.
2. *Tame bounds of Φ.* (1.2) and (1.3) are second-order differential expressions, polynomial in derivatives and rational in g. The new terms are 2dφ̃⊗dφ̃ and g^{−1}∂²φ̃+Γ(g)·dφ̃. The estimates `EqKdSStabNMMapCont` follow from the same product estimates.
3. *Smoothing operators.* HV write that the presence of the vector bundle S²T\* "is inconsequential for this discussion". They are the identity on the finite-dimensional factor.
4. *Starting point* (b₀,0,0,0,0,0): Φ is the data error, small in 𝐁^{20}. The theorem of Saint-Raymond gives a zero of Φ.
5. *Constraints.* Section 1 gives η = 0, so (1.1) holds.
6. Pointwise bounds: Sobolev embedding. ∎

### 3.1 Table of steps

| step of HV | status for the coupled system |
|---|---|
| mode stability of linearized gravity (`ThmKeyUEMS`) | verbatim. It concerns the tensor block at φ = 0 |
| constraint damping (`ThmKeySCP`) | verbatim. The operator is the same, by Lemma 1.1 |
| high energy estimate (`ThmKeyESG`) | verbatim for the tensor block. Scalar block: skew-adjoint part zero |
| Fredholm theory, resonance expansion (`ThmAsySmMero`, `PropAsySmPert`) | verbatim, stated for a bundle E |
| non-smooth coefficients, tame estimates (`ThmAsyExpMain`) | verbatim, stated for a bundle E |
| modification space | one parameter more: (2.3), Lemma 2.3 |
| scalar resonances | Lemma 2.2, elementary |
| Nash–Moser | the same constants; one scalar component more |
| constraint propagation | (1.4), Lemma 1.1 |

- 3.2 **The quadratic source.** dφ̃⊗dφ̃ is O(e^{−2αt\*}). It is part of the nonlinear map Φ. It needs no separate treatment.
- 3.3 **The published remark.** HKN, remark after the main theorem: "Using the techniques developed in this paper, one can couple a massless neutral scalar field into the Einstein–Maxwell system and prove the global non-linear stability of the slowly rotating KNdS family with constant scalar field." Theorem 1 is the uncharged case with a written proof. I claim no novelty of the idea.
- 3.4 **Difference to the Maxwell field.** In HKN the charged background couples metric and Maxwell perturbations at first order. This forces a new trapping computation and a new mode analysis. HKN note that for zero charge the linearization "yields two decoupled equations". The scalar field is always in this easy case.
- 3.5 **Massive field.** For Ric+Λg = 2dφ⊗dφ−m²φ²g, □_gφ = m²φ, the identity (1.4) becomes 2(□_gφ−m²φ)dφ, again zero. The proof of Lemma 2.2 gives no mode at all with Im σ ≥ 0 if m > 0. So the theorem holds with φ → 0 and without the parameter c. [PROVED by the same argument]
- 3.6 **Theorem 2.** HPV prove the vacuum theorem near any subextremal Kerr–de Sitter metric under their Assumption 1.2 (mode stability of linearized gravity). Their abstract result (label `thm: lambda`) is also stated for a bundle E. The scalar input is `ThmI` of 2608.25868. The assumption itself is claimed by Padhi (Zenodo 24146364, November 2026, computer-assisted; its page says that it was made with substantial AI assistance and that no human expert has checked it yet). Lemmas 1.1, 2.1, and 2.3 do not use slow rotation, except the values at the horizons and at the trapped set, which are zero for □_g because □_g is symmetric. So Theorem 1 holds near each subextremal b₀, given these three works.

### 3.7 What a referee should check first
1. That `ThmAsyExpMain` has no hidden use of E = S²T\*. I read its statement, the local theory, the regularity theory, and the proof (HV Section 5) for this purpose. The text says "The vector bundle E is irrelevant for our arguments" at the local step, and uses only the listed symbol conditions at the global step.
2. That z may take values in Cauchy data. The statement permits it. An alternative is φ = cχ(t\*)+φ̃, with the constant switched on by the cutoff. Then the parameter enters through the compactly supported source [□,χ].
3. The tensor block at b ≠ b₀. It is unchanged from HV.

# 4. An open set of collapse data, Λ > 0

## 4.1 Lemma 4.1: regular spherical data that form an exact Schwarzschild–de Sitter black hole [PROVED by the KU method]
*For each k and each R_f ∈ (0,Λ^{−1/2}) there is a spherically symmetric solution of (1.1), of class C^k, with a regular center, and a space-like hypersurface Σ with these properties.*
- *Σ contains a closed ball K, regular at the center. The part of Σ outside a sphere of radius R₁ is {t\* = 0} in exact Schwarzschild–de Sitter space with φ constant, and K reaches to r = r₊+ε_M, beyond the cosmological horizon.*
- *φ is not constant in the ball {r < R₁}.*
- *For large T the hypersurface Σ_T = {t\* = T, r₋−ε_M ≤ r ≤ r₊+ε_M} lies in the exact Schwarzschild–de Sitter region of D⁺(K), and so do all later ones.*
- *Each point of K∩{r ≤ r_c} is in the past of the curve γ = {r = r_c}, r₋ < r_c < r₊.*

*Proof.* Signature (−,+,+,+), g = −Ω²du dv+r²dσ². The equations are (`check.py` 4)
- (4.1) ∂_v(r_v/Ω²) = −(r/Ω²)φ_v², ∂_v(r r_u) = −(Ω²/4)(1−Λr²).

1. On an outgoing cone, v ∈ [0,1], Ω² = 1, take φ_a = Σ_{j≤k+1}a_jχ_j(v) with disjoint bumps, abs(a) = δ₀. Solve r_vv = −rφ_v² backward from r(1) = R_f, r_v(1) = −η. For η ≤ η₀(δ₀), r_v(0;a) ≥ c(δ₀) > 0 on the whole sphere abs(a) = δ₀, by compactness. For small δ₀, r stays below Λ^{−1/2} on [0,1].
2. At v = 0 put de Sitter sphere data: r_u(0) = −(1−Λr(0)²/3)/(4r_v(0)) < 0. By (4.1) and Λr² < 1, r r_u decreases, so r_u < 0 on the cone.
3. r, Ω, and their derivatives are even in a. φ and its derivatives are odd. The Borsuk–Ulam theorem gives a\* with ∂_u^iφ(1;a\*) = 0 for 1 ≤ i ≤ k.
4. The last sphere has φ = 0 to order k (after a shift) and 1−2m/r−Λr²/3 = −4r_ur_v = 4ηr_u(1) < 0. So it is a sphere of Schwarzschild–de Sitter space, slightly inside the black hole horizon. Its mass tends to (R_f/2)(1−ΛR_f²/3) as δ₀, η → 0. Since ΛR_f² < 1, R_f is close to the black hole radius r₋ and not to r₊, and 9ΛM² < 1.
5. Attach exact Schwarzschild–de Sitter space for v ≥ 1, u ≤ u\*, and de Sitter space for v ≤ 0, u ≥ u\*. Solve to the past in a strip {u\*−e < u < u\*} up to the center, as in KU (proof of their Corollary 1). The width e does not depend on η. The horizon u = u_H satisfies u\*−u_H = O(η). So for small η the strip contains cones u < u_H. Choose Σ in the strip for v ≤ 1, with u < u_H. The sphere where it meets v = 1 has a radius R₁ slightly larger than r₋. Continue Σ for v ≥ 1 by the level set of t\* through this sphere, up to r₊+ε_M.
6. In exact Schwarzschild–de Sitter space the points of Σ_T with r ≥ r₋−ε_M have v → ∞ and u−u_H → 0 as T → ∞. So Σ_T is in {v ≥ 1, u ≤ u\*} for large T. All points of K with r ≤ r_c have u < u_H, so they are in the past of γ. ∎

- 4.1.1 The literature has this type of gluing for Λ > 0: arXiv 2611.34542, Theorem 2 (read), gives data on S³ with "The spacetime contains a region … isometric to a double null rectangle in the Schwarzschild–de Sitter spacetime". I use the lemma above because I need a little more than the horizon.
- 4.1.2 As for Λ = 0, this datum has a sphere that is almost trapped at the start. It is not a datum near the round threshold.

## 4.2 Theorem 3
Let x₀ be the datum of Lemma 4.1 on the ball K, k ≥ 30. Let 𝒰_ε be the set of all smooth data (h,k,φ₀,φ₁) on K that satisfy the constraints, without symmetry, and are ε-close to x₀ in a Sobolev norm of sufficiently high order N₀.

**Theorem 3 [PROVED, given HV and the KU construction in Lemma 4.1].** *There is ε > 0 such that for each datum in 𝒰_ε, and each extension of it to a larger initial surface, the maximal development (M,g,φ) has these properties.*
1. *It contains a region (Ω°_T,g) with Ω°_T = [T,∞)_{t\*}×Y. There g → g_b exponentially, with g_b a slowly rotating Kerr–de Sitter metric, and φ → constant exponentially. The curves r = r_c in this region have infinite proper length to the future.*
2. *There is a black hole: a nonempty set of points that no future causal curve connects to γ = {r = r_c}. It contains closed trapped surfaces.*
3. *No point of K∩{r ≤ r_c} is in the black hole. So the black hole forms in the evolution.*
4. *If the initial surface is a complete noncompact Cauchy surface, then M is future null geodesically incomplete.*

*The set 𝒰_ε is open in the space of all solutions of the constraints on K. No symmetry is assumed, and the scalar field is perturbed freely, inside and outside.*

*Proof.*
1. *Cauchy stability.* The region of the development of x₀ between K and Σ_T is compact, for the T of Lemma 4.1. So data ε-close to x₀ induce on a hypersurface near Σ_T data that are Cε-close, in H²¹×H²⁰, to exact Schwarzschild–de Sitter data with constant φ. The region Ω° depends only on Σ_T, because the lateral boundaries {r = r₋−ε_M} and {r = r₊+ε_M} are space-like. Apply Theorem 1.
2. *Black hole.* Take T′ large and ε small. For t\* ≥ T′, g is close to g_b, and b is close to b₀. In {r₋−ε_M ≤ r ≤ r₋−ε_M/2} the gradient of r is time-like, and r decreases along each future causal curve. So such a curve leaves Ω° through {r = r₋−ε_M}. The outward direction there is the future direction, so the curve does not return to Ω°. So these points are not in the past of γ. The spheres {t\*,r = const} in this region have both null expansions negative, because this is an open condition that holds for g_{b₀}.
3. *Initial ball.* For x₀, K∩{r ≤ r_c} is compact and in the open set I⁻(γ∩{t\* ≤ T₁}) for some T₁. By Cauchy stability this is true for data close to x₀.
4. Penrose's theorem. The null energy condition holds: Ric(L,L) = 2(Lφ)² ≥ 0 for null L. ∎

**What this says.** This is a statement of weak cosmic censorship type. For an open set of data without symmetry, with matter, an observer outside the black hole has an infinite future, sees no singularity from the collapse, and measures at late time a Kerr–de Sitter black hole.

- 4.2.1 **Proved here:** Lemmas 1.1–2.3, Theorem 1 as a consequence of the theorems of HV, Lemma 4.1 (by the steps of KU), Theorem 3. **Cited:** the linear and perturbative theory of HV, Saint-Raymond's theorem, the strip argument of KU, and Cauchy stability.
- 4.2.2 **Not covered:** the region far beyond the cosmological horizon. In vacuum its stability is known: Fournodavlos–Schlue 2408.02596, Hintz–Vasy 2409.15460. With a massless scalar field I found no statement. φ is expected to have a limit that is a non-constant function at future infinity. One would add the equation □_gφ = 0 to the scheme of 2409.15460. This is not needed for Theorem 3.
- 4.2.3 A singularity could form in the part of M outside D⁺(K). Theorem 3 makes no statement on it. It cannot influence Ω°.

## 4.3 Which spherical collapse data are inside such open sets?
**Corollary 4.2 [PROVED].** *Let x₀ be any Einstein–scalar datum with Λ > 0, with or without symmetry, whose development contains one hypersurface with data ε-close, in H²¹×H²⁰, to Σ₀ in a Schwarzschild–de Sitter space with constant φ. Then a neighborhood of x₀ in all data has properties 1 and 2 of Theorem 3.*

For Λ = 0 two more problems exist: the late slice crosses outgoing radiation, and one needs estimates up to null infinity (WCC_NEAR.md 3.4). For Λ > 0 both disappear, because Σ₀ is compact.

**What is missing for "each spherical collapse datum that forms a black hole":** decay of φ and of the mass to a subextremal Schwarzschild–de Sitter state, in 21 derivatives, along one sequence of late slices, for large spherical data. No rate is needed. Literature:
- Costa–Natário–Oliveira 1801.06549, main theorem (read): the cosmological region, *assuming* that along the cosmological horizon r → r_c, the mass tends to M, and ∂_uφ is bounded. So convergence is a hypothesis there, not a conclusion.
- Costa–Duarte–Mena 2212.12518 (abstract read): small data on a cone, exponential decay to de Sitter space, no black hole.
- I found no theorem that gives the convergence for general spherical collapse with Λ > 0. For Λ = 0 it is Dafermos–Rodnianski.
- *What must be true?* The total flux ∫(∂_vφ)²dv through the horizons is finite, because the renormalized mass is monotone. So the flux through late slabs tends to zero. With uniform higher bounds (red-shift at both horizons; there is no trapping problem for compactness arguments) a sequence of slices converges to a static solution, which is Schwarzschild–de Sitter with constant φ. *If it held:* the neighborhoods of Corollary 4.2 would cover all spherical data that form a subextremal black hole. [PROOF OUTLINED; the Nariai limit r₋ = r₊ must be excluded]

---

# 5. Λ = 0

## 5.1 Which proof to extend
**H1** is the best candidate. Reasons:
1. It solves Ric(g)−δ\*_{g⁰,E^C}(Υ(g)−ϑ) = 0 as a tensor wave equation. "Our analysis does *not* rely on an approximate reduction of the Einstein equation to the Teukolsky equation". There are no Bianchi or Teukolsky equations in which Ric = 0 must be replaced.
2. The linear input H2 allows bundles: "We allow for P₀ to act on sections of arbitrary vector bundles."
3. H2 proves the scalar input: Theorem `ThmA1Adm`: "□_g is 0-admissible with any 𝖿-weight in (−3/2,−1/2) and loss 0" (for all subextremal Kerr metrics; I replaced the symbols).

| | Klainerman–Szeftel, Giorgi–Klainerman–Szeftel, Shen, Szeftel | Dafermos–Holzegel–Rodnianski–Taylor | H1 |
|---|---|---|---|
| gauge | special spheres | double null, teleological | wave gauge |
| use of Ric = 0 | in all Bianchi, null structure, and Teukolsky equations (GKS: 263 occurrences of "Bianchi" in the TeX) | the same (69) | one equation, and the constraint propagation |
| data | difference O(r^{−3/2−δ}), no expansion | the same, codimension 3 | difference with a finite expansion in r^{−z}(log r)^k, Re z > 1, plus O(r^{−3−ε₀}) |
| new work for φ | sources ∇Ric and ∇²Ric; φ needs one derivative more than α | the same, and codimension 3 gives no open set in all data | one more component in a list of propositions |
| my size estimate | 150–300 pages | not useful for an open set | 40–80 pages of new text |

## 5.2 The scalar field in H1: what I checked
System: Ric(g)−2dφ⊗dφ−δ\*_{g⁰,E^C}(…) = 0, ½□_gφ = 0. The constraint propagation equation stays homogeneous by (1.4), which holds in any signature up to sign. Bundle E = S²⊕ℝ.

**Null infinity.** Signature (−,+,+,+), x⁰ = t+r, x¹ = t−r, φ = r^{−1}F(x¹,ω)+…. H1 orders the components as (00), (0a), trace, (01), (1a), trace-free part, (11), and needs a matrix A_h that is lower triangular and B_h that is strictly lower triangular (`PropExOpLin`, and `DefSDWAdm` of H2).

**Lemma 5.1 [PROVED].** *Insert the scalar component between the trace-free part and (11). Then the coupled operator has the form required in `PropExOpLin`. New leading entries:*
- *(row φ, column 00): A: 2∂₁(rφ), B: 2∂₁²(rφ), up to a common factor from the normalization,*
- *(row 11, column φ): A: −4∂₁(rφ), up to the same type of factor,*
- *all other new entries, also the diagonal entry of φ, are zero at leading order.*

*Proof.* `check.py` 3 computes the r^{−1} coefficient of (D_g□)(u)φ. Only u₀₀ gives one: −4(∂₁F·∂₁U+∂₁²F·U). The term from the trace part has ∂₀U in place of ∂₁U, so it is O(r^{−2}) in the class of error terms. The term −4dφ⊗_s dψ has at order r^{−1} only the (11) component, −4r^{−1}∂₁F·∂₁ψ. The components (1a), (01), (ab), (0a), (00) are O(r^{−2}) times derivatives tangent to infinity. The diagonal entry: □_g on scalars acts like on the trace-free part, whose diagonal entry in A_h is 0. ∎

So φ behaves exactly as a trace-free component of the metric. The entries 2∂₁(rh_ab), 2∂₁²(rh_ab) in the same positions of the table of H1 have the same structure.

**Lemma 5.2 [PROVED].** *Give φ the index set of the trace-free component, 𝓔_{𝓘,0} = 𝓔^C ∪ (1,0). Then 2dφ⊗dφ is in the source space of `DefExFwSrc`, and □_gφ maps into index set 𝓔^C+1.*
*Proof.* (∂₁φ)² has the exponents 2 and more, and the (11) component of a source is permitted to have the exponent 2 (𝓕_{11} contains 1+(1,0)). Every other component of dφ⊗dφ has at least the factor r^{−1} more, so its exponents are in 2𝓔^{tot}+1 ⊂ 𝓔^C+1, by condition (3) of `DefExP`. For □_gφ use Lemma 5.1 and the proof of `PropExFwL`. ∎

**Proposition 5.3 [PROVED, given H2].** *Let (h,φ) be small in the space 𝒳^k of H1, `CorDAdm`, with φ in the class of the trace-free component. Then the coupled operator is admissible relative to L_b ⊕ ½□_{g_b}. So the analog of `ThmDAdmReg` holds: forward solutions of the coupled linear system exist, have full regularity, tame estimates, and grow at most like t\*^{3/2} on compact sets.*
*Proof.* (i) The stationary model is 2-admissible: the tensor block by H1, `ThmAdm`; the scalar block is 0-admissible with loss 0, which is stronger, for the same weight interval; for the direct sum take orders that are admissible for both. (ii) The dual metric function is the scalar principal symbol. (iii) The coefficients of the new off-diagonal terms are dφ and ∂dφ. They have at 𝓘⁺ the form of Lemma 5.1, at future time-like infinity order 2+(order of φ), and on compact sets the order 2+ε_K > 2 of H1. ∎

- 5.2.1 This replaces the first hard step (existence and regularity for the coupled linear problem). In particular the loss of derivatives in the coupling is harmless, because the coupled operator is treated as one operator.

**Late time.** The scalar block has no zero energy bound state. But a term t\*^{−λ}·1 can occur in the late-time expansion of φ, with λ from the index set 𝓔^C, so λ > 1+2γ only. (The constant 1 is a zero energy solution that does not decay in r.) This is less than the rate 2+ε_K that H1 requires for the metric.
- *First line to check:* does this violate the decay hypothesis? **No.** Only dφ occurs in the system. d(t\*^{−λ}) = O(t\*^{−λ−1}) and λ+1 > 2+2γ > 2+ε_K, if ε_K < 2γ. The terms with angular number l ≥ 1 are t\*^{−λ−l}r^lY and are better. The shift symmetry φ → φ+c has here the role that gauge changes have for the metric.
- The source dφ⊗dφ has order ≥ 2λ+2 > 4+4γ on compact sets. H1 needs 4+ε_K. The source (D_g□)(r)φ has order > (2+ε_K)+2. Both are sufficient.

## 5.3 The statement and the list of checks
**Statement 5.4 [PROOF OUTLINED].** *Let (γ,k,φ₀,φ₁) satisfy the Einstein–scalar constraints on Σ = {t_IVP = 0, r ≥ 𝔪₀}, with (γ,k) close to subextremal Kerr data in the space `EqStMem` of H1 (finite expansion with exponents Re z > 1+ε₀, remainder O(r^{−3−ε₀})), and (φ₀,rφ₁) small in the same type of space. Then the development exists for all time, g → g_b at the rates of H1, φ → 0, and future null infinity is complete.*

| no. | check | needed decay of φ | known? | state |
|---|---|---|---|---|
| 1 | structure at null infinity, constraint propagation | φ = r^{−1}F+O(r^{−1−2γ−}) | yes | **done**: (1.4), Lemmas 5.1, 5.2 |
| 2 | linear coupled operator on dynamical backgrounds | dφ of order > 2 on compact sets, > 0 at time-like infinity | yes, linear: H2 | **done**: Proposition 5.3 |
| 3 | exterior region (H1 Section 5; `ThmEx0`, `ThmExPhg`): one component more in energy estimates and in the expansion | exponents Re z > 1 at space-like infinity | yes: Lindblad–Rodnianski and Luk–Oh treat the same coupling near Minkowski space | routine. Algebra done in Lemma 5.1; energy estimate not written |
| 4 | model operators for ½□ on Kerr and Minkowski (H1 Sections 8, 9): indicial roots −l and l+1; growing zero energy solutions r^lY_l with their corrections in t\*, for l ≤ 3 | – | elementary; simpler than the tensor case | not written |
| 5 | improvement of decay for the coupled system (H1 Section 11, six steps). The terms 4dφ⊗_s dψ and (D_g□)(r)φ are added to the term (L−L_b)u that H1 moves to the right side. They have the same weights as in `EqDAdmFw` | dφ of order 2+ε_K on compact sets | half done: weights checked above; each of the six steps must be repeated with the scalar expansion | **half done** |
| 6 | parametrization of approximate solutions (H1 Section 12) and Nash–Moser (Section 13): the expansion at time-like infinity must include φ and the source dφ⊗dφ, of order ≥ 2λ+2 | exponents of φ closed under the nonlinear terms: h receives the exponents 2λ, which are in the index set 𝓔₊ because j𝓔₊ ⊂ 𝓔₊ | yes | not written |

- 5.3.1 I found no line that fails. The most delicate new line is the one in 5.2 (late time), and it is solved by the shift symmetry.
- 5.3.2 For check 5, the known linear rates are much better than needed: t\*^{−3} on compact sets for □φ = 0 on Kerr with compactly supported data (Price's law; Dafermos–Rodnianski–Shlapentokh-Rothman for the full subextremal range, and others, not read today).
- 5.3.3 **Relation to statement (S) of WCC_NEAR.md.** Statement 5.4 is weaker in one way: the data must have an expansion or decay like r^{−3−ε₀}. H1 says that for data with only O(r^{−1−ε₀}) decay "new ideas will be required to treat them" (the gauge problems). For Theorem 4(a) of WCC_NEAR.md this is acceptable: its proof works with the data space of Statement 5.4. The result is then an open set in that data space, which is a smaller space with a stronger topology. It contains all data that are exactly Kerr outside a compact set with φ = 0 there, but also much more.
- 5.3.4 Known comments on H1: Physics Commons issue 2543 claims that a stronger expansion property (Conjecture 13.7 of H1) fails. Issue 11954 claims that the rate 2+ is sharp in this gauge. Neither contradicts the main theorem of H1. I did not referee H1.

## 5.4 The Klainerman–Szeftel route, for structureless data
The table of WCC_NEAR.md 4.2 stands. More precise decay conditions, with Γ_b ~ εr^{−1}u^{−1−δ}, Γ_g ~ ε min(r^{−2}u^{−1/2−δ}, r^{−1}u^{−1−δ}):

| step | needed for φ | supplied by |
|---|---|---|
| Raychaudhuri, incoming | e₃φ ∈ Γ_b | r^p-estimate and red-shift |
| Bianchi equations | ∇Ric ~ ∂φ·∂²φ, products Γ_b·Γ_b, Γ_b·Γ_g with one derivative | the same |
| Teukolsky source | ∇²Ric: **three derivatives of φ for two of the metric** | commute □_gφ = 0 as often as α plus one. The metric then enters with one derivative more than α controls. This is the borderline line of WCC_NEAR.md. It closes only if the top-order bound of the metric is recovered from the Bianchi equations, as GKS do at top order |
| energy and Morawetz estimate for □_gφ = 0 on the dynamical metric | – | Ma–Szeftel 2410.02341, Theorem `thm:main` (read): "E-M-F estimates" for scalar waves on perturbations of Kerr, abs(a) < m, first order in derivatives. Its use needs a bound for the low-order term and higher derivatives |
| mass and angular momentum laws | ∫(∂_u(rφ))²du finite | yes |

This route is longer but gives the original (S).

# 6. Search for prior work

**Result: no claimed proof, human or AI-written, of black hole stability with a scalar field and without symmetry, for Λ > 0 or Λ = 0.** Items found:

| item | what it claims |
|---|---|
| HKN 1612.04489, remark | the massless (and massive) scalar field can be added for Λ > 0. No proof |
| Hintz 2608.25868 | mode stability of the scalar equation on all subextremal Kerr–de Sitter spacetimes, m² ∈ [0,√2Λ]. Linear |
| Padhi, Zenodo 24146364 and GitHub kerr-de-sitter-stability-conjecture | mode stability of linearized gravity, so nonlinear stability in vacuum for all subextremal Kerr–de Sitter black holes. AI-assisted, computer-assisted, no Lean proof |
| Fang 2112.07183 | second proof of HV (bootstrap, H⁶ data), vacuum |
| HPV 2508.06620 | conditional vacuum theorem, full range |
| Hintz 2606.28253, Szeftel 2609.40068 | Kerr, vacuum, full range. No remark on a scalar field in either text |
| Lin, GitHub LeoLam233/kerr-newman-stability (12–21 December 2026) | nonlinear stability of all subextremal Kerr–Newman black holes, Einstein–Maxwell, wave gauge, data O(R^{−1−ε}) without expansion. Not peer reviewed, no Lean proof. **No scalar field.** If correct, its method for structureless data may remove the restriction of 5.3.3 |
| Fang–Giorgi–Wan 2612.34877 | Kerr–Newman, asymptotic region |
| Tresoldi 2611.03708 | Einstein–massless Dirac, spherical |
| Physics Commons | 7057 (massive scalar near Kerr, problem), 11890 (small black hole hit by a scalar wave; title only), 3899 (Kerr–Newman, problem). No solution on the massless scalar field without symmetry |
| Lin–Ning 2405.07728 | "Violation of Weak Cosmic Censorship in de Sitter Space": near-extremal charged black holes, a thought experiment with test matter. Not in conflict with Theorem 3 |
| richardsondx/lean-kerr-stability | Lean statement for vacuum. "The stability proof stays open" |

For the collapse theorem with Λ > 0 without symmetry (Theorem 3): nothing found.

*Count:* web search 8 (5 extended), page fetches 3, INSPIRE citation lists 12 (1606.04014: 215 entries; 1612.04489: 66; 2104.08222: 146; 2104.11857: 109; 2606.28253: 20; 2609.40068: 8; 2410.02341: 12; 2205.14808: 85; 2112.07183: 28; 2508.06620: 8; 1801.06549: 11; 2211.15742: 62; filtered by title and abstract), INSPIRE keywords 13, GitHub and Physics Commons 14. The arXiv search interface refused all queries (rate limit). Zenodo, alphaXiv, and Hexagon were covered by web search only. An item without index can be missed.

# 7. Two questions for each missing step

| step | what must be true for it to hold? | if it held, what would it imply? |
|---|---|---|
| Statement 5.4 (Λ = 0) | checks 3–6 of 5.3 | an open set (in the data space of H1) of collapse data without symmetry with complete null infinity: Theorem 4(a) of WCC_NEAR.md |
| (S) for data O(r^{−3/2−δ}) | the Klainerman–Szeftel scheme with the top-order count of 5.4, or the method of Lin | the same in the larger data space |
| convergence of all spherical collapse solutions, Λ > 0 | 4.3: finite flux, uniform higher bounds, no Nariai limit | a neighborhood of each spherical datum that forms a subextremal black hole satisfies Theorem 3 |
| expanding region with a scalar field | the scheme of 2409.15460 with one more wave equation | Theorem 3 with a complete future conformal boundary near the black hole |

# 8. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 survives a specialist, given HV | 95 % |
| Lemma 4.1 | 92 % |
| Theorem 3, given HV and KU | 90 % |
| Theorem 2, given the three cited works | 88 % |
| Padhi's mode stability is correct | not judged |
| Statement 5.4 is true, given H1 | 97 % |
| checks 3–6 need no new idea | 85 % |
| H1 itself is correct in its main theorem | 90 % |
| one focused campaign writes 3–6 in a form that a specialist accepts, one year | 25 % |
| the convergence in 4.3 can be written in one session | 40 % |
| somebody publishes Theorem 1 or more within two years | 50 % |

# 9. Next steps, ranked
1. **Referee Theorem 1 and Theorem 3.** Points: 3.7, Lemma 2.3, and Lemma 4.1 step 5.
2. **4.3**, convergence for spherical collapse with Λ > 0. It would extend Theorem 3 to neighborhoods of all such data, also near the threshold. It is a problem in spherical symmetry with compact slices.
3. **Checks 4 and 5** of 5.3, first the scalar block alone: □_gφ = 0 on the metrics of H1, with the expansion t\*^{−λ}·1.
4. Read Lin's Paper V, for structureless data.

# 10. Not checked
1. The proofs of HV outside Sections 2–5, 10, and 11 (mode stability, constraint damping, trapping): statements only.
2. H1 and H2: I read the introductions, the definitions, the structure propositions, the admissibility part, the main theorem with proof, and Theorem `ThmA1Adm` with proof. Sections 7–12 only in outline.
3. The proof of the KU corollary for the strip (Lemma 4.1 step 5): taken from KU, with Λ added.
4. The common factor in Lemma 5.1 (normalization ½ against the convention of H1). Only the triangular position matters.
5. Padhi's and Lin's proofs.

# 11. Sources
arXiv 1606.04014, 1612.04489, 2508.06620, 2112.07183, 2608.25868, 2606.28253, 2606.28008, 2606.27658, 2609.40068, 2410.02341, 2104.11857, 2205.14808, 2104.08222, 2408.02596, 2409.15460, 1801.06549, 2212.12518, 2211.15742, 2611.34542, 2612.34877, 2611.03708, 2405.07728. Zenodo 24146364. GitHub: jaideepsaipadhi/kerr-de-sitter-stability-conjecture, LeoLam233/kerr-newman-stability, richardsondx/lean-kerr-stability, OpenRSI-Foundation/physics-commons issues 2543, 3899, 7057, 11890, 11954.
