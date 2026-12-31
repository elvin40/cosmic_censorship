import Certificates.TwoFieldSum

/-! # One cone: the integrand that comes from the equations equals `source` after integration

This is the content of W4_PROOF.md 2.3 and 2.4 on one cone. `slope γ t = γ − J/t` is `β`.
Two profiles: `γ` belongs to the field that is the source, `δ` to the field that responds.
One field is the case `δ = γ`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- `β(t) = γ(t) − J(t)/t`. -/
noncomputable def slope (γ : ℝ → ℝ) (t : ℝ) : ℝ := γ t - J γ t / t

open TwoField in
/-- The integrand `P_γ/d² · brk_δ`. For `δ = γ` it is `source`. -/
noncomputable def srcP (γ δ : ℝ → ℝ) (a d : ℝ) : ℝ := P γ d / d ^ 2 * brk δ a d

/-- Part of the integrand that contains two cones. -/
noncomputable def kern (γ δ : ℝ → ℝ) (a t : ℝ) : ℝ :=
  -(P γ t / t ^ 2 * (a + t) ^ 2 * tail δ t) + 2 * tail δ t * (a + t) * (∫ s in Ioi t, P γ s / s ^ 2)
    + ∫ s in Ioi t, P γ s / s ^ 2 * (((a + s) * slope δ s) ^ 2 - (a * (J δ s / s) + J δ t) ^ 2)

/-- Part of the integrand on one cone only. -/
noncomputable def selfPart (γ δ : ℝ → ℝ) (a t : ℝ) : ℝ :=
  a * slope δ t ^ 2 * ∫ τ in (0 : ℝ)..t, slope γ τ ^ 2 * (a + τ) / τ

/-! ## Primitives of functions on `(0,∞)` -/

section prim
variable {f : ℝ → ℝ} (hc : ContinuousOn f (Ioi 0)) (hf : IntegrableOn f (Ioi 0))
include hc hf

theorem prim_deriv {d : ℝ} (hd : 0 < d) : HasDerivAt (fun d => ∫ t in (0 : ℝ)..d, f t) (f d) d :=
  integral_hasDerivAt_right
    ((intervalIntegrable_iff_integrableOn_Ioc_of_le hd.le).2 (hf.mono_set fun _ h => h.1))
    (hc.stronglyMeasurableAtFilter isOpen_Ioi d hd) (hc.continuousAt (Ioi_mem_nhds hd))

omit hc in
theorem tail_int {d : ℝ} (hd : 0 ≤ d) :
    ∫ t in Ioi d, f t = (∫ t in Ioi (0 : ℝ), f t) - ∫ t in (0 : ℝ)..d, f t := by
  rw [integral_of_le hd, eq_sub_iff_add_eq', ← setIntegral_union (Ioc_disjoint_Ioi le_rfl)
    measurableSet_Ioi (hf.mono_set fun _ h => h.1) (hf.mono_set (Ioi_subset_Ioi hd)),
    Ioc_union_Ioi_eq_Ioi hd]

theorem tail_deriv {d : ℝ} (hd : 0 < d) : HasDerivAt (fun d => ∫ t in Ioi d, f t) (-f d) d := by
  refine ((prim_deriv hc hf hd).const_sub (∫ t in Ioi (0 : ℝ), f t)).congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hd] with x hx
  exact tail_int hf (le_of_lt hx)

omit hc in
theorem prim_zero : Tendsto (fun d => ∫ t in (0 : ℝ)..d, f t) (𝓝[>] 0) (𝓝 0) := by
  have ii : IntervalIntegrable f volume 0 1 :=
    (intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).2 (hf.mono_set fun _ h => h.1)
  have : ContinuousWithinAt (fun d => ∫ t in (0 : ℝ)..d, f t) (Icc 0 1) 0 :=
    (continuousOn_primitive_interval' ii (by simp)).mono (by rw [uIcc_of_le zero_le_one]) 0 (by simp)
  have h2 : Tendsto (fun d => ∫ t in (0 : ℝ)..d, f t) (𝓝[Icc 0 1] 0) (𝓝 0) := by
    simpa [ContinuousWithinAt] using this
  refine h2.mono_left ?_
  rw [← nhdsWithin_Ioc_eq_nhdsGT zero_lt_one]
  exact nhdsWithin_mono _ Ioc_subset_Icc_self

omit hc in
theorem tail_zero : Tendsto (fun d => ∫ t in Ioi d, f t) (𝓝[>] 0) (𝓝 (∫ t in Ioi (0 : ℝ), f t)) := by
  have := (tendsto_const_nhds (x := ∫ t in Ioi (0 : ℝ), f t)).sub (prim_zero hf)
  rw [sub_zero] at this
  refine this.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  exact (tail_int hf (le_of_lt hx)).symm

end prim

theorem rpow_two_int {t : ℝ} (ht : 0 < t) : IntegrableOn (fun s : ℝ => 1 / s ^ 2) (Ioi t) ∧
    ∫ s in Ioi t, 1 / s ^ 2 = 1 / t := by
  have e : ∀ s ∈ Ioi t, s ^ (-2 : ℝ) = 1 / s ^ 2 := fun s hs => by
    have : 0 < s := ht.trans hs
    rw [Real.rpow_neg this.le, show s ^ (2 : ℝ) = s ^ 2 by norm_cast, one_div]
  refine ⟨(integrableOn_Ioi_rpow_of_lt (by norm_num) ht).congr_fun e measurableSet_Ioi, ?_⟩
  rw [← setIntegral_congr_fun measurableSet_Ioi e, integral_Ioi_rpow_of_lt (by norm_num) ht]
  norm_num [Real.rpow_neg ht.le]

/-- Tail integrals of functions of size `k/s²`. -/
theorem tail_bound {f : ℝ → ℝ} {k t : ℝ} (ht : 0 < t) (h : ∀ s, t < s → |f s| ≤ k * (1 / s ^ 2)) :
    |∫ s in Ioi t, f s| ≤ k / t := by
  obtain ⟨i, e⟩ := rpow_two_int ht
  have := MeasureTheory.norm_integral_le_of_norm_le (f := f) (i.const_mul k)
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun s hs => h s hs))
  rw [MeasureTheory.integral_const_mul, e] at this
  simpa [div_eq_mul_inv] using this

/-- Profiles that are also Lipschitz near the vertex. -/
structure LipProfile (γ : ℝ → ℝ) (C D : ℝ) : Prop extends Profile γ C where
  lip : ∀ s ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, |γ s - γ t| ≤ D * |s - t|

variable {γ : ℝ → ℝ} {C D : ℝ}

theorem LipProfile.D_nonneg (h : LipProfile γ C D) : 0 ≤ D := by
  simpa using (abs_nonneg _).trans (h.lip 0 (by simp) 1 (by simp))

/-- `|γ(s) − J(t)/t| ≤ D t` for `s ≤ t ≤ 1`. -/
theorem LipProfile.near_mean (h : LipProfile γ C D) {s t : ℝ} (hs : 0 ≤ s) (hst : s ≤ t) (ht : 0 < t)
    (h1 : t ≤ 1) : |γ s - J γ t / t| ≤ D * t := by
  have e : γ s - J γ t / t = (∫ τ in (0 : ℝ)..t, (γ s - γ τ)) / t := by
    rw [integral_sub (by simp) (h.cont.intervalIntegrable _ _)]
    simp [J]; field_simp
  rw [e, abs_div, abs_of_pos ht, div_le_iff₀ ht]
  refine sup_integral ht.le fun τ h0 hτ => (h.lip s ⟨hs, hst.trans h1⟩ τ ⟨h0, hτ.trans h1⟩).trans ?_
  have := h.D_nonneg
  gcongr
  rw [abs_le]; constructor <;> linarith

theorem LipProfile.slope_near (h : LipProfile γ C D) {t : ℝ} (ht : 0 < t) (h1 : t ≤ 1) :
    |slope γ t| ≤ D * t := h.near_mean ht.le le_rfl ht h1

/-- `P` as a variance. -/
theorem P_var (hγ : Continuous γ) {d : ℝ} (hd : 0 < d) :
    P γ d = ∫ t in (0 : ℝ)..d, (γ t - J γ d / d) ^ 2 := by
  have i1 : IntervalIntegrable (fun t => γ t ^ 2) volume 0 d := (hγ.pow 2).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun t => 2 * (J γ d / d) * γ t) volume 0 d :=
    (continuous_const.mul hγ).intervalIntegrable _ _
  have : ∫ t in (0 : ℝ)..d, (γ t - J γ d / d) ^ 2
      = ∫ t in (0 : ℝ)..d, (γ t ^ 2 - 2 * (J γ d / d) * γ t + (J γ d / d) ^ 2) := by
    congr 1; ext t; ring
  rw [this, integral_add (i1.sub i2) (by simp), integral_sub i1 i2,
    intervalIntegral.integral_const_mul]
  simp [P, G, J]; field_simp; ring

/-- `P ≤ D² t³` near the vertex. -/
theorem LipProfile.P_near (h : LipProfile γ C D) {t : ℝ} (ht : 0 < t) (h1 : t ≤ 1) :
    P γ t ≤ D ^ 2 * t ^ 3 := by
  rw [P_var h.cont ht]
  have := sup_integral (f := fun s => (γ s - J γ t / t) ^ 2) (k := (D * t) ^ 2) ht.le fun s h0 hs => by
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (h.near_mean h0 hs ht h1) 2
  refine (le_abs_self _).trans (this.trans_eq (by ring))

theorem slope_cont (hγ : Continuous γ) : ContinuousOn (slope γ) (Ioi 0) :=
  hγ.continuousOn.sub ((J_cont hγ).continuousOn.div continuousOn_id fun _ h => ne_of_gt h)

theorem P_cont (hγ : Continuous γ) : ContinuousOn (P γ) (Ioi 0) :=
  (continuous_iff_continuousAt.2 fun d => (G_deriv hγ d).continuousAt).continuousOn.sub
    (((J_cont hγ).pow 2).continuousOn.div continuousOn_id fun _ h => ne_of_gt h)

/-- `|β| ≤ 2C/t` for large `t`. -/
theorem Profile.slope_far (h : Profile γ C) {t : ℝ} (ht : 1 ≤ t) : |slope γ t| ≤ 2 * C / t := by
  have hp : 0 < t := by linarith
  have hC := h.C_nonneg
  have h1 : |γ t| ≤ C / t := (h.bound t hp.le).trans (by gcongr; nlinarith)
  have h2 : |J γ t / t| ≤ C / t := by
    rw [abs_div, abs_of_pos hp]; have := h.J_le hp.le; gcongr
  calc _ ≤ |γ t| + |J γ t / t| := abs_sub _ _
    _ ≤ C / t + C / t := add_le_add h1 h2
    _ = _ := by ring

/-- Weighted tails: `P/s²` times a factor `X` with `|X| ≤ x`. -/
theorem LipProfile.weighted (h : LipProfile γ C D) {X : ℝ → ℝ} {x : ℝ} (hX : ContinuousOn X (Ioi 0))
    (hx : ∀ s, 0 < s → |X s| ≤ x) : ContinuousOn (fun s => P γ s / s ^ 2 * X s) (Ioi 0) ∧
      IntegrableOn (fun s => P γ s / s ^ 2 * X s) (Ioi 0) := by
  have hx0 : 0 ≤ x := (abs_nonneg _).trans (hx 1 one_pos)
  have hc : ContinuousOn (fun s => P γ s / s ^ 2 * X s) (Ioi 0) :=
    ((P_cont h.cont).div (continuousOn_id.pow 2) fun s hs => pow_ne_zero 2 (ne_of_gt hs)).mul hX
  refine ⟨hc, integrable_of_bounds (r := -2) (k := D ^ 2 * x) (k' := C ^ 2 * x) (by norm_num) hc ?_ ?_⟩
  · intro d hd h1
    rw [abs_mul, abs_div, abs_of_nonneg (P_nonneg h.cont hd), abs_of_pos (by positivity : 0 < d ^ 2)]
    have : P γ d / d ^ 2 ≤ D ^ 2 := by
      rw [div_le_iff₀ (by positivity)]
      refine (h.P_near hd h1).trans ?_
      have : d ^ 3 ≤ d ^ 2 := pow_le_pow_of_le_one hd.le h1 (by norm_num)
      gcongr
    have := hx d hd; gcongr
  · intro d h1
    have hd : 0 < d := by linarith
    have hp := (h.toProfile.P_abs hd).trans (h.toProfile.G_le hd.le)
    rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, abs_mul, abs_div,
      abs_of_pos (by positivity : 0 < d ^ 2)]
    calc |P γ d| / d ^ 2 * |X d| ≤ C ^ 2 / d ^ 2 * x := by have := hx d hd; gcongr
      _ = _ := by ring

theorem Profile.weighted_tail (h : Profile γ C) {X : ℝ → ℝ} {x t : ℝ} (ht : 0 < t)
    (hx : ∀ s, t < s → |X s| ≤ x) : |∫ s in Ioi t, P γ s / s ^ 2 * X s| ≤ C ^ 2 * x / t := by
  refine tail_bound ht fun s hs => ?_
  have hp : 0 < s := ht.trans hs
  have := (h.P_abs hp).trans (h.G_le hp.le)
  have := hx s hs
  rw [abs_mul, abs_div, abs_of_pos (by positivity : 0 < s ^ 2)]
  calc _ ≤ C ^ 2 / s ^ 2 * x := by gcongr
    _ = _ := by ring

/-- `|J(s) − J(t)| ≤ C/t` for `s ≥ t`. -/
theorem Profile.J_diff (h : Profile γ C) {s t : ℝ} (ht : 0 < t) (hs : t < s) :
    |J γ s - J γ t| ≤ C / t := by
  have hi : IntegrableOn γ (Ioi 0) := dom_integrable h.cont fun t ht => by
    simpa [div_eq_mul_inv] using h.bound t ht
  have e : J γ s - J γ t = (∫ τ in Ioi t, γ τ) - ∫ τ in Ioi s, γ τ := by
    rw [tail_int hi ht.le, tail_int hi (ht.trans hs).le]; unfold J; ring
  have e2 : (∫ τ in Ioi t, γ τ) - ∫ τ in Ioi s, γ τ = ∫ τ in Ioc t s, γ τ := by
    rw [← Ioc_union_Ioi_eq_Ioi hs.le, setIntegral_union (Ioc_disjoint_Ioi le_rfl) measurableSet_Ioi
      (hi.mono_set fun x hx => ht.trans hx.1) (hi.mono_set (Ioi_subset_Ioi (ht.trans hs).le))]
    ring
  rw [e, e2]
  obtain ⟨i, v⟩ := rpow_two_int ht
  have hC := h.C_nonneg
  have b := MeasureTheory.norm_integral_le_of_norm_le (f := γ) ((i.mono_set (Ioc_subset_Ioi_self : Ioc t s ⊆ Ioi t)).const_mul C)
    ((ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall fun x hx => by
      have hp : 0 < x := ht.trans hx.1
      refine (h.bound x hp.le).trans ?_
      rw [mul_one_div]; gcongr; linarith))
  refine b.trans ?_
  rw [MeasureTheory.integral_const_mul, div_eq_mul_one_div, ← v]
  exact mul_le_mul_of_nonneg_left (setIntegral_mono_set i
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun _ _ => by positivity))
    (Eventually.of_forall (Ioc_subset_Ioi_self : Ioc t s ⊆ Ioi t))) hC

theorem scale_slope_bound (h : LipProfile γ C D) {a : ℝ} (ha : 0 < a) {s : ℝ} (hs : 0 < s) :
    |(a + s) * slope γ s| ≤ (a + 1) * (D + 2 * C) := by
  have hC := h.C_nonneg; have hD := h.D_nonneg
  rw [abs_mul, abs_of_pos (by linarith)]
  rcases le_total s 1 with h1 | h1
  · calc _ ≤ (a + 1) * (D * s) := by have := h.slope_near hs h1; gcongr
      _ ≤ (a + 1) * (D * 1 + 2 * C) := by gcongr; nlinarith
      _ = _ := by ring
  · calc _ ≤ (a + s) * (2 * C / s) := by have := h.toProfile.slope_far h1; gcongr
      _ = (a / s + 1) * (2 * C) := by field_simp
      _ ≤ (a + 1) * (2 * C) := by gcongr; exact div_le_self ha.le h1
      _ ≤ _ := by nlinarith

/-- The primitive of `kern + selfPart − srcP`. -/
noncomputable def Zf (γ δ : ℝ → ℝ) (a t : ℝ) : ℝ :=
  (tail δ t * (t ^ 2 + 2 * a * t) + S₀ δ t + 2 * a * S₁ δ t) * (∫ s in Ioi t, P γ s / s ^ 2)
    + t * (∫ s in Ioi t, P γ s / s ^ 2 * ((a + s) * slope δ s) ^ 2)
    - a ^ 2 * (t * ∫ s in Ioi t, P γ s / s ^ 2 * (J δ s / s) ^ 2)
    - 2 * a * (B δ t * ∫ s in Ioi t, P γ s / s ^ 2 * (J δ s / s))
    - N δ t * (∫ s in Ioi t, P γ s / s ^ 2)
    + (a ^ 2 * ((E δ - P δ t) * (P γ t / t))
      - a * ((E δ - P δ t) * ∫ τ in (0 : ℝ)..t, slope γ τ ^ 2 * (a + τ) / τ) + a * ((E δ - P δ t) * P γ t))

set_option maxHeartbeats 2000000 in
/-- The primitive and its limits. -/
theorem cone_pack (h : LipProfile γ C D) (h' : LipProfile δ C D) {a : ℝ} (ha : 0 < a) :
    ContinuousOn (fun t => kern γ δ a t + selfPart γ δ a t - srcP γ δ a t) (Ioi 0) ∧
    (∀ t, 0 < t → HasDerivAt (Zf γ δ a) (kern γ δ a t + selfPart γ δ a t - srcP γ δ a t) t) ∧
    Tendsto (Zf γ δ a) (𝓝[>] 0) (𝓝 0) ∧ Tendsto (Zf γ δ a) atTop (𝓝 0) := by
  have hp := h.toProfile
  have hp' := h'.toProfile
  have hC := h.C_nonneg; have hD := h.D_nonneg
  have cs := slope_cont h'.cont
  have cg := slope_cont h.cont
  have cU : ContinuousOn (fun s => J δ s / s) (Ioi 0) :=
    (J_cont h'.cont).continuousOn.div continuousOn_id fun _ h => ne_of_gt h
  have bU : ∀ s, 0 < s → |J δ s / s| ≤ C := fun s hs => (hp'.near hs).1
  -- the four weights
  set k₁ := (a + 1) * (D + 2 * C) with hk1
  have hk10 : 0 ≤ k₁ := by positivity
  obtain ⟨c0, i0⟩ := h.weighted (X := fun _ => 1) (x := 1) continuousOn_const (by simp)
  obtain ⟨c1, i1⟩ := h.weighted (X := fun s => ((a + s) * slope δ s) ^ 2) (x := k₁ ^ 2)
    (((continuousOn_const.add continuousOn_id).mul cs).pow 2) fun s hs => by
      rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (scale_slope_bound h' ha hs) 2
  obtain ⟨c2, i2⟩ := h.weighted (X := fun s => (J δ s / s) ^ 2) (x := C ^ 2) (cU.pow 2) fun s hs => by
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (bU s hs) 2
  obtain ⟨c3, i3⟩ := h.weighted (X := fun s => J δ s / s) (x := C) cU bU
  simp only [mul_one] at c0 i0
  set f0 := fun s => P γ s / s ^ 2 with hf0
  set f1 := fun s => P γ s / s ^ 2 * ((a + s) * slope δ s) ^ 2 with hf1
  set f2 := fun s => P γ s / s ^ 2 * (J δ s / s) ^ 2 with hf2
  set f3 := fun s => P γ s / s ^ 2 * (J δ s / s) with hf3
  set W := fun t => ∫ s in Ioi t, f0 s with hW
  set A1 := fun t => ∫ s in Ioi t, f1 s with hA1
  set A2 := fun t => ∫ s in Ioi t, f2 s with hA2
  set A3 := fun t => ∫ s in Ioi t, f3 s with hA3
  -- the self part
  set f4 := fun τ => slope γ τ ^ 2 * (a + τ) / τ with hf4
  have c4 : ContinuousOn f4 (Ioi 0) :=
    ((cg.pow 2).mul (continuousOn_const.add continuousOn_id)).div continuousOn_id fun _ h => ne_of_gt h
  have i4 : IntegrableOn f4 (Ioi 0) := by
    refine integrable_of_bounds (r := -2) (k := D ^ 2 * (a + 1)) (k' := (2 * C) ^ 2 * (a + 1))
      (by norm_num) c4 ?_ ?_
    · intro d hd h1
      have hs := h.slope_near hd h1
      rw [hf4]; simp only []
      rw [abs_div, abs_mul, abs_pow, abs_of_pos hd, abs_of_pos (by linarith : 0 < a + d), div_le_iff₀ hd]
      calc _ ≤ (D * d) ^ 2 * (a + 1) := by gcongr
        _ = D ^ 2 * (a + 1) * (d * d) := by ring
        _ ≤ D ^ 2 * (a + 1) * (1 * d) := by gcongr
        _ = _ := by ring
    · intro d h1
      have hd : 0 < d := by linarith
      have hs := hp.slope_far h1
      rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, hf4]; simp only []
      rw [abs_div, abs_mul, abs_pow, abs_of_pos hd, abs_of_pos (by linarith : 0 < a + d)]
      calc _ ≤ (2 * C / d) ^ 2 * (a * d + d) / d := by gcongr; nlinarith
        _ = _ := by field_simp
  set M := fun t => ∫ τ in (0 : ℝ)..t, f4 τ with hM
  -- the primitive
  let c := fun t => tail δ t * (t ^ 2 + 2 * a * t) + S₀ δ t + 2 * a * S₁ δ t
  let Z := fun t => c t * W t + t * A1 t - a ^ 2 * (t * A2 t) - 2 * a * (B δ t * A3 t) - N δ t * W t
    + (a ^ 2 * ((E δ - P δ t) * (P γ t / t)) - a * ((E δ - P δ t) * M t) + a * ((E δ - P δ t) * P γ t))
  have kern_eq : ∀ t, 0 < t → kern γ δ a t = -(P γ t / t ^ 2 * (a + t) ^ 2 * tail δ t)
      + 2 * tail δ t * (a + t) * W t + (A1 t - a ^ 2 * A2 t - 2 * a * J δ t * A3 t - J δ t ^ 2 * W t) :=
    fun t ht => by
      have r : ∀ {f : ℝ → ℝ}, IntegrableOn f (Ioi 0) → IntegrableOn f (Ioi t) := fun h =>
        h.mono_set (Ioi_subset_Ioi ht.le)
      have e : ∀ s, P γ s / s ^ 2 * (((a + s) * slope δ s) ^ 2 - (a * (J δ s / s) + J δ t) ^ 2)
          = f1 s - a ^ 2 * f2 s - 2 * a * J δ t * f3 s - J δ t ^ 2 * f0 s := fun s => by
        simp only [hf0, hf1, hf2, hf3]; ring
      unfold kern
      simp only [e]
      have j1 := integral_sub (((r i1).sub ((r i2).const_mul (a ^ 2))).sub ((r i3).const_mul (2 * a * J δ t)))
        ((r i0).const_mul (J δ t ^ 2))
      have j2 := integral_sub ((r i1).sub ((r i2).const_mul (a ^ 2))) ((r i3).const_mul (2 * a * J δ t))
      have j3 := integral_sub (r i1) ((r i2).const_mul (a ^ 2))
      simp only [Pi.sub_apply] at j1 j2 j3
      rw [j1, j2, j3]
      simp only [MeasureTheory.integral_const_mul]
      rfl
  have dZ : ∀ t, 0 < t → HasDerivAt Z (kern γ δ a t + selfPart γ δ a t - srcP γ δ a t) t := fun t ht => by
    have i := hasDerivAt_id' t
    have dT : HasDerivAt (tail δ) (-δ t ^ 2) t := (G_deriv h'.cont t).const_sub (E δ)
    have dc : HasDerivAt c (-δ t ^ 2 * (t ^ 2 + 2 * a * t) + tail δ t * (2 * t + 2 * a)
        + t ^ 2 * δ t ^ 2 + 2 * a * (t * δ t ^ 2)) t :=
      (((dT.fun_mul ((i.fun_pow 2).fun_add (i.const_mul (2 * a)))).fun_add (S₀_deriv h'.cont t)).fun_add
        ((S₁_deriv h'.cont t).const_mul (2 * a))).congr_deriv (by push_cast; ring)
    have dW : HasDerivAt W (-(P γ t / t ^ 2)) t := tail_deriv c0 i0 ht
    have d1 : HasDerivAt A1 (-(P γ t / t ^ 2 * ((a + t) * slope δ t) ^ 2)) t := tail_deriv c1 i1 ht
    have d2 : HasDerivAt A2 (-(P γ t / t ^ 2 * (J δ t / t) ^ 2)) t := tail_deriv c2 i2 ht
    have d3 : HasDerivAt A3 (-(P γ t / t ^ 2 * (J δ t / t))) t := tail_deriv c3 i3 ht
    have dM : HasDerivAt M (slope γ t ^ 2 * (a + t) / t) t := prim_deriv c4 i4 ht
    have dP := hp.P_deriv ht
    have dQ := (hp'.P_deriv ht).const_sub (E δ)
    refine (((((dc.fun_mul dW).fun_add (i.fun_mul d1)).fun_sub ((i.fun_mul d2).const_mul (a ^ 2))).fun_sub
      (((B_deriv h'.cont t).fun_mul d3).const_mul (2 * a))).fun_sub ((N_deriv h'.cont t).fun_mul dW)).fun_add
      ((((dQ.fun_mul (dP.fun_div i ht.ne')).const_mul (a ^ 2)).fun_sub ((dQ.fun_mul dM).const_mul a)).fun_add
        ((dQ.fun_mul dP).const_mul a)) |>.congr_deriv ?_
    rw [kern_eq t ht]
    have eT : tail δ t = E δ - P δ t - J δ t ^ 2 / t := by unfold tail P; ring
    have eS : selfPart γ δ a t = a * slope δ t ^ 2 * M t := rfl
    rw [eS]
    simp only [srcP, TwoField.brk, c, eT, slope]
    generalize W t = w; generalize A1 t = x1; generalize A2 t = x2; generalize A3 t = x3
    generalize M t = x4
    field_simp
    ring
  -- limits at `0`
  have at0 : ∀ {f : ℝ → ℝ}, Continuous f → f 0 = 0 → Tendsto f (𝓝[>] 0) (𝓝 0) := fun hf h0 => by
    have := (hf.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0)); rwa [h0] at this
  have Pt0 : Tendsto (fun t => P γ t / t) (𝓝[>] 0) (𝓝 0) := by
    refine squeeze_zero_norm' (a := fun t => D ^ 2 * t ^ 2) ?_ (at0 (by fun_prop) (by simp))
    filter_upwards [Ioc_mem_nhdsGT zero_lt_one] with t ht
    rw [Real.norm_eq_abs, abs_div, abs_of_pos ht.1, abs_of_nonneg (P_nonneg h.cont ht.1), div_le_iff₀ ht.1]
    exact (h.P_near ht.1 ht.2).trans_eq (by ring)
  have P0 : Tendsto (P γ) (𝓝[>] 0) (𝓝 0) := by
    have := Pt0.mul (at0 continuous_id rfl)
    rw [mul_zero] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t (ht : 0 < t)
    simp only [id]; field_simp
  have P0' := (TwoField.P_zero hp').1
  have cc : Continuous c := by
    have := hp'.tail_continuousOn
    have s0 : Continuous (S₀ δ) := continuous_iff_continuousAt.2 fun d => (S₀_deriv h'.cont d).continuousAt
    have s1 : Continuous (S₁ δ) := continuous_iff_continuousAt.2 fun d => (S₁_deriv h'.cont d).continuousAt
    exact ((this.mul (by fun_prop)).add s0).add (continuous_const.mul s1)
  have cB : Continuous (B δ) := continuous_iff_continuousAt.2 fun d => (B_deriv h'.cont d).continuousAt
  have cN : Continuous (N δ) := continuous_iff_continuousAt.2 fun d => (N_deriv h'.cont d).continuousAt
  have Z0 : Tendsto Z (𝓝[>] 0) (𝓝 0) := by
    have w := tail_zero i0
    have EP := (tendsto_const_nhds (x := E δ)).sub P0'
    have := ((((((at0 cc (by simp [c, S₀, S₁])).mul w).add ((at0 continuous_id rfl).mul (tail_zero i1))).sub
      (((at0 continuous_id rfl).mul (tail_zero i2)).const_mul (a ^ 2))).sub
      (((at0 cB (by simp [B])).mul (tail_zero i3)).const_mul (2 * a))).sub
      ((at0 cN (by simp [N])).mul w)).add
      ((((EP.mul Pt0).const_mul (a ^ 2)).sub ((EP.mul (prim_zero i4)).const_mul a)).add
        ((EP.mul P0).const_mul a))
    simpa [Z] using this
  -- limits at `∞`
  have inv : Tendsto (fun t : ℝ => t⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
  have small : ∀ {f : ℝ → ℝ} (k : ℝ), (∀ t, 1 ≤ t → |f t| ≤ k * t⁻¹) → Tendsto f atTop (𝓝 0) :=
    fun k hk => squeeze_zero_norm' ((eventually_ge_atTop 1).mono fun t ht => hk t ht)
      (by simpa using inv.const_mul k)
  have W1 : ∀ t, 1 ≤ t → |W t| ≤ C ^ 2 / t := fun t ht => by
    have := hp.weighted_tail (X := fun _ => 1) (x := 1) (t := t) (by linarith) (by simp)
    simpa [hW, hf0] using this
  have L1 : Tendsto (fun t => c t * W t) atTop (𝓝 0) := by
    refine small ((C ^ 2 * (1 + 2 * a) + C ^ 2 + 2 * a * C ^ 2) * C ^ 2) fun t ht => ?_
    have ht0 : 0 < t := by linarith
    have hc : |c t| ≤ C ^ 2 * (1 + 2 * a) + C ^ 2 + 2 * a * C ^ 2 := by
      have x1 := hp'.tail_sq ht0
      have x2 := hp'.S₀_le ht0.le
      have x3 := hp'.S₁_le ht0.le
      have x4 : |tail δ t * (t ^ 2 + 2 * a * t)| ≤ C ^ 2 * (1 + 2 * a) := by
        have e : tail δ t * (t ^ 2 + 2 * a * t) = t ^ 2 * tail δ t * (1 + 2 * a / t) := by field_simp
        rw [e, abs_mul, abs_of_pos (by positivity : 0 < 1 + 2 * a / t)]
        gcongr; exact div_le_self (by positivity) ht
      refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add x4 x2)) ?_)
      rw [abs_mul, abs_of_pos (by positivity)]; gcongr
    rw [abs_mul]
    calc _ ≤ (C ^ 2 * (1 + 2 * a) + C ^ 2 + 2 * a * C ^ 2) * (C ^ 2 / t) := by have := W1 t ht; gcongr
      _ = _ := by ring
  have L2 : Tendsto (fun t => a ^ 2 * (t * A2 t)) atTop (𝓝 0) := by
    have : Tendsto (fun t => t * A2 t) atTop (𝓝 0) := by
      refine small (C ^ 2 * C ^ 2) fun t ht => ?_
      have ht0 : 0 < t := by linarith
      have := hp.weighted_tail (X := fun s => (J δ s / s) ^ 2) (x := (C / t) ^ 2) ht0 fun s hs => by
        have hs0 : 0 < s := ht0.trans hs
        rw [abs_pow, abs_div, abs_of_pos hs0]
        have := hp'.J_le hs0.le; gcongr
      rw [abs_mul, abs_of_pos ht0]
      calc _ ≤ t * (C ^ 2 * (C / t) ^ 2 / t) := by gcongr
        _ = C ^ 2 * C ^ 2 * (t⁻¹ * t⁻¹) := by field_simp
        _ ≤ C ^ 2 * C ^ 2 * (1 * t⁻¹) := by gcongr; exact inv_le_one_of_one_le₀ ht
        _ = _ := by ring
    simpa using this.const_mul (a ^ 2)
  have L3 : Tendsto (fun t => 2 * a * (B δ t * A3 t)) atTop (𝓝 0) := by
    have : Tendsto (fun t => B δ t * A3 t) atTop (𝓝 0) := by
      refine small (C * (C ^ 2 * C)) fun t ht => ?_
      have ht0 : 0 < t := by linarith
      have := hp.weighted_tail (X := fun s => J δ s / s) (x := C / t) ht0 fun s hs => by
        have hs0 : 0 < s := ht0.trans hs
        rw [abs_div, abs_of_pos hs0]
        have := hp'.J_le hs0.le; gcongr
      have hB := (hp'.far ht0).1
      rw [abs_div, abs_of_pos ht0, div_le_iff₀ ht0] at hB
      rw [abs_mul]
      calc _ ≤ (C * t) * (C ^ 2 * (C / t) / t) := by gcongr
        _ = _ := by field_simp
    simpa using this.const_mul (2 * a)
  have L4 : Tendsto (fun t => t * A1 t - N δ t * W t) atTop (𝓝 0) := by
    set e := (2 * a + 2) * C with he
    have he0 : 0 ≤ e := by positivity
    have cr := hp'.cross_tendsto.abs
    have lim : Tendsto (fun t => C ^ 2 * (e * (2 * C + e) * t⁻¹ + |(t * J δ t ^ 2 - N δ t) / t|)) atTop
        (𝓝 0) := by
      simpa using ((inv.const_mul (e * (2 * C + e))).add cr).const_mul (C ^ 2)
    refine squeeze_zero_norm' ?_ lim
    filter_upwards [eventually_ge_atTop 1] with t ht
    have ht0 : 0 < t := by linarith
    have r : ∀ {f : ℝ → ℝ}, IntegrableOn f (Ioi 0) → IntegrableOn f (Ioi t) := fun h =>
      h.mono_set (Ioi_subset_Ioi ht0.le)
    have eq : t * A1 t - N δ t * W t
        = t * ∫ s in Ioi t, P γ s / s ^ 2 * (((a + s) * slope δ s) ^ 2 - N δ t / t) := by
      have : ∀ s, P γ s / s ^ 2 * (((a + s) * slope δ s) ^ 2 - N δ t / t) = f1 s - N δ t / t * f0 s :=
        fun s => by simp only [hf0, hf1]; ring
      simp only [this]
      rw [integral_sub (r i1) ((r i0).const_mul _), MeasureTheory.integral_const_mul]
      simp only [hA1, hW]; field_simp
    have bd := hp.weighted_tail (X := fun s => ((a + s) * slope δ s) ^ 2 - N δ t / t)
      (x := e * (2 * C + e) * t⁻¹ + |(t * J δ t ^ 2 - N δ t) / t|) ht0 fun s hs => by
        have hs0 : 0 < s := ht0.trans hs
        set X := (a + s) * slope δ s with hX
        have x1 : |X + J δ t| ≤ e / t := by
          have eX : X + J δ t = (a + s) * δ s - a * (J δ s / s) - (J δ s - J δ t) := by
            rw [hX]; unfold slope; field_simp; ring
          have y1 : |(a + s) * δ s| ≤ (a + 1) * C / t := by
            rw [abs_mul, abs_of_pos (by linarith)]
            calc _ ≤ (a + s) * (C / (1 + s) ^ 2) := by have := h'.bound s hs0.le; gcongr
              _ ≤ ((a + 1) * (1 + s)) * (C / (1 + s) ^ 2) := by gcongr; nlinarith
              _ = (a + 1) * C / (1 + s) := by field_simp
              _ ≤ _ := by gcongr; linarith
          have y2 : |a * (J δ s / s)| ≤ a * C / t := by
            rw [abs_mul, abs_div, abs_of_pos ha, abs_of_pos hs0, mul_div_assoc]
            have := hp'.J_le hs0.le; gcongr
          have y3 := hp'.J_diff ht0 hs
          rw [eX]
          refine (abs_sub _ _).trans ((add_le_add ((abs_sub _ _).trans (add_le_add y1 y2)) y3).trans_eq ?_)
          rw [he]; ring
        have x2 := hp'.J_le ht0.le
        have x3 : |X - J δ t| ≤ 2 * C + e := by
          have : X - J δ t = (X + J δ t) - 2 * J δ t := by ring
          rw [this]
          refine (abs_sub _ _).trans ?_
          have : e / t ≤ e := div_le_self he0 ht
          rw [abs_mul, abs_two]; linarith
        have e3 : X ^ 2 - N δ t / t = (X + J δ t) * (X - J δ t) + (t * J δ t ^ 2 - N δ t) / t := by
          field_simp; ring
        show |X ^ 2 - N δ t / t| ≤ _
        rw [e3]
        refine (abs_add_le _ _).trans (add_le_add ?_ le_rfl)
        rw [abs_mul]
        calc _ ≤ e / t * (2 * C + e) := by gcongr
          _ = _ := by ring
    rw [eq, Real.norm_eq_abs, abs_mul, abs_of_pos ht0]
    calc _ ≤ t * (C ^ 2 * (e * (2 * C + e) * t⁻¹ + |(t * J δ t ^ 2 - N δ t) / t|) / t) := by gcongr
      _ = _ := by field_simp
  have Z1 : Tendsto Z atTop (𝓝 0) := by
    have EP : Tendsto (fun t => E δ - P δ t) atTop (𝓝 0) := by
      simpa using (tendsto_const_nhds (x := E δ)).sub hp'.P_tendsto
    have M1 : Tendsto M atTop (𝓝 (∫ τ in Ioi (0 : ℝ), f4 τ)) :=
      intervalIntegral_tendsto_integral_Ioi 0 i4 tendsto_id
    have := (((L1.add L4).sub L2).sub L3).add
      ((((EP.mul (hp.P_tendsto.mul inv)).const_mul (a ^ 2)).sub ((EP.mul M1).const_mul a)).add
        ((EP.mul hp.P_tendsto).const_mul a))
    simp only [zero_mul, mul_zero, sub_zero, add_zero] at this
    refine this.congr fun t => ?_
    simp only [Z, div_eq_mul_inv]; ring
  -- conclusion
  have csrc : ContinuousOn (srcP γ δ a) (Ioi 0) := (TwoField.half_integrable hp hp' a).1
  have ck : ContinuousOn (fun t => kern γ δ a t + selfPart γ δ a t - srcP γ δ a t) (Ioi 0) := by
    have ct : ∀ {f : ℝ → ℝ}, ContinuousOn f (Ioi 0) → IntegrableOn f (Ioi 0) →
        ContinuousOn (fun d => ∫ t in Ioi d, f t) (Ioi 0) := fun hc hf t ht =>
      (tail_deriv hc hf ht).continuousAt.continuousWithinAt
    have cM : ContinuousOn M (Ioi 0) := fun t ht => (prim_deriv c4 i4 ht).continuousAt.continuousWithinAt
    have cT := hp'.tail_continuousOn.continuousOn (s := Ioi 0)
    have cJ := (J_cont h'.cont).continuousOn (s := Ioi 0)
    have ca : ContinuousOn (fun t : ℝ => a + t) (Ioi 0) := by fun_prop
    have k1 : ContinuousOn (kern γ δ a) (Ioi 0) :=
      (((((c0.mul (ca.pow 2)).mul cT).neg).add (((continuousOn_const.mul cT).mul ca).mul (ct c0 i0))).add
        ((((ct c1 i1).sub (continuousOn_const.mul (ct c2 i2))).sub
          ((continuousOn_const.mul cJ).mul (ct c3 i3))).sub ((cJ.pow 2).mul (ct c0 i0)))).congr kern_eq
    exact (k1.add ((continuousOn_const.mul (cs.pow 2)).mul cM)).sub csrc
  exact ⟨ck, dZ, Z0, Z1⟩

/-- **One cone**: `∫ kern + ∫ selfPart = ∫ P_γ/d² brk_δ`. -/
theorem cone_swap (h : LipProfile γ C D) (h' : LipProfile δ C D) {a : ℝ} (ha : 0 < a)
    (ik : IntegrableOn (kern γ δ a) (Ioi 0)) (ip : IntegrableOn (selfPart γ δ a) (Ioi 0)) :
    (∫ t in Ioi (0 : ℝ), kern γ δ a t) + ∫ t in Ioi (0 : ℝ), selfPart γ δ a t
      = ∫ t in Ioi (0 : ℝ), srcP γ δ a t := by
  obtain ⟨ck, dZ, Z0, Z1⟩ := cone_pack h h' ha
  have is : IntegrableOn (srcP γ δ a) (Ioi 0) :=
    (TwoField.half_integrable h.toProfile h'.toProfile a).2
  have fin := integral_eq ck ((ik.add ip).sub is) dZ Z0 Z1
  have s1 := integral_sub (ik.add ip) is
  have s2 := integral_add ik ip
  simp only [Pi.add_apply] at s1
  rw [s1, s2] at fin
  linarith

end Certificates
