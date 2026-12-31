# Lean: Sobolev spaces on the torus, product and commutator estimates, and the energy inequality (2026-12-30)

Source: INTERIOR_PROOF_V2.md 1.2, 1.5, 2.3, 5.2.3, 5.5.1; LEAN_SPECTRAL.md section 4. Code: `lean/Sobolev/`.

## 1. Result

- 1.1 `lake build Sobolev` succeeds: 12 files, 3,209 lines. No `sorry`, no `native_decide`, no new axiom. `Audit.lean` prints 23 theorems; each uses only `propext`, `Classical.choice`, `Quot.sound`. Output: `lean/Sobolev/build.log`.
- 1.2 **All four analytic hypotheses of `Spectral.EnergyHyp` (`energy₁`, `energy₂`, `prod₁`, `prod₂`) are now theorems** for a class of quasilinear wave systems on the torus 𝕋^d (`Coef.Hyp.energyHyp`). The class is defined by conditions on the coefficients (4.2).
- 1.3 **So (5.4), (5.5), (5.8) hold on the torus** (`Coef.Hyp.estimates`), if one assumes `FlowHyp`: local existence, and the bound (2.5) at the top level k.
- 1.4 Proved on the way: H^s is an algebra for s > d/2, the general product estimate, the commutator estimate, H^s ⊂ C⁰, Rellich's theorem, integration by parts, and the energy inequality with variable coefficients.
- 1.5 *Not proved in Lean:* that the reduced Einstein–scalar system satisfies the conditions on the coefficients; local existence; (2.5) at level k; the step from the ball B to the torus; (3.6), (5.3), (5.9).
- 1.6 *Plain meaning.* The analytic step "energy inequality plus products give the quadratic and difference estimates" no longer rests on assumed inequalities. It rests on existence of solutions and on properties of the coefficients. The microlocal estimates, which are the main risk, are not touched.

## 2. Files

| file | lines | content |
|---|---|---|
| `Weight.lean` | 178 | w(n) = (1+\|n\|²)^{1/2} on ℤ^d, Peetre's inequality, Σw^{−2ρ} < ∞ for 2ρ > d, the basic ℓ² convolution estimate |
| `Space.lean` | 271 | `H d E s`, Fourier multipliers, bilinear operators with a kernel |
| `Product.lean` | 310 | embeddings, ∂_i, Λ^r, products, commutators, Rellich |
| `Inner.lean` | 144 | L² pairing, symmetry of multiplication, integration by parts, Leibniz rule |
| `EnergyCore.lean` | 251 | the energy identity at a fixed time, Grönwall |
| `EnergyTime.lean` | 473 | `energy_ineq`: the energy inequality on [0,T] |
| `State.lean` | 250 | states (U,∂_tU), estimates for the operator at each level |
| `QuasiLinear.lean` | 419 | the quasilinear system, `EnergyHyp` as a theorem, (5.4), (5.5), (5.8) |
| `Realize.lean` | 347 | from coefficients to functions; coercivity from pointwise ellipticity |
| `Example.lean` | 200 | `EnergyHyp` for (∂_t−νΣ∂_i)²u = (1+\|u\|²)Δu, every real ν |
| `KleinGordon.lean` | 320 | `FlowHyp` for ∂_t²u = Δu−u, with the explicit solution |
| `Audit.lean` | 46 | axiom check, link to `Interior.LevelHyp` |

One entry `Sobolev` was added to `lakefile.toml`. No other library was changed. `QuasiLinear` imports `Spectral.Energy`; `Audit` imports `Interior.Levels`.

## 3. The library

### 3.1 Setting
- 3.1.1 The torus is (ℝ/ℤ)^d, d arbitrary, s real, values in a normed or Hilbert space E over ℂ. An element is the ℓ² sequence w(n)^s û(n). So H^s is a Hilbert space without further proof.
- 3.1.2 This is not only a sequence model. `Realize.lean` proves for s > d/2: `ev u x` = Σû(n)e^{2πin·x} is a continuous function; `mul` is the pointwise product; `D i` is the partial derivative; `coef` are Mathlib's Fourier coefficients; each continuous f with Σ(1+|n|²)^s|f̂(n)|² < ∞ is in the image; the pairing of H⁰ is the L² integral.

### 3.2 Theorems

| task | theorem | statement |
|---|---|---|
| 2(a) | `norm_ev_le` | sup\|u\| ≤ C‖u‖_s, s > d/2 |
| 2(b), 2(c) | `norm_mul_le` | **‖uv‖_{s₀} ≤ C‖u‖_{s₁}‖v‖_{s₂} for 0 ≤ s₀ ≤ s₁,s₂ and s₁+s₂−s₀ > d/2** |
| | `PA.algebra`, `PA.two_level`, `PA.shifted` | the cases H^s·H^s ⊂ H^s; H^j·H^s ⊂ H^j; H^j·H^{k−2} ⊂ H^{j−1} for 1 ≤ j ≤ k−1 |
| 2(d) | `emb_compact`, `J_compact` | H^s ⊂ H^t compact for t < s; the same for states |
| 4 | `Lam_mul_D` with `norm_bil_le` | ‖Λ^r(a∂_iv)−aΛ^r∂_iv‖_{L²} ≤ C‖a‖_σ‖v‖_r for 1 ≤ r ≤ σ, σ > d/2+1 |
| 4 | `energy_ineq` | see 4.1 |

The product M(u,v) can be any bounded bilinear map M: E×F → G. So matrix coefficients are included.

### 3.3 Proof idea
All product and commutator estimates follow from one lemma. If the kernel is at most φ(m)+φ(n−m) with φ = w^{−ρ}, 2ρ > d, then Cauchy–Schwarz in m gives the ℓ² bound. Young's inequality is not needed. The commutator is a bilinear operator with the kernel (w(m+l)^r−w(l)^r)·2πi l_i, and it satisfies the same condition.

### 3.4 What Mathlib had and lacked
- Had: Fourier series on 𝕋^d (`UnitAddTorus`: orthonormal basis, Parseval, uniform convergence for summable coefficients), ℓ^p spaces, lattice sums, compact operators, Grönwall's inequality, differentiation of series.
- Had, not used: Bessel-potential spaces on ℝⁿ. They have no product or commutator estimates and no Rellich theorem.
- Lacked: Sobolev spaces on the torus, H^s algebra, commutators, Rellich, Parseval for vector-valued functions, energy estimates.

## 4. The energy inequality and the connection

### 4.1 `energy_ineq`
Let ∂_tu = v and (∂_t−X·∂)²u = Σg_ij∂_i∂_ju+Φ, up to lower-order terms, on [0,T]×𝕋^d.
- *Coefficients:* g_ij = g_ji and X_i are real, bounded by M in H^σ with their time derivatives, σ > d/2+1. The form g is coercive.
- *Solution:* (u,v) ∈ H^{κ+2}×H^{κ+1}; the equation holds with time derivatives in H^{κ+1}×H^κ; 1 ≤ r ≤ κ ≤ σ.
- *Source:* ‖Φ‖_r ≤ L(‖u‖_{r+1}+‖v‖_r)+m.
- *Conclusion:* ‖u(t)‖²_{r+1}+‖v(t)‖²_r ≤ C(‖u(0)‖²_{r+1}+‖v(0)‖²_r+m²). C depends only on d, E, σ, r, T, M, L, and the coercivity constant.
- For a Lorentz metric with lapse N, shift X, spatial metric γ: g_ij = N²γ^{ij}.

The solution has one derivative more than the norm in the estimate. So no regularization is needed. This is the situation of `energy₁` and `energy₂`: the solutions are in X^k, the norms are those of X^{k−1} and X^{k−2}.

### 4.2 Conditions on the coefficients (`Coef.Hyp`)
Put κ = k−2, with κ ≥ 2 and κ > d/2. For d = 3 this is k ≥ 4. The system is
 (∂_t−X(t,U)·∂)²U = Σg_ij(t,U)∂_i∂_jU+Σa_i∂_iU+b∂_tU+eU, with X·X∂²U and 2X·∂∂_tU written with frozen coefficients.
- g_ij, X_i: maps [0,T]×(ball of H^{k−1}) → H^{k−1}, real-valued, g symmetric and coercive, differentiable in (t,U) with bounded derivative.
- a_i, b, e: maps [0,T]×(ball of X^{k−1}) → H^{k−2}, bounded and Lipschitz, matrix-valued. They may contain ∂U.
- Coercivity follows from pointwise ellipticity (`coercive_of_pointwise`).

### 4.3 Which hypotheses are discharged

| hypothesis | status |
|---|---|
| `EnergyHyp`: all fields | theorem on 𝕋^d, from `Coef.Hyp` |
| `FlowHyp`: existence, `nl_bound` = (2.5) at level k | still assumed. Proved for ∂_t²u = Δu−u |
| `Reduced`: `quad`, `cont`; `Reduced₂`: `diff2` | theorem on 𝕋^d, from `Coef.Hyp` and `FlowHyp` |
| `Interior.LevelHyp.compact` (Rellich) | theorem on 𝕋^d (`J_compact`, `levelHyp_compact`); the states are real Hilbert spaces |

### 4.4 Adapters that are missing
- 4.4.1 *Ball to torus.* `Interior` uses spaces on B or on 𝕋³. The Lean theorems are for 𝕋^d. To apply them on B one needs the extension operator and finite speed of propagation.
- 4.4.2 *Side length.* The text uses a torus of side about 12; Lean uses side 1. A change of scale changes only constants.
- 4.4.3 *Real values.* E is a complex space here. Real unknowns are a closed real subspace. Coefficients must be real for all small U, for example functions of Re U.

## 5. Check of `energy₁`

- 5.1 **`energy₁` in its present form is correct, and it is the right hypothesis.** It is now a theorem for the class in 4.2.
- 5.2 *What is used from "V is a solution":* only its first component, ∂_tV₁ = V₂. With ‖V‖_k ≤ ε this bounds the time derivative of g(t,V₁) in H^{k−1}. The second equation for V is not used. For arbitrary V(t) this bound is missing, as the previous author wrote.
- 5.3 *Agreement with the text.* It is the linear energy estimate used in 2.3 for (2.6) with j = k−1, and in 5.2.3. The text uses the source in L¹ in time; Lean uses its supremum. This is weaker but sufficient.
- 5.4 *Regularity.* `energy₁` is stated for W in X^k and estimates X^{k−1}. It does not contain (2.5) at level k. There the solution has no spare derivative, and a regularization or the existence theorem is needed.

## 6. Findings on the text and on this work

- 6.1 *∂_τ is not time-like (error in my first version, corrected).* My first theorem assumed that the coefficients of ∂_i∂_jU, after division by the coefficient of ∂_τ², form a coercive matrix. This is true only where ∂_τ is time-like. By 1.1.4 of the text ∂_τ is null at ξ = 1 and space-like for ξ > 1, and B contains such points. So that theorem did not apply to the system of the text. The present version uses the unit normal of the slices, as the text does. Only N²γ^{ij} must be coercive. `Example.lean` includes the case of a space-like ∂_t (large ν).
- 6.2 *k ≥ 4 is sufficient for (H16) = (5.8).* The text (5.5.1) says that H^{k−3} is an algebra for k ≥ 5. The proof needs only H^{k−1}·H^{k−3} ⊂ H^{k−3} and H^{k−2}·H^{k−3} ⊂ H^{k−3}, which hold for k ≥ 4 in dimension 3. Theorem 3 needs k ≥ 5 for other reasons, so nothing changes there.
- 6.3 *Coefficients at level k−1 are sufficient.* For the estimates at levels k−1 and k−2, g and X are needed only in H^{k−1}, not in H^k.
- 6.4 No step of 2.3 (for j ≤ k−1), 5.2.3, or 5.5.1 fails.

## 7. What remains

Sizes are my judgment. Times are for me, at the measured rate of section 8 (about 3,200 lines in 51 minutes, builds included).

| item | lines | time |
|---|---|---|
| 7.1 `Coef.Hyp` for the reduced Einstein–scalar system: inverse metric, lapse, and shift as differentiable maps of the algebra H^{k−1} (Neumann series), polynomials in ∂U, smooth background as an element of H^{k−1} | 500–1,000 without the derivation of the equations | 10–20 min |
| 7.2 (2.5) at level k as an a priori estimate for smoother solutions: `energy_ineq` with r = k−1, coefficients in H^k | 200–400 | 5–10 min |
| 7.3 local existence, linear and quasilinear (Galerkin or Picard iteration, continuation, solution in C(X^k)) | 3,000–6,000 | 1–2 h; low confidence, no measured rate for existence proofs |
| 7.4 ball and extension: Sobolev spaces on B, extension operator, finite speed of propagation | 2,000–4,000 | 0.5–1.5 h; low confidence |
| 7.5 (3.6), (5.3), (5.9): defect measures, transport, computed rates | not estimated | unchanged, the main risk |

7.1 and 7.2 are the natural next steps. 7.3 then removes `FlowHyp`.

## 8. Cost

- 8.1 Size: 3,209 lines. This includes about 400 lines of the first energy theorem that were replaced (6.1).
- 8.2 Clock time: 51 minutes, including reading and builds.
- 8.4 About 45 checks of single files or full builds. Checks with errors, counted from my session:

| file | checks with errors | cause |
|---|---|---|
| Weight | 3 | names; small tactic errors |
| Space | 2 | names; proof arguments not inferred |
| Product | 2 | names; one timeout |
| Inner | 1 | one argument name |
| EnergyCore | 0 | – |
| EnergyTime | 3 (first version), 0 (final version) | one looping `simp`; proof arguments |
| State | 1 | one timeout |
| QuasiLinear | 5, then 1 after the change | norms seen as seminorms; proof arguments not inferred; one timeout |
| Realize | 3 | timeouts; order of factors under the integral |
| Example | 1 | proof arguments |
| KleinGordon | 3, then 1 after the change | elaboration; instances |
| Audit | 2 | no real inner product instance on H^s; added |

- 8.5 *Hard points.* (a) The choice of the representation, so that one lemma covers products and commutators. (b) The energy with a shift (6.1): products h·X·∂q need associativity of multiplication on L², and ∂_iq_j = ∂_jq_i. (c) Exponents such as (κ−1)+1 are equal to κ but not the same term; all maps carry a proof of the inequality between exponents. (d) No step needed a new mathematical idea.

## 9. How to check

1. Read `H`, `coef`, `ev_mul`, `hasDerivAt_ev` (do the definitions mean what they should?).
2. Read `Coef`, `Coef.Hyp`, `Coef.op`, `Coef.Solves` in `QuasiLinear.lean`. **Check on paper that the reduced system (2.1), (2.2), extended to the torus, has this form.** This is the point where a mismatch would matter.
3. Read the statement of `energy_ineq`.
4. Run `LEAN_NUM_THREADS=2 lake build Sobolev`.
