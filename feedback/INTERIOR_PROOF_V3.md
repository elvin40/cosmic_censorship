# Nonlinear stability of echoing solution 1 on a set of finite codimension: final version (V3, 2026-12-30)

This file replaces INTERIOR_PROOF_V2.md and INTERIOR_PROOF.md, which are unchanged. It contains the repairs asked for in REVIEW_INTERIOR_V2_ASTRA.md (called R3), LEAN_SPECTRAL.md (LS), and LEAN_ASSEMBLE.md (LA). Section 10 lists each point and its location.

**Labels.** PROVED: the argument is written here in full. It may use the existence theorem of Reiterer–Trubowitz (RT) and the external theorems listed in Section 1.4. PROOF OUTLINED: steps are missing. CONDITIONAL: an implication from a stated hypothesis. NUMERICAL: no error bounds. PROVED does not mean refereed by a human.

## 0. Summary

Solution 1 is the echoing (discretely self-similar) solution of Reiterer–Trubowitz. κ = 0.386144725…, K = 1.7227…, s_k = 3κ−(k−3/2)(1−κ). X^k = H^k×H^{k−1} on a ball slightly larger than the past cone.

| theorem | statement in short | status | standard met |
|---|---|---|---|
| **1** | Null geodesics that stay near the past cone of O for all time are its generators | PROVED, given RT | R1, R2, R3; **C** |
| **2** | The linearized half-period map S on X^k has essential spectral radius ≤ e^{Ks_k}, for all angular numbers together (k ≥ 1). The exceptional modes are the same on all levels (k ≥ 2) | PROVED | R1, R2, R3. **M** for: the estimate (3.9) implies discrete spectrum, projections, equality of the levels |
| **3 (i)** | k ≥ 5: for each small f without exceptional component there is a correction b, \|b\| ≤ C‖f‖², such that the solution converges to solution 1 at rate ρ^{τ/2π} | PROVED | R1, R2, R3. **M** for: hypotheses (H1)–(H13), (H21) imply the conclusion |
| **3 (ii), (iii)** | k ≥ 6: b is unique and Lipschitz in f with constant O(ε). The decaying data form a Lipschitz graph of finite codimension D | PROVED | R1, R2, R3. **M** for: (H1)–(H22) imply the conclusion |
| **3′** | k ≥ 6: all data whose solution stays near solution 1 for all time, without a rate, lie in one Lipschitz graph defined by the modes with \|z\| > 1 | PROVED | R3. **M** for the two-orbit estimate (`Interior.two_orbits`) from the same hypotheses |
| **Prop. 5.1** | The family contains solutions that are not spherically symmetric | PROVED | R1, R2, R3; **C** (and a proof without **C**) |
| **Prop. 5.2, 5.3** | Lower bound for the number of non-isometric solutions; for every d (k ≥ 6) a continuous d-parameter family of pairwise non-isometric solutions | PROVED. Version 2 claimed more than it proved; corrected | method proposed by R3; the text here has no reader |
| **5** | The past cone of the singular point, in the evolved region, is a C^{k−2} null hypersurface. Its rescaled geometry converges to that of solution 1 with k−4 derivatives, with the same κ | PROVED, with the corrected normalization of χ, χ̲ | R1, R2, R3 (R3: correct after this normalization) |
| **4** | One tuned parameter gives convergence to (λ²g₁, φ₁+c), with coordinates controlled near the initial slice only | CONDITIONAL on (M′) | R2 and R3 on earlier texts. **M** for the selection step (`Interior.theorem4`) |
| **(M′)** | The only exceptional modes are gauge, scaling, shift of φ, and one growing mode | NUMERICAL, not proved | – |

**Meaning of the last column.**
- **R1** = REVIEW_INTERIOR_PROOF.md (same kind of model as the author; it read version 1). **R2** = REVIEW_INTERIOR_PROOF_ASTRA.md (an independent model; version 1). **R3** = REVIEW_INTERIOR_V2_ASTRA.md (the same independent model; version 2). The repairs made in this version have not been read by anyone else. No human specialist has read any version.
- **M** = checked by Lean, without `sorry` and with the three standard axioms only: `lean/Interior`, `lean/Spectral`, `lean/Assemble` (logs of 2026-12-30 end with "Build completed successfully"; I did not rebuild). **Lean checks only the implication from the listed hypotheses. It does not check that the Einstein–scalar system satisfies them.** Those parts are Sections 2, 3, 4, and 5.5.1–5.5.2 of this text.
- **C** = certificate in ball arithmetic, `interior_proof_v3/certificate.py`, run today; log in the same folder.

- 0.1 D is finite but not computed. It counts residual gauge directions, the two symmetry directions, and physical directions. The physical codimension is smaller. For k = 5 only existence is proved, not a manifold.
- 0.2 The main dependence is on the estimates (3.6), (H9), and (H17) of Sections 3 and 5.5.2. They are not machine-checked.
- 0.3 **Plain meaning.** There are singular interiors that are not exactly round and that have the same light-cone behavior as solution 1. They form a set cut out by finitely many conditions, and there are families of them with any number of parameters. This text does not prove that one condition is enough, and it proves no form of cosmic censorship.

---

## 1. Background and conventions

### 1.1 Solution 1
RT, main result (quoted from the TeX): "Let M = {(u₋,u₊) ∈ ℝ² | u₊ < 0, u₊ < u₋ < −u₊/81}. There are constants K, μ > 0 … and real analytic functions φ, ζ, Q: M → ℝ, that satisfy φ∘Θ = −φ, ζ∘Θ = ζ+K, Q∘Θ = Q", with Θ(u₋,u₊) = e^{−2πμ}(u₋,u₊), "such that on the four-dimensional manifold M×S², one has μ+Qξ² > 0", and the metric g satisfies Θ*g = e^{−2K}g, Ric_g = 2dφ⊗dφ, □_gφ = 0. "The boundary u₊ = u₋ is a removable standard polar coordinate singularity."

- 1.1.1 Coordinates (τ,x) ∈ ℝ × {|x| < 41/40}, ξ = |x|, u_σ = −(1+σξ)e^{−μτ}. RT frame: e₀ = ∂_τ+μx·∂_x, e_i = μ∂_i+Q x^k(x^k∂_i−x^i∂_k), g₁^{-1} = e^{2ζ}(−e₀⊗e₀+Σe_i⊗e_i). It is analytic also at x = 0.
- 1.1.2 Θ: (τ,x) ↦ (τ+2π,x). Put Λ = K/2π and **κ = 1−μ/Λ = 0.386144725…**. The time of the other reports is t = Λτ, up to a bounded periodic function; μτ = (1−κ)Λτ.
- 1.1.3 From the frame, g₁^{-1}(dτ,dτ) = −e^{2ζ} and g₁^{-1}(dξ,dξ) = μ²(1−ξ²)e^{2ζ}. So each slice {τ = const} is space-like. The function ξ is a time function for ξ > 1, and it increases along future causal curves there.
- 1.1.4 The metric **ĝ₁ = e^{2Λτ}g₁** is 2π-periodic in τ. Its components in (τ,x) are analytic and bounded for ξ ≤ ξ₃ < 41/40. **The operator is not degenerate at C = {ξ = 1} as an evolution operator.** Only ∂_τ becomes null there: g₁(∂_τ,∂_τ) has the sign of ξ²−1. The energy estimates below use the unit normal of the slices, not ∂_τ.
- 1.1.5 Fix 1 < ξ₁ < ξ₂ < ξ₃ < 41/40. B = {|x| ≤ ξ₁}, B₂ = {|x| ≤ ξ₂}. The surfaces {ξ = ξ₁} and {ξ = ξ₂} are space-like, and future causal curves leave through them. This stays true for metrics that are C⁰-close to ĝ₁. So no boundary condition is needed.

### 1.2 Unknowns and spaces
g = e^{−2Λτ}(ĝ₁+h), φ = φ₁+ϕ. h is the 10-component symmetric tensor in the coordinates (τ,x). U = (h,ϕ) has N = 11 components. **X^k = H^k(B)×H^{k−1}(B)** for (U,∂_τU). For a solution U, all derivatives ∂_τ^iU, i ≤ k, are determined by the equation, and ∂_τ^iU ∈ H^{k−i}.

### 1.3 Half-period map
The equations below are invariant under diffeomorphisms, constant scaling, and φ → −φ. Θ, combined with these, preserves solution 1. So
 Φ(U,∂_τU)(0) := (h, −ϕ, ∂_τh, −∂_τϕ)(2π)
is an autonomous map near 0 in X^k, and the solution at time 2πn is Φⁿ of the data (up to the sign).
**S is defined as the bounded linear map on X^k (k ≥ 1, see 1.5.6) given by the evolution of the linear system (2.3), (2.4) over 2π, with the same sign rule.** By (5.4) it is the derivative of Φ at 0 as a map from X^k to X^{k−1}. We do not claim that Φ is Fréchet differentiable from X^k to X^k.

### 1.4 External theorems
This is the complete list. "Read" gives what I saw this time or in the earlier session of the same day.

| no. | statement as used | exact source | read? |
|---|---|---|---|
| (RT) | existence, analyticity, period, domain, error bounds of the data | Reiterer–Trubowitz, arXiv:1203.3766, "Main result" (Section 1); bound ‖μ_refB⊕ω_refB+μ_corr⊕ω_corr‖ ≤ 2^{−24} in the section on parameter values | yes, TeX. The computer runs of RT were not repeated |
| (A) | well-posedness of quasilinear wave systems, quoted in 1.5 | Andersson–Moncrief, gr-qc/0110111, Section 2, definition of "quasi-linear hyperbolic" and the main theorem of that section | yes, TeX |
| (B) | for Q ∈ Ψ¹ and m ∈ W^{1,∞}(ℝⁿ), "the commutator [Q,m] maps L²(ℝⁿ) into itself continuously", with norm ≤ C‖m‖_{W^{1,∞}} | Coifman–Meyer, quoted as a theorem in Burq–Dehman–Le Rousseau, arXiv:2306.01023, Section 3 | the quotation, yes. R3 reports that it checked the original: Astérisque 57 (1978), Proposition 7 in the proof of Theorem 17 |
| (C) | u_n ⇀ 0 weakly in L²(ℝ^k;ℂ^N): "there exists a subsequence and a non-negative (N×N)-complex-matrix-valued Radon measure dμ on S*ℝ^k such that for every ℂ^{N×N}-valued pseudo-differential operator A of order 0 with principal symbol a ∈ C_c(S*ℝ^k;ℂ^{N×N}), lim∫⟨Au_n,u_n⟩ = ∫tr(a dμ)". **We use it only for operators A whose Schwartz kernel has compact support**, as in Gérard's original. (Without this restriction it is false: take a smoothing Fourier multiplier and translates of one function that move to infinity.) | Gérard, Comm. PDE 16 (1991) 1761, Theorem 1; quoted in this form in Huneau–Luk, arXiv:1907.10743, Section 5 | the quotation in Huneau–Luk, yes, TeX, in an earlier session; the original was not accessible to me. R3 reports that it read Theorem 1 of the original in a reproduction: it is for local L², values in a separable Hilbert space, and operators with compactly supported kernels |
| (D) | r_ess(Q) = lim_n(inf{‖Qⁿ−V‖: V compact})^{1/n}, and outside each larger circle the spectrum is a finite set of eigenvalues of finite algebraic multiplicity | Nussbaum, Duke Math. J. 37 (1970) 473; quoted as "Theorem II.1" and "Definition II.1" in Hennion, arXiv:math/0606680, Section II | the quotation in Hennion, yes, TeX, in an earlier session; the original was not accessible to me or to R3. A direct proof is in 1.4.1, and only this proof is used |
| (E) | Stein's extension operator, bounded on H^j for all j ≥ 0; elliptic regularity and the Fredholm alternative for strongly elliptic Dirichlet problems with smooth coefficients; Sobolev multiplication in dimension 3; Rellich; calculus of classical pseudodifferential operators; Friedrichs' commutator lemma; implicit function theorem; analytic Fredholm theorem; Brouwer degree | textbooks | no, from memory |
| (F) | composition (u,F) ↦ u∘F is continuous on H^s×(H^s-diffeomorphisms near the identity), s > n/2+1 | standard (Ebin–Marsden; Inci–Kappeler–Topalov) | no, from memory. Used only in Theorem 4 |

- 1.4.1 *Direct proof of (D).* The theorem is for complex spaces. Our spaces are real; we use their complexifications, and S commutes with complex conjugation. So spectral projections for sets that are symmetric under conjugation are real. In the quotient algebra of bounded operators modulo compact operators the norm of the class of Q is ‖Q‖_ess, and the spectral radius formula gives the limit. For |z| > r_ess, z−Q is invertible modulo compact operators, so it is Fredholm. The set {|z| > r_ess} is connected and contains points of the resolvent set. The analytic Fredholm theorem gives isolated poles with finite-rank principal parts. ∎
- 1.4.2 *Essential norm.* In a Hilbert space, ‖Q‖_ess ≤ sup limsup‖Qu_j‖ over weakly null sequences with ‖u_j‖ ≤ 1. *Proof:* let P_m be the projections on the first m vectors of an orthonormal basis. ‖Q‖_ess ≤ ‖Q(1−P_m)‖. Take u_m with ‖u_m‖ ≤ 1 and ‖Q(1−P_m)u_m‖ ≥ ‖Q(1−P_m)‖−1/m. The sequence (1−P_m)u_m is weakly null. ∎

### 1.5 Well-posedness on a torus [PROVED]
Andersson and Moncrief consider a compact manifold M and systems L[𝒰]𝒰 = 𝓕[𝒰], 𝒰 = (u,v) ∈ 𝓗^s = H^s×H^{s−1}, with
 L = (∂_tu−Nv−∇_Xu, ∂_tv−NΔ_gu−∇_Xv),
where (g,N,X) and 𝓕 depend on 𝒰 only. Their theorem: "Let s > n/2+1. Assume that [the system] is quasi-linear hyperbolic, regular of order 1 ≤ m ≤ ⌊s⌋−1, in 𝓥 ⊂ 𝓗^s. Then … the Cauchy problem is strongly locally well-posed", with a solution map that is continuous in 𝓗^s. The solution exists as long as it stays in 𝓥 and the ellipticity constant, the Lipschitz norm of the coefficients, ‖∂_tg‖_{L^∞}, and the structure constant C_L stay bounded. ("It is sufficient to have order of regularity m = 1.")

Our system has explicit dependence on τ and is posed on a ball. The reduction is as follows.
1. By 2.3 the system is extended to ℝ×𝕋, where 𝕋 = (ℝ/ℓℤ)³ is a fixed flat torus, ℓ = 14, and the ball {|x| ≤ 5} is contained in one fundamental cube. The background is flat with N = 1 and zero shift outside |x| ≤ ξ₃. **All arguments of Sections 2, 3, and 5 that need a space without boundary are made on this one torus, for all times T.** No solution on ℝ³ is needed. Values in B₂ at time τ depend only on data in B₂ (1.1.5), so the periodic images do not matter for them.
2. For small U let N, X, γ be lapse, shift (as a vector field), and spatial metric of ĝ₁+h. Put v = N^{−1}(∂_τU−X·∂U). The equation G^{cd}∂_c∂_dU+F = 0 is first divided by −G^{ττ} > 0 (the slices are space-like). So ∂_τ²U is a function of ∂_x²U, ∂_x∂_τU, and lower derivatives, and it is not an independent part of the state. The system becomes
 ∂_τU = Nv+X·∂U, ∂_τv = NΔ_γU+X·∂v+F̃(τ,x,U,∂_xU,v),
 where F̃ is a polynomial of degree ≤ 2 in (∂_xU,v) with coefficients smooth in (τ,x,U).
3. Add one component θ to U, with companion v_θ, and the equations ∂_τθ = Nv_θ+X·∂θ+1, ∂_τv_θ = NΔ_γθ+X·∂v_θ, with data θ = 0, v_θ = 0. The solution is θ = τ, v_θ = 0. Replace the explicit τ in all coefficients by θ. They are 4π-periodic in this variable, so they are smooth functions of (θ,x,U) with bounded derivatives. The new system is autonomous.
4. *Conditions of the definition, for s = k ≥ 4, n = 3.* 𝒰 ↦ (γ,N,X) is a smooth function of (θ,x,U), so it maps H^s to H^s and is locally Lipschitz in H^r for 1 ≤ r ≤ s, because H^s ⊂ W^{1,∞} acts on H^r by multiplication. 𝓕 = (0 or 1, F̃): the products are bilinear in (∂U,v) ∈ H^{s−1}, and H^{s−1}·H^{r−1} ⊂ H^{r−1} for 1 ≤ r ≤ s, since s−1 ≥ 3 > 3/2. 
5. *First derivatives (m = 1).* The definition also asks that Dh and D𝓕 are Lipschitz as maps into the bounded operators 𝓗^{s−1} → H^{s−1} and 𝓗^{s−1} → 𝓗^{s−1}. Dh(𝒰)δ𝒰 = h_U(θ,x,U)δU, and ‖(h_U(U)−h_U(U′))δU‖_{H^{s−1}} ≤ C‖U−U′‖_{H^s}‖δU‖_{H^{s−1}}. DF̃(𝒰)δ𝒰 = 𝖺·δU+𝖻·∂δU+𝖼·δv, where 𝖺, 𝖻, 𝖼 are polynomials of degree ≤ 2 in (∂U,v) with coefficients smooth in U, so 𝒰 ↦ (𝖺,𝖻,𝖼) is Lipschitz from bounded sets of 𝓗^s to H^{s−1}. With H^{s−1}·H^{s−2} ⊂ H^{s−2} for s ≥ 4, the differences are bounded by C‖𝒰−𝒰′‖_{𝓗^s}‖δ𝒰‖_{𝓗^{s−1}} in H^{s−2}. The difference between Δ_γ and their background-covariant Laplacian is a first-order term and is part of F̃.
6. *Linear system at all levels.* For the linear system (2.3), (2.4) on 𝕋, with smooth coefficients, existence, uniqueness, and boundedness on H^j×H^{j−1} for every j ≥ 1 follow from the standard energy inequality and approximation by smooth data. The nonlinear theorem is not used for this. ∎


---

## 2. Reduced equations

### 2.1 Definition
Let ∇¹ be the connection of g₁, and V^c = g^{ab}(Γ^c_{ab}(g)−Γ^c_{ab}(g₁)). The identity (Andersson–Moncrief, eq. for R_ij with a background connection)
 Ric_{ab} = −½g^{cd}∇¹_c∇¹_dg_{ab} + ∇_{(a}V_{b)} + Σ_{ab}(g,∇¹g)
has Σ quadratic in ∇¹g plus curvature terms of g₁ without derivatives of g. The reduced system is
- (2.1) Ric_{ab}−∇_{(a}V_{b)} = 2∂_aφ∂_bφ,
- (2.2) g^{ab}∇¹_a∇¹_bφ = 0.

- 2.1.1 In the unknown U, after multiplication by a power of e^{Λτ}, it is a quasilinear system with principal part G^{cd}(τ,x,h)∂_c∂_d on each component. Here G(·,h) = (ĝ₁+h)^{-1}. It depends on the first derivatives of U through a polynomial of degree ≤ 2 with coefficients that are smooth in (z,U), because Σ and the right side of (2.1) are quadratic in first derivatives and (2.2) is linear in ∂φ. *Periodicity:* under τ → τ+2π the coefficients are conjugated by J = diag(1,…,1,−1) (sign change of ϕ). So they are 4π-periodic, and all norms and all bounds below are 2π-periodic.
- 2.1.2 *Linearization at U = 0.* Write □₁ = □_{g₁} on tensors, H = e^{−2Λτ}h:
 - (2.3) □₁H_{ab} = −4(∂_aφ₁∂_bϕ+∂_bφ₁∂_aϕ) + (terms H·Riem₁, H·(∇φ₁)², no derivative),
 - (2.4) □₁ϕ = H^{ab}∇¹_a∇¹_bφ₁ (no derivative of H).
- 2.1.3 *Correction of INTERIOR.md 4.2.6.* If one keeps □_gφ = 0 instead of (2.2), the linearization contains −δV^c∂_cφ₁, which has first derivatives of H. Then the coupling is not triangular. (2.2) avoids this. Both agree when V = 0. This point is raised in REVIEW_INTERIOR_ASTRA.md 3.1, and it is correct.

### 2.2 Propagation of the gauge [PROVED]
**Lemma 2.1.** *Let U solve (2.1), (2.2) on [0,T]×B with U ∈ C(H^k), k ≥ 5. If V = 0 and the Einstein constraints hold on {0}×B, then V = 0, and (g,φ) solves the Einstein–scalar equations.*
*Proof.* (2.2) says □_gφ = −V^c∂_cφ. Let T_{ab} = 2∂_aφ∂_bφ−g_{ab}|∇φ|². Then ∇^aT_{ab} = 2□_gφ∂_bφ = −2V^c∂_cφ∂_bφ. The trace-reversed (2.1) is G_{ab}−T_{ab} = ∇_{(a}V_{b)}−½g_{ab}∇·V. Take the divergence and use ∇^aG_{ab} = 0:
 □_gV_b + R_b{}^aV_a = 4V^c∂_cφ∂_bφ.
This is a linear homogeneous wave system for V. At τ = 0, V = 0. Let n be the unit normal. Then ∇_bV_a = −n_b∇_nV_a there. Put X = n^a∇_nV_a; so ∇·V = −X. The constraints give 0 = n^a(G−T)_{ab} = ½∇_nV_b−½n_bX+½n_bX = ½∇_nV_b. So V has zero Cauchy data. The energy inequality in the outflow domain gives V = 0. ∎

### 2.3 Extension and energy bounds [PROVED]
Fix ξ₂ < ξ₂′ < ξ₃ < 41/40. Write ĝ₁ in terms of lapse N₁ > 0, shift, and spatial metric. With a cutoff function that is 1 for |x| ≤ ξ₂′ and 0 for |x| ≥ ξ₃, interpolate to N₁ = 1, zero shift, and the Euclidean metric. The convex interpolation keeps lapse and spatial metric positive. The interpolation takes place in a compact annulus inside the RT domain, so nothing is assumed at ξ = 41/40. We get a smooth Lorentz metric on ℝ×𝕋 (1.5), equal to ĝ₁ on |x| ≤ ξ₂′, with space-like slices. The other coefficients are multiplied by the same cutoff. Data on B are extended by (E) and multiplied by a cutoff that is 1 on B and supported in |x| < 3. By 1.1.5 the solution in [0,T]×B does not depend on the extension.

With 1.5, for each T there is ε(T) > 0 such that for ‖U(0)‖_{X^k} ≤ ε(T), k ≥ 4, the solution exists on [0,T] and
- (2.5) sup_{τ≤T}Σ_{i≤k}‖∂_τ^iU‖_{H^{k−i}(𝕋)} ≤ C(T)‖U(0)‖_{X^k(B)}, and the same with j in place of k for 1 ≤ j ≤ k, if ‖U(0)‖_{X^k} ≤ ε(T).
- (2.6) For two such solutions and 1 ≤ j ≤ k−1: sup_{τ≤T}Σ_{i≤j}‖∂_τ^i(U−U′)‖_{H^{j−i}} ≤ C(T)‖(U−U′)(0)‖_{X^j}.

*Proof.* Level k: the energy E_k obeys E_k′ ≤ C_T(E_k+E_k^{3/2}) while it is small, so for small data the solution stays in the region where the coefficients are controlled, up to time T. This is the continuation condition of 1.5. Level j: F = F(z,U,∂U) with F(z,0,0) = 0 is written as (bounded coefficients)·(U,∂U). So U solves a linear system whose coefficients are bounded at level k, and the linear energy estimate at level j uses only this. (2.6): d = U−U′ solves G(U)^{cd}∂_c∂_dd+(coefficients)·(d,∂d)+[A(U,U′)d]∂²U′ = 0, with A(U,U′) = ∫₀¹G_U(z,U′+sd)ds. The last term is of order zero in d with coefficient ∂²U′ ∈ H^{k−2}. In H^{j−1}, j ≤ k−1, it is ≤ C‖d‖_{H^j}‖∂²U′‖_{H^{k−2}}, because k−2 ≥ 2. (For j−1 ≤ k−2: H^j·H^{k−2} ⊂ H^{j−1} in dimension 3.) The linear energy inequality **for the operator with the coefficients G(U)** gives (2.6). (One cannot treat (G(U)−G₁)∂²d as a source: this would lose one derivative. The coefficients G(U) have a bounded first derivative in τ, because U is a solution. This is LS 4.3.2, 4.3.6.) (2.6) holds for all τ ∈ [0,T], and this is used in 5.5.1. Time derivatives of order ≥ 2 follow from the equation, since G^{ττ} ≤ −c < 0. ∎

---

## 3. High frequencies

### 3.1 Theorem 1: null geodesics that stay [PROVED, computer-assisted]
**Theorem 1.** *Let a null geodesic of solution 1 be defined for all τ ∈ ℝ and stay in {ξ ≤ ξ₂}. Then it is a generator of C = {ξ = 1}.*
*Proof.* Let X = (u₋−u₊)/2 = ξe^{−μτ}, T = (u₋+u₊)/2 = −e^{−μτ}. The metric is conformal to −dT²+dX²+R²dσ², R = μX/(μ+ξ²Q). On 0 < ξ ≤ 1,
 (X/R)∂_XR = j = 1−ξ(ω₂−Pω₂−ω₃+Pω₃)/(2μ) **> 2/25** (`certificate.py`, part (a); the smallest lower end of a ball is 0.1018).
The certificate reads the integer mantissas of RT's file exactly (they have up to 68 bits, so a conversion to double precision, as in the older scripts, is not exact), uses RT's combined error bound 2^{−24} for each field and for μ, and compares balls with rational thresholds. The file has the same SHA-256 value as `anc/sourcecode/RefA.dat` in the arXiv package.
Both u_± do not decrease along future causal curves.
1. *A point with ξ > 1.* The quantity log(u₋/|u₊|) = log((ξ−1)/(ξ+1)) does not decrease, and dτ = (du₋+du₊)/(2μ|T|) ≤ ((1+ξ₂)/2μ)·d log(u₋/|u₊|). It is bounded above on ξ ≤ ξ₂. So the curve leaves in finite time. So the geodesic stays in ξ ≤ 1 for all time.
2. *Angular momentum L = 0.* If u₋ = const < 0 (ingoing), the curve reaches the center and becomes outgoing. If u₊ = const, then u₋ reaches 0 before T = 0 and the curve leaves ξ ≤ 1. The only remaining case is u₋ = 0, a generator.
3. *L ≠ 0.* With an affine parameter, X″ = L²∂_XR/R³ > 0 and T′² = X′²+L²/R². Since X ≤ |T|, X → 0 as T → 0. If X′ ≥ 0 at one time, X does not decrease afterwards, a contradiction. So X′ < 0 always, and |X′| ≤ q := |X′| at a fixed time T₀, for T ≥ T₀. Since R ≤ C₀X, T′ ≥ L/(C₀X). So dX/dT ≥ −(qC₀/L)X and X(T) ≥ X(T₀)exp(−qC₀|T₀|/L) > 0 up to T = 0. Contradiction. ∎

### 3.2 The amplification factor
Let p(z,ζ) = G₁^{cd}(z)ζ_cζ_d, G₁ = ĝ₁^{-1}, z = (τ,x). The linearized system is ∂_cG₁^{cd}∂_dU+L^c∂_cU+(order 0) = 0 with real N×N matrices L^c(z), with L^c(τ+2π) = JL^c(τ)J^{−1} (2.1.1). Put ℓ = L^cζ_c. Char = {p = 0, ζ ≠ 0} has two sheets, on which ∂_{ζ_τ}p = 2G₁^{τc}ζ_c has a fixed sign and satisfies c|ζ| ≤ |∂_{ζ_τ}p| ≤ C|ζ|, since dτ is time-like. H_p = ∂_ζp·∂_z−∂_zp·∂_ζ. On each sheet use τ as parameter. For a null bicharacteristic (z(τ),ζ(τ)) let Y(τ,τ₀) be the N×N matrix with
 (3.1) dY/dτ = −(ℓ/∂_{ζ_τ}p)Y, Y(τ₀,τ₀) = 1.
Define the amplification of order-k energy
 (3.2) A_k(τ,τ₀) = (|ζ(τ)|/|ζ(τ₀)|)^{k−1/2}|Y(τ,τ₀)|, and **Ā_k(T) = sup A_k(τ′,τ₀)** over τ₀ ∈ [0,1], τ′ ∈ [T,T+1], and all bicharacteristics that stay in {ξ ≤ ξ₂} on [τ₀,τ′].

### 3.3 Proposition 3.1 (rate) [PROVED]
*For each δ > 0 there is C_δ with Ā_k(T) ≤ C_δe^{(s_k+δ)ΛT}, where s_k = 3κ−(k−3/2)(1−κ) for the system. For the scalar equation □₁ψ = 0 alone, s_k = κ−(k−3/2)(1−κ).*
*Proof.*
1. *On the generators.* On C with ζ conormal to C: near ξ = 1 and for radial ζ, p is conformal to −(ζ_τ+μξζ_ξ)²+μ²ζ_ξ². On the sheet that contains the conormal of C, ζ_τ = μ(1−ξ)ζ_ξ. So d(ξ−1)/dτ = μ(ξ−1), dζ_ξ/dτ = −μζ_ξ. Hence |ζ(τ)|/|ζ(τ₀)| = e^{−μ(τ−τ₀)}.
2. *Meaning of Y.* Write q = ∂_{ζ_τ}p. Let □ be the wave operator of g₁ on sections of a bundle with connection matrix ω_d. Then |g₁|^{1/2}□ = ∂_c(|g₁|^{1/2}g₁^{cd}∂_d)+2|g₁|^{1/2}g₁^{cd}ω_c∂_d+(order 0). For this operator ℓ/q is the connection matrix along the bicharacteristic, so (3.1) is parallel transport. Our operator is f times this one, with f = e^{2Λτ}·(positive periodic function), because |g₁|^{1/2}g₁^{cd} ~ e^{−2Λτ}. If P is replaced by fP, then q becomes fq, and the divergence form changes ℓ/q into ℓ/q−½d(log f)/dτ along the bicharacteristic. So Y is multiplied by (f(τ)/f(τ₀))^{1/2}. Hence, for the unknowns H and ϕ, **Y(τ,τ₀) = β·e^{Λ(τ−τ₀)}·(parallel transport of g₁)**, with β between two positive constants. (Check: a radial high-frequency wave is F(u₋)/r, and 1/r ~ e^{Λτ}.) For the scalar equation, A_k ~ e^{(Λ−(k−1/2)μ)(τ−τ₀)}, and Λ−(k−1/2)μ = Λ(1−(k−1/2)(1−κ)) = Λs_k (scalar).
3. *Parallel frame on a generator.* On C, ∂_τ is tangent to the generator, and ∂_ξ = e^{−μτ}∂_{u₋}−(2μ)^{-1}∂_τ. Also g₁(∂_{u₋},∂_{u₊}) = −2e^{−2ζ}/(μ²(u₊+u₋)²) ~ e^{−2(Λ−μ)τ}, and ∂_{u₊} = (2μ)^{-1}e^{μτ}∂_τ on C. The radial fields 𝒦 = g₁(∂_{u₋},∂_{u₊})^{-1}∂_{u₊} and 𝓛 = −∂_{u₋} are null with g₁(𝒦,𝓛) = −1. 𝒦 is geodesic, because u₋ = const is null. So 𝒦 and 𝓛 are parallel along the generator (the radial 2-surfaces are totally geodesic). The fields E_A = r^{-1}(unit angular field) are parallel too. Hence, with factors between positive constants,
 (3.3) 𝒦 ~ e^{(2Λ−μ)τ}∂_τ, e^{−μτ}𝓛 = −∂_ξ−(2μ)^{-1}∂_τ, r^{-1} ~ e^{Λτ}.
4. *Tensor components.* H = e^{−2Λτ}h. A parallel tensor has constant components in (𝒦,𝓛,E_A). The components of h = e^{2Λτ}H in the bounded frame (∂_τ, e^{−μτ}𝓛, re^{Λτ}E_A) are these constants times

| component | (𝓛,𝓛) | (𝓛,E) | (𝓛,𝒦), (E,E) | (𝒦,E) | (𝒦,𝒦) |
|---|---|---|---|---|---|
| factor | e^{2(Λ−μ)τ} = e^{2κΛτ} | e^{κΛτ} | 1 | e^{−κΛτ} | e^{−2κΛτ} |

 So the transport matrix of (2.3) without the scalar satisfies |Y_h(τ,s)| ≤ Ce^{(1+2κ)Λ(τ−s)}, for all s ≤ τ.
5. *Coupling.* By (2.3), (2.4), the matrix ℓ is block triangular,
 ℓ = [ℓ_h, 𝔅(ζ); 0, ℓ_s], (𝔅(ζ)v)_{ab} = 4(∂_aφ₁ζ_b+∂_bφ₁ζ_a)v up to the positive factor of step 2.
 ϕ enters the equation of h with first derivatives, h enters the equation of ϕ without derivatives. 𝔅/q is bounded. It changes sign under τ → τ+2π, which does not matter for norms. So the off-diagonal block of Y is at most C∫_{τ₀}^τe^{(1+2κ)Λ(τ−s)}e^{Λ(s−τ₀)}ds ≤ C′e^{(1+2κ)Λ(τ−τ₀)}, since κ > 0. So on the generators A_k(τ,τ₀) ≤ C₁e^{Λ(1+2κ−(k−1/2)(1−κ))(τ−τ₀)} = C₁e^{Λs_k(τ−τ₀)}.
6. *Near the generators.* Let 𝒮 be the compact space of null codirections (both sheets) over {ξ ≤ ξ₂}, τ mod 4π. The bicharacteristic flow and the matrices are continuous on 𝒮. Let 𝒮₀ ⊂ 𝒮 be the set of conormal directions of C. Given δ, choose T₁ ≥ 1 with C₁ ≤ e^{δΛT₁/4}. By continuity there is a neighborhood 𝒰 of 𝒮₀ such that A_k over a time step T₁, started in 𝒰 (as long as the orbit stays in ξ ≤ ξ₂), is ≤ e^{(s_k+δ/2)ΛT₁}.
7. *There is T₂ such that each orbit segment that stays in {ξ ≤ ξ₂} on [s−T₂,s+T₂] is in 𝒰 at time s.* If not, there are segments with T₂ → ∞ and positions at time s outside 𝒰. A subsequence converges to a full orbit in {ξ ≤ ξ₂} with position outside 𝒰. By Theorem 1 its projection is a generator of C. Its codirection is the metric dual of the tangent, so it is conormal to C. So it is in 𝒮₀, a contradiction.
8. An orbit segment that stays on [τ₀,τ′] is in 𝒰 at each time in [τ₀+T₂,τ′−T₂]. (Near its two ends it can be far from C. This costs a factor C(T₂).) A_k is submultiplicative; the matrices do not have to commute. So A_k(τ′,τ₀) ≤ C(T₁,T₂)e^{(s_k+δ)Λ(τ′−τ₀)}. ∎

- 3.3.1 No ergodic theorem is needed. Orbits that stay long but are not generators are included; this answers the remark in REVIEW_INTERIOR_ASTRA.md 2.3.
- 3.3.2 Values, κ = 0.386144725: s₄ = −0.3762, s₅ = −0.9901, s₆ = −1.6039 (system). s_k < 0 ⇔ k > 3/2+3κ/(1−κ) = 3.387 (system), k > 2.129 (scalar). These are sufficient conditions. I do not claim that they are necessary.

### 3.4 Lemma 3.2 (transport of the top-order energy) [PROVED]
*Let I = (0,T′). Let P_jw_j = F_j on I×𝕋 for ℂ^N-valued w_j, with P_j = G_j^{cd}∂_c∂_d+L_j^c∂_c. Assume: the G_j^{cd} are real scalar functions (times the identity matrix) with G_j^{cd} = G_j^{dc}, and the L_j^c are real N×N matrices; G_j → G₁ in C¹, L_j → L in C⁰, uniformly on compact sets; w_j is bounded in H^k(I×𝕋), and w_j → 0 in H^{k−1}; and for each |α| = k−1*
 (3.4) *P_j∂^αw_j+Σ_lα_l(∂_lG₁^{cd})∂_c∂_d∂^{α−e_l}w_j = F_j^α → 0 in L²_loc(I×𝕋).*
*(∂ = all derivatives in (τ,x).) After passing to a subsequence there is a positive Hermitian matrix measure m on S*(I×𝕋), extended to homogeneous symbols, with ⟨Bw_j,w_j⟩ → ∫tr(b dm) for all classical B of order 2k with principal symbol b and with a Schwartz kernel of compact support in (I×𝕋)². It is supported in Char. For all compactly supported matrix symbols a, homogeneous of degree 2k−1,*
 (3.5) ∫tr((H_pa−ℓ*a−aℓ)dm) = 0. *Here ℓ belongs to the divergence form P = ∂_cG₁^{cd}∂_d+L′^c∂_c.*

*Proof.*
1. *Existence of m:* D = −i∂. For a cutoff χ, ⟨D⟩^k(χw_j) is bounded in L² and tends to 0 weakly. Apply (C) in coordinate charts of 𝕋. Take an increasing sequence of cutoffs and a diagonal subsequence. The measures agree where two cutoffs are 1, by the symbol calculus and w_j → 0 in H^{k−1}. A homogeneous symbol b of degree 2k is integrated over the unit cosphere {|ζ| = 1}.
2. *Case k = 1.* So v_j is bounded in H¹, v_j → 0 in L², P_jv_j = F_j → 0 in L². Write P_j = ∂_cG_j^{cd}∂_d+L′_j^c∂_c. Let γ_j = G_j−G₁ → 0 in C¹.
 - *Support.* For B₀ of order 0, compactly supported: ⟨B₀P_jv_j,v_j⟩ → 0, since F_j is bounded and v_j → 0 in L². The part of γ_j is |⟨B₀∂_cγ_j∂_dv_j,v_j⟩| ≤ C‖γ_j‖_{C⁰}‖v_j‖²_{H¹} → 0. L′ gives 0 in the limit. So ∫tr(b₀p dm) = 0 for all b₀, and supp m ⊂ {p = 0}.
 - *Transport.* Let A have order 1, compact support, symbol a. P⁰_j = ∂_cG_j^{cd}∂_d is symmetric. So
 (3.5a) ⟨[P⁰_j,A]v_j,v_j⟩ = ⟨Av_j,P⁰_jv_j⟩−⟨AP⁰_jv_j,v_j⟩, with P⁰_jv_j = F_j−L′_j∂v_j.
 *Meaning of (3.5a) at this regularity.* The left side is defined by the expansion below, which is a bounded quadratic form on H¹. For smooth v the identity is integration by parts. Let v^δ = ρ_δ*v_j (mollifier in all variables, on a slightly larger compact set). First δ → 0 for fixed j, and only later j → ∞. Then v^δ → v_j in H¹_loc, and P⁰_jv^δ−ρ_δ*(P⁰_jv_j) = ∂_c([G_j^{cd},ρ_δ*]∂_dv_j) → 0 in L²_loc by Friedrichs' lemma, since G_j ∈ C¹ and ∂_dv_j ∈ L². So P⁰_jv^δ → P⁰_jv_j in L²_loc, and both sides of (3.5a) converge.
 The terms with F_j tend to 0, because Av_j is bounded in L² and v_j → 0 weakly in H¹ with F_j → 0 in L² (⟨AF_j,v_j⟩ = ⟨F_j,A*v_j⟩).
 *Left side.* [∂_cγ_j^{cd}∂_d,A] = ∂_c[γ_j^{cd},A]∂_d+[∂_c,A]γ_j^{cd}∂_d+∂_cγ_j^{cd}[∂_d,A]. By (B), and since [∂_c,A] has order 1, each term gives at most C‖γ_j‖_{W^{1,∞}}‖v_j‖²_{H¹} → 0. **This is the commutator step.** What is left is [∂_cG₁^{cd}∂_d,A]. Its symbol is i H_pa, because the symbol of ∂_cG₁^{cd}∂_d is −p.
 *Right side.* L′^c∂_c has symbol iℓ. The limit is ∫tr((iℓ*a+iaℓ)dm). So i∫tr(H_pa dm) = i∫tr((ℓ*a+aℓ)dm), which is (3.5) for k = 1. ∎(k = 1)
3. *General k.* Apply step 2 to the vector v_j = (∂^αw_j)_{|α|=k−1}. By (3.4) it solves a system with principal part G_j on each component. The sum in (3.4) is a first-order term in v_j: ∂_c∂_d∂^{α−e_l}w = ∂_c v^{α−e_l+e_d}. Its measure is M^{αβ} = ζ^αζ^βm. Test with a^{αβ} = c_αδ^{αβ}a′, c_α = (k−1)!/α!, a′ = a|ζ|^{−2(k−1)}. Then Σ_αc_αζ^{2α} = |ζ|^{2(k−1)}. The first-order term from (3.4) contributes −a′·Σ_{α,l}2c_αα_lζ^αζ^{α−e_l}∂_lp = −a′∂_lp·∂_{ζ_l}|ζ|^{2(k−1)} = a′H_p(|ζ|^{2(k−1)}). Together with |ζ|^{2(k−1)}H_pa′ this is H_pa. ∎

### 3.5 Proposition 3.3 (estimate at top order) [PROVED]
*There is a constant C₀, depending on k only (for the fixed background, balls, and extension operator), with the following properties. Let n ≥ 1, T = 2πn.*
- *(a) Linear map, k ≥ 1. If u_j → 0 weakly in X^k, ‖u_j‖_k ≤ 1, then limsup‖Sⁿu_j‖_{X^k} ≤ C₀Ā_k(T).*
- *(b) Nonlinear map, k ≥ 5. There are ε_n > 0 and C_n such that, if ‖u‖_{X^k} ≤ ε_n,*
 (3.6) **‖Φⁿ(u)‖_{X^k} ≤ C₀(Ā_k(T)+e^{−T²})‖u‖_{X^k}+C_n‖u‖_{X^{k−1}}**.

*Proof.* In case (b) suppose that (3.6) fails for one n. Then there are u_j → 0 in X^k with ‖Φⁿ(u_j)‖_k > C₀Ā‖u_j‖_k+j‖u_j‖_{k−1}, Ā = Ā_k(T)+e^{−T²}. Let U_j be the solution on [0,T+1]×𝕋, δ_j = ‖u_j‖_k, w_j = U_j/δ_j. In case (a) let w_j be the linear solution with data u_j, and G_j = G₁, L_j = L.
1. *Bounds and lower order.* By (2.5), w_j is bounded at order k, uniformly in τ ≤ T+1. (Order k means: all space-time derivatives ∂^β, |β| ≤ k, with ∂^βw_j(τ) ∈ H^{k−|β|}.)
 - Case (b): ‖Φⁿ(u_j)‖_k ≤ C(T)δ_j, so ‖u_j‖_{k−1}/δ_j ≤ C(T)/j → 0. By (2.5) at level k−1, w_j → 0 at order k−1, uniformly in τ.
 - Case (a): the map from the data to the solution is linear and bounded, so w_j → 0 weakly in H^k((0,T+1)×𝕋), and by Rellich strongly in H^{k−1} on compact sets. At each fixed time w_j(τ) → 0 weakly at order k, so strongly at order k−1 on compact sets. **No space of negative order is needed for k = 1.**
2. *Equation (3.4) holds.* Case (a): apply ∂^α to the linear equation. All terms except those written in (3.4) contain at most k−1 derivatives of w_j. (For k = 1 there is nothing to commute, and F_j is the term of order zero.)
 Case (b): write the reduced system as G^{cd}(z,U)∂_c∂_dU+F(z,U,∂U) = 0 with F(z,0,0) = 0, F of degree ≤ 2 in ∂U (2.1.1). Put G_j = G(·,U_j), L_j = F_{∂U}(·,U_j,∂U_j). At each time ∂^βU_j ∈ H^{k−|β|} with norm ≤ Cδ_j. So for k ≥ 5, by H² ⊂ L^∞,
 - (3.6a) ∂^βU_j → 0 in L^∞ for |β| ≤ k−2 and in L² for |β| ≤ k; ∂^βw_j is bounded in the same spaces, and ∂^βw_j → 0 in L² for |β| ≤ k−1.
 In particular G_j → G₁ in C¹ and L_j → L in C⁰. Apply ∂^α, |α| = k−1, and divide by δ_j.
 *Terms from G(z,U)∂²U.* By the chain rule ∂^β(G(z,U)) is a sum of products of a smooth function of (z,U) and factors ∂^{β_i}U with Σ|β_i| ≤ |β|, |β_i| ≥ 1. For k = 5:

| derivatives on G | factors | estimate |
|---|---|---|
| 0 | G_j·∂²∂^αw_j | principal part, in P_j. It is not estimated in L²; it enters through (3.5a) |
| 1 | ∂_lG₁·∂⁵w_j and ∂_l(G_j−G₁)·∂⁵w_j | the first is the sum in (3.4); the second is o(1)·O(1) |
| 2 | ∂²(G(z,U_j))·∂⁴w_j | bounded in L^∞, times → 0 in L² |
| 3 | (terms ∂^{≤3}U_j or background)·∂³w_j | L^∞·L², → 0 |
| 4 | ∂⁴U_j·∂²w_j; ∂^{≤3}U_j or background times ∂²w_j | → 0 in L² times bounded in L^∞; L^∞·L², → 0 |

 For general k ≥ 5: a factor ∂^{β_i}U_j with |β_i| = k−1 is multiplied by ∂²w_j, which is bounded in H^{k−2} ⊂ L^∞. All other factors are in L^∞, and at least one factor tends to 0 (either a factor U_j, or ∂^{≤k−1}w_j in L²).
 *Terms from F.* F is a sum of f₀(z,U)U, f₁(z,U)∂U, f₂(z,U)∂U∂U. After ∂^α, the term with all derivatives on one factor ∂U is L_j∂∂^αw_j and is in P_j. The other terms from f₂ have two factors ∂^βU_j, ∂^γw_j with |β|,|γ| ≤ k−1, |β|+|γ| ≤ k+1, times derivatives of f₂, which take derivatives away from these factors. If |β| ≤ k−2: L^∞·L², → 0. If |β| = k−1, then |γ| ≤ 2, so L²·L^∞, → 0. The terms from f₀, f₁ are products with ∂^{≤k−1}w_j as a factor, or with one factor ∂^{k−1}U_j times w_j or ∂w_j. They tend to 0 in L². So F_j^α → 0 in L², uniformly in τ.
3. *Energy at fixed times.* Let χ(x) be smooth, 0 ≤ χ ≤ 1, χ = 1 on B, supported in {ξ < ξ₂}. Let e_j(τ) = ∫χΣ_αc_α𝔢_{G_j}(∂^αw_j)dx. Here 𝔢_{G}(v) = |G|_*·Q(v)(n,n), Q(v)_{ab} = ∂_av·∂_bv−½(G^{−1})_{ab}G^{cd}∂_cv·∂_dv, n = unit normal of the slices for G^{−1}, and |G|_* > 0 the density of the slice. So c|∂v|² ≤ 𝔢 ≤ C|∂v|² with constants that do not depend on j, τ, T. (∂_τ cannot replace n, because it is null on C.) The energy identity holds at this regularity: apply it to the mollified functions of 3.4 and pass to the limit. By (3.4) and the energy identity, |de_j/dτ| ≤ C(T) for almost every τ ≤ T+1, with C(T) independent of j: the terms with ∇χ and the first-order terms are bounded by the energy, and F_j^α is bounded in L². Choose θ ∈ C_c^∞((0,1)), θ ≥ 0, ∫θ = 1, and for η ∈ (0,1) put **θ₁(τ) = η^{−1}θ((τ−T)/η), supported in (T,T+η)**. Then
 (3.7) e_j(T) ≤ ∫θ₁(τ)e_j(τ)dτ+C(T)η.
 (Version 1 averaged over times before T. Those times are not covered by Ā_k. This was an error.)
4. *Transport.* Pass to a subsequence with measure m. Let θ₀ ∈ C_c^∞((0,1)), θ₀ ≥ 0, ∫θ₀ = 1, η₀(τ) = ∫₀^τθ₀. On each sheet of Char let σ = sign ∂_{ζ_τ}p, and define for a point (z₀,ζ₀) of Char at time τ₀
 a(z₀,ζ₀) = σ∫_{τ₀}^∞θ₁(τ)χ(x(τ))|ζ(τ)|^{2k}|∂_{ζ_τ}p|^{−1}(τ)Y(τ,τ₀)*Y(τ,τ₀)dτ.
 The flow is that of the extended smooth metric on ℝ×𝕋. So a is smooth and homogeneous of degree 2k−1. There is no boundary in the extended problem. Since dY(τ,τ₀)/dτ₀ = Y(τ,τ₀)ℓ/∂_{ζ_τ}p, we get H_pa−ℓ*a−aℓ = −θ₁χ|ζ|^{2k}·1. The two sheets are disjoint cones. Extend a from Char to a smooth homogeneous symbol; the extension does not matter, since m lives on Char and H_p is tangent to it. Use η₀a in (3.5). It is compactly supported in time in (0,T+1), since a = 0 for τ ≥ T+η. The result is
 (3.8) ∫θ₁χ|ζ|^{2k}tr dm = ∫θ₀(τ)∂_{ζ_τ}p·tr(a dm).
 A bicharacteristic that has χ(x(τ)) ≠ 0 at a time τ ∈ (T,T+η) was in {ξ ≤ ξ₂} at all earlier times, by 1.1.5, and there the metric is ĝ₁. So for τ₀ ∈ (0,1) all pairs (τ,τ₀) in the integral are pairs in the definition of Ā_k(T), and
 |∂_{ζ_τ}p||a| ≤ C∫θ₁(τ)|ζ₀||ζ(τ)|^{2k−1}|Y(τ,τ₀)|²dτ ≤ CĀ²|ζ₀|^{2k},
 with C independent of n and η (it contains only the bounds of 3.2). Since |tr(a dm)| ≤ |a|tr dm,
 ∫θ₁χ|ζ|^{2k}tr dm ≤ CĀ²∫θ₀χ₂|ζ|^{2k}tr dm = CĀ²lim∫θ₀(τ)∫χ₂Σc_α|∂∂^αw_j|²dxdτ ≤ C′Ā²,
 where χ₂(x) is a fixed cutoff, χ₂ = 1 on {ξ ≤ ξ₂}. (For τ₀ ∈ (0,1), a is zero outside {ξ ≤ ξ₂}.) The last bound holds
 because on [0,1] the bound (2.5) has the constant C(1), which does not depend on n (the torus is fixed), and ‖w_j(0)‖_k ≤ 1. Derivatives of the symbol a do not enter these constants.
5. *Conclusion.* First j → ∞ at fixed T and η, then η → 0: limsup e_j(T) ≤ C″Ā²+C(T)η → C″Ā². The norm ‖w_j(T)‖²_{X^k(B)} is at most C‴(e_j(T)+(norm of order k−1 on B at time T)²), with C‴ independent of n, since Σ_α∂∂^α contains the spatial derivatives of order k of w_j and of order k−1 of ∂_τw_j. The last term tends to 0 by step 1. So limsup‖w_j(T)‖_{X^k(B)} ≤ ½C₀Ā, if C₀ is twice the resulting constant. This is (a) (with Ā = Ā_k(T)). In case (b) it contradicts ‖w_j(T)‖_k > C₀Ā > 0. ∎

- 3.5.1 C₀ depends on ĝ₁, k, the extension operator, and C(1). It does not depend on n.
- 3.5.2 Where the cone C enters: only through Ā_k, that is, through bicharacteristics. The energy inequality is not degenerate at C.

### 3.6 Theorem 2 [PROVED]
**Theorem 2.** *Let k ≥ 1. The essential spectral radius of S on X^k is at most e^{Ks_k}. For each ρ > e^{Ks_k} there are only finitely many multipliers with |z| ≥ ρ, each of finite algebraic multiplicity. So only finitely many angular numbers l have such a multiplier. If k ≥ 2 and ρ > e^{Ks_{k−1}}, the generalized eigenvectors with |z| ≥ ρ are the same on X^{k−1} and X^k, and they are smooth up to ∂B.*
*Proof.* Proposition 3.3 (a), Proposition 3.1 (with 2πΛ = K), and 1.4.2 give ‖Sⁿ‖_ess ≤ C_δe^{(s_k+δ)Kn} for every δ > 0. With (D), r_ess ≤ e^{Ks_k}. This proves the first two statements. The spectral space for |z| ≥ ρ is finite-dimensional and invariant under rotations, so it contains finitely many l.
*Two levels.* Let k ≥ 2. Choose ρ′ ≤ ρ, ρ′ > e^{Ks_{k−1}}, such that the circle |z| = ρ′ contains no multiplier and there is none in ρ′ ≤ |z| < ρ, on both levels. Let 𝒪 be the exterior {|z| > e^{Ks_{k−1}}} without the multipliers on both levels. These are isolated points of the exterior, so 𝒪 is connected. (Only this exterior set is used, not the full common resolvent set.) For large |z| the resolvents on X^{k−1} and X^k agree on X^k, by the Neumann series. By analytic continuation they agree on 𝒪. So the projections agree: P_{k−1} = P_k on X^k. X^k is dense in X^{k−1}, and P_{k−1}X^k is a dense subspace of the finite-dimensional space ran P_{k−1}. So ran P_{k−1} = P_{k−1}X^k = ran P_k ⊂ X^k. Repeat for k+1, k+2, …; s_k decreases. So the ranges are in all X^j. (All spaces are complexified; the results are real, see 1.4.1.) ∎

- 3.6.1 *Check in Lean.* `lean/Spectral` proves: the two-level estimate (3.9) ‖Sⁿu‖_k ≤ a_n‖u‖_k+C_n‖u‖_{k−1}, a_n ≤ Cqⁿ, with compact embedding, implies that the spectrum in |z| ≥ ρ (ρ > q) consists of finitely many isolated eigenvalues of finite multiplicity, that a bounded projection exists, and that the generalized eigenvectors on two levels agree. (3.9) for S follows from Proposition 3.3 (a) and 1.4.2 (choose finite-rank operators near Sⁿ(1−P_m)). It is not checked in Lean.
- 3.6.2 The last statement of Theorem 2 needs k ≥ 2, because it uses the estimate on X^{k−1}.

The scalar statement (□₁ψ = 0) has the same proof with the scalar s_k.

---

## 4. Constraints

### 4.1 The constraint map
For data u = (U,∂_τU)(0) ∈ X^k, k ≥ 4, let
 𝒞(u) = (V|_{τ=0}; (G−T)(n,·)|_{τ=0}, without second time derivatives) ∈ Y^k := H^{k−1}(B;ℝ⁴)×H^{k−2}(B;ℝ⁴).
The Einstein constraints contain only the induced data (γ,𝐤,φ,π). 𝒞 is smooth near 0 as a map X^k → Y^k, because H^{k−2} and H^{k−1} are algebras. 𝒞(0) = 0. **Z^k = ker D𝒞(0).** By Lemma 2.1 and 1.1.5, the set {𝒞 = 0} is mapped to itself by Φ, and S maps Z^k to Z^k.

### 4.2 Lemma 4.1: right inverse without loss of derivatives [PROVED]
*There is a linear map R that is bounded Y^j → X^j for each j with 4 ≤ j ≤ k, with D𝒞(0)R = 1.*
*Proof.*
1. *Gauge part.* Keep h_{nn}, h_{ni} zero. Given variations γ′ ∈ H^k, 𝐤′ ∈ H^{k−1}, the induced ∂_τh_{ij} is in H^{k−1}. The linearized V is V′_b = ∇^aH_{ab}−½∇_b tr H. Its dependence on normal derivatives of H_{ni} and H_{nn} is −∇_nH_{ni} for b = i, and −½∇_nH_{nn} for b = n. So ∂_τh_{ni}, ∂_τh_{nn} ∈ H^{k−1} are determined algebraically by V′ ∈ H^{k−1} and the other data.
2. *Elliptic part.* Let γ, 𝐤 be the first and second fundamental forms of the slice for solution 1. For a function v and a vector field W on B take
 γ′ = vγ, 𝐤′ = 𝕃W := (trace-free part of the symmetrized gradient of W), φ′ = π′ = 0.
 The linearized Hamiltonian constraint is −2Δ_γv+(order 0 in v)+(order 1 in W). The linearized momentum constraint is div 𝕃W+(order ≤ 1 in v). Let 𝓔(v,W) be this pair, on H^k∩H¹₀, with values in H^{k−2}. The map (−2Δ_γ, div 𝕃) with Dirichlet conditions is an isomorphism H^k∩H¹₀ → H^{k−2}: it is strongly elliptic, and div 𝕃W = 0 implies ∫|𝕃W|² = 0, so W is a conformal Killing field that vanishes on ∂B, so W = 0. The remaining terms have order ≤ 1 and are compact into H^{k−2}. So 𝓔 is Fredholm of index 0. **v and W have k derivatives, γ′ has k, 𝐤′ has k−1. No derivative is lost.**
3. *The range is closed.* Let 𝓛 be the full linearized Einstein constraint map from (γ′,𝐤′,φ′,π′) ∈ H^k×H^{k−1}×H^k×H^{k−1} to H^{k−2}. Its range contains ran 𝓔, which is closed and of finite codimension. So ran 𝓛 is closed.
4. *Surjectivity.* Let λ = (ν,X) be a bounded functional on H^{k−2}(B) that vanishes on ran 𝓛. It defines a distribution on {|x| < 41/40} with support in B (apply it to restrictions of smooth functions). It vanishes on 𝓛 of all smooth variations. So 𝓛*λ = 0 as distributions on {|x| < 41/40}.
 - Variation of 𝐤: ∇_{(i}X_{j)} = a linear algebraic expression in ν (coefficients γ, 𝐤). [The equation is −∇_{(i}X_{j)}+γ_{ij}div X+2ν(γ_{ij}tr 𝐤−𝐤_{ij}) = 0; its trace gives div X.]
 - Variation of γ: ∇_i∇_jν−γ_{ij}Δν = a linear expression in ν, X, ∇X. Its trace gives Δν. So ∇²ν is a linear expression in ν, X, ∇X.
 - With σ_{ij} = ∇_{(i}X_{j)}: ∇_i∇_jX_k = ∇_iσ_{jk}+∇_jσ_{ik}−∇_kσ_{ij}+Riem·X. So ∇²X is a linear expression in ν, ∇ν, X.
 So all first derivatives of (ν,∇ν,X,∇X) are linear combinations of these functions with analytic coefficients. A distribution solution of such a system is smooth. It obeys a linear ordinary differential equation along each curve. It is zero for ξ₁ < |x| < 41/40. So λ = 0, and 𝓛 is surjective.
5. *One right inverse for all levels.* By elliptic regularity ker 𝓔 and the codimension of ran 𝓔 (index 0) do not depend on the level j, and ran 𝓔_j = ran 𝓔_4∩H^{j−2}. Smooth variations are dense, and 𝓛 is surjective at level 4, so there are smooth variations q₁,…,q_N such that 𝓛q_i span a complement of ran 𝓔_4. They span a complement at each level j also. Let 𝓔^{-1} be the inverse on the orthogonal complement (in L²) of ker 𝓔. The map ran 𝓔⊕span 𝓛q_i → data is a bounded right inverse at all these levels. Combine with step 1. ∎

- 4.2.1 *Sign.* If one wants a strongly elliptic system with positive symbol, multiply the vector equation by −1.
- 4.2.2 **One projection for all levels.** R and D𝒞(0) are given by the same formula on each level j, 4 ≤ j ≤ k. So Π = 1−R D𝒞(0) on X^j restricts to Π on X^{j+1}. With J: X^{j+1} → X^j the inclusion and Π_j the projection on level j, **JΠ_{j+1} = Π_jJ**. This is (H22) below; it was asked for in LA 4.2.

### 4.3 Lemma 4.2: chart [PROVED]
*Let k ≥ 5, Π = 1−R D𝒞(0), the projection on Z along ran R. There is a smooth map Ψ from a neighborhood of 0 in Z^k to X^k with 𝒞(Ψ(z)) = 0, ΠΨ(z) = z, ‖Ψ(z)−z‖_{X^k} ≤ C‖z‖²_{X^k}. Each small u ∈ X^k with 𝒞(u) = 0 is Ψ(Πu). The same map has these properties at each level j, 4 ≤ j ≤ k. So, for these j,*
- (4.1) ‖u−Πu‖_{X^j} ≤ C‖u‖²_{X^j}, and for two such data ‖(1−Π)(u−u′)‖_{X^j} ≤ C(‖u‖+‖u′‖)_{X^j}‖u−u′‖_{X^j}.

*Proof.* Solve 𝒞(z+Rq) = 0 for q ∈ Y^k by the implicit function theorem; the q-derivative at 0 is D𝒞(0)R = 1. DΨ(0) = 1 on Z. ΠR = 0 gives ΠΨ(z) = z. If 𝒞(u) = 0, then u = Πu+R D𝒞(0)u, and uniqueness in the theorem gives u = Ψ(Πu). (4.1) is the quadratic bound and the Lipschitz bound of Ψ−1. At level j ≥ 4 the same proof applies, with the same R. ∎

---

## 5. Theorem 3

### 5.1 Statements
Notation. Let ρ > 0, ρ ≠ modulus of any multiplier, and ρ > e^{Ks_{k−1}}. By Theorem 2, S has only finitely many multipliers with |z| > ρ, on X^{k−1} and on X^k, and their spectral spaces agree. Let P̂ be the spectral projection of S for |z| > ρ on X^{k−1}. **E := P̂Z^{k−1}**, D = dim E < ∞. By (H8) below, E ⊂ Z is the space of generalized eigenvectors of S **in Z** with |z| > ρ. **P := P̂ restricted to Z.** The range of P̂ on the whole space is larger than E if there are modes with |z| > ρ that violate the constraints or the gauge. All statements on P below are on Z only.

**Theorem 3 [PROVED].** *Let k ≥ 5 and e^{Ks_{k−1}} < ρ < 1, with no multiplier of modulus ρ.*
- *(i) Existence. There are ε₀ > 0 and C such that for each f ∈ Z^k with Pf = 0 and ‖f‖_{X^k} ≤ ε₀ there is b ∈ E, |b| ≤ C‖f‖²_{X^k}, such that the solution with data Ψ(f+b) exists for all τ ≥ 0 on B, solves the Einstein–scalar equations in the gauge V = 0, and satisfies*
 (5.1) ‖(U,∂_τU)(τ)‖_{X^k} ≤ C‖f‖_{X^k}ρ^{τ/2π}.
- *(ii) Uniqueness and Lipschitz dependence. Let also k ≥ 6 and ρ > e^{Ks_{k−2}}. For each C′ there are ε₀′ > 0 and L such that the following holds for ε ≤ ε₀′. If f, f′ ∈ Z^k, Pf = Pf′ = 0, ‖f‖,‖f′‖ ≤ ε, |b|,|b′| ≤ C′ε, and both solutions satisfy ‖Φⁿ(·)‖_{X^k} ≤ C′ερⁿ for all n, then*
 (5.1a) **|b−b′| ≤ Lε‖f−f′‖_{X^{k−1}}.**
 *In particular, for each f there is at most one such b.*
- *(iii) Graph. Under the hypotheses of (ii) there are a function β, defined on a ball {f ∈ Z^k: Pf = 0, ‖f‖_k ≤ ε₀}, with values in E, and K₀ such that |β(f)| ≤ K₀‖f‖²_k, |β(f)−β(f′)| ≤ K₀ε‖f−f′‖_{X^{k−1}} on the ε-ball, and: for each fixed K ≥ K₀ there is a neighborhood ‖u‖_k ≤ ε₂(K) in which a point u with 𝒞(u) = 0, Πu = f+b (Pf = 0, b ∈ E), satisfies ‖Φⁿ(u)‖_k ≤ K‖f‖_kρⁿ for all n if and only if b = β(f).*

*So, in a small ball of X^k, the decaying data form a Lipschitz graph of codimension D in the manifold {𝒞 = 0} ⊂ X^k. It is tangent at 0 to {z ∈ Z: Pz = 0}. The function β is Lipschitz even for the weaker distance of X^{k−1}. This is not a statement on a neighborhood in X^{k−1}.*

- 5.1.1 For k = 5: ρ > e^{−0.3762K} = 0.523. For (ii), (iii) with k = 6 the bound is the same. ε₀ and D depend on k and ρ. The limit is exactly solution 1, because 𝖲 and 𝖢 of Section 7 are in E.
- 5.1.2 For k = 5 there is existence only, no continuous choice of b and no manifold.
- 5.1.3 **Which data are in this set.** (5.1) prescribes a rate. If ρ is below the modulus of some multiplier with |z| < 1, solutions that converge more slowly are not in the set, although they converge. Numerically the polar l = 2 modes have |z| = 0.970. So for ρ = 0.6 most solutions that converge are missed. Two choices avoid this: ρ in the interval between the largest modulus below 1 and 1, or the following version without a rate.

**Theorem 3′ [PROVED].** *Let k ≥ 6. Let E_u and P_u be E and P for the multipliers with |z| > 1. (This means a number ρ_c > 1 with no multiplier in 1 < |z| ≤ ρ_c.) For each C′ there are ε₀ > 0 and L as follows. Let u₀, u₀′ satisfy 𝒞 = 0, and let*
 ‖Φⁿ(u₀)‖_{X^k} ≤ C′ε, ‖Φⁿ(u₀′)‖_{X^k} ≤ C′ε for all n ≥ 0, ε ≤ ε₀.
*Then |P_uΠ(u₀−u₀′)| ≤ Lε‖u₀−u₀′‖_{X^{k−1}}. So all data whose solution stays ε-close to solution 1 for all time, with or without convergence, lie in one graph {b = β_u(f)}, β_u Lipschitz with constant O(ε), over a subset of {f ∈ Z^k: P_uf = 0}.*
- 5.1.4 The set in Theorem 3′ is 𝒮_{C′,ε} = {u ∈ X^k: 𝒞(u) = 0, Φⁿ(u) exists, sup_n‖Φⁿ(u)‖_k ≤ C′ε}, in the fixed gauge and coordinates. By (2.5) it is the same, up to the constant C′, to ask for smallness at all times τ ≥ 0. Theorem 3′ does not say that each f in the ball belongs to the subset. The modes with |z| = 1 (at least 𝖲 and 𝖢) can drift. The abstract hypotheses cannot exclude this: for F(x,y) = (2x,y+y²) the bounded orbits form a graph over y ≤ 0 only. (𝖲 and 𝖢 themselves do not drift; they are tangent to exact families of solutions.) Under (M′), Theorem 4 gives solutions for all small f, after change of coordinates, scale, and scalar shift.

- 5.1.5 *The circle |z| = ρ.* By Theorem 2 only finitely many ρ in each closed interval above e^{Ks_{k−1}} are moduli of multipliers. If ρ is one of them, take a slightly smaller ρ′ with no multiplier in ρ′ ≤ |z| < ρ. Then (i) holds with E defined by |z| ≥ ρ, and with the faster rate ρ′.
- 5.1.6 *Solutions near the symmetry orbit; a remark for later use.* `lean/Assemble` (`thin`, `main`) proves, from the hypotheses of Section 5.2 and further ones on the symmetry and on the family of data, a statement on the data whose orbit stays near the set of all rescaled and shifted copies of solution 1. Two points must be kept when it is quoted. (a) "Probability zero" means **outer measure zero**: the bad set lies in a closed set of measure zero, but its own measurability is not proved. (b) *Transversality:* the direction of the perturbation must have a component on the modes with |z| > ρ₁, for some ρ₁ > 1, that is linearly independent of the parameter directions (gauge) modulo the symmetry modes. This is a fact about the concrete linearization. It is not proved here; it follows if a growing mode exists that is not a gauge mode. Nothing in this text uses the statement.

### 5.2 The hypotheses of the abstract argument
Let k ≥ 5 (k ≥ 6 for (H14)–(H21)). In case ρ > 1 (Theorem 3′) replace "ρ" by ρ_c. Choose δ > 0 with e^{K(s_{k−1}+δ)} < ρ. **Only for (ii), (iii), and Theorem 3′** we also require e^{K(s_{k−2}+δ)} < ρ; there k ≥ 6 and ρ > e^{Ks_{k−2}} are assumed. For (i), also with k ≥ 6, this is not required. n₀ is fixed below, **r = ρ^{n₀}, Σ = S^{n₀}, F = Φ^{n₀}**. Norm of E: |p| = ‖p‖_{X^{k−1}}. All constants are one C, all radii are one ε₁; they depend on n₀, k, ρ. *Structure:* Z and E are linear subspaces of X^k, Π is a linear projection with range Z, P: Z → E and Σ are linear, Ψ takes values in X^k, and the norms of X^k, X^{k−1}, X^{k−2} are restricted to X^k. F is defined for small data only; no value outside the ball is used. "Lean" names the field of the structures `Hyp`, `DiffHyp`, `ChartHyp` in `lean/Interior/Statement.lean`.

| no. | statement | proof | Lean |
|---|---|---|---|
| (H1) | r > 0, C ≥ 0, ε₁ > 0; and r < 1 in Theorem 3 | choice | `r_pos, C_nonneg, ε₁_pos`, separate argument `r < 1` |
| (H2) | ‖u‖_{k−1} ≤ ‖u‖_k | norms | `low_le` |
| (H3) | Π² = Π, ‖Πu‖_{k−1} ≤ C‖u‖_{k−1} | 4.2, 4.3 | `Pr_idem, Pr_low` |
| (H4) | ‖Σu‖_{k−1} ≤ C‖u‖_{k−1}, ΣZ ⊂ Z | (2.5), 4.1 | `S_low, S_Z` |
| (H5) | E ⊂ Z, the norm of E is ‖·‖_{k−1}, Pp = p for p ∈ E | 5.2.1 | `e_norm, e_Z, P_e` |
| (H6) | for z ∈ Z: ‖Pz‖_{k−1} ≤ C‖z‖_{k−1}, PΣz = ΣPz | 5.2.1 | `P_low, P_S` |
| (H7) | for z ∈ Z: ‖Σ(1−P)z‖_{k−1} ≤ (r/4)‖z‖_{k−1}; for p ∈ E: ‖Σp‖_{k−1} ≥ 4r‖p‖_{k−1} (this is (5.2)) | 5.2.2 | `contract, expand` |
| (H8) | P̂ maps Z^{k−1} into Z^{k−1} | 5.2.1 | included in (H5), (H6) |
| (H9) | ‖F(u)‖_k ≤ (r/4)‖u‖_k+C‖u‖_{k−1} for ‖u‖_k ≤ ε₁ (this is (5.3)) | 5.2.2 | `top` |
| (H10) | ‖F(u)−Σu‖_{k−1} ≤ C‖u‖_{k−1}‖u‖_k for ‖u‖_k ≤ ε₁ (this is (5.4)) | 5.2.3 | `quad` |
| (H11) | F is continuous for the norm of X^{k−1} on {‖u‖_k ≤ ε₁} (this is (5.5)) | (2.6), j = k−1 | `cont` |
| (H12) | 𝒞(0) = 0, F maps {𝒞 = 0}∩{‖u‖_k ≤ ε₁} into {𝒞 = 0} | Lemma 2.1, 4.1 | `M_zero, M_inv` |
| (H13) | for z ∈ Z, ‖z‖_k ≤ ε₁: 𝒞(Ψ(z)) = 0, ΠΨ(z) = z, ‖Ψ(z)−z‖_k ≤ C‖z‖²_k; and for u, u′ in {𝒞 = 0}∩{‖·‖_k ≤ ε₁} the two-point estimate ‖(1−Π)(u−u′)‖_{k−1} ≤ C(‖u‖_{k−1}+‖u′‖_{k−1})‖u−u′‖_{k−1} | Lemma 4.2 | `Psi_M, Pr_Psi, Psi_quad, tangent` |
| (H14) | ‖u‖_{k−2} ≤ ‖u‖_{k−1}; Π, Σ bounded on X^{k−2}; ‖Pz‖ ≤ C‖z‖_{k−2} on Z | (2.5), 4.2, Theorem 2 | `low2_le, Pr_low2, S_low2, P_low2` |
| (H15) | (H7) with the norm of X^{k−2} | 5.2.2 | `contract2, expand2` |
| (H16) | ‖F(u)−F(u′)−Σ(u−u′)‖_{k−2} ≤ C(‖u‖_k+‖u′‖_k)‖u−u′‖_{k−1} (this is (5.8)) | 5.5.1 | `diff_low2` |
| (H17) | ‖F(u)−F(u′)‖_{k−1} ≤ (r/4)‖u−u′‖_{k−1}+C‖u−u′‖_{k−2} (this is (5.9)) | 5.5.2 | `diff_low` |
| (H18) | the two-point estimate of (H13) with the norms of X^{k−2} | Lemma 4.2 | `tangent2` |
| (H19) | ‖Πu‖_k ≤ C‖u‖_k | 4.2 | `Pr_top` |
| (H20) | u = Ψ(Πu) if 𝒞(u) = 0, ‖u‖_k ≤ ε₁ | Lemma 4.2 | `Psi_Pr` |
| (H21) | dim E < ∞ | Theorem 2 | instance `FiniteDimensional` |
| (H22) | on X^{k−1}: J₁Π₁ = Π₂J₁, that is, Π on X^{k−1} and on X^{k−2} agree on X^{k−1}; the same for Σ, and for P on Z | 4.2.2; the linear evolution is the same on all levels; Theorem 2 | `proj₁₂` (Assemble), `J_map, J₂_map` |

(H16), (H17) are for ‖u‖_k,‖u′‖_k ≤ ε₁. **For (ii), (iii), and Theorem 3′ one n₀ is used for all rows.** LEAN_INTERIOR.md reports that (H1)–(H13), (H21) imply `Existence`; with (H14)–(H18) `Lipschitz`; and with (H19), (H20) `Graph`, for F, Σ as above. These are (i), (ii), (iii) for multiples of n₀. `lean/Spectral` and `lean/Assemble` replace some rows by weaker inputs: (H7), (H15), (H5), (H6), (H8), (H21) follow from the two-level estimate (3.9) on the levels k, k−1, k−2; (H13), (H18), (H20) follow from "𝒞 is C² and has a bounded right inverse on each level"; (H10), (H11), (H16) follow from an energy inequality for the operator with coefficients G(U), U a solution, and two product estimates. What remains as input from this text are (3.9), (H9), (H17), these energy and product estimates, the right inverse of 4.2, (H12), and (H22). I read the statement files and the build logs; I did not rebuild.

- 5.2.1 *(H5), (H6), (H8).* For large |z| the resolvent of S preserves the closed invariant space Z^{k−1}. The exterior {|z| > e^{Ks_{k−1}}} without multipliers is connected. So the resolvent preserves Z^{k−1} there, and P̂ too. E = P̂Z^{k−1} ⊂ Z^{k−1}, and E ⊂ X^k by Theorem 2. P̂ is a bounded projection that commutes with S.
- 5.2.2 *Choice of n₀.* The spectral radius of S on (1−P̂)X^{k−1} (and on (1−P̂)X^{k−2}) is < ρ, and S is invertible on E with spectral radius of S^{−1} below 1/ρ. So (H7) and (H15) hold for all large n₀; Jordan blocks are absorbed. By Propositions 3.1 and 3.3 (b), the factor in (H9) is C₀(C_δe^{(s_k+δ)Kn₀}+e^{−(2πn₀)²}) ≤ r/4 for large n₀, since s_k < s_{k−1}. C₀, C_δ do not depend on n₀. Then n₀ is fixed, and then C and ε₁.
- 5.2.3 *(H10).* The difference W of the solution and the linearized solution solves the linearized system with the source (G(U)−G₁)∂²U+(bounded functions)·(products of two factors from U, ∂U). (All second time derivatives are first eliminated, 1.5.2.) In H^{k−2}, at each time,
 ‖source‖_{H^{k−2}} ≤ C‖(U,∂_τU)‖_{X^{k−1}}‖(U,∂_τU)‖_{X^k},
 because H^{k−1} and H^{k−2} are algebras (k ≥ 4) and ∂²U ∈ H^{k−2}. **The full Cauchy data norm is needed**, since the source contains (∂_τU)². (Version 2 had the norm of U only. This was wrong.) With (2.5) at the levels k−1 and k, and the linear energy estimate at level k−1 with the source in L¹(H^{k−2}), (H10) follows. ∎

The iteration uses z_n = Πu_n ∈ Z. The component u_n−z_n is not an independent unknown; it is quadratic by (H13). So growing modes outside Z need no parameter.

### 5.3 Bootstrap [PROVED; checked in Lean from (H1)–(H13)]
If f = 0, take b = 0; the solution is solution 1. Let 0 < ε := ‖f‖_k ≤ ε₀, b ∈ E, |b| ≤ ε, u₀ = Ψ(f+b), u_{n+1} = F(u_n), z_n = Πu_n, p_n = Pz_n ∈ E, q_n = (1−P)z_n ∈ Z. By (H13), **p₀ = b** and q₀ = f. By (H3), (H4), (H10), (H13)
- (5.6) z_{n+1} = Σz_n+g_n, g_n = Π(F(u_n)−Σu_n)+ΠΣ(u_n−z_n) ∈ Z, ‖g_n‖_{k−1} ≤ C‖u_n‖_{k−1}‖u_n‖_k.

**Claim.** *Let r < 1. There are A, A′ (independent of ε) and ε₀ such that, if |p_j| ≤ εr^j for j ≤ n, then u_{n+1} is defined, ‖u_j‖_{k−1} ≤ Aεr^j and ‖q_j‖_{k−1} ≤ C₃εr^j for j ≤ n, and ‖u_j‖_k ≤ A′εr^j ≤ ε₁ for j ≤ n+1.*
*Proof.* Let C₃ ≥ 1 with ‖q₀‖_{k−1} ≤ C₃ε, A = 2(C₃+1), A′ = max(4CA/r, C₄) with ‖u₀‖_k ≤ C₄ε, and A′ε₀ ≤ ε₁. If the bounds hold up to j, then ‖q_{j+1}‖ ≤ (r/4)C₃εr^j+CAA′ε²r^{2j} ≤ C₃εr^{j+1} for small ε, since r^{2j} ≤ r^j. ‖u_{j+1}‖_{k−1} ≤ |p_{j+1}|+‖q_{j+1}‖+C‖u_{j+1}‖²_{k−1}, and ‖u_{j+1}‖_{k−1} ≤ ‖u_{j+1}‖_k ≤ A′ε is small, so ‖u_{j+1}‖_{k−1} ≤ Aεr^{j+1} for j+1 ≤ n. ‖u_{j+1}‖_k ≤ (r/4)A′εr^j+CAεr^j ≤ ½A′εr^{j+1}. ∎

### 5.4 Selection of b in discrete time [PROVED; the conclusion is checked in Lean with Brouwer's fixed point theorem]
Let D ≥ 1. (If D = 0, the claim gives (5.1).) Let π_n(b) = p_n/(εr^n), π₀(b) = b/ε. Define 𝒦₀ = {|π₀| ≤ 1}, 𝒰₀ = {|π₀| < 1}, and inductively 𝒦_{m+1} = {b ∈ 𝒦_m: |π_{m+1}(b)| ≤ 1}, 𝒰_{m+1} = {b ∈ 𝒰_m: |π_{m+1}(b)| < 1}.

*Domains and continuity.* By the claim, π_{m+1} is defined on 𝒦_m. The map b ↦ Ψ(f+b) is Lipschitz from E to X^{k−1}: by the two-point estimate in (H13), with ΠΨ(f+b) = f+b, ‖Ψ(f+b)−Ψ(f+b′)‖_{k−1} ≤ |b−b′|+Cε‖Ψ(f+b)−Ψ(f+b′)‖_{k−1}. With (H11), b ↦ u_n is continuous into X^{k−1} on 𝒦_{n−1}, and so is π_n. By induction 𝒦_m is compact, 𝒰_m is open in E, and the closure of 𝒰_m is in 𝒦_m. By (5.6)
- (5.7) π_{n+1} = r^{−1}Σπ_n+g̃_n on 𝒦_n, |g̃_n| ≤ CAA′ε²r^{2n}/(εr^{n+1}) ≤ C″ε ≤ ½.

1. If b ∈ 𝒦_m, then |π_n(b)| < ½ for n < m. Otherwise |π_{n+1}| ≥ 4·½−½ > 1.
2. On ∂𝒰_m we have |π_n| < ½ for n < m, and so |π_m| = 1 (if |π_m| < 1, then b is an interior point). Hence d_m = deg(π_m,𝒰_m,0) is defined. d₀ = 1.
3. On ∂𝒰_m: |r^{−1}Σπ_m| ≥ 4 > |g̃_m|. So r^{−1}Σπ_m+sg̃_m has no zero on ∂𝒰_m for s ∈ [0,1], and deg(π_{m+1},𝒰_m,0) = sign det(Σ|_E)·d_m. (E is a real vector space; complex pairs of eigenvalues give real invariant planes.)
4. 𝒰_{m+1} contains all zeros of π_{m+1} in 𝒰_m. By excision d_{m+1} = deg(π_{m+1},𝒰_m,0) = ±1.
5. So 𝒰_m is not empty for every m. The compact sets 𝒦_m decrease, so there is b ∈ ∩𝒦_m.

For this b, |p_n| ≤ εr^n for all n, and the claim gives ‖u_n‖_k ≤ A′εr^n. For times between the steps use (2.5) with T = 2πn₀. This is (5.1). By (H12) and Lemma 2.1 the solution solves the Einstein–scalar equations with V = 0. Finally Σ^{−n}p_n → 0 (its norm is ≤ (4r)^{−n}εr^n), so b = −Σ_nΣ^{−n−1}Pg_n, and |b| ≤ CΣ_n(4r)^{−n−1}ε²r^{2n} ≤ Cε². ∎(i)

- 5.4.1 The Lean proof uses instead: for each continuous φ from 𝒦_n into the ball of radius εr^n there is b ∈ 𝒦_n with p_n(b) = φ(b). It needs only Brouwer's fixed point theorem and Tietze's theorem. Both proofs are complete.

### 5.5 Differences: proof of (ii), (iii), and Theorem 3′ [PROVED; the part after 5.5.2 is checked in Lean for r < 1]

**5.5.1 Proof of (H16).** d = U−U′ satisfies the linearized system with source (G(U)−G₁)∂²d+(G(U)−G(U′))∂²U′+(terms (U,∂U,U′,∂U′)·(d,∂d)) (up to signs). Its H^{k−3} norm is bounded by C(‖u‖_k+‖u′‖_k)‖d‖_{k−1}, since H^{k−3} is an algebra for k ≥ 5 and by (2.5) and by (2.6) at level k−1. **Here (2.6) is needed for all times τ ∈ [0,2πn₀]**: it bounds sup_τ‖d(τ)‖_{k−1} by ‖u−u′‖_{k−1}. The linear energy estimate at level k−2 gives (H16). ∎

**5.5.2 Proof of (H17).** Let k ≥ 6. We show the following analog of Proposition 3.3 (b), at order k−1. *There are ε_n, C_n with ‖Φⁿ(u)−Φⁿ(u′)‖_{k−1} ≤ C₀(Ā_{k−1}(T)+e^{−T²})‖u−u′‖_{k−1}+C_n‖u−u′‖_{k−2} for ‖u‖_k,‖u′‖_k ≤ ε_n.* Then (H17) follows as in 5.2.2, from s_{k−1} < s_{k−2} and ρ > e^{Ks_{k−2}}.
1. If it fails, there are u_j,u_j′ → 0 in X^k that violate it with C_n = j. Put δ_j = ‖u_j−u_j′‖_{k−1} > 0, w_j = (U_j−U_j′)/δ_j. By (2.6) with level k−1, w_j is bounded at order k−1 on [0,T+1]. The violated inequality and this bound give ‖u_j−u_j′‖_{k−2}/δ_j ≤ C(T)/j → 0. **By (2.6) with level k−2, w_j → 0 at order k−2.**
2. *Equation.* w_j solves
 G(z,U_j)^{cd}∂_c∂_dw_j+𝔏_j^c∂_cw_j+𝔐_jw_j+(𝔄_jw_j)^{cd}∂_c∂_dU_j′ = 0,
 where 𝔄_j = ∫₀¹G_U(z,U_j′+s(U_j−U_j′))ds, 𝔏_j = ∫₀¹F_{∂U}(…)ds, 𝔐_j = ∫₀¹F_U(…)ds, with F_{∂U}, F_U at (z, U_j′+s(U_j−U_j′), ∂(…)). So G(·,U_j) → G₁ in C¹ and 𝔏_j → L in C⁰.
3. Apply ∂^α, |α| = k−2. The terms with k−1 derivatives on w_j are those of (3.4) at order k−1, up to o(1). The terms from the first three expressions are treated as in 3.5 step 2, with k−1 in place of k for w_j; the coefficients contain U_j, U_j′ at order ≤ k−1 (derivatives of U up to order k−2, of ∂U up to order k−1), which are even better than there. The new terms come from (𝔄_jw_j)∂²U_j′. They are products of a smooth function, factors ∂^{β_i}U_j or ∂^{β_i}U_j′ from 𝔄_j, one factor ∂^βU_j′ with 2 ≤ |β| ≤ k, and one factor ∂^γw_j, with |γ|+(|β|−2)+Σ|β_i| ≤ k−2. For k = 6 the pairs (|β|,|γ|) of top total order are:

| orders of β and γ | ∂^βU_j′ | ∂^γw_j |
|---|---|---|
| (6,0), (5,1), (4,2), (3,3) | → 0 in L² | bounded in L^∞, because w_j has order 5 and H² ⊂ L^∞ |
| (2,4) | → 0 in L^∞ | bounded in L² |

 For general k ≥ 6: if |γ| ≤ k−3, then ∂^γw_j is bounded in H² ⊂ L^∞, and ∂^βU_j′ → 0 in L²; if |γ| = k−2, then |β| = 2 and ∂²U_j′ → 0 in L^∞. The factors from 𝔄_j have order ≤ k−2 in U, so they are bounded in L^∞. So (3.4) holds at order k−1.
4. Steps 3 to 5 of 3.5 apply with k−1 in place of k, including the averaging interval (T,T+η). This contradicts the choice of the sequences. ∎

**5.5.3 The cone condition.** Let u_n, u_n′ be two orbits of F with 𝒞 = 0 and ‖u_n‖_k,‖u_n′‖_k ≤ C′ε for all n. (In the case of (ii), even ≤ C′εr^n.) Put d_n = u_n−u_n′, y_n = Πd_n, a_n = Py_n ∈ E, c_n = (1−P)y_n, D_n = ‖d_n‖_{k−1}; norms of a_n, c_n in X^{k−2}. By (H18), ‖d_n−y_n‖_{k−2} ≤ CεD_n. With (H14)–(H17)
- (5.10a) a_{n+1} = Σa_n+e_n, |e_n| ≤ CεD_n; |a_{n+1}| ≥ 4r|a_n|−CεD_n; |c_{n+1}| ≤ (r/4)|c_n|+CεD_n;
- (5.10b) D_{n+1} ≤ (r/4+Cε)D_n+C(|a_n|+|c_n|).

Let M_n = |c_n|+ηD_n. Choose first η with ηC ≤ r/8, then ε small with Cε(1+η) ≤ ηr/8. Then Cε/η ≤ r and
- (5.11) M_{n+1} ≤ (3r/8)M_n+(r/8)|a_n|, |a_{n+1}| ≥ 4r|a_n|−rM_n.

**Claim: |a_n| ≤ M_n for all n.** If |a_n| > M_n for one n, then |a_{n+1}| ≥ 3r|a_n| ≥ ½r|a_n| ≥ M_{n+1}, and by induction |a_{n+j}| ≥ (3r)^j|a_n| for all j, with |a_n| > 0. But |a_{n+j}| ≤ CD_{n+j}. In case (ii), D_{n+j} ≤ 2C′εr^{n+j}, a contradiction for large j. In the case of Theorem 3′, r = ρ_c^{n₀} > 1, D_{n+j} ≤ 2C′ε and 3r > 1, a contradiction too.

So M_{n+1} ≤ (r/2)M_n, **D_n ≤ η^{−1}(r/2)^nM₀**. From a₀ = Σ^{−n}a_n−Σ_{j<n}Σ^{−j−1}e_j and |Σ^{−n}a_n| ≤ (4r)^{−n}(r/2)^nM₀ → 0,
- (5.12) |a₀| ≤ Σ_j(4r)^{−j−1}CεD_j ≤ C‴εM₀ ≤ C⁗ε‖d₀‖_{X^{k−1}}.
This uses only r > 0. (5.12) is the first statement of Theorem 3′ (norms on E are equivalent). *Graph:* write Πu₀ = f+b, Πu₀′ = f′+b′ with b = P_uΠu₀. By (H13), ‖u₀−u₀′‖_{k−1} ≤ 2(‖f−f′‖_{k−1}+|b−b′|). So |b−b′| ≤ Cε(‖f−f′‖_{k−1}+|b−b′|), and |b−b′| ≤ 2Cε‖f−f′‖_{k−1} for small ε. So 𝒮_{C′,ε} is a Lipschitz graph over the set (1−P_u)Π𝒮_{C′,ε}. If there is no multiplier with |z| > 1, the statement is empty. Jordan blocks with |z| = 1 are in the complement, and their growth is slower than ρ_c^n. ∎(3′)

**5.5.4 (ii).** Let u₀ = Ψ(f+b), u₀′ = Ψ(f′+b′). Then a₀ = b−b′, c₀ = f−f′, and by (H13) ‖d₀‖_{k−1} ≤ 2(‖f−f′‖_{k−1}+|b−b′|). (5.12) gives |b−b′| ≤ Cε(‖f−f′‖_{k−1}+|b−b′|), so (5.1a) for small ε. The decay at multiples of n₀ is sufficient. ∎(ii)

**5.5.5 (iii).** Define β(f) = b from (i) (unique by (ii)). The first two bounds are (i) and (ii). Let u be small with 𝒞(u) = 0. By (H20) u = Ψ(f+b), and by (H19) ‖f‖,|b| ≤ C‖u‖_k. If b = β(f), then (i) gives the decay with K₀. Conversely, let ‖Φⁿ(u)‖_k ≤ K‖f‖ρⁿ. For n = 0 this gives |b| ≤ CK‖f‖. So (ii) applies with C′ = max(CK,K₀) and ε = ‖f‖ to u and to Ψ(f+β(f)), and b = β(f). The radius ε₂ depends on K. (If f = 0, then u = 0.) Tangency at 0: |β(f)| ≤ K₀‖f‖². ∎(iii)

- 5.5.6 I do not claim that β is C¹ away from 0.

### 5.6 Solutions without spherical symmetry [PROVED]
**Proposition 5.1.** *The family of Theorem 3 (i) contains solutions that are not isometric to a spherically symmetric space-time near the initial slice.*

*Slice.* The proof below uses the slice τ = 0 and the certificate (step 2 (a)). Remark 5.6.4 gives the version without a computer.
*Proof.*
1. *Invariant.* 𝒲 = C_{abcd}*C^{abcd} (C = Weyl tensor). In a spherically symmetric metric the magnetic part of C with respect to radial observers is zero, so 𝒲 = 0. If E_{ij}, B_{ij} are the electric and magnetic parts on a slice, 𝒲 = const·E^{ij}B_{ij}, const ≠ 0. Since B = 0 for solution 1, δ𝒲 = const·E₁^{ij}δB_{ij}. E₁ is trace-free with eigenvalues (−2,1,1)·λ, the first one radial, so δ𝒲 = const·λδB_{ss} (δB is trace-free). λ is a nonzero multiple of Ψ₂.
2. *λ is not zero.* Two independent proofs.
 - *(a) Certificate.* C_{ϑφϑφ} = Riem_{ϑφϑφ}−½(Ric_{ϑϑ}+Ric_{φφ})+R/6. In spherical symmetry with Ric = 2dφdφ, Ric_{ϑϑ} = 0 and R = 2|∇φ|². So
 (5.13) w := r²C_{ϑφϑφ} = 2m/r+⅓r²|∇φ|² = −2r²Ψ₂ (orthonormal components),
 1−2m/r = (μ−ξω₂⁺)(μ−ξω₂⁻)/(μ+ξ²Q)², r²|∇φ|² = ξ²ω₄⁺ω₄⁻/(μ+ξ²Q)². `certificate.py`, part (b): **w > 3/100 for 3/10 ≤ ξ ≤ 1 and all τ** (exact input, RT error 2^{−24}, rational comparison).
 - *(b) Without a computer (idea of review R2, checked here).* Suppose that C = 0 on an open set. By analyticity C = 0 everywhere. Let σ = |∇φ|², Schouten tensor 𝒫_{ab} = ∂_aφ∂_bφ−σg_{ab}/6. C = 0 implies ∇_c𝒫_{ab} = ∇_a𝒫_{cb} in dimension 4. So
 ∂_aφ∇_b∂_cφ−∂_cφ∇_a∂_bφ−(∂_cσ g_{ab}−∂_aσ g_{cb})/6 = 0.
 φ₁ is not constant on x = 0 (Lemma 7.1). Where dφ is time-like, write ∂_aφ = yu_a, u·u = −1, y ≠ 0, σ = −y². Contract with u^a and take b, c orthogonal to u: ∇_b∂_cφ is a multiple of g_{bc}. Contract with u^a and u^b and take c orthogonal to u: −y∇_u∂_cφ+∂_cσ/6 = 0, and ∂_cσ = 2y∇_u∂_cφ, so ∇_u∂_cφ = 0 and ∂_cσ = 0. So y is constant on the surfaces orthogonal to u, u is geodesic, and its expansion tensor is H·(metric). With the proper time s along x = 0: □φ = 0 gives y′ = −3Hy, and Raychaudhuri's equation with Ric(u,u) = 2y² gives H′ = −H²−⅔y². On x = 0, φ₁ is analytic, 4π-periodic in τ, and not constant. So y has a zero of finite order m ≥ 1 at some regular time s₀. Then H = −y′/(3y) = −m/(3(s−s₀))+O(1), and H′ = m/(3(s−s₀)²)+O(1) > 0 near s₀, which contradicts H′ ≤ 0. So C is not identically zero, and λ is an analytic function of (τ,ξ), not identically zero. So for τ₀ outside a discrete set, λ(τ₀,·) is nonzero on an interval of ξ ∈ (0,1). ∎(b) How (b) is used is explained in 5.6.4.
3. *Data.* Write the metric of the slice as ds²+R(s)²dσ². Let S_A be an axial vector harmonic, l ≥ 2, S_{AB} = D_{(A}S_{B)}, D^BS_{AB} = −½(l(l+1)−2)S_A. Take γ′ = 0, φ′ = π′ = 0, 𝐤′_{ss} = 0, 𝐤′_{sA} = a(s)S_A, 𝐤′_{AB} = β(s)S_{AB}, with a ∈ C_c^∞(J), where J is an interval with λ ≠ 0. The trace of 𝐤′ and 𝐤₁·𝐤′ are zero, so the linearized Hamiltonian constraint holds. The momentum constraint is a′+2(R′/R)a−((l(l+1)−2)/(2R²))β = 0, which determines β ∈ C_c^∞(J). Complete it with ∂_τh_{nb} from step 1 of 4.2. This gives f_a ∈ Z. The curl of 𝐤′ gives δB_{ss} = c_l a(s)R^{−2}Y_{lm}, c_l ≠ 0. (γ′ = 0, and matter terms enter only the antisymmetric part of the curl. So no other term appears.)
4. *Finitely many conditions.* The map a ↦ δB_{ss} is injective, and P has finite rank. So the space 𝒜 = {a ∈ C_c^∞(J): Pf_a = 0} has finite codimension in C_c^∞(J). Take 0 ≠ a ∈ 𝒜, f = εf_a. The data are εf_a+O(ε²) in X^k, since |b| ≤ Cε². 𝒲 on the slice depends continuously on two derivatives of the data (k ≥ 5). So 𝒲 = ε·const·λδB_{ss}+O(ε²), not zero for small ε. ∎

**The test region.** Let J be an interval of the radial variable, inside ξ < 1, on which λ ≠ 0 and |∇φ₁|² ≠ 0 at τ = 0. (λ ≠ 0 for 3/10 ≤ ξ ≤ 1 by the certificate. |∇φ₁|² is analytic; if it is zero at τ = 0 on an interval, replace τ = 0 by a nearby time, see 5.6.4; it is not identically zero because it is not zero at some points of x = 0, Lemma 7.1.) J₁ ⊂⊂ J, 𝐀 = {τ = 0, s ∈ J̄₁}, 𝓡 = {−c₁ ≤ τ ≤ 1, ξ ≤ (1+ξ₁)/2}. For small c₁ > 0 all solutions extend to 𝓡 (2.3, solved backward in time). Let 𝒪 ⊂⊂ 𝓡 be a fixed neighborhood of 𝐀.

*Relation.* For two solutions write (g,φ) ⇒ (g′,φ′) if there is an isometry from (𝒪,g) onto an open subset of (𝓡,g′). (No condition on orientation.) This relation does not have to be transitive or symmetric. We say that two solutions are *not related* if neither (g,φ) ⇒ (g′,φ′) nor (g′,φ′) ⇒ (g,φ).

*Family.* Choose an N-dimensional space 𝒜_N ⊂ 𝒜 of profiles with support in J₁ and l = 2, m = 0, with a norm such that ‖f_a‖_{X^k} ≤ 1/2 for |a| ≤ 1. Let g_a, |a| ≤ 1, be the solution of Theorem 3 with f = εf_a, 0 < ε ≤ ε₀. By (H10) for all times in a fixed short interval (its proof is a finite-time estimate, and it holds backward in time also) and |b| ≤ Cε²:
- (5.14) 𝒲(g_a) = ε𝒲′_a+O(ε²) in C⁰(𝓡), uniformly in |a| ≤ 1. 𝒲′_a is linear in a and bounded in C¹(𝓡). On 𝐀, 𝒲′_a = const·λc_2a(s)R^{−2}Y_{20}.

(𝒲 needs two derivatives of g. The error in g has order k−1 ≥ 4, so its second derivatives are in H² ⊂ L^∞.)

*Sample points.* The functions 𝒲′_a|_𝐀 are linearly independent for a basis of 𝒜_N. So there are p, p₁,…,p_N ∈ 𝐀, all in one normal neighborhood of p for ĝ₁, such that L: a ↦ (𝒲′_a(p_i))_i is invertible on 𝒜_N ≅ ℝ^N. Let E_a be an orthonormal frame of g_a at p that depends smoothly on g_a(p), and p_i = exp_p(E₁v_i) for the metric g₁. Put p_i(a) = exp_p^{g_a}(E_av_i), and Q(a) = ε^{−1}(𝒲(g_a)(p_i(a)))_i. Since 𝒲(g₁) = 0 and p_i(a) = p_i+O(ε):
- (5.15) Q(a) = La+O(ε).

*Consequence of an isometry.* If ψ: (𝒪,g_a) → (𝓡,g_{a′}) is an isometry, q = ψ(p), F = Dψ(p)E_a, then ψ(p_i(a)) = exp_q^{g_{a′}}(Fv_i), and 𝒲 is preserved up to a sign. So
- (5.16) Q(a) = ±ℋ_{a′}(q,F), ℋ_{a′}(q,F) = ε^{−1}(𝒲(g_{a′})(exp_q^{g_{a′}}(Fv_i)))_i.

ℋ_{a′} is Lipschitz in (q,F), uniformly in a′ and ε for F in bounded sets, because ε^{−1}𝒲(g_{a′}) is bounded in C¹(𝓡) (three derivatives of g are in H^{k−3} ⊂ L^∞; k ≥ 5). (q,F) ranges over the orthonormal frames of g_{a′}, a manifold of dimension 4+6 = 10.

**Proposition 5.2 (lower bound for the number of solutions) [PROVED].** *Let k ≥ 5. For each N > 10 there is c_N > 0, and for each η ∈ (0,1) there is ε(η,N) > 0, such that for 0 < ε ≤ ε(η,N) Theorem 3 gives, with data ‖f‖_k ≤ ε, at least c_Nη^{10−N} solutions, no two of which are related.*
*Proof.*
1. *The frames F in (5.16) lie in a compact set that does not depend on a, a′, ε.* An isometry preserves Ric = 2dφ², so it preserves dφ up to sign, and it preserves C. Let σ_φ = |∇φ|² and v = ∇φ/|σ_φ|^{1/2} at p for g_a, and in the same way at q for g_{a′}. σ_φ(q) = σ_φ(p) is bounded away from 0, and C_{abcd}C^{abcd} has the same value at p and q, also bounded away from 0 (for solution 1 it is a nonzero multiple of λ²). So q lies in a compact subset of 𝓡 where, for solution 1 also, λ and |∇φ₁|² are bounded away from 0 (for small ε). The coordinate components of v are bounded at p and q.
 - *v time-like.* Dψ maps v(p) to ±v(q). Both are unit time-like vectors in a compact set. The linear isometries between two Lorentz spaces that map one given time-like unit vector to another one form a compact set.
 - *v space-like.* On v^⊥ consider the g-symmetric endomorphism 𝖬^a{}_c = C^a{}_{bcd}v^bv^d. For solution 1, v is in the radial plane. The other radial direction u in v^⊥ is time-like, and it is an eigendirection of 𝖬; the angular plane is the other eigenspace. The two eigenvalues differ by a nonzero multiple of λ, since 𝖬 is trace-free on v^⊥. For small ε the eigenvalue near the first one stays real and simple, and its eigenline is close to u, so it is time-like. (We do not use that the perturbed Weyl tensor is of type D, which can fail.) Dψ maps this line at p to the line at q. We are in the first case.
2. *Number of arrows.* Fix a′. The compact set of step 1 is covered by Cη^{−10} sets of diameter ≤ c₂η. If g_a ⇒ g_{a′} and g_{a₁} ⇒ g_{a′} with the same sign in (5.16) and with frames in the same set, then |Q(a)−Q(a₁)| ≤ Cc₂η, and by (5.15) |a−a₁| ≤ C(c₂η+ε) < η for small c₂ and ε ≤ ε(η,N). So in each η-separated set of parameters at most 2Cη^{−10} elements a satisfy g_a ⇒ g_{a′}.
3. *Independent set.* Take a maximal η-separated subset 𝒱 of {|a| ≤ 1}; n_𝒱 := #𝒱 ≥ cη^{−N}. Join a and a′ by an edge if g_a ⇒ g_{a′} or g_{a′} ⇒ g_a. By step 2 there are at most 2Cη^{−10}n_𝒱 edges, also for each subset of 𝒱 in proportion to its size. So each induced subgraph has a vertex of degree ≤ 4Cη^{−10}. Choose such a vertex, remove its neighbors, and repeat. This gives at least n_𝒱/(1+4Cη^{−10}) ≥ c_Nη^{10−N} vertices without edges between them. ∎

- 5.6.0 *What Proposition 5.2 does not say.* Version 2 concluded "no finite number of continuous parameters describes the family". **This does not follow**, and with arbitrary continuous parametrizations it is false in general: a continuous image of an interval can be a square. The correct topological statement is the next one.

**Proposition 5.3 (families with any number of parameters) [PROVED].** *Let k ≥ 6, and let ρ be as in Theorem 3 (ii). For each d ≥ 1 and each ε₂ > 0 there is a continuous injective map from the closed unit ball D^d ⊂ ℝ^d into the graph of Theorem 3 (iii), with ‖data‖_{X^k} ≤ ε₂, such that the solutions of two different points of D^d are not related. This remains true if one also allows a constant scaling of the metric, that is, isometries (𝒪,g) → (𝓡,c²g′), c > 0, and shifts of φ.*
*Consequence: no finite number of continuous real functions on the set of data that take equal values on related solutions can separate the unrelated ones.* (n functions would give a continuous injective map D^d → ℝⁿ for d > n, which contradicts invariance of dimension.)
*Proof.* Let N > 2d+11, and let g_a be as above, with b = β(εf_a).
1. *Two-point estimate.* The data are u_a = Ψ(εf_a+β(εf_a)). By (5.1a), |β(εf_a)−β(εf_{a′})| ≤ Cε²|a−a′|, and Ψ−1 is C^∞ with vanishing first derivative at 0. So u_a−u_{a′} = εf_{a−a′}+O(ε²|a−a′|) in X^k. By (H16) for all times in a short interval (forward and backward), U_a−U_{a′} = εU′_{a−a′}+O(ε²|a−a′|) at order k−2 ≥ 4, where U′ is the linearized solution. So
 (5.17) 𝒲(g_a)−𝒲(g_{a′}) = ε𝒲′_{a−a′}+O(ε²|a−a′|) in C⁰(𝓡).
 The metrics g_a, g_{a′} differ by O(ε|a−a′|) in C², so p_i(a)−p_i(a′) = O(ε|a−a′|). ε^{−1}𝒲(g_{a′}) is bounded in C¹. Hence
 (5.18) Q(a)−Q(a′) = L(a−a′)+O(ε|a−a′|). For small ε, Q is bi-Lipschitz onto its image.
2. *Dimension of the set of related pairs.* Let g_a ⇒ c²g_{a′}. The metric c²g_{a′} has 𝒲 = c^{−4}𝒲(g_{a′}) and the exponential map of g_{a′}, with frames F scaled by c^{−1}. So by (5.16), a = Q^{−1}(±c^{−4}ℋ_{a′}(q,c^{−1}Λ-frame)), where the frame is written as c^{−1}·(reference orthonormal frame of g_{a′} at q)·Λ, Λ ∈ O(1,3). The right side is locally Lipschitz in (a′,q,Λ,c) ∈ ℝ^N×ℝ⁴×O(1,3)×(0,∞), by (5.17) and step 1. Q^{−1} is Lipschitz on the image of Q. So the set 𝖱𝖾𝗅 of pairs (a,a′) with g_a ⇒ c²g_{a′} for some c is contained in a countable union of Lipschitz images of subsets of ℝ^{N+11}. Its Hausdorff dimension is ≤ N+11. The same holds with a, a′ exchanged. (No compactness of the frames is needed here. Shifts of φ do not matter, because only the metric is used.)
3. *A good affine d-plane.* For t ∈ ℝ^N and an N×d matrix M consider (t,M,x,y) ↦ (t+Mx,t+My), x ≠ y ∈ ℝ^d. For fixed x ≠ y this is a linear surjection from the space of (t,M) onto ℝ^{2N}. So the map is a submersion, and the preimage of 𝖱𝖾𝗅 has dimension ≤ (N+Nd+2d)−2N+(N+11) = Nd+2d+11. Its projection to the space of (t,M), which has dimension N+Nd, has dimension ≤ Nd+2d+11 < N+Nd. So for almost every (t,M) no pair of points t+Mx ≠ t+My, x ≠ y, is in 𝖱𝖾𝗅, in either order. Choose such (t,M) small, with rank M = d, so that t+Mx is in the parameter ball for |x| ≤ 1.
4. x ↦ u_{t+Mx} is continuous into X^k, since β is continuous into the finite-dimensional space E, and Ψ is smooth. It is injective, since Πu_a has the component εf_a. ε is taken so small that the data are ≤ ε₂. ∎

- 5.6.1 *Linear form.* δ𝒲 vanishes on residual gauge modes, on 𝖲, 𝖢, and on spherical modes. It has infinite-dimensional image on {f: Pf = 0}. For k ≥ 6 the graph of Theorem 3 is tangent to this space.
- 5.6.2 These propositions concern the *interior*. I do not prove that the cone N of 6.1 is not round.
- 5.6.3 `interior_proof/weyl_check.py` (NUMERICAL) agrees with (5.13) to 2·10⁻⁴ by finite differences. It is a test of the formula, not a proof.
- 5.6.4 *Other initial times; proof without the certificate.* Let τ₀ > 0 be small, such that λ(τ₀,·) ≠ 0 on an interval (5.6 step 2 (b); all but discretely many τ₀). The bounded linear map from the data at τ = 0 to the solution at τ₀ sends f_a, a ∈ 𝒜_N (profiles at τ = 0), to linearized solutions with δ𝒲 at τ₀. For fixed a ≠ 0, δ𝒲(τ,s) = const·λ(τ,s)δB_{ss}(τ,s), and δB_{ss}(τ,·) → δB_{ss}(0,·) ≠ 0 as τ → 0. λ is analytic and not identically zero, so for a in C_c^∞(J), J any interval, there are small τ and s ∈ J with λ(τ,s)δB_{ss}(τ,s) ≠ 0. (The zero set of λ has empty interior, and δB_{ss} is continuous and not zero at some point of {0}×J, so not zero in a neighborhood.) So 𝒲 ≠ 0 at some point of 𝓡 for the solution with data εf_a+O(ε²). This proves Proposition 5.1 without the certificate. In the same way the test region of Propositions 5.2 and 5.3 can be taken in a slice τ = τ₀ near 0; the maps a ↦ 𝒲′_a restricted to an open set near {0}×J are injective by the same argument, and this is all that is used in (5.15) and (5.18).

---

## 6. The past cone

### 6.1 Statement
**Theorem 5 [PROVED].** *Let k ≥ 5, and let a solution satisfy (5.1). Put c = −(log ρ)/K and t = −log r₁(τ), r₁ = area radius of solution 1 on C. Then:*
- *(i) The curve x = 0 has finite proper time, and the curvature is unbounded along it. Call its end O′. **Inside the evolved region {τ ≥ 0, ξ ≤ ξ₁}**, the boundary N of the causal past of this curve is a null hypersurface {ξ = 1+a(τ,ϑ)}, where a has k−2 derivatives, each ≤ Cεe^{−ct}.*
- *(ii) For the sections S_t = N∩{τ = const}, u = −r₁, and a suitable normalization of the outgoing null coordinate, each rescaled quantity X in (2.1), (2.2) of CONE_GENERAL.md satisfies, with n₀ = k−4,*
 (6.1) Σ_{i+j≤n₀}|(r∇)^i(rL̲)^j(X−X₁)| ≤ Cεe^{−ct}, |log ω−log ω₁| ≤ Cεe^{−ct}.
- *(iii) log ω+κt is bounded, with the same κ = 0.386144725… for all generators. So N ∈ 𝒩(κ,Cε,k−4).*

- 6.1.1 *r₁ is a time on C.* Let s be a future affine parameter of a generator of C. Raychaudhuri's equation gives d²r₁/ds² = −r₁(dφ₁/ds)² ≤ 0. If dr₁/ds ≥ 0 at one point, then dr₁/ds ≥ 0 at all earlier points, so r₁ does not tend to ∞ toward the past. But r₁(τ−2π) = e^Kr₁(τ). So dr₁/ds < 0 everywhere, and t = Λτ+(bounded periodic function) with dt/dτ between positive constants. So ρ^{τ/2π} = e^{−cΛτ} ~ e^{−ct}. No numerical bound is needed. (`certificate.py` (c) also gives 1−2m/r > 14/25 on C.)
- 6.1.2 *Definitions and norms.* γ = metric induced on S_t. L̲ = tangent to the generators of N with L̲u = 1. L = the other null normal of S_t, with g(L,L̲) = −2Ω², ω = Ω². **The null second fundamental forms and the torsion are defined with the normalized pair e₃ = Ω^{−1}L̲, e₄ = Ω^{−1}L, g(e₃,e₄) = −2:** for X, Y tangent to S_t,
 (6.1a) χ̲(X,Y) = g(∇_Xe₃,Y) = Ω^{−1}g(∇_XL̲,Y), χ(X,Y) = g(∇_Xe₄,Y) = Ω^{−1}g(∇_XL,Y), ζ_S(X) = ½g(∇_Xe₄,e₃), η = ζ_S+∇log Ω, η̲ = −ζ_S+∇log Ω.
 So η+η̲ = 2∇log Ω. *Check on solution 1:* L̲r₁ = −1, so trχ̲ = −2/(Ωr) and rΩtrχ̲+2 = 0, as required by CONE_GENERAL.md (2.1). (Version 2 defined χ, χ̲ with L, L̲ themselves. Then rΩtrχ̲+2 = 2(1−Ω) on solution 1, which is not zero. This was an error of definition; R3 9.9.)
 - *Weights.* (6.1) is claimed for the following quantities X:
 rΩχ̲̂, rΩtrχ̲+2, rΩ^{−1}χ̂, rΩ^{−1}trχ, rη, rη̲, r∇log Ω, r∇φ, rL̲log Ω, rL̲φ, rΩ^{−2}Lφ, and r^{−2}γ−γ_{S²}.
 - *Norms.* The components of the 2-tensors χ, χ̲ and of the 1-forms are taken in frames of S_t that are orthonormal for the **physical** metric γ; the weights r, Ω are written explicitly. For a 1-form this means r|η|_γ = |η|_{r^{−2}γ}. The tensor r^{−2}γ−γ_{S²} is measured with the **round** metric γ_{S²} (or, equivalently, r^{−2}γ), not with γ; otherwise a factor r^{−2} would appear. X₁ is the value on solution 1; for tensors X−X₁ is taken by components in frames that are ε-close, and χ̲̂, χ̂, η, η̲, ∇log Ω, ∇φ are zero on solution 1.
 - CONE_GENERAL.md 2.1 writes "η, η̲ at most ε" without the factor r. If one reads it as |η|_γ ≤ ε, it is false in general. The factor r must be written there.
- 6.1.3 *Regularity of v.* The normalization in (ii) uses an outgoing null coordinate v whose values on the initial outgoing hypersurface depend on the angle through a factor of class C^{k−3}. Hypothesis 7.1 contains only quantities on N, so this is sufficient for it. An application to exterior data with n₀ angular derivatives must use this v and needs k ≥ n₀+4.

### 6.2 Proof of (i)
Put c′ = cΛ. By (5.1) and H² ⊂ L^∞, all derivatives of U of order ≤ k−2 are ≤ Cεe^{−c′τ}.
1. *Equations.* Describe a null covector near the conormal of C by a = ξ−1, b_A = ζ_A/ζ_ξ (angular components), and the angle ϑ. ζ_τ is determined by p = 0. For solution 1, p is conformal to −(ζ_τ+μξζ_ξ)²+μ²ζ_ξ²+(μ+ξ²Q)²|ζ̸|²/ξ², so ζ_τ = μ(1−ξ)ζ_ξ+O(|ζ̸|²/ζ_ξ), and
 (6.2) ȧ = μa+𝒬₁+𝓡₁, ḃ = μb+𝒬₂+𝓡₂, ϑ̇ = 𝒬₃+𝓡₃, (log ζ_ξ)˙ = −μ+𝒬₄+𝓡₄.
 𝒬₁,𝒬₂,𝒬₄ are smooth and O(|a|²+|b|²), 𝒬₃ = O(|b|). The 𝓡_i contain the perturbation of the metric and its first derivatives; they are C^{k−3} functions of (τ,a,b,ϑ) with all derivatives ≤ Cεe^{−c′τ}.
2. *Fixed point.* An orbit with (a,b) small for all τ ≥ τ₀ satisfies, with ν = (a,b),
 (6.3) ν(τ) = −∫_τ^∞e^{μ(τ−s)}(𝒬+𝓡)ds, ϑ(τ) = ϑ₀+∫_{τ₀}^τ(𝒬₃+𝓡₃)ds.
 Here ϑ is in one of finitely many charts of S², and b_A are the components of the covector b in this chart. Take each chart as a larger domain around a smaller one, such that the smaller ones cover S². The displacement of ϑ is ≤ C₂ε, so an orbit that starts in a smaller domain stays in the larger one, and all bounds are uniform. By uniqueness the solutions agree on overlaps. (Version 2 embedded S² in ℝ³, but this does not trivialize the covector b.) Use the set {|ν| ≤ C₁εe^{−c′τ}, sup|ϑ−ϑ₀| ≤ C₂ε} and the norm sup e^{c′τ}|ν|+ε^{1/2}sup|ϑ−ϑ₀|. For two elements, sup e^{c′τ}|δν_new| ≤ Cε(sup e^{c′τ}|δν|+sup|δϑ|) and sup|δϑ_new| ≤ C sup e^{c′τ}|δν|+Cε sup|δϑ|, since 𝒬₃ = O(|b|) is integrable. So the right side is a contraction for small ε. So for each (τ₀,ϑ₀) there is exactly one such orbit. Conversely let ν be small and bounded, 𝔐(τ) = sup_{s≥τ}|ν|. Then (6.3) gives 𝔐 ≤ C𝔐²+Cεe^{−c′τ}, so 𝔐 ≤ 2Cεe^{−c′τ}, and it is the same orbit.
3. *Regularity.* The functions 𝒬_i, 𝓡_i are C^{k−3} in (a,b,ϑ), and their derivatives of order k−3 are Hölder continuous with exponent ½, uniformly, with the factor εe^{−c′τ} for 𝓡_i. [∂^βU, |β| = k−2, is bounded in H² ⊂ C^{0,1/2} in x. In τ: ‖f‖_{L^∞} ≤ C‖f‖_{H^1}^{1/2}‖f‖_{H²}^{1/2}, and ∂_τ∂^βU is bounded in H¹, so the exponent is ½ too.] Differentiate (6.3) formally in ϑ₀, up to order k−3. The derivatives (∂^jν,∂^jϑ) satisfy linear equations of the same form with the kernel of the contraction, and with sources that are products of lower derivatives and ∂^i(𝒬,𝓡), i ≤ j. Each source is ≤ Cεe^{−c′τ} in the first equation, and integrable in the second. So the linear equations have unique solutions in the same weighted space, and by the uniform contraction theorem with parameters they are the derivatives. Result: ν and ϑ are C^{k−3} in ϑ₀, |∂^jν| ≤ Cεe^{−c′τ}, |∂^j(ϑ−ϑ₀)| ≤ Cε for j ≤ k−3. So ϑ₀ ↦ ϑ(τ) is a diffeomorphism that is C^{k−3}-close to the identity, uniformly in τ. The orbits form a graph ν = (a,b)(τ,ϑ), C^{k−3} in ϑ, with derivatives ≤ Cεe^{−c′τ}. The τ-derivatives follow from the invariance equation ∂_τν = (right side of (6.2))−ϑ̇·∂_ϑν.
4. *The graph is a conormal bundle.* Let α = ζ·dz be the canonical 1-form, and Γ the 3-dimensional set of the covectors of step 3, normalized by ζ_ξ = 1. α(H_p) = 2p, and 𝓛_{H_p}α = dp up to sign. **After restriction to the manifold {p = 0}** both are zero. The same holds for fH_p, f any function, since 𝓛_{fH_p}α = f𝓛_{H_p}α+α(H_p)df; so it holds for the parameter τ. So for v tangent to Γ at time τ₀, with φ the flow and α̂ = α/ζ_ξ,
 α̂(v) = (ζ_ξ(τ)/ζ_ξ(τ₀))·α̂(Dφ·v). By (6.2) the first factor is ≤ Ce^{−μ(τ−τ₀)}, and α̂(Dφ·v) is bounded by step 3. Let τ → ∞: α̂(v) = 0. So dξ+b_Adϑ^A+ζ_τdτ = 0 on Γ. This says that ∂_Aa = −b_A and ∂_τa = −ζ_τ/ζ_ξ. So N = {ξ = 1+a} is a null hypersurface with these generators. (k−3 ≥ 2, so Γ is a C¹ graph with bounded derivatives.) **The first derivatives of a are functions of (g,a,b) of class C^{k−3}. So a is C^{k−2}, with derivatives ≤ Cεe^{−c′τ}.**
5. *N is the past cone of O′.* Let 𝒱 = ξ−1−a and m(z) = min d𝒱(v) over future causal v with dτ(v) = 1. For solution 1, v = e₀+Σω_ie_i with |ω| ≤ 1, so m = μ(ξ−1). For the perturbed metric, m is C¹ for ξ ≥ 1/2, m = 0 on N because N is null, and m is C¹-close to μ(ξ−1). So m = (μ+O(ε))𝒱 for ξ ≥ 1/2.
 - If 𝒱 > 0 at a point, then d𝒱/dτ ≥ (μ/2)𝒱 along each future causal curve. So it leaves {ξ ≤ ξ₁} in finite time.
 - If 𝒱 < 0, follow the null direction with d𝒱(v) = m. 𝒱 decreases at least as fast as −e^{μτ/2}, until ξ ≤ 3/4. From there the curve ẋ = −(μ/8)x/|x| is time-like for solution 1 with a uniform margin (radial frame velocity between −7/8 and 0), so also for g. It reaches x = 0.
 So, in the evolved region {τ ≥ 0, ξ ≤ ξ₁}, {𝒱 < 0} is the causal past of the curve x = 0: a point with 𝒱 > 0 is not in it, and neither is a point with 𝒱 = 0, because 𝒱 does not decrease through 0 along future causal curves (d𝒱/dτ ≥ m ≥ −C|𝒱|). N is its boundary. Nothing is said on causal curves that leave the region.
6. *O′ is singular.* The proper time along x = 0 is ∫e^{−Λτ}O(1)dτ < ∞. By the proof of Lemma 7.1, φ₁ is not constant on x = 0. So there is τ_* with ∂_τφ₁(τ_*,0) ≠ 0. Spatial derivatives of φ₁ vanish at x = 0. So the scalar curvature 2|∇φ₁|² of solution 1 is −c_*e^{2Λτ}, c_* > 0, at the points (τ_*+2πj,0). For the perturbed solution R = 2|∇φ|² differs from it by e^{2Λτ}O(εe^{−c′τ}). So |R(τ_*+2πj,0)| → ∞. ∎(i)

### 6.3 Proof of (ii) and (iii)
1. *Affine tangent.* Let ζ(τ) be the covector along a generator given by (6.2). Then 𝒦 = g^{−1}ζ is affinely parametrized (up to orientation). Ω^{−2}L̲ is geodesic, so 𝒦 = const·ω^{−1}L̲ on each generator. With ĝ = ĝ₁+h, g^{−1} = e^{2Λτ}ĝ^{−1}, the τ-component is 𝒦^τ = e^{2Λτ}ζ_ξ·𝖠(τ,ĝ,a,b), with 𝖠 smooth and bounded away from 0. And du/dτ = −r₁′(τ) = e^{−Λτ}·(positive periodic function), so L̲^τ = e^{Λτ}·(positive periodic function). Hence
 (6.4) log ω = −Λτ−log|ζ_ξ|+(smooth bounded function of (τ,ĝ,a,b))+(constant on the generator).
 The term −Λτ is the same for solution 1 and cancels in the difference.
2. *Lapse.* So along a generator d/dτ(log ω−log ω₁) = (function of g, ∂g, a, b, class C^{k−3}, minus its value on solution 1) = O(εe^{−c′τ}). No second derivative of a appears. One constant on each generator is free. Choose it so that log(ω/ω₁) → 0; step 2a realizes this choice. Then log(ω/ω₁) = −∫_τ^∞(…)ds along the generator. It is C^{k−3} in (τ,ϑ), with derivatives ≤ Cεe^{−c′τ}.
2a. *The null coordinates exist.* Let u be given on N by u = −r₁(τ). Its derivative along the generators is not zero, so the eikonal equation g^{−1}(du,du) = 0 has a unique solution near N with these values and with du not proportional to the conormal of N (N is not characteristic for this branch). Its level sets are outgoing null hypersurfaces through S_t. Let 𝒢₀ be the one through S₀. On 𝒢₀ choose a function v with v = 0 on S₀ and with derivative on S₀, in the outgoing null direction, equal to the prescribed positive function of the angle, of class C^{k−3} by step 2. Solve g^{−1}(dv,dv) = 0 with these values and the ingoing branch. The level set v = 0 is the ingoing null hypersurface through S₀, that is N, by uniqueness of null geodesics. The generators of N do not meet, by the diffeomorphism property in 6.2 step 3. *Nondegeneracy of the characteristics:* the map from (point of S₀, transverse parameter on 𝒢₀, parameter along the characteristic) to space-time has invertible derivative along N. In the directions tangent to N this is the diffeomorphism property. For the transverse Jacobi field 𝖩, the number g(𝖩,𝒦) is constant along the null geodesic and is not zero, so 𝖩 is not tangent to N. By compactness, for each finite τ-interval, u and v exist in a neighborhood of that segment of N, which may shrink as τ → ∞. For k = 5 the function v is C² near N (its data on S₀ are C^{k−3}); no higher transverse regularity is claimed. Only quantities on N are used. Ω^{−2}L̲ is a constant multiple of the vector g^{−1}dv, which is geodesic, so ω is the function of step 1, and the prescribed factor in dv on S₀ is the free constant on each generator.
3. *Frame.* The metric of S_t, the vector L̲ = ∂_u+(angular part), and the second null normal L with g(L,L̲) = −2Ω² are, after rescaling (rL̲, rΩ^{−2}L, r^{−2}γ), smooth functions of (τ,ĝ,a,b) and of log(ω/ω₁), so C^{k−3}, and differ from solution 1 by Cεe^{−c′τ}. The coordinate ϑ is the fixed angular coordinate on S², not a label carried by the generators. So r^{−2}g|_{S_t} converges to the standard round metric, and no limiting diffeomorphism enters. The angular part of rL̲ is O(εe^{−c′τ}).
4. *Connection coefficients.* By (6.1a) and since X, Y are tangent to S_t,
 rΩχ̲(X,Y) = g(∇_X(rL̲),Y), rΩ^{−1}χ(X,Y) = g(∇_X(rΩ^{−2}L),Y)+(term with X(Ω^{−2})·g(L,Y) = 0),
 and rζ_S(X) = ½rg(∇_X(Ω^{−2}L),L̲)+(multiple of rX log Ω). (r = r₁(τ) is constant on S_t.) So the weighted quantities of 6.1.2 are obtained from one derivative, tangent to S_t, of the fields rL̲, rΩ^{−2}L, log(ω/ω₁) of step 3 and from first derivatives of ĝ, evaluated on unit vectors of γ (that is, r^{−1}·(unit vectors of r^{−2}γ), which gives the scale-invariant form). No transverse derivative of the coordinates u, v is used. They are C^{k−4}, and they differ from solution 1 by Cεe^{−c′τ}. rL̲log Ω is of the same kind. rL̲φ, r∇φ, rΩ^{−2}Lφ are C^{k−3}. The background values are smooth functions of τ. This is (6.1). ∎(ii)
5. *Rate.* For solution 1, by (3.3), ω₁^{−1}L̲₁ ~ e^{(2Λ−μ)τ}∂_τ and L̲₁ ~ e^{Λτ}∂_τ, so ω₁ = e^{−(Λ−μ)τ}·(periodic) = e^{−κΛτ}·(periodic). With step 2, log ω+κt is bounded. ∎

- 6.3.0 *Regularity in one line:* h is C^{k−2}; (a,b) is C^{k−3}; a alone is C^{k−2}; the null frame and log(ω/ω₁) are C^{k−3}; the second fundamental forms, the torsion, and ∇log Ω are C^{k−4}.
- 6.3.1 *Derivative count.* The older texts have a graph of class C^{k−3} and take two derivatives. This would give k−5. The relation ∂_Aa = −b_A gives the missing derivative. So k−4 is correct.
- 6.3.2 *Correction to CONE_GENERAL.md 7.1.* The alternative there, "or only ≤ ε₀ for all t", is not sufficient for a bounded log ω+κt. A constant small error in rL̲log ω changes the rate. The second review is right. Theorem 5 gives the form with decay, so this does not affect the result here.
- 6.3.3 The distance between two generators in the metric r^{−2}g on S_t changes by a factor in [e^{−Cε/c},e^{Cε/c}], since the angular velocity has a bounded derivative ≤ Cεe^{−c′τ}. (Physical distances shrink like r.) So the distortion rate of CONE_GENERAL.md 5.4 is 0.

---

## 7. One tuned parameter

### 7.1 Corrected hypothesis
Elements of Z: 𝖲 = (ĝ₁,0) (scaling, z = 1) and 𝖢 = (0,1) (shift of φ, z = −1). A *residual gauge mode* is an element 𝔤_W := (e^{2Λτ}𝓛_Wg₁, Wφ₁) of Z, with W a vector field that solves □₁W^a+R₁^a{}_bW^b = 0. (Note e^{2Λτ}𝓛_Wg₁ = 𝓛_Wĝ₁−2ΛW^τĝ₁. The field ∂_τ does not have to satisfy the equation for W.) Let 𝒢^k ⊂ Z^k be the space of all 𝔤_W with Cauchy data of W in H^{k+1}×H^k(B).

**Lemma 7.0 [PROVED].** *𝒢^k is a closed subspace of Z^k that S maps into itself (k ≥ 4).*
*Proof.* S-invariance: Θ and scaling map solutions W to solutions W. For any vector field, ∇_a∇_bW_c = ∇_aσ_{bc}+∇_bσ_{ac}−∇_cσ_{ab}+Riem₁·W with σ = ½𝓛_Wg₁. So the second derivatives of W on the slice, including ∂_τ∂_xW, are controlled by first derivatives of 𝔤_W and by W: ‖W‖_{H^{k+1}×H^k} ≤ C(‖𝔤_W‖_{X^k}+‖W‖_{H^k×H^{k−1}}). By compactness of the embedding (Peetre's lemma) the range is closed. ∎

**(M′)** *There is c₀ > 0, −c₀ > s₄, with this property. Let E₀ be the full generalized spectral space of S in Z for |z| ≥ e^{−Kc₀}, with algebraic multiplicities, and 𝒢₀ = 𝒢∩E₀. (It is a finite-dimensional S-invariant subspace.) Then the quotient E₀/𝒢₀ has real dimension 3, and it is spanned by the classes of 𝖲, 𝖢, and of one real, spherically symmetric element Y ∈ E₀ whose class is an eigenvector of S on E₀/𝒢₀ with multiplier z_Y, |z_Y| > 1.*

- 7.1.1 (M′) refers to the reduced system (2.1), (2.2), to the map S of 1.3, and to the ball B. By Lemma 7.2 the choice of the ball does not matter.
- 7.1.2 Y is an element of the generalized spectral space. We do not ask that Y itself is an eigenvector. If z_Y is also a multiplier of a gauge mode, SY = z_YY+(gauge) is possible, as in the example S = [λ,1;0,λ] of review R2. The proof below needs only a basis of E₀, not a diagonal form.

**Lemma 7.1 [PROVED].** *𝖲 and 𝖢 are in Z, and no nontrivial combination of them is in 𝒢. So hypothesis (M) of INTERIOR.md is false. The function φ₁ is not constant on x = 0.*
*Proof.* λ²g₁ and φ₁+const are solutions with V = 0, so 𝖲, 𝖢 ∈ Z. *φ₁ on x = 0:* if it is constant there, it is 0 by φ₁∘Θ = −φ₁. The regular solution of the radial wave equation is determined by its values at ξ = 0 (power series in ξ²), so φ₁ = 0 everywhere, a contradiction. *Combination:* 𝒢 is S-invariant, and the multipliers 1 and −1 are different, so if a combination is in 𝒢, then 𝖲 or 𝖢 is. If 𝖢 is gauge, then 𝓛_Wg₁ = 0, Wφ₁ = 1. Average W over rotations. On x = 0 it is W^τ∂_τ, so ∂_τφ₁ has no zero there; but φ₁(τ+4π) = φ₁(τ). If 𝖲 is gauge, then 𝓛_Wg₁ = g₁, Wφ₁ = 0, after averaging. On x = 0 the analytic function φ₁ is not constant, so W = 0 on x = 0, and then g₁(∂_τ,∂_τ) = (𝓛_Wg₁)(∂_τ,∂_τ) = 0 there, a contradiction. ∎

**Lemma 7.2 (two balls) [PROVED].** *Let B ⊂ B′ = {|x| ≤ ξ₁′}, 1 < ξ₁ < ξ₁′ < 41/40, and let S, S′ be the maps on B, B′. The restriction 𝖱: X^k(B′) → X^k(B) is an isomorphism between the generalized eigenspaces of S′ and S for each z ≠ 0, also inside Z and inside 𝒢.*
*Proof.* 𝖱S′ = S𝖱 by 1.1.5. Along future causal curves dξ/dτ ≥ μ(ξ−1). So for some m, each past causal curve from {2πm}×B′ meets {τ = 0} in B. So the solution on {2πm}×B′ depends only on the data on B: S′^m = 𝖠𝖱 with a bounded map 𝖠 (extend the data and solve), and S^m = 𝖱𝖠. If (S′−z)^ju = 0 and 𝖱u = 0, then S′^mu = 0, so u = 0 since z ≠ 0. If (S−z)^ju = 0: on ker(S−z)^j, S = z+𝖭 with 𝖭^j = 0, so S is invertible there (S^{−1} = z^{−1}Σ_{i<j}(−𝖭/z)^i; no finite dimension is needed). So u = S^mu₁ = 𝖱𝖠u₁ with u₁ in the same space, and 𝖠u₁ is a generalized eigenvector, because S′𝖠 = 𝖠S: 𝖱 is surjective, and S′𝖠𝖱 = S′^{m+1} = 𝖠𝖱S′ = 𝖠S𝖱. Constraints, gauge condition, and the equation for W propagate in the same domains of dependence, so the same holds in Z. For 𝒢, extend the Cauchy data of W to B′, solve the equation for W, and form 𝔤_W; by the domain of dependence the result at time 2πm is 𝖠 applied to the data on B. ∎

### 7.2 Theorem 4
**What is changed.** Version 1 claimed coordinates that are O(ε)-close to (τ,x) for all τ ≥ 0. The proof does not give this, and review R2 is right. A growing residual gauge mode corresponds, for example, to a change of the time or place of the singular point. In the original coordinates the difference grows without bound. The following statement controls the change of coordinates only near the initial slice. **This is a weaker statement, not a repair of the old one.**

**Theorem 4 [CONDITIONAL on (M′)].** *Let k ≥ 5, 0 < c < c₀, B ⊂ B′ as in Lemma 7.2. Let p ↦ 𝒟_p ∈ X^{k+2}(B′) be a C² family of data with 𝒞(𝒟_p) = 0 and 𝒟₀ = 0 (solution 1 at p = 0), such that the class of ∂_p𝒟_p|₀, projected to E₀/𝒢₀, has a nonzero component along Y in the basis Y, 𝖲, 𝖢. There are ε₀, C, c₁ > 0 such that for each f ∈ Z^{k+2}(B′) with norm ε ≤ ε₀ there are p, σ, c_φ = O(ε) with the following property. Let (g,φ) be the solution with data Ψ(Π𝒟_p+f), on [−c₁,c₁]×B″, B ⊂ int B″ ⊂ B′.*
- *(a) There is a diffeomorphism 𝖥 from a neighborhood of {0}×B in this solution onto a neighborhood of {0}×B, with ‖𝖥−id‖ ≤ Cε in H^{k+2} of space-time.*
- *(b) The data of 𝖥_*(g,φ) on {0}×B are the initial data of a solution (g̃,φ̃) on [0,∞)×B of the Einstein–scalar equations with V = 0, and*
 (7.1) g̃ = e^{2σ}e^{−2Λτ}(ĝ₁+h), φ̃ = φ₁+c_φ+ϕ, ‖(h,ϕ;∂_τh,∂_τϕ)(τ)‖_{X^k(B)} ≤ Cεe^{−cΛτ}.

*So a future development of the data on a space-like ball, which is O(ε)-close to {0}×B in the given solution, converges in its own coordinates to (λ²g₁,φ₁+c_φ), λ = e^σ. By uniqueness of the development, (g̃,φ̃) and (g,φ) are isometric where both are defined near {0}×B. Theorem 5 applies to (e^{−2σ}g̃,φ̃−c_φ).*

*Proof that (M′) implies Theorem 4 [PROVED].*
1. *Basis.* Take ρ = e^{−Kc}; increase c slightly (still c < c₀) so that no multiplier has modulus ρ. E ⊂ E₀ is S-invariant and contains Y (after subtraction of its component with |z| ≤ ρ, which is in 𝒢₀), 𝖲, 𝖢. So E has a basis Y, 𝖲, 𝖢, 𝔤_{W₁},…,𝔤_{W_m}, D = m+3. By Theorem 2 and Lemma 7.2 all these elements extend to B′ and are smooth. The identity in Lemma 7.0 then shows that the W_i are smooth on B′; they solve their wave equation on [−2c₁,2c₁]×B″ for small c₁.
2. *Change of coordinates.* Let |p| ≤ C₀ε. The solution (g,φ) exists on [−c₁,c₁]×B″ and is O(ε)-close to solution 1 in H^{k+2} of space-time (2.3, forward and backward in time; the domain shrinks by O(c₁)). For v ∈ ℝ^m, |v| ≤ C₀ε, W_v := Σv_iW_i, let F_v solve the wave map equation from (·,g) to (·,g₁),
 (7.2) g^{ab}(∂_a∂_bF^c−Γ₁{}^d_{ab}∂_dF^c+Γ₁{}^c_{de}(F)∂_aF^d∂_bF^e) = 0 (V(g) = 0 was used),
 with the Cauchy data at τ = 0 of the time-one flow of −W_v. (W_v is defined on a slightly larger set, so the flow exists for small v.) It is a semilinear wave equation with principal coefficients in H^{k+2}. F = id is a solution for v = 0, for every such g. So F_v exists on [−c₁,c₁]×B″ (smaller B″, c₁), is in H^{k+2} with ‖F_v−id‖_{H^{k+2}} ≤ C|v|, is continuous in v, and is a diffeomorphism onto a set that contains [−c₁/2,c₁/2]×B. (F_v)_*g satisfies V = 0, because this says that the identity from (F_v)_*g to g₁ is a wave map.
 (F_v)_*(g,φ) contains one derivative of F_v^{−1}. So it is in H^{k+1} of space-time and, by (F) with k+1 > 3, it is continuous in v. Its Cauchy data on {0}×B are in H^{k+1/2}×H^{k−1/2} ⊂ X^k, are O(ε). *Joint continuity.* For fixed f, the data 𝒟_p depend continuously on p in X^{k+2}, so g depends continuously on p in H^{k+2} (continuous dependence in 1.5), F_v depends continuously on (p,v) in H^{k+2} (energy estimate for (7.2)), and with (F) the data on {0}×B are continuous in (p,v), and then in θ = (p,v,σ,c_φ) below, with values in X^k.
3. *First-order expansion.* For θ = (p,v,σ,c_φ) ∈ ℝ^D, |θ| ≤ C₀ε, let u₀(θ) ∈ X^k be the data of (e^{−2σ}(F_v)_*g, (F_v)_*φ−c_φ) relative to solution 1. 𝒞(u₀(θ)) = 0. **Claim:** in X^{k−1}, with a constant that depends on C₀,
 (7.3) u₀(θ) = f+p∂_p𝒟₀+Σv_i𝔤_{W_i}−2σ𝖲−c_φ𝖢+O(ε²).
 - *The map F_v.* Put F_v = id−W_v+𝖯_v. The linearization of (7.2) at F = id, g = g₁, is −(□₁W+R₁W)-type, so W_v solves it. Insert: 𝖯_v solves the linearized equation with a source that consists of terms quadratic in (W_v,𝖯_v,∂W_v,∂𝖯_v) and terms (g−g₁)·(∂²,∂,1)(W_v,𝖯_v); terms (g−g₁) without a factor W_v or 𝖯_v are absent, because id solves (7.2) for every g with V(g) = 0. The Cauchy data of 𝖯_v are O(|v|²) and smooth. The energy estimate gives ‖𝖯_v‖_{H^{k+1}} ≤ C(|v|²+ε|v|) = O(ε²). (One derivative is spared for the products.)
 - *Transport of the background.* (F_v)_*g₁ = g₁+𝓛_{W_v}g₁+O(ε²) in H^k of space-time, since g₁ is smooth and F_v−id is known up to O(ε²) in H^{k+1}. The same for φ₁.
 - *Transport of the perturbation.* For G = g−g₁ ∈ H^{k+2}: ‖(F_v)_*G−G‖_{H^k} ≤ C‖F_v−id‖_{H^{k+1}}‖G‖_{H^{k+1}} = O(ε²), by u∘F−u = ∫₀¹(∂u)∘(id+s(F−id))·(F−id)ds and the factors ∂F^{−1}−1.
 - *The data at v = 0.* Ψ(Π𝒟_p+f) = p∂_p𝒟₀+f+O(ε²) in X^{k+2}, since 𝒟₀ = 0, ∂_p𝒟₀ ∈ Z, and by Lemma 4.2.
 - *Scaling and shift* are exact: e^{−2σ} and −c_φ give −2σ𝖲−c_φ𝖢+O(ε²).
 - *Trace.* H^k of space-time restricts to H^{k−1/2}×H^{k−3/2} ⊂ X^{k−1} on {0}×B. ∎(7.3)

 So PΠu₀(θ) = 𝖫θ+Pf+O(ε²). 𝖫 is invertible: modulo 𝒢 it is triangular in (p; σ, c_φ) by the hypothesis on ∂_p𝒟₀, and it is the identity on the coordinates v up to terms from p.
4. *Selection.* Use 5.3 and 5.4 with θ in place of b, and u₀(θ) in place of Ψ(f+b). The bootstrap needs only ‖u₀(θ)‖_k ≤ Cε, ‖(1−P)Πu₀(θ)‖_{k−1} ≤ Cε, and |PΠu₀(θ)| ≤ ε. Let C₀ be so large that |PΠu₀(θ)| ≥ 2ε for |θ| = C₀ε. Put 𝒰₀ = {|θ| < C₀ε, |PΠu₀(θ)| < ε}, 𝒦₀ the same with ≤. Then |PΠu₀| = ε on ∂𝒰₀, and deg(PΠu₀,𝒰₀,0) = deg(PΠu₀,{|θ| < C₀ε},0) = sign det 𝖫 = ±1, by the homotopy 𝖫θ+s(Pf+O(ε²)). The induction of 5.4 is unchanged. It gives θ with |PΠu_n| ≤ εr^n for all n, and (5.1) for the solution with data u₀(θ). Undo the exact scaling and shift. This is (7.1), with 𝖥 = F_v. (f = 0, ε = 0: take θ = 0.) ∎

- 7.2.1 Only one physical parameter p is tuned. v, σ, c_φ describe the choice of the slice, the coordinates, and the limit.
- 7.2.2 Uniqueness of p is not proved here.
- 7.2.3 f needs two more derivatives than the conclusion. The reason is the change of the initial slice.
- 7.2.4 *Not proved:* a statement on a global change of coordinates between the given gauge and the new one, or a uniform bound in the original coordinates (τ,x).

### 7.3 What a computer-assisted proof of (M′) needs
**Reduction [PROVED].** By Lemma 7.0, S acts on the Banach space Z/𝒢. Its generalized spectral space for |z| ≥ e^{−Kc₀} is E₀/𝒢₀, with the correct algebraic multiplicities. *Proof.* As in 5.2.1 the resolvent in the exterior region preserves the closed invariant space 𝒢, so the projection P̂₀ for |z| ≥ e^{−Kc₀} satisfies P̂₀𝒢 = 𝒢∩E₀ = 𝒢₀. With Z = E₀⊕Z_r, Z_r = (1−P̂₀)Z, we get 𝒢 = 𝒢₀⊕(𝒢∩Z_r), so Z/𝒢 = E₀/𝒢₀⊕Z_r/(𝒢∩Z_r). The spectral radius of S on the second summand is at most that on Z_r, which is < e^{−Kc₀}. ∎ So (M′) as formulated in 7.1 is a statement on the quotient only, and Jordan blocks that connect Y with gauge modes do not matter. The gauge modes do not have to be computed. (Version 1 used the quotient for a stronger form of (M′), which does not follow from it. This was the gap named in review R2, 10.9.) What remains is to identify Z/𝒢 with concrete variables, sector by sector.

| sector | statement to prove, with algebraic multiplicity | numerical rate, modulus of z (NUMERICAL) |
|---|---|---|
| l = 0 | exactly z(Y), 1 (𝖲), −1 (𝖢), each simple; nothing else in \|z\| ≥ e^{−Kc₀} | next rate not checked here |
| axial l = 1 | nothing to compute: every regular perturbation is gauge (gr-qc/9809059) | – |
| polar l = 1 | no multiplier modulo gauge | −1.04 (0.17) in ROUTE_NEAR.md; −0.09 (0.86) in the literature. **Not resolved** |
| **polar l = 2** | no multiplier with \|z\| ≥ e^{−Kc₀}. So c₀ < 0.0174 | **−0.0174 (0.970)** |
| polar l = 3, 4 | the same | −0.481 (0.44), −0.875 (0.22) |
| axial l = 2, 3, 4 | the same | −0.673 (0.31), −0.956 (0.19), −1.246 (0.12) |
| all l > l₀ | explicit l₀ and a bound for all l > l₀ | no number known |

1. *Gauge-invariant variables.* For l ≥ 2 one must prove that the kernel of the map to the Gerlach–Sengupta variables is exactly 𝒢 in the space Z^k (including regularity at the center and on B). For l = 0, 1 the gauge has to be fixed by hand. PROOF OUTLINED in the literature for smooth functions; not written here for Z^k.
2. *Function class.* By Theorem 2 it is sufficient to exclude eigenfunctions that are smooth up to ξ₁ > 1. A computation with analytic functions must also show that smooth eigenfunctions belong to its class. This is not shown. An alternative is to work in H^k in ξ with k ≥ 4.
3. *Validation.* A numerical gap between 0.970 and 1 is not a proof. One needs a verified bound for the resolvent of the period map on a contour, for example on |z| = 1 without neighborhoods of ±1, that includes the truncation error in all variables. The norm of this resolvent is not known, so I give no estimate of the needed accuracy.
4. *Explicit l₀.* The proof of Proposition 3.3 gives no number. A quantitative high-frequency estimate is needed. j > 2/25 is the natural input. **This is the first line that is not closed on the way to (M′).**
5. For each sector l ≥ 1 a proof that covers |z| ≥ 1 only is sufficient: the multipliers are isolated outside e^{Ks₄}, so there is some c₀ > 0 for finitely many sectors. No size of c₀ is needed for Theorem 4.

---

## 8. What is not proved, and points to check

### 8.1 First lines that are not closed
1. **(M′)**: explicit l₀ (7.3.4), the identification of the quotient (7.3.1), polar l = 2 and l = 1, and the other sectors.
2. Theorem 4 with coordinates that are controlled for all time (7.2.4). Uniqueness of p.
3. ε₀, D, and the constants are not explicit. Propositions 3.3 (b) and (H17) are proved by contradiction.
4. The input (E) of CONE_GENERAL.md 4.1, for noise outside the cone. Not touched here.
5. Non-round cones (5.6.2). Data on a full asymptotically flat slice.
6. In Theorem 3′: which f belong to the set (5.1.4).

### 8.2 What the next reader should check first
R3 has read version 2 and found the high-frequency argument, the products for k = 5 and k = 6, the selection, and the difference argument correct. New or changed since then, and read by no one else:
1. Section 1.5, items 1, 5, 6 (one torus for all times; first derivatives of the coefficient maps; linear system for k = 1, 2).
2. Proposition 5.2 (sample points and frames) and **Proposition 5.3** (dimension count).
3. Section 6.1.2 and 6.3, steps 1, 2a, 4: the normalization of χ, χ̲, the torsion, and the weights.
4. Remark 5.6.4 (version without the certificate).
Tests that are independent of this text: for −∂_τ²w+∂_x²w−2c∂_τw = 0, (3.1) gives Y = e^{−cτ}, which is correct. R1 found the exponents 1±2κ, 1±κ, 1 by an independent integration of the 11×11 transport system (NUMERICAL). On solution 1, rΩtrχ̲ = −2 with (6.1a).

### 8.3 Dependence on computers
Theorem 1 uses j > 2/25 (`certificate.py`) and the RT data. All other theorems use Theorem 1 and the RT existence theorem. The value κ = 0.386… is used only through s₄ < 0. Proposition 5.1 needs no further computation, by proof 5.6 step 2 (b). The certificate relies on the Arb library. It stops if the SHA-256 value of RefA.dat, the number of fields, or their dimensions are not the expected ones. Proposition 5.1 has a second proof without it (5.6.4). Lean is not needed for any proof in this text; it is an additional check of the abstract steps.

### 8.4 Novelty
I did not repeat a literature search. Credit: Reiterer 1510.05310 for finite codimension by a high-frequency effect ("This paper leaves open whether its results can be applied to the linearized Einstein equations about Choptuik's critical spacetime"); RT for the background; Donninger–Moscatelli 2601.19516 for the structure of an argument without symmetry. I do not claim novelty.

---

## 9. Confidence (my judgment: statement and written proof survive a careful referee, up to small repairs)

| statement | V1 | V2 | V3 | R3 on V2 |
|---|---|---|---|---|
| Theorem 1 | 98 % | 98 % | 98 % | "correct", conditional on the certificate |
| Theorem 2, system | 92 % | 94 % | 95 % | 97 % |
| Theorem 3 (i), k ≥ 5 | 87 % | 90 % | 92 % | 94 % |
| Theorem 3 (ii), (iii), k ≥ 6 | 82 % | 87 % | 90 % | 92 % |
| Theorem 3′ | – | 86 % | 91 % | 94 % |
| Proposition 5.1, given Theorem 3 | 96 % | 98 % | 98 % | "correct" |
| Proposition 5.2, given Theorem 3 | – | 90 % (with a final sentence that did not follow) | 90 % | "correct with repair" |
| Proposition 5.3, given Theorem 3 | – | – | 88 % | method proposed there |
| Theorem 5, given (5.1) | 88 % | 91 % (but false as printed) | 92 % | 94 % after the normalization, 0 % as printed |
| Theorem 4 as an implication from (M′) | – | 85 % | 88 % | 91 % |
| (M′) is true for some c₀ > 0 | 88 % | 88 % | 88 %, numerical evidence only | – |

These numbers are judgments, not measurements. Version 2 had 91 % for a Theorem 5 that was false as printed. The relative order is more useful than the values. R2 and R3 are one independent model. No human specialist has read this text.

---

## 10. Where each review point is handled

### 10.1 REVIEW_INTERIOR_PROOF_ASTRA.md (R2)

| R2 | point | verdict | where |
|---|---|---|---|
| 1.2 | 𝔅 is antiperiodic, L^c is only equivariant under J | agree, repaired | 2.1.1, 3.2, 3.3 step 5 |
| 1.3 | global measure: exhaustion, homogeneity convention | agree, written | 3.4 step 1 |
| 1.5 | commutator identity at energy regularity | agree, mollifier argument written | (3.5a) |
| 1.11 | sign bundle in the compactness argument | agree | 3.3 steps 6–8 |
| 2.2 | products for general dependence on ∂U | agree; the system is quadratic in ∂U, stated and used; table for k = 5 | 2.1.1, 3.5 step 2 |
| 3.1 | positive energy density | agree | 3.5 step 3 |
| **3.3** | **averaging interval outside the range of Ā_k** | **agree, an error; repaired with θ₁ supported in (T,T+η)** | 3.2, (3.7), 3.5 step 4 |
| 3.4 | order of the limits; derivatives of the symbol do not matter | agree | 3.5 steps 4, 5 |
| 3.5 | k = 1 and X⁰ | agree; the linear case is proved with weakly null sequences | 3.5 (a) |
| 4.1 | attribution of Nussbaum's formula | agree; quotient-algebra proof, and a quotation read in Hennion | 1.4 (D), 1.4.1 |
| 4.2–4.3 | wording on Riesz projections, k ≥ 2, exterior component only | agree | 3.6 |
| 5.1–5.7 | Section 4 correct | no change, except (R1 4.7) one R for all levels, as before | 4 |
| 6.3 | meaning of "never projected on" | agree, reworded | end of 5.2 |
| 6.5 | ε = 0; domains of the maps | agree. Open neighborhoods are not needed: 𝒰_m is open by induction, and continuity on the closed set 𝒦_m is sufficient for the degree | 5.3, 5.4 |
| 7.2 | (5.9): lower-level difference bound, averaged coefficients, pairs at k = 6 | agree, written | (2.6), 5.5.2 |
| 7.6 | topology of the graph; "only one b" | agree | 5.1 (ii), (iii) |
| 8.3.1 | RT error 2^{−24} | agree, used | `certificate.py` |
| 8.3.2 | conversion to double precision | **agree, a real defect: the mantissas have 68 bits**; exact input now. The bounds do not change visibly | 3.1, `certificate.py` |
| 8.3.3 | rational comparisons | agree | `certificate.py` |
| 8.3.4, 9.1 | 0.567 was rounded upward; Raychaudhuri instead | agree, both done | 6.1.1 |
| 8.6 | analytic proof that the Weyl tensor is not zero | agree; I checked the steps and wrote it. Use on the slice τ = 0: 5.6.4 | 5.6 step 2 (b), 5.6.4 |
| 9.3 | function space for the angular variable | agree; finitely many charts (corrected in V3) | 6.2 step 2 |
| 9.4 | differentiation with respect to the parameter | agree, written | 6.2 step 3 |
| 9.5 | Lie derivative only after restriction | agree | 6.2 step 4 |
| 9.7 | curvature nonzero at a central phase | agree, written | 6.2 step 6 |
| 9.9 | optical construction of the normalization | agree, written | 6.3 step 2a |
| 9.11 | tensor conventions | agree | 6.1.2, 6.3 step 4 |
| 9.13 | metric in the distortion statement | agree | 6.3.3 |
| 10.2 | precise form of (M′) | agree | 7.1 |
| 10.4 | two balls | agree, written | Lemma 7.2 |
| 10.6 | quadratic remainder | agree, written | (7.3) |
| **10.8** | **global coordinate closeness in Theorem 4** | **agree, not repairable by the present proof; statement weakened** | 7.2 |
| **10.9** | **quotient and Jordan blocks in 7.3** | **agree; repaired by formulating (M′) on the quotient, with Lemma 7.0. The concrete identification of the quotient and the validated bounds stay open** | 7.1, 7.3 |
| 11.2 | S = DΦ(0) not a Fréchet derivative in X^k | agree | 1.3 |
| 11.3, 11.5 | Andersson–Moncrief: hypotheses, normal velocity, collar | agree, written | 1.5, 2.3 |
| 11.6 | nontrapping certificate | agree; new complete certificate | 3.1 |

### 10.2 REVIEW_INTERIOR_PROOF.md (R1)

| R1 | point | verdict | where |
|---|---|---|---|
| 2.3 | time window; proposal: supremum over [T−2,T] | agree on the error. I use θ₁ in (T,T+η) and [T,T+1] instead, because the solution exists on [0,T+1]. Both repairs work | 3.2, 3.5 |
| 2.4 | mollification; k = 1 | agree | (3.5a), 3.5 (a) |
| 2.5 | torus and time as an extra unknown | agree, written | 1.5 |
| 3 | count for k = 5 | agree, table included | 3.5 step 2 |
| 5.4 | \|b−b′\| ≤ Cε‖f−f′‖ | agree, proved | (5.1a), 5.5.3, 5.5.4 |
| 5.5 | fixed constant in (5.1) | agree | 5.1 (iii) |
| 6.2 | "the script uses these numbers correctly" | partly disagree: 2^{−25} is the bound for one part of the correction only, and the double conversion was not exact | `certificate.py` |
| 7.1 | visible hypotheses | agree | 5.1.1, 8.1, 8.3 |
| 7.2 | infinite-dimensional family | agree with the result. The step "one of finitely many discrete maps" and the compactness of the isometries (boosts) were not justified there. My proof counts frames in a compact 10-dimensional set instead; the exponent is N−10 in place of N. The conclusion on continuous parameters in V2 did not follow; Proposition 5.3 replaces it | Propositions 5.2, 5.3 |
| 8.3 | regularity of v | agree | 6.1.3 |
| 8.6 | causal past in the evolved region | agree | 6.1 (i), 6.2 step 5 |
| 9.1 | extension from B to B′ | agree, written | Lemma 7.2 |

### 10.3 LEAN_INTERIOR.md (L)

| L | point | verdict | where |
|---|---|---|---|
| 4.1 | hypotheses on P on Z only | agree | 5.1, (H5)–(H8) |
| 4.2 | f = 0 | agree | 5.3 |
| 4.3 | continuity in b needs the two-point form of (4.1) | agree | (H13), 5.4 |
| 4.4 | graph statement with fixed K | agree | 5.1 (iii), 5.5.5 |
| 4.5 | boundedness of Π, Σ, P at the lower levels | agree | (H3), (H4), (H6), (H14) |
| 4.6 | δ_* = ε | agree, used | 5.3, 5.4 |
| 4.7 | Brouwer's theorem is sufficient | agree; the degree proof is kept, since it also gives Theorem 4 | 5.4.1 |
| 4.8, 4.9 | constants | agree | (5.11) |
| 3 | list of hypotheses | aligned | 5.2 |

### 10.4 REVIEW_NEXT_INTERIOR.md, item 1 (N)

| N | point | verdict | where |
|---|---|---|---|
| 1.2 | a fixed rate misses solutions that converge slowly | agree | 5.1.3 |
| 1.3 | version with the modes \|z\| > 1 | agree, stated and proved without parameters for gauge and symmetries | Theorem 3′ |
| 1.4 | dependence on the family of coordinates | agree. Theorem 3′ is a statement in the fixed gauge and fixed coordinates; the general case is not proved here | 5.1.4, 7.2.4 |

### 10.5 REVIEW_INTERIOR_V2_ASTRA.md (R3)

| R3 | point | verdict | where |
|---|---|---|---|
| **7.8, 7.9** | **the count does not exclude finitely many continuous parameters** | **agree, a wrong inference in V2. Removed. New Proposition 5.3 with a full proof. It works for k ≥ 6; no higher regularity K_* is needed, because the graph is Lipschitz in X^{k−1} and (H16) controls order k−2 ≥ 4** | 5.6.0, Proposition 5.3 |
| 7.3 | short two-sided time interval; size of the data; ε > 0 | agree | (5.14), Prop. 5.2 |
| **7.4** | **compactness of the frames; type D is not stable** | **agree, repaired with the eigenline of C(·,v,·,v)** | Prop. 5.2 step 1 |
| 7.5, 7.6 | frame bundle depends on the target; dependence on the source metric | agree. The target is fixed in the count. The source metric does not enter, because the comparison uses exponential maps of the target only, see (5.16) | Prop. 5.2 step 2 |
| 7.7 | the relation is not transitive | agree, graph argument | Prop. 5.2 step 3 |
| **9.9** | **normalization of χ, χ̲ contradicts the weights** | **agree, V2 was wrong as printed. Normalized null pair in the definitions** | (6.1a), 6.1.2, 6.3 step 4 |
| 9.10 | norm of r^{−2}γ−γ_{S²} | agree | 6.1.2 |
| 9.3 | b is a covector on S² | agree, charts | 6.2 step 2 |
| 9.7 | factor −Λτ in log ω | agree, written | (6.4) |
| 9.8 | nondegeneracy of the characteristics; C² for k = 5 | agree, written | 6.3 step 2a |
| 1.5, 11.1 | scalar symmetric coefficients; compact kernels in Gérard's theorem | agree | 3.4, 1.4 (C) |
| 1.6 | order of the limits δ, j | already so; now stated | 3.4 step 2 |
| 1.9 | explicit energy density; energy identity at this regularity | agree, written | 3.5 step 3 |
| 1.12 | compact cutoff in the initial integral | agree | 3.5 step 4 |
| 3.4 | first derivatives of the coefficient maps | agree, written | 1.5 item 5 |
| 3.5 | fixed torus and ℝ³ | agree; repair A, one torus throughout | 1.5 item 1, 2.3, 3.4, 3.5 |
| 3.6 | linear system for k = 1, 2 | agree, written | 1.5 item 6 |
| 5.1 | sign convention of the elliptic system | agree | 4.2.1 |
| 5.3 | source estimate in (H10) needs the full data norm | agree, an error in V2; repaired | 5.2.3 |
| 5.4 | the stronger inequality for ρ only for (ii), (iii), 3′ | agree | 5.2 |
| 5.5 | structural assumptions | agree | 5.2 |
| 6.1, 6.4, 6.6 | definition of the set; graph step; subset of the f | agree, written | 5.1.4, 5.5.3 |
| 8.2 | certificate should test hash and layout | agree, done | `interior_proof_v3/certificate.py` |
| 8.10 | change of the initial phase | agree; the certificate is used at τ = 0, and a short-time argument is given for the other proof | 5.6, 5.6.4 |
| 10.3 | no finite dimension in Lemma 7.2; gauge part | agree | Lemma 7.2 |
| 10.5 | splitting of the quotient | agree, written | 7.3 |
| 10.6 | collar for the flow; joint continuity | agree, written | 7.2 step 2 |
| 11.2, 11.3 | Nussbaum: keep the direct proof; Coifman–Meyer original | agree; R3's reading is reported as such | 1.4 |

### 10.6 LEAN_SPECTRAL.md (LS) and LEAN_ASSEMBLE.md (LA)

| no. | point | verdict | where |
|---|---|---|---|
| LS 3.4.1 | (D): only the two-level estimate is needed | agree; the text keeps the basis argument, X^k is separable | 1.4.2, 3.6.1 |
| LS 3.4.2 | complexify | agree | 1.4.1 |
| LS 3.4.3 | last statement of Theorem 2 needs k ≥ 2 | agree | Theorem 2, 3.6.2 |
| LS 3.4.4, 3.4.5 | connected exterior set; density only for equality of the ranges | agree | 3.6 |
| LS 3.4.6 | a multiplier of modulus ρ is harmless for (i) | agree | 5.1.5 |
| LS 4.3.2, 4.3.6 | energy inequality with coefficients G(U), U a solution | agree | (2.6) |
| LS 4.3.3 | (5.8) uses the Lipschitz bound for all times | agree | 5.5.1 |
| LS 4.3.4 | level k−1 of (2.5) follows from level k | agree; this is how it is proved | 2.3 |
| LS 4.3.5 | ∂_τ²U in the source | agree | 1.5 item 2, 5.2.3 |
| LS 4.3.8 | constant of the extension operator | included in C(T) and C₀ | 3.5.1 |
| LS 5 | slice for the symmetry | not used in this text | 5.1.6 |
| LA 4.2 | J₁Π₁ = Π₂J₁ | proved: one R for all levels | 4.2.2, (H22) |
| LA 4.4 | probability zero is outer measure zero | agree | 5.1.6 (a) |
| LA 4.5 | transversality is a fact about the linearization | agree | 5.1.6 (b) |
| LA 4.7 | D counts the symmetry modes | agree | 0.1, 5.1.1 |
