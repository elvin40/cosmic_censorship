import Flrw.Sharp

/-! # Tools for `Flrw.NoIsometry`: real powers, and lines on which a separation is additive -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

/-! ## Two facts on real powers -/

theorem analyticAt_pow (q ρ : ℝ) {w : ℝ} (h : 0 < w + ρ) :
    AnalyticAt ℝ (fun w : ℝ => (w + ρ) ^ q) w := by
  have h1 : AnalyticAt ℝ (fun w : ℝ => w + ρ) w := analyticAt_id.add analyticAt_const
  refine ((h1.log h).mul (analyticAt_const (v := q))).rexp'.congr ?_
  filter_upwards [h1.continuousAt.eventually (lt_mem_nhds h)] with x hx
  exact (Real.rpow_def_of_pos hx q).symm

/-- An analytic function on `(0,∞)` that vanishes on a nonempty open interval is zero. -/
theorem zero_of_interval {f : ℝ → ℝ} (hf : AnalyticOnNhd ℝ f (Ioi 0)) {a b : ℝ} (ha : 0 < a)
    (hab : a < b) (h : ∀ w ∈ Ioo a b, f w = 0) : ∀ w, 0 < w → f w = 0 := by
  have hmid : (a + b) / 2 ∈ Ioo a b := ⟨by linarith, by linarith⟩
  have := hf.eqOn_zero_of_preconnected_of_eventuallyEq_zero isPreconnected_Ioi
    (show (a + b) / 2 ∈ Ioi (0 : ℝ) from ha.trans hmid.1)
    (by filter_upwards [Ioo_mem_nhds hmid.1 hmid.2] with w hw using h w hw)
  exact fun w hw => this hw

theorem tendsto_mul_rpow_neg {q s : ℝ} (h : s < q) :
    Tendsto (fun w : ℝ => w ^ s * (w ^ q)⁻¹) atTop (𝓝 0) := by
  refine (tendsto_rpow_neg_atTop (sub_pos.2 h)).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with w hw
  rw [← Real.rpow_neg hw.le, ← Real.rpow_add hw]; congr 1; ring

/-- `(w^q - p₀)/(w - w₀)` is not a quadratic polynomial in `w^q` on any interval, if `q > 1`. -/
theorem no_quadratic {q w₀ p₀ C A B D a b : ℝ} (hq : 1 < q) (ha : 0 < a) (hab : a < b)
    (h : ∀ w ∈ Ioo a b, (w ^ q - p₀) * C = (w - w₀) * (A + B * w ^ q + D * (w ^ q) ^ 2)) : C = 0 := by
  have hp : AnalyticOnNhd ℝ (fun w : ℝ => w ^ q) (Ioi 0) := fun w hw => by
    simpa only [add_zero] using analyticAt_pow q 0 (w := w) (by simpa using hw)
  have hf : AnalyticOnNhd ℝ (fun w : ℝ => (w ^ q - p₀) * C -
      (w - w₀) * (A + B * w ^ q + D * (w ^ q) ^ 2)) (Ioi 0) := fun w hw => by
    have := hp w hw
    fun_prop
  have h1 := zero_of_interval hf ha hab fun w hw => sub_eq_zero.2 (h w hw)
  have h2 : ∀ᶠ w : ℝ in atTop, (w ^ q - p₀) * C = (w - w₀) * (A + B * w ^ q + D * (w ^ q) ^ 2) := by
    filter_upwards [eventually_gt_atTop 0] with w hw using sub_eq_zero.1 (h1 w hw)
  have i0 : Tendsto (fun w : ℝ => (w ^ q)⁻¹) atTop (𝓝 0) :=
    (tendsto_rpow_atTop (by linarith)).inv_tendsto_atTop
  have i1 : Tendsto (fun w : ℝ => w⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
  have iw : Tendsto (fun w : ℝ => w * (w ^ q)⁻¹) atTop (𝓝 0) := by
    simpa using tendsto_mul_rpow_neg hq
  have hw : Tendsto (fun w : ℝ => 1 - w₀ * w⁻¹) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub (i1.const_mul w₀)
  have hP : Tendsto (fun w : ℝ => (1 - p₀ * (w ^ q)⁻¹) * C) atTop (𝓝 C) := by
    simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub (i0.const_mul p₀)).mul_const C
  have hpos : ∀ᶠ w : ℝ in atTop, 0 < w ∧ 0 < w ^ q := by
    filter_upwards [eventually_gt_atTop 0] with w hw using ⟨hw, Real.rpow_pos_of_pos hw q⟩
  have hD : D = 0 := by
    have l1 : Tendsto (fun w : ℝ => (1 - p₀ * (w ^ q)⁻¹) * C * w⁻¹ * (w ^ q)⁻¹) atTop (𝓝 0) := by
      simpa using (hP.mul i1).mul i0
    have l2 : Tendsto (fun w : ℝ => (1 - w₀ * w⁻¹) *
        (A * (w ^ q)⁻¹ * (w ^ q)⁻¹ + B * (w ^ q)⁻¹ + D)) atTop (𝓝 D) := by
      simpa using hw.mul ((((i0.const_mul A).mul i0).add (i0.const_mul B)).add_const D)
    refine tendsto_nhds_unique (l2.congr' ?_) l1
    filter_upwards [h2, hpos] with w h3 ⟨h4, h5⟩
    field_simp
    linarith
  have hB : B = 0 := by
    have l1 : Tendsto (fun w : ℝ => (1 - p₀ * (w ^ q)⁻¹) * C * w⁻¹) atTop (𝓝 0) := by
      simpa using hP.mul i1
    have l2 : Tendsto (fun w : ℝ => (1 - w₀ * w⁻¹) * (A * (w ^ q)⁻¹ + B)) atTop (𝓝 B) := by
      simpa using hw.mul ((i0.const_mul A).add_const B)
    refine tendsto_nhds_unique (l2.congr' ?_) l1
    filter_upwards [h2, hpos] with w h3 ⟨h4, h5⟩
    rw [hD] at h3
    field_simp
    linarith
  have l2 : Tendsto (fun w : ℝ => (1 - w₀ * w⁻¹) * A * (w * (w ^ q)⁻¹)) atTop (𝓝 0) := by
    simpa using (hw.mul_const A).mul iw
  refine tendsto_nhds_unique (hP.congr' ?_) l2
  filter_upwards [h2, hpos] with w h3 ⟨h4, h5⟩
  rw [hD, hB] at h3
  field_simp
  linarith

/-! ## Lines on which the separation is additive -/

/-- **Segments.** If `g` multiplies the separation by `μ` and `δ` is additive along `ℓ` with arc
length `σ`, the image of `ℓ` is a straight segment, parametrized affinely by `σ`. -/
theorem line_affine {ℓ : ℝ → V n} {σ : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hσ : ∀ w ∈ Icc a b, ∀ w' ∈ Icc a b, w < w' → σ w < σ w')
    (h : ∀ w ∈ Icc a b, ∀ w' ∈ Icc a b, w < w' → d0 (ℓ w) (ℓ w') = σ w' - σ w) :
    ∃ P U : V n, η U U = -1 ∧ ∀ w ∈ Icc a b, ℓ w = P + σ w • U := by
  have ma : a ∈ Icc a b := left_mem_Icc.2 hab.le
  have mb : b ∈ Icc a b := right_mem_Icc.2 hab.le
  have fl : ∀ w ∈ Icc a b, ∀ w' ∈ Icc a b, w < w' →
      Fut (ℓ w' - ℓ w) ∧ len (ℓ w' - ℓ w) = σ w' - σ w := by
    intro w hw w' hw' hlt
    have h1 := h w hw w' hw' hlt
    have h2 : Fut (ℓ w' - ℓ w) := d0_pos.1 (by rw [h1]; linarith [hσ w hw w' hw' hlt])
    exact ⟨h2, by rw [← d0_of_fut h2, h1]⟩
  obtain ⟨hf, hl⟩ := fl a ma b mb hab
  have hL : 0 < σ b - σ a := by linarith [hσ a ma b mb hab]
  refine ⟨ℓ a - σ a • unit (ℓ b - ℓ a), unit (ℓ b - ℓ a), η_unit hf, fun w hw => ?_⟩
  have hb : ℓ b - ℓ a = (σ b - σ a) • unit (ℓ b - ℓ a) := by
    rw [unit, hl, smul_smul, mul_inv_cancel₀ hL.ne', one_smul]
  have goal : ℓ w - ℓ a = (σ w - σ a) • unit (ℓ b - ℓ a) := by
    rcases hw.1.eq_or_lt with rfl | haw
    · simp
    rcases hw.2.eq_or_lt with rfl | hwb
    · exact hb
    obtain ⟨f1, l1⟩ := fl a ma w hw haw
    obtain ⟨f2, l2⟩ := fl w hw b mb hwb
    have e : ℓ b - ℓ a - (ℓ w - ℓ a) = ℓ b - ℓ w := by abel
    obtain ⟨s, hs, hx⟩ := equality_flat (ℓ w - ℓ a) (ℓ b - ℓ a) f1.len_pos (by rw [e]; exact f2.len_pos)
      (by rw [e]; change len _ + len _ = len _; rw [l1, l2, hl]; ring)
    have h3 := l1
    rw [hx, len_smul _ hs, hl] at h3
    rw [hx]; nth_rewrite 1 [hb]; rw [smul_smul, h3]
  have : ℓ w = ℓ a + (ℓ w - ℓ a) := by abel
  rw [this, goal]; module

/-- For `n ≥ 2` there is a spatial unit-type vector orthogonal to `ξ`. -/
theorem exists_orth (hn : 2 ≤ n) (ξ : V n) : ∃ e : V n, e 0 = 0 ∧ η e ξ = 0 ∧ 0 < η e e := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  have pos : ∀ e : V (k + 2), e 0 = 0 → e ≠ 0 → 0 < η e e := by
    intro e h0 hne
    refine lt_of_le_of_ne (by rw [η_eq, h0]; linarith [sdot_self_nonneg e]) fun h => hne ?_
    by_contra h1
    exact (CFut.pos ⟨h0.ge, h.ge⟩ h1).ne' h0
  obtain ⟨i, j, hij⟩ : ∃ i j : Fin (k + 2), i ≠ j := ⟨0, 1, by simp⟩
  have hs : ∀ (j : Fin (k + 2)) (x : V (k + 2)), η (Pi.single j.succ 1 : V (k + 2)) x = x j.succ :=
    fun j x => by simp [η_apply, Pi.single_apply, (Fin.succ_ne_zero _).symm]
  by_cases h : ξ i.succ = 0
  · exact ⟨Pi.single i.succ 1, by simp [(Fin.succ_ne_zero _).symm], by rw [hs, h],
      pos _ (by simp [(Fin.succ_ne_zero _).symm]) (by simp)⟩
  · let e : V (k + 2) := ξ j.succ • Pi.single i.succ 1 - ξ i.succ • Pi.single j.succ 1
    have e0' : e 0 = 0 := by simp [e, (Fin.succ_ne_zero _).symm]
    refine ⟨e, e0', ?_, pos e e0' fun h1 => h ?_⟩
    · simp only [e, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, hs]
      ring
    · have := congrFun h1 j.succ
      simpa [e, Pi.single_apply, hij.symm] using this

end Flrw
