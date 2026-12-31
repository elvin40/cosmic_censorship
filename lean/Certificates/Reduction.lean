import Certificates.Dictionary

/-! # `K₄ − K₂²/2 = W₄` (W4_PROOF.md 2.3 and 2.4)

Method: exchange of integrals on the triangle `0 < u < y < 1`, then the change of variables of
`Dictionary.lean`, then `cone_swap` on each cone. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-! ## Measurability and bounds -/

/-- Integrals with parameters are measurable. -/
theorem meas_param {X : Type*} [MeasurableSpace X] {φ : X → ℝ → ℝ} {a b : X → ℝ}
    (hφ : Measurable fun p : X × ℝ => φ p.1 p.2) (ha : Measurable a) (hb : Measurable b) :
    Measurable fun x => ∫ t in a x..b x, φ x t := by
  have key : ∀ {a b : X → ℝ}, Measurable a → Measurable b →
      Measurable fun x => ∫ t in Ioc (a x) (b x), φ x t := fun {a b} ha hb => by
    have hS : MeasurableSet {p : X × ℝ | p.2 ∈ Ioc (a p.1) (b p.1)} :=
      (measurableSet_lt (ha.comp measurable_fst) measurable_snd).inter
        (measurableSet_le measurable_snd (hb.comp measurable_fst))
    have m := ((hφ.indicator hS).stronglyMeasurable.integral_prod_right' (ν := volume)).measurable
    have e : (fun x => ∫ t in Ioc (a x) (b x), φ x t) = fun x => ∫ t,
        {p : X × ℝ | p.2 ∈ Ioc (a p.1) (b p.1)}.indicator (fun p => φ p.1 p.2) (x, t) := by
      ext x; rw [← MeasureTheory.integral_indicator measurableSet_Ioc]; rfl
    rw [e]; exact m
  exact (key ha hb).sub (key hb ha)

theorem meas_mean {h : ℝ → ℝ} (hc : Continuous h) {X : Type*} [MeasurableSpace X] {a b : X → ℝ}
    (ha : Measurable a) (hb : Measurable b) : Measurable fun x => mean h (a x) (b x) :=
  (meas_param (φ := fun _ t => h t) (hc.measurable.comp measurable_snd) ha hb).div (hb.sub ha)

theorem meas_q {h : ℝ → ℝ} (hc : Continuous h) {X : Type*} [MeasurableSpace X] {a b : X → ℝ}
    (ha : Measurable a) (hb : Measurable b) : Measurable fun x => q h (a x) (b x) :=
  (meas_param (φ := fun x t => (h t - mean h (a x) (b x)) ^ 2)
    (((hc.measurable.comp measurable_snd).sub
      (meas_mean hc (ha.comp measurable_fst) (hb.comp measurable_fst))).pow_const 2) ha hb).div
    ((hb.sub ha).pow_const 2)

theorem meas_P₀ {h : ℝ → ℝ} (hc : Continuous h) : Measurable (P₀ h) :=
  meas_param (φ := fun u t => (h t - mean h u 1) ^ 2)
    (((hc.measurable.comp measurable_snd).sub
      (meas_mean hc measurable_fst measurable_const)).pow_const 2) measurable_id measurable_const

variable {h : ℝ → ℝ} {L : ℝ}

theorem Data.L_nonneg (H : Data h L) : 0 ≤ L := H.admissible.C_nonneg

theorem Data.dev (H : Data h L) {u w t : ℝ} (hu : 0 ≤ u) (huw : u < w) (hw : w ≤ 1) (ht : t ∈ Icc u w) :
    |h t - mean h u w| ≤ L * (w - u) := by
  have hL := H.L_nonneg
  have hp : 0 < w - u := by linarith
  have e : h t - mean h u w = (∫ τ in u..w, (h t - h τ)) / (w - u) := by
    rw [integral_sub (by simp) (H.cont.intervalIntegrable _ _)]
    unfold mean; simp; field_simp
  rw [e, abs_div, abs_of_pos hp, div_le_iff₀ hp]
  have := norm_integral_le_of_norm_le_const (a := u) (b := w) (C := L * (w - u))
    (f := fun τ => h t - h τ) fun τ hτ => by
      rw [uIoc_of_le huw.le] at hτ
      refine (H.lip t ⟨by linarith [ht.1], by linarith [ht.2]⟩ τ ⟨by linarith [hτ.1], by linarith [hτ.2]⟩).trans ?_
      gcongr
      rw [abs_le]; constructor <;> linarith [ht.1, ht.2, hτ.1, hτ.2]
  rwa [abs_of_pos hp] at this

theorem Data.var_le (H : Data h L) {u w : ℝ} (hu : 0 ≤ u) (huw : u < w) (hw : w ≤ 1) :
    |∫ t in u..w, (h t - mean h u w) ^ 2| ≤ L ^ 2 * (w - u) ^ 3 := by
  have hp : 0 < w - u := by linarith
  have := norm_integral_le_of_norm_le_const (a := u) (b := w) (C := (L * (w - u)) ^ 2)
    (f := fun t => (h t - mean h u w) ^ 2) fun t ht => by
      rw [uIoc_of_le huw.le] at ht
      rw [norm_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (H.dev hu huw hw ⟨ht.1.le, ht.2⟩) 2
  rw [abs_of_pos hp] at this
  exact this.trans_eq (by ring)

theorem Data.q_le (H : Data h L) {u w : ℝ} (hu : 0 ≤ u) (huw : u < w) (hw : w ≤ 1) :
    |q h u w| ≤ L ^ 2 * (w - u) := by
  have hp : 0 < w - u := by linarith
  unfold q
  rw [abs_div, abs_of_pos (by positivity : 0 < (w - u) ^ 2), div_le_iff₀ (by positivity)]
  exact (H.var_le hu huw hw).trans_eq (by ring)

theorem Data.q_le' (H : Data h L) {u w : ℝ} (hu : 0 ≤ u) (huw : u < w) (hw : w ≤ 1) :
    |q h u w| ≤ L ^ 2 := (H.q_le hu huw hw).trans (mul_le_of_le_one_right (sq_nonneg _) (by linarith))

theorem Data.P₀_le (H : Data h L) {u : ℝ} (hu : 0 ≤ u) (h1 : u < 1) : |P₀ h u| ≤ L ^ 2 * (1 - u) ^ 3 :=
  H.var_le hu h1 le_rfl

/-! ## Exchange of integrals -/

/-- Exchange of the order for a bounded measurable function on a subset of the unit square. -/
theorem swap {S : Set (ℝ × ℝ)} (hS : MeasurableSet S) (sub : S ⊆ Ioo 0 1 ×ˢ Ioo 0 1) {f : ℝ × ℝ → ℝ}
    (hf : Measurable f) {k : ℝ} (hb : ∀ p ∈ S, |f p| ≤ k) :
    Integrable (S.indicator f) (volume.prod volume) ∧
    ∫ y, ∫ u, S.indicator f (u, y) = ∫ u, ∫ y, S.indicator f (u, y) := by
  have fin : (volume.prod volume : Measure (ℝ × ℝ)) S < ⊤ := by
    refine (measure_mono sub).trans_lt ?_
    rw [Measure.prod_prod]; simp
  have i : Integrable (S.indicator f) (volume.prod volume) := by
    rw [integrable_indicator_iff hS]
    exact (integrableOn_const (C := k) fin.ne).mono' hf.aestronglyMeasurable
      ((ae_restrict_iff' hS).2 (Eventually.of_forall hb))
  exact ⟨i, (integral_integral_swap (f := fun u y => S.indicator f (u, y)) i).symm⟩

/-- The triangle. -/
theorem swap_tri {f : ℝ × ℝ → ℝ} (hf : Measurable f) {k : ℝ}
    (hb : ∀ u y, 0 < u → u < y → y < 1 → |f (u, y)| ≤ k) :
    IntegrableOn (fun y => ∫ u in Ioo 0 y, f (u, y)) (Ioo 0 1) ∧
    ∫ y in Ioo (0 : ℝ) 1, ∫ u in Ioo 0 y, f (u, y) = ∫ u in Ioo (0 : ℝ) 1, ∫ y in Ioo u 1, f (u, y) := by
  let S : Set (ℝ × ℝ) := {p | 0 < p.1 ∧ p.1 < p.2 ∧ p.2 < 1}
  have s1 : MeasurableSet {p : ℝ × ℝ | 0 < p.1} := measurableSet_lt measurable_const measurable_fst
  have s2 : MeasurableSet {p : ℝ × ℝ | p.1 < p.2} := measurableSet_lt measurable_fst measurable_snd
  have s3 : MeasurableSet {p : ℝ × ℝ | p.2 < 1} := measurableSet_lt measurable_snd measurable_const
  have hS : MeasurableSet S := s1.inter (s2.inter s3)
  obtain ⟨i, e⟩ := swap hS (fun p hp => ⟨⟨hp.1, hp.2.1.trans hp.2.2⟩, ⟨hp.1.trans hp.2.1, hp.2.2⟩⟩) hf
    (fun p hp => hb p.1 p.2 hp.1 hp.2.1 hp.2.2)
  have a1 : ∀ y, ∫ u, S.indicator f (u, y) = (Ioo (0 : ℝ) 1).indicator (fun y => ∫ u in Ioo 0 y, f (u, y)) y :=
    fun y => by
      by_cases hy : y ∈ Ioo (0 : ℝ) 1
      · rw [indicator_of_mem hy, ← MeasureTheory.integral_indicator measurableSet_Ioo]
        congr 1; ext u
        by_cases hu : u ∈ Ioo 0 y
        · rw [indicator_of_mem hu, indicator_of_mem (show (u, y) ∈ S from ⟨hu.1, hu.2, hy.2⟩)]
        · rw [indicator_of_notMem hu, indicator_of_notMem (show (u, y) ∉ S from fun hs => hu ⟨hs.1, hs.2.1⟩)]
      · rw [indicator_of_notMem hy]
        rw [integral_eq_zero_of_ae]
        exact Eventually.of_forall fun u => indicator_of_notMem (show (u, y) ∉ S from fun hs => hy ⟨hs.1.trans hs.2.1, hs.2.2⟩) _
  have a2 : ∀ u, ∫ y, S.indicator f (u, y) = (Ioo (0 : ℝ) 1).indicator (fun u => ∫ y in Ioo u 1, f (u, y)) u :=
    fun u => by
      by_cases hu : u ∈ Ioo (0 : ℝ) 1
      · rw [indicator_of_mem hu, ← MeasureTheory.integral_indicator measurableSet_Ioo]
        congr 1; ext y
        by_cases hy : y ∈ Ioo u 1
        · rw [indicator_of_mem hy, indicator_of_mem (show (u, y) ∈ S from ⟨hu.1, hy.1, hy.2⟩)]
        · rw [indicator_of_notMem hy, indicator_of_notMem (show (u, y) ∉ S from fun hs => hy ⟨hs.2.1, hs.2.2⟩)]
      · rw [indicator_of_notMem hu]
        rw [integral_eq_zero_of_ae]
        exact Eventually.of_forall fun y => indicator_of_notMem (show (u, y) ∉ S from fun hs => hu ⟨hs.1, hs.2.1.trans hs.2.2⟩) _
  constructor
  · have := i.integral_prod_right
    rw [← integrable_indicator_iff measurableSet_Ioo]
    exact this.congr (Eventually.of_forall a1)
  · simp only [a1, a2] at e
    rwa [MeasureTheory.integral_indicator measurableSet_Ioo, MeasureTheory.integral_indicator measurableSet_Ioo] at e

/-- The rectangle `(0,y) × (y,1)`. -/
theorem swap_rect {f : ℝ × ℝ → ℝ} (hf : Measurable f) {k y : ℝ} (_h0 : 0 < y) (_h1 : y < 1)
    (hb : ∀ u z, 0 < u → u < y → y < z → z < 1 → |f (u, z)| ≤ k) :
    IntegrableOn (fun u => ∫ z in Ioo y 1, f (u, z)) (Ioo 0 y) ∧
    IntegrableOn (fun z => ∫ u in Ioo 0 y, f (u, z)) (Ioo y 1) ∧
    ∫ z in Ioo y 1, ∫ u in Ioo 0 y, f (u, z) = ∫ u in Ioo 0 y, ∫ z in Ioo y 1, f (u, z) := by
  have i : Integrable (fun p => f p) ((volume.restrict (Ioo 0 y)).prod (volume.restrict (Ioo y 1))) := by
    rw [Measure.prod_restrict]
    refine (integrableOn_const (C := k) ?_).mono' hf.aestronglyMeasurable
      ((ae_restrict_iff' (measurableSet_Ioo.prod measurableSet_Ioo)).2
        (Eventually.of_forall fun p hp => hb p.1 p.2 hp.1.1 hp.1.2 hp.2.1 hp.2.2))
    rw [Measure.prod_prod]
    exact (ENNReal.mul_lt_top (by simp) (by simp)).ne
  exact ⟨i.integral_prod_left, i.integral_prod_right, (integral_integral_swap (f := fun u z => f (u, z)) i).symm⟩

/-- Bounded measurable functions are integrable on intervals. -/
theorem bdd_int {f : ℝ → ℝ} (hf : Measurable f) {a b k : ℝ} (hb : ∀ x ∈ Ioo a b, |f x| ≤ k) :
    IntegrableOn f (Ioo a b) :=
  (integrableOn_const (C := k) (by simp)).mono' hf.aestronglyMeasurable
    ((ae_restrict_iff' measurableSet_Ioo).2 (Eventually.of_forall hb))

theorem to_Ioo {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) : ∫ t in a..b, f t = ∫ t in Ioo a b, f t := by
  rw [integral_of_le hab, integral_Ioc_eq_integral_Ioo]

/-! ## The integrand sorted by source label `u`

`f` is the field that acts as the source, `h` the field that responds. One field is the case `f = h`. -/

/-- Third-order part of `h` caused by the source `f`. -/
noncomputable def h3P (f h : ℝ → ℝ) (y w : ℝ) : ℝ := ∫ u in (0 : ℝ)..y, q f u w * (h w - mean h u w)

/-- The integrand of `K₄` with source `f` and response `h`. -/
noncomputable def kP (f h : ℝ → ℝ) (y : ℝ) : ℝ := (1 - y)⁻¹ ^ 2 *
  (-k₂ f y y * P₀ h y + 2 * P₀ h y / (1 - y) * (∫ z in y..1, k₂ f y z)
    + (∫ z in y..1, (2 * (h z - mean h y 1) * h3P f h y z - (h z - mean h y 1) ^ 2 * k₂ f y z))
    + ∫ z in y..1, (h z - mean h y z) ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y))

/-- Fourth-order coefficient for the ordered pair (source, response). -/
noncomputable def K4P (f h : ℝ → ℝ) : ℝ := ∫ y in Ioo (0 : ℝ) 1, kP f h y

theorem K4P_self (h : ℝ → ℝ) : K4P h h = K₄ h := rfl

variable {f : ℝ → ℝ}

/-- Contribution of the source `u` to the cone `y`. -/
noncomputable def F (f h : ℝ → ℝ) (u y : ℝ) : ℝ := (1 - y)⁻¹ ^ 2 * (-(q f u y * P₀ h y)
  + 2 * P₀ h y / (1 - y) * (∫ z in y..1, q f u z)
  + ∫ z in y..1, q f u z * ((h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2))

/-- The part with one cone only. -/
noncomputable def T1 (f h : ℝ → ℝ) (y : ℝ) : ℝ := (1 - y)⁻¹ ^ 2 *
  ∫ z in y..1, (h z - mean h y z) ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y)

theorem Data.bracket_le (H : Data h L) {u y z : ℝ} (hu : 0 ≤ u) (huy : u < y) (hyz : y < z) (hz : z ≤ 1) :
    |(h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2| ≤ 3 * L ^ 2 * (1 - y) := by
  have hL := H.L_nonneg
  have a1 := H.dev (t := z) hu (huy.trans hyz) hz ⟨by linarith, le_rfl⟩
  have a2 := H.dev (u := y) (w := 1) (t := z) (by linarith) (by linarith) le_rfl ⟨hyz.le, hz⟩
  have a1' : |h z - mean h u z| ≤ L := a1.trans (mul_le_of_le_one_right hL (by linarith))
  have a2' : |h z - mean h y 1| ≤ L := a2.trans (mul_le_of_le_one_right hL (by linarith))
  have e : (h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2
      = (h z - mean h y 1) * (2 * (h z - mean h u z) - (h z - mean h y 1)) := by ring
  rw [e, abs_mul]
  have a3 : |2 * (h z - mean h u z) - (h z - mean h y 1)| ≤ 3 * L := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_two]; linarith
  have hR : 0 ≤ 1 - y := by linarith
  calc _ ≤ (L * (1 - y)) * (3 * L) := by gcongr
    _ = _ := by ring

theorem Data.F_le (Hf : Data f L) (H : Data h L) {u y : ℝ} (hu : 0 ≤ u) (huy : u < y) (hy : y < 1) :
    |F f h u y| ≤ 6 * L ^ 4 := by
  have hL := H.L_nonneg
  have hR : 0 < 1 - y := by linarith
  have hR1 : 1 - y ≤ 1 := by linarith
  have hP := H.P₀_le (hu.trans huy.le) hy
  have hq := Hf.q_le' hu huy hy.le
  have b1 : |q f u y * P₀ h y| ≤ L ^ 4 * (1 - y) ^ 2 := by
    rw [abs_mul]
    calc _ ≤ L ^ 2 * (L ^ 2 * (1 - y) ^ 3) := by gcongr
      _ = L ^ 4 * ((1 - y) ^ 2 * (1 - y)) := by ring
      _ ≤ L ^ 4 * ((1 - y) ^ 2 * 1) := by gcongr
      _ = _ := by ring
  have b2 : |∫ z in y..1, q f u z| ≤ L ^ 2 * (1 - y) := by
    have := norm_integral_le_of_norm_le_const (a := y) (b := 1) (C := L ^ 2) (f := fun z => q f u z)
      fun z hz => by rw [uIoc_of_le hy.le] at hz; exact Hf.q_le' hu (huy.trans hz.1) hz.2
    rwa [abs_of_pos hR] at this
  have b2' : |2 * P₀ h y / (1 - y) * (∫ z in y..1, q f u z)| ≤ 2 * L ^ 4 * (1 - y) ^ 2 := by
    rw [abs_mul, abs_div, abs_mul, abs_two, abs_of_pos hR]
    calc _ ≤ 2 * (L ^ 2 * (1 - y) ^ 3) / (1 - y) * (L ^ 2 * (1 - y)) := by gcongr
      _ = 2 * L ^ 4 * ((1 - y) ^ 2 * (1 - y)) := by field_simp
      _ ≤ 2 * L ^ 4 * ((1 - y) ^ 2 * 1) := by gcongr
      _ = _ := by ring
  have b3 : |∫ z in y..1, q f u z * ((h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2)|
      ≤ 3 * L ^ 4 * (1 - y) ^ 2 := by
    have := norm_integral_le_of_norm_le_const (a := y) (b := 1) (C := L ^ 2 * (3 * L ^ 2 * (1 - y)))
      (f := fun z => q f u z * ((h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2))
      fun z hz => by
        rw [uIoc_of_le hy.le] at hz
        rw [norm_mul]
        exact mul_le_mul (Hf.q_le' hu (huy.trans hz.1) hz.2) (H.bracket_le hu huy hz.1 hz.2)
          (abs_nonneg _) (by positivity)
    rw [abs_of_pos hR] at this
    exact this.trans_eq (by ring)
  unfold F
  rw [abs_mul, abs_of_pos (by positivity), inv_pow, inv_mul_le_iff₀ (by positivity)]
  rw [← abs_neg] at b1
  have b12 := (abs_add_le _ _).trans (add_le_add b1 b2')
  exact ((abs_add_le _ _).trans (add_le_add b12 b3)).trans_eq (by ring)

theorem meas_combine {f₁ f₂ f₃ f₄ : ℝ × ℝ → ℝ} (h1 : Measurable f₁) (h2 : Measurable f₂)
    (h3 : Measurable f₃) (h4 : Measurable f₄) : Measurable fun p : ℝ × ℝ =>
      (1 - p.2)⁻¹ ^ 2 * (-(f₁ p * f₂ p) + 2 * f₂ p / (1 - p.2) * f₃ p + f₄ p) := by fun_prop

theorem meas_combine' {X : Type*} [MeasurableSpace X] {f₁ f₂ f₃ f₄ : X → ℝ} (h1 : Measurable f₁)
    (h2 : Measurable f₂) (h3 : Measurable f₃) (h4 : Measurable f₄) :
    Measurable fun p => f₁ p * ((f₂ p - f₃ p) ^ 2 - (f₃ p - f₄ p) ^ 2) := by fun_prop

theorem meas_F2 (hc : Continuous h) : Measurable fun p : ℝ × ℝ => ∫ z in p.2..1, q h p.1 z := by
  have m3 : Measurable fun p : (ℝ × ℝ) × ℝ => q h p.1.1 p.2 :=
    meas_q (a := fun p : (ℝ × ℝ) × ℝ => p.1.1) (b := fun p => p.2) hc
      (measurable_fst.comp measurable_fst) measurable_snd
  exact meas_param (X := ℝ × ℝ) (φ := fun p z => q h p.1 z) (a := fun p => p.2) (b := fun _ => 1) m3 measurable_snd
    measurable_const

theorem meas_F3 (hf : Continuous f) (hc : Continuous h) : Measurable fun p : ℝ × ℝ => ∫ z in p.2..1,
    q f p.1 z * ((h z - mean h p.1 z) ^ 2 - (mean h p.1 z - mean h p.2 1) ^ 2) := by
  have u' : Measurable fun p : (ℝ × ℝ) × ℝ => p.1.1 := measurable_fst.comp measurable_fst
  have y' : Measurable fun p : (ℝ × ℝ) × ℝ => p.1.2 := measurable_snd.comp measurable_fst
  have z' : Measurable fun p : (ℝ × ℝ) × ℝ => p.2 := measurable_snd
  have mz : Measurable fun p : (ℝ × ℝ) × ℝ => h p.2 := hc.measurable.comp z'
  have m1 : Measurable fun p : (ℝ × ℝ) × ℝ => mean h p.1.1 p.2 :=
    meas_mean (a := fun p : (ℝ × ℝ) × ℝ => p.1.1) (b := fun p => p.2) hc u' z'
  have m2 : Measurable fun p : (ℝ × ℝ) × ℝ => mean h p.1.2 1 :=
    meas_mean (a := fun p : (ℝ × ℝ) × ℝ => p.1.2) (b := fun _ => 1) hc y' measurable_const
  have m3 : Measurable fun p : (ℝ × ℝ) × ℝ => q f p.1.1 p.2 :=
    meas_q (a := fun p : (ℝ × ℝ) × ℝ => p.1.1) (b := fun p => p.2) hf u' z'
  exact meas_param (X := ℝ × ℝ) (φ := fun p z => q f p.1 z * ((h z - mean h p.1 z) ^ 2 - (mean h p.1 z - mean h p.2 1) ^ 2))
    (a := fun p => p.2) (b := fun _ => 1) (meas_combine' m3 mz m1 m2) measurable_snd measurable_const

theorem meas_F (hf : Continuous f) (hc : Continuous h) : Measurable fun p : ℝ × ℝ => F f h p.1 p.2 := by
  have p1 : Measurable fun p : ℝ × ℝ => q f p.1 p.2 := meas_q hf measurable_fst measurable_snd
  have hP : Measurable fun p : ℝ × ℝ => P₀ h p.2 := (meas_P₀ hc).comp measurable_snd
  exact meas_combine p1 hP (meas_F2 hf) (meas_F3 hf hc)

theorem Data.T1_le (Hf : Data f L) (H : Data h L) {y : ℝ} (h0 : 0 ≤ y) (hy : y < 1) : |T1 f h y| ≤ L ^ 4 := by
  have hL := H.L_nonneg
  have hR : 0 < 1 - y := by linarith
  have inner : ∀ z, y < z → z ≤ 1 →
      |∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y)| ≤ L ^ 2 * (z - y) := fun z hz h1 => by
    have := norm_integral_le_of_norm_le_const (a := y) (b := z) (C := L ^ 2)
      (f := fun z' => (f z' - mean f y z') ^ 2 / (z' - y)) fun z' hz' => by
        rw [uIoc_of_le hz.le] at hz'
        have hp : 0 < z' - y := by linarith [hz'.1]
        have hz1 : z' ≤ 1 := hz'.2.trans h1
        have := Hf.dev h0 hz'.1 hz1 ⟨hz'.1.le, le_rfl⟩
        rw [Real.norm_eq_abs, abs_div, abs_pow, abs_of_pos hp, div_le_iff₀ hp]
        calc _ ≤ (L * (z' - y)) ^ 2 := by gcongr
          _ = L ^ 2 * ((z' - y) * (z' - y)) := by ring
          _ ≤ L ^ 2 * (1 * (z' - y)) := by gcongr; linarith
          _ = _ := by ring
    rwa [abs_of_pos (by linarith : 0 < z - y)] at this
  have := norm_integral_le_of_norm_le_const (a := y) (b := 1) (C := (L * (1 - y)) ^ 2 * L ^ 2)
    (f := fun z => (h z - mean h y z) ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y))
    fun z hz => by
      rw [uIoc_of_le hy.le] at hz
      have i1 := (inner z hz.1 hz.2).trans (mul_le_of_le_one_right (sq_nonneg L) (by linarith [hz.2]))
      have i2 := (H.dev h0 hz.1 hz.2 ⟨hz.1.le, le_rfl⟩).trans
        (mul_le_mul_of_nonneg_left (by linarith [hz.2] : z - y ≤ 1 - y) hL)
      rw [norm_mul, norm_pow]
      exact mul_le_mul (pow_le_pow_left₀ (abs_nonneg _) i2 2) i1 (abs_nonneg _) (by positivity)
  rw [abs_of_pos hR] at this
  unfold T1
  rw [abs_mul, abs_of_pos (by positivity), inv_pow, inv_mul_le_iff₀ (by positivity)]
  refine this.trans ?_
  calc _ = L ^ 4 * ((1 - y) ^ 2 * (1 - y)) := by ring
    _ ≤ L ^ 4 * ((1 - y) ^ 2 * 1) := by gcongr; linarith
    _ = _ := by ring

theorem meas_T1 (hf : Continuous f) (hc : Continuous h) : Measurable (T1 f h) := by
  have a1 : Measurable fun p : (ℝ × ℝ) × ℝ => p.1.1 := measurable_fst.comp measurable_fst
  have a3 : Measurable fun p : (ℝ × ℝ) × ℝ => p.2 := measurable_snd
  have inner := meas_param (X := ℝ × ℝ) (φ := fun p z' => (f z' - mean f p.1 z') ^ 2 / (z' - p.1))
    ((((hf.measurable.comp a3).sub (meas_mean hf a1 a3)).pow_const 2).div (a3.sub a1)) measurable_fst
    measurable_snd
  exact ((measurable_const.sub measurable_id).inv.pow_const 2).mul
    (meas_param (φ := fun y z => (h z - mean h y z) ^ 2 * ∫ z' in y..z, (f z' - mean f y z') ^ 2 / (z' - y))
      ((((hc.measurable.comp measurable_snd).sub (meas_mean hc measurable_fst measurable_snd)).pow_const 2).mul
        inner) measurable_id measurable_const)

/-- The integrand of `K₄` on the cone `y`, sorted by sources. -/
theorem sorted (Hf : Data f L) (H : Data h L) {y : ℝ} (h0 : 0 < y) (h1 : y < 1) :
    kP f h y = (∫ u in Ioo 0 y, F f h u y) + T1 f h y := by
  have hc := H.cont
  have hf := Hf.cont
  have mu : Measurable fun u : ℝ => u := measurable_id
  have q1 : IntegrableOn (fun u => q f u y) (Ioo 0 y) :=
    bdd_int (meas_q hf mu measurable_const) fun u hu => Hf.q_le' hu.1.le hu.2 h1.le
  have mq : Measurable fun p : ℝ × ℝ => q f p.1 p.2 := meas_q hf measurable_fst measurable_snd
  have mm : Measurable fun p : ℝ × ℝ => mean h p.1 p.2 := meas_mean hc measurable_fst measurable_snd
  have mh : Measurable fun p : ℝ × ℝ => h p.2 := hc.measurable.comp measurable_snd
  obtain ⟨a1, a2, a3⟩ := swap_rect (f := fun p => q f p.1 p.2) mq h0 h1 fun u z hu huy hyz hz =>
    Hf.q_le' hu.le (huy.trans hyz) hz.le
  obtain ⟨b1, b2, b3⟩ := swap_rect
    (f := fun p => q f p.1 p.2 * ((h p.2 - mean h p.1 p.2) ^ 2 - (mean h p.1 p.2 - mean h y 1) ^ 2))
    (k := L ^ 2 * (3 * L ^ 2 * (1 - y)))
    (mq.mul (((mh.sub mm).pow_const 2).sub ((mm.sub_const _).pow_const 2))) h0 h1
    fun u z hu huy hyz hz => by
      rw [abs_mul]
      exact mul_le_mul (Hf.q_le' hu.le (huy.trans hyz) hz.le) (H.bracket_le hu.le huy hyz hz.le)
        (abs_nonneg _) (sq_nonneg _)
  have e1 : k₂ f y y = ∫ u in Ioo 0 y, q f u y := to_Ioo h0.le
  have e2 : ∫ z in y..1, k₂ f y z = ∫ u in Ioo 0 y, ∫ z in y..1, q f u z := by
    rw [to_Ioo h1.le]
    simp only [k₂, to_Ioo h0.le, to_Ioo h1.le]; exact a3
  have e3 : ∫ z in y..1, (2 * (h z - mean h y 1) * h3P f h y z - (h z - mean h y 1) ^ 2 * k₂ f y z)
      = ∫ u in Ioo 0 y, ∫ z in y..1, q f u z * ((h z - mean h u z) ^ 2 - (mean h u z - mean h y 1) ^ 2) := by
    rw [to_Ioo h1.le]
    simp only [to_Ioo h1.le]
    rw [← b3]
    refine setIntegral_congr_fun measurableSet_Ioo fun z hz => ?_
    have i1 : IntegrableOn (fun u => q f u z * (h z - mean h u z)) (Ioo 0 y) :=
      bdd_int (f := fun u => q f u z * (h z - mean h u z)) (k := L ^ 2 * L) ((meas_q hf mu measurable_const).mul
        (measurable_const.sub (meas_mean hc mu measurable_const))) fun u hu => by
          have hL := H.L_nonneg
          rw [abs_mul]
          refine mul_le_mul (Hf.q_le' hu.1.le (hu.2.trans hz.1) hz.2.le) ?_ (abs_nonneg _) (sq_nonneg _)
          exact (H.dev hu.1.le (hu.2.trans hz.1) hz.2.le ⟨(hu.2.trans hz.1).le, le_rfl⟩).trans
            (mul_le_of_le_one_right hL (by linarith [hu.1, hz.2]))
    have i2 : IntegrableOn (fun u => q f u z) (Ioo 0 y) :=
      bdd_int (meas_q hf mu measurable_const) fun u hu => Hf.q_le' hu.1.le (hu.2.trans hz.1) hz.2.le
    simp only [h3P, k₂, to_Ioo h0.le]
    rw [← MeasureTheory.integral_const_mul, ← MeasureTheory.integral_const_mul,
      ← MeasureTheory.integral_sub (i1.const_mul _) (i2.const_mul _)]
    congr 1; ext u; ring
  have a1'' : IntegrableOn (fun u => ∫ z in y..1, q f u z) (Ioo 0 y) := by
    simpa only [to_Ioo h1.le] using a1
  have a1' : Integrable (fun u => ∫ z in y..1, q f u z) (volume.restrict (Ioo 0 y)) := a1''
  have b1'' : IntegrableOn (fun u => ∫ z in y..1, q f u z * ((h z - mean h u z) ^ 2
      - (mean h u z - mean h y 1) ^ 2)) (Ioo 0 y) := by
    simpa only [to_Ioo h1.le] using b1
  have b1' : Integrable (fun u => ∫ z in y..1, q f u z * ((h z - mean h u z) ^ 2
      - (mean h u z - mean h y 1) ^ 2)) (volume.restrict (Ioo 0 y)) := b1''
  have c1 := MeasureTheory.integral_add ((q1.mul_const (P₀ h y)).neg.add
    (a1'.const_mul (2 * P₀ h y / (1 - y)))) b1'
  have c2 := MeasureTheory.integral_add (q1.mul_const (P₀ h y)).neg (a1'.const_mul (2 * P₀ h y / (1 - y)))
  simp only [Pi.add_apply, Pi.neg_apply] at c1 c2
  unfold kP F
  rw [MeasureTheory.integral_const_mul, c1, c2, MeasureTheory.integral_neg, MeasureTheory.integral_mul_const,
    MeasureTheory.integral_const_mul, e1, e2, e3]
  unfold T1; ring

/-- **Per cone**: the sources at `u = 1 − 1/a` give `a² ∫ source`. -/
theorem per_cone (Hf : Data f L) (H : Data h L) {a : ℝ} (ha : 1 < a) :
    (∫ y in Ioo (1 - a⁻¹) 1, F f h (1 - a⁻¹) y) + T1 f h (1 - a⁻¹)
      = a ^ 2 * ∫ d in Ioi (0 : ℝ), srcP (cone (toG f) a) (cone (toG h) a) a d := by
  have hc := H.cont
  have hf := Hf.cont
  have a0 : 0 < a := by linarith
  have ia : 0 < a⁻¹ := by positivity
  have ia1 : a⁻¹ < 1 := inv_lt_one_of_one_lt₀ ha
  set γ := cone (toG f) a with hγ
  set δ := cone (toG h) a with hδ
  set u := 1 - a⁻¹ with hu
  have u0 : 0 ≤ u := by linarith
  have u1 : u < 1 := by linarith
  have hS : Ioi (0 : ℝ) ⊆ Ici 0 := Ioi_subset_Ici_self
  have im : (fun s : ℝ => 1 - (a + s)⁻¹) '' Ioi 0 = Ioo u 1 := by
    have := label_image a0 (t := 0) le_rfl; rwa [add_zero] at this
  -- inner integrals over `z ∈ (y,1)`
  have inner : ∀ φ ψ : ℝ → ℝ, ∀ t, 0 ≤ t → (∀ s, t < s → φ (1 - (a + s)⁻¹) = (a + s) ^ 2 * ψ s) →
      ∫ z in (1 - (a + t)⁻¹)..1, φ z = ∫ s in Ioi t, ψ s := fun φ ψ t ht hφ => by
    have : 0 < (a + t)⁻¹ := by positivity
    rw [to_Ioo (by linarith), ← label_image a0 ht, cv measurableSet_Ioi
      (fun s (hs : t < s) => mem_Ici.2 (by linarith)) a0]
    refine setIntegral_congr_fun measurableSet_Ioi fun s (hs : t < s) => ?_
    have : a + s ≠ 0 := by linarith
    rw [hφ s hs]; field_simp
  have Fk : ∀ t, 0 < t → 1 / (a + t) ^ 2 * F f h u (1 - (a + t)⁻¹) = a ^ 2 * kern γ δ a t := fun t ht => by
    have h1 : a + t ≠ 0 := by linarith
    have e1 : ∫ z in (1 - (a + t)⁻¹)..1, q f u z = a ^ 2 * ∫ s in Ioi t, P γ s / s ^ 2 := by
      rw [← MeasureTheory.integral_const_mul]
      refine inner _ _ t ht.le fun s hs => ?_
      rw [hu, q_eq Hf ha (ht.trans hs)]; ring
    have e2 : ∫ z in (1 - (a + t)⁻¹)..1,
        q f u z * ((h z - mean h u z) ^ 2 - (mean h u z - mean h (1 - (a + t)⁻¹) 1) ^ 2)
        = a ^ 2 * ∫ s in Ioi t, P γ s / s ^ 2 *
            (((a + s) * slope δ s) ^ 2 - (a * (J δ s / s) + J δ t) ^ 2) := by
      rw [← MeasureTheory.integral_const_mul]
      refine inner _ _ t ht.le fun s hs => ?_
      have hs0 : 0 < s := ht.trans hs
      have j := J_eq hc ha.le ht.le
      have m : mean h u (1 - (a + s)⁻¹) - mean h (1 - (a + t)⁻¹) 1 = a * (J δ s / s) + J δ t := by
        rw [hu, mean_eq hc ha.le hs0, mean_one, hδ, j]; ring
      rw [m, hu, q_eq Hf ha hs0, dev_eq hc ha.le hs0]; ring
    unfold F kern
    rw [e1, e2, hu, q_eq Hf ha ht, P₀_tail H ha.le ht, show 1 - (1 - (a + t)⁻¹) = (a + t)⁻¹ by ring, inv_inv, ← hγ, ← hδ]
    field_simp
  have T1k : T1 f h u = a ^ 2 * ∫ t in Ioi (0 : ℝ), selfPart γ δ a t := by
    have i2 : ∀ s, 0 < s → ∫ z' in u..(1 - (a + s)⁻¹), (f z' - mean f u z') ^ 2 / (z' - u)
        = a * ∫ τ in (0 : ℝ)..s, slope γ τ ^ 2 * (a + τ) / τ := fun s hs => by
      have : (a + s)⁻¹ ≤ a⁻¹ := inv_anti₀ a0 (by linarith)
      rw [to_Ioo (by linarith), to_Ioo hs.le, hu, ← label_image' a0 hs,
        cv measurableSet_Ioo (fun x hx => hx.1.le) a0, ← MeasureTheory.integral_const_mul]
      refine setIntegral_congr_fun measurableSet_Ioo fun τ hτ => ?_
      have t0 : 0 < τ := hτ.1
      have : a + τ ≠ 0 := by linarith
      rw [dev_eq hf ha.le t0, width ha.le t0, ← hγ]; field_simp
    unfold T1
    have := inner (fun z => (h z - mean h u z) ^ 2 * ∫ z' in u..z, (f z' - mean f u z') ^ 2 / (z' - u))
      (selfPart γ δ a) 0 le_rfl fun s hs => by
          rw [i2 s hs, hu, dev_eq hc ha.le hs]; unfold selfPart; ring
    rw [add_zero, ← hu] at this
    rw [this, hu, show 1 - (1 - a⁻¹) = a⁻¹ by ring, inv_inv]
  have iF : IntegrableOn (F f h u) (Ioo u 1) :=
    bdd_int ((meas_F hf hc).comp (measurable_const.prodMk measurable_id)) fun y hy => Hf.F_le H u0 hy.1 hy.2
  have ik : IntegrableOn (kern γ δ a) (Ioi 0) := by
    have := cv_int measurableSet_Ioi hS a0 (φ := F f h u) (by rwa [im])
    have h2 := this.congr_fun (fun t ht => Fk t ht) measurableSet_Ioi
    have h3 := h2.const_mul (a ^ 2)⁻¹
    refine h3.congr (Eventually.of_forall fun t => ?_)
    simp only []; field_simp
  have ip : IntegrableOn (selfPart γ δ a) (Ioi 0) := by
    have mb : IntegrableOn (fun z => (h z - mean h u z) ^ 2 *
        ∫ z' in u..z, (f z' - mean f u z') ^ 2 / (z' - u)) (Ioo u 1) := by
      have m1 : Measurable fun z => (h z - mean h u z) ^ 2 :=
        (hc.measurable.sub (meas_mean hc measurable_const measurable_id)).pow_const 2
      have m2 : Measurable fun z => ∫ z' in u..z, (f z' - mean f u z') ^ 2 / (z' - u) :=
        meas_param (φ := fun _ z' => (f z' - mean f u z') ^ 2 / (z' - u))
          ((((hf.measurable.comp measurable_snd).sub (meas_mean hf measurable_const measurable_snd)).pow_const
            2).div (measurable_snd.sub_const _)) measurable_const measurable_id
      refine bdd_int (f := fun z => (h z - mean h u z) ^ 2 *
        ∫ z' in u..z, (f z' - mean f u z') ^ 2 / (z' - u)) (k := L ^ 2 * L ^ 2) (m1.mul m2) fun z hz => ?_
      have hL := H.L_nonneg
      have i1 : |h z - mean h u z| ≤ L := (H.dev u0 hz.1 hz.2.le ⟨hz.1.le, le_rfl⟩).trans
        (mul_le_of_le_one_right hL (by linarith [hz.2]))
      have i3 : |∫ z' in u..z, (f z' - mean f u z') ^ 2 / (z' - u)| ≤ L ^ 2 := by
        have := norm_integral_le_of_norm_le_const (a := u) (b := z) (C := L ^ 2)
          (f := fun z' => (f z' - mean f u z') ^ 2 / (z' - u)) fun z' hz' => by
            rw [uIoc_of_le hz.1.le] at hz'
            have hp : 0 < z' - u := by linarith [hz'.1]
            have hz1 : z' ≤ 1 := hz'.2.trans hz.2.le
            have := Hf.dev u0 hz'.1 hz1 ⟨hz'.1.le, le_rfl⟩
            rw [Real.norm_eq_abs, abs_div, abs_pow, abs_of_pos hp, div_le_iff₀ hp]
            calc _ ≤ (L * (z' - u)) ^ 2 := by gcongr
              _ = L ^ 2 * ((z' - u) * (z' - u)) := by ring
              _ ≤ L ^ 2 * (1 * (z' - u)) := by gcongr; linarith
              _ = _ := by ring
        rw [abs_of_pos (by linarith [hz.1] : 0 < z - u)] at this
        exact this.trans (mul_le_of_le_one_right (sq_nonneg L) (by linarith [hz.2]))
      rw [abs_mul, abs_pow]
      exact mul_le_mul (pow_le_pow_left₀ (abs_nonneg _) i1 2) i3 (abs_nonneg _) (sq_nonneg _)
    have := cv_int measurableSet_Ioi hS a0 (by rwa [im] : IntegrableOn _ ((fun s : ℝ => 1 - (a + s)⁻¹) '' Ioi 0))
    refine this.congr_fun (fun s hs => ?_) measurableSet_Ioi
    have hs : 0 < s := hs
    have h1 : a + s ≠ 0 := by linarith
    have : (a + s)⁻¹ ≤ a⁻¹ := inv_anti₀ a0 (by linarith)
    have i2 : ∫ z' in u..(1 - (a + s)⁻¹), (f z' - mean f u z') ^ 2 / (z' - u)
        = a * ∫ τ in (0 : ℝ)..s, slope γ τ ^ 2 * (a + τ) / τ := by
      rw [to_Ioo (by linarith), to_Ioo hs.le, hu, ← label_image' a0 hs,
        cv measurableSet_Ioo (fun x hx => hx.1.le) a0, ← MeasureTheory.integral_const_mul]
      refine setIntegral_congr_fun measurableSet_Ioo fun τ hτ => ?_
      have t0 : 0 < τ := hτ.1
      have : a + τ ≠ 0 := by linarith
      rw [dev_eq hf ha.le t0, width ha.le t0, ← hγ]; field_simp
    dsimp only
    rw [i2, hu, dev_eq hc ha.le hs, ← hδ]; unfold selfPart; field_simp
  have e1 : ∫ y in Ioo u 1, F f h u y = a ^ 2 * ∫ t in Ioi (0 : ℝ), kern γ δ a t := by
    rw [← im, cv measurableSet_Ioi hS a0, ← MeasureTheory.integral_const_mul]
    exact setIntegral_congr_fun measurableSet_Ioi fun t ht => Fk t ht
  rw [e1, T1k, ← mul_add, cone_swap (Hf.lipProfile ha.le) (H.lipProfile ha.le) a0 ik ip]

theorem kP_int (Hf : Data f L) (H : Data h L) : IntegrableOn (kP f h) (Ioo 0 1) := by
  obtain ⟨i1, -⟩ := swap_tri (f := fun p => F f h p.1 p.2) (meas_F Hf.cont H.cont) fun u y hu huy hy =>
    Hf.F_le H hu.le huy hy
  have i2 : IntegrableOn (T1 f h) (Ioo 0 1) := bdd_int (meas_T1 Hf.cont H.cont) fun y hy =>
    Hf.T1_le H hy.1.le hy.2
  exact (i1.add i2).congr_fun (fun y hy => (sorted Hf H hy.1 hy.2).symm) measurableSet_Ioo

/-- **Reduction for an ordered pair**: the coefficient from the equations as an integral over cones. -/
theorem reductionP (Hf : Data f L) (H : Data h L) :
    IntegrableOn (fun a => ∫ d in Ioi (0 : ℝ), srcP (cone (toG f) a) (cone (toG h) a) a d) (Ioi 1) ∧
    K4P f h = ∫ a in Ioi (1 : ℝ), ∫ d in Ioi (0 : ℝ), srcP (cone (toG f) a) (cone (toG h) a) a d := by
  have hc := H.cont
  have hf := Hf.cont
  have hL := H.L_nonneg
  obtain ⟨i1, e1⟩ := swap_tri (f := fun p => F f h p.1 p.2) (meas_F hf hc) fun u y hu huy hy =>
    Hf.F_le H hu.le huy hy
  have i2 : IntegrableOn (T1 f h) (Ioo 0 1) := bdd_int (meas_T1 hf hc) fun y hy => Hf.T1_le H hy.1.le hy.2
  have s1 : K4P f h = (∫ u in Ioo (0 : ℝ) 1, ∫ y in Ioo u 1, F f h u y) + ∫ y in Ioo (0 : ℝ) 1, T1 f h y := by
    rw [← e1, ← MeasureTheory.integral_add i1 i2]
    exact setIntegral_congr_fun measurableSet_Ioo fun y hy => sorted Hf H hy.1 hy.2
  have i3 : IntegrableOn (fun u => ∫ y in Ioo u 1, F f h u y) (Ioo 0 1) := by
    have m : Measurable fun u => ∫ y in u..1, F f h u y := meas_param (meas_F hf hc) measurable_id measurable_const
    have b := bdd_int (a := 0) (b := 1) (k := 6 * L ^ 4) m fun u hu => by
      have := norm_integral_le_of_norm_le_const (a := u) (b := 1) (C := 6 * L ^ 4) (f := F f h u)
        fun y hy => by
          rw [uIoc_of_le hu.2.le] at hy
          rcases hy.2.lt_or_eq with h1 | h1
          · exact Hf.F_le H hu.1.le hy.1 h1
          · rw [h1]; simp [F]; positivity
      rw [abs_of_pos (by linarith [hu.2])] at this
      exact this.trans (mul_le_of_le_one_right (by positivity) (by linarith [hu.1]))
    exact b.congr_fun (fun u hu => to_Ioo hu.2.le) measurableSet_Ioo
  rw [s1, ← MeasureTheory.integral_add i3 i2]
  have im : (fun s : ℝ => 1 - s⁻¹) '' Ioi 1 = Ioo 0 1 := by
    have := label_image one_pos (t := 0) le_rfl
    ext z; constructor
    · rintro ⟨x, hx, rfl⟩
      have hx : 1 < x := hx
      have h1 : x⁻¹ < 1 := inv_lt_one_of_one_lt₀ hx
      have h2 : 0 < x⁻¹ := by positivity
      constructor <;> dsimp only <;> linarith
    · rintro ⟨h0, h1⟩
      refine ⟨(1 - z)⁻¹, ?_, by simp⟩
      show (1 : ℝ) < (1 - z)⁻¹
      have h2 : 0 < 1 - z := by linarith
      rw [one_lt_inv₀ h2]; linarith
  have inj : InjOn (fun x : ℝ => 1 - x⁻¹) (Ioi 1) := fun x _ y _ e => by simpa using e
  have der : ∀ x ∈ Ioi (1 : ℝ), HasDerivWithinAt (fun x : ℝ => 1 - x⁻¹) (1 / x ^ 2) (Ioi 1) x :=
    fun x hx => (label_deriv (ne_of_gt (one_pos.trans hx))).hasDerivWithinAt
  have e : ∀ a ∈ Ioi (1 : ℝ), |1 / a ^ 2| • ((∫ y in Ioo (1 - a⁻¹) 1, F f h (1 - a⁻¹) y) + T1 f h (1 - a⁻¹))
      = ∫ d in Ioi (0 : ℝ), srcP (cone (toG f) a) (cone (toG h) a) a d := fun a ha => by
    have ha : 1 < a := ha
    have a0 : a ≠ 0 := by linarith
    rw [smul_eq_mul, per_cone Hf H ha, abs_of_pos (by positivity)]; field_simp
  constructor
  · have i : IntegrableOn (fun u => (∫ y in Ioo u 1, F f h u y) + T1 f h u) ((fun s : ℝ => 1 - s⁻¹) '' Ioi 1) := by
      rw [im]; exact i3.add i2
    exact ((integrableOn_image_iff_integrableOn_abs_deriv_smul measurableSet_Ioi der inj _).1 i).congr_fun e
      measurableSet_Ioi
  · rw [← im, integral_image_eq_integral_abs_deriv_smul measurableSet_Ioi der inj]
    exact setIntegral_congr_fun measurableSet_Ioi e

/-- **Reduction**: the coefficient that comes from the equations is `W₄ + K₂²/2`. -/
theorem reduction (H : Data h L) : K₄ h - K2data h ^ 2 / 2 = W₄ (toG h) := by
  have e : ∀ (γ : ℝ → ℝ) a d, srcP γ γ a d = source γ a d := fun γ a d => by
    unfold srcP source TwoField.brk; ring
  have := (reductionP H H).2
  simp only [e] at this
  rw [← K4P_self, this, K2data_eq H]; rfl

/-- **Reduction for two fields**: the mixed coefficient is `E₁ + K₂(f) K₂(h)`. -/
theorem reduction₂ (Hf : Data f L) (H : Data h L) :
    K4P f h + K4P h f - K2data f * K2data h = TwoField.E₁ (toG f) (toG h) := by
  rw [(reductionP Hf H).2, (reductionP H Hf).2, K2data_eq Hf, K2data_eq H]
  unfold TwoField.E₁
  rw [← MeasureTheory.integral_add (reductionP Hf H).1 (reductionP H Hf).1]
  congr 1
  refine setIntegral_congr_fun measurableSet_Ioi fun a ha => ?_
  have ha : 1 ≤ a := le_of_lt ha
  exact (MeasureTheory.integral_add
    (TwoField.half_integrable (Hf.admissible.profile ha) (H.admissible.profile ha) a).2
    (TwoField.half_integrable (H.admissible.profile ha) (Hf.admissible.profile ha) a).2).symm

#print axioms reduction
#print axioms reduction₂

end Certificates
