import Flrw.PerturbedTorus

/-! # Polarized Gowdy metrics on `(0,∞) × T³` -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- **Polarized Gowdy metrics on `T³`.** `P` and `λ` have period `L₀` in `θ`. The orbits have periods `L₁`, `L₂`. Let the
asymptotic bounds hold near each angle, with asymptotic velocity `v(θ) ≠ ±1` for all `θ`. Then in a continuous
extension of `(0,∞) × T³` no point outside `(0,∞) × T³` is a limit of points with `t → 0`. The bounds are
hypotheses; the field equations are not used. -/
theorem no_big_bang_point_gowdy_torus {P lam : ℝ → ℝ → ℝ} {v : ℝ → ℝ} {L : Fin 3 → ℝ} (hL : ∀ j, 0 < L j)
    (hP : ∀ t θ, P t (θ + L 0) = P t θ) (hlam : ∀ t θ, lam t (θ + L 0) = lam t θ)
    (h : ∀ θ₀, ∃ T > 0, ∃ ρ > 0, ∃ B ≥ 0, ∃ k ≥ 0, GowdyAsym P lam θ₀ T ρ B k v) (hv : ∀ θ, v θ ≠ 1 ∧ v θ ≠ -1)
    (E : TorusChart L (Ioi 0) (gowdy P lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  refine no_big_bang_point_torus hL (fun k z => ?_) (fun z _ w hw => ?_) subset_rfl one_pos (fun t ht => ht.1)
    (fun x₀ => ?_) E hq hqW
  · have e0 : (z + lat L k) 0 = z 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
    have e1 : (z + lat L k) 1 = z 1 + k 0 * L 0 := rfl
    have p1 : P (z 0) (z 1 + k 0 * L 0) = P (z 0) (z 1) := (show Function.Periodic (P (z 0)) (L 0) from hP _).int_mul _ _
    have p2 : lam (z 0) (z 1 + k 0 * L 0) = lam (z 0) (z 1) :=
      (show Function.Periodic (lam (z 0)) (L 0) from hlam _).int_mul _ _
    simp only [gowdy, dmet, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, e0, e1, p1, p2]
  · rw [gowdy, dmet_self, hw, mul_zero]
    have := Finset.sum_nonneg fun (j : Fin 3) (_ : j ∈ Finset.univ) => sq_nonneg
      ((![fun z : V 3 => z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)),
        fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2),
        fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))] j) z * w j.succ)
    linarith
  · obtain ⟨T, hT, ρ, hρ, B, hB, k, hk, hA⟩ := h (x₀ 0)
    exact kasnerNear_gowdy hT hρ hB hk hA (hv _).1 (hv _).2

/-- The exact solutions on the torus: exponents smaller than `1`, at least one negative. -/
theorem no_big_bang_point_kas_torus {n : ℕ} {p : Fin n → ℝ} (h1 : ∀ i, p i < 1) (hneg : ∃ i, p i < 0) {L : Fin n → ℝ}
    (hL : ∀ j, 0 < L j) (E : TorusChart L (Ioi 0) (kas p)) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  obtain ⟨i, hi⟩ := hneg
  obtain ⟨K⟩ := kasnerOn_kas h1 hi
  refine no_big_bang_point_torus (I := Ioi 0) hL (fun k z => ?_) (fun z hz => K.spacelike z hz) subset_rfl one_pos (fun t ht => ht.1)
    (fun x₀ => ⟨1, one_pos, 1, one_pos, cyl_sub_pos _ _ _, ⟨K.mono (cyl_sub_pos _ _ _)⟩⟩) E hq hqW
  have e0 : (z + lat L k) 0 = z 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
  simp only [kas, e0]

end Flrw.Gen
