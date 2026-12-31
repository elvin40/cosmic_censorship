import Mathlib

/-!
# Helper: norm of an interval integral bounded by a lower Lebesgue integral

This lets the ODE steps assume only a bound on `∫⁻ |Γ|` along the path. No measurability or
integrability hypothesis on the coefficients is needed.
-/

namespace KerrW1s

open MeasureTheory Set

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- If `‖F u‖ ≤ g u` for almost every `u` in `(0,t)` and `∫⁻_(0,t] g ≤ c`, then
`‖∫_0^t F‖ ≤ c`. -/
theorem norm_intervalIntegral_le_of_lintegral_le {F : ℝ → V} {g : ℝ → ENNReal} {t c : ℝ}
    (ht : 0 ≤ t) (hc : 0 ≤ c) (h : ∀ᵐ u ∂(volume : Measure ℝ), u ∈ Ioo (0:ℝ) t → ENNReal.ofReal ‖F u‖ ≤ g u)
    (hfin : ∫⁻ u in Ioc (0:ℝ) t, g u ≤ ENNReal.ofReal c) :
    ‖∫ u in (0:ℝ)..t, F u‖ ≤ c := by
  rw [intervalIntegral.integral_of_le ht]
  have hae : ∀ᵐ u ∂(volume : Measure ℝ), u ≠ t := by
    rw [ae_iff]; simp
  have hmono : ∀ᵐ u ∂(volume.restrict (Ioc (0:ℝ) t)), ENNReal.ofReal ‖F u‖ ≤ g u := by
    rw [ae_restrict_iff' measurableSet_Ioc]
    filter_upwards [hae, h] with u hne h' hu
    exact h' ⟨hu.1, lt_of_le_of_ne hu.2 hne⟩
  have h1 : ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal ‖F u‖ ≤ ENNReal.ofReal c :=
    (lintegral_mono_ae hmono).trans hfin
  calc ‖∫ u in Ioc (0:ℝ) t, F u‖
      ≤ (∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal ‖F u‖).toReal :=
        norm_integral_le_lintegral_norm _
    _ ≤ (ENNReal.ofReal c).toReal := ENNReal.toReal_mono ENNReal.ofReal_ne_top h1
    _ = c := ENNReal.toReal_ofReal hc

end KerrW1s
