/-
The counterexample of REVIEW_NEXT_INTERIOR.md item 5 (toy form), and the Gaussian variant.
-/
import Prevalence.Probe

open MeasureTheory ProbabilityTheory Set

namespace Prevalence

/-- The graph `y = g f` in the plane. -/
def graph (g : ℝ → ℝ) : Set (ℝ × ℝ) := {q | q.2 = g q.1}

/-- A closed graph meets each vertical line once, so it is nowhere dense and shy. -/
lemma graph_shy {g : ℝ → ℝ} (hg : Continuous g) :
    IsClosed (graph g) ∧ IsNowhereDense (graph g) ∧ IsShy (graph g) := by
  have hc : IsClosed (graph g) := isClosed_eq continuous_snd (hg.comp continuous_fst)
  refine ⟨hc, closed_once (Y := ((0:ℝ), (1:ℝ))) hc fun x a ha b hb => ?_⟩
  simp only [graph, mem_setOf_eq, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
    smul_eq_mul, mul_zero, add_zero, mul_one] at ha hb
  linarith

/-- The law of `(f, g f)` gives the graph full measure. -/
lemma graph_full {g : ℝ → ℝ} (hg : Continuous g) (ν : Measure ℝ) [IsProbabilityMeasure ν] :
    (ν.map fun f => (f, g f)) (graph g) = 1 := by
  have hm : Measurable fun f => (f, g f) := measurable_id.prodMk hg.measurable
  rw [Measure.map_apply hm (graph_shy hg).1.measurableSet]
  have : (fun f => (f, g f)) ⁻¹' graph g = univ := eq_univ_of_forall fun _ => rfl
  rw [this, measure_univ]

/-- "Noise with a component along `Y`" is not enough: `f` uniform on `[0,1]`, `y = f²`.
The `Y`-component has no atoms, and the noise lies in the set with probability one. -/
theorem parabola_counterexample :
    ∃ μ : Measure (ℝ × ℝ), IsProbabilityMeasure μ ∧ (∀ c, μ {q | q.2 = c} = 0) ∧
      μ (graph fun f => f ^ 2) = 1 ∧ IsShy (graph fun f => f ^ 2) := by
  have : IsProbabilityMeasure (volume.restrict (Icc (0:ℝ) 1)) := ⟨by simp⟩
  have hg : Continuous fun f : ℝ => f ^ 2 := by fun_prop
  have hm : Measurable fun f : ℝ => (f, f ^ 2) := by fun_prop
  refine ⟨(volume.restrict (Icc (0:ℝ) 1)).map (fun f => (f, f ^ 2)), inferInstance,
    fun c => ?_, graph_full hg _, (graph_shy hg).2.2⟩
  rw [Measure.map_apply hm (measurableSet_eq_fun measurable_snd measurable_const)]
  refine Set.Countable.measure_zero ?_ _
  refine (Set.toFinite {Real.sqrt c, -Real.sqrt c}).countable.mono fun f hf => ?_
  have hf' : f ^ 2 = c := hf
  have : |f| = Real.sqrt c := by rw [← hf', Real.sqrt_sq_eq_abs]
  rcases abs_cases f with ⟨h, _⟩ | ⟨h, _⟩
  · left; linarith
  · right; simp only [mem_singleton_iff]; linarith

/-- Gaussian noise with a nonzero `Y`-component is not enough when the line condition is known
only in direction `Y`: `(g, g)` with `g` standard normal lies on the diagonal. -/
theorem gaussian_diagonal_counterexample :
    ((gaussianReal 0 1).map fun g => (g, g)) (graph id) = 1 ∧
      (((gaussianReal 0 1).map fun g => (g, g)).map Prod.snd) = gaussianReal 0 1 ∧
      IsShy (graph id) := by
  refine ⟨graph_full continuous_id _, ?_, (graph_shy continuous_id).2.2⟩
  rw [Measure.map_map measurable_snd (by fun_prop)]
  exact Measure.map_id

end Prevalence
