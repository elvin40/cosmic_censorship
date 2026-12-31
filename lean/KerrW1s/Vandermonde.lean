import Mathlib

/-!
# Step 7 of VERIFY.md Section 3.4, algebraic part: Vandermonde extraction

A Taylor coefficient of a function is bounded by its values at the `N` equally spaced nodes
`0, l, ..., (N-1) l` plus the Taylor remainder.
-/

namespace KerrW1s

open Matrix Finset Set

/-- The Vandermonde matrix `(j^k)`, `0 ≤ j, k ≤ N-1`. -/
noncomputable def vander (N : ℕ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.vandermonde (fun j : Fin N => (j : ℝ))

/-- The `l¹` norm of row `k` of the inverse of the Vandermonde matrix `(j^k)`.
The constant `v_N` of VERIFY.md is `vN N 2`. -/
noncomputable def vN (N : ℕ) (k : Fin N) : ℝ := ∑ j, |(vander N)⁻¹ k j|

theorem vN_nonneg (N : ℕ) (k : Fin N) : 0 ≤ vN N k :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem vander_inv_mul (N : ℕ) : (vander N)⁻¹ * vander N = 1 := by
  have h : (vander N).det ≠ 0 := by
    unfold vander
    exact Matrix.det_vandermonde_ne_zero_iff.mpr (Nat.cast_injective.comp Fin.val_injective)
  exact Matrix.nonsing_inv_mul _ (isUnit_iff_ne_zero.mpr h)

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- **Vandermonde extraction (VERIFY.md 3.4, Step 7).**

`h j` is the value at the node `j l` (in the application `H(j l) - Id`), `C i` are the Taylor
coefficients, `rem j` is the remainder at the node. If `‖h j‖ ≤ m` and `‖rem j‖ ≤ ρ` for all
nodes, then `‖C k‖ ≤ v_{N,k} l^{-k} (m + ρ)`. -/
theorem vandermonde_extract {N : ℕ} (k : Fin N) (C h rem : Fin N → V) {l m ρ : ℝ} (hl : 0 < l)
    (hexp : ∀ j : Fin N, h j = ∑ i : Fin N, (((j : ℕ) : ℝ) * l) ^ (i : ℕ) • C i + rem j)
    (hh : ∀ j, ‖h j‖ ≤ m) (hrem : ∀ j, ‖rem j‖ ≤ ρ) :
    ‖C k‖ ≤ vN N k * (l ^ (k : ℕ))⁻¹ * (m + ρ) := by
  obtain ⟨W, hW⟩ : ∃ W, W = (vander N)⁻¹ := ⟨_, rfl⟩
  have hWV : ∀ i : Fin N, ∑ j, W k j * ((j : ℕ) : ℝ) ^ (i : ℕ) = if k = i then 1 else 0 := by
    intro i
    have := congrFun (congrFun (vander_inv_mul N) k) i
    rw [← hW, Matrix.mul_apply, Matrix.one_apply] at this
    simpa [vander, Matrix.vandermonde_apply] using this
  have key : l ^ (k : ℕ) • C k = ∑ j, W k j • (h j - rem j) := by
    have h1 : ∀ j, h j - rem j = ∑ i : Fin N, (((j : ℕ) : ℝ) * l) ^ (i : ℕ) • C i := by
      intro j; rw [hexp j]; abel
    simp_rw [h1, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    have h2 : ∀ i : Fin N, ∑ j, (W k j * (((j : ℕ) : ℝ) * l) ^ (i : ℕ)) • C i
        = ((if k = i then 1 else 0) * l ^ (i : ℕ)) • C i := by
      intro i
      rw [← Finset.sum_smul, ← hWV i, Finset.sum_mul]
      congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [mul_pow]; ring
    simp_rw [h2]
    simp
  have hnorm : ‖∑ j, W k j • (h j - rem j)‖ ≤ vN N k * (m + ρ) := by
    unfold vN
    rw [← hW, Finset.sum_mul]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    rw [norm_smul, Real.norm_eq_abs]
    exact mul_le_mul_of_nonneg_left
      ((norm_sub_le _ _).trans (add_le_add (hh j) (hrem j))) (abs_nonneg _)
  have hlk : 0 < l ^ (k : ℕ) := pow_pos hl _
  have : l ^ (k : ℕ) * ‖C k‖ ≤ vN N k * (m + ρ) := by
    rw [← key, norm_smul, Real.norm_eq_abs, abs_of_pos hlk] at hnorm
    exact hnorm
  calc ‖C k‖ = (l ^ (k : ℕ))⁻¹ * (l ^ (k : ℕ) * ‖C k‖) := by field_simp
    _ ≤ (l ^ (k : ℕ))⁻¹ * (vN N k * (m + ρ)) :=
        mul_le_mul_of_nonneg_left this (inv_nonneg.mpr hlk.le)
    _ = vN N k * (l ^ (k : ℕ))⁻¹ * (m + ρ) := by ring

/-- **Vandermonde extraction with the Taylor remainder (VERIFY.md 3.4, Step 7).**

`H` is `C^{n+1}` on `[0, n l]` (so `N = n + 1` nodes), its derivative of order `n+1` is bounded
by `D` there, and `‖H(j l) - c‖ ≤ m` at all nodes, for a fixed `c` (`c = Id` in the
application). Then the Taylor coefficient of order `k ≥ 1` at `0` satisfies
`‖H^{(k)}(0)/k!‖ ≤ v_{N,k} l^{-k} (m + D ((n+1) l)^{n+1})`. -/
theorem taylor_coeff_bound {n : ℕ} (H : ℝ → V) (c : V) {l D m : ℝ} (hl : 0 < l)
    (hH : ContDiffOn ℝ (n + 1) H (Icc 0 (n * l)))
    (hD : ∀ x ∈ Icc (0:ℝ) (n * l), ‖iteratedDerivWithin (n + 1) H (Icc 0 (n * l)) x‖ ≤ D)
    (hm : ∀ j : Fin (n + 1), ‖H (((j : ℕ) : ℝ) * l) - c‖ ≤ m)
    (k : Fin (n + 1)) (hk : (k : ℕ) ≠ 0) :
    ‖((Nat.factorial k : ℝ))⁻¹ • iteratedDerivWithin k H (Icc 0 (n * l)) 0‖
      ≤ vN (n + 1) k * (l ^ (k : ℕ))⁻¹ * (m + D * (((n : ℝ) + 1) * l) ^ (n + 1)) := by
  have hb : (0:ℝ) ≤ n * l := by positivity
  set S := Icc (0:ℝ) (n * l) with hS
  -- Taylor coefficients, with the constant `c` removed from the coefficient of order 0
  let C : Fin (n + 1) → V := fun i =>
    ((Nat.factorial i : ℝ))⁻¹ • iteratedDerivWithin i H S 0 - if (i : ℕ) = 0 then c else 0
  let rem : Fin (n + 1) → V := fun j =>
    H (((j : ℕ) : ℝ) * l) - taylorWithinEval H n S 0 (((j : ℕ) : ℝ) * l)
  have hD0 : 0 ≤ D := (norm_nonneg _).trans (hD 0 (left_mem_Icc.mpr hb))
  have hnode : ∀ j : Fin (n + 1), ((j : ℕ) : ℝ) * l ∈ S := by
    intro j
    refine ⟨by positivity, mul_le_mul_of_nonneg_right ?_ hl.le⟩
    exact_mod_cast Nat.lt_succ_iff.mp j.2
  have hrem : ∀ j, ‖rem j‖ ≤ D * (((n : ℝ) + 1) * l) ^ (n + 1) := by
    intro j
    have h1 := taylor_mean_remainder_bound hH (hnode j) hD
    refine h1.trans ?_
    rw [sub_zero, mul_div_assoc]
    refine mul_le_mul_of_nonneg_left ?_ hD0
    have h2 : (((j : ℕ) : ℝ) * l) ^ (n + 1) ≤ (((n : ℝ) + 1) * l) ^ (n + 1) := by
      refine pow_le_pow_left₀ (by positivity) ?_ _
      refine mul_le_mul_of_nonneg_right ?_ hl.le
      have : ((j : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.lt_succ_iff.mp j.2
      linarith
    have h3 : (1:ℝ) ≤ (Nat.factorial n : ℝ) := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (Nat.factorial_ne_zero n)
    calc (((j : ℕ) : ℝ) * l) ^ (n + 1) / (Nat.factorial n : ℝ)
        ≤ (((j : ℕ) : ℝ) * l) ^ (n + 1) / 1 :=
          div_le_div_of_nonneg_left (by positivity) one_pos h3
      _ ≤ _ := by rw [div_one]; exact h2
  have hexp : ∀ j : Fin (n + 1), H (((j : ℕ) : ℝ) * l) - c
      = ∑ i : Fin (n + 1), (((j : ℕ) : ℝ) * l) ^ (i : ℕ) • C i + rem j := by
    intro j
    have ht : taylorWithinEval H n S 0 (((j : ℕ) : ℝ) * l)
        = ∑ i : Fin (n + 1), (((j : ℕ) : ℝ) * l) ^ (i : ℕ) •
            ((Nat.factorial i : ℝ))⁻¹ • iteratedDerivWithin i H S 0 := by
      rw [taylor_within_apply, Finset.sum_range]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [sub_zero, smul_smul, mul_comm]
    have hc : ∑ i : Fin (n + 1), (((j : ℕ) : ℝ) * l) ^ (i : ℕ) •
        (if (i : ℕ) = 0 then c else 0) = c := by
      rw [Finset.sum_eq_single (0 : Fin (n + 1))]
      · simp
      · intro i _ hi
        have : (i : ℕ) ≠ 0 := fun h => hi (Fin.ext h)
        simp [this]
      · simp
    simp only [C, rem, smul_sub, Finset.sum_sub_distrib]
    rw [hc, ← ht]; abel
  have := vandermonde_extract k C (fun j => H (((j : ℕ) : ℝ) * l) - c) rem hl hexp hm hrem
  have hk' : k ≠ 0 := fun h => hk (by simp [h])
  simpa [C, hk, hk'] using this

end KerrW1s
