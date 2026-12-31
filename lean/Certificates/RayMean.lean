import Certificates.Main

/-! # RAYMEAN.md Theorem 1 for solutions: the margin of `½κ − K − T` at fourth order

On the ray `v = 1`: `g(y)` is the metric factor, `ḡ(y)` its mean on the cone `y`, `a = g/ḡ − 1`,
`ψ(a) = (1+a) log(1+a) − a`, and `T = ∫ λ ψ(a) dr` along the ray (RAYMEAN.md 2.1, `V = 1`). The radius on the
ray satisfies `dr = e^{−K(y,y)} ḡ dy` (up to sign; W4_PROOF.md 2.1), and this is used in the definition of `T`.
`κ = s ∂_s K(1,1)`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

variable {ι : Type*} [Fintype ι]

noncomputable def psi (a : ℝ) : ℝ := (1 + a) * Real.log (1 + a) - a

/-- `ḡ` on the cone, up to the ray `v`. -/
noncomputable def gb (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ :=
  (∫ w in y..v, Real.exp (LL k η y w) * Real.exp (-k w)) / rr k y v

/-- `a = g/ḡ − 1`. -/
noncomputable def aR (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ := Real.exp (LL k η y v) / gb k η y v - 1

/-- The integrand of `T` in the label `y`: `λ ψ(a) · e^{−K(y,y)} ḡ`. -/
noncomputable def tR (k : ℝ → ℝ) (η : ι → ℝ → ℝ) (y v : ℝ) : ℝ :=
  Real.exp (-k v) * psi (aR k η y v) * (Real.exp (-k y) * gb k η y v)

/-- `T` for a solution. -/
noncomputable def TR (K : ℝ → ℝ → ℝ) (H : ι → ℝ → ℝ → ℝ) : ℝ :=
  ∫ y in Ioo (0 : ℝ) 1, tR (K y) (fun i => H i y) y 1

theorem psi_bd {a : ℝ} (ha : |a| ≤ 1 / 2) : |psi a - a ^ 2 / 2| ≤ 4 * |a| ^ 3 := by
  have h := Real.abs_log_sub_add_sum_range_le (x := -a) (by rw [abs_neg]; linarith) 2
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, abs_neg] at h
  norm_num at h
  set ρ := Real.log (1 + a) - a + a ^ 2 / 2 with hρ
  have h' : |ρ| ≤ 2 * |a| ^ 3 := by
    have e : -a + a ^ 2 / 2 + Real.log (1 + a) = ρ := by rw [hρ]; ring
    rw [e] at h
    refine h.trans ?_
    rw [div_le_iff₀ (by linarith)]
    have := pow_nonneg (abs_nonneg a) 3; nlinarith
  have e : psi a - a ^ 2 / 2 = -(a ^ 3) / 2 + (1 + a) * ρ := by unfold psi; rw [hρ]; ring
  rw [e]
  have b : |1 + a| ≤ 3 / 2 := (abs_add_le _ _).trans (by rw [abs_one]; linarith)
  refine (abs_add_le _ _).trans ?_
  rw [abs_div, abs_neg, abs_pow, abs_two, abs_mul]
  calc _ ≤ |a| ^ 3 / 2 + 3 / 2 * (2 * |a| ^ 3) := by gcongr
    _ ≤ _ := by have := pow_nonneg (abs_nonneg a) 3; linarith

variable {h : ι → ℝ → ℝ} {L : ℝ} {k : ℝ → ℝ → ℝ → ℝ} {η : ℝ → ℝ → ι → ℝ → ℝ} {M δ : ℝ}

/-- `G1(v) − mean of G1 = V/(v−y)`. -/
theorem G1_mean (D : ∀ i, Data (h i) L) {y v : ℝ} (h0 : 0 ≤ y) (hv : y < v) (h1 : v ≤ 1) :
    G1 h (y, v) - (∫ w in y..v, G1 h (y, w)) / (v - y) = varT h (y, v) / (v - y) := by
  have hc : ∀ i, Continuous (h i) := fun i => (D i).cont
  have hle := hv.le
  have c : ContinuousOn (fun z => th2 h (y, z) / (z - y)) (Ioi y) := by
    refine (continuousOn_finsetSum _ fun i _ => ContinuousOn.pow ((hc i).continuousOn.sub ?_) 2).div
      (by fun_prop) fun z hz => by have : y < z := hz; linarith
    have p : Continuous fun z => ∫ t in y..z, h i t := continuous_primitive (fun a b => (hc i).intervalIntegrable a b) y
    exact p.continuousOn.div (by fun_prop) fun z hz => by have : y < z := hz; linarith
  obtain ⟨-, b, b0, bb⟩ := bm_l0 D h0 hv h1
  have dG : ∀ z ∈ Ioo y v, HasDerivAt (fun z => G1 h (y, z)) (th2 h (y, z) / (z - y)) z := fun z hz =>
    deriv_of (k := b) hz.1 c fun x hx hxz => bb x ⟨hx, hxz.trans hz.2.le⟩
  have dF : ∀ z ∈ Ioo y v, HasDerivAt (fun z => (z - y) * G1 h (y, z)) (G1 h (y, z) + th2 h (y, z)) z :=
    fun z hz => by
      have hn : z - y ≠ 0 := by linarith [hz.1]
      exact (((hasDerivAt_id' z).sub_const y).fun_mul (dG z hz)).congr_deriv (by field_simp)
  have iG := (bm_G1 D h0 hv h1).ii hle
  have i2 := (bm_th2 D h0 hv h1).ii hle
  have cG : ContinuousOn (fun z => (z - y) * G1 h (y, z)) (Icc y v) := by
    have : IntegrableOn (fun z => th2 h (y, z) / (z - y)) (uIcc y v) := by
      rw [uIcc_of_le hle]
      exact (intervalIntegrable_iff_integrableOn_Icc_of_le hle).1 ((bm_l0 D h0 hv h1).ii hle)
    have p := continuousOn_primitive_interval this
    rw [uIcc_of_le hle] at p
    exact (by fun_prop : ContinuousOn (fun z : ℝ => z - y) (Icc y v)).mul p
  have m := integral_eq_sub_of_hasDerivAt_of_le hle cG dF (iG.add i2)
  rw [integral_add iG i2, sub_self, zero_mul, sub_zero] at m
  have f : ∫ w in y..v, th2 h (y, w) = varT h (y, v) := flat_varT D h0 hv h1
  rw [f] at m
  have hd : v - y ≠ 0 := by linarith
  field_simp; linarith

/-- Orders of `ḡ`, `a`, and the integrand of `T`. -/
theorem o_gb (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 2 2 (fun s p => gb (k s p.1) (η s p.1) p.1 p.2 - 1) ∧
    O 4 1 (fun s p => gb (k s p.1) (η s p.1) p.1 p.2 - 1 - s ^ 2 * ((∫ w in p.1..p.2, G1 h (p.1, w)) / (p.2 - p.1))) := by
  have e : ∀ s, |s| < δ → ∀ p ∈ Δ, gb (k s p.1) (η s p.1) p.1 p.2 - 1
      = (∫ w in p.1..p.2, (Real.exp (lng k η s (p.1, w)) - 1) * lam k s (p.1, w)) / rad k s p := fun s hs p hp => by
    have C := F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)
    have bl := bm_lam F hs hp.1 hp.2.1 hp.2.2
    have bg := bm_g F hs hp.1 hp.2.1 hp.2.2
    have hr : rad k s p ≠ 0 := (C.r_pos hp.2.1).ne'
    have x : ∀ w, (Real.exp (lng k η s (p.1, w)) - 1) * lam k s (p.1, w)
        = Real.exp (lng k η s (p.1, w)) * lam k s (p.1, w) - lam k s (p.1, w) := fun w => by ring
    simp only [x]
    rw [integral_sub ((bg.mul bl).ii hp.2.1.le) (bl.ii hp.2.1.le)]
    have r : ∫ w in p.1..p.2, lam k s (p.1, w) = rad k s p := rfl
    have g : gb (k s p.1) (η s p.1) p.1 p.2
        = (∫ w in p.1..p.2, Real.exp (lng k η s (p.1, w)) * lam k s (p.1, w)) / rad k s p := rfl
    rw [r, g]; field_simp
  constructor
  · exact ((((o_gg F).1.mul (o_lam F).2).inner.intw).div_of (m := 2) hΔ (by norm_num) F.δ0 (r_div F)).congr' F.δ0 e
  · have g4 : O 4 1 fun s p => Real.exp (lng k η s p) - 1 - s ^ 2 * G1 h p :=
      (((o_gg F).2.weaken hΔ (n' := 4) (m' := 1) le_rfl (by norm_num)).add (o_lng4 D F)).congr' one_pos
        fun s _ p _ => by ring
    have x1 : O 4 1 fun s p => (Real.exp (lng k η s p) - 1 - s ^ 2 * G1 h p) * lam k s p
        + s ^ 2 * G1 h p * (lam k s p - 1) :=
      (g4.mul (o_lam F).2).add ((((o_G1 D).spow 2).mul (o_lam F).1).weaken hΔ (n' := 4) (m' := 1) le_rfl (by norm_num))
    have x2 := x1.inner.intw.div_of (m := 1) hΔ (by norm_num) F.δ0 (r_div F)
    have x3 : O 4 1 fun s p => s ^ 2 * (∫ w in p.1..p.2, G1 h (p.1, w)) / (p.2 - p.1)
        * -(rad k s p - (p.2 - p.1)) / rad k s p := by
      have a := (((o_G1 D).inner.intw).spow 2).div_of (m := 2) hΔ one_pos one_pos d_div
      exact ((a.mul (o_rad F).neg).div_of (m := 2) hΔ (by norm_num) F.δ0 (r_div F)).weaken hΔ le_rfl (by norm_num)
    refine (x2.add x3).congr' F.δ0 fun s hs p hp => ?_
    have C := F.cone s hs p.1 hp.1 (hp.2.1.le.trans hp.2.2)
    have bl := bm_lam F hs hp.1 hp.2.1 hp.2.2
    have bg := bm_g F hs hp.1 hp.2.1 hp.2.2
    have bG := bm_G1 D hp.1 hp.2.1 hp.2.2
    have hr : rad k s p ≠ 0 := (C.r_pos hp.2.1).ne'
    have hd : p.2 - p.1 ≠ 0 := by linarith [hp.2.1]
    have x : ∀ w, (Real.exp (lng k η s (p.1, w)) - 1 - s ^ 2 * G1 h (p.1, w)) * lam k s (p.1, w)
        + s ^ 2 * G1 h (p.1, w) * (lam k s (p.1, w) - 1)
        = (Real.exp (lng k η s (p.1, w)) - 1) * lam k s (p.1, w) - s ^ 2 * G1 h (p.1, w) := fun w => by ring
    simp only [x]
    rw [e s hs p hp, integral_sub (((bg.sub (BM.const 1)).mul bl).ii hp.2.1.le) ((bG.ii hp.2.1.le).const_mul _),
      intervalIntegral.integral_const_mul]
    field_simp; ring

theorem small_of (hf : O 2 2 (fun s p => gb (k s p.1) (η s p.1) p.1 p.2 - 1)) :
    ∃ δ' > 0, ∀ s, |s| < δ' → ∀ p ∈ Δ, 1 / 2 * dΔ p ≤ gb (k s p.1) (η s p.1) p.1 p.2 ∧
      1 / 2 ≤ gb (k s p.1) (η s p.1) p.1 p.2 := by
  obtain ⟨c, δ, c0, d0, b⟩ := hf.weaken hΔ (n' := 1) (m' := 0) (by norm_num) (by norm_num)
  refine ⟨min δ (1 / (2 * (c + 1))), by positivity, fun s hs p hp => ?_⟩
  have x := b s (hs.trans_le (min_le_left _ _)) p hp
  have y : |s| ≤ 1 / (2 * (c + 1)) := (hs.trans_le (min_le_right _ _)).le
  simp only [pow_one, pow_zero, mul_one] at x
  have z : c * |s| ≤ 1 / 2 := by
    calc _ ≤ (c + 1) * (1 / (2 * (c + 1))) := by gcongr; linarith
      _ = _ := by field_simp
  have w := (abs_le.1 (x.trans z)).1
  have := hΔ p hp
  exact ⟨by linarith, by linarith⟩

/-- Division by `ḡ ≥ 1/2`. -/
theorem div_gb {n m : ℕ} {f g : ℝ → ℝ × ℝ → ℝ} (hf : O n m f) {δ' : ℝ} (d0 : 0 < δ')
    (hg : ∀ s, |s| < δ' → ∀ p ∈ Δ, 1 / 2 ≤ g s p) : O n m fun s p => f s p / g s p := by
  obtain ⟨c, δ, c0, d1, b⟩ := hf
  refine ⟨2 * c, min δ δ', by positivity, lt_min d1 d0, fun s hs p hp => ?_⟩
  have x := b s (hs.trans_le (min_le_left _ _)) p hp
  have y := hg s (hs.trans_le (min_le_right _ _)) p hp
  rw [abs_div, abs_of_pos (by linarith : 0 < g s p), div_le_iff₀ (by linarith)]
  have : 0 ≤ c * (|s| ^ n * dΔ p ^ m) := (abs_nonneg _).trans x
  nlinarith

/-- `a = s² V/(v−y) + O(s⁴)` and `λψ(a)e^{−K}ḡ = ½ s⁴ (V/(v−y))² + O(s⁶)`. -/
theorem o_tR (D : ∀ i, Data (h i) L) (F : Fam h k η M δ) :
    O 6 0 (fun s p => tR (k s p.1) (η s p.1) p.1 p.2 - s ^ 4 * (1 / 2 * (varT h p / (p.2 - p.1)) ^ 2)) := by
  obtain ⟨g2, g4⟩ := o_gb D F
  obtain ⟨δ', d0, hs'⟩ := small_of g2
  have hg : ∀ s, |s| < δ' → ∀ p ∈ Δ, 1 / 2 ≤ gb (k s p.1) (η s p.1) p.1 p.2 := fun s hs p hp => (hs' s hs p hp).2
  have e4 : O 4 1 fun s p => Real.exp (lng k η s p) - 1 - s ^ 2 * G1 h p :=
    (((o_gg F).2.weaken hΔ (n' := 4) (m' := 1) le_rfl (by norm_num)).add (o_lng4 D F)).congr' one_pos
      fun s _ p _ => by ring
  -- `N = g − ḡ`
  have n2 : O 2 2 fun s p => Real.exp (lng k η s p) - gb (k s p.1) (η s p.1) p.1 p.2 :=
    ((o_gg F).1.sub g2).congr' one_pos fun s _ p _ => by ring
  have n4 : O 4 0 fun s p => Real.exp (lng k η s p) - gb (k s p.1) (η s p.1) p.1 p.2
      - s ^ 2 * (varT h p / (p.2 - p.1)) := by
    refine ((e4.sub g4).weaken hΔ (n' := 4) (m' := 0) le_rfl (by norm_num)).congr' one_pos fun s _ p hp => ?_
    rw [← G1_mean D hp.1 hp.2.1 hp.2.2]; ring
  have a2 : O 2 2 fun s p => aR (k s p.1) (η s p.1) p.1 p.2 :=
    (div_gb n2 d0 hg).congr' d0 fun s hs p hp => by
      have := hg s hs p hp
      have hn : gb (k s p.1) (η s p.1) p.1 p.2 ≠ 0 := by linarith
      unfold aR lng; field_simp
  have v0 : O 0 2 fun _ p => varT h p / (p.2 - p.1) := (o_var D).div_of (m := 2) hΔ one_pos one_pos d_div
  have a4 : O 4 0 fun s p => aR (k s p.1) (η s p.1) p.1 p.2 - s ^ 2 * (varT h p / (p.2 - p.1)) := by
    have x := (a2.mul g2).weaken hΔ (n' := 4) (m' := 0) (by norm_num) (by norm_num)
    refine (n4.sub x).congr' d0 fun s hs p hp => ?_
    have := hg s hs p hp
    have hn : gb (k s p.1) (η s p.1) p.1 p.2 ≠ 0 := by linarith
    unfold aR lng; field_simp; ring
  -- `ψ(a)`
  have p6 : O 6 6 fun s p => psi (aR (k s p.1) (η s p.1) p.1 p.2) - aR (k s p.1) (η s p.1) p.1 p.2 ^ 2 / 2 := by
    obtain ⟨c, δ₁, c0, d1, b⟩ := a2
    refine ⟨4 * c ^ 3, min δ₁ (min 1 (1 / (2 * (c + 1)))), by positivity, by positivity, fun s hs p hp => ?_⟩
    have x := b s (hs.trans_le (min_le_left _ _)) p hp
    have s1 : |s| ≤ 1 := (hs.trans_le ((min_le_right _ _).trans (min_le_left _ _))).le
    have s2 : |s| ≤ 1 / (2 * (c + 1)) := (hs.trans_le ((min_le_right _ _).trans (min_le_right _ _))).le
    obtain ⟨q0, q1⟩ := hΔ p hp
    have sm : |aR (k s p.1) (η s p.1) p.1 p.2| ≤ 1 / 2 := x.trans (by
      have : |s| ^ 2 ≤ |s| := by nlinarith [abs_nonneg s]
      calc c * (|s| ^ 2 * dΔ p ^ 2) ≤ (c + 1) * (1 / (2 * (c + 1)) * 1) := by
            gcongr
            · linarith
            · linarith
            · exact pow_le_one₀ q0.le q1
        _ = _ := by field_simp)
    refine (psi_bd sm).trans ?_
    calc _ ≤ 4 * (c * (|s| ^ 2 * dΔ p ^ 2)) ^ 3 := by gcongr
      _ = _ := by ring
  have q6 : O 6 0 fun s p => psi (aR (k s p.1) (η s p.1) p.1 p.2) - s ^ 4 * (1 / 2 * (varT h p / (p.2 - p.1)) ^ 2) := by
    have x : O 2 0 fun s p => aR (k s p.1) (η s p.1) p.1 p.2 + s ^ 2 * (varT h p / (p.2 - p.1)) :=
      (a2.weaken hΔ le_rfl (Nat.zero_le _)).add ((v0.spow 2).weaken hΔ le_rfl (Nat.zero_le _))
    exact ((p6.weaken hΔ le_rfl (Nat.zero_le _)).add ((a4.mul x).smul (1 / 2))).congr' one_pos
      fun s _ p _ => by ring
  have psi4 : O 4 0 fun s p => psi (aR (k s p.1) (η s p.1) p.1 p.2) :=
    ((q6.weaken hΔ (n' := 4) (m' := 0) (by norm_num) le_rfl).add
      ((((v0.mul v0).smul (1 / 2)).spow 4).weaken hΔ (n' := 4) (m' := 0) le_rfl (Nat.zero_le _))).congr' one_pos
      fun s _ p _ => by ring
  -- the factor `λ e^{−K(y,y)} ḡ = 1 + O(s²)`
  have B : O 0 0 fun s p => Real.exp (-k s p.1 p.1) :=
    (((o_diag F).1.weaken hΔ (n' := 0) (m' := 0) (by norm_num) le_rfl).add
      (Ord.flat (S := Δ) (d := dΔ) (m := 0) (f := fun _ => 1) (c := 1) zero_le_one (by simp))).congr' one_pos
      fun s _ p _ => by ring
  have G0 : O 0 0 fun s p => gb (k s p.1) (η s p.1) p.1 p.2 :=
    ((g2.weaken hΔ (n' := 0) (m' := 0) (by norm_num) (by norm_num)).add
      (Ord.flat (S := Δ) (d := dΔ) (m := 0) (f := fun _ => 1) (c := 1) zero_le_one (by simp))).congr' one_pos
      fun s _ p _ => by ring
  have fac : O 2 0 fun s p => lam k s p * Real.exp (-k s p.1 p.1) * gb (k s p.1) (η s p.1) p.1 p.2 - 1 :=
    ((((o_lam F).1.mul B).mul G0).add (((o_diag F).1.mul G0).add (g2.weaken hΔ le_rfl (Nat.zero_le _)))).congr'
      one_pos fun s _ p _ => by ring
  exact (q6.add (psi4.mul fac)).congr' one_pos fun s _ p _ => by simp only [tR, lam]; ring

/-! ## Expansion of `T` for solutions -/

/-- `S` for several fields: `½ ∫₀¹ (Σ P₀(h_i))² (1−y)⁻² dy`. -/
noncomputable def ST (h : ι → ℝ → ℝ) : ℝ := ∫ y in Ioo (0 : ℝ) 1, 1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2

/-- `(g − 1) λ`; it vanishes at the diagonal. -/
noncomputable def lgb (k : ℝ → ℝ → ℝ) (η : ℝ → ι → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  (Real.exp (LL (k p.1) (η p.1) p.1 p.2) - 1) * Real.exp (-k p.1 p.2)

section
variable {k : ℝ → ℝ → ℝ} {η : ℝ → ι → ℝ → ℝ} {Λ : ℝ} (U : Unk k η Λ)
include U

theorem Unk.gc : ContinuousOn (fun p : ℝ × ℝ => Real.exp (LL (k p.1) (η p.1) p.1 p.2)) Upp :=
  Real.continuous_exp.comp_continuousOn U.Lc

theorem Unk.lgb_cont : Continuous (ex0 (lgb k η)) := by
  refine ex0_cont (l := lgb k η) ((U.gc.sub continuousOn_const).mul U.ec.continuousOn)
    (c := 54 * (Fintype.card ι * Λ ^ 2)) fun p hp h1 => ?_
  have C := U.cd p.1
  have a : 0 < p.2 - p.1 := by linarith
  have x := Real.abs_exp_sub_one_le (C.L_one hp.le h1)
  have y := C.L_le hp.le h1
  have z := (exp_bds (C.k1 p.2)).2
  unfold lgb
  rw [abs_mul, abs_of_pos (Real.exp_pos (-k p.1 p.2))]
  calc _ ≤ 2 * (9 * (Fintype.card ι * Λ ^ 2) * (p.2 - p.1) ^ 2) * 3 := by
        gcongr; exact x.trans (by gcongr)
    _ = 54 * (Fintype.card ι * Λ ^ 2) * (p.2 - p.1) * (p.2 - p.1) := by ring
    _ ≤ _ := mul_le_of_le_one_right (by positivity) (by linarith)

theorem Unk.gb_eq {p : ℝ × ℝ} (hp : p.1 < p.2) : gb (k p.1) (η p.1) p.1 p.2
    = (∫ w in p.1..p.2, ex0 (lgb k η) (p.1, w)) / rr (k p.1) p.1 p.2 + 1 := by
  have C := U.cd p.1
  have ii1 : IntervalIntegrable (fun w => ex0 (lgb k η) (p.1, w)) volume p.1 p.2 :=
    (U.lgb_cont.comp (continuous_const.prodMk continuous_id)).intervalIntegrable _ _
  have ii2 := C.lc.intervalIntegrable (μ := volume) p.1 p.2
  have e1 : (∫ w in p.1..p.2, ex0 (lgb k η) (p.1, w)) + rr (k p.1) p.1 p.2
      = ∫ w in p.1..p.2, Real.exp (LL (k p.1) (η p.1) p.1 w) * Real.exp (-k p.1 w) := by
    unfold rr
    rw [← integral_add ii1 ii2]
    refine integral_congr_ae (Eventually.of_forall fun z hz => ?_)
    rw [uIoc_of_le hp.le] at hz
    rw [ex0_eq (lgb k η) (show (p.1, z).1 < (p.1, z).2 from hz.1)]
    simp only [lgb]; ring
  have hr := (C.r_pos hp).ne'
  unfold gb
  rw [← e1]; field_simp

theorem Unk.gbc : ContinuousOn (fun p : ℝ × ℝ => gb (k p.1) (η p.1) p.1 p.2) Upp := by
  have c := prim2 (f := fun y w => ex0 (lgb k η) (y, w)) U.lgb_cont
  have c2 := (c.continuousOn.div U.rc.continuousOn U.rne).add (continuousOn_const (c := (1 : ℝ)))
  exact c2.congr fun p hp => U.gb_eq hp

end

theorem on_line {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F Upp) : ContinuousOn (fun y : ℝ => F (y, 1)) (Ioo 0 1) :=
  hF.comp (by fun_prop : ContinuousOn (fun y : ℝ => (y, (1 : ℝ))) (Ioo 0 1)) fun _ hy => hy.2

theorem Unk.tR_meas {k : ℝ → ℝ → ℝ} {η : ℝ → ι → ℝ → ℝ} {Λ : ℝ} (U : Unk k η Λ) :
    AEStronglyMeasurable (fun y => tR (k y) (η y) y 1) (volume.restrict (Ioo 0 1)) := by
  have e1 := on_line U.ec.continuousOn
  have e2 := diag_cont U.ec
  have e3 := on_line U.gbc
  have e4 := on_line U.gc
  dsimp only at e1 e2 e3 e4
  have e2' : ContinuousOn (fun y : ℝ => Real.exp (-k y y)) (Ioo 0 1) := by
    have := e2.comp (continuous_id.prodMk continuous_id : Continuous fun y : ℝ => (y, y))
    exact this.continuousOn
  have m1 := e1.aemeasurable (μ := volume) measurableSet_Ioo
  have m2 := e2'.aemeasurable (μ := volume) measurableSet_Ioo
  have m3 := e3.aemeasurable (μ := volume) measurableSet_Ioo
  have m4 := e4.aemeasurable (μ := volume) measurableSet_Ioo
  have hpsi : Measurable psi := by unfold psi; fun_prop
  unfold tR aR
  have m := (m1.mul (hpsi.comp_aemeasurable ((m4.div m3).sub_const 1))).mul (m2.mul m3)
  exact m.aestronglyMeasurable

theorem TR_ext (K : ℝ → ℝ → ℝ) (H : ι → ℝ → ℝ → ℝ) : TR K H
    = ∫ y in Ioo (0 : ℝ) 1, tR (ext (K y) y) (fun i => ext (H i y) y) y 1 := by
  unfold TR
  refine setIntegral_congr_fun measurableSet_Ioo fun y hy => ?_
  have x : ∀ z ∈ Icc y 1, ext (K y) y z = K y z := fun z hz => ext_eq _ hz.1 hz.2
  have x' : ∀ i, ∀ z ∈ Icc y 1, ext (H i y) y z = H i y z := fun i z hz => ext_eq _ hz.1 hz.2
  have t : ∀ z ∈ Icc y 1, T2 (K y) (fun i => H i y) y z = T2 (ext (K y) y) (fun i => ext (H i y) y) y z :=
    fun z hz => Finset.sum_congr rfl fun i _ => by
      rw [(AA_congr (k := K y) (η := fun i => H i y) hz.1 (fun w hw => (x w ⟨hw.1, hw.2.trans hz.2⟩).symm)
        (fun i w hw => (x' i w ⟨hw.1, hw.2.trans hz.2⟩).symm)).2 i]
  have r : ∀ z ∈ Icc y 1, rr (K y) y z = rr (ext (K y) y) y z := fun z hz => by
    unfold rr
    refine integral_congr fun w hw => ?_
    rw [uIcc_of_le hz.1] at hw; simp only [x w ⟨hw.1, hw.2.trans hz.2⟩]
  have l : ∀ z ∈ Icc y 1, LL (K y) (fun i => H i y) y z = LL (ext (K y) y) (fun i => ext (H i y) y) y z :=
    fun z hz => by
      unfold LL
      refine integral_congr fun w hw => ?_
      rw [uIcc_of_le hz.1] at hw
      have hw' : w ∈ Icc y 1 := ⟨hw.1, hw.2.trans hz.2⟩
      simp only [x w hw', t w hw', r w hw']
  have o1 : (1 : ℝ) ∈ Icc y 1 := ⟨hy.2.le, le_rfl⟩
  have g : gb (K y) (fun i => H i y) y 1 = gb (ext (K y) y) (fun i => ext (H i y) y) y 1 := by
    have n : ∫ w in y..1, Real.exp (LL (K y) (fun i => H i y) y w) * Real.exp (-K y w)
        = ∫ w in y..1, Real.exp (LL (ext (K y) y) (fun i => ext (H i y) y) y w) * Real.exp (-ext (K y) y w) := by
      refine integral_congr fun w hw => ?_
      rw [uIcc_of_le hy.2.le] at hw
      have w1 := x w hw
      have w2 := l w hw
      rw [w1, w2]
    unfold gb; rw [n, r 1 o1]
  unfold tR aR
  rw [g, l 1 o1, x 1 o1, x y ⟨le_rfl, hy.2.le⟩]

/-- `T = s⁴ S + O(s⁶)`. -/
theorem expansion_T (hL : 0 ≤ L) (D : ∀ i, Data (h i) L) {K : ℝ → ℝ → ℝ → ℝ} {H hv : ℝ → ι → ℝ → ℝ → ℝ}
    {ε : ℝ} (hε : 0 < ε) (sol : ∀ s, |s| < ε → BondiSystem (fun i v => s * h i v) (K s) (H s) (hv s)) :
    (fun s => TR (K s) (H s) - s ^ 4 * ST h) =O[𝓝 0] fun s => s ^ 6 := by
  have F := fam_of_solutions hL D hε sol
  obtain ⟨c, δ, c0, d0, b⟩ := o_tR D F
  have mv : Measurable fun y => 1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2 :=
    ((((Finset.measurable_sum _ fun i _ => meas_P₀ (D i).cont).div
      (measurable_const.sub measurable_id)).pow_const 2).const_mul _)
  obtain ⟨c', δ', c0', d0', b'⟩ := (o_var D).div_of (m := 2) hΔ one_pos one_pos d_div
  have iS : IntegrableOn (fun y => 1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2) (Ioo 0 1) :=
    bdd_int mv (k := 1 / 2 * c' ^ 2) fun y hy => by
      have := b' 0 (by simpa using d0') (y, 1) ⟨hy.1.le, hy.2, le_rfl⟩
      have q := hΔ (y, 1) ⟨hy.1.le, hy.2, le_rfl⟩
      rw [pow_zero, one_mul] at this
      rw [abs_mul, abs_pow, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
      have t : |(∑ i, P₀ (h i) y) / (1 - y)| ≤ c' :=
        this.trans (mul_le_of_le_one_right c0' (pow_le_one₀ q.1.le q.2))
      gcongr
  refine Asymptotics.IsBigO.of_bound c ?_
  filter_upwards [Metric.ball_mem_nhds (0 : ℝ) (lt_min d0 F.δ0)] with s hs
  have hs : |s| < min δ (min ε (sMax ι L)) := by simpa [Real.norm_eq_abs] using mem_ball_zero_iff.1 hs
  have hsF := hs.trans_le (min_le_right _ _)
  have S := sol s (hsF.trans_le (min_le_left _ _))
  have cd := F.cone s hsF
  -- joint continuity of the integrand
  have Kc : Continuous fun p : ℝ × ℝ => K s (clampT p).1 (clampT p).2 :=
    S.K_cont.comp_continuous clampT_cont clampT_mem
  have Hc : ∀ i, Continuous fun p : ℝ × ℝ => H s i (clampT p).1 (clampT p).2 := fun i =>
    (S.H_cont i).comp_continuous clampT_cont clampT_mem
  let k' : ℝ → ℝ → ℝ := fun y w => K s (clampT (y, w)).1 (clampT (y, w)).2
  let η' : ℝ → ι → ℝ → ℝ := fun y i w => H s i (clampT (y, w)).1 (clampT (y, w)).2
  have cl : ∀ y, max 0 (min y 1) ∈ Icc (0 : ℝ) 1 := fun y =>
    ⟨le_max_left _ _, max_le zero_le_one (min_le_right _ _)⟩
  have U : Unk k' η' (2 * (L + 1) * |s|) := ⟨Kc, Hc, fun y => cd _ (cl y).1 (cl y).2⟩
  have ek : ∀ y ∈ Ioo (0 : ℝ) 1, k' y = ext (K s y) y ∧ η' y = fun i => ext (H s i y) y := fun y hy => by
    have : max 0 (min y 1) = y := by rw [min_eq_left hy.2.le, max_eq_right hy.1.le]
    constructor
    · ext z; show K s (clampT (y, z)).1 (clampT (y, z)).2 = _
      unfold clampT ext; dsimp only; rw [this]
    · ext i z; show H s i (clampT (y, z)).1 (clampT (y, z)).2 = _
      unfold clampT ext; dsimp only; rw [this]
  have mT : AEStronglyMeasurable (fun y => tR (ext (K s y) y) (fun i => ext (H s i y) y) y 1)
      (volume.restrict (Ioo 0 1)) := by
    refine U.tR_meas.congr ((ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall fun y hy => ?_))
    obtain ⟨a1, a2⟩ := ek y hy
    dsimp only
    rw [a1, a2]
  have eT := TR_ext (K s) (H s)
  have bd : ∀ y ∈ Ioo (0 : ℝ) 1, |tR (ext (K s y) y) (fun i => ext (H s i y) y) y 1
      - s ^ 4 * (1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2)| ≤ c * ‖s ^ 6‖ := fun y hy => by
    have := b s (hs.trans_le (min_le_left _ _)) (y, 1) ⟨hy.1.le, hy.2, le_rfl⟩
    rw [pow_zero, mul_one] at this
    rw [norm_pow, Real.norm_eq_abs]; exact this
  have iD : IntegrableOn (fun y => tR (ext (K s y) y) (fun i => ext (H s i y) y) y 1
      - s ^ 4 * (1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2)) (Ioo 0 1) :=
    (integrableOn_const (C := c * ‖s ^ 6‖) (by simp)).mono'
      (mT.sub (iS.const_mul (s ^ 4)).aestronglyMeasurable)
      ((ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall fun y hy => bd y hy))
  have iT : IntegrableOn (fun y => tR (ext (K s y) y) (fun i => ext (H s i y) y) y 1) (Ioo 0 1) := by
    refine (iD.add (iS.const_mul (s ^ 4))).congr (Eventually.of_forall fun y => ?_)
    simp only [Pi.add_apply]; ring
  have x1 := MeasureTheory.integral_sub iT (iS.const_mul (s ^ 4))
  rw [MeasureTheory.integral_const_mul] at x1
  unfold ST
  rw [eT, ← x1]
  have := norm_setIntegral_le_of_norm_le_const (μ := volume) (s := Ioo (0 : ℝ) 1)
    (f := fun y => tR (ext (K s y) y) (fun i => ext (H s i y) y) y 1
      - s ^ 4 * (1 / 2 * ((∑ i, P₀ (h i) y) / (1 - y)) ^ 2)) (C := c * ‖s ^ 6‖) (by simp) fun y hy => bd y hy
  simpa using this

/-! ## The margin of `½κ − K − T` -/

/-- Derivative of an analytic function with a known fourth-order expansion. -/
theorem half_kappa {K : ℝ → ℝ} (an : AnalyticAt ℝ K 0) {a b : ℝ}
    (e : (fun s => K s - (s ^ 2 * a + s ^ 4 * b)) =O[𝓝 0] fun s => s ^ 6) :
    (fun s => 1 / 2 * (s * deriv K s) - (s ^ 2 * a + s ^ 4 * (2 * b))) =O[𝓝 0] fun s => s ^ 6 := by
  set R := fun s => K s - (s ^ 2 * a + s ^ 4 * b) with hR
  have p : AnalyticAt ℝ (fun s : ℝ => s ^ 2 * a + s ^ 4 * b) 0 := by fun_prop
  have aR : AnalyticAt ℝ R 0 := an.sub p
  have ord : (6 : ℕ∞) ≤ analyticOrderAt R 0 := by
    by_contra hlt
    have hlt : analyticOrderAt R 0 < 6 := not_le.1 hlt
    obtain ⟨m, hm⟩ := ENat.ne_top_iff_exists.1 (ne_top_of_lt hlt)
    rw [← hm] at hlt
    have m6 : m < 6 := by exact_mod_cast hlt
    obtain ⟨g, ag, g0, hg⟩ := (aR.analyticOrderAt_eq_natCast).1 hm.symm
    obtain ⟨c, hc⟩ := e.bound
    have t1 : Tendsto g (𝓝[≠] 0) (𝓝 (g 0)) := ag.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    have t2 : Tendsto g (𝓝[≠] 0) (𝓝 0) := by
      have z : Tendsto (fun s : ℝ => c * |s| ^ (6 - m)) (𝓝[≠] 0) (𝓝 0) := by
        have : Continuous fun s : ℝ => c * |s| ^ (6 - m) := by fun_prop
        have := (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := {0}ᶜ))
        rwa [abs_zero, zero_pow (by omega), mul_zero] at this
      refine squeeze_zero_norm' ?_ z
      filter_upwards [nhdsWithin_le_nhds hg, nhdsWithin_le_nhds hc, self_mem_nhdsWithin] with s h1 h2 h3
      have hs : 0 < |s| := abs_pos.2 h3
      have h1 : R s = s ^ m * g s := by simpa using h1
      have h2 : |R s| ≤ c * |s| ^ 6 := by simpa [Real.norm_eq_abs, abs_pow] using h2
      rw [h1, abs_mul, abs_pow] at h2
      have p6 : |s| ^ 6 = |s| ^ m * |s| ^ (6 - m) := by rw [← pow_add]; congr 1; omega
      rw [p6] at h2
      rw [Real.norm_eq_abs]
      refine le_of_mul_le_mul_left ?_ (pow_pos hs m)
      calc _ ≤ _ := h2
        _ = _ := by ring
    exact g0 (tendsto_nhds_unique t1 t2)
  obtain ⟨g, ag, hg⟩ := (natCast_le_analyticOrderAt aR (n := 6)).1 ord
  have hg : ∀ᶠ s in 𝓝 (0 : ℝ), R s = s ^ 6 * g s := by simpa using hg
  have bg : g =O[𝓝 0] fun _ => (1 : ℝ) := ag.continuousAt.isBigO_one ℝ
  have bg' : deriv g =O[𝓝 0] fun _ => (1 : ℝ) := ag.deriv.continuousAt.isBigO_one ℝ
  have b6 := Asymptotics.isBigO_refl (fun s : ℝ => s ^ 6) (𝓝 0)
  have bs : (fun s : ℝ => s) =O[𝓝 0] fun _ => (1 : ℝ) := continuousAt_id.isBigO_one ℝ
  have main : (fun s => s ^ 6 * (3 * g s) + s ^ 6 * (1 / 2 * (s * deriv g s))) =O[𝓝 0] fun s : ℝ => s ^ 6 := by
    have a1 := b6.mul (bg.const_mul_left 3)
    have a2 := b6.mul ((bs.mul bg').const_mul_left (1 / 2))
    simp only [mul_one] at a1 a2
    exact a1.add a2
  refine main.congr' ?_ (EventuallyEq.refl _ _)
  have hg2 := hg.eventually_nhds
  filter_upwards [hg2, ag.eventually_analyticAt, an.eventually_analyticAt] with s h1 h2 h3
  have dR : deriv R s = 6 * s ^ 5 * g s + s ^ 6 * deriv g s := by
    rw [EventuallyEq.deriv_eq (f := fun s => s ^ 6 * g s) h1]
    exact (((hasDerivAt_pow 6 s).fun_mul h2.differentiableAt.hasDerivAt).congr_deriv (by push_cast; ring)).deriv
  have dR' : deriv R s = deriv K s - (2 * s * a + 4 * s ^ 3 * b) := by
    have q : HasDerivAt (fun s : ℝ => s ^ 2 * a + s ^ 4 * b) (2 * s * a + 4 * s ^ 3 * b) s :=
      (((hasDerivAt_pow 2 s).mul_const a).fun_add ((hasDerivAt_pow 4 s).mul_const b)).congr_deriv (by push_cast; ring)
    exact (h3.differentiableAt.hasDerivAt.fun_sub q).deriv
  have x : deriv K s = 6 * s ^ 5 * g s + s ^ 6 * deriv g s + (2 * s * a + 4 * s ^ 3 * b) := by linarith
  rw [x]; ring

/-- `∫₀¹ P₀(u)² (1−u)⁻² du = ∫ E²`, also for two functions. -/
theorem EEdata_eq {f g : ℝ → ℝ} (Df : Data f L) (Dg : Data g L) :
    IntegrableOn (fun u => P₀ f u * P₀ g u / (1 - u) ^ 2) (Ioo 0 1) ∧
    ∫ u in Ioo (0 : ℝ) 1, P₀ f u * P₀ g u / (1 - u) ^ 2 = TwoField.EE₂ (toG f) (toG g) := by
  have im : (fun s : ℝ => 1 - (1 + s)⁻¹) '' Ioi 0 = Ioo 0 1 := by
    have := label_image one_pos (t := 0) le_rfl
    simpa using this
  constructor
  · refine bdd_int (f := fun u => P₀ f u * P₀ g u / (1 - u) ^ 2) (k := L ^ 2 * L ^ 2)
      (((meas_P₀ Df.cont).mul (meas_P₀ Dg.cont)).div ((measurable_const.sub measurable_id).pow_const 2))
      fun u hu => ?_
    have p : 0 < 1 - u := by linarith [hu.2]
    have q : 1 - u ≤ 1 := by linarith [hu.1]
    rw [abs_div, abs_mul, abs_of_pos (by positivity : 0 < (1 - u) ^ 2), div_le_iff₀ (by positivity)]
    calc _ ≤ (L ^ 2 * (1 - u) ^ 3) * (L ^ 2 * (1 - u) ^ 3) :=
          mul_le_mul (Df.P₀_le hu.1.le hu.2) (Dg.P₀_le hu.1.le hu.2) (abs_nonneg _) (by positivity)
      _ = L ^ 2 * L ^ 2 * (1 - u) ^ 2 * (1 - u) ^ 4 := by ring
      _ ≤ _ := mul_le_of_le_one_right (by positivity) (pow_le_one₀ p.le q)
  · unfold TwoField.EE₂
    rw [← im, cv measurableSet_Ioi Ioi_subset_Ici_self one_pos,
      sum_cones (fun a => E (cone (toG f) a) * E (cone (toG g) a))]
    refine setIntegral_congr_fun measurableSet_Ioi fun s hs => ?_
    have hs : 0 < s := hs
    have h1 : 1 < 1 + s := by linarith
    have h2 : 1 + s ≠ 0 := by linarith
    rw [E_eq_P₀ Df h1, E_eq_P₀ Dg h1, show 1 - (1 - (1 + s)⁻¹) = (1 + s)⁻¹ by ring]; field_simp

/-- **RAYMEAN.md Theorem 1 for solutions**, one field. `K(1,1)` must be real-analytic in `s` at `s = 0`
(ANALYTIC.md Theorem 1; hypothesis `an`). Then `½κ − K − T = s⁴ A + O(s⁶)` with
`A ≥ (13/20) K₂² + (157/519) ∫E²`. -/
theorem raymean_solutions {h : ℝ → ℝ} (hh : ContDiff ℝ 1 h) {K H hv r th : ℝ → ℝ → ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSolution (fun v => s * h v) (K s) (H s) (hv s) (r s) (th s))
    (an : AnalyticAt ℝ (fun s => K s 1 1) 0) :
    ∃ A, 13 / 20 * K2data h ^ 2 + 157 / 519 * EE (toG h) ≤ A ∧
      (fun s => 1 / 2 * (s * deriv (fun s => K s 1 1) s) - K s 1 1 - TR (K s) (fun _ : Unit => H s) - s ^ 4 * A)
        =O[𝓝 0] fun s => s ^ 6 := by
  obtain ⟨L, D⟩ := Data.of_contDiff hh
  have eK := expansion hh hε sol
  have eT := expansion_T (h := fun _ : Unit => h) D.L_nonneg (fun _ => D) hε fun s hs => (sol s hs).system
  have eS : ST (fun _ : Unit => h) = EE (toG h) / 2 := by
    have := (EEdata_eq D D).2
    have x : EE (toG h) = TwoField.EE₂ (toG h) (toG h) := by unfold EE TwoField.EE₂; congr 1; ext a; ring
    rw [x, ← this, ← MeasureTheory.integral_div]
    unfold ST
    congr 1; ext y; simp only [Finset.univ_unique, Finset.sum_singleton]; rw [div_pow]; ring
  refine ⟨K₄ h - EE (toG h) / 2, ?_, ?_⟩
  · have := raymean_theorem_1 D.admissible
    rw [← reduction D, ← K2data_eq D] at this; linarith
  · have k := half_kappa an eK
    refine ((k.sub eK).sub eT).congr_left fun s => ?_
    rw [eS]; ring

/-- **RAYMEAN.md 3.7 for solutions**, two fields with data `s·(αf, βg)`: the `α²β²` part of the coefficient
of `½κ − K − T` is `E₁ + K₂(f)K₂(g) − ∫E_f E_g ≥ (31/30) K₂(f)K₂(g)`. -/
theorem raymean_two_solutions {f g : ℝ → ℝ} (Df : Data f L) (Dg : Data g L) (α β : ℝ)
    {K : ℝ → ℝ → ℝ → ℝ} {H hv : ℝ → Fin 2 → ℝ → ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (sol : ∀ s, |s| < ε → BondiSystem (fun i v => s * pair f g α β i v) (K s) (H s) (hv s))
    (an : AnalyticAt ℝ (fun s => K s 1 1) 0) :
    ∃ A, 31 / 30 * (K2data f * K2data g) ≤ A ∧
      (fun s => 1 / 2 * (s * deriv (fun s => K s 1 1) s) - K s 1 1 - TR (K s) (H s)
        - s ^ 4 * (α ^ 4 * (K₄ f - EE (toG f) / 2) + α ^ 2 * β ^ 2 * A + β ^ 4 * (K₄ g - EE (toG g) / 2)))
        =O[𝓝 0] fun s => s ^ 6 := by
  have D := pair_data Df Dg α β
  have hL : 0 ≤ (|α| + |β|) * L := by have := Df.L_nonneg; positivity
  have eK := expansion_system hL D hε sol
  have eT := expansion_T hL D hε sol
  obtain ⟨p2, p4⟩ := pair_K4 Df Dg α β
  obtain ⟨i1, x1⟩ := EEdata_eq Df Df
  obtain ⟨i2, x2⟩ := EEdata_eq Dg Dg
  obtain ⟨i3, x3⟩ := EEdata_eq Df Dg
  have sq : ∀ g : ℝ → ℝ, EE g = TwoField.EE₂ g g := fun g => by
    unfold EE TwoField.EE₂; congr 1; ext a; ring
  have eS : ST (pair f g α β) = α ^ 4 * (EE (toG f) / 2) + α ^ 2 * β ^ 2 * TwoField.EE₂ (toG f) (toG g)
      + β ^ 4 * (EE (toG g) / 2) := by
    have e : ∀ y, 1 / 2 * ((∑ i, P₀ (pair f g α β i) y) / (1 - y)) ^ 2
        = α ^ 4 / 2 * (P₀ f y * P₀ f y / (1 - y) ^ 2) + α ^ 2 * β ^ 2 * (P₀ f y * P₀ g y / (1 - y) ^ 2)
          + β ^ 4 / 2 * (P₀ g y * P₀ g y / (1 - y) ^ 2) := fun y => by
      simp only [Fin.sum_univ_two, pair, Matrix.cons_val_zero, Matrix.cons_val_one, scale_P₀]; rw [div_pow]; ring
    unfold ST
    simp only [e]
    have q1 := MeasureTheory.integral_add ((i1.const_mul (α ^ 4 / 2)).add (i3.const_mul (α ^ 2 * β ^ 2)))
      (i2.const_mul (β ^ 4 / 2))
    have q2 := MeasureTheory.integral_add (i1.const_mul (α ^ 4 / 2)) (i3.const_mul (α ^ 2 * β ^ 2))
    simp only [Pi.add_apply] at q1
    rw [q1, q2, MeasureTheory.integral_const_mul,
      MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, x1, x2, x3, sq, sq]
    ring
  refine ⟨TwoField.E₁ (toG f) (toG g) + K2data f * K2data g - TwoField.EE₂ (toG f) (toG g), ?_, ?_⟩
  · have := TwoField.raymean_two_fields Df.admissible Dg.admissible
    rwa [← K2data_eq Df, ← K2data_eq Dg] at this
  · have k := half_kappa an eK
    refine ((k.sub eK).sub eT).congr_left fun s => ?_
    rw [eS, p4, p2, ← reduction Df, ← reduction Dg]; ring

#print axioms raymean_solutions
#print axioms raymean_two_solutions

end Certificates
