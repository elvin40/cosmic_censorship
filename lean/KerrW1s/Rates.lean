import Mathlib

/-!
# Corollary 3.3 of VERIFY.md: rate arithmetic

`ω = 1 - 1/s`, `l = r^δ'`, `R = r^(-1/s - δ)`.
-/

namespace KerrW1s

open Filter Topology Set

/-- **Exponent identities of Corollary 3.3.** With `l = r^δ'` and `R = r^(-1/s-δ)`:
`r⁻¹ R^(-s) = r^(sδ)` (measure bound (3.2)), `r R / l = r^(ω-δ-δ')` (first term of (3.3)),
`l r R = r^(δ'+ω-δ)` (condition (S2)). -/
theorem rate_identities {s r δ δ' : ℝ} (hs : 0 < s) (hr : 0 < r) :
    r⁻¹ * (r ^ (-1 / s - δ)) ^ (-s) = r ^ (s * δ) ∧
    r * r ^ (-1 / s - δ) / r ^ δ' = r ^ ((1 - 1 / s) - δ - δ') ∧
    r ^ δ' * r * r ^ (-1 / s - δ) = r ^ (δ' + (1 - 1 / s) - δ) := by
  have hs' : s ≠ 0 := hs.ne'
  refine ⟨?_, ?_, ?_⟩
  · rw [← Real.rpow_mul hr.le, ← Real.rpow_neg_one, ← Real.rpow_add hr]
    congr 1; field_simp; ring
  · nth_rewrite 1 [← Real.rpow_one r]
    rw [← Real.rpow_add hr, ← Real.rpow_sub hr]
    congr 1; field_simp; ring
  · nth_rewrite 2 [← Real.rpow_one r]
    rw [← Real.rpow_add hr, ← Real.rpow_add hr]
    congr 1; field_simp; ring

/-- **The uniform choice of Corollary 3.3.** For every `s > 1`, with `ω = 1 - 1/s`, the choice
`a = δ = δ' = ω/4`, `N = 4` satisfies all conditions of the corollary:
`0 < a < ω`, `δ, δ' > 0`, `δ + δ' < ω - a`, `(N-2) δ' > a`, `δ < ω`.
The two exponents of (3.3) are `ω - δ - δ' = ω/2` and `(N-2) δ' = ω/2`, and the exponent of
the measure bound is `s δ = (s-1)/4`. -/
theorem uniform_choice {s : ℝ} (hs : 1 < s) :
    let ω := 1 - 1 / s
    let a := ω / 4
    let δ := ω / 4
    let δ' := ω / 4
    0 < a ∧ a < ω ∧ 0 < δ ∧ 0 < δ' ∧ δ + δ' < ω - a ∧ a < ((4 : ℕ) - 2 : ℝ) * δ' ∧ δ < ω ∧
      ω - δ - δ' = ω / 2 ∧ ((4 : ℕ) - 2 : ℝ) * δ' = ω / 2 ∧ s * δ = (s - 1) / 4 := by
  intro ω a δ δ'
  have hs0 : 0 < s := by linarith
  have hω : 0 < ω := by
    have : 1 / s < 1 := by rw [div_lt_one hs0]; exact hs
    simp only [ω]; linarith
  have hsω : s * ω = s - 1 := by simp only [ω]; field_simp
  simp only [a, δ, δ']
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, ?_, by linarith,
    by ring, ?_, ?_⟩
  · push_cast; linarith
  · push_cast; ring
  · linarith

theorem tendsto_rpow_nhdsGT_zero {p : ℝ} (hp : 0 < p) :
    Tendsto (fun r : ℝ => r ^ p) (𝓝[>] 0) (𝓝 0) := by
  have h := (Real.continuousAt_rpow_const 0 p (Or.inr hp.le)).tendsto
  rw [Real.zero_rpow hp.ne'] at h
  exact h.mono_left nhdsWithin_le_nhds

/-- **Remark 3.5.1: the two conditions are compatible exactly when `s > 1`.**
For `s > 0`: a positive function `R(r)` with `r⁻¹ R^(-s) → 0` (the exceptional measure (3.2)
tends to zero) and `r R → 0` (condition (S2) and the first term of (3.3)) as `r → 0+` exists
if and only if `s > 1`. -/
theorem compatible_iff {s : ℝ} (hs : 0 < s) :
    (∃ R : ℝ → ℝ, (∀ r, 0 < r → 0 < R r) ∧
      Tendsto (fun r => r⁻¹ * (R r) ^ (-s)) (𝓝[>] 0) (𝓝 0) ∧
      Tendsto (fun r => r * R r) (𝓝[>] 0) (𝓝 0)) ↔ 1 < s := by
  constructor
  · rintro ⟨R, hRpos, h1, h2⟩
    by_contra hs1
    push Not at hs1
    -- the product `(r R)^s · r⁻¹ R^(-s) = r^(s-1)` tends to zero, but it is at least 1
    have h3 : Tendsto (fun r => (r * R r) ^ s) (𝓝[>] 0) (𝓝 0) := by
      have := (Real.continuousAt_rpow_const 0 s (Or.inr hs.le)).tendsto.comp h2
      rwa [Real.zero_rpow hs.ne'] at this
    have h4 := h3.mul h1
    rw [mul_zero] at h4
    have hev : ∀ᶠ r in 𝓝[>] (0:ℝ), (1:ℝ) ≤ (r * R r) ^ s * (r⁻¹ * (R r) ^ (-s)) := by
      filter_upwards [Ioc_mem_nhdsGT (zero_lt_one' ℝ)] with r hr
      have hR := hRpos r hr.1
      have e : (r * R r) ^ s * (r⁻¹ * (R r) ^ (-s)) = r ^ (s - 1) := by
        rw [Real.mul_rpow hr.1.le hR.le, Real.rpow_neg hR.le, Real.rpow_sub hr.1, Real.rpow_one]
        have := (Real.rpow_pos_of_pos hR s).ne'
        field_simp
      rw [e]
      exact Real.one_le_rpow_of_pos_of_le_one_of_nonpos hr.1 hr.2 (by linarith)
    have hlt : ∀ᶠ r in 𝓝[>] (0:ℝ), (r * R r) ^ s * (r⁻¹ * (R r) ^ (-s)) < 1 :=
      h4.eventually (Iio_mem_nhds zero_lt_one)
    obtain ⟨r, h5, h6⟩ := (hev.and hlt).exists
    linarith
  · intro hs1
    obtain ⟨-, -, hδ, -, -, -, hδω, -, -, -⟩ := uniform_choice hs1
    set δ := (1 - 1 / s) / 4 with hδdef
    refine ⟨fun r => r ^ (-1 / s - δ), fun r hr => Real.rpow_pos_of_pos hr _, ?_, ?_⟩
    · refine (tendsto_rpow_nhdsGT_zero (mul_pos hs hδ)).congr' ?_
      filter_upwards [self_mem_nhdsWithin] with r hr
      exact ((rate_identities (δ' := 0) hs hr).1).symm
    · have hp : 0 < 1 + (-1 / s - δ) := by
        have : -1 / s = -(1 / s) := by ring
        rw [this]; linarith
      refine (tendsto_rpow_nhdsGT_zero hp).congr' ?_
      filter_upwards [self_mem_nhdsWithin] with r hr
      rw [Real.rpow_add hr, Real.rpow_one]

/-- Slow growth of the jet bound: `Q(r) ≤ C_ε r^(-ε)` for every `ε > 0`, on `0 < r ≤ 1`. -/
def SlowGrowth (Q : ℝ → ℝ) : Prop :=
  (∀ r, 0 ≤ Q r) ∧ ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ r, 0 < r → r ≤ 1 → Q r ≤ C * r ^ (-ε)

/-- A positive power of `r` absorbs every fixed power of a slowly growing `Q`. -/
theorem tendsto_rpow_mul_slow {Q : ℝ → ℝ} (hQ : SlowGrowth Q) {p : ℝ} (hp : 0 < p) (k : ℕ) :
    Tendsto (fun r => r ^ p * Q r ^ k) (𝓝[>] 0) (𝓝 0) := by
  obtain ⟨hQ0, hQg⟩ := hQ
  set ε := p / (2 * (k + 1)) with hε
  have hεpos : 0 < ε := by positivity
  obtain ⟨C, hC⟩ := hQg ε hεpos
  have hkε : (k : ℝ) * ε ≤ p / 2 := by
    rw [hε]
    have : (k : ℝ) * (p / (2 * (k + 1))) = (p / 2) * (k / (k + 1)) := by field_simp
    rw [this]
    have : (k : ℝ) / (k + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]; linarith
    nlinarith
  have hlim : Tendsto (fun r : ℝ => C ^ k * r ^ (p / 2)) (𝓝[>] 0) (𝓝 0) := by
    have := (tendsto_rpow_nhdsGT_zero (half_pos hp)).const_mul (C ^ k)
    rwa [mul_zero] at this
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with r hr
    exact mul_nonneg (Real.rpow_nonneg (le_of_lt hr) _) (pow_nonneg (hQ0 r) _)
  · filter_upwards [Ioc_mem_nhdsGT (zero_lt_one' ℝ)] with r hr
    have h1 : Q r ^ k ≤ (C * r ^ (-ε)) ^ k := pow_le_pow_left₀ (hQ0 r) (hC r hr.1 hr.2) k
    have h2 : (C * r ^ (-ε)) ^ k = C ^ k * r ^ (-ε * k) := by
      rw [mul_pow, Real.rpow_mul_natCast hr.1.le]
    have hCk : 0 ≤ C ^ k := by
      have : 0 ≤ C := by
        have := hC 1 one_pos le_rfl
        rw [Real.one_rpow, mul_one] at this
        exact (hQ0 1).trans this
      positivity
    calc r ^ p * Q r ^ k ≤ r ^ p * (C ^ k * r ^ (-ε * k)) := by
          rw [← h2]; exact mul_le_mul_of_nonneg_left h1 (Real.rpow_nonneg hr.1.le _)
      _ = C ^ k * r ^ (p + -ε * k) := by rw [Real.rpow_add hr.1]; ring
      _ ≤ C ^ k * r ^ (p / 2) := by
          refine mul_le_mul_of_nonneg_left ?_ hCk
          exact Real.rpow_le_rpow_of_exponent_ge hr.1 hr.2 (by nlinarith)

/-- **Corollary 3.3, the bound is `o(r^a)`.** Let `ω = 1 - 1/s`, `δ + δ' < ω - a`,
`(N-2) δ' > a`, `N ≥ 2`, and let `Q` have slow growth. With `l = r^δ'` and `R = r^(-1/s-δ)`,
the right side of (3.3), `c1 · r R / l + c2 · Q^(2N) l^(N-2)`, divided by `r^a`, tends to zero
as `r → 0+`. Here `c1`, `c2` are the constants of (3.3), which do not depend on `r`. -/
theorem corollary_rate {s a δ δ' : ℝ} {N : ℕ} {Q : ℝ → ℝ} (hs : 0 < s) (hN : 2 ≤ N)
    (h1 : δ + δ' < (1 - 1 / s) - a) (h2 : a < ((N : ℝ) - 2) * δ')
    (hQ : SlowGrowth Q) (c1 c2 : ℝ) :
    Tendsto (fun r => (c1 * (r * r ^ (-1 / s - δ) / r ^ δ')
      + c2 * (Q r ^ (2 * N) * (r ^ δ') ^ (N - 2))) / r ^ a) (𝓝[>] 0) (𝓝 0) := by
  have hp1 : 0 < (1 - 1 / s) - δ - δ' - a := by linarith
  have hp2 : 0 < ((N : ℝ) - 2) * δ' - a := by linarith
  have t1 := (tendsto_rpow_nhdsGT_zero hp1).const_mul c1
  have t2 := (tendsto_rpow_mul_slow hQ hp2 (2 * N)).const_mul c2
  have t := t1.add t2
  simp only [mul_zero, add_zero] at t
  refine t.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with r hr
  have hr' : (0:ℝ) < r := hr
  have e1 : r * r ^ (-1 / s - δ) / r ^ δ' = r ^ ((1 - 1 / s) - δ - δ') :=
    (rate_identities hs hr').2.1
  have e2 : (r ^ δ') ^ (N - 2) = r ^ (((N : ℝ) - 2) * δ') := by
    rw [← Real.rpow_mul_natCast hr'.le, Nat.cast_sub hN]
    congr 1; push_cast; ring
  have hra : r ^ a ≠ 0 := (Real.rpow_pos_of_pos hr' a).ne'
  rw [e1, e2, Real.rpow_sub hr' _ a, Real.rpow_sub hr' _ a]
  field_simp

/-- **Corollary 3.3, the conditions (S0)–(S3) hold for small `r`, and the measure bound tends
to zero.** With `l = r^δ'`, `R = r^(-1/s-δ)`, `0 < δ' `, `0 < δ < ω`, slow growth of `Q`, and
arbitrary fixed constants `c0, c1, c2, c3` and thresholds `ρ0, d > 0`:
for all small `r > 0`, `c0 l ≤ ρ0` (S0), `c1 l Q² ≤ 1/2` (S1), `c2 l r R ≤ 1/2` (S2),
`c3 l r < d` (S3). Also `r⁻¹ R^(-s) = r^(sδ) → 0`. -/
theorem conditions_eventually {s δ δ' : ℝ} {Q : ℝ → ℝ} (hs : 0 < s) (hδ : 0 < δ)
    (hδ' : 0 < δ') (hδω : δ < 1 - 1 / s) (hQ : SlowGrowth Q) (c0 c1 c2 c3 : ℝ) {ρ0 d : ℝ}
    (hρ0 : 0 < ρ0) (hd : 0 < d) :
    (∀ᶠ r in 𝓝[>] (0:ℝ), c0 * r ^ δ' ≤ ρ0 ∧ c1 * (r ^ δ' * Q r ^ 2) ≤ 1 / 2 ∧
      c2 * (r ^ δ' * r * r ^ (-1 / s - δ)) ≤ 1 / 2 ∧ c3 * (r ^ δ' * r) < d) ∧
    Tendsto (fun r : ℝ => r⁻¹ * (r ^ (-1 / s - δ)) ^ (-s)) (𝓝[>] 0) (𝓝 0) := by
  constructor
  · have t0 := (tendsto_rpow_nhdsGT_zero hδ').const_mul c0
    have t1 := (tendsto_rpow_mul_slow hQ hδ' 2).const_mul c1
    have t2 : Tendsto (fun r => c2 * (r ^ δ' * r * r ^ (-1 / s - δ))) (𝓝[>] 0) (𝓝 0) := by
      have hp : 0 < δ' + (1 - 1 / s) - δ := by linarith
      have := (tendsto_rpow_nhdsGT_zero hp).const_mul c2
      rw [mul_zero] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with r hr
      rw [(rate_identities hs hr).2.2]
    have t3 : Tendsto (fun r => c3 * (r ^ δ' * r)) (𝓝[>] 0) (𝓝 0) := by
      have hp : 0 < δ' + 1 := by linarith
      have := (tendsto_rpow_nhdsGT_zero hp).const_mul c3
      rw [mul_zero] at this
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with r hr
      rw [Real.rpow_add hr, Real.rpow_one]
    rw [mul_zero] at t0 t1
    filter_upwards [t0.eventually (Iic_mem_nhds hρ0),
      t1.eventually (Iic_mem_nhds (by norm_num : (0:ℝ) < 1 / 2)),
      t2.eventually (Iic_mem_nhds (by norm_num : (0:ℝ) < 1 / 2)),
      t3.eventually (Iio_mem_nhds hd)] with r h0 h1 h2 h3
    exact ⟨h0, h1, h2, h3⟩
  · refine (tendsto_rpow_nhdsGT_zero (mul_pos hs hδ)).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with r hr
    exact ((rate_identities (δ' := 0) hs hr).1).symm

end KerrW1s
