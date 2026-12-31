import Flrw.PerturbedApex

/-! # No boundary point over `x₀` for metrics with Kasner-like bounds: the slice argument

Same argument as in `VacuumSlice.lean`. Two points of the chart with the same time `t` are joined by a curve in
the slice `{time = t}` with bounded length in the chart. By `KasnerOn.expand` this length is at least
`√c t^{-κ} |Δxᵢ|`. So `|Δxᵢ| ≤ C t^κ → 0`, against `Apex.capture`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {𝔥 : Met n} {x₀ : Fin n → ℝ} {T ρ : ℝ}

namespace Apex

variable {F : OChart (cyl x₀ T ρ) 𝔥} {R : ℝ} {K : KasnerOn (cyl x₀ T ρ) 𝔥} (H : Apex F R K)
include H

/-- For small `t` each vertical line in the box contains a point with time `t`. -/
theorem slice_point {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ y : V n, y 0 = 0 → sdot y y ≤ δ ^ 2 →
      ∃ v : ℝ, y + v • (e0 : V n) ∈ F.W ∧ F.ψ (y + v • e0) 0 = t := by
  have htop : cbox n δ ∩ {z : V n | z 0 = 2 * δ} ⊆ F.W := fun z hz => by
    have h1 : (z + (-(2 * δ)) • (e0 : V n)) 0 = 0 := by rw [up_zero, hz.2]; ring
    obtain ⟨f, _, h2, _, h3⟩ := H.vert_exists hδ hδR h1 (by rw [up_sdot]; exact hz.1.1)
    have := h3 (2 * δ) h2 le_rfl
    rwa [show z + (-(2 * δ)) • (e0 : V n) + (2 * δ) • e0 = z by module] at this
  have hK : IsCompact (cbox n δ ∩ {z : V n | z 0 = 2 * δ}) :=
    (isCompact_cbox hδ.le).inter_right (isClosed_eq (continuous_apply 0) continuous_const)
  have hψ0 : ContinuousOn (fun z => F.ψ z 0) F.W := (continuous_apply (0 : Fin (n + 1))).comp_continuousOn F.contOn_ψ
  obtain ⟨q, hq, hmin⟩ := hK.exists_isMinOn ⟨(2 * δ) • (e0 : V n), ⟨by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos (by linarith)]⟩, smul_e0_zero _⟩ (hψ0.mono htop)
  refine ⟨F.ψ q 0, (F.maps q (htop hq)).1, fun t ht y hy0 hy => ?_⟩
  obtain ⟨f, h1, h2, h3, h4⟩ := H.vert_exists hδ hδR hy0 hy
  have hr : 0 < 2 * δ - f := by linarith
  have e : ∀ v : ℝ, y + f • (e0 : V n) + v • e0 = y + (f + v) • e0 := fun v => by module
  have hbox : ∀ v : ℝ, |v| ≤ 2 * δ → y + v • (e0 : V n) ∈ cbox n δ := fun v hv =>
    ⟨by rwa [up_sdot], by rwa [up_zero, hy0, zero_add]⟩
  obtain ⟨x₁, hx₁⟩ := H.vert_lim
    (H.mem_U ((cbox_norm hδ.le (hbox f (abs_le.2 ⟨h1, h2.le⟩))).trans_lt hδR)) h3 hr fun v a b => by
      rw [e]; exact h4 _ (by linarith) (by linarith)
  obtain ⟨v, h5, h6⟩ := (((tendsto_pi_nhds.1 hx₁ 0).eventually (gt_mem_nhds ht.1)).and (Ioo_mem_nhdsGT hr)).exists
  rw [e] at h5
  have hc : ContinuousOn (fun v : ℝ => F.ψ (y + v • e0) 0) (Icc (f + v) (2 * δ)) :=
    hψ0.comp (by fun_prop) fun s hs => h4 s (by linarith [hs.1, h6.1]) hs.2
  have h7 : F.ψ q 0 ≤ F.ψ (y + (2 * δ) • e0) 0 := hmin ⟨hbox _ (abs_of_pos (by linarith)).le, by
    change (y + (2 * δ) • (e0 : V n)) 0 = _; rw [up_zero, hy0, zero_add]⟩
  obtain ⟨s, hs, hst⟩ := intermediate_value_Icc (by linarith [h6.2]) hc ⟨h5.le, ht.2.le.trans h7⟩
  exact ⟨s, h4 s (by linarith [hs.1, h6.1]) hs.2, hst⟩

/-- The derivative of the coordinate `xᵢ`, for a vector `w` with bounded space part. -/
theorem dx_bound {z : V n} (hz : z ∈ F.W) (w : V n) {A : ℝ} (hA : 0 ≤ A) (hw : 3 / 2 * sdot w w ≤ A ^ 2) :
    |fderiv ℝ F.ψ z w K.i.succ| ≤ F.ψ z 0 ^ K.κ / √K.c * (A + √|K.Λ (F.ψ z 0)| * |fderiv ℝ F.ψ z w 0|) := by
  have _ := H.ρ_pos
  have ht : 0 < F.ψ z 0 := (F.maps z hz).1
  have h1 := K.expand _ (F.maps z hz) (fderiv ℝ F.ψ z w)
  rw [F.isometry z hz w w] at h1
  have h2 := (abs_le.1 (F.near z (F.W_sub hz) w)).2
  rw [η_eq] at h2
  set τ := fderiv ℝ F.ψ z w 0
  set X := fderiv ℝ F.ψ z w K.i.succ
  set Λ := K.Λ (F.ψ z 0)
  have hc := Real.sqrt_pos.2 K.c_pos
  have hq := Real.rpow_pos_of_pos ht K.κ
  have h4 : |√K.c * (F.ψ z 0 ^ (-K.κ) * X)| ≤ A + √|Λ| * |τ| := by
    refine abs_le_of_sq_le_sq ?_ (by positivity)
    have h5 : 0 ≤ A * (√|Λ| * |τ|) := by positivity
    have h6 := sq_nonneg (w 0)
    have h7 : Λ * τ ^ 2 ≤ |Λ| * τ ^ 2 := mul_le_mul_of_nonneg_right (le_abs_self _) (sq_nonneg _)
    have h8 : (√|Λ| * |τ|) ^ 2 = |Λ| * τ ^ 2 := by rw [mul_pow, Real.sq_sqrt (abs_nonneg _), sq_abs]
    rw [mul_pow, Real.sq_sqrt K.c_pos.le, add_sq, h8]
    linarith
  rw [Real.rpow_neg ht.le, abs_mul, abs_mul, abs_of_pos hc, abs_of_pos (inv_pos.2 hq)] at h4
  have e : |X| = F.ψ z 0 ^ K.κ / √K.c * (√K.c * ((F.ψ z 0 ^ K.κ)⁻¹ * |X|)) := by field_simp
  rw [e]
  exact mul_le_mul_of_nonneg_left h4 (div_pos hq hc).le

set_option maxHeartbeats 400000 in
/-- **The slice estimate.** Two points of the box with the same small time `t` have `|Δxᵢ| ≤ 3 δ c^{-1/2} t^κ`. -/
theorem slice {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ z ∈ F.W ∩ cbox n δ, ∀ z' ∈ F.W ∩ cbox n δ, F.ψ z 0 = t → F.ψ z' 0 = t →
      F.ψ z' K.i.succ - F.ψ z K.i.succ ≤ 3 * δ * (t ^ K.κ / √K.c) := by
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice_point hδ hδR
  refine ⟨t₀, ht₀, fun t ht z hz z' hz' hzt hzt' => ?_⟩
  let y : ℝ → V n := fun u => vc 0 fun j => z j.succ + u * (z' j.succ - z j.succ)
  let S := ∑ j : Fin n, (z' j.succ - z j.succ) ^ 2
  have hz1 : ∑ j : Fin n, z j.succ ^ 2 ≤ δ ^ 2 := by simpa only [sdot, ← sq] using hz.2.1
  have hz2 : ∑ j : Fin n, z' j.succ ^ 2 ≤ δ ^ 2 := by simpa only [sdot, ← sq] using hz'.2.1
  have hS : S ≤ 4 * δ ^ 2 := by
    calc S ≤ ∑ j : Fin n, (2 * z' j.succ ^ 2 + 2 * z j.succ ^ 2) := Finset.sum_le_sum fun j _ => by
          nlinarith [sq_nonneg (z' j.succ + z j.succ)]
      _ = 2 * ∑ j : Fin n, z' j.succ ^ 2 + 2 * ∑ j : Fin n, z j.succ ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
      _ ≤ _ := by linarith
  have hy : ∀ u ∈ Icc (0 : ℝ) 1, sdot (y u) (y u) ≤ δ ^ 2 := fun u hu => by
    have h1 : 0 ≤ 1 - u := by linarith [hu.2]
    calc sdot (y u) (y u) ≤ ∑ j : Fin n, ((1 - u) * z j.succ ^ 2 + u * z' j.succ ^ 2) :=
          Finset.sum_le_sum fun j _ => by
            have := mul_nonneg (mul_nonneg hu.1 h1) (sq_nonneg (z' j.succ - z j.succ))
            simp only [y, vc_succ]; nlinarith
      _ = (1 - u) * ∑ j : Fin n, z j.succ ^ 2 + u * ∑ j : Fin n, z' j.succ ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
      _ ≤ (1 - u) * δ ^ 2 + u * δ ^ 2 := add_le_add (mul_le_mul_of_nonneg_left hz1 h1)
          (mul_le_mul_of_nonneg_left hz2 hu.1)
      _ = δ ^ 2 := by ring
  choose! v hvW hvt using fun u (hu : u ∈ Icc (0 : ℝ) 1) => hsl t ht (y u) (vc_zero _ _) (hy u hu)
  let c : ℝ → V n := fun u => y u + v u • (e0 : V n)
  have cs : ∀ u (j : Fin n), c u j.succ = z j.succ + u * (z' j.succ - z j.succ) := fun u j => up_succ _ _ _
  -- the end points
  have hend : ∀ u ∈ Icc (0 : ℝ) 1, ∀ q ∈ F.W, F.ψ q 0 = t → (∀ j : Fin n, c u j.succ = q j.succ) → c u = q := by
    intro u hu q hq hqt h
    have h1 := H.achronal (hvW u hu) hq ((hvt u hu).trans hqt.symm)
    have h2 : sdot (q - c u) (q - c u) = 0 := Finset.sum_eq_zero fun j _ => by
      rw [Pi.sub_apply, h, sub_self, mul_zero]
    change (q - c u) 0 ^ 2 ≤ 3 * sdot (q - c u) (q - c u) at h1
    rw [h2, mul_zero] at h1
    have h3 : (q - c u) 0 = 0 := pow_eq_zero_iff two_ne_zero |>.1 (le_antisymm h1 (sq_nonneg _))
    funext j; refine Fin.cases ?_ h j
    rw [Pi.sub_apply] at h3; linarith
  have c0 : c 0 = z := hend 0 (by simp) z hz.1 hzt fun j => by rw [cs]; ring
  have c1 : c 1 = z' := hend 1 (by simp) z' hz'.1 hzt' fun j => by rw [cs]; ring
  -- the slice is a Lipschitz graph
  have hw : ∀ u u', sdot (c u' - c u) (c u' - c u) = (u' - u) ^ 2 * S := fun u u' => by
    simp only [sdot, S, Finset.mul_sum, Pi.sub_apply, cs]
    exact Finset.sum_congr rfl fun j _ => by ring
  have hlip : ∀ u ∈ Icc (0 : ℝ) 1, ∀ u' ∈ Icc (0 : ℝ) 1, ‖c u' - c u‖ ≤ 4 * δ * |u' - u| := fun u hu u' hu' => by
    have h1 := H.achronal (hvW u hu) (hvW u' hu') ((hvt u hu).trans (hvt u' hu').symm)
    change (c u' - c u) 0 ^ 2 ≤ 3 * sdot (c u' - c u) (c u' - c u) at h1
    refine abs_le_of_sq_le_sq' ?_ (by positivity) |>.2
    refine (norm_sq_le _).trans ?_
    rw [hw] at h1 ⊢
    have h2 := mul_le_mul_of_nonneg_left hS (sq_nonneg (u' - u))
    rw [mul_pow, sq_abs]; linarith
  have hcont : ContinuousOn c (Icc 0 1) := by
    intro u hu
    refine tendsto_iff_norm_sub_tendsto_zero.2 ?_
    have h1 : Tendsto (fun u' => 4 * δ * |u' - u|) (𝓝[Icc 0 1] u) (𝓝 0) := by
      have : Continuous fun u' => 4 * δ * |u' - u| := by fun_prop
      simpa using (this.tendsto u).mono_left nhdsWithin_le_nhds
    refine squeeze_zero' (.of_forall fun _ => norm_nonneg _) ?_ h1
    filter_upwards [self_mem_nhdsWithin] with u' hu' using hlip u hu u' hu'
  set P := t ^ K.κ / √K.c with hP
  have hP0 : 0 < P := div_pos (Real.rpow_pos_of_pos ht.1 _) (Real.sqrt_pos.2 K.c_pos)
  set q := √|K.Λ t| with hq
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hφ : ContinuousOn (fun u => F.ψ (c u) K.i.succ - F.ψ z K.i.succ) (Icc 0 1) :=
    ((continuous_apply K.i.succ).comp_continuousOn (F.contOn_ψ.comp hcont fun u hu => hvW u hu)).sub
      continuousOn_const
  have hB : ∀ u : ℝ, HasDerivAt (fun u => 3 * δ * P * u) (3 * δ * P) u := fun u => by
    simpa using (hasDerivAt_id u).const_mul (3 * δ * P)
  have main := image_le_of_liminf_slope_right_le_deriv_boundary hφ (B := fun u => 3 * δ * P * u)
    (B' := fun _ => 3 * δ * P) (by simp [c0]) (fun u _ => (hB u).continuousAt.continuousWithinAt)
    (fun u _ => (hB u).hasDerivWithinAt) (fun u hu r hr => Eventually.frequently ?_)
    (right_mem_Icc.2 zero_le_one)
  · rw [c1, mul_one] at main; exact main
  -- the slope at one point
  have hu' := Ico_subset_Icc_self hu
  let ε := (r - 3 * δ * P) / (4 * δ * (P * q + 1) + 1)
  have hε : 0 < ε := div_pos (sub_pos.2 hr) (by positivity)
  have hε1 : ε * (4 * δ * (P * q + 1)) < r - 3 * δ * P := by
    have : ε * (4 * δ * (P * q + 1) + 1) = r - 3 * δ * P := div_mul_cancel₀ _ (by positivity)
    linarith
  have hd := (((F.smooth _ (hvW u hu')).differentiableAt (by norm_num)).hasFDerivAt.isLittleO.def hε)
  have hcr : Tendsto c (𝓝[>] u) (𝓝 (c u)) := by
    have := (hcont u hu').tendsto
    refine this.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsGT hu.2]
    exact nhdsWithin_mono _ fun s hs => ⟨hu.1.trans hs.1.le, hs.2.le⟩
  filter_upwards [hcr.eventually hd, Ioo_mem_nhdsGT hu.2] with s hs hs1
  have hsI : s ∈ Icc (0 : ℝ) 1 := ⟨hu.1.trans hs1.1.le, hs1.2.le⟩
  have hsu : 0 < s - u := sub_pos.2 hs1.1
  have h1 : ‖c s - c u‖ ≤ 4 * δ * (s - u) := by simpa only [abs_of_pos hsu] using hlip u hu' s hsI
  have h2 := hs.trans (mul_le_mul_of_nonneg_left h1 hε.le)
  set E := F.ψ (c s) - F.ψ (c u) - fderiv ℝ F.ψ (c u) (c s - c u) with hE
  have hE0 := (norm_le_pi_norm E 0).trans h2
  have hEi := (norm_le_pi_norm E K.i.succ).trans h2
  have h3 : fderiv ℝ F.ψ (c u) (c s - c u) 0 = -E 0 := by
    have a1 : F.ψ (c s) 0 = t := hvt s hsI
    have a2 : F.ψ (c u) 0 = t := hvt u hu'
    simp only [hE, Pi.sub_apply, a1, a2]; ring
  have h4 := H.dx_bound (hvW u hu') (c s - c u) (A := 3 * δ * (s - u)) (by positivity) (by
    rw [hw]
    have := mul_le_mul_of_nonneg_left hS (sq_nonneg (s - u))
    have := mul_nonneg (sq_nonneg δ) (sq_nonneg (s - u))
    nlinarith)
  change |fderiv ℝ F.ψ (c u) (c s - c u) K.i.succ| ≤ F.ψ (c u) 0 ^ K.κ / √K.c * (_ + √|K.Λ (F.ψ (c u) 0)| * _) at h4
  rw [show F.ψ (c u) 0 = t from hvt u hu', ← hP, ← hq, h3, abs_neg] at h4
  rw [Real.norm_eq_abs] at hE0 hEi
  have h5 := mul_le_mul_of_nonneg_left hE0 (mul_nonneg hP0.le hq0)
  have h6 : F.ψ (c s) K.i.succ - F.ψ (c u) K.i.succ = E K.i.succ + fderiv ℝ F.ψ (c u) (c s - c u) K.i.succ := by
    simp only [hE, Pi.sub_apply]; ring
  rw [slope_def_field, div_lt_iff₀ hsu, sub_sub_sub_cancel_right, h6]
  have h7 := le_of_abs_le hEi
  have h8 := le_of_abs_le h4
  have h9 := mul_lt_mul_of_pos_right hε1 hsu
  have h10 : ε * (4 * δ * (P * q + 1)) * (s - u) = ε * (4 * δ * (s - u)) + P * q * (ε * (4 * δ * (s - u))) := by ring
  rw [mul_add, ← mul_assoc P q] at h8
  rw [h10] at h9
  linarith

/-- **There is no boundary point over `x₀`.** -/
theorem no_apex : False := by
  have hR := H.R_pos
  have hδ : 0 < R / 8 := by linarith
  obtain ⟨η, hη, hcap⟩ := H.capture K.i hδ (by linarith)
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice hδ (by linarith)
  have l0 := tendsto_pi_nhds.1 H.axis_lim 0
  have l1 : Tendsto (fun v : ℝ => 3 * (R / 8) * (F.ψ (0 + v • e0) 0 ^ K.κ / √K.c)) (𝓝[>] 0) (𝓝 0) := by
    have := ((l0.rpow_const (p := K.κ) (Or.inr K.κ_pos.le)).div_const √K.c).const_mul (3 * (R / 8))
    rwa [vc_zero, Real.zero_rpow K.κ_pos.ne', zero_div, mul_zero] at this
  obtain ⟨s, h1, h2, h3, h4⟩ := (hcap.and ((l1.eventually (gt_mem_nhds hη)).and
    ((l0.eventually (gt_mem_nhds ht₀)).and (Ioo_mem_nhdsGT hδ)))).exists
  obtain ⟨z, ⟨hz, hzb⟩, hzs⟩ := h1
  have hsW := H.axis_mem h4.1 (by linarith [h4.2])
  have h5 := hsl _ ⟨(F.maps _ hsW).1, h3⟩ _ ⟨hsW, by rw [zero_add, sdot_e0]; positivity, by
    rw [zero_add, smul_e0_zero, abs_of_pos h4.1]; linarith [h4.2]⟩ z ⟨hz, hzb.1.le, hzb.2.le⟩ rfl (by
      rw [hzs]; simp)
  rw [hzs, Pi.add_apply, Pi.single_eq_same, add_sub_cancel_left] at h5
  linarith

end Apex

end Flrw.Gen
