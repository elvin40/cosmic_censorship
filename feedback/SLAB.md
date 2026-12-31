# Late slab estimate near a Kerr interior: upper bound, lower bound, and what remains

30 December 2026. One author (AI), no second reader. Script: `slab/check.py`, `slab/check.log`.

Evidence levels: **PROVED** (argument here, not refereed); **PROVED, OUTLINE** (all steps named, standard steps not written); **THEOREM (id)** (published); **PREPRINT (id)**; **CLAIMED** (AI manuscript); **CONDITIONAL**; **CONJECTURE**; **OPEN**. [R] = I read the statement in the source text, [A] = abstract only.
[Int] = KERR_INTERIOR.md, [Weak] = SCC_WEAKFORM.md, [Den] = SCC_DENSITY.md, [Deg] = DEGENERATE.md. [DL] = Dafermos–Luk, arXiv:1710.01722. [LS] = Luk–Sbierski, arXiv:2604.04877. [G] = Gurriaran, arXiv:2603.17911.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Upper bound without loss.** Two solutions that settle to the same subextremal rotating Kerr interior and differ by a pulse of size ε in one window of advanced time differ by at most Cε up to the Cauchy horizon. C does not depend on the window. (Theorem A) | PROVED, OUTLINE, from the [DL]/[LS] bounds with many derivatives at rate v^{-1-δ} (hypothesis (H)) |
| 0.2 | **How the lost derivative is recovered.** Near the Cauchy horizon each lost derivative carries a factor ∫Ω²du ≤ Cv_n^{-σ}. A finite number of steps is sufficient, because ε is a fixed power of v_n. No new energy estimate is needed there. (Lemma 2) | PROVED, given (H) |
| 0.3 | **Lower bound.** The response of Ω²χ̂ is at least cε in L² of the window, uniformly in the window and up to the Cauchy horizon. It is not small in v_n at all. (Lemma 3) | PROVED, OUTLINE |
| 0.4 | (P) holds for perturbations placed inside the black hole on the spacelike hypersurface of [DL]. (Theorem B) | CONDITIONAL on (H) and on a localized constraint solution (C), for which an outline is given |
| 0.5 | For generic data on that hypersurface, among data that settle at rate v^{-1-δ} with all derivatives, there is no extension with continuous metric and L² connection across the horizon near timelike infinity. No tail is assumed (Corollary C) | CONDITIONAL on (H), (C) |
| 0.6 | (P) for asymptotically flat Cauchy data | CONDITIONAL on (H) and (E): a pulse must cross the exterior with polynomial loss |
| 0.7 | All global items combine into one density statement (GL). (GL) and (P) imply the conjecture in this class (Proposition D) | PROVED implication; (GL) OPEN |

**First unproved line:** for data given inside the black hole, (C) (standard method, not written). For Cauchy data, **(E)**.

**Three corrections to the task and to earlier files.**
1. Entry 6.3 of ESTABLISHED.md and the task say that only settling on the horizon is needed from the exterior. This is correct for data given *inside* the black hole. For Cauchy data one also needs control of the exterior part of the slab, from r ≈ v_n to the horizon, because the pulse must arrive (Section 4.3).
2. The transmission coefficient of the Reissner–Nordström interior has no zeros, since |𝔗|² = 1+|ℜ|². The discrete exceptional set belongs to the reflection coefficient (Section 3.2).
3. `../astra/ROUND14_PHASE.md` does not exist in the directory today. I read ROUND13_RADIATION and ROUND13_GERM only.

**Plain meaning.** We compare two almost equal rotating black holes. One of them receives one more weak gravitational wave, late. We ask if the inner horizon of the second one feels this wave with full strength. The answer is yes: the difference never becomes larger than a fixed multiple of the wave, and never smaller than a fixed fraction of it. The inner horizon then amplifies this difference exponentially.
**Implication:** the comparison estimate that blocked [Int] is no longer the difficult part inside the black hole. The remaining work is the arrival of the wave through the exterior, and the global problem. **Verdict: good for the interior item, neutral for the full conjecture.**

---

## 1. Setup and the statement (P)

### 1.1 Gauge and parameters
[DL] metric form: g = −2Ω²(du⊗dv+dv⊗du) + γ_AB(dθ^A−b^Adv)(dθ^B−b^Bdv). Here **v is the coordinate called u-bar in [DL]**, r* = u+v. Frame: e₃ = ∂_u, e₄ = Ω^{-2}(∂_v+b), so ω = 0, ω̲ = −∂_u log Ω, ζ = η, ∇log Ω = ½(η+η̲).
κ̂ = (r₊−r₋)/(r₋²+a²), and Ω²_Kerr ≈ e^{−κ̂(u+v)} for u+v ≥ C_R (their Proposition on Ω_K [R]). (κ of [Int] refers to t+r* = 2v, so κ̂ = 2κ.)
Σ₀ = {u+v = C_R}, inside the black hole. **X := Ω²χ**, the normalized outgoing second fundamental form. A bar marks χ̲.

### 1.2 What [DL] give
| item | content [R] |
|---|---|
| data (their Theorem 4.2) | on Σ₀: ‖τ^{1/2+δ}∇^i(ĝ−ĝ_K)‖_{L²}, i ≤ 5, the same for k̂, i ≤ 4, and L^∞ versions with i ≤ 3 and 2; size ε ≤ ε₀(a,M,δ) |
| integrated energy | (up to the bounded weight ϖ^N, 3 angular derivatives of the differences from Kerr): \|u\|^{1/2+δ}Ω_K(χ̲,ω̲); v^{1/2+δ}Ω_K(η,η̲,g,b), and K with 2 derivatives; v^{1/2+δ}Ω_K³χ, all in L²_uL²_vL²(S) |
| sphere norms | sup of g, b, η, η̲, χ̲, ω̲, and **Ω_K²χ**; and also χ̲ ∈ L¹_uL^∞_v and Ω_K²χ ∈ L¹_vL^∞_u |
| conclusion | integrated, hypersurface, and sphere energies ≤ Cε², independent of the final v. α and α̲ never occur |
| bootstrap | sphere energy ≤ ε; region u < u_f with \|u_f\| large |

**Which estimates hold for a solution that only settles.** All of them, on the part τ ≥ τ₀ of Σ₀. If the difference from Kerr is O(τ^{−1−δ′}), δ′ > δ, with derivatives, then the data norm on τ ≥ τ₀ tends to 0 as τ₀ → ∞. By domain of dependence this part determines the region u < −τ₀+C_R. No smallness on a Cauchy surface is used. What is not in [DL]: the step from the event horizon to Σ₀. [LS] quote it as "in preparation". [G] proves the region from slightly inside the horizon to Σ₀, and states in a remark [R] that the stability part holds with rate v^{−1−δ} "with exact same proof".

**Higher derivatives.** [LS], Proposition on "derivatives in all directions" [R]: for every I there is I₀ such that I derivatives in ∇₃, Ω²∇₄, ∇ of all differences (with Ω² in front of χ) are bounded with weights |u|^{−(q₋−3)/2} or v^{−(q₋−3)/2} (for χ), if I₀ derivatives of the data settle; they also bound χ̲ in L¹_u with derivatives. They work with δ = (q₋−3)/2, q ≥ 7.

> **(H)** *For each I, these bounds hold for each solution in the class under discussion, for one δ > 0, with uniform constants:*
> |𝒱^I(γ−γ_K, b−b_K, log Ω−log Ω_K, η−η_K)| ≤ C_I|u|^{−δ}, |𝒱^I(X−X_K)| ≤ C_Iv^{−δ}, ∫sup_v|𝒱^I(χ̲−χ̲_K, ω̲−ω̲_K)|du ≤ C_I, 𝒱 ∈ {∂_u, ∂_v, ∂_θ}.

(H) follows for rate v^{−1−δ} if the [LS] proposition is repeated with their q₋ replaced by 3+2δ. The [DL] input allows every δ > 0. I read the statement and the start of the proof, and I did not repeat the proof. (H) is the only analytic input of Sections 2 and 3.

### 1.3 The statement
Let d be data that settle, S(d) the seeds whose geodesics end on CH(d) = {v = ∞, u < u_f(d)}, P and J as in [Weak] 1.1.

> **(P) at d.** *For every measurable S ⊂ S(d) with compact closure there are v_n → ∞, ν_n → ∞, b_n > 0, C ≥ 1, exact smooth vacuum data d_n[t], t ∈ [0,1], d_n[0] = d, in the same data space, and sets Z_n with μ(Z_n) → 0, such that*
> 1. *sup_t dist(d_n[t], d) → 0 in every seminorm;*
> 2. *for z ∈ S∖Z_n and all t the geodesic crosses {v_n−1 ≤ v ≤ v_n+1}, with C^{−1}ν_n^{−1} ≤ ds/dv ≤ Cν_n^{−1};*
> 3. *for these z and all t, t′ with |t−t′| ≥ 1/v_n: ‖P^t−P^{t′}‖_{L²(dv)} ≥ |t−t′|b_n on this window;*
> 4. *b_n²/ν_n → ∞.*

The restriction |t−t′| ≥ 1/v_n is new. It costs nothing: the lemma of [Int] 4.2 now gives a set of bad t with diameter ≤ max(1/v_n, 2(CKν_n)^{1/2}/b_n) → 0, and Theorems 2 and 3 of [Int] use only this. (**PROVED.**)

---

## 2. Upper bound

### 2.1 Where a derivative is lost
Let g, g′ be two solutions in the [DL] gauge, identified by equal (u,v,θ), and δ = g′−g in all quantities. The equations for δ have the structure of the equations for g′−g_K, with one addition: terms in which the difference of the *operators* acts on g,
 δb·∂_θ(·)_g, δγ^{−1}·∂_θ(·)_g, δΓ·(·)_g. (2.1)
- With k derivatives on δ, (2.1) needs k+1 derivatives of **g**. This is the loss through the identification. It falls on the background, and not on δ. Under (H) it is harmless.
- So the scheme of [DL] applies to δ in their weighted norms one order below the order at which g and g′ are bounded. Expected result: energies of δ ≤ C·(data of δ), no loss in v, and no loss of derivatives of the data of δ. In fact the coefficients are smaller than Kerr errors by (H). **PROVED, OUTLINE** only: it requires a repetition of Sections 7–13 of [DL] with (2.1). The next subsections avoid this repetition.
- The corrected quantities in the literature serve another purpose. The renormalized curvature (K, σ̌) removes α, which is not square integrable. Lie derivatives along approximate symmetries and final-state normalization of the gauge remove the drift of the gauge over infinite time. A window of bounded length has no such drift, and both solutions share the gauge on v = v_n−1.

### 2.2 The window and two regions
Let g′ = g for v ≤ v_n−1. On Σ₀ ∩ {v_n−1 ≤ v ≤ v_n+1} the data differ by ε = v_n^{−m}, in every C^k with constant C_k. Fix σ with 0 < 4σ < δ. Let u_n be the value with e^{−κ̂(u_n+v_n)} = v_n^{−σ}, so u_n = −v_n+(σ/κ̂)log v_n.

- Region 1: Σ₀ up to u = u_n, in the window. Ω² ≥ cv_n^{−σ}.
- Region 2: the box [u_n,u_f) × [v_n−1,v_n+1] × S². Here ∫Ω²du ≤ Cv_n^{−σ} =: μ_n.

### 2.3 Region 1: finite-time stability with uniform constants
> **Lemma 1 (PROVED, OUTLINE).** *Under (H), for each k: |𝒱^kδ(γ,b,log Ω)| + |𝒱^kδX| ≤ C_kε in region 1. Moreover δ = εh₁ + O_k(ε(v_n^{4σ−δ} + εv_n^{4σ})), where h₁ solves the linearized equations on **exact Kerr** with the same data and gauge.*

*Proof.*
1. Put U = e^{−κ̂(u+v_n)} ∈ [v_n^{−σ}, C]. In (U, v−v_n, θ), after a rotation of φ, Kerr is a fixed smooth metric across U = 0. Region 1 is a fixed compact set without the strip U < v_n^{−σ}. **It does not depend on n.**
2. By (H), g−g_K is O(v_n^{−δ}) with all derivatives in ∂_v, ∂_θ, U∂_U. Each ordinary ∂_U costs v_n^{σ}. So the curvature and the first two U-derivatives of g−g_K are O(v_n^{2σ−δ}).
3. Put g′ in wave gauge relative to g. Then h = g′−g solves a quasilinear wave equation g^{ab}∇_a∇_bh = Riem∗h + O(h∇²h + (∇h)²). In double null coordinates g^{UU} = 0. So ∂_v, ∂_θ, U∂_U commute with the operator, up to terms that the same energies control. Energy estimates on a region of bounded size give ‖𝒱^k∂h‖_{L²} ≤ C_kε. Integration of ∂_Uh in U gives sup bounds of 𝒱^kh without loss at small U. Integration of the equation in v gives sup bounds of 𝒱^k∂_Uh.
4. Return to the [DL] gauge. The new coordinate functions solve eikonal and transport equations over bounded lengths. They change by O(ε) in v, θ, U with 𝒱-derivatives. A finite number of derivatives is lost, and k is arbitrary. The metric components and X (one v-derivative of γ) change by O(ε(1+v_n^{σ−δ})).
5. Second statement: subtract the Kerr equation. The coefficients differ by O(v_n^{4σ−δ}), and the nonlinear terms by O(ε²v_n^{4σ}). ∎

### 2.4 Region 2: one lost derivative costs a power of v_n
Null structure equations in terms of X, with the Gauss equation for ρ and the Codazzi equations for β (derived from the null structure equations in [DL], Section 3 [R]):

 ∇₃X = Ω²(K,∇η,ηη) + X·χ̲ (the term 2ω̲χ cancels against ∂_uΩ²) (2.2)
 (∂_v+b)χ̲ = Ω²(K,∇η̲,η̲η̲) + X·χ̲ (2.3)
 (∂_v+b)ω̲ = Ω²(K,ηη,ηη̲) + X·χ̲, ∂_u log Ω = −ω̲ (2.4)
 ∂_uγ = 2χ̲, ∂_ub = 2Ω²(η−η̲) (2.5)
 (∂_v+b)η = ∇X + (η,η̲,∇log Ω)·X, η̲ = 2∇log Ω−η, K = K[γ] (2.6)

**Observation.** The terms on the right side of (2.2)–(2.5) with more derivatives than the left side all have the factor Ω². The terms without this factor are products X·χ̲ or χ̲ itself, and χ̲ is integrable in u. The large constant part of ω̲ does not appear.

Let E_j(u) = sup over u_n ≤ u′ ≤ u, v in the window, of |δX, δγ, δlog Ω, δb|_{C^j(S)}.

> **Lemma 2 (PROVED, given (H)).** *In region 2, E_j(u) ≤ C_jE_j(u_n) + C_jμ_nE_{j+2}(u). So for each m₀ and j:*
> **E_j ≤ C ε** *if ε ≥ v_n^{−m₀}, v_n large, and E_i(u_n) ≤ C_iε for i ≤ j+2N, N > m₀/σ.*

*Proof.*
1. On v = v_n−1 all differences are zero. (2.6) over a v-length ≤ 2, with Gronwall: |δη|_{C^i} ≤ C(E_{i+1}). Also |δη̲|_{C^i} ≤ C E_{i+1}, |δK|_{C^i} ≤ C E_{i+2}. The operator differences (2.1) fall on g, bounded by (H).
2. Let f(u) = sup_v|(χ̲,χ̲′)|_{C^{j+1}}+Ω². By (H), ∫f du ≤ C. (2.3), (2.4), integrated in v from zero with Gronwall: |δχ̲|_{C^j}+|δω̲|_{C^j} ≤ C f(u)E_j(u) + C Ω²(u)E_{j+2}(u), where Ω²(u) = sup over the window.
3. Insert this into (2.2), (2.5), integrated in u from u_n. X and X′ are bounded. So E_j(u) ≤ E_j(u_n)+C∫f E_j du′+Cμ_nE_{j+2}(u). Gronwall gives the first claim.
4. Iterate N times: E_j ≤ CΣ_{i<N}μ_n^iE_{j+2i}(u_n)+Cμ_n^NE_{j+2N}(u). By (H) for g and g′ separately, the last factor is ≤ C. So the last term is ≤ Cv_n^{−Nσ}, which is ≤ ε. ∎

*Why this works.* An iteration that loses derivatives does not converge in general. Here a fixed finite number of steps is sufficient, because three facts hold together: the gain per step is a power of v_n; ε is a fixed power of v_n; both solutions are bounded with arbitrarily many derivatives. If ε is smaller than each power of v_n, or if only finitely many derivatives settle, the argument fails, and one must use the energy scheme of 2.1.

### 2.5 Theorem A
> **Theorem A (PROVED, OUTLINE; input (H)).** *Let g settle to subextremal Kerr(M,a), a ≠ 0, on Σ₀ in the sense of (H). Let g′ satisfy (H), equal g for v ≤ v_n−1, and have data on Σ₀ in the window that differ by ε in every C^k, ε ≥ v_n^{−m₀}. Then for v ≤ v_n+1, u < u_f and each j*
> |δ(γ,b,log Ω,η,η̲,Ω²χ)|_{C^j(S)} ≤ C_jε, ∫sup_v|δ(χ̲,ω̲)|_{C^j}du ≤ C_jε, *with C_j independent of n.*

So the loss is a constant, and not a power or e^{o(v_n)}. With two parameters t, t′ the bound is C|t−t′|ε if |t−t′| ≥ 1/v_n (take N larger).

**What is not claimed.** Uniformity for |a| → 0 or |a| → M; a bound for δα or for ordinary ∂_v derivatives in regular coordinates at the Cauchy horizon (they grow like e^{κ̂v}); a bound for windows of unbounded length.

---

## 3. Lower bound

### 3.1 Published lower bounds
| source | field | hypothesis | conclusion | class of data |
|---|---|---|---|---|
| Luk–Sbierski, 1512.08259 [A] | scalar wave, Kerr | upper and lower integrated bounds on the event horizon | infinite local energy on hypersurfaces transversal to the Cauchy horizon | conditional on the horizon bounds; no genericity statement |
| Dafermos–Shlapentokh-Rothman, 1512.08260, Theorem 2 [R] | scalar wave, all 0<\|a\|<M | none | there is smooth data at past null infinity, supported in v ≥ 1, with \|T^i∂_θ^jφ\| ≤ C\|v\|^{−p}, such that the solution is not H¹ near *any* point of the Cauchy horizon | existence, by a sum of time translates. No tail |
| Sbierski, 2201.12295 [A], 2604.06283 | linear, s=+2 | integrated upper and lower bounds on the horizon | blow-up at the Cauchy horizon | complement of the kernel of a nonzero linear functional (small \|a\|, by Ma–Zhang): open and dense, prevalent |
| [G], Theorem 4.5.1 [R] | nonlinear vacuum | on a hypersurface slightly inside the hole: Kerr up to v^{−3−δ}, and curvature v^{−6}ΣQ_m(...)+O(v^{−6−δ}) | (Q₋₂,Q₋₁,Q₁,Q₂) ≠ 0 ⇒ Lipschitz inextendible for u < u_f | each datum with this expansion. The power is that of the advanced time v, not of u. No genericity among nonlinear data |
| [LS], Theorem 1.2 [R] | nonlinear vacuum | ∫v^q\|l=2 part\|² = ∞ on the horizon, and better bounds for the rest, q ≥ 7 | same | each datum with these bounds. No genericity |
| Kehle–Shlapentokh-Rothman, 1804.05438 [R] | scalar, Reissner–Nordström interior | – | finite-energy scattering; 𝔗, ℜ analytic for \|Im ω\| < κ₊ | – |

A pulse with compact support in v is in none of the tail classes. So the tail theorems do not apply to it. The translation idea of Dafermos–Shlapentokh-Rothman does.

### 3.2 Fixed frequency
- **Scalar, Reissner–Nordström:** 𝔗 is the amplitude of the part that depends on v at the Cauchy horizon. Conservation gives |𝔗|² = 1+|ℜ|² ≥ 1 [R, their pseudo-unitarity]. So 𝔗 has no real zero. ℜ vanishes at most on a discrete set.
- **Scalar, Kerr mode (ω,m):** with k_± = (r_±²+a²)ω−am the same argument gives k₋(|𝔗|²−|ℜ|²) = k₊ (script: relative error 10^{−11}). So 𝔗 ≠ 0 if k₊k₋ > 0. In the range k₊k₋ < 0, ℜ ≠ 0, and 𝔗 can be small (script: 0.017 at a = 0.7, l = m = 2, ω = 0.71).
- **Gravity, s = +2:** let Y be the Teukolsky radial function in the frame regular across the ingoing horizon, Y(r₊) = 1. It solves
 ΔY″+[(1−s)Δ′−2iK]Y′+[−2s−2iωr+4isωr−λ]Y = 0, K = (r²+a²)ω−am.
 At r₋ the second exponent is 2+2iK/Δ′. So C(ω) := Y(r₋) is the response. C is real analytic in ω, and for ω → ∞ it tends to the nonzero transport factor of geometric optics (script: relative difference 2.4/ω). **So its real zeros are isolated for each (l,m)** (PROVED, given the analyticity of the spheroidal eigenvalues). On the grid of the script the minimum of |C| is 0.0035 and the maximum 57.

There is no factor in v₀: translation invariance (with a rotation of φ) maps a pulse at v₀ to a pulse at 0. **The factor e^{κ̂v₀} appears only when the response is expressed in the frame that is regular at v = ∞.**

### 3.3 High frequency: the bound that is used
A pulse in one window contains all frequencies, so fixed-frequency statements are not convenient. The surfaces v = const are exactly null in Kerr. Choose on the outgoing cone u = −v_n+c₀, in the window, the free conformal shear
 γ̂ = ε λ^{−1} q(θ) χ(v−v_n) sin(λ(v−v_n)), (3.1)
q a fixed smooth trace-free tensor field with |q| axisymmetric and zero only at the poles, λ large and *fixed*. The cone data are free (TWO_PLUS_TWO.md, Section 1).

> **Lemma 3 (PROVED, OUTLINE).** *For λ ≥ λ₀(M,a), on exact Kerr: X̂₁(U,v,θ) = ½𝖬(U,θ)[q]χ cos(λ(v−v_n)) + O(1/λ), uniformly down to U = 0. 𝖬 is an invertible linear map with bounds from both sides, independent of n.*

*Proof.* The linearized (2.2) on Kerr is ∂_uX₁ = (linear in X₁ with coefficient χ̲_K) + X_K·χ̲₁ + Ω²(K₁,∇η₁,…). The coefficient χ̲_K = O(Ω²) is integrable, so the homogeneous propagator is bounded and invertible. γ₁, b₁, log Ω₁ are O(1/λ), because each is a v-integral of an oscillating function, up to transport terms. By (2.6) η₁ is a v-integral of ∇X₁, so it is O(1/λ). The same holds for K₁ and χ̲₁. The linear Raychaudhuri equation gives tr X₁ = O(1/λ) on the cone. The error of this expansion solves the linear system with a source O(1/λ) and with angular derivatives bounded uniformly in λ. The estimate of Lemma 1 on a compact set bounds it by C/λ. ∎

### 3.4 Transfer to the nonlinear solution
> **Lemma 4 (PROVED, OUTLINE; input (H)).** *For u ∈ [u_n,u_f): δX̂(u,v,θ) = 𝖭_n(u,v,θ)[δX(u_n,v,θ)] + o(ε), with |𝖭_n^{±1}| ≤ C. So outside each neighborhood of the poles of q, ‖∫_{v_n−1}^{v}(∂_v+b)δX̂ dv′‖_{L²(window)} = ‖δX̂‖_{L²(window)} ≥ cε.*

*Proof.* In (2.2) for δ: the Ω² terms are ≤ Cμ_nε by Theorem A. The terms X_g·δχ̲ and X_g·χ̲·δγ are ≤ C(v_n^{−δ}+Ω²)f(u)ε with integral o(ε), since X_K = O(Ω²) and X−X_K = O(v^{−δ}). Only the linear terms χ̲·δX remain, with ∫|χ̲|du ≤ C. Their propagator is 𝖭_n, bounded with its inverse. At u = u_n use Lemma 1 (second part) and Lemma 3 at U = v_n^{−σ} → 0, and fix λ large. ∎

**No smallness of |u_f| or of the pulse beyond ε → 0 is needed for the lower bound.** Quadratic terms are O(ε²v_n^{4σ}). For ε = v_n^{−m}, m > 4σ, they are smaller than cε. The linear response is not exponentially small. It is not small in v_n at all.

### 3.5 From Ω²χ̂ to the geodesic
A geodesic z ∈ S(d) has, for large v, bounded components in the frame (e₃,e₄,e_A) with ξ⁴ ≥ c: the connection coefficients along it are integrable in v (∫|X|dv < ∞ from [DL]), and a timelike limit vector has ξ⁴ > 0. So ds/dv ≈ Ω² and
 **ν_n = e^{κ̂v_n}**, uniform for u in a compact set. This is item 2 of (P), for both solutions. Constants on S are uniform outside a set of small measure.

Use ∇₄χ̂+tr χ χ̂ = −α. The part of R(E_i,ξ̇,E_j,ξ̇) that is quadratic in e₄ is (ξ⁴)²α. It is Ω^{−4}(...) and the measure is ds ≈ Ω²dv. The other parts are smaller by a factor Ω². Hence in the window
 **P^t−P^{t′} = −ξ⁴Ω^{−2}(X̂^t−X̂^{t′})(E_i,E_j) + O(ν_n|t−t′|ε v_n^{−δ}).** (3.2)
(P^t = P^{t′} at v = v_n−1 by domain of dependence. Changes of the geodesic, of ν, and of the frame are O(|t−t′|ε). They multiply the P of g, which is O(ν_nv_n^{−δ}). The projection of E₁,E₂,E₃ to the sphere has rank 2.) **PROVED, OUTLINE.**

With Lemma 4: b_n = cν_nε, and **b_n²/ν_n = c²e^{κ̂v_n}ε² → ∞** for ε = v_n^{−m}. Z_n: seeds that arrive at angles near the poles of q. Let this neighborhood shrink slowly with n.

---

## 4. Assembly

### 4.1 Data inside the black hole
𝒟_int: smooth vacuum data on Σ₀ ≅ [1,∞)×S², with Kerr(M,a) as limit, 0 < |a| < M fixed, topology of the seminorms sup τ^{p}|∇^j(ĝ−ĝ_K, k̂−k̂_K)|, all j, p > 1 fixed. It is a G_δ in a Fréchet space, so it is a Baire space.

> **(C)** *For each d ∈ 𝒟_int, m and n there are vacuum data d_n[t], equal to d outside the window v_n−1 ≤ τ ≤ v_n+1, that differ from d in it by tv_n^{−m}(h_n+o(1)) in every C^k. h_n is bounded in every C^k, and the ingoing part of h_n contains (3.1) up to O(1/λ) on the set where χ = 1.*

*Status: outline.* The linearized constraints are solvable with compact support if two charges vanish, one for each Killing field T, Φ of Kerr (Corvino–Schoen, Chruściel–Delay). For d these fields are only approximate, but the two directions are the same. The charges of εh are εv_n^{−δ}L_n(h)+ε²𝒬(h)+…. For packets with covector ξ, 𝒬 is a positive amplitude times (ξ(T),ξ(Φ)). Inside the black hole the span of T and Φ is spacelike off the axis (det = −Δsin²θ > 0). So future null covectors give all signs of both components, and the packets can balance: 0 is an interior point of the convex hull. With several packets per direction one first solves the two linear conditions L_n(h) = 0, and then solves 𝒬(h) = 0 at a point where 𝒬 has surjective derivative. The implicit function theorem gives an exact solution. The added packets with phase in u, or with other phases, are placed at angles or times outside a small set. *Not written:* uniform surjectivity on the kernel of L_n, and uniform solution operators. This is the point where data on a spacelike hypersurface are more difficult than data on a cone.

> **Theorem B (CONDITIONAL on (H), (C)).** *(P) holds at every d ∈ 𝒟_int, with polynomial ε_n and ν_n = e^{κ̂v_n}.*

*Proof.* (C) with m > p gives item 1. d_n[t] satisfies the hypotheses of (H) uniformly. Sections 2 and 3 give items 2–4. ∎

> **Corollary C (CONDITIONAL on (H), (C)).** *The data in 𝒟_int that have a future extension with continuous metric and L²_loc connection, reached by a positive-measure set of geodesics that end on CH(d), form a meagre set. For every d ∈ 𝒟_int the same exclusion holds for almost every choice of independent pulse amplitudes ([Int], Theorem 3).*

This is weaker than [G] and [LS] in one respect (generic data, not each datum with a tail), and stronger in three: no tail assumption, rate v^{−1−δ} instead of v^{−3−δ}, and the larger class of extensions.

### 4.2 What is needed and not needed

| needed | not needed |
|---|---|
| settling to one subextremal Kerr, a ≠ 0, at rate v^{−1−δ}, *with many derivatives* | nonlinear Price law, upper or lower |
| Cauchy stability in one bounded window | a leading coefficient, or its continuity |
| many derivatives of both solutions near the Cauchy horizon | settling of an *open set* of data |
| for Cauchy data: (E) | smallness of d on a Cauchy surface |

### 4.3 Cauchy data
For d ∈ 𝒟(Σ), asymptotically flat, the weights cost v_n^{1+j} for j derivatives of a wave of fixed length. So ε_n = v_n^{−m} with m depending on the seminorm. Choose m = m_n → ∞ slowly. For each fixed m the estimates above hold for n ≥ n(m).

> **(E) (exterior transmission).** *Let d settle to subextremal rotating Kerr. For each m there are d_n[t] ∈ 𝒟(Σ), equal to d for r ≤ v_n′ (the radius from which the window starts), of size tv_n^{−m} with C^k constants that are polynomial in v_n, such that the slab {v_n−1 ≤ v ≤ v_n+1} of the development reaches Σ₀, and the induced data on Σ₀ satisfy: difference = tε_n′(h_n+o(1)) in every C^k, ε_n′ ≥ v_n^{−m′}, h_n as in (C), and (H) holds for d_n[t] in v ≤ v_n+1.*

- *Part r₀ ≤ r ≤ R:* same proof as Lemma 1, because the region is compact after translation. Here settling near the horizon is sufficient.
- *Part R ≤ r ≤ v_n:* one needs an additional property of d. A sufficient form is
 **(S_ext)** in the slab, |𝒱^k(g−g_K)| ≤ C_kr^{−1}⟨u⟩^{−δ} in a frame adapted to (u,v), with one more power of r^{−1} integrable in u for the components that multiply ∂_v².
 It states that the radiation of d, which the pulse crosses at r ≈ v_n, is the usual one. Then r·δ satisfies an equation with coefficients that are integrable along the incoming cone, and the amplitude grows only by the factor v_n/r of focusing. (CONDITIONAL, OUTLINE.) Family 264 (openai/math, September 2026) CLAIMS such an evolution on finite slabs near two-ended Kerr. For large d I found no published statement.
- *Correction by the constraints:* no obstruction, since the exterior of the pulse can change its mass and momenta by O(ε²) ([Weak] 3.5).
- *Backward construction* (prescribe the pulse on Σ₀ and evolve it back to Σ) does **not** work without more information: toward the past the event horizon amplifies errors by e^{κ₊v_n}, not by a power.

> **Theorem B′ (CONDITIONAL on (H), (E)).** *(P) holds at every d ∈ 𝒟(Σ) that settles to subextremal rotating Kerr with all derivatives at rate v^{−1−δ}. By [Int], Theorem 2, the extendible data among them (extension reached through CH(d)) are meagre in 𝒟(Σ).*

### 4.4 Controls
| case | result |
|---|---|
| exact Kerr | consistent: P stays small at t = 0; J is large for each t ≥ 1/v_n |
| a = 0 | no Cauchy horizon; (H) has no meaning |
| \|a\| = M | κ̂ = 0: ∫Ω²du does not gain, ν_n is a power. Lemma 2 and item 4 both fail. Consistent with [Deg] |
| charged spherical model with scalar field | same structure (X = ∂_vφ, μ_n from Ω²). Consistent with the generic blow-up of Luk–Oh |
| axisymmetric pulse | allowed. The bound does not use m ≠ 0, in contrast to the tail theorem of [G] |
| C⁰ extension exists | consistent: δγ = O(ε). Only Ω^{−2}X grows |

---

## 5. The global part

### 5.1 One statement
> **(GL)** *There is η > 0 such that for every nonempty open U ⊂ 𝒟(Σ), every ball O of a countable basis of seed balls, and every K < ∞ there is d ∈ U with*
> **μ(O ∩ ({J_d > K} ∪ S(d))) > ημ(O).**

S(d) = seeds that end on a Cauchy horizon near timelike infinity of an exterior of d that settles to a subextremal rotating Kerr solution at which (P) holds. J = max(lifetime, tidal integral). Seeds with infinite lifetime are in {J > K}.

> **Proposition D (PROVED).** *(GL) for both time directions, and (P) at the data that occur in it, imply that generic data have no extension with continuous metric and L²_loc connection.*

*Proof.* Let d ∈ U be as in (GL). Put A = O∩{J_d > K} and B = O∩S(d)∩{J_d ≤ K}. Choose a compact B′ ⊂ B so that μ(A)+μ(B′) > ημ(O). By (P) with S = B′ and t ∈ {0,1}: at t = 0 the integral is ≤ K, so J_{d_n[1]} > K on B′ outside Z_n and for n large. J is lower semicontinuous ([Weak] 4.1), so lim inf μ(A∩{J_{d_n[1]} > K}) ≥ μ(A) by Fatou's lemma. So for large n, d_n[1] ∈ U has J > K on more than ημ(O). This is the weak form (W), and [Weak] 4.2–4.3 finish the proof. ∎

(GL) is a density statement with finite thresholds. It needs only one datum in each open set, and only a fixed fraction of the seeds.

### 5.2 What (GL) contains
| item | weakest form that is sufficient here | status |
|---|---|---|
| final state | each open U in which J ≤ K on most of O contains one d for which a fraction η of O consists of S(d) | OPEN. Convergence for *all* or for an open set of data is not needed. Near Kerr: PREPRINT inputs ([Int] 2.1), and (S_ext) must be checked in their gauges |
| extremal limits | data for which a fraction 1−η of O ends at extremal horizons do not contain an open set | follows from A1 and A2 of [Deg]; both OPEN in vacuum |
| limits with a = 0 | seeds enter {J > K}, or S(d) after a small perturbation | OPEN. Spacelike singularity expected |
| horizon far from timelike infinity (u ≥ u_f) and its end | seeds that end there have J > K, for one datum in each U | OPEN. On the same horizon the lower bound for Ω²χ̂ propagates by (2.2) as long as ∫\|χ̲\|du < ∞. So **(P) extends to every compact piece on which (H) persists.** The transition to other boundary pieces is not covered |
| singularities not behind such a horizon | J > K, for one datum in each U | OPEN (vertex case, ESTABLISHED.md Section 3) |

The fourth row is new information: u_f is needed only for (H). The lower bound does not use |u_f| large.

---

## 6. Strongest theorem and first unproved line

**Strongest unconditional content (given published bounds in the form (H)):** Theorem A with Lemma 4. Solutions that differ by an ingoing pulse of size v_n^{−m} have normalized shear at the Cauchy horizon that differs by an amount between cε and Cε, uniformly in n.

**First unproved line**
- *data inside the hole:* (C), uniform localized solution of the constraints near Kerr's T and Φ. All tools are known. Before it, a full proof of (H) at rate v^{−1−δ} must be written, which [G] and [LS] indicate.
- *Cauchy data:* (E), and in it (S_ext), the far part of the incoming slab.
- *collapse:* (GL).

**What must be true for (E).** The radiation of d must decay like 1/r with derivatives along the incoming slab, and the constants must be polynomial in v_n. An exponential loss e^{cv_n} is acceptable only if 2c < κ̂, because one needs ε_n′²e^{κ̂v_n} → ∞. In addition Lemma 2 needs ε_n′ ≥ v_n^{−m′}; for smaller ε_n′ the energy form of 2.1 is necessary. **So (E) with loss e^{o(v_n)} and the energy form of Theorem A is also sufficient.**

**Next step with the best value:** write (E) for d in the class of one published exterior theorem (Hintz, arXiv:2606.28253, or Szeftel, arXiv:2609.40068). This gives the result near Kerr independently of family 264, and for each large datum that enters that class at a late time.

---

## 7. Prior work

| channel | result |
|---|---|
| arXiv listing, 6 queries ("Kerr Cauchy horizon", interior instability, double null uniqueness, weak null singularities, and others) | known items [DL], [LS], [G], Sbierski, Gurriaran's linear papers. "Covariant definition of Double Null Data and geometric uniqueness" (2301.02722) and "Linear hyperbolic equations in a double null foliation" (2412.01915): I read only the titles. No estimate for the difference of two dynamical interiors found |
| web, 3 queries | nothing beyond the above. "The interior of dynamical vacuum black holes II" is cited as in preparation (2026) |
| openai/math | three Kerr manuscripts of September 2026 (LIT.md 2.2). They CLAIM the near-two-ended-Kerr case, with an exact packet and a comparison for one amplitude. Same mechanism as here |
| GitHub | SRestia/strong-cosmic-censorship (known, contains a two-data comparison with late windows, [Int] Section 8); several linear Λ > 0 repositories, not relevant |
| Zenodo, Physics Commons, Hexagon | one Zenodo query and one web query, no relevant hit; no direct query of the last two. Forward citations by title only |

The search is too short for a priority claim. The mechanism (late pulse and category) is not new. I did not find in the sources that I read: the finite iteration of Lemma 2, the lower bound without |u_f| large, and Proposition D.

## 8. Points for a second reader
1. Lemma 1, steps 3–4: sup bounds of 𝒱^kh for U → v_n^{−σ}, and the change from wave gauge to double null gauge. This is the least complete argument of Section 2.
2. (2.2): cancellation of ω̲ and of χ̂·χ̲̂ in the trace part (2ρ−χ̂·χ̲̂ = −2K−½tr χ tr χ̲).
3. (H) for rate v^{−1−δ}, 0 < δ < 1, and u-integrability of all derivatives of χ̲−χ̲_K.
4. Lemma 3: the gauge part of X₁ is O(1/λ), because v and u are fixed by their values on Σ₀ and on the common cone v = v_n−1.
5. (3.2): the frame E_i and the terms linear in e₄.
6. (C): charges for packets on Σ₀, and the effect of the balancing packets on Lemma 3.
