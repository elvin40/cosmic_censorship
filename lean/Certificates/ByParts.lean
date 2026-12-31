import Certificates.Decay

/-! # Integration by parts along one cone (W4_PROOF.md 3.2, formula (3.1)) -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- The integrand of the inner integral of W4_PROOF.md (2.6) on the cone `a`, with `β = γ − J/d`. -/
noncomputable def source (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  P γ d / d ^ 2 * (S₀ γ d + 2 * a * S₁ γ d - N γ d - 2 * a * J γ d * B γ d / d
    + (d ^ 3 + 3 * a * d ^ 2 + 2 * a ^ 2 * d) * (γ d - J γ d / d) ^ 2)

/-- Fundamental theorem on `(0,∞)` in the form used here. -/
theorem integral_eq {f V : ℝ → ℝ} {l₀ l₁ : ℝ} (hc : ContinuousOn f (Ioi 0))
    (hf : IntegrableOn f (Ioi 0)) (hV : ∀ d, 0 < d → HasDerivAt V (f d) d)
    (h0 : Tendsto V (𝓝[>] 0) (𝓝 l₀)) (h1 : Tendsto V atTop (𝓝 l₁)) :
    ∫ d in Ioi (0 : ℝ), f d = l₁ - l₀ := by
  have a := integral_ge hc hf (fun d hd => ⟨_, (hV d hd).fun_neg, by simp⟩) h0.neg h1.neg
  have b := integral_ge hc.neg hf.neg (fun d hd => ⟨_, hV d hd, by simp⟩) h0 h1
  have c : ∫ d in Ioi (0 : ℝ), (-f) d = -∫ d in Ioi (0 : ℝ), f d := integral_neg _
  rw [c] at b; linarith

/-- A continuous function on `(0,∞)` with `|f| ≤ k` on `(0,1]` and `|f| ≤ k d^{-3/2}` on `[1,∞)`. -/
theorem integrable_of_bounds {f : ℝ → ℝ} {k k' r : ℝ} (hr : r < -1) (hc : ContinuousOn f (Ioi 0))
    (h0 : ∀ d, 0 < d → d ≤ 1 → |f d| ≤ k) (h1 : ∀ d, 1 ≤ d → |f d| ≤ k' * d ^ r) :
    IntegrableOn f (Ioi 0) := by
  rw [← Ioc_union_Ioi_eq_Ioi zero_le_one]
  refine IntegrableOn.union ?_ ?_
  · have hkc : IntegrableOn (fun _ : ℝ => k) (Ioc (0 : ℝ) 1) := integrableOn_const (by simp)
    exact hkc.mono' ((hc.mono Ioc_subset_Ioi_self).aestronglyMeasurable measurableSet_Ioc)
      ((ae_restrict_iff' measurableSet_Ioc).2 (Eventually.of_forall fun d hd => h0 d hd.1 hd.2))
  · exact ((integrableOn_Ioi_rpow_of_lt hr zero_lt_one).const_mul k').mono'
      ((hc.mono (Ioi_subset_Ioi zero_le_one)).aestronglyMeasurable measurableSet_Ioi)
      ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun d (hd : 1 < d) => h1 d hd.le))

variable {γ : ℝ → ℝ} {C : ℝ}

/-- `|d J² − N| ≤ 4 C² √(1+d)`. -/
theorem Profile.cross (h : Profile γ C) {d : ℝ} (hd : 0 ≤ d) :
    |d * J γ d ^ 2 - N γ d| ≤ 4 * C ^ 2 * √(1 + d) := by
  have hC := h.C_nonneg
  have D : ∀ t, HasDerivAt (fun t => t * J γ t ^ 2 - N γ t) (2 * t * J γ t * γ t) t := fun t =>
    (((hasDerivAt_id' t).fun_mul ((J_deriv h.cont t).fun_pow 2)).fun_sub (N_deriv h.cont t)).congr_deriv
      (by push_cast; ring)
  have R : ∀ t, 0 ≤ t → HasDerivAt (fun t => 4 * C ^ 2 * √(1 + t)) (2 * C ^ 2 / √(1 + t)) t := fun t ht => by
    have : (1 + t) ≠ 0 := by positivity
    refine ((((hasDerivAt_id' t).const_add 1).sqrt this).const_mul (4 * C ^ 2)).congr_deriv ?_
    field_simp; ring
  have bd : ∀ t, 0 ≤ t → |2 * t * J γ t * γ t| ≤ 2 * C ^ 2 / √(1 + t) := fun t ht => by
    have hs : 0 < √(1 + t) := Real.sqrt_pos.2 (by linarith)
    have hs1 : 1 ≤ √(1 + t) := Real.one_le_sqrt.2 (by linarith)
    have hsq : √(1 + t) ^ 2 = 1 + t := Real.sq_sqrt (by linarith)
    calc |2 * t * J γ t * γ t| = 2 * t * |J γ t| * |γ t| := by
          rw [abs_mul, abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 * t)]
      _ ≤ 2 * t * C * (C / (1 + t) ^ 2) := by
          have := h.J_le ht; have := h.bound t ht; gcongr
      _ = 2 * C ^ 2 * (t / (1 + t) ^ 2) := by ring
      _ ≤ 2 * C ^ 2 * (1 / √(1 + t)) := by
          refine mul_le_mul_of_nonneg_left ?_ (by positivity)
          rw [div_le_div_iff₀ (by positivity) hs]
          have ht' : t = √(1 + t) ^ 2 - 1 := by linarith
          generalize √(1 + t) = q at *
          rw [ht', show 1 + (q ^ 2 - 1) = q ^ 2 by ring]
          nlinarith [mul_nonneg (pow_nonneg hs.le 3) (sub_nonneg.2 hs1), pow_le_pow_right₀ hs1 (show 1 ≤ 3 by norm_num), pow_pos hs 3, pow_pos hs 2]
      _ = _ := by ring
  have mono : ∀ σ : ℝ, |σ| = 1 → MonotoneOn
      (fun t => 4 * C ^ 2 * √(1 + t) + σ * (t * J γ t ^ 2 - N γ t)) (Ici 0) := fun σ hσ => by
    have DD : ∀ t, 0 ≤ t → HasDerivAt (fun t => 4 * C ^ 2 * √(1 + t) + σ * (t * J γ t ^ 2 - N γ t))
        (2 * C ^ 2 / √(1 + t) + σ * (2 * t * J γ t * γ t)) t := fun t ht =>
      (R t ht).fun_add ((D t).const_mul σ)
    refine monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun t ht => (DD t ht).continuousAt.continuousWithinAt) ?_ ?_
    · intro t ht; rw [interior_Ici] at ht
      exact (DD t (le_of_lt ht)).differentiableAt.differentiableWithinAt
    · intro t ht; rw [interior_Ici] at ht
      rw [(DD t (le_of_lt ht)).deriv]
      have := neg_abs_le (σ * (2 * t * J γ t * γ t))
      rw [abs_mul, hσ, one_mul] at this
      have := bd t (le_of_lt ht); linarith
  have m1 := mono 1 (by simp) (mem_Ici.2 le_rfl) (mem_Ici.2 hd) hd
  have m2 := mono (-1) (by simp) (mem_Ici.2 le_rfl) (mem_Ici.2 hd) hd
  have z : N γ 0 = 0 := by simp [N]
  simp only [z, zero_mul, add_zero, Real.sqrt_one, sub_zero, mul_zero] at m1 m2
  have := sq_nonneg C
  exact abs_le.2 ⟨by linarith, by linarith⟩

theorem Profile.tail_continuousOn (h : Profile γ C) : Continuous (tail γ) :=
  continuous_const.sub (continuous_iff_continuousAt.2 fun d => (G_deriv h.cont d).continuousAt)

theorem Profile.tail_integrable (h : Profile γ C) : IntegrableOn (tail γ) (Ioi 0) := by
  refine integrable_of_bounds (r := -2) (by norm_num) h.tail_continuousOn.continuousOn
    (fun d hd _ => h.tail_abs hd) (k' := C ^ 2) fun d hd => ?_
  have hp : 0 < d := by linarith
  have := h.tail_sq hp
  rw [abs_mul, abs_of_nonneg (sq_nonneg d)] at this
  rw [Real.rpow_neg hp.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, ← div_eq_mul_inv,
    le_div_iff₀ (by positivity)]
  linarith

theorem Profile.dtail_tendsto (h : Profile γ C) : Tendsto (fun d => d * tail γ d) atTop (𝓝 0) := by
  refine squeeze_zero_norm' (a := fun d => C ^ 2 * d⁻¹) ?_
    (by simpa using (tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul (C ^ 2))
  filter_upwards [eventually_gt_atTop 0] with d hd
  have := h.tail_sq hd
  rw [Real.norm_eq_abs, ← div_eq_mul_inv, le_div_iff₀ hd]
  calc |d * tail γ d| * d = |d ^ 2 * tail γ d| := by
        rw [abs_mul, abs_mul, abs_of_pos hd, abs_of_pos (by positivity : 0 < d ^ 2)]; ring
    _ ≤ _ := this

/-- `∫₀^∞ (∫_d^∞ γ²) dd = ∫₀^∞ t γ²`. -/
theorem Profile.integral_tail (h : Profile γ C) : ∫ d in Ioi (0 : ℝ), tail γ d = K γ := by
  have D : ∀ d, 0 < d → HasDerivAt (fun d => d * tail γ d) (tail γ d - d * γ d ^ 2) d := fun d _ =>
    ((hasDerivAt_id' d).fun_mul ((G_deriv h.cont d).const_sub (E γ))).congr_deriv (by simp only [tail]; ring)
  have c1 : Continuous fun d => d * γ d ^ 2 := continuous_id.mul (h.cont.pow 2)
  have z := integral_eq (h.tail_continuousOn.sub c1).continuousOn (h.tail_integrable.sub h.int1) D
    (l₀ := 0) (by
      have : Tendsto (fun d => d * tail γ d) (𝓝 0) (𝓝 (0 * tail γ 0)) :=
        (continuous_id.mul h.tail_continuousOn).tendsto 0
      simpa using this.mono_left nhdsWithin_le_nhds) h.dtail_tendsto
  have s : ∫ d in Ioi (0 : ℝ), (tail γ d - d * γ d ^ 2) = (∫ d in Ioi (0 : ℝ), tail γ d) - K γ :=
    integral_sub h.tail_integrable h.int1
  have : ∫ d in Ioi (0 : ℝ), (tail γ d - d * γ d ^ 2) = 0 := by simpa using z
  linarith

/-- The boundary function of the integration by parts. -/
noncomputable def bdry (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  d * P γ d ^ 2 / 2 + 3 / 2 * a * P γ d ^ 2 + a ^ 2 * (P γ d ^ 2 / d) + E γ * (N γ d / d) - E γ ^ 2 * d / 2

theorem Profile.P_deriv (h : Profile γ C) {d : ℝ} (hd : 0 < d) :
    HasDerivAt (P γ) ((γ d - J γ d / d) ^ 2) d := by
  have hn := hd.ne'
  exact ((G_deriv h.cont d).fun_sub (((J_deriv h.cont d).fun_pow 2).fun_div (hasDerivAt_id' d) hn)).congr_deriv
    (by push_cast; field_simp; ring)

/-- `source − rate − E·tail` is a total derivative. -/
theorem Profile.bdry_deriv (h : Profile γ C) (a : ℝ) {d : ℝ} (hd : 0 < d) :
    HasDerivAt (bdry γ a) (source γ a d - rate γ (3 / 2) a d - E γ * tail γ d) d := by
  have hn := hd.ne'
  have i := hasDerivAt_id' d
  have p := (h.P_deriv hd).fun_pow 2
  refine (((((i.fun_mul p).div_const 2).fun_add (p.const_mul (3 / 2 * a))).fun_add
    ((p.fun_div i hn).const_mul (a ^ 2))).fun_add (((N_deriv h.cont d).fun_div i hn).const_mul (E γ))).fun_sub
    ((i.const_mul (E γ ^ 2)).div_const 2) |>.congr_deriv ?_
  have e : tail γ d = E γ - P γ d - J γ d ^ 2 / d := by unfold tail P; ring
  simp only [source, rate, e]
  push_cast
  field_simp
  ring

theorem Profile.bdry_zero (h : Profile γ C) (a : ℝ) : Tendsto (bdry γ a) (𝓝[>] 0) (𝓝 0) := by
  have hE := E_nonneg (γ := γ)
  refine squeeze_zero_norm' (a := fun d => d * ((C ^ 2) ^ 2 * d ^ 2 / 2 + 3 / 2 * |a| * (C ^ 2) ^ 2 * d
    + a ^ 2 * (C ^ 2) ^ 2 + E γ * C ^ 2 * d + E γ ^ 2 / 2)) ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
    obtain ⟨-, -, h3, h4, -, -⟩ := h.near hd
    set p := P γ d / d with hp
    set n := N γ d / d ^ 3 with hn
    have e : bdry γ a d = d * (d ^ 2 * p ^ 2 / 2 + 3 / 2 * a * p ^ 2 * d + a ^ 2 * p ^ 2 + E γ * n * d
        - E γ ^ 2 / 2) := by
      rw [hp, hn]; unfold bdry; field_simp
    have p2 : p ^ 2 ≤ (C ^ 2) ^ 2 := by rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) h3 2
    rw [e, Real.norm_eq_abs, abs_mul, abs_of_pos hd]
    refine mul_le_mul_of_nonneg_left ?_ hd.le
    have t1 : |3 / 2 * a * p ^ 2 * d| ≤ 3 / 2 * |a| * (C ^ 2) ^ 2 * d := by
      rw [abs_mul, abs_mul, abs_mul, abs_of_pos hd, abs_of_nonneg (sq_nonneg p),
        abs_of_pos (by norm_num : (0 : ℝ) < 3 / 2)]; gcongr
    have t2 : |E γ * n * d| ≤ E γ * C ^ 2 * d := by
      rw [abs_mul, abs_mul, abs_of_pos hd, abs_of_nonneg hE]; gcongr
    have t3 : |d ^ 2 * p ^ 2 / 2| ≤ (C ^ 2) ^ 2 * d ^ 2 / 2 := by
      rw [abs_of_nonneg (by positivity), mul_comm]; gcongr
    have t4 : |a ^ 2 * p ^ 2| ≤ a ^ 2 * (C ^ 2) ^ 2 := by
      rw [abs_of_nonneg (by positivity)]; gcongr
    have t5 : |E γ ^ 2 / 2| ≤ E γ ^ 2 / 2 := (abs_of_nonneg (by positivity)).le
    rw [abs_le] at *
    constructor <;> linarith [t1.1, t1.2, t2.1, t2.2, t3.1, t3.2, t4.1, t4.2, t5.1, t5.2]
  · have : Continuous fun d : ℝ => d * ((C ^ 2) ^ 2 * d ^ 2 / 2 + 3 / 2 * |a| * (C ^ 2) ^ 2 * d
        + a ^ 2 * (C ^ 2) ^ 2 + E γ * C ^ 2 * d + E γ ^ 2 / 2) := by fun_prop
    have := (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this

theorem Profile.cross_tendsto (h : Profile γ C) :
    Tendsto (fun d => (d * J γ d ^ 2 - N γ d) / d) atTop (𝓝 0) := by
  refine squeeze_zero_norm' (a := fun d => 8 * C ^ 2 * d ^ (-(1 / 2) : ℝ)) ?_
    (by simpa using (tendsto_rpow_neg_atTop (y := 1 / 2) (by norm_num)).const_mul (8 * C ^ 2))
  filter_upwards [eventually_ge_atTop 1] with d hd
  have hp : 0 < d := by linarith
  have c := h.cross hp.le
  have s : √(1 + d) ≤ 2 * √d := by
    rw [show 2 * √d = √(4 * d) by rw [Real.sqrt_mul (by norm_num)]; norm_num [show (4:ℝ) = 2 ^ 2 by norm_num]]
    exact Real.sqrt_le_sqrt (by linarith)
  have hs : 0 < √d := Real.sqrt_pos.2 hp
  have hsq : √d * √d = d := Real.mul_self_sqrt hp.le
  rw [Real.norm_eq_abs, abs_div, abs_of_pos hp, Real.rpow_neg hp.le, ← Real.sqrt_eq_rpow,
    div_le_iff₀ hp]
  calc _ ≤ 4 * C ^ 2 * (2 * √d) := c.trans (by gcongr)
    _ = 8 * C ^ 2 * (√d)⁻¹ * (√d * √d) := by field_simp; ring
    _ = _ := by rw [hsq]

theorem Profile.bdry_top (h : Profile γ C) (a : ℝ) :
    Tendsto (bdry γ a) atTop (𝓝 (3 / 2 * a * E γ ^ 2)) := by
  -- `bdry = 3/2 a P² + a² P²/d − (E+P)/2 · d·tail − E (dJ² − N)/d + (E − P)/2 · J²`
  have hp := h.P_tendsto
  have q1 : Tendsto (fun d => a ^ 2 * (P γ d ^ 2 * d⁻¹)) atTop (𝓝 0) := by
    simpa using ((hp.pow 2).mul (tendsto_inv_atTop_zero (𝕜 := ℝ))).const_mul (a ^ 2)
  have q2 : Tendsto (fun d => (E γ + P γ d) / 2 * (d * tail γ d)) atTop (𝓝 0) := by
    simpa using ((tendsto_const_nhds.add hp).div_const 2).mul h.dtail_tendsto
  have q3 := h.cross_tendsto.const_mul (E γ)
  have q4 : Tendsto (fun d => (E γ - P γ d) / 2 * J γ d ^ 2) atTop (𝓝 0) := by
    have z : Tendsto (fun d => (E γ - P γ d) / 2 * C ^ 2) atTop (𝓝 0) := by
      simpa using ((tendsto_const_nhds (x := E γ)).sub hp).div_const 2 |>.mul_const (C ^ 2)
    refine squeeze_zero_norm' (a := fun d => |(E γ - P γ d) / 2 * C ^ 2|) ?_ (by simpa using z.abs)
    filter_upwards [eventually_ge_atTop 0] with d hd
    have := h.J_le hd
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_pow, abs_pow, abs_of_nonneg h.C_nonneg]
    gcongr
  have := ((((hp.pow 2).const_mul (3 / 2 * a)).add q1).sub q2).sub q3 |>.add q4
  simp only [mul_zero, sub_zero, add_zero] at this
  refine this.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with d hd
  have hn := hd.ne'
  have e : tail γ d = E γ - P γ d - J γ d ^ 2 / d := by unfold tail P; ring
  simp only [bdry, e]
  field_simp
  ring

theorem Profile.source_continuousOn (h : Profile γ C) (a : ℝ) : ContinuousOn (source γ a) (Ioi 0) := by
  intro d hd
  have hd' : d ≠ 0 := ne_of_gt hd
  have i : ContinuousAt (fun t : ℝ => t) d := continuousAt_id
  have c : ∀ x : ℝ, ContinuousAt (fun _ : ℝ => x) d := fun _ => continuousAt_const
  have p := (h.P_deriv hd).continuousAt
  have g := h.cont.continuousAt (x := d)
  have j := (J_deriv h.cont d).continuousAt
  have b := (B_deriv h.cont d).continuousAt
  have n := (N_deriv h.cont d).continuousAt
  have s0 := (S₀_deriv h.cont d).continuousAt
  have s1 := (S₁_deriv h.cont d).continuousAt
  exact ((p.div₀ (i.fun_pow 2) (pow_ne_zero 2 hd')).fun_mul
    ((((s0.fun_add ((c (2 * a)).fun_mul s1)).fun_sub n).fun_sub
      ((((c (2 * a)).fun_mul j).fun_mul b).div₀ i hd')).fun_add
      ((((i.fun_pow 3).fun_add ((c (3 * a)).fun_mul (i.fun_pow 2))).fun_add
        ((c (2 * a ^ 2)).fun_mul i)).fun_mul ((g.fun_sub (j.div₀ i hd')).fun_pow 2)))).continuousWithinAt

/-- `source` in the variables bounded near `0`; the ninth variable is `γ(d)`. -/
noncomputable def srcNear (a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 3 * (x 0 ^ 2 * x 6 + 2 * a * x 0 * x 7 - x 0 ^ 2 * x 5 - 2 * a * x 0 * x 1 * x 2
    + (x 0 ^ 2 + 3 * a * x 0 + 2 * a ^ 2) * (x 4 - x 1) ^ 2)

/-- `source` for large `d`: `d^{3/2}·source` in bounded variables, with `x 0 = d^{-1/2}`,
`x 4 = d² γ`, `x 5 = (d J² − N)/√d`. -/
noncomputable def srcFar (a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 3 * (x 0 * (x 6 + 2 * a * x 7) + x 5 - 2 * a * x 0 * x 1 * x 2
    + x 4 ^ 2 * x 0 ^ 3 - 2 * x 4 * x 1 * x 0
    + (3 * a * x 0 + 2 * a ^ 2 * x 0 ^ 3) * (x 4 * x 0 ^ 2 - x 1) ^ 2)

theorem Profile.source_integrable (h : Profile γ C) (a : ℝ) : IntegrableOn (source γ a) (Ioi 0) := by
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  obtain ⟨k, -, hk⟩ := box_bound (Ψ := srcNear a) (by unfold srcNear; fun_prop) (1 + C + C ^ 2)
  obtain ⟨k', -, hk'⟩ := box_bound (Ψ := srcFar a) (by unfold srcFar; fun_prop) (1 + C + 8 * C ^ 2)
  refine integrable_of_bounds (k := k) (k' := k') (r := -(3 / 2)) (by norm_num) (h.source_continuousOn a) ?_ ?_
  · intro d hd hd1
    have hn := hd.ne'
    obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h.near hd
    have h7 := h.sup_le hd.le
    have h8 : |d| ≤ 1 := by rwa [abs_of_pos hd]
    have := hk ![d, J γ d / d, B γ d / d ^ 2, P γ d / d, γ d, N γ d / d ^ 3, S₀ γ d / d ^ 3,
      S₁ γ d / d ^ 2] (fun i => by
        fin_cases i
        · exact h8.trans (by linarith)
        · exact h1.trans (by linarith)
        · exact h2.trans (by linarith)
        · exact h3.trans (by linarith)
        · exact h7.trans (by linarith)
        · exact h4.trans (by linarith)
        · exact h5.trans (by linarith)
        · exact h6.trans (by linarith))
    refine le_of_eq_of_le ?_ this
    congr 1
    simp only [srcNear, source, Matrix.cons_val]
    field_simp
  · intro d hd1
    have hd : 0 < d := by linarith
    obtain ⟨h1, h2, h3⟩ := h.far hd
    have h5 := h.J_le hd.le
    have h6 := h.S₀_le hd.le
    have h7 := h.S₁_le hd.le
    set s := √d with hs
    have s0 : 0 < s := Real.sqrt_pos.2 hd
    have ssq : s ^ 2 = d := Real.sq_sqrt hd.le
    have s1 : 1 ≤ s := Real.one_le_sqrt.2 hd1
    have h4 : |d ^ 2 * γ d| ≤ C := by
      rw [abs_mul, abs_of_nonneg (sq_nonneg d)]
      have := h.bound d hd.le
      calc d ^ 2 * |γ d| ≤ d ^ 2 * (C / (1 + d) ^ 2) := by gcongr
        _ ≤ (1 + d) ^ 2 * (C / (1 + d) ^ 2) := by gcongr; linarith
        _ = C := by field_simp
    have h8 : |s⁻¹| ≤ 1 := by rw [abs_of_pos (by positivity)]; exact inv_le_one_of_one_le₀ s1
    have h9 : |(d * J γ d ^ 2 - N γ d) / s| ≤ 8 * C ^ 2 := by
      rw [abs_div, abs_of_pos s0, div_le_iff₀ s0]
      refine (h.cross hd.le).trans ?_
      have : √(1 + d) ≤ 2 * s := by
        rw [hs, show 2 * √d = √(4 * d) by
          rw [Real.sqrt_mul (by norm_num)]; norm_num [show (4:ℝ) = 2 ^ 2 by norm_num]]
        exact Real.sqrt_le_sqrt (by linarith)
      calc _ ≤ 4 * C ^ 2 * (2 * s) := by gcongr
        _ = _ := by ring
    have := hk' ![s⁻¹, J γ d, B γ d / d, P γ d, d ^ 2 * γ d, (d * J γ d ^ 2 - N γ d) / s, S₀ γ d,
      S₁ γ d] (fun i => by
        fin_cases i
        · exact h8.trans (by linarith)
        · exact h5.trans (by linarith)
        · exact h1.trans (by linarith)
        · exact h2.trans (by linarith)
        · exact h4.trans (by linarith)
        · exact h9.trans (by linarith)
        · exact h6.trans (by linarith)
        · exact h7.trans (by linarith))
    have r32 : d ^ (-(3 / 2) : ℝ) = (s ^ 3)⁻¹ := by
      rw [Real.rpow_neg hd.le, hs, Real.sqrt_eq_rpow, ← Real.rpow_natCast, ← Real.rpow_mul hd.le]; norm_num
    rw [r32, ← div_eq_mul_inv, le_div_iff₀ (by positivity)]
    refine le_of_eq_of_le ?_ this
    have ea : |source γ a d| * s ^ 3 = |source γ a d * s ^ 3| := by
      rw [abs_mul, abs_of_pos (show 0 < s ^ 3 by positivity)]
    rw [ea]
    congr 1
    simp only [srcFar, source, Matrix.cons_val]
    rw [← ssq]
    field_simp
    ring

/-- **Integration by parts on one cone**, W4_PROOF.md (3.1). -/
theorem Profile.by_parts (h : Profile γ C) (a : ℝ) :
    ∫ d in Ioi (0 : ℝ), source γ a d
      = E γ * K γ + 3 / 2 * a * E γ ^ 2 + ∫ d in Ioi (0 : ℝ), rate γ (3 / 2) a d := by
  have iE := h.tail_integrable.const_mul (E γ)
  have ir := h.rate_integrable (3 / 2) a
  have is := h.source_integrable a
  have z := integral_eq (((h.source_continuousOn a).sub (h.rate_continuousOn (3 / 2) a)).sub
    (continuousOn_const.mul h.tail_continuousOn.continuousOn)) ((is.sub ir).sub iE)
    (fun d hd => h.bdry_deriv a hd) (h.bdry_zero a) (h.bdry_top a)
  have s : ∫ d in Ioi (0 : ℝ), (source γ a d - rate γ (3 / 2) a d - E γ * tail γ d)
      = (∫ d in Ioi (0 : ℝ), source γ a d) - (∫ d in Ioi (0 : ℝ), rate γ (3 / 2) a d) - E γ * K γ := by
    have e1 := integral_sub (is.sub ir) iE
    have e2 := integral_sub is ir
    simp only [Pi.sub_apply] at e1
    rw [e1, e2, MeasureTheory.integral_const_mul, h.integral_tail]
  have z' : ∫ d in Ioi (0 : ℝ), (source γ a d - rate γ (3 / 2) a d - E γ * tail γ d)
      = 3 / 2 * a * E γ ^ 2 - 0 := z
  linarith

end Certificates
