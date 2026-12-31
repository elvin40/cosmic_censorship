import Mathlib

/-!
# Tier 3 (definitions only): Christoffel array and Riemann tensor in coordinates

These are the coordinate formulas for a metric `g : ℝ^4 → 4 × 4 matrices`. Coordinates are
`x = (v, u, θ1, θ2)`, so `∂_v` has index 0 and `∂_θA` has index `2 + A`.
The file proves only sanity checks (symmetry of the Christoffel array, and that a constant
metric has zero Christoffel array, zero Riemann tensor, and zero `D`) and the Jacobian
determinant bound of an isometry.
It does **not** prove the hypotheses of `HolonomyDatum.Valid`. See LEAN.md.
-/

namespace KerrW1s

open Matrix

/-- A metric in coordinates: a field of `4 × 4` matrices `g_{ij}(x)` on `ℝ^4`. -/
abbrev MetricField := (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ

/-- The coordinate partial derivative `∂_k F`. -/
noncomputable def pd (k : Fin 4) (F : (Fin 4 → ℝ) → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  fderiv ℝ F x (Pi.single k 1)

/-- Christoffel array `Γ^a_{bc} = ½ g^{ad} (∂_b g_{dc} + ∂_c g_{db} - ∂_d g_{bc})`. -/
noncomputable def christoffel (g : MetricField) (a b c : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  1 / 2 * ∑ d, (g x)⁻¹ a d *
    (pd b (fun x => g x d c) x + pd c (fun x => g x d b) x - pd d (fun x => g x b c) x)

/-- Riemann tensor
`R^a_{bcd} = ∂_c Γ^a_{db} - ∂_d Γ^a_{cb} + Γ^a_{ce} Γ^e_{db} - Γ^a_{de} Γ^e_{cb}`,
so that `R(∂_c, ∂_d) ∂_b = R^a_{bcd} ∂_a`. -/
noncomputable def riemann (g : MetricField) (a b c d : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  pd c (christoffel g a d b) x - pd d (christoffel g a c b) x
    + ∑ e, (christoffel g a c e x * christoffel g e d b x
      - christoffel g a d e x * christoffel g e c b x)

/-- The index of `∂_θA` in the coordinates `(v, u, θ1, θ2)`. -/
def θ (A : Fin 2) : Fin 4 := ⟨2 + A, by omega⟩

/-- The curvature component of VERIFY.md Section 3.1:
`D(∂_θA, ∂_θB) = g(R(∂_v, ∂_θA) ∂_v, ∂_θB)`. -/
noncomputable def Dcomp (g : MetricField) (A B : Fin 2) (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, g x (θ B) a * riemann g a 0 0 (θ A) x

/-- The curvature component `D` in the frame coordinates `(u, r v, θ1, θ2)`. In these
coordinates the frame `F0 = ∂_u, F1 = r⁻¹ ∂_v, F2 = ∂_θ1, F3 = ∂_θ2` is the coordinate frame,
`g` is the Gram matrix `G` of VERIFY.md (H1), and `∂_v = r F1`. So
`D(∂_θA, ∂_θB) = g(R(∂_v, ∂_θA) ∂_v, ∂_θB) = r² G_{θB,a} R^a_{1 1 θA}`. -/
noncomputable def DcompFrame (g : MetricField) (r : ℝ) (A B : Fin 2) (x : Fin 4 → ℝ) : ℝ :=
  r ^ 2 * ∑ a, g x (θ B) a * riemann g a 1 1 (θ A) x

/-- The Christoffel array of a symmetric metric is symmetric in the lower indices. -/
theorem christoffel_symm (g : MetricField) (hg : ∀ x, (g x).IsSymm) (a b c : Fin 4)
    (x : Fin 4 → ℝ) : christoffel g a b c x = christoffel g a c b x := by
  unfold christoffel
  have h : ∀ i j, (fun x => g x i j) = fun x => g x j i := by
    intro i j; funext y; exact (hg y).apply j i
  congr 1
  refine Finset.sum_congr rfl fun d _ => ?_
  rw [h b c]; ring

/-- A constant metric has zero Christoffel array. -/
theorem christoffel_const (g0 : Matrix (Fin 4) (Fin 4) ℝ) (a b c : Fin 4) (x : Fin 4 → ℝ) :
    christoffel (fun _ => g0) a b c x = 0 := by
  simp [christoffel, pd]

/-- A constant metric has zero Riemann tensor. -/
theorem riemann_const (g0 : Matrix (Fin 4) (Fin 4) ℝ) (a b c d : Fin 4) (x : Fin 4 → ℝ) :
    riemann (fun _ => g0) a b c d x = 0 := by
  have h : ∀ a b c, christoffel (fun _ => g0) a b c = fun _ => 0 := by
    intro a b c; funext y; exact christoffel_const g0 a b c y
  simp [riemann, h, pd]

/-- A constant metric has `D = 0`. -/
theorem Dcomp_const (g0 : Matrix (Fin 4) (Fin 4) ℝ) (A B : Fin 2) (x : Fin 4 → ℝ) :
    Dcomp (fun _ => g0) A B x = 0 := by
  simp [Dcomp, riemann_const]

/-- **Jacobian of an isometry (VERIFY.md 3.4, Step 3).** If `Jᵀ g~ J = g` (the map with
Jacobian matrix `J` is an isometry from `g` to `g~`), `|det g| ≥ a` and `|det g~| ≤ b`, then
`|det J| ≥ √(a/b)`. With `a = r² C0⁻⁴` (from (3.1)) and `b = B⁴` this is the lower bound
`r / (C0² B²)` for the Jacobian determinant that `change_of_variables_le` needs. -/
theorem abs_det_jacobian_of_isometry {J g gt : Matrix (Fin 4) (Fin 4) ℝ} (h : Jᵀ * gt * J = g)
    {a b : ℝ} (ha : a ≤ |g.det|) (hb : |gt.det| ≤ b) (hb0 : 0 < b) :
    Real.sqrt (a / b) ≤ |J.det| := by
  have hdet : |g.det| = |J.det| ^ 2 * |gt.det| := by
    rw [← h, Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose, abs_mul, abs_mul]; ring
  have h1 : a ≤ |J.det| ^ 2 * b := by
    calc a ≤ |J.det| ^ 2 * |gt.det| := hdet ▸ ha
      _ ≤ |J.det| ^ 2 * b := mul_le_mul_of_nonneg_left hb (sq_nonneg _)
  have h2 : a / b ≤ |J.det| ^ 2 := by rw [div_le_iff₀ hb0]; exact h1
  calc Real.sqrt (a / b) ≤ Real.sqrt (|J.det| ^ 2) := Real.sqrt_le_sqrt h2
    _ = |J.det| := by rw [Real.sqrt_sq (abs_nonneg _)]

/-- **The determinant is bounded by the operator norm:** `|det f| ≤ ‖f‖^n` on an
`n`-dimensional space. This gives `|det g~_c| ≤ B⁴` and `|det G⁻¹| ≤ C0⁴` (Step 3 and the
volume factor (3.1)). -/
theorem abs_det_le_opNorm_pow {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
    (μ : MeasureTheory.Measure E) [μ.IsAddHaarMeasure] (f : E →L[ℝ] E) :
    |f.det| ≤ ‖f‖ ^ Module.finrank ℝ E := by
  have hsub : f '' Metric.closedBall 0 1 ⊆ Metric.closedBall 0 ‖f‖ := by
    rintro _ ⟨x, hx, rfl⟩
    rw [mem_closedBall_zero_iff] at hx ⊢
    calc ‖f x‖ ≤ ‖f‖ * ‖x‖ := f.le_opNorm x
      _ ≤ ‖f‖ * 1 := mul_le_mul_of_nonneg_left hx (norm_nonneg _)
      _ = ‖f‖ := mul_one _
  have h := MeasureTheory.measure_mono (μ := μ) hsub
  rw [MeasureTheory.Measure.addHaar_image_continuousLinearMap,
    MeasureTheory.Measure.addHaar_closedBall' μ 0 (norm_nonneg f)] at h
  have hpos : μ (Metric.closedBall (0 : E) 1) ≠ 0 :=
    (Metric.measure_closedBall_pos μ 0 one_pos).ne'
  have hfin : μ (Metric.closedBall (0 : E) 1) ≠ ⊤ := MeasureTheory.measure_closedBall_lt_top.ne
  have h2 := (ENNReal.mul_le_mul_iff_left hpos hfin).mp h
  exact (ENNReal.ofReal_le_ofReal_iff (by positivity)).mp h2

end KerrW1s
