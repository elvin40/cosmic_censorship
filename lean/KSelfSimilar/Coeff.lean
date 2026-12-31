/-
Algebraic core of the error in Singh–Zheng, arXiv:2605.16095, Proposition 5.38.

Series in powers of (-z) at the cone z = 0.  `lam` is lambda_0 = dr°/dz(0), q_k = 1 - k^2.
`a1`, `A1` are the printed formulas (5.44), (5.45): the first-order coefficients of a solution
without ingoing part, in terms of its zeroth-order coefficients (a0, A0).
The translation solution is (0, r°) = (0, 1 - lam * (-z) + ...).
The scaling solution is (r°, r° φ°) = (1 - lam * (-z) + ..., -(lam / k) * (-z) + ...).
-/
import Mathlib

namespace KSelfSimilar

/-- Printed (5.44). -/
noncomputable def a1 (k lam sig a0 A0 : ℝ) : ℝ :=
  -(k ^ 2 * sig + k ^ 2 * (2 + k ^ 2)) * (lam / (sig - k ^ 2)) * a0
    - 2 * k * lam * (1 + k ^ 2) / (sig - k ^ 2) * A0

/-- Printed (5.45), with q_k = 1 - k^2. -/
noncomputable def A1 (k lam sig a0 A0 : ℝ) : ℝ :=
  lam * (k ^ 2 * A0 + k ^ 3 * a0) / ((sig - k ^ 2) * ((1 - k ^ 2) + sig)) * (sig + (2 + k ^ 2))

theorem a1_at_neg_one (k lam a0 A0 : ℝ) :
    a1 k lam (-1) a0 A0 = k ^ 2 * lam * a0 + 2 * k * lam * A0 := by
  have h : (-1 : ℝ) - k ^ 2 ≠ 0 := by
    intro h
    have := sq_nonneg k
    linarith
  unfold a1
  field_simp
  ring

theorem A1_at_neg_one (k lam a0 A0 : ℝ) (hk : k ≠ 0) :
    A1 k lam (-1) a0 A0 = lam * (A0 + k * a0) := by
  have h : (-1 : ℝ) - k ^ 2 ≠ 0 := by
    intro h
    have := sq_nonneg k
    linarith
  have h2 : (1 - k ^ 2) + (-1 : ℝ) ≠ 0 := by
    intro h2
    have h3 : k ^ 2 = 0 := by linarith
    exact hk (pow_eq_zero_iff (two_ne_zero) |>.mp h3)
  unfold A1
  field_simp
  ring

/-- The translation solution, coefficients (0, 1) and (0, -lam), is not a multiple of the outgoing
solution Ψ_out at σ = -1, coefficients (0, A0) and (a1, A1) with any A0. This is the step
"(0, r°) is a multiple of Ψ_out,-1" in the proof of Proposition 5.38. -/
theorem translation_not_multiple_of_out (k lam A0 : ℝ) (hk : k ≠ 0) (hl : lam ≠ 0) :
    ¬ ∃ m : ℝ, (1 : ℝ) = m * A0 ∧ (0 : ℝ) = m * a1 k lam (-1) 0 A0
      ∧ -lam = m * A1 k lam (-1) 0 A0 := by
  rintro ⟨m, h1, h2, -⟩
  rw [a1_at_neg_one] at h2
  have hm : m ≠ 0 := by
    rintro rfl
    simp at h1
  have hA : A0 ≠ 0 := by
    rintro rfl
    simp at h1
  have h3 : m * (2 * k * lam * A0) = 0 := by linarith
  have h4 : m * (2 * k * lam * A0) ≠ 0 :=
    mul_ne_zero hm (mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hk) hl) hA)
  exact h4 h3

/-- Conversely Ψ_out at σ = -1 is not a multiple of the translation solution. -/
theorem out_not_multiple_of_translation (k lam A0 : ℝ) (hk : k ≠ 0) (hl : lam ≠ 0) (hA : A0 ≠ 0) :
    ¬ ∃ m : ℝ, A0 = m * 1 ∧ a1 k lam (-1) 0 A0 = m * 0 := by
  rintro ⟨m, -, h2⟩
  rw [a1_at_neg_one] at h2
  have h4 : 2 * k * lam * A0 ≠ 0 :=
    mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hk) hl) hA
  apply h4
  linarith

/-- Among the combinations a * translation + b * scaling (zeroth-order coefficients (b, a),
first-order coefficients (-lam * b, -lam * a - lam * b / k)), the first-order outgoing relations
(5.44), (5.45) at σ = -1 hold exactly on the line 2 k a = -(1 + k^2) b. -/
theorem first_order_outgoing_iff (k lam a b : ℝ) (hk : k ≠ 0) (hl : lam ≠ 0) :
    (-lam * b = a1 k lam (-1) b a ∧ -lam * a - lam * b / k = A1 k lam (-1) b a)
      ↔ 2 * k * a = -(1 + k ^ 2) * b := by
  rw [a1_at_neg_one, A1_at_neg_one k lam b a hk]
  constructor
  · rintro ⟨h1, -⟩
    have h : lam * (2 * k * a + (1 + k ^ 2) * b) = 0 := by linarith
    rcases mul_eq_zero.mp h with h | h
    · exact absurd h hl
    · linarith
  · intro h
    refine ⟨by linear_combination (-lam) * h, ?_⟩
    have e : -lam * a - lam * b / k = (-lam * a * k - lam * b) / k := by
      field_simp
    rw [e, div_eq_iff hk]
    linear_combination (-lam) * h

end KSelfSimilar
