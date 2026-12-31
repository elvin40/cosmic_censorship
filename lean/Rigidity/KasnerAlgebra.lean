import Mathlib

/-! # Kasner exponents and the algebra of the tidal form (Section 49)

The tidal form here is written in the orthonormal frame `∂_T, T^{-pᵢ}∂ᵢ`. `Rigidity.KasnerCurvature`
derives this expression from the metric. -/

namespace Rigidity

/-- The Kasner relations. -/
def IsKasner (p : Fin 3 → ℝ) : Prop :=
  p 0 + p 1 + p 2 = 1 ∧ p 0 ^ 2 + p 1 ^ 2 + p 2 ^ 2 = 1

namespace IsKasner

variable {p : Fin 3 → ℝ} (h : IsKasner p)
include h

theorem pairs : p 0 * p 1 + p 1 * p 2 + p 0 * p 2 = 0 := by
  obtain ⟨h1, h2⟩ := h
  have : (p 0 + p 1 + p 2) ^ 2 = 1 := by rw [h1]; norm_num
  linarith

/-- The product of the exponents is not positive. -/
theorem prod_eq : p 0 * p 1 * p 2 = -(p 2 ^ 2 * (1 - p 2)) := by
  have h1 := h.1
  linear_combination p 2 * h.pairs - p 2 ^ 2 * h1

/-- **Repeated exponents.** Two exponents are equal exactly for the triples `(2/3, 2/3, -1/3)` and
`(0, 0, 1)`, up to order. (The second triple is flat.) Stated for the pair `0, 1`. -/
theorem repeated (he : p 0 = p 1) :
    (p 0 = 2 / 3 ∧ p 1 = 2 / 3 ∧ p 2 = -1 / 3) ∨ (p 0 = 0 ∧ p 1 = 0 ∧ p 2 = 1) := by
  have h1 := h.1
  have h3 : p 0 * (3 * p 0 - 2) = 0 := by
    have := h.pairs
    rw [← he] at this h1
    linear_combination -this + 2 * p 0 * h1
  rcases mul_eq_zero.1 h3 with h4 | h4
  · right; exact ⟨h4, he ▸ h4, by linarith⟩
  · left; exact ⟨by linarith, by linarith, by linarith⟩

end IsKasner

/-- The Kasner relations do not depend on the order of the exponents. -/
theorem IsKasner.perm {p : Fin 3 → ℝ} (h : IsKasner p) (s : Equiv.Perm (Fin 3)) :
    IsKasner (p ∘ s) := by
  constructor
  · have := Equiv.sum_comp s p
    simp only [Fin.sum_univ_three] at this
    simpa [this] using h.1
  · have := Equiv.sum_comp s fun i => p i ^ 2
    simp only [Fin.sum_univ_three] at this
    simpa [this] using h.2

/-- If the exponents are pairwise distinct, none is zero. -/
theorem IsKasner.ne_zero {p : Fin 3 → ℝ} (h : IsKasner p) (hd : Function.Injective p)
    (i : Fin 3) : p i ≠ 0 := by
  -- one representative case
  have key : ∀ q : Fin 3 → ℝ, IsKasner q → Function.Injective q → q 2 ≠ 0 := by
    intro q hq hqd h0
    have h1 := hq.pairs
    rw [h0] at h1
    rcases mul_eq_zero.1 (show q 0 * q 1 = 0 by linarith) with h2 | h2
    · exact absurd (hqd (h2.trans h0.symm)) (by decide)
    · exact absurd (hqd (h2.trans h0.symm)) (by decide)
  have := key _ (h.perm (Equiv.swap 2 i)) (hd.comp (Equiv.swap 2 i).injective)
  simpa using this

/-- **Signs.** If the exponents are pairwise distinct, exactly one of them is negative and the other
two are positive. -/
theorem IsKasner.exactly_one_neg {p : Fin 3 → ℝ} (h : IsKasner p) (hd : Function.Injective p) :
    ∃! i, p i < 0 := by
  have n0 := h.ne_zero hd 0
  have n1 := h.ne_zero hd 1
  have n2 := h.ne_zero hd 2
  have h1 := h.1
  have h2 := h.2
  have hpr := h.prod_eq
  have hneg : p 0 * p 1 * p 2 < 0 := by
    rw [hpr]
    have : p 2 < 1 := by
      have := sq_pos_of_ne_zero n0
      nlinarith [sq_nonneg (p 1)]
    have := mul_pos (sq_pos_of_ne_zero n2) (sub_pos.2 this)
    linarith
  have hpair := h.pairs
  rcases lt_or_gt_of_ne n0 with a | a <;> rcases lt_or_gt_of_ne n1 with b | b <;>
    rcases lt_or_gt_of_ne n2 with c | c
  -- the eight sign patterns
  · exfalso; linarith
  · exfalso; nlinarith [mul_pos_of_neg_of_neg a b, mul_pos (mul_pos_of_neg_of_neg a b) c]
  · exfalso; nlinarith [mul_pos_of_neg_of_neg a c, mul_pos (mul_pos_of_neg_of_neg a c) b]
  · exact ⟨0, a, fun j hj => by fin_cases j <;> simp at hj ⊢ <;> linarith⟩
  · exfalso; nlinarith [mul_pos_of_neg_of_neg b c, mul_pos (mul_pos_of_neg_of_neg b c) a]
  · exact ⟨1, b, fun j hj => by fin_cases j <;> simp at hj ⊢ <;> linarith⟩
  · exact ⟨2, c, fun j hj => by fin_cases j <;> simp at hj ⊢ <;> linarith⟩
  · exfalso; linarith [mul_pos (mul_pos a b) c]

/-- `T²` times `R(X,Y,X,Y)` for the Kasner metric, `X = (L₀,L)`, `Y = (E₀,E)` in the orthonormal
frame. The time-space planes have sectional component `pᵢ(1-pᵢ)`, the space-space planes `pᵢpⱼ`. -/
def tidal (p : Fin 3 → ℝ) (L₀ : ℝ) (L : Fin 3 → ℝ) (E₀ : ℝ) (E : Fin 3 → ℝ) : ℝ :=
  p 0 * (1 - p 0) * (L₀ * E 0 - L 0 * E₀) ^ 2 + p 1 * (1 - p 1) * (L₀ * E 1 - L 1 * E₀) ^ 2 +
  p 2 * (1 - p 2) * (L₀ * E 2 - L 2 * E₀) ^ 2 +
  p 0 * p 1 * (L 0 * E 1 - L 1 * E 0) ^ 2 + p 0 * p 2 * (L 0 * E 2 - L 2 * E 0) ^ 2 +
  p 1 * p 2 * (L 1 * E 2 - L 2 * E 1) ^ 2

/-- Condition (49.1) at one point: `R(L,E,L,E) = 0` for every `E ⊥ L`. -/
def TidalZero (p : Fin 3 → ℝ) (L₀ : ℝ) (L : Fin 3 → ℝ) : Prop :=
  ∀ (E₀ : ℝ) (E : Fin 3 → ℝ), -(L₀ * E₀) + (L 0 * E 0 + L 1 * E 1 + L 2 * E 2) = 0 →
    tidal p L₀ L E₀ E = 0

/-- The space-space component `pᵢpⱼ` is minus the electric eigenvalue `pₖ(1-pₖ)` (Ricci flatness). -/
theorem IsKasner.magnetic {p : Fin 3 → ℝ} (h : IsKasner p) :
    p 0 * p 1 = -(p 2 * (1 - p 2)) ∧ p 0 * p 2 = -(p 1 * (1 - p 1)) ∧
      p 1 * p 2 = -(p 0 * (1 - p 0)) := by
  have h1 := h.1
  have h2 := h.pairs
  exact ⟨by linear_combination h2 - p 2 * h1, by linear_combination h2 - p 1 * h1,
    by linear_combination h2 - p 0 * h1⟩

/-- The electric eigenvalues are distinct: their differences are `(pᵢ-pⱼ)pₖ`. -/
theorem IsKasner.eig_ne {p : Fin 3 → ℝ} (h : IsKasner p) (hd : Function.Injective p) :
    p 0 * (1 - p 0) ≠ p 1 * (1 - p 1) ∧ p 0 * (1 - p 0) ≠ p 2 * (1 - p 2) ∧
      p 1 * (1 - p 1) ≠ p 2 * (1 - p 2) := by
  have h1 := h.1
  refine ⟨fun e => ?_, fun e => ?_, fun e => ?_⟩
  · exact mul_ne_zero (sub_ne_zero.2 (hd.ne (by decide : (0 : Fin 3) ≠ 1))) (h.ne_zero hd 2)
      (by linear_combination e + (p 0 - p 1) * h1)
  · exact mul_ne_zero (sub_ne_zero.2 (hd.ne (by decide : (0 : Fin 3) ≠ 2))) (h.ne_zero hd 1)
      (by linear_combination e + (p 0 - p 2) * h1)
  · exact mul_ne_zero (sub_ne_zero.2 (hd.ne (by decide : (1 : Fin 3) ≠ 2))) (h.ne_zero hd 0)
      (by linear_combination e + (p 1 - p 2) * h1)

section relations

variable {p : Fin 3 → ℝ} (h : IsKasner p) {L₀ : ℝ} {L : Fin 3 → ℝ}
  (hnull : L₀ ^ 2 = L 0 ^ 2 + L 1 ^ 2 + L 2 ^ 2) (hz : TidalZero p L₀ L)
include h hnull hz

/-- (49.1) excludes null directions with three nonzero components. -/
theorem TidalZero.some_zero (hd : Function.Injective p) (hL : L₀ ≠ 0) :
    L 0 = 0 ∨ L 1 = 0 ∨ L 2 = 0 := by
  by_contra hne
  push Not at hne
  obtain ⟨n0, n1, n2⟩ := hne
  have e0 := hz 0 ![0, L 2, -L 1] (by simp; ring)
  have e1 := hz 0 ![-L 2, 0, L 0] (by simp; ring)
  have e2 := hz 0 ![L 1, -L 0, 0] (by simp; ring)
  have e01 := hz 0 ![-L 2, L 2, L 0 - L 1] (by simp; ring)
  have e02 := hz 0 ![L 1, L 2 - L 0, -L 1] (by simp; ring)
  obtain ⟨m2, m1, m0⟩ := h.magnetic
  simp only [tidal, m0, m1, m2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    at e0 e1 e2 e01 e02
  have hdd := (h.eig_ne hd).2.2
  have htr : p 0 * (1 - p 0) + p 1 * (1 - p 1) + p 2 * (1 - p 2) = 0 := by
    linear_combination h.1 - h.2
  generalize p 0 * (1 - p 0) = d0 at *
  generalize p 1 * (1 - p 1) = d1 at *
  generalize p 2 * (1 - p 2) = d2 at *
  have r2 : L 0 * L 1 * (2 * L₀ ^ 2 * d2 + (d0 * L 0 ^ 2 + d1 * L 1 ^ 2 + d2 * L 2 ^ 2)) = 0 := by
    linear_combination (-1 / 2) * (e01 - e0 - e1) + d2 * L 0 * L 1 * hnull +
      L 0 * L 1 * (L 0 ^ 2 + L 1 ^ 2 + L 2 ^ 2) * htr
  have r1 : L 0 * L 2 * (2 * L₀ ^ 2 * d1 + (d0 * L 0 ^ 2 + d1 * L 1 ^ 2 + d2 * L 2 ^ 2)) = 0 := by
    linear_combination (-1 / 2) * (e02 - e0 - e2) + d1 * L 0 * L 2 * hnull +
      L 0 * L 2 * (L 0 ^ 2 + L 1 ^ 2 + L 2 ^ 2) * htr
  have s2 := (mul_eq_zero.1 r2).resolve_left (mul_ne_zero n0 n1)
  have s1 := (mul_eq_zero.1 r1).resolve_left (mul_ne_zero n0 n2)
  exact mul_ne_zero (pow_ne_zero 2 hL) (sub_ne_zero.2 hdd) (by linarith)

/-- If one component of the null direction vanishes, (49.1) fixes the ratio of the two others. -/
theorem TidalZero.ratio (hL : L₀ ≠ 0) :
    (L 0 = 0 → (p 1 * (1 - p 1) - p 0 * (1 - p 0)) * L 2 ^ 2 =
      (p 0 * (1 - p 0) - p 2 * (1 - p 2)) * L 1 ^ 2) ∧
    (L 1 = 0 → (p 0 * (1 - p 0) - p 1 * (1 - p 1)) * L 2 ^ 2 =
      (p 1 * (1 - p 1) - p 2 * (1 - p 2)) * L 0 ^ 2) ∧
    (L 2 = 0 → (p 0 * (1 - p 0) - p 2 * (1 - p 2)) * L 1 ^ 2 =
      (p 2 * (1 - p 2) - p 1 * (1 - p 1)) * L 0 ^ 2) := by
  have e0 := hz 0 ![0, L 2, -L 1] (by simp; ring)
  have e1 := hz 0 ![-L 2, 0, L 0] (by simp; ring)
  have e2 := hz 0 ![L 1, -L 0, 0] (by simp; ring)
  obtain ⟨m2, m1, m0⟩ := h.magnetic
  simp only [tidal, m0, m1, m2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    at e0 e1 e2
  generalize p 0 * (1 - p 0) = d0 at *
  generalize p 1 * (1 - p 1) = d1 at *
  generalize p 2 * (1 - p 2) = d2 at *
  have hN := pow_ne_zero 2 hL
  refine ⟨fun hc => ?_, fun hc => ?_, fun hc => ?_⟩ <;> simp only [hc] at hnull e0 e1 e2 ⊢ <;>
    refine mul_left_cancel₀ hN ?_
  · linear_combination e0 - d0 * (L 1 ^ 2 + L 2 ^ 2) * hnull
  · linear_combination e1 - d1 * (L 0 ^ 2 + L 2 ^ 2) * hnull
  · linear_combination e2 - d2 * (L 0 ^ 2 + L 1 ^ 2) * hnull

end relations

/-- A fixed ratio of two powers `x T^(-q)`, `y T^(-r)` with `q ≠ r` can hold at one time only. -/
theorem ratio_once {α β x y q r T₁ T₂ : ℝ} (hα : α ≠ 0) (hβ : β ≠ 0) (hqr : q ≠ r)
    (hxy : ¬(x = 0 ∧ y = 0)) (h1 : 0 < T₁) (h2 : 0 < T₂) (hT : T₁ ≠ T₂)
    (e1 : α * (x * T₁ ^ (-q)) ^ 2 = β * (y * T₁ ^ (-r)) ^ 2)
    (e2 : α * (x * T₂ ^ (-q)) ^ 2 = β * (y * T₂ ^ (-r)) ^ 2) : False := by
  have hx : x ≠ 0 := by
    rintro rfl
    have := (Real.rpow_pos_of_pos h1 (-r)).ne'
    simp [hβ, this] at e1
    exact hxy ⟨rfl, e1⟩
  have key : ∀ T : ℝ, 0 < T → α * (x * T ^ (-q)) ^ 2 = β * (y * T ^ (-r)) ^ 2 →
      α * x ^ 2 * (T ^ (r - q)) ^ 2 = β * y ^ 2 := by
    intro T hT e
    have hr := (Real.rpow_pos_of_pos hT (-r)).ne'
    have : T ^ (-q) = T ^ (r - q) * T ^ (-r) := by rw [← Real.rpow_add hT]; ring_nf
    rw [this] at e
    refine mul_right_cancel₀ (pow_ne_zero 2 hr) ?_
    linear_combination e
  have h3 := (key T₁ h1 e1).trans (key T₂ h2 e2).symm
  have h4 := mul_left_cancel₀ (mul_ne_zero hα (pow_ne_zero 2 hx)) h3
  have p1 := Real.rpow_pos_of_pos h1 (r - q)
  have p2 := Real.rpow_pos_of_pos h2 (r - q)
  have h5 := (pow_left_inj₀ p1.le p2.le two_ne_zero).1 h4
  exact hT ((Real.rpow_left_inj h1.le h2.le (sub_ne_zero.2 hqr.symm)).1 h5)

/-- **Kasner step of Section 49, algebraic form.** Let the exponents be pairwise distinct. A null
geodesic of the Kasner metric has frame components `cᵢ T^(-pᵢ)` with constants `cᵢ`, not all zero.
Condition (49.1), `R(L,E,L,E) = 0` for every `E ⊥ L`, cannot hold at two different times `T`. -/
theorem tidalZero_at_most_once {p : Fin 3 → ℝ} (h : IsKasner p) (hd : Function.Injective p)
    {c : Fin 3 → ℝ} (hc : c ≠ 0) {T₁ T₂ L₁ L₂ : ℝ} (h1 : 0 < T₁) (h2 : 0 < T₂) (hT : T₁ ≠ T₂)
    (n1 : L₁ ^ 2 = (c 0 * T₁ ^ (-p 0)) ^ 2 + (c 1 * T₁ ^ (-p 1)) ^ 2 + (c 2 * T₁ ^ (-p 2)) ^ 2)
    (n2 : L₂ ^ 2 = (c 0 * T₂ ^ (-p 0)) ^ 2 + (c 1 * T₂ ^ (-p 1)) ^ 2 + (c 2 * T₂ ^ (-p 2)) ^ 2)
    (z1 : TidalZero p L₁ fun i => c i * T₁ ^ (-p i))
    (z2 : TidalZero p L₂ fun i => c i * T₂ ^ (-p i)) : False := by
  have hpos : ∀ {T : ℝ}, 0 < T → ∀ i, T ^ (-p i) ≠ 0 := fun hT i =>
    (Real.rpow_pos_of_pos hT _).ne'
  have hne : ∀ {T L : ℝ}, 0 < T → L ^ 2 = (c 0 * T ^ (-p 0)) ^ 2 + (c 1 * T ^ (-p 1)) ^ 2 +
      (c 2 * T ^ (-p 2)) ^ 2 → L ≠ 0 := by
    rintro T L hT hn rfl
    refine hc (funext fun i => ?_)
    have a0 := sq_nonneg (c 0 * T ^ (-p 0))
    have a1 := sq_nonneg (c 1 * T ^ (-p 1))
    have a2 := sq_nonneg (c 2 * T ^ (-p 2))
    have : (c i * T ^ (-p i)) ^ 2 = 0 := by
      fin_cases i <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;> linarith
    exact (mul_eq_zero.1 (pow_eq_zero_iff two_ne_zero |>.1 this)).resolve_right (hpos hT i)
  have l1 := hne h1 n1
  have l2 := hne h2 n2
  obtain ⟨d01, d02, d12⟩ := h.eig_ne hd
  have r1 := z1.ratio h n1 l1
  have r2 := z2.ratio h n2 l2
  have hcc : ¬(c 0 = 0 ∧ c 1 = 0 ∧ c 2 = 0) := fun ⟨a, b, e⟩ =>
    hc (funext fun i => by fin_cases i <;> assumption)
  have z : ∀ {i} {T : ℝ}, c i = 0 → c i * T ^ (-p i) = 0 := fun h => by rw [h, zero_mul]
  rcases z1.some_zero h n1 hd l1 with h0 | h0 | h0 <;>
    replace h0 := (mul_eq_zero.1 h0).resolve_right (hpos h1 _)
  · exact ratio_once (sub_ne_zero.2 d01.symm) (sub_ne_zero.2 d02)
      (hd.ne (by decide : (2 : Fin 3) ≠ 1)) (fun e => hcc ⟨h0, e.2, e.1⟩) h1 h2 hT
      (r1.1 (z h0)) (r2.1 (z h0))
  · exact ratio_once (sub_ne_zero.2 d01) (sub_ne_zero.2 d12)
      (hd.ne (by decide : (2 : Fin 3) ≠ 0)) (fun e => hcc ⟨e.2, h0, e.1⟩) h1 h2 hT
      (r1.2.1 (z h0)) (r2.2.1 (z h0))
  · exact ratio_once (sub_ne_zero.2 d02) (sub_ne_zero.2 d12.symm)
      (hd.ne (by decide : (1 : Fin 3) ≠ 0)) (fun e => hcc ⟨e.2, e.1, h0⟩) h1 h2 hT
      (r1.2.2 (z h0)) (r2.2.2 (z h0))

/-- **The pointwise statement is false.** For the distinct exponents `(-2/7, 3/7, 6/7)` the tidal
form vanishes on the whole screen of the null direction `(√5, 2, 1, 0)`. So the proof must use a
segment of a null geodesic, as Section 49 does, and not one point. -/
theorem pointwise_fails : IsKasner ![-2 / 7, 3 / 7, 6 / 7] ∧
    Function.Injective (![-2 / 7, 3 / 7, 6 / 7] : Fin 3 → ℝ) ∧
    TidalZero ![-2 / 7, 3 / 7, 6 / 7] √5 ![2, 1, 0] := by
  refine ⟨⟨by simp; norm_num, by simp; norm_num⟩, ?_, ?_⟩
  · intro i j hij
    fin_cases i <;> fin_cases j <;> first | rfl | (exfalso; norm_num at hij)
  · intro E₀ E hE
    have h5 : √5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
    simp only [tidal, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val] at hE ⊢
    generalize √5 = r at *
    have hb : E 1 = r * E₀ - 2 * E 0 := by linarith
    rw [hb]
    linear_combination 6 / 49 * (E 2 ^ 2 + 5 * E 0 ^ 2 - 8 * r * E 0 * E₀ +
      2 * (r ^ 2 + 1) * E₀ ^ 2) * h5

end Rigidity
