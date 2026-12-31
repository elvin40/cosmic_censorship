import Flrw.U1Symbol

/-! # Differentiable dependence of `dX/dr = -M(r,X)` on the initial value, for a scalar equation

`exists_flow`: `M` is Lipschitz, and `∂_y M = μ` is Lipschitz. The solution `X(r,y)` with `X(r₀,y) = y` exists for `|r - r₀| ≤ 1`, and
`∂_y X = g = exp(-∫ μ(ρ,X(ρ,y)) dρ)`, `g > 0`, `X` and `g` Lipschitz. This is step 3 of Lemma U. Mathlib has the Lipschitz dependence on the
initial value only.

`exists_deriv`: a function whose difference quotients have a uniform Lipschitz bound is differentiable. -/

open Set Filter Topology

namespace Flrw.Gen

/-- Rademacher's theorem gives points of differentiability near each point; the bound for the difference quotients gives the derivative there. -/
theorem exists_deriv {f : ℝ → ℝ} {C : ℝ} (hC : 0 ≤ C) (h1 : ∀ y y', |f y' - f y| ≤ C * |y' - y|)
    (h2 : ∀ h y y', |(f (y' + h) - f y') / h - (f (y + h) - f y) / h| ≤ C * |y' - y|) (y : ℝ) : ∃ L, HasDerivAt f L y := by
  have hl : LipschitzWith ⟨C, hC⟩ f := LipschitzWith.of_dist_le_mul fun y' y => by rw [Real.dist_eq, Real.dist_eq]; exact h1 y y'
  have hd : Dense {y | DifferentiableAt ℝ f y} := MeasureTheory.Measure.dense_of_ae hl.ae_differentiableAt_real
  simp only [hasDerivAt_iff_tendsto_slope_zero, smul_eq_mul]
  refine cauchy_map_iff_exists_tendsto.1 (Metric.cauchy_iff.2 ⟨inferInstance, fun ε hε => ?_⟩)
  obtain ⟨y', hy', hyy⟩ := Metric.dense_iff.1 hd y (ε / (4 * (C + 1))) (by positivity)
  obtain ⟨L, hL⟩ := show ∃ L, HasDerivAt f L y' from ⟨_, DifferentiableAt.hasDerivAt hyy⟩
  have h3 := (hasDerivAt_iff_tendsto_slope_zero.1 hL).eventually (Metric.ball_mem_nhds L (show 0 < ε / 4 by positivity))
  have h4 : C * |y' - y| < ε / 4 := by
    have : |y' - y| < ε / (4 * (C + 1)) := hy'
    rw [lt_div_iff₀ (by positivity)] at this
    nlinarith [abs_nonneg (y' - y)]
  have h5 : ∀ᶠ h in 𝓝[≠] (0 : ℝ), |h⁻¹ * (f (y + h) - f y) - L| < ε / 2 := by
    filter_upwards [h3] with h hh
    have h6 : |h⁻¹ * (f (y' + h) - f y') - L| < ε / 4 := hh
    have h7 := h2 h y' y
    rw [abs_sub_comm y y', div_eq_inv_mul, div_eq_inv_mul] at h7
    have := abs_sub_le (h⁻¹ * (f (y + h) - f y)) (h⁻¹ * (f (y' + h) - f y')) L
    linarith
  refine ⟨_, image_mem_map h5, ?_⟩
  rintro _ ⟨h, hh, rfl⟩ _ ⟨h', hh', rfl⟩
  have a1 : |h⁻¹ * (f (y + h) - f y) - L| < ε / 2 := hh
  have a2 : |h'⁻¹ * (f (y + h') - f y) - L| < ε / 2 := hh'
  rw [Real.dist_eq]
  have := abs_sub_le (h⁻¹ * (f (y + h) - f y)) L (h'⁻¹ * (f (y + h') - f y))
  rw [abs_sub_comm L] at this
  linarith

/-- Growth of a scalar function with `|D'| ≤ C |D|` on `[r₀-1,r₀+1]`, in both directions of time. -/
theorem growth {D D' : ℝ → ℝ} {C r₀ : ℝ} (hC : 0 ≤ C) (hD : ∀ r ∈ Icc (r₀ - 1) (r₀ + 1), HasDerivWithinAt D (D' r) (Icc (r₀ - 1) (r₀ + 1)) r)
    (h : ∀ r ∈ Icc (r₀ - 1) (r₀ + 1), |D' r| ≤ C * |D r|) {r : ℝ} (hr : r ∈ Icc (r₀ - 1) (r₀ + 1)) : |D r| ≤ Real.exp C * |D r₀| := by
  have h0 : r₀ ∈ Icc (r₀ - 1) (r₀ + 1) := ⟨by linarith, by linarith⟩
  have key : ∀ σ : ℝ, ∀ s ∈ Icc (r₀ - 1) (r₀ + 1), HasDerivWithinAt (fun s => D s ^ 2 * Real.exp (σ * s))
      ((2 * (D s * D' s) + σ * D s ^ 2) * Real.exp (σ * s)) (Icc (r₀ - 1) (r₀ + 1)) s := fun σ s hs => by
    have e1 : HasDerivAt (fun s : ℝ => Real.exp (σ * s)) (Real.exp (σ * s) * (σ * 1)) s := ((hasDerivAt_id s).const_mul σ).exp
    refine (((hD s hs).pow 2).mul e1.hasDerivWithinAt).congr_deriv ?_
    simp only [Pi.pow_apply]; push_cast; ring
  have bd : ∀ s ∈ Icc (r₀ - 1) (r₀ + 1), |D s * D' s| ≤ C * D s ^ 2 := fun s hs => by
    rw [abs_mul, ← sq_abs (D s)]
    have := mul_le_mul_of_nonneg_left (h s hs) (abs_nonneg (D s)); linarith
  have fin : D r ^ 2 ≤ Real.exp (2 * C) * D r₀ ^ 2 := by
    rcases le_total r₀ r with hle | hle
    · have := antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc _ _) (fun s hs => (key (-(2 * C)) s hs).continuousWithinAt)
        (fun s hs => (key (-(2 * C)) s (interior_subset hs)).mono interior_subset) (fun s hs => mul_nonpos_of_nonpos_of_nonneg
          (by linarith [(abs_le.1 (bd s (interior_subset hs))).2]) (Real.exp_nonneg _)) h0 hr hle
      beta_reduce at this
      have e1 : Real.exp (-(2 * C) * r₀) = Real.exp (2 * C * (r - r₀)) * Real.exp (-(2 * C) * r) := by rw [← Real.exp_add]; congr 1; ring
      rw [e1, ← mul_assoc] at this
      refine (le_of_mul_le_mul_right this (Real.exp_pos _)).trans ?_
      rw [mul_comm]
      exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.2 (by nlinarith [hr.2])) (sq_nonneg _)
    · have := monotoneOn_of_hasDerivWithinAt_nonneg (convex_Icc _ _) (fun s hs => (key (2 * C) s hs).continuousWithinAt)
        (fun s hs => (key (2 * C) s (interior_subset hs)).mono interior_subset) (fun s hs => mul_nonneg
          (by linarith [(abs_le.1 (bd s (interior_subset hs))).1]) (Real.exp_nonneg _)) hr h0 hle
      beta_reduce at this
      have e1 : Real.exp (2 * C * r₀) = Real.exp (2 * C * (r₀ - r)) * Real.exp (2 * C * r) := by rw [← Real.exp_add]; congr 1; ring
      rw [e1, ← mul_assoc] at this
      refine (le_of_mul_le_mul_right this (Real.exp_pos _)).trans ?_
      rw [mul_comm]
      exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.2 (by nlinarith [hr.1])) (sq_nonneg _)
  refine abs_le_of_sq_le_sq ?_ (by positivity)
  rw [mul_pow, sq_abs, ← Real.exp_natCast_mul]
  exact_mod_cast fin

set_option maxHeartbeats 800000 in
/-- **The solutions and their derivative in the initial value.** -/
theorem exists_flow {M μ : ℝ → ℝ → ℝ} {C : ℝ} (hC : 0 ≤ C) (hM : ∀ r y, |M r y| ≤ C)
    (hL : ∀ r r' y y', |M r' y' - M r y| ≤ C * (|r' - r| + |y' - y|)) (hμ : ∀ r y, HasDerivAt (M r) (μ r y) y)
    (hμL : ∀ r r' y y', |μ r' y' - μ r y| ≤ C * (|r' - r| + |y' - y|)) (r₀ : ℝ) :
    ∃ (X g : ℝ → ℝ → ℝ) (C' : ℝ), 0 < C' ∧ (∀ y, X r₀ y = y) ∧
      (∀ r ∈ Ioo (r₀ - 1) (r₀ + 1), ∀ y, HasDerivAt (fun r => X r y) (-M r (X r y)) r ∧ HasDerivAt (X r) (g r y) y ∧ C'⁻¹ ≤ g r y ∧ g r y ≤ C') ∧
      ∀ r ∈ Ioo (r₀ - 1) (r₀ + 1), ∀ r' ∈ Ioo (r₀ - 1) (r₀ + 1), ∀ y y',
        |X r' y' - X r y| ≤ C' * (|r' - r| + |y' - y|) ∧ |g r' y' - g r y| ≤ C' * (|r' - r| + |y' - y|) := by
  set J := Icc (r₀ - 1) (r₀ + 1) with hJ
  have h0 : r₀ ∈ J := ⟨by linarith, by linarith⟩
  have hIJ : Ioo (r₀ - 1) (r₀ + 1) ⊆ J := Ioo_subset_Icc_self
  let c : NNReal := ⟨C, hC⟩
  have pl : ∀ y : ℝ, IsPicardLindelof (fun r y => -M r y) (tmin := r₀ - 1) (tmax := r₀ + 1) ⟨r₀, h0⟩ y c 0 c c := fun y =>
    { lipschitzOnWith := fun r _ => (LipschitzWith.of_dist_le_mul fun y' y => by
        rw [Real.dist_eq, Real.dist_eq, ← neg_sub', abs_neg]
        have := hL r r y y'; rwa [sub_self, abs_zero, zero_add] at this).lipschitzOnWith
      continuousOn := fun y _ => by
        have : LipschitzWith c fun r => M r y := LipschitzWith.of_dist_le_mul fun r' r => by
          rw [Real.dist_eq, Real.dist_eq]; have := hL r r' y y; rwa [sub_self, abs_zero, add_zero] at this
        exact this.continuous.neg.continuousOn
      norm_le := fun r _ y _ => by rw [Real.norm_eq_abs, abs_neg]; exact hM r y
      mul_max_le := by simp }
  choose X' hX0 hX using fun y => (pl y).exists_eq_forall_mem_Icc_hasDerivWithinAt₀
  let X : ℝ → ℝ → ℝ := fun r y => X' y r
  have hXc : ∀ y, ContinuousOn (fun r => X r y) J := fun y r hr => (hX y r hr).continuousWithinAt
  -- Lipschitz dependence on the initial value
  have hXL : ∀ r ∈ J, ∀ y y', |X r y' - X r y| ≤ Real.exp C * |y' - y| := fun r hr y y' => by
    have := growth (D := fun r => X r y' - X r y) hC (fun s hs => (hX y' s hs).sub (hX y s hs)) (fun s hs => by
      rw [← neg_sub', abs_neg]; have := hL s s (X s y) (X s y'); rwa [sub_self, abs_zero, zero_add] at this) hr
    beta_reduce at this
    rwa [show X r₀ y' = y' from hX0 y', show X r₀ y = y from hX0 y] at this
  have hμC : ∀ r y, |μ r y| ≤ C := fun r y => by
    have hl : LipschitzWith c (M r) := LipschitzWith.of_dist_le_mul fun y' y => by
      rw [Real.dist_eq, Real.dist_eq]; have := hL r r y y'; rwa [sub_self, abs_zero, zero_add] at this
    have := norm_deriv_le_of_lipschitz (x₀ := y) hl
    rwa [(hμ r y).deriv] at this
  let ν : ℝ → ℝ → ℝ := fun y r => μ r (X r y)
  have hνc : ∀ y, ContinuousOn (ν y) J := fun y r hr => by
    have h1 : Tendsto (fun r' => C * (|r' - r| + |X r' y - X r y|)) (𝓝[J] r) (𝓝 0) := by
      have a1 : ContinuousWithinAt (fun r' => C * (|r' - r| + |X r' y - X r y|)) J r :=
        ((((continuousWithinAt_id.sub continuousWithinAt_const).abs).add (((hXc y r hr).sub continuousWithinAt_const).abs))).const_mul C
      simpa using a1.tendsto
    exact tendsto_iff_dist_tendsto_zero.2 (squeeze_zero (fun _ => dist_nonneg) (fun r' => by rw [Real.dist_eq]; exact hμL r r' _ _) h1)
  have sub : ∀ {r s : ℝ}, r ∈ J → s ∈ J → uIcc r s ⊆ J := fun hr hs => uIcc_subset_Icc hr hs
  have hνi : ∀ y, ∀ {r s : ℝ}, r ∈ J → s ∈ J → IntervalIntegrable (ν y) MeasureTheory.volume r s := fun y r s hr hs =>
    ((hνc y).mono (sub hr hs)).intervalIntegrable
  let P : ℝ → ℝ → ℝ := fun y r => ∫ ρ in r₀..r, ν y ρ
  have len : ∀ {r s : ℝ}, r ∈ J → s ∈ J → |r - s| ≤ 2 := fun hr hs => by rw [abs_le]; constructor <;> linarith [hr.1, hr.2, hs.1, hs.2]
  have len0 : ∀ {r : ℝ}, r ∈ J → |r - r₀| ≤ 1 := fun hr => by rw [abs_le]; constructor <;> linarith [hr.1, hr.2]
  have hP1 : ∀ y, ∀ r ∈ J, |P y r| ≤ C := fun y r hr => by
    have := intervalIntegral.norm_integral_le_of_norm_le_const (a := r₀) (b := r) (f := ν y) (C := C) fun ρ _ => hμC _ _
    exact this.trans (mul_le_of_le_one_right hC (len0 hr))
  have hP2 : ∀ y, ∀ r ∈ J, ∀ r' ∈ J, |P y r' - P y r| ≤ C * |r' - r| := fun y r hr r' hr' => by
    have e : P y r' - P y r = ∫ ρ in r..r', ν y ρ := intervalIntegral.integral_interval_sub_left (hνi y h0 hr') (hνi y h0 hr)
    rw [e]
    exact intervalIntegral.norm_integral_le_of_norm_le_const (f := ν y) fun ρ _ => hμC _ _
  have hP3 : ∀ y y', ∀ r ∈ J, |P y' r - P y r| ≤ C * Real.exp C * |y' - y| := fun y y' r hr => by
    have e : P y' r - P y r = ∫ ρ in r₀..r, (ν y' ρ - ν y ρ) := (intervalIntegral.integral_sub (hνi y' h0 hr) (hνi y h0 hr)).symm
    rw [e]
    have := intervalIntegral.norm_integral_le_of_norm_le_const (a := r₀) (b := r) (f := fun ρ => ν y' ρ - ν y ρ) (C := C * Real.exp C * |y' - y|) fun ρ hρ => by
      have h1 := hμL ρ ρ (X ρ y) (X ρ y')
      rw [sub_self, abs_zero, zero_add] at h1
      exact h1.trans (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (hXL ρ (sub h0 hr (uIoc_subset_uIcc hρ)) y y') hC)
    exact this.trans (mul_le_of_le_one_right (by positivity) (len0 hr))
  have hPd : ∀ y, ∀ r ∈ Ioo (r₀ - 1) (r₀ + 1), HasDerivAt (P y) (ν y r) r := fun y r hr =>
    intervalIntegral.integral_hasDerivAt_right (hνi y h0 (hIJ hr))
      (((hνc y).mono hIJ).stronglyMeasurableAtFilter isOpen_Ioo r hr) ((hνc y).continuousAt (Icc_mem_nhds hr.1 hr.2))
  let g : ℝ → ℝ → ℝ := fun r y => Real.exp (-P y r)
  have eL : ∀ {u v : ℝ}, |u| ≤ C → |v| ≤ C → |Real.exp (-u) - Real.exp (-v)| ≤ Real.exp C * |u - v| := fun {u v} hu hv => by
    have := (convex_Icc (-C) C).norm_image_sub_le_of_norm_hasDerivWithin_le (f := Real.exp) (f' := Real.exp) (C := Real.exp C) (x := -v) (y := -u)
      (fun x _ => (Real.hasDerivAt_exp x).hasDerivWithinAt) (fun x hx => by rw [Real.norm_eq_abs, Real.abs_exp]; exact Real.exp_le_exp.2 hx.2)
      ⟨by linarith [(abs_le.1 hv).2], by linarith [(abs_le.1 hv).1]⟩ ⟨by linarith [(abs_le.1 hu).2], by linarith [(abs_le.1 hu).1]⟩
    rw [Real.norm_eq_abs, Real.norm_eq_abs, show -u - -v = -(u - v) by ring, abs_neg] at this
    exact this
  have taylor : ∀ s u v, |M s v - M s u - μ s u * (v - u)| ≤ C * |v - u| ^ 2 := fun s u v => by
    have := (convex_uIcc u v).norm_image_sub_le_of_norm_hasDerivWithin_le (f := fun w => M s w - μ s u * w) (C := C * |v - u|)
      (fun w _ => ((hμ s w).sub ((hasDerivAt_id w).const_mul (μ s u))).hasDerivWithinAt) (fun w hw => by
        have h1 := hμL s s u w
        rw [sub_self, abs_zero, zero_add] at h1
        rw [mul_one, Real.norm_eq_abs]
        exact h1.trans (mul_le_mul_of_nonneg_left (abs_sub_left_of_mem_uIcc hw) hC)) left_mem_uIcc right_mem_uIcc
    beta_reduce at this
    rw [Real.norm_eq_abs, Real.norm_eq_abs] at this
    refine (le_of_eq ?_).trans (this.trans (le_of_eq (by ring)))
    congr 1; ring
  -- the derivative in the initial value
  have hder : ∀ r ∈ Ioo (r₀ - 1) (r₀ + 1), ∀ y, HasDerivAt (X r) (g r y) y := fun r hr y => by
    have quad : ∀ y', |(X r y' - X r y) * Real.exp (P y r) - (y' - y)| ≤ Real.exp C * (C * (Real.exp C * |y' - y|) ^ 2) := fun y' => by
      have h1 := (convex_Ioo (r₀ - 1) (r₀ + 1)).norm_image_sub_le_of_norm_hasDerivWithin_le (f := fun s => (X s y' - X s y) * Real.exp (P y s))
        (C := Real.exp C * (C * (Real.exp C * |y' - y|) ^ 2)) (fun s hs => (((((hX y' s (hIJ hs)).hasDerivAt (Icc_mem_nhds hs.1 hs.2)).sub
          ((hX y s (hIJ hs)).hasDerivAt (Icc_mem_nhds hs.1 hs.2))).mul (hPd y s hs).exp)).hasDerivWithinAt) (fun s hs => by
          have a1 := taylor s (X s y) (X s y')
          have a2 : |X s y' - X s y| ^ 2 ≤ (Real.exp C * |y' - y|) ^ 2 := pow_le_pow_left₀ (abs_nonneg _) (hXL s (hIJ hs) y y') 2
          have a3 : Real.exp (P y s) ≤ Real.exp C := Real.exp_le_exp.2 (abs_le.1 (hP1 y s (hIJ hs))).2
          have e1 : (-M s (X' y' s) - -M s (X' y s)) * Real.exp (P y s) + (X s y' - X s y) * (Real.exp (P y s) * ν y s) =
              -(Real.exp (P y s) * (M s (X s y') - M s (X s y) - μ s (X s y) * (X s y' - X s y))) := by
            simp only [X, ν]; ring
          refine (congrArg _ e1).le.trans ?_
          rw [Real.norm_eq_abs, abs_neg, abs_mul, Real.abs_exp]
          exact mul_le_mul a3 (a1.trans (mul_le_mul_of_nonneg_left a2 hC)) (abs_nonneg _) (Real.exp_nonneg _))
        (show r₀ ∈ Ioo (r₀ - 1) (r₀ + 1) from ⟨by linarith, by linarith⟩) hr
      have e2 : P y r₀ = 0 := intervalIntegral.integral_same
      beta_reduce at h1
      rw [e2, Real.exp_zero, mul_one, show X r₀ y' = y' from hX0 y', show X r₀ y = y from hX0 y] at h1
      exact h1.trans (mul_le_of_le_one_right (by positivity) (len0 (hIJ hr)))
    have h2 : (fun y' => X r y' - X r y - (y' - y) * g r y) =O[𝓝 y] fun y' => ‖y' - y‖ ^ 2 := by
      refine Asymptotics.IsBigO.of_bound (Real.exp C * (Real.exp C * (C * Real.exp C ^ 2))) (.of_forall fun y' => ?_)
      have e1 : X r y' - X r y - (y' - y) * g r y = g r y * ((X r y' - X r y) * Real.exp (P y r) - (y' - y)) := by
        have : g r y * Real.exp (P y r) = 1 := by rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
        linear_combination -(X r y' - X r y) * this
      have e3 : g r y ≤ Real.exp C := Real.exp_le_exp.2 (by linarith [(abs_le.1 (hP1 y r (hIJ hr))).1])
      rw [e1, norm_mul, Real.norm_eq_abs, Real.abs_exp, norm_pow, norm_norm, Real.norm_eq_abs, Real.norm_eq_abs]
      refine (mul_le_mul e3 (quad y') (abs_nonneg _) (Real.exp_nonneg _)).trans (le_of_eq (by ring))
    have h3 := (h2.hasFDerivAt (by norm_num)).hasDerivAt.add (((hasDerivAt_id y).sub_const y).mul_const (g r y))
    refine ((h3.add_const (X r y)).congr_of_eventuallyEq (.of_forall fun y' => ?_)).congr_deriv (by simp)
    simp
  have hE : 1 ≤ Real.exp C := Real.one_le_exp hC
  refine ⟨X, g, Real.exp C * (1 + C + C * Real.exp C), by positivity, hX0, fun r hr y => ⟨(hX y r (hIJ hr)).hasDerivAt (Icc_mem_nhds hr.1 hr.2), hder r hr y, ?_, ?_⟩,
    fun r hr r' hr' y y' => ⟨?_, ?_⟩⟩
  · rw [show g r y = (Real.exp (P y r))⁻¹ from Real.exp_neg _]
    refine inv_anti₀ (Real.exp_pos _) ((Real.exp_le_exp.2 (abs_le.1 (hP1 y r (hIJ hr))).2).trans (le_mul_of_one_le_right (Real.exp_pos _).le ?_))
    nlinarith [mul_nonneg hC (Real.exp_pos C).le]
  · refine (Real.exp_le_exp.2 (show -P y r ≤ C by linarith [(abs_le.1 (hP1 y r (hIJ hr))).1])).trans (le_mul_of_one_le_right (Real.exp_pos _).le ?_)
    nlinarith [mul_nonneg hC (Real.exp_pos C).le]
  · have a1 := hXL r' (hIJ hr') y y'
    have a2 : |X r' y - X r y| ≤ C * |r' - r| := by
      have := (convex_Icc (r₀ - 1) (r₀ + 1)).norm_image_sub_le_of_norm_hasDerivWithin_le (hX y) (fun s _ => by
        rw [Real.norm_eq_abs, abs_neg]; exact hM s _) (hIJ hr) (hIJ hr')
      exact this
    have a3 := abs_sub_le (X r' y') (X r' y) (X r y)
    have a4 := abs_nonneg (r' - r)
    have a5 := abs_nonneg (y' - y)
    have a6 := mul_nonneg hC (Real.exp_pos C).le
    have a7 : C ≤ Real.exp C * (1 + C + C * Real.exp C) := by nlinarith
    have a8 : Real.exp C ≤ Real.exp C * (1 + C + C * Real.exp C) := le_mul_of_one_le_right (Real.exp_pos _).le (by linarith)
    have a9 := mul_le_mul_of_nonneg_right a7 a4
    have a10 := mul_le_mul_of_nonneg_right a8 a5
    linarith
  · have a1 := (eL (hP1 y' r' (hIJ hr')) (hP1 y r (hIJ hr)))
    have a2 := abs_sub_le (P y' r') (P y' r) (P y r)
    have a3 := hP2 y' r (hIJ hr) r' (hIJ hr')
    have a4 := hP3 y y' r (hIJ hr)
    refine a1.trans ?_
    rw [mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (Real.exp_pos C).le
    have a5 := abs_nonneg (r' - r)
    have a6 := abs_nonneg (y' - y)
    have a7 := mul_nonneg hC (Real.exp_pos C).le
    nlinarith [mul_nonneg a7 a5, mul_nonneg hC a6]

end Flrw.Gen
