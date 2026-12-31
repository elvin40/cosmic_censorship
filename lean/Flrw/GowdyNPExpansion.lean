import Flrw.GowdyNPRegion

/-! # The published expansions of Gowdy solutions

`LowExp` is the statement of Proposition 2, (9)–(12), of H. Ringström, Ann. Math. 170 (2009) 1181 (Living Rev. Relativity 13
(2010) 2, Proposition 2, (45)–(48)), in the norms `C⁰` and `C¹`, on a closed interval in the open interval `I` of the source.
`LowExp.bounds` lists the consequences that are used. -/

open Set Filter Topology

namespace Flrw.Gen

/-- `At, Aθ, Bt, Bθ` are the derivatives of `A, B` in `τ` and `θ`. -/
structure Derivs (A B At Aθ Bt Bθ : ℝ → ℝ → ℝ) : Prop where
  A_τ : ∀ τ θ, HasDerivAt (fun τ => A τ θ) (At τ θ) τ
  A_θ : ∀ τ θ, HasDerivAt (fun θ => A τ θ) (Aθ τ θ) θ
  B_τ : ∀ τ θ, HasDerivAt (fun τ => B τ θ) (Bt τ θ) τ
  B_θ : ∀ τ θ, HasDerivAt (fun θ => B τ θ) (Bθ τ θ) θ

/-- **Expansions for `0 < v < 1`**, near the angle `θ₀`. `p = va τ + φ`. A prime denotes `d/dθ`. In the source the error `E` is
`Ξ(τ) e^{-ατ}` with a polynomial `Ξ` and `α > 0`; here only `E → 0` is assumed (`tendsto_poly_exp`). -/
structure LowExp (A B At Aθ Bt Bθ : ℝ → ℝ → ℝ) (θ₀ ρ T : ℝ) (E va φ q r va' φ' q' r' : ℝ → ℝ) : Prop where
  ρ_pos : 0 < ρ
  E_lim : Tendsto E atTop (𝓝 0)
  va_mem : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), 0 < va θ ∧ va θ < 1
  d_va : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), HasDerivAt va (va' θ) θ
  d_φ : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), HasDerivAt φ (φ' θ) θ
  d_q : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), HasDerivAt q (q' θ) θ
  d_r : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), HasDerivAt r (r' θ) θ
  c_va : ContinuousOn va' (Icc (θ₀ - ρ) (θ₀ + ρ))
  c_φ : ContinuousOn φ' (Icc (θ₀ - ρ) (θ₀ + ρ))
  c_q : ContinuousOn q' (Icc (θ₀ - ρ) (θ₀ + ρ))
  c_r : ContinuousOn r' (Icc (θ₀ - ρ) (θ₀ + ρ))
  /-- (9), `C⁰`. -/
  e9 : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), |At τ θ - va θ| ≤ E τ
  /-- (10), `C⁰`. -/
  e10 : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), |A τ θ - (va θ * τ + φ θ)| ≤ E τ
  /-- (10), derivative in `θ`. -/
  e10' : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), |Aθ τ θ - (va' θ * τ + φ' θ)| ≤ E τ
  /-- (11), `C⁰`. -/
  e11 : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), |Real.exp (2 * (va θ * τ + φ θ)) * Bt τ θ - r θ| ≤ E τ
  /-- (12), `C⁰`. -/
  e12 : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ),
    |Real.exp (2 * (va θ * τ + φ θ)) * (B τ θ - q θ) + r θ / (2 * va θ)| ≤ E τ
  /-- (12), derivative in `θ`. -/
  e12' : ∀ τ ≥ T, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ),
    |Real.exp (2 * (va θ * τ + φ θ)) * (2 * (va' θ * τ + φ' θ) * (B τ θ - q θ) + (Bθ τ θ - q' θ)) +
      (r' θ * va θ - r θ * va' θ) / (2 * va θ ^ 2)| ≤ E τ

/-- The error of the source, a polynomial times `e^{-ατ}`, tends to `0`. -/
theorem tendsto_poly_exp (Ξ : Polynomial ℝ) {α : ℝ} (hα : 0 < α) :
    Tendsto (fun τ => Ξ.eval τ * Real.exp (-α * τ)) atTop (𝓝 0) := by
  have h1 := (Polynomial.tendsto_div_exp_atTop (Ξ.comp (Polynomial.C α⁻¹ * Polynomial.X))).comp (tendsto_id.const_mul_atTop hα)
  refine h1.congr fun τ => ?_
  simp only [Function.comp, id, Polynomial.eval_comp, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X]
  rw [← mul_assoc, inv_mul_cancel₀ hα.ne', one_mul, div_eq_mul_inv, ← Real.exp_neg, neg_mul]

theorem exists_bdd {f : ℝ → ℝ} {a b : ℝ} (hf : ContinuousOn f (Icc a b)) : ∃ N, ∀ θ ∈ Icc a b, |f θ| ≤ N :=
  isCompact_Icc.exists_bound_of_continuousOn hf

variable {A B At Aθ Bt Bθ : ℝ → ℝ → ℝ} {θ₀ ρ T : ℝ} {E va φ q r va' φ' q' r' : ℝ → ℝ}

set_option maxHeartbeats 800000 in
/-- **Consequences of the expansions** that are used for the light cones. -/
theorem LowExp.bounds (X : LowExp A B At Aθ Bt Bθ θ₀ ρ T E va φ q r va' φ' q' r') :
    ∃ a₀ a₁ C τ₁ : ℝ, 0 < a₀ ∧ a₀ ≤ a₁ ∧ a₁ < 1 ∧ 0 ≤ C ∧ 0 ≤ τ₁ ∧ (∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), |q' θ| ≤ C) ∧
      ∀ τ ≥ τ₁, ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), a₀ ≤ At τ θ ∧ At τ θ ≤ a₁ ∧ |Real.exp (A τ θ) * Bt τ θ| ≤ C * Real.exp (-a₀ * τ) ∧
        |Aθ τ θ| ≤ C * Real.exp (a₁ * τ) ∧ |Real.exp (A τ θ) * Bθ τ θ| ≤ C * Real.exp (a₁ * τ) ∧
        Real.exp (A τ θ) ≤ C * Real.exp (a₁ * τ) ∧ |Real.exp (A τ θ) * (B τ θ - q θ)| ≤ C * Real.exp (-a₀ * τ) := by
  have hρ := X.ρ_pos
  have hJ : (Icc (θ₀ - ρ) (θ₀ + ρ)).Nonempty := ⟨θ₀, by constructor <;> linarith⟩
  have cv : ContinuousOn va (Icc (θ₀ - ρ) (θ₀ + ρ)) := fun θ h => (X.d_va θ h).continuousAt.continuousWithinAt
  obtain ⟨θm, hm, mle⟩ := isCompact_Icc.exists_isMinOn hJ cv
  obtain ⟨θM, hM, leM⟩ := isCompact_Icc.exists_isMaxOn hJ cv
  obtain ⟨m, hmd⟩ : ∃ m, m = va θm := ⟨_, rfl⟩
  obtain ⟨M, hMd⟩ : ∃ M, M = va θM := ⟨_, rfl⟩
  have hm0 : 0 < m := hmd ▸ (X.va_mem _ hm).1
  have hM1 : M < 1 := hMd ▸ (X.va_mem _ hM).2
  have hva : ∀ θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ), m ≤ va θ ∧ va θ ≤ M := fun θ h => ⟨hmd ▸ mle h, hMd ▸ leM h⟩
  have hmM : m ≤ M := (hva _ hm).1.trans (hva _ hm).2
  obtain ⟨N₁, n1⟩ := exists_bdd X.c_va
  obtain ⟨N₂, n2⟩ := exists_bdd X.c_φ
  obtain ⟨N₃, n3⟩ := exists_bdd X.c_q
  obtain ⟨N₄, n4⟩ := exists_bdd X.c_r
  obtain ⟨N₅, n5⟩ := exists_bdd (f := φ) fun θ h => (X.d_φ θ h).continuousAt.continuousWithinAt
  obtain ⟨N₆, n6⟩ := exists_bdd (f := r) fun θ h => (X.d_r θ h).continuousAt.continuousWithinAt
  have p1 := (abs_nonneg _).trans (n1 _ hm)
  have p2 := (abs_nonneg _).trans (n2 _ hm)
  have p3 := (abs_nonneg _).trans (n3 _ hm)
  have p4 := (abs_nonneg _).trans (n4 _ hm)
  have p5 := (abs_nonneg _).trans (n5 _ hm)
  have p6 := (abs_nonneg _).trans (n6 _ hm)
  obtain ⟨N, hN⟩ : ∃ N, N = N₁ + N₂ + N₃ + N₄ + N₅ + N₆ := ⟨_, rfl⟩
  have hN0 : 0 ≤ N := by rw [hN]; positivity
  set a₀ := m / 2 with ha₀
  set a₁ := (1 + M) / 2 with ha₁
  have ha0 : 0 < a₀ := by positivity
  have ha1 : 0 < a₁ := by rw [ha₁]; linarith
  obtain ⟨τ₂, h2⟩ := eventually_atTop.1 (X.E_lim.eventually (gt_mem_nhds (show 0 < min (min (m / 2) ((1 - M) / 2)) 1 from
    lt_min (lt_min ha0 (by linarith)) one_pos)))
  -- constants
  obtain ⟨R₁, hR₁⟩ : ∃ R₁, R₁ = N / (2 * m) + 1 := ⟨_, rfl⟩
  obtain ⟨R₂, hR₂⟩ : ∃ R₂, R₂ = 2 * N * R₁ + (1 + (N * 1 + N * N) / (2 * m ^ 2)) := ⟨_, rfl⟩
  have hR10 : 0 ≤ R₁ := by rw [hR₁]; positivity
  have hR20 : 0 ≤ R₂ := by rw [hR₂]; positivity
  set G := Real.exp (1 + N) with hG
  have hG0 : 0 < G := Real.exp_pos _
  set D := 1 + 1 / a₁ with hD
  have hD0 : 0 < D := by positivity
  set C := N + G * (N + 1) + (N + 1) * D + G * N + G * R₂ * D + G + G * R₁ with hC
  have hC0 : 0 ≤ C := by positivity
  refine ⟨a₀, a₁, C, max (max τ₂ T) 0, ha0, by rw [ha₀, ha₁]; linarith, by rw [ha₁]; linarith, hC0, le_max_right _ _,
    fun θ h => (n3 θ h).trans ?_, fun τ hτ θ hθ => ?_⟩
  · have : 0 ≤ G * (N + 1) + (N + 1) * D + G * N + G * R₂ * D + G + G * R₁ := by positivity
    linarith
  have hτT : T ≤ τ := ((le_max_right _ _).trans (le_max_left _ _)).trans hτ
  have hτ0 : 0 ≤ τ := (le_max_right _ _).trans hτ
  have hE := h2 τ (((le_max_left _ _).trans (le_max_left _ _)).trans hτ)
  have hE1 : E τ ≤ 1 := hE.le.trans (min_le_right _ _)
  have hE2 : E τ ≤ m / 2 := hE.le.trans ((min_le_left _ _).trans (min_le_left _ _))
  have hE3 : E τ ≤ (1 - M) / 2 := hE.le.trans ((min_le_left _ _).trans (min_le_right _ _))
  obtain ⟨v1, v2⟩ := hva θ hθ
  have x9 := abs_le.1 (X.e9 τ hτT θ hθ)
  have x10 := abs_le.1 (X.e10 τ hτT θ hθ)
  have x10' := abs_le.1 (X.e10' τ hτT θ hθ)
  have x11 := abs_le.1 (X.e11 τ hτT θ hθ)
  have x12 := X.e12 τ hτT θ hθ
  have x12' := X.e12' τ hτT θ hθ
  have k1 : |va' θ| ≤ N := (n1 θ hθ).trans (by linarith)
  have k2 : |φ' θ| ≤ N := (n2 θ hθ).trans (by linarith)
  have k3 : |q' θ| ≤ N := (n3 θ hθ).trans (by linarith)
  have k4 : |r' θ| ≤ N := (n4 θ hθ).trans (by linarith)
  have k5 : |φ θ| ≤ N := (n5 θ hθ).trans (by linarith)
  have k6 : |r θ| ≤ N := (n6 θ hθ).trans (by linarith)
  set p := va θ * τ + φ θ with hp
  have k5' := abs_le.1 k5
  have pl : m * τ - N ≤ p := by have := mul_le_mul_of_nonneg_right v1 hτ0; linarith
  have pu : p ≤ M * τ + N := by have := mul_le_mul_of_nonneg_right v2 hτ0; linarith
  have hva0 : 0 < va θ := hm0.trans_le v1
  -- the exponentials
  have eA : Real.exp (A τ θ) ≤ G * Real.exp (a₁ * τ) := by
    rw [hG, ← Real.exp_add]
    have : M * τ ≤ a₁ * τ := mul_le_mul_of_nonneg_right (by rw [ha₁]; linarith) hτ0
    exact Real.exp_le_exp.2 (by linarith [x10.2])
  have eB : Real.exp (A τ θ) * Real.exp (-(2 * p)) ≤ G * Real.exp (-a₀ * τ) := by
    rw [hG, ← Real.exp_add, ← Real.exp_add]
    have : a₀ * τ ≤ m * τ := mul_le_mul_of_nonneg_right (by rw [ha₀]; linarith) hτ0
    exact Real.exp_le_exp.2 (by linarith [x10.2])
  have one : Real.exp (-(2 * p)) * Real.exp (2 * p) = 1 := by rw [← Real.exp_add]; simp
  have conv : ∀ {x y : ℝ}, |Real.exp (2 * p) * x| ≤ y → |Real.exp (A τ θ) * x| ≤ G * y * Real.exp (-a₀ * τ) := fun {x y} h => by
    have e : Real.exp (A τ θ) * x = Real.exp (A τ θ) * Real.exp (-(2 * p)) * (Real.exp (2 * p) * x) := by
      rw [mul_assoc, ← mul_assoc (Real.exp (-(2 * p))), one, one_mul]
    rw [e, abs_mul, abs_of_pos (mul_pos (Real.exp_pos _) (Real.exp_pos _))]
    calc _ ≤ G * Real.exp (-a₀ * τ) * y := mul_le_mul eB h (abs_nonneg _) (by positivity)
      _ = _ := by ring
  have lin : 1 + τ ≤ D * Real.exp (a₁ * τ) := by
    have h1 : 1 ≤ Real.exp (a₁ * τ) := Real.one_le_exp (by positivity)
    have h3 : τ ≤ 1 / a₁ * Real.exp (a₁ * τ) := by
      rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ ha1]
      linarith [Real.add_one_le_exp (a₁ * τ)]
    rw [hD, add_mul]; linarith
  have pθ : |va' θ * τ + φ' θ| ≤ N * (1 + τ) := by
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_of_nonneg hτ0]
    have := mul_le_mul_of_nonneg_right k1 hτ0
    linarith
  have y12 : |Real.exp (2 * p) * (B τ θ - q θ)| ≤ R₁ := by
    have h1 : |r θ / (2 * va θ)| ≤ N / (2 * m) := by
      rw [abs_div, abs_of_pos (by positivity : 0 < 2 * va θ)]
      exact div_le_div₀ hN0 k6 (by positivity) (by linarith)
    have h3 := abs_sub (Real.exp (2 * p) * (B τ θ - q θ) + r θ / (2 * va θ)) (r θ / (2 * va θ))
    rw [add_sub_cancel_right] at h3
    rw [hR₁]; linarith
  have y12' : |Real.exp (2 * p) * (Bθ τ θ - q' θ)| ≤ R₂ * (1 + τ) := by
    have h1 : |(r' θ * va θ - r θ * va' θ) / (2 * va θ ^ 2)| ≤ (N * 1 + N * N) / (2 * m ^ 2) := by
      rw [abs_div, abs_of_pos (by positivity : 0 < 2 * va θ ^ 2)]
      refine div_le_div₀ (by positivity) ?_ (by positivity) (by have := pow_le_pow_left₀ hm0.le v1 2; linarith)
      refine (abs_sub _ _).trans ?_
      rw [abs_mul, abs_mul]
      refine add_le_add (mul_le_mul k4 ?_ (abs_nonneg _) hN0) (mul_le_mul k6 k1 (abs_nonneg _) hN0)
      rw [abs_of_pos hva0]; linarith
    have h3 : |2 * (va' θ * τ + φ' θ) * (Real.exp (2 * p) * (B τ θ - q θ))| ≤ 2 * (N * (1 + τ)) * R₁ := by
      rw [abs_mul, abs_mul, abs_of_pos two_pos]
      exact mul_le_mul (mul_le_mul_of_nonneg_left pθ zero_le_two) y12 (abs_nonneg _) (by positivity)
    have e : Real.exp (2 * p) * (Bθ τ θ - q' θ) =
        (Real.exp (2 * p) * (2 * (va' θ * τ + φ' θ) * (B τ θ - q θ) + (Bθ τ θ - q' θ)) +
          (r' θ * va θ - r θ * va' θ) / (2 * va θ ^ 2)) - (r' θ * va θ - r θ * va' θ) / (2 * va θ ^ 2) -
          2 * (va' θ * τ + φ' θ) * (Real.exp (2 * p) * (B τ θ - q θ)) := by ring
    rw [e]
    refine (abs_sub _ _).trans ((add_le_add (abs_sub _ _) h3).trans ?_)
    have h4 : 0 ≤ (1 + (N * 1 + N * N) / (2 * m ^ 2)) * τ := by positivity
    rw [hR₂]
    linarith
  have ex0 := Real.exp_pos (a₁ * τ)
  have ey0 := Real.exp_pos (-a₀ * τ)
  have up : ∀ {x y z : ℝ}, 0 ≤ z → x ≤ y * z → y ≤ C → x ≤ C * z := fun hz h1 h3 => h1.trans (mul_le_mul_of_nonneg_right h3 hz)
  have t1 : 0 ≤ G * (N + 1) := by positivity
  have t2 : 0 ≤ (N + 1) * D := by positivity
  have t3 : 0 ≤ G * N := by positivity
  have t4 : 0 ≤ G * R₂ * D := by positivity
  have t5 : 0 ≤ G * R₁ := by positivity
  refine ⟨by rw [ha₀]; linarith [x9.1], by rw [ha₁]; linarith [x9.2], ?_, ?_, ?_, ?_, ?_⟩
  · refine up ey0.le (conv (y := N + 1) ?_) (by linarith)
    have := abs_le.1 k6
    rw [abs_le]; constructor <;> linarith [x11.1, x11.2, this.1, this.2]
  · refine up ex0.le (y := (N + 1) * D) ?_ (by linarith)
    have h1 := abs_le.1 pθ
    have h3 : |Aθ τ θ| ≤ (N + 1) * (1 + τ) := by rw [abs_le]; constructor <;> linarith [x10'.1, x10'.2, h1.1, h1.2]
    refine h3.trans ?_
    rw [mul_assoc]; exact mul_le_mul_of_nonneg_left lin (by positivity)
  · refine up ex0.le (y := G * N + G * R₂ * D) ?_ (by linarith)
    have e : Real.exp (A τ θ) * Bθ τ θ = Real.exp (A τ θ) * q' θ + Real.exp (A τ θ) * (Bθ τ θ - q' θ) := by ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    have h1 : |Real.exp (A τ θ) * q' θ| ≤ G * Real.exp (a₁ * τ) * N := by
      rw [abs_mul, abs_of_pos (Real.exp_pos _)]; exact mul_le_mul eA k3 (abs_nonneg _) (by positivity)
    have h3 : G * (R₂ * (1 + τ)) * Real.exp (-a₀ * τ) ≤ G * R₂ * D * Real.exp (a₁ * τ) := by
      have h4 : Real.exp (-a₀ * τ) ≤ 1 := Real.exp_le_one_iff.2 (by nlinarith)
      calc _ ≤ G * (R₂ * (1 + τ)) * 1 := mul_le_mul_of_nonneg_left h4 (by positivity)
        _ = G * R₂ * (1 + τ) := by ring
        _ ≤ G * R₂ * (D * Real.exp (a₁ * τ)) := mul_le_mul_of_nonneg_left lin (by positivity)
        _ = _ := by ring
    have h5 := conv y12'
    linarith
  · exact up ex0.le eA (by linarith)
  · exact up ey0.le (conv y12) (by linarith)

end Flrw.Gen
