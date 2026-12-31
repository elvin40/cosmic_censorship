import Mathlib

/-! # Spectral splitting from resolvent bounds, without the holomorphic functional calculus

`Split T ρ P` is the dynamical content of "P is the spectral projection of T for |z| > ρ".
It is proved for operators on a complex Banach space whose resolvent set contains the circle
|z| = ρ. `P² = P`, uniqueness, and compatibility between spaces follow from growth rates. -/

namespace Interior
open Metric Set Complex Filter Topology Module
open scoped Real

/-- `P` splits `T` at radius `ρ`: `T` contracts faster than `ρ` on `ker P`, and is invertible with
growth faster than `ρ` on `ran P`. -/
structure Split {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X] (T : X →L[ℝ] X) (ρ : ℝ)
    (P : X →L[ℝ] X) : Prop where
  idem : ∀ x, P (P x) = P x
  comm : ∀ x, P (T x) = T (P x)
  rates : ∃ ρ₁ ρ₂ C : ℝ, 0 < ρ₁ ∧ ρ₁ < ρ ∧ ρ < ρ₂ ∧ 0 ≤ C ∧
    (∀ (m : ℕ) x, ‖(T ^ m) (x - P x)‖ ≤ C * ρ₁ ^ m * ‖x‖) ∧
    ∀ m : ℕ, ∃ V : X →L[ℝ] X, (∀ x, V ((T ^ m) x) = P x) ∧ (∀ x, (T ^ m) (V x) = P x) ∧
      ∀ x, ‖V x‖ ≤ C * (ρ₂ ^ m)⁻¹ * ‖x‖

section complex
variable {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A]

lemma circle_clm {A' : Type*} [NormedAddCommGroup A'] [NormedSpace ℂ A'] [CompleteSpace A']
    (Λ : A →L[ℂ] A') {f : ℂ → A} {s : ℝ} (hs : 0 ≤ s) (hf : ContinuousOn f (sphere 0 s)) :
    (∮ z in C(0, s), Λ (f z)) = Λ (∮ z in C(0, s), f z) := by
  simp only [circleIntegral, ← map_smul]
  exact Λ.intervalIntegral_comp_comm (hf.circleIntegrable hs).out

/-- `I s m = (2πi)⁻¹ ∮_{|z|=s} z^m (z-T)⁻¹ dz`. -/
noncomputable def cI (T : A) (s : ℝ) (m : ℤ) : A :=
  (2 * π * I : ℂ)⁻¹ • ∮ z in C(0, s), z ^ m • resolvent T z

variable {T : A} {ρ₁ ρ₂ : ℝ}

lemma cont_integrand (h1 : 0 < ρ₁) (h : ∀ z : ℂ, ρ₁ ≤ ‖z‖ → ‖z‖ ≤ ρ₂ → z ∈ resolventSet ℂ T) (m : ℤ) :
    ContinuousOn (fun z : ℂ => z ^ m • resolvent T z) {z | ρ₁ ≤ ‖z‖ ∧ ‖z‖ ≤ ρ₂} := fun z hz =>
  ((continuousAt_zpow₀ z m (Or.inl (norm_pos_iff.1 (h1.trans_le hz.1)))).smul
    (hasDerivAt_resolvent_const_left (h z hz.1 hz.2)).continuousAt).continuousWithinAt

lemma cI_radius (h1 : 0 < ρ₁) (h12 : ρ₁ ≤ ρ₂)
    (h : ∀ z : ℂ, ρ₁ ≤ ‖z‖ → ‖z‖ ≤ ρ₂ → z ∈ resolventSet ℂ T) (m : ℤ) : cI T ρ₂ m = cI T ρ₁ m := by
  unfold cI
  congr 1
  refine circleIntegral_eq_of_differentiable_on_annulus_off_countable h1 h12 countable_empty
    ((cont_integrand h1 h m).mono fun z hz => ?_) fun z hz => ?_
  · simp only [Set.mem_sdiff, mem_closedBall, mem_ball, dist_zero_right, not_lt] at hz
    exact ⟨hz.2, hz.1⟩
  · simp only [Set.mem_sdiff, mem_closedBall, mem_ball, dist_zero_right, not_le, mem_empty_iff_false,
      not_false_eq_true, and_true] at hz
    exact (differentiableAt_zpow.2 (Or.inl (norm_pos_iff.1 (h1.trans hz.2)))).smul
      (hasDerivAt_resolvent_const_left (h z hz.2.le hz.1.le)).differentiableAt

omit [CompleteSpace A] in
lemma resolvent_mul {z : ℂ} (hz : z ∈ resolventSet ℂ T) :
    T * resolvent T z = z • resolvent T z - 1 ∧ resolvent T z * T = z • resolvent T z - 1 := by
  have h1 : (algebraMap ℂ A z - T) * resolvent T z = 1 := Ring.mul_inverse_cancel _ hz
  have h2 : resolvent T z * (algebraMap ℂ A z - T) = 1 := Ring.inverse_mul_cancel _ hz
  rw [sub_mul, Algebra.algebraMap_eq_smul_one, smul_mul_assoc, one_mul] at h1
  rw [mul_sub, Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one] at h2
  exact ⟨by rw [← h1]; abel, by rw [← h2]; abel⟩

lemma cI_step {s : ℝ} (hs : 0 < s) (h : ∀ z : ℂ, ‖z‖ = s → z ∈ resolventSet ℂ T) (m : ℤ) :
    T * cI T s m = cI T s (m + 1) - (if m = -1 then 1 else 0) ∧ cI T s m * T = T * cI T s m := by
  have hsph : ∀ z ∈ sphere (0 : ℂ) s, ‖z‖ = s := fun z hz => by simpa using hz
  have hc : ∀ j : ℤ, ContinuousOn (fun z : ℂ => z ^ j • resolvent T z) (sphere 0 s) := fun j =>
    (cont_integrand (ρ₂ := s) hs (fun z h1 h2 => h z (le_antisymm h2 h1)) j).mono fun z hz =>
      ⟨(hsph z hz).ge, (hsph z hz).le⟩
  have hc1 : ContinuousOn (fun z : ℂ => z ^ m • (1 : A)) (sphere 0 s) := fun z hz =>
    ((continuousAt_zpow₀ z m (Or.inl (norm_pos_iff.1 (by rw [hsph z hz]; exact hs)))).smul
      continuousAt_const).continuousWithinAt
  have hone : (2 * π * I : ℂ)⁻¹ • (∮ z in C(0, s), z ^ m • (1 : A)) = if m = -1 then 1 else 0 := by
    rw [circleIntegral.integral_smul_const]
    split_ifs with hm
    · have := circleIntegral.integral_sub_center_inv (0 : ℂ) hs.ne'
      simp only [sub_zero] at this
      subst hm
      simp only [zpow_neg_one]
      rw [this, smul_smul, inv_mul_cancel₀ (by simp [Real.pi_ne_zero]), one_smul]
    · have := circleIntegral.integral_sub_zpow_of_ne hm 0 0 s
      simp only [sub_zero] at this
      rw [this, zero_smul, smul_zero]
  have hsplit : ∀ (Λ : A →L[ℂ] A), (∀ z : ℂ, ‖z‖ = s → Λ (resolvent T z) = z • resolvent T z - 1) →
      Λ (cI T s m) = cI T s (m + 1) - (if m = -1 then 1 else 0) := fun Λ hΛ => by
    rw [cI, map_smul, ← circle_clm Λ hs.le (hc m), ← hone, cI, ← smul_sub,
      ← circleIntegral.integral_sub ((hc (m + 1)).circleIntegrable hs.le) (hc1.circleIntegrable hs.le)]
    congr 1
    refine circleIntegral.integral_congr hs.le fun z hz => ?_
    have hz0 : z ≠ 0 := norm_pos_iff.1 (by rw [hsph z hz]; exact hs)
    rw [map_smul, hΛ z (hsph z hz), smul_sub, smul_smul, zpow_add_one₀ hz0]
  have e1 := hsplit (ContinuousLinearMap.mul ℂ A T) fun z hz => (resolvent_mul (h z hz)).1
  have e2 := hsplit ((ContinuousLinearMap.mul ℂ A).flip T) fun z hz => (resolvent_mul (h z hz)).2
  exact ⟨e1, e2.trans e1.symm⟩

lemma cI_bound {s : ℝ} (hs : 0 < s) (h : ∀ z : ℂ, ‖z‖ = s → z ∈ resolventSet ℂ T) :
    ∃ C ≥ 0, ∀ m : ℤ, ‖cI T s m‖ ≤ C * s ^ m := by
  have hc : ContinuousOn (fun z : ℂ => resolvent T z) (sphere 0 s) := fun z hz =>
    (hasDerivAt_resolvent_const_left (h z (by simpa using hz))).continuousAt.continuousWithinAt
  obtain ⟨C, hC⟩ := (isCompact_sphere (0 : ℂ) s).exists_bound_of_continuousOn hc
  refine ⟨s * |C|, by positivity, fun m => ?_⟩
  refine (circleIntegral.norm_two_pi_i_inv_smul_integral_le_of_norm_le_const (C := s ^ m * |C|) hs.le
    fun z hz => ?_).trans (by rw [← mul_assoc]; exact le_of_eq (by ring))
  rw [norm_smul, norm_zpow, show ‖z‖ = s by simpa using hz]
  gcongr
  exact (hC z hz).trans (le_abs_self C)

end complex

/-- Splitting on a complex Banach space from a resolvent annulus. -/
theorem split_of_annulus {X : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X]
    (T : X →L[ℂ] X) {ρ₁ ρ ρ₂ : ℝ} (h1 : 0 < ρ₁) (h1ρ : ρ₁ < ρ) (hρ2 : ρ < ρ₂)
    (h : ∀ z : ℂ, ρ₁ ≤ ‖z‖ → ‖z‖ ≤ ρ₂ → z ∈ resolventSet ℂ T) :
    ∃ P : X →L[ℂ] X, Split (T.restrictScalars ℝ) ρ (P.restrictScalars ℝ) := by
  have h12 : ρ₁ < ρ₂ := h1ρ.trans hρ2
  have h2 : 0 < ρ₂ := h1.trans h12
  have H1 : ∀ z : ℂ, ‖z‖ = ρ₁ → z ∈ resolventSet ℂ T := fun z hz => h z hz.ge (hz.le.trans h12.le)
  have H2 : ∀ z : ℂ, ‖z‖ = ρ₂ → z ∈ resolventSet ℂ T := fun z hz => h z (h12.le.trans hz.ge) hz.le
  obtain ⟨C₁, hC₁, hb1⟩ := cI_bound h1 H1
  obtain ⟨C₂, hC₂, hb2⟩ := cI_bound h2 H2
  set Q := cI T ρ₁ 0 with hQ
  have hQ2 : cI T ρ₂ 0 = Q := cI_radius h1 h12.le h 0
  set P := 1 - Q with hP
  have hTQ : ∀ m : ℕ, T ^ m * Q = cI T ρ₁ m := fun m => by
    induction m with
    | zero => simp [hQ]
    | succ m ih =>
      rw [pow_succ', mul_assoc, ih, (cI_step h1 H1 m).1, ite_eq_right (by omega), sub_zero]; push_cast; rfl
  let V : ℕ → (X →L[ℂ] X) := fun m => if m = 0 then P else -cI T ρ₂ (-(m : ℤ))
  have hcQ : Commute Q T := (cI_step h1 H1 0).2
  have hcP : Commute P T := (Commute.one_left T).sub_left hcQ
  have hV : ∀ m, T ^ m * V m = P := fun m => by
    induction m with
    | zero => simp [V]
    | succ m ih =>
      have e1 := (cI_step h2 H2 (-((m + 1 : ℕ) : ℤ))).1
      rcases Nat.eq_zero_or_pos m with rfl | hm
      · simp only [V, zero_add, one_ne_zero, ite_false, pow_one, mul_neg]
        simp only [zero_add, Nat.cast_one, ite_true, neg_add_cancel, hQ2] at e1
        rw [Nat.cast_one, e1, neg_sub]
      · have e2 : -((m + 1 : ℕ) : ℤ) + 1 = -(m : ℤ) := by push_cast; ring
        rw [ite_eq_right (by push_cast; omega), sub_zero, e2] at e1
        have e3 : V (m + 1) = -cI T ρ₂ (-((m + 1 : ℕ) : ℤ)) := ite_eq_right (by omega)
        have e4 : V m = -cI T ρ₂ (-(m : ℤ)) := ite_eq_right (by omega)
        rw [pow_succ, mul_assoc, e3, mul_neg, e1, ← e4, ih]
  have hVc : ∀ m, Commute (V m) T := fun m => by
    simp only [V]
    split_ifs
    · exact hcP
    · exact Commute.neg_left (cI_step h2 H2 _).2
  have hV' : ∀ m, V m * T ^ m = P := fun m => by rw [((hVc m).pow_right m).eq, hV]
  have hVb : ∀ m, ‖V m‖ ≤ (C₂ + ‖P‖) * (ρ₂ ^ m)⁻¹ := fun m => by
    simp only [V]
    split_ifs with hm
    · subst hm; simp [hC₂]
    · rw [norm_neg]
      refine (hb2 _).trans ?_
      rw [zpow_neg, zpow_natCast]
      gcongr; linarith [norm_nonneg P]
  have hTQb : ∀ m : ℕ, ‖T ^ m * Q‖ ≤ C₁ * ρ₁ ^ m := fun m => by
    rw [hTQ]; exact (hb1 m).trans (by rw [zpow_natCast])
  -- `Q P = 0`: compare growth rates
  have hQP : Q * P = 0 := by
    have hle : ∀ m : ℕ, ‖Q * P‖ ≤ C₁ * (C₂ + ‖P‖) * (ρ₁ / ρ₂) ^ m := fun m => by
      have : Q * P = T ^ m * Q * V m := by
        rw [← hV m, ← mul_assoc, (hcQ.pow_right m).eq]
      rw [this]
      calc _ ≤ ‖T ^ m * Q‖ * ‖V m‖ := norm_mul_le _ _
        _ ≤ C₁ * ρ₁ ^ m * ((C₂ + ‖P‖) * (ρ₂ ^ m)⁻¹) := by
            gcongr; exacts [hTQb m, hVb m]
        _ = _ := by rw [div_pow]; ring
    have hlim : Tendsto (fun m : ℕ => C₁ * (C₂ + ‖P‖) * (ρ₁ / ρ₂) ^ m) atTop (𝓝 0) := by
      have := (tendsto_pow_atTop_nhds_zero_of_lt_one (by positivity)
        ((div_lt_one h2).2 h12)).const_mul (C₁ * (C₂ + ‖P‖))
      rwa [mul_zero] at this
    exact norm_le_zero_iff.1 (ge_of_tendsto' hlim hle)
  have hPP : P * P = P := by
    have : P * P = P - Q * P := by rw [hP]; noncomm_ring
    rw [this, hQP, sub_zero]
  have hpow : ∀ (m : ℕ) x, ((T.restrictScalars ℝ) ^ m) x = (T ^ m) x := fun m x => by
    induction m generalizing x with
    | zero => rfl
    | succ m ih => rw [pow_succ, pow_succ]; exact ih _
  have app : ∀ {U W Z : X →L[ℂ] X}, U * W = Z → ∀ x, U (W x) = Z x := fun e x => by rw [← e]; rfl
  refine ⟨P, ⟨app hPP, fun x => app hcP.eq x, ρ₁, ρ₂, C₁ + (C₂ + ‖P‖), h1, h1ρ, hρ2, by positivity,
    fun m x => ?_, fun m => ⟨(V m).restrictScalars ℝ, fun x => ?_, fun x => ?_, fun x => ?_⟩⟩⟩
  · rw [hpow]
    have e1 : x - P x = Q x := by simp [hP]
    show ‖(T ^ m) (x - P x)‖ ≤ _
    rw [e1, show (T ^ m) (Q x) = (T ^ m * Q) x from rfl]
    refine ((T ^ m * Q).le_of_opNorm_le (hTQb m) x).trans ?_
    gcongr; linarith [norm_nonneg P]
  · rw [hpow]; exact app (hV' m) x
  · rw [hpow]; exact app (hV m) x
  · refine ((V m).le_of_opNorm_le (hVb m) x).trans ?_
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
      (norm_nonneg _)

end Interior
