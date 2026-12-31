import Certificates.Expansion

/-! # Fourth-order expansion for solutions of the equations, one or several fields -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

variable {ι : Type*} [Fintype ι] {h : ι → ℝ → ℝ} {L : ℝ}

/-- The amplitude up to which the bounds are used: `|s| ≤ 1/(400 (N+1) (L+1))`, `N` = number of fields. -/
noncomputable def sMax (ι : Type*) [Fintype ι] (L : ℝ) : ℝ := 1 / (400 * (Fintype.card ι + 1) * (L + 1))

theorem small_facts (hL : 0 ≤ L) {s : ℝ} (hs : |s| < sMax ι L) :
    |s| * L ≤ 1 / (200 * (Fintype.card ι + 1)) / 2 ∧ 2 * (L + 1) * |s| ≤ 1 / (200 * (Fintype.card ι + 1)) := by
  set N : ℝ := (Fintype.card ι : ℝ) with hN
  have N0 : 0 ≤ N := Nat.cast_nonneg _
  have L1 : 0 < L + 1 := by linarith
  have a : |s| * (L + 1) ≤ 1 / (400 * (N + 1)) := by
    calc _ ≤ 1 / (400 * (N + 1) * (L + 1)) * (L + 1) := by gcongr; exact hs.le
      _ = _ := by field_simp
  have e : 1 / (200 * (N + 1)) = 2 * (1 / (400 * (N + 1))) := by field_simp; norm_num
  rw [e]
  constructor
  · have := abs_nonneg s; nlinarith
  · linarith

theorem card_facts {Λ : ℝ} (h0 : 0 ≤ Λ) (h1 : Λ ≤ 1 / (200 * (Fintype.card ι + 1))) :
    Λ ≤ 1 / 200 ∧ Fintype.card ι * Λ ^ 2 ≤ (1 / 200) ^ 2 := by
  set N : ℝ := (Fintype.card ι : ℝ) with hN
  have N0 : 0 ≤ N := Nat.cast_nonneg _
  have a : Λ ≤ 1 / 200 := h1.trans (by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith)
  refine ⟨a, ?_⟩
  have b : N * Λ ≤ 1 / 200 := by
    calc _ ≤ N * (1 / (200 * (N + 1))) := by gcongr
      _ = N / (N + 1) * (1 / 200) := by field_simp
      _ ≤ 1 * (1 / 200) := by gcongr; exact (div_le_one (by positivity)).2 (by linarith)
      _ = _ := one_mul _
  calc N * Λ ^ 2 = N * Λ * Λ := by ring
    _ ≤ 1 / 200 * (1 / 200) := by gcongr
    _ = _ := by ring

/-- A family of solutions with data `s·h_i` has all the bounds used in `Expansion.lean`. -/
theorem fam_of_solutions (hL : 0 ≤ L) (D : ∀ i, Data (h i) L) {K : ℝ → ℝ → ℝ → ℝ}
    {H hv : ℝ → ι → ℝ → ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSystem (fun i v => s * h i v) (K s) (H s) (hv s)) :
    Fam h (fun s y => ext (K s y) y) (fun s y i => ext (H s i y) y) (2 * (L + 1)) (min ε (sMax ι L)) := by
  have L1 : 0 < L + 1 := by linarith
  have N0 : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have sp : 0 < sMax ι L := by unfold sMax; positivity
  set Λ₀ : ℝ := 1 / (200 * (Fintype.card ι + 1)) with hΛ₀
  have p0 : 0 < Λ₀ := by positivity
  obtain ⟨c1, c2⟩ := card_facts (ι := ι) p0.le le_rfl
  have sm : ∀ s, |s| < min ε (sMax ι L) → |s| < ε ∧ |s| < sMax ι L := fun s hs => lt_min_iff.1 hs
  refine ⟨lt_min hε sp, by positivity, ?_, ?_, ?_⟩
  · intro s hs y h0 h1
    obtain ⟨a, b⟩ := sm s hs
    obtain ⟨b1, b2⟩ := small_facts hL b
    have S := sol s a
    have hΛ : 0 ≤ 2 * (L + 1) * |s| := by positivity
    obtain ⟨d1, d2⟩ := card_facts hΛ b2
    refine S.coneData h0 h1 hΛ (by linarith) (by linarith) ?_
    rcases hΛ.eq_or_lt with e | e
    · -- `s = 0`
      have s0 : |s| = 0 := by nlinarith [abs_nonneg s]
      intro v hv'
      refine ⟨(S.good D (by rw [s0, zero_mul]; positivity) p0 c1 c2 y ⟨h0, h1⟩ v hv').1, fun i => ?_⟩
      rw [← e]
      refine le_of_forall_pos_le_add fun z hz => ?_
      rw [zero_add]
      have q0 : 0 < min z Λ₀ := lt_min hz p0
      obtain ⟨d1, d2⟩ := card_facts (ι := ι) q0.le (min_le_right _ _)
      exact ((S.good D (by rw [s0, zero_mul]; positivity) q0 d1 d2 y ⟨h0, h1⟩ v hv').2 i).trans
        (min_le_left _ _)
    · exact S.good D (by nlinarith [abs_nonneg s]) e d1 d2 y ⟨h0, h1⟩
  · intro s hs y v h0 hv' h1
    obtain ⟨a, b⟩ := sm s hs
    have := ((sol s a).integrated D (small_facts hL b).1 p0 c1 c2 h0 hv' h1).1
    rw [ext_eq _ hv' h1]; exact this
  · intro s hs i y v h0 hv' h1
    obtain ⟨a, b⟩ := sm s hs
    have := ((sol s a).integrated D (small_facts hL b).1 p0 c1 c2 h0 hv' h1).2 i
    rw [ext_eq _ hv' h1]; exact this

/-! ## The fourth-order coefficient as a sum over ordered pairs -/

theorem kT_unit (f : ℝ → ℝ) : kT (fun _ : Unit => f) = k₂ f := by
  ext y w; simp [kT, qT, k₂]

theorem bm_h3P {f g : ℝ → ℝ} (Df : Data f L) (D : Data g L) {y v : ℝ} (h0 : 0 ≤ y) (hv : y < v) (h1 : v ≤ 1) :
    BM y v (fun w => h3P f g y w) := by
  have hL := D.L_nonneg
  have m1 : Measurable fun p : ℝ × ℝ => q f p.2 p.1 :=
    meas_q (a := fun p : ℝ × ℝ => p.2) (b := fun p => p.1) Df.cont measurable_snd measurable_fst
  have m2 : Measurable fun p : ℝ × ℝ => mean g p.2 p.1 :=
    meas_mean (a := fun p : ℝ × ℝ => p.2) (b := fun p => p.1) D.cont measurable_snd measurable_fst
  refine ⟨meas_param (X := ℝ) (φ := fun w u => q f u w * (g w - mean g u w)) (a := fun _ => 0) (b := fun _ => y)
    (m1.mul ((D.cont.measurable.comp measurable_fst).sub m2)) measurable_const measurable_const,
    L ^ 2 * L, by positivity, fun w hw => ?_⟩
  refine (sup_bd (k := L ^ 2 * L) h0 fun u hu huy => ?_).trans
    (mul_le_of_le_one_right (by positivity) (by linarith))
  have hw1 : u < w := huy.trans_lt hw.1
  rw [abs_mul]
  exact mul_le_mul (Df.q_le' hu.le hw1 (hw.2.trans h1))
    ((D.dev hu.le hw1 (hw.2.trans h1) ⟨hw1.le, le_rfl⟩).trans
      (mul_le_of_le_one_right hL (by linarith [hw.2]))) (abs_nonneg _) (sq_nonneg L)

theorem q_int1 {f g : ℝ → ℝ} (Df : Data f L) (D : Data g L) {y v : ℝ} (h0 : 0 ≤ y) (hv : y ≤ v) (h1 : v ≤ 1) :
    IntervalIntegrable (fun u => q f u v) volume 0 y ∧
    IntervalIntegrable (fun u => q f u v * (g v - mean g u v)) volume 0 y := by
  have m1 : Measurable fun u => q f u v :=
    meas_q (a := fun u : ℝ => u) (b := fun _ => v) Df.cont measurable_id measurable_const
  have m2 : Measurable fun u => mean g u v :=
    meas_mean (a := fun u : ℝ => u) (b := fun _ => v) D.cont measurable_id measurable_const
  have b1 : ∀ u ∈ Ioo 0 y, |q f u v| ≤ L ^ 2 := fun u hu => Df.q_le' hu.1.le (hu.2.trans_le hv) h1
  constructor
  · rw [intervalIntegrable_iff_integrableOn_Ioo_of_le h0]; exact bdd_int m1 b1
  · rw [intervalIntegrable_iff_integrableOn_Ioo_of_le h0]
    refine bdd_int (f := fun u => q f u v * (g v - mean g u v)) (k := L ^ 2 * L)
      (m1.mul (measurable_const.sub m2)) fun u hu => ?_
    have huv := hu.2.trans_le hv
    rw [abs_mul]
    exact mul_le_mul (b1 u hu) ((D.dev hu.1.le huv h1 ⟨huv.le, le_rfl⟩).trans
      (mul_le_of_le_one_right D.L_nonneg (by linarith [hu.1]))) (abs_nonneg _) (sq_nonneg L)

theorem kT_sum (D : ∀ i, Data (h i) L) {y w : ℝ} (h0 : 0 ≤ y) (hv : y ≤ w) (h1 : w ≤ 1) :
    kT h y w = ∑ i, k₂ (h i) y w := by
  unfold kT qT k₂
  exact intervalIntegral.integral_finsetSum fun i _ => (q_int1 (D i) (D i) h0 hv h1).1

theorem hT_sum (D : ∀ i, Data (h i) L) (j : ι) {y w : ℝ} (h0 : 0 ≤ y) (hv : y ≤ w) (h1 : w ≤ 1) :
    hT h j y w = ∑ i, h3P (h i) (h j) y w := by
  unfold hT qT h3P
  simp only [Finset.sum_mul]
  exact intervalIntegral.integral_finsetSum fun i _ => (q_int1 (D i) (D j) h0 hv h1).2

theorem G1_sum (D : ∀ i, Data (h i) L) {y w : ℝ} (h0 : 0 ≤ y) (hv : y < w) (h1 : w ≤ 1) :
    G1 h (y, w) = ∑ i, ∫ z in y..w, (h i z - mean (h i) y z) ^ 2 / (z - y) := by
  unfold G1 th2
  simp only [Finset.sum_div]
  refine intervalIntegral.integral_finsetSum fun i _ => ?_
  have := (bm_l0 (h := fun _ : Unit => h i) (fun _ => D i) h0 hv h1).ii hv.le
  simpa [th2, th0] using this

/-- On the last ray, `X4` is the sum of `kP` over ordered pairs (source, response). -/
theorem X4_sum (D : ∀ i, Data (h i) L) {y : ℝ} (h0 : 0 < y) (h1 : y < 1) :
    X4 h (y, 1) = ∑ i, ∑ j, kP (h i) (h j) y := by
  have bh : ∀ j, BM y 1 fun z => h j z - mean (h j) y 1 := fun j =>
    (bm_h (y := y) (v := 1) D j).sub (BM.const _)
  have bk : ∀ i, BM y 1 fun z => k₂ (h i) y z := fun i => by
    have := bm_k₂ (h := fun _ : Unit => h i) (fun _ => D i) h0.le h1 le_rfl
    rwa [kT_unit] at this
  have b3 : ∀ i j, BM y 1 fun z => h3P (h i) (h j) y z := fun i j => bm_h3P (D i) (D j) h0.le h1 le_rfl
  have bG : ∀ i, BM y 1 fun z => ∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y) := fun i => by
    have := bm_G1 (h := fun _ : Unit => h i) (fun _ => D i) h0.le h1 le_rfl
    simpa [G1, th2, th0] using this
  have b0 : ∀ j, BM y 1 fun z => th0 (h j) (y, z) := fun j => bm_th0 D h0.le h1 le_rfl j
  have hle := h1.le
  have cg : ∀ {F G : ℝ → ℝ}, (∀ z ∈ Ioc y 1, F z = G z) → ∫ z in y..1, F z = ∫ z in y..1, G z := fun hFG =>
    integral_congr_ae (Eventually.of_forall fun z hz => by rw [uIoc_of_le hle] at hz; exact hFG z hz)
  have e1 : kT h y y = ∑ i, k₂ (h i) y y := kT_sum D h0.le le_rfl hle
  have e2 : kk h (y, 1) = ∑ i, ∫ z in y..1, k₂ (h i) y z := by
    unfold kk
    rw [← intervalIntegral.integral_finsetSum fun i _ => (bk i).ii hle]
    exact cg fun z hz => kT_sum D h0.le hz.1.le hz.2
  have e3 : ∀ j, Y1 h j (y, 1) = ∑ i, ∫ z in y..1, (2 * (h j z - mean (h j) y 1) * h3P (h i) (h j) y z
      - (h j z - mean (h j) y 1) ^ 2 * k₂ (h i) y z) := fun j => by
    unfold Y1
    rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub,
      ← intervalIntegral.integral_finsetSum]
    · refine cg fun z hz => ?_
      dsimp only
      rw [kT_sum D h0.le hz.1.le hz.2, hT_sum D j h0.le hz.1.le hz.2, Finset.sum_sub_distrib,
        Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
      congr 1
      exact Finset.sum_congr rfl fun i _ => by ring
    · intro i _
      exact ((((BM.const 2).mul (bh j)).mul (b3 i j)).sub ((bh j).sq.mul (bk i))).ii hle
    · exact (((bh j).mul (bm_h₃ D h0.le h1 le_rfl j)).ii hle).const_mul 2
    · exact ((bh j).sq.mul (bm_k₂ D h0.le h1 le_rfl)).ii hle
  have e4 : ∫ w in y..1, th2 h (y, w) * G1 h (y, w) = ∑ i, ∑ j, ∫ z in y..1, (h j z - mean (h j) y z) ^ 2
      * ∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y) := by
    have : ∀ i, ∑ j, ∫ z in y..1, (h j z - mean (h j) y z) ^ 2
        * (∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y)) = ∫ z in y..1, ∑ j,
          (h j z - mean (h j) y z) ^ 2 * ∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y) := fun i =>
      (intervalIntegral.integral_finsetSum fun j _ => ((b0 j).sq.mul (bG i)).ii hle).symm
    simp only [this]
    have sw := intervalIntegral.integral_finsetSum (μ := volume) (s := Finset.univ) (a := y) (b := 1)
      (f := fun i z => ∑ j, (h j z - mean (h j) y z) ^ 2
        * ∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y)) fun i _ =>
      (BM.sum Finset.univ fun j => (b0 j).sq.mul (bG i)).ii hle
    rw [← sw]
    refine cg fun z hz => ?_
    rw [G1_sum D h0.le hz.1 hz.2, th2, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Finset.sum_mul]; rfl
  have ev : varT h (y, 1) = ∑ j, P₀ (h j) y := rfl
  have hd : 1 - y ≠ 0 := by linarith
  have ex : ∀ i j, kP (h i) (h j) y = (1 - y)⁻¹ ^ 2 * (-(k₂ (h i) y y * P₀ (h j) y))
      + (1 - y)⁻¹ ^ 2 * (2 / (1 - y)) * ((∫ z in y..1, k₂ (h i) y z) * P₀ (h j) y)
      + (1 - y)⁻¹ ^ 2 * (∫ z in y..1, (2 * (h j z - mean (h j) y 1) * h3P (h i) (h j) y z
        - (h j z - mean (h j) y 1) ^ 2 * k₂ (h i) y z))
      + (1 - y)⁻¹ ^ 2 * ∫ z in y..1, (h j z - mean (h j) y z) ^ 2
        * ∫ z' in y..z, (h i z' - mean (h i) y z') ^ 2 / (z' - y) := fun i j => by unfold kP; ring
  simp only [ex, Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_neg_distrib]
  simp only [← Finset.sum_mul]
  rw [Finset.sum_comm (f := fun i j => ∫ z in y..1, (2 * (h j z - mean (h j) y 1) * h3P (h i) (h j) y z
        - (h j z - mean (h j) y 1) ^ 2 * k₂ (h i) y z))]
  simp only [← e3]
  rw [← e4, ← e1, ← e2, ← ev]
  unfold X4
  dsimp only
  field_simp; ring

/-- **Expansion for several fields**: `K(1,1) = s² Σ K₂(h_i) + s⁴ Σ K₄(h_i,h_j) + O(s⁶)`. -/
theorem expansion_system (hL : 0 ≤ L) (D : ∀ i, Data (h i) L) {K : ℝ → ℝ → ℝ → ℝ}
    {H hv : ℝ → ι → ℝ → ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSystem (fun i v => s * h i v) (K s) (H s) (hv s)) :
    (fun s => K s 1 1 - (s ^ 2 * (∑ i, K2data (h i)) + s ^ 4 * ∑ i, ∑ j, K4P (h i) (h j))) =O[𝓝 0]
      fun s => s ^ 6 := by
  have F := fam_of_solutions hL D hε sol
  obtain ⟨c, δ, c0, d0, b⟩ := o_rate6 D F
  have kI : ∀ i j, Integrable (kP (h i) (h j)) (volume.restrict (Ioo 0 1)) := fun i j => kP_int (D i) (D j)
  have iX0 : IntegrableOn (fun y => ∑ i, ∑ j, kP (h i) (h j) y) (Ioo 0 1) :=
    integrable_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => kI i j
  have iX : IntegrableOn (fun y => X4 h (y, 1)) (Ioo 0 1) :=
    iX0.congr_fun (fun y hy => (X4_sum D hy.1 hy.2).symm) measurableSet_Ioo
  have eX : ∑ i, ∑ j, K4P (h i) (h j) = ∫ y in Ioo (0 : ℝ) 1, X4 h (y, 1) := by
    rw [setIntegral_congr_fun measurableSet_Ioo fun y hy => X4_sum D hy.1 hy.2,
      MeasureTheory.integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => kI i j]
    exact Finset.sum_congr rfl fun i _ =>
      (MeasureTheory.integral_finsetSum _ fun j _ => kI i j).symm
  have iq1 : ∀ i, Integrable (fun u => q (h i) u 1) (volume.restrict (Ioo 0 1)) := fun i =>
    (intervalIntegrable_iff_integrableOn_Ioo_of_le zero_le_one).1 (q_int1 (D i) (D i) zero_le_one le_rfl le_rfl).1
  have iq : IntegrableOn (fun u => qT h u 1) (Ioo 0 1) := integrable_finsetSum _ fun i _ => iq1 i
  have eq2 : ∑ i, K2data (h i) = ∫ u in Ioo (0 : ℝ) 1, qT h u 1 :=
    (MeasureTheory.integral_finsetSum _ fun i _ => iq1 i).symm
  refine Asymptotics.IsBigO.of_bound c ?_
  filter_upwards [Metric.ball_mem_nhds (0 : ℝ) (lt_min d0 F.δ0)] with s hs
  have hs : |s| < min δ (min ε (sMax ι L)) := by simpa [Real.norm_eq_abs] using mem_ball_zero_iff.1 hs
  obtain ⟨i, e⟩ := F.kint s (hs.trans_le (min_le_right _ _)) 1 1 zero_le_one le_rfl le_rfl
  rw [ext_eq _ le_rfl le_rfl, integral_of_le zero_le_one, integral_Ioc_eq_integral_Ioo] at e
  have i' := (intervalIntegrable_iff_integrableOn_Ioo_of_le zero_le_one).1 i
  have j := (iq.const_mul (s ^ 2)).add (iX.const_mul (s ^ 4))
  have x1 := MeasureTheory.integral_sub i' j
  have x2 := MeasureTheory.integral_add (iq.const_mul (s ^ 2)) (iX.const_mul (s ^ 4))
  simp only [Pi.add_apply] at x1
  rw [x2, MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, ← eq2, ← eX, ← e] at x1
  rw [← x1]
  have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Ioo (0 : ℝ) 1) (C := c * ‖s ^ 6‖)
    (f := fun y => AA (ext (K s y) y) (fun i => ext (H s i y) y) y 1 - (s ^ 2 * qT h y 1 + s ^ 4 * X4 h (y, 1)))
    (by simp) fun y hy => by
      have := b s (hs.trans_le (min_le_left _ _)) (y, 1) ⟨hy.1.le, hy.2, le_rfl⟩
      rw [pow_zero, mul_one] at this
      rw [Real.norm_eq_abs, norm_pow, Real.norm_eq_abs]
      refine le_of_eq_of_le ?_ this
      congr 1
      simp only [rateK]; ring
  simpa using this

/-! ## One field -/

/-- From `K` to `1 − e^{−K}`. -/
theorem exp_step {K : ℝ → ℝ} {a b : ℝ} (e : (fun s => K s - (s ^ 2 * a + s ^ 4 * b)) =O[𝓝 0] fun s => s ^ 6) :
    (fun s => 1 - Real.exp (-K s) - (s ^ 2 * a + s ^ 4 * (b - a ^ 2 / 2))) =O[𝓝 0] fun s => s ^ 6 := by
  -- `K = p + O(s⁶)` with `p = a s² + b s⁴`, and `1 − exp(−K) = K − K²/2 + O(K³)`
  have pw : ∀ {m n : ℕ}, n ≤ m → (fun s : ℝ => s ^ m) =O[𝓝 0] fun s : ℝ => s ^ n := fun hmn =>
    Asymptotics.IsBigO.of_bound 1 (by
      filter_upwards [Metric.ball_mem_nhds (0 : ℝ) one_pos] with s hs
      have hs : |s| ≤ 1 := by have := mem_ball_zero_iff.1 hs; rw [Real.norm_eq_abs] at this; exact this.le
      rw [one_mul, norm_pow, norm_pow]
      exact pow_le_pow_of_le_one (abs_nonneg _) hs hmn)
  have hp : (fun s : ℝ => s ^ 2 * a + s ^ 4 * b) =O[𝓝 0] fun s : ℝ => s ^ 2 := by
    refine Asymptotics.IsBigO.add ?_ ?_
    · simpa [mul_comm] using (Asymptotics.isBigO_refl (fun s : ℝ => s ^ 2) (𝓝 0)).const_mul_left a
    · simpa [mul_comm] using (pw (show 2 ≤ 4 by norm_num)).const_mul_left b
  have hK : (fun s => K s) =O[𝓝 0] fun s : ℝ => s ^ 2 := by
    have := (e.trans (pw (show 2 ≤ 6 by norm_num))).add hp
    simpa using this
  have hK0 : Tendsto (fun s => K s) (𝓝 0) (𝓝 0) := by
    refine hK.trans_tendsto ?_
    simpa using (continuous_pow 2 (M := ℝ)).tendsto 0
  have h3 : (fun s => 1 - Real.exp (-K s) - (K s - K s ^ 2 / 2)) =O[𝓝 0]
      fun s : ℝ => s ^ 6 := by
    have c : (fun x : ℝ => 1 - Real.exp (-x) - (x - x ^ 2 / 2)) =O[𝓝 0] fun x : ℝ => x ^ 3 := by
      have := (Real.exp_sub_sum_range_isBigO_pow 3).comp_tendsto
        (show Tendsto (fun x : ℝ => -x) (𝓝 0) (𝓝 0) by simpa using (continuous_neg (G := ℝ)).tendsto 0)
      refine (this.neg_left.congr_left fun x => ?_).trans (Asymptotics.IsBigO.of_bound 1 ?_)
      · simp [Finset.sum_range_succ, Nat.factorial]; ring
      · exact Eventually.of_forall fun x => by simp
    have := (c.comp_tendsto hK0).trans ((hK.pow 3))
    refine this.congr_right fun s => by ring
  have h2 : (fun s => K s ^ 2 / 2 - s ^ 4 * (a ^ 2 / 2)) =O[𝓝 0] fun s : ℝ => s ^ 6 := by
    have t1 : (fun s => (K s - (s ^ 2 * a + s ^ 4 * b)) * (K s + (s ^ 2 * a + s ^ 4 * b)))
        =O[𝓝 0] fun s : ℝ => s ^ 6 :=
      (e.mul ((hK.add hp).trans (pw (show 0 ≤ 2 by norm_num)))).congr_right fun s => by ring
    have t2 : (fun s : ℝ => s ^ 6 * (a * b) + s ^ 8 * (b ^ 2 / 2)) =O[𝓝 0] fun s : ℝ => s ^ 6 := by
      refine Asymptotics.IsBigO.add ?_ ?_
      · simpa [mul_comm] using (Asymptotics.isBigO_refl (fun s : ℝ => s ^ 6) (𝓝 0)).const_mul_left (a * b)
      · simpa [mul_comm] using (pw (show 6 ≤ 8 by norm_num)).const_mul_left (b ^ 2 / 2)
    refine ((t1.const_mul_left (1 / 2)).add t2).congr_left fun s => by ring
  refine ((h3.add e).sub h2).congr_left fun s => by ring

/-- **Expansion**: `K(1,1) = s² K₂ + s⁴ K₄ + O(s⁶)` for the solutions with data `s·h`. -/
theorem expansion {h : ℝ → ℝ} (hh : ContDiff ℝ 1 h) {K H hv r th : ℝ → ℝ → ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s)) :
    (fun s => K s 1 1 - (s ^ 2 * K2data h + s ^ 4 * K₄ h)) =O[𝓝 0] fun s => s ^ 6 := by
  obtain ⟨L, D⟩ := Data.of_contDiff hh
  have := expansion_system (h := fun _ : Unit => h) D.L_nonneg (fun _ => D) hε fun s hs => (sol s hs).system
  simpa [K4P_self] using this

/-- **Conditional form**: fourth-order positivity for every given family of solutions.
The form without this hypothesis is `positivity` in `Main.lean`. -/
theorem fourth_order_positivity {h : ℝ → ℝ} (hh : ContDiff ℝ 1 h) {K H hv r th : ℝ → ℝ → ℝ → ℝ} {ε : ℝ}
    (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s)) :
    ∃ W, 3 / 20 * K2data h ^ 2 ≤ W ∧
      (fun s => 1 - Real.exp (-K s 1 1) - (s ^ 2 * K2data h + s ^ 4 * W)) =O[𝓝 0] fun s => s ^ 6 := by
  obtain ⟨L, D⟩ := Data.of_contDiff hh
  refine ⟨W₄ (toG h), theorem_B_data D, ?_⟩
  rw [← reduction D]
  exact exp_step (expansion hh hε sol)

#print axioms fourth_order_positivity

end Certificates
