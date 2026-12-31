import Certificates.Order

/-! # Expansion of the solution in the amplitude

`k s y` and `η s y i` are `K(y,·)` and `h_i(y,·)` for the data `s·h_i`, extended by constants to the line.
`ι` numbers the independent fields.
All statements `O n m` are uniform in the labels `(y,v)`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

variable {ι : Type*} [Fintype ι]

/-- What is used of the family of solutions. It is proved from the equations in `fam_of_solutions`. -/
structure Fam (h : ι → ℝ → ℝ) (k : ℝ → ℝ → ℝ → ℝ) (η : ℝ → ℝ → ι → ℝ → ℝ) (M δ : ℝ) : Prop where
  δ0 : 0 < δ
  M0 : 0 ≤ M
  cone : ∀ s, |s| < δ → ∀ y, 0 ≤ y → y ≤ 1 → ConeData (k s y) (η s y) (M * |s|)
  kint : ∀ s, |s| < δ → ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 →
    IntervalIntegrable (fun x => AA (k s x) (η s x) x v) volume 0 y ∧
    k s y v = ∫ x in (0 : ℝ)..y, AA (k s x) (η s x) x v
  hint : ∀ s, |s| < δ → ∀ i y v, 0 ≤ y → y ≤ v → v ≤ 1 →
    IntervalIntegrable (fun x => AA (k s x) (η s x) x v * tt (k s x) (η s x i) x v) volume 0 y ∧
    η s y i v = s * h i v + ∫ x in (0 : ℝ)..y, AA (k s x) (η s x) x v * tt (k s x) (η s x i) x v

/-! ## The variance identity with weight -/

/-- `∫ θ² λ = ∫ (η−c)² λ − (∫ (η−c) λ)²/r` for every constant `c`. -/
theorem weighted_var {k : ℝ → ℝ} {η : ι → ℝ → ℝ} {Λ y v : ℝ} (H : ConeData k η Λ) (i : ι) (hv : y < v)
    (hi : IntervalIntegrable (fun w => tt k (η i) y w ^ 2 * Real.exp (-k w)) volume y v) (c : ℝ) :
    ∫ w in y..v, tt k (η i) y w ^ 2 * Real.exp (-k w)
      = (∫ w in y..v, (η i w - c) ^ 2 * Real.exp (-k w))
        - (∫ w in y..v, (η i w - c) * Real.exp (-k w)) ^ 2 / rr k y v := by
  have l := H.lc
  have e := H.ηc i
  have c1 : Continuous fun w => η i w * Real.exp (-k w) := e.mul l
  have c2 : Continuous fun w => η i w ^ 2 * Real.exp (-k w) := (e.pow 2).mul l
  set X := fun v => ∫ w in y..v, η i w * Real.exp (-k w) with hX
  set Y := fun v => ∫ w in y..v, η i w ^ 2 * Real.exp (-k w) with hY
  have dX : ∀ v, HasDerivAt X (η i v * Real.exp (-k v)) v := fun v =>
    (c1.integral_hasStrictDerivAt y v).hasDerivAt
  have dY : ∀ v, HasDerivAt Y (η i v ^ 2 * Real.exp (-k v)) v := fun v =>
    (c2.integral_hasStrictDerivAt y v).hasDerivAt
  have dQ : ∀ z, y < z → HasDerivAt (fun z => Y z - X z ^ 2 / rr k y z) (tt k (η i) y z ^ 2 * Real.exp (-k z)) z :=
    fun z hz => by
      have hr := (H.r_pos hz).ne'
      refine ((dY z).fun_sub (((dX z).fun_pow 2).fun_div (H.r_deriv z) hr)).congr_deriv ?_
      have : tt k (η i) y z = η i z - X z / rr k y z := rfl
      rw [this]; push_cast; field_simp; ring
  obtain ⟨b, hb⟩ := (isCompact_Icc (a := y) (b := v)).exists_bound_of_continuousOn e.continuousOn
  have hb0 : 0 ≤ b := (norm_nonneg _).trans (hb y ⟨le_rfl, hv.le⟩)
  have lim : Tendsto (fun z => Y z - X z ^ 2 / rr k y z) (𝓝[>] y) (𝓝 0) := by
    have t1 : Tendsto Y (𝓝[>] y) (𝓝 0) := by
      have := (dY y).continuousAt.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi y))
      simpa [hY] using this
    have t2 : Tendsto (rr k y) (𝓝[>] y) (𝓝 0) := by
      have := (H.r_deriv (y := y) y).continuousAt.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi y))
      simpa [rr] using this
    have t3 : Tendsto (fun z => X z ^ 2 / rr k y z) (𝓝[>] y) (𝓝 0) := by
      refine squeeze_zero_norm' (a := fun z => b ^ 2 * rr k y z) ?_ (by simpa using t2.const_mul (b ^ 2))
      filter_upwards [Ioc_mem_nhdsGT hv] with z hz
      have hr := H.r_pos hz.1
      have x : |X z| ≤ b * rr k y z := by
        have := norm_integral_le_of_norm_le (μ := volume) (f := fun w => η i w * Real.exp (-k w))
          (g := fun w => b * Real.exp (-k w)) hz.1.le
          (Eventually.of_forall fun w hw => by
            rw [norm_mul, Real.norm_eq_abs (Real.exp _), abs_of_pos (Real.exp_pos _)]
            have := hb w ⟨hw.1.le, hw.2.trans hz.2⟩; gcongr)
          ((l.const_mul b).intervalIntegrable _ _)
        rwa [intervalIntegral.integral_const_mul] at this
      rw [Real.norm_eq_abs, abs_div, abs_pow, abs_of_pos hr, div_le_iff₀ hr]
      calc _ ≤ (b * rr k y z) ^ 2 := by gcongr
        _ = _ := by ring
    simpa using t1.sub t3
  have main := integral_eq_sub_of_hasDerivAt_of_tendsto hv (fun z hz => dQ z hz.1) hi lim
    ((dQ v hv).continuousAt.tendsto.mono_left nhdsWithin_le_nhds)
  rw [main, sub_zero]
  have i0 := l.intervalIntegrable (μ := volume) y v
  have i1 := c1.intervalIntegrable (μ := volume) y v
  have i2 := c2.intervalIntegrable (μ := volume) y v
  have e1 : ∫ w in y..v, (η i w - c) ^ 2 * Real.exp (-k w) = Y v - 2 * c * X v + c ^ 2 * rr k y v := by
    have : ∀ w, (η i w - c) ^ 2 * Real.exp (-k w) = η i w ^ 2 * Real.exp (-k w)
        - 2 * c * (η i w * Real.exp (-k w)) + c ^ 2 * Real.exp (-k w) := fun w => by ring
    simp only [this]
    rw [integral_add (i2.sub (i1.const_mul _)) (i0.const_mul _), integral_sub i2 (i1.const_mul _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
    rfl
  have e2 : ∫ w in y..v, (η i w - c) * Real.exp (-k w) = X v - c * rr k y v := by
    have : ∀ w, (η i w - c) * Real.exp (-k w) = η i w * Real.exp (-k w) - c * Real.exp (-k w) := fun w => by ring
    simp only [this]
    rw [integral_sub i1 (i0.const_mul _), intervalIntegral.integral_const_mul]
    rfl
  rw [e1, e2]
  have hr := (H.r_pos hv).ne'
  field_simp; ring

/-- The same without weight: `∫_y^v (h − mean on [y,w])² dw = ∫_y^v (h − mean on [y,v])²`. -/
theorem flat_var {h : ℝ → ℝ} (hc : Continuous h) {y v : ℝ} (hv : y < v)
    (hi : IntervalIntegrable (fun w => (h w - mean h y w) ^ 2) volume y v) :
    ∫ w in y..v, (h w - mean h y w) ^ 2 = ∫ w in y..v, (h w - mean h y v) ^ 2 := by
  set X := fun v => ∫ w in y..v, h w with hX
  set Y := fun v => ∫ w in y..v, h w ^ 2 with hY
  have dX : ∀ v, HasDerivAt X (h v) v := fun v => (hc.integral_hasStrictDerivAt y v).hasDerivAt
  have dY : ∀ v, HasDerivAt Y (h v ^ 2) v := fun v => ((hc.pow 2).integral_hasStrictDerivAt y v).hasDerivAt
  have dQ : ∀ z, y < z → HasDerivAt (fun z => Y z - X z ^ 2 / (z - y)) ((h z - mean h y z) ^ 2) z :=
    fun z hz => by
      have hr : z - y ≠ 0 := by linarith
      refine ((dY z).fun_sub (((dX z).fun_pow 2).fun_div ((hasDerivAt_id' z).sub_const y) hr)).congr_deriv ?_
      have : mean h y z = X z / (z - y) := rfl
      rw [this]; push_cast; field_simp; ring
  obtain ⟨b, hb⟩ := (isCompact_Icc (a := y) (b := v)).exists_bound_of_continuousOn hc.continuousOn
  have lim : Tendsto (fun z => Y z - X z ^ 2 / (z - y)) (𝓝[>] y) (𝓝 0) := by
    have t1 : Tendsto Y (𝓝[>] y) (𝓝 0) := by
      have := (dY y).continuousAt.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi y))
      simpa [hY] using this
    have t2 : Tendsto (fun z => b ^ 2 * (z - y)) (𝓝[>] y) (𝓝 0) := by
      have : Continuous fun z => b ^ 2 * (z - y) := by fun_prop
      have := (this.tendsto y).mono_left (nhdsWithin_le_nhds (s := Ioi y))
      simpa using this
    have t3 : Tendsto (fun z => X z ^ 2 / (z - y)) (𝓝[>] y) (𝓝 0) := by
      refine squeeze_zero_norm' ?_ t2
      filter_upwards [Ioc_mem_nhdsGT hv] with z hz
      have hr : 0 < z - y := by linarith [hz.1]
      have x : |X z| ≤ b * (z - y) := sup_bd hz.1.le fun w h1 h2 => hb w ⟨h1.le, h2.trans hz.2⟩
      rw [Real.norm_eq_abs, abs_div, abs_pow, abs_of_pos hr, div_le_iff₀ hr]
      calc _ ≤ (b * (z - y)) ^ 2 := by gcongr
        _ = _ := by ring
    simpa using t1.sub t3
  have main := integral_eq_sub_of_hasDerivAt_of_tendsto hv (fun z hz => dQ z hz.1) hi lim
    ((dQ v hv).continuousAt.tendsto.mono_left nhdsWithin_le_nhds)
  rw [main, sub_zero, var_eq hc]
  have hr : v - y ≠ 0 := by linarith
  simp only [mean, hX, hY]
  field_simp; ring

/-! ## Notation of the expansion -/

section
variable (h : ι → ℝ → ℝ) (k : ℝ → ℝ → ℝ → ℝ) (η : ℝ → ℝ → ι → ℝ → ℝ)

/-- `e^{−K}`, `r`, `θ_i`, `Σθ_i²`, `log g`, `∫θ²gλ`, rate, and `h_i(y,v) − s h_i(v)` as functions of
`(s,(y,v))`. -/
noncomputable def lam (s : ℝ) (p : ℝ × ℝ) : ℝ := Real.exp (-k s p.1 p.2)
noncomputable def rad (s : ℝ) (p : ℝ × ℝ) : ℝ := rr (k s p.1) p.1 p.2
noncomputable def the (i : ι) (s : ℝ) (p : ℝ × ℝ) : ℝ := tt (k s p.1) (η s p.1 i) p.1 p.2
noncomputable def the2 (s : ℝ) (p : ℝ × ℝ) : ℝ := ∑ i, the k η i s p ^ 2
noncomputable def lng (s : ℝ) (p : ℝ × ℝ) : ℝ := LL (k s p.1) (η s p.1) p.1 p.2
noncomputable def int (s : ℝ) (p : ℝ × ℝ) : ℝ := II (k s p.1) (η s p.1) p.1 p.2
noncomputable def rateK (s : ℝ) (p : ℝ × ℝ) : ℝ := AA (k s p.1) (η s p.1) p.1 p.2
noncomputable def dev (i : ι) (s : ℝ) (p : ℝ × ℝ) : ℝ := η s p.1 i p.2 - s * h i p.2
end

/-- Zeroth-order quantities of one field: `h(v) − mean`, and the variance. -/
noncomputable def th0 (h : ℝ → ℝ) (p : ℝ × ℝ) : ℝ := h p.2 - mean h p.1 p.2
noncomputable def var (h : ℝ → ℝ) (p : ℝ × ℝ) : ℝ := ∫ t in p.1..p.2, (h t - mean h p.1 p.2) ^ 2

section
variable (h : ι → ℝ → ℝ)
/-- Sums over the fields: `Σ q_i`, `k₂`, the third-order part of `h_j`, `Σ θ₀²`, the variance, `log g`. -/
noncomputable def qT (u w : ℝ) : ℝ := ∑ i, q (h i) u w
noncomputable def kT (y w : ℝ) : ℝ := ∫ u in (0 : ℝ)..y, qT h u w
noncomputable def hT (j : ι) (y w : ℝ) : ℝ := ∫ u in (0 : ℝ)..y, qT h u w * (h j w - mean (h j) u w)
noncomputable def th2 (p : ℝ × ℝ) : ℝ := ∑ i, th0 (h i) p ^ 2
noncomputable def varT (p : ℝ × ℝ) : ℝ := ∑ i, var (h i) p
noncomputable def G1 (p : ℝ × ℝ) : ℝ := ∫ z in p.1..p.2, th2 h (p.1, z) / (z - p.1)
end

variable {h : ι → ℝ → ℝ} {L : ℝ} {k : ℝ → ℝ → ℝ → ℝ} {η : ℝ → ℝ → ι → ℝ → ℝ} {M δ : ℝ}

/-! ## Orders of the zeroth-order quantities -/

theorem o_th0 {h : ℝ → ℝ} (D : Data h L) : O 0 1 fun _ p => th0 h p :=
  Ord.flat D.L_nonneg fun p hp => by
    simpa [dΔ, th0] using D.dev hp.1 hp.2.1 hp.2.2 ⟨hp.2.1.le, le_rfl⟩

theorem o_e {h : ℝ → ℝ} (D : Data h L) : O3 0 1 fun _ q => h q.2.2 - mean h q.1 q.2.1 :=
  Ord.flat D.L_nonneg fun q hq => by
    simpa [d₃] using D.dev hq.1 (hq.2.1.trans_le hq.2.2.1) hq.2.2.2 ⟨hq.2.1.le, hq.2.2.1⟩

theorem o_th2 (D : ∀ i, Data (h i) L) : O 0 2 fun _ p => th2 h p :=
  Ord.sum _ (fun i => ((o_th0 (D i)).mul (o_th0 (D i))).congr' one_pos (g := fun _ p => th0 (h i) p ^ 2)
    fun s _ p _ => by ring) hΔ

theorem o_var (D : ∀ i, Data (h i) L) : O 0 3 fun _ p => varT h p :=
  Ord.sum _ (fun i => Ord.flat (f := fun p => var (h i) p) (sq_nonneg L)
    fun _ hp => (D i).var_le hp.1 hp.2.1 hp.2.2) hΔ

theorem o_q1 {h : ℝ → ℝ} (D : Data h L) : O 0 1 fun _ p => q h p.1 p.2 :=
  Ord.flat (sq_nonneg L) fun p hp => by simpa [dΔ] using D.q_le hp.1 hp.2.1 hp.2.2

theorem o_q (D : ∀ i, Data (h i) L) : O 0 1 fun _ p => qT h p.1 p.2 := by
  have a : ∀ i, O 0 1 fun _ p => q (h i) p.1 p.2 := fun i => o_q1 (h := h i) (D i)
  have b := Ord.sum Finset.univ a hΔ
  have e : (fun (_ : ℝ) (p : ℝ × ℝ) => qT h p.1 p.2) = fun _ p => ∑ i, q (h i) p.1 p.2 := rfl
  rw [e]; exact b

theorem o_k₂ (D : ∀ i, Data (h i) L) : O 0 0 (fun _ p => kT h p.1 p.2) ∧ O 0 0 (fun _ p => kT h p.1 p.1) :=
  Ord.inty (f := fun _ p => qT h p.1 p.2) ((o_q D).weaken hΔ le_rfl (Nat.zero_le _))

theorem o_h₃ (D : ∀ i, Data (h i) L) (j : ι) : O 0 0 (fun _ p => hT h j p.1 p.2) :=
  (Ord.inty (f := fun _ p => qT h p.1 p.2 * th0 (h j) p)
    (((o_q D).mul (o_th0 (D j))).weaken hΔ (Nat.zero_le _) (Nat.zero_le _))).1

theorem o_G1 (D : ∀ i, Data (h i) L) : O 0 2 (fun _ p => G1 h p) := by
  have a : O 0 1 fun _ p => th2 h p / (p.2 - p.1) :=
    (o_th2 D).div_of (r := fun _ p => p.2 - p.1) (a := 1) hΔ one_pos one_pos fun s _ p _ => by simp [dΔ]
  exact a.inner.intw

/-! ## First orders -/

theorem o_the (F : Fam h k η M δ) (i : ι) : O 1 1 (the k η i) :=
  ⟨M, δ, F.M0, F.δ0, fun s hs p hp =>
    ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).t_le i hp.2.1).trans_eq (by unfold dΔ; ring)⟩

theorem o_rate (F : Fam h k η M δ) : O 2 1 (rateK k η) :=
  ⟨243 * (Fintype.card ι * M ^ 2), δ, by positivity, F.δ0, fun s hs p hp =>
    ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).A_le hp.2.1 (by linarith [hp.1, hp.2.2])).trans_eq
      (by unfold dΔ; ring)⟩

theorem o_k (F : Fam h k η M δ) : O 2 0 (fun s p => k s p.1 p.2) ∧ O 2 0 (fun s p => k s p.1 p.1) := by
  obtain ⟨a, b⟩ := Ord.inty (f := rateK k η) ((o_rate F).weaken hΔ le_rfl (Nat.zero_le _))
  exact ⟨a.congr' F.δ0 fun s hs p hp => (F.kint s hs p.1 p.2 hp.1 hp.2.1.le hp.2.2).2,
    b.congr' F.δ0 fun s hs p hp => (F.kint s hs p.1 p.1 hp.1 le_rfl (hp.2.1.le.trans hp.2.2)).2⟩

theorem o_lam (F : Fam h k η M δ) : O 2 0 (fun s p => lam k s p - 1) ∧ O 0 0 (lam k) := by
  have a := ((o_k F).1.neg.exp_one hΔ (by norm_num)).1
  refine ⟨a, ?_⟩
  have := (a.weaken hΔ (n' := 0) (m' := 0) (by norm_num) le_rfl).add
    (Ord.flat (S := Δ) (d := dΔ) (m := 0) (f := fun _ => 1) (c := 1) zero_le_one (by simp))
  exact this.congr' one_pos fun s _ p _ => by simp [lam]

theorem o_dev (F : Fam h k η M δ) (i : ι) : O 3 0 (dev h η i) := by
  have a := (Ord.inty (f := fun s p => rateK k η s p * the k η i s p)
    (((o_rate F).mul (o_the F i)).weaken hΔ le_rfl (Nat.zero_le _))).1
  exact a.congr' F.δ0 fun s hs p hp => by
    have := (F.hint s hs i p.1 p.2 hp.1 hp.2.1.le hp.2.2).2
    unfold dev; rw [this]; simp only [rateK, the]; ring

/-- `h(y,w) − s h(w)` is Lipschitz in `w` with a constant `O(s³)`. -/
theorem o_devdiff (F : Fam h k η M δ) (i : ι) :
    O3 3 1 (fun s q => dev h η i s (q.1, q.2.2) - dev h η i s (q.1, q.2.1)) := by
  refine ⟨7047 * (Fintype.card ι * M ^ 3), δ, by have := F.M0; positivity, F.δ0, fun s hs q hq => ?_⟩
  obtain ⟨y, v, w⟩ := q
  obtain ⟨h0, h1, h2, h3⟩ := hq
  dsimp only at h0 h1 h2 h3 ⊢
  obtain ⟨i1, e1⟩ := F.hint s hs i y w h0 h1.le (h2.trans h3)
  obtain ⟨i2, e2⟩ := F.hint s hs i y v h0 (h1.le.trans h2) h3
  have hM := F.M0
  have : dev h η i s (y, w) - dev h η i s (y, v) = ∫ x in (0 : ℝ)..y,
      (AA (k s x) (η s x) x w * tt (k s x) (η s x i) x w - AA (k s x) (η s x) x v * tt (k s x) (η s x i) x v) := by
    rw [integral_sub i1 i2]; unfold dev; dsimp only; rw [e1, e2]; ring
  rw [this, integral_of_le h0, integral_Ioc_eq_integral_Ioo]
  have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Ioo 0 y)
    (C := 7047 * (Fintype.card ι * M ^ 3) * (|s| ^ 3 * (v - y)))
    (f := fun x => AA (k s x) (η s x) x w * tt (k s x) (η s x i) x w
      - AA (k s x) (η s x) x v * tt (k s x) (η s x i) x v) (by simp) fun x hx => by
        refine ((F.cone s hs x hx.1.le (by linarith [hx.2])).At_lip i (hx.2.trans (h1.trans_le h2))
          (hx.2.trans h1) (by linarith [hx.1]) (by linarith [hx.1])).trans ?_
        rw [abs_of_nonpos (by linarith : w - v ≤ 0), mul_pow]
        calc _ = 7047 * (Fintype.card ι * M ^ 3) * (|s| ^ 3 * (v - w)) := by ring
          _ ≤ _ := by gcongr
  refine this.trans ?_
  simp only [measureReal_def, Real.volume_Ioo, sub_zero, ENNReal.toReal_ofReal h0, d₃, pow_one]
  have : 0 ≤ v - y := by linarith
  exact mul_le_of_le_one_right (by positivity) (by linarith)

/-! ## Integrands on one cone are bounded and measurable -/

section local_facts
variable (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) {s y v : ℝ} (hs : |s| < δ) (h0 : 0 ≤ y) (hv : y < v) (h1 : v ≤ 1)
include D F hs h0 hv h1

omit D in
theorem bm_lam : BM y v fun w => lam k s (y, w) :=
  BM.of_cont (F.cone s hs y h0 (hv.le.trans h1)).lc

omit D in
theorem bm_the (i : ι) : BM y v fun w => the k η i s (y, w) := by
  have C := F.cone s hs y h0 (hv.le.trans h1)
  have hL := C.Λ_nonneg
  refine ⟨?_, M * |s|, hL, fun w hw => (C.t_le i hw.1).trans (mul_le_of_le_one_right hL ?_)⟩
  · have r : Continuous (rr (k s y) y) := C.r_cont
    have ci : Continuous fun v => ∫ w in y..v, η s y i w * Real.exp (-k s y w) :=
      continuous_iff_continuousAt.2 fun v =>
        (((C.ηc i).mul C.lc).integral_hasStrictDerivAt y v).hasDerivAt.continuousAt
    exact (C.ηc i).measurable.sub (ci.measurable.div r.measurable)
  · linarith [hw.1, hw.2]

omit [Fintype ι] F hs in
theorem bm_th0 (i : ι) : BM y v fun w => th0 (h i) (y, w) :=
  ⟨(D i).cont.measurable.sub (meas_mean (a := fun _ : ℝ => y) (b := fun w => w) (D i).cont measurable_const measurable_id),
    L, (D i).L_nonneg, fun w hw => ((D i).dev h0 hw.1 (hw.2.trans h1) ⟨hw.1.le, le_rfl⟩).trans
      (mul_le_of_le_one_right (D i).L_nonneg (by linarith [hw.1, hw.2]))⟩

omit D in
theorem bm_the2 : BM y v fun w => the2 k η s (y, w) := BM.sum _ fun i => (bm_the F hs h0 hv h1 i).sq

omit F hs in
theorem bm_th2 : BM y v fun w => th2 h (y, w) := BM.sum _ fun i => (bm_th0 D h0 hv h1 i).sq

omit D in
theorem bm_l : BM y v fun w => the2 k η s (y, w) * lam k s (y, w) / rad k s (y, w) := by
  have C := F.cone s hs y h0 (hv.le.trans h1)
  refine ⟨((bm_the2 F hs h0 hv h1).1.mul (bm_lam F hs h0 hv h1).1).div C.r_cont.measurable,
    9 * (Fintype.card ι * (M * |s|) ^ 2), by positivity, fun w hw => (C.l_bd hw.1).trans ?_⟩
  exact mul_le_of_le_one_right (by positivity) (by linarith [hw.1, hw.2])

omit D in
theorem bm_g : BM y v fun w => Real.exp (lng k η s (y, w)) := by
  have C := F.cone s hs y h0 (hv.le.trans h1)
  have m : Measurable fun w => lng k η s (y, w) :=
    meas_param (φ := fun _ z => the2 k η s (y, z) * lam k s (y, z) / rad k s (y, z))
      ((bm_l F hs h0 hv h1).1.comp measurable_snd) measurable_const measurable_id
  exact ⟨Real.measurable_exp.comp m, 3, by norm_num, fun w hw => by
    rw [abs_of_pos (Real.exp_pos _)]; exact C.g_le hw.1.le (by linarith [hw.2])⟩

omit F hs in
theorem bm_l0 : BM y v fun w => th2 h (y, w) / (w - y) := by
  refine ⟨(bm_th2 D h0 hv h1).1.div (measurable_id.sub_const y), Fintype.card ι * L ^ 2, by positivity,
    fun w hw => ?_⟩
  have p : 0 < w - y := by linarith [hw.1]
  have b : |th2 h (y, w)| ≤ Fintype.card ι * (L * (w - y)) ^ 2 := by
    unfold th2
    rw [abs_of_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)]
    refine (Finset.sum_le_card_nsmul _ _ ((L * (w - y)) ^ 2) fun i _ => ?_).trans_eq (by simp)
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) ((D i).dev h0 hw.1 (hw.2.trans h1) ⟨hw.1.le, le_rfl⟩) 2
  rw [abs_div, abs_of_pos p, div_le_iff₀ p]
  calc _ ≤ Fintype.card ι * (L * (w - y)) ^ 2 := b
    _ = Fintype.card ι * L ^ 2 * ((w - y) * (w - y)) := by ring
    _ ≤ Fintype.card ι * L ^ 2 * (1 * (w - y)) := by gcongr; linarith [hw.2]
    _ = _ := by ring

omit F hs h0 hv h1 in
theorem qT_bd {u w : ℝ} (hu : 0 < u) (huw : u < w) (hw : w ≤ 1) : |qT h u w| ≤ Fintype.card ι * L ^ 2 := by
  unfold qT
  refine (Finset.abs_sum_le_sum_abs _ _).trans ((Finset.sum_le_card_nsmul _ _ (L ^ 2) fun i _ =>
    (D i).q_le' hu.le huw hw).trans_eq (by simp))

omit F hs h0 hv h1 in
theorem qT_meas : Measurable fun p : ℝ × ℝ => qT h p.2 p.1 :=
  Finset.measurable_sum _ fun i _ => meas_q (a := fun p : ℝ × ℝ => p.2) (b := fun p => p.1) (D i).cont
    measurable_snd measurable_fst

omit F hs in
theorem bm_k₂ : BM y v (fun w => kT h y w) := by
  refine ⟨meas_param (X := ℝ) (φ := fun w u => qT h u w) (a := fun _ => 0) (b := fun _ => y)
    (qT_meas D) measurable_const measurable_const, Fintype.card ι * L ^ 2, by positivity, fun w hw => ?_⟩
  refine (sup_bd (k := Fintype.card ι * L ^ 2) h0 fun u hu huy =>
    qT_bd D hu (huy.trans_lt hw.1) (hw.2.trans h1)).trans ?_
  exact mul_le_of_le_one_right (by positivity) (by linarith)

omit F hs in
theorem bm_h₃ (j : ι) : BM y v (fun w => hT h j y w) := by
  have hL := (D j).L_nonneg
  have m2 : Measurable fun p : ℝ × ℝ => mean (h j) p.2 p.1 :=
    meas_mean (a := fun p : ℝ × ℝ => p.2) (b := fun p => p.1) (D j).cont measurable_snd measurable_fst
  refine ⟨meas_param (X := ℝ) (φ := fun w u => qT h u w * (h j w - mean (h j) u w)) (a := fun _ => 0)
    (b := fun _ => y) ((qT_meas D).mul (((D j).cont.measurable.comp measurable_fst).sub m2)) measurable_const
    measurable_const, Fintype.card ι * L ^ 2 * L, by positivity, fun w hw => ?_⟩
  refine (sup_bd (k := Fintype.card ι * L ^ 2 * L) h0 fun u hu huy => ?_).trans
    (mul_le_of_le_one_right (by positivity) (by linarith))
  have hw1 : u < w := huy.trans_lt hw.1
  rw [abs_mul]
  exact mul_le_mul (qT_bd D hu hw1 (hw.2.trans h1))
    (((D j).dev hu.le hw1 (hw.2.trans h1) ⟨hw1.le, le_rfl⟩).trans
      (mul_le_of_le_one_right hL (by linarith [hw.2]))) (abs_nonneg _) (by positivity)

omit F hs in
theorem bm_G1 : BM y v (fun w => G1 h (y, w)) := by
  obtain ⟨m, c, c0, b⟩ := bm_l0 D h0 hv h1
  refine ⟨meas_param (X := ℝ) (φ := fun _ z => th2 h (y, z) / (z - y)) (a := fun _ => y) (b := fun w => w)
    (m.comp measurable_snd) measurable_const measurable_id, c, c0, fun w hw => ?_⟩
  exact (sup_bd (k := c) hw.1.le fun z hz hzw => b z ⟨hz, hzw.trans hw.2⟩).trans
    (mul_le_of_le_one_right c0 (by linarith [hw.2]))

omit D in
theorem bm_η (i : ι) : BM y v (fun w => η s y i w) := BM.of_cont ((F.cone s hs y h0 (hv.le.trans h1)).ηc i)

omit [Fintype ι] F hs h0 hv h1 in
theorem bm_h (i : ι) : BM y v (h i) := BM.of_cont (D i).cont

end local_facts

/-- `r ≥ (v−y)/3`, in the form for division. -/
theorem r_div (F : Fam h k η M δ) : ∀ s, |s| < δ → ∀ p ∈ Δ, 1 / 3 * dΔ p ≤ rad k s p := fun s hs p hp => by
  have := (F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).r_lo hp.2.1.le
  unfold dΔ rad; linarith

theorem d_div : ∀ s : ℝ, |s| < 1 → ∀ p ∈ Δ, 1 * dΔ p ≤ p.2 - p.1 := fun s _ p _ => by simp [dΔ]

/-! ## Second orders -/

/-- `r − (v−y) = O(s²)(v−y)`. -/
theorem o_rad (F : Fam h k η M δ) : O 2 1 (fun s p => rad k s p - (p.2 - p.1)) := by
  refine (o_lam F).1.inner.intw.congr' F.δ0 fun s hs p hp => ?_
  have b := (bm_lam F hs hp.1 hp.2.1 hp.2.2).ii hp.2.1.le
  dsimp only
  rw [integral_sub b (by simp)]
  simp [rad, rr, lam]

/-- `θ = s(h − mean) + O(s³)`. -/
theorem o_the3 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) (i : ι) :
    O 3 0 (fun s p => the k η i s p - s * th0 (h i) p) := by
  obtain ⟨b, hb⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := 1)).exists_bound_of_continuousOn (D i).cont.continuousOn
  have hb0 : 0 ≤ b := (norm_nonneg _).trans (hb 0 (by simp))
  have oh : O 0 0 fun _ p => h i p.2 := Ord.flat hb0 fun p hp => by
    simpa using hb p.2 ⟨hp.1.trans hp.2.1.le, hp.2.2⟩
  have ohi : O 0 1 fun _ p => ∫ w in p.1..p.2, h i w := oh.inner.intw
  have n1 : O 3 0 fun s p => dev h η i s p * lam k s p + s * (h i p.2 * (lam k s p - 1)) := by
    have a := (o_dev F i).mul (o_lam F).2
    have c := (oh.mul (o_lam F).1).spow 1
    exact a.add (c.congr' one_pos fun s _ p _ => by ring)
  have n2 := (n1.inner.intw).div_of hΔ (by norm_num) F.δ0 (r_div F)
  have n3 : O 3 1 fun s p => s * ((∫ w in p.1..p.2, h i w) * (rad k s p - (p.2 - p.1)) / (p.2 - p.1)) := by
    have := ((ohi.mul (o_rad F)).div_of hΔ one_pos one_pos d_div).spow 1
    exact this.congr' one_pos fun s _ p _ => by ring
  have n4 := (n3.weaken hΔ (n' := 3) (m' := 0 + 1) le_rfl le_rfl).div_of hΔ (by norm_num) F.δ0 (r_div F)
  refine (((o_dev F i).sub n2).add n4).congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have C := F.cone s hs y h0 (hv.le.trans h1)
  have bl := bm_lam F hs h0 hv h1
  have be := bm_η F hs h0 hv h1 i
  have bh := bm_h (y := y) (v := v) D i
  have e : ∫ w in y..v, (dev h η i s (y, w) * lam k s (y, w) + s * (h i w * (lam k s (y, w) - 1)))
      = (∫ w in y..v, η s y i w * Real.exp (-k s y w)) - s * ∫ w in y..v, h i w := by
    change _ = (∫ w in y..v, η s y i w * lam k s (y, w)) - _
    rw [← intervalIntegral.integral_const_mul, ← integral_sub ((be.mul bl).ii hv.le) (((BM.const s).mul bh).ii hv.le)]
    congr 1; ext w; simp only [dev, lam]; ring
  rw [e]
  have hr := (C.r_pos hv).ne'
  have hd : v - y ≠ 0 := by linarith
  simp only [the, tt, th0, dev, mean, rad]
  field_simp; ring

/-- `log g = O(s²)(v−y)²`, and `g − 1`. -/
theorem o_lng (F : Fam h k η M δ) : O 2 2 (lng k η) :=
  ⟨9 * (Fintype.card ι * M ^ 2), δ, by positivity, F.δ0, fun s hs p hp =>
    ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).L_le hp.2.1.le (by linarith [hp.1, hp.2.2])).trans_eq
      (by unfold dΔ; ring)⟩

theorem o_gg (F : Fam h k η M δ) : O 2 2 (fun s p => Real.exp (lng k η s p) - 1) ∧
    O 4 4 (fun s p => Real.exp (lng k η s p) - 1 - lng k η s p) := (o_lng F).exp_one hΔ (by norm_num)

/-- `Σθ² − s²Σ(h−mean)² = O(s⁴)(v−y)`. -/
theorem o_sq (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 4 1 (fun s p => the2 k η s p - s ^ 2 * th2 h p) := by
  have a : ∀ i, O 4 1 fun s p => the k η i s p ^ 2 - s ^ 2 * th0 (h i) p ^ 2 := fun i => by
    have a : O 1 1 fun s p => the k η i s p + s * th0 (h i) p := (o_the F i).add ((o_th0 (D i)).spow 1
      |>.congr' one_pos fun s _ p _ => by ring)
    exact ((o_the3 D F i).mul a).congr' one_pos fun s _ p _ => by ring
  exact (Ord.sum Finset.univ a hΔ).congr' one_pos fun s _ p _ => by
    simp only [the2, th2, Finset.sum_sub_distrib, Finset.mul_sum]

omit [Fintype ι] in
theorem flat_varT {κ : Finset ι} (D : ∀ i, Data (h i) L) {y v : ℝ} (h0 : 0 ≤ y) (hv : y < v) (h1 : v ≤ 1) :
    ∫ w in y..v, ∑ i ∈ κ, th0 (h i) (y, w) ^ 2 = ∑ i ∈ κ, var (h i) (y, v) := by
  rw [intervalIntegral.integral_finsetSum fun i _ => (bm_th0 D h0 hv h1 i).sq.ii hv.le]
  exact Finset.sum_congr rfl fun i _ => flat_var (D i).cont hv ((bm_th0 D h0 hv h1 i).sq.ii hv.le)

/-- `∫ θ² g λ − s² ∫ (h−mean)² = O(s⁴)(v−y)²`. -/
theorem o_int (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) : O 4 2 (fun s p => int k η s p - s ^ 2 * varT h p) := by
  have g1 : O 0 0 fun s p => Real.exp (lng k η s p) * lam k s p := by
    have a := (o_gg F).1.weaken hΔ (n' := 0) (m' := 0) (by norm_num) (by norm_num)
    have := (a.mul (o_lam F).2).add (o_lam F).2
    exact this.congr' one_pos fun s _ p _ => by ring
  have g2 : O 2 0 fun s p => Real.exp (lng k η s p) * lam k s p - 1 := by
    have a := (o_gg F).1.weaken hΔ (n' := 2) (m' := 0) le_rfl (by norm_num)
    have := (a.mul (o_lam F).2).add (o_lam F).1
    exact this.congr' one_pos fun s _ p _ => by ring
  have t2 : O 2 1 fun s p => s ^ 2 * th2 h p := ((o_th2 D).spow 2).weaken hΔ le_rfl (by norm_num)
  have i : O 4 1 fun s p => (the2 k η s p - s ^ 2 * th2 h p) * (Real.exp (lng k η s p) * lam k s p)
      + s ^ 2 * th2 h p * (Real.exp (lng k η s p) * lam k s p - 1) :=
    ((o_sq D F).mul g1).add (t2.mul g2)
  refine i.inner.intw.congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have bl := bm_lam F hs h0 hv h1
  have bt := bm_the2 F hs h0 hv h1
  have bg := bm_g F hs h0 hv h1
  have b0 := bm_th2 D h0 hv h1
  have fv : ∫ w in y..v, th2 h (y, w) = varT h (y, v) := flat_varT D h0 hv h1
  rw [← fv, ← intervalIntegral.integral_const_mul]
  have ei : int k η s (y, v) = ∫ w in y..v, the2 k η s (y, w) * Real.exp (lng k η s (y, w)) * lam k s (y, w) :=
    rfl
  rw [ei, ← integral_sub (((bt.mul bg).mul bl).ii hv.le) (((BM.const (s ^ 2)).mul b0).ii hv.le)]
  congr 1; ext w; ring

theorem q_var (p : ℝ × ℝ) : qT h p.1 p.2 = varT h p / (p.2 - p.1) ^ 2 := by
  unfold qT varT; rw [Finset.sum_div]; rfl

/-- Division by `r²` and by `(v−y)²`. -/
theorem div_r2 (F : Fam h k η M δ) {n m : ℕ} {f : ℝ → ℝ × ℝ → ℝ} (hf : O n (m + 1 + 1) f) :
    O n m fun s p => f s p / rad k s p ^ 2 := by
  have a := (hf.div_of hΔ (by norm_num) F.δ0 (r_div F)).div_of hΔ (by norm_num) F.δ0 (r_div F)
  exact a.congr' one_pos fun s _ p _ => by rw [pow_two, div_div]

theorem div_d2 {n m : ℕ} {f : ℝ → ℝ × ℝ → ℝ} (hf : O n (m + 1 + 1) f) :
    O n m fun s p => f s p / (p.2 - p.1) ^ 2 := by
  have a := (hf.div_of hΔ one_pos one_pos d_div).div_of hΔ one_pos one_pos d_div
  exact a.congr' one_pos fun s _ p _ => by rw [pow_two, div_div]

theorem o_diag (F : Fam h k η M δ) : O 2 0 (fun s p => Real.exp (-k s p.1 p.1) - 1) ∧
    O 4 0 (fun s p => Real.exp (-k s p.1 p.1) - 1 + k s p.1 p.1) := by
  obtain ⟨a, b⟩ := (o_k F).2.neg.exp_one hΔ (by norm_num)
  exact ⟨a, b.congr' one_pos fun s _ p _ => by ring⟩

/-- **Second order of the rate**: `K_y = s² q + O(s⁴)`. -/
theorem o_rate2 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) : O 4 0 (fun s p => rateK k η s p - s ^ 2 * qT h p.1 p.2) := by
  have oI : O 2 2 (int k η) := by
    have a := ((o_var D).spow 2).weaken hΔ (n' := 2) (m' := 2) le_rfl (by norm_num)
    have := ((o_int D F).weaken hΔ (n' := 2) (m' := 2) (by norm_num) le_rfl).add a
    exact this.congr' one_pos fun s _ p _ => by ring
  have a1 : O 4 0 fun s p => (Real.exp (-k s p.1 p.1) - 1) * (int k η s p / rad k s p ^ 2) :=
    (o_diag F).1.mul (div_r2 F (m := 0) oI)
  have a2 : O 4 0 fun s p => (int k η s p - s ^ 2 * varT h p) / rad k s p ^ 2 := div_r2 F (m := 0) (o_int D F)
  have a3 : O 4 0 fun s p => s ^ 2 * (varT h p / (p.2 - p.1) ^ 2
      * ((p.2 - p.1 + rad k s p) * -(rad k s p - (p.2 - p.1)) / rad k s p ^ 2)) := by
    have oa : O 0 1 fun s p => p.2 - p.1 + rad k s p := by
      have c : O 0 1 fun _ p => p.2 - p.1 := Ord.flat zero_le_one fun p hp => by
        have := (hΔ p hp).1; unfold dΔ at *; rw [abs_of_pos this]; simp
      have := ((o_rad F).weaken hΔ (n' := 0) (m' := 1) (by norm_num) le_rfl).add (c.add c)
      exact this.congr' one_pos fun s _ p _ => by ring
    have b := div_r2 F (m := 0) (oa.mul (o_rad F).neg)
    have c := (((div_d2 (m := 1) (o_var D)).mul b).spow 2).weaken hΔ (n' := 4) (m' := 0) (by norm_num) (by norm_num)
    exact c.congr' one_pos fun s _ p _ => by ring
  refine ((a1.add a2).add a3).congr' F.δ0 fun s hs p hp => ?_
  have hr := ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).r_pos hp.2.1).ne'
  have hr : rad k s p ≠ 0 := hr
  have hd : p.2 - p.1 ≠ 0 := by linarith [hp.2.1]
  have e : rateK k η s p = Real.exp (-k s p.1 p.1) / rad k s p ^ 2 * int k η s p := rfl
  rw [e, q_var]
  field_simp; ring

/-- Integrals in `y` of the flat rates. -/
theorem q_int (D : ∀ i, Data (h i) L) {y v : ℝ} (h0 : 0 ≤ y) (hv : y ≤ v) (h1 : v ≤ 1) :
    IntervalIntegrable (fun u => qT h u v) volume 0 y ∧
    ∀ j, IntervalIntegrable (fun u => qT h u v * (h j v - mean (h j) u v)) volume 0 y := by
  have m1 : Measurable fun u => qT h u v := Finset.measurable_sum _ fun i _ =>
    meas_q (a := fun u : ℝ => u) (b := fun _ => v) (D i).cont measurable_id measurable_const
  have b1 : ∀ u ∈ Ioo 0 y, |qT h u v| ≤ Fintype.card ι * L ^ 2 := fun u hu =>
    qT_bd D hu.1 (hu.2.trans_le hv) h1
  refine ⟨?_, fun j => ?_⟩
  · rw [intervalIntegrable_iff_integrableOn_Ioo_of_le h0]; exact bdd_int m1 b1
  · have m2 : Measurable fun u => mean (h j) u v :=
      meas_mean (a := fun u : ℝ => u) (b := fun _ => v) (D j).cont measurable_id measurable_const
    rw [intervalIntegrable_iff_integrableOn_Ioo_of_le h0]
    refine bdd_int (f := fun u => qT h u v * (h j v - mean (h j) u v)) (k := Fintype.card ι * L ^ 2 * L)
      (m1.mul (measurable_const.sub m2)) fun u hu => ?_
    have huv := hu.2.trans_le hv
    rw [abs_mul]
    exact mul_le_mul (b1 u hu) (((D j).dev hu.1.le huv h1 ⟨huv.le, le_rfl⟩).trans
      (mul_le_of_le_one_right (D j).L_nonneg (by linarith [hu.1]))) (abs_nonneg _) (by positivity)

/-- `K = s² k₂ + O(s⁴)`, also on the diagonal. -/
theorem o_k4 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 4 0 (fun s p => k s p.1 p.2 - s ^ 2 * kT h p.1 p.2) ∧
    O 4 0 (fun s p => k s p.1 p.1 - s ^ 2 * kT h p.1 p.1) := by
  obtain ⟨a, b⟩ := Ord.inty (o_rate2 D F)
  have key : ∀ s, |s| < δ → ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → k s y v - s ^ 2 * kT h y v
      = ∫ x in (0 : ℝ)..y, (rateK k η s (x, v) - s ^ 2 * qT h x v) := fun s hs y v h0 hv h1 => by
    obtain ⟨i, e⟩ := F.kint s hs y v h0 hv h1
    unfold kT
    rw [e, ← intervalIntegral.integral_const_mul]
    exact (integral_sub i ((q_int D h0 hv h1).1.const_mul _)).symm
  exact ⟨a.congr' F.δ0 fun s hs p hp => key s hs p.1 p.2 hp.1 hp.2.1.le hp.2.2,
    b.congr' F.δ0 fun s hs p hp => key s hs p.1 p.1 hp.1 le_rfl (hp.2.1.le.trans hp.2.2)⟩

/-- `h(y,v) = s h(v) + s³ h₃ + O(s⁵)`. -/
theorem o_dev5 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) (j : ι) :
    O 5 0 (fun s p => dev h η j s p - s ^ 3 * hT h j p.1 p.2) := by
  have a1 : O 5 0 fun s p => (rateK k η s p - s ^ 2 * qT h p.1 p.2) * the k η j s p :=
    ((o_rate2 D F).mul (o_the F j)).weaken hΔ le_rfl (Nat.zero_le _)
  have a2 : O 5 0 fun s p => s ^ 2 * qT h p.1 p.2 * (the k η j s p - s * th0 (h j) p) :=
    ((((o_q D).spow 2).mul (o_the3 D F j)).weaken hΔ (n' := 5) (m' := 0) (by norm_num) (Nat.zero_le _))
  refine (Ord.inty (a1.add a2)).1.congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨i, e⟩ := F.hint s hs j p.1 p.2 hp.1 hp.2.1.le hp.2.2
  have J := ((q_int D hp.1 hp.2.1.le hp.2.2).2 j).const_mul (s ^ 3)
  unfold dev hT
  rw [e, add_sub_cancel_left, ← intervalIntegral.integral_const_mul, ← integral_sub i J]
  congr 1; ext x; simp only [rateK, the, th0]; ring

/-- `λ = 1 − s² k₂ + O(s⁴)`. -/
theorem o_lam4 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 4 0 (fun s p => lam k s p - 1 + s ^ 2 * kT h p.1 p.2) := by
  have a := ((o_k F).1.neg.exp_one hΔ (by norm_num)).2
  exact (a.sub (o_k4 D F).1).congr' one_pos fun s _ p _ => by simp only [lam]; ring

/-! ## Fourth order -/

/-- `∫ (h − mean)(…)`: the correction of the variance. -/
noncomputable def Y1 (h : ι → ℝ → ℝ) (j : ι) (p : ℝ × ℝ) : ℝ :=
  2 * (∫ w in p.1..p.2, (h j w - mean (h j) p.1 p.2) * hT h j p.1 w)
    - ∫ w in p.1..p.2, (h j w - mean (h j) p.1 p.2) ^ 2 * kT h p.1 w

/-- The algebra of the next theorem for abstract functions. -/
theorem split_var {y v s d0 : ℝ} (hv : y ≤ v) {E A l κ g : ℝ → ℝ} (bE : BM y v E) (bA : BM y v A)
    (bl : BM y v l) (bk : BM y v κ) (bg : BM y v g) (ze : ∫ w in y..v, E w = 0) :
    (∫ w in y..v, (s * E w + (A w - d0)) * l w
      = ∫ w in y..v, (s * (E w * (l w - 1)) + (A w - d0) * l w)) ∧
    (∫ w in y..v, (s * E w + (A w - d0)) ^ 2 * l w
      = (s ^ 2 * (∫ w in y..v, E w ^ 2) - s ^ 4 * ∫ w in y..v, E w ^ 2 * κ w)
        + (∫ w in y..v, s ^ 2 * (E w * E w * (l w - 1 + s ^ 2 * κ w)))
        + 2 * (∫ w in y..v, s * (E w * (A w - d0) * (l w - 1)))
        + 2 * ((∫ w in y..v, s * (E w * (A w - s ^ 3 * g w))) + s ^ 4 * ∫ w in y..v, E w * g w)
        + ∫ w in y..v, (A w - d0) * (A w - d0) * l w) := by
  have bc : ∀ c : ℝ, BM y v fun _ => c := BM.const
  have bδ : BM y v fun w => A w - d0 := bA.sub (bc d0)
  constructor
  · have x : ∀ w, (s * E w + (A w - d0)) * l w = s * E w
        + (s * (E w * (l w - 1)) + (A w - d0) * l w) := fun w => by ring
    simp only [x]
    rw [integral_add (((bc s).mul bE).ii hv) ((((bc s).mul (bE.mul (bl.sub (bc 1)))).add (bδ.mul bl)).ii hv),
      intervalIntegral.integral_const_mul, ze, mul_zero, zero_add]
  · have f1 := (bE.sq).ii hv
    have f2 := (bE.sq.mul bk).ii hv
    have f3 := ((bc (s ^ 2)).mul ((bE.mul bE).mul ((bl.sub (bc 1)).add ((bc (s ^ 2)).mul bk)))).ii hv
    have f4 := ((bc s).mul ((bE.mul bδ).mul (bl.sub (bc 1)))).ii hv
    have f5 := ((bc s).mul (bE.mul (bA.sub ((bc (s ^ 3)).mul bg)))).ii hv
    have f6 := (bE.mul bg).ii hv
    have f7 := ((bδ.mul bδ).mul bl).ii hv
    have f8 := bE.ii hv
    have x : ∀ w, (s * E w + (A w - d0)) ^ 2 * l w
        = (s ^ 2 * E w ^ 2 - s ^ 4 * (E w ^ 2 * κ w))
          + s ^ 2 * (E w * E w * (l w - 1 + s ^ 2 * κ w))
          + 2 * (s * (E w * (A w - d0) * (l w - 1)))
          + (2 * (s * (E w * (A w - s ^ 3 * g w))) + 2 * s ^ 4 * (E w * g w))
          + (A w - d0) * (A w - d0) * l w - 2 * s * d0 * E w := fun w => by ring
    simp only [x]
    have g1 := (f1.const_mul (s ^ 2)).sub (f2.const_mul (s ^ 4))
    have g2 := g1.add f3
    have g3 := g2.add (f4.const_mul 2)
    have g45 := (f5.const_mul 2).add (f6.const_mul (2 * s ^ 4))
    have g5 := g3.add g45
    have g6 := g5.add f7
    rw [integral_sub g6 (f8.const_mul _), integral_add g5 f7, integral_add g3 g45,
      integral_add (f5.const_mul 2) (f6.const_mul _), integral_add g2 (f4.const_mul 2), integral_add g1 f3,
      integral_sub (f1.const_mul _) (f2.const_mul _)]
    simp only [intervalIntegral.integral_const_mul, ze]
    ring

set_option maxHeartbeats 2000000 in
/-- `∫ θ² λ = s² V + s⁴ Y1 + O(s⁶)(v−y)²`. -/
theorem o_var6 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) (j : ι) : O 6 2 (fun s p =>
    (∫ w in p.1..p.2, the k η j s (p.1, w) ^ 2 * lam k s (p.1, w)) - s ^ 2 * var (h j) p - s ^ 4 * Y1 h j p) := by
  have oe := o_e (D j)
  have od := o_devdiff F j
  have ol := (o_lam F).2.inner
  have ol2 := (o_lam F).1.inner
  -- the five pieces
  have q1 : O3 6 1 fun s q => s ^ 2 * ((h j q.2.2 - mean (h j) q.1 q.2.1) * (h j q.2.2 - mean (h j) q.1 q.2.1)
      * (lam k s (q.1, q.2.2) - 1 + s ^ 2 * kT h q.1 q.2.2)) :=
    ((((oe.mul oe).mul (o_lam4 D F).inner).spow 2).weaken hΔ₃ (by norm_num) (by norm_num))
  have q2 : O3 6 1 fun s q => s * ((h j q.2.2 - mean (h j) q.1 q.2.1)
      * (dev h η j s (q.1, q.2.2) - dev h η j s (q.1, q.2.1)) * (lam k s (q.1, q.2.2) - 1)) := by
    have := ((oe.mul od).mul ol2).spow 1
    exact (this.weaken hΔ₃ (n' := 6) (m' := 1) (by norm_num) (by norm_num)).congr' one_pos
      fun s _ q _ => by rw [pow_one]
  have q3 : O3 6 1 fun s q => s * ((h j q.2.2 - mean (h j) q.1 q.2.1)
      * (dev h η j s (q.1, q.2.2) - s ^ 3 * hT h j q.1 q.2.2)) := by
    have := (oe.mul (o_dev5 D F j).inner).spow 1
    exact (this.weaken hΔ₃ (n' := 6) (m' := 1) (by norm_num) (by norm_num)).congr' one_pos
      fun s _ q _ => by rw [pow_one]
  have q4 : O3 6 1 fun s q => (dev h η j s (q.1, q.2.2) - dev h η j s (q.1, q.2.1))
      * (dev h η j s (q.1, q.2.2) - dev h η j s (q.1, q.2.1)) * lam k s (q.1, q.2.2) :=
    ((od.mul od).mul ol).weaken hΔ₃ (by norm_num) (by norm_num)
  have q5 : O3 3 1 fun s q => s * ((h j q.2.2 - mean (h j) q.1 q.2.1) * (lam k s (q.1, q.2.2) - 1))
      + (dev h η j s (q.1, q.2.2) - dev h η j s (q.1, q.2.1)) * lam k s (q.1, q.2.2) := by
    have a := ((oe.mul ol2).spow 1).weaken hΔ₃ (n' := 3) (m' := 1) (by norm_num) (by norm_num)
    exact (a.add (od.mul ol)).congr' one_pos fun s _ q _ => by rw [pow_one]
  have p1 := q1.intw
  have p2 := q2.intw
  have p3 := q3.intw
  have p4 := q4.intw
  have p5 := q5.intw
  dsimp only at p1 p2 p3 p4 p5
  have p6 := ((p5.mul p5).weaken hΔ (n' := 6) (m' := 2 + 1) (by norm_num) (by norm_num)).div_of hΔ
    (by norm_num) F.δ0 (r_div F)
  refine ((((p1.add (p2.smul 2)).add (p3.smul 2)).add p4).sub p6).congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have C := F.cone s hs y h0 (hv.le.trans h1)
  have bl := bm_lam F hs h0 hv h1
  have bt := bm_the F hs h0 hv h1 j
  have be := bm_η F hs h0 hv h1 j
  have bh := bm_h (y := y) (v := v) D j
  have bk := bm_k₂ D h0 hv h1
  have b3 := bm_h₃ D h0 hv h1 j
  have bc : ∀ c : ℝ, BM y v fun _ => c := BM.const
  set m := mean (h j) y v with hm
  have bE : BM y v fun w => h j w - m := bh.sub (bc m)
  have bD : BM y v fun w => dev h η j s (y, w) := be.sub ((bc s).mul bh)
  set d0 := dev h η j s (y, v) with hd0
  have hvl := hv.le
  -- `∫ (h − m) = 0`
  have ze : ∫ w in y..v, (h j w - m) = 0 := by
    rw [integral_sub (bh.ii hvl) (by simp), hm]
    have : v - y ≠ 0 := by linarith
    simp [mean]; field_simp; ring
  have W := weighted_var C j hv ((bt.sq.mul bl).ii hvl) (s * m + d0)
  have e1 : ∫ w in y..v, the k η j s (y, w) ^ 2 * lam k s (y, w)
      = (∫ w in y..v, (s * (h j w - m) + (dev h η j s (y, w) - d0)) ^ 2 * lam k s (y, w))
        - (∫ w in y..v, (s * (h j w - m) + (dev h η j s (y, w) - d0)) * lam k s (y, w)) ^ 2 / rad k s (y, v) := by
    have x : ∀ w, η s y j w - (s * m + d0) = s * (h j w - m) + (dev h η j s (y, w) - d0) := fun w => by
      simp only [dev]; ring
    simp only [x] at W
    exact W
  obtain ⟨e2, e3⟩ := split_var (s := s) (d0 := d0) hvl bE bD bl bk b3 ze
  rw [e1, e2, e3]
  simp only [var, Y1, ← hm]
  ring

/-- `log g = s² G1 + O(s⁴)(v−y)`. -/
theorem o_lng4 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) : O 4 1 (fun s p => lng k η s p - s ^ 2 * G1 h p) := by
  have a1 : O 4 0 fun s p => ((the2 k η s p - s ^ 2 * th2 h p) * lam k s p) / rad k s p :=
    ((o_sq D F).mul (o_lam F).2).div_of (m := 0) hΔ (by norm_num) F.δ0 (r_div F)
  have oq : O 2 1 fun s p => s ^ 2 * (th2 h p / (p.2 - p.1)) :=
    (((o_th2 D).div_of (m := 1) hΔ one_pos one_pos d_div).spow 2)
  have a2 : O 4 0 fun s p => s ^ 2 * (th2 h p / (p.2 - p.1))
      * (((p.2 - p.1) * (lam k s p - 1) - (rad k s p - (p.2 - p.1))) / rad k s p) := by
    have c : O 0 1 fun _ p => p.2 - p.1 := Ord.flat zero_le_one fun p hp => by
      have := (hΔ p hp).1; unfold dΔ at *; rw [abs_of_pos this]; simp
    have x : O 2 1 fun s p => (p.2 - p.1) * (lam k s p - 1) - (rad k s p - (p.2 - p.1)) :=
      ((c.mul (o_lam F).1).weaken hΔ (by norm_num) (by norm_num)).sub (o_rad F)
    exact (oq.mul (x.div_of (m := 0) hΔ (by norm_num) F.δ0 (r_div F))).weaken hΔ le_rfl (by norm_num)
  refine (a1.add a2).inner.intw.congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have C := F.cone s hs y h0 (hv.le.trans h1)
  have b1 := (bm_l F hs h0 hv h1).ii hv.le
  have b2 := ((BM.const (s ^ 2)).mul (bm_l0 D h0 hv h1)).ii hv.le
  have e : lng k η s (y, v) - s ^ 2 * G1 h (y, v) = ∫ w in y..v,
      (the2 k η s (y, w) * lam k s (y, w) / rad k s (y, w) - s ^ 2 * (th2 h (y, w) / (w - y))) := by
    rw [integral_sub b1 b2, intervalIntegral.integral_const_mul]; rfl
  rw [e]
  refine integral_congr_ae (Eventually.of_forall fun w hw => ?_)
  rw [uIoc_of_le hv.le] at hw
  have hr : rad k s (y, w) ≠ 0 := (C.r_pos hw.1).ne'
  have hd : w - y ≠ 0 := by linarith [hw.1]
  field_simp; ring

set_option maxHeartbeats 2000000 in
/-- `∫ θ² g λ = s² V + s⁴ (Y1 + ∫ (h−mean)² G1) + O(s⁶)(v−y)²`. -/
theorem o_int6 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) : O 6 2 (fun s p => int k η s p - s ^ 2 * varT h p
    - s ^ 4 * ((∑ j, Y1 h j p) + ∫ w in p.1..p.2, th2 h (p.1, w) * G1 h (p.1, w))) := by
  have t2 : O 2 2 fun s p => s ^ 2 * th2 h p := (o_th2 D).spow 2
  have x1 : O 4 1 fun s p => the2 k η s p * lam k s p - s ^ 2 * th2 h p :=
    (((o_sq D F).mul (o_lam F).2).add ((t2.mul (o_lam F).1).weaken hΔ (n' := 4) (m' := 1) le_rfl
      (by norm_num))).congr' one_pos fun s _ p _ => by ring
  have y1 := ((x1.mul (o_gg F).1).weaken hΔ (n' := 6) (m' := 1) (by norm_num) (by norm_num))
  have y2 := ((t2.mul (o_gg F).2).weaken hΔ (n' := 6) (m' := 1) (by norm_num) (by norm_num))
  have y3 := ((t2.mul (o_lng4 D F)).weaken hΔ (n' := 6) (m' := 1) (by norm_num) (by norm_num))
  have V6 : O 6 2 fun s p => (∫ w in p.1..p.2, the2 k η s (p.1, w) * lam k s (p.1, w)) - s ^ 2 * varT h p
      - s ^ 4 * ∑ j, Y1 h j p := by
    refine (Ord.sum Finset.univ (fun j => o_var6 D F j) hΔ).congr' F.δ0 fun s hs p hp => ?_
    have e : ∫ w in p.1..p.2, the2 k η s (p.1, w) * lam k s (p.1, w)
        = ∑ j, ∫ w in p.1..p.2, the k η j s (p.1, w) ^ 2 * lam k s (p.1, w) := by
      rw [← intervalIntegral.integral_finsetSum fun j _ => ((bm_the F hs hp.1 hp.2.1 hp.2.2 j).sq.mul
        (bm_lam F hs hp.1 hp.2.1 hp.2.2)).ii hp.2.1.le]
      simp only [the2, Finset.sum_mul]
    rw [e]; simp only [varT, Finset.sum_sub_distrib, Finset.mul_sum]
  refine (V6.add ((y1.add y2).add y3).inner.intw).congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have bl := bm_lam F hs h0 hv h1
  have bt := bm_the2 F hs h0 hv h1
  have bg := bm_g F hs h0 hv h1
  have b0 := bm_th2 D h0 hv h1
  have bG := bm_G1 D h0 hv h1
  have hvl := hv.le
  have e : int k η s (y, v) = (∫ w in y..v, the2 k η s (y, w) * lam k s (y, w))
      + ((∫ w in y..v, ((the2 k η s (y, w) * lam k s (y, w) - s ^ 2 * th2 h (y, w))
            * (Real.exp (lng k η s (y, w)) - 1)
          + s ^ 2 * th2 h (y, w) * (Real.exp (lng k η s (y, w)) - 1 - lng k η s (y, w))
          + s ^ 2 * th2 h (y, w) * (lng k η s (y, w) - s ^ 2 * G1 h (y, w))))
        + s ^ 4 * ∫ w in y..v, th2 h (y, w) * G1 h (y, w)) := by
    have x : ∀ w, (the2 k η s (y, w) * lam k s (y, w) - s ^ 2 * th2 h (y, w))
            * (Real.exp (lng k η s (y, w)) - 1)
          + s ^ 2 * th2 h (y, w) * (Real.exp (lng k η s (y, w)) - 1 - lng k η s (y, w))
          + s ^ 2 * th2 h (y, w) * (lng k η s (y, w) - s ^ 2 * G1 h (y, w))
        = the2 k η s (y, w) * Real.exp (lng k η s (y, w)) * lam k s (y, w)
          - the2 k η s (y, w) * lam k s (y, w) - s ^ 4 * (th2 h (y, w) * G1 h (y, w)) := fun w => by ring
    simp only [x]
    have f1 := ((bt.mul bg).mul bl).ii hvl
    have f2 := (bt.mul bl).ii hvl
    have f3 := (b0.mul bG).ii hvl
    rw [integral_sub (f1.sub f2) (f3.const_mul _), integral_sub f1 f2, intervalIntegral.integral_const_mul]
    have : int k η s (y, v) = ∫ w in y..v, the2 k η s (y, w) * Real.exp (lng k η s (y, w)) * lam k s (y, w) :=
      rfl
    rw [this]; ring
  rw [e]; ring

/-- `∫_y^v k₂`. -/
noncomputable def kk (h : ι → ℝ → ℝ) (p : ℝ × ℝ) : ℝ := ∫ z in p.1..p.2, kT h p.1 z

/-- `r = (v−y) − s² ∫k₂ + O(s⁴)(v−y)`. -/
theorem o_rad4 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 4 1 (fun s p => rad k s p - (p.2 - p.1) + s ^ 2 * kk h p) := by
  refine (o_lam4 D F).inner.intw.congr' F.δ0 fun s hs p hp => ?_
  obtain ⟨y, v⟩ := p
  obtain ⟨h0, hv, h1⟩ := hp
  dsimp only at h0 hv h1 ⊢
  have bl := bm_lam F hs h0 hv h1
  have bk := bm_k₂ D h0 hv h1
  have hvl := hv.le
  rw [integral_add ((bl.sub (BM.const 1)).ii hvl) (((BM.const (s ^ 2)).mul bk).ii hvl),
    integral_sub (bl.ii hvl) (by simp), intervalIntegral.integral_const_mul]
  simp [rad, rr, lam, kk]

/-- The coefficient of `s⁴` of the rate on the cone `y`, for the ray `v`. -/
noncomputable def X4 (h : ι → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  ((∑ j, Y1 h j p) + ∫ w in p.1..p.2, th2 h (p.1, w) * G1 h (p.1, w)) / (p.2 - p.1) ^ 2
    - kT h p.1 p.1 * (varT h p / (p.2 - p.1) ^ 2)
    + 2 * (kk h p / (p.2 - p.1)) * (varT h p / (p.2 - p.1) ^ 2)

set_option maxHeartbeats 2000000 in
/-- **Fourth order of the rate**: `K_y = s² q + s⁴ X4 + O(s⁶)`, uniformly in the labels. -/
theorem o_rate6 (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 6 0 (fun s p => rateK k η s p - s ^ 2 * qT h p.1 p.2 - s ^ 4 * X4 h p) := by
  set Y := fun p : ℝ × ℝ => (∑ j, Y1 h j p) + ∫ w in p.1..p.2, th2 h (p.1, w) * G1 h (p.1, w) with hY
  -- factors: diagonal, radius, integral
  have e1 : O 4 0 fun s p => Real.exp (-k s p.1 p.1) - 1 + s ^ 2 * kT h p.1 p.1 :=
    ((o_diag F).2.sub (o_k4 D F).2).congr' one_pos fun s _ p _ => by ring
  have okk : O 0 1 fun _ p => kk h p := (o_k₂ D).1.inner.intw
  have a0 : O 0 0 fun _ p => kk h p / (p.2 - p.1) := okk.div_of (m := 0) hΔ one_pos one_pos d_div
  -- `α = 1 − r/(v−y)`
  have al : O 2 0 fun s p => (rad k s p - (p.2 - p.1)) / (p.2 - p.1) :=
    (o_rad F).div_of (m := 0) hΔ one_pos one_pos d_div
  have al4 : O 4 0 fun s p => (rad k s p - (p.2 - p.1) + s ^ 2 * kk h p) / (p.2 - p.1) :=
    (o_rad4 D F).div_of (m := 0) hΔ one_pos one_pos d_div
  have dr : O 0 0 fun s p => (p.2 - p.1) * (p.2 - p.1) / rad k s p ^ 2 := by
    have c : O 0 1 fun _ p => p.2 - p.1 := Ord.flat zero_le_one fun p hp => by
      have := (hΔ p hp).1; unfold dΔ at *; rw [abs_of_pos this]; simp
    exact div_r2 F (m := 0) (c.mul c)
  have a2 := a0.spow 2
  have e2 : O 4 0 fun s p => (p.2 - p.1) * (p.2 - p.1) / rad k s p ^ 2 - 1 - 2 * s ^ 2 * (kk h p / (p.2 - p.1)) := by
    -- numerator with `x = (r−d)/d`, `b = s² kk/d`: `1 − (1+x)² − 2b(1+x)² = −2(x+b) − x² − 4bx − 2bx²`
    have n := ((((al4.smul (-2)).sub (al.mul al)).sub ((a2.mul al).smul 4)).sub
      (((a2.mul (al.mul al)).smul 2).weaken hΔ (n' := 4) (m' := 0) (by norm_num) le_rfl))
    refine (dr.mul n |>.weaken hΔ (n' := 4) (m' := 0) (by norm_num) le_rfl).congr' F.δ0 fun s hs p hp => ?_
    have hr : rad k s p ≠ 0 := ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).r_pos hp.2.1).ne'
    have hd : p.2 - p.1 ≠ 0 := by linarith [hp.2.1]
    generalize p.2 - p.1 = d at *
    generalize rad k s p = r at *
    generalize kk h p = κ at *
    field_simp; ring
  have ov : O 0 1 fun _ p => varT h p / (p.2 - p.1) ^ 2 := div_d2 (m := 1) (o_var D)
  have oY : O 0 0 fun _ p => Y p / (p.2 - p.1) ^ 2 := by
    have y12 : ∀ j, O 0 2 fun _ p => Y1 h j p := fun j => by
      have oe := o_e (D j)
      have y1 := ((oe.mul (o_h₃ D j).inner).intw).smul 2
      have y2 := (((oe.mul oe).mul (o_k₂ D).1.inner).weaken hΔ₃ (n' := 0) (m' := 1) le_rfl (by norm_num)).intw
      exact (y1.sub y2).congr' one_pos fun s _ p _ => by simp only [Y1, pow_two]
    have y3 := (((o_th2 D).mul (o_G1 D)).weaken hΔ (n' := 0) (m' := 1) le_rfl (by norm_num)).inner.intw
    exact div_d2 (m := 0) (((Ord.sum Finset.univ y12 hΔ).add y3).congr' one_pos fun s _ p _ => rfl)
  have e3 : O 6 0 fun s p => int k η s p / (p.2 - p.1) ^ 2 - s ^ 2 * (varT h p / (p.2 - p.1) ^ 2)
      - s ^ 4 * (Y p / (p.2 - p.1) ^ 2) :=
    (div_d2 (m := 0) (o_int6 D F)).congr' one_pos fun s _ p _ => by simp only [hY]; ring
  -- products
  have w : ∀ {n m : ℕ} {f : ℝ → ℝ × ℝ → ℝ}, O n m f → 6 ≤ n → O 6 0 f := fun hf hn =>
    hf.weaken hΔ hn (Nat.zero_le _)
  have B : O 0 0 fun s p => Real.exp (-k s p.1 p.1) := by
    have := ((o_diag F).1.weaken hΔ (n' := 0) (m' := 0) (by norm_num) le_rfl).add
      (Ord.flat (S := Δ) (d := dΔ) (m := 0) (f := fun _ => 1) (c := 1) zero_le_one (by simp))
    exact this.congr' one_pos fun s _ p _ => by ring
  have V2 := ov.spow 2
  have Y4 := oY.spow 4
  have kd := (o_k₂ D).2.spow 2
  -- I/d² = c + e3, c = s² V' + s⁴ Y'
  have t1 := w (((B.mul dr).mul e3)) (by norm_num)
  have t2 := w ((B.mul e2).mul V2) (by norm_num)
  have t3 := w ((B.mul e2).mul Y4) (by norm_num)
  have t4 := w ((e1.mul (a2.smul 2)).mul V2) (by norm_num)
  have t5 := w (e1.mul V2) (by norm_num)
  have t6 := w ((kd.mul (a2.smul 2)).mul V2) (by norm_num)
  have t7 := w ((B.mul (a2.smul 2)).mul Y4) (by norm_num)
  have t8 := w ((o_diag F).1.mul Y4) (by norm_num)
  refine (((((((t1.add t2).add t3).add t4).add t5).sub t6).add t7).add t8).congr' F.δ0 fun s hs p hp => ?_
  have hr : rad k s p ≠ 0 := ((F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)).r_pos hp.2.1).ne'
  have hd : p.2 - p.1 ≠ 0 := by linarith [hp.2.1]
  have e : rateK k η s p = Real.exp (-k s p.1 p.1) / rad k s p ^ 2 * int k η s p := rfl
  have eX : X4 h p = Y p / (p.2 - p.1) ^ 2 - kT h p.1 p.1 * (varT h p / (p.2 - p.1) ^ 2)
      + 2 * (kk h p / (p.2 - p.1)) * (varT h p / (p.2 - p.1) ^ 2) := rfl
  rw [e, eX, q_var]
  generalize Y p = Y' at *
  generalize p.2 - p.1 = d at *
  generalize rad k s p = r at *
  generalize kk h p = κ at *
  generalize Real.exp (-k s p.1 p.1) = E at *
  field_simp; ring

end Certificates
