import Certificates.Decay

/-! # Two independent fields: linear algebra (W4_PROOF.md 5.4)

A cone state of one field is a vector `x` with 11 entries, in this order:
`0 U², 1 Ub, 2 b², 3 p, 4 e, 5 m, 6 s₀, 7 s₁, 8 gU, 9 gb, 10 g²`.
All identities are identities between rational `11 × 11` matrices. -/

open Matrix

namespace Certificates.TwoField

/-- State vector of one field. -/
def vec (U b g p e m s₀ s₁ : ℝ) : Fin 11 → ℝ :=
  ![U ^ 2, U * b, b ^ 2, p, e, m, s₀, s₁, g * U, g * b, g ^ 2]

/-- The bilinear form `∑ C i j · x i · y j`. -/
def bil (C : Fin 11 → Fin 11 → ℚ) (x y : Fin 11 → ℝ) : ℝ := ∑ i, ∑ j, (C i j : ℝ) * (x i * y j)

/-- The matrix of `x i · y j + x j · y i`. -/
def cr (a b i j : Fin 11) : ℚ := (if i = a ∧ j = b then 1 else 0) + (if i = b ∧ j = a then 1 else 0)

/-- Derivative along the cone: `d · x′ = A x`. -/
def flow : Fin 11 → Fin 11 → ℚ :=
  ![![-2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0],
    ![1, -3, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    ![0, 2, -4, 0, 0, 0, 0, 0, 0, 0, 0],
    ![1, 0, 0, -1, 0, 0, 0, 0, -2, 0, 1],
    ![0, 0, 0, 0, -1, 0, 0, 0, 0, 0, -1],
    ![1, 0, 0, 0, 0, -3, 0, 0, 0, 0, 0],
    ![0, 0, 0, 0, 0, 0, -3, 0, 0, 0, 1],
    ![0, 0, 0, 0, 0, 0, 0, -2, 0, 0, 1],
    ![0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1],
    ![0, 0, 0, 0, 0, 0, 0, 0, 1, -2, 0],
    ![0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

/-- Matrix of the derivative of `bil F`. -/
def dF (F : Fin 11 → Fin 11 → ℚ) (i j : Fin 11) : ℚ :=
  ∑ k, (flow k i * F k j + F i k * flow k j)

/-- The rate of bidegree (2,2) at order `a⁰`, `a¹`, `a²`. -/
def D₀ (μ : ℚ) (i j : Fin 11) : ℚ :=
  (1 - μ) * cr 4 4 i j - cr 4 0 i j + cr 4 5 i j + cr 5 0 i j - 1 / 2 * cr 0 0 i j + cr 3 6 i j
def D₁ (i j : Fin 11) : ℚ := 2 * cr 3 7 i j - 2 * cr 3 1 i j
def D₂ (i j : Fin 11) : ℚ := cr 3 3 i j

/-- Coordinates of the `5 × 5` Gram matrix of `t γ, J, U, b, g` in `L²(0,1)`. -/
def tau : Fin 5 → Fin 5 → Fin 11 → ℚ :=
  ![![![0,0,0,0,0,0,1,0,0,0,0], ![1/2,0,0,0,0,-1/2,0,0,0,0,0], ![1,-1,0,0,0,0,0,0,0,0,0],
      ![0,1,-1,0,0,0,0,0,0,0,0], ![0,0,0,0,0,0,0,0,1,-1,0]],
    ![![1/2,0,0,0,0,-1/2,0,0,0,0,0], ![0,0,0,0,0,1,0,0,0,0,0], ![0,1,0,0,0,0,0,0,0,0,0],
      ![0,0,1,0,0,0,0,0,0,0,0], ![0,0,0,0,0,0,0,0,0,1,0]],
    ![![1,-1,0,0,0,0,0,0,0,0,0], ![0,1,0,0,0,0,0,0,0,0,0], ![1,0,0,0,0,0,0,0,0,0,0],
      ![0,1,0,0,0,0,0,0,0,0,0], ![0,0,0,0,0,0,0,0,1,0,0]],
    ![![0,1,-1,0,0,0,0,0,0,0,0], ![0,0,1,0,0,0,0,0,0,0,0], ![0,1,0,0,0,0,0,0,0,0,0],
      ![0,0,1,0,0,0,0,0,0,0,0], ![0,0,0,0,0,0,0,0,0,1,0]],
    ![![0,0,0,0,0,0,0,0,1,-1,0], ![0,0,0,0,0,0,0,0,0,1,0], ![0,0,0,0,0,0,0,0,1,0,0],
      ![0,0,0,0,0,0,0,0,0,1,0], ![0,0,0,0,0,0,0,0,0,0,1]]]

/-- The Gram matrix of a state. -/
def gram (x : Fin 11 → ℝ) : Matrix (Fin 5) (Fin 5) ℝ := fun i j => ∑ a, (tau i j a : ℝ) * x a

/-- `∑ M i j · gram i j` as a linear form in the state. -/
def lam (M : Fin 5 → Fin 5 → ℚ) (a : Fin 11) : ℚ := ∑ i, ∑ j, M i j * tau i j a

/-- Matrix of `x z · (l·y) + (l·x) · y z`. -/
def outer (z : Fin 11) (l : Fin 11 → ℚ) (i j : Fin 11) : ℚ :=
  (if i = z then l j else 0) + (if j = z then l i else 0)

/-- Pairs `(i, j)` numbered as `5 i + j`. -/
def e25 : Fin 5 × Fin 5 ≃ Fin 25 := finProdFinEquiv

/-- Matrix of `∑ M · (gram x ⊗ gram y)`. -/
def tens (M : Fin 25 → Fin 25 → ℚ) (a b : Fin 11) : ℚ :=
  ∑ p : Fin 5 × Fin 5, ∑ q : Fin 5 × Fin 5,
    if tau p.1 q.1 a = 0 then 0 else if tau p.2 q.2 b = 0 then 0 else
      M (e25 p) (e25 q) * (tau p.1 q.1 a * tau p.2 q.2 b)

/-! ## Positivity certificate for a rational matrix: `M = Lᵀ d L + (diagonally dominant)` -/

def res {n : ℕ} (M L : Fin n → Fin n → ℚ) (d : Fin n → ℚ) (i j : Fin n) : ℚ :=
  M i j - ∑ k, d k * L k i * L k j

/-- The finite check. -/
def Psd {n : ℕ} (M L : Fin n → Fin n → ℚ) (d : Fin n → ℚ) : Prop :=
  (∀ k, 0 ≤ d k) ∧ (∀ i j, M i j = M j i) ∧
    ∀ i, ∑ j, (if j = i then 0 else |res M L d i j|) ≤ res M L d i i

instance {n : ℕ} (M L : Fin n → Fin n → ℚ) (d : Fin n → ℚ) : Decidable (Psd M L d) := by
  unfold Psd; infer_instance

theorem Psd.quad {n : ℕ} {M L : Fin n → Fin n → ℚ} {d : Fin n → ℚ} (h : Psd M L d) (x : Fin n → ℝ) :
    0 ≤ ∑ i, ∑ j, (M i j : ℝ) * (x i * x j) := by
  obtain ⟨hd, hs, hr⟩ := h
  have rs : ∀ i j, res M L d i j = res M L d j i := fun i j => by
    unfold res; rw [hs i j]; congr 1; exact Finset.sum_congr rfl fun k _ => by ring
  set R : Fin n → Fin n → ℝ := fun i j => (res M L d i j : ℝ) with hR
  have split : ∑ i, ∑ j, (M i j : ℝ) * (x i * x j)
      = ∑ k, (d k : ℝ) * (∑ i, (L k i : ℝ) * x i) ^ 2 + ∑ i, ∑ j, R i j * (x i * x j) := by
    have e : ∀ i j, (M i j : ℝ) * (x i * x j)
        = ∑ k, (d k : ℝ) * ((L k i * x i) * (L k j * x j)) + R i j * (x i * x j) := fun i j => by
      simp only [hR, res]; push_cast; rw [sub_mul, Finset.sum_mul]
      have : ∀ k, (d k : ℝ) * L k i * L k j * (x i * x j) = (d k : ℝ) * ((L k i * x i) * (L k j * x j)) :=
        fun k => by ring
      simp only [this]; ring
    simp only [e, Finset.sum_add_distrib]
    congr 1
    rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [sq, Finset.sum_mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Finset.mul_sum]
  rw [split]
  refine add_nonneg (Finset.sum_nonneg fun k _ =>
    mul_nonneg (by exact_mod_cast hd k) (sq_nonneg _)) ?_
  set A : Fin n → Fin n → ℝ := fun i j => if j = i then 0 else |R i j| with hA
  have As : ∀ i j, A i j = A j i := fun i j => by
    simp only [hA, hR, rs i j, eq_comm]
  have dom : ∀ i, ∑ j, A i j ≤ R i i := fun i => by
    have := hr i
    have c : ((∑ j, (if j = i then 0 else |res M L d i j|) : ℚ) : ℝ) ≤ (res M L d i i : ℝ) := by
      exact_mod_cast this
    refine le_of_eq_of_le ?_ c
    rw [Rat.cast_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    by_cases hj : j = i <;> simp [hA, hR, hj]
  have low : ∀ i j, (if j = i then R i i * x i ^ 2 else 0) - A i j * (x i ^ 2 + x j ^ 2) / 2
      ≤ R i j * (x i * x j) := fun i j => by
    by_cases hij : j = i
    · subst hij; simp [hA]; exact le_of_eq (by ring)
    · simp only [hA, hij, ite_false]
      have h1 := abs_nonneg (R i j)
      have h2 := neg_abs_le (R i j); have h3 := le_abs_self (R i j)
      nlinarith [mul_nonneg (sub_nonneg.2 h3) (sq_nonneg (x i - x j)),
        mul_nonneg (by linarith : 0 ≤ |R i j| + R i j) (sq_nonneg (x i + x j))]
  refine le_trans ?_ (Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => low i j)
  have s1 : ∑ i, ∑ j, A i j * (x i ^ 2 + x j ^ 2) / 2 = ∑ i, (∑ j, A i j) * x i ^ 2 := by
    have : ∑ i, ∑ j, A i j * x j ^ 2 = ∑ i, ∑ j, A i j * x i ^ 2 := by
      rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by
        rw [As]
    have e : ∀ i j, A i j * (x i ^ 2 + x j ^ 2) / 2 = A i j * x i ^ 2 / 2 + A i j * x j ^ 2 / 2 :=
      fun i j => by ring
    simp only [e, Finset.sum_add_distrib, ← Finset.sum_div, this, Finset.sum_mul]; ring
  simp only [Finset.sum_sub_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true, s1]
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_nonneg fun i _ => by
    rw [← sub_mul]; exact mul_nonneg (sub_nonneg.2 (dom i)) (sq_nonneg _)

/-- The rational matrix, read as a real matrix, is positive semidefinite. -/
theorem Psd.posSemidef {n : ℕ} {M L : Fin n → Fin n → ℚ} {d : Fin n → ℚ} (h : Psd M L d) :
    (Matrix.of fun i j => (M i j : ℝ)).PosSemidef := by
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
  · ext i j; simp [h.2.1 i j]
  · refine le_of_le_of_eq (h.quad x) ?_
    simp only [dotProduct, mulVec, Finset.mul_sum, of_apply, Pi.star_apply, star_trivial]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

/-- `∑ M i j · K i j ≥ 0` for positive semidefinite `K` (Schur product theorem). -/
theorem Psd.pair {n : ℕ} {M L : Fin n → Fin n → ℚ} {d : Fin n → ℚ} (h : Psd M L d)
    {K : Matrix (Fin n) (Fin n) ℝ} (hK : K.PosSemidef) : 0 ≤ ∑ i, ∑ j, (M i j : ℝ) * K i j := by
  have := (h.posSemidef.hadamard hK).dotProduct_mulVec_nonneg (fun _ => (1 : ℝ))
  simpa [dotProduct, mulVec] using this

/-! ## Evaluation of the matrices -/

theorem bil_add (C C' : Fin 11 → Fin 11 → ℚ) (x y) :
    bil (fun i j => C i j + C' i j) x y = bil C x y + bil C' x y := by
  simp only [bil, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring

theorem bil_smul (c : ℚ) (C : Fin 11 → Fin 11 → ℚ) (x y) :
    bil (fun i j => c * C i j) x y = c * bil C x y := by
  simp only [bil, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring

theorem bil_outer (z l) (x y : Fin 11 → ℝ) :
    bil (outer z l) x y = x z * (∑ j, (l j : ℝ) * y j) + (∑ i, (l i : ℝ) * x i) * y z := by
  simp only [bil, outer, Rat.cast_add, add_mul, Finset.sum_add_distrib]
  congr 1
  · rw [Finset.sum_eq_single z (by intro i _ hi; simp [hi]) (by simp), Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by simp; ring
  · rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_eq_single z (by intro j _ hj; simp [hj]) (by simp)]; simp; ring

theorem bil_cr (a b) (x y : Fin 11 → ℝ) : bil (cr a b) x y = x a * y b + x b * y a := by
  simp only [bil, cr, Rat.cast_add, add_mul, Finset.sum_add_distrib]
  congr 1
  · rw [Finset.sum_eq_single a (by intro i _ hi; simp [hi]) (by simp),
      Finset.sum_eq_single b (by intro i _ hi; simp [hi]) (by simp)]; simp
  · rw [Finset.sum_eq_single b (by intro i _ hi; simp [hi]) (by simp),
      Finset.sum_eq_single a (by intro i _ hi; simp [hi]) (by simp)]; simp

theorem lam_eval (M : Fin 5 → Fin 5 → ℚ) (x : Fin 11 → ℝ) :
    ∑ a, (lam M a : ℝ) * x a = ∑ i, ∑ j, (M i j : ℝ) * gram x i j := by
  simp only [lam, gram, Rat.cast_sum, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun a _ => by push_cast; ring

/-- A block `z ⊗ M` is nonnegative. -/
theorem outer_nonneg {M L d} (h : Psd (n := 5) M L d) {x y : Fin 11 → ℝ} (z : Fin 11)
    (hx : (gram x).PosSemidef) (hy : (gram y).PosSemidef) (zx : 0 ≤ x z) (zy : 0 ≤ y z) :
    0 ≤ bil (outer z (lam M)) x y := by
  rw [bil_outer, lam_eval, lam_eval]
  exact add_nonneg (mul_nonneg zx (h.pair hy)) (mul_nonneg (h.pair hx) zy)

/-- A block on the tensor product of the two fields is nonnegative. -/
theorem tens_nonneg {M L d} (h : Psd (n := 25) M L d) {x y : Fin 11 → ℝ}
    (hx : (gram x).PosSemidef) (hy : (gram y).PosSemidef) : 0 ≤ bil (tens M) x y := by
  have k : 0 ≤ ∑ i, ∑ j, (M i j : ℝ) *
      (gram x (e25.symm i).1 (e25.symm j).1 *
        gram y (e25.symm i).2 (e25.symm j).2) :=
    h.pair ((hx.kronecker hy).submatrix e25.symm)
  have s : ∀ f : Fin 25 → Fin 25 → ℝ, ∑ i, ∑ j, f i j
      = ∑ p : Fin 5 × Fin 5, ∑ q : Fin 5 × Fin 5, f (e25 p) (e25 q) := fun f => by
    rw [← e25.sum_comp (fun i => ∑ j, f i j)]
    exact Finset.sum_congr rfl fun p _ => (e25.sum_comp (fun j => f (e25 p) j)).symm
  rw [s] at k
  simp only [Equiv.symm_apply_apply] at k
  refine le_of_le_of_eq k ?_
  have e : ∀ a b, (tens M a b : ℝ) * (x a * y b) = ∑ p : Fin 5 × Fin 5, ∑ q : Fin 5 × Fin 5,
      (M (e25 p) (e25 q) : ℝ) *
        ((tau p.1 q.1 a : ℝ) * x a * ((tau p.2 q.2 b : ℝ) * y b)) := fun a b => by
    simp only [tens, Rat.cast_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => ?_
    split_ifs with h1 h2
    · simp [h1]
    · simp [h2]
    · push_cast; ring
  simp only [bil, e]
  have g : ∀ p q : Fin 5 × Fin 5, (M (e25 p) (e25 q) : ℝ) *
      (gram x p.1 q.1 * gram y p.2 q.2) = ∑ a, ∑ b,
      (M (e25 p) (e25 q) : ℝ) *
        ((tau p.1 q.1 a : ℝ) * x a * ((tau p.2 q.2 b : ℝ) * y b)) := fun p q => by
    simp only [gram]
    rw [Finset.sum_mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by rw [Finset.mul_sum]
  simp only [g]
  symm
  calc _ = ∑ a, ∑ p : Fin 5 × Fin 5, ∑ b, ∑ q : Fin 5 × Fin 5, _ :=
        Finset.sum_congr rfl fun a _ => Finset.sum_comm
    _ = ∑ p : Fin 5 × Fin 5, ∑ a, ∑ b, ∑ q : Fin 5 × Fin 5, _ := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl fun p _ => by
        calc _ = ∑ a, ∑ q : Fin 5 × Fin 5, ∑ b, _ := Finset.sum_congr rfl fun a _ => Finset.sum_comm
          _ = _ := Finset.sum_comm

end Certificates.TwoField
