import Mathlib

/-!
# Step 5 of VERIFY.md Section 3.4: the frame connection

Pointwise linear algebra for the Levi-Civita connection in a frame of commuting fields.
`G` is the Gram matrix at a point, `T a = ∂_a G` its derivative in the frame direction `a`,
`A a` the connection matrix in the direction `a`.

* `koszul_bound`, `koszul_bound_C2`: `|A(W)| ≤ C2 Q²` with the universal constant `C2 = 3√2`.
* `lc_unique`: a torsion-free metric connection is unique (pointwise form).
* `frame_transformation_law`: the pointwise form of identity (3.5),
  `D²φ(a,b) = M A(a) b - Γ~(M a)(M b)` for an isometry `φ` with Jacobian matrix `M`.
-/

namespace KerrW1s

open InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Koszul bound.** `hK` is Koszul's formula for commuting frame fields,
`G(A(a) y, z) = ½ (∂_a G(y,z) + ∂_y G(a,z) - ∂_z G(a,y))`.
`hT` bounds the derivative of `G` along the rescaled frame directions `r F_i`:
`‖∂_{r y} G‖ ≤ q ‖y‖`. Then for `W = r V`: `‖A(W) y‖ ≤ (3/2) ‖G⁻¹‖ q ‖V‖ ‖y‖`.
The factor `r` of `W` is moved to the derivative in each of the three Koszul terms; this is
the cancellation of `r⁻¹` in Step 5. -/
theorem koszul_bound {G Ginv : E →L[ℝ] E} {T : E →L[ℝ] E →L[ℝ] E} {A : E → E → E} {r q : ℝ}
    (hGinv : ∀ v, Ginv (G v) = v)
    (hK : ∀ a y z, ⟪z, G (A a y)⟫_ℝ
      = 1 / 2 * (⟪z, T a y⟫_ℝ + ⟪z, T y a⟫_ℝ - ⟪a, T z y⟫_ℝ))
    (hT : ∀ y, ‖T (r • y)‖ ≤ q * ‖y‖) (V y : E) :
    ‖A (r • V) y‖ ≤ 3 / 2 * ‖Ginv‖ * q * ‖V‖ * ‖y‖ := by
  have hq : 0 ≤ q * ‖V‖ * ‖y‖ := by
    have h1 : 0 ≤ q * ‖V‖ := (norm_nonneg _).trans (hT V)
    exact mul_nonneg h1 (norm_nonneg _)
  have key : ∀ z, |⟪z, G (A (r • V) y)⟫_ℝ| ≤ 3 / 2 * (q * ‖V‖ * ‖y‖) * ‖z‖ := by
    intro z
    have b1 : |⟪z, T (r • V) y⟫_ℝ| ≤ (q * ‖V‖ * ‖y‖) * ‖z‖ := by
      calc |⟪z, T (r • V) y⟫_ℝ| ≤ ‖z‖ * ‖T (r • V) y‖ := abs_real_inner_le_norm _ _
        _ ≤ ‖z‖ * (q * ‖V‖ * ‖y‖) := by
            refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
            exact ((T (r • V)).le_opNorm y).trans
              (mul_le_mul_of_nonneg_right (hT V) (norm_nonneg _))
        _ = _ := by ring
    have b2 : |⟪z, T y (r • V)⟫_ℝ| ≤ (q * ‖V‖ * ‖y‖) * ‖z‖ := by
      have e : ⟪z, T y (r • V)⟫_ℝ = ⟪z, T (r • y) V⟫_ℝ := by
        rw [map_smul, real_inner_smul_right, map_smul, smul_apply, real_inner_smul_right]
      rw [e]
      calc |⟪z, T (r • y) V⟫_ℝ| ≤ ‖z‖ * ‖T (r • y) V‖ := abs_real_inner_le_norm _ _
        _ ≤ ‖z‖ * (q * ‖y‖ * ‖V‖) := by
            refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
            exact ((T (r • y)).le_opNorm V).trans
              (mul_le_mul_of_nonneg_right (hT y) (norm_nonneg _))
        _ = _ := by ring
    have b3 : |⟪r • V, T z y⟫_ℝ| ≤ (q * ‖V‖ * ‖y‖) * ‖z‖ := by
      have e : ⟪r • V, T z y⟫_ℝ = ⟪V, T (r • z) y⟫_ℝ := by
        rw [real_inner_smul_left, map_smul, smul_apply, real_inner_smul_right]
      rw [e]
      calc |⟪V, T (r • z) y⟫_ℝ| ≤ ‖V‖ * ‖T (r • z) y‖ := abs_real_inner_le_norm _ _
        _ ≤ ‖V‖ * (q * ‖z‖ * ‖y‖) := by
            refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
            exact ((T (r • z)).le_opNorm y).trans
              (mul_le_mul_of_nonneg_right (hT z) (norm_nonneg _))
        _ = _ := by ring
    rw [hK]
    rw [abs_le] at b1 b2 b3 ⊢
    constructor <;> linarith [b1.1, b1.2, b2.1, b2.2, b3.1, b3.2]
  set g := G (A (r • V) y) with hg
  have hgn : ‖g‖ ≤ 3 / 2 * (q * ‖V‖ * ‖y‖) := by
    have h := key g
    rw [real_inner_self_eq_norm_sq, abs_of_nonneg (sq_nonneg _)] at h
    by_cases h0 : ‖g‖ = 0
    · rw [h0]; positivity
    · have hpos : 0 < ‖g‖ := lt_of_le_of_ne (norm_nonneg _) (Ne.symm h0)
      have : ‖g‖ * ‖g‖ ≤ 3 / 2 * (q * ‖V‖ * ‖y‖) * ‖g‖ := by rw [← pow_two]; exact h
      exact le_of_mul_le_mul_right this hpos
  calc ‖A (r • V) y‖ = ‖Ginv g‖ := by rw [hg, hGinv]
    _ ≤ ‖Ginv‖ * ‖g‖ := Ginv.le_opNorm g
    _ ≤ ‖Ginv‖ * (3 / 2 * (q * ‖V‖ * ‖y‖)) := mul_le_mul_of_nonneg_left hgn (norm_nonneg _)
    _ = _ := by ring

/-- **The constant `C2` of Lemma 3.2 is universal: `C2 = 3√2`.** With `‖G⁻¹‖ ≤ C0 ≤ Q`,
`‖∂_{r y} G‖ ≤ 2 Q ‖y‖` (from (H1): each coordinate derivative of `G` is bounded by `Q`, and
the coefficients of `r F_i` are at most 1) and `‖V‖ ≤ √2`:
`‖A(r V) y‖ ≤ 3√2 Q² ‖y‖`. -/
theorem koszul_bound_C2 {G Ginv : E →L[ℝ] E} {T : E →L[ℝ] E →L[ℝ] E} {A : E → E → E}
    {r C0 Q : ℝ} (hGinv : ∀ v, Ginv (G v) = v)
    (hK : ∀ a y z, ⟪z, G (A a y)⟫_ℝ
      = 1 / 2 * (⟪z, T a y⟫_ℝ + ⟪z, T y a⟫_ℝ - ⟪a, T z y⟫_ℝ))
    (hT : ∀ y, ‖T (r • y)‖ ≤ 2 * Q * ‖y‖) (hC0 : ‖Ginv‖ ≤ C0) (hQ : C0 ≤ Q) (hQ0 : 0 ≤ Q)
    {V : E} (hV : ‖V‖ ≤ Real.sqrt 2) (y : E) :
    ‖A (r • V) y‖ ≤ 3 * Real.sqrt 2 * Q ^ 2 * ‖y‖ := by
  have h := koszul_bound hGinv hK hT V y
  have h1 : ‖Ginv‖ ≤ Q := hC0.trans hQ
  have hs : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg _
  calc ‖A (r • V) y‖ ≤ 3 / 2 * ‖Ginv‖ * (2 * Q) * ‖V‖ * ‖y‖ := h
    _ ≤ 3 / 2 * Q * (2 * Q) * Real.sqrt 2 * ‖y‖ := by
        have hy := norm_nonneg y
        have hv := norm_nonneg V
        have hg := norm_nonneg Ginv
        gcongr
    _ = _ := by ring

/-- **The bound `|A| ≤ N l C2 Q²` of the loop equations, with `C2 = 3√2`.** On a loop of
size `s ≤ N l` the frame velocity is `(s r) V` with `‖V‖ ≤ √2`, and the connection matrix
along the loop is `Aop ((s r) V)`. -/
theorem loop_connection_bound {G Ginv : E →L[ℝ] E} {T Aop : E →L[ℝ] E →L[ℝ] E}
    {r C0 Q s N l : ℝ} (hGinv : ∀ v, Ginv (G v) = v)
    (hK : ∀ a y z, ⟪z, G (Aop a y)⟫_ℝ
      = 1 / 2 * (⟪z, T a y⟫_ℝ + ⟪z, T y a⟫_ℝ - ⟪a, T z y⟫_ℝ))
    (hT : ∀ y, ‖T (r • y)‖ ≤ 2 * Q * ‖y‖) (hC0 : ‖Ginv‖ ≤ C0) (hQ : C0 ≤ Q) (hQ0 : 0 ≤ Q)
    {V : E} (hV : ‖V‖ ≤ Real.sqrt 2) (hs : 0 ≤ s) (hsN : s ≤ N * l) :
    ‖Aop ((s * r) • V)‖ ≤ N * l * (3 * Real.sqrt 2) * Q ^ 2 := by
  have h1 : ‖Aop (r • V)‖ ≤ 3 * Real.sqrt 2 * Q ^ 2 :=
    ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun y =>
      koszul_bound_C2 (A := fun a y => Aop a y) hGinv hK hT hC0 hQ hQ0 hV y
  have e : Aop ((s * r) • V) = s • Aop (r • V) := by rw [mul_smul, map_smul]
  rw [e, norm_smul, Real.norm_of_nonneg hs]
  have h2 : (0:ℝ) ≤ 3 * Real.sqrt 2 * Q ^ 2 := by positivity
  calc s * ‖Aop (r • V)‖ ≤ (N * l) * (3 * Real.sqrt 2 * Q ^ 2) :=
        mul_le_mul hsN h1 (norm_nonneg _) (hs.trans hsN)
    _ = _ := by ring

/-- **Uniqueness of the Levi-Civita connection (pointwise).** If the difference `Δ` of two
connections is symmetric (both torsion-free) and `G`-skew (both metric), then `Δ = 0`. -/
theorem lc_unique {G Ginv : E →L[ℝ] E} (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v) {Δ : E → E → E} (hsym : ∀ a b, Δ a b = Δ b a)
    (hskew : ∀ a y z, ⟪Δ a y, G z⟫_ℝ + ⟪y, G (Δ a z)⟫_ℝ = 0) (a b : E) : Δ a b = 0 := by
  have hsw : ∀ x y, ⟪x, G y⟫_ℝ = ⟪y, G x⟫_ℝ := fun x y => by rw [hGs, real_inner_comm]
  have hc : ∀ a y z, ⟪Δ a y, G z⟫_ℝ = -⟪Δ a z, G y⟫_ℝ := by
    intro a y z
    have := hskew a y z
    rw [hsw y] at this
    linarith
  have hzero : ∀ z, ⟪Δ a b, G z⟫_ℝ = 0 := by
    intro z
    have e1 := hc a b z
    have e2 := hc z a b
    have e3 := hc b z a
    rw [hsym a z] at e1
    rw [hsym z b] at e2
    rw [hsym b a] at e3
    linarith
  have h := hzero (Ginv (Δ a b))
  rw [hGinv, real_inner_self_eq_norm_sq] at h
  exact norm_eq_zero.mp (pow_eq_zero_iff (two_ne_zero)|>.mp h)

/-- **Identity (3.5), pointwise form.** `φ` is an isometry from the frame coordinates to the
chart, `M = Dφ` its Jacobian matrix at the point (columns = chart components of the frame),
`S = D²φ`. `A0` is the frame connection, `Γt` the chart Christoffel array, `G1 a = ∂_a G`,
`gt1 c = ∂_c g~`. Hypotheses: `G = Mᵀ g~ M` (`hGram`) and its derivative (`dGram`); both
connections are torsion-free and metric (`t0`, `c0`, `hΓt`, `ct`); `S` is symmetric. Then
`S a b = M (A0 a b) - Γt (M a) (M b)`. Along a path with frame velocity `f` this is
`M' = M A(f) - Γ~(M f) M`. -/
theorem frame_transformation_law {G Ginv gt M Minv : E →L[ℝ] E} {A0 Γt S : E → E → E}
    {G1 gt1 : E → E →L[ℝ] E}
    (hGs : ∀ v w, ⟪v, G w⟫_ℝ = ⟪G v, w⟫_ℝ)
    (hGinv : ∀ v, G (Ginv v) = v)
    (hM : ∀ v, M (Minv v) = v)
    (hGram : ∀ v w, ⟪v, G w⟫_ℝ = ⟪M v, gt (M w)⟫_ℝ)
    (hS : ∀ a b, S a b = S b a) (hΓt : ∀ c u, Γt c u = Γt u c) (t0 : ∀ a b, A0 a b = A0 b a)
    (c0 : ∀ a v w, ⟪v, G1 a w⟫_ℝ = ⟪A0 a v, G w⟫_ℝ + ⟪v, G (A0 a w)⟫_ℝ)
    (ct : ∀ c u w, ⟪u, gt1 c w⟫_ℝ = ⟪Γt c u, gt w⟫_ℝ + ⟪u, gt (Γt c w)⟫_ℝ)
    (dGram : ∀ a y z, ⟪y, G1 a z⟫_ℝ = ⟪S a y, gt (M z)⟫_ℝ + ⟪M y, gt (S a z)⟫_ℝ
      + ⟪M y, gt1 (M a) (M z)⟫_ℝ) (a b : E) :
    S a b = M (A0 a b) - Γt (M a) (M b) := by
  set Δ : E → E → E := fun a b => A0 a b - Minv (S a b + Γt (M a) (M b)) with hΔ
  have hsym : ∀ a b, Δ a b = Δ b a := by
    intro a b
    simp only [hΔ]
    rw [t0 a b, hS a b, hΓt (M a) (M b)]
  have hskew : ∀ a y z, ⟪Δ a y, G z⟫_ℝ + ⟪y, G (Δ a z)⟫_ℝ = 0 := by
    intro a y z
    have e1 : ⟪Minv (S a y + Γt (M a) (M y)), G z⟫_ℝ
        = ⟪S a y, gt (M z)⟫_ℝ + ⟪Γt (M a) (M y), gt (M z)⟫_ℝ := by
      rw [hGram, hM, inner_add_left]
    have e2 : ⟪y, G (Minv (S a z + Γt (M a) (M z)))⟫_ℝ
        = ⟪M y, gt (S a z)⟫_ℝ + ⟪M y, gt (Γt (M a) (M z))⟫_ℝ := by
      rw [hGram, hM, map_add, inner_add_right]
    simp only [hΔ, map_sub, inner_sub_left, inner_sub_right]
    rw [e1, e2]
    linarith [c0 a y z, dGram a y z, ct (M a) (M y) (M z)]
  have h := lc_unique hGs hGinv hsym hskew a b
  simp only [hΔ] at h
  have h2 : A0 a b = Minv (S a b + Γt (M a) (M b)) := sub_eq_zero.mp h
  rw [h2, hM]; abel

end KerrW1s
