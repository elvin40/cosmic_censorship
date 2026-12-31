/-
The hypotheses `Printed` are consistent: an explicit instance for every k with 0 < k² < 1/3 and
every η in (0, 1/2), with λ₀ = 1. So the theorems in Main.lean are not vacuous.
This instance is a test object. It is not the spacetime background of the paper.
It takes N₁ = d₁ z, N₂ = d₂ z, N₃ = 0, N₄ = d₃ z, h = 0, r̊ = 1 + z, and outgoing solutions that are
affine in z, with the slopes printed in the proof of Proposition 5.14.
-/
import SinghZheng.Main

open Set Filter Topology

namespace SinghZheng

noncomputable def wN (k : ℝ) : Fin 4 → ℂ → ℝ → ℂ :=
  ![fun σ z => d1 k 1 σ * z, fun σ z => d2 k 1 σ * z, fun _ _ => 0, fun _ z => d3 k 1 * z]

/-- ā_{1,σ}, Ā_{1,σ}, Ã_{1,σ} as printed after (5.45), λ₀ = 1. -/
noncomputable def aBar (k : ℝ) (σ : ℂ) : ℂ :=
  -k ^ 2 * ((σ + 2 + k ^ 2) / (σ - k ^ 2))
    - 2 * k ^ 2 * (1 + k ^ 2) * (1 - k ^ 2) / ((σ - k ^ 2) * σ)
noncomputable def ABar (k : ℝ) (σ : ℂ) : ℂ := k ^ 3 / ((σ - k ^ 2) * σ) * (σ + k ^ 2 + 2)
noncomputable def ATil (k : ℝ) (σ : ℂ) : ℂ := k ^ 2 * (σ + k ^ 2 + 2) / ((1 - k ^ 2) * (σ - k ^ 2))

noncomputable def aff (a b : ℂ) (z : ℝ) : ℂ := a + b * -(z : ℂ)

lemma aff_hasDeriv (a b : ℂ) (z : ℝ) : HasDerivAt (aff a b) (-b) z := by
  have h := ((Complex.ofRealCLM.hasDerivAt (x := z)).neg.const_mul b).const_add a
  rw [Complex.ofRealCLM_apply, Complex.ofReal_one, mul_neg_one] at h
  exact h

lemma deriv_aff (a b : ℂ) : deriv (aff a b) = fun _ => -b := by
  ext z; exact (aff_hasDeriv a b z).deriv

/-- Affine solutions of the witness system: exactly the two first-order relations (5.42), (5.43). -/
lemma aff_solves {k : ℝ} {σ a0 A0 a1 A1 : ℂ}
    (h1 : (1 + σ) * a1 = d1 k 1 σ * a0 + d2 k 1 σ * A0)
    (h2 : (1 - k ^ 2 + σ) * A1 + k * a1 = d3 k 1 * A0) :
    Solves k 1 (wN k) 0 σ (aff a0 a1) (aff A0 A1) := by
  intro z _
  refine ⟨⟨(aff_hasDeriv _ _ z).differentiableAt, (aff_hasDeriv _ _ z).differentiableAt,
    by rw [deriv_aff]; fun_prop, by rw [deriv_aff]; fun_prop⟩, ?_, ?_⟩
  · simp only [deriv_aff, deriv_const, wN, aff, Matrix.cons_val, Pi.zero_apply]
    linear_combination -h1
  · simp only [deriv_aff, deriv_const, wN, aff, Matrix.cons_val, Pi.zero_apply]
    linear_combination -h2

lemma lin_bd {a : ℂ} {z : ℝ} (hz : z ∈ Icc (-1 / 2 : ℝ) 0) :
    ‖a * (z : ℂ)‖ ≤ ‖a‖ * (-z) ^ (1 / 2 : ℝ) := by
  rw [norm_mul, Complex.norm_real, Real.norm_of_nonpos hz.2]
  refine mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)
  rcases eq_or_lt_of_le (show 0 ≤ -z by linarith [hz.2]) with h | h
  · rw [← h]; exact Real.rpow_nonneg le_rfl _
  · calc -z = (-z) ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ _ := Real.rpow_le_rpow_of_exponent_ge h (by linarith [hz.1]) (by norm_num)

lemma aff_lead {a b : ℂ} {z : ℝ} (hz : z ∈ Icc (-1 / 2 : ℝ) 0) {C : ℝ} (hC : ‖b‖ ≤ C) :
    ‖aff a b z - a‖ ≤ C * (-z) ^ (1 / 2 : ℝ) := by
  rw [show aff a b z - a = -b * z by unfold aff; ring]
  refine (lin_bd hz).trans ?_
  rw [norm_neg]
  exact mul_le_mul_of_nonneg_right hC (Real.rpow_nonneg (by linarith [hz.2]) _)

theorem printed_consistent {k η : ℝ} (k0 : 0 < k) (k1 : k ^ 2 < 1 / 3) (e0 : 0 < η) (e1 : η < 1 / 2) :
    Printed k η 1 (wN k) 0
      (fun σ => aff 1 (aBar k σ)) (fun σ => aff (k * (1 - k ^ 2) / σ) (ABar k σ))
      (fun σ => aff 0 (aTilde k 1 σ)) (fun σ => aff (1 + σ / (1 - k ^ 2)) (ATil k σ))
      (fun z => 1 + z) := by
  have hq : (1 - (k : ℂ) ^ 2) ≠ 0 := by
    exact_mod_cast (show (1 - k ^ 2 : ℝ) ≠ 0 by linarith)
  have hs0 : ∀ σ ∈ strip η, σ ≠ 0 := by
    rintro σ hσ rfl; have := hσ.2; simp at this; linarith
  have hsk : ∀ σ ∈ strip η, σ - (k : ℂ) ^ 2 ≠ 0 := by
    intro σ hσ e
    have : σ = ((k ^ 2 : ℝ) : ℂ) := by push_cast; linear_combination e
    have h2 := hσ.2
    rw [this, Complex.ofReal_re] at h2
    nlinarith [sq_nonneg k]
  have hsq : ∀ σ : ℂ, σ ≠ -(1 - (k : ℂ) ^ 2) → (1 - (k : ℂ) ^ 2 + σ) ≠ 0 :=
    fun σ h e => h (by linear_combination e)
  have hN : ∀ i, ∀ σ ∈ strip η, ∃ C : ℝ, ∀ z ∈ Ioo (-1 / 2 : ℝ) 0,
      ‖wN k i σ z‖ ≤ C * (-z) ^ (1 / 2 : ℝ) := by
    intro i σ _
    fin_cases i
    · exact ⟨_, fun z hz => lin_bd (Ioo_subset_Icc_self hz)⟩
    · exact ⟨_, fun z hz => lin_bd (Ioo_subset_Icc_self hz)⟩
    · exact ⟨0, fun z _ => by simp [wN]⟩
    · exact ⟨_, fun z hz => lin_bd (Ioo_subset_Icc_self hz)⟩
  refine
    { k_pos := k0, k_lt := k1, η_pos := e0, η_lt := e1, lam_ne := one_ne_zero, N_bd := hN,
      h_bd := fun i σ _ => ⟨0, fun z _ => by simp⟩
      r_solves := fun σ hσ h => aff_solves ?_ ?_
      p_solves := fun σ hσ h => aff_solves ?_ ?_
      r_lead := fun σ _ => ⟨max ‖aBar k σ‖ ‖ABar k σ‖, fun z hz =>
        ⟨aff_lead hz (le_max_left _ _), aff_lead hz (le_max_right _ _)⟩⟩
      p_lead := fun σ _ => ⟨max ‖aTilde k 1 σ‖ ‖ATil k σ‖, fun z hz =>
        ⟨by simpa using aff_lead (a := 0) hz (le_max_left ‖aTilde k 1 σ‖ ‖ATil k σ‖),
          aff_lead hz (le_max_right _ _)⟩⟩
      p_holo := ?_
      p_C2 := ?_
      rc_C2 := by fun_prop
      rc_center := by norm_num
      rc_cone := by norm_num
      rc_slope := by simpa using ((hasDerivAt_id (0 : ℝ)).const_add 1).hasDerivWithinAt
      shift_solves := ?_ }
  · have := hsk σ hσ; have := hs0 σ hσ
    unfold aBar d1 d2; push_cast; field_simp; ring
  · have := hsk σ hσ; have := hs0 σ hσ
    unfold aBar ABar d3; push_cast; field_simp; ring
  · have := hsk σ hσ
    unfold aTilde d1 d2; push_cast; field_simp; ring
  · have := hsk σ hσ
    unfold aTilde ATil d3; push_cast; field_simp; ring
  · intro z _
    constructor
    · intro σ hσ
      have := hsk σ hσ
      unfold aff aTilde
      exact DifferentiableAt.differentiableWithinAt (by fun_prop (disch := assumption))
    · intro σ hσ
      have h3 : (1 - (k : ℂ) ^ 2) * (σ - k ^ 2) ≠ 0 := mul_ne_zero hq (hsk σ hσ)
      unfold aff ATil
      exact DifferentiableAt.differentiableWithinAt (by fun_prop (disch := assumption))
  · have hm : (-1 : ℂ) ∈ strip η := strip_neg_one e0 e1
    have g1 := hsk _ hm
    have g2 : (1 - (k : ℂ) ^ 2) * (-1 - k ^ 2) ≠ 0 := mul_ne_zero hq g1
    have c1 : ContinuousAt (fun σ => ‖aTilde k 1 σ‖) (-1) := by
      unfold aTilde
      exact (DifferentiableAt.continuousAt (𝕜 := ℂ) (by fun_prop (disch := assumption))).norm
    have c2 : ContinuousAt (fun σ => ‖ATil k σ‖) (-1) := by
      unfold ATil
      exact (DifferentiableAt.continuousAt (𝕜 := ℂ) (by fun_prop (disch := assumption))).norm
    have c3 : ContinuousAt (fun σ : ℂ => ‖1 + σ / (1 - (k : ℂ) ^ 2)‖) (-1) :=
      (DifferentiableAt.continuousAt (𝕜 := ℂ) (by fun_prop (disch := assumption))).norm
    have ev := ((c1.eventually (gt_mem_nhds (lt_add_one _))).and
      (c2.eventually (gt_mem_nhds (lt_add_one _)))).and
      (c3.eventually (gt_mem_nhds (lt_add_one _)))
    obtain ⟨ρ, hρ, hb⟩ := Metric.eventually_nhds_iff.mp ev
    set X := ‖aTilde k 1 (-1)‖ + 1
    set Y := ‖ATil k (-1)‖ + 1
    set Z := ‖1 + (-1 : ℂ) / (1 - (k : ℂ) ^ 2)‖ + 1
    have X0 : 0 < X := by positivity
    have Y0 : 0 < Y := by positivity
    have Z0 : 0 < Z := by positivity
    refine ⟨ρ, hρ, X + Y + Z, fun σ _ hd z hz => ?_⟩
    obtain ⟨⟨b1, b2⟩, b3⟩ := hb (show dist σ (-1) < ρ by simpa [dist_eq_norm] using hd)
    have hz1 : ‖-(z : ℂ)‖ ≤ 1 := by
      rw [norm_neg, Complex.norm_real, Real.norm_of_nonpos hz.2.le]; linarith [hz.1]
    have ab : ∀ a b : ℂ, ‖aff a b z‖ ≤ ‖a‖ + ‖b‖ := by
      intro a b
      refine (norm_add_le _ _).trans (add_le_add le_rfl ?_)
      rw [norm_mul]
      exact mul_le_of_le_one_right (norm_nonneg _) hz1
    have q1 := ab 0 (aTilde k 1 σ)
    have q2 := ab (1 + σ / (1 - k ^ 2)) (ATil k σ)
    simp only [deriv_aff, deriv_const, norm_neg, norm_zero] at *
    refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩
  · have := aff_solves (k := k) (σ := -1) (a0 := 0) (A0 := 1) (a1 := 0) (A1 := -1)
      (by simp [d1, d2]) (by unfold d3; push_cast; ring)
    convert this using 1
    · ext z; simp [aff]
    · ext z; simp [aff]

/-- Every hypothesis of `lemma_5_36_fails` and `shift_not_multiple` is satisfiable at once. -/
theorem printed_nonempty : ∃ (k η lam : ℝ) (N h : Fin 4 → ℂ → ℝ → ℂ) (r1 r2 p1 p2 : ℂ → ℝ → ℂ)
    (rc : ℝ → ℝ), Printed k η lam N h r1 r2 p1 p2 rc :=
  ⟨_, _, _, _, _, _, _, _, _, _,
    printed_consistent (k := 1 / 2) (η := 1 / 10) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num)⟩

end SinghZheng
