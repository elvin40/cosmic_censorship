import Certificates.TwoFieldData

/-! # Two independent fields: the inequality on one cone (W4_PROOF.md 5.4, Theorem C)

`γ` and `δ` are the profiles of the two fields on the cone. `rate₂` is the part of bidegree (2,2)
of `rate`: each product `X·Y` of quadratic quantities becomes `X_γ Y_δ + X_δ Y_γ`. -/

open MeasureTheory Set Filter Topology Matrix

namespace Certificates.TwoField

/-- Bidegree (2,2) part of the integrand of `Φ_μ`. -/
noncomputable def rate₂ (γ δ : ℝ → ℝ) (μ a d : ℝ) : ℝ :=
  (P γ d * (S₀ δ d + 2 * a * S₁ δ d) + P δ d * (S₀ γ d + 2 * a * S₁ γ d)) / d ^ 2
    + (tail γ d + J γ d ^ 2 / d) * (N δ d / d ^ 2) + (tail δ d + J δ d ^ 2 / d) * (N γ d / d ^ 2)
    - (tail γ d + J γ d ^ 2 / d) * (tail δ d + J δ d ^ 2 / d)
    + 2 * (3 / 2 - μ) * (tail γ d * tail δ d)
    - 2 * a * (P γ d * J δ d * B δ d + P δ d * J γ d * B γ d) / d ^ 3
    + 2 * a ^ 2 * (P γ d * P δ d) / d ^ 2

/-- Bidegree (2,2) part of `Φ_μ(a)`. -/
noncomputable def Phi₂ (γ δ : ℝ → ℝ) (μ a : ℝ) : ℝ :=
  2 * μ * a * (E γ * E δ) + ∫ d in Ioi (0 : ℝ), rate₂ γ δ μ a d

/-- Check of the definition: for `γ = δ` it is twice the one-field rate. -/
theorem rate₂_self (γ : ℝ → ℝ) (μ a d : ℝ) : rate₂ γ γ μ a d = 2 * rate γ μ a d := by
  unfold rate₂ rate; ring

/-- State vector on the cone, with the value `g` in the last three entries. -/
noncomputable def st (γ : ℝ → ℝ) (g t : ℝ) : Fin 11 → ℝ :=
  vec (J γ t / t) (B γ t / t ^ 2) g (P γ t / t) (tail γ t / t) (N γ t / t ^ 3) (S₀ γ t / t ^ 3)
    (S₁ γ t / t ^ 2)

/-- Storage function of the pair. -/
noncomputable def V (γ δ : ℝ → ℝ) (a t : ℝ) : ℝ :=
  t ^ 3 * bil F₀ (st γ 0 t) (st δ 0 t) + a * t ^ 2 * bil F₁ (st γ 0 t) (st δ 0 t)
    + a ^ 2 * t * bil (cr 3 3) (st γ 0 t) (st δ 0 t)

theorem bil_congr {C C' : Fin 11 → Fin 11 → ℚ} (h : ∀ i j, C i j = C' i j) (x y) :
    bil C x y = bil C' x y := by
  have : C = C' := by ext i j; exact h i j
  rw [this]

/-- Entries 8, 9, 10 do not occur in the storage function. -/
def Low (F : Fin 11 → Fin 11 → ℚ) : Prop := ∀ i j : Fin 11, F i j = 0 ∨ (i.1 < 8 ∧ j.1 < 8)
instance (F) : Decidable (Low F) := by unfold Low; infer_instance
theorem low₀ : Low F₀ := by decide +kernel
theorem low₁ : Low F₁ := by decide +kernel
theorem low₂ : Low (cr 3 3) := by decide +kernel

theorem st_low (γ : ℝ → ℝ) (g g' t : ℝ) (i : Fin 11) (hi : i.1 < 8) : st γ g t i = st γ g' t i := by
  fin_cases i <;> simp [st, vec] at hi ⊢

theorem bil_low {F} (h : Low F) (γ δ : ℝ → ℝ) (g g' t : ℝ) :
    bil F (st γ 0 t) (st δ 0 t) = bil F (st γ g t) (st δ g' t) := by
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rcases h i j with h | ⟨hi, hj⟩
  · simp [h]
  · rw [st_low γ 0 g t i hi, st_low δ 0 g' t j hj]

/-- The state moves by the linear flow. -/
theorem st_deriv {γ : ℝ → ℝ} (hγ : Continuous γ) {d : ℝ} (hd : 0 < d) (i : Fin 11) :
    HasDerivAt (fun t => st γ (γ d) t i) ((∑ k, (flow i k : ℝ) * st γ (γ d) d k) / d) d := by
  obtain ⟨hU, hb, hp, he, hm, h₀, h₁⟩ := scaledFlow hγ hd
  have hn := hd.ne'
  fin_cases i
  · exact (hU.fun_pow 2).congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact (hU.fun_mul hb).congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact (hb.fun_pow 2).congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact hp.congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact he.congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact hm.congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact h₀.congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact h₁.congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact (hU.const_mul (γ d)).congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact (hb.const_mul (γ d)).congr_deriv (by simp [Fin.sum_univ_succ, flow, st, vec]; ring)
  · exact (hasDerivAt_const d (γ d ^ 2)).congr_deriv (by simp [Fin.sum_univ_succ, flow])

theorem bil_deriv (F : Fin 11 → Fin 11 → ℚ) {x y : ℝ → Fin 11 → ℝ} {d : ℝ}
    (hx : ∀ i, HasDerivAt (fun t => x t i) ((∑ k, (flow i k : ℝ) * x d k) / d) d)
    (hy : ∀ i, HasDerivAt (fun t => y t i) ((∑ k, (flow i k : ℝ) * y d k) / d) d) :
    HasDerivAt (fun t => bil F (x t) (y t)) (bil (dF F) (x d) (y d) / d) d := by
  have h : HasDerivAt (fun t => ∑ i, ∑ j, (F i j : ℝ) * (x t i * y t j))
      (∑ i, ∑ j, (F i j : ℝ) * ((∑ k, (flow i k : ℝ) * x d k) / d * y d j
        + x d i * ((∑ k, (flow j k : ℝ) * y d k) / d))) d :=
    HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ =>
      ((hx i).fun_mul (hy j)).const_mul (F i j : ℝ)
  refine h.congr_deriv ?_
  have e1 : ∑ i, ∑ j, ∑ k, (F i j : ℝ) * ((flow i k : ℝ) * x d k * y d j)
      = ∑ i, ∑ j, ∑ k, (flow k i * F k j : ℝ) * (x d i * y d j) := by
    calc _ = ∑ i, ∑ k, ∑ j, (F i j : ℝ) * ((flow i k : ℝ) * x d k * y d j) :=
          Finset.sum_congr rfl fun i _ => Finset.sum_comm
      _ = ∑ k, ∑ i, ∑ j, (F i j : ℝ) * ((flow i k : ℝ) * x d k * y d j) := Finset.sum_comm
      _ = _ := ?_
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => by ring
  have e2 : ∑ i, ∑ j, ∑ k, (F i j : ℝ) * (x d i * ((flow j k : ℝ) * y d k))
      = ∑ i, ∑ j, ∑ k, (F i k * flow k j : ℝ) * (x d i * y d j) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => by ring
  have l : bil (dF F) (x d) (y d) = ∑ i, ∑ j, ∑ k, (F i j : ℝ) * ((flow i k : ℝ) * x d k * y d j)
      + ∑ i, ∑ j, ∑ k, (F i j : ℝ) * (x d i * ((flow j k : ℝ) * y d k)) := by
    rw [e1, e2]
    simp only [bil, dF, ← Finset.sum_add_distrib, Rat.cast_sum, Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
      Finset.sum_congr rfl fun k _ => by push_cast; ring
  rw [l, ← Finset.sum_add_distrib]
  refine Eq.trans ?_ (Finset.sum_div _ _ _).symm
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_add_distrib]
  refine Eq.trans ?_ (Finset.sum_div _ _ _).symm
  refine Finset.sum_congr rfl fun j _ => ?_
  have u1 : ∑ k, (F i j : ℝ) * ((flow i k : ℝ) * x d k * y d j)
      = F i j * ((∑ k, (flow i k : ℝ) * x d k) * y d j) := by rw [Finset.sum_mul, Finset.mul_sum]
  have u2 : ∑ k, (F i j : ℝ) * (x d i * ((flow j k : ℝ) * y d k))
      = F i j * (x d i * ∑ k, (flow j k : ℝ) * y d k) := by rw [Finset.mul_sum, Finset.mul_sum]
  rw [u1, u2]
  ring

/-- The Gram matrix of the state is positive semidefinite (it is a matrix of `L²` products). -/
theorem gram_psd {γ : ℝ → ℝ} (hγ : Continuous γ) {d : ℝ} (hd : 0 < d) :
    (gram (st γ (γ d) d)).PosSemidef := by
  have hn := hd.ne'
  have sym : ∀ i j k, tau i j k = tau j i k := by decide +kernel
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun c => ?_
  · ext i j; simp [gram, sym i j]
  have cJ := J_cont hγ
  have c1 : Continuous fun t => t * γ t := by fun_prop
  have c2 : Continuous fun t => t * γ t * J γ t := by fun_prop
  have c3 : Continuous fun t => t ^ 2 * γ t ^ 2 := by fun_prop
  have c4 : Continuous fun t => J γ t ^ 2 := by fun_prop
  have i1 : ∫ t in (0 : ℝ)..d, t * γ t = d * J γ d - B γ d := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => t * J γ t - B γ t)
      (fun t _ => (((hasDerivAt_id' t).fun_mul (J_deriv hγ t)).fun_sub (B_deriv hγ t)).congr_deriv
        (by ring)) (c1.intervalIntegrable _ _)]
    simp [B]
  have i2 : ∫ t in (0 : ℝ)..d, t * γ t * J γ t = d * J γ d ^ 2 / 2 - N γ d / 2 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => t * J γ t ^ 2 / 2 - N γ t / 2)
      (fun t _ => ((((hasDerivAt_id' t).fun_mul ((J_deriv hγ t).fun_pow 2)).div_const 2).fun_sub
        ((N_deriv hγ t).div_const 2)).congr_deriv (by push_cast; ring))
      (c2.intervalIntegrable _ _)]
    simp [N]
  set k := c 2 * (J γ d / d) + c 3 * (B γ d / d ^ 2) + c 4 * γ d with hk
  have pos : 0 ≤ ∫ t in (0 : ℝ)..d, (c 0 / d * (t * γ t) + c 1 / d * J γ t + k) ^ 2 :=
    intervalIntegral.integral_nonneg hd.le fun _ _ => sq_nonneg _
  have ev : ∫ t in (0 : ℝ)..d, (c 0 / d * (t * γ t) + c 1 / d * J γ t + k) ^ 2
      = (c 0 / d) ^ 2 * S₀ γ d + (c 1 / d) ^ 2 * N γ d + k ^ 2 * d
        + 2 * (c 0 / d) * (c 1 / d) * (d * J γ d ^ 2 / 2 - N γ d / 2)
        + 2 * (c 0 / d) * k * (d * J γ d - B γ d) + 2 * (c 1 / d) * k * B γ d := by
    have ci : ∀ {f : ℝ → ℝ}, Continuous f → IntervalIntegrable f volume 0 d := fun h =>
      h.intervalIntegrable _ _
    have a1 := ci (c3.const_mul ((c 0 / d) ^ 2))
    have a2 := ci (c4.const_mul ((c 1 / d) ^ 2))
    have a3 := ci (continuous_const (y := k ^ 2))
    have a4 := ci (c2.const_mul (2 * (c 0 / d) * (c 1 / d)))
    have a5 := ci (c1.const_mul (2 * (c 0 / d) * k))
    have a6 := ci (cJ.const_mul (2 * (c 1 / d) * k))
    have := intervalIntegral.integral_add ((((a1.add a2).add a3).add a4).add a5) a6
    rw [intervalIntegral.integral_add (((a1.add a2).add a3).add a4) a5,
      intervalIntegral.integral_add ((a1.add a2).add a3) a4,
      intervalIntegral.integral_add (a1.add a2) a3, intervalIntegral.integral_add a1 a2] at this
    simp only [intervalIntegral.integral_const_mul, intervalIntegral.integral_const, smul_eq_mul, sub_zero] at this
    rw [i1, i2] at this
    refine Eq.trans ?_ (this.trans ?_)
    · refine intervalIntegral.integral_congr fun t _ => ?_
      ring
    · unfold S₀ N B; ring
  rw [ev] at pos
  refine le_of_le_of_eq (div_nonneg pos hd.le) ?_
  simp only [dotProduct, mulVec, gram, Pi.star_apply, star_trivial]
  simp [Fin.sum_univ_succ, tau, st, vec, hk]
  field_simp
  ring

/-- Entries 3 to 7 of the state are nonnegative. -/
theorem st_nonneg {γ : ℝ → ℝ} {C : ℝ} (h : Profile γ C) {d : ℝ} (hd : 0 < d) (g : ℝ) (i : Fin 11)
    (h3 : 3 ≤ i.1) (h7 : i.1 ≤ 7) : 0 ≤ st γ g d i := by
  have p := P_nonneg h.cont hd
  have e := tail_nonneg h.int0 hd
  have n := N_nonneg (γ := γ) hd
  have s0 := S₀_nonneg (γ := γ) hd
  have s1 := S₁_nonneg (γ := γ) hd
  fin_cases i <;> first
    | (exact absurd h3 (by decide))
    | (exact absurd h7 (by decide))
    | (simp [st, vec]; positivity)

theorem bil_nonneg {M : Fin 11 → Fin 11 → ℚ} {x y : Fin 11 → ℝ}
    (hM : ∀ i j, 0 ≤ M i j ∧ (M i j = 0 ∨ (3 ≤ i.1 ∧ i.1 ≤ 7 ∧ 3 ≤ j.1 ∧ j.1 ≤ 7)))
    (hx : ∀ i : Fin 11, 3 ≤ i.1 → i.1 ≤ 7 → 0 ≤ x i) (hy : ∀ i : Fin 11, 3 ≤ i.1 → i.1 ≤ 7 → 0 ≤ y i) :
    0 ≤ bil M x y := by
  refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
  obtain ⟨h0, h | ⟨a, b, c, d⟩⟩ := hM i j
  · simp [h]
  · exact mul_nonneg (by exact_mod_cast h0) (mul_nonneg (hx i a b) (hy j c d))

/-- The finite algebraic statement for two fields. -/
theorem algebra {x y : Fin 11 → ℝ} {U g p U' g' p' r : ℝ} (hr : 0 ≤ r)
    (hx : ∀ i : Fin 11, 3 ≤ i.1 → i.1 ≤ 7 → 0 ≤ x i) (hy : ∀ i : Fin 11, 3 ≤ i.1 → i.1 ≤ 7 → 0 ≤ y i)
    (gx : (gram x).PosSemidef) (gy : (gram y).PosSemidef)
    (x0 : x 0 = U ^ 2) (x3 : x 3 = p) (x8 : x 8 = g * U) (x10 : x 10 = g ^ 2)
    (y0 : y 0 = U' ^ 2) (y3 : y 3 = p') (y8 : y 8 = g' * U') (y10 : y 10 = g' ^ 2) :
    0 ≤ (bil (D₀ μ) x y + 3 * bil F₀ x y + bil (dF F₀) x y)
      + r * (bil D₁ x y + 2 * bil F₁ x y + bil (dF F₁) x y)
      + r ^ 2 * (bil D₂ x y + bil (cr 3 3) x y + bil (dF (cr 3 3)) x y) := by
  have e0 := bil_congr identity₀ x y
  have e1 := bil_congr identity₁ x y
  have e2 := bil_congr identity₂ x y
  simp only [bil_add, bil_smul] at e0 e1 e2
  push_cast at e0 e1 e2
  rw [e0, e1, e2]
  have hp := hx 3 (by decide) (by decide)
  have hp' := hy 3 (by decide) (by decide)
  have o (z : Fin 11) (a : 3 ≤ z.1) (b : z.1 ≤ 7) {M L d} (h : Psd (n := 5) M L d) :=
    outer_nonneg h z gx gy (hx z a b) (hy z a b)
  have q2 := o 4 (by decide) (by decide) psd2
  have q4 := o 6 (by decide) (by decide) psd4
  have q6 := o 7 (by decide) (by decide) psd6
  have q1 := mul_nonneg hr (o 3 (by decide) (by decide) psd1)
  have q3 := mul_nonneg hr (o 4 (by decide) (by decide) psd3)
  have q5 := mul_nonneg hr (o 6 (by decide) (by decide) psd5)
  have q7 := mul_nonneg hr (o 7 (by decide) (by decide) psd7)
  have q8 := tens_nonneg psd8 gx gy
  have q9 := mul_nonneg hr (tens_nonneg psd9 gx gy)
  have n0 := bil_nonneg N₀_nonneg hx hy
  have n1 := mul_nonneg hr (bil_nonneg N₁_nonneg hx hy)
  have b : 0 ≤ bil (outer 3 l0) x y + r * bil (outer 3 l1) x y + r ^ 2 * bil (outer 3 l2) x y := by
    rw [x3] at hp; rw [y3] at hp'
    refine (add_nonneg (mul_nonneg hp (block0 g' (g' - U') r))
      (mul_nonneg hp' (block0 g (g - U) r))).trans_eq ?_
    simp only [bil_outer]
    simp [Fin.sum_univ_succ, l0, l1, l2]
    simp only [x0, x3, x8, x10, y0, y3, y8, y10]
    ring
  linarith

/-! ## The inequality on one cone -/

/-- `rate₂` in the state variables. -/
theorem rate₂_eq_gen (γ δ : ℝ → ℝ) (μ : ℚ) (g g' a : ℝ) {d : ℝ} (hd : 0 < d) :
    rate₂ γ δ μ a d = d ^ 2 * bil (D₀ μ) (st γ g d) (st δ g' d) + a * d * bil D₁ (st γ g d) (st δ g' d)
      + a ^ 2 * bil D₂ (st γ g d) (st δ g' d) := by
  have e0 : bil (D₀ μ) (st γ g d) (st δ g' d) = (1 - μ) * bil (cr 4 4) (st γ g d) (st δ g' d)
      - bil (cr 4 0) (st γ g d) (st δ g' d) + bil (cr 4 5) (st γ g d) (st δ g' d)
      + bil (cr 5 0) (st γ g d) (st δ g' d) - 1 / 2 * bil (cr 0 0) (st γ g d) (st δ g' d)
      + bil (cr 3 6) (st γ g d) (st δ g' d) := by
    simp only [bil, D₀, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
  have e1 : bil D₁ (st γ g d) (st δ g' d) = 2 * bil (cr 3 7) (st γ g d) (st δ g' d)
      - 2 * bil (cr 3 1) (st γ g d) (st δ g' d) := by
    simp only [bil, D₁, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
  have e2 : bil D₂ (st γ g d) (st δ g' d) = bil (cr 3 3) (st γ g d) (st δ g' d) := rfl
  rw [e0, e1, e2]
  simp only [bil_cr]
  simp only [st, vec, Matrix.cons_val, rate₂]
  field_simp
  ring

theorem rate₂_eq (γ δ : ℝ → ℝ) (g g' a : ℝ) {d : ℝ} (hd : 0 < d) :
    rate₂ γ δ μ a d = d ^ 2 * bil (D₀ μ) (st γ g d) (st δ g' d) + a * d * bil D₁ (st γ g d) (st δ g' d)
      + a ^ 2 * bil D₂ (st γ g d) (st δ g' d) := rate₂_eq_gen γ δ μ g g' a hd

variable {γ δ : ℝ → ℝ} {C C' : ℝ}

theorem rate₂_add_deriv_nonneg (h : Profile γ C) (h' : Profile δ C') {a d : ℝ} (ha : 0 < a) (hd : 0 < d) :
    ∃ V', HasDerivAt (V γ δ a) V' d ∧ 0 ≤ rate₂ γ δ μ a d + V' := by
  have i := hasDerivAt_id' d
  have b (F) := bil_deriv F (st_deriv h.cont hd) (st_deriv h'.cont hd)
  have key := (((i.fun_pow 3).fun_mul (b F₀)).fun_add
    (((i.fun_pow 2).const_mul a).fun_mul (b F₁))).fun_add
    ((i.const_mul (a ^ 2)).fun_mul (b (cr 3 3)))
  have hV : V γ δ a = fun t => t ^ 3 * bil F₀ (st γ (γ d) t) (st δ (δ d) t)
      + a * t ^ 2 * bil F₁ (st γ (γ d) t) (st δ (δ d) t)
      + a ^ 2 * t * bil (cr 3 3) (st γ (γ d) t) (st δ (δ d) t) := by
    funext t
    simp only [V, bil_low low₀ γ δ (γ d) (δ d) t, bil_low low₁ γ δ (γ d) (δ d) t,
      bil_low low₂ γ δ (γ d) (δ d) t]
  refine ⟨_, hV ▸ key, ?_⟩
  have A := algebra (x := st γ (γ d) d) (y := st δ (δ d) d) (r := a / d) (by positivity)
    (st_nonneg h hd _) (st_nonneg h' hd _) (gram_psd h.cont hd) (gram_psd h'.cont hd)
    rfl rfl rfl rfl rfl rfl rfl rfl
  refine (mul_nonneg (sq_nonneg d) A).trans_eq ?_
  rw [rate₂_eq γ δ (γ d) (δ d) a hd]
  generalize bil (D₀ μ) _ _ = x1; generalize bil D₁ _ _ = x2; generalize bil D₂ _ _ = x3
  generalize bil F₀ _ _ = x4; generalize bil F₁ _ _ = x5; generalize bil (cr 3 3) _ _ = x6
  generalize bil (dF F₀) _ _ = x7; generalize bil (dF F₁) _ _ = x8
  generalize bil (dF (cr 3 3)) _ _ = x9
  push_cast
  field_simp
  ring

/-- Growth exponents of the entries at `d → 0` and decay exponents at `d → ∞`. -/
def wN : Fin 11 → ℕ := ![0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
def wF : Fin 11 → ℕ := ![2, 2, 2, 1, 3, 2, 3, 2, 9, 9, 9]

theorem near_st (h : Profile γ C) {d : ℝ} (hd : 0 < d) (i : Fin 11) :
    |st γ 0 d i| * d ^ wN i ≤ C ^ 2 := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h.near hd
  have h7 := h.tail_abs hd
  have hC := h.C_nonneg
  have mm : ∀ {x y : ℝ}, |x| ≤ C → |y| ≤ C → |x * y| ≤ C ^ 2 := fun hx hy => by
    rw [abs_mul, sq]; exact mul_le_mul hx hy (abs_nonneg _) hC
  have hsq := sq_nonneg C
  fin_cases i
  · show |(J γ d / d) ^ 2| * d ^ 0 ≤ C ^ 2
    simpa [sq] using mm h1 h1
  · show |(J γ d / d) * (B γ d / d ^ 2)| * d ^ 0 ≤ C ^ 2
    simpa using mm h1 h2
  · show |(B γ d / d ^ 2) ^ 2| * d ^ 0 ≤ C ^ 2
    simpa [sq] using mm h2 h2
  · exact (mul_one _).trans_le h3
  · show |tail γ d / d| * d ^ 1 ≤ C ^ 2
    rw [abs_div, abs_of_pos hd, pow_one, div_mul_cancel₀ _ hd.ne']; exact h7
  · exact (mul_one _).trans_le h4
  · exact (mul_one _).trans_le h5
  · exact (mul_one _).trans_le h6
  · show |0 * (J γ d / d)| * d ^ 0 ≤ C ^ 2
    simpa using hsq
  · show |0 * (B γ d / d ^ 2)| * d ^ 0 ≤ C ^ 2
    simpa using hsq
  · show |(0 : ℝ) ^ 2| * d ^ 0 ≤ C ^ 2
    simpa using hsq

theorem far_st (h : Profile γ C) {d : ℝ} (hd : 0 < d) (i : Fin 11) :
    |st γ 0 d i| * d ^ wF i ≤ C ^ 2 := by
  obtain ⟨h1, h2, h3⟩ := h.far hd
  have h4 := h.tail_sq hd
  have h5 := h.J_le hd.le
  have h6 := h.S₀_le hd.le
  have h7 := h.S₁_le hd.le
  have hC := h.C_nonneg
  have hn := hd.ne'
  have mm : ∀ {x y : ℝ}, |x| ≤ C → |y| ≤ C → |x * y| ≤ C ^ 2 := fun hx hy => by
    rw [abs_mul, sq]; exact mul_le_mul hx hy (abs_nonneg _) hC
  have hsq := sq_nonneg C
  have key : ∀ {x y : ℝ} (n : ℕ), |y| ≤ C ^ 2 → x * d ^ n = y → |x| * d ^ n ≤ C ^ 2 := fun {x _} n hy e => by
    have : |x * d ^ n| = |x| * d ^ n := by rw [abs_mul, abs_of_pos (pow_pos hd n)]
    rwa [← this, e]
  fin_cases i
  · exact key (x := (J γ d / d) ^ 2) 2 (mm h5 h5) (by field_simp)
  · exact key (x := (J γ d / d) * (B γ d / d ^ 2)) 2 (mm h5 h1) (by field_simp)
  · exact key (x := (B γ d / d ^ 2) ^ 2) 2 (mm h1 h1) (by field_simp)
  · exact key (x := P γ d / d) 1 (h2) (by field_simp)
  · exact key (x := tail γ d / d) 3 (h4) (by field_simp)
  · exact key (x := N γ d / d ^ 3) 2 (h3) (by field_simp)
  · exact key (x := S₀ γ d / d ^ 3) 3 (h6) (by field_simp)
  · exact key (x := S₁ γ d / d ^ 2) 2 (h7) (by field_simp)
  · show |0 * (J γ d / d)| * d ^ 9 ≤ C ^ 2
    simpa using hsq
  · show |0 * (B γ d / d ^ 2)| * d ^ 9 ≤ C ^ 2
    simpa using hsq
  · show |(0 : ℝ) ^ 2| * d ^ 9 ≤ C ^ 2
    simpa using hsq

/-- Sum of the absolute values of the entries. -/
noncomputable def nrm (F : Fin 11 → Fin 11 → ℚ) : ℝ := ∑ i, ∑ j, |(F i j : ℝ)|

theorem bil_bound {F : Fin 11 → Fin 11 → ℚ} {x y : Fin 11 → ℝ} {w : Fin 11 → ℕ} {t A A' s : ℝ} {k : ℕ}
    (ht : 0 < t) (hs : 0 ≤ s) (hx : ∀ i, |x i| * t ^ w i ≤ A) (hy : ∀ i, |y i| * t ^ w i ≤ A')
    (hk : ∀ i j, F i j = 0 ∨ t ^ k ≤ t ^ (w i + w j) * s) :
    |t ^ k * bil F x y| ≤ nrm F * (A * A') * s := by
  have hA : 0 ≤ A := (by positivity : 0 ≤ |x 0| * t ^ w 0).trans (hx 0)
  unfold bil nrm
  rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i _ => ?_)
  rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
  rcases hk i j with h0 | hk
  · simp [h0]
  · rw [abs_mul, abs_mul, abs_mul, abs_of_pos (pow_pos ht k)]
    calc t ^ k * (|(F i j : ℝ)| * (|x i| * |y j|))
        ≤ (t ^ (w i + w j) * s) * (|(F i j : ℝ)| * (|x i| * |y j|)) := by gcongr
      _ = |(F i j : ℝ)| * ((|x i| * t ^ w i) * (|y j| * t ^ w j)) * s := by rw [pow_add]; ring
      _ ≤ |(F i j : ℝ)| * (A * A') * s := by
          gcongr
          · exact hx i
          · exact hy j

theorem near_bound (h : Profile γ C) (h' : Profile δ C') {F : Fin 11 → Fin 11 → ℚ} {k s : ℕ}
    (hF : ∀ i j, F i j = 0 ∨ wN i + wN j + s ≤ k) {t : ℝ} (ht : 0 < t) (h1 : t ≤ 1) :
    |t ^ k * bil F (st γ 0 t) (st δ 0 t)| ≤ nrm F * (C ^ 2 * C' ^ 2) * t ^ s :=
  bil_bound ht (by positivity) (near_st h ht) (near_st h' ht) fun i j => (hF i j).imp id fun e => by
    rw [← pow_add]; exact pow_le_pow_of_le_one ht.le h1 e

theorem far_bound (h : Profile γ C) (h' : Profile δ C') {F : Fin 11 → Fin 11 → ℚ} {k s : ℕ}
    (hF : ∀ i j, F i j = 0 ∨ k + s ≤ wF i + wF j) {t : ℝ} (h1 : 1 ≤ t) :
    |t ^ k * bil F (st γ 0 t) (st δ 0 t)| ≤ nrm F * (C ^ 2 * C' ^ 2) * (t ^ s)⁻¹ := by
  have ht : 0 < t := by linarith
  refine bil_bound ht (by positivity) (far_st h ht) (far_st h' ht) fun i j => (hF i j).imp id fun e => ?_
  rw [← div_eq_mul_inv, le_div_iff₀ (by positivity), ← pow_add]
  exact pow_le_pow_right₀ h1 e

theorem near_zero (h : Profile γ C) (h' : Profile δ C') {F : Fin 11 → Fin 11 → ℚ} {k : ℕ}
    (hF : ∀ i j, F i j = 0 ∨ wN i + wN j + 1 ≤ k) :
    Tendsto (fun t => t ^ k * bil F (st γ 0 t) (st δ 0 t)) (𝓝[>] 0) (𝓝 0) := by
  refine squeeze_zero_norm' (a := fun t => nrm F * (C ^ 2 * C' ^ 2) * t ^ 1) ?_ ?_
  · filter_upwards [Ioc_mem_nhdsGT zero_lt_one] with t ht
    exact near_bound h h' hF ht.1 ht.2
  · have : Tendsto (fun t : ℝ => nrm F * (C ^ 2 * C' ^ 2) * t ^ 1) (𝓝 0)
        (𝓝 (nrm F * (C ^ 2 * C' ^ 2) * 0 ^ 1)) := (continuous_const.mul (continuous_pow 1)).tendsto 0
    simpa using this.mono_left nhdsWithin_le_nhds

theorem far_zero (h : Profile γ C) (h' : Profile δ C') {F : Fin 11 → Fin 11 → ℚ} {k : ℕ}
    (hF : ∀ i j, F i j = 0 ∨ k + 1 ≤ wF i + wF j) :
    Tendsto (fun t => t ^ k * bil F (st γ 0 t) (st δ 0 t)) atTop (𝓝 0) := by
  refine squeeze_zero_norm' (a := fun t => nrm F * (C ^ 2 * C' ^ 2) * (t ^ 1)⁻¹) ?_ ?_
  · filter_upwards [eventually_ge_atTop 1] with t ht
    exact far_bound h h' hF ht
  · simpa using (tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul (nrm F * (C ^ 2 * C' ^ 2))

theorem st_cont (h : Profile γ C) (i : Fin 11) : ContinuousOn (fun t => st γ 0 t i) (Ioi 0) := by
  intro d hd
  refine ContinuousAt.continuousWithinAt ?_
  obtain ⟨hU, hb, hp, he, hm, h₀, h₁⟩ := scaledFlow h.cont hd
  fin_cases i
  · exact hU.continuousAt.pow 2
  · exact hU.continuousAt.mul hb.continuousAt
  · exact hb.continuousAt.pow 2
  · exact hp.continuousAt
  · exact he.continuousAt
  · exact hm.continuousAt
  · exact h₀.continuousAt
  · exact h₁.continuousAt
  · exact continuousAt_const.mul hU.continuousAt
  · exact continuousAt_const.mul hb.continuousAt
  · exact continuousAt_const

theorem term_integrable (h : Profile γ C) (h' : Profile δ C') {F : Fin 11 → Fin 11 → ℚ} {k : ℕ}
    (hN : ∀ i j, F i j = 0 ∨ wN i + wN j + 0 ≤ k) (hF : ∀ i j, F i j = 0 ∨ k + 2 ≤ wF i + wF j) :
    ContinuousOn (fun t => t ^ k * bil F (st γ 0 t) (st δ 0 t)) (Ioi 0) ∧
    IntegrableOn (fun t => t ^ k * bil F (st γ 0 t) (st δ 0 t)) (Ioi 0) := by
  have hc : ContinuousOn (fun t => t ^ k * bil F (st γ 0 t) (st δ 0 t)) (Ioi 0) := by
    unfold bil
    refine (continuous_pow k).continuousOn.fun_mul (continuousOn_finsetSum _ fun i _ =>
      continuousOn_finsetSum _ fun j _ => ?_)
    exact continuousOn_const.fun_mul ((st_cont h i).fun_mul (st_cont h' j))
  refine ⟨hc, ?_⟩
  rw [← Ioc_union_Ioi_eq_Ioi zero_le_one]
  refine IntegrableOn.union ?_ ?_
  · have hkc : IntegrableOn (fun _ : ℝ => nrm F * (C ^ 2 * C' ^ 2) * 1) (Ioc (0 : ℝ) 1) :=
      integrableOn_const (by simp)
    refine hkc.mono' ((hc.mono Ioc_subset_Ioi_self).aestronglyMeasurable measurableSet_Ioc) ?_
    refine (ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall fun t ht => ?_)
    simpa using near_bound h h' hN ht.1 ht.2
  · have hw : IntegrableOn (fun d : ℝ => nrm F * (C ^ 2 * C' ^ 2) * d ^ (-2 : ℝ)) (Ioi 1) :=
      (integrableOn_Ioi_rpow_of_lt (by norm_num) zero_lt_one).const_mul _
    refine hw.mono' ((hc.mono (Ioi_subset_Ioi zero_le_one)).aestronglyMeasurable measurableSet_Ioi) ?_
    refine (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t (ht : 1 < t) => ?_)
    have hp : 0 < t := by linarith
    refine (far_bound h h' hF ht.le).trans_eq ?_
    rw [Real.rpow_neg hp.le, show t ^ (2 : ℝ) = t ^ 2 by norm_cast]

/-- **One-cone inequality for two fields.** For all profiles `γ`, `δ` of the class and `a > 0`:
`Φ₂(a) ≥ (1/30) (E_γ 𝒦_δ + E_δ 𝒦_γ)`, with exchange weight `μ = 4231/4658`. -/
theorem one_cone_two_fields (h : Profile γ C) (h' : Profile δ C') {a : ℝ} (ha : 0 < a) :
    1 / 30 * (E γ * K δ + E δ * K γ) ≤ Phi₂ γ δ μ a := by
  -- limits at `0`
  have a0 := near_zero h h' (F := F₀) (k := 3) (by decide +kernel)
  have a1 := near_zero h h' (F := fun i j => F₁ i j - (-1476007056489613/21227145655692340) * cr 4 4 i j) (k := 2) (by decide +kernel)
  have a2 := near_zero h h' (F := cr 3 3) (k := 1) (by decide +kernel)
  have l0 : Tendsto (V γ δ a) (𝓝[>] 0) (𝓝 (2 * (-1476007056489613/21227145655692340) * a * (E γ * E δ))) := by
    have := ((a0.add (a1.const_mul a)).add (a2.const_mul (a ^ 2))).add
      ((h.tail_tendsto.mul h'.tail_tendsto).const_mul (2 * (-1476007056489613/21227145655692340) * a))
    simp only [mul_zero, zero_add] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t (ht : 0 < t)
    have e : bil F₁ (st γ 0 t) (st δ 0 t)
        = bil (fun i j => F₁ i j - (-1476007056489613/21227145655692340) * cr 4 4 i j) (st γ 0 t) (st δ 0 t)
          + (-1476007056489613/21227145655692340) * bil (cr 4 4) (st γ 0 t) (st δ 0 t) := by
      simp only [bil, Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
    have e4 : ∀ (γ : ℝ → ℝ), st γ 0 t 4 = tail γ t / t := fun _ => rfl
    simp only [V, e, bil_cr, e4]
    field_simp
    ring_nf
  -- limits at `∞`
  have b0 := far_zero h h' (F := fun i j => F₀ i j + 1 / 30 * cr 3 7 i j) (k := 3) (by decide +kernel)
  have b1 := far_zero h h' (F := fun i j => F₁ i j - (119777796081/142838963810) * cr 3 3 i j) (k := 2) (by decide +kernel)
  have b2 := far_zero h h' (F := cr 3 3) (k := 1) (by decide +kernel)
  have l1 : Tendsto (V γ δ a) atTop
      (𝓝 (-(1 / 30) * (E γ * K δ + E δ * K γ) + 2 * (119777796081/142838963810) * a * (E γ * E δ))) := by
    have := ((b0.add (b1.const_mul a)).add (b2.const_mul (a ^ 2))).add
      ((((h.P_tendsto.mul h'.S₁_tendsto).add (h'.P_tendsto.mul h.S₁_tendsto)).const_mul (-(1 / 30))).add
        ((h.P_tendsto.mul h'.P_tendsto).const_mul (2 * (119777796081/142838963810) * a)))
    simp only [mul_zero, zero_add] at this
    refine this.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with t ht
    have e : bil F₀ (st γ 0 t) (st δ 0 t)
        = bil (fun i j => F₀ i j + 1 / 30 * cr 3 7 i j) (st γ 0 t) (st δ 0 t)
          - 1 / 30 * bil (cr 3 7) (st γ 0 t) (st δ 0 t) := by
      simp only [bil, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
    have e' : bil F₁ (st γ 0 t) (st δ 0 t)
        = bil (fun i j => F₁ i j - (119777796081/142838963810) * cr 3 3 i j) (st γ 0 t) (st δ 0 t)
          + (119777796081/142838963810) * bil (cr 3 3) (st γ 0 t) (st δ 0 t) := by
      simp only [bil, Finset.mul_sum, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by push_cast; ring
    have e3 : ∀ (γ : ℝ → ℝ), st γ 0 t 3 = P γ t / t := fun _ => rfl
    have e7 : ∀ (γ : ℝ → ℝ), st γ 0 t 7 = S₁ γ t / t ^ 2 := fun _ => rfl
    simp only [V, e, e', bil_cr, e3, e7]
    field_simp
    ring_nf
  -- the rate is continuous and integrable
  obtain ⟨c0, i0⟩ := term_integrable h h' (F := D₀ μ) (k := 2) (by decide +kernel) (by decide +kernel)
  obtain ⟨c1, i1⟩ := term_integrable h h' (F := D₁) (k := 1) (by decide +kernel) (by decide +kernel)
  obtain ⟨c2, i2⟩ := term_integrable h h' (F := D₂) (k := 0) (by decide +kernel) (by decide +kernel)
  have eq : EqOn (fun t => t ^ 2 * bil (D₀ μ) (st γ 0 t) (st δ 0 t)
      + a * (t ^ 1 * bil D₁ (st γ 0 t) (st δ 0 t)) + a ^ 2 * (t ^ 0 * bil D₂ (st γ 0 t) (st δ 0 t)))
      (rate₂ γ δ μ a) (Ioi 0) := fun t ht => by
    rw [rate₂_eq γ δ 0 0 a ht]; ring
  have hc : ContinuousOn (rate₂ γ δ μ a) (Ioi 0) :=
    ((c0.add (continuousOn_const.mul c1)).add (continuousOn_const.mul c2)).congr eq.symm
  have hi : IntegrableOn (rate₂ γ δ μ a) (Ioi 0) :=
    ((i0.add (i1.const_mul a)).add (i2.const_mul (a ^ 2))).congr_fun eq measurableSet_Ioi
  have main := integral_ge hc hi (fun d hd => rate₂_add_deriv_nonneg h h' ha hd) l0 l1
  have hE : 0 ≤ a * (E γ * E δ) := mul_nonneg ha.le (mul_nonneg (E_nonneg) (E_nonneg))
  have hμ : (μ : ℝ) = 4231 / 4658 := by norm_num [μ]
  have num : (0 : ℝ) ≤ 4231 / 4658 + (-1476007056489613/21227145655692340) - (119777796081/142838963810) := by norm_num
  have := mul_nonneg num hE
  unfold Phi₂
  rw [hμ] at main ⊢
  linarith

#print axioms one_cone_two_fields

end Certificates.TwoField
