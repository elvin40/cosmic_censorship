import Spectral.Radii

/-! # The linear two-level estimate passes to the slice

If `T` satisfies the two-level estimate on `Z`, then `Q T`, `Q = 1 - σπ`, satisfies it on
`Z ∩ {π = 0}`, with the same constant. So the splitting on the slice exists for all `ρ ≥ ρ₀` outside a
finite set. -/

namespace Spectral
open Interior

variable {V W Γ : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]

theorem LevelEst.slice {T Pr : V →L[ℝ] V} {ι : V →L[ℝ] W} {ρ₀ : ℝ} (h : LevelEst T Pr ι ρ₀)
    {T₁ : W →L[ℝ] W} (hT₁ : ∀ v, ι (T v) = T₁ (ι v))
    {σ : Γ →L[ℝ] V} {π : V →L[ℝ] Γ} {α : Γ → Γ} {c : ℝ} (hc : 0 ≤ c) (hπ : ∀ v, ‖π v‖ ≤ c * ‖ι v‖)
    (hπσ : ∀ g, π (σ g) = g) (hPσ : ∀ g, Pr (σ g) = σ g) (hπP : ∀ v, π (Pr v) = π v)
    (hTσ : ∀ g, T (σ g) = σ (α g)) :
    LevelEst (T - (σ.comp π).comp T) (Pr - (σ.comp π).comp Pr) ι ρ₀ := by
  set T' := T - (σ.comp π).comp T with hT'
  have aT : ∀ v, T' v = T v - σ (π (T v)) := fun v => rfl
  have aP : ∀ v, (Pr - (σ.comp π).comp Pr) v = Pr v - σ (π v) := fun v => by
    show Pr v - σ (π (Pr v)) = _; rw [hπP]
  have hfix : ∀ v, (Pr - (σ.comp π).comp Pr) v = v → Pr v = v ∧ π v = 0 := fun v hv => by
    rw [aP] at hv
    have e : π v = 0 := by rw [← hv, map_sub, hπP, hπσ, sub_self]
    exact ⟨by rwa [e, map_zero, sub_zero] at hv, e⟩
  -- `T'(v - σ g) = T' v`
  have aσ : ∀ v g, T' (v - σ g) = T' v := fun v g => by
    rw [aT, aT, map_sub, hTσ, map_sub, hπσ, map_sub]; abel
  have hpow : ∀ (m : ℕ) v, (T' ^ (m + 1)) v = (T ^ (m + 1)) v - σ (π ((T ^ (m + 1)) v)) := fun m => by
    induction m with
    | zero => exact fun v => by simp only [zero_add, pow_one]; exact aT v
    | succ m ih =>
      intro v
      rw [pow_succ' T', pow_succ' T]
      show T' ((T' ^ (m + 1)) v) = T ((T ^ (m + 1)) v) - σ (π (T ((T ^ (m + 1)) v)))
      rw [ih, aσ, aT]
  have hι : ∀ (m : ℕ) v, ι ((T ^ m) v) = (T₁ ^ m) (ι v) := fun m => by
    induction m with
    | zero => exact fun v => rfl
    | succ m ih =>
      intro v; rw [pow_succ, pow_succ]
      show ι ((T ^ m) (T v)) = (T₁ ^ m) (T₁ (ι v)); rw [ih, hT₁]
  refine ⟨fun v => ?_, fun v hv => ?_, h.compact, ?_⟩
  · have e : π (Pr v - σ (π v)) = 0 := by rw [map_sub, hπP, hπσ, sub_self]
    rw [aP v, aP, e, map_zero, sub_zero, map_sub, h.idem, hPσ]
  · obtain ⟨a1, a2⟩ := hfix v hv
    rw [aP, aT, map_sub, h.inv v a1, hPσ, map_sub π, hπσ, sub_self, map_zero, sub_zero]
  · obtain ⟨n, hn, a, ha, C, hC, haρ, h2⟩ := h.two
    refine ⟨n, hn, a, ha, C + ‖σ‖ * (c * ‖T₁ ^ n‖), by positivity, haρ, fun v hv => ?_⟩
    obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
    have b1 := h2 v (hfix v hv).1
    have b2 : ‖σ (π ((T ^ (m + 1)) v))‖ ≤ ‖σ‖ * (c * (‖T₁ ^ (m + 1)‖ * ‖ι v‖)) := by
      refine (σ.le_opNorm _).trans (mul_le_mul_of_nonneg_left ((hπ _).trans ?_) (norm_nonneg _))
      rw [hι]; exact mul_le_mul_of_nonneg_left ((T₁ ^ (m + 1)).le_opNorm _) hc
    show ‖(T' ^ (m + 1)) v‖ ≤ _
    rw [hpow]
    refine (norm_sub_le _ _).trans ((add_le_add b1 b2).trans (le_of_eq ?_))
    show a * ‖v‖ + C * ‖ι v‖ + _ = a * ‖v‖ + (C + ‖σ‖ * (c * ‖T₁ ^ (m + 1)‖)) * ‖ι v‖
    ring

end Spectral
