import Flrw.VacuumBoundary

/-! # Vacuum Kasner solutions have no continuous extension

`Corner.slice`: two points of the chart with the same Kasner time `t` are joined by a curve in the slice
`{time = t}`, a graph over the horizontal segment between them. Its length in the chart is bounded, and its
length in the Kasner metric is at least `t^{pᵢ} |Δxᵢ|`. So `|Δxᵢ| ≤ C t^{-pᵢ}`. If `pᵢ < 0`, this tends to `0`.
But the chart contains a neighborhood of a big bang point `(0,x₀)` (`Corner.capture_shift`). No rescaled limit
and no rigidity theorem is used. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

namespace Corner

variable {F : OChart (pos n) (kas p)} {R : ℝ} (H : Corner F R)
include H

/-- Points with the same time are not timelike related. -/
theorem achronal (hC : Causal (pos n) (kas p)) {x y : V n} (hx : x ∈ F.W) (hy : y ∈ F.W)
    (h : F.ψ x 0 = F.ψ y 0) : (y - x) 0 ^ 2 ≤ 3 * sdot (y - x) (y - x) := by
  by_contra hcon
  rw [not_le] at hcon
  have h1 : (y - x) 0 ≠ 0 := fun h2 => by
    rw [h2] at hcon; have := sdot_self_nonneg (y - x); norm_num at hcon; linarith
  have e : ∀ i, (x - y) i = -(y - x) i := fun i => by simp
  rcases lt_or_gt_of_ne h1 with h2 | h2
  · refine (H.step hC hy (F.W_sub hx) (by rw [e]; linarith) ?_).2.time_lt.ne' h
    rw [e, neg_sq]; simpa only [sdot, e, neg_mul_neg] using hcon
  · exact (H.step hC hx (F.W_sub hy) h2 hcon).2.time_lt.ne h

/-- For small `t` each vertical line in the box contains a point with time `t`. -/
theorem slice_point (hC : Causal (pos n) (kas p)) (hp : ∀ i, p i < 1) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ y : V n, y 0 = 0 → sdot y y ≤ δ ^ 2 →
      ∃ v : ℝ, y + v • (e0 : V n) ∈ F.W ∧ F.ψ (y + v • e0) 0 = t := by
  have htop : cbox n δ ∩ {z : V n | z 0 = 2 * δ} ⊆ F.W := fun z hz => by
    have h1 : (z + (-(2 * δ)) • (e0 : V n)) 0 = 0 := by rw [up_zero, hz.2]; ring
    obtain ⟨f, _, h2, _, h3⟩ := H.vert_exists hC hδ hδR h1 (by rw [up_sdot]; exact hz.1.1)
    have := h3 (2 * δ) h2 le_rfl
    rwa [show z + (-(2 * δ)) • (e0 : V n) + (2 * δ) • e0 = z by module] at this
  have hK : IsCompact (cbox n δ ∩ {z : V n | z 0 = 2 * δ}) :=
    (isCompact_cbox hδ.le).inter_right (isClosed_eq (continuous_apply 0) continuous_const)
  have hψ0 : ContinuousOn (fun z => F.ψ z 0) F.W := (continuous_apply (0 : Fin (n + 1))).comp_continuousOn F.continuousOn_ψ
  obtain ⟨q, hq, hmin⟩ := hK.exists_isMinOn ⟨(2 * δ) • (e0 : V n), ⟨by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos (by linarith)]⟩, smul_e0_zero _⟩ (hψ0.mono htop)
  refine ⟨F.ψ q 0, F.maps q (htop hq), fun t ht y hy0 hy => ?_⟩
  obtain ⟨f, h1, h2, h3, h4⟩ := H.vert_exists hC hδ hδR hy0 hy
  have hr : 0 < 2 * δ - f := by linarith
  have e : ∀ v : ℝ, y + f • (e0 : V n) + v • e0 = y + (f + v) • e0 := fun v => by module
  have hbox : ∀ v : ℝ, |v| ≤ 2 * δ → y + v • (e0 : V n) ∈ cbox n δ := fun v hv =>
    ⟨by rwa [up_sdot], by rwa [up_zero, hy0, zero_add]⟩
  obtain ⟨x₀, hx₀⟩ := H.vert_lim hC hp
    (H.mem_U ((cbox_norm hδ.le (hbox f (abs_le.2 ⟨h1, h2.le⟩))).trans_lt hδR)) h3 hr fun v a b => by
      rw [e]; exact h4 _ (by linarith) (by linarith)
  obtain ⟨v, h5, h6⟩ := (((tendsto_pi_nhds.1 hx₀ 0).eventually (gt_mem_nhds ht.1)).and (Ioo_mem_nhdsGT hr)).exists
  rw [e] at h5
  have hc : ContinuousOn (fun v : ℝ => F.ψ (y + v • e0) 0) (Icc (f + v) (2 * δ)) :=
    hψ0.comp (by fun_prop) fun s hs => h4 s (by linarith [hs.1, h6.1]) hs.2
  have h7 : F.ψ q 0 ≤ F.ψ (y + (2 * δ) • e0) 0 := hmin ⟨hbox _ (abs_of_pos (by linarith)).le, by
    change (y + (2 * δ) • (e0 : V n)) 0 = _; rw [up_zero, hy0, zero_add]⟩
  obtain ⟨s, hs, hst⟩ := intermediate_value_Icc (by linarith [h6.2]) hc ⟨h5.le, ht.2.le.trans h7⟩
  exact ⟨s, h4 s (by linarith [hs.1, h6.1]) hs.2, hst⟩

omit H in
/-- The derivative of a space coordinate, for a vector `w` with bounded space part. -/
theorem dx_bound {z : V n} (hz : z ∈ F.W) (w : V n) (i : Fin n) {A : ℝ} (hA : 0 ≤ A) (hw : 3 / 2 * sdot w w ≤ A ^ 2) :
    |fderiv ℝ F.ψ z w i.succ| ≤ F.ψ z 0 ^ (-p i) * (A + |fderiv ℝ F.ψ z w 0|) := by
  have ht : 0 < F.ψ z 0 := F.maps z hz
  have h1 := F.isometry z hz w w
  have h2 := (abs_le.1 (F.near z (F.W_sub hz) w)).2
  rw [η_eq] at h2
  rw [kas_self] at h1
  have h3 : F.ψ z 0 ^ (2 * p i) * fderiv ℝ F.ψ z w i.succ ^ 2 ≤ nsq p (F.ψ z 0) fun i => fderiv ℝ F.ψ z w i.succ :=
    Finset.single_le_sum (f := fun i => F.ψ z 0 ^ (2 * p i) * fderiv ℝ F.ψ z w i.succ ^ 2)
      (fun _ _ => mul_nonneg (Real.rpow_nonneg ht.le _) (sq_nonneg _)) (Finset.mem_univ i)
  have hq := Real.rpow_pos_of_pos ht (p i)
  have e2 : F.ψ z 0 ^ (2 * p i) = (F.ψ z 0 ^ p i) ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul ht.le]; congr 1; push_cast; ring
  rw [e2] at h3
  set τ := fderiv ℝ F.ψ z w 0
  set X := fderiv ℝ F.ψ z w i.succ
  have h4 : |F.ψ z 0 ^ p i * X| ≤ A + |τ| := by
    refine abs_le_of_sq_le_sq ?_ (by positivity)
    have h5 : 0 ≤ A * |τ| := by positivity
    have h6 := sq_nonneg (w 0)
    have h7 := sq_abs τ
    calc (F.ψ z 0 ^ p i * X) ^ 2 ≤ A ^ 2 + τ ^ 2 := by rw [mul_pow]; linarith
      _ ≤ (A + |τ|) ^ 2 := by rw [add_sq, h7]; linarith
  rw [abs_mul, abs_of_pos hq] at h4
  rw [Real.rpow_neg ht.le, ← div_eq_inv_mul, le_div_iff₀ hq]; linarith

/-- **The slice estimate.** Two points of the box with the same small time `t` have `|Δxᵢ| ≤ 3 δ t^{-pᵢ}`. -/
theorem slice (hC : Causal (pos n) (kas p)) (hp : ∀ i, p i < 1) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) (i : Fin n) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ z ∈ F.W ∩ cbox n δ, ∀ z' ∈ F.W ∩ cbox n δ, F.ψ z 0 = t → F.ψ z' 0 = t →
      F.ψ z' i.succ - F.ψ z i.succ ≤ 3 * δ * t ^ (-p i) := by
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice_point hC hp hδ hδR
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
    have h1 := H.achronal hC (hvW u hu) hq ((hvt u hu).trans hqt.symm)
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
    have h1 := H.achronal hC (hvW u hu) (hvW u' hu') ((hvt u hu).trans (hvt u' hu').symm)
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
  set P := t ^ (-p i) with hP
  have hP0 : 0 < P := Real.rpow_pos_of_pos ht.1 _
  have hφ : ContinuousOn (fun u => F.ψ (c u) i.succ - F.ψ z i.succ) (Icc 0 1) :=
    ((continuous_apply i.succ).comp_continuousOn (F.continuousOn_ψ.comp hcont fun u hu => hvW u hu)).sub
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
  let ε := (r - 3 * δ * P) / (4 * δ * (P + 1) + 1)
  have hε : 0 < ε := div_pos (sub_pos.2 hr) (by positivity)
  have hε1 : ε * (4 * δ * (P + 1)) < r - 3 * δ * P := by
    have : ε * (4 * δ * (P + 1) + 1) = r - 3 * δ * P := div_mul_cancel₀ _ (by positivity)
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
  have hEi := (norm_le_pi_norm E i.succ).trans h2
  have h3 : fderiv ℝ F.ψ (c u) (c s - c u) 0 = -E 0 := by
    have a1 : F.ψ (c s) 0 = t := hvt s hsI
    have a2 : F.ψ (c u) 0 = t := hvt u hu'
    simp only [hE, Pi.sub_apply, a1, a2]; ring
  have h4 := dx_bound (hvW u hu') (c s - c u) i (A := 3 * δ * (s - u)) (by positivity) (by
    rw [hw]
    have := mul_le_mul_of_nonneg_left hS (sq_nonneg (s - u))
    have := mul_nonneg (sq_nonneg δ) (sq_nonneg (s - u))
    nlinarith)
  change |fderiv ℝ F.ψ (c u) (c s - c u) i.succ| ≤ F.ψ (c u) 0 ^ (-p i) * _ at h4
  rw [show F.ψ (c u) 0 = t from hvt u hu', ← hP, h3, abs_neg] at h4
  rw [Real.norm_eq_abs] at hE0 hEi
  have h5 := mul_le_mul_of_nonneg_left hE0 hP0.le
  have h6 : F.ψ (c s) i.succ - F.ψ (c u) i.succ = E i.succ + fderiv ℝ F.ψ (c u) (c s - c u) i.succ := by
    simp only [hE, Pi.sub_apply]; ring
  rw [slope_def_field, div_lt_iff₀ hsu, sub_sub_sub_cancel_right, h6]
  have h7 := le_of_abs_le hEi
  have h8 := le_of_abs_le h4
  have h9 := mul_lt_mul_of_pos_right hε1 hsu
  have h10 : ε * (4 * δ * (P + 1)) * (s - u) = ε * (4 * δ * (s - u)) + P * (ε * (4 * δ * (s - u))) := by ring
  rw [mul_add] at h8
  rw [h10] at h9
  linarith

end Corner

/-- **No continuous extension with a negative exponent.** All exponents are in `(-1,1)`, at least one is
negative. No relation between the exponents is assumed. -/
theorem no_local_extension_kas_neg (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1) (hneg : ∃ i, p i < 0) :
    ¬ Nonempty (LocalExtension (pos n) (kas p)) := by
  rintro ⟨E⟩
  have hC := causal_kas_gen h0 h1
  obtain ⟨i, hi⟩ := hneg
  obtain ⟨F, R, hR, hU, hg, hn, hc⟩ := E.exists_ochart hC
  have H : Corner F R := ⟨hR, hU, hg, hn, hc⟩
  have hW0 : ∀ v, 0 < v → v ≤ R / 4 → v • (e0 : V n) ∈ F.W := fun v a b => H.vert_mem hC a (by linarith)
  obtain ⟨x₀, hσ⟩ := H.vert_lim hC h1 H.zero_mem H.not_mem (r := R / 4) (by linarith) fun v a b => by
    rw [zero_add]; exact hW0 v a b
  simp only [zero_add] at hσ
  have hδ : 0 < R / 8 := by linarith
  obtain ⟨η, hη, hcap⟩ := H.capture_shift hC h1 hσ hδ (by linarith)
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice hC h1 hδ (by linarith) i
  have l0 := tendsto_pi_nhds.1 hσ 0
  have l1 : Tendsto (fun v : ℝ => 3 * (R / 8) * F.ψ (v • e0) 0 ^ (-p i)) (𝓝[>] 0) (𝓝 0) := by
    have := (l0.rpow_const (p := -p i) (Or.inr (by linarith))).const_mul (3 * (R / 8))
    rwa [vc_zero, Real.zero_rpow (by linarith), mul_zero] at this
  obtain ⟨s, h2, h3, h4⟩ := ((l1.eventually (gt_mem_nhds hη)).and ((l0.eventually (gt_mem_nhds ht₀)).and
    (Ioo_mem_nhdsGT hδ))).exists
  obtain ⟨z, ⟨hz, hzb⟩, hzs⟩ := hcap (Pi.single i η) (fun j => by
    by_cases h : j = i
    · subst h; simp [abs_of_pos hη]
    · simp [h, hη.le]) s h4
  have hsW := hW0 s h4.1 (by linarith [h4.2])
  have h5 := hsl _ ⟨F.maps _ hsW, h3⟩ (s • e0) ⟨hsW, by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos h4.1]; linarith [h4.2]⟩ z ⟨hz, hzb.1.le, hzb.2.le⟩ rfl (by
      rw [hzs, Pi.add_apply, vc_zero, add_zero])
  rw [hzs, Pi.add_apply, vc_succ, Pi.single_eq_same, add_sub_cancel_left] at h5
  linarith

/-- The exponents of a vacuum Kasner solution that is not flat: all in `(-1,1)`, at least one negative. -/
theorem kasner_exponents (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) (hflat : ∀ i, p ≠ Pi.single i 1) :
    (∀ i, -1 < p i) ∧ (∀ i, p i < 1) ∧ ∃ i, p i < 0 := by
  -- if one exponent has absolute value `1`, the others are `0`
  have key : ∀ i, 1 ≤ p i ^ 2 → p = Pi.single i 1 := fun i hi => by
    have h3 := Finset.add_sum_erase Finset.univ (fun i => p i ^ 2) (Finset.mem_univ i)
    have h4 : ∑ j ∈ Finset.univ.erase i, p j ^ 2 = 0 :=
      le_antisymm (by linarith) (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    have h5 : ∀ j, j ≠ i → p j = 0 := fun j hj => pow_eq_zero_iff two_ne_zero |>.1
      ((Finset.sum_eq_zero_iff_of_nonneg fun _ _ => sq_nonneg _).1 h4 j (Finset.mem_erase.2 ⟨hj, Finset.mem_univ j⟩))
    have h6 : p i = 1 := by rwa [Finset.sum_eq_single i (fun j _ hj => h5 j hj) (by simp)] at h1
    funext j
    by_cases hj : j = i
    · rw [hj, h6, Pi.single_eq_same]
    · rw [h5 j hj, Pi.single_eq_of_ne hj]
  have hlt : ∀ i, p i ^ 2 < 1 := fun i => not_le.1 fun h => hflat i (key i h)
  have hl : ∀ i, -1 < p i := fun i => by nlinarith [hlt i]
  have hr : ∀ i, p i < 1 := fun i => by nlinarith [hlt i]
  refine ⟨hl, hr, ?_⟩
  by_contra hcon
  push Not at hcon
  have h3 : ∑ i, p i * (1 - p i) = 0 := by
    have : ∑ i, p i * (1 - p i) = ∑ i, p i - ∑ i, p i ^ 2 := by
      rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun i _ => by ring
    rw [this, h1, h2, sub_self]
  have h4 := (Finset.sum_eq_zero_iff_of_nonneg fun i _ => mul_nonneg (hcon i) (sub_pos.2 (hr i)).le).1 h3
  have h5 : ∑ i, p i = 0 := Finset.sum_eq_zero fun i hi => (mul_eq_zero.1 (h4 i hi)).resolve_right (sub_pos.2 (hr i)).ne'
  linarith

/-- **Vacuum Kasner solutions that are not flat have no continuous extension.** `Σ pᵢ = Σ pᵢ² = 1`, and `p` is not
one of the vectors `(1,0,…,0), …, (0,…,0,1)`. -/
theorem no_local_extension_kasner_vacuum (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1)
    (hflat : ∀ i, p ≠ Pi.single i 1) : ¬ Nonempty (LocalExtension (pos n) (kas p)) := by
  obtain ⟨a, b, c⟩ := kasner_exponents h1 h2 hflat
  exact no_local_extension_kas_neg a b c

end Flrw.Gen
