import Certificates.Reduction

/-! # The right side of the Bondi equations on one cone: bounds, for several fields

`k` is `K(y,·)` and `η i` is `h_i(y,·)` on the cone with label `y`; `ι` numbers the fields.
Hypotheses: `|k| ≤ 1`, each `η i` Lipschitz with constant `Λ`, and `N Λ² ≤ 1/9`, `N` = number of fields.
Result: the rate `AA` of `K` is `O(NΛ²)`, and `AA·θ_i` is Lipschitz with constant `O(NΛ³)`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- Radius `r = ∫ e^{−k}`. -/
noncomputable def rr (k : ℝ → ℝ) (y v : ℝ) : ℝ := ∫ w in y..v, Real.exp (-k w)
/-- `θ = h − φ`. -/
noncomputable def tt (k η : ℝ → ℝ) (y v : ℝ) : ℝ := η v - (∫ w in y..v, η w * Real.exp (-k w)) / rr k y v
variable {ι : Type*} [Fintype ι]

/-- `Σ θ_i²`. -/
noncomputable def T2 (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ := ∑ i, tt k (η i) y v ^ 2
/-- `log g`. -/
noncomputable def LL (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ :=
  ∫ z in y..v, T2 k η y z * Real.exp (-k z) / rr k y z
/-- `∫ θ² g λ`. -/
noncomputable def II (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ :=
  ∫ w in y..v, T2 k η y w * Real.exp (LL k η y w) * Real.exp (-k w)
/-- The rate of `K` in the label `y`. -/
noncomputable def AA (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ := Real.exp (-k y) / rr k y v ^ 2 * II k η y v

/-- The derivative of the rate in the label `v`. -/
noncomputable def dA (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ :=
  Real.exp (-k y) * (T2 k η y v * Real.exp (LL k η y v) * Real.exp (-k v) / rr k y v ^ 2
    - 2 * II k η y v * Real.exp (-k v) / rr k y v ^ 3)

/-- The class of functions on one cone. -/
structure ConeData (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (Λ : ℝ) : Prop where
  kc : Continuous k
  k1 : ∀ w, |k w| ≤ 1
  Λ0 : 0 ≤ Λ
  lip : ∀ i w w', |η i w - η i w'| ≤ Λ * |w - w'|
  small : Λ ≤ 1 / 3
  smallN : Fintype.card ι * Λ ^ 2 ≤ 1 / 9

theorem ii_of {f : ℝ → ℝ} {y v k : ℝ} (hv : y ≤ v) (hc : ContinuousOn f (Ioi y))
    (hb : ∀ z, y < z → z ≤ v → |f z| ≤ k) : IntervalIntegrable f volume y v := by
  rw [intervalIntegrable_iff_integrableOn_Ioc_of_le hv]
  exact (integrableOn_const (C := k) (by simp)).mono'
    ((hc.mono Ioc_subset_Ioi_self).aestronglyMeasurable measurableSet_Ioc)
    ((ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall fun z hz => hb z hz.1 hz.2))

theorem deriv_of {f : ℝ → ℝ} {y v k : ℝ} (hv : y < v) (hc : ContinuousOn f (Ioi y))
    (hb : ∀ z, y < z → z ≤ v → |f z| ≤ k) : HasDerivAt (fun v => ∫ z in y..v, f z) (f v) v :=
  integral_hasDerivAt_right (ii_of hv.le hc hb)
    (hc.stronglyMeasurableAtFilter isOpen_Ioi v hv) (hc.continuousAt (Ioi_mem_nhds hv))

theorem sup_bd {f : ℝ → ℝ} {y v k : ℝ} (hv : y ≤ v) (hb : ∀ z, y < z → z ≤ v → |f z| ≤ k) :
    |∫ z in y..v, f z| ≤ k * (v - y) := by
  have := norm_integral_le_of_norm_le_const (a := y) (b := v) (f := f) (C := k) fun z hz => by
    rw [uIoc_of_le hv] at hz; exact hb z hz.1 hz.2
  rwa [abs_of_nonneg (by linarith : 0 ≤ v - y)] at this

variable {k : ℝ → ℝ} {η : ι → ℝ → ℝ} {Λ y : ℝ}

theorem exp_bds {x : ℝ} (hx : |x| ≤ 1) : 1 / 3 ≤ Real.exp (-x) ∧ Real.exp (-x) ≤ 3 := by
  have h1 := Real.exp_one_lt_d9
  obtain ⟨a, b⟩ := abs_le.1 hx
  constructor
  · have : Real.exp (-1) ≤ Real.exp (-x) := Real.exp_le_exp.2 (by linarith)
    refine le_trans ?_ this
    rw [Real.exp_neg, one_div]
    exact inv_anti₀ (Real.exp_pos 1) (by linarith)
  · have : Real.exp (-x) ≤ Real.exp 1 := Real.exp_le_exp.2 (by linarith)
    linarith

section
variable (h : ConeData k η Λ)
include h

theorem ConeData.Λ_nonneg : 0 ≤ Λ := h.Λ0

theorem ConeData.ηc (i : ι) : Continuous (η i) :=
  LipschitzWith.continuous (K := ⟨Λ, h.Λ_nonneg⟩) (LipschitzWith.of_dist_le_mul fun a b => h.lip i a b)

theorem ConeData.lc : Continuous fun w => Real.exp (-k w) := Real.continuous_exp.comp h.kc.neg

theorem ConeData.r_lo {v : ℝ} (hv : y ≤ v) : (v - y) / 3 ≤ rr k y v := by
  have := integral_mono_on (f := fun _ => (1 / 3 : ℝ)) hv (by simp) (h.lc.intervalIntegrable (μ := volume) y v)
    fun w _ => (exp_bds (h.k1 w)).1
  simp at this; unfold rr; linarith

theorem ConeData.r_pos {v : ℝ} (hv : y < v) : 0 < rr k y v :=
  lt_of_lt_of_le (by linarith) (h.r_lo hv.le)

theorem ConeData.r_deriv (v : ℝ) : HasDerivAt (rr k y) (Real.exp (-k v)) v :=
  (h.lc.integral_hasStrictDerivAt y v).hasDerivAt

theorem ConeData.t_form (i : ι) {v : ℝ} (hv : y < v) :
    tt k (η i) y v = (∫ w in y..v, (η i v - η i w) * Real.exp (-k w)) / rr k y v := by
  have hr := (h.r_pos hv).ne'
  have i1 := h.lc.intervalIntegrable (μ := volume) y v
  have cη : Continuous fun w => η i w * Real.exp (-k w) := (h.ηc i).mul h.lc
  have e : ∫ w in y..v, (η i v - η i w) * Real.exp (-k w)
      = η i v * rr k y v - ∫ w in y..v, η i w * Real.exp (-k w) := by
    unfold rr
    rw [← intervalIntegral.integral_const_mul, ← integral_sub (i1.const_mul _)
      (cη.intervalIntegrable _ _)]
    congr 1; ext w; ring
  rw [e]; unfold tt; field_simp

theorem ConeData.t_le (i : ι) {v : ℝ} (hv : y < v) : |tt k (η i) y v| ≤ Λ * (v - y) := by
  have hr := h.r_pos hv
  have hL := h.Λ_nonneg
  rw [h.t_form i hv, abs_div, abs_of_pos hr, div_le_iff₀ hr]
  have := norm_integral_le_of_norm_le (μ := volume) (f := fun w => (η i v - η i w) * Real.exp (-k w))
    (g := fun w => Λ * (v - y) * Real.exp (-k w)) hv.le
    (Eventually.of_forall fun w hw => by
      rw [norm_mul, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]
      have := h.lip i v w
      have h2 : w ≤ v := hw.2
      have h3 : y < w := hw.1
      rw [abs_of_nonneg (by linarith : 0 ≤ v - w)] at this
      gcongr
      exact this.trans (by gcongr))
    ((h.lc.const_mul (Λ * (v - y))).intervalIntegrable _ _)
  rwa [intervalIntegral.integral_const_mul] at this

theorem ConeData.phi_deriv (i : ι) {v : ℝ} (hv : y < v) :
    HasDerivAt (fun v => (∫ w in y..v, η i w * Real.exp (-k w)) / rr k y v)
      (Real.exp (-k v) * tt k (η i) y v / rr k y v) v := by
  have hr := (h.r_pos hv).ne'
  refine (((((h.ηc i).mul h.lc).integral_hasStrictDerivAt y v).hasDerivAt).fun_div (h.r_deriv v) hr).congr_deriv ?_
  simp only [Pi.mul_apply]
  unfold tt; field_simp

theorem ConeData.t_cont (i : ι) : ContinuousOn (tt k (η i) y) (Ioi y) := fun _ hv =>
  ((h.ηc i).continuousAt.sub (h.phi_deriv i hv).continuousAt).continuousWithinAt

theorem ConeData.T2_le {v : ℝ} (hv : y < v) : |T2 k η y v| ≤ Fintype.card ι * Λ ^ 2 * (v - y) ^ 2 := by
  unfold T2
  rw [abs_of_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)]
  refine (Finset.sum_le_card_nsmul _ _ ((Λ * (v - y)) ^ 2) fun i _ => ?_).trans_eq ?_
  · rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h.t_le i hv) 2
  · simp; ring

theorem ConeData.T2_cont : ContinuousOn (T2 k η y) (Ioi y) :=
  continuousOn_finsetSum _ fun i _ => (h.t_cont i).pow 2

theorem ConeData.r_cont : Continuous (rr k y) :=
  continuous_iff_continuousAt.2 fun v => (h.r_deriv v).continuousAt

theorem ConeData.l_bd {v : ℝ} (hv : y < v) :
    |T2 k η y v * Real.exp (-k v) / rr k y v| ≤ 9 * (Fintype.card ι * Λ ^ 2) * (v - y) := by
  have hr := h.r_pos hv
  have d : 0 < v - y := by linarith
  have := h.r_lo hv.le
  have e := (exp_bds (h.k1 v)).2
  have t := h.T2_le hv
  rw [abs_div, abs_mul, abs_of_pos hr, abs_of_pos (Real.exp_pos _), div_le_iff₀ hr]
  calc _ ≤ (Fintype.card ι * Λ ^ 2 * (v - y) ^ 2) * 3 := by gcongr
    _ = 9 * (Fintype.card ι * Λ ^ 2) * (v - y) * ((v - y) / 3) := by ring
    _ ≤ _ := by gcongr

theorem ConeData.l_cont : ContinuousOn (fun z => T2 k η y z * Real.exp (-k z) / rr k y z) (Ioi y) :=
  (h.T2_cont.mul h.lc.continuousOn).div h.r_cont.continuousOn fun _ hv => (h.r_pos hv).ne'

theorem ConeData.L_le {v : ℝ} (hv : y ≤ v) (_h1 : v ≤ y + 1) : |LL k η y v| ≤ 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2 := by
  refine (sup_bd (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y)) hv fun z hz hzv => (h.l_bd hz).trans ?_).trans_eq (by ring)
  gcongr

theorem ConeData.L_one {v : ℝ} (hv : y ≤ v) (h1 : v ≤ y + 1) : |LL k η y v| ≤ 1 := by
  have a := h.smallN
  have a0 : 0 ≤ Fintype.card ι * Λ ^ 2 := by positivity
  refine (h.L_le hv h1).trans ?_
  have b : (v - y) ^ 2 ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
  nlinarith [sq_nonneg (v - y)]

theorem ConeData.g_le {v : ℝ} (hv : y ≤ v) (h1 : v ≤ y + 1) : Real.exp (LL k η y v) ≤ 3 := by
  have := (exp_bds (x := -LL k η y v) (by rw [abs_neg]; exact h.L_one hv h1)).2
  rwa [neg_neg] at this

theorem ConeData.L_cont : ContinuousOn (LL k η y) (Ioi y) := fun v hv =>
  (deriv_of (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y)) hv h.l_cont fun z hz hzv =>
    (h.l_bd hz).trans (by gcongr)).continuousAt.continuousWithinAt

theorem ConeData.i_cont :
    ContinuousOn (fun w => T2 k η y w * Real.exp (LL k η y w) * Real.exp (-k w)) (Ioi y) :=
  (h.T2_cont.mul (Real.continuous_exp.comp_continuousOn h.L_cont)).mul h.lc.continuousOn

theorem ConeData.i_bd {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    |T2 k η y v * Real.exp (LL k η y v) * Real.exp (-k v)| ≤ 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2 := by
  have t := h.T2_le hv
  rw [abs_mul, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_pos (Real.exp_pos _)]
  calc _ ≤ (Fintype.card ι * Λ ^ 2 * (v - y) ^ 2) * 3 * 3 := by
        have := h.g_le hv.le h1; have := (exp_bds (h.k1 v)).2; gcongr
    _ = _ := by ring

theorem ConeData.I_le {v : ℝ} (hv : y ≤ v) (h1 : v ≤ y + 1) : |II k η y v| ≤ 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 3 := by
  refine (sup_bd (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2) hv fun z hz hzv =>
    (h.i_bd hz (hzv.trans h1)).trans ?_).trans_eq (by ring)
  have : 0 ≤ z - y := by linarith
  gcongr

theorem ConeData.I_deriv {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) : HasDerivAt (II k η y)
    (T2 k η y v * Real.exp (LL k η y v) * Real.exp (-k v)) v :=
  deriv_of (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2) hv h.i_cont fun z hz hzv =>
    (h.i_bd hz (hzv.trans h1)).trans (by have : 0 ≤ z - y := by linarith
                                         gcongr)

/-- `|AA| ≤ 243 N Λ² (v−y)`. -/
theorem ConeData.A_le {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) : |AA k η y v| ≤ 243 * (Fintype.card ι * Λ ^ 2) * (v - y) := by
  have hr := h.r_pos hv
  have d : 0 < v - y := by linarith
  have lo := h.r_lo hv.le
  unfold AA
  rw [abs_mul, abs_div, abs_of_pos (Real.exp_pos _), abs_of_pos (by positivity : 0 < rr k y v ^ 2)]
  calc _ ≤ 3 / ((v - y) / 3) ^ 2 * (9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 3) := by
        have := (exp_bds (h.k1 y)).2; have := h.I_le hv.le h1; gcongr
    _ = _ := by field_simp; ring

theorem ConeData.A_deriv' {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    HasDerivAt (AA k η y) (dA k η y v) v ∧ |dA k η y v| ≤ 4617 * (Fintype.card ι * Λ ^ 2) := by
  unfold dA
  have hr := h.r_pos hv
  have d : 0 < v - y := by linarith
  have lo := h.r_lo hv.le
  have ex := (exp_bds (h.k1 y)).2
  have ev := (exp_bds (h.k1 v)).2
  set i := T2 k η y v * Real.exp (LL k η y v) * Real.exp (-k v) with hi
  refine ⟨?_, ?_⟩
  · refine (((hasDerivAt_const v (Real.exp (-k y))).fun_div ((h.r_deriv v).fun_pow 2)
      (by positivity)).fun_mul (h.I_deriv hv h1)).congr_deriv ?_
    rw [← hi]; push_cast; field_simp; ring
  · rw [abs_mul, abs_of_pos (Real.exp_pos _)]
    have b1 : |i / rr k y v ^ 2| ≤ 81 * (Fintype.card ι * Λ ^ 2) := by
      rw [abs_div, abs_of_pos (by positivity : 0 < rr k y v ^ 2)]
      calc _ ≤ 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2 / ((v - y) / 3) ^ 2 := by have := h.i_bd hv h1; gcongr
        _ = _ := by field_simp; ring
    have b2 : |2 * II k η y v * Real.exp (-k v) / rr k y v ^ 3| ≤ 1458 * (Fintype.card ι * Λ ^ 2) := by
      rw [abs_div, abs_mul, abs_mul, abs_two, abs_of_pos (Real.exp_pos _),
        abs_of_pos (by positivity : 0 < rr k y v ^ 3)]
      calc _ ≤ 2 * (9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 3) * 3 / ((v - y) / 3) ^ 3 := by
            have := h.I_le hv.le h1; gcongr
        _ = _ := by field_simp; ring
    calc _ ≤ 3 * (81 * (Fintype.card ι * Λ ^ 2) + 1458 * (Fintype.card ι * Λ ^ 2)) := by
          gcongr; exact (abs_sub _ _).trans (add_le_add b1 b2)
      _ = _ := by ring

theorem ConeData.A_deriv {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    ∃ A', HasDerivAt (AA k η y) A' v ∧ |A'| ≤ 4617 * (Fintype.card ι * Λ ^ 2) := ⟨_, h.A_deriv' hv h1⟩

/-- `AA·θ_i` is Lipschitz in the label `v` with constant `7047 N Λ³`. -/
theorem ConeData.At_lip (i : ι) {v w : ℝ} (hw : y < w) (hv : y < v) (hw1 : w ≤ y + 1) (hv1 : v ≤ y + 1) :
    |AA k η y v * tt k (η i) y v - AA k η y w * tt k (η i) y w| ≤ 7047 * (Fintype.card ι * Λ ^ 3) * |v - w| := by
  have hL := h.Λ_nonneg
  have cv : Convex ℝ (Ioc y (y + 1)) := convex_Ioc _ _
  have a : |AA k η y v - AA k η y w| ≤ 4617 * (Fintype.card ι * Λ ^ 2) * |v - w| := by
    have ex : ∀ z ∈ Ioc y (y + 1), ∃ A', HasDerivAt (AA k η y) A' z ∧ |A'| ≤ 4617 * (Fintype.card ι * Λ ^ 2) :=
      fun z hz => h.A_deriv hz.1 hz.2
    choose! A' hA' using ex
    exact cv.norm_image_sub_le_of_norm_hasDerivWithin_le (fun z hz => (hA' z hz).1.hasDerivWithinAt)
      (fun z hz => (hA' z hz).2) ⟨hw, hw1⟩ ⟨hv, hv1⟩
  have p : |(∫ x in y..v, η i x * Real.exp (-k x)) / rr k y v - (∫ x in y..w, η i x * Real.exp (-k x)) / rr k y w|
      ≤ 9 * Λ * |v - w| := by
    refine cv.norm_image_sub_le_of_norm_hasDerivWithin_le
      (f := fun v => (∫ w in y..v, η i w * Real.exp (-k w)) / rr k y v)
      (fun z (hz : z ∈ Ioc y (y + 1)) => (h.phi_deriv i hz.1).hasDerivWithinAt) (fun z hz => ?_) ⟨hw, hw1⟩ ⟨hv, hv1⟩
    have hr := h.r_pos hz.1
    have lo := h.r_lo hz.1.le
    have d : 0 < z - y := by linarith [hz.1]
    rw [Real.norm_eq_abs, abs_div, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_pos hr]
    calc _ ≤ 3 * (Λ * (z - y)) / ((z - y) / 3) := by
          have := h.t_le i hz.1; have := (exp_bds (h.k1 z)).2; gcongr
      _ = _ := by field_simp; ring
  have t : |tt k (η i) y v - tt k (η i) y w| ≤ 10 * Λ * |v - w| := by
    have e : tt k (η i) y v - tt k (η i) y w = (η i v - η i w) - ((∫ x in y..v, η i x * Real.exp (-k x)) / rr k y v
        - (∫ x in y..w, η i x * Real.exp (-k x)) / rr k y w) := by unfold tt; ring
    rw [e]; refine (abs_sub _ _).trans ((add_le_add (h.lip i v w) p).trans_eq (by ring))
  have e : AA k η y v * tt k (η i) y v - AA k η y w * tt k (η i) y w
      = AA k η y v * (tt k (η i) y v - tt k (η i) y w) + (AA k η y v - AA k η y w) * tt k (η i) y w := by ring
  rw [e]
  have hA : |AA k η y v| ≤ 243 * (Fintype.card ι * Λ ^ 2) := (h.A_le hv hv1).trans
    (mul_le_of_le_one_right (by positivity) (by linarith))
  have hT : |tt k (η i) y w| ≤ Λ := (h.t_le i hw).trans (mul_le_of_le_one_right hL (by linarith))
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  calc _ ≤ 243 * (Fintype.card ι * Λ ^ 2) * (10 * Λ * |v - w|) + 4617 * (Fintype.card ι * Λ ^ 2) * |v - w| * Λ := by gcongr
    _ = _ := by ring

end

/-- The rate depends only on the values on `[y,1]`. -/
theorem AA_congr {k' : ℝ → ℝ} {η' : ι → ℝ → ℝ} {v : ℝ} (hv : y ≤ v) (hk : ∀ w ∈ Icc y v, k w = k' w)
    (he : ∀ i, ∀ w ∈ Icc y v, η i w = η' i w) :
    AA k η y v = AA k' η' y v ∧ ∀ i, tt k (η i) y v = tt k' (η' i) y v := by
  have r : ∀ z ∈ Icc y v, rr k y z = rr k' y z := fun z hz => by
    unfold rr
    refine integral_congr fun w hw => ?_
    rw [uIcc_of_le hz.1] at hw; simp only [hk w ⟨hw.1, hw.2.trans hz.2⟩]
  have t : ∀ i, ∀ z ∈ Icc y v, tt k (η i) y z = tt k' (η' i) y z := fun i z hz => by
    have e : ∫ w in y..z, η i w * Real.exp (-k w) = ∫ w in y..z, η' i w * Real.exp (-k' w) := by
      refine integral_congr fun w hw => ?_
      rw [uIcc_of_le hz.1] at hw
      simp only [hk w ⟨hw.1, hw.2.trans hz.2⟩, he i w ⟨hw.1, hw.2.trans hz.2⟩]
    unfold tt; rw [r z hz, he i z hz, e]
  have t2 : ∀ z ∈ Icc y v, T2 k η y z = T2 k' η' y z := fun z hz =>
    Finset.sum_congr rfl fun i _ => by rw [t i z hz]
  have l : ∀ z ∈ Icc y v, LL k η y z = LL k' η' y z := fun z hz => by
    unfold LL
    refine integral_congr fun w hw => ?_
    rw [uIcc_of_le hz.1] at hw
    have hw' : w ∈ Icc y v := ⟨hw.1, hw.2.trans hz.2⟩
    simp only [hk w hw', t2 w hw', r w hw']
  have vm : v ∈ Icc y v := ⟨hv, le_rfl⟩
  have i : II k η y v = II k' η' y v := by
    unfold II
    refine integral_congr fun w hw => ?_
    rw [uIcc_of_le hv] at hw
    simp only [hk w hw, t2 w hw, l w hw]
  refine ⟨?_, fun i => t i v vm⟩
  unfold AA; rw [r v vm, hk y ⟨le_rfl, hv⟩, i]

end Certificates
