import Flrw.PerturbedAngle

/-! # The light cones of polarized Gowdy metrics

`coneBd_gowdy`: the bounds `GowdyAsym` with constants that do not depend on the angle give `ConeBd`, for each velocity. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The coefficients of the light cones: `√(g_xx/g_θθ)` and `√(g_yy/g_θθ)`. -/
noncomputable def gr (P lam : ℝ → ℝ → ℝ) : Fin 3 → ℝ → ℝ → ℝ :=
  ![fun _ _ => 1, fun t θ => Real.exp (3 / 4 * Real.log t + P t θ / 2 + lam t θ / 4),
    fun t θ => Real.exp (3 / 4 * Real.log t - P t θ / 2 + lam t θ / 4)]

theorem abs_log_le {t : ℝ} (h0 : 0 < t) (h1 : t ≤ 1) : |Real.log t| ≤ 2 * t ^ (-(1 / 2) : ℝ) := by
  have h2 : 0 < t ^ (-(1 / 2) : ℝ) := Real.rpow_pos_of_pos h0 _
  have h3 := Real.log_le_sub_one_of_pos h2
  rw [Real.log_rpow h0] at h3
  rw [abs_of_nonpos (Real.log_nonpos h0.le h1)]; linarith

/-- **`ConeBd` for polarized Gowdy metrics**, for each velocity. -/
theorem coneBd_gowdy {P lam : ℝ → ℝ → ℝ} {T ρ B k : ℝ} {v : ℝ → ℝ} (hT : 0 < T) (hρ : 0 < ρ) (hB : 0 ≤ B) (hk : 0 ≤ k)
    (h : ∀ θ₀, GowdyAsym P lam θ₀ T ρ B k v) : ∃ T' > 0, ∃ L, ConeBd (gowdy P lam) T' (Real.exp B) L (gr P lam) := by
  set L := 2 * (k * (B + 2)) + 1 with hLd
  have hkB : 0 ≤ k * (B + 2) := by positivity
  have hL : 0 < L := by positivity
  set T' := min (min T 1) (min (ρ / 7) ((1 / (3 * L)) ^ 2)) with hT'd
  have hT' : 0 < T' := by positivity
  have a1 : T' ≤ T := (min_le_left _ _).trans (min_le_left _ _)
  have a2 : T' ≤ 1 := (min_le_left _ _).trans (min_le_right _ _)
  have a3 : T' ≤ ρ / 7 := (min_le_right _ _).trans (min_le_left _ _)
  have a4 : T' ≤ (1 / (3 * L)) ^ 2 := (min_le_right _ _).trans (min_le_right _ _)
  have sq : ∀ t, 0 ≤ t → t ≤ T' → t ^ (1 / 2 : ℝ) ≤ 1 / (3 * L) := fun t h0 ht => by
    rw [← Real.sqrt_eq_rpow]
    exact (Real.sqrt_le_sqrt (ht.trans a4)).trans (Real.sqrt_sq (by positivity)).le
  have self : ∀ θ : ℝ, |θ - θ| < ρ := fun θ => by simpa using hρ
  -- the exponents
  have lower : ∀ s : ℝ, s = 1 ∨ s = -1 → ∀ t θ, 0 < t → t ≤ T' →
      t ≤ Real.exp B * Real.exp (3 / 4 * Real.log t + s * P t θ / 2 + lam t θ / 4) := fun s hs t θ h0 ht => by
    have e1 := abs_le.1 ((h θ).P_bdd t θ h0 (ht.trans a1) (self θ))
    have e2 := abs_le.1 ((h θ).lam_bdd t θ h0 (ht.trans a1) (self θ))
    have e3 := Real.log_nonpos h0.le (ht.trans a2)
    have e4 : 0 ≤ -(Real.log t) * (v θ + s) ^ 2 := mul_nonneg (by linarith) (sq_nonneg _)
    rw [← Real.exp_add]
    conv_lhs => rw [← Real.exp_log h0]
    refine Real.exp_le_exp.2 ?_
    rcases hs with rfl | rfl <;> nlinarith
  have var : ∀ s : ℝ, s = 1 ∨ s = -1 → ∀ t θ θ', 0 < t → t ≤ T' → |θ' - θ| ≤ 6 * t →
      Real.exp (3 / 4 * Real.log t + s * P t θ' / 2 + lam t θ' / 4) ≤ (1 + L * t ^ (-(1 / 2) : ℝ) * |θ' - θ|) *
        Real.exp (3 / 4 * Real.log t + s * P t θ / 2 + lam t θ / 4) := fun s hs t θ θ' h0 ht hd => by
    have hρ' : |θ' - θ| < ρ := hd.trans_lt (by linarith)
    have e1 := abs_le.1 ((h θ).P_lip t θ θ' h0 (ht.trans a1) (self θ) hρ')
    have e2 := abs_le.1 ((h θ).lam_lip t θ θ' h0 (ht.trans a1) (self θ) hρ')
    have e3 := (h θ).v_lip θ θ' (self θ) hρ'
    have e4 := (h θ).v_bdd θ (self θ)
    have e5 := (h θ).v_bdd θ' hρ'
    have e6 := abs_log_le h0 (ht.trans a2)
    have hq : 0 < t ^ (-(1 / 2) : ℝ) := Real.rpow_pos_of_pos h0 _
    have hq1 : 1 ≤ t ^ (-(1 / 2) : ℝ) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0 (ht.trans a2) (by norm_num)
    set q := t ^ (-(1 / 2) : ℝ)
    set Δ := |θ' - θ|
    have hΔ : 0 ≤ Δ := abs_nonneg _
    -- the change of the exponent
    have f1 : |s * (v θ' - v θ) / 2 + (v θ' ^ 2 - v θ ^ 2) / 4| ≤ (B + 1) / 2 * (k * Δ) := by
      have g1 : s * (v θ' - v θ) / 2 + (v θ' ^ 2 - v θ ^ 2) / 4 = (v θ' - v θ) * (s / 2 + (v θ' + v θ) / 4) := by ring
      have g2 : |s / 2 + (v θ' + v θ) / 4| ≤ (B + 1) / 2 := by
        have := abs_le.1 e4; have := abs_le.1 e5
        rcases hs with rfl | rfl <;> rw [abs_le] <;> constructor <;> linarith
      rw [g1, abs_mul, mul_comm]
      exact mul_le_mul g2 e3 (abs_nonneg _) (by linarith)
    have f2 : |Real.log t * (s * (v θ' - v θ) / 2 + (v θ' ^ 2 - v θ ^ 2) / 4)| ≤ 2 * q * ((B + 1) / 2 * (k * Δ)) := by
      rw [abs_mul]; exact mul_le_mul e6 f1 (abs_nonneg _) (by positivity)
    set x := q * Δ * (k * (B + 2)) with hx
    have hx0 : 0 ≤ x := by positivity
    have hkΔ : 0 ≤ k * Δ := by positivity
    have f3 : 3 / 4 * Real.log t + s * P t θ' / 2 + lam t θ' / 4 ≤
        x + (3 / 4 * Real.log t + s * P t θ / 2 + lam t θ / 4) := by
      have g1 := (abs_le.1 f2).1
      have g2 : k * Δ ≤ q * (k * Δ) := le_mul_of_one_le_left hkΔ hq1
      have g3 : x = 2 * q * ((B + 1) / 2 * (k * Δ)) + q * (k * Δ) := by rw [hx]; ring
      rcases hs with rfl | rfl <;> nlinarith [e1.1, e1.2, e2.1, e2.2]
    have f4 : x ≤ 1 := by
      have g1 : q * t = t ^ (1 / 2 : ℝ) := by
        rw [← Real.rpow_add_one h0.ne']; norm_num
      have g2 := sq t h0.le ht
      have g3 : q * Δ ≤ 6 * (1 / (3 * L)) := by
        calc q * Δ ≤ q * (6 * t) := mul_le_mul_of_nonneg_left hd hq.le
          _ = 6 * (q * t) := by ring
          _ ≤ _ := by rw [g1]; linarith
      calc x ≤ 6 * (1 / (3 * L)) * (k * (B + 2)) := mul_le_mul_of_nonneg_right g3 hkB
        _ = 2 * (k * (B + 2)) / L := by field_simp; ring
        _ ≤ 1 := (div_le_one hL).2 (by rw [hLd]; linarith)
    have f5 : Real.exp x ≤ 1 + L * q * Δ := by
      have g1 := Real.abs_exp_sub_one_le (x := x) (by rwa [abs_of_nonneg hx0])
      rw [abs_of_nonneg hx0] at g1
      have g2 := (abs_le.1 g1).2
      have g3 : L * q * Δ = 2 * x + q * Δ := by rw [hx, hLd]; ring
      have g4 : 0 ≤ q * Δ := by positivity
      linarith
    calc _ ≤ Real.exp (x + (3 / 4 * Real.log t + s * P t θ / 2 + lam t θ / 4)) := Real.exp_le_exp.2 f3
      _ = Real.exp x * _ := Real.exp_add _ _
      _ ≤ _ := mul_le_mul_of_nonneg_right f5 (Real.exp_pos _).le
  have hB1 : 1 ≤ Real.exp B := Real.one_le_exp hB
  have m1 : ∀ x y z : ℝ, x + 1 * y / 2 + z = x + y / 2 + z := fun x y z => by ring
  have m2 : ∀ x y z : ℝ, x + -1 * y / 2 + z = x - y / 2 + z := fun x y z => by ring
  refine ⟨T', hT', L, {
    C_nonneg := (Real.exp_pos _).le, L_pos := hL, T_pos := hT', T_le := a2
    small := by
      have := mul_le_mul_of_nonneg_left (sq T' hT'.le le_rfl) hL.le
      refine this.trans ?_
      rw [show L * (1 / (3 * L)) = 1 / 3 by field_simp]; norm_num
    fut := fun z w h0 _ => ?_
    r_zero := fun _ _ => rfl
    speed := fun t θ j h0 ht => ?_
    r_pos := fun t θ j => ?_
    var := fun t θ θ' j h0 ht hd => ?_ }⟩
  · have hN : 0 < z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)) :=
      mul_pos (Real.rpow_pos_of_pos h0 _) (Real.exp_pos _)
    have g1 : z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2) = z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)) *
        Real.exp (3 / 4 * Real.log (z 0) + P (z 0) (z 1) / 2 + lam (z 0) (z 1) / 4) := by
      rw [Real.rpow_def_of_pos h0, Real.rpow_def_of_pos h0, ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]; congr 1; ring
    have g2 : z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2)) = z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)) *
        Real.exp (3 / 4 * Real.log (z 0) - P (z 0) (z 1) / 2 + lam (z 0) (z 1) / 4) := by
      rw [Real.rpow_def_of_pos h0, Real.rpow_def_of_pos h0, ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]; congr 1; ring
    rw [gowdy, futAt_dmet]
    refine and_congr_right fun _ => ?_
    simp only [Fin.sum_univ_three, gr, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons]
    rw [g1, g2]
    set N := z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))
    have hN2 : 0 < N ^ 2 := by positivity
    rw [show ∀ a b w₁ w₂ w₃ : ℝ, (N * w₁) ^ 2 + (N * a * w₂) ^ 2 + (N * b * w₃) ^ 2 =
      N ^ 2 * ((1 * w₁) ^ 2 + (a * w₂) ^ 2 + (b * w₃) ^ 2) from fun a b w₁ w₂ w₃ => by ring, mul_pow N (w 0)]
    exact mul_lt_mul_iff_right₀ hN2
  · fin_cases j
    · change t ≤ Real.exp B * 1; linarith
    · have := lower 1 (.inl rfl) t θ h0 ht; rwa [m1] at this
    · have := lower (-1) (.inr rfl) t θ h0 ht; rwa [m2] at this
  · fin_cases j
    exacts [one_pos, Real.exp_pos _, Real.exp_pos _]
  · fin_cases j
    · change (1 : ℝ) ≤ _ * 1
      have : 0 ≤ L * t ^ (-(1 / 2) : ℝ) * |θ' - θ| :=
        mul_nonneg (mul_nonneg hL.le (Real.rpow_nonneg h0.le _)) (abs_nonneg _)
      linarith
    · have := var 1 (.inl rfl) t θ θ' h0 ht hd; rwa [m1, m1] at this
    · have := var (-1) (.inr rfl) t θ θ' h0 ht hd; rwa [m2, m2] at this

end Flrw.Gen
