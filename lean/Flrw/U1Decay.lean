import Flrw.U1Symbol

/-! # The decaying combination of the two columns of the coframe

`system_decay`: for two solutions `A`, `B` of a `2 × 2` system `t ∂ₜ v = (diag(q₁,q₂) + E) v` with `q₁ < q₂` and small `E`, there is a function
`m(x)`, the limit of `B₁/A₁` for `t → 0`, such that `B - m A` is `O(t^{q₂-24ε})`. Here `A = O(t^{q₁-2ε})` only. The function `m` has a
Lipschitz bound, and its difference quotients in the direction `a` have a Lipschitz bound. These are steps 1 and 2 of Lemma U
(`feedback/LEAN_U1.md`, 1.4). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

theorem dd_vc (s t : ℝ) (x x' : Fin 3 → ℝ) : dd (vc s x) (vc t x') = ∑ j, |x' j - x j| := by simp [dd]

theorem Bd.zero {S : Set (V 3)} {b : ℝ} : Bd S b fun _ _ => 0 := ⟨0, le_rfl, fun _ _ _ _ _ _ => by simp⟩

theorem vc_mem {I : Set ℝ} {t : ℝ} (ht : t ∈ I) (x : Fin 3 → ℝ) : (vc t x : V 3) ∈ tslab 3 I := ht

/-- A function of `(t,x)` as a function on lines `x = const`. -/
theorem Bd.of_vc {I : Set ℝ} {b C : ℝ} {f : ℝ → V 3 → ℝ} (hC : 0 ≤ C) (H : ∀ h, ∀ t ∈ I, ∀ x x' : Fin 3 → ℝ, |f h (vc t x)| ≤ C * t ^ b ∧
    |f h (vc t x') - f h (vc t x)| ≤ C * t ^ b * ∑ j, |x' j - x j|) : Bd (tslab 3 I) b f := by
  refine ⟨C, hC, fun h z hz z' _ e => ?_⟩
  have := H h (z 0) hz (fun j => z j.succ) fun j => z' j.succ
  rw [vc_eta, ← e, vc_eta] at this
  rwa [← e]

theorem Bd.ode {v₁ v₂ G₁ G₂ : ℝ → V 3 → ℝ} {E₁₁ E₁₂ E₂₁ E₂₂ : V 3 → ℝ} {q₁ q₂ η a b ε : ℝ} (hε : 0 < ε) (hη : 0 ≤ η)
    (h₁ : ∀ h x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => v₁ h (vc s x)) ((q₁ * v₁ h (vc t x) +
      (E₁₁ (vc t x) * v₁ h (vc t x) + E₁₂ (vc t x) * v₂ h (vc t x)) + G₁ h (vc t x)) / t) (Ioc 0 1) t)
    (h₂ : ∀ h x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => v₂ h (vc s x)) ((q₂ * v₂ h (vc t x) +
      (E₂₁ (vc t x) * v₁ h (vc t x) + E₂₂ (vc t x) * v₂ h (vc t x)) + G₂ h (vc t x)) / t) (Ioc 0 1) t)
    (e : ∀ z ∈ tslab 3 (Ioc 0 1), |E₁₁ z| ≤ η ∧ |E₁₂ z| ≤ η ∧ |E₂₁ z| ≤ η ∧ |E₂₂ z| ≤ η)
    (e₁₁ : Bd (tslab 3 (Ioc 0 1)) 0 fun _ => E₁₁) (e₁₂ : Bd (tslab 3 (Ioc 0 1)) 0 fun _ => E₁₂)
    (e₂₁ : Bd (tslab 3 (Ioc 0 1)) 0 fun _ => E₂₁) (e₂₂ : Bd (tslab 3 (Ioc 0 1)) 0 fun _ => E₂₂)
    (g₁ : Bd (tslab 3 (Ioc 0 1)) a G₁) (g₂ : Bd (tslab 3 (Ioc 0 1)) a G₂) (i₁ : Bd (tslab 3 {1}) 0 v₁) (i₂ : Bd (tslab 3 {1}) 0 v₂)
    (b₁ : b + 2 * η + 2 * ε ≤ q₁) (b₂ : b + 2 * η + 2 * ε ≤ q₂) (ba : b + 2 * ε ≤ a) :
    Bd (tslab 3 (Ioc 0 1)) b v₁ ∧ Bd (tslab 3 (Ioc 0 1)) b v₂ := by
  obtain ⟨c₁₁, n₁₁, e₁₁⟩ := e₁₁
  obtain ⟨c₁₂, n₁₂, e₁₂⟩ := e₁₂
  obtain ⟨c₂₁, n₂₁, e₂₁⟩ := e₂₁
  obtain ⟨c₂₂, n₂₂, e₂₂⟩ := e₂₂
  obtain ⟨d₁, m₁, g₁⟩ := g₁
  obtain ⟨d₂, m₂, g₂⟩ := g₂
  obtain ⟨V₁, k₁, i₁⟩ := i₁
  obtain ⟨V₂, k₂, i₂⟩ := i₂
  set K := 2 + 1 / ε with hK
  have hK0 : 0 < K := by positivity
  have one : (1 : ℝ) ∈ Ioc (0 : ℝ) 1 := right_mem_Ioc.2 one_pos
  have pw : ∀ t ∈ Ioc (0 : ℝ) 1, t ^ a ≤ t ^ (b + ε) := fun t ht => Real.rpow_le_rpow_of_exponent_ge ht.1 ht.2 (by linarith)
  -- a bound without derivatives, with the rate `b + ε`
  have S1 : ∀ h x, ∀ t ∈ Ioc (0 : ℝ) 1, |v₁ h (vc t x)| ≤ K * (V₁ + V₂ + (d₁ + d₂)) * t ^ (b + ε) ∧
      |v₂ h (vc t x)| ≤ K * (V₁ + V₂ + (d₁ + d₂)) * t ^ (b + ε) := fun h x t ht => by
    refine ode_upper (a := a) (q₁ := q₁) (q₂ := q₂) hε hη (by positivity) (by positivity) (h₁ h x) (h₂ h x) (fun s hs => ?_) (fun s hs => ?_)
      (by linarith) (by linarith) (by linarith) ?_ ?_ ht
    · have h1 := (g₁ h _ (vc_mem hs x) _ (vc_mem hs x) rfl).1
      rw [vc_zero] at h1
      obtain ⟨l1, l2, _, _⟩ := e _ (vc_mem hs x)
      have h2 := mul_le_mul_of_nonneg_right l1 (abs_nonneg (v₁ h (vc s x)))
      have h3 := mul_le_mul_of_nonneg_right l2 (abs_nonneg (v₂ h (vc s x)))
      rw [← abs_mul] at h2 h3
      have h4 := mul_nonneg m₂ (Real.rpow_nonneg hs.1.le a)
      rw [show ∀ p q r s : ℝ, p + (q + r) + s - p = q + r + s from fun _ _ _ _ => by ring]
      refine (abs_add_three _ _ _).trans ?_
      linarith
    · have h1 := (g₂ h _ (vc_mem hs x) _ (vc_mem hs x) rfl).1
      rw [vc_zero] at h1
      obtain ⟨_, _, l1, l2⟩ := e _ (vc_mem hs x)
      have h2 := mul_le_mul_of_nonneg_right l1 (abs_nonneg (v₁ h (vc s x)))
      have h3 := mul_le_mul_of_nonneg_right l2 (abs_nonneg (v₂ h (vc s x)))
      rw [← abs_mul] at h2 h3
      have h4 := mul_nonneg m₁ (Real.rpow_nonneg hs.1.le a)
      rw [show ∀ p q r s : ℝ, p + (q + r) + s - p = q + r + s from fun _ _ _ _ => by ring]
      refine (abs_add_three _ _ _).trans ?_
      linarith
    · have := (i₁ h (vc 1 x) (vc_mem (mem_singleton_self _) x) _ (vc_mem (mem_singleton_self _) x) rfl).1
      simp only [vc_zero, Real.one_rpow, mul_one] at this; linarith
    · have := (i₂ h (vc 1 x) (vc_mem (mem_singleton_self _) x) _ (vc_mem (mem_singleton_self _) x) rfl).1
      simp only [vc_zero, Real.one_rpow, mul_one] at this; linarith
  set K₁ := K * (V₁ + V₂ + (d₁ + d₂)) with hK₁
  have hK₁0 : 0 ≤ K₁ := by positivity
  set B := (c₁₁ + c₁₂ + c₂₁ + c₂₂) * K₁ + d₁ + d₂ with hB
  have hB0 : 0 ≤ B := by positivity
  -- the difference of two solutions
  have S2 : ∀ h x x', ∀ t ∈ Ioc (0 : ℝ) 1, |v₁ h (vc t x') - v₁ h (vc t x)| ≤ K * ((V₁ + V₂) * ∑ j, |x' j - x j| + B * ∑ j, |x' j - x j|) * t ^ b ∧
      |v₂ h (vc t x') - v₂ h (vc t x)| ≤ K * ((V₁ + V₂) * ∑ j, |x' j - x j| + B * ∑ j, |x' j - x j|) * t ^ b := fun h x x' t ht => by
    have hD : 0 ≤ ∑ j, |x' j - x j| := Finset.sum_nonneg fun _ _ => abs_nonneg _
    set D := ∑ j, |x' j - x j| with hDd
    have key : ∀ (E F G₀ G₀' u u' w w' cE cF d η' P s : ℝ), 0 ≤ P → 0 ≤ cE → 0 ≤ cF → |E| ≤ η → |F| ≤ η → |η'| ≤ cE * D → |s| ≤ cF * D → |u'| ≤ K₁ * P → |w'| ≤ K₁ * P →
        |G₀' - G₀| ≤ d * P * D → |(E + η') * u' + (F + s) * w' + G₀' - (E * u + F * w + G₀)| ≤ η * (|u' - u| + |w' - w|) + ((cE + cF) * K₁ + d) * D * P := by
      intro E F G₀ G₀' u u' w w' cE cF d η' P s hP hcE hcF a1 a2 a3 a4 a5 a6 a7
      rw [show (E + η') * u' + (F + s) * w' + G₀' - (E * u + F * w + G₀) = (E * (u' - u) + F * (w' - w)) + (η' * u' + s * w') + (G₀' - G₀) by ring]
      have b1 := mul_le_mul_of_nonneg_right a1 (abs_nonneg (u' - u))
      have b2 := mul_le_mul_of_nonneg_right a2 (abs_nonneg (w' - w))
      have b3 := mul_le_mul a3 a5 (abs_nonneg _) (by positivity)
      have b4 := mul_le_mul a4 a6 (abs_nonneg _) (by positivity)
      rw [← abs_mul] at b1 b2 b3 b4
      refine (abs_add_three _ _ _).trans ?_
      have b5 := abs_add_le (E * (u' - u)) (F * (w' - w))
      have b6 := abs_add_le (η' * u') (s * w')
      linarith
    refine ode_upper (a := b + ε) (q₁ := q₁) (q₂ := q₂) hε hη (by positivity) (by positivity) (fun s hs => ((h₁ h x' s hs).sub (h₁ h x s hs)).congr_deriv (sub_div _ _ _).symm)
      (fun s hs => ((h₂ h x' s hs).sub (h₂ h x s hs)).congr_deriv (sub_div _ _ _).symm) (fun s hs => ?_) (fun s hs => ?_)
      (by linarith) (by linarith) (by linarith) ?_ ?_ ht
    · simp only [Pi.sub_apply]
      have P := Real.rpow_nonneg hs.1.le (b + ε)
      have f1 := (e₁₁ 0 _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      have f2 := (e₁₂ 0 _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      have f3 := (g₁ h _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      rw [vc_zero, Real.rpow_zero, mul_one, dd_vc] at f1 f2
      rw [vc_zero, dd_vc] at f3
      obtain ⟨l1, l2, _, _⟩ := e _ (vc_mem hs x)
      have := key _ _ _ _ (v₁ h (vc s x)) _ (v₂ h (vc s x)) _ _ _ d₁ _ (s ^ (b + ε)) _ P n₁₁ n₁₂ l1 l2 f1 f2 (S1 h x' s hs).1 (S1 h x' s hs).2
        (f3.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (pw s hs) m₁) hD))
      simp only [add_sub_cancel] at this
      have g3 : ((c₁₁ + c₁₂) * K₁ + d₁) * D * s ^ (b + ε) ≤ B * D * s ^ (b + ε) := by
        refine mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right ?_ hD) P
        have := mul_nonneg (add_nonneg n₂₁ n₂₂) hK₁0
        rw [hB]; linarith
      refine le_trans (le_of_eq ?_) (this.trans (by linarith))
      congr 1; ring
    · simp only [Pi.sub_apply]
      have P := Real.rpow_nonneg hs.1.le (b + ε)
      have f1 := (e₂₁ 0 _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      have f2 := (e₂₂ 0 _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      have f3 := (g₂ h _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      rw [vc_zero, Real.rpow_zero, mul_one, dd_vc] at f1 f2
      rw [vc_zero, dd_vc] at f3
      obtain ⟨_, _, l1, l2⟩ := e _ (vc_mem hs x)
      have := key _ _ _ _ (v₁ h (vc s x)) _ (v₂ h (vc s x)) _ _ _ d₂ _ (s ^ (b + ε)) _ P n₂₁ n₂₂ l1 l2 f1 f2 (S1 h x' s hs).1 (S1 h x' s hs).2
        (f3.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (pw s hs) m₂) hD))
      simp only [add_sub_cancel] at this
      have g3 : ((c₂₁ + c₂₂) * K₁ + d₂) * D * s ^ (b + ε) ≤ B * D * s ^ (b + ε) := by
        refine mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right ?_ hD) P
        have := mul_nonneg (add_nonneg n₁₁ n₁₂) hK₁0
        rw [hB]; linarith
      refine le_trans (le_of_eq ?_) (this.trans (by linarith))
      congr 1; ring
    · have := (i₁ h (vc 1 x) (vc_mem (mem_singleton_self _) x) _ (vc_mem (mem_singleton_self _) x') rfl).2
      simp only [vc_zero, Real.one_rpow, mul_one, dd_vc] at this
      exact this.trans (mul_le_mul_of_nonneg_right (by linarith) hD)
    · have := (i₂ h (vc 1 x) (vc_mem (mem_singleton_self _) x) _ (vc_mem (mem_singleton_self _) x') rfl).2
      simp only [vc_zero, Real.one_rpow, mul_one, dd_vc] at this
      exact this.trans (mul_le_mul_of_nonneg_right (by linarith) hD)
  have fin : ∀ {t D X : ℝ}, t ∈ Ioc (0 : ℝ) 1 → 0 ≤ D → X ≤ K * ((V₁ + V₂) * D + B * D) * t ^ b → X ≤ (K₁ + K * (V₁ + V₂ + B)) * t ^ b * D :=
    fun {t D X} ht hD h => h.trans (by
      have : 0 ≤ K₁ * t ^ b * D := mul_nonneg (mul_nonneg hK₁0 (Real.rpow_nonneg ht.1.le _)) hD
      linarith)
  have fin1 : ∀ {t X : ℝ}, t ∈ Ioc (0 : ℝ) 1 → X ≤ K₁ * t ^ (b + ε) → X ≤ (K₁ + K * (V₁ + V₂ + B)) * t ^ b := fun {t X} ht h => by
    refine h.trans ((mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge ht.1 ht.2 (by linarith : b ≤ b + ε)) hK₁0).trans
      (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right (by positivity)) (Real.rpow_nonneg ht.1.le _)))
  exact ⟨Bd.of_vc (by positivity) fun h t ht x x' => ⟨fin1 ht (S1 h x t ht).1, fin ht (Finset.sum_nonneg fun _ _ => abs_nonneg _) (S2 h x x' t ht).1⟩,
    Bd.of_vc (by positivity) fun h t ht x x' => ⟨fin1 ht (S1 h x t ht).2, fin ht (Finset.sum_nonneg fun _ _ => abs_nonneg _) (S2 h x x' t ht).2⟩⟩

/-- **Systems without a forcing term**, with difference quotients in the direction `a`. -/
theorem Bd1.ode {a : Fin 3} {v₁ v₂ E₁₁ E₁₂ E₂₁ E₂₂ : V 3 → ℝ} {q₁ q₂ η b ε : ℝ} (hε : 0 < ε) (hη : 0 ≤ η)
    (h₁ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => v₁ (vc s x)) ((q₁ * v₁ (vc t x) +
      (E₁₁ (vc t x) * v₁ (vc t x) + E₁₂ (vc t x) * v₂ (vc t x))) / t) (Ioc 0 1) t)
    (h₂ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => v₂ (vc s x)) ((q₂ * v₂ (vc t x) +
      (E₂₁ (vc t x) * v₁ (vc t x) + E₂₂ (vc t x) * v₂ (vc t x))) / t) (Ioc 0 1) t)
    (e : ∀ z ∈ tslab 3 (Ioc 0 1), |E₁₁ z| ≤ η ∧ |E₁₂ z| ≤ η ∧ |E₂₁ z| ≤ η ∧ |E₂₂ z| ≤ η)
    (e₁₁ : Bd1 a (Ioc 0 1) 0 E₁₁) (e₁₂ : Bd1 a (Ioc 0 1) 0 E₁₂) (e₂₁ : Bd1 a (Ioc 0 1) 0 E₂₁) (e₂₂ : Bd1 a (Ioc 0 1) 0 E₂₂)
    (i₁ : Bd1 a {1} 0 v₁) (i₂ : Bd1 a {1} 0 v₂) (b₁ : b + 2 * η + 4 * ε ≤ q₁) (b₂ : b + 2 * η + 4 * ε ≤ q₂) :
    Bd1 a (Ioc 0 1) b v₁ ∧ Bd1 a (Ioc 0 1) b v₂ := by
  have hS := tslab_unit (subset_refl (Ioc (0 : ℝ) 1))
  obtain ⟨S₁, S₂⟩ := Bd.ode (v₁ := fun _ => v₁) (v₂ := fun _ => v₂) (G₁ := fun _ _ => 0) (G₂ := fun _ _ => 0) (a := b + 4 * ε) (b := b + 2 * ε)
    hε hη (fun _ x t ht => by simpa only [add_zero] using h₁ x t ht) (fun _ x t ht => by simpa only [add_zero] using h₂ x t ht)
    e e₁₁.1 e₁₂.1 e₂₁.1 e₂₂.1 Bd.zero Bd.zero i₁.1 i₂.1 (by linarith) (by linarith) (by linarith)
  have hG : ∀ {F F' : V 3 → ℝ}, Bd1 a (Ioc 0 1) 0 F → Bd1 a (Ioc 0 1) 0 F' →
      Bd (tslab 3 (Ioc 0 1)) (0 + (b + 2 * ε)) fun h z => Dq a F h z * v₁ (shf a h z) + Dq a F' h z * v₂ (shf a h z) :=
    fun hF hF' => (hF.2.mul hS S₁.shift).add (hF'.2.mul hS S₂.shift)
  obtain ⟨D₁, D₂⟩ := Bd.ode (v₁ := Dq a v₁) (v₂ := Dq a v₂) (b := b) hε hη (fun h x t ht => by
      have := ((h₁ (x + Pi.single a h) t ht).sub (h₁ x t ht)).div_const h
      simp only [Dq, shf_vc]
      exact this.congr_deriv (by ring))
    (fun h x t ht => by
      have := ((h₂ (x + Pi.single a h) t ht).sub (h₂ x t ht)).div_const h
      simp only [Dq, shf_vc]
      exact this.congr_deriv (by ring))
    e e₁₁.1 e₁₂.1 e₂₁.1 e₂₂.1 (hG e₁₁ e₁₂) (hG e₂₁ e₂₂) i₁.2 i₂.2 (by linarith) (by linarith) (by linarith)
  exact ⟨⟨S₁.mono hS (by linarith), D₁⟩, ⟨S₂.mono hS (by linarith), D₂⟩⟩

/-! ## Limits for `t → 0` -/

/-- `|t φ'| ≤ C t^g`, `g > 0`: the oscillation of `φ` near `t = 0` is at most `(C/g) t^g`. -/
theorem osc {φ r : ℝ → ℝ} {C g : ℝ} (hg : 0 < g) (hφ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt φ (r t / t) (Ioc 0 1) t)
    (hr : ∀ t ∈ Ioc (0 : ℝ) 1, |r t| ≤ C * t ^ g) {s t : ℝ} (hs : s ∈ Ioc (0 : ℝ) 1) (ht : t ∈ Ioc (0 : ℝ) 1) (hst : s ≤ t) :
    |φ t - φ s| ≤ C / g * t ^ g - C / g * s ^ g := by
  have key : ∀ σ : ℝ, |σ| ≤ 1 → 0 ≤ (C / g * t ^ g + σ * φ t) - (C / g * s ^ g + σ * φ s) := fun σ hσ => by
    refine sub_nonneg.2 (mono_pow (F := fun u => C / g * u ^ g + σ * φ u) (F' := fun u => C / g * (g * u ^ (g - 1)) + σ * (r u / u)) (fun u hu => ?_)
      (fun u hu => ?_) hs ht hst)
    · exact (((Real.hasDerivAt_rpow_const (Or.inl hu.1.ne')).hasDerivWithinAt).const_mul _).add ((hφ u hu).const_mul σ)
    · have h1 := hr u (Ioo_subset_Ioc_self hu)
      have e1 : C / g * (g * u ^ (g - 1)) + σ * (r u / u) = (C * u ^ g + σ * r u) / u := by
        rw [Real.rpow_sub_one hu.1.ne']; field_simp
      rw [e1]
      refine div_nonneg ?_ hu.1.le
      have h2 : |σ * r u| ≤ |r u| := by rw [abs_mul]; exact mul_le_of_le_one_left (abs_nonneg _) hσ
      linarith [neg_abs_le (σ * r u)]
  have h1 := key 1 (by simp)
  have h2 := key (-1) (by simp)
  rw [abs_le]; constructor <;> linarith

theorem rpow_lim {g : ℝ} (hg : 0 < g) (C : ℝ) : Tendsto (fun t : ℝ => C * t ^ g) (𝓝[>] 0) (𝓝 0) := by
  have h := ((Real.continuousAt_rpow_const (0 : ℝ) g (Or.inr hg.le)).tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi 0))).const_mul C
  rwa [Real.zero_rpow hg.ne', mul_zero] at h

theorem osc_lim {φ r : ℝ → ℝ} {C g : ℝ} (hg : 0 < g) (hφ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt φ (r t / t) (Ioc 0 1) t)
    (hr : ∀ t ∈ Ioc (0 : ℝ) 1, |r t| ≤ C * t ^ g) : ∃ L, Tendsto φ (𝓝[>] 0) (𝓝 L) :=
  KasnerOn.exists_lim_of_dom (rpow_lim hg (C / g)) (Ioo_mem_nhdsGT one_pos) fun s hs t ht => by
    rcases le_total s t with h | h
    · rw [abs_sub_comm, abs_sub_comm (C / g * _)]
      exact (osc hg hφ hr (Ioo_subset_Ioc_self hs) (Ioo_subset_Ioc_self ht) h).trans (le_abs_self _)
    · exact (osc hg hφ hr (Ioo_subset_Ioc_self ht) (Ioo_subset_Ioc_self hs) h).trans (le_abs_self _)

theorem osc_bound {φ r : ℝ → ℝ} {C g L : ℝ} (hg : 0 < g) (hφ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt φ (r t / t) (Ioc 0 1) t)
    (hr : ∀ t ∈ Ioc (0 : ℝ) 1, |r t| ≤ C * t ^ g) (hL : Tendsto φ (𝓝[>] 0) (𝓝 L)) {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) :
    |φ t - L| ≤ C / g * t ^ g := by
  have h1 := ((tendsto_const_nhds (x := φ t)).sub hL).abs
  have h2 := (tendsto_const_nhds (x := C / g * t ^ g)).sub (rpow_lim hg (C / g))
  rw [sub_zero] at h2
  refine le_of_tendsto_of_tendsto h1 h2 ?_
  filter_upwards [Ioo_mem_nhdsGT ht.1] with s hs using osc hg hφ hr ⟨hs.1, hs.2.le.trans ht.2⟩ ht hs.2.le

/-- **Convergence with a rate**, with the Lipschitz bound in space. -/
theorem Bd.lim {F R : ℝ → V 3 → ℝ} {L : ℝ → (Fin 3 → ℝ) → ℝ} {g : ℝ} (hg : 0 < g)
    (hF : ∀ h x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => F h (vc s x)) (R h (vc t x) / t) (Ioc 0 1) t)
    (hR : Bd (tslab 3 (Ioc 0 1)) g R) (hL : ∀ h x, Tendsto (fun t => F h (vc t x)) (𝓝[>] 0) (𝓝 (L h x))) :
    Bd (tslab 3 (Ioc 0 1)) g fun h z => F h z - L h fun j => z j.succ := by
  obtain ⟨C, hC, H⟩ := hR
  refine Bd.of_vc (C := C / g) (by positivity) fun h t ht x x' => ⟨?_, ?_⟩
  · exact osc_bound hg (hF h x) (fun s hs => (H h _ (vc_mem hs x) _ (vc_mem hs x) rfl).1) (hL h x) ht
  · have hd : ∀ s ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => F h (vc s x') - F h (vc s x)) ((R h (vc s x') - R h (vc s x)) / s) (Ioc 0 1) s :=
      fun s hs => ((hF h x' s hs).sub (hF h x s hs)).congr_deriv (sub_div _ _ _).symm
    have := osc_bound (C := C * ∑ j, |x' j - x j|) hg hd (fun s hs => by
      have := (H h _ (vc_mem hs x) _ (vc_mem hs x') rfl).2
      rw [vc_zero, dd_vc] at this; linarith) ((hL h x').sub (hL h x)) ht
    simp only [vc_succ]
    rw [show ∀ a b c d : ℝ, a - b - (c - d) = a - c - (b - d) from fun _ _ _ _ => by ring]
    refine this.trans (le_of_eq (by ring))

set_option maxHeartbeats 1600000 in
/-- **Steps 1 and 2 of Lemma U.** See the head of the file. -/
theorem system_decay {a : Fin 3} {A₁ A₂ B₁ B₂ E₁₁ E₁₂ E₂₁ E₂₂ : V 3 → ℝ} {q₁ q₂ ε : ℝ} (hε : 0 < ε) (hq : q₁ + 30 * ε ≤ q₂)
    (hA₁ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => A₁ (vc s x)) ((q₁ * A₁ (vc t x) +
      (E₁₁ (vc t x) * A₁ (vc t x) + E₁₂ (vc t x) * A₂ (vc t x))) / t) (Ioc 0 1) t)
    (hA₂ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => A₂ (vc s x)) ((q₂ * A₂ (vc t x) +
      (E₂₁ (vc t x) * A₁ (vc t x) + E₂₂ (vc t x) * A₂ (vc t x))) / t) (Ioc 0 1) t)
    (hB₁ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => B₁ (vc s x)) ((q₁ * B₁ (vc t x) +
      (E₁₁ (vc t x) * B₁ (vc t x) + E₁₂ (vc t x) * B₂ (vc t x))) / t) (Ioc 0 1) t)
    (hB₂ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => B₂ (vc s x)) ((q₂ * B₂ (vc t x) +
      (E₂₁ (vc t x) * B₁ (vc t x) + E₂₂ (vc t x) * B₂ (vc t x))) / t) (Ioc 0 1) t)
    (e : ∀ z ∈ tslab 3 (Ioc 0 1), |E₁₁ z| ≤ ε / 8 ∧ |E₁₂ z| ≤ ε / 8 ∧ |E₂₁ z| ≤ ε / 8 ∧ |E₂₂ z| ≤ ε / 8)
    (e₁₁ : Bd1 a (Ioc 0 1) 0 E₁₁) (e₁₂ : Bd1 a (Ioc 0 1) 0 E₁₂) (e₂₁ : Bd1 a (Ioc 0 1) 0 E₂₁) (e₂₂ : Bd1 a (Ioc 0 1) 0 E₂₂)
    (iA₁ : Bd1 a {1} 0 A₁) (iA₂ : Bd1 a {1} 0 A₂) (iB₁ : Bd1 a {1} 0 B₁) (iB₂ : Bd1 a {1} 0 B₂)
    (jA : ∀ x, (1 / 2 : ℝ) ^ 2 ≤ A₁ (vc 1 x) ^ 2 - A₂ (vc 1 x) ^ 2)
    (jd : ∀ x, (1 / 2 : ℝ) ^ 2 ≤ (A₁ (vc 1 x) * B₂ (vc 1 x) - A₂ (vc 1 x) * B₁ (vc 1 x)) ^ 2) :
    ∃ m : (Fin 3 → ℝ) → ℝ, (∀ x, Tendsto (fun t => B₁ (vc t x) * (A₁ (vc t x))⁻¹) (𝓝[>] 0) (𝓝 (m x))) ∧
      Bd1 a {1} 0 (fun z => m fun j => z j.succ) ∧
      Bd1 a (Ioc 0 1) (q₁ - 2 * ε) A₁ ∧ Bd1 a (Ioc 0 1) (q₁ - 2 * ε) A₂ ∧
      Bd (tslab 3 (Ioc 0 1)) (q₂ - 24 * ε) (fun _ z => B₁ z - (m fun j => z j.succ) * A₁ z) ∧
      Bd (tslab 3 (Ioc 0 1)) (q₂ - 24 * ε) (fun _ z => B₂ z - (m fun j => z j.succ) * A₂ z) ∧
      ∀ z ∈ tslab 3 (Ioc 0 1), 1 / 2 * z 0 ^ (q₁ + q₂ + ε) ≤ |A₁ z * B₂ z - A₂ z * B₁ z| := by
  have hI := subset_refl (Ioc (0 : ℝ) 1)
  have hS := tslab_unit hI
  have h1I : ({1} : Set ℝ) ⊆ Ioc 0 1 := singleton_subset_iff.2 (right_mem_Ioc.2 one_pos)
  -- the first column
  obtain ⟨a₁, a₂⟩ := Bd1.ode (b := q₁ - 2 * ε) (ε := ε / 4) (by linarith) (by linarith) hA₁ hA₂ e e₁₁ e₁₂ e₂₁ e₂₂ iA₁ iA₂ (by linarith) (by linarith)
  have lA : ∀ z ∈ tslab 3 (Ioc 0 1), 1 / 2 * z 0 ^ (q₁ + ε) ≤ |A₁ z| := fun z hz => by
    have := ode_lower (η := ε / 8) (δ := ε) (q₁ := q₁) (q₂ := q₂) (by linarith) (by linarith) (by linarith) (hA₁ fun j => z j.succ) (hA₂ fun j => z j.succ)
      (fun s hs => ?_) (fun s hs => ?_) (jA _) hz
    · rwa [vc_eta] at this
    · obtain ⟨l1, l2, _, _⟩ := e _ (vc_mem hs fun j => z j.succ)
      rw [add_sub_cancel_left]
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul, abs_mul, mul_add]
      exact add_le_add (mul_le_mul_of_nonneg_right l1 (abs_nonneg _)) (mul_le_mul_of_nonneg_right l2 (abs_nonneg _))
    · obtain ⟨_, _, l1, l2⟩ := e _ (vc_mem hs fun j => z j.succ)
      rw [add_sub_cancel_left]
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul, abs_mul, mul_add]
      exact add_le_add (mul_le_mul_of_nonneg_right l1 (abs_nonneg _)) (mul_le_mul_of_nonneg_right l2 (abs_nonneg _))
  have nA : ∀ z ∈ tslab 3 (Ioc 0 1), A₁ z ≠ 0 := fun z hz h0 => by
    have := lA z hz
    rw [h0, abs_zero] at this
    exact absurd this (not_le.2 (mul_pos (by norm_num) (Real.rpow_pos_of_pos (hS z hz).1 _)))
  have iA : Bd1 a (Ioc 0 1) (q₁ * (-1) - 10 * ε) fun z => (A₁ z)⁻¹ :=
    (a₁.inv hI (c := 1 / 2) (b' := q₁ + ε) (by norm_num) (by linarith) lA).mono hI (by linarith)
  -- the determinant
  let d : V 3 → ℝ := fun z => A₁ z * B₂ z - A₂ z * B₁ z
  have hd : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => d (vc s x)) (((q₁ + q₂) * d (vc t x) +
      ((E₁₁ (vc t x) + E₂₂ (vc t x)) * d (vc t x) + 0 * 0)) / t) (Ioc 0 1) t := fun x t ht =>
    (((hA₁ x t ht).mul (hB₂ x t ht)).sub ((hA₂ x t ht).mul (hB₁ x t ht))).congr_deriv (by simp only [d]; ring)
  have eT : ∀ z ∈ tslab 3 (Ioc 0 1), |E₁₁ z + E₂₂ z| ≤ ε / 4 := fun z hz => by
    obtain ⟨l1, _, _, l2⟩ := e z hz
    exact (abs_add_le _ _).trans (by linarith)
  have id1 : Bd1 a {1} 0 d := by
    have := ((iA₁.mul h1I iB₂).sub (iA₂.mul h1I iB₁)); rwa [add_zero] at this
  have dB : Bd1 a (Ioc 0 1) (q₁ + q₂ - 2 * ε) d :=
    (Bd1.ode (v₂ := fun _ => 0) (E₂₁ := fun _ => 0) (E₂₂ := fun _ => 0) (E₁₂ := fun _ => 0) (b := q₁ + q₂ - 2 * ε) (ε := ε / 4) (η := ε / 4)
      (q₂ := q₁ + q₂) (by linarith) (by linarith) hd
      (fun x t _ => (hasDerivWithinAt_const _ _ _).congr_deriv (by simp)) (fun z hz => ⟨eT z hz, by simp; linarith, by simp; linarith, by simp; linarith⟩)
      (e₁₁.add e₂₂) (Bd1.const 0) (Bd1.const 0) (Bd1.const 0) id1 (Bd1.const 0) (by linarith) (by linarith)).1
  have ld : ∀ z ∈ tslab 3 (Ioc 0 1), 1 / 2 * z 0 ^ (q₁ + q₂ + ε) ≤ |d z| := fun z hz => by
    have := ode_lower (η := ε / 4) (δ := ε) (q₁ := q₁ + q₂) (q₂ := q₁ + q₂ + 2 * ε) (v₂ := fun _ => 0) (g₂ := fun _ => 0) (c := 1 / 2) (by linarith) (by linarith)
      (by linarith) (hd fun j => z j.succ) (fun t _ => (hasDerivWithinAt_const _ _ _).congr_deriv (by simp)) (fun s hs => ?_) (fun s hs => ?_) ?_ hz
    · rwa [vc_eta] at this
    · rw [add_sub_cancel_left, mul_zero, add_zero, abs_mul, abs_zero, add_zero]
      exact mul_le_mul_of_nonneg_right (eT _ (vc_mem hs _)) (abs_nonneg _)
    · simp only [mul_zero, sub_zero, abs_zero, add_zero]; positivity
    · have := jd fun j => z j.succ
      simp only [d]; linarith
  -- the ratio of the first components
  let μ : V 3 → ℝ := fun z => B₁ z * (A₁ z)⁻¹
  let K : V 3 → ℝ := fun z => E₁₂ z * (d z * ((A₁ z)⁻¹ * (A₁ z)⁻¹))
  have hK : Bd1 a (Ioc 0 1) (q₂ - q₁ - 22 * ε) K := (e₁₂.mul hI (dB.mul hI (iA.mul hI iA))).mono hI (by linarith)
  have hμ : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => μ (vc s x)) (K (vc t x) / t) (Ioc 0 1) t := fun x t ht => by
    have n1 := nA _ (vc_mem ht x)
    have n2 := ht.1.ne'
    refine ((hB₁ x t ht).mul ((hA₁ x t ht).inv n1)).congr_deriv ?_
    simp only [K, d, Pi.inv_apply]
    field_simp
    ring
  have hg : 0 < q₂ - q₁ - 22 * ε := by linarith
  obtain ⟨CK, hCK, HK⟩ := hK.1
  choose m hm using fun x => osc_lim hg (hμ x) fun t ht => (HK 0 _ (vc_mem ht x) _ (vc_mem ht x) rfl).1
  have L1 : Bd (tslab 3 (Ioc 0 1)) (q₂ - q₁ - 22 * ε) fun _ z => μ z - m fun j => z j.succ :=
    Bd.lim (F := fun _ => μ) (L := fun _ => m) hg (fun _ => hμ) hK.1 fun _ => hm
  have L2 : Bd (tslab 3 (Ioc 0 1)) (q₂ - q₁ - 22 * ε) fun h z => Dq a μ h z - Dq a (fun z => m fun j => z j.succ) h z := by
    have := Bd.lim (F := Dq a μ) (L := fun h x => (m (x + Pi.single a h) - m x) / h) hg (fun h x t ht => ?_) hK.2 fun h x => ?_
    · refine this.congr fun h z _ => ?_
      simp only [Dq]; congr 4
      ext j; simp [shf, Pi.single_apply, Fin.succ_inj]
    · have := ((hμ (x + Pi.single a h) t ht).sub (hμ x t ht)).div_const h
      simp only [Dq, shf_vc]
      exact this.congr_deriv (by ring)
    · simp only [Dq, shf_vc]
      exact ((hm _).sub (hm x)).div_const h
  have one : ∀ {b : ℝ} {f : ℝ → V 3 → ℝ}, Bd (tslab 3 (Ioc 0 1)) b f → Bd (tslab 3 {1}) 0 f := fun {b f} ⟨C, hC, H⟩ =>
    ⟨C, hC, fun h z hz z' hz' e => by
      have hz1 : z 0 = 1 := hz
      have := H h z (h1I hz) z' (h1I hz') e
      rw [hz1, Real.one_rpow] at this ⊢; exact this⟩
  have hμ1 : Bd1 a {1} 0 μ := by
    have := iB₁.mul h1I (show Bd1 a {1} 0 _ from ⟨one iA.1, one iA.2⟩); rwa [add_zero] at this
  refine ⟨m, hm, ⟨(hμ1.1.sub (one L1)).congr fun h z _ => by ring, (hμ1.2.sub (one L2)).congr fun h z _ => by ring⟩, a₁, a₂, ?_, ?_, ld⟩
  · refine ((L1.mul hS a₁.1).mono hS (by linarith)).congr fun h z hz => ?_
    have := nA z hz
    simp only [μ]; field_simp
  · refine (((dB.1.mul hS iA.1).mono hS (show q₂ - 24 * ε ≤ _ by linarith)).add ((L1.mul hS a₂.1).mono hS (by linarith))).congr fun h z hz => ?_
    have := nA z hz
    simp only [μ, d]; field_simp; ring

end Flrw.Gen
