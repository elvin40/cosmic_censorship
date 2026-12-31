# Nonlinear stability of echoing solution 1 on a set of finite codimension: written proof (2026-12-30)

One author, one session. No second reader has checked this text. INTERIOR.md and its two reviews (REVIEW_INTERIOR.md, REVIEW_INTERIOR_ASTRA.md) were not changed. Scripts: `interior_proof/weyl.py` (ball arithmetic), `interior_proof/weyl_check.py` (floating point). Each needs a few seconds.

**Labels.** PROVED: the argument is written here in full. It may use the existence theorem of Reiterer–Trubowitz (RT) and the standard theorems of Section 1.4. PROOF OUTLINED: steps are missing. CONDITIONAL: an implication from a stated hypothesis. NUMERICAL: no error bounds. PROVED does not mean refereed.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | **Theorem 1.** The only null geodesics that stay near the past cone of O for all time are its generators | PROVED, computer-assisted |
| 0.2 | **Theorem 2.** Bound on the essential spectral radius of the half-period map, for all angular numbers together | PROVED |
| 0.3 | **Theorem 3.** Nonlinear stability without symmetry on a set of finite codimension. For k ≥ 5: existence. For k ≥ 6: the set is a Lipschitz graph | PROVED |
| 0.4 | The set contains solutions that are not spherically symmetric | PROVED, computer-assisted |
| 0.5 | **Theorem 5.** The perturbed past cone satisfies hypothesis 7.1 of CONE_GENERAL.md (form with decay), with k−4 derivatives and the same κ | PROVED, with the scale-invariant reading of the torsion (6.1.2) |
| 0.6 | **Theorem 4, corrected.** One tuned parameter, convergence to (λ²g₁, φ₁+c) | CONDITIONAL on (M′) of Section 7 |
| 0.7 | (M′) | NUMERICAL, not proved |

- 0.8 I found no line of Theorem 3 that fails. The three missing steps named by the first referee are written in Sections 3, 4, and 5.
- 0.9 The original proof had four errors that this text repairs: the equation for φ off the gauge surface (2.1.3), the exit argument (5.4), the count of derivatives on the cone (6.4), and the definition of gauge modes (7.1).
- 0.10 The codimension D is finite but not computed. It counts gauge directions, the two symmetry directions, and physical directions. The physical codimension is smaller.
- 0.11 **Plain meaning.** There are singular interiors that are not exactly round and that have the same light-cone behavior as solution 1. They form a set cut out by finitely many conditions. This text does not prove that one condition is enough, and it proves no form of cosmic censorship.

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
is an autonomous map near 0 in X^k, and the solution at time 2πn is Φⁿ of the data (up to the sign). S = DΦ(0) is the linearized map. K is the length of a half period in units of t.

### 1.4 Standard theorems that are used
- **(A) Local well-posedness.** Andersson–Moncrief, gr-qc/0110111, Section 2, "Let s > n/2+1. Assume that [the Cauchy problem] is quasi-linear hyperbolic, regular of order 1 ≤ m ≤ ⌊s⌋−1, in V ⊂ H^s. Then … the Cauchy problem is strongly locally well-posed", with 𝓗^s = H^s×H^{s−1}, and a continuation criterion in C¹. (Quoted; read at the source. Originally Hughes–Kato–Marsden, ARMA 63 (1977) 273.) With the energy inequality this gives existence on a fixed time interval for small data, continuity of the solution in the data in X^k, and finite speed of propagation.
- **(B) Commutators.** Coifman–Meyer, as quoted in Burq–Dehman–Le Rousseau 2306.01023, Section 3: for Q a classical pseudodifferential operator of order 1 and m ∈ W^{1,∞}(ℝⁿ), "the commutator [Q,m] maps L²(ℝⁿ) into itself continuously" with norm ≤ C‖m‖_{W^{1,∞}}.
- **(C) Defect measures.** Gérard, Comm. PDE 16 (1991) 1761: for a bounded sequence u_j ⇀ 0 in L²_loc(Ω;ℂ^N), a subsequence has a positive Hermitian matrix-valued Radon measure on S*Ω with ⟨Au_j,u_j⟩ → ∫tr(σ₀(A)dm) for all compactly supported classical A of order 0. (From memory; the scalar form is restated in 2306.01023.)
- **(D) Essential spectral radius.** Nussbaum, Duke Math. J. 37 (1970) 473: r_ess(S) = lim‖Sⁿ‖_ess^{1/n}, and outside radius r_ess the spectrum consists of isolated eigenvalues of finite algebraic multiplicity. (From memory.) In a Hilbert space with compact embedding X^k ⊂ X^{k−1}, a bound ‖Sⁿu‖_k ≤ a_n‖u‖_k+C_n‖u‖_{k−1} gives ‖Sⁿ‖_ess ≤ a_n. *Proof:* take P_m = projections on the first m vectors of an orthonormal basis. Then u−P_mu → 0 weakly, uniformly on the unit ball, so ‖(1−P_m)‖_{X^k→X^{k−1}} → 0, and ‖Sⁿ(1−P_m)‖ ≤ a_n+o(1). ∎
- **(E)** Stein's extension operator, bounded on all H^k. Elliptic regularity for the Dirichlet problem, and the Fredholm alternative. Sobolev multiplication in dimension 3 (H^s is an algebra for s ≥ 2, and H² ⊂ L^∞). Brouwer degree.

---

## 2. Reduced equations

### 2.1 Definition
Let ∇¹ be the connection of g₁, and V^c = g^{ab}(Γ^c_{ab}(g)−Γ^c_{ab}(g₁)). The identity (Andersson–Moncrief, eq. for R_ij with a background connection)
 Ric_{ab} = −½g^{cd}∇¹_c∇¹_dg_{ab} + ∇_{(a}V_{b)} + Σ_{ab}(g,∇¹g)
has Σ quadratic in ∇¹g plus curvature terms of g₁ without derivatives of g. The reduced system is
- (2.1) Ric_{ab}−∇_{(a}V_{b)} = 2∂_aφ∂_bφ,
- (2.2) g^{ab}∇¹_a∇¹_bφ = 0.

- 2.1.1 In the unknown U, after multiplication by a power of e^{Λτ}, it is a quasilinear system with principal part G^{cd}(τ,x,h)∂_c∂_d on each component. Here G(·,h) = (ĝ₁+h)^{-1}. The coefficients are smooth and 2π-periodic (with the sign rule of 1.3), because every term is covariant.
- 2.1.2 *Linearization at U = 0.* Write □₁ = □_{g₁} on tensors, H = e^{−2Λτ}h:
 - (2.3) □₁H_{ab} = −4(∂_aφ₁∂_bϕ+∂_bφ₁∂_aϕ) + (terms H·Riem₁, H·(∇φ₁)², no derivative),
 - (2.4) □₁ϕ = H^{ab}∇¹_a∇¹_bφ₁ (no derivative of H).
- 2.1.3 *Correction of INTERIOR.md 4.2.6.* If one keeps □_gφ = 0 instead of (2.2), the linearization contains −δV^c∂_cφ₁, which has first derivatives of H. Then the coupling is not triangular. (2.2) avoids this. Both agree when V = 0. This point is raised in REVIEW_INTERIOR_ASTRA.md 3.1, and it is correct.

### 2.2 Propagation of the gauge [PROVED]
**Lemma 2.1.** *Let U solve (2.1), (2.2) on [0,T]×B with U ∈ C(H^k), k ≥ 5. If V = 0 and the Einstein constraints hold on {0}×B, then V = 0, and (g,φ) solves the Einstein–scalar equations.*
*Proof.* (2.2) says □_gφ = −V^c∂_cφ. Let T_{ab} = 2∂_aφ∂_bφ−g_{ab}|∇φ|². Then ∇^aT_{ab} = 2□_gφ∂_bφ = −2V^c∂_cφ∂_bφ. The trace-reversed (2.1) is G_{ab}−T_{ab} = ∇_{(a}V_{b)}−½g_{ab}∇·V. Take the divergence and use ∇^aG_{ab} = 0:
 □_gV_b + R_b{}^aV_a = 4V^c∂_cφ∂_bφ.
This is a linear homogeneous wave system for V. At τ = 0, V = 0. Let n be the unit normal. Then ∇_bV_a = −n_b∇_nV_a there. Put X = n^a∇_nV_a; so ∇·V = −X. The constraints give 0 = n^a(G−T)_{ab} = ½∇_nV_b−½n_bX+½n_bX = ½∇_nV_b. So V has zero Cauchy data. The energy inequality in the outflow domain gives V = 0. ∎

### 2.3 Extension to ℝ³
Write ĝ₁ in terms of lapse N₁ > 0, shift, and spatial metric. Interpolate for |x| between ξ₃′ > ξ₂ and 41/40 to N₁ = 1, zero shift, and the Euclidean metric. The convex interpolation keeps lapse and spatial metric positive. So we get a smooth periodic Lorentz metric on ℝ×ℝ³, equal to ĝ₁ on |x| ≤ ξ₂, with space-like slices. The other coefficients are multiplied by a cutoff that is 1 on |x| ≤ ξ₂. Data on B are extended by (E). By 1.1.5 the solution in [0,T]×B does not depend on the extension. So with (A), for each T there is ε(T) > 0 such that for ‖U(0)‖_{X^k} ≤ ε(T), k ≥ 4, the solution exists on [0,T] and
- (2.5) sup_{τ≤T}Σ_{i≤k}‖∂_τ^iU‖_{H^{k−i}(ℝ³)} ≤ C(T)‖U(0)‖_{X^k(B)}, and the same with k−1 in place of k (k−1 ≥ 4), if ‖U(0)‖_{X^k} ≤ ε(T).

*Proof of the version with k−1:* the system is a linear system for U with coefficients bounded in the norms of level k, and the linear energy estimate at level k−1 uses only these. ∎

---

## 3. High frequencies

### 3.1 Theorem 1: null geodesics that stay [PROVED, computer-assisted]
**Theorem 1.** *Let a null geodesic of solution 1 be defined for all τ ∈ ℝ and stay in {ξ ≤ ξ₂}. Then it is a generator of C = {ξ = 1}.*
*Proof.* Let X = (u₋−u₊)/2 = ξe^{−μτ}, T = (u₋+u₊)/2 = −e^{−μτ}. The metric is conformal to −dT²+dX²+R²dσ², R = μX/(μ+ξ²Q). On 0 < ξ ≤ 1,
 (X/R)∂_XR = j = 1−ξ(ω₂−Pω₂−ω₃+Pω₃)/(2μ) ≥ 0.088 (ball arithmetic, `review_interior/check.py`; an independent floating-point run with a rounding estimate gives 0.102).
Both u_± do not decrease along future causal curves.
1. *A point with ξ > 1.* The quantity log(u₋/|u₊|) = log((ξ−1)/(ξ+1)) does not decrease, and dτ = (du₋+du₊)/(2μ|T|) ≤ ((1+ξ₂)/2μ)·d log(u₋/|u₊|). It is bounded above on ξ ≤ ξ₂. So the curve leaves in finite time. So the geodesic stays in ξ ≤ 1 for all time.
2. *Angular momentum L = 0.* If u₋ = const < 0 (ingoing), the curve reaches the center and becomes outgoing. If u₊ = const, then u₋ reaches 0 before T = 0 and the curve leaves ξ ≤ 1. The only remaining case is u₋ = 0, a generator.
3. *L ≠ 0.* With an affine parameter, X″ = L²∂_XR/R³ > 0 and T′² = X′²+L²/R². Since X ≤ |T|, X → 0 as T → 0. If X′ ≥ 0 at one time, X does not decrease afterwards, a contradiction. So X′ < 0 always, and |X′| ≤ q := |X′| at a fixed time T₀, for T ≥ T₀. Since R ≤ C₀X, T′ ≥ L/(C₀X). So dX/dT ≥ −(qC₀/L)X and X(T) ≥ X(T₀)exp(−qC₀|T₀|/L) > 0 up to T = 0. Contradiction. ∎

### 3.2 The amplification factor
Let p(z,ζ) = G₁^{cd}(z)ζ_cζ_d, G₁ = ĝ₁^{-1}, z = (τ,x). The linearized system is ∂_cG₁^{cd}∂_dU+L^c∂_cU+(order 0) = 0 with real N×N matrices L^c(z), 2π-periodic. Put ℓ = L^cζ_c. Char = {p = 0, ζ ≠ 0} has two sheets, on which ∂_{ζ_τ}p = 2G₁^{τc}ζ_c has a fixed sign and satisfies c|ζ| ≤ |∂_{ζ_τ}p| ≤ C|ζ|, since dτ is time-like. H_p = ∂_ζp·∂_z−∂_zp·∂_ζ. On each sheet use τ as parameter. For a null bicharacteristic (z(τ),ζ(τ)) let Y(τ,τ₀) be the N×N matrix with
 (3.1) dY/dτ = −(ℓ/∂_{ζ_τ}p)Y, Y(τ₀,τ₀) = 1.
Define the amplification of order-k energy
 (3.2) A_k(τ,τ₀) = (|ζ(τ)|/|ζ(τ₀)|)^{k−1/2}|Y(τ,τ₀)|, and **Ā_k(T) = sup A_k(τ′,τ₀)** over τ₀ ∈ [0,1], τ′ ∈ [T−1,T], and all bicharacteristics that stay in {ξ ≤ ξ₂} on [τ₀,τ′].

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
5. *Coupling.* By (2.3), (2.4), the matrix ℓ is block triangular: ϕ enters the equation of h with first derivatives, h enters the equation of ϕ without derivatives. The coefficient is bounded and periodic. So the off-diagonal block of Y is at most C∫_{τ₀}^τe^{(1+2κ)Λ(τ−s)}e^{Λ(s−τ₀)}ds ≤ C′e^{(1+2κ)Λ(τ−τ₀)}, since κ > 0. So on the generators A_k(τ,τ₀) ≤ C₁e^{Λ(1+2κ−(k−1/2)(1−κ))(τ−τ₀)} = C₁e^{Λs_k(τ−τ₀)}.
6. *Near the generators.* Let 𝒮 be the compact space of null codirections over {ξ ≤ ξ₂}, τ mod 2π. The bicharacteristic flow and the matrices are continuous on 𝒮. Let 𝒮₀ ⊂ 𝒮 be the set of conormal directions of C. Given δ, choose T₁ ≥ 1 with C₁ ≤ e^{δΛT₁/4}. By continuity there is a neighborhood 𝒰 of 𝒮₀ such that A_k over a time step T₁, started in 𝒰 (as long as the orbit stays in ξ ≤ ξ₂), is ≤ e^{(s_k+δ/2)ΛT₁}.
7. *There is T₂ such that each orbit segment that stays in {ξ ≤ ξ₂} on [s−T₂,s+T₂] is in 𝒰 at time s.* If not, there are segments with T₂ → ∞ and positions at time s outside 𝒰. A subsequence converges to a full orbit in {ξ ≤ ξ₂} with position outside 𝒰. By Theorem 1 its projection is a generator of C. Its codirection is the metric dual of the tangent, so it is conormal to C. So it is in 𝒮₀, a contradiction.
8. An orbit segment that stays on [τ₀,τ′] is in 𝒰 except for a time ≤ 2T₂. A_k is submultiplicative. So A_k(τ′,τ₀) ≤ C(T₁,T₂)e^{(s_k+δ)Λ(τ′−τ₀)}. ∎

- 3.3.1 No ergodic theorem is needed. Orbits that stay long but are not generators are included; this answers the remark in REVIEW_INTERIOR_ASTRA.md 2.3.
- 3.3.2 Values, κ = 0.386144725: s₄ = −0.3762, s₅ = −0.9901, s₆ = −1.6039 (system). s_k < 0 ⇔ k > 3/2+3κ/(1−κ) = 3.387 (system), k > 2.129 (scalar). These are sufficient conditions. I do not claim that they are necessary.

### 3.4 Lemma 3.2 (transport of the top-order energy) [PROVED]
*Let I = (0,T′). Let P_jw_j = F_j on I×ℝ³ for ℂ^N-valued w_j, with P_j = G_j^{cd}∂_c∂_d+L_j^c∂_c. Assume: G_j → G₁ in C¹, L_j → L in C⁰, uniformly on compact sets; w_j is bounded in H^k(I×ℝ³), and w_j → 0 in H^{k−1}; and for each |α| = k−1*
 (3.4) *P_j∂^αw_j+Σ_lα_l(∂_lG₁^{cd})∂_c∂_d∂^{α−e_l}w_j = F_j^α → 0 in L²_loc(I×ℝ³).*
*(∂ = all derivatives in (τ,x).) After passing to a subsequence there is a positive Hermitian matrix measure m on S*(I×ℝ³), extended to homogeneous symbols, with ⟨Bw_j,w_j⟩ → ∫tr(b dm) for all compactly supported B of order 2k with principal symbol b. It is supported in Char. For all compactly supported matrix symbols a, homogeneous of degree 2k−1,*
 (3.5) ∫tr((H_pa−ℓ*a−aℓ)dm) = 0. *Here ℓ belongs to the divergence form P = ∂_cG₁^{cd}∂_d+L′^c∂_c.*

*Proof.*
1. *Existence of m:* apply (C) to ⟨D⟩^k(χw_j), D = −i∂. It tends to 0 weakly in L².
2. *Case k = 1.* So v_j is bounded in H¹, v_j → 0 in L², P_jv_j = F_j → 0 in L². Write P_j = ∂_cG_j^{cd}∂_d+L′_j^c∂_c. Let γ_j = G_j−G₁ → 0 in C¹.
 - *Support.* For B₀ of order 0, compactly supported: ⟨B₀P_jv_j,v_j⟩ → 0, since F_j is bounded and v_j → 0 in L². The part of γ_j is |⟨B₀∂_cγ_j∂_dv_j,v_j⟩| ≤ C‖γ_j‖_{C⁰}‖v_j‖²_{H¹} → 0. L′ gives 0 in the limit. So ∫tr(b₀p dm) = 0 for all b₀, and supp m ⊂ {p = 0}.
 - *Transport.* Let A have order 1, compact support, symbol a. P⁰_j = ∂_cG_j^{cd}∂_d is symmetric. So
 ⟨[P⁰_j,A]v_j,v_j⟩ = ⟨Av_j,P⁰_jv_j⟩−⟨AP⁰_jv_j,v_j⟩, with P⁰_jv_j = F_j−L′_j∂v_j.
 The terms with F_j tend to 0, because Av_j is bounded in L² and v_j → 0 weakly in H¹ with F_j → 0 in L² (⟨AF_j,v_j⟩ = ⟨F_j,A*v_j⟩).
 *Left side.* [∂_cγ_j^{cd}∂_d,A] = ∂_c[γ_j^{cd},A]∂_d+[∂_c,A]γ_j^{cd}∂_d+∂_cγ_j^{cd}[∂_d,A]. By (B), and since [∂_c,A] has order 1, each term gives at most C‖γ_j‖_{W^{1,∞}}‖v_j‖²_{H¹} → 0. **This is the commutator step.** What is left is [∂_cG₁^{cd}∂_d,A]. Its symbol is i H_pa, because the symbol of ∂_cG₁^{cd}∂_d is −p.
 *Right side.* L′^c∂_c has symbol iℓ. The limit is ∫tr((iℓ*a+iaℓ)dm). So i∫tr(H_pa dm) = i∫tr((ℓ*a+aℓ)dm), which is (3.5) for k = 1. ∎(k = 1)
3. *General k.* Apply step 2 to the vector v_j = (∂^αw_j)_{|α|=k−1}. By (3.4) it solves a system with principal part G_j on each component. The sum in (3.4) is a first-order term in v_j: ∂_c∂_d∂^{α−e_l}w = ∂_c v^{α−e_l+e_d}. Its measure is M^{αβ} = ζ^αζ^βm. Test with a^{αβ} = c_αδ^{αβ}a′, c_α = (k−1)!/α!, a′ = a|ζ|^{−2(k−1)}. Then Σ_αc_αζ^{2α} = |ζ|^{2(k−1)}. The first-order term from (3.4) contributes −a′·Σ_{α,l}2c_αα_lζ^αζ^{α−e_l}∂_lp = −a′∂_lp·∂_{ζ_l}|ζ|^{2(k−1)} = a′H_p(|ζ|^{2(k−1)}). Together with |ζ|^{2(k−1)}H_pa′ this is H_pa. ∎

### 3.5 Proposition 3.3 (estimate at top order) [PROVED]
*Let k ≥ 5. There is a constant C₀ with this property. For each n ≥ 1 there are ε_n > 0 and C_n such that, if ‖u‖_{X^k} ≤ ε_n,*
 (3.6) **‖Φⁿ(u)‖_{X^k} ≤ C₀Ā_k(2πn+1)‖u‖_{X^k}+C_n‖u‖_{X^{k−1}}**, up to the replacement of Ā_k(T) by Ā_k(T)+e^{−T²}.
*For the linear map Sⁿ the same holds for all u and all k ≥ 1. C₀ does not depend on n.*

*Proof.* Let T = 2πn. Suppose that it fails for one n and a constant C₀ to be fixed in step 5. Then there are u_j → 0 in X^k with ‖Φⁿ(u_j)‖_k > C₀Ā‖u_j‖_k+j‖u_j‖_{k−1}, Ā = Ā_k(T+1)+e^{−T²}. Let U_j be the solution on [0,T+1]×ℝ³, δ_j = ‖u_j‖_k, w_j = U_j/δ_j.
1. *Bounds.* By (2.5), w_j is bounded at order k, uniformly in τ ≤ T+1. Since ‖Φⁿ(u_j)‖_k ≤ C(T)δ_j, ‖u_j‖_{k−1}/δ_j ≤ C(T)/j → 0. By (2.5) at level k−1, w_j → 0 at order k−1, uniformly in τ.
2. *Equation (3.4) holds.* Write the reduced system as G^{cd}(z,U)∂_c∂_dU+F(z,U,∂U) = 0 with F(z,0,0) = 0. Put G_j = G(·,U_j), L_j = F_{∂U}(·,U_j,∂U_j). Since k ≥ 5 and H^{k−1} ⊂ C¹ in space, U_j → 0 in C²; so G_j → G₁ in C¹ and L_j → L in C⁰. Apply ∂^α, |α| = k−1, and divide by δ_j. The terms with k derivatives on w_j are P_j∂^αw_j, the sum in (3.4), and Σα_l∂_l(G_j−G₁)∂²∂^{α−e_l}w_j, which is o(1) in L². Every other term is a bounded function times one of the following.
 - ∂^βw_j with |β| ≤ k−1. It tends to 0 in L².
 - A product of at least one factor ∂^βU_j and one factor ∂^γw_j with |β|,|γ| ≤ k−1 and |β|+|γ| ≤ k+1, |β| ≥ 1 (and possibly more factors ∂^{β′}U_j of lower order). If |β| ≤ k−2, then ∂^βU_j → 0 in L^∞, and ∂^γw_j is bounded in L². If |β| = k−1, then |γ| ≤ 2 ≤ k−3, so ∂^γw_j is bounded in L^∞, and ∂^βU_j → 0 in L². With more factors, at most one has order > k−2, and the others tend to 0 in L^∞.
 So F_j^α → 0 in L², uniformly in τ.
3. *Energy at fixed times.* Let χ(x) be a smooth function, χ = 1 on B, supported in {ξ < ξ₂}. Let e_j(τ) = ∫χΣ_αc_α|∂∂^αw_j|²_{G_j}dx, where |·|²_{G_j} is the positive energy density of the metric G_j with respect to the slices. By (3.4) and the energy identity, |de_j/dτ| ≤ C(T), with C(T) independent of j. The flux terms contain only ∇χ and are bounded. So for each η ∈ (0,1): |e_j(T)−(1/η)∫_{T−η}^Te_jdτ| ≤ C(T)η. **This is the passage from a measure in space-time to the energy at the final time.**
4. *Transport.* Pass to a subsequence with measure m. Let θ₁ ≥ 0 be a smooth function supported in (T−η−η²,T+η²), with θ₁ = 1/η on [T−η,T] and ∫θ₁ ≤ 2. Let θ₀ be supported in (0,1), θ₀ ≥ 0, ∫θ₀ = 1, and η₀(τ) = ∫₀^τθ₀. On each sheet of Char let σ = sign ∂_{ζ_τ}p, and define for τ₀ < T−1
 a(z₀,ζ₀) = σ∫θ₁(τ)χ(x(τ))|ζ(τ)|^{2k}|∂_{ζ_τ}p|^{−1}(τ)Y(τ,τ₀)*Y(τ,τ₀)dτ (integral over τ ≥ τ₀; the same formula for all τ₀).
 It is smooth, homogeneous of degree 2k−1, with compact support in x for bounded τ. By (3.1), (H_pa−ℓ*a−aℓ) = −θ₁χ|ζ|^{2k}·1. Extend a smoothly from the closed cone Char. Use η₀a in (3.5); it is compactly supported in time, since a = 0 for τ > T+η². The result is
 (3.7) ∫θ₁χ|ζ|^{2k}tr dm = ∫θ₀(τ)∂_{ζ_τ}p·tr(a dm).
 A bicharacteristic that has χ(x(τ)) ≠ 0 at a time τ ≤ T+1 was in {ξ ≤ ξ₂} at all earlier times, by 1.1.5, and there the metric is ĝ₁. So for τ₀ ∈ (0,1): |∂_{ζ_τ}p||a| ≤ C sup|ζ(τ)|^{2k−1}|Y|² ≤ CĀ²|ζ₀|^{2k}, with C independent of n. (Here C contains the bounds of 3.2 only.) Since tr(a dm) ≤ |a|tr dm,
 ∫θ₁χ|ζ|^{2k}tr dm ≤ CĀ²∫θ₀|ζ|^{2k}tr dm = CĀ²lim∫θ₀(τ)Σc_α‖∂∂^αw_j(τ)‖²dτ (over a compact set) ≤ C′Ā²,
 because on [0,1] the bound (2.5) holds with C(1), which does not depend on n, and ‖w_j(0)‖_k = 1.
5. By steps 3 and 4, limsup e_j(T) ≤ C″Ā²+C(T)η. Let η → 0. The norm ‖w_j(T)‖²_{X^k(B)} is at most C‴(e_j(T)+‖w_j(T)‖²_{k−1}), with C‴ independent of n by periodicity. So limsup‖Φⁿ(u_j)‖_k/δ_j ≤ C₀Ā/2 if C₀ is chosen as twice the resulting constant. This contradicts the choice of u_j, for which this ratio is > C₀Ā > 0.
6. *Linear case.* G_j = G₁, L_j = L. Step 2 is trivial, and smallness is not needed. ∎

- 3.5.1 C₀ depends on ĝ₁, k, the extension operator, and C(1). It does not depend on n. This is the point that the second review asked for (its 1.5).
- 3.5.2 Where the cone C enters: only through Ā_k, that is, through bicharacteristics. The energy inequality is not degenerate at C.

### 3.6 Theorem 2 [PROVED]
**Theorem 2.** *Let k ≥ 1. The essential spectral radius of S on X^k is at most e^{Ks_k}. For each ρ > e^{Ks_k} there are only finitely many multipliers with |z| ≥ ρ, each of finite algebraic multiplicity. So only finitely many angular numbers l have such a multiplier. If ρ > e^{Ks_{k−1}}, the generalized eigenvectors with |z| ≥ ρ are the same on X^{k−1} and X^k, and they are smooth up to ∂B.*
*Proof.* (3.6) for Sⁿ, Proposition 3.1 (with 2πΛ = K), and (D) give ‖Sⁿ‖_ess ≤ Ce^{(s_k+δ)Kn} for every δ. (The term e^{−T²} is smaller than each exponential.) This proves the first two statements. The spectral space for |z| ≥ ρ is finite-dimensional and invariant under rotations, so it contains finitely many l. Let P_k be the spectral projection on X^k, defined by a circle without spectrum. For large |z| the resolvents on X^{k−1} and X^k agree on X^k. By analytic continuation they agree on the connected set of common regular points, so P_{k−1} = P_k on X^k. X^k is dense in X^{k−1} and the range is finite-dimensional, so ran P_{k−1} = P_{k−1}X^k = ran P_k ⊂ X^k. Repeat for k+1, k+2, …; s_k decreases, so the ranges are in all X^k. ∎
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

### 4.3 Lemma 4.2: chart [PROVED]
*Let k ≥ 5, Π = 1−R D𝒞(0), the projection on Z along ran R. There is a smooth map Ψ from a neighborhood of 0 in Z^k to X^k with 𝒞(Ψ(z)) = 0, ΠΨ(z) = z, ‖Ψ(z)−z‖_{X^k} ≤ C‖z‖²_{X^k}. Each small u ∈ X^k with 𝒞(u) = 0 is Ψ(Πu). The same map has these properties at each level j, 4 ≤ j ≤ k. So, for these j,*
- (4.1) ‖u−Πu‖_{X^j} ≤ C‖u‖²_{X^j}, and for two such data ‖(1−Π)(u−u′)‖_{X^j} ≤ C(‖u‖+‖u′‖)_{X^j}‖u−u′‖_{X^j}.

*Proof.* Solve 𝒞(z+Rq) = 0 for q ∈ Y^k by the implicit function theorem; the q-derivative at 0 is D𝒞(0)R = 1. DΨ(0) = 1 on Z. ΠR = 0 gives ΠΨ(z) = z. If 𝒞(u) = 0, then u = Πu+R D𝒞(0)u, and uniqueness in the theorem gives u = Ψ(Πu). (4.1) is the quadratic bound and the Lipschitz bound of Ψ−1. At level j ≥ 4 the same proof applies, with the same R. ∎

---

## 5. Theorem 3

### 5.1 Statement
**Theorem 3 [PROVED].** *Let k ≥ 5, e^{Ks_{k−1}} < ρ < 1, and let S have no multiplier of modulus ρ. Let E be the space of generalized eigenvectors of S in Z with |z| > ρ, D = dim E < ∞, and P the spectral projection of S for |z| > ρ. There are ε₀ > 0 and C with the following properties.*
- *(i) For each f ∈ Z^k with Pf = 0 and ε = ‖f‖_{X^k} ≤ ε₀ there is b ∈ E, |b| ≤ Cε², such that the solution with data Ψ(f+b) exists for all τ ≥ 0, solves the Einstein–scalar equations in the gauge V = 0, and satisfies*
 (5.1) ‖(U,∂_τU)(τ)‖_{X^k} ≤ Cερ^{τ/2π}.
- *(ii) If k ≥ 6 and ρ > e^{Ks_{k−2}}, then b = b(f) is unique in the following sense: for each C′ there is ε₀′ such that for ‖f‖_{X^k} ≤ ε ≤ ε₀′, only one b ∈ E with |b| ≤ C′ε gives a solution with ‖Φⁿ(Ψ(f+b))‖_{X^k} ≤ C′ερⁿ for all n. The map f ↦ b(f) is Lipschitz in the norm of X^{k−1}. So the set of small data that satisfy the constraints and (5.1) is a Lipschitz graph of codimension D in the manifold {𝒞 = 0}, in this norm.*

For k = 5 the condition on ρ is ρ > e^{−0.3762K} = 0.523. For (ii) with k = 6 it is the same.

### 5.2 Estimates for one long step [PROVED]
By Theorem 2, on X^{k−1} the spectrum of S outside the disk of radius ρ is finite, so there is ρ₋ < ρ < ρ₊ without spectrum in ρ₋ ≤ |z| ≤ ρ₊. Choose δ with e^{K(s_{k−1}+δ)} < ρ. Choose n₀ so large that, with **r = ρ^{n₀}**, Σ = S^{n₀}, F = Φ^{n₀}:
- (5.2) ‖Σ(1−P)‖_{X^{k−1}} ≤ r/4, and |Σp| ≥ 4r|p| for p ∈ E (norm of X^{k−1});
- (5.3) ‖F(u)‖_{X^k} ≤ (r/4)‖u‖_{X^k}+C₁‖u‖_{X^{k−1}} if ‖u‖_{X^k} ≤ ε₁ (Propositions 3.1 and 3.3, with s_k < s_{k−1}).

All constants C below may depend on n₀. n₀ is now fixed.
- (5.4) F(u) = Σu+N(u), ‖N(u)‖_{X^{k−1}} ≤ C‖u‖_{X^{k−1}}‖u‖_{X^k}.
 *Proof.* The difference W of the solution and the linearized solution solves the linearized system with a source that is a sum of (bounded functions)×(U,∂U)·(U,∂U,∂²U), where ∂²U comes from G(·,U)−G₁. Its norm in H^{k−2} is ≤ C‖U‖_{k−1}‖U‖_k, since H^{k−2} is an algebra (k ≥ 4). The linear energy estimate at level k−1 needs the source in L¹(H^{k−2}). ∎
- (5.5) F is continuous in X^{k−1} on bounded subsets of X^k with norm ≤ ε₁. *Proof.* The difference of two solutions solves a linear system with coefficients bounded at level k and source (G(U)−G(U′))∂²U′, so ‖F(u)−F(u′)‖_{k−1} ≤ C‖u−u′‖_{k−1}. ∎
- *P preserves Z.* For large |z| the resolvent of S preserves the closed invariant space Z^{k−1}. The resolvent set in |z| > ρ₋ is connected (the plane outside a disk without finitely many points). So the resolvent preserves Z^{k−1} there, and so does P. Hence E = PZ^{k−1}. **The other modes with |z| > ρ, which violate the constraints or the gauge, are never projected on, because the iteration below uses only Πu_n ∈ Z.**

### 5.3 Bootstrap [PROVED]
Let f be as in (i), b ∈ E, |b| ≤ δ_* := ε^{3/2}, u₀ = Ψ(f+b), u_{n+1} = F(u_n), z_n = Πu_n, p_n = Pz_n ∈ E, q_n = (1−P)z_n ∈ Z. By Lemma 4.2, **p₀ = b** and q₀ = f. Π commutes with Σ on Z, and u_n−z_n = O(‖u_n‖²_{k−1}). So by (5.4)
- (5.6) z_{n+1} = Σz_n+g_n, ‖g_n‖_{X^{k−1}} ≤ C‖u_n‖_{X^{k−1}}‖u_n‖_{X^k}, g_n ∈ Z.

**Claim.** *There are A, A′ (independent of ε) and ε₀ such that, if |p_j| ≤ δ_*r^j for j ≤ n, then u_{n+1} is defined, and ‖u_j‖_{k−1} ≤ Aεr^j, ‖q_j‖_{k−1} ≤ C₃εr^j for j ≤ n, ‖u_j‖_k ≤ A′εr^j for j ≤ n+1.*
*Proof.* Let C₃ ≥ 1 with ‖q₀‖_{k−1} ≤ C₃ε, A = 2(C₃+1), and A′ = max(4C₁A/r, C₄) with ‖u₀‖_k ≤ C₄ε. Induction. If the bounds hold up to j, then ‖q_{j+1}‖ ≤ (r/4)C₃εr^j+CAA′ε²r^{2j} ≤ C₃εr^{j+1} for small ε, since r^{2j} ≤ r^j. Then ‖u_{j+1}‖_{k−1} ≤ |p_{j+1}|+‖q_{j+1}‖+C‖u_{j+1}‖²_{k−1}, and ‖u_{j+1}‖_{k−1} ≤ CA′ε is small, so ‖u_{j+1}‖_{k−1} ≤ Aεr^{j+1} for j+1 ≤ n. Next, ‖u_{j+1}‖_k ≤ (r/4)A′εr^j+C₁Aεr^j ≤ A′εr^{j+1}(1/4+1/4). For small ε, A′ε ≤ ε₁. ∎

### 5.4 Selection of b in discrete time [PROVED]
INTERIOR.md used a map to the exit point. This map is not continuous for an iteration in discrete time, because an orbit jumps over the boundary. The following degree argument replaces it.

Assume D ≥ 1. (If D = 0, the claim gives (5.1) for all n.) Let π_n(b) = p_n/(δ_*r^n). Let 𝒰_m be the set of b ∈ E with |π_n(b)| < 1 for all n = 0,…,m, and 𝒦_m the same with ≤ 1. π₀(b) = b/δ_*. By the claim, π₀,…,π_{m+1} are defined on 𝒦_m, and by (5.5) they are continuous there. By (5.6)
- (5.7) π_{n+1} = r^{-1}Σπ_n+g̃_n on 𝒦_n, |g̃_n| ≤ Cε²r^{2n}/(δ_*r^{n+1}) ≤ C′ε^{1/2} ≤ 1/2.

1. If b ∈ 𝒦_m, then |π_n(b)| < 1/2 for n < m. Otherwise |π_{n+1}| ≥ 4·½−½ > 1.
2. So on the closure of 𝒰_m we have |π_n| < 1/2 for n < m, and on ∂𝒰_m we have |π_m| = 1. Hence the Brouwer degree d_m = deg(π_m,𝒰_m,0) is defined. d₀ = 1.
3. On ∂𝒰_m: |r^{-1}Σπ_m| ≥ 4 > |g̃_m|. So r^{-1}Σπ_m+sg̃_m has no zero on ∂𝒰_m for s ∈ [0,1], and deg(π_{m+1},𝒰_m,0) = sign det(Σ|_E)·d_m.
4. 𝒰_{m+1} = 𝒰_m∩{|π_{m+1}| < 1} contains all zeros of π_{m+1} in 𝒰_m. By excision d_{m+1} = deg(π_{m+1},𝒰_m,0) = ±1.
5. So 𝒰_m is not empty for every m. The compact sets 𝒦_m decrease, so there is b ∈ ∩𝒦_m.

For this b, |p_n| ≤ δ_*r^n for all n, and the claim gives ‖u_n‖_k ≤ A′εr^n. For times between the steps use (2.5) with T = 2πn₀. This is (5.1). By 5.2 (P preserves Z), Lemma 2.1, and 𝒞(u₀) = 0, the solution solves the Einstein–scalar equations. Finally p_{n+1} = Σp_n+Pg_n and Σ^{−n}p_n → 0 give b = −Σ_nΣ^{−n−1}Pg_n, so |b| ≤ CΣ_n(4r)^{−n−1}ε²r^{2n} ≤ Cε². ∎(i)

- 5.4.1 No Tietze extension is needed: the domains 𝒰_m carry the argument. The repair proposed in REVIEW_INTERIOR_ASTRA.md 4.3 is also correct.

### 5.5 Uniqueness and Lipschitz dependence for k ≥ 6 [PROVED]
Now also P acts on X^{k−2} (k−2 ≥ 4, ρ > e^{Ks_{k−2}}). Enlarge n₀ so that (5.2) holds on X^{k−2} also. Let u, u′ be two solutions of the constraints with ‖u_n‖_k, ‖u′_n‖_k ≤ C′εr^n for all n, and d_n = u_n−u′_n.
1. *Difference estimates.* If ‖u‖_k,‖u′‖_k ≤ ε₂, then
 - (5.8) ‖F(u)−F(u′)−Σ(u−u′)‖_{k−2} ≤ C(‖u‖_k+‖u′‖_k)‖u−u′‖_{k−1},
 - (5.9) ‖F(u)−F(u′)‖_{k−1} ≤ (r/4)‖u−u′‖_{k−1}+C₁‖u−u′‖_{k−2}.

 *Proof of (5.8).* d = U−U′ satisfies the linearized system with source (G(U)−G₁)∂²d+(G(U)−G(U′))∂²U′+(terms (U,∂U,U′,∂U′)·(d,∂d)). Its H^{k−3} norm is bounded by the right side, since H^{k−3} is an algebra.
 *Proof of (5.9).* As for Proposition 3.3, by contradiction, with u_j,u′_j → 0 in X^k and w_j = d_j/‖d_j(0)‖_{k−1}, at order k−1 in place of k. The equation for d is G(U)∂²d+F_{∂U}∂d+F_Ud+(G(U)−G(U′))∂²U′+… = 0. Apply ∂^α, |α| = k−2, and divide. The metric is G(U_j) → G₁ in C¹. The only terms that are new have the form ∂^βU′_j·∂^γw_j with |β| ≤ k, |γ| ≤ k−2, |β|+|γ| ≤ k. If |γ| ≤ k−3, then ∂^γw_j is bounded in H² ⊂ L^∞ and ∂^βU′_j → 0 in L². If |γ| = k−2, then |β| ≤ 2 and ∂^βU′_j → 0 in L^∞. So (3.4) holds at order k−1, and steps 3 to 5 of 3.5 apply. s_{k−1} < s_{k−2} gives the factor r/4. ∎
2. *Splitting.* y_n = Πd_n, a_n = Py_n ∈ E, c_n = (1−P)y_n, D_n = ‖d_n‖_{k−1}, norms of a_n, c_n in X^{k−2}. By (4.1) at level k−2, ‖d_n−y_n‖_{k−2} ≤ CεD_n. (Lemma 4.2 at level k−2 ≥ 4.) So
 |a_{n+1}| ≥ 4r|a_n|−CεD_n, |c_{n+1}| ≤ (r/4)|c_n|+CεD_n, D_{n+1} ≤ (r/4+Cε)D_n+C₁(|a_n|+|c_n|).
3. *Cone condition.* Let M_n = |c_n|+ηD_n with ηC₁ ≤ r/8, and then ε small with Cε(1+η) ≤ ηr/8 and Cε/η ≤ r. Then
 M_{n+1} ≤ (r/2)M_n+(r/8)|a_n|, |a_{n+1}| ≥ 4r|a_n|−rM_n.
 If M_n ≤ |a_n|, then |a_{n+1}| ≥ 3r|a_n| ≥ M_{n+1}. So M₀ ≤ |a₀| implies |a_n| ≥ (3r)^n|a₀| for all n. But |a_n| ≤ CD_n ≤ 2CC′εr^n. So a₀ = 0. Hence always **|a₀| ≤ M₀** (if |a₀| > M₀ we get a₀ = 0, a contradiction).
4. *Conclusion.* Let u₀ = Ψ(f+b), u′₀ = Ψ(f′+b′), Pf = Pf′ = 0. Then a₀ = b−b′, c₀ = f−f′, D₀ ≤ C₅(‖f−f′‖_{k−1}+|b−b′|). With ηC₅ ≤ 1/2: |b−b′| ≤ ‖f−f′‖_{k−2}+ηD₀ gives |b−b′| ≤ C‖f−f′‖_{k−1}. For f = f′ this is uniqueness. ∎(ii)

- 5.5.1 For k = 5 only existence is proved. Then the word "manifold" is not justified. For k ≥ 6 the set is a Lipschitz graph. I do not claim that it is C¹.
- 5.5.2 *Statement on D.* D counts all generalized modes in Z with |z| > ρ: residual gauge modes, the two symmetry modes of 7.1, and physical modes. It depends on ρ. For ρ close to 1 slowly decaying modes are not counted. For ρ < 0.970 the polar l = 2 modes (numerically 10 real dimensions) are counted.

### 5.6 Solutions without spherical symmetry [PROVED, computer-assisted]
**Proposition 5.1.** *The family of Theorem 3 (i) contains solutions that are not isometric to a spherically symmetric space-time near the slice.*
*Proof.*
1. *Invariant.* 𝒲 = C_{abcd}*C^{abcd} (C = Weyl tensor). In a spherically symmetric metric the magnetic part of C with respect to radial observers is zero, so 𝒲 = 0. If E_{ij}, B_{ij} are the electric and magnetic parts on a slice, 𝒲 = const·E^{ij}B_{ij}, const ≠ 0. Since B = 0 for solution 1, δ𝒲 = const·E₁^{ij}δB_{ij}. E₁ is trace-free with eigenvalues (−2,1,1)·λ, the first one radial, so δ𝒲 = const·λδB_{ss} (B is trace-free).
2. *λ ≠ 0.* The sectional Weyl component is C_{ϑφϑφ} = Riem_{ϑφϑφ}−½(Ric_{ϑϑ}+Ric_{φφ})+R/6. In spherical symmetry with Ric = 2dφdφ, Ric_{ϑϑ} = 0 and R = 2|∇φ|². So
 (5.10) w := r²C_{ϑφϑφ} = 2m/r+⅓r²|∇φ|² = −2r²Ψ₂ (orthonormal components).
 In RT variables 1−2m/r = (μ−ξω₂⁺)(μ−ξω₂⁻)/(μ+ξ²Q)² and r²|∇φ|² = ξ²ω₄⁺ω₄⁻/(μ+ξ²Q)². `weyl.py` evaluates this in ball arithmetic, with the proved error of the RT data: **w ≥ 0.032 for 0.3 ≤ ξ ≤ 1 and all τ**, and w ≥ 0.249 on one cell of the slice τ = 0. A separate finite-difference test (`weyl_check.py`, NUMERICAL) agrees with (5.10) to 2·10⁻⁴. So λ ≠ 0 on the slice for 0.3 ≤ ξ ≤ 1.
3. *Data.* Write the metric of the slice as ds²+R(s)²dσ². Let S_A be an axial vector harmonic, l ≥ 2, S_{AB} = D_{(A}S_{B)}. Take γ′ = 0, φ′ = π′ = 0, 𝐤′_{ss} = 0, 𝐤′_{sA} = a(s)S_A, 𝐤′_{AB} = β(s)S_{AB}, with a ∈ C_c^∞ supported in the region of step 2. The trace of 𝐤′ and 𝐤₁·𝐤′ are zero, so the linearized Hamiltonian constraint holds. The momentum constraint has only its axial part, a′+2(R′/R)a−((l(l+1)−2)/(2R²))β = 0, which determines β. Complete it with ∂_τh_{nb} from step 1 of 4.2. This gives elements f_a ∈ Z. The curl of 𝐤′ gives δB_{ss} = c_l a(s)R^{−2}Y_{lm}, c_l ≠ 0. (γ′ = 0, so no other term appears.)
4. *Finitely many conditions.* The map f_a ↦ δB_{ss} is injective in a, so its image is infinite-dimensional. P has finite rank. So there is a ≠ 0 with Pf_a = 0. Normalize ‖f_a‖_k = 1, and use f = εf_a in Theorem 3. The data are εf_a+O(ε²) in X^k, since |b| ≤ Cε². 𝒲 on the slice depends continuously on two derivatives of the data (k ≥ 5). So 𝒲 = ε·const·λδB_{ss}+O(ε²), which is not zero for small ε. ∎

- 5.6.1 This shows that the *interior* is not spherical. I do not prove that the cone N of 6.1 is not round.
- 5.6.2 The value reported in REVIEW_INTERIOR.md 3.3 (0.51 to 1.15) is 3w at random points, floating point. It is consistent with (5.10). The present bound replaces it.

---

## 6. The past cone

### 6.1 Statement
**Theorem 5 [PROVED].** *Let k ≥ 5, and let a solution satisfy (5.1). Put c = −(log ρ)/K and t = −log r₁(τ), r₁ = area radius of solution 1 on C. Then:*
- *(i) The solution has a singular point O′, the end of the curve x = 0. The boundary N of the causal past of this curve is a null hypersurface {ξ = 1+a(τ,ϑ)}, where a has k−2 derivatives, each ≤ Cεe^{−ct}.*
- *(ii) For the sections S_t = N∩{τ = const}, u = −r₁, and a suitable normalization of the outgoing null coordinate, each rescaled quantity X in (2.1), (2.2) of CONE_GENERAL.md satisfies, with n₀ = k−4,*
 (6.1) Σ_{i+j≤n₀}|(r∇)^i(rL̲)^j(X−X₁)| ≤ Cεe^{−ct}, |log ω−log ω₁| ≤ Cεe^{−ct}.
- *(iii) log ω+κt is bounded, with the same κ = 0.386144725… for all generators. So N ∈ 𝒩(κ,Cε,k−4).*

- 6.1.1 t = Λτ+(bounded periodic function), so ρ^{τ/2π} = e^{−cΛτ} ~ e^{−ct}. r₁ decreases: on C, 1−2m/r = |∇r|² ≥ 0.567 (`weyl.py`), so the derivative of r along the generator has no zero, and r₁ → 0.
- 6.1.2 *Norm of the torsion.* All tensors on S_t are measured with the metric r^{−2}g. So the statement for the torsion is **r|η|_g, r|η̲|_g ≤ Cεe^{−ct}**. CONE_GENERAL.md 2.1 writes "η, η̲ at most ε" without the factor r in a list of scale-invariant quantities. If one reads it as |η|_g ≤ ε, it is false in general, as the second review shows. The factor r must be written there.

### 6.2 Proof of (i)
Put c′ = cΛ. By (5.1) and H² ⊂ L^∞, all derivatives of U of order ≤ k−2 are ≤ Cεe^{−c′τ}.
1. *Equations.* Describe a null covector near the conormal of C by a = ξ−1, b_A = ζ_A/ζ_ξ (angular components), and the angle ϑ. ζ_τ is determined by p = 0. For solution 1, p is conformal to −(ζ_τ+μξζ_ξ)²+μ²ζ_ξ²+(μ+ξ²Q)²|ζ̸|²/ξ², so ζ_τ = μ(1−ξ)ζ_ξ+O(|ζ̸|²/ζ_ξ), and
 (6.2) ȧ = μa+𝒬₁+𝓡₁, ḃ = μb+𝒬₂+𝓡₂, ϑ̇ = 𝒬₃+𝓡₃, (log ζ_ξ)˙ = −μ+𝒬₄+𝓡₄.
 𝒬₁,𝒬₂,𝒬₄ are smooth and O(|a|²+|b|²), 𝒬₃ = O(|b|). The 𝓡_i contain the perturbation of the metric and its first derivatives; they are C^{k−3} functions of (τ,a,b,ϑ) with all derivatives ≤ Cεe^{−c′τ}.
2. *Fixed point.* An orbit with (a,b) small for all τ ≥ τ₀ satisfies, with ν = (a,b),
 (6.3) ν(τ) = −∫_τ^∞e^{μ(τ−s)}(𝒬+𝓡)ds, ϑ(τ) = ϑ₀+∫_{τ₀}^τ(𝒬₃+𝓡₃)ds.
 In the norm sup e^{c′τ}|ν|+ε^{1/2}sup|ϑ−ϑ₀| the right side is a contraction on {|ν| ≤ C₁εe^{−c′τ}} for small ε. So for each (τ₀,ϑ₀) there is exactly one such orbit. Conversely let ν be small and bounded, 𝔐(τ) = sup_{s≥τ}|ν|. Then (6.3) gives 𝔐 ≤ C𝔐²+Cεe^{−c′τ}, so 𝔐 ≤ 2Cεe^{−c′τ}, and it is the same orbit.
3. *Regularity.* The right side of (6.3) is a C^{k−3} map in the weighted space and in ϑ₀. (The derivatives of order k−2 of U are Hölder continuous with exponent ½ and the same decay.) So ν and ϑ are C^{k−3} in ϑ₀, with derivatives ≤ Cεe^{−c′τ} for ν and for ϑ−ϑ₀−(its limit). ϑ₀ ↦ ϑ(τ) is a diffeomorphism C^{k−3}-close to the identity. So the orbits form a graph ν = (a,b)(τ,ϑ), C^{k−3}, with all derivatives ≤ Cεe^{−c′τ}; the τ-derivatives follow from (6.2).
4. *The graph is a conormal bundle.* Let α = ζ·dz be the canonical 1-form, and Γ the 3-dimensional set of the covectors of step 3, normalized by ζ_ξ = 1. On {p = 0}: α(H_p) = 2p = 0 and 𝓛_{H_p}α = 0, also for the parameter τ. So for v tangent to Γ at time τ₀, with φ the flow and α̂ = α/ζ_ξ,
 α̂(v) = (ζ_ξ(τ)/ζ_ξ(τ₀))·α̂(Dφ·v). By (6.2) the first factor is ≤ Ce^{−μ(τ−τ₀)}, and α̂(Dφ·v) is bounded by step 3. Let τ → ∞: α̂(v) = 0. So dξ+b_Adϑ^A+ζ_τdτ = 0 on Γ. This says that ∂_Aa = −b_A and ∂_τa = −ζ_τ/ζ_ξ. So N = {ξ = 1+a} is a null hypersurface with these generators. **The first derivatives of a are functions of (g,a,b) of class C^{k−3}. So a is C^{k−2}, with derivatives ≤ Cεe^{−c′τ}.**
5. *N is the past cone of O′.* Let 𝒱 = ξ−1−a and m(z) = min d𝒱(v) over future causal v with dτ(v) = 1. For solution 1, v = e₀+Σω_ie_i with |ω| ≤ 1, so m = μ(ξ−1). For the perturbed metric, m is C¹ for ξ ≥ 1/2, m = 0 on N because N is null, and m is C¹-close to μ(ξ−1). So m = (μ+O(ε))𝒱 for ξ ≥ 1/2.
 - If 𝒱 > 0 at a point, then d𝒱/dτ ≥ (μ/2)𝒱 along each future causal curve. So it leaves {ξ ≤ ξ₁} in finite time.
 - If 𝒱 < 0, follow the null direction with d𝒱(v) = m. 𝒱 decreases at least as fast as −e^{μτ/2}, until ξ ≤ 3/4. From there the curve ẋ = −(μ/8)x/|x| is time-like for solution 1 with a uniform margin (radial frame velocity between −7/8 and 0), so also for g. It reaches x = 0.
 So {𝒱 < 0} is the causal past of the curve x = 0, and N is its boundary.
6. *O′ is singular.* The proper time along x = 0 is ∫e^{−Λτ}O(1)dτ < ∞. The scalar curvature is R = 2|∇φ|² = e^{2Λτ}(R̂₁+O(εe^{−c′τ})), where R̂₁ is periodic and not identically zero. So R is unbounded, in the past of O′. ∎(i)

### 6.3 Proof of (ii) and (iii)
1. *Affine tangent.* Let ζ(τ) be the covector along a generator given by (6.2). Then 𝒦 = g^{-1}ζ is affinely parametrized. Let L̲ be the tangent with L̲u = 1. Define ω by 𝒦 = −(const)·ω^{−1}L̲, that is, Ω^{−2}L̲ is geodesic. Then log ω is −log|ζ_ξ| plus a smooth function of (τ,g,a,b).
2. *Lapse.* So along a generator d/dτ(log ω−log ω₁) = (function of g, ∂g, a, b, class C^{k−3}, minus its value on solution 1) = O(εe^{−c′τ}). No second derivative of a appears. The free constant on each generator is the freedom to choose the outgoing null coordinate v on the initial outgoing hypersurface as a function of the angle. Choose it so that log(ω/ω₁) → 0. Then log(ω/ω₁) = −∫_τ^∞(…)ds along the generator. It is C^{k−3} in (τ,ϑ), with derivatives ≤ Cεe^{−c′τ}.
3. *Frame.* The metric of S_t, the vector L̲ = ∂_u+(angular part), and the second null normal L with g(L,L̲) = −2Ω² are, after rescaling, smooth functions of (g,a,b,Ω), so C^{k−3}, and differ from solution 1 by Cεe^{−c′τ}. The coordinate ϑ is the fixed angular coordinate on S², not a label carried by the generators. So r^{−2}g|_{S_t} converges to the standard round metric, and no limiting diffeomorphism enters. The angular part of rL̲ is O(εe^{−c′τ}).
4. *Connection coefficients.* χ̲, χ, η, η̲, ∇log Ω, L̲log Ω need one tangential derivative of (L̲,L,Ω) and one derivative of g. So they are C^{k−4}. L̲φ, ∇φ, Lφ are C^{k−3}. The background values are smooth functions of τ. This gives (6.1) with the norm of 6.1.2.
5. *Rate.* For solution 1, by (3.3), ω₁^{−1}L̲₁ ~ e^{(2Λ−μ)τ}∂_τ and L̲₁ ~ e^{Λτ}∂_τ, so ω₁ = e^{−(Λ−μ)τ}·(periodic) = e^{−κΛτ}·(periodic). With step 2, log ω+κt is bounded. ∎

- 6.3.1 *Derivative count.* The older texts have a graph of class C^{k−3} and take two derivatives. This would give k−5. The relation ∂_Aa = −b_A gives the missing derivative. So k−4 is correct.
- 6.3.2 *Correction to CONE_GENERAL.md 7.1.* The alternative there, "or only ≤ ε₀ for all t", is not sufficient for a bounded log ω+κt. A constant small error in rL̲log ω changes the rate. The second review is right. Theorem 5 gives the form with decay, so this does not affect the result here.
- 6.3.3 The distance between two generators changes by a factor in [e^{−Cε/c},e^{Cε/c}], by step 3. So the distortion rate of CONE_GENERAL.md 5.4 is 0.

---

## 7. One tuned parameter

### 7.1 Corrected hypothesis
Elements of Z: 𝖲 = (ĝ₁,0) (scaling, z = 1) and 𝖢 = (0,1) (shift of φ, z = −1). A *residual gauge mode* is an element (e^{2Λτ}𝓛_Wg₁, Wφ₁) of Z, where W solves □₁W^a+R₁^a{}_bW^b = 0. (Note e^{2Λτ}𝓛_Wg₁ = 𝓛_Wĝ₁−2ΛW^τĝ₁; INTERIOR.md 1.3 omits the last term. The field ∂_τ does not have to satisfy the equation for W.)

**(M′)** *There is c₀ > 0, −c₀ > s₄, such that the full generalized spectral space E₀ of S in Z for |z| ≥ e^{−Kc₀}, with algebraic multiplicities, is the span of residual gauge modes, 𝖲, 𝖢, and one spherically symmetric growing mode Y.*

**Lemma 7.1 [PROVED].** *𝖲 and 𝖢 are in Z and are not residual gauge modes. So hypothesis (M) of INTERIOR.md is false.*
*Proof.* λ²g₁ and φ₁+const are solutions with V = 0. If 𝖢 is gauge, then 𝓛_Wg₁ = 0, Wφ₁ = 1. Average W over rotations. On x = 0 it is W^τ∂_τ, so ∂_τφ₁ has no zero there; but φ₁(τ+4π) = φ₁(τ). If 𝖲 is gauge, then 𝓛_Wg₁ = g₁, Wφ₁ = 0, after averaging. On x = 0 the analytic function φ₁ is not constant (otherwise it is 0 there by Θ, and the wave equation in powers of ξ gives φ₁ = 0 everywhere). So W = 0 on x = 0, and then g₁(∂_τ,∂_τ) = (𝓛_Wg₁)(∂_τ,∂_τ) = 0 there, a contradiction. ∎

### 7.2 Theorem 4, corrected
**Theorem 4 [CONDITIONAL on (M′)].** *Let k ≥ 5, 0 < c < c₀. Let ξ₁ < ξ₁′ < 41/40, B′ = {|x| ≤ ξ₁′}. Let p ↦ 𝒟_p ∈ X^{k+2}(B′) be a C² family of data with 𝒞(𝒟_p) = 0, 𝒟₀ = 0 (solution 1), such that ∂_p𝒟_p|₀ has a nonzero component along Y modulo the other modes of (M′). There are ε₀, C such that for each f ∈ Z^{k+2}(B′) with norm ε ≤ ε₀ there are p, σ, c_φ = O(ε) such that the solution with data Ψ(Π𝒟_p+f), in suitable coordinates that are O(ε)-close to (τ,x), satisfies*
 (7.1) g = e^{2σ}e^{−2Λτ}(ĝ₁+h), φ = φ₁+c_φ+ϕ, ‖(h,ϕ;∂_τh,∂_τϕ)(τ)‖_{X^k(B)} ≤ Cεe^{−cΛτ}.
*So the solution converges to (λ²g₁,φ₁+c_φ), λ = e^σ. Its past cone satisfies Theorem 5 relative to this solution.*

*Proof that (M′) implies Theorem 4 [PROVED].*
1. Take ρ = e^{−Kc}; increase c slightly (still c < c₀) so that no multiplier has modulus ρ. E ⊂ E₀, and the space of residual gauge modes is invariant under S. Let W₁,…,W_m be such that Y, 𝖲, 𝖢 and the gauge modes of the W_i are a basis of E. They are smooth by Theorem 2 (applied on B′; the equation 𝓛_Wg₁ = smooth determines ∇²W, so W is smooth). D = m+3.
2. *Change of coordinates.* Let (g,φ) be the solution with data Ψ(Π𝒟_p+f). It exists on [−c₁,c₁]×B″, B ⊂ int B″ ⊂ B′, with all derivatives of order ≤ k+2 in L² of the slices, and is O(ε)-close to solution 1. For v ∈ ℝ^m, |v| ≤ C₀ε, let F_v solve the wave map equation from (·,g) to (·,g₁),
 g^{ab}(∂_a∂_bF^c−Γ₁{}^d_{ab}∂_dF^c+Γ₁{}^c_{de}(F)∂_aF^d∂_bF^e) = 0 (we used V(g) = 0),
 with the Cauchy data at τ = 0 of the time-one flow of −Σv_iW_i. It is a semilinear equation with coefficients in H^{k+2}, so F_v exists on [−c₁,c₁]×B‴, is in H^{k+2} of space-time, is O(ε)-close to the identity, and depends continuously on v. The metric (F_v)_*g is in the gauge V = 0, because V((F_v)_*g) = 0 says that the identity from (F_v)_*g to g₁ is a wave map. (F_v)_*(g,φ) is in H^{k+1} of space-time; composition with diffeomorphisms of class H^{k+2} close to the identity is continuous in H^{k+1} (dimension 4, k+1 > 3). So its Cauchy data on {0}×B are in H^{k+1/2}×H^{k−1/2} ⊂ X^k and are continuous in v.
3. *Finite-dimensional map.* For θ = (p,v,σ,c_φ) ∈ ℝ^D let u₀(θ) ∈ X^k be the data of (e^{−2σ}(F_v)_*g, (F_v)_*φ−c_φ) relative to solution 1. 𝒞(u₀(θ)) = 0. One derivative is lost in Taylor's formula, so in X^{k−1}
 u₀(θ) = f+p∂_p𝒟₀+Σv_i(gauge mode of W_i)−2σ𝖲−c_φ𝖢+O(ε²) for |θ| ≤ C₀ε.
 So PΠu₀(θ) = 𝖫θ+Pf+O(ε²), and 𝖫 is invertible by (M′) and the hypothesis on 𝒟_p. ‖u₀(θ)‖_{X^k} ≤ Cε.
4. *Selection.* Use 5.3 and 5.4 with θ in place of b. Let C₀ be so large that |PΠu₀(θ)| ≥ ε for |θ| = C₀ε. Put 𝒰₀ = {|θ| < C₀ε, |PΠu₀(θ)| < δ_*}. Then |PΠu₀| = δ_* on ∂𝒰₀, and deg(PΠu₀,𝒰₀,0) = deg(PΠu₀,{|θ| < C₀ε},0) = sign det 𝖫 = ±1, by homotopy to 𝖫θ. The induction of 5.4 is unchanged. It gives θ with |PΠu_n| ≤ δ_*r^n for all n, and (5.1) for the changed solution. This is (7.1). ∎

- 7.2.1 Only one physical parameter p is tuned. v, σ, c_φ describe coordinates and the limit. They are found by the same argument.
- 7.2.2 Uniqueness of p is not proved here.
- 7.2.3 f needs two more derivatives than the conclusion. The reason is the change of the initial slice.

### 7.3 What a computer-assisted proof of (M′) needs
Only the action of S on Z modulo residual gauge modes matters. The gauge modes with |z| ≥ e^{−Kc₀} do not have to be computed. (By Theorem 2 their number is finite.) Let S_l be the induced map for angular number l and parity.

| sector | statement to prove, with algebraic multiplicity | numerical rate, modulus of z (NUMERICAL) |
|---|---|---|
| l = 0 | exactly z(Y), 1 (𝖲), −1 (𝖢), each simple; nothing else in \|z\| ≥ e^{−Kc₀} | next rate not checked here |
| axial l = 1 | nothing to compute: every regular perturbation is gauge (gr-qc/9809059) | – |
| polar l = 1 | no multiplier modulo gauge | −1.04 (0.17) in ROUTE_NEAR.md; −0.09 (0.86) in the literature. **Not resolved** |
| **polar l = 2** | no multiplier with \|z\| ≥ e^{−Kc₀}. So c₀ < 0.0174 | **−0.0174 (0.970)** |
| polar l = 3, 4 | the same | −0.481 (0.44), −0.875 (0.22) |
| axial l = 2, 3, 4 | the same | −0.673 (0.31), −0.956 (0.19), −1.246 (0.12) |
| all l > l₀ | explicit l₀ and a bound for all l > l₀ | no number known |

1. *Gauge-invariant variables.* For l ≥ 2 the Gerlach–Sengupta variables vanish only for gauge perturbations. This must be used with the regularity below. For l = 0, 1 the gauge has to be fixed by hand.
2. *Function class.* By Theorem 2 it is sufficient to exclude eigenfunctions that are smooth up to ξ₁ > 1. A computation with analytic functions (Fourier–Chebyshev, as in RT) must also show that smooth eigenfunctions belong to its class. This is not shown. An alternative is to work in H^k in ξ with k ≥ 4.
3. *Precision.* For polar l = 2 one must separate |z| = 0.970 from 1. The gap is 0.030 in modulus, 0.0174 in the rate. An error of the period map below about 10^{−2}, divided by the norm of the resolvent on |z| = 1 (not known), is needed. The background data have error 10^{−80}, so they are no limit.
4. *Explicit l₀.* The proof of Proposition 3.3 is by contradiction and gives no number. An explicit version needs a quantitative high-frequency estimate. The bound j ≥ 0.088 is the natural input. **This is the first line that is not closed on the way to (M′).**
5. A proof for polar l = 2 with |z| ≥ 1 only (as claimed in Zenodo 24845615, unrefereed, not checked) gives (M′) in that sector for some small c₀, since the spectrum is discrete there. No size of c₀ is needed for Theorem 4.

---

## 8. Reply to the reviews

### 8.1 REVIEW_INTERIOR.md

| point | verdict | where |
|---|---|---|
| (M) false, two symmetry modes | agree, repaired | 7.1, 7.2 |
| commutator step in (5.3) | agree, written | 3.4 step 2 |
| right inverse for the constraints | agree. Simpler choice: conformal factor and 𝕃W, with Dirichlet conditions | 4.2 |
| discrete exit | agree, written | 5.4 |
| D counts gauge and symmetry directions | agree | 5.5.2 |
| Ψ₂ ≠ 0 only numerical; existence of axial data | agree, now ball arithmetic and explicit data | 5.6 |
| uniqueness for k ≥ 6 | agree, written | 5.5 |

### 8.2 REVIEW_INTERIOR_ASTRA.md

| its section | objection | verdict | where |
|---|---|---|---|
| 1.5 | no passage from the space-time measure to the energy at the final time; constants independent of T | **agree, a real gap in the old text; repaired.** The local energy is Lipschitz in τ with a constant C(T). The averaging length η → 0 after j → ∞, so C(T) disappears | 3.5 steps 3–5 |
| 2.2 | rounding in the first script is an estimate | agree. Theorem 1 uses the ball-arithmetic bound 0.088 | 3.1 |
| 2.3 | long transient orbits, noncommuting matrices | agree, repaired without an ergodic theorem | 3.3 steps 6–8 |
| 2.5 | full transport matrix | agree, written. The scalar rate 1 is below the tensor rate 1+2κ, so the coupling cannot change the exponent | 3.3 steps 4–5 |
| 2.6 | thresholds are only sufficient | agree | 3.3.2 |
| 2.7 | "lower-order terms tend to zero" is false as written | agree. The surviving terms are in ℓ and in the sum of (3.4) | 3.4 step 3 |
| 2.8 | compatibility of the projections | agree, written | 3.6 |
| 3.1 | equation of φ off the gauge surface | **agree, an error of the old text.** (2.2) is used, with a new gauge propagation equation | 2.1.3, 2.2 |
| 3.2 | closed range of the constraint map | agree, written | 4.2 |
| 3.3 | constraint-violating modes | agree. The iteration uses Πu_n and never sees them | 5.2 |
| 3.4 | axial data, certified background curvature | agree, done | 5.6 |
| 3.5 | round or non-round cone | agree. Not proved | 5.6.1 |
| 3.6 | codimension without uniqueness | agree for k = 5. For k ≥ 6 the set is a Lipschitz graph | 5.5 |
| 4.3 | the exit map is not continuous | agree; different repair (degree on the sets 𝒰_m) | 5.4 |
| 4.4 | uniqueness is only a sketch | agree for the old text; proof now written, including the term (G(U)−G(U′))∂²U′ and the constraint component | 5.5 |
| 5.1 | conormal property and causal identification | agree, written | 6.2 steps 4, 5 |
| 5.2 | derivative count | **agree, an error of both old texts; the number k−4 is nevertheless correct** | 6.2 step 4, 6.3 step 2 |
| 5.3 | norm of the torsion | agree that the factor r is necessary. This is a defect of the notation in CONE_GENERAL.md 2.1, not of the result | 6.1.2 |
| 5.4 | angular labels | disagree that a limiting diffeomorphism is needed here: ϑ is a fixed coordinate, and the shift is part of L̲ | 6.3 step 3 |
| 5.5 | normalization of the lapse on each generator | agree, written | 6.3 step 2 |
| 5.6 | the form without decay does not fix the rate | agree | 6.3.2 |
| 6.2, 6.4 | ∂_τ is not automatically a residual gauge field; missing term −2ΛW^τĝ₁ | agree | 7.1 |
| 6.6 | algebraic multiplicities | agree | (M′) |
| 6.7 | nonlinear change of coordinates | **agree, a real gap in the old text; written, with a loss of two derivatives in f** | 7.2 |
| 7.1 | polar l = 1: −1.04 against −0.09 | agree, unresolved. It does not affect Theorems 1, 2, 3, 5. It affects the numerical support of (M′), since both values decay but the margin differs | 7.3 |
| 7.4 | the cubic amplitude equation is not justified | agree. l = 2 can appear in the product of two l = 2 modes. The estimate of INTERIOR.md 7.4 is not used | – |

---

## 9. What is not proved, and points to check

### 9.1 First lines that are not closed
1. **(M′)**: no explicit bound on l (7.3.4). Then polar l = 2, polar l = 1, and the counts for the other sectors.
2. ε₀, D, and the constants are not explicit. Propositions 3.3 and (5.9) are proved by contradiction.
3. The input (E) of CONE_GENERAL.md 4.1, for noise outside the cone. Not touched here. So the trapping corollary stays conditional.
4. Non-round cones (5.6.1). Data on a full asymptotically flat slice. Uniqueness of p in Theorem 4.
5. The strongest unconditional statement is Theorem 3 with Theorem 5. If a reader finds an error in (3.6) for the quasilinear case, Theorems 1 and 2 remain, since the linear case of (3.6) uses only smooth coefficients.

### 9.2 What a second reader should check first
1. Formula (3.5) and the sign of ℓ in (3.1). Test: for −∂_τ²w+∂_x²w−2c∂_τw = 0 it gives Y = e^{−cτ}, which is correct.
2. 3.3 step 2: the factor e^{Λτ}. Test: 1/r.
3. 3.5 step 2: the list of products, for k = 5.
4. 4.2 step 4: the adjoint system with matter is of finite type.
5. 6.3 step 2: log ω is computed from the first-order Hamilton equation, without second derivatives of a.

### 9.3 Statements used from memory
Gérard's theorem (C) and Nussbaum's formula (D) were not read at the source today. Both are standard. The Andersson–Moncrief theorem is stated for a compact manifold or the setting of that paper; here it is used on ℝ³ with coefficients that are constant outside a compact set and data in H^k (or on a large torus after a cutoff, by finite speed of propagation) and that also depend smoothly on τ. These changes are routine; they are not written. RT's computer runs were not repeated.

### 9.4 Confidence (my judgment, that the statement and the written proof survive a careful referee, up to small repairs)

| statement | probability |
|---|---|
| Theorem 1 | 98 % |
| Theorem 2, scalar / system | 95 % / 92 % |
| Theorem 3 (i), existence, k ≥ 5 | 87 % |
| Theorem 3 (ii), Lipschitz graph, k ≥ 6 | 82 % |
| Proposition 5.1, given Theorem 3 | 96 % |
| Theorem 5, given (5.1) | 88 % |
| Theorem 4 as an implication from (M′) | 80 % |
| (M′) is true for some c₀ > 0 | 88 % (numerical evidence only; lower than before because of polar l = 1) |

- 9.5 I did not repeat a literature search. Credit: Reiterer 1510.05310 for finite codimension by a high-frequency effect ("This paper leaves open whether its results can be applied to the linearized Einstein equations about Choptuik's critical spacetime"); RT for the background; Donninger–Moscatelli 2601.19516 for the structure of the argument without symmetry (their steps: high-order estimate, finite-rank correction, symmetry parameters, Brouwer). I do not claim novelty.
