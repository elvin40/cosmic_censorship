import KerrW1s.Basic

/-!
# Step 6 of VERIFY.md Section 3.4: the holonomy ODE bound

A Caratheodory (absolutely continuous) solution of `P' = -Γ P`, `P(0) = 1` is the same
thing as a continuous solution of the integral equation `P t = 1 - ∫_0^t Γ P`.
We use the integral equation. The coefficient `Γ` is only required to satisfy
`∫⁻ ‖Γ‖ ≤ τ` (lower Lebesgue integral). No continuity and no measurability is assumed.
-/

namespace KerrW1s

open MeasureTheory Set

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [NormOneClass 𝔸]

/-- **Holonomy ODE bound (VERIFY.md 3.4, Step 6).**

* `Γ : ℝ → 𝔸` is the coefficient (in the application: the chart Christoffel matrix along the
  loop). `hτ`: the integral of its norm over `(0,T]` is at most `τ`, and `0 ≤ τ ≤ 1/2`.
* `P` is continuous on `[0,T]` (`hP`) and solves `P t = 1 - ∫_0^t Γ P` (`hODE`). This is the
  integral form of `P' = -Γ P`, `P(0) = 1` for an absolutely continuous `P`.

Conclusion: `‖P t - 1‖ ≤ 2 τ` on `[0,T]`. -/
theorem holonomy_bound {Γ P : ℝ → 𝔸} {T τ : ℝ}
    (hτ : ∫⁻ t in Ioc (0:ℝ) T, ENNReal.ofReal ‖Γ t‖ ≤ ENNReal.ofReal τ)
    (hτ0 : 0 ≤ τ) (hτ2 : τ ≤ 1 / 2)
    (hP : ContinuousOn P (Icc 0 T))
    (hODE : ∀ t ∈ Icc (0:ℝ) T, P t = 1 - ∫ u in (0:ℝ)..t, Γ u * P u) :
    ∀ t ∈ Icc (0:ℝ) T, ‖P t - 1‖ ≤ 2 * τ := by
  intro t ht
  have hT : (0:ℝ) ≤ T := ht.1.trans ht.2
  -- the maximum of `‖P - 1‖` on `[0,T]`
  obtain ⟨t0, ht0, hmax⟩ := (isCompact_Icc (a := (0:ℝ)) (b := T)).exists_isMaxOn
    ⟨0, left_mem_Icc.mpr hT⟩ ((hP.sub continuousOn_const).norm)
  set m := ‖P t0 - 1‖ with hm
  have hm0 : 0 ≤ m := norm_nonneg _
  have hle : ∀ u ∈ Icc (0:ℝ) T, ‖P u - 1‖ ≤ m := fun u hu => hmax hu
  have hPle : ∀ u ∈ Icc (0:ℝ) T, ‖P u‖ ≤ 1 + m := by
    intro u hu
    calc ‖P u‖ = ‖1 + (P u - 1)‖ := by congr 1; abel
      _ ≤ ‖(1:𝔸)‖ + ‖P u - 1‖ := norm_add_le _ _
      _ ≤ 1 + m := by rw [norm_one]; linarith [hle u hu]
  have h1m : (0:ℝ) ≤ 1 + m := by linarith
  have key : ‖∫ u in (0:ℝ)..t0, Γ u * P u‖ ≤ (1 + m) * τ := by
    refine norm_intervalIntegral_le_of_lintegral_le
      (g := fun u => ENNReal.ofReal (1 + m) * ENNReal.ofReal ‖Γ u‖) ht0.1
      (mul_nonneg h1m hτ0) ?_ ?_
    · refine Filter.Eventually.of_forall fun u hu => ?_
      have huI : u ∈ Icc (0:ℝ) T := ⟨hu.1.le, hu.2.le.trans ht0.2⟩
      rw [← ENNReal.ofReal_mul h1m]
      refine ENNReal.ofReal_le_ofReal ?_
      calc ‖Γ u * P u‖ ≤ ‖Γ u‖ * ‖P u‖ := norm_mul_le _ _
        _ ≤ ‖Γ u‖ * (1 + m) := mul_le_mul_of_nonneg_left (hPle u huI) (norm_nonneg _)
        _ = (1 + m) * ‖Γ u‖ := mul_comm _ _
    · rw [lintegral_const_mul' _ _ ENNReal.ofReal_ne_top, ENNReal.ofReal_mul h1m]
      exact mul_le_mul' le_rfl ((lintegral_mono_set (Ioc_subset_Ioc_right ht0.2)).trans hτ)
  have hm' : m = ‖∫ u in (0:ℝ)..t0, Γ u * P u‖ := by
    have h1 : P t0 - 1 = -∫ u in (0:ℝ)..t0, Γ u * P u := by rw [hODE t0 ht0]; abel
    rw [hm, h1, norm_neg]
  rw [← hm'] at key
  have : m ≤ 2 * τ := by nlinarith
  exact (hle t ht).trans this

omit [NormedAlgebra ℝ 𝔸] [NormOneClass 𝔸] in
/-- **Holonomy in the base frame (VERIFY.md (3.6)).** If `Minv * M = 1`, `‖M‖, ‖Minv‖ ≤ C1`
and `‖P - 1‖ ≤ 2 τ`, then the conjugated matrix `H = Minv * P * M` satisfies
`‖H - 1‖ ≤ C1^2 * (2 τ)`. -/
theorem conj_sub_one_bound {M Minv P : 𝔸} {C1 τ : ℝ} (hinv : Minv * M = 1)
    (hM : ‖M‖ ≤ C1) (hMinv : ‖Minv‖ ≤ C1) (hP : ‖P - 1‖ ≤ 2 * τ) :
    ‖Minv * P * M - 1‖ ≤ C1 ^ 2 * (2 * τ) := by
  have hC1 : 0 ≤ C1 := (norm_nonneg _).trans hM
  have h : Minv * P * M - 1 = Minv * (P - 1) * M := by
    rw [mul_sub, sub_mul, mul_one, hinv]
  rw [h]
  calc ‖Minv * (P - 1) * M‖ ≤ ‖Minv‖ * ‖P - 1‖ * ‖M‖ :=
        (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right (norm_mul_le _ _) (norm_nonneg _))
    _ ≤ C1 * (2 * τ) * C1 := by
        have h2 : 0 ≤ 2 * τ := (norm_nonneg _).trans hP
        gcongr
    _ = C1 ^ 2 * (2 * τ) := by ring

end KerrW1s
