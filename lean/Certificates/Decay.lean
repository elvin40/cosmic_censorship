import Certificates.Cone

/-! # From `rate + V′ ≥ 0` to the inequality on one cone (W4_PROOF.md 4.2, 4.4)

Class of profiles: `γ` continuous with `|γ(t)| ≤ C/(1+t)²` for `t ≥ 0`. This contains all `C¹` data. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- The class of profiles on one cone. -/
structure Profile (γ : ℝ → ℝ) (C : ℝ) : Prop where
  cont : Continuous γ
  bound : ∀ t, 0 ≤ t → |γ t| ≤ C / (1 + t) ^ 2

/-- A continuous function is bounded on a box. -/
theorem box_bound {n : ℕ} {Ψ : (Fin n → ℝ) → ℝ} (h : Continuous Ψ) (M : ℝ) :
    ∃ k, 0 ≤ k ∧ ∀ x : Fin n → ℝ, (∀ i, |x i| ≤ M) → |Ψ x| ≤ k := by
  obtain ⟨k, hk⟩ := (isCompact_univ_pi fun _ : Fin n => isCompact_Icc (a := -M) (b := M)).exists_bound_of_continuousOn
    h.continuousOn
  refine ⟨max k 0, le_max_right _ _, fun x hx => (hk x ?_).trans (le_max_left _ _)⟩
  exact fun i _ => abs_le.1 (hx i)

theorem weight_deriv {t : ℝ} (ht : 0 ≤ t) :
    HasDerivAt (fun s : ℝ => -(1 + s)⁻¹) (1 / (1 + t) ^ 2) t := by
  have h : (1 + t) ≠ 0 := by positivity
  exact (((hasDerivAt_id' t).const_add 1).fun_inv h).fun_neg.congr_deriv (by field_simp)

theorem weight_tendsto : Tendsto (fun s : ℝ => -(1 + s)⁻¹) atTop (𝓝 0) := by
  simpa using (tendsto_inv_atTop_zero.comp (tendsto_const_nhds.add_atTop tendsto_id :
    Tendsto (fun s : ℝ => 1 + s) atTop atTop)).neg

theorem weight_integrable : IntegrableOn (fun t : ℝ => 1 / (1 + t) ^ 2) (Ioi 0) :=
  integrableOn_Ioi_deriv_of_nonneg' (fun _ ht => weight_deriv ht) (fun _ _ => by positivity) weight_tendsto

theorem weight_integral : ∫ t in Ioi (0 : ℝ), 1 / (1 + t) ^ 2 = 1 := by
  rw [integral_Ioi_of_hasDerivAt_of_nonneg' (fun _ ht => weight_deriv ht) (fun _ _ => by positivity)
    weight_tendsto]
  norm_num

/-- A continuous function dominated by `k/(1+t)²` is integrable on `(0,∞)`. -/
theorem dom_integrable {f : ℝ → ℝ} (hf : Continuous f) {k : ℝ}
    (h : ∀ t, 0 ≤ t → |f t| ≤ k * (1 / (1 + t) ^ 2)) : IntegrableOn f (Ioi 0) :=
  (weight_integrable.const_mul k).mono' hf.aestronglyMeasurable
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht => h t (le_of_lt ht)))

/-- Its running integrals are at most `k`. -/
theorem dom_integral {f : ℝ → ℝ} (hf : Continuous f) {k : ℝ}
    (h : ∀ t, 0 ≤ t → |f t| ≤ k * (1 / (1 + t) ^ 2)) {d : ℝ} (hd : 0 ≤ d) :
    |∫ t in (0 : ℝ)..d, f t| ≤ k := by
  have hk : 0 ≤ k := by simpa using (abs_nonneg _).trans (h 0 le_rfl)
  have hi := dom_integrable hf h
  calc |∫ t in (0 : ℝ)..d, f t| ≤ ∫ t in Ioc 0 d, |f t| := by
        rw [integral_of_le hd]; exact abs_integral_le_integral_abs
    _ ≤ ∫ t in Ioi (0 : ℝ), |f t| := setIntegral_mono_set hi.abs
        (Eventually.of_forall fun _ => abs_nonneg _) (Eventually.of_forall fun _ h => h.1)
    _ ≤ ∫ t in Ioi (0 : ℝ), k * (1 / (1 + t) ^ 2) := setIntegral_mono_on hi.abs
        (weight_integrable.const_mul k) measurableSet_Ioi fun t ht => h t (le_of_lt ht)
    _ = k := by rw [MeasureTheory.integral_const_mul, weight_integral, mul_one]

/-- `|∫₀ᵈ f| ≤ k d` if `|f| ≤ k` on `[0,d]`. -/
theorem sup_integral {f : ℝ → ℝ} {k d : ℝ} (hd : 0 ≤ d) (h : ∀ t, 0 ≤ t → t ≤ d → |f t| ≤ k) :
    |∫ t in (0 : ℝ)..d, f t| ≤ k * d := by
  have := norm_integral_le_of_norm_le_const (a := 0) (b := d) (f := f) (C := k) fun t ht => by
    rw [uIoc_of_le hd] at ht; exact h t ht.1.le ht.2
  simpa [abs_of_nonneg hd] using this

section
variable {γ : ℝ → ℝ} {C : ℝ} (h : Profile γ C)
include h

theorem Profile.C_nonneg : 0 ≤ C := by simpa using (abs_nonneg _).trans (h.bound 0 le_rfl)

theorem Profile.sup_le {t : ℝ} (ht : 0 ≤ t) : |γ t| ≤ C :=
  (h.bound t ht).trans (div_le_self h.C_nonneg (one_le_pow₀ (by linarith)))

theorem Profile.sq_le {t : ℝ} (ht : 0 ≤ t) : γ t ^ 2 ≤ C ^ 2 := by
  rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h.sup_le ht) 2

/-- `(1+t)² γ² ≤ C²/(1+t)²`. -/
theorem Profile.dom {t : ℝ} (ht : 0 ≤ t) : (1 + t) ^ 2 * γ t ^ 2 ≤ C ^ 2 * (1 / (1 + t) ^ 2) := by
  have h1 : γ t ^ 2 ≤ (C / (1 + t) ^ 2) ^ 2 := by
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h.bound t ht) 2
  calc _ ≤ (1 + t) ^ 2 * (C / (1 + t) ^ 2) ^ 2 := by gcongr
    _ = _ := by field_simp

theorem Profile.dom0 {t : ℝ} (ht : 0 ≤ t) : |γ t ^ 2| ≤ C ^ 2 * (1 / (1 + t) ^ 2) := by
  rw [abs_of_nonneg (sq_nonneg _)]
  refine le_trans ?_ (h.dom ht); nlinarith [sq_nonneg (γ t), mul_nonneg ht (sq_nonneg (γ t))]
theorem Profile.dom1 {t : ℝ} (ht : 0 ≤ t) : |t * γ t ^ 2| ≤ C ^ 2 * (1 / (1 + t) ^ 2) := by
  rw [abs_of_nonneg (by positivity)]
  refine le_trans ?_ (h.dom ht); nlinarith [sq_nonneg (γ t), mul_nonneg ht (sq_nonneg (γ t)), sq_nonneg (t * γ t)]
theorem Profile.dom2 {t : ℝ} (ht : 0 ≤ t) : |t ^ 2 * γ t ^ 2| ≤ C ^ 2 * (1 / (1 + t) ^ 2) := by
  rw [abs_of_nonneg (by positivity)]
  refine le_trans ?_ (h.dom ht); nlinarith [sq_nonneg (γ t), mul_nonneg ht (sq_nonneg (γ t)), sq_nonneg (t * γ t)]

theorem Profile.int0 : IntegrableOn (fun t => γ t ^ 2) (Ioi 0) :=
  dom_integrable (h.cont.pow 2) fun _ => h.dom0
theorem Profile.int1 : IntegrableOn (fun t => t * γ t ^ 2) (Ioi 0) :=
  dom_integrable (continuous_id.mul (h.cont.pow 2)) fun _ => h.dom1

theorem Profile.J_le {d : ℝ} (hd : 0 ≤ d) : |J γ d| ≤ C :=
  dom_integral h.cont (fun t ht => by simpa [div_eq_mul_inv] using h.bound t ht) hd
theorem Profile.S₀_le {d : ℝ} (hd : 0 ≤ d) : |S₀ γ d| ≤ C ^ 2 :=
  dom_integral ((continuous_id.pow 2).mul (h.cont.pow 2)) (fun _ => h.dom2) hd
theorem Profile.S₁_le {d : ℝ} (hd : 0 ≤ d) : |S₁ γ d| ≤ C ^ 2 :=
  dom_integral (continuous_id.mul (h.cont.pow 2)) (fun _ => h.dom1) hd
theorem Profile.G_le {d : ℝ} (hd : 0 ≤ d) : |G γ d| ≤ C ^ 2 :=
  dom_integral (h.cont.pow 2) (fun _ => h.dom0) hd

omit h in
theorem E_nonneg : 0 ≤ E γ := setIntegral_nonneg measurableSet_Ioi fun _ _ => sq_nonneg _
omit h in
theorem G_nonneg {d : ℝ} (hd : 0 ≤ d) : 0 ≤ G γ d := integral_nonneg hd fun _ _ => sq_nonneg _

theorem Profile.G_tendsto : Tendsto (G γ) atTop (𝓝 (E γ)) :=
  intervalIntegral_tendsto_integral_Ioi 0 h.int0 tendsto_id
theorem Profile.S₁_tendsto : Tendsto (S₁ γ) atTop (𝓝 (K γ)) :=
  intervalIntegral_tendsto_integral_Ioi 0 h.int1 tendsto_id

theorem Profile.E_le : E γ ≤ C ^ 2 :=
  le_of_tendsto h.G_tendsto ((eventually_ge_atTop 0).mono fun _ hd => (abs_le.1 (h.G_le hd)).2)

theorem Profile.tail_eq {d : ℝ} (hd : 0 ≤ d) : tail γ d = ∫ t in Ioi d, γ t ^ 2 := by
  unfold tail E G
  rw [integral_of_le hd, sub_eq_iff_eq_add', ← setIntegral_union (Ioc_disjoint_Ioi le_rfl)
    measurableSet_Ioi (h.int0.mono_set fun _ h => h.1) (h.int0.mono_set (Ioi_subset_Ioi hd)),
    Ioc_union_Ioi_eq_Ioi hd]

theorem Profile.tail_abs {d : ℝ} (hd : 0 < d) : |tail γ d| ≤ C ^ 2 := by
  rw [abs_of_nonneg (tail_nonneg h.int0 hd)]
  have := G_nonneg (γ := γ) hd.le
  have := h.E_le
  unfold tail; linarith

/-- The tail decays: `d² ∫_d^∞ γ² ≤ C²`. -/
theorem Profile.tail_sq {d : ℝ} (hd : 0 < d) : |d ^ 2 * tail γ d| ≤ C ^ 2 := by
  rw [abs_of_nonneg (mul_nonneg (sq_nonneg _) (tail_nonneg h.int0 hd)), h.tail_eq hd.le,
    ← MeasureTheory.integral_const_mul]
  calc ∫ t in Ioi d, d ^ 2 * γ t ^ 2 ≤ ∫ t in Ioi d, C ^ 2 * (1 / (1 + t) ^ 2) := by
        refine setIntegral_mono_on ((h.int0.mono_set (Ioi_subset_Ioi hd.le)).const_mul _)
          ((weight_integrable.mono_set (Ioi_subset_Ioi hd.le)).const_mul _) measurableSet_Ioi ?_
        intro t ht
        have ht' : d < t := ht
        refine le_trans ?_ ((le_abs_self _).trans (h.dom2 (hd.trans ht').le))
        gcongr
    _ ≤ ∫ t in Ioi (0 : ℝ), C ^ 2 * (1 / (1 + t) ^ 2) :=
        setIntegral_mono_set (weight_integrable.const_mul _)
          (Eventually.of_forall fun _ => by positivity)
          (Eventually.of_forall (Ioi_subset_Ioi hd.le))
    _ = C ^ 2 := by rw [MeasureTheory.integral_const_mul, weight_integral, mul_one]

theorem Profile.P_abs {d : ℝ} (hd : 0 < d) : |P γ d| ≤ |G γ d| := by
  rw [abs_of_nonneg (P_nonneg h.cont hd), abs_of_nonneg (G_nonneg hd.le)]
  unfold P; have : 0 ≤ J γ d ^ 2 / d := by positivity
  linarith

/-- Bounds near `d = 0`: all scaled variables stay in a box. -/
theorem Profile.near {d : ℝ} (hd : 0 < d) :
    |J γ d / d| ≤ C ∧ |B γ d / d ^ 2| ≤ C ∧ |P γ d / d| ≤ C ^ 2 ∧ |N γ d / d ^ 3| ≤ C ^ 2 ∧
      |S₀ γ d / d ^ 3| ≤ C ^ 2 ∧ |S₁ γ d / d ^ 2| ≤ C ^ 2 := by
  have hC := h.C_nonneg
  have j : ∀ t, 0 ≤ t → |J γ t| ≤ C * t := fun t ht => sup_integral ht fun s hs _ => h.sup_le hs
  have dv : ∀ {x k y : ℝ}, 0 < y → |x| ≤ k * y → |x / y| ≤ k := fun hy hx => by
    rw [abs_div, abs_of_pos hy]; exact (div_le_iff₀ hy).2 hx
  refine ⟨dv hd (j d hd.le), dv (by positivity) ?_, dv hd ((h.P_abs hd).trans ?_),
    dv (by positivity) ?_, dv (by positivity) ?_, dv (by positivity) ?_⟩
  · refine (sup_integral (k := C * d) hd.le fun t h0 h1 => (j t h0).trans (by gcongr)).trans_eq (by ring)
  · exact sup_integral hd.le fun t h0 _ => by rw [abs_of_nonneg (sq_nonneg _)]; exact h.sq_le h0
  · refine (sup_integral (k := (C * d) ^ 2) hd.le fun t h0 h1 => ?_).trans_eq (by ring)
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) ((j t h0).trans (by gcongr)) 2
  · refine (sup_integral (k := d ^ 2 * C ^ 2) hd.le fun t h0 h1 => ?_).trans_eq (by ring)
    rw [abs_of_nonneg (by positivity)]; have := h.sq_le h0; gcongr
  · refine (sup_integral (k := d * C ^ 2) hd.le fun t h0 h1 => ?_).trans_eq (by ring)
    rw [abs_of_nonneg (by positivity)]; have := h.sq_le h0; gcongr

/-- Bounds for large `d`. -/
theorem Profile.far {d : ℝ} (hd : 0 < d) :
    |B γ d / d| ≤ C ∧ |P γ d| ≤ C ^ 2 ∧ |N γ d / d| ≤ C ^ 2 := by
  have dv : ∀ {x k y : ℝ}, 0 < y → |x| ≤ k * y → |x / y| ≤ k := fun hy hx => by
    rw [abs_div, abs_of_pos hy]; exact (div_le_iff₀ hy).2 hx
  refine ⟨dv hd (sup_integral hd.le fun t h0 _ => h.J_le h0), (h.P_abs hd).trans (h.G_le hd.le),
    dv hd (sup_integral hd.le fun t h0 _ => ?_)⟩
  rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (h.J_le h0) 2

theorem Profile.P_tendsto : Tendsto (P γ) atTop (𝓝 (E γ)) := by
  have : Tendsto (fun d => J γ d ^ 2 / d) atTop (𝓝 0) := by
    refine squeeze_zero' ((eventually_gt_atTop 0).mono fun d hd => by positivity)
      ((eventually_gt_atTop 0).mono fun d hd => ?_) ((tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul (C ^ 2) |>.trans_eq (by simp))
    rw [div_eq_mul_inv, ← sq_abs]
    gcongr; exact h.J_le hd.le
  show Tendsto (fun d => G γ d - J γ d ^ 2 / d) atTop (𝓝 (E γ))
  simpa using h.G_tendsto.sub this

theorem Profile.tail_tendsto : Tendsto (tail γ) (𝓝[>] 0) (𝓝 (E γ)) := by
  have hG : Continuous (G γ) := continuous_iff_continuousAt.2 fun d => (G_deriv h.cont d).continuousAt
  have : Tendsto (tail γ) (𝓝 0) (𝓝 (E γ - G γ 0)) := (continuous_const.sub hG).tendsto 0
  simpa [G] using this.mono_left nhdsWithin_le_nhds

end

/-- If `rate + V′ ≥ 0`, then `∫ rate ≥ V(0+) − V(∞)`. -/
theorem integral_ge {f V : ℝ → ℝ} {l₀ l₁ : ℝ} (hc : ContinuousOn f (Ioi 0))
    (hf : IntegrableOn f (Ioi 0)) (hV : ∀ d, 0 < d → ∃ V', HasDerivAt V V' d ∧ 0 ≤ f d + V')
    (h0 : Tendsto V (𝓝[>] 0) (𝓝 l₀)) (h1 : Tendsto V atTop (𝓝 l₁)) :
    l₀ - l₁ ≤ ∫ d in Ioi (0 : ℝ), f d := by
  have ii : ∀ d, 0 ≤ d → IntervalIntegrable f volume 0 d := fun d hd =>
    (intervalIntegrable_iff_integrableOn_Ioc_of_le hd).2 (hf.mono_set fun _ h => h.1)
  let F : ℝ → ℝ := fun d => ∫ t in (0 : ℝ)..d, f t
  have hF : ∀ d, 0 < d → HasDerivAt F (f d) d := fun d hd =>
    integral_hasDerivAt_right (ii d hd.le)
      (hc.stronglyMeasurableAtFilter isOpen_Ioi d hd) (hc.continuousAt (Ioi_mem_nhds hd))
  have mono : MonotoneOn (fun d => F d + V d) (Ioi 0) := by
    choose! V' hV' using hV
    refine monotoneOn_of_deriv_nonneg (convex_Ioi 0)
      (fun d hd => ((hF d hd).add (hV' d hd).1).continuousAt.continuousWithinAt) ?_ ?_
    · intro d hd; rw [interior_Ioi] at hd
      exact ((hF d hd).add (hV' d hd).1).differentiableAt.differentiableWithinAt
    · intro d hd; rw [interior_Ioi] at hd
      rw [((hF d hd).fun_add (hV' d hd).1).deriv]; exact (hV' d hd).2
  have F0 : Tendsto F (𝓝[>] 0) (𝓝 0) := by
    have : ContinuousWithinAt F (Icc 0 1) 0 :=
      (continuousOn_primitive_interval' (ii 1 zero_le_one) (by simp)).mono
        (by rw [uIcc_of_le zero_le_one]) 0 (by simp)
    have h2 : Tendsto F (𝓝[Icc 0 1] 0) (𝓝 0) := by simpa [F, ContinuousWithinAt] using this
    refine h2.mono_left ?_
    rw [← nhdsWithin_Ioc_eq_nhdsGT zero_lt_one]
    exact nhdsWithin_mono _ Ioc_subset_Icc_self
  have F1 : Tendsto F atTop (𝓝 (∫ d in Ioi (0 : ℝ), f d)) :=
    intervalIntegral_tendsto_integral_Ioi 0 hf tendsto_id
  have a0 := F0.add h0
  have a1 := F1.add h1
  have key : 0 + l₀ ≤ (∫ d in Ioi (0 : ℝ), f d) + l₁ := by
    refine le_of_tendsto a0 (eventually_mem_nhdsWithin.mono fun x (hx : 0 < x) => ?_)
    refine ge_of_tendsto a1 ((eventually_ge_atTop x).mono fun y hy => ?_)
    exact mono hx (hx.trans_le hy) hy
  linarith

/-- `rate` in the variables that are bounded near `d = 0`. -/
noncomputable def rateNear (μ a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 0 ^ 2 * x 3 * x 6 + x 0 * (x 4 + x 0 * x 1 ^ 2) * x 5 - (x 4 + x 0 * x 1 ^ 2) ^ 2 / 2
    + (3 / 2 - μ) * x 4 ^ 2 + 2 * a * x 0 * x 3 * x 7 - 2 * a * x 0 * x 3 * x 1 * x 2 + a ^ 2 * x 3 ^ 2

/-- `d² · rate` in the variables that are bounded for large `d`. -/
noncomputable def rateFar (μ a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 3 * (x 6 + 2 * a * x 7) + (x 4 * x 0 + x 1 ^ 2) * x 5 - (x 4 * x 0 + x 1 ^ 2) ^ 2 / 2
    + (3 / 2 - μ) * x 0 ^ 2 * x 4 ^ 2 - 2 * a * x 3 * x 1 * x 2 + a ^ 2 * x 3 ^ 2

section
variable {γ : ℝ → ℝ} {C : ℝ} (h : Profile γ C)
include h

/-- The vector of bounded variables near `0`. -/
theorem Profile.near_box : ∃ M, ∀ d, 0 < d → d ≤ 1 → ∀ i, |(![d, J γ d / d, B γ d / d ^ 2, P γ d / d,
    tail γ d, N γ d / d ^ 3, S₀ γ d / d ^ 3, S₁ γ d / d ^ 2] : Fin 8 → ℝ) i| ≤ M := by
  refine ⟨1 + C + C ^ 2, fun d hd hd1 i => ?_⟩
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h.near hd
  have h7 := h.tail_abs hd
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  have h8 : |d| ≤ 1 := by rwa [abs_of_pos hd]
  fin_cases i <;> simp <;> linarith

/-- The vector of bounded variables for large `d`. -/
theorem Profile.far_box : ∃ M, ∀ d, 1 ≤ d → ∀ i, |(![d⁻¹, J γ d, B γ d / d, P γ d,
    d ^ 2 * tail γ d, N γ d / d, S₀ γ d, S₁ γ d] : Fin 8 → ℝ) i| ≤ M := by
  refine ⟨1 + C + C ^ 2, fun d hd1 i => ?_⟩
  have hd : 0 < d := by linarith
  obtain ⟨h1, h2, h3⟩ := h.far hd
  have h4 := h.tail_sq hd
  have h5 := h.J_le hd.le
  have h6 := h.S₀_le hd.le
  have h7 := h.S₁_le hd.le
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  have h8 : |d⁻¹| ≤ 1 := by rw [abs_of_pos (by positivity)]; exact inv_le_one_of_one_le₀ hd1
  fin_cases i
  · exact h8.trans (by linarith)
  · exact h5.trans (by linarith)
  · exact h1.trans (by linarith)
  · exact h2.trans (by linarith)
  · exact h4.trans (by linarith)
  · exact h3.trans (by linarith)
  · exact h6.trans (by linarith)
  · exact h7.trans (by linarith)

theorem Profile.rate_continuousOn (μ a : ℝ) : ContinuousOn (rate γ μ a) (Ioi 0) := by
  intro d hd
  have hd' : d ≠ 0 := ne_of_gt hd
  have j := (J_deriv h.cont d).continuousAt
  have b := (B_deriv h.cont d).continuousAt
  have n := (N_deriv h.cont d).continuousAt
  have s0 := (S₀_deriv h.cont d).continuousAt
  have s1 := (S₁_deriv h.cont d).continuousAt
  have g := (G_deriv h.cont d).continuousAt
  have i : ContinuousAt (fun t : ℝ => t) d := continuousAt_id
  have q := (j.fun_pow 2).div i hd'
  have p : ContinuousAt (P γ) d := g.sub q
  have t : ContinuousAt (tail γ) d := continuousAt_const.sub g
  have l := t.fun_add q
  have hd2 : d ^ 2 ≠ 0 := pow_ne_zero 2 hd'
  have hd3 : d ^ 3 ≠ 0 := pow_ne_zero 3 hd'
  have c : ∀ x : ℝ, ContinuousAt (fun _ : ℝ => x) d := fun _ => continuousAt_const
  exact ((((((p.fun_mul (s0.fun_add ((c (2 * a)).fun_mul s1))).div (i.fun_pow 2) hd2).fun_add
    (l.fun_mul (n.div (i.fun_pow 2) hd2))).fun_sub ((l.fun_pow 2).div_const 2)).fun_add
    ((c (3 / 2 - μ)).fun_mul (t.fun_pow 2))).fun_sub
    (((((c (2 * a)).fun_mul p).fun_mul j).fun_mul b).div (i.fun_pow 3) hd3)).fun_add
    (((c (a ^ 2)).fun_mul (p.fun_pow 2)).div (i.fun_pow 2) hd2) |>.continuousWithinAt

theorem Profile.rate_integrable (μ a : ℝ) : IntegrableOn (rate γ μ a) (Ioi 0) := by
  obtain ⟨M, hM⟩ := h.near_box
  obtain ⟨M', hM'⟩ := h.far_box
  obtain ⟨k, -, hk⟩ := box_bound (Ψ := rateNear μ a) (by unfold rateNear; fun_prop) M
  obtain ⟨k', -, hk'⟩ := box_bound (Ψ := rateFar μ a) (by unfold rateFar; fun_prop) M'
  have hc := h.rate_continuousOn μ a
  rw [← Ioc_union_Ioi_eq_Ioi zero_le_one]
  refine IntegrableOn.union ?_ ?_
  · have hkc : IntegrableOn (fun _ : ℝ => k) (Ioc (0 : ℝ) 1) := integrableOn_const (by simp)
    refine hkc.mono' ((hc.mono Ioc_subset_Ioi_self).aestronglyMeasurable measurableSet_Ioc) ?_
    refine (ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall fun d hd => ?_)
    have hd0 : d ≠ 0 := ne_of_gt hd.1
    refine le_of_eq_of_le ?_ (hk _ (hM d hd.1 hd.2))
    rw [Real.norm_eq_abs]; congr 1
    simp [rateNear, rate]; field_simp; ring
  · have hw : IntegrableOn (fun d : ℝ => k' * d ^ (-2 : ℝ)) (Ioi 1) :=
      (integrableOn_Ioi_rpow_of_lt (by norm_num) zero_lt_one).const_mul _
    refine hw.mono' ((hc.mono (Ioi_subset_Ioi zero_le_one)).aestronglyMeasurable measurableSet_Ioi) ?_
    refine (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun d (hd : 1 < d) => ?_)
    have hp : 0 < d := by linarith
    have hd0 : d ≠ 0 := hp.ne'
    have := hk' _ (hM' d hd.le)
    rw [Real.rpow_neg hp.le, Real.norm_eq_abs, ← div_eq_mul_inv, le_div_iff₀ (by positivity)]
    refine le_of_eq_of_le ?_ this
    rw [show d ^ (2 : ℝ) = d ^ 2 by norm_cast]
    rw [← abs_of_pos (show 0 < d ^ 2 by positivity), ← abs_mul, abs_of_pos (show 0 < d ^ 2 by positivity)]
    congr 1
    simp [rateFar, rate]; field_simp

end

/-- `storage` as a polynomial in the scaled variables. -/
noncomputable def stor (v₀ v₁ : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ) (a t U b p e m s₀ s₁ : ℝ) : ℝ :=
  t ^ 3 * v₀ U b p e m s₀ s₁ + a * t ^ 2 * v₁ U b p e m s₀ s₁ + a ^ 2 * t * p ^ 2

/-- One-cone inequality from a storage function with given limits at `0` and `∞`. -/
theorem Phi_ge {v₀ v₁ : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ} {μ κ c₀ c₁ a C : ℝ} {γ : ℝ → ℝ}
    {Ψ₀ Ψ₁ : (Fin 8 → ℝ) → ℝ} (h : Profile γ C)
    (hV : ∀ d, 0 < d → ∃ V', HasDerivAt (storage v₀ v₁ γ a) V' d ∧ 0 ≤ rate γ μ a d + V')
    (hΨ₀ : Continuous Ψ₀) (hΨ₁ : Continuous Ψ₁)
    (h₀ : ∀ t U b p T m s₀ s₁ : ℝ, t ≠ 0 → stor v₀ v₁ a t U b p (T / t) m s₀ s₁
      = c₀ * a * T ^ 2 + t * Ψ₀ ![t, U, b, p, T, m, s₀, s₁])
    (h₁ : ∀ t J β P y n S₀ S₁ : ℝ, t ≠ 0 → stor v₀ v₁ a t (J / t) (β / t) (P / t) (y / t ^ 3)
        (n / t ^ 2) (S₀ / t ^ 3) (S₁ / t ^ 2)
      = -κ * P * S₁ + c₁ * a * P ^ 2 + t⁻¹ * Ψ₁ ![t⁻¹, J, β, P, y, n, S₀, S₁]) :
    κ * E γ * K γ + (μ + c₀ - c₁) * a * E γ ^ 2 ≤ Phi γ μ a := by
  obtain ⟨M, hM⟩ := h.near_box
  obtain ⟨M', hM'⟩ := h.far_box
  obtain ⟨k, -, hk⟩ := box_bound hΨ₀ M
  obtain ⟨k', -, hk'⟩ := box_bound hΨ₁ M'
  have l0 : Tendsto (storage v₀ v₁ γ a) (𝓝[>] 0) (𝓝 (c₀ * a * E γ ^ 2)) := by
    have z : Tendsto (fun d => d * Ψ₀ ![d, J γ d / d, B γ d / d ^ 2, P γ d / d,
        tail γ d, N γ d / d ^ 3, S₀ γ d / d ^ 3, S₁ γ d / d ^ 2]) (𝓝[>] 0) (𝓝 0) := by
      refine squeeze_zero_norm' (a := fun d => d * k) ?_ ?_
      · filter_upwards [Ioc_mem_nhdsGT zero_lt_one] with d hd
        rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hd.1]
        exact mul_le_mul_of_nonneg_left (hk _ (hM d hd.1 hd.2)) hd.1.le
      · have : Tendsto (fun d : ℝ => d * k) (𝓝 0) (𝓝 (0 * k)) := (continuous_mul_const k).tendsto 0
        simpa using this.mono_left nhdsWithin_le_nhds
    have := ((h.tail_tendsto.pow 2).const_mul (c₀ * a)).add z
    rw [add_zero] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
    exact (h₀ d _ _ _ _ _ _ _ hd.ne').symm
  have l1 : Tendsto (storage v₀ v₁ γ a) atTop (𝓝 (-κ * E γ * K γ + c₁ * a * E γ ^ 2)) := by
    have z : Tendsto (fun d => d⁻¹ * Ψ₁ ![d⁻¹, J γ d, B γ d / d, P γ d,
        d ^ 2 * tail γ d, N γ d / d, S₀ γ d, S₁ γ d]) atTop (𝓝 0) := by
      refine squeeze_zero_norm' (a := fun d => d⁻¹ * k') ?_ ?_
      · filter_upwards [eventually_ge_atTop 1] with d hd
        have hd0 : 0 < d⁻¹ := by positivity
        rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos hd0]
        exact mul_le_mul_of_nonneg_left (hk' _ (hM' d hd)) hd0.le
      · simpa using (tendsto_inv_atTop_zero (𝕜 := ℝ)).mul_const k'
    have := (((h.P_tendsto.const_mul (-κ)).mul h.S₁_tendsto).add
      ((h.P_tendsto.pow 2).const_mul (c₁ * a))).add z
    rw [add_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with d hd
    have hd0 := hd.ne'
    refine (h₁ d _ _ _ _ _ _ _ hd0).symm.trans ?_
    unfold storage stor
    rw [show B γ d / d / d = B γ d / d ^ 2 by field_simp,
      show N γ d / d / d ^ 2 = N γ d / d ^ 3 by field_simp,
      show d ^ 2 * tail γ d / d ^ 3 = tail γ d / d by field_simp]
  have := integral_ge (h.rate_continuousOn μ a) (h.rate_integrable μ a) hV l0 l1
  unfold Phi; linarith

end Certificates
