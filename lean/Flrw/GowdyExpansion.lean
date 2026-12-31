import Flrw.PerturbedGowdyDense

/-! # From the published expansion to the Lean hypotheses

`PolExpansion` is the statement of H. Ringström, Living Rev. Relativity 13 (2010) 2, eqs. (30), (31), (35), with
`τ = -ln t`: `P = v τ + φ + u`, `P_τ = v + w`, and `u`, `u_θ`, `w` are `O(τ e^{-2τ})`, uniformly in `θ`; `v`, `φ` are `C¹` and
periodic; `λ_τ = P_τ² + e^{-2τ} P_θ²`, `λ_θ = 2 P_θ P_τ`. `gowdyAsym_of_expansion` derives `GowdyAsym`.
The wave equation (29) is not used, and the expansion is not proved here. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- See the text above. `Pt`, `Pθ` are the derivatives of `P` in `τ` and `θ`. -/
structure PolExpansion (P lam Pt Pθ : ℝ → ℝ → ℝ) (v φ : ℝ → ℝ) (Λ τ₀ C : ℝ) : Prop where
  per_pos : 0 < Λ
  τ₀_ge : 1 ≤ τ₀
  P_per : ∀ τ θ, P τ (θ + Λ) = P τ θ
  lam_per : ∀ τ θ, lam τ (θ + Λ) = lam τ θ
  v_per : ∀ θ, v (θ + Λ) = v θ
  φ_per : ∀ θ, φ (θ + Λ) = φ θ
  v_smooth : ContDiff ℝ 1 v
  φ_smooth : ContDiff ℝ 1 φ
  P_θ : ∀ τ θ, HasDerivAt (fun θ => P τ θ) (Pθ τ θ) θ
  /-- Eq. (30). -/
  lam_τ : ∀ τ θ, HasDerivAt (fun τ => lam τ θ) (Pt τ θ ^ 2 + Real.exp (-2 * τ) * Pθ τ θ ^ 2) τ
  /-- Eq. (31). -/
  lam_θ : ∀ τ θ, HasDerivAt (fun θ => lam τ θ) (2 * Pθ τ θ * Pt τ θ) θ
  /-- Eq. (35), `u`. -/
  exp_P : ∀ τ θ, τ₀ ≤ τ → |P τ θ - (v θ * τ + φ θ)| ≤ C * (τ * Real.exp (-2 * τ))
  /-- Eq. (35), `u_θ`. -/
  exp_Pθ : ∀ τ θ, τ₀ ≤ τ → |Pθ τ θ - (deriv v θ * τ + deriv φ θ)| ≤ C * (τ * Real.exp (-2 * τ))
  /-- Eq. (35), `w`. -/
  exp_Pt : ∀ τ θ, τ₀ ≤ τ → |Pt τ θ - v θ| ≤ C * (τ * Real.exp (-2 * τ))

theorem bdd_of_periodic {f : ℝ → ℝ} {Λ : ℝ} (hΛ : 0 < Λ) (hf : Continuous f) (hp : ∀ θ, f (θ + Λ) = f θ) :
    ∃ M, 0 ≤ M ∧ ∀ θ, |f θ| ≤ M := by
  obtain ⟨M, hM⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := Λ)).exists_bound_of_continuousOn hf.continuousOn
  refine ⟨M, (norm_nonneg _).trans (hM 0 ⟨le_rfl, hΛ.le⟩), fun θ => ?_⟩
  obtain ⟨y, hy, e⟩ := (show Function.Periodic f Λ from hp).exists_mem_Ico₀ hΛ θ
  rw [e]; exact hM y ⟨hy.1, hy.2.le⟩

/-- A function on `ℝ` with derivative bounded by `k` is `k`-Lipschitz. -/
theorem lip_of_deriv {f f' : ℝ → ℝ} {k : ℝ} (hf : ∀ θ, HasDerivAt f (f' θ) θ) (hk : ∀ θ, |f' θ| ≤ k) (θ θ' : ℝ) :
    |f θ' - f θ| ≤ k * |θ' - θ| :=
  convex_univ.norm_image_sub_le_of_norm_hasDerivWithin_le (fun x _ => (hf x).hasDerivWithinAt) (fun x _ => hk x)
    (mem_univ θ) (mem_univ θ')

/-- **The published expansion gives the bounds `GowdyAsym`**, with constants that do not depend on the angle. -/
theorem gowdyAsym_of_expansion {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ τ₀ C : ℝ}
    (X : PolExpansion P lam Pt Pθ v φ Λ τ₀ C) : ∃ B ≥ 0, ∃ k ≥ 0, ∀ θ₀ ρ,
      GowdyAsym (fun t θ => P (-Real.log t) θ) (fun t θ => lam (-Real.log t) θ) θ₀ (Real.exp (-τ₀)) ρ B k v := by
  have hd1 : ∀ {f : ℝ → ℝ}, (∀ θ, f (θ + Λ) = f θ) → ∀ θ, deriv f (θ + Λ) = deriv f θ := fun {f} h θ => by
    rw [← deriv_comp_add_const]; exact congrArg (fun g => deriv g θ) (funext h)
  obtain ⟨M₁, hM₁, b₁⟩ := bdd_of_periodic X.per_pos X.v_smooth.continuous X.v_per
  obtain ⟨M₂, hM₂, b₂⟩ := bdd_of_periodic X.per_pos X.φ_smooth.continuous X.φ_per
  obtain ⟨M₃, hM₃, b₃⟩ := bdd_of_periodic X.per_pos (X.v_smooth.continuous_deriv le_rfl) (hd1 X.v_per)
  obtain ⟨M₄, hM₄, b₄⟩ := bdd_of_periodic X.per_pos (X.φ_smooth.continuous_deriv le_rfl) (hd1 X.φ_per)
  obtain ⟨M₅, hM₅, b₅⟩ := bdd_of_periodic (f := lam τ₀) X.per_pos
    (continuous_iff_continuousAt.2 fun θ => (X.lam_θ τ₀ θ).continuousAt) (X.lam_per τ₀)
  set M := M₁ + M₂ + M₃ + M₄ with hM
  have hM0 : 0 ≤ M := by positivity
  replace b₁ : ∀ θ, |v θ| ≤ M := fun θ => (b₁ θ).trans (by linarith)
  replace b₂ : ∀ θ, |φ θ| ≤ M := fun θ => (b₂ θ).trans (by linarith)
  replace b₃ : ∀ θ, |deriv v θ| ≤ M := fun θ => (b₃ θ).trans (by linarith)
  replace b₄ : ∀ θ, |deriv φ θ| ≤ M := fun θ => (b₄ θ).trans (by linarith)
  have hτ₀ := X.τ₀_ge
  have hC : 0 ≤ C := by
    have h1 := (abs_nonneg _).trans (X.exp_P τ₀ 0 le_rfl)
    exact nonneg_of_mul_nonneg_left h1 (mul_pos (by linarith) (Real.exp_pos _))
  -- the error function
  have ex : ∀ τ : ℝ, Real.exp (-2 * τ) = Real.exp (-τ) * Real.exp (-τ) := fun τ => by rw [← Real.exp_add]; ring_nf
  have inv : ∀ τ : ℝ, Real.exp τ * Real.exp (-τ) = 1 := fun τ => by rw [← Real.exp_add]; simp
  have η1 : ∀ τ, τ₀ ≤ τ → τ * Real.exp (-2 * τ) ≤ Real.exp (-τ) := fun τ hτ => by
    have h1 : τ ≤ Real.exp τ := by linarith [Real.add_one_le_exp τ]
    have h2 := Real.exp_pos (-τ)
    have h3 := mul_le_mul_of_nonneg_right h1 h2.le
    rw [inv] at h3
    rw [ex, ← mul_assoc]; exact mul_le_of_le_one_left h2.le h3
  have η2 : ∀ τ, τ₀ ≤ τ → τ ^ 2 * Real.exp (-2 * τ) ≤ 4 * Real.exp (-τ) := fun τ hτ => by
    have h1 : τ / 2 ≤ Real.exp (τ / 2) := by linarith [Real.add_one_le_exp (τ / 2)]
    have h2 := Real.exp_pos (-τ)
    have h3 : (τ / 2) ^ 2 ≤ Real.exp τ := by
      have := pow_le_pow_left₀ (by linarith : 0 ≤ τ / 2) h1 2
      rwa [← Real.exp_natCast_mul, show ((2 : ℕ) : ℝ) * (τ / 2) = τ by push_cast; ring] at this
    have h4 := mul_le_mul_of_nonneg_right h3 h2.le
    rw [inv] at h4
    have h5 : τ ^ 2 * Real.exp (-τ) ≤ 4 := by nlinarith
    rw [ex, ← mul_assoc]; exact mul_le_mul_of_nonneg_right h5 h2.le
  have η3 : ∀ τ, τ₀ ≤ τ → Real.exp (-τ) ≤ 1 := fun τ hτ => Real.exp_le_one_iff.2 (by linarith)
  have small : ∀ {a τ : ℝ}, τ₀ ≤ τ → a ≤ C * (τ * Real.exp (-2 * τ)) → a ≤ C * Real.exp (-τ) ∧ a ≤ C := fun {a τ} hτ h => by
    have h1 := h.trans (mul_le_mul_of_nonneg_left (η1 τ hτ) hC)
    exact ⟨h1, h1.trans (mul_le_of_le_one_right hC (η3 τ hτ))⟩
  have hPθ : ∀ τ θ, τ₀ ≤ τ → |Pθ τ θ| ≤ (2 * M + C) * τ := fun τ θ hτ => by
    have h1 := abs_le.1 (small hτ (X.exp_Pθ τ θ hτ)).2
    have h2 : |deriv v θ * τ| ≤ M * τ := by
      rw [abs_mul, abs_of_pos (by linarith : 0 < τ)]; exact mul_le_mul_of_nonneg_right (b₃ θ) (by linarith)
    have h2 := abs_le.1 h2
    have h3 := abs_le.1 (b₄ θ)
    have h4 : M + C ≤ (M + C) * τ := le_mul_of_one_le_right (by positivity) (by linarith)
    rw [abs_le]; constructor <;> nlinarith
  -- `λ - v² τ` is bounded
  set K := C * (C + 2 * M) + 4 * (2 * M + C) ^ 2 with hK
  have hK0 : 0 ≤ K := by positivity
  have hlam : ∀ τ θ, τ₀ ≤ τ → |lam τ θ - v θ ^ 2 * τ| ≤ M₅ + M ^ 2 * τ₀ + K := fun τ θ hτ => by
    let g : ℝ → ℝ := fun s => lam s θ - v θ ^ 2 * s
    have hg : ∀ s, HasDerivAt g (Pt s θ ^ 2 + Real.exp (-2 * s) * Pθ s θ ^ 2 - v θ ^ 2) s := fun s => by
      exact ((X.lam_τ s θ).sub ((hasDerivAt_id s).const_mul (v θ ^ 2))).congr_deriv (by simp)
    have hB : ∀ s, HasDerivAt (fun s => K * (Real.exp (-τ₀) - Real.exp (-s))) (K * Real.exp (-s)) s := fun s => by
      have := (((hasDerivAt_id s).neg.exp).const_sub (Real.exp (-τ₀))).const_mul K
      simpa using this
    have hbd : ∀ s ∈ Ico τ₀ τ, ‖Pt s θ ^ 2 + Real.exp (-2 * s) * Pθ s θ ^ 2 - v θ ^ 2‖ ≤ K * Real.exp (-s) := fun s hs => by
      obtain ⟨h1, h2⟩ := small hs.1 (X.exp_Pt s θ hs.1)
      have h3 : |Pt s θ ^ 2 - v θ ^ 2| ≤ C * Real.exp (-s) * (C + 2 * M) := by
        have e : Pt s θ ^ 2 - v θ ^ 2 = (Pt s θ - v θ) * ((Pt s θ - v θ) + 2 * v θ) := by ring
        rw [e, abs_mul]
        refine mul_le_mul h1 ((abs_add_le _ _).trans (add_le_add h2 ?_)) (abs_nonneg _) (by positivity)
        rw [abs_mul, abs_of_pos two_pos]; exact mul_le_mul_of_nonneg_left (b₁ θ) zero_le_two
      have h4 : Real.exp (-2 * s) * Pθ s θ ^ 2 ≤ 4 * (2 * M + C) ^ 2 * Real.exp (-s) := by
        have h5 : Pθ s θ ^ 2 ≤ ((2 * M + C) * s) ^ 2 := by
          rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (hPθ s θ hs.1) 2
        calc _ ≤ Real.exp (-2 * s) * ((2 * M + C) * s) ^ 2 := mul_le_mul_of_nonneg_left h5 (Real.exp_pos _).le
          _ = (2 * M + C) ^ 2 * (s ^ 2 * Real.exp (-2 * s)) := by ring
          _ ≤ (2 * M + C) ^ 2 * (4 * Real.exp (-s)) := mul_le_mul_of_nonneg_left (η2 s hs.1) (sq_nonneg _)
          _ = _ := by ring
      have h6 : 0 ≤ Real.exp (-2 * s) * Pθ s θ ^ 2 := by positivity
      have h7 := abs_le.1 h3
      have h8 : K * Real.exp (-s) = C * Real.exp (-s) * (C + 2 * M) + 4 * (2 * M + C) ^ 2 * Real.exp (-s) := by rw [hK]; ring
      have h9 : 0 ≤ 4 * (2 * M + C) ^ 2 * Real.exp (-s) := by positivity
      rw [Real.norm_eq_abs, h8, abs_le]
      constructor <;> linarith
    have main := image_norm_le_of_norm_deriv_right_le_deriv_boundary' (f := fun s => g s - g τ₀)
      (B := fun s => K * (Real.exp (-τ₀) - Real.exp (-s))) (a := τ₀) (b := τ)
      (fun s _ => ((hg s).sub_const _).continuousAt.continuousWithinAt) (fun s _ => ((hg s).sub_const _).hasDerivWithinAt)
      (by simp) (fun s _ => (hB s).continuousAt.continuousWithinAt) (fun s _ => (hB s).hasDerivWithinAt) hbd
      (right_mem_Icc.2 hτ)
    have h1 : K * (Real.exp (-τ₀) - Real.exp (-τ)) ≤ K :=
      mul_le_of_le_one_right hK0 (by linarith [η3 τ₀ le_rfl, Real.exp_pos (-τ)])
    have h2 : |g τ₀| ≤ M₅ + M ^ 2 * τ₀ := by
      refine (abs_sub _ _).trans (add_le_add (b₅ θ) ?_)
      rw [abs_of_nonneg (by positivity)]
      refine mul_le_mul_of_nonneg_right ?_ (by linarith)
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (b₁ θ) 2
    have h3 := main.trans h1
    rw [Real.norm_eq_abs] at h3
    change |g τ| ≤ _
    have h3 := abs_le.1 h3
    have h2 := abs_le.1 h2
    rw [abs_le]; constructor <;> linarith
  -- the derivatives in `θ`
  have hPlip : ∀ τ, τ₀ ≤ τ → ∀ θ θ', |(P τ θ' - v θ' * τ) - (P τ θ - v θ * τ)| ≤ (M + C) * |θ' - θ| := fun τ hτ =>
    lip_of_deriv (f := fun θ => P τ θ - v θ * τ) (f' := fun θ => Pθ τ θ - deriv v θ * τ)
      (fun θ => (X.P_θ τ θ).sub (((X.v_smooth.differentiable (by norm_num)) θ).hasDerivAt.mul_const τ)) fun θ => by
        have h1 := abs_le.1 (small hτ (X.exp_Pθ τ θ hτ)).2
        have h2 := abs_le.1 (b₄ θ)
        rw [abs_le]; constructor <;> linarith
  set k₂ := 2 * (4 * (C * (2 * M + C)) + (M + C) * M) with hk₂
  have hk₂0 : 0 ≤ k₂ := by positivity
  have hLlip : ∀ τ, τ₀ ≤ τ → ∀ θ θ', |(lam τ θ' - v θ' ^ 2 * τ) - (lam τ θ - v θ ^ 2 * τ)| ≤ k₂ * |θ' - θ| := fun τ hτ =>
    lip_of_deriv (f := fun θ => lam τ θ - v θ ^ 2 * τ) (f' := fun θ => 2 * Pθ τ θ * Pt τ θ - 2 * v θ * deriv v θ * τ)
      (fun θ => by
        have := (X.lam_θ τ θ).sub ((((X.v_smooth.differentiable (by norm_num)) θ).hasDerivAt.pow 2).mul_const τ)
        exact this.congr_deriv (by simp)) fun θ => by
        have e : 2 * Pθ τ θ * Pt τ θ - 2 * v θ * deriv v θ * τ =
            2 * (Pθ τ θ * (Pt τ θ - v θ) + (Pθ τ θ - deriv v θ * τ) * v θ) := by ring
        have h1 : |Pθ τ θ * (Pt τ θ - v θ)| ≤ 4 * (C * (2 * M + C)) := by
          rw [abs_mul]
          calc _ ≤ (2 * M + C) * τ * (C * (τ * Real.exp (-2 * τ))) :=
                mul_le_mul (hPθ τ θ hτ) (X.exp_Pt τ θ hτ) (abs_nonneg _) (by have : 0 ≤ τ := by linarith
                                                                             positivity)
            _ = C * (2 * M + C) * (τ ^ 2 * Real.exp (-2 * τ)) := by ring
            _ ≤ C * (2 * M + C) * 4 := mul_le_mul_of_nonneg_left ((η2 τ hτ).trans (by linarith [η3 τ hτ])) (by positivity)
            _ = _ := by ring
        have h2 : |(Pθ τ θ - deriv v θ * τ) * v θ| ≤ (M + C) * M := by
          rw [abs_mul]
          refine mul_le_mul ?_ (b₁ θ) (abs_nonneg _) (by positivity)
          have h1 := abs_le.1 (small hτ (X.exp_Pθ τ θ hτ)).2
          have h2 := abs_le.1 (b₄ θ)
          rw [abs_le]; constructor <;> linarith
        rw [e, abs_mul, abs_of_pos two_pos, hk₂]
        exact mul_le_mul_of_nonneg_left ((abs_add_le _ _).trans (add_le_add h1 h2)) zero_le_two
  -- the time `t = e^{-τ}`
  have hτt : ∀ t, 0 < t → t ≤ Real.exp (-τ₀) → τ₀ ≤ -Real.log t := fun t h0 ht => by
    have := Real.log_le_log h0 ht
    rw [Real.log_exp] at this; linarith
  set B := M + C + (M₅ + M ^ 2 * τ₀ + K) with hB
  have hB1 : 0 ≤ M₅ + M ^ 2 * τ₀ + K := by positivity
  set k := M + C + k₂ with hk
  have up : ∀ {a b c d : ℝ}, a ≤ b * |d| → b ≤ c → a ≤ c * |d| := fun h1 h2 =>
    h1.trans (mul_le_mul_of_nonneg_right h2 (abs_nonneg _))
  refine ⟨B, by positivity, k, by positivity, fun θ₀ ρ => ⟨fun θ θ' _ _ => ?_, fun θ _ => (b₁ θ).trans (by linarith),
    fun t θ h0 ht _ => ?_, fun t θ θ' h0 ht _ _ => ?_, fun t θ h0 ht _ => ?_, fun t θ θ' h0 ht _ _ => ?_⟩⟩
  · exact up (lip_of_deriv (fun θ => ((X.v_smooth.differentiable (by norm_num)) θ).hasDerivAt) b₃ θ θ') (by linarith)
  · have h1 := abs_le.1 (small (hτt t h0 ht) (X.exp_P _ θ (hτt t h0 ht))).2
    have h2 := abs_le.1 (b₂ θ)
    rw [abs_le]; constructor <;> linarith
  · have := hPlip _ (hτt t h0 ht) θ θ'
    simp only [mul_neg, sub_neg_eq_add] at this
    exact up this (by linarith)
  · have := hlam _ θ (hτt t h0 ht)
    simp only [mul_neg, sub_neg_eq_add] at this
    exact this.trans (by linarith)
  · have := hLlip _ (hτt t h0 ht) θ θ'
    simp only [mul_neg, sub_neg_eq_add] at this
    exact up this (by linarith)

/-- **The published genericity condition gives a dense set of angles.** The condition: at each angle with `v² = 1`,
`v' ≠ 0` or `v'' ≠ 0`. -/
theorem dense_of_generic {v : ℝ → ℝ} (hv : Continuous v)
    (h : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0) : Dense {θ | v θ ≠ 1 ∧ v θ ≠ -1} := by
  refine dense_iff_inter_open.2 fun O hO ⟨θ, hθ⟩ => ?_
  by_contra hcon
  have h1 : ∀ x ∈ O, v x = 1 ∨ v x = -1 := fun x hx => by
    by_contra h2; rw [not_or] at h2; exact hcon ⟨x, hx, h2⟩
  have h2 : ∀ᶠ x in 𝓝 θ, v x = v θ := by
    rcases h1 θ hθ with h3 | h3
    · filter_upwards [hO.mem_nhds hθ, hv.continuousAt.eventually (lt_mem_nhds (show 0 < v θ by rw [h3]; norm_num))] with x a b
      rcases h1 x a with h4 | h4
      · rw [h4, h3]
      · rw [h4] at b; norm_num at b
    · filter_upwards [hO.mem_nhds hθ, hv.continuousAt.eventually (gt_mem_nhds (show v θ < 0 by rw [h3]; norm_num))] with x a b
      rcases h1 x a with h4 | h4
      · rw [h4] at b; norm_num at b
      · rw [h4, h3]
  have h3 : v =ᶠ[𝓝 θ] fun _ => v θ := h2
  have h4 : deriv v =ᶠ[𝓝 θ] fun _ => 0 := h3.deriv.trans (.of_eq (by simp))
  rcases h θ (by rcases h1 θ hθ with h | h <;> rw [h] <;> norm_num) with h5 | h5
  · exact h5 h4.self_of_nhds
  · exact h5 (by rw [h4.deriv_eq]; simp)

/-- **Generic polarized Gowdy metrics on `T³`.** `P`, `λ` have the published expansion (`PolExpansion`), and at each angle
with `v² = 1`, `v' ≠ 0` or `v'' ≠ 0`. The metric is `t^{-1/2} e^{-λ/2}(-dt² + dθ²) + t(e^P dx² + e^{-P} dy²)`, `τ = -ln t`.
Then in a continuous extension of `(0,∞) × T³` no point outside `(0,∞) × T³` is a limit of points with `t → 0`. -/
theorem no_big_bang_point_generic_polarized_gowdy {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ : Fin 3 → ℝ} {τ₀ C : ℝ}
    (X : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C) (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0)
    (hΛ : ∀ j, 0 < Λ j)
    (E : TorusChart Λ (Ioi 0) (gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ))
    {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  obtain ⟨B, hB, k, hk, h⟩ := gowdyAsym_of_expansion X
  exact no_big_bang_point_gowdy_torus_dense hΛ (fun t θ => X.P_per _ θ) (fun t θ => X.lam_per _ θ) (Real.exp_pos _)
    one_pos hB hk (fun θ₀ => h θ₀ 1) (dense_of_generic X.v_smooth.continuous hgen) E hq hqW

end Flrw.Gen
