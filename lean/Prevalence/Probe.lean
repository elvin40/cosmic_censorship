/-
One-dimensional probe lemma and its local (chart) version.
Sources: feedback/NEXT_INTERIOR.md Section 3 (Theorem A), REVIEW_NEXT_INTERIOR.md items 4 and 5.
-/
import Mathlib

open MeasureTheory ProbabilityTheory Set Filter
open scoped Topology ENNReal

namespace Prevalence

variable {X : Type*} [AddCommGroup X] [Module ℝ X] [TopologicalSpace X] [ContinuousAdd X]
  [ContinuousSMul ℝ X] [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
variable {W : Type*} [MeasurableSpace W] {A : Set X} {Y : X}

lemma measurable_line {z : W → X} (hz : Measurable z) (Y : X) :
    Measurable fun p : W × ℝ => z p.1 + p.2 • Y :=
  (hz.comp measurable_fst).add
    ((continuous_id.smul continuous_const).measurable.comp measurable_snd)

/-- REVIEW item 5 (iii): the noise is `z w + T • Y` and `κ w` is the conditional law of `T`. -/
theorem null_of_condLaw (ρ : Measure W) [SFinite ρ] (κ : Kernel W ℝ) [IsSFiniteKernel κ]
    {z : W → X} (hz : Measurable z) (hA : MeasurableSet A)
    (h : ∀ᵐ w ∂ρ, κ w {t | z w + t • Y ∈ A} = 0) :
    ((ρ ⊗ₘ κ).map fun p => z p.1 + p.2 • Y) A = 0 := by
  rw [Measure.map_apply (measurable_line hz Y) hA,
    Measure.compProd_apply (measurable_line hz Y hA)]
  exact lintegral_eq_zero_of_ae_eq_zero h

/-- Independent form: `T` has law `ν`, `Z = z w` is independent of `T`. -/
theorem null_of_indep (ρ : Measure W) [SFinite ρ] (ν : Measure ℝ) [SFinite ν]
    {z : W → X} (hz : Measurable z) (hA : MeasurableSet A)
    (h : ∀ x, ν {t | x + t • Y ∈ A} = 0) :
    ((ρ.prod ν).map fun p => z p.1 + p.2 • Y) A = 0 := by
  rw [Measure.map_apply (measurable_line hz Y) hA,
    Measure.prod_apply (measurable_line hz Y hA)]
  exact lintegral_eq_zero_of_ae_eq_zero (Eventually.of_forall fun w => h (z w))

/-- Countable sections and an atomless law of `T`. -/
theorem null_of_countable_lines (ρ : Measure W) [SFinite ρ] (ν : Measure ℝ) [SFinite ν]
    [NullSingletonClass ν] {z : W → X} (hz : Measurable z) (hA : MeasurableSet A)
    (h : ∀ x : X, {t : ℝ | x + t • Y ∈ A}.Countable) :
    ((ρ.prod ν).map fun p => z p.1 + p.2 • Y) A = 0 :=
  null_of_indep ρ ν hz hA fun x => (h x).measure_zero ν

/-- Lebesgue-null sections and an absolutely continuous law of `T`. -/
theorem null_of_null_lines (ρ : Measure W) [SFinite ρ] (ν : Measure ℝ) [SFinite ν]
    (hν : ν ≪ volume) {z : W → X} (hz : Measurable z) (hA : MeasurableSet A)
    (h : ∀ x : X, volume {t : ℝ | x + t • Y ∈ A} = 0) :
    ((ρ.prod ν).map fun p => z p.1 + p.2 • Y) A = 0 :=
  null_of_indep ρ ν hz hA fun x => hν (h x)

/-- Shy (Christensen: Haar null) Borel set. -/
def IsShy (A : Set X) : Prop :=
  MeasurableSet A ∧
    ∃ ν : Measure X, IsProbabilityMeasure ν ∧ ∀ x, ν ((fun y => y + x) ⁻¹' A) = 0

/-- A set with Lebesgue-null sections in one direction is shy. The probe is `T • Y`,
`T` uniform on `[0, 1]`. -/
theorem isShy_of_null_lines (hA : MeasurableSet A)
    (h : ∀ x : X, volume {t : ℝ | x + t • Y ∈ A} = 0) : IsShy A := by
  have hm : Measurable fun t : ℝ => t • Y := (continuous_id.smul continuous_const).measurable
  have : IsProbabilityMeasure (volume.restrict (Icc (0:ℝ) 1)) := ⟨by simp⟩
  refine ⟨hA, (volume.restrict (Icc (0:ℝ) 1)).map (· • Y),
    inferInstance, fun x => ?_⟩
  rw [Measure.map_apply hm ((measurable_add_const x) hA)]
  refine le_antisymm ((Measure.restrict_apply_le _ _).trans (le_of_eq ?_)) zero_le
  have : (fun t : ℝ => t • Y) ⁻¹' ((fun y => y + x) ⁻¹' A) = {t : ℝ | x + t • Y ∈ A} := by
    ext t; simp [add_comm]
  rw [this]; exact h x

/-- A set with Lebesgue-null sections has empty interior. Closedness is not used. -/
theorem interior_eq_empty_of_null_lines
    (h : ∀ x : X, volume {t : ℝ | x + t • Y ∈ A} = 0) : interior A = ∅ := by
  refine eq_empty_of_forall_notMem fun x hx => ?_
  have hc : Continuous fun t : ℝ => x + t • Y :=
    continuous_const.add (continuous_id.smul continuous_const)
  have h0 : (0:ℝ) ∈ (fun t : ℝ => x + t • Y) ⁻¹' interior A := by simpa using hx
  have := (isOpen_interior.preimage hc).measure_pos volume ⟨0, h0⟩
  refine this.ne' (measure_mono_null (fun t ht => ?_) (h x))
  exact interior_subset (s := A) ht

/-- Closed and each line in direction `Y` meets the set at most once. -/
theorem closed_once (hA : IsClosed A) (h : ∀ x : X, {t : ℝ | x + t • Y ∈ A}.Subsingleton) :
    IsNowhereDense A ∧ IsShy A := by
  have h0 : ∀ x : X, volume {t : ℝ | x + t • Y ∈ A} = 0 := fun x => (h x).countable.measure_zero _
  refine ⟨?_, isShy_of_null_lines hA.measurableSet h0⟩
  rw [hA.isNowhereDense_iff]; exact interior_eq_empty_of_null_lines h0

/-! ### Local version: a set given in a chart, inside a closed ball `U` -/

variable {M : Type*} [TopologicalSpace M]

/-- The chart set `U ∩ Ψ⁻¹ S`. The line condition is asked only for points of `U`. -/
theorem chart_closed_shy {U : Set X} {Ψ : X → M} {S : Set M} (hU : IsClosed U)
    (hΨ : ContinuousOn Ψ U) (hS : IsClosed S)
    (hline : ∀ (z : X) (p q : ℝ), z + p • Y ∈ U → z + q • Y ∈ U →
      Ψ (z + p • Y) ∈ S → Ψ (z + q • Y) ∈ S → p = q) :
    IsClosed (U ∩ Ψ ⁻¹' S) ∧ IsNowhereDense (U ∩ Ψ ⁻¹' S) ∧ IsShy (U ∩ Ψ ⁻¹' S) := by
  have hc := hΨ.preimage_isClosed_of_isClosed hU hS
  exact ⟨hc, closed_once hc fun z p hp q hq => hline z p q hp.1 hq.1 hp.2 hq.2⟩

/-- REVIEW item 5 (iii) in a chart: almost surely, a noise point in `U` is not mapped into `S`. -/
theorem chart_random {U : Set X} {Ψ : X → M} {S : Set M} (hA : MeasurableSet (U ∩ Ψ ⁻¹' S))
    (hline : ∀ (z : X) (p q : ℝ), z + p • Y ∈ U → z + q • Y ∈ U →
      Ψ (z + p • Y) ∈ S → Ψ (z + q • Y) ∈ S → p = q)
    (ρ : Measure W) [SFinite ρ] (κ : Kernel W ℝ) [IsSFiniteKernel κ] [∀ w, NullSingletonClass (κ w)]
    {z : W → X} (hz : Measurable z) :
    ∀ᵐ x ∂((ρ ⊗ₘ κ).map fun p => z p.1 + p.2 • Y), x ∈ U → Ψ x ∉ S := by
  have h0 := null_of_condLaw (Y := Y) ρ κ hz hA (Eventually.of_forall fun w =>
    (show {t : ℝ | z w + t • Y ∈ U ∩ Ψ ⁻¹' S}.Subsingleton from
      fun p hp q hq => hline (z w) p q hp.1 hq.1 hp.2 hq.2).countable.measure_zero _)
  filter_upwards [measure_eq_zero_iff_ae_notMem.mp h0] with x hx hU hS
  exact hx ⟨hU, hS⟩

end Prevalence
