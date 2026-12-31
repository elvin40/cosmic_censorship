import Flrw.GowdyNPGeneric

/-! # Control: the hypotheses at a true spike and at regular angles can be satisfied

* `trueSpike_example`: `A = τ/2 - ln(1 + e^{-τ})`, `B = θ` solves the wave map equations (2), (3) and has `va = 1/2`, `q = θ`. The pair
  `(P,Q)` with `Inv(GE(P,Q)) = (A,B)` is explicit: `Q = -θ² A_τ + e^{-2τ}/2`. It has a true spike with velocity `3/2` at `θ = 0`.
  The solution is local in `θ` (not periodic). The wave equations are not part of the statement.
* `kasner_example`: `P = v τ`, `Q = 0`, `λ = v² τ`, `0 < v < 1` satisfies all hypotheses of `no_big_bang_point_generic_gowdy`. -/

open Set Filter Topology

namespace Flrw.Gen

theorem kasner_example {v Λ : ℝ} (h0 : 0 < v) (h1 : v < 1) (hΛ : 0 < Λ) :
    GowdySol (fun τ _ => v * τ) (fun _ _ => 0) (fun τ _ => v ^ 2 * τ) (fun _ _ => v) (fun _ _ => 0) (fun _ _ => 0) (fun _ _ => 0) Λ ∧
    GowdyExpansionNP (fun τ _ => v * τ) (fun _ _ => 0) (fun _ _ => v) (fun _ _ => 0) (fun _ _ => 0) (fun _ _ => 0) Λ ∅ := by
  have hd : ∀ c τ : ℝ, HasDerivAt (fun τ => c * τ) c τ := fun c τ => by simpa using (hasDerivAt_id τ).const_mul c
  refine ⟨⟨hΛ, fun _ _ => rfl, fun _ _ => rfl, fun _ _ => rfl, fun τ _ => hd v τ, fun _ _ => hasDerivAt_const _ _,
    fun _ _ => hasDerivAt_const _ _, fun _ _ => hasDerivAt_const _ _, fun τ _ => (hd (v ^ 2) τ).congr_deriv (by simp),
    fun _ _ => (hasDerivAt_const _ _).congr_deriv (by simp)⟩, ⟨fun θ _ => .inl ⟨1, 0, fun _ => 0, fun _ => v, fun _ => 0, fun _ => 0,
    fun _ => 0, fun _ => 0, fun _ => 0, fun _ => 0, fun _ => 0, ?_⟩, by simp⟩⟩
  exact ⟨one_pos, tendsto_const_nhds, fun _ _ => ⟨h0, h1⟩, fun _ _ => hasDerivAt_const _ _, fun _ _ => hasDerivAt_const _ _,
    fun _ _ => hasDerivAt_const _ _, fun _ _ => hasDerivAt_const _ _, continuousOn_const, continuousOn_const, continuousOn_const,
    continuousOn_const, by simp, by simp, by simp, by simp, by simp, by simp⟩

/-- `A_τ` for `A = τ/2 - ln(1 + e^{-τ})`. -/
noncomputable def exAt (τ : ℝ) : ℝ := 1 / 2 + Real.exp (-τ) / (1 + Real.exp (-τ))

/-- `e^{-2A} = e^{-τ} (1 + e^{-τ})²`. -/
noncomputable def exF (τ : ℝ) : ℝ := Real.exp (-τ) * (1 + Real.exp (-τ)) ^ 2

theorem trueSpike_example : ∃ P Q Pt Pθ Qt Qθ : ℝ → ℝ → ℝ, Derivs P Q Pt Pθ Qt Qθ ∧ TrueSpikeAt P Qt Qθ 0 := by
  have hx : ∀ τ : ℝ, 0 < Real.exp (-τ) := fun τ => Real.exp_pos _
  have dx : ∀ τ : ℝ, HasDerivAt (fun τ => Real.exp (-τ)) (-Real.exp (-τ)) τ := fun τ => by simpa using (hasDerivAt_neg τ).exp
  have hF : ∀ τ, 0 < exF τ := fun τ => by have := hx τ; unfold exF; positivity
  have hs : ∀ τ θ, 0 < θ ^ 2 + exF τ := fun τ θ => by have := hF τ; positivity
  let A : ℝ → ℝ := fun τ => τ / 2 - Real.log (1 + Real.exp (-τ))
  have dA : ∀ τ, HasDerivAt A (exAt τ) τ := fun τ => by
    have h1 : (1 + Real.exp (-τ)) ≠ 0 := by have := hx τ; positivity
    refine (((hasDerivAt_id τ).div_const 2).sub (((dx τ).const_add 1).log h1)).congr_deriv ?_
    unfold exAt; ring
  have eF : ∀ τ, Real.exp (-2 * A τ) = exF τ := fun τ => by
    have h1 : 0 < 1 + Real.exp (-τ) := by have := hx τ; positivity
    rw [show -2 * A τ = -τ + ((2 : ℕ) : ℝ) * Real.log (1 + Real.exp (-τ)) by simp only [A]; push_cast; ring, Real.exp_add,
      Real.exp_natCast_mul, Real.exp_log h1, exF]
  have dF : ∀ τ, HasDerivAt exF (-2 * exAt τ * exF τ) τ := fun τ => by
    rw [show exF = fun τ => Real.exp (-2 * A τ) from funext fun τ => (eF τ).symm]
    exact ((dA τ).const_mul (-2)).exp.congr_deriv (by ring)
  have dAt : ∀ τ, HasDerivAt exAt (-Real.exp (-τ) / (1 + Real.exp (-τ)) ^ 2) τ := fun τ => by
    have h1 : (1 + Real.exp (-τ)) ≠ 0 := by have := hx τ; positivity
    refine (((dx τ).div ((dx τ).const_add 1) h1).const_add (1 / 2)).congr_deriv ?_
    congr 1; ring
  have dsτ : ∀ τ θ, HasDerivAt (fun τ => θ ^ 2 + exF τ) (-2 * exAt τ * exF τ) τ := fun τ θ => (dF τ).const_add _
  have dsθ : ∀ τ θ, HasDerivAt (fun θ => θ ^ 2 + exF τ) (2 * θ) θ := fun τ θ => by
    simpa using ((hasDerivAt_id θ).pow 2).add_const (exF τ)
  let P₁ : ℝ → ℝ → ℝ := fun τ θ => A τ + Real.log (θ ^ 2 + exF τ)
  let Q₁ : ℝ → ℝ → ℝ := fun τ θ => θ / (θ ^ 2 + exF τ)
  let P : ℝ → ℝ → ℝ := fun τ θ => τ - P₁ τ θ
  have eP : ∀ τ θ, Real.exp (2 * (P τ θ - τ)) = exF τ / (θ ^ 2 + exF τ) ^ 2 := fun τ θ => by
    rw [show 2 * (P τ θ - τ) = -2 * A τ - ((2 : ℕ) : ℝ) * Real.log (θ ^ 2 + exF τ) by simp only [P, P₁]; push_cast; ring,
      Real.exp_sub, eF, Real.exp_natCast_mul, Real.exp_log (hs τ θ)]
  refine ⟨P, fun τ θ => -θ ^ 2 * exAt τ + Real.exp (-τ) ^ 2 / 2, fun τ θ => 1 - (exAt τ + -2 * exAt τ * exF τ / (θ ^ 2 + exF τ)),
    fun τ θ => -(2 * θ / (θ ^ 2 + exF τ)), fun τ θ => θ ^ 2 * (Real.exp (-τ) / (1 + Real.exp (-τ)) ^ 2) - Real.exp (-τ) ^ 2,
    fun τ θ => -2 * θ * exAt τ, ⟨fun τ θ => ?_, fun τ θ => ?_, fun τ θ => ?_, fun τ θ => ?_⟩,
    P₁, Q₁, fun τ _ => A τ, fun _ θ => θ, fun τ _ => exAt τ, fun _ _ => 0, fun _ _ => 0, fun _ _ => 1, ⟨fun τ θ => ?_, fun τ θ => ?_, fun τ θ => ?_⟩,
    IsInv.symm fun τ θ => ⟨by rw [eF], by rw [eF]⟩, ⟨fun τ _ => dA τ, fun _ _ => hasDerivAt_const _ _, fun _ _ => hasDerivAt_const _ _,
      fun _ θ => hasDerivAt_id θ⟩, 1, 0, fun τ => Real.exp (-τ), fun _ => 1 / 2, fun _ => 0, fun θ => θ, fun _ => 0, fun _ => 0, fun _ => 0,
    fun _ => 1, fun _ => 0, ?_, rfl⟩
  · exact (hasDerivAt_id τ).sub ((dA τ).add ((dsτ τ θ).log (hs τ θ).ne'))
  · exact (((dsθ τ θ).log (hs τ θ).ne').const_add (A τ)).const_sub τ
  · refine (((dAt τ).const_mul (-θ ^ 2)).add (((dx τ).pow 2).div_const 2)).congr_deriv ?_
    push_cast; ring
  · refine (((((hasDerivAt_id θ).pow 2).neg).mul_const (exAt τ)).add_const (Real.exp (-τ) ^ 2 / 2)).congr_deriv ?_
    simp
  · simp only [P]; ring
  · have h1 := (hs τ θ).ne'
    refine ((hasDerivAt_const τ θ).div (dsτ τ θ) h1).congr_deriv ?_
    rw [eP]; field_simp; ring
  · have h1 := (hs τ θ).ne'
    have h2 : Real.exp (2 * P τ θ) = exF τ / (θ ^ 2 + exF τ) ^ 2 * (Real.exp (-τ) ^ 2)⁻¹ := by
      rw [← eP, ← Real.exp_natCast_mul, ← Real.exp_neg, ← Real.exp_add]; congr 1; push_cast; ring
    refine ((hasDerivAt_id θ).div (dsθ τ θ) h1).congr_deriv ?_
    rw [h2]
    have h3 := (hx τ).ne'
    have h4 : 1 + Real.exp (-τ) ≠ 0 := by have := hx τ; positivity
    simp only [exF, id] at h1 ⊢
    field_simp
    ring
  · have hb : ∀ τ : ℝ, 0 < 1 + Real.exp (-τ) := fun τ => by have := hx τ; positivity
    refine ⟨one_pos, ?_, fun _ _ => by norm_num, fun _ _ => hasDerivAt_const _ _, fun _ _ => hasDerivAt_const _ _,
      fun θ _ => hasDerivAt_id θ, fun _ _ => hasDerivAt_const _ _, continuousOn_const, continuousOn_const, continuousOn_const,
      continuousOn_const, fun τ _ θ _ => ?_, fun τ _ θ _ => ?_, fun τ _ θ _ => ?_, fun τ _ θ _ => ?_, fun τ _ θ _ => ?_, fun τ _ θ _ => ?_⟩
    · exact Real.tendsto_exp_neg_atTop_nhds_zero
    · rw [exAt, add_sub_cancel_left, abs_of_pos (div_pos (hx τ) (hb τ))]
      exact div_le_self (hx τ).le (by linarith [hx τ])
    · have h1 : A τ - (1 / 2 * τ + 0) = -Real.log (1 + Real.exp (-τ)) := by simp only [A]; ring
      rw [h1, abs_neg, abs_of_nonneg (Real.log_nonneg (by linarith [hx τ]))]
      linarith [Real.log_le_sub_one_of_pos (hb τ)]
    all_goals simp [(hx τ).le]

end Flrw.Gen
