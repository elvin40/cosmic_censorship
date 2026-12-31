import Certificates.ConeBounds

/-! # The right side of the equations is Lipschitz in the unknown, on one cone

Two unknowns `(k,η)` and `(k',η')` in the class `ConeData`, with `|k−k'| ≤ e` and `|η_i−η'_i| ≤ e`.
Result: the rates differ by at most `37500 N Λ e`. This gives the contraction in `Existence.lean`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

variable {ι : Type*} [Fintype ι] {k k' : ℝ → ℝ} {η η' : ι → ℝ → ℝ} {Λ y e : ℝ}

theorem exp_sub_le {a b M : ℝ} (ha : a ≤ M) (hb : b ≤ M) : |Real.exp a - Real.exp b| ≤ Real.exp M * |a - b| := by
  have := (convex_Iic M).norm_image_sub_le_of_norm_hasDerivWithin_le (f := Real.exp) (f' := Real.exp)
    (C := Real.exp M) (fun x _ => (Real.hasDerivAt_exp x).hasDerivWithinAt) (fun x hx => by
      rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)]; exact Real.exp_le_exp.2 hx) (mem_Iic.2 hb) (mem_Iic.2 ha)
  simpa using this

section
variable (h : ConeData k η Λ) (h' : ConeData k' η' Λ) (e0 : 0 ≤ e) (hk : ∀ w, |k w - k' w| ≤ e)
  (hη : ∀ i w, |η i w - η' i w| ≤ e)
include h h' e0 hk hη

omit e0 hη in
theorem d_exp (w : ℝ) : |Real.exp (-k w) - Real.exp (-k' w)| ≤ 3 * e := by
  have a := abs_le.1 (h.k1 w)
  have b := abs_le.1 (h'.k1 w)
  have := exp_sub_le (a := -k w) (b := -k' w) (M := 1) (by linarith) (by linarith)
  have h1 := Real.exp_one_lt_d9
  refine this.trans ?_
  rw [show -k w - -k' w = -(k w - k' w) by ring, abs_neg]
  have := hk w
  gcongr; linarith

omit e0 hη in
theorem d_rr {v : ℝ} (hv : y ≤ v) : |rr k y v - rr k' y v| ≤ 3 * e * (v - y) := by
  unfold rr
  rw [← integral_sub (h.lc.intervalIntegrable _ _) (h'.lc.intervalIntegrable _ _)]
  exact sup_bd hv fun z _ _ => d_exp h h' hk z

theorem d_tt (i : ι) {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) : |tt k (η i) y v - tt k' (η' i) y v| ≤ 24 * e := by
  have r0 := h.r_pos hv
  have r0' := h'.r_pos hv
  have lo := h.r_lo hv.le
  have d : 0 < v - y := by linarith
  have hL := h.Λ_nonneg
  have hs := h.small
  set X := ∫ w in y..v, (η i v - η i w) * Real.exp (-k w) with hX
  set X' := ∫ w in y..v, (η' i v - η' i w) * Real.exp (-k' w) with hX'
  have c : Continuous fun w => (η i v - η i w) * Real.exp (-k w) := (continuous_const.sub (h.ηc i)).mul h.lc
  have c' : Continuous fun w => (η' i v - η' i w) * Real.exp (-k' w) := (continuous_const.sub (h'.ηc i)).mul h'.lc
  have dX : |X - X'| ≤ 7 * e * (v - y) := by
    rw [hX, hX', ← integral_sub (c.intervalIntegrable _ _) (c'.intervalIntegrable _ _)]
    refine sup_bd hv.le fun w hw hwv => ?_
    have s : (η i v - η i w) * Real.exp (-k w) - (η' i v - η' i w) * Real.exp (-k' w)
        = ((η i v - η' i v) - (η i w - η' i w)) * Real.exp (-k w)
          + (η' i v - η' i w) * (Real.exp (-k w) - Real.exp (-k' w)) := by ring
    rw [s]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_pos (Real.exp_pos _)]
    have a1 : |(η i v - η' i v) - (η i w - η' i w)| ≤ 2 * e :=
      (abs_sub _ _).trans (by linarith [hη i v, hη i w])
    have a2 := (exp_bds (h.k1 w)).2
    have a3 : |η' i v - η' i w| ≤ Λ := (h'.lip i v w).trans (mul_le_of_le_one_right hL (by
      rw [abs_of_nonneg (by linarith)]; linarith))
    have a4 := d_exp h h' hk w
    calc _ ≤ 2 * e * 3 + Λ * (3 * e) := by gcongr
      _ ≤ 2 * e * 3 + 1 / 3 * (3 * e) := by gcongr
      _ = _ := by ring
  have t' := h'.t_le i hv
  rw [h.t_form i hv]
  have e1 : tt k' (η' i) y v = X' / rr k' y v := h'.t_form i hv
  have s : X / rr k y v - tt k' (η' i) y v = (X - X') / rr k y v
      + tt k' (η' i) y v * (rr k' y v - rr k y v) / rr k y v := by
    rw [e1]; field_simp; ring
  rw [s]
  refine (abs_add_le _ _).trans ?_
  have dr := d_rr (y := y) h h' hk hv.le
  rw [abs_sub_comm] at dr
  rw [abs_div, abs_div, abs_mul, abs_of_pos r0]
  calc _ ≤ 7 * e * (v - y) / ((v - y) / 3) + Λ * (v - y) * (3 * e * (v - y)) / ((v - y) / 3) := by gcongr
    _ = 21 * e + 9 * (Λ * (v - y)) * e := by field_simp; ring
    _ ≤ 21 * e + 9 * (1 / 3 * 1) * e := by gcongr; linarith
    _ = _ := by ring

theorem d_T2 {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    |T2 k η y v - T2 k' η' y v| ≤ 48 * (Fintype.card ι * Λ) * (v - y) * e := by
  have hL := h.Λ_nonneg
  have d : 0 < v - y := by linarith
  unfold T2
  rw [← Finset.sum_sub_distrib]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ((Finset.sum_le_card_nsmul _ _ (24 * e * (2 * (Λ * (v - y))))
    fun i _ => ?_).trans_eq (by simp; ring))
  have s : tt k (η i) y v ^ 2 - tt k' (η' i) y v ^ 2
      = (tt k (η i) y v - tt k' (η' i) y v) * (tt k (η i) y v + tt k' (η' i) y v) := by ring
  rw [s, abs_mul]
  have a := d_tt h h' e0 hk hη i hv h1
  have b : |tt k (η i) y v + tt k' (η' i) y v| ≤ 2 * (Λ * (v - y)) :=
    (abs_add_le _ _).trans (by linarith [h.t_le i hv, h'.t_le i hv])
  gcongr

theorem d_LL {v : ℝ} (hv : y ≤ v) (h1 : v ≤ y + 1) :
    |LL k η y v - LL k' η' y v| ≤ 462 * (Fintype.card ι * Λ) * e * (v - y) := by
  have hL := h.Λ_nonneg
  have hs := h.small
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have ib : ∀ {k : ℝ → ℝ} {η : ι → ℝ → ℝ}, ConeData k η Λ →
      IntervalIntegrable (fun z => T2 k η y z * Real.exp (-k z) / rr k y z) volume y v := fun h =>
    ii_of (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y)) hv h.l_cont fun z hz hzv =>
      (h.l_bd hz).trans (by gcongr)
  unfold LL
  rw [← integral_sub (ib h) (ib h')]
  refine sup_bd hv fun z hz hzv => ?_
  have r0 := h.r_pos hz
  have r0' := h'.r_pos hz
  have lo := h.r_lo hz.le
  have d : 0 < z - y := by linarith
  have d1 : z - y ≤ 1 := by linarith
  have s : T2 k η y z * Real.exp (-k z) / rr k y z - T2 k' η' y z * Real.exp (-k' z) / rr k' y z
      = (T2 k η y z - T2 k' η' y z) * Real.exp (-k z) / rr k y z
        + T2 k' η' y z * (Real.exp (-k z) - Real.exp (-k' z)) / rr k y z
        + T2 k' η' y z * Real.exp (-k' z) / rr k' y z * (rr k' y z - rr k y z) / rr k y z := by
    field_simp; ring
  rw [s]
  have a1 := d_T2 h h' e0 hk hη hz (by linarith)
  have a2 := (exp_bds (h.k1 z)).2
  have a3 := h'.T2_le hz
  have a4 := d_exp h h' hk z
  have a5 := h'.l_bd hz
  have a6 := d_rr (y := y) h h' hk hz.le
  rw [abs_sub_comm] at a6
  have b1 : |(T2 k η y z - T2 k' η' y z) * Real.exp (-k z) / rr k y z| ≤ 432 * (Fintype.card ι * Λ) * e := by
    rw [abs_div, abs_mul, abs_of_pos r0, abs_of_pos (Real.exp_pos _)]
    calc _ ≤ 48 * (Fintype.card ι * Λ) * (z - y) * e * 3 / ((z - y) / 3) := by gcongr
      _ = _ := by field_simp; ring
  have b2 : |T2 k' η' y z * (Real.exp (-k z) - Real.exp (-k' z)) / rr k y z|
      ≤ 9 * (Fintype.card ι * Λ ^ 2) * e := by
    rw [abs_div, abs_mul, abs_of_pos r0]
    calc _ ≤ Fintype.card ι * Λ ^ 2 * (z - y) ^ 2 * (3 * e) / ((z - y) / 3) := by gcongr
      _ = 9 * (Fintype.card ι * Λ ^ 2) * e * (z - y) := by field_simp; ring
      _ ≤ _ := mul_le_of_le_one_right (by positivity) d1
  have b3 : |T2 k' η' y z * Real.exp (-k' z) / rr k' y z * (rr k' y z - rr k y z) / rr k y z|
      ≤ 81 * (Fintype.card ι * Λ ^ 2) * e := by
    rw [abs_div, abs_mul, abs_of_pos r0]
    calc _ ≤ 9 * (Fintype.card ι * Λ ^ 2) * (z - y) * (3 * e * (z - y)) / ((z - y) / 3) := by gcongr
      _ = 81 * (Fintype.card ι * Λ ^ 2) * e * (z - y) := by field_simp; ring
      _ ≤ _ := mul_le_of_le_one_right (by positivity) d1
  have sm : Fintype.card ι * Λ ^ 2 * e ≤ 1 / 3 * (Fintype.card ι * Λ * e) := by
    have : 0 ≤ Fintype.card ι * Λ * e := by positivity
    calc _ = Λ * (Fintype.card ι * Λ * e) := by ring
      _ ≤ _ := by gcongr
  refine (abs_add_le _ _).trans ((add_le_add ((abs_add_le _ _).trans (add_le_add b1 b2)) b3).trans ?_)
  linarith

theorem d_II {v : ℝ} (hv : y ≤ v) (h1 : v ≤ y + 1) :
    |II k η y v - II k' η' y v| ≤ 897 * (Fintype.card ι * Λ) * (v - y) * e * (v - y) := by
  have hL := h.Λ_nonneg
  have hs := h.small
  have hN := h.smallN
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have ib : ∀ {k : ℝ → ℝ} {η : ι → ℝ → ℝ}, ConeData k η Λ →
      IntervalIntegrable (fun w => T2 k η y w * Real.exp (LL k η y w) * Real.exp (-k w)) volume y v := fun h =>
    ii_of (k := 9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 2) hv h.i_cont fun z hz hzv =>
      (h.i_bd hz (hzv.trans h1)).trans (by have : 0 ≤ z - y := by linarith
                                           gcongr)
  unfold II
  rw [← integral_sub (ib h) (ib h')]
  refine sup_bd hv fun z hz hzv => ?_
  have d : 0 < z - y := by linarith
  have d1 : z - y ≤ 1 := by linarith
  have z1 : z ≤ y + 1 := by linarith
  have s : T2 k η y z * Real.exp (LL k η y z) * Real.exp (-k z) - T2 k' η' y z * Real.exp (LL k' η' y z) * Real.exp (-k' z)
      = (T2 k η y z - T2 k' η' y z) * Real.exp (LL k η y z) * Real.exp (-k z)
        + T2 k' η' y z * (Real.exp (LL k η y z) - Real.exp (LL k' η' y z)) * Real.exp (-k z)
        + T2 k' η' y z * Real.exp (LL k' η' y z) * (Real.exp (-k z) - Real.exp (-k' z)) := by ring
  rw [s]
  have a1 := d_T2 h h' e0 hk hη hz z1
  have a2 := (exp_bds (h.k1 z)).2
  have a3 := h'.T2_le hz
  have a4 := d_exp h h' hk z
  have a5 := h.g_le hz.le z1
  have a6 := h'.g_le hz.le z1
  have a7 : |Real.exp (LL k η y z) - Real.exp (LL k' η' y z)| ≤ 3 * (462 * (Fintype.card ι * Λ) * e * (z - y)) := by
    have := exp_sub_le (abs_le.1 (h.L_one hz.le z1)).2 (abs_le.1 (h'.L_one hz.le z1)).2
    have e1 := Real.exp_one_lt_d9
    refine this.trans ?_
    have := d_LL h h' e0 hk hη hz.le z1
    gcongr; linarith
  have b1 : |(T2 k η y z - T2 k' η' y z) * Real.exp (LL k η y z) * Real.exp (-k z)|
      ≤ 432 * (Fintype.card ι * Λ * (z - y) * e) := by
    rw [abs_mul, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_pos (Real.exp_pos _)]
    calc _ ≤ 48 * (Fintype.card ι * Λ) * (z - y) * e * 3 * 3 := by gcongr
      _ = _ := by ring
  have b2 : |T2 k' η' y z * (Real.exp (LL k η y z) - Real.exp (LL k' η' y z)) * Real.exp (-k z)|
      ≤ 462 * (Fintype.card ι * Λ * (z - y) * e) := by
    rw [abs_mul, abs_mul, abs_of_pos (Real.exp_pos _)]
    calc _ ≤ Fintype.card ι * Λ ^ 2 * (z - y) ^ 2 * (3 * (462 * (Fintype.card ι * Λ) * e * (z - y))) * 3 := by gcongr
      _ = 4158 * (Fintype.card ι * Λ * (z - y) * e) * (Fintype.card ι * Λ ^ 2) * (z - y) ^ 2 := by ring
      _ ≤ 4158 * (Fintype.card ι * Λ * (z - y) * e) * (1 / 9) * 1 := by gcongr; exact pow_le_one₀ d.le d1
      _ = _ := by ring
  have b3 : |T2 k' η' y z * Real.exp (LL k' η' y z) * (Real.exp (-k z) - Real.exp (-k' z))|
      ≤ 3 * (Fintype.card ι * Λ * (z - y) * e) := by
    rw [abs_mul, abs_mul, abs_of_pos (Real.exp_pos _)]
    calc _ ≤ Fintype.card ι * Λ ^ 2 * (z - y) ^ 2 * 3 * (3 * e) := by gcongr
      _ = 9 * (Fintype.card ι * Λ * (z - y) * e) * Λ * (z - y) := by ring
      _ ≤ 9 * (Fintype.card ι * Λ * (z - y) * e) * (1 / 3) * 1 := by gcongr
      _ = _ := by ring
  refine (abs_add_le _ _).trans ((add_le_add ((abs_add_le _ _).trans (add_le_add b1 b2)) b3).trans ?_)
  have : (Fintype.card ι * Λ * (z - y) * e) ≤ Fintype.card ι * Λ * (v - y) * e := by gcongr
  calc _ = 897 * (Fintype.card ι * Λ * (z - y) * e) := by ring
    _ ≤ 897 * (Fintype.card ι * Λ * (v - y) * e) := by gcongr
    _ = _ := by ring

/-- **Lipschitz bound of the rate of `K`.** -/
theorem d_AA {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    |AA k η y v - AA k' η' y v| ≤ 37500 * (Fintype.card ι * Λ) * e := by
  have hL := h.Λ_nonneg
  have hs := h.small
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have r0 := h.r_pos hv
  have r0' := h'.r_pos hv
  have lo := h.r_lo hv.le
  have lo' := h'.r_lo hv.le
  have d : 0 < v - y := by linarith
  have d1 : v - y ≤ 1 := by linarith
  have hi : ∀ {k : ℝ → ℝ} {η : ι → ℝ → ℝ}, ConeData k η Λ → |rr k y v| ≤ 3 * (v - y) := fun h =>
    sup_bd hv.le fun z _ _ => by rw [abs_of_pos (Real.exp_pos _)]; exact (exp_bds (h.k1 z)).2
  have s : AA k η y v - AA k' η' y v = (Real.exp (-k y) - Real.exp (-k' y)) * II k η y v / rr k y v ^ 2
      + Real.exp (-k' y) * (II k η y v - II k' η' y v) / rr k y v ^ 2
      + Real.exp (-k' y) * II k' η' y v * ((rr k' y v - rr k y v) * (rr k' y v + rr k y v))
        / (rr k y v ^ 2 * rr k' y v ^ 2) := by
    unfold AA; field_simp; ring
  rw [s]
  have a1 := d_exp h h' hk y
  have a2 := (exp_bds (h'.k1 y)).2
  have a3 := h.I_le hv.le h1
  have a4 := h'.I_le hv.le h1
  have a5 := d_II h h' e0 hk hη hv.le h1
  have a6 := d_rr (y := y) h h' hk hv.le
  rw [abs_sub_comm] at a6
  have a7 : |rr k' y v + rr k y v| ≤ 6 * (v - y) := (abs_add_le _ _).trans (by linarith [hi h, hi h'])
  have sm : Fintype.card ι * Λ ^ 2 * e * (v - y) ≤ 1 / 3 * (Fintype.card ι * Λ * e) := by
    calc _ = Fintype.card ι * Λ * e * Λ * (v - y) := by ring
      _ ≤ Fintype.card ι * Λ * e * (1 / 3) * 1 := by gcongr
      _ = _ := by ring
  have b1 : |(Real.exp (-k y) - Real.exp (-k' y)) * II k η y v / rr k y v ^ 2|
      ≤ 243 * (Fintype.card ι * Λ ^ 2 * e * (v - y)) := by
    rw [abs_div, abs_mul, abs_of_pos (by positivity : 0 < rr k y v ^ 2)]
    calc _ ≤ 3 * e * (9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 3) / ((v - y) / 3) ^ 2 := by gcongr
      _ = _ := by field_simp; ring
  have b2 : |Real.exp (-k' y) * (II k η y v - II k' η' y v) / rr k y v ^ 2|
      ≤ 24219 * (Fintype.card ι * Λ * e) := by
    rw [abs_div, abs_mul, abs_of_pos (by positivity : 0 < rr k y v ^ 2), abs_of_pos (Real.exp_pos _)]
    calc _ ≤ 3 * (897 * (Fintype.card ι * Λ) * (v - y) * e * (v - y)) / ((v - y) / 3) ^ 2 := by gcongr
      _ = _ := by field_simp; ring
  have b3 : |Real.exp (-k' y) * II k' η' y v * ((rr k' y v - rr k y v) * (rr k' y v + rr k y v))
        / (rr k y v ^ 2 * rr k' y v ^ 2)| ≤ 39366 * (Fintype.card ι * Λ ^ 2 * e * (v - y)) := by
    rw [abs_div, abs_mul, abs_mul, abs_mul, abs_of_pos (by positivity : 0 < rr k y v ^ 2 * rr k' y v ^ 2),
      abs_of_pos (Real.exp_pos _)]
    calc _ ≤ 3 * (9 * (Fintype.card ι * Λ ^ 2) * (v - y) ^ 3) * (3 * e * (v - y) * (6 * (v - y)))
          / (((v - y) / 3) ^ 2 * ((v - y) / 3) ^ 2) := by gcongr
      _ = _ := by field_simp; ring
  have p : 0 ≤ Fintype.card ι * Λ * e := by positivity
  refine (abs_add_le _ _).trans ((add_le_add ((abs_add_le _ _).trans (add_le_add b1 b2)) b3).trans ?_)
  linarith

/-- **Lipschitz bound of the rate of `h_i`.** -/
theorem d_At (i : ι) {v : ℝ} (hv : y < v) (h1 : v ≤ y + 1) :
    |AA k η y v * tt k (η i) y v - AA k' η' y v * tt k' (η' i) y v| ≤ 37500 * (Fintype.card ι * Λ) * e := by
  have hL := h.Λ_nonneg
  have hs := h.small
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have d : 0 < v - y := by linarith
  have d1 : v - y ≤ 1 := by linarith
  have s : AA k η y v * tt k (η i) y v - AA k' η' y v * tt k' (η' i) y v
      = (AA k η y v - AA k' η' y v) * tt k (η i) y v + AA k' η' y v * (tt k (η i) y v - tt k' (η' i) y v) := by ring
  rw [s]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul]
  have a1 := d_AA h h' e0 hk hη hv h1
  have a2 : |tt k (η i) y v| ≤ 1 / 3 := (h.t_le i hv).trans ((mul_le_of_le_one_right hL d1).trans hs)
  have a3 : |AA k' η' y v| ≤ 243 * (Fintype.card ι * Λ ^ 2) := (h'.A_le hv h1).trans
    (mul_le_of_le_one_right (by positivity) d1)
  have a4 := d_tt h h' e0 hk hη i hv h1
  have p : 0 ≤ Fintype.card ι * Λ * e := by positivity
  calc _ ≤ 37500 * (Fintype.card ι * Λ) * e * (1 / 3) + 243 * (Fintype.card ι * Λ ^ 2) * (24 * e) := by gcongr
    _ = 12500 * (Fintype.card ι * Λ * e) + 5832 * Λ * (Fintype.card ι * Λ * e) := by ring
    _ ≤ 12500 * (Fintype.card ι * Λ * e) + 5832 * (1 / 3) * (Fintype.card ι * Λ * e) := by gcongr
    _ ≤ _ := by linarith

end

end Certificates
