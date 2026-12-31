import Mathlib

/-! # The two small forms and the final arithmetic of ONECONE.md (Lemma 2 and Theorem 1) -/

namespace Certificates.Small

/-- First form of Lemma 2, matrix `[[3,−3/2,0],[−3/2,5/2,−7/5],[0,−7/5,6/5]]`. -/
theorem lemma2_first (g J y : ℝ) (h : (g, J, y) ≠ 0) :
    0 < 3 * g ^ 2 - 3 * g * J + 5 / 2 * J ^ 2 - 14 / 5 * J * y + 6 / 5 * y ^ 2 := by
  have e : 3 * g ^ 2 - 3 * g * J + 5 / 2 * J ^ 2 - 14 / 5 * J * y + 6 / 5 * y ^ 2
      = 3 * (g - J / 2) ^ 2 + 7 / 4 * (J - 4 / 5 * y) ^ 2 + 2 / 25 * y ^ 2 := by ring
  rw [e]
  by_contra hn
  have a := sq_nonneg (g - J / 2); have b := sq_nonneg (J - 4 / 5 * y); have c := sq_nonneg y
  have y0 : y = 0 := pow_eq_zero_iff two_ne_zero |>.1 (by linarith)
  have J0 : J - 4 / 5 * y = 0 := pow_eq_zero_iff two_ne_zero |>.1 (by linarith)
  have g0 : g - J / 2 = 0 := pow_eq_zero_iff two_ne_zero |>.1 (by linarith)
  subst y0
  have J1 : J = 0 := by linarith
  have g1 : g = 0 := by linarith
  exact h (by simp [J1, g1])

/-- Second form of Lemma 2, matrix `[[9/2,−4],[−4,18/5]]` in the variables of ONECONE.md 4.3. -/
theorem lemma2_second (J y : ℝ) (h : (J, y) ≠ 0) :
    0 < 3 * J ^ 2 + 4 * (J - y) ^ 2 - (5 / 2 * J ^ 2 + 2 / 5 * y ^ 2) := by
  have e : 3 * J ^ 2 + 4 * (J - y) ^ 2 - (5 / 2 * J ^ 2 + 2 / 5 * y ^ 2)
      = 9 / 2 * (J - 8 / 9 * y) ^ 2 + 2 / 45 * y ^ 2 := by ring
  rw [e]
  by_contra hn
  have a := sq_nonneg (J - 8 / 9 * y); have b := sq_nonneg y
  have y0 : y = 0 := pow_eq_zero_iff two_ne_zero |>.1 (by linarith)
  have J0 : J - 8 / 9 * y = 0 := pow_eq_zero_iff two_ne_zero |>.1 (by linarith)
  subst y0
  exact h (by simp; linarith)

/-- Final arithmetic for `A₀ = 33/2000`, `δ = 9/4`; `ε` bounds `exp(A₀) − 1`. -/
theorem final_arithmetic :
    let A : ℚ := 33 / 2000
    let ε : ℚ := A + A ^ 2 / 2 + A ^ 3 / 6 * (1 + A)
    0 < 3 / 20 - 7 * ε - (1 + 2 * ε) * A / 2 - (1 + 4 / 9) * (1 + ε) * A ∧
    0 < 1 / 5 - ε / 2 - 4 * (1 / 2 + 9 / 4) * (1 + ε) * A ∧
    (36 / 100 : ℚ) ^ 2 / 8 ≤ A := by norm_num

end Certificates.Small
