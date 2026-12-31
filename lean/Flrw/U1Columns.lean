import Flrw.U1Symbol

/-! # `KasnerOn` from bounds on the columns of a coframe

`kasnerOn_of_columns`: the metric is `-N² dt² + (α₁ dy^a + β₁ dy^b)² + (α₂ dy^a + β₂ dy^b)² + (γ dx³)²`. The columns `α`, `β`, `γ` are
`O(t^{p-ε})` with a Lipschitz bound in space, `p` the exponent of the column, and the determinants have the lower bounds of the same size up to
`t^{ε}`. Then the bounds `KasnerOn` hold. These are steps 4 and 5 of Lemma U. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The dual frame: bounds for the components of a vector from bounds for its three frame components. -/
theorem dual_bound {S : Set (V 3)} (hS : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1) {pa pb pc ε c : ℝ} (hε : 0 ≤ ε) {α₁ α₂ β₁ β₂ γ : V 3 → ℝ}
    (hα₁ : Bd S (pa - ε) fun _ => α₁) (hα₂ : Bd S (pa - ε) fun _ => α₂) (hβ₁ : Bd S (pb - ε) fun _ => β₁) (hβ₂ : Bd S (pb - ε) fun _ => β₂)
    (hc : 0 < c) (hd : ∀ z ∈ S, c * z 0 ^ (pa + pb + ε) ≤ |α₁ z * β₂ z - α₂ z * β₁ z|) (hγ : ∀ z ∈ S, c * z 0 ^ (pc + ε) ≤ |γ z|) :
    ∃ K, 0 < K ∧ ∀ z ∈ S, ∀ x y w r : ℝ, |α₁ z * x + β₁ z * y| ≤ r → |α₂ z * x + β₂ z * y| ≤ r → |γ z * w| ≤ r →
      |x| ≤ K * z 0 ^ (-(pa + 2 * ε)) * r ∧ |y| ≤ K * z 0 ^ (-(pb + 2 * ε)) * r ∧ |w| ≤ K * z 0 ^ (-(pc + 2 * ε)) * r := by
  obtain ⟨A₁, n1, a₁⟩ := hα₁
  obtain ⟨A₂, n2, a₂⟩ := hα₂
  obtain ⟨B₁, n3, b₁⟩ := hβ₁
  obtain ⟨B₂, n4, b₂⟩ := hβ₂
  refine ⟨(A₁ + A₂ + B₁ + B₂ + 1) / c, by positivity, fun z hz x y w r h1 h2 h3 => ?_⟩
  have h0 := (hS z hz).1
  have hr : 0 ≤ r := (abs_nonneg _).trans h1
  replace a₁ := (a₁ 0 z hz z hz rfl).1
  replace a₂ := (a₂ 0 z hz z hz rfl).1
  replace b₁ := (b₁ 0 z hz z hz rfl).1
  replace b₂ := (b₂ 0 z hz z hz rfl).1
  -- division by a determinant
  have div : ∀ {X D p s B : ℝ}, c * z 0 ^ p ≤ |D| → |X * D| ≤ B * z 0 ^ s * r → 0 ≤ B → B ≤ A₁ + A₂ + B₁ + B₂ + 1 →
      |X| ≤ (A₁ + A₂ + B₁ + B₂ + 1) / c * z 0 ^ (s - p) * r := fun {X D p s B} k1 k2 k3 k4 => by
    have q1 := Real.rpow_pos_of_pos h0 p
    have q2 := Real.rpow_pos_of_pos h0 s
    rw [abs_mul] at k2
    have k5 := (mul_le_mul_of_nonneg_left k1 (abs_nonneg X)).trans k2
    rw [Real.rpow_sub h0]
    have k6 : B * z 0 ^ s * r ≤ (A₁ + A₂ + B₁ + B₂ + 1) * z 0 ^ s * r := by gcongr
    have e1 : (A₁ + A₂ + B₁ + B₂ + 1) / c * (z 0 ^ s / z 0 ^ p) * r = (A₁ + A₂ + B₁ + B₂ + 1) * z 0 ^ s * r / (c * z 0 ^ p) := by
      field_simp
    rw [e1, le_div_iff₀ (by positivity)]
    exact k5.trans k6
  have qa := Real.rpow_nonneg h0.le (pa - ε)
  have qb := Real.rpow_nonneg h0.le (pb - ε)
  refine ⟨?_, ?_, ?_⟩
  · have := div (X := x) (B := B₁ + B₂) (s := pb - ε) (hd z hz) (by
      rw [show x * (α₁ z * β₂ z - α₂ z * β₁ z) = (α₁ z * x + β₁ z * y) * β₂ z - (α₂ z * x + β₂ z * y) * β₁ z by ring]
      refine (abs_sub _ _).trans ?_
      rw [abs_mul, abs_mul]
      have k1 := mul_le_mul h1 b₂ (abs_nonneg _) hr
      have k2 := mul_le_mul h2 b₁ (abs_nonneg _) hr
      linarith) (by positivity) (by linarith)
    rwa [show pb - ε - (pa + pb + ε) = -(pa + 2 * ε) by ring] at this
  · have := div (X := y) (B := A₁ + A₂) (s := pa - ε) (hd z hz) (by
      rw [show y * (α₁ z * β₂ z - α₂ z * β₁ z) = (α₂ z * x + β₂ z * y) * α₁ z - (α₁ z * x + β₁ z * y) * α₂ z by ring]
      refine (abs_sub _ _).trans ?_
      rw [abs_mul, abs_mul]
      have k1 := mul_le_mul h2 a₁ (abs_nonneg _) hr
      have k2 := mul_le_mul h1 a₂ (abs_nonneg _) hr
      linarith) (by positivity) (by linarith)
    rwa [show pa - ε - (pa + pb + ε) = -(pb + 2 * ε) by ring] at this
  · have := div (X := w) (B := 1) (s := -ε) (hγ z hz) (by
      rw [mul_comm w, one_mul]
      exact h3.trans (le_mul_of_one_le_left hr (Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0 (hS z hz).2 (by linarith)))) zero_le_one (by linarith)
    rwa [show -ε - (pc + ε) = -(pc + 2 * ε) by ring] at this

/-- A timelike vector stays timelike after a relative change `δ` of the frame components and `m` of the lapse, if its space part is multiplied by
`1 - θ`, `θ ≥ 3δ + m`. -/
theorem cone_change {f₁ f₂ f₃ F₁ F₂ F₃ δ m ν ν' v₀ θ : ℝ} (hν : 0 < ν) (hν' : 0 ≤ ν') (hv : 0 < v₀) (hδ0 : 0 ≤ δ) (hm : 0 ≤ m) (hθ1 : θ < 1)
    (h : f₁ ^ 2 + f₂ ^ 2 + f₃ ^ 2 < (ν * v₀) ^ 2) (d1 : |F₁ - f₁| ≤ δ * (ν * v₀)) (d2 : |F₂ - f₂| ≤ δ * (ν * v₀)) (d3 : |F₃ - f₃| ≤ δ * (ν * v₀))
    (t1 : ν ≤ (1 + m) * ν') (t2 : 3 * δ + m ≤ θ) : ((1 - θ) * F₁) ^ 2 + ((1 - θ) * F₂) ^ 2 + ((1 - θ) * F₃) ^ 2 < (ν' * v₀) ^ 2 := by
  have hr : 0 < ν * v₀ := mul_pos hν hv
  set r := ν * v₀ with hrd
  have sq : ∀ {F f : ℝ}, f ^ 2 ≤ r ^ 2 → |F - f| ≤ δ * r → F ^ 2 ≤ f ^ 2 + (2 * δ + δ ^ 2) * r ^ 2 := fun {F f} u0 u2 => by
    have u1 := abs_le_of_sq_le_sq u0 hr.le
    have u3 := mul_le_mul u1 u2 (abs_nonneg _) hr.le
    rw [← abs_mul] at u3
    have u4 : (F - f) ^ 2 ≤ (δ * r) ^ 2 := by rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) u2 2
    have u5 := le_abs_self (f * (F - f))
    linarith [show F ^ 2 = f ^ 2 + 2 * (f * (F - f)) + (F - f) ^ 2 by ring, show (2 * δ + δ ^ 2) * r ^ 2 = 2 * (r * (δ * r)) + (δ * r) ^ 2 by ring]
  have s1 := sq (by linarith [sq_nonneg f₂, sq_nonneg f₃]) d1
  have s2 := sq (by linarith [sq_nonneg f₁, sq_nonneg f₃]) d2
  have s3 := sq (by linarith [sq_nonneg f₁, sq_nonneg f₂]) d3
  have s4 : F₁ ^ 2 + F₂ ^ 2 + F₃ ^ 2 < ((1 + 3 * δ) * r) ^ 2 := by
    have := mul_nonneg (sq_nonneg δ) (sq_nonneg r)
    linarith [show ((1 + 3 * δ) * r) ^ 2 = r ^ 2 + 3 * ((2 * δ + δ ^ 2) * r ^ 2) + 6 * (δ ^ 2 * r ^ 2) by ring]
  have t3 : (1 - θ) * ((1 + 3 * δ) * (1 + m)) ≤ 1 := by
    have u1 := Real.add_one_le_exp (-θ)
    have u2 := Real.add_one_le_exp (3 * δ)
    have u3 := Real.add_one_le_exp m
    calc _ ≤ Real.exp (-θ) * (Real.exp (3 * δ) * Real.exp m) :=
          mul_le_mul (by linarith) (mul_le_mul (by linarith) (by linarith) (by linarith) (Real.exp_nonneg _)) (by positivity) (Real.exp_nonneg _)
      _ = Real.exp (3 * δ + m - θ) := by rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
      _ ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
  have t4 : (1 - θ) * ((1 + 3 * δ) * r) ≤ ν' * v₀ := by
    have u1 := mul_le_mul_of_nonneg_right t1 hv.le
    have u2 := mul_le_mul_of_nonneg_left u1 (mul_nonneg (sub_nonneg.2 hθ1.le) (show 0 ≤ 1 + 3 * δ by positivity))
    have u3 := mul_le_mul_of_nonneg_right t3 (mul_nonneg hν' hv.le)
    rw [hrd]; linarith
  have t5 := pow_le_pow_left₀ (mul_nonneg (sub_nonneg.2 hθ1.le) (by positivity)) t4 2
  have t7 := mul_lt_mul_of_pos_left s4 (pow_pos (sub_pos.2 hθ1) 2)
  rw [mul_pow (1 - θ)] at t5
  linarith [show ((1 - θ) * F₁) ^ 2 + ((1 - θ) * F₂) ^ 2 + ((1 - θ) * F₃) ^ 2 = (1 - θ) ^ 2 * (F₁ ^ 2 + F₂ ^ 2 + F₃ ^ 2) by ring]

set_option maxHeartbeats 800000 in
theorem kasnerOn_of_columns {S : Set (V 3)} (hS : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1) {𝔥 : Met 3} {a b : Fin 3} (hj : ∀ j : Fin 3, j = a ∨ j = b ∨ j = 2)
    {p : Fin 3 → ℝ} {ε c : ℝ} (hε : 0 < ε) {N α₁ α₂ β₁ β₂ γ : V 3 → ℝ}
    (h𝔥 : ∀ z ∈ S, ∀ u : V 3, 𝔥 z u u = -(N z * u 0) ^ 2 + ((α₁ z * u a.succ + β₁ z * u b.succ) ^ 2 + (α₂ z * u a.succ + β₂ z * u b.succ) ^ 2 +
      (γ z * u (2 : Fin 3).succ) ^ 2))
    (hN : ∀ z ∈ S, 1 / 2 ≤ N z ∧ N z ≤ 2) (hNL : Bd S 0 fun _ => N)
    (hα₁ : Bd S (p a - ε) fun _ => α₁) (hα₂ : Bd S (p a - ε) fun _ => α₂) (hβ₁ : Bd S (p b - ε) fun _ => β₁) (hβ₂ : Bd S (p b - ε) fun _ => β₂)
    (hγ : Bd S (p 2 - ε) fun _ => γ)
    (hc : 0 < c) (hd : ∀ z ∈ S, c * z 0 ^ (p a + p b + ε) ≤ |α₁ z * β₂ z - α₂ z * β₁ z|) (hγ' : ∀ z ∈ S, c * z 0 ^ (p 2 + ε) ≤ |γ z|)
    (hp : ∀ j, p j + 6 * ε ≤ 1) (hneg : p a + 2 * ε < 0) : Nonempty (KasnerOn S 𝔥) := by
  obtain ⟨K, hK, H⟩ := dual_bound hS hε.le hα₁ hα₂ hβ₁ hβ₂ hc hd hγ'
  obtain ⟨A₁, n1, a₁⟩ := hα₁
  obtain ⟨A₂, n2, a₂⟩ := hα₂
  obtain ⟨B₁, n3, b₁⟩ := hβ₁
  obtain ⟨B₂, n4, b₂⟩ := hβ₂
  obtain ⟨G, n5, g₁⟩ := hγ
  obtain ⟨M, n6, hM⟩ := hNL
  set Z := A₁ + A₂ + B₁ + B₂ + G with hZ
  have hZ0 : 0 ≤ Z := by positivity
  refine ⟨{
    a := fun j => p j + 2 * ε, C := 2 * K, e := ε, L := 3 * (K * Z) + 2 * M, i := a, κ := -(p a + 2 * ε), c := (K ^ 2)⁻¹, Λ := fun _ => 4
    C_nonneg := by positivity, L_nonneg := by positivity, e_pos := hε, κ_pos := by linarith, c_pos := by positivity
    a_le := fun j => by linarith [hp j]
    speed := ?_, cones := ?_, expand := ?_ }⟩
  · intro z hz v hv j
    obtain ⟨hv0, h1⟩ := hv
    rw [h𝔥 z hz] at h1
    have hr : 0 ≤ N z * v 0 := mul_nonneg (by linarith [(hN z hz).1]) hv0.le
    have f1 : |α₁ z * v a.succ + β₁ z * v b.succ| ≤ N z * v 0 := abs_le_of_sq_le_sq (by
      nlinarith [sq_nonneg (α₂ z * v a.succ + β₂ z * v b.succ), sq_nonneg (γ z * v (2 : Fin 3).succ)]) hr
    have f2 : |α₂ z * v a.succ + β₂ z * v b.succ| ≤ N z * v 0 := abs_le_of_sq_le_sq (by
      nlinarith [sq_nonneg (α₁ z * v a.succ + β₁ z * v b.succ), sq_nonneg (γ z * v (2 : Fin 3).succ)]) hr
    have f3 : |γ z * v (2 : Fin 3).succ| ≤ N z * v 0 := abs_le_of_sq_le_sq (by
      nlinarith [sq_nonneg (α₁ z * v a.succ + β₁ z * v b.succ), sq_nonneg (α₂ z * v a.succ + β₂ z * v b.succ)]) hr
    obtain ⟨k1, k2, k3⟩ := H z hz _ _ _ _ f1 f2 f3
    have fin : ∀ {X s : ℝ}, X ≤ K * z 0 ^ s * (N z * v 0) → X ≤ 2 * K * z 0 ^ s * v 0 := fun {X s} h => h.trans (by
      have q := Real.rpow_nonneg (hS z hz).1.le s
      have := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (hN z hz).2 hv0.le) (mul_nonneg hK.le q)
      linarith)
    rcases hj j with rfl | rfl | rfl
    exacts [fin k1, fin k2, fin k3]
  · intro z hz z' hz' e θ hθ0 hθ1 hθ v hv
    obtain ⟨hv0, h1⟩ := hv
    refine ⟨hv0, ?_⟩
    rw [h𝔥 z hz] at h1
    rw [h𝔥 z' hz']
    simp only [vc_zero, vc_succ]
    have h0 := hS z hz
    set r := N z * v 0 with hrd
    have hr : 0 < r := mul_pos (by linarith [(hN z hz).1]) hv0
    set f₁ := α₁ z * v a.succ + β₁ z * v b.succ with hf₁
    set f₂ := α₂ z * v a.succ + β₂ z * v b.succ with hf₂
    set f₃ := γ z * v (2 : Fin 3).succ with hf₃
    have f1 : |f₁| ≤ r := abs_le_of_sq_le_sq (by nlinarith [sq_nonneg f₂, sq_nonneg f₃]) hr.le
    have f2 : |f₂| ≤ r := abs_le_of_sq_le_sq (by nlinarith [sq_nonneg f₁, sq_nonneg f₃]) hr.le
    have f3 : |f₃| ≤ r := abs_le_of_sq_le_sq (by nlinarith [sq_nonneg f₁, sq_nonneg f₂]) hr.le
    obtain ⟨k1, k2, k3⟩ := H z hz _ _ _ _ f1 f2 f3
    have hD := dd_nonneg z z'
    set D := dd z z' with hDd
    have qe : 0 < z 0 ^ (-(3 * ε)) := Real.rpow_pos_of_pos h0.1 _
    set δ := K * Z * (z 0 ^ (-(3 * ε)) * D) with hδ
    have hδ0 : 0 ≤ δ := by positivity
    -- the change of one column
    have ch : ∀ {X x P s : ℝ}, 0 ≤ P → |X| ≤ P * z 0 ^ (s - ε) * D → |x| ≤ K * z 0 ^ (-(s + 2 * ε)) * r →
        |X * x| ≤ K * P * (z 0 ^ (-(3 * ε)) * D) * r := fun {X x P s} hP u1 u2 => by
      rw [abs_mul]
      have q1 := Real.rpow_nonneg h0.1.le (s - ε)
      refine (mul_le_mul u1 u2 (abs_nonneg _) (by positivity)).trans (le_of_eq ?_)
      rw [show -(3 * ε) = (s - ε) + -(s + 2 * ε) by ring, Real.rpow_add h0.1]; ring
    have hw : 0 ≤ z 0 ^ (-(3 * ε)) * D * r := by positivity
    have c1 := ch n1 (a₁ 0 z hz z' hz' e).2 k1
    have c2 := ch n3 (b₁ 0 z hz z' hz' e).2 k2
    have c3 := ch n2 (a₂ 0 z hz z' hz' e).2 k1
    have c4 := ch n4 (b₂ 0 z hz z' hz' e).2 k2
    have c5 := ch n5 (g₁ 0 z hz z' hz' e).2 k3
    have col : ∀ {P P' R : ℝ}, 0 ≤ R → P + P' + R = Z → K * P * (z 0 ^ (-(3 * ε)) * D) * r + K * P' * (z 0 ^ (-(3 * ε)) * D) * r ≤ δ * r :=
      fun {P P' R} hR hP => by
        rw [hδ, ← hP]
        have := mul_nonneg (mul_nonneg hK.le hR) hw
        linarith
    have d1 : |(α₁ z' * v a.succ + β₁ z' * v b.succ) - f₁| ≤ δ * r := by
      rw [show (α₁ z' * v a.succ + β₁ z' * v b.succ) - f₁ = (α₁ z' - α₁ z) * v a.succ + (β₁ z' - β₁ z) * v b.succ by rw [hf₁]; ring]
      exact (abs_add_le _ _).trans ((add_le_add c1 c2).trans (col (R := A₂ + B₂ + G) (by positivity) (by rw [hZ]; ring)))
    have d2 : |(α₂ z' * v a.succ + β₂ z' * v b.succ) - f₂| ≤ δ * r := by
      rw [show (α₂ z' * v a.succ + β₂ z' * v b.succ) - f₂ = (α₂ z' - α₂ z) * v a.succ + (β₂ z' - β₂ z) * v b.succ by rw [hf₂]; ring]
      exact (abs_add_le _ _).trans ((add_le_add c3 c4).trans (col (R := A₁ + B₁ + G) (by positivity) (by rw [hZ]; ring)))
    have d3 : |γ z' * v (2 : Fin 3).succ - f₃| ≤ δ * r := by
      rw [show γ z' * v (2 : Fin 3).succ - f₃ = (γ z' - γ z) * v (2 : Fin 3).succ by rw [hf₃]; ring]
      refine c5.trans (le_trans (by linarith) (col (P := G) (P' := 0) (R := A₁ + A₂ + B₁ + B₂) (by positivity) (by rw [hZ]; ring)))
    -- the lapse
    have hN' := hN z' hz'
    have t1 : N z ≤ (1 + 2 * M * D) * N z' := by
      have u1 := (hM 0 z hz z' hz' e).2
      rw [Real.rpow_zero, mul_one] at u1
      have u2 : 0 ≤ M * D := by positivity
      nlinarith [(abs_le.1 u1).1]
    have t2 : 3 * δ + 2 * M * D ≤ θ := by
      refine le_trans ?_ hθ
      have u1 : z 0 ^ (-(3 * ε)) * D ≤ ∑ j : Fin 3, z 0 ^ (p j + 2 * ε + ε - 1) * |z' j.succ - z j.succ| := by
        rw [hDd, dd, Finset.mul_sum]
        exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right
          (Real.rpow_le_rpow_of_exponent_ge h0.1 h0.2 (by linarith [hp j])) (abs_nonneg _)
      have u2 : D ≤ z 0 ^ (-(3 * ε)) * D :=
        le_mul_of_one_le_left hD (Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0.1 h0.2 (by linarith))
      have u3 := mul_le_mul_of_nonneg_left u2 (mul_nonneg zero_le_two n6)
      refine le_trans ?_ (mul_le_mul_of_nonneg_left u1 (by positivity))
      rw [hδ]; linarith
    have := cone_change (m := 2 * M * D) (by linarith [(hN z hz).1]) (by linarith [hN'.1]) hv0 hδ0 (by positivity) hθ1
      (show f₁ ^ 2 + f₂ ^ 2 + f₃ ^ 2 < (N z * v 0) ^ 2 by linarith) d1 d2 d3 t1 t2
    linarith [show (α₁ z' * ((1 - θ) * v a.succ) + β₁ z' * ((1 - θ) * v b.succ)) ^ 2 + (α₂ z' * ((1 - θ) * v a.succ) + β₂ z' * ((1 - θ) * v b.succ)) ^ 2 +
        (γ z' * ((1 - θ) * v (2 : Fin 3).succ)) ^ 2 = ((1 - θ) * (α₁ z' * v a.succ + β₁ z' * v b.succ)) ^ 2 +
          ((1 - θ) * (α₂ z' * v a.succ + β₂ z' * v b.succ)) ^ 2 + ((1 - θ) * (γ z' * v (2 : Fin 3).succ)) ^ 2 by ring]
  · intro z hz w
    rw [h𝔥 z hz]
    have h0 := hS z hz
    set Q := (α₁ z * w a.succ + β₁ z * w b.succ) ^ 2 + (α₂ z * w a.succ + β₂ z * w b.succ) ^ 2 + (γ z * w (2 : Fin 3).succ) ^ 2 with hQ
    have hQ0 : 0 ≤ Q := by positivity
    have r2 := Real.sq_sqrt hQ0
    have hr := Real.sqrt_nonneg Q
    have k1 := (H z hz (w a.succ) (w b.succ) (w (2 : Fin 3).succ) (√Q) (abs_le_of_sq_le_sq (by rw [r2]; linarith [hQ, sq_nonneg (α₂ z * w a.succ + β₂ z * w b.succ), sq_nonneg (γ z * w (2 : Fin 3).succ)]) hr)
      (abs_le_of_sq_le_sq (by rw [r2]; linarith [hQ, sq_nonneg (α₁ z * w a.succ + β₁ z * w b.succ), sq_nonneg (γ z * w (2 : Fin 3).succ)]) hr)
      (abs_le_of_sq_le_sq (by rw [r2]; linarith [hQ, sq_nonneg (α₁ z * w a.succ + β₁ z * w b.succ), sq_nonneg (α₂ z * w a.succ + β₂ z * w b.succ)]) hr)).1
    have q := Real.rpow_pos_of_pos h0.1 (p a + 2 * ε)
    have k2 : z 0 ^ (p a + 2 * ε) * |w a.succ| ≤ K * √Q := by
      refine (mul_le_mul_of_nonneg_left k1 q.le).trans (le_of_eq ?_)
      rw [Real.rpow_neg h0.1.le]; field_simp
    have k3 := pow_le_pow_left₀ (by positivity) k2 2
    rw [mul_pow, mul_pow, sq_abs, r2] at k3
    have k4 : (K ^ 2)⁻¹ * (z 0 ^ (-(-(p a + 2 * ε))) * w a.succ) ^ 2 ≤ Q := by
      rw [neg_neg, inv_mul_le_iff₀ (by positivity), mul_pow]; exact k3
    have k5 : (N z * w 0) ^ 2 ≤ 4 * w 0 ^ 2 := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_right (by nlinarith [(hN z hz).1, (hN z hz).2]) (sq_nonneg _)
    linarith

end Flrw.Gen
