import Flrw.NoIsometry

/-! # The role of `n ≥ 2`, and two elementary checks

* `isometry_dim_one`: for `n = 1` and `ξ` null the limit space **is** a Minkowski diamond. So
  `no_isometry` fails for `n = 1`, in agreement with the known continuous extensions.
* `lemma7_algebra`: the tensor in Lemma 7 is not zero for `n ≥ 2`. That its vanishing is equivalent
  to flatness is not formalized. `no_isometry` does not use this lemma.
* `lemma3_growth`: the lower bound in Lemma 3 is unbounded. -/

open Set Filter Topology Rigidity

namespace Flrw

/-- **`n = 1`, `ξ` null: the limit space is isometric to the Minkowski diamond.** -/
theorem isometry_dim_one {m : ℝ} (hm : 0 ≤ m) {ξ : V 1} (hξ : ξ ∈ Xi 1) (h0 : η ξ ξ = 0) :
    ∃ μ : ℝ, 0 < μ ∧ ∃ f : V 1 → V 1, BijOn f (diamond 1) (diamond 1) ∧
      ∀ x ∈ diamond 1, ∀ y ∈ diamond 1, d0 x y = μ * delta m ξ (f x) (f y) := by
  have hq : 0 < 2 * m + 1 := by linarith
  let N : V 1 := e0 - (1 / 2 : ℝ) • ξ
  have he0ξ : η (e0 : V 1) ξ = -1 := by have := lin_e0 hξ; rw [lin_apply] at this; linarith
  have hNξ : η N ξ = -1 := by
    simp only [N, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, he0ξ, h0]
    ring
  have he0N : η (e0 : V 1) N = -(1 / 2) := by
    simp only [N, map_sub, map_smul, smul_eq_mul, η_e0, he0ξ]; norm_num
  have hNN : η N N = 0 := by
    have : η N N = η N e0 - 1 / 2 * η N ξ := by simp only [N, map_sub, map_smul, smul_eq_mul]
    rw [this, hNξ, η_symm, he0N]; norm_num
  -- null coordinates
  let P : ℝ → ℝ → V 1 := fun a b => a • N + b • ξ
  have hηP : ∀ a b, η (P a b) (P a b) = -(2 * a * b) := fun a b => by
    simp only [P, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hNN, h0,
      hNξ, η_symm ξ N]; ring
  have hlin : ∀ a b, lin ξ (P a b) = a := fun a b => by
    simp only [P, map_add, map_smul, smul_eq_mul, lin_apply, hNξ, h0]; ring
  have hsub : ∀ a b a' b', P a' b' - P a b = P (a' - a) (b' - b) := fun a b a' b' => by
    simp only [P]; module
  have hfut : ∀ a b, Fut (P a b) ↔ 0 < a ∧ 0 < b := by
    intro a b
    constructor
    · intro h
      have h1 := lin_pos hξ h
      have h2 := h.2
      rw [hlin] at h1; rw [hηP] at h2
      exact ⟨h1, (mul_pos_iff_of_pos_left h1).1 (by linarith)⟩
    · rintro ⟨h1, h2⟩
      refine fut_of_neg (u := ξ) (by rw [hηP]; nlinarith [mul_pos h1 h2]) hξ.2 ?_
      have := hlin a b
      rw [lin_apply] at this; linarith
  have heP : (e0 : V 1) = P 1 (1 / 2) := by simp only [P, N]; module
  have hJ : ∀ a b, P a b ∈ diamond 1 ↔ (0 < a ∧ 0 < b) ∧ a < 1 ∧ b < 1 / 2 := by
    intro a b
    change Fut _ ∧ Fut _ ↔ _
    rw [heP, hsub, hfut, hfut, sub_pos, sub_pos]
  have hdec : ∀ z : V 1, ∃ a b, z = P a b := by
    intro z
    refine ⟨lin ξ z, lin N z, ?_⟩
    have hx1 : ξ 1 * ξ 1 = 1 := by
      have h1 := h0
      simp [η_apply, hξ.1] at h1; linarith
    have n0 : N 0 = 1 / 2 := by simp [N, e0, hξ.1]; norm_num
    have n1 : N 1 = -(1 / 2) * ξ 1 := by simp [N, e0]
    have l1 : lin ξ z = z 0 - z 1 * ξ 1 := by rw [lin_apply]; simp [η_apply, hξ.1]; ring
    have l2 : lin N z = 1 / 2 * z 0 + 1 / 2 * (z 1 * ξ 1) := by
      rw [lin_apply]; simp [η_apply, n0, n1]; ring
    funext i
    fin_cases i
    · simp only [P, Fin.zero_eta, Pi.add_apply, Pi.smul_apply, smul_eq_mul, l1, l2, n0, hξ.1]; ring
    · simp only [P, Fin.mk_one, Pi.add_apply, Pi.smul_apply, smul_eq_mul, l1, l2, n1]
      linear_combination -(z 1) * hx1
  have hinj : ∀ {a b a' b'}, P a b = P a' b' → a = a' ∧ b = b' := by
    intro a b a' b' h
    have h1 := congrArg (lin ξ) h
    rw [hlin, hlin] at h1
    have h2 : (b - b') • ξ = 0 := by
      have : P a b - P a' b' = 0 := sub_eq_zero.2 h
      rw [hsub, h1, sub_self] at this; simpa [P] using this
    have h3 := congrFun h2 0
    simp [hξ.1] at h3
    exact ⟨h1, by linarith⟩
  choose α β hαβ using hdec
  let q := 2 * m + 1
  have hq' : 0 < q := hq
  let f : V 1 → V 1 := fun z => P (α z ^ (1 / q)) (β z)
  have hco : ∀ z ∈ diamond 1, (0 < α z ∧ 0 < β z) ∧ α z < 1 ∧ β z < 1 / 2 := fun z hz =>
    (hJ _ _).1 (hαβ z ▸ hz)
  have hpow : ∀ {a : ℝ}, 0 < a → (a ^ (1 / q)) ^ q = a := fun {a} ha => by
    rw [← Real.rpow_mul ha.le, one_div_mul_cancel hq'.ne', Real.rpow_one]
  have hfJ : ∀ z ∈ diamond 1, f z ∈ diamond 1 := fun z hz => by
    obtain ⟨⟨h1, h2⟩, h3, h4⟩ := hco z hz
    exact (hJ _ _).2 ⟨⟨Real.rpow_pos_of_pos h1 _, h2⟩,
      Real.rpow_lt_one h1.le h3 (by positivity), h4⟩
  refine ⟨√q, Real.sqrt_pos.2 hq', f, ⟨hfJ, ?_, ?_⟩, ?_⟩
  · intro x hx y hy hxy
    obtain ⟨h1, h2⟩ := hinj hxy
    have h3 := congrArg (· ^ q) h1
    simp only [hpow (hco x hx).1.1, hpow (hco y hy).1.1] at h3
    rw [hαβ x, hαβ y, h3, h2]
  · intro z hz
    obtain ⟨⟨h1, h2⟩, h3, h4⟩ := hco z hz
    have hw : P (α z ^ q) (β z) ∈ diamond 1 :=
      (hJ _ _).2 ⟨⟨Real.rpow_pos_of_pos h1 _, h2⟩, Real.rpow_lt_one h1.le h3 hq', h4⟩
    refine ⟨_, hw, ?_⟩
    obtain ⟨e1, e2⟩ := hinj (hαβ (P (α z ^ q) (β z))).symm
    change P _ _ = z
    rw [e1, e2, ← Real.rpow_mul h1.le, mul_one_div_cancel hq'.ne', Real.rpow_one, ← hαβ]
  · intro x hx y hy
    obtain ⟨⟨x1, x2⟩, -, -⟩ := hco x hx
    obtain ⟨⟨y1, y2⟩, -, -⟩ := hco y hy
    have hiff : Fut (y - x) ↔ Fut (f y - f x) := by
      nth_rewrite 1 [hαβ x, hαβ y]
      change _ ↔ Fut (P _ _ - P _ _)
      rw [hsub, hsub, hfut, hfut, sub_pos, sub_pos, sub_pos,
        Real.rpow_lt_rpow_iff x1.le y1.le (by positivity)]
    by_cases h : Fut (y - x)
    · have hf := hiff.1 h
      rw [d0_of_fut h, delta_null hm hξ h0 (diamond_sub (hfJ x hx)) (diamond_sub (hfJ y hy))
        (lin_pos hξ (hfJ x hx).1) hf, ← Real.sqrt_mul hq'.le, len]
      congr 1
      have e1 : η (y - x) (y - x) = -(2 * (α y - α x) * (β y - β x)) := by
        nth_rewrite 1 [hαβ x, hαβ y]; nth_rewrite 3 [hαβ x]; nth_rewrite 3 [hαβ y]
        rw [hsub, hηP]
      have e2 : f y - f x = P (α y ^ (1 / q) - α x ^ (1 / q)) (β y - β x) := hsub _ _ _ _
      have e3 : ∀ z, lin ξ (f z) = α z ^ (1 / q) := fun z => hlin _ _
      have h5 := lin_pos hξ hf
      rw [map_sub, e3, e3] at h5
      rw [e1, e2, hηP, e3, e3]
      change _ = q * (((α y ^ (1 / q)) ^ q - (α x ^ (1 / q)) ^ q) / q / _ * _)
      rw [hpow x1, hpow y1]
      field_simp
    · have h1 : delta m ξ (f x) (f y) = 0 := le_antisymm (not_lt.1 fun h2 => h (hiff.2
        ((delta_pos hm hξ (diamond_sub (hfJ x hx)) (diamond_sub (hfJ y hy))).1 h2))) delta_nonneg
      rw [d0_eq_zero h, h1, mul_zero]

/-- **Lemma 7, algebra.** `m(m+1) ℓ⊗ℓ + ½ m² (1-b²) m₀ ≠ 0` for `n ≥ 2`, `m > 0`; here `ℓ = dω` and
`1 - b² = -m₀(ξ,ξ)`. -/
theorem lemma7_algebra {n : ℕ} (hn : 2 ≤ n) {m : ℝ} (hm : 0 < m) {ξ : V n} (hξ : ξ ∈ Xi n) :
    ∃ v : V n, m * (m + 1) * (lin ξ v * lin ξ v) + 1 / 2 * m ^ 2 * (-η ξ ξ) * η v v ≠ 0 := by
  rcases hξ.2.2.lt_or_eq with h | h
  · obtain ⟨e, -, h1, h2⟩ := exists_orth hn ξ
    refine ⟨e, ?_⟩
    rw [lin_apply, h1, neg_zero, mul_zero, mul_zero, zero_add]
    exact (mul_pos (mul_pos (by positivity) (by linarith)) h2).ne'
  · refine ⟨e0, ?_⟩
    rw [lin_e0 hξ, h]; simp; constructor <;> linarith

/-- **Lemma 3, growth.** Speed bound on the straight segment with `Δη = D`, `|Δx| = r`. -/
theorem lemma3_speed {D r c : ℝ} (hr : 0 ≤ r) (hc : 0 < c) (h : r + c ≤ D) :
    √(c / D) ≤ √(D ^ 2 - r ^ 2) / D := by
  have hD : 0 < D := by linarith
  rw [le_div_iff₀ hD]
  refine Real.le_sqrt_of_sq_le ?_
  rw [mul_pow, Real.sq_sqrt (by positivity)]
  have : c / D * D ^ 2 = c * D := by field_simp
  rw [this]; nlinarith

/-- **Lemma 3, growth.** The lower bound for the length tends to `∞` with the final conformal time.
So a future boundary point is excluded, given Lemma 2. -/
theorem lemma3_growth {m a c C : ℝ} (hm : 0 ≤ m) (ha : 0 < a) (hc : 0 < c) (hC : 0 < C) :
    Tendsto (fun E => √(c / (E - a)) * ∫ s in a..E, C * s ^ m) atTop atTop := by
  have h1 : Tendsto (fun E : ℝ => √(c * (E - a)) * (C * a ^ m)) atTop atTop := by
    refine Tendsto.atTop_mul_const (by positivity) (Real.tendsto_sqrt_atTop.comp ?_)
    exact (tendsto_atTop_add_const_right _ (-a) tendsto_id).const_mul_atTop hc
  refine tendsto_atTop_mono' _ ?_ h1
  filter_upwards [eventually_gt_atTop a] with E hE
  have hE' : 0 < E - a := by linarith
  have h2 : (E - a) * (C * a ^ m) ≤ ∫ s in a..E, C * s ^ m := by
    have e : (E - a) * (C * a ^ m) = ∫ _ in a..E, C * a ^ m := by
      rw [intervalIntegral.integral_const, smul_eq_mul]
    rw [e]
    refine intervalIntegral.integral_mono_on hE.le (by simp) ?_ fun s hs =>
      mul_le_mul_of_nonneg_left (Real.rpow_le_rpow ha.le hs.1 hm) hC.le
    refine ContinuousOn.intervalIntegrable (continuousOn_const.mul ?_)
    exact continuousOn_id.rpow_const fun _ _ => Or.inr hm
  have h3 : √(c * (E - a)) = √(c / (E - a)) * (E - a) := by
    have : c * (E - a) = c / (E - a) * (E - a) ^ 2 := by field_simp
    rw [this, Real.sqrt_mul (by positivity), Real.sqrt_sq hE'.le]
  calc √(c * (E - a)) * (C * a ^ m) = √(c / (E - a)) * ((E - a) * (C * a ^ m)) := by rw [h3]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h2 (Real.sqrt_nonneg _)

end Flrw
