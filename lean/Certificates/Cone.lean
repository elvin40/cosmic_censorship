import Mathlib

/-! # Definitions on one outgoing cone (W4_PROOF.md, 3.1 and 4.3)

`γ` is the profile on the cone, `d` the outer distance, `a > 0` the position of the vertex. -/

open MeasureTheory Set intervalIntegral

namespace Certificates

variable (γ : ℝ → ℝ)

/-- `J(d) = ∫₀ᵈ γ`. -/
noncomputable def J (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, γ t
/-- `B(d) = ∫₀ᵈ J`. -/
noncomputable def B (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, J γ t
/-- `N(d) = ∫₀ᵈ J²`. -/
noncomputable def N (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, J γ t ^ 2
/-- `S₀(d) = ∫₀ᵈ t² γ²`. -/
noncomputable def S₀ (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, t ^ 2 * γ t ^ 2
/-- `S₁(d) = ∫₀ᵈ t γ²`. -/
noncomputable def S₁ (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, t * γ t ^ 2
/-- `G(d) = ∫₀ᵈ γ²`. -/
noncomputable def G (d : ℝ) : ℝ := ∫ t in (0 : ℝ)..d, γ t ^ 2
/-- `P(d) = ∫₀ᵈ γ² − J(d)²/d`. -/
noncomputable def P (d : ℝ) : ℝ := G γ d - J γ d ^ 2 / d
/-- `E = ∫₀^∞ γ²`, the energy of the cone. -/
noncomputable def E : ℝ := ∫ t in Ioi (0 : ℝ), γ t ^ 2
/-- `𝒦 = ∫₀^∞ t γ²`. -/
noncomputable def K : ℝ := ∫ t in Ioi (0 : ℝ), t * γ t ^ 2
/-- `e(d) = ∫_d^∞ γ²`, written as `E − G(d)`. -/
noncomputable def tail (d : ℝ) : ℝ := E γ - G γ d

/-- The integrand of `Φ` in W4_PROOF.md (3.5), with exchange weight `μ`. Here `L = e + J²/d`. -/
noncomputable def rate (μ a d : ℝ) : ℝ :=
  P γ d * (S₀ γ d + 2 * a * S₁ γ d) / d ^ 2
    + (tail γ d + J γ d ^ 2 / d) * (N γ d / d ^ 2)
    - (tail γ d + J γ d ^ 2 / d) ^ 2 / 2
    + (3 / 2 - μ) * tail γ d ^ 2
    - 2 * a * P γ d * J γ d * B γ d / d ^ 3
    + a ^ 2 * P γ d ^ 2 / d ^ 2

/-- `Φ_μ(a) = μ a E² + ∫₀^∞ rate`. -/
noncomputable def Phi (μ a : ℝ) : ℝ := μ * a * E γ ^ 2 + ∫ d in Ioi (0 : ℝ), rate γ μ a d

/-- Part of the scaled integrand without `a`. -/
noncomputable def rate₀ (μ U p e m s₀ : ℝ) : ℝ :=
  p * s₀ + (e + U ^ 2) * m - (e + U ^ 2) ^ 2 / 2 + (3 / 2 - μ) * e ^ 2
/-- Part of the scaled integrand that is linear in `a`. -/
def rate₁ (U b p s₁ : ℝ) : ℝ := 2 * p * s₁ - 2 * p * U * b

/-- The derivatives of the scaled variables of W4_PROOF.md 4.3 at the distance `d`; `g = γ(d)`. -/
structure ScaledFlow (U b p e m s₀ s₁ : ℝ → ℝ) (g d : ℝ) : Prop where
  hU : HasDerivAt U ((g - U d) / d) d
  hb : HasDerivAt b ((U d - 2 * b d) / d) d
  hp : HasDerivAt p (((g - U d) ^ 2 - p d) / d) d
  he : HasDerivAt e ((-g ^ 2 - e d) / d) d
  hm : HasDerivAt m ((U d ^ 2 - 3 * m d) / d) d
  h₀ : HasDerivAt s₀ ((g ^ 2 - 3 * s₀ d) / d) d
  h₁ : HasDerivAt s₁ ((g ^ 2 - 2 * s₁ d) / d) d

section calculus
variable {γ} (hγ : Continuous γ)
include hγ

theorem J_deriv (d : ℝ) : HasDerivAt (J γ) (γ d) d := hγ.integral_hasStrictDerivAt 0 d |>.hasDerivAt
theorem J_cont : Continuous (J γ) := continuous_iff_continuousAt.2 fun d => (J_deriv hγ d).continuousAt
theorem B_deriv (d : ℝ) : HasDerivAt (B γ) (J γ d) d :=
  (J_cont hγ).integral_hasStrictDerivAt 0 d |>.hasDerivAt
theorem N_deriv (d : ℝ) : HasDerivAt (N γ) (J γ d ^ 2) d :=
  ((J_cont hγ).pow 2).integral_hasStrictDerivAt 0 d |>.hasDerivAt
theorem S₀_deriv (d : ℝ) : HasDerivAt (S₀ γ) (d ^ 2 * γ d ^ 2) d :=
  (((continuous_id.pow 2).mul (hγ.pow 2)).integral_hasStrictDerivAt 0 d).hasDerivAt
theorem S₁_deriv (d : ℝ) : HasDerivAt (S₁ γ) (d * γ d ^ 2) d :=
  ((continuous_id.mul (hγ.pow 2)).integral_hasStrictDerivAt 0 d).hasDerivAt
theorem G_deriv (d : ℝ) : HasDerivAt (G γ) (γ d ^ 2) d :=
  ((hγ.pow 2).integral_hasStrictDerivAt 0 d).hasDerivAt

/-- The scaled variables `U = J/d, b = B/d², p = P/d, e/d, N/d³, S₀/d³, S₁/d²` obey the flow. -/
theorem scaledFlow {d : ℝ} (hd : 0 < d) :
    ScaledFlow (fun t => J γ t / t) (fun t => B γ t / t ^ 2) (fun t => P γ t / t)
      (fun t => tail γ t / t) (fun t => N γ t / t ^ 3) (fun t => S₀ γ t / t ^ 3)
      (fun t => S₁ γ t / t ^ 2) (γ d) d := by
  have hd' := hd.ne'
  have i := hasDerivAt_id' d
  constructor
  · exact ((J_deriv hγ d).fun_div i hd').congr_deriv (by field_simp)
  · exact ((B_deriv hγ d).fun_div (i.fun_pow 2) (by positivity)).congr_deriv (by push_cast; field_simp)
  · exact (((G_deriv hγ d).fun_sub (((J_deriv hγ d).fun_pow 2).fun_div i hd')).fun_div i hd').congr_deriv
      (by simp only [P]; push_cast; field_simp; ring)
  · exact (((G_deriv hγ d).const_sub (E γ)).fun_div i hd').congr_deriv
      (by simp only [tail]; field_simp)
  · exact ((N_deriv hγ d).fun_div (i.fun_pow 3) (by positivity)).congr_deriv (by push_cast; field_simp)
  · exact ((S₀_deriv hγ d).fun_div (i.fun_pow 3) (by positivity)).congr_deriv (by push_cast; field_simp)
  · exact ((S₁_deriv hγ d).fun_div (i.fun_pow 2) (by positivity)).congr_deriv (by push_cast; field_simp)

/-- `P ≥ 0` (Cauchy–Schwarz). -/
theorem P_nonneg {d : ℝ} (hd : 0 < d) : 0 ≤ P γ d := by
  have h : 0 ≤ ∫ t in (0 : ℝ)..d, (γ t - J γ d / d) ^ 2 :=
    integral_nonneg hd.le fun t _ => sq_nonneg _
  have e : ∫ t in (0 : ℝ)..d, (γ t - J γ d / d) ^ 2
      = G γ d - 2 * (J γ d / d) * J γ d + (J γ d / d) ^ 2 * d := by
    have i1 : IntervalIntegrable (fun t => γ t ^ 2) volume 0 d := (hγ.pow 2).intervalIntegrable _ _
    have i2 : IntervalIntegrable (fun t => 2 * (J γ d / d) * γ t) volume 0 d :=
      (continuous_const.mul hγ).intervalIntegrable _ _
    calc _ = ∫ t in (0 : ℝ)..d, (γ t ^ 2 - 2 * (J γ d / d) * γ t + (J γ d / d) ^ 2) := by
            congr 1; ext t; ring
      _ = _ := by
        rw [integral_add (i1.sub i2) (by simp), integral_sub i1 i2, intervalIntegral.integral_const_mul]
        simp [G, J]; ring
  rw [e] at h
  have : P γ d = G γ d - 2 * (J γ d / d) * J γ d + (J γ d / d) ^ 2 * d := by
    unfold P; field_simp; ring
  linarith

omit hγ in
theorem N_nonneg {d : ℝ} (hd : 0 < d) : 0 ≤ N γ d := integral_nonneg hd.le fun _ _ => sq_nonneg _
omit hγ in
theorem S₀_nonneg {d : ℝ} (hd : 0 < d) : 0 ≤ S₀ γ d :=
  integral_nonneg hd.le fun _ _ => by positivity
omit hγ in
theorem S₁_nonneg {d : ℝ} (hd : 0 < d) : 0 ≤ S₁ γ d :=
  integral_nonneg hd.le fun _ ht => mul_nonneg ht.1 (sq_nonneg _)

omit hγ in
theorem tail_nonneg (hi : IntegrableOn (fun t => γ t ^ 2) (Ioi 0)) {d : ℝ} (hd : 0 < d) :
    0 ≤ tail γ d := by
  unfold tail E G
  rw [integral_of_le hd.le, sub_nonneg]
  exact setIntegral_mono_set hi (Filter.Eventually.of_forall fun _ => sq_nonneg _)
    (Filter.Eventually.of_forall fun _ h => h.1)

end calculus

/-- The storage function built from two polynomials `v₀`, `v₁`, as in W4_PROOF.md 4.2. -/
noncomputable def storage (v₀ v₁ : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ) (γ : ℝ → ℝ) (a t : ℝ) : ℝ :=
  t ^ 3 * v₀ (J γ t / t) (B γ t / t ^ 2) (P γ t / t) (tail γ t / t) (N γ t / t ^ 3)
      (S₀ γ t / t ^ 3) (S₁ γ t / t ^ 2)
    + a * t ^ 2 * v₁ (J γ t / t) (B γ t / t ^ 2) (P γ t / t) (tail γ t / t) (N γ t / t ^ 3)
      (S₀ γ t / t ^ 3) (S₁ γ t / t ^ 2)
    + a ^ 2 * t * (P γ t / t) ^ 2

/-- Common step: the finite algebraic statement implies `rate + V′ ≥ 0` at every point of the cone. -/
theorem rate_add_deriv_nonneg
    {v₀ v₁ : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ} {w₀ w₁ : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ} {μ : ℝ}
    (hv₀ : ∀ {U b p e m s₀ s₁ : ℝ → ℝ} {g d : ℝ}, ScaledFlow U b p e m s₀ s₁ g d →
      HasDerivAt (fun t => v₀ (U t) (b t) (p t) (e t) (m t) (s₀ t) (s₁ t))
        (w₀ (U d) (b d) g (p d) (e d) (m d) (s₀ d) (s₁ d) / d) d)
    (hv₁ : ∀ {U b p e m s₀ s₁ : ℝ → ℝ} {g d : ℝ}, ScaledFlow U b p e m s₀ s₁ g d →
      HasDerivAt (fun t => v₁ (U t) (b t) (p t) (e t) (m t) (s₀ t) (s₁ t))
        (w₁ (U d) (b d) g (p d) (e d) (m d) (s₀ d) (s₁ d) / d) d)
    (alg : ∀ U b g p e m s₀ s₁ r : ℝ, 0 ≤ p → 0 ≤ e → 0 ≤ m → 0 ≤ s₀ → 0 ≤ s₁ → 0 ≤ r →
      0 ≤ (rate₀ μ U p e m s₀ + 3 * v₀ U b p e m s₀ s₁ + w₀ U b g p e m s₀ s₁)
        + r * (rate₁ U b p s₁ + 2 * v₁ U b p e m s₀ s₁ + w₁ U b g p e m s₀ s₁)
        + r ^ 2 * (2 * p * (g - U) ^ 2))
    {γ : ℝ → ℝ} (hγ : Continuous γ) (hi : IntegrableOn (fun t => γ t ^ 2) (Ioi 0))
    {a d : ℝ} (ha : 0 < a) (hd : 0 < d) :
    ∃ V', HasDerivAt (storage v₀ v₁ γ a) V' d ∧ 0 ≤ rate γ μ a d + V' := by
  have H := scaledFlow hγ hd
  have i := hasDerivAt_id' d
  have h0 := hv₀ H
  have h1 := hv₁ H
  have hp := H.hp
  refine ⟨_, (((i.fun_pow 3).fun_mul h0).fun_add (((i.fun_pow 2).const_mul a).fun_mul h1)).fun_add
    ((i.const_mul (a ^ 2)).fun_mul (hp.fun_pow 2)), ?_⟩
  have A := alg (J γ d / d) (B γ d / d ^ 2) (γ d) (P γ d / d) (tail γ d / d) (N γ d / d ^ 3)
    (S₀ γ d / d ^ 3) (S₁ γ d / d ^ 2) (a / d)
    (div_nonneg (P_nonneg hγ hd) hd.le) (div_nonneg (tail_nonneg hi hd) hd.le)
    (div_nonneg (N_nonneg hd) (by positivity)) (div_nonneg (S₀_nonneg hd) (by positivity))
    (div_nonneg (S₁_nonneg hd) (by positivity)) (by positivity)
  have A' := mul_nonneg (sq_nonneg d) A
  refine A'.trans_eq ?_
  generalize v₀ _ _ _ _ _ _ _ = x0
  generalize v₁ _ _ _ _ _ _ _ = x1
  generalize w₀ _ _ _ _ _ _ _ _ = y0
  generalize w₁ _ _ _ _ _ _ _ _ = y1
  simp only [rate, rate₀, rate₁]
  push_cast
  field_simp
  ring

end Certificates
