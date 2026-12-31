import Mathlib

/-!
# Step 1 of VERIFY.md Section 3.4: frame comparison

`G` is the Gram matrix of the frame `F` at the base point, `gt` is the matrix of the extended
metric in the chart, `M` is the matrix whose columns are the chart components of the frame.
Then `G = Mᵀ gt M`. `U` is the frame column of a unit timelike vector and `M U` is its chart
column. All matrices are operators on a finite-dimensional real inner product space `E`
(`E = ℝ^4` in the application), and `‖·‖` is the operator norm.

The paper bounds the smallest eigenvalue of `K(G,U) = G + 2 (G U)(G U)ᵀ` with the determinant.
Here we use the explicit inverse `K(G,U)⁻¹ = G⁻¹ + 2 U Uᵀ` (Sherman–Morrison). This needs no
determinant and no eigenvalue, and it gives a smaller constant than the paper. The paper
constant `C1` follows from the smaller one.
-/

namespace KerrW1s

open InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- If `S` is symmetric, positive semidefinite and linear, `T` is a right inverse of `S`, and
`‖T v‖ ≤ τ ‖v‖`, then `‖v‖² ≤ τ ⟪v, S v⟫`. (The smallest eigenvalue of `S` is at least
`1/‖S⁻¹‖`.) -/
theorem sq_norm_le_of_right_inverse {S T : E → E} {τ : ℝ} (hτ : 0 ≤ τ)
    (hlin : ∀ (v w : E) (t : ℝ), S (v - t • w) = S v - t • S w)
    (hpos : ∀ v, 0 ≤ ⟪v, S v⟫_ℝ) (hsymm : ∀ v w, ⟪v, S w⟫_ℝ = ⟪S v, w⟫_ℝ)
    (hinv : ∀ v, S (T v) = v) (hT : ∀ v, ‖T v‖ ≤ τ * ‖v‖) (v : E) :
    ‖v‖ ^ 2 ≤ τ * ⟪v, S v⟫_ℝ := by
  have hn : ⟪v, v⟫_ℝ = ‖v‖ ^ 2 := real_inner_self_eq_norm_sq v
  have hcle : ⟪T v, v⟫_ℝ ≤ τ * ‖v‖ ^ 2 := by
    calc ⟪T v, v⟫_ℝ ≤ ‖T v‖ * ‖v‖ := real_inner_le_norm _ _
      _ ≤ τ * ‖v‖ * ‖v‖ := mul_le_mul_of_nonneg_right (hT v) (norm_nonneg _)
      _ = τ * ‖v‖ ^ 2 := by ring
  have hquad : ∀ t : ℝ, 0 ≤ ⟪v, S v⟫_ℝ - 2 * t * ‖v‖ ^ 2 + t ^ 2 * ⟪T v, v⟫_ℝ := by
    intro t
    have h := hpos (v - t • T v)
    have h2 : ⟪T v, S v⟫_ℝ = ‖v‖ ^ 2 := by rw [hsymm, hinv, hn]
    have e : ⟪v - t • T v, S (v - t • T v)⟫_ℝ
        = ⟪v, S v⟫_ℝ - 2 * t * ‖v‖ ^ 2 + t ^ 2 * ⟪T v, v⟫_ℝ := by
      rw [hlin, hinv]
      simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
        h2, hn]
      ring
    rw [e] at h; exact h
  rcases eq_or_lt_of_le hτ with h0 | hpos'
  · have hTv : T v = 0 := by
      have := hT v
      rw [← h0, zero_mul] at this
      exact norm_le_zero_iff.mp this
    have hS0 : S 0 = 0 := by
      have := hlin 0 0 1
      simpa using this
    have hv : v = 0 := by rw [← hinv v, hTv, hS0]
    rw [hv]; simp
  · have h := hquad (1 / τ)
    have hτne : τ ≠ 0 := hpos'.ne'
    have h3 : (1 / τ) ^ 2 * ⟪T v, v⟫_ℝ ≤ (1 / τ) * ‖v‖ ^ 2 := by
      calc (1 / τ) ^ 2 * ⟪T v, v⟫_ℝ ≤ (1 / τ) ^ 2 * (τ * ‖v‖ ^ 2) :=
            mul_le_mul_of_nonneg_left hcle (sq_nonneg _)
        _ = (1 / τ) * ‖v‖ ^ 2 := by field_simp
    have h4 : (1 / τ) * ‖v‖ ^ 2 ≤ ⟪v, S v⟫_ℝ := by linarith
    calc ‖v‖ ^ 2 = τ * ((1 / τ) * ‖v‖ ^ 2) := by field_simp
      _ ≤ τ * ⟪v, S v⟫_ℝ := mul_le_mul_of_nonneg_left h4 hpos'.le

/-- The quadratic form of `K(G,U) = G + 2 (G U)(G U)ᵀ`. -/
def qK (G : E →L[ℝ] E) (U v : E) : ℝ := ⟪v, G v⟫_ℝ + 2 * ⟪U, G v⟫_ℝ ^ 2

/-- `K(G,U)` is positive semidefinite when `G` is nonnegative on the `G`-orthogonal complement
of the unit timelike vector `U`. This is the computation `-a² + g(Z,Z) + 2a²` of Step 1. -/
theorem qK_nonneg {G : E →L[ℝ] E} {U : E} (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (hU : ⟪U, G U⟫_ℝ = -1) (hLor : ∀ Z, ⟪U, G Z⟫_ℝ = 0 → 0 ≤ ⟪Z, G Z⟫_ℝ) (v : E) :
    0 ≤ qK G U v := by
  have h1 : ⟪v, G U⟫_ℝ = ⟪U, G v⟫_ℝ := by rw [hGs, real_inner_comm]
  have hZ : ⟪U, G (v + ⟪U, G v⟫_ℝ • U)⟫_ℝ = 0 := by
    rw [map_add, map_smul, inner_add_right, real_inner_smul_right, hU]; ring
  have h := hLor _ hZ
  have e : ⟪v + ⟪U, G v⟫_ℝ • U, G (v + ⟪U, G v⟫_ℝ • U)⟫_ℝ
      = ⟪v, G v⟫_ℝ + ⟪U, G v⟫_ℝ ^ 2 := by
    simp only [map_add, map_smul, inner_add_left, inner_add_right, real_inner_smul_left,
      real_inner_smul_right, hU, h1]
    ring
  rw [e] at h
  unfold qK
  nlinarith [sq_nonneg ⟪U, G v⟫_ℝ]

/-- Lower bound for `K(G,U)`: `‖v‖² ≤ (‖G⁻¹‖ + 2‖U‖²) qK G U v`. The proof uses the explicit
inverse `K(G,U)⁻¹ = G⁻¹ + 2 U Uᵀ`. -/
theorem qK_lower {G Ginv : E →L[ℝ] E} {U : E} (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v) (hU : ⟪U, G U⟫_ℝ = -1)
    (hpos : ∀ v, 0 ≤ qK G U v) (v : E) :
    ‖v‖ ^ 2 ≤ (‖Ginv‖ + 2 * ‖U‖ ^ 2) * qK G U v := by
  have h1 : ∀ w, ⟪w, G U⟫_ℝ = ⟪U, G w⟫_ℝ := fun w => by rw [hGs, real_inner_comm]
  have h1' : ∀ w, ⟪G U, w⟫_ℝ = ⟪U, G w⟫_ℝ := fun w => by rw [← hGs]
  -- the operators `K = G + 2 (G U)(G U)ᵀ` and `T = G⁻¹ + 2 U Uᵀ`
  let K : E → E := fun w => G w + (2 * ⟪U, G w⟫_ℝ) • G U
  let T : E → E := fun w => Ginv w + (2 * ⟪U, w⟫_ℝ) • U
  have hq : ∀ w, ⟪w, K w⟫_ℝ = qK G U w := by
    intro w
    simp only [K, inner_add_right, real_inner_smul_right, h1 w]
    unfold qK; ring
  have hlin : ∀ (v w : E) (t : ℝ), K (v - t • w) = K v - t • K w := by
    intro v w t
    simp only [K, map_sub, map_smul, inner_sub_right, real_inner_smul_right]
    module
  have hKs : ∀ v w, ⟪v, K w⟫_ℝ = ⟪K v, w⟫_ℝ := by
    intro v w
    simp only [K, inner_add_right, inner_add_left, real_inner_smul_right, real_inner_smul_left,
      h1 v, h1' w, ← hGs v w]
    ring
  have hKT : ∀ w, K (T w) = w := by
    intro w
    simp only [K, T, map_add, map_smul, hGinv, inner_add_right, real_inner_smul_right, hU]
    module
  have hTn : ∀ w, ‖T w‖ ≤ (‖Ginv‖ + 2 * ‖U‖ ^ 2) * ‖w‖ := by
    intro w
    calc ‖Ginv w + (2 * ⟪U, w⟫_ℝ) • U‖ ≤ ‖Ginv w‖ + ‖(2 * ⟪U, w⟫_ℝ) • U‖ := norm_add_le _ _
      _ ≤ ‖Ginv‖ * ‖w‖ + 2 * (‖U‖ * ‖w‖) * ‖U‖ := by
          refine add_le_add (Ginv.le_opNorm w) ?_
          rw [norm_smul, Real.norm_eq_abs, abs_mul, abs_two]
          have := abs_real_inner_le_norm U w
          gcongr
      _ = (‖Ginv‖ + 2 * ‖U‖ ^ 2) * ‖w‖ := by ring
  have h := sq_norm_le_of_right_inverse (S := K) (T := T) (by positivity) hlin
    (fun w => by rw [hq]; exact hpos w) hKs hKT hTn v
  rw [hq] at h
  exact h

/-- Upper bound for `K(G,U)`: `qK G U v ≤ (‖G‖ + 2‖G‖²‖U‖²) ‖v‖²`. -/
theorem qK_upper (G : E →L[ℝ] E) (U v : E) :
    qK G U v ≤ (‖G‖ + 2 * (‖G‖ * ‖U‖) ^ 2) * ‖v‖ ^ 2 := by
  have h1 : ⟪v, G v⟫_ℝ ≤ ‖G‖ * ‖v‖ ^ 2 := by
    calc ⟪v, G v⟫_ℝ ≤ ‖v‖ * ‖G v‖ := real_inner_le_norm _ _
      _ ≤ ‖v‖ * (‖G‖ * ‖v‖) := mul_le_mul_of_nonneg_left (G.le_opNorm v) (norm_nonneg _)
      _ = ‖G‖ * ‖v‖ ^ 2 := by ring
  have h2 : |⟪U, G v⟫_ℝ| ≤ ‖G‖ * ‖U‖ * ‖v‖ := by
    calc |⟪U, G v⟫_ℝ| ≤ ‖U‖ * ‖G v‖ := abs_real_inner_le_norm _ _
      _ ≤ ‖U‖ * (‖G‖ * ‖v‖) := mul_le_mul_of_nonneg_left (G.le_opNorm v) (norm_nonneg _)
      _ = ‖G‖ * ‖U‖ * ‖v‖ := by ring
  have h3 : ⟪U, G v⟫_ℝ ^ 2 ≤ (‖G‖ * ‖U‖ * ‖v‖) ^ 2 := by
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) h2 2
  unfold qK
  nlinarith

variable [FiniteDimensional ℝ E]

/-- **Frame comparison, sharp form (VERIFY.md 3.4, Step 1).**

Hypotheses, with their meaning:
* `hGs`, `hgts`: `G` and `gt` are symmetric.
* `hGinv`, `hGinv'`, `hgtinv`: `Ginv`, `gtinv` are the inverses of `G`, `gt`.
* `hGram`: `G = Mᵀ gt M`.
* `hU`: `U` is unit timelike, `g(U,U) = -1`.
* `hLor`: `G` is nonnegative on the `G`-orthogonal complement of `U`. For a nondegenerate `G`
  with a timelike vector this is the Lorentzian signature (see `isLorentzian_orthogonal_nonneg`).

Conclusion: `‖M v‖² ≤ (‖gt⁻¹‖ + 2‖M U‖²)(‖G‖ + 2‖G‖²‖U‖²) ‖v‖²` and
`‖v‖² ≤ (‖G⁻¹‖ + 2‖U‖²)(‖gt‖ + 2‖gt‖²‖M U‖²) ‖M v‖²`. -/
theorem frame_comparison_sharp {G Ginv gt gtinv M : E →L[ℝ] E} {U : E}
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ) (hgts : ∀ v w, ⟪v, gt w⟫_ℝ = ⟪gt v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v) (hGinv' : ∀ v, Ginv (G v) = v)
    (hgtinv : ∀ v, gt (gtinv v) = v)
    (hGram : ∀ v w, ⟪v, G w⟫_ℝ = ⟪M v, gt (M w)⟫_ℝ)
    (hU : ⟪U, G U⟫_ℝ = -1) (hLor : ∀ Z, ⟪U, G Z⟫_ℝ = 0 → 0 ≤ ⟪Z, G Z⟫_ℝ) :
    Function.Bijective M ∧
    (∀ v, ‖M v‖ ^ 2 ≤ (‖gtinv‖ + 2 * ‖M U‖ ^ 2) * (‖G‖ + 2 * (‖G‖ * ‖U‖) ^ 2) * ‖v‖ ^ 2) ∧
    (∀ v, ‖v‖ ^ 2 ≤ (‖Ginv‖ + 2 * ‖U‖ ^ 2) * (‖gt‖ + 2 * (‖gt‖ * ‖M U‖) ^ 2) * ‖M v‖ ^ 2) := by
  have hq : ∀ v, qK gt (M U) (M v) = qK G U v := by
    intro v; unfold qK; rw [← hGram, ← hGram]
  have hinj : Function.Injective M := by
    refine (injective_iff_map_eq_zero M).mpr fun v hv => ?_
    have h1 : G v = 0 := by
      apply ext_inner_left ℝ
      intro w
      rw [hGram, hv]; simp
    have := hGinv' v
    rw [h1, map_zero] at this
    exact this.symm
  have hsurj : Function.Surjective M :=
    LinearMap.surjective_of_injective (f := (M : E →ₗ[ℝ] E)) hinj
  have hposG := qK_nonneg hGs hU hLor
  have hposgt : ∀ w, 0 ≤ qK gt (M U) w := by
    intro w
    obtain ⟨v, hv⟩ := hsurj w
    have hv' : M v = w := hv
    rw [← hv', hq]; exact hposG v
  have hUt : ⟪M U, gt (M U)⟫_ℝ = -1 := by rw [← hGram, hU]
  refine ⟨⟨hinj, hsurj⟩, fun v => ?_, fun v => ?_⟩
  · have h1 := qK_lower hgts hgtinv hUt hposgt (M v)
    rw [hq] at h1
    have h2 := qK_upper G U v
    calc ‖M v‖ ^ 2 ≤ (‖gtinv‖ + 2 * ‖M U‖ ^ 2) * qK G U v := h1
      _ ≤ (‖gtinv‖ + 2 * ‖M U‖ ^ 2) * ((‖G‖ + 2 * (‖G‖ * ‖U‖) ^ 2) * ‖v‖ ^ 2) :=
          mul_le_mul_of_nonneg_left h2 (by positivity)
      _ = _ := by ring
  · have h1 := qK_lower hGs hGinv hU hposG v
    have h2 := qK_upper gt (M U) (M v)
    rw [hq] at h2
    calc ‖v‖ ^ 2 ≤ (‖Ginv‖ + 2 * ‖U‖ ^ 2) * qK G U v := h1
      _ ≤ (‖Ginv‖ + 2 * ‖U‖ ^ 2) * ((‖gt‖ + 2 * (‖gt‖ * ‖M U‖) ^ 2) * ‖M v‖ ^ 2) :=
          mul_le_mul_of_nonneg_left h2 (by positivity)
      _ = _ := by ring

/-- The square of the constant `C1` of VERIFY.md Section 3.1. -/
noncomputable def C1sq (C0 B : ℝ) : ℝ :=
  max ((C0 + 2 * C0 ^ 4) * B ^ 4 * (B + 2 * B ^ 4) ^ 3)
    ((B + 2 * B ^ 4) * C0 ^ 4 * (C0 + 2 * C0 ^ 4) ^ 3)

/-- The constant `C1` of VERIFY.md Section 3.1. -/
noncomputable def C1 (C0 B : ℝ) : ℝ := Real.sqrt (C1sq C0 B)

private lemma aux_const {x : ℝ} (hx : 1 ≤ x) : x + 2 * x ^ 2 ≤ x ^ 4 * (x + 2 * x ^ 4) ^ 3 := by
  have h2 : x ^ 2 ≤ x ^ 4 := pow_le_pow_right₀ hx (by norm_num)
  have h4 : (1:ℝ) ≤ x ^ 4 := one_le_pow₀ hx
  have hy : 1 ≤ x + 2 * x ^ 4 := by nlinarith
  have h3 : x + 2 * x ^ 4 ≤ (x + 2 * x ^ 4) ^ 3 := by
    calc x + 2 * x ^ 4 = (x + 2 * x ^ 4) ^ 1 := (pow_one _).symm
      _ ≤ (x + 2 * x ^ 4) ^ 3 := pow_le_pow_right₀ hy (by norm_num)
  calc x + 2 * x ^ 2 ≤ x + 2 * x ^ 4 := by linarith
    _ ≤ (x + 2 * x ^ 4) ^ 3 := h3
    _ = 1 * (x + 2 * x ^ 4) ^ 3 := (one_mul _).symm
    _ ≤ x ^ 4 * (x + 2 * x ^ 4) ^ 3 := mul_le_mul_of_nonneg_right h4 (by positivity)

theorem one_le_C1sq {C0 B : ℝ} (hC0 : 1 ≤ C0) (hB : 1 ≤ B) : 1 ≤ C1sq C0 B := by
  refine le_max_of_le_left ?_
  have h1 : (1:ℝ) ≤ C0 + 2 * C0 ^ 4 := by nlinarith [one_le_pow₀ hC0 (n := 4)]
  have h2 : (1:ℝ) ≤ B ^ 4 := one_le_pow₀ hB
  have h3 : (1:ℝ) ≤ (B + 2 * B ^ 4) ^ 3 := one_le_pow₀ (by nlinarith)
  calc (1:ℝ) = 1 * 1 * 1 := by norm_num
    _ ≤ (C0 + 2 * C0 ^ 4) * B ^ 4 * (B + 2 * B ^ 4) ^ 3 := by gcongr

theorem one_le_C1 {C0 B : ℝ} (hC0 : 1 ≤ C0) (hB : 1 ≤ B) : 1 ≤ C1 C0 B := by
  unfold C1
  rw [show (1:ℝ) = Real.sqrt 1 by simp]
  exact Real.sqrt_le_sqrt (one_le_C1sq hC0 hB)

/-- **Frame comparison with the constant of the paper (VERIFY.md 3.4, Step 1).**

In addition to the hypotheses of `frame_comparison_sharp`: `C0, B ≥ 1`,
`‖G‖, ‖G⁻¹‖, ‖U‖ ≤ C0` (H1, H3) and `‖gt‖, ‖gt⁻¹‖, ‖M U‖ ≤ B` (H2 and the good set of H3).

Conclusion: `‖M‖ ≤ C1`, and `M` has a two-sided inverse `Minv` with `‖Minv‖ ≤ C1`. -/
theorem frame_comparison {G Ginv gt gtinv M : E →L[ℝ] E} {U : E} {C0 B : ℝ}
    (hC0 : 1 ≤ C0) (hB : 1 ≤ B)
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ) (hgts : ∀ v w, ⟪v, gt w⟫_ℝ = ⟪gt v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v) (hGinv' : ∀ v, Ginv (G v) = v)
    (hgtinv : ∀ v, gt (gtinv v) = v)
    (hGram : ∀ v w, ⟪v, G w⟫_ℝ = ⟪M v, gt (M w)⟫_ℝ)
    (hU : ⟪U, G U⟫_ℝ = -1) (hLor : ∀ Z, ⟪U, G Z⟫_ℝ = 0 → 0 ≤ ⟪Z, G Z⟫_ℝ)
    (bG : ‖G‖ ≤ C0) (bGinv : ‖Ginv‖ ≤ C0) (bU : ‖U‖ ≤ C0)
    (bgt : ‖gt‖ ≤ B) (bgtinv : ‖gtinv‖ ≤ B) (bMU : ‖M U‖ ≤ B) :
    ‖M‖ ≤ C1 C0 B ∧ ∃ Minv : E →L[ℝ] E, Minv * M = 1 ∧ M * Minv = 1 ∧ ‖Minv‖ ≤ C1 C0 B := by
  obtain ⟨hbij, hup, hlow⟩ :=
    frame_comparison_sharp hGs hgts hGinv hGinv' hgtinv hGram hU hLor
  have hC0' : (0:ℝ) ≤ C0 := by linarith
  have hB' : (0:ℝ) ≤ B := by linarith
  -- the sharp constants are below the constants of the paper
  have k1 : (‖gtinv‖ + 2 * ‖M U‖ ^ 2) * (‖G‖ + 2 * (‖G‖ * ‖U‖) ^ 2) ≤ C1sq C0 B := by
    refine le_trans ?_ (le_max_left _ _)
    have e1 : ‖gtinv‖ + 2 * ‖M U‖ ^ 2 ≤ B + 2 * B ^ 2 := by gcongr
    have e2 : ‖G‖ + 2 * (‖G‖ * ‖U‖) ^ 2 ≤ C0 + 2 * C0 ^ 4 := by
      have : (‖G‖ * ‖U‖) ^ 2 ≤ (C0 * C0) ^ 2 := by gcongr
      nlinarith
    calc _ ≤ (B + 2 * B ^ 2) * (C0 + 2 * C0 ^ 4) := by gcongr
      _ ≤ B ^ 4 * (B + 2 * B ^ 4) ^ 3 * (C0 + 2 * C0 ^ 4) :=
          mul_le_mul_of_nonneg_right (aux_const hB) (by positivity)
      _ = _ := by ring
  have k2 : (‖Ginv‖ + 2 * ‖U‖ ^ 2) * (‖gt‖ + 2 * (‖gt‖ * ‖M U‖) ^ 2) ≤ C1sq C0 B := by
    refine le_trans ?_ (le_max_right _ _)
    have e1 : ‖Ginv‖ + 2 * ‖U‖ ^ 2 ≤ C0 + 2 * C0 ^ 2 := by gcongr
    have e2 : ‖gt‖ + 2 * (‖gt‖ * ‖M U‖) ^ 2 ≤ B + 2 * B ^ 4 := by
      have : (‖gt‖ * ‖M U‖) ^ 2 ≤ (B * B) ^ 2 := by gcongr
      nlinarith
    calc _ ≤ (C0 + 2 * C0 ^ 2) * (B + 2 * B ^ 4) := by gcongr
      _ ≤ C0 ^ 4 * (C0 + 2 * C0 ^ 4) ^ 3 * (B + 2 * B ^ 4) :=
          mul_le_mul_of_nonneg_right (aux_const hC0) (by positivity)
      _ = _ := by ring
  have hC1 : 0 ≤ C1 C0 B := Real.sqrt_nonneg _
  have hsq : C1 C0 B ^ 2 = C1sq C0 B :=
    Real.sq_sqrt (le_trans zero_le_one (one_le_C1sq hC0 hB))
  have bound : ∀ {a b : ℝ}, 0 ≤ a → 0 ≤ b → a ^ 2 ≤ C1sq C0 B * b ^ 2 → a ≤ C1 C0 B * b := by
    intro a b ha hb h
    rw [← hsq, ← mul_pow] at h
    exact (pow_le_pow_iff_left₀ ha (mul_nonneg hC1 hb) (by norm_num)).mp h
  have hMle : ∀ v, ‖M v‖ ≤ C1 C0 B * ‖v‖ := fun v =>
    bound (norm_nonneg _) (norm_nonneg _)
      ((hup v).trans (mul_le_mul_of_nonneg_right k1 (sq_nonneg _)))
  have hvle : ∀ v, ‖v‖ ≤ C1 C0 B * ‖M v‖ := fun v =>
    bound (norm_nonneg _) (norm_nonneg _)
      ((hlow v).trans (mul_le_mul_of_nonneg_right k2 (sq_nonneg _)))
  refine ⟨ContinuousLinearMap.opNorm_le_bound _ hC1 hMle, ?_⟩
  let e : E ≃L[ℝ] E := (LinearEquiv.ofBijective (M : E →ₗ[ℝ] E) hbij).toContinuousLinearEquiv
  have he : ∀ v, e v = M v := fun v => rfl
  refine ⟨(e.symm : E →L[ℝ] E), ?_, ?_, ?_⟩
  · ext v
    show e.symm (M v) = v
    rw [← he, e.symm_apply_apply]
  · ext v
    show M (e.symm v) = v
    rw [← he, e.apply_symm_apply]
  · refine ContinuousLinearMap.opNorm_le_bound _ hC1 fun w => ?_
    have := hvle (e.symm w)
    rw [← he, e.apply_symm_apply] at this
    exact this

/-! ### The hypothesis `hLor` holds for Lorentzian metrics -/

/-- The Minkowski form on `ℝ^4`. -/
def mink (x z : Fin 4 → ℝ) : ℝ := -(x 0 * z 0) + x 1 * z 1 + x 2 * z 2 + x 3 * z 3

/-- In Minkowski space, a vector orthogonal to a unit timelike vector is not timelike. -/
theorem mink_orthogonal_nonneg {x z : Fin 4 → ℝ} (hx : mink x x = -1) (hxz : mink x z = 0) :
    0 ≤ mink z z := by
  unfold mink at *
  have h0 : x 0 * z 0 = x 1 * z 1 + x 2 * z 2 + x 3 * z 3 := by linarith
  have hx0 : x 0 ^ 2 = 1 + x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 := by nlinarith
  -- Cauchy–Schwarz as the Lagrange identity
  have cs : (x 1 * z 1 + x 2 * z 2 + x 3 * z 3) ^ 2
      ≤ (x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2) * (z 1 ^ 2 + z 2 ^ 2 + z 3 ^ 2) := by
    nlinarith [sq_nonneg (x 1 * z 2 - x 2 * z 1), sq_nonneg (x 1 * z 3 - x 3 * z 1),
      sq_nonneg (x 2 * z 3 - x 3 * z 2)]
  have h1 : x 0 ^ 2 * z 0 ^ 2 ≤ (x 0 ^ 2 - 1) * (z 1 ^ 2 + z 2 ^ 2 + z 3 ^ 2) := by
    have : x 0 ^ 2 * z 0 ^ 2 = (x 1 * z 1 + x 2 * z 2 + x 3 * z 3) ^ 2 := by
      rw [← h0]; ring
    rw [this]
    have : x 0 ^ 2 - 1 = x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 := by linarith
    rw [this]; exact cs
  have hpos : 0 < x 0 ^ 2 := by nlinarith [sq_nonneg (x 1), sq_nonneg (x 2), sq_nonneg (x 3)]
  have h2 : x 0 ^ 2 * z 0 ^ 2 ≤ x 0 ^ 2 * (z 1 ^ 2 + z 2 ^ 2 + z 3 ^ 2) := by
    nlinarith [sq_nonneg (z 1), sq_nonneg (z 2), sq_nonneg (z 3)]
  have h3 : z 0 ^ 2 ≤ z 1 ^ 2 + z 2 ^ 2 + z 3 ^ 2 := le_of_mul_le_mul_left h2 hpos
  nlinarith

/-- A symmetric form is Lorentzian if it is the Minkowski form in some linear coordinates `A`. -/
def IsLorentzian (G : E →L[ℝ] E) : Prop :=
  ∃ A : E →ₗ[ℝ] (Fin 4 → ℝ), ∀ v w, ⟪v, G w⟫_ℝ = mink (A v) (A w)

omit [FiniteDimensional ℝ E] in
/-- The hypothesis `hLor` of `frame_comparison` holds for every Lorentzian `G` and every unit
timelike `U`. So `hLor` is satisfied in the application. -/
theorem isLorentzian_orthogonal_nonneg {G : E →L[ℝ] E} {U : E} (hG : IsLorentzian G)
    (hU : ⟪U, G U⟫_ℝ = -1) : ∀ Z, ⟪U, G Z⟫_ℝ = 0 → 0 ≤ ⟪Z, G Z⟫_ℝ := by
  obtain ⟨A, hA⟩ := hG
  intro Z hZ
  rw [hA] at hU hZ ⊢
  exact mink_orthogonal_nonneg hU hZ

end KerrW1s
