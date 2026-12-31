import Certificates.FourthOrder

/-! # From the initial data `h` on `[0,1]` to the functional `W₄`

First part: `K₂` and `g` from `h`. Second part: the equations of the model and the formula for the
fourth-order coefficient. The proofs that connect them are in `Reduction.lean` and `Expansion.lean`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- Mean of `h` on `[u,w]`. -/
noncomputable def mean (h : ℝ → ℝ) (u w : ℝ) : ℝ := (∫ t in u..w, h t) / (w - u)

/-- `P₀(u) = ∫_u^1 (h − mean of h on [u,1])²`. -/
noncomputable def P₀ (h : ℝ → ℝ) (u : ℝ) : ℝ := ∫ t in u..1, (h t - mean h u 1) ^ 2

/-- `K₂(h) = ∫₀¹ P₀(u) (1−u)⁻² du`, the coefficient of `s²` of the blueshift. -/
noncomputable def K2data (h : ℝ → ℝ) : ℝ := ∫ u in Ioo (0 : ℝ) 1, P₀ h u / (1 - u) ^ 2

/-- `g(x) = (h(v) − mean of h on [v,1]) / x`, `v = 1 − 1/x`, for `x ≥ 1`. -/
noncomputable def toG (h : ℝ → ℝ) (x : ℝ) : ℝ :=
  h (1 - (max x 1)⁻¹) / max x 1 - ∫ t in (1 - (max x 1)⁻¹)..1, h t

/-- Data: continuous, and Lipschitz on `[0,1]`. All `C¹` data belong to this class. -/
structure Data (h : ℝ → ℝ) (L : ℝ) : Prop where
  cont : Continuous h
  lip : ∀ s ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, |h s - h t| ≤ L * |s - t|

variable {h : ℝ → ℝ} {L : ℝ}

theorem Data.of_contDiff (hh : ContDiff ℝ 1 h) : ∃ L, Data h L := by
  obtain ⟨L, hL⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := 1)).exists_bound_of_continuousOn
    (hh.continuous_deriv le_rfl).continuousOn
  refine ⟨L, hh.continuous, fun s hs t ht => ?_⟩
  exact (convex_Icc (0 : ℝ) 1).norm_image_sub_le_of_norm_deriv_le
    (fun x _ => (hh.differentiable one_ne_zero).differentiableAt) hL ht hs

theorem toG_cont (hc : Continuous h) : Continuous (toG h) := by
  have m : Continuous fun x : ℝ => max x 1 := by fun_prop
  have m0 : ∀ x : ℝ, max x 1 ≠ 0 := fun x => ne_of_gt (lt_max_of_lt_right one_pos)
  have i := m.inv₀ m0
  have p : Continuous fun u => ∫ t in u..1, h t := by
    have : (fun u => ∫ t in u..1, h t) = fun u => -∫ t in (1 : ℝ)..u, h t := by
      ext u; exact integral_symm _ _
    rw [this]; exact (continuous_primitive (fun a b => hc.intervalIntegrable a b) 1).neg
  exact ((hc.comp (continuous_const.sub i)).div m m0).sub (p.comp (continuous_const.sub i))

/-- The function `g` of Lipschitz data is admissible. -/
theorem Data.admissible (H : Data h L) : Admissible (toG h) L where
  cont := toG_cont H.cont
  bound x hx := by
    have hp : 0 < x := by linarith
    have hi : 0 < x⁻¹ := by positivity
    have hi1 : x⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hx
    have e : toG h x = ∫ t in (1 - x⁻¹)..1, (h (1 - x⁻¹) - h t) := by
      rw [integral_sub (by simp) (H.cont.intervalIntegrable _ _)]
      simp [toG, max_eq_left hx, div_eq_inv_mul]
    rw [e]
    have := norm_integral_le_of_norm_le_const (a := 1 - x⁻¹) (b := 1) (C := L * x⁻¹)
      (f := fun t => h (1 - x⁻¹) - h t) fun t ht => by
        rw [uIoc_of_le (by linarith)] at ht
        have hL : 0 ≤ L := by
          have := (abs_nonneg _).trans (H.lip 0 (by simp) 1 (by simp)); simpa using this
        refine (H.lip _ ⟨by linarith, by linarith⟩ t ⟨by linarith [ht.1], ht.2⟩).trans ?_
        gcongr
        rw [abs_le]; constructor <;> linarith [ht.1, ht.2]
    refine this.trans_eq ?_
    rw [show 1 - (1 - x⁻¹) = x⁻¹ by ring, abs_of_pos hi]; field_simp

/-- `P₀` without the mean. -/
theorem P₀_eq (hc : Continuous h) {u : ℝ} (hu : u < 1) :
    P₀ h u = (∫ t in u..1, h t ^ 2) - (∫ t in u..1, h t) ^ 2 / (1 - u) := by
  have hn : (1 - u) ≠ 0 := by linarith
  set M := mean h u 1 with hM
  have i1 : IntervalIntegrable (fun t => h t ^ 2) volume u 1 := (hc.pow 2).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun t => 2 * M * h t) volume u 1 :=
    (continuous_const.mul hc).intervalIntegrable _ _
  have e : P₀ h u = ∫ t in u..1, (h t ^ 2 - 2 * M * h t + M ^ 2) := by
    unfold P₀; congr 1; ext t; rw [← hM]; ring
  rw [e, integral_add (i1.sub i2) (by simp), integral_sub i1 i2, intervalIntegral.integral_const_mul]
  simp only [intervalIntegral.integral_const, smul_eq_mul, hM, mean]
  field_simp; ring

set_option maxHeartbeats 1600000 in
/-- `E(a) = P₀(1 − 1/a)`, W4_PROOF.md 2.4. -/
theorem E_eq_P₀ (H : Data h L) {a : ℝ} (ha : 1 < a) : E (cone (toG h) a) = P₀ h (1 - a⁻¹) := by
  have hc := H.cont
  set A : ℝ → ℝ := fun u => ∫ t in u..1, h t ^ 2 with hA
  set M : ℝ → ℝ := fun u => ∫ t in u..1, h t with hMd
  have dA : ∀ u, HasDerivAt A (-h u ^ 2) u := fun u =>
    integral_hasDerivAt_left ((hc.pow 2).intervalIntegrable _ _)
      (hc.pow 2).stronglyMeasurable.stronglyMeasurableAtFilter (hc.pow 2).continuousAt
  have dM : ∀ u, HasDerivAt M (-h u) u := fun u =>
    integral_hasDerivAt_left (hc.intervalIntegrable _ _)
      hc.stronglyMeasurable.stronglyMeasurableAtFilter hc.continuousAt
  let Q : ℝ → ℝ := fun x => A (1 - x⁻¹) - x * M (1 - x⁻¹) ^ 2
  have hQ : ∀ x, 1 < x → P₀ h (1 - x⁻¹) = Q x := fun x hx => by
    have hp : 0 < x := by linarith
    have : 0 < x⁻¹ := by positivity
    rw [P₀_eq hc (by linarith)]
    simp only [Q, hA, hMd]
    rw [show 1 - (1 - x⁻¹) = x⁻¹ by ring, div_inv_eq_mul, mul_comm x]
  have dQ : ∀ x, 1 < x → HasDerivAt Q (-toG h x ^ 2) x := fun x hx => by
    have hp : x ≠ 0 := by linarith
    have du : HasDerivAt (fun x : ℝ => 1 - x⁻¹) (1 / x ^ 2) x :=
      ((hasDerivAt_inv hp).const_sub 1).congr_deriv (by field_simp)
    have d1 := (dA (1 - x⁻¹)).comp x du
    have d2 := (dM (1 - x⁻¹)).comp x du
    refine (d1.fun_sub ((hasDerivAt_id' x).fun_mul (d2.fun_pow 2))).congr_deriv ?_
    have e : toG h x = h (1 - x⁻¹) / x - M (1 - x⁻¹) := by simp [toG, max_eq_left hx.le, hMd]
    rw [e]; simp only [Function.comp]
    push_cast; field_simp; ring
  obtain ⟨b, hb⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := 1)).exists_bound_of_continuousOn hc.continuousOn
  have hb0 : 0 ≤ b := (norm_nonneg _).trans (hb 0 (by simp))
  have lim : Tendsto Q atTop (𝓝 0) := by
    refine squeeze_zero_norm' (a := fun x => 2 * b ^ 2 * x⁻¹) ?_
      (by simpa using (tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul (2 * b ^ 2))
    filter_upwards [eventually_ge_atTop 1] with x hx
    have hp : 0 < x := by linarith
    have hi : 0 < x⁻¹ := by positivity
    have hi1 : x⁻¹ ≤ 1 := inv_le_one_of_one_le₀ hx
    have w : |1 - (1 - x⁻¹)| = x⁻¹ := by rw [show 1 - (1 - x⁻¹) = x⁻¹ by ring, abs_of_pos hi]
    have mem : ∀ t ∈ uIoc (1 - x⁻¹) 1, ‖h t‖ ≤ b := fun t ht => by
      rw [uIoc_of_le (by linarith)] at ht; exact hb t ⟨by linarith [ht.1], ht.2⟩
    have a1 : |A (1 - x⁻¹)| ≤ b ^ 2 * x⁻¹ := by
      have := norm_integral_le_of_norm_le_const (f := fun t => h t ^ 2) (C := b ^ 2) fun t ht => by
        rw [norm_pow]; exact pow_le_pow_left₀ (norm_nonneg _) (mem t ht) 2
      rwa [w] at this
    have a2 : |M (1 - x⁻¹)| ≤ b * x⁻¹ := by
      have := norm_integral_le_of_norm_le_const mem
      rwa [w] at this
    have a3 : |x * M (1 - x⁻¹) ^ 2| ≤ b ^ 2 * x⁻¹ := by
      rw [abs_mul, abs_of_pos hp, abs_pow]
      calc _ ≤ x * (b * x⁻¹) ^ 2 := by gcongr
        _ = _ := by field_simp
    calc ‖Q x‖ ≤ |A (1 - x⁻¹)| + |x * M (1 - x⁻¹) ^ 2| := abs_sub _ _
      _ ≤ _ := by linarith
  have hp := H.admissible.profile ha.le
  have := integral_eq (f := fun t => cone (toG h) a t ^ 2) (V := fun t => -Q (a + t))
    (hp.cont.pow 2).continuousOn hp.int0 (fun t ht =>
      (((dQ (a + t) (by linarith)).comp_const_add a t).fun_neg).congr_deriv (by simp [cone]))
    (l₀ := -Q a) (l₁ := 0) ?_ ?_
  · unfold E; rw [this, hQ a ha]; ring
  · have c : ContinuousAt (fun t => -Q (a + t)) 0 := by
      have : ContinuousAt Q (a + 0) := by rw [add_zero]; exact (dQ a ha).continuousAt
      exact (this.comp (f := fun t : ℝ => a + t) (by fun_prop)).neg
    have := c.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this
  · simpa using (lim.comp (tendsto_const_nhds.add_atTop tendsto_id :
      Tendsto (fun t : ℝ => a + t) atTop atTop)).neg

/-- `K₂` of the data is `K₂` of the function `g`. -/
theorem K2data_eq (H : Data h L) : K2data h = K₂ (toG h) := by
  have im : (fun x : ℝ => 1 - x⁻¹) '' Ioi 1 = Ioo 0 1 := by
    ext u; constructor
    · rintro ⟨x, hx, rfl⟩
      have hx : 1 < x := hx
      have h1 : x⁻¹ < 1 := inv_lt_one_of_one_lt₀ hx
      have h2 : 0 < x⁻¹ := by positivity
      exact ⟨by simp only []; linarith, by simp only []; linarith⟩
    · rintro ⟨h0, h1⟩
      refine ⟨(1 - u)⁻¹, ?_, by simp⟩
      show (1 : ℝ) < (1 - u)⁻¹
      have h2 : 0 < 1 - u := by linarith
      rw [one_lt_inv₀ h2]; linarith
  have inj : InjOn (fun x : ℝ => 1 - x⁻¹) (Ioi 1) := fun x _ y _ e => by
    simpa using e
  have der : ∀ x ∈ Ioi (1 : ℝ), HasDerivWithinAt (fun x : ℝ => 1 - x⁻¹) (1 / x ^ 2) (Ioi 1) x :=
    fun x hx => by
      have hp : x ≠ 0 := ne_of_gt (one_pos.trans hx)
      exact (((hasDerivAt_inv hp).const_sub 1).congr_deriv (by field_simp)).hasDerivWithinAt
  unfold K2data K₂
  rw [← im, integral_image_eq_integral_abs_deriv_smul measurableSet_Ioi der inj]
  refine setIntegral_congr_fun measurableSet_Ioi fun x hx => ?_
  have hx : 1 < x := hx
  have hp : 0 < x := by linarith
  rw [E_eq_P₀ H hx, abs_of_pos (by positivity), smul_eq_mul]
  rw [show 1 - (1 - x⁻¹) = x⁻¹ by ring]; field_simp

/-- **Theorem B in terms of the data**: `W₄ ≥ (3/20) K₂(h)²`, `W₄` given by the formula (2.6). -/
theorem theorem_B_data (H : Data h L) : 3 / 20 * K2data h ^ 2 ≤ W₄ (toG h) := by
  rw [K2data_eq H]; exact theorem_B H.admissible

/-! ## The equations -/

/-- Regular solution of the spherically symmetric Einstein–scalar equations on `0 ≤ y ≤ v ≤ 1`
(ANALYTIC.md (2.1)). `H` is `h`, `hv` is `∂_v h`, `r` the radius, `th` is `θ = h − φ`. -/
structure BondiSolution (h₀ : ℝ → ℝ) (K H hv r th : ℝ → ℝ → ℝ) : Prop where
  K_cont : ContinuousOn (fun p : ℝ × ℝ => K p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  H_cont : ContinuousOn (fun p : ℝ × ℝ => H p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  hv_cont : ContinuousOn (fun p : ℝ × ℝ => hv p.1 p.2) {p | 0 ≤ p.1 ∧ p.1 ≤ p.2 ∧ p.2 ≤ 1}
  H_v : ∀ y v, 0 ≤ y → y ≤ v → v ≤ 1 → y < 1 → HasDerivWithinAt (H y) (hv y v) (Icc y 1) v
  K_init : ∀ v ∈ Icc (0 : ℝ) 1, K 0 v = 0
  H_init : ∀ v ∈ Icc (0 : ℝ) 1, H 0 v = h₀ v
  r_def : ∀ y v, r y v = ∫ w in y..v, Real.exp (-K y w)
  th_def : ∀ y v, th y v = H y v - (∫ w in y..v, H y w * Real.exp (-K y w)) / r y v
  K_y : ∀ y v, 0 ≤ y → y < v → v ≤ 1 → HasDerivWithinAt (fun y => K y v)
    (Real.exp (-K y y) / r y v ^ 2 * ∫ w in y..v, th y w ^ 2 *
      Real.exp (∫ z in y..w, th y z ^ 2 * Real.exp (-K y z) / r y z) * Real.exp (-K y w)) (Icc 0 v) y
  H_y : ∀ y v, 0 ≤ y → y < v → v ≤ 1 → HasDerivWithinAt (fun y => H y v)
    (Real.exp (-K y y) / r y v ^ 2 * (∫ w in y..v, th y w ^ 2 *
      Real.exp (∫ z in y..w, th y z ^ 2 * Real.exp (-K y z) / r y z) * Real.exp (-K y w)) * th y v)
    (Icc 0 v) y

/-- `q(u,w) = (w−u)⁻² ∫_u^w (h − mean)²`. -/
noncomputable def q (h : ℝ → ℝ) (u w : ℝ) : ℝ := (∫ t in u..w, (h t - mean h u w) ^ 2) / (w - u) ^ 2
/-- Second-order part of `K(y,w)`. -/
noncomputable def k₂ (h : ℝ → ℝ) (y w : ℝ) : ℝ := ∫ u in (0 : ℝ)..y, q h u w
/-- Third-order part of `h(y,w)`. -/
noncomputable def h₃ (h : ℝ → ℝ) (y w : ℝ) : ℝ := ∫ u in (0 : ℝ)..y, q h u w * (h w - mean h u w)

/-- The coefficient of `s⁴` of `K(1,1)`, W4_PROOF.md (2.1). -/
noncomputable def K₄ (h : ℝ → ℝ) : ℝ := ∫ y in Ioo (0 : ℝ) 1, (1 - y)⁻¹ ^ 2 *
  (-k₂ h y y * P₀ h y + 2 * P₀ h y / (1 - y) * (∫ z in y..1, k₂ h y z)
    + (∫ z in y..1, (2 * (h z - mean h y 1) * h₃ h y z - (h z - mean h y 1) ^ 2 * k₂ h y z))
    + ∫ z in y..1, (h z - mean h y z) ^ 2 * ∫ z' in y..z, (h z' - mean h y z') ^ 2 / (z' - y))

end Certificates
