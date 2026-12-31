import Rigidity.Minkowski

/-! # Boosts acting on vectors and bivectors, and the squared-bivector error (Section 46.2) -/

open Matrix

namespace Rigidity

/-- Squared Euclidean component norm of a vector. -/
def esq {n : ℕ} (x : V n) : ℝ := ∑ i, x i ^ 2

/-- Euclidean component pairing. -/
def edot {n : ℕ} (x y : V n) : ℝ := ∑ i, x i * y i

/-- Squared Euclidean component norm of `x ∧ y`, by Lagrange's identity (see `bivSq_wedge`). -/
def wsq {n : ℕ} (x y : V n) : ℝ := esq x * esq y - edot x y ^ 2

/-- The bivector `x ∧ y` as an antisymmetric matrix. -/
def wedge (x y : V 3) : Matrix (Fin 4) (Fin 4) ℝ := fun a b => x a * y b - x b * y a

/-- Squared component norm of a bivector: the sum over `a < b`. -/
def bivSq (F : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  F 0 1 ^ 2 + F 0 2 ^ 2 + F 0 3 ^ 2 + F 1 2 ^ 2 + F 1 3 ^ 2 + F 2 3 ^ 2

theorem esq4 (x : V 3) : esq x = x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 := Fin.sum_univ_four _

theorem edot4 (x y : V 3) : edot x y = x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3 :=
  Fin.sum_univ_four _

theorem bivSq_wedge (x y : V 3) : bivSq (wedge x y) = wsq x y := by
  simp only [bivSq, wedge, wsq, esq4, edot4]; ring

/-- The pure boost with `cosh χ = c`, `sinh χ = s`, in the unit spatial direction `n`. -/
def boost (c s : ℝ) (n : Fin 3 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![c, s * n 0, s * n 1, s * n 2;
    s * n 0, 1 + (c - 1) * n 0 * n 0, (c - 1) * n 0 * n 1, (c - 1) * n 0 * n 2;
    s * n 1, (c - 1) * n 1 * n 0, 1 + (c - 1) * n 1 * n 1, (c - 1) * n 1 * n 2;
    s * n 2, (c - 1) * n 2 * n 0, (c - 1) * n 2 * n 1, 1 + (c - 1) * n 2 * n 2]

/-- Parameters of a boost: `c = cosh χ`, `s = sinh χ`, `χ ≥ 0`, and `n` is a unit vector. -/
structure IsBoost (c s : ℝ) (n : Fin 3 → ℝ) : Prop where
  c_pos : 0 < c
  s_nonneg : 0 ≤ s
  hyp : c ^ 2 = 1 + s ^ 2
  unit : n 0 ^ 2 + n 1 ^ 2 + n 2 ^ 2 = 1

theorem boost_mulVec (c s : ℝ) (n : Fin 3 → ℝ) (x : V 3) : boost c s n *ᵥ x =
    ![c * x 0 + s * (n 0 * x 1 + n 1 * x 2 + n 2 * x 3),
      x 1 + ((c - 1) * (n 0 * x 1 + n 1 * x 2 + n 2 * x 3) + s * x 0) * n 0,
      x 2 + ((c - 1) * (n 0 * x 1 + n 1 * x 2 + n 2 * x 3) + s * x 0) * n 1,
      x 3 + ((c - 1) * (n 0 * x 1 + n 1 * x 2 + n 2 * x 3) + s * x 0) * n 2] := by
  funext i
  fin_cases i <;> simp [boost, mulVec, dotProduct, Fin.sum_univ_four] <;> ring

theorem η3 (x y : V 3) : η x y = -(x 0 * y 0) + (x 1 * y 1 + x 2 * y 2 + x 3 * y 3) := by
  rw [η_apply, Fin.sum_univ_three]; rfl

namespace IsBoost

variable {c s : ℝ} {n : Fin 3 → ℝ} (h : IsBoost c s n)
include h

/-- A boost is a Lorentz map. -/
theorem isLorentz : IsLorentz (mulVecLin (boost c s n)) := by
  intro x y
  have h1 := h.hyp
  have h2 := h.unit
  rw [mulVecLin_apply, mulVecLin_apply, boost_mulVec, boost_mulVec, η3, η3]
  simp only [cons_val_zero, cons_val_one, cons_val]
  generalize hm : n 0 * x 1 + n 1 * x 2 + n 2 * x 3 = m
  generalize hk : n 0 * y 1 + n 1 * y 2 + n 2 * y 3 = k
  linear_combination ((c - 1) * m + s * x 0) * hk + ((c - 1) * k + s * y 0) * hm +
    ((c - 1) * m + s * x 0) * ((c - 1) * k + s * y 0) * h2 + (m * k - x 0 * y 0) * h1

/-- **Norm of a boost on vectors.** `|Bx|² ≤ (e^χ)² |x|²`, with `e^χ = c + s`. -/
theorem esq_le (x : V 3) : esq (boost c s n *ᵥ x) ≤ (c + s) ^ 2 * esq x := by
  have h1 := h.hyp
  have h2 := h.unit
  have hcs := mul_nonneg h.c_pos.le h.s_nonneg
  rw [esq4, esq4, boost_mulVec]
  simp only [cons_val_zero, cons_val_one, cons_val]
  have hC : (n 0 * x 1 + n 1 * x 2 + n 2 * x 3) ^ 2 ≤ x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 := by
    have : x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 - (n 0 * x 1 + n 1 * x 2 + n 2 * x 3) ^ 2 =
        (n 0 * x 2 - n 1 * x 1) ^ 2 + (n 0 * x 3 - n 2 * x 1) ^ 2 +
          (n 1 * x 3 - n 2 * x 2) ^ 2 := by
      linear_combination (-(x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2)) * h2
    nlinarith [sq_nonneg (n 0 * x 2 - n 1 * x 1), sq_nonneg (n 0 * x 3 - n 2 * x 1),
      sq_nonneg (n 1 * x 3 - n 2 * x 2)]
  generalize hm : n 0 * x 1 + n 1 * x 2 + n 2 * x 3 = m at *
  have key : (c + s) ^ 2 * (x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2) -
      ((c * x 0 + s * m) ^ 2 + (x 1 + ((c - 1) * m + s * x 0) * n 0) ^ 2 +
        (x 2 + ((c - 1) * m + s * x 0) * n 1) ^ 2 + (x 3 + ((c - 1) * m + s * x 0) * n 2) ^ 2) =
      2 * (c * s) * (x 0 - m) ^ 2 +
        (2 * s ^ 2 + 2 * (c * s)) * (x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 - m ^ 2) := by
    linear_combination (-2 * ((c - 1) * m + s * x 0)) * hm -
      ((c - 1) * m + s * x 0) ^ 2 * h2 + (x 1 ^ 2 + x 2 ^ 2 + x 3 ^ 2 - m ^ 2) * h1
  have := mul_nonneg hcs (sq_nonneg (x 0 - m))
  have := mul_nonneg (add_nonneg (sq_nonneg s) hcs) (sub_nonneg.2 hC)
  nlinarith

/-- **Norm of a boost on bivectors (46.2).** For every antisymmetric `F`, the induced action
`B F Bᵀ` satisfies `|B F Bᵀ|² ≤ (e^χ)² |F|²`. So the operator norm of `∧²B` is at most the largest
singular value `e^χ = c + s` of `B`, and not its square. -/
theorem bivSq_le {F : Matrix (Fin 4) (Fin 4) ℝ} (hF : Fᵀ = -F) :
    bivSq (boost c s n * F * (boost c s n)ᵀ) ≤ (c + s) ^ 2 * bivSq F := by
  have h1 := h.hyp
  have h2 := h.unit
  have hcs := mul_nonneg h.c_pos.le h.s_nonneg
  have ha : ∀ i j, F i j = -F j i := fun i j => by
    have := congrFun (congrFun hF j) i
    simpa using this
  have hd : ∀ i, F i i = 0 := fun i => by linarith [ha i i]
  have key : ∀ i j, (boost c s n * F * (boost c s n)ᵀ) i j =
      ∑ a, ∑ b, boost c s n i a * boost c s n j b * F a b := by
    intro i j
    rw [Matrix.mul_apply]
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
  obtain ⟨e1, he1⟩ : ∃ e, F 0 1 = e := ⟨_, rfl⟩
  obtain ⟨e2, he2⟩ : ∃ e, F 0 2 = e := ⟨_, rfl⟩
  obtain ⟨e3, he3⟩ : ∃ e, F 0 3 = e := ⟨_, rfl⟩
  obtain ⟨h3, hh3⟩ : ∃ e, F 1 2 = e := ⟨_, rfl⟩
  obtain ⟨h2', hh2⟩ : ∃ e, F 1 3 = -e := ⟨-F 1 3, by simp⟩
  obtain ⟨h1', hh1⟩ : ∃ e, F 2 3 = e := ⟨_, rfl⟩
  generalize hx : n 0 = x at *
  generalize hy : n 1 = y at *
  generalize hz : n 2 = z at *
  -- electric and magnetic parts of the image
  have E1 : (boost c s n * F * (boost c s n)ᵀ) 0 1 =
      c * e1 + (1 - c) * x * (x * e1 + y * e2 + z * e3) - s * (y * h3 - z * h2') := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination x * (x * e1 + y * e2 + z * e3) * h1
  have E2 : (boost c s n * F * (boost c s n)ᵀ) 0 2 =
      c * e2 + (1 - c) * y * (x * e1 + y * e2 + z * e3) - s * (z * h1' - x * h3) := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination y * (x * e1 + y * e2 + z * e3) * h1
  have E3 : (boost c s n * F * (boost c s n)ᵀ) 0 3 =
      c * e3 + (1 - c) * z * (x * e1 + y * e2 + z * e3) - s * (x * h2' - y * h1') := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination z * (x * e1 + y * e2 + z * e3) * h1
  have H3 : (boost c s n * F * (boost c s n)ᵀ) 1 2 =
      c * h3 + (1 - c) * z * (x * h1' + y * h2' + z * h3) + s * (x * e2 - y * e1) := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination (c - 1) * h3 * h2
  have H2 : (boost c s n * F * (boost c s n)ᵀ) 1 3 =
      -(c * h2' + (1 - c) * y * (x * h1' + y * h2' + z * h3) + s * (z * e1 - x * e3)) := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination (-(c - 1) * h2') * h2
  have H1 : (boost c s n * F * (boost c s n)ᵀ) 2 3 =
      c * h1' + (1 - c) * x * (x * h1' + y * h2' + z * h3) + s * (y * e3 - z * e2) := by
    rw [key]
    simp [Fin.sum_univ_four, boost, hd, ha 1 0, ha 2 0, ha 3 0, ha 2 1, ha 3 1, ha 3 2, he1, he2,
      he3, hh1, hh2, hh3, hx, hy, hz]
    linear_combination (c - 1) * h1' * h2
  simp only [bivSq, E1, E2, E3, H1, H2, H3, he1, he2, he3, hh1, hh2, hh3]
  have fin : (c + s) ^ 2 * (e1 ^ 2 + e2 ^ 2 + e3 ^ 2 + h3 ^ 2 + (-h2') ^ 2 + h1' ^ 2) -
      ((c * e1 + (1 - c) * x * (x * e1 + y * e2 + z * e3) - s * (y * h3 - z * h2')) ^ 2 +
      (c * e2 + (1 - c) * y * (x * e1 + y * e2 + z * e3) - s * (z * h1' - x * h3)) ^ 2 +
      (c * e3 + (1 - c) * z * (x * e1 + y * e2 + z * e3) - s * (x * h2' - y * h1')) ^ 2 +
      (c * h3 + (1 - c) * z * (x * h1' + y * h2' + z * h3) + s * (x * e2 - y * e1)) ^ 2 +
      (-(c * h2' + (1 - c) * y * (x * h1' + y * h2' + z * h3) + s * (z * e1 - x * e3))) ^ 2 +
      (c * h1' + (1 - c) * x * (x * h1' + y * h2' + z * h3) + s * (y * e3 - z * e2)) ^ 2) =
      2 * (c * s) * ((e1 + (y * h3 - z * h2')) ^ 2 + (e2 + (z * h1' - x * h3)) ^ 2 +
        (e3 + (x * h2' - y * h1')) ^ 2 + (x * h1' + y * h2' + z * h3) ^ 2) +
      2 * s ^ 2 * ((x * e1 + y * e2 + z * e3) ^ 2 + (x * h1' + y * h2' + z * h3) ^ 2) := by
    linear_combination
      (-((1 - c) ^ 2 * ((x * e1 + y * e2 + z * e3) ^ 2 + (x * h1' + y * h2' + z * h3) ^ 2)) -
        s ^ 2 * (e1 ^ 2 + e2 ^ 2 + e3 ^ 2 + h3 ^ 2 + h2' ^ 2 + h1' ^ 2) -
        2 * (c * s) * (h3 ^ 2 + h2' ^ 2 + h1' ^ 2)) * h2 +
      ((x * e1 + y * e2 + z * e3) ^ 2 + (x * h1' + y * h2' + z * h3) ^ 2) * h1
  have p1 := mul_nonneg hcs (add_nonneg (add_nonneg (add_nonneg
    (sq_nonneg (e1 + (y * h3 - z * h2'))) (sq_nonneg (e2 + (z * h1' - x * h3))))
    (sq_nonneg (e3 + (x * h2' - y * h1')))) (sq_nonneg (x * h1' + y * h2' + z * h3)))
  have p2 := mul_nonneg (sq_nonneg s) (add_nonneg (sq_nonneg (x * e1 + y * e2 + z * e3))
    (sq_nonneg (x * h1' + y * h2' + z * h3)))
  linarith

/-- `e^χ ≤ 2 cosh χ`. -/
theorem exp_le : c + s ≤ 2 * c := by
  have := h.hyp
  nlinarith [h.c_pos, h.s_nonneg]

/-- The estimate `‖B‖ ≤ 2U⁰` of 46.2. -/
theorem esq_le' (x : V 3) : esq (boost c s n *ᵥ x) ≤ (2 * c) ^ 2 * esq x :=
  (h.esq_le x).trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (add_nonneg h.c_pos.le h.s_nonneg) h.exp_le 2)
    (Finset.sum_nonneg fun _ _ => sq_nonneg _))

/-- The estimate `‖∧²B‖ ≤ 2U⁰` of 46.2, on `x ∧ y`. -/
theorem wsq_le (x y : V 3) :
    wsq (boost c s n *ᵥ x) (boost c s n *ᵥ y) ≤ (2 * c) ^ 2 * wsq x y := by
  have hw : wedge (boost c s n *ᵥ x) (boost c s n *ᵥ y) =
      boost c s n * wedge x y * (boost c s n)ᵀ := by
    have : ∀ u v : V 3, wedge u v = vecMulVec u v - vecMulVec v u := fun u v => by
      ext i j; simp [wedge, vecMulVec_apply]; ring
    rw [this, this, Matrix.mul_sub, Matrix.sub_mul]
    simp only [mul_vecMulVec, vecMulVec_mul, vecMul_transpose]
  have h0 : 0 ≤ bivSq (wedge x y) := by unfold bivSq; positivity
  rw [← bivSq_wedge, ← bivSq_wedge, hw]
  refine (h.bivSq_le ?_).trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (add_nonneg h.c_pos.le h.s_nonneg) h.exp_le 2) h0)
  ext i j; simp [wedge]

end IsBoost

/-- Every future unit timelike vector `U` is `B e₀` for a pure boost `B` with `cosh χ = U⁰`. -/
theorem exists_boost (U : V 3) (h0 : 0 < U 0) (h1 : η U U = -1) :
    ∃ s n, IsBoost (U 0) s n ∧ boost (U 0) s n *ᵥ e0 = U := by
  rw [η3] at h1
  have hS : 0 ≤ U 1 ^ 2 + U 2 ^ 2 + U 3 ^ 2 := by positivity
  have hs2 := Real.sq_sqrt hS
  have hs0 := Real.sqrt_nonneg (U 1 ^ 2 + U 2 ^ 2 + U 3 ^ 2)
  generalize √(U 1 ^ 2 + U 2 ^ 2 + U 3 ^ 2) = s at *
  by_cases hs : s = 0
  · subst hs
    have a1 : U 1 = 0 := by nlinarith [sq_nonneg (U 1), sq_nonneg (U 2), sq_nonneg (U 3)]
    have a2 : U 2 = 0 := by nlinarith [sq_nonneg (U 1), sq_nonneg (U 2), sq_nonneg (U 3)]
    have a3 : U 3 = 0 := by nlinarith [sq_nonneg (U 1), sq_nonneg (U 2), sq_nonneg (U 3)]
    refine ⟨0, ![1, 0, 0], ⟨h0, le_rfl, by linarith, by simp⟩, ?_⟩
    rw [boost_mulVec]
    funext i; fin_cases i <;> simp [e0, a1, a2, a3]
  · refine ⟨s, ![U 1 / s, U 2 / s, U 3 / s], ⟨h0, hs0, by linarith, ?_⟩, ?_⟩
    · simp only [cons_val_zero, cons_val_one, cons_val]
      field_simp; linarith
    · rw [boost_mulVec]
      funext i; fin_cases i <;> simp [e0] <;> field_simp

theorem esq_comb {n : ℕ} (a b : ℝ) (W y : V n) :
    esq (a • W - b • y) = a ^ 2 * esq W - 2 * a * b * edot y W + b ^ 2 * esq y := by
  simp only [esq, edot, Finset.mul_sum, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun _ _ => by ring

/-- **Projection step of (46.2).** If a symmetric bilinear form `N` annihilates `y` and
`|N(W,W)| ≤ K|W|²`, then `|y|² |N(W,W)| ≤ K |y ∧ W|²`. With `K = C|y|³` this is the error
`C |y| |y ∧ W|²`. -/
theorem gauss_projection {n : ℕ} (N : LinearMap.BilinForm ℝ (V n)) (y : V n) {K : ℝ}
    (h1 : ∀ W, N y W = 0) (h2 : ∀ W, N W y = 0) (hK : ∀ W, |N W W| ≤ K * esq W) (W : V n) :
    esq y * |N W W| ≤ K * wsq y W := by
  have hy : 0 ≤ esq y := Finset.sum_nonneg fun _ _ => sq_nonneg _
  rcases hy.eq_or_lt with h0 | h0
  · have : y = 0 := by
      funext i
      exact pow_eq_zero_iff two_ne_zero |>.1 ((Finset.sum_eq_zero_iff_of_nonneg
        fun _ _ => sq_nonneg _).1 h0.symm i (Finset.mem_univ i))
    subst this
    simp [wsq, esq, edot]
  · have h3 := hK (esq y • W - edot y W • y)
    have e1 : N (esq y • W - edot y W • y) (esq y • W - edot y W • y) = esq y ^ 2 * N W W := by
      simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, h1, h2, smul_eq_mul]
      ring
    have e2 : esq (esq y • W - edot y W • y) = esq y * wsq y W := by
      rw [esq_comb, wsq]; ring
    rw [e1, e2, abs_mul, abs_of_nonneg (sq_nonneg (esq y))] at h3
    refine le_of_mul_le_mul_left ?_ h0
    linarith

theorem esq_smul {n : ℕ} (l : ℝ) (x : V n) : esq (l • x) = l ^ 2 * esq x := by
  simp [esq, mul_pow, Finset.mul_sum]

theorem wsq_smul {n : ℕ} (l : ℝ) (x y : V n) : wsq (l • x) (l • y) = l ^ 4 * wsq x y := by
  have : edot (l • x) (l • y) = l ^ 2 * edot x y := by
    simp only [edot, Finset.mul_sum, Pi.smul_apply, smul_eq_mul]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [wsq, wsq, esq_smul, esq_smul, this]; ring

theorem wsq_nonneg (x y : V 3) : 0 ≤ wsq x y := by
  rw [← bivSq_wedge]; unfold bivSq; positivity

/-- **The boosted error (46.2) ⇒ (46.3).** Let `r(y,W)` be an error with
`|r(y,W)| ≤ C |y| |y∧W|²` for `|y| ≤ ρ`. Put `y = l B x`, with `l U⁰ = δ`, `U⁰ = cosh χ`, and divide
by `l²`. Then the error is at most `8 C δ³ |x| |x∧W|²`. The bound does not depend on the boost. -/
theorem boosted_error {c s : ℝ} {n : Fin 3 → ℝ} (h : IsBoost c s n) {r : V 3 → V 3 → ℝ}
    {C ρ l δ : ℝ} (hC : 0 ≤ C) (hl : 0 < l) (hδ : l * c = δ)
    (hr : ∀ y W, √(esq y) ≤ ρ → |r y W| ≤ C * √(esq y) * wsq y W)
    (x W : V 3) (hx : 2 * δ * √(esq x) ≤ ρ) :
    |r (l • boost c s n *ᵥ x) (l • boost c s n *ᵥ W) / l ^ 2| ≤
      8 * C * δ ^ 3 * √(esq x) * wsq x W := by
  have hc := h.c_pos
  have hy : √(esq (l • boost c s n *ᵥ x)) ≤ 2 * δ * √(esq x) := by
    rw [esq_smul, Real.sqrt_mul (sq_nonneg l), Real.sqrt_sq hl.le, ← hδ]
    have := Real.sqrt_le_sqrt (h.esq_le' x)
    rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by positivity)] at this
    nlinarith
  have hw : wsq (l • boost c s n *ᵥ x) (l • boost c s n *ᵥ W) ≤ l ^ 2 * (4 * δ ^ 2 * wsq x W) := by
    rw [wsq_smul, ← hδ]
    have := mul_le_mul_of_nonneg_left (h.wsq_le x W) (by positivity : 0 ≤ l ^ 4)
    linarith
  have h1 := hr _ (l • boost c s n *ᵥ W) (hy.trans hx)
  have hδ0 : 0 < δ := hδ ▸ mul_pos hl hc
  rw [abs_div, abs_of_pos (pow_pos hl 2), div_le_iff₀ (pow_pos hl 2)]
  calc _ ≤ _ := h1
    _ ≤ C * (2 * δ * √(esq x)) * (l ^ 2 * (4 * δ ^ 2 * wsq x W)) :=
      mul_le_mul (mul_le_mul_of_nonneg_left hy hC) hw (wsq_nonneg _ _) (by positivity)
    _ = _ := by ring

/-- **The boosted curvature term.** A form with `|R(y,W)| ≤ K |y∧W|²` becomes, after the same
rescaling, at most `4 K δ² |x∧W|²`. This is `|𝓡| ≤ C δ²` in 46.2, and the bound of (48.2). -/
theorem boosted_curvature {c s : ℝ} {n : Fin 3 → ℝ} (h : IsBoost c s n) {R : V 3 → V 3 → ℝ}
    {K l δ : ℝ} (hK : 0 ≤ K) (hl : 0 < l) (hδ : l * c = δ)
    (hR : ∀ y W, |R y W| ≤ K * wsq y W) (x W : V 3) :
    |R (l • boost c s n *ᵥ x) (l • boost c s n *ᵥ W) / l ^ 2| ≤ 4 * K * δ ^ 2 * wsq x W := by
  have := mul_le_mul_of_nonneg_left (h.wsq_le x W) (by positivity : 0 ≤ K * l ^ 4)
  rw [abs_div, abs_of_pos (pow_pos hl 2), div_le_iff₀ (pow_pos hl 2)]
  refine (hR _ _).trans ?_
  rw [wsq_smul, ← hδ]
  linarith

/-- The spatial vector `n` as a vector of Minkowski space. -/
def spatial (n : Fin 3 → ℝ) : V 3 := ![0, n 0, n 1, n 2]

/-- `l B e₀ = δ (e₀ + b n)` with `δ = l cosh χ` and `b = tanh χ`. -/
theorem boost_e0 {c s : ℝ} {n : Fin 3 → ℝ} (h : IsBoost c s n) (l : ℝ) :
    l • boost c s n *ᵥ e0 = (l * c) • (e0 + (s / c) • spatial n) := by
  have hc := h.c_pos.ne'
  rw [boost_mulVec]
  funext i
  simp only [Pi.smul_apply, Pi.add_apply]
  fin_cases i <;> simp [e0, spatial] <;> field_simp

/-- The boost fixes each spatial vector orthogonal to `n`. -/
theorem boost_fix {n : Fin 3 → ℝ} (c s : ℝ) {E : Fin 3 → ℝ}
    (hE : n 0 * E 0 + n 1 * E 1 + n 2 * E 2 = 0) : boost c s n *ᵥ spatial E = spatial E := by
  rw [boost_mulVec]
  have : n 0 * spatial E 1 + n 1 * spatial E 2 + n 2 * spatial E 3 = 0 := hE
  rw [this]
  funext i
  fin_cases i <;> simp [spatial]

set_option maxSynthPendingDepth 6 in
/-- **Scaling of the tidal component (end of 48.4).** The curvature of `G = l⁻² (lB)^* h` satisfies
`R_G(e₀,E,e₀,E) = δ² R_h(e₀+bn,E,e₀+bn,E)` for spatial `E ⊥ n`, with no loss from the boost. -/
theorem tidal_scaling {c s : ℝ} {n : Fin 3 → ℝ} (h : IsBoost c s n) {l : ℝ} (hl : l ≠ 0)
    (R : V 3 →ₗ[ℝ] V 3 →ₗ[ℝ] V 3 →ₗ[ℝ] V 3 →ₗ[ℝ] ℝ) {E : Fin 3 → ℝ}
    (hE : n 0 * E 0 + n 1 * E 1 + n 2 * E 2 = 0) :
    (l ^ 2)⁻¹ * R (l • boost c s n *ᵥ e0) (l • boost c s n *ᵥ spatial E)
      (l • boost c s n *ᵥ e0) (l • boost c s n *ᵥ spatial E) =
    (l * c) ^ 2 * R (e0 + (s / c) • spatial n) (spatial E) (e0 + (s / c) • spatial n)
      (spatial E) := by
  rw [boost_e0 h, boost_fix c s hE]
  generalize e0 + (s / c) • spatial n = L
  simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  field_simp

end Rigidity
