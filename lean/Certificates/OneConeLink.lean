import Certificates.ConeSwap
import Certificates.OneCone
import Certificates.FromData

/-! # ONECONE.md: its `Φ` is `Phi γ 1 1`, and a consistency check of `BondiSolution`

ONECONE.md (2.2) with `𝗀 = 1`: `I₀ = ∫ P′ 𝒦`, and `Φ = I₀ − κE − E²/2 + E₂/2`, `κ = K`, `E₂ = ∫ e²`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- `𝒦(s)` of ONECONE.md (2.2). There `S₂` is `S₀` here, and `b = B/s²`. -/
noncomputable def kform (γ : ℝ → ℝ) (s : ℝ) : ℝ :=
  5 * tail γ s + 2 * (∫ τ in Ioi s, τ * γ τ ^ 2) + 2 * (∫ τ in Ioi s, slope γ τ ^ 2 / τ)
    + 3 * J γ s ^ 2 / s + s * (B γ s / s ^ 2) ^ 2 - 3 * (∫ τ in Ioi s, (B γ τ / τ ^ 2) ^ 2)
    + (2 * S₁ γ s + S₀ γ s) / s + J γ s ^ 2 - N γ s / s

/-- `Φ` of ONECONE.md 4.2. The factor `slope²` is `P′`. -/
noncomputable def PhiOne (γ : ℝ → ℝ) : ℝ :=
  (∫ s in Ioi (0 : ℝ), slope γ s ^ 2 * kform γ s) - K γ * E γ - E γ ^ 2 / 2
    + (∫ s in Ioi (0 : ℝ), tail γ s ^ 2) / 2

variable {γ : ℝ → ℝ} {C D : ℝ}

theorem PhiOne_eq (h : LipProfile γ C D) : PhiOne γ = Phi γ 1 1 := by
  have hp := h.toProfile
  have hC := h.C_nonneg; have hD := h.D_nonneg
  have cs := slope_cont h.cont
  have cid : ContinuousOn (fun s : ℝ => s) (Ioi 0) := continuousOn_id
  have ne : ∀ s ∈ Ioi (0 : ℝ), s ≠ 0 := fun _ hs => ne_of_gt hs
  have cB : Continuous (B γ) := continuous_iff_continuousAt.2 fun d => (B_deriv h.cont d).continuousAt
  have cN : Continuous (N γ) := continuous_iff_continuousAt.2 fun d => (N_deriv h.cont d).continuousAt
  have c0 : Continuous (S₀ γ) := continuous_iff_continuousAt.2 fun d => (S₀_deriv h.cont d).continuousAt
  have c1 : Continuous (S₁ γ) := continuous_iff_continuousAt.2 fun d => (S₁_deriv h.cont d).continuousAt
  have cJ := J_cont h.cont
  -- the three tail integrands
  have m1 : ContinuousOn (fun τ => τ * γ τ ^ 2) (Ioi 0) := (continuous_id.mul (h.cont.pow 2)).continuousOn
  have m2 : ContinuousOn (fun τ => slope γ τ ^ 2 / τ) (Ioi 0) := (cs.pow 2).div cid ne
  have j2 : IntegrableOn (fun τ => slope γ τ ^ 2 / τ) (Ioi 0) := by
    refine integrable_of_bounds (r := -2) (k := D ^ 2) (k' := (2 * C) ^ 2) (by norm_num) m2 ?_ ?_
    · intro d hd h1
      rw [abs_div, abs_pow, abs_of_pos hd, div_le_iff₀ hd]
      calc _ ≤ (D * d) ^ 2 := by have := h.slope_near hd h1; gcongr
        _ = D ^ 2 * (d * d) := by ring
        _ ≤ D ^ 2 * (1 * d) := by gcongr
        _ = _ := by ring
    · intro d h1
      have hd : 0 < d := by linarith
      rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, abs_div, abs_pow, abs_of_pos hd]
      calc _ ≤ (2 * C / d) ^ 2 / 1 := by have := hp.slope_far h1; gcongr
        _ = _ := by field_simp
  have m3 : ContinuousOn (fun τ => (B γ τ / τ ^ 2) ^ 2) (Ioi 0) :=
    (cB.continuousOn.div (cid.pow 2) fun s hs => pow_ne_zero 2 (ne s hs)).pow 2
  have j3 : IntegrableOn (fun τ => (B γ τ / τ ^ 2) ^ 2) (Ioi 0) := by
    refine integrable_of_bounds (r := -2) (k := C ^ 2) (k' := C ^ 2) (by norm_num) m3 ?_ ?_
    · intro d hd _
      rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (hp.near hd).2.1 2
    · intro d h1
      have hd : 0 < d := by linarith
      rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast]
      have e : (B γ d / d ^ 2) ^ 2 = (B γ d / d) ^ 2 * (d ^ 2)⁻¹ := by field_simp
      rw [e, abs_mul, abs_of_pos (by positivity : 0 < (d ^ 2)⁻¹), abs_pow]
      have := (hp.far hd).1; gcongr
  -- `P 𝒦` has derivative `P′ 𝒦 − source`
  have dV : ∀ s, 0 < s → HasDerivAt (fun s => P γ s * kform γ s)
      (slope γ s ^ 2 * kform γ s - source γ 1 s) s := fun s hs => by
    have hn := hs.ne'
    have i := hasDerivAt_id' s
    have dJ := J_deriv h.cont s
    have dT : HasDerivAt (tail γ) (-γ s ^ 2) s := (G_deriv h.cont s).const_sub (E γ)
    have t1 := tail_deriv m1 hp.int1 hs
    have t2 := tail_deriv m2 j2 hs
    have t3 := tail_deriv m3 j3 hs
    have dK := (((((((dT.const_mul 5).fun_add (t1.const_mul 2)).fun_add (t2.const_mul 2)).fun_add
      (((dJ.fun_pow 2).const_mul 3).fun_div i hn)).fun_add
      (i.fun_mul (((B_deriv h.cont s).fun_div (i.fun_pow 2) (pow_ne_zero 2 hn)).fun_pow 2))).fun_sub
      (t3.const_mul 3)).fun_add
      ((((S₁_deriv h.cont s).const_mul 2).fun_add (S₀_deriv h.cont s)).fun_div i hn)).fun_add
      (dJ.fun_pow 2) |>.fun_sub ((N_deriv h.cont s).fun_div i hn)
    refine ((hp.P_deriv hs).fun_mul dK).congr_deriv ?_
    have e : slope γ s = γ s - J γ s / s := rfl
    have ek : ∀ x, x * kform γ s = x * (5 * tail γ s + 2 * (∫ τ in Ioi s, τ * γ τ ^ 2)
        + 2 * (∫ τ in Ioi s, slope γ τ ^ 2 / τ)
        + 3 * J γ s ^ 2 / s + s * (B γ s / s ^ 2) ^ 2 - 3 * (∫ τ in Ioi s, (B γ τ / τ ^ 2) ^ 2)
        + (2 * S₁ γ s + S₀ γ s) / s + J γ s ^ 2 - N γ s / s) := fun _ => rfl
    rw [ek]
    generalize (∫ τ in Ioi s, τ * γ τ ^ 2) = x1
    generalize (∫ τ in Ioi s, slope γ τ ^ 2 / τ) = x2
    generalize (∫ τ in Ioi s, (B γ τ / τ ^ 2) ^ 2) = x3
    simp only [e, source]
    push_cast
    field_simp
    ring
  -- bounds of `𝒦`
  have bt : ∀ {f : ℝ → ℝ}, IntegrableOn f (Ioi 0) → ∀ s, 0 < s → |∫ τ in Ioi s, f τ| ≤ ∫ τ in Ioi (0 : ℝ), |f τ| :=
    fun hf s hs => (MeasureTheory.abs_integral_le_integral_abs).trans (setIntegral_mono_set hf.abs
      (Eventually.of_forall fun _ => abs_nonneg _) (Eventually.of_forall (Ioi_subset_Ioi hs.le)))
  set b1 := ∫ τ in Ioi (0 : ℝ), |τ * γ τ ^ 2|
  set b2 := ∫ τ in Ioi (0 : ℝ), |slope γ τ ^ 2 / τ|
  set b3 := ∫ τ in Ioi (0 : ℝ), |(B γ τ / τ ^ 2) ^ 2|
  set b := 5 * C ^ 2 + 2 * b1 + 2 * b2 + 3 * C ^ 2 + C ^ 2 + 3 * b3 + 3 * C ^ 2 + C ^ 2 + C ^ 2 with hb
  have kb : ∀ s, 0 < s → |kform γ s| ≤ b := fun s hs => by
    obtain ⟨n1, n2, n3, n4, n5, n6⟩ := hp.near hs
    obtain ⟨f1, f2, f3⟩ := hp.far hs
    have f4 := hp.J_le hs.le
    have y1 : |5 * tail γ s| ≤ 5 * C ^ 2 := by
      rw [abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 5)]; have := hp.tail_abs hs; gcongr
    have y2 : |2 * ∫ τ in Ioi s, τ * γ τ ^ 2| ≤ 2 * b1 := by
      rw [abs_mul, abs_two]; have := bt hp.int1 s hs; gcongr
    have y3 : |2 * ∫ τ in Ioi s, slope γ τ ^ 2 / τ| ≤ 2 * b2 := by
      rw [abs_mul, abs_two]; have := bt j2 s hs; gcongr
    have y4 : |3 * J γ s ^ 2 / s| ≤ 3 * C ^ 2 := by
      have : 3 * J γ s ^ 2 / s = 3 * (J γ s * (J γ s / s)) := by ring
      rw [this, abs_mul, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 3), sq]; gcongr
    have y5 : |s * (B γ s / s ^ 2) ^ 2| ≤ C ^ 2 := by
      have : s * (B γ s / s ^ 2) ^ 2 = B γ s / s * (B γ s / s ^ 2) := by field_simp
      rw [this, abs_mul]; exact (mul_le_mul f1 n2 (abs_nonneg _) hC).trans_eq (sq C).symm
    have y6 : |3 * ∫ τ in Ioi s, (B γ τ / τ ^ 2) ^ 2| ≤ 3 * b3 := by
      rw [abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 3)]; have := bt j3 s hs; gcongr
    have y7 : |(2 * S₁ γ s + S₀ γ s) / s| ≤ 3 * C ^ 2 := by
      rw [abs_div, abs_of_pos hs, div_le_iff₀ hs]
      rcases le_total s 1 with h1 | h1
      · rw [abs_div, abs_of_pos (by positivity : 0 < s ^ 3), div_le_iff₀ (by positivity)] at n5
        rw [abs_div, abs_of_pos (by positivity : 0 < s ^ 2), div_le_iff₀ (by positivity)] at n6
        have q1 : s ^ 2 ≤ s := by nlinarith
        have q2 : s ^ 3 ≤ s := by nlinarith [pow_pos hs 2]
        calc _ ≤ 2 * |S₁ γ s| + |S₀ γ s| := (abs_add_le _ _).trans (by rw [abs_mul, abs_two])
          _ ≤ 2 * (C ^ 2 * s ^ 2) + C ^ 2 * s ^ 3 := by gcongr
          _ ≤ 2 * (C ^ 2 * s) + C ^ 2 * s := by gcongr
          _ = _ := by ring
      · have q0 := hp.S₀_le hs.le
        have q1 := hp.S₁_le hs.le
        calc _ ≤ 2 * |S₁ γ s| + |S₀ γ s| := (abs_add_le _ _).trans (by rw [abs_mul, abs_two])
          _ ≤ 3 * C ^ 2 * 1 := by linarith
          _ ≤ _ := by gcongr
    have y8 : |J γ s ^ 2| ≤ C ^ 2 := by rw [abs_pow]; gcongr
    have t : ∀ a b : ℝ, |a - b| ≤ |a| + |b| := abs_sub
    unfold kform
    refine (t _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add
      ((t _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add
      ((abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add y1 y2)) y3)) y4)) y5)) y6)) y7)) y8)) f3)
  have ck : ContinuousOn (kform γ) (Ioi 0) := by
    have ct : ∀ {f : ℝ → ℝ}, ContinuousOn f (Ioi 0) → IntegrableOn f (Ioi 0) →
        ContinuousOn (fun d => ∫ t in Ioi d, f t) (Ioi 0) := fun hc hf t ht =>
      (tail_deriv hc hf ht).continuousAt.continuousWithinAt
    have q := continuousOn_const (c := (2 : ℝ)) (s := Ioi (0 : ℝ))
    exact ((((((((continuousOn_const.mul hp.tail_continuousOn.continuousOn).add (q.mul (ct m1 hp.int1))).add
      (q.mul (ct m2 j2))).add ((continuousOn_const.mul (cJ.pow 2).continuousOn).div cid ne)).add
      (cid.mul m3)).sub (continuousOn_const.mul (ct m3 j3))).add
      (((q.mul c1.continuousOn).add c0.continuousOn).div cid ne)).add (cJ.pow 2).continuousOn).sub
      (cN.continuousOn.div cid ne)
  have b0 : 0 ≤ b := (abs_nonneg _).trans (kb 1 one_pos)
  have cI : ContinuousOn (fun s => slope γ s ^ 2 * kform γ s) (Ioi 0) := (cs.pow 2).mul ck
  have iI : IntegrableOn (fun s => slope γ s ^ 2 * kform γ s) (Ioi 0) := by
    refine integrable_of_bounds (r := -2) (k := D ^ 2 * b) (k' := (2 * C) ^ 2 * b) (by norm_num) cI ?_ ?_
    · intro d hd h1
      have q1 : |slope γ d| ≤ D := (h.slope_near hd h1).trans (mul_le_of_le_one_right hD h1)
      rw [abs_mul, abs_pow]; have := kb d hd; gcongr
    · intro d h1
      have hd : 0 < d := by linarith
      rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, abs_mul, abs_pow]
      calc _ ≤ (2 * C / d) ^ 2 * b := by have := hp.slope_far h1; have := kb d hd; gcongr
        _ = _ := by field_simp
  -- limits
  have V0 : Tendsto (fun s => P γ s * kform γ s) (𝓝[>] 0) (𝓝 0) := by
    have z : Tendsto (fun d : ℝ => C ^ 2 * d * b) (𝓝[>] 0) (𝓝 0) := by
      have : Continuous fun d : ℝ => C ^ 2 * d * b := by fun_prop
      have := (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0)); simpa using this
    refine squeeze_zero_norm' ?_ z
    filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
    have q1 := (hp.near hd).2.2.1
    rw [abs_div, abs_of_pos hd, div_le_iff₀ hd] at q1
    rw [norm_mul]; exact mul_le_mul q1 (kb d hd) (abs_nonneg _) (by positivity)
  have V1 : Tendsto (fun s => P γ s * kform γ s) atTop (𝓝 0) := by
    have inv := tendsto_inv_atTop_zero (𝕜 := ℝ)
    have tz : ∀ {f : ℝ → ℝ}, IntegrableOn f (Ioi 0) → Tendsto (fun d => ∫ t in Ioi d, f t) atTop (𝓝 0) :=
      fun {f} hf => by
        have a := (tendsto_const_nhds (x := ∫ t in Ioi (0 : ℝ), f t)).sub
          (intervalIntegral_tendsto_integral_Ioi 0 hf tendsto_id)
        rw [sub_self] at a
        refine a.congr' ?_
        filter_upwards [eventually_ge_atTop 0] with d hd
        exact (tail_int hf hd).symm
    have small : ∀ {f : ℝ → ℝ} (k : ℝ), (∀ t, 1 ≤ t → |f t| ≤ k * t⁻¹) → Tendsto f atTop (𝓝 0) :=
      fun k hk => squeeze_zero_norm' ((eventually_ge_atTop 1).mono fun t ht => hk t ht)
        (by simpa using inv.const_mul k)
    have e1 : Tendsto (tail γ) atTop (𝓝 0) := by
      have := (tendsto_const_nhds (x := E γ)).sub hp.G_tendsto
      rw [sub_self] at this; exact this
    have e4 : Tendsto (fun s => 3 * J γ s ^ 2 / s) atTop (𝓝 0) := small (3 * C ^ 2) fun t ht => by
      have ht0 : 0 < t := by linarith
      rw [abs_div, abs_mul, abs_pow, abs_of_pos ht0, abs_of_pos (by norm_num : (0 : ℝ) < 3), div_eq_mul_inv]
      have := hp.J_le ht0.le; gcongr
    have e5 : Tendsto (fun s => s * (B γ s / s ^ 2) ^ 2) atTop (𝓝 0) := small (C ^ 2) fun t ht => by
      have ht0 : 0 < t := by linarith
      have : t * (B γ t / t ^ 2) ^ 2 = (B γ t / t) ^ 2 * t⁻¹ := by field_simp
      rw [this, abs_mul, abs_pow, abs_of_pos (by positivity : 0 < t⁻¹)]
      have := (hp.far ht0).1; gcongr
    have e7 : Tendsto (fun s => (2 * S₁ γ s + S₀ γ s) / s) atTop (𝓝 0) := small (3 * C ^ 2) fun t ht => by
      have ht0 : 0 < t := by linarith
      have q0 := hp.S₀_le ht0.le
      have q1 := hp.S₁_le ht0.le
      rw [abs_div, abs_of_pos ht0, div_eq_mul_inv]
      refine mul_le_mul_of_nonneg_right ?_ (by positivity)
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul, abs_two]; linarith
    have kz : Tendsto (kform γ) atTop (𝓝 0) := by
      have := ((((((e1.const_mul 5).add ((tz hp.int1).const_mul 2)).add ((tz j2).const_mul 2)).add e4).add e5).sub
        ((tz j3).const_mul 3)).add e7 |>.add hp.cross_tendsto
      simp only [mul_zero, add_zero, sub_zero] at this
      refine this.congr' ?_
      filter_upwards [eventually_gt_atTop 0] with s hs
      unfold kform; field_simp; ring
    simpa using hp.P_tendsto.mul kz
  have is := hp.source_integrable 1
  have z := integral_eq (cI.sub (hp.source_continuousOn 1)) (iI.sub is) dV V0 V1
  have z1 := MeasureTheory.integral_sub iI is
  have z2 : ∫ s in Ioi (0 : ℝ), slope γ s ^ 2 * kform γ s = ∫ s in Ioi (0 : ℝ), source γ 1 s := by
    have : ∫ s in Ioi (0 : ℝ), (slope γ s ^ 2 * kform γ s - source γ 1 s) = 0 - 0 := z
    rw [z1] at this; linarith
  have it : IntegrableOn (fun t => tail γ t ^ 2) (Ioi 0) :=
    ((tail_profile hp).int0).congr_fun (fun t ht => by
      have ht : 0 < t := ht
      simp only [max_eq_left ht.le]) measurableSet_Ioi
  have sp : ∫ t in Ioi (0 : ℝ), rate γ 1 1 t
      = (∫ t in Ioi (0 : ℝ), rate γ (3 / 2) 1 t) + 1 / 2 * ∫ t in Ioi (0 : ℝ), tail γ t ^ 2 := by
    rw [← MeasureTheory.integral_const_mul, ← MeasureTheory.integral_add (hp.rate_integrable _ _) (it.const_mul _)]
    congr 1; ext t; unfold rate; ring
  unfold PhiOne Phi
  rw [z2, hp.by_parts, sp]; ring

/-- **Lemma 1 of ONECONE.md** (4.2): `Φ ≥ (3/20) κE + (1/5) E²`. -/
theorem onecone_lemma_1 (h : LipProfile γ C D) : 3 / 20 * (K γ * E γ) + 1 / 5 * E γ ^ 2 ≤ PhiOne γ := by
  have := OneCone.one_cone h.toProfile one_pos
  rw [PhiOne_eq h]; linarith

/-- The hypotheses of `BondiSolution` are consistent: flat space solves them. -/
theorem flat_solution : BondiSolution (fun _ => 0) (fun _ _ => 0) (fun _ _ => 0) (fun _ _ => 0)
    (fun y v => v - y) (fun _ _ => 0) where
  K_cont := continuousOn_const
  H_cont := continuousOn_const
  hv_cont := continuousOn_const
  H_v _ _ _ _ _ _ := hasDerivWithinAt_const _ _ _
  K_init _ _ := rfl
  H_init _ _ := rfl
  r_def _ _ := by simp
  th_def _ _ := by simp
  K_y _ _ _ _ _ := by simpa using hasDerivWithinAt_const _ _ _
  H_y _ _ _ _ _ := by simpa using hasDerivWithinAt_const _ _ _

#print axioms onecone_lemma_1

end Certificates
