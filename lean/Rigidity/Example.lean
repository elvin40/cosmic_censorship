import Rigidity.Limit

/-! # The hypotheses `LimitData` are consistent: flat space satisfies them -/

open Set Filter Topology

namespace Rigidity

variable {n : ℕ}

/-- A vector orthogonal to a timelike vector and with nonpositive square is zero. -/
theorem eq_zero_of_orth {u z : V n} (hu : η u u < 0) (hz : η z z ≤ 0) (h : η u z = 0) : z = 0 := by
  simp only [η_apply, ← sq] at hu hz
  rw [η_apply] at h
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i : Fin n => u i.succ)
    fun i => z i.succ
  have hz0 : z 0 = 0 := by
    by_contra hne
    have hzp : 0 < z 0 ^ 2 := by positivity
    have e : ∑ i : Fin n, u i.succ * z i.succ = u 0 * z 0 := by linarith
    rw [e] at hcs
    have hs : 0 ≤ ∑ i : Fin n, u i.succ ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left (show ∑ i : Fin n, z i.succ ^ 2 ≤ z 0 ^ 2 by linarith) hs,
      mul_pos hzp (show 0 < u 0 ^ 2 - ∑ i : Fin n, u i.succ ^ 2 by linarith)]
  have hs : ∑ i : Fin n, z i.succ ^ 2 = 0 :=
    le_antisymm (by rw [hz0] at hz; linarith) (Finset.sum_nonneg fun _ _ => sq_nonneg _)
  funext j
  refine Fin.cases hz0 (fun i => ?_) j
  exact pow_eq_zero_iff two_ne_zero |>.1
    ((Finset.sum_eq_zero_iff_of_nonneg fun _ _ => sq_nonneg _).1 hs i (Finset.mem_univ i))

/-- Equality in the reverse triangle inequality of Minkowski space. -/
theorem equality_flat (x y : V n) (hx : 0 < √(-η x x)) (hw : 0 < √(-η (y - x) (y - x)))
    (h : √(-η x x) + √(-η (y - x) (y - x)) = √(-η y y)) : ∃ s : ℝ, 0 ≤ s ∧ x = s • y := by
  obtain ⟨w, rfl⟩ : ∃ w, y = x + w := ⟨y - x, by abel⟩
  rw [add_sub_cancel_left] at hw h
  have hx' := Real.sqrt_pos.1 hx
  have hw' := Real.sqrt_pos.1 hw
  have hy' := Real.sqrt_pos.1 (h ▸ add_pos hx hw)
  have h2 := congrArg (· ^ 2) h
  simp only [Real.sq_sqrt hy'.le, add_sq, Real.sq_sqrt hx'.le, Real.sq_sqrt hw'.le] at h2
  simp only [map_add, LinearMap.add_apply, η_symm w x] at h2
  have hB : -η x w = √(-η x x) * √(-η w w) := by linarith
  have hB0 : 0 < -η x w := hB ▸ mul_pos hx hw
  have hB2 : (η x w) ^ 2 = η x x * η w w := by
    have := congrArg (· ^ 2) hB
    simp only [mul_pow, Real.sq_sqrt hx'.le, Real.sq_sqrt hw'.le] at this
    linarith
  have hz : η x x • w - η x w • x = 0 := by
    refine eq_zero_of_orth (u := x) (by linarith) (le_of_eq ?_) ?_
    · simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul,
        η_symm w x]
      linear_combination (-(η x x)) * hB2
    · simp only [map_sub, map_smul, smul_eq_mul]; ring
  have hne : η x x + η x w ≠ 0 := by linarith
  refine ⟨η x x / (η x x + η x w), div_nonneg_of_nonpos (by linarith) (by linarith), ?_⟩
  have e : η x x • (x + w) = (η x x + η x w) • x := by
    rw [smul_add, sub_eq_zero.1 hz, add_smul]
  rw [div_eq_inv_mul, mul_smul, e, smul_smul, inv_mul_cancel₀ hne, one_smul]

/-- The Minkowski metric as a constant field of continuous bilinear maps. -/
noncomputable def ηL : V n →L[ℝ] V n →L[ℝ] ℝ :=
  LinearMap.toContinuousLinearMap (LinearMap.toContinuousLinearMap.toLinearMap ∘ₗ η)

theorem ηL_apply (u v : V n) : ηL u v = η u v := rfl

/-- **Consistency.** Flat space with `F = id` satisfies all hypotheses. -/
theorem flat_limitData : LimitData (fun p q : V n => η (q - p) (q - p)) (fun _ => ηL)
    univ univ id where
  isOpen := isOpen_univ
  isClosed := isClosed_univ
  sub := subset_rfl
  symm _ u v := by simp only [ηL_apply, η_symm]
  cont := continuousOn_const
  first p _ a b := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    have ht : t ≠ 0 := (mem_Ioi.1 ht).ne'
    rw [ηL_apply, add_sub_add_left_eq_sub, ← smul_sub]
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
    field_simp
  radial x _ := by simp
  equality x _ y _ h1 h2 h3 := equality_flat x y (by simpa using h1) h2 (by simpa using h3)
  F_zero := rfl
  F_e0 := rfl
  F_mem _ _ := trivial
  length _ _ _ _ _ := rfl

end Rigidity
