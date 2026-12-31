import Interior.Theorem4
import Interior.Example

/-! # The hypotheses of the selection step of Theorem 4 are consistent

`F(p,q) = (2p + q², q/8)`, `r = 1/2` (`Interior/Example.lean`), with the data
`u₀(θ; f) = (θ + θ f + f/2, f)`: the parameter moves the growing component, with a nonlinear error,
and `f` has a component along the growing mode. -/

namespace Spectral.ParamExample
open Interior

noncomputable def u₀ (θ f : ℝ) : ℝ × ℝ := (θ + θ * f + f / 2, f)

lemma nrm (u : ℝ × ℝ) : ‖u‖ = max |u.1| |u.2| := rfl

theorem paramHyp : ParamHyp Example.D u₀ (ContinuousLinearEquiv.refl ℝ ℝ) 2 1 where
  C_nonneg := by norm_num
  ε_pos := one_pos
  mem _ _ _ _ := trivial
  size θ f hθ hf := by
    have hθ : |θ| ≤ 1 := hθ
    have hf : |f| ≤ 1 := hf
    have h1 := abs_nonneg θ
    have h2 := abs_nonneg f
    rw [nrm]
    refine max_le ?_ ?_
    · show |θ + θ * f + f / 2| ≤ 2 * (|θ| + |f|)
      have a1 := abs_add_le (θ + θ * f) (f / 2)
      have a2 := abs_add_le θ (θ * f)
      have a3 : |f / 2| = |f| / 2 := by rw [abs_div, abs_two]
      have a4 : |θ * f| ≤ |θ| * 1 := by rw [abs_mul]; gcongr
      linarith
    · show |f| ≤ 2 * (|θ| + |f|); linarith
  cont f hf θ _ η hη := ⟨η / 2, by positivity, fun θ' _ hd => by
    have hf : |f| ≤ 1 := hf
    have hd : |θ' - θ| < η / 2 := hd
    have e : u₀ θ' f - u₀ θ f = ((θ' - θ) * (1 + f), 0) := by
      simp only [u₀, Prod.mk_sub_mk]; congr 1 <;> ring
    rw [e, Example.low_eq]
    refine max_lt ?_ (by simpa using hη)
    show |(θ' - θ) * (1 + f)| < η
    have a1 : |1 + f| ≤ 2 := (abs_add_le _ _).trans (by rw [abs_one]; linarith)
    rw [abs_mul]
    calc _ ≤ |θ' - θ| * 2 := by gcongr
      _ < η := by linarith⟩
  lin θ f _ _ := by
    show |θ + θ * f + f / 2 - θ| ≤ 2 * (|f| + (|θ| + |f|) ^ 2)
    have a1 := abs_add_le (θ * f) (f / 2)
    have a2 : |f / 2| = |f| / 2 := by rw [abs_div, abs_two]
    have h1 := abs_nonneg θ
    have h2 := abs_nonneg f
    have e : θ + θ * f + f / 2 - θ = θ * f + f / 2 := by ring
    rw [e]
    rw [abs_mul] at a1
    nlinarith

/-- `theorem4` applies. -/
theorem theorem4_example : ∃ ε₀ > 0, ∃ K ≥ 0, ∀ f : ℝ, ‖f‖ ≤ ε₀ → ∃ θ : ℝ, ‖θ‖ ≤ K * ‖f‖ ∧
    ∀ n, Example.D.F^[n] (u₀ θ f) ∈ Example.D.M ∧ ‖Example.D.F^[n] (u₀ θ f)‖ ≤ 1 ∧
      ‖Example.D.F^[n] (u₀ θ f)‖ ≤ K * ‖f‖ * (1 / 2) ^ n :=
  theorem4 Example.hyp (by norm_num) paramHyp

end Spectral.ParamExample
