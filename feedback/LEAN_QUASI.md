# Lean: the reduced Einstein–scalar system and `Coef.Hyp` (2026-12-30, incomplete)

Source: INTERIOR_PROOF_V3.md Sections 1.5, 2, 5; LEAN_SOBOLEV.md. Code: `lean/Quasi/`.

## 1. Result

- 1.1 **Work stopped early.**
- 1.2 **Goal 1 (paper check) is done. The reduced system (2.1), (2.2) on the torus has the form `Coef.op` and satisfies `Coef.Hyp`** for k ≥ 4, d = 3, on a small ball, with the choices in 2.3. No condition of `Coef.Hyp` fails. This is a paper argument, not a Lean proof.
- 1.3 Goal 2 is partly written. The general theorem is written, but its last build had one error. I changed that line and did not build again. The Einstein–scalar instance is not written.
- 1.4 Goals 3 and 4 are not started in Lean. Section 4 has a paper argument for goal 3.
- 1.5 *Plain meaning.* The mismatch that LEAN_SOBOLEV.md asked about does not occur. **No new main theorem is confirmed by Lean.**

## 2. Paper check

### 2.1 The form
Notation: ĝ = ĝ₁+h, G = ĝ^{-1}, 𝒟_c h = e^{2Λτ}∇¹_c(e^{−2Λτ}h) = ∂_c h+Z_c h, where Z_c has no derivative. With R¹ the curvature of g₁, in the convention R^p_{αjβ} = ∂_jΓ^p_{αβ}−∂_βΓ^p_{αj}+Γ^p_{jf}Γ^f_{αβ}−Γ^p_{βf}Γ^f_{αj}, −2(Ric−∇_{(a}V_{b)}) is

 G^{αβ}𝒟_α𝒟_βh_{ab} + ½G^{αβ}G^{pq}(𝒟_ah_{pα}𝒟_bh_{qβ}+2𝒟_αh_{bp}𝒟_qh_{aβ}−2𝒟_αh_{bp}𝒟_βh_{aq}−2𝒟_bh_{pα}𝒟_βh_{aq}−2𝒟_ah_{pα}𝒟_βh_{bq}) − G^{αβ}(ĝ_{ap}R^p_{αbβ}+ĝ_{bp}R^p_{αaβ}).

- (2.1) says that this plus 4∂_aφ∂_bφ is 0. All terms have weight 0 in e^{Λτ}. After multiplication by e^{−2Λτ}, (2.2) is G^{αβ}∇¹_α∇¹_β(φ₁+ϕ) = 0.
- I took the identity from memory (Shi, DeTurck flow). I tested it numerically in dimension 4 for one random pair of metrics with random first and second derivatives at a point: error 1.2·10⁻¹⁴, size of the terms 7.8. With the opposite sign of the curvature term the error is 17.
- So the system is G^{cd}(z,h)∂_c∂_dU + F(z,U,∂U) = 0, with one scalar matrix G for all components and F of degree ≤ 2 in ∂U.
- Division by −G^{ττ} gives ∂_τ²U = Σ(g_ij−X_iX_j)∂_i∂_jU+2ΣX_i∂_i∂_τU+F/(−G^{ττ}), with ν = (−G^{ττ})^{-1} = N², X_i = νG^{τi}, g_ij = νG^{ij}+X_iX_j = N²γ^{ij}. This is `Coef.op`.

### 2.2 The conditions

| condition | holds because |
|---|---|
| g_ij, X_i in H^{k−1}, differentiable in (t,U), bounded | the background is smooth on [0,T]×𝕋; inversion is smooth in a Banach algebra, and H^{k−1} acts on itself by bounded operators |
| real, symmetric | true for real symmetric h; see 2.3.1 |
| `g_coer` | the slices are space-like and the interpolation keeps γ positive. The constant at U = 0 is halved on a small ball |
| a_i, b, e in H^{k−2}, bounded, Lipschitz on X^{k−1} | F = e·U+Σa_i∂_iU+b∂_τU; the coefficients are (smooth in z,U)·(1 or U or ∂U), and H^{k−2} is an algebra for k ≥ 4 |
| linearization at 0 is (2.3), (2.4) | the coefficients at U = 0 are F_U(z,0,0) and F_{∂U}(z,0,0); so S is the flow of op(t,0) |

### 2.3 Choices that are needed
- 2.3.1 *Real part and symmetry.* The unknown space in Lean is complex. Use G(Re h), with h replaced by its symmetric part. Real symmetric solutions do not change.
- 2.3.2 *F must vanish at U = 0.* At h = 0 the curvature term and 4∂φ₁∂φ₁ cancel by the background equation. In the factor e one must use G−G₁ = −G·h·G₁, so that each remaining term contains h.
- 2.3.3 *Cutoff.* F must be the function computed from g₁, times the cutoff. **It must not be computed from the interpolated metric.** That metric need not solve the Einstein–scalar equations for ξ₂′ < |x| < ξ₃, so U = 0 would in general not be a solution. The text ("the other coefficients are multiplied by the same cutoff") does it correctly. It should state the reason.
- 2.3.4 *Side length.* x = ℓy changes g_ij to g_ij/ℓ² and X_i to X_i/ℓ. Only constants change.
- 2.3.5 The step from B to the torus (extension operator, finite speed of propagation) is outside `Coef.Hyp` and is still not in Lean.

## 3. State of the Lean code

| file | lines | state |
|---|---|---|
| `Basic.lean` | 211 | **builds.** `Adm` (C¹ near [0,T]×{0}), `Adm.unif_fin` (uniform bounds on a small ball), closure under sums and products, `ev_inj` (an element of H^s is determined by its values) |
| `Wave.lean` | 230 | **not confirmed.** The last build had one elaboration error, in the field `g_real` of `coefHyp` (a name clash). I changed the line; not rebuilt. The build reported no error in the other statements |
| `Metric.lean` | 142 | **never compiled.** The inverse metric as a C¹ map, by inversion in the algebra of bounded operators; its symmetry and reality |

- 3.1 `Wave.Hyp.coefHyp` (in the file, not confirmed): for ΣG^{cd}(t,U)∂_c∂_dU+Σa_c(t,U,∂U)∂_cU+e(t,U,∂U)U = 0, if the coefficients are C¹ at U = 0, G is real and symmetric near U = 0, −G^{00} is invertible, and the spatial metric of the background is positive definite, then `Coef.Hyp` holds for all small ε.
- 3.2 `Wave.op_eq` (in the file, not confirmed): `Coef.op` for these coefficients is the original equation solved for ∂_t²U.
- 3.3 The files contain no `sorry`, no `native_decide`, and no axiom. `Audit.lean` does not exist, so the axioms are not checked.
- 3.4 One entry `Quasi` was added to `lakefile.toml`. **The root file `lean/Quasi.lean` does not exist yet, so `lake build Quasi` fails.** Use `lake build Quasi.Wave`. No existing library file was changed.

## 4. Goal 3 on paper: (2.5) at level k

- 4.1 *`Coef.Hyp` alone is not sufficient at level k.* The source must be bounded in H^{k−1}, but `Coef.Hyp` gives a_i, b, e only in H^{k−2}. **Extra condition:** for states in a small ball of X^k, a_i, b, e take values in H^{k−1} with a uniform bound. The reduced system satisfies it, since ∂U ∈ H^{k−1} there.
- 4.2 *g, X in H^{k−1} are sufficient.* `energy_ineq` allows r = κ = σ = k−1: it needs 1 ≤ r ≤ σ and σ > d/2+1.
- 4.3 *One derivative is missing.* `energy_ineq` then needs a solution in X^{k+1}. Proposed repair for solutions in C([0,T];X^k): apply S_N with symbol N/(N+w). The commutators [S_N,g]∂ are bounded on H^{k−1} uniformly in N and tend to 0 strongly. The values (g(t),U(t)) form a compact set, so the errors tend to 0 uniformly in t. In the limit ‖U(t)‖_k ≤ C‖U(0)‖_k as long as U stays in the ball, and continuity in t closes the argument for small data. Not checked in Lean.

## 5. Findings on the text

- 5.1 I found no false statement in 2.1, 2.3, 5.2.3, or 5.5.1.
- 5.2 The proof of (2.5) at level k (2.3) does not mention the regularization of 4.3. It is standard, but one line should say it.
- 5.3 (2.5) and (2.6) are stated for j ≥ 1. The Lean energy inequality covers only j ≥ 2 (r = j−1 ≥ 1). The case j = 1 needs a separate L² estimate.
- 5.4 *For the existence proof (goal 4).* `Coef.Solves` asks for the time derivative at every t in the norm of H^{k−2}. A solution that is only bounded in X^k, for example a weak limit of Galerkin solutions, does not give this directly. Plan for solutions that are continuous in X^k.

## 6. What remains

- 6.1 Build `Wave.lean` and `Metric.lean`, and repair errors.
- 6.2 Write the Einstein–scalar instance with the formula in 2.1 and the choices in 2.3.
- 6.3 Prove (2.5) at level k by 4.3.
- 6.4 Existence. Not started.
- 6.5 Add `Quasi.lean` and `Audit.lean`.

## 8. Cost

Line counts are in section 3.
