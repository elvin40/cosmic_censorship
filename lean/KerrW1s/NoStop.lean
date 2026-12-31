import KerrW1s.Basic

/-!
# Step 5 of VERIFY.md Section 3.4: the stopping rule is never reached

The frame matrix `M` (columns = chart components of the frame) and the chart position `y`
solve, in integral form,
`M' = M A - Γ(M f) M` (3.5) and `y' = M f`.
All hypotheses are required only before the stop.
-/

namespace KerrW1s

open MeasureTheory Set

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The pre-stop condition on `[0,t)`: the frame matrix is below `K` and the chart position
has moved less than `d`. -/
def PreStop (M : ℝ → E →L[ℝ] E) (y : ℝ → E) (K d t : ℝ) : Prop :=
  ∀ v ∈ Ico (0:ℝ) t, ‖M v‖ < K ∧ ‖y v - y 0‖ < d

/-- The loop equations up to a time `t`. They are the integral forms of
`M' = M A - Gc M` (3.5) and `y' = M f`, and the pointwise bounds `‖A‖ ≤ α`, `‖f‖ ≤ φ`,
`‖Gc u‖ ≤ γ u * ‖M u (f u)‖` for almost every `u`. The last bound is the definition of the pointwise norm
`γ = |Γ|` of the Christoffel array, applied to the chart velocity `M f`; `Gc = Γ(M f)`. -/
structure LoopODE (M A Gc : ℝ → E →L[ℝ] E) (y f : ℝ → E) (γ : ℝ → ℝ) (α φ t : ℝ) : Prop where
  eqM : M t = M 0 + ∫ u in (0:ℝ)..t, (M u * A u - Gc u * M u)
  eqy : y t = y 0 + ∫ u in (0:ℝ)..t, M u (f u)
  bdA : ∀ u ∈ Ico (0:ℝ) t, ‖A u‖ ≤ α
  bdf : ∀ u ∈ Ico (0:ℝ) t, ‖f u‖ ≤ φ
  bdG : ∀ᵐ u ∂(volume : Measure ℝ), u ∈ Ico (0:ℝ) t → ‖Gc u‖ ≤ γ u * ‖M u (f u)‖
  γ_nonneg : ∀ u ∈ Ico (0:ℝ) t, 0 ≤ γ u

/-- One step of the bootstrap: if the pre-stop condition holds on `[0,t)`, the loop
equations hold at `t`, and `∫⁻_(0,t] γ ≤ ρ`, then
`‖M t - M 0‖ ≤ T K α + K² φ ρ` and `‖y t - y 0‖ ≤ T K φ`. -/
theorem no_stop_step {M A Gc : ℝ → E →L[ℝ] E} {y f : ℝ → E} {γ : ℝ → ℝ}
    {T K d α φ ρ t : ℝ} (hK : 0 ≤ K) (hα : 0 ≤ α) (hφ : 0 ≤ φ) (hρ : 0 ≤ ρ)
    (ht : t ∈ Icc (0:ℝ) T) (hpre : PreStop M y K d t)
    (h : LoopODE M A Gc y f γ α φ t)
    (hγ : ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal (γ u) ≤ ENNReal.ofReal ρ) :
    ‖M t - M 0‖ ≤ T * K * α + K ^ 2 * φ * ρ ∧ ‖y t - y 0‖ ≤ T * K * φ := by
  have hKα : 0 ≤ K * α := mul_nonneg hK hα
  have hKφ : 0 ≤ K * φ := mul_nonneg hK hφ
  have hK2φ : 0 ≤ K ^ 2 * φ := mul_nonneg (sq_nonneg _) hφ
  have hvol : (volume.restrict (Ioc (0:ℝ) t)) univ = ENNReal.ofReal t := by
    rw [Measure.restrict_apply MeasurableSet.univ, univ_inter, Real.volume_Ioc, sub_zero]
  constructor
  · have h1 : M t - M 0 = ∫ u in (0:ℝ)..t, (M u * A u - Gc u * M u) := by
      rw [h.eqM]; abel
    have h2 : ‖∫ u in (0:ℝ)..t, (M u * A u - Gc u * M u)‖ ≤ t * (K * α) + K ^ 2 * φ * ρ := by
      refine norm_intervalIntegral_le_of_lintegral_le
        (g := fun u => ENNReal.ofReal (K * α) + ENNReal.ofReal (K ^ 2 * φ) * ENNReal.ofReal (γ u))
        ht.1 (add_nonneg (mul_nonneg ht.1 hKα) (mul_nonneg hK2φ hρ)) ?_ ?_
      · filter_upwards [h.bdG] with u hbdG hu
        have hu' : u ∈ Ico (0:ℝ) t := ⟨hu.1.le, hu.2⟩
        have hMK : ‖M u‖ ≤ K := (hpre u hu').1.le
        have hγ0 := h.γ_nonneg u hu'
        have hMf : ‖M u (f u)‖ ≤ K * φ :=
          ((M u).le_opNorm _).trans
            (mul_le_mul hMK (h.bdf u hu') (norm_nonneg _) hK)
        have hG : ‖Gc u‖ ≤ γ u * (K * φ) :=
          (hbdG hu').trans (mul_le_mul_of_nonneg_left hMf hγ0)
        rw [← ENNReal.ofReal_mul hK2φ, ← ENNReal.ofReal_add hKα (mul_nonneg hK2φ hγ0)]
        refine ENNReal.ofReal_le_ofReal ?_
        calc ‖M u * A u - Gc u * M u‖ ≤ ‖M u * A u‖ + ‖Gc u * M u‖ := norm_sub_le _ _
          _ ≤ ‖M u‖ * ‖A u‖ + ‖Gc u‖ * ‖M u‖ :=
              add_le_add (norm_mul_le _ _) (norm_mul_le _ _)
          _ ≤ K * α + γ u * (K * φ) * K := by
              have := h.bdA u hu'
              have hGn : 0 ≤ γ u * (K * φ) := mul_nonneg hγ0 hKφ
              gcongr
          _ = K * α + K ^ 2 * φ * γ u := by ring
      · rw [lintegral_add_left measurable_const, lintegral_const,
          lintegral_const_mul' _ _ ENNReal.ofReal_ne_top, hvol,
          ENNReal.ofReal_add (mul_nonneg ht.1 hKα) (mul_nonneg hK2φ hρ),
          ENNReal.ofReal_mul ht.1, ENNReal.ofReal_mul hK2φ, mul_comm (ENNReal.ofReal t)]
        exact add_le_add le_rfl (mul_le_mul' le_rfl hγ)
    rw [h1]
    have h4 : t * (K * α) ≤ T * (K * α) := mul_le_mul_of_nonneg_right ht.2 hKα
    linarith
  · have h1 : y t - y 0 = ∫ u in (0:ℝ)..t, M u (f u) := by rw [h.eqy]; abel
    have h2 : ‖∫ u in (0:ℝ)..t, M u (f u)‖ ≤ t * (K * φ) := by
      refine norm_intervalIntegral_le_of_lintegral_le
        (g := fun _ => ENNReal.ofReal (K * φ)) ht.1 (mul_nonneg ht.1 hKφ) ?_ ?_
      · refine Filter.Eventually.of_forall fun u hu => ?_
        have hu' : u ∈ Ico (0:ℝ) t := ⟨hu.1.le, hu.2⟩
        exact ENNReal.ofReal_le_ofReal (((M u).le_opNorm _).trans
          (mul_le_mul (hpre u hu').1.le (h.bdf u hu') (norm_nonneg _) hK))
      · rw [lintegral_const, hvol, ENNReal.ofReal_mul ht.1, mul_comm]
    rw [h1]
    have h4 : t * (K * φ) ≤ T * (K * φ) := mul_le_mul_of_nonneg_right ht.2 hKφ
    linarith

/-- **No-stop step (VERIFY.md 3.4, Step 5).**

* `M`, `y` are continuous on `[0,T]` (frame matrix and chart position along the loop).
* `‖M 0‖ ≤ C1`, `C1 > 0`, and `K = 2 C1 + 1` (the stop threshold for the frame matrix); `d` is the stop
  threshold for the chart displacement (`1/(2B)` in the application).
* `hloop`: at every time `t` such that the stop was not reached on `[0,t)`, the loop equations
  `LoopODE` hold and `∫⁻_(0,t] γ ≤ ρ`. The integral bound is required only before the stop;
  this is the stopped integral that Step 4 controls.
* `hS12` is (S1) + (S2) and `hS3` is (S3) in abstract form.

Conclusion: on all of `[0,T]` the stop is never reached (`PreStop` holds up to every `t`),
`‖M t - M 0‖ ≤ 1`, `‖M t‖ < K`, and `‖y t - y 0‖ ≤ T K φ < d`. -/
theorem no_stop {M A Gc : ℝ → E →L[ℝ] E} {y f : ℝ → E} {γ : ℝ → ℝ}
    {T C1 K d α φ ρ : ℝ} (hC1 : 0 < C1) (hK : K = 2 * C1 + 1) (hα : 0 ≤ α) (hφ : 0 ≤ φ)
    (hρ : 0 ≤ ρ)
    (hMc : ContinuousOn M (Icc 0 T)) (hyc : ContinuousOn y (Icc 0 T))
    (hM0 : ‖M 0‖ ≤ C1)
    (hloop : ∀ t ∈ Icc (0:ℝ) T, PreStop M y K d t → LoopODE M A Gc y f γ α φ t ∧
      ∫⁻ u in Ioc (0:ℝ) t, ENNReal.ofReal (γ u) ≤ ENNReal.ofReal ρ)
    (hS12 : T * K * α + K ^ 2 * φ * ρ ≤ 1) (hS3 : T * K * φ < d) :
    ∀ t ∈ Icc (0:ℝ) T, PreStop M y K d t ∧ ‖M t - M 0‖ ≤ 1 ∧ ‖M t‖ < K ∧
      ‖y t - y 0‖ ≤ T * K * φ ∧ ‖y t - y 0‖ < d := by
  have hK0 : 0 ≤ K := by rw [hK]; linarith
  -- bounds at a time before which no stop occurred
  have good : ∀ t ∈ Icc (0:ℝ) T, PreStop M y K d t →
      ‖M t - M 0‖ ≤ 1 ∧ ‖M t‖ < K ∧ ‖y t - y 0‖ ≤ T * K * φ ∧ ‖y t - y 0‖ < d := by
    intro t ht hpre
    obtain ⟨h1, h2⟩ := no_stop_step hK0 hα hφ hρ ht hpre (hloop t ht hpre).1 (hloop t ht hpre).2
    have h3 : ‖M t - M 0‖ ≤ 1 := h1.trans hS12
    refine ⟨h3, ?_, h2, h2.trans_lt hS3⟩
    calc ‖M t‖ = ‖M 0 + (M t - M 0)‖ := by congr 1; abel
      _ ≤ ‖M 0‖ + ‖M t - M 0‖ := norm_add_le _ _
      _ < K := by rw [hK]; linarith
  -- no bad time exists
  have nobad : ∀ t ∈ Icc (0:ℝ) T, ‖M t‖ < K ∧ ‖y t - y 0‖ < d := by
    by_contra hcon
    push Not at hcon
    let Bad : Set ℝ := (Icc (0:ℝ) T ∩ (fun t => ‖M t‖) ⁻¹' Ici K) ∪
      (Icc (0:ℝ) T ∩ (fun t => ‖y t - y 0‖) ⁻¹' Ici d)
    have hclosed : IsClosed Bad :=
      (hMc.norm.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici).union
        ((hyc.sub continuousOn_const).norm.preimage_isClosed_of_isClosed isClosed_Icc
          isClosed_Ici)
    have hsub : Bad ⊆ Icc (0:ℝ) T := by
      rintro t (ht | ht) <;> exact ht.1
    have hcomp : IsCompact Bad := isCompact_Icc.of_isClosed_subset hclosed hsub
    have hne : Bad.Nonempty := by
      obtain ⟨t, ht, hbad⟩ := hcon
      by_cases hMt : ‖M t‖ < K
      · exact ⟨t, Or.inr ⟨ht, hbad hMt⟩⟩
      · exact ⟨t, Or.inl ⟨ht, not_lt.mp hMt⟩⟩
    obtain ⟨t0, ht0, hleast⟩ := hcomp.exists_isLeast hne
    have ht0I : t0 ∈ Icc (0:ℝ) T := hsub ht0
    have hpre : PreStop M y K d t0 := by
      intro v hv
      have hvI : v ∈ Icc (0:ℝ) T := ⟨hv.1, hv.2.le.trans ht0I.2⟩
      by_contra hnot
      have hvBad : v ∈ Bad := by
        by_cases hMv : ‖M v‖ < K
        · exact Or.inr ⟨hvI, not_lt.mp fun h => hnot ⟨hMv, h⟩⟩
        · exact Or.inl ⟨hvI, not_lt.mp hMv⟩
      exact absurd (hleast hvBad) (not_le.mpr hv.2)
    obtain ⟨-, hM, -, hy⟩ := good t0 ht0I hpre
    rcases ht0 with h | h
    · exact absurd h.2 (not_le.mpr hM)
    · exact absurd h.2 (not_le.mpr hy)
  intro t ht
  have hpre : PreStop M y K d t := fun v hv => nobad v ⟨hv.1, hv.2.le.trans ht.2⟩
  exact ⟨hpre, good t ht hpre⟩

end KerrW1s
