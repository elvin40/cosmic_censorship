import Flrw.KasnerNull
import Flrw.Segments

/-! # The null limits of the anisotropic metrics are not flat

`flat_identity`: three points on a timelike segment of Minkowski space and one more point satisfy a
polynomial identity in their separations. `plane_wave_not_flat`: the limit separations of
`Flrw/KasnerNull.lean` do not satisfy it. The proof continues the identity analytically to `t → ∞`. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ}

/-! ## The identity in Minkowski space -/

theorem flat_identity {Z P₁ P₂ P₃ : V n} {μ T₁ T₂ T₃ D₁ D₂ D₃ : ℝ} (hμ : 0 < μ) (h12 : T₁ < T₂)
    (h23 : T₂ < T₃) (e12 : d0 P₁ P₂ = μ * (T₂ - T₁)) (e23 : d0 P₂ P₃ = μ * (T₃ - T₂))
    (e13 : d0 P₁ P₃ = μ * (T₃ - T₁)) (h1 : 0 < D₁) (h2 : 0 < D₂) (h3 : 0 < D₃)
    (d1 : d0 Z P₁ = μ * D₁) (d2 : d0 Z P₂ = μ * D₂) (d3 : d0 Z P₃ = μ * D₃) :
    (D₃ ^ 2 - T₃ ^ 2 - (D₁ ^ 2 - T₁ ^ 2)) * (T₂ - T₁) = (D₂ ^ 2 - T₂ ^ 2 - (D₁ ^ 2 - T₁ ^ 2)) * (T₃ - T₁) := by
  have sq : ∀ {A B : V n} {c : ℝ}, 0 < c → d0 A B = μ * c → 0 < len (B - A) ∧ len (B - A) = μ * c ∧
      η (B - A) (B - A) = -(μ * c) ^ 2 := fun {A B c} hc h => by
    have hf : Fut (B - A) := d0_pos.1 (by rw [h]; positivity)
    have hl : len (B - A) = μ * c := by rw [← d0_of_fut hf, h]
    exact ⟨hf.len_pos, hl, by rw [← hl, len_sq hf.2.le, neg_neg]⟩
  obtain ⟨p12, l12, _⟩ := sq (sub_pos.2 h12) e12
  obtain ⟨p23, l23, _⟩ := sq (sub_pos.2 h23) e23
  obtain ⟨p13, l13, q13⟩ := sq (sub_pos.2 (h12.trans h23)) e13
  obtain ⟨_, _, q1⟩ := sq h1 d1
  obtain ⟨_, _, q2⟩ := sq h2 d2
  obtain ⟨_, _, q3⟩ := sq h3 d3
  have e : P₃ - P₁ - (P₂ - P₁) = P₃ - P₂ := by abel
  obtain ⟨s, hs, hx⟩ := equality_flat (P₂ - P₁) (P₃ - P₁) p12 (by rw [e]; exact p23) (by
    rw [e]; change len _ + len _ = len _; rw [l12, l23, l13]; ring)
  have hsv : s * (T₃ - T₁) = T₂ - T₁ := by
    have := l12; rw [hx, len_smul _ hs, l13] at this
    have h4 : μ * (s * (T₃ - T₁)) = μ * (T₂ - T₁) := by linarith
    exact mul_left_cancel₀ hμ.ne' h4
  have e2 : P₂ - Z = (P₁ - Z) + s • (P₃ - P₁) := by rw [← hx]; abel
  have e3 : P₃ - Z = (P₁ - Z) + (P₃ - P₁) := by abel
  rw [e2] at q2
  rw [e3] at q3
  generalize P₁ - Z = A at q1 q2 q3
  generalize P₃ - P₁ = B at q13 q2 q3
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, η_symm B A] at q2 q3
  have hμ2 : μ ^ 2 ≠ 0 := by positivity
  refine mul_left_cancel₀ hμ2 ?_
  linear_combination (T₂ - T₁) * q3 - (T₃ - T₁) * q2 + (T₃ - T₂) * q1 -
    ((T₂ - T₁) - s ^ 2 * (T₃ - T₁)) * q13 + 2 * η A B * hsv -
    μ ^ 2 * (T₃ - T₁) * (s * (T₃ - T₁) + (T₂ - T₁)) * hsv

/-! ## Primitives of analytic functions -/

theorem analytic_prim {f F : ℝ → ℝ} (hf : AnalyticOnNhd ℝ f (Ioi 0))
    (hF : ∀ t, 0 < t → HasDerivAt F (f t) t) : AnalyticOnNhd ℝ F (Ioi 0) := by
  intro x hx
  have hx : 0 < x := hx
  obtain ⟨q, hq⟩ := hf x hx
  obtain ⟨ε, hε, hball⟩ := Metric.eventually_nhds_iff.1 (hasFPowerSeriesAt_iff.1 hq)
  let r := min (ε / 2) (x / 2)
  have hr : 0 < r := lt_min (by positivity) (by positivity)
  have hs := (hball (y := r) (by
    rw [Real.dist_eq, sub_zero, abs_of_pos hr]; exact (min_le_left _ _).trans_lt (by linarith))).summable
  obtain ⟨K, hK⟩ := (hs.tendsto_atTop_zero.norm.bddAbove_range)
  have hK' : ∀ m, r ^ m * |q.coeff m| ≤ K := fun m => by
    have := hK ⟨m, rfl⟩
    simpa [abs_mul, abs_of_pos hr] using this
  let c : ℕ → ℝ := fun m => Nat.casesOn m (F x) fun m => q.coeff m / (m + 1)
  refine ⟨FormalMultilinearSeries.ofScalars ℝ c, hasFPowerSeriesAt_iff.2 ?_⟩
  filter_upwards [Metric.ball_mem_nhds (0 : ℝ) (half_pos hr)] with z hz
  have hz' : |z| < r / 2 := by simpa using hz
  have small : ∀ s ∈ uIoc 0 z, |s| ≤ |z| := fun s hs => by
    rcases le_total 0 z with h | h
    · rw [uIoc_of_le h] at hs; rw [abs_of_pos hs.1, abs_of_nonneg h]; exact hs.2
    · rw [uIoc_of_ge h] at hs; rw [abs_of_nonpos hs.2, abs_of_nonpos h]; linarith [hs.1]
  have small' : ∀ s ∈ uIcc 0 z, |s| < r := fun s hs => by
    rcases le_total 0 z with h | h
    · rw [uIcc_of_le h] at hs; rw [abs_of_nonneg h] at hz'; rw [abs_of_nonneg hs.1]; linarith [hs.2]
    · rw [uIcc_of_ge h] at hs; rw [abs_of_nonpos h] at hz'; rw [abs_of_nonpos hs.2]; linarith [hs.1]
  have hgeo : Summable fun m : ℕ => K * (1 / 2 : ℝ) ^ m := (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left K
  have h1 : HasSum (fun m : ℕ => ∫ s in (0 : ℝ)..z, s ^ m * q.coeff m) (∫ s in (0 : ℝ)..z, f (x + s)) := by
    refine intervalIntegral.hasSum_integral_of_dominated_convergence (fun m _ => K * (1 / 2) ^ m)
      (fun m => (by fun_prop : Continuous fun s : ℝ => s ^ m * q.coeff m).aestronglyMeasurable)
      (fun m => .of_forall fun s hs => ?_) (.of_forall fun _ _ => hgeo) intervalIntegrable_const
      (.of_forall fun s hs => ?_)
    · have h2 : |s| ≤ r / 2 := (small s hs).trans hz'.le
      rw [Real.norm_eq_abs, abs_mul, abs_pow]
      calc |s| ^ m * |q.coeff m| ≤ (r / 2) ^ m * |q.coeff m| := by gcongr
        _ = (r ^ m * |q.coeff m|) * (1 / 2) ^ m := by rw [div_eq_mul_one_div, mul_pow]; ring
        _ ≤ _ := by gcongr; exact hK' m
    · have h2 : |s| < ε := ((small s hs).trans_lt hz').trans_le (by have := min_le_left (ε / 2) (x / 2); linarith)
      simpa using hball (y := s) (by rwa [Real.dist_eq, sub_zero])
  have h2 : ∫ s in (0 : ℝ)..z, f (x + s) = F (x + z) - F x := by
    have hpos : ∀ s ∈ uIcc 0 z, 0 < x + s := fun s hs => by
      have := (abs_lt.1 (small' s hs)).1; have := min_le_right (ε / 2) (x / 2); linarith
    have := intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun s => F (x + s)) (f' := fun s => f (x + s))
      (a := 0) (b := z) (fun s hs => (hF _ (hpos s hs)).comp_const_add x s) (ContinuousOn.intervalIntegrable
        fun s hs => ((hf _ (hpos s hs)).continuousAt.comp (f := fun s => x + s)
          (by fun_prop)).continuousWithinAt)
    simpa using this
  rw [h2] at h1
  have h3 : ∀ m : ℕ, ∫ s in (0 : ℝ)..z, s ^ m * q.coeff m = z ^ (m + 1) • c (m + 1) := fun m => by
    rw [intervalIntegral.integral_mul_const, integral_pow]; simp [c]; ring
  simp only [h3] at h1
  have h4 := (hasSum_nat_add_iff (f := fun m => z ^ m • c m) 1).1 h1
  simpa [c] using h4

/-! ## The transverse quadratic form -/

section form
variable {p ω : Fin n → ℝ}

/-- Matrix of the transverse form at time `s`. -/
noncomputable def gm (p ω : Fin n → ℝ) (s : ℝ) (i j : Fin n) : ℝ :=
  (if i = j then s ^ (-(2 * p i)) / √(ksq p ω s) else 0) -
    ω i * ω j * s ^ (-(2 * p i)) * s ^ (-(2 * p j)) / √(ksq p ω s) ^ 3

theorem gm_symm (s : ℝ) (i j : Fin n) : gm p ω s i j = gm p ω s j i := by
  by_cases h : i = j
  · rw [h]
  · simp only [gm, h, Ne.symm h, ite_false]; ring

theorem trv_eq (b : Fin n → ℝ) (i : Fin n) (s : ℝ) : trv p ω b i s = ∑ j, gm p ω s i j * b j := by
  have h1 : ∑ j, gm p ω s i j * b j = (∑ j, (if i = j then s ^ (-(2 * p i)) / √(ksq p ω s) * b j else 0)) -
      ω i * s ^ (-(2 * p i)) / √(ksq p ω s) ^ 3 * ∑ j, ω j * b j * s ^ (-(2 * p j)) := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [gm]; split_ifs <;> ring
  rw [h1, Finset.sum_ite_eq, trv, crs]; simp; ring

theorem trv_symm (b c : Fin n → ℝ) (s : ℝ) :
    ∑ i, c i * trv p ω b i s = ∑ i, b i * trv p ω c i s := by
  simp only [trv_eq, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by rw [gm_symm]; ring

theorem trv_sub (b c : Fin n → ℝ) (i : Fin n) (s : ℝ) :
    trv p ω (b - c) i s = trv p ω b i s - trv p ω c i s := by
  simp only [trv_eq, Pi.sub_apply, mul_sub, Finset.sum_sub_distrib]

theorem trv_smul (a : ℝ) (b : Fin n → ℝ) (i : Fin n) (s : ℝ) :
    trv p ω (a • b) i s = a * trv p ω b i s := by
  simp only [trv_eq, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

/-- The transverse form. -/
noncomputable def qf (p ω b : Fin n → ℝ) (s : ℝ) : ℝ := ∑ i, b i * trv p ω b i s

theorem qf_eq (hω : ω ≠ 0) (b : Fin n → ℝ) {s : ℝ} (hs : 0 < s) : qf p ω b s =
    1 / √(ksq p ω s) * ∑ i, s ^ (-(2 * p i)) * (b i - crs p ω b s / ksq p ω s * ω i) ^ 2 := by
  have hB := ksq_pos (p := p) hω hs
  have hβ := Real.sqrt_pos.2 hB
  have hB2 : √(ksq p ω s) ^ 2 = ksq p ω s := Real.sq_sqrt hB.le
  have e1 : qf p ω b s = ksq p b s / √(ksq p ω s) - crs p ω b s ^ 2 / √(ksq p ω s) ^ 3 := by
    have a1 : ksq p b s / √(ksq p ω s) = ∑ i, b i ^ 2 * s ^ (-(2 * p i)) / √(ksq p ω s) := by
      rw [ksq, Finset.sum_div]
    have a2 : crs p ω b s ^ 2 / √(ksq p ω s) ^ 3 = ∑ i, ω i * b i * s ^ (-(2 * p i)) *
        (crs p ω b s / √(ksq p ω s) ^ 3) := by
      rw [← Finset.sum_mul, ← crs]; ring
    rw [a1, a2, qf, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [trv]; ring
  have e2 : ∀ m : ℝ, ∑ i, s ^ (-(2 * p i)) * (b i - m * ω i) ^ 2 =
      ksq p b s - 2 * m * crs p ω b s + m ^ 2 * ksq p ω s := fun m => by
    simp only [ksq, crs, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e1, e2]
  generalize √(ksq p ω s) = β at hβ hB2 ⊢
  rw [← hB2]
  field_simp
  ring

theorem qf_nonneg (hω : ω ≠ 0) (b : Fin n → ℝ) {s : ℝ} (hs : 0 < s) : 0 ≤ qf p ω b s := by
  rw [qf_eq hω b hs]
  exact mul_nonneg (one_div_nonneg.2 (Real.sqrt_nonneg _)) (Finset.sum_nonneg fun i _ =>
    mul_nonneg (Real.rpow_nonneg hs.le _) (sq_nonneg _))

theorem qf_continuousOn (hω : ω ≠ 0) (b : Fin n → ℝ) : ContinuousOn (qf p ω b) (Ioi 0) :=
  continuousOn_finsetSum _ fun i _ => continuousOn_const.mul (trv_continuousOn hω b i)

theorem sq_le_sum_sub {b : Fin n → ℝ} (hb : ∑ i, ω i * b i = 0) (m : ℝ) :
    ∑ i, b i ^ 2 ≤ ∑ i, (b i - m * ω i) ^ 2 := by
  have : ∑ i, (b i - m * ω i) ^ 2 = ∑ i, b i ^ 2 - 2 * m * ∑ i, ω i * b i + m ^ 2 * ∑ i, ω i ^ 2 := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [this, hb]
  have := mul_nonneg (sq_nonneg m) (Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => sq_nonneg (ω i))
  linarith

theorem qf_pos (hω : ω ≠ 0) {b : Fin n → ℝ} (hb : ∑ i, ω i * b i = 0) (hb0 : b ≠ 0) {s : ℝ} (hs : 0 < s) :
    0 < qf p ω b s := by
  rw [qf_eq hω b hs]
  refine mul_pos (one_div_pos.2 (Real.sqrt_pos.2 (ksq_pos hω hs))) ?_
  have h1 := sq_le_sum_sub hb (crs p ω b s / ksq p ω s)
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hb0
  have h2 : 0 < ∑ i, b i ^ 2 := Finset.sum_pos' (fun _ _ => sq_nonneg _)
    ⟨i, Finset.mem_univ i, (sq_nonneg _).lt_of_ne' (pow_ne_zero 2 hi)⟩
  obtain ⟨j, _, hj⟩ := Finset.exists_ne_zero_of_sum_ne_zero (h2.trans_le h1).ne'
  exact Finset.sum_pos' (fun _ _ => mul_nonneg (Real.rpow_nonneg hs.le _) (sq_nonneg _))
    ⟨j, Finset.mem_univ j, mul_pos (Real.rpow_pos_of_pos hs _) ((sq_nonneg _).lt_of_ne' hj)⟩

/-! ## The dual form, as a function of the end point -/

/-- The integrated transverse form. -/
noncomputable def Mf (p ω : Fin n → ℝ) (t₀ t : ℝ) (b c : Fin n → ℝ) : ℝ :=
  ∑ i, c i * ∫ s in t₀..t, trv p ω b i s

variable (hω : ω ≠ 0) {t₀ : ℝ} (h0 : 0 < t₀)
include hω h0

theorem Mf_eq {t : ℝ} (ht : t₀ ≤ t) (b c : Fin n → ℝ) :
    Mf p ω t₀ t b c = ∫ s in t₀..t, ∑ i, c i * trv p ω b i s := by
  rw [intervalIntegral.integral_finsetSum fun i _ => (intble (trv_continuousOn hω b i) h0 ht).const_mul _]
  simp only [Mf, intervalIntegral.integral_const_mul]

theorem Mf_symm {t : ℝ} (ht : t₀ ≤ t) (b c : Fin n → ℝ) : Mf p ω t₀ t b c = Mf p ω t₀ t c b := by
  rw [Mf_eq hω h0 ht, Mf_eq hω h0 ht]
  exact intervalIntegral.integral_congr fun s _ => trv_symm b c s

theorem Mf_self {t : ℝ} (ht : t₀ ≤ t) (b : Fin n → ℝ) : Mf p ω t₀ t b b = ∫ s in t₀..t, qf p ω b s :=
  Mf_eq hω h0 ht b b

theorem Mf_nonneg {t : ℝ} (ht : t₀ ≤ t) (b : Fin n → ℝ) : 0 ≤ Mf p ω t₀ t b b := by
  rw [Mf_self hω h0 ht]
  exact intervalIntegral.integral_nonneg ht fun s hs => qf_nonneg hω b (h0.trans_le hs.1)

theorem Mf_sub {t : ℝ} (ht : t₀ ≤ t) (b c : Fin n → ℝ) (a : ℝ) : Mf p ω t₀ t (b - a • c) (b - a • c) =
    Mf p ω t₀ t b b - 2 * a * Mf p ω t₀ t b c + a ^ 2 * Mf p ω t₀ t c c := by
  have e : ∀ d : Fin n → ℝ, Mf p ω t₀ t (b - a • c) d = Mf p ω t₀ t b d - a * Mf p ω t₀ t c d := fun d => by
    simp only [Mf, trv_sub, trv_smul, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [intervalIntegral.integral_sub (intble (trv_continuousOn hω b i) h0 ht)
      ((intble (trv_continuousOn hω c i) h0 ht).const_mul _), intervalIntegral.integral_const_mul]
    ring
  have e2 : ∀ d d' : Fin n → ℝ, Mf p ω t₀ t d (b - a • c) = Mf p ω t₀ t d b - a * Mf p ω t₀ t d c :=
    fun d _ => by
      simp only [Mf, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
  rw [e, e2 b b, e2 c c, Mf_symm hω h0 ht c b]; ring

/-- Matrix of the integrated form, plus `ω ⊗ ω`. -/
noncomputable def Sm (p ω : Fin n → ℝ) (t₀ t : ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => (∫ s in t₀..t, gm p ω s i j) + ω i * ω j

omit h0 in
theorem gm_continuousOn (i j : Fin n) : ContinuousOn (fun s => gm p ω s i j) (Ioi 0) := by
  have h1 := (ksq_continuousOn p ω).sqrt
  have h2 : ∀ s ∈ Ioi (0 : ℝ), √(ksq p ω s) ≠ 0 := fun s hs => (Real.sqrt_pos.2 (ksq_pos hω hs)).ne'
  have h3 : ∀ i, ContinuousOn (fun s : ℝ => s ^ (-(2 * p i))) (Ioi 0) := fun i =>
    continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs)
  have h4 : ContinuousOn (fun s : ℝ => if i = j then s ^ (-(2 * p i)) / √(ksq p ω s) else 0) (Ioi 0) := by
    by_cases h : i = j
    · exact ((h3 i).div h1 h2).congr fun s _ => ite_eq_left h
    · exact continuousOn_const.congr fun s _ => ite_eq_right h
  exact h4.sub (((continuousOn_const.mul (h3 i)).mul (h3 j)).div (h1.pow 3)
    fun s hs => pow_ne_zero 3 (h2 s hs))

theorem Sm_mulVec {t : ℝ} (ht : t₀ ≤ t) (b : Fin n → ℝ) (i : Fin n) : (Sm p ω t₀ t).mulVec b i =
    (∫ s in t₀..t, trv p ω b i s) + ω i * ∑ j, ω j * b j := by
  simp only [Matrix.mulVec, dotProduct, Sm, add_mul, Finset.sum_add_distrib, trv_eq]
  rw [intervalIntegral.integral_finsetSum fun j _ => (intble (gm_continuousOn hω i j) h0 ht).mul_const _]
  simp only [intervalIntegral.integral_mul_const, Finset.mul_sum, mul_assoc]

omit h0 hω in
theorem trv_self {s : ℝ} (hs : 0 < s) (hω : ω ≠ 0) (i : Fin n) : trv p ω ω i s = 0 := by
  have hB := ksq_pos (p := p) hω hs
  have hβ := Real.sqrt_pos.2 hB
  have hB2 : √(ksq p ω s) ^ 2 = ksq p ω s := Real.sq_sqrt hB.le
  rw [trv, crs_self]
  generalize √(ksq p ω s) = β at hβ hB2 ⊢
  rw [← hB2]; field_simp; ring

/-- The integrated form does not see the direction `ω`. -/
theorem dot_int {t : ℝ} (ht : t₀ ≤ t) (b : Fin n → ℝ) : ∑ i, ω i * ∫ s in t₀..t, trv p ω b i s = 0 := by
  change Mf p ω t₀ t b ω = 0
  rw [Mf_symm hω h0 ht, Mf]
  refine Finset.sum_eq_zero fun i _ => ?_
  rw [intervalIntegral.integral_congr (g := fun _ => 0) fun s hs => by
    rw [uIcc_of_le ht] at hs; exact trv_self (h0.trans_le hs.1) hω i]
  simp

omit h0 in
theorem dot_self_pos : 0 < ∑ i, ω i * ω i := by
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hω
  exact Finset.sum_pos' (fun _ _ => mul_self_nonneg _) ⟨i, Finset.mem_univ i, mul_self_pos.2 hi⟩

theorem Sm_det {t : ℝ} (ht : t₀ < t) : (Sm p ω t₀ t).det ≠ 0 := by
  intro h
  obtain ⟨b, hb0, hb⟩ := Matrix.exists_mulVec_eq_zero_iff.2 h
  have h1 : ∀ i, (∫ s in t₀..t, trv p ω b i s) + ω i * ∑ j, ω j * b j = 0 := fun i => by
    rw [← Sm_mulVec hω h0 ht.le, hb]; rfl
  have h2 : ∑ j, ω j * b j = 0 := by
    have h3 : ∑ i, ω i * ((∫ s in t₀..t, trv p ω b i s) + ω i * ∑ j, ω j * b j) = 0 :=
      Finset.sum_eq_zero fun i _ => by rw [h1, mul_zero]
    simp only [mul_add, Finset.sum_add_distrib, dot_int hω h0 ht.le, zero_add, ← mul_assoc,
      ← Finset.sum_mul] at h3
    exact (mul_eq_zero.1 h3).resolve_left (dot_self_pos hω).ne'
  have h3 : Mf p ω t₀ t b b = 0 := Finset.sum_eq_zero fun i _ => by
    have := h1 i; rw [h2, mul_zero, add_zero] at this; rw [this, mul_zero]
  rw [Mf_self hω h0 ht.le] at h3
  exact (intervalIntegral.intervalIntegral_pos_of_pos_on (intble (qf_continuousOn hω b) h0 ht.le)
    (fun s hs => qf_pos hω h2 hb0 (h0.trans hs.1)) ht).ne' h3

/-- The momentum `b` with transverse displacement `y`. -/
noncomputable def bt (p ω : Fin n → ℝ) (t₀ : ℝ) (y : Fin n → ℝ) (t : ℝ) : Fin n → ℝ :=
  (Sm p ω t₀ t)⁻¹.mulVec y

omit hω h0 in
/-- `b·y`. -/
noncomputable def qt (p ω : Fin n → ℝ) (t₀ : ℝ) (y : Fin n → ℝ) (t : ℝ) : ℝ := ∑ i, bt p ω t₀ y t i * y i

variable {y : Fin n → ℝ} (hy : ∑ i, ω i * y i = 0)
include hy

theorem bt_spec {t : ℝ} (ht : t₀ < t) : (∑ i, ω i * bt p ω t₀ y t i = 0) ∧
    ∀ i, ∫ s in t₀..t, trv p ω (bt p ω t₀ y t) i s = y i := by
  have hu : IsUnit (Sm p ω t₀ t).det := isUnit_iff_ne_zero.2 (Sm_det hω h0 ht)
  have h1 : (Sm p ω t₀ t).mulVec (bt p ω t₀ y t) = y := by
    rw [bt, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu, Matrix.one_mulVec]
  have h2 : ∀ i, (∫ s in t₀..t, trv p ω (bt p ω t₀ y t) i s) + ω i * ∑ j, ω j * bt p ω t₀ y t j = y i :=
    fun i => by rw [← Sm_mulVec hω h0 ht.le, h1]
  have h3 : ∑ j, ω j * bt p ω t₀ y t j = 0 := by
    have h4 : ∑ i, ω i * ((∫ s in t₀..t, trv p ω (bt p ω t₀ y t) i s) +
        ω i * ∑ j, ω j * bt p ω t₀ y t j) = 0 := by simp only [h2]; exact hy
    simp only [mul_add, Finset.sum_add_distrib, dot_int hω h0 ht.le, zero_add, ← mul_assoc,
      ← Finset.sum_mul] at h4
    exact (mul_eq_zero.1 h4).resolve_left (dot_self_pos hω).ne'
  exact ⟨h3, fun i => by have := h2 i; rwa [h3, mul_zero, add_zero] at this⟩

theorem Mf_bt {t : ℝ} (ht : t₀ < t) (c : Fin n → ℝ) :
    Mf p ω t₀ t (bt p ω t₀ y t) c = ∑ i, c i * y i := by
  simp only [Mf, (bt_spec hω h0 hy ht).2]

theorem qt_nonneg {t : ℝ} (ht : t₀ < t) : 0 ≤ qt p ω t₀ y t := by
  have := Mf_nonneg (p := p) hω h0 ht.le (bt p ω t₀ y t)
  rwa [Mf_bt hω h0 hy ht] at this

/-- `b·y` decreases, with a lower bound for the decrease. -/
theorem qt_sub {t t' : ℝ} (ht : t₀ < t) (htt : t ≤ t') :
    ∫ s in t..t', qf p ω (bt p ω t₀ y t') s ≤ qt p ω t₀ y t - qt p ω t₀ y t' := by
  have ht' := ht.trans_le htt
  set b' := bt p ω t₀ y t'
  have h1 := Mf_nonneg (p := p) hω h0 ht.le (bt p ω t₀ y t - (1 : ℝ) • b')
  rw [Mf_sub hω h0 ht.le, Mf_bt hω h0 hy ht, Mf_bt hω h0 hy ht] at h1
  have h2 : Mf p ω t₀ t' b' b' = qt p ω t₀ y t' := Mf_bt hω h0 hy ht' b'
  rw [Mf_self hω h0 ht'.le, ← intervalIntegral.integral_add_adjacent_intervals
    (intble (qf_continuousOn hω b') h0 ht.le) (intble (qf_continuousOn hω b') (h0.trans ht) htt),
    ← Mf_self hω h0 ht.le] at h2
  change 0 ≤ qt p ω t₀ y t - 2 * 1 * qt p ω t₀ y t' + 1 ^ 2 * _ at h1
  linarith

theorem qt_anti {t t' : ℝ} (ht : t₀ < t) (htt : t ≤ t') : qt p ω t₀ y t' ≤ qt p ω t₀ y t := by
  have h1 := qt_sub (p := p) hω h0 hy ht htt
  have h2 : 0 ≤ ∫ s in t..t', qf p ω (bt p ω t₀ y t') s :=
    intervalIntegral.integral_nonneg htt fun s hs => qf_nonneg hω _ ((h0.trans ht).trans_le hs.1)
  linarith

/-- Cauchy–Schwarz inequality for the form and its dual. -/
theorem qt_lower {t : ℝ} (ht : t₀ < t) :
    (∑ i, y i * y i) ^ 2 ≤ qt p ω t₀ y t * Mf p ω t₀ t y y := by
  have h1 := fun a : ℝ => Mf_nonneg (p := p) hω h0 ht.le (bt p ω t₀ y t - a • y)
  simp only [Mf_sub hω h0 ht.le, Mf_bt hω h0 hy ht] at h1
  have hM := Mf_nonneg (p := p) hω h0 ht.le y
  have hq := qt_nonneg (p := p) hω h0 hy ht
  change ∀ a : ℝ, 0 ≤ qt p ω t₀ y t - 2 * a * _ + a ^ 2 * _ at h1
  set N := ∑ i, y i * y i
  rcases hM.eq_or_lt with h | h
  · rw [← h] at h1 ⊢
    by_contra h2
    have hN : N ≠ 0 := by rintro h3; rw [h3] at h2; simp at h2
    have := h1 ((qt p ω t₀ y t + 1) / (2 * N))
    have e : 2 * ((qt p ω t₀ y t + 1) / (2 * N)) * N = qt p ω t₀ y t + 1 := by field_simp
    rw [e] at this; linarith
  · have := h1 (N / Mf p ω t₀ t y y)
    have e : qt p ω t₀ y t - 2 * (N / Mf p ω t₀ t y y) * N + (N / Mf p ω t₀ t y y) ^ 2 * Mf p ω t₀ t y y =
        (qt p ω t₀ y t * Mf p ω t₀ t y y - N ^ 2) / Mf p ω t₀ t y y := by field_simp; ring
    rw [e] at this
    by_contra h2
    exact absurd (div_neg_of_neg_of_pos (sub_neg.2 (not_le.1 h2)) h) (not_lt.2 this)

omit hy hω h0 in
theorem det_analytic {A : ℝ → Matrix (Fin n) (Fin n) ℝ} {t : ℝ}
    (hA : ∀ i j, AnalyticAt ℝ (fun t => A t i j) t) : AnalyticAt ℝ (fun t => (A t).det) t := by
  simp only [Matrix.det_apply']
  refine Finset.analyticAt_fun_sum _ fun σ _ => ?_
  have h := Finset.analyticAt_fun_prod (𝕜 := ℝ) (f := fun i t => A t (σ i) i) (c := t) Finset.univ
    fun i _ => hA _ _
  exact analyticAt_const.mul h

omit hy in
theorem aff_analytic : AnalyticOnNhd ℝ (fun t => aff p ω t₀ t) (Ioi 0) ∧
    ∀ i j, AnalyticOnNhd ℝ (fun t => Sm p ω t₀ t i j) (Ioi 0) := by
  have hw : ∀ i, AnalyticOnNhd ℝ (fun s : ℝ => s ^ (-(2 * p i))) (Ioi 0) := fun i s hs => by
    simpa only [add_zero] using analyticAt_pow (-(2 * p i)) 0 (w := s) (by simpa using hs)
  have hk : AnalyticOnNhd ℝ (ksq p ω) (Ioi 0) := fun _ hs =>
    Finset.analyticAt_fun_sum _ fun i _ => analyticAt_const.mul (hw i _ hs)
  have hβ : AnalyticOnNhd ℝ (fun s => √(ksq p ω s)) (Ioi 0) := fun s hs => by
    have h1 := ksq_pos (p := p) hω hs
    refine (((hk s hs).log h1).mul (analyticAt_const (v := 1 / 2))).rexp'.congr ?_
    filter_upwards [(hk s hs).continuousAt.eventually (lt_mem_nhds h1)] with x hx
    rw [Real.sqrt_eq_rpow]; exact (Real.rpow_def_of_pos hx _).symm
  have h2 : ∀ s ∈ Ioi (0 : ℝ), √(ksq p ω s) ≠ 0 := fun s hs => (Real.sqrt_pos.2 (ksq_pos hω hs)).ne'
  constructor
  · exact analytic_prim (fun s hs => analyticAt_const.div (hβ s hs) (h2 s hs))
      (prim_hasDerivAt' (aff_continuousOn hω) h0)
  · intro i j t ht
    refine (analytic_prim (f := fun s => gm p ω s i j) (fun s hs => ?_)
      (prim_hasDerivAt' (gm_continuousOn hω i j) h0) t ht).add analyticAt_const
    have h4 : AnalyticAt ℝ (fun s : ℝ => if i = j then s ^ (-(2 * p i)) / √(ksq p ω s) else 0) s := by
      by_cases h : i = j
      · exact ((hw i s hs).div (hβ s hs) (h2 s hs)).congr (.of_forall fun s => (ite_eq_left h).symm)
      · exact analyticAt_const.congr (.of_forall fun s => (ite_eq_right h).symm)
    exact h4.sub (((analyticAt_const.mul (hw i s hs)).mul (hw j s hs)).div ((hβ s hs).pow 3)
      (pow_ne_zero 3 (h2 s hs)))

omit hy in
theorem aff_sub {t t' : ℝ} (ht : t₀ ≤ t) (htt : t ≤ t') :
    aff p ω t₀ t' = aff p ω t₀ t + aff p ω t t' :=
  (intervalIntegral.integral_add_adjacent_intervals (intble (aff_continuousOn hω) h0 ht)
    (intble (aff_continuousOn hω) (h0.trans_le ht) htt)).symm

omit hy in
theorem aff_pos {t : ℝ} (ht : t₀ < t) : 0 < aff p ω t₀ t :=
  intervalIntegral.intervalIntegral_pos_of_pos_on (intble (aff_continuousOn hω) h0 ht.le)
    (fun _ hs => one_div_pos.2 (Real.sqrt_pos.2 (ksq_pos hω (h0.trans hs.1)))) ht

/-- **The null limits are not flat.** The identity `flat_identity` for the separations
`D² = A (A - b·y)` and the arc length `A` fails for some points in each time interval. -/
theorem plane_wave_not_flat (hp0 : ∀ i, 0 < p i) (hp1 : ∀ i, p i < 1) (hy0 : y ≠ 0) {a c : ℝ}
    (ha : t₀ < a) (hac : a < c) : ∃ t₁ t₂ t₃ : ℝ, a < t₁ ∧ t₁ < t₂ ∧ t₂ < t₃ ∧ t₃ < c ∧
      (aff p ω t₀ t₃ * qt p ω t₀ y t₃ - aff p ω t₀ t₁ * qt p ω t₀ y t₁) * (aff p ω t₀ t₂ - aff p ω t₀ t₁) ≠
      (aff p ω t₀ t₂ * qt p ω t₀ y t₂ - aff p ω t₀ t₁ * qt p ω t₀ y t₁) * (aff p ω t₀ t₃ - aff p ω t₀ t₁) := by
  by_contra hcon
  push Not at hcon
  set I : ℝ → ℝ := aff p ω t₀ with hI
  set q : ℝ → ℝ := qt p ω t₀ y with hq
  obtain ⟨t₁, h1, h1c⟩ := exists_between hac
  obtain ⟨t₃, h3, h3c⟩ := exists_between h1c
  have ht₁ : t₀ < t₁ := ha.trans h1
  have hI13 : 0 < I t₃ - I t₁ := by
    rw [hI, aff_sub hω h0 ht₁.le h3.le]; linarith [aff_pos (p := p) hω (h0.trans ht₁) h3]
  let m := (I t₃ * q t₃ - I t₁ * q t₁) / (I t₃ - I t₁)
  let k := I t₁ * q t₁ - m * I t₁
  -- the identity on an interval
  have hint : ∀ t ∈ Ioo t₁ t₃, I t * q t = m * I t + k := fun t ht => by
    have h := hcon t₁ t t₃ h1 ht.1 ht.2 h3c
    have hm : m * (I t₃ - I t₁) = I t₃ * q t₃ - I t₁ * q t₁ := div_mul_cancel₀ _ hI13.ne'
    have h4 : (I t * q t - (m * I t + k)) * (I t₃ - I t₁) = 0 := by
      simp only [k]; rw [← hm] at h; linear_combination -h
    linarith [(mul_eq_zero.1 h4).resolve_right hI13.ne']
  -- analytic continuation
  let N : ℝ → ℝ := fun t => ∑ i, (∑ j, (Sm p ω t₀ t).adjugate i j * y j) * y i
  let D : ℝ → ℝ := fun t => (Sm p ω t₀ t).det
  have hqN : ∀ t, t₀ < t → q t * D t = N t := fun t ht => by
    have hD : D t ≠ 0 := Sm_det hω h0 ht
    simp only [hq, qt, bt, N]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Matrix.inv_def, Matrix.smul_mulVec, Pi.smul_apply, smul_eq_mul, Ring.inverse_eq_inv']
    simp only [Matrix.mulVec, dotProduct]
    change (D t)⁻¹ * _ * y i * D t = _
    field_simp
  obtain ⟨aI, aS⟩ := aff_analytic (p := p) hω h0
  have aD : AnalyticOnNhd ℝ D (Ioi 0) := fun t ht => det_analytic fun i j => aS i j t ht
  have aN : AnalyticOnNhd ℝ N (Ioi 0) := fun t ht => by
    have hadj : ∀ i j, AnalyticAt ℝ (fun t => (Sm p ω t₀ t).adjugate i j) t := fun i j => by
      have h := det_analytic (A := fun t => (Sm p ω t₀ t).updateRow j (Pi.single i 1)) (t := t) fun i' j' => by
        simp only [Matrix.updateRow_apply]
        by_cases h : i' = j
        · exact analyticAt_const.congr (.of_forall fun s => (ite_eq_left h).symm)
        · exact (aS i' j' t ht).congr (.of_forall fun s => (ite_eq_right h).symm)
      exact h.congr (.of_forall fun s => (Matrix.adjugate_apply _ _ _).symm)
    exact Finset.analyticAt_fun_sum _ fun i _ =>
      (Finset.analyticAt_fun_sum _ fun j _ => (hadj i j).mul analyticAt_const).mul analyticAt_const
  have hall : ∀ t, t₀ < t → I t * q t = m * I t + k := by
    have hz := zero_of_interval (f := fun t => I t * N t - (m * I t + k) * D t) (fun t ht =>
      ((aI t ht).mul (aN t ht)).sub (((analyticAt_const.mul (aI t ht)).add analyticAt_const).mul (aD t ht)))
      (h0.trans ht₁) h3 fun t ht => by
        rw [← hqN t (ht₁.trans ht.1), ← mul_assoc, hint t ht, sub_self]
    intro t ht
    have h4 := hz t (h0.trans ht)
    rw [← hqN t ht, ← mul_assoc, ← sub_mul] at h4
    linarith [(mul_eq_zero.1 h4).resolve_right (Sm_det hω h0 ht)]
  -- growth of `A`
  obtain ⟨e, he0, he1, hep⟩ := exists_exponent (p := fun i => 1 - p i) fun i => by linarith [hp1 i]
  let R := √(∑ i, ω i ^ 2)
  have hR2 : 0 < ∑ i, ω i ^ 2 := by simpa only [sq] using dot_self_pos hω
  have hR : 0 < R := Real.sqrt_pos.2 hR2
  have hβ : ∀ s : ℝ, 1 ≤ s → 0 < √(ksq p ω s) ∧ √(ksq p ω s) ≤ R := fun s hs => by
    refine ⟨Real.sqrt_pos.2 (ksq_pos hω (by linarith)), Real.sqrt_le_sqrt (Finset.sum_le_sum fun i _ => ?_)⟩
    exact mul_le_of_le_one_right (sq_nonneg _) (Real.rpow_le_one_of_one_le_of_nonpos hs (by linarith [hp0 i]))
  let T := max 1 t₀
  have hT1 : 1 ≤ T := le_max_left _ _
  have hT0 : t₀ ≤ T := le_max_right _ _
  have hIT : 0 ≤ I T := intervalIntegral.integral_nonneg hT0 fun s _ => one_div_nonneg.2 (Real.sqrt_nonneg _)
  have hIg : ∀ t, 2 * T ≤ t → t / (2 * R) ≤ I t := fun t ht => by
    have hTt : T ≤ t := by linarith
    have h4 : (t - T) / R ≤ aff p ω T t := by
      have : (t - T) / R = ∫ _ in T..t, 1 / R := by simp; ring
      rw [this]
      exact intervalIntegral.integral_mono_on hTt intervalIntegrable_const
        (intble (aff_continuousOn hω) (by linarith) hTt) fun s hs =>
          one_div_le_one_div_of_le (hβ s (hT1.trans hs.1)).1 (hβ s (hT1.trans hs.1)).2
    rw [hI, aff_sub hω h0 hT0 hTt]
    have h5 : t / (2 * R) ≤ (t - T) / R := by
      rw [div_le_div_iff₀ (by positivity) hR]; nlinarith
    change _ ≤ I T + _
    linarith
  -- the momentum tends to `0`
  have hbt : ∀ t, 2 * T ≤ t → ∑ i, bt p ω t₀ y (2 * t) i ^ 2 ≤ 16 * |k| * R ^ 2 * t ^ (-e) := by
    intro t ht
    have t0 : 0 < t := by linarith
    have ht0 : t₀ < t := by linarith
    have a1 := qt_sub (p := p) hω h0 hy ht0 (show t ≤ 2 * t by linarith)
    set b := bt p ω t₀ y (2 * t)
    have hb : ∑ i, ω i * b i = 0 := (bt_spec hω h0 hy (by linarith)).1
    have a2 : ∀ s ∈ Icc t (2 * t), (2 * t) ^ (e - 2) * (∑ i, b i ^ 2) / R ≤ qf p ω b s := fun s hs => by
      have s1 : 1 ≤ s := by linarith [hs.1]
      have s0 : 0 < s := by linarith
      rw [qf_eq hω b s0, div_eq_mul_one_div, mul_comm]
      refine mul_le_mul (one_div_le_one_div_of_le (hβ s s1).1 (hβ s s1).2) ?_ (by positivity)
        (one_div_nonneg.2 (Real.sqrt_nonneg _))
      calc (2 * t) ^ (e - 2) * ∑ i, b i ^ 2 ≤ (2 * t) ^ (e - 2) *
          ∑ i, (b i - crs p ω b s / ksq p ω s * ω i) ^ 2 := by
            exact mul_le_mul_of_nonneg_left (sq_le_sum_sub hb _) (Real.rpow_nonneg (by linarith) _)
        _ ≤ _ := by
            rw [Finset.mul_sum]
            refine Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
            calc (2 * t) ^ (e - 2) ≤ s ^ (e - 2) := Real.rpow_le_rpow_of_nonpos s0 hs.2 (by linarith)
              _ ≤ _ := Real.rpow_le_rpow_of_exponent_le s1 (by linarith [hep i])
    have a3 : t * ((2 * t) ^ (e - 2) * (∑ i, b i ^ 2) / R) ≤ ∫ s in t..2 * t, qf p ω b s := by
      have : t * ((2 * t) ^ (e - 2) * (∑ i, b i ^ 2) / R) =
          ∫ _ in t..2 * t, (2 * t) ^ (e - 2) * (∑ i, b i ^ 2) / R := by
        rw [intervalIntegral.integral_const, smul_eq_mul]; ring
      rw [this]
      exact intervalIntegral.integral_mono_on (by linarith) intervalIntegrable_const
        (intble (qf_continuousOn hω b) t0 (by linarith)) a2
    have i1 : 0 < I t := aff_pos hω h0 ht0
    have i2 : 0 < I (2 * t) := aff_pos hω h0 (by linarith)
    have q1 : q t = m + k / I t := by have := hall t ht0; field_simp; linarith
    have q2 : q (2 * t) = m + k / I (2 * t) := by have := hall (2 * t) (by linarith); field_simp; linarith
    have a4 : q t - q (2 * t) ≤ 4 * |k| * R / t := by
      have g1 := hIg t ht
      have g2 := hIg (2 * t) (by linarith)
      have b1 : k / I t ≤ |k| * (2 * R / t) := by
        rw [div_eq_mul_inv]
        refine mul_le_mul (le_abs_self k) ?_ (inv_pos.2 i1).le (abs_nonneg _)
        rw [← inv_div]; exact inv_anti₀ (by positivity) g1
      have b2 : -(k / I (2 * t)) ≤ |k| * (2 * R / t) := by
        rw [← neg_div, div_eq_mul_inv]
        refine mul_le_mul (neg_le_abs k) ?_ (inv_pos.2 i2).le (abs_nonneg _)
        rw [← inv_div]
        exact inv_anti₀ (by positivity) (le_trans (by gcongr; linarith) g2)
      rw [q1, q2]
      calc m + k / I t - (m + k / I (2 * t)) ≤ |k| * (2 * R / t) + |k| * (2 * R / t) := by linarith
        _ = _ := by ring
    have a5 := a3.trans (a1.trans a4)
    have e1 : (2 * t) ^ (e - 2) = (2 * t) ^ e / (2 * t) ^ 2 := by
      rw [Real.rpow_sub (by positivity), Real.rpow_ofNat]
    have e2 : t ^ e ≤ (2 * t) ^ e := Real.rpow_le_rpow t0.le (by linarith) he0.le
    have te := Real.rpow_pos_of_pos t0 e
    have hb2 : 0 ≤ ∑ i, b i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
    rw [e1] at a5
    have a6 : (2 * t) ^ e * ∑ i, b i ^ 2 ≤ 16 * |k| * R ^ 2 := by
      have : t * ((2 * t) ^ e / (2 * t) ^ 2 * (∑ i, b i ^ 2) / R) = ((2 * t) ^ e * ∑ i, b i ^ 2) / (4 * t * R) := by
        field_simp; ring
      rw [this, div_le_div_iff₀ (by positivity) t0] at a5
      have : (2 * t) ^ e * (∑ i, b i ^ 2) * t ≤ 16 * |k| * R ^ 2 * t := by nlinarith
      exact le_of_mul_le_mul_right this t0
    rw [Real.rpow_neg t0.le, ← div_eq_mul_inv, le_div_iff₀ te]
    have := mul_le_mul_of_nonneg_right e2 hb2
    linarith
  -- so `q → 0`, hence `m = 0`
  have hbl : Tendsto (fun t : ℝ => ∑ i, bt p ω t₀ y (2 * t) i ^ 2) atTop (𝓝 0) := by
    refine squeeze_zero' (.of_forall fun _ => Finset.sum_nonneg fun _ _ => sq_nonneg _)
      ((eventually_ge_atTop (2 * T)).mono hbt) ?_
    simpa using (tendsto_rpow_neg_atTop he0).const_mul (16 * |k| * R ^ 2)
  have hql : Tendsto (fun t : ℝ => q (2 * t)) atTop (𝓝 0) := by
    have h4 : Tendsto (fun t : ℝ => (∑ i, bt p ω t₀ y (2 * t) i ^ 2) * ∑ i, y i ^ 2) atTop (𝓝 0) := by
      simpa using hbl.mul_const (∑ i, y i ^ 2)
    have h5 : Tendsto (fun t : ℝ => q (2 * t) ^ 2) atTop (𝓝 0) :=
      squeeze_zero (fun _ => sq_nonneg _) (fun t => Finset.sum_mul_sq_le_sq_mul_sq _ _ _) h4
    have h6 := h5.sqrt
    simp only [Real.sqrt_sq_eq_abs, Real.sqrt_zero] at h6
    exact (tendsto_zero_iff_abs_tendsto_zero _).2 h6
  have hIl : Tendsto I atTop atTop := by
    refine tendsto_atTop_mono' _ ((eventually_ge_atTop (2 * T)).mono hIg) ?_
    exact tendsto_id.atTop_div_const (by positivity)
  have h2t : Tendsto (fun t : ℝ => 2 * t) atTop atTop := tendsto_id.const_mul_atTop two_pos
  have hm0 : m = 0 := by
    have h4 : Tendsto (fun t : ℝ => m + k / I (2 * t)) atTop (𝓝 (m + 0)) :=
      ((hIl.comp h2t).const_div_atTop k).const_add m
    rw [add_zero] at h4
    refine tendsto_nhds_unique (h4.congr' ?_) hql
    filter_upwards [eventually_gt_atTop t₀, eventually_gt_atTop 0] with t h5 h6
    have h7 : t₀ < 2 * t := by linarith
    have i2 : 0 < I (2 * t) := aff_pos hω h0 h7
    have := hall _ h7; field_simp; linarith
  -- the averaged transverse form of `y` tends to `0`
  set Y := ∑ i, y i * y i with hY
  have hYp : 0 < Y := dot_self_pos hy0
  have hk : ∀ t, t₀ < t → Y ^ 2 * I t ≤ k * Mf p ω t₀ t y y := fun t ht => by
    have h4 := qt_lower (p := p) hω h0 hy ht
    have h5 := hall t ht
    rw [hm0, zero_mul, zero_add] at h5
    have i1 : 0 < I t := aff_pos hω h0 ht
    calc Y ^ 2 * I t ≤ (q t * Mf p ω t₀ t y y) * I t := by gcongr
      _ = k * Mf p ω t₀ t y y := by rw [← h5]; ring
  have hk0 : 0 < k := by
    have ht : t₀ < t₀ + 1 := by linarith
    have h4 := hk _ ht
    have h5 := Mf_nonneg (p := p) hω h0 ht.le y
    have i1 : 0 < I (t₀ + 1) := aff_pos hω h0 ht
    have h6 : 0 < k * Mf p ω t₀ (t₀ + 1) y y := (by positivity : 0 < Y ^ 2 * I (t₀ + 1)).trans_le h4
    exact pos_of_mul_pos_left h6 h5
  have hs : Tendsto (ksq p y) atTop (𝓝 0) := by
    have : Tendsto (ksq p y) atTop (𝓝 (∑ i : Fin n, y i ^ 2 * 0)) := tendsto_finsetSum _ fun i _ =>
      (tendsto_rpow_neg_atTop (show 0 < 2 * p i by linarith [hp0 i])).const_mul _
    simpa using this
  let δ := Y ^ 2 / (2 * k)
  have hδ : 0 < δ := by positivity
  obtain ⟨t₂, h2⟩ := eventually_atTop.1 (hs.eventually (gt_mem_nhds hδ))
  let T' := max t₂ (t₀ + 1)
  have hT' : t₀ < T' := by have := le_max_right t₂ (t₀ + 1); linarith
  have hqy : ∀ s, 0 < s → qf p ω y s ≤ ksq p y s * (1 / √(ksq p ω s)) := fun s hs => by
    have hB := ksq_pos (p := p) hω hs
    have hβ' := Real.sqrt_pos.2 hB
    have e1 : qf p ω y s = ksq p y s * (1 / √(ksq p ω s)) - crs p ω y s ^ 2 / √(ksq p ω s) ^ 3 := by
      have a1 : ksq p y s * (1 / √(ksq p ω s)) = ∑ i, y i ^ 2 * s ^ (-(2 * p i)) * (1 / √(ksq p ω s)) := by
        rw [ksq, Finset.sum_mul]
      have a2 : crs p ω y s ^ 2 / √(ksq p ω s) ^ 3 = ∑ i, ω i * y i * s ^ (-(2 * p i)) *
          (crs p ω y s / √(ksq p ω s) ^ 3) := by
        rw [← Finset.sum_mul, ← crs]; ring
      rw [a1, a2, qf, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [trv]; ring
    rw [e1]; have : 0 ≤ crs p ω y s ^ 2 / √(ksq p ω s) ^ 3 := by positivity
    linarith
  have hM : ∀ t, T' ≤ t → Mf p ω t₀ t y y ≤ Mf p ω t₀ T' y y + δ * I t := fun t ht => by
    have hT0' : 0 < T' := h0.trans hT'
    rw [Mf_self hω h0 (hT'.le.trans ht), Mf_self hω h0 hT'.le,
      ← intervalIntegral.integral_add_adjacent_intervals (intble (qf_continuousOn hω y) h0 hT'.le)
        (intble (qf_continuousOn hω y) hT0' ht)]
    have h4 : ∫ s in T'..t, qf p ω y s ≤ δ * aff p ω T' t := by
      rw [aff, ← intervalIntegral.integral_const_mul]
      refine intervalIntegral.integral_mono_on ht (intble (qf_continuousOn hω y) hT0' ht)
        ((intble (aff_continuousOn hω) hT0' ht).const_mul δ) fun s hs => ?_
      refine (hqy s (hT0'.trans_le hs.1)).trans (mul_le_mul_of_nonneg_right
        (h2 s ((le_max_left _ _).trans hs.1)).le (one_div_nonneg.2 (Real.sqrt_nonneg _)))
    have h5 : I t = I T' + aff p ω T' t := aff_sub hω h0 hT'.le ht
    have h6 : 0 < I T' := aff_pos hω h0 hT'
    rw [h5, mul_add]
    have := mul_pos hδ h6
    linarith
  obtain ⟨t, h4, h5⟩ := ((hIl.eventually_gt_atTop (2 * k * Mf p ω t₀ T' y y / Y ^ 2)).and
    (eventually_ge_atTop T')).exists
  have h6 := (hk t (hT'.trans_le h5)).trans (mul_le_mul_of_nonneg_left (hM t h5) hk0.le)
  rw [div_lt_iff₀ (by positivity)] at h4
  have h7 : k * (Mf p ω t₀ T' y y + δ * I t) = k * Mf p ω t₀ T' y y + Y ^ 2 / 2 * I t := by
    simp only [δ]; field_simp
  rw [h7] at h6
  nlinarith

end form

end Flrw.Gen
