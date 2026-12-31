import Interior.Theorems

/-! # The hypotheses are consistent

A nonlinear example on `ℝ × ℝ`: `F(p,q) = (2p + q², q/8)`, `r = 1/2`. It satisfies every hypothesis,
so the theorems are not vacuous. (It is only a consistency test, not a model of the PDE.) -/

namespace Interior.Example

noncomputable def D : System (ℝ × ℝ) ℝ where
  low := normSeminorm ℝ (ℝ × ℝ)
  F u := (2 * u.1 + u.2 ^ 2, u.2 / 8)
  S := (2 : ℝ) • LinearMap.fst ℝ ℝ ℝ |>.prod ((1 / 8 : ℝ) • LinearMap.snd ℝ ℝ ℝ)
  M := Set.univ
  Pr := LinearMap.id
  Psi := id
  e := LinearMap.inl ℝ ℝ ℝ
  P := LinearMap.fst ℝ ℝ ℝ

lemma low_eq (u : ℝ × ℝ) : D.low u = max |u.1| |u.2| := rfl
lemma nrm (u : ℝ × ℝ) : ‖u‖ = max |u.1| |u.2| := rfl
lemma S_eq (u : ℝ × ℝ) : D.S u = (2 * u.1, 1 / 8 * u.2) := rfl
lemma F_eq (u : ℝ × ℝ) : D.F u = (2 * u.1 + u.2 ^ 2, u.2 / 8) := rfl

lemma sq_diff {a b : ℝ} : |a ^ 2 - b ^ 2| ≤ (|a| + |b|) * |a - b| := by
  rw [sq_sub_sq, abs_mul]; exact mul_le_mul_of_nonneg_right (abs_add_le a b) (abs_nonneg _)

lemma low_diff (u u' : ℝ × ℝ) (h : ‖u‖ ≤ 1) (h' : ‖u'‖ ≤ 1) :
    ‖D.F u - D.F u'‖ ≤ 4 * ‖u - u'‖ := by
  obtain ⟨p, q⟩ := u
  obtain ⟨p', q'⟩ := u'
  simp only [nrm, max_le_iff] at h h'
  have h1 := le_max_left |p - p'| |q - q'|
  have h2 := le_max_right |p - p'| |q - q'|
  have h3 := sq_diff (a := q) (b := q')
  have h4 : (|q| + |q'|) * |q - q'| ≤ 2 * |q - q'| :=
    mul_le_mul_of_nonneg_right (by linarith [h.2, h'.2]) (abs_nonneg _)
  simp only [nrm, F_eq, Prod.mk_sub_mk]
  refine max_le ?_ ?_
  · have : 2 * p + q ^ 2 - (2 * p' + q' ^ 2) = 2 * (p - p') + (q ^ 2 - q' ^ 2) := by ring
    rw [this]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_two]; linarith
  · rw [← sub_div, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 8)]
    linarith [abs_nonneg (q - q')]

lemma contr (z : ℝ × ℝ) : D.low (D.S (z - D.e (D.P z))) ≤ 1 / 2 / 4 * D.low z := by
  have h2 := le_max_right |z.1| |z.2|
  have h1 : D.S (z - D.e (D.P z)) = (0, 1 / 8 * z.2) := by
    simp [D]
  rw [h1, low_eq, low_eq]
  simp only [abs_zero, abs_mul]
  rw [abs_of_pos (by norm_num : (0 : ℝ) < 1 / 8)]
  exact max_le (by positivity) (by linarith)

lemma expa (p : ℝ) : 4 * (1 / 2) * D.low (D.e p) ≤ D.low (D.S (D.e p)) := by
  have h1 : D.S (D.e p) = (2 * p, 0) := by simp [D]
  have h2 : D.e p = (p, 0) := rfl
  rw [h1, h2, low_eq, low_eq]
  simp only [abs_zero, abs_mul, abs_two]
  rw [max_eq_left (abs_nonneg p), max_eq_left (by positivity)]
  linarith

lemma S_le (u : ℝ × ℝ) : D.low (D.S u) ≤ 4 * D.low u := by
  have h1 := le_max_left |u.1| |u.2|
  have h2 := le_max_right |u.1| |u.2|
  have h3 := abs_nonneg u.1
  have h4 := abs_nonneg u.2
  rw [S_eq, low_eq, low_eq]
  simp only [abs_mul, abs_two]
  rw [abs_of_pos (by norm_num : (0 : ℝ) < 1 / 8)]
  exact max_le (by linarith) (by linarith)

theorem hyp : Hyp D (1 / 2) 4 1 where
  r_pos := by norm_num
  C_nonneg := by norm_num
  ε₁_pos := one_pos
  low_le _ := le_rfl
  Pr_idem _ := rfl
  Pr_low u := by show ‖u‖ ≤ 4 * ‖u‖; linarith [norm_nonneg u]
  S_low := S_le
  S_Z _ _ := rfl
  e_norm p := by show max |p| |(0 : ℝ)| = |p|; simp
  e_Z _ := rfl
  P_e _ := rfl
  P_low z _ := by
    show |z.1| ≤ 4 * max |z.1| |z.2|
    linarith [le_max_left |z.1| |z.2|, abs_nonneg z.1]
  P_S z _ := by simp [D]
  contract z _ := contr z
  expand := expa
  top u hu := by
    have := low_diff u 0 hu (by simp)
    have h0 : D.F 0 = 0 := by simp [F_eq]
    rw [h0, sub_zero, sub_zero] at this
    show ‖D.F u‖ ≤ 1 / 2 / 4 * ‖u‖ + 4 * ‖u‖
    linarith [norm_nonneg u]
  quad u _ := by
    have h2 := le_max_right |u.1| |u.2|
    have h1 : D.F u - D.S u = (u.2 ^ 2, 0) := by
      rw [F_eq, S_eq]; ext <;> simp; ring
    rw [h1, low_eq, low_eq, nrm]
    simp only [abs_zero]
    rw [max_eq_left (abs_nonneg _), abs_pow]
    nlinarith [abs_nonneg u.2]
  cont u hu η hη := ⟨η / 4, by positivity, fun u' hu' h => by
    have h1 := low_diff u' u hu' hu
    have h2 : ‖u' - u‖ < η / 4 := h
    show ‖D.F u' - D.F u‖ < η
    linarith⟩
  M_zero := trivial
  M_inv _ _ _ := trivial
  Psi_M _ _ _ := trivial
  Pr_Psi _ _ _ := rfl
  Psi_quad z _ _ := by show ‖z - z‖ ≤ _; rw [sub_self, norm_zero]; positivity
  tangent u _ u' _ _ _ := by
    show ‖(u - u') - (u - u')‖ ≤ 4 * (‖u‖ + ‖u'‖) * ‖u - u'‖
    rw [sub_self, norm_zero]; positivity

theorem diffHyp : DiffHyp D D.low (1 / 2) 4 1 where
  low2_le _ := le_rfl
  Pr_low2 := hyp.Pr_low
  S_low2 := hyp.S_low
  P_low2 := hyp.P_low
  contract2 z _ := contr z
  expand2 := expa
  diff_low2 u u' _ _ := by
    have h2 := le_max_right |(u - u').1| |(u - u').2|
    have h1 : D.F u - D.F u' - D.S (u - u') = (u.2 ^ 2 - u'.2 ^ 2, 0) := by
      rw [F_eq, F_eq, S_eq]; ext <;> simp <;> ring
    have h3 : |u.2| ≤ ‖u‖ := le_max_right _ _
    have h4 : |u'.2| ≤ ‖u'‖ := le_max_right _ _
    rw [h1, low_eq, low_eq]
    simp only [abs_zero]
    rw [max_eq_left (abs_nonneg _)]
    refine sq_diff.trans ?_
    have h5 : |u.2 - u'.2| ≤ max |(u - u').1| |(u - u').2| := h2
    have := norm_nonneg u
    have := norm_nonneg u'
    refine mul_le_mul (by linarith) h5 (abs_nonneg _) (by positivity)
  diff_low u u' h h' := by
    have := low_diff u u' h h'
    show ‖D.F u - D.F u'‖ ≤ 1 / 2 / 4 * ‖u - u'‖ + 4 * ‖u - u'‖
    linarith [norm_nonneg (u - u')]
  tangent2 := hyp.tangent

theorem chartHyp : ChartHyp D 4 1 where
  Pr_top u := by show ‖u‖ ≤ 4 * ‖u‖; linarith [norm_nonneg u]
  Psi_Pr _ _ _ := rfl

theorem graph_example : Graph D (1 / 2) := graph hyp (by norm_num) diffHyp chartHyp

end Interior.Example
