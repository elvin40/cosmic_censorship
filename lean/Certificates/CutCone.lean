import Certificates.CutOuter
import Certificates.ConeBounds

/-! # Interior labels: one cone (SQRTS.md 3.3 to 3.6)

`PhiC γ a D` is the quantity `Φ(a)` of SQRTS.md (3.2) for the cut at the distance `D`, written with the
integrand that comes from the equations. Result: `PhiC ≥ 0`. -/

open MeasureTheory Set Filter Topology intervalIntegral Matrix

namespace Certificates

/-- The inner integrand of SQRTS.md 3.4. -/
noncomputable def rateC (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  P γ d * (S₀ γ d + J γ d ^ 2 * d - N γ d) / d ^ 2 + J γ d ^ 4 / (2 * d ^ 2)
    + a * (2 * P γ d * (S₁ γ d - J γ d * B γ d / d) / d ^ 2) + a ^ 2 * (P γ d ^ 2 / d ^ 2)

/-- The storage function of SQRTS.md 3.6. -/
noncomputable def VV (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  d ^ 3 * Cut.v0 (J γ d / d) (B γ d / d ^ 2) (P γ d / d) (N γ d / d ^ 3) (S₀ γ d / d ^ 3) (S₁ γ d / d ^ 2)
    + a * d ^ 2 * Cut.v1 (J γ d / d) (B γ d / d ^ 2) (P γ d / d) (N γ d / d ^ 3) (S₀ γ d / d ^ 3) (S₁ γ d / d ^ 2)
    + a ^ 2 * d * Cut.v2 (J γ d / d) (B γ d / d ^ 2) (P γ d / d) (N γ d / d ^ 3) (S₀ γ d / d ^ 3) (S₁ γ d / d ^ 2)

/-- `Φ` with the cut at `D`. -/
noncomputable def PhiC (γ : ℝ → ℝ) (a D : ℝ) : ℝ :=
  (∫ t in (0 : ℝ)..D, kern γ γ a t) + (∫ t in Ioi (0 : ℝ), selfPart γ γ a t)
    - E γ * (∫ t in (0 : ℝ)..D, tail γ t) + 1 / 2 * (∫ t in (0 : ℝ)..D, tail γ t ^ 2) - 1 / 2 * a * E γ ^ 2

variable {γ : ℝ → ℝ} {C C' : ℝ}

/-- The Gram matrix of `t γ, γ, J, 1`. -/
theorem gramT_psd (hγ : Continuous γ) {d : ℝ} (hd : 0 < d) :
    (Cut.T (J γ d / d) (B γ d / d ^ 2) (P γ d / d) (N γ d / d ^ 3) (S₀ γ d / d ^ 3) (S₁ γ d / d ^ 2)).PosSemidef := by
  have hn := hd.ne'
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun c => ?_
  · ext i j; fin_cases i <;> fin_cases j <;> simp [Cut.T]
  have cJ := J_cont hγ
  have i1 := mom1 hγ d
  have c1 : Continuous fun t => t * γ t := by fun_prop
  have c2 : Continuous fun t => t * γ t * J γ t := by fun_prop
  have c3' : Continuous fun t => γ t * J γ t := by fun_prop
  have i2 : ∫ t in (0 : ℝ)..d, t * γ t * J γ t = d * J γ d ^ 2 / 2 - N γ d / 2 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => t * J γ t ^ 2 / 2 - N γ t / 2)
      (fun t _ => ((((hasDerivAt_id' t).fun_mul ((J_deriv hγ t).fun_pow 2)).div_const 2).fun_sub
        ((N_deriv hγ t).div_const 2)).congr_deriv (by push_cast; ring))
      (c2.intervalIntegrable _ _)]
    simp [N]
  have i3 : ∫ t in (0 : ℝ)..d, γ t * J γ t = J γ d ^ 2 / 2 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => J γ t ^ 2 / 2)
      (fun t _ => (((J_deriv hγ t).fun_pow 2).div_const 2).congr_deriv (by push_cast; ring))
      (c3'.intervalIntegrable _ _)]
    simp [J]
  have pos : 0 ≤ ∫ t in (0 : ℝ)..d, (c 0 / d * (t * γ t) + c 1 * γ t + c 2 / d * J γ t + c 3) ^ 2 :=
    integral_nonneg hd.le fun _ _ => sq_nonneg _
  have ii : ∀ {f : ℝ → ℝ}, Continuous f → IntervalIntegrable f volume 0 d := fun h => h.intervalIntegrable _ _
  have ev : ∫ t in (0 : ℝ)..d, (c 0 / d * (t * γ t) + c 1 * γ t + c 2 / d * J γ t + c 3) ^ 2
      = (c 0 / d) ^ 2 * S₀ γ d + c 1 ^ 2 * G γ d + (c 2 / d) ^ 2 * N γ d + c 3 ^ 2 * d
        + 2 * (c 0 / d) * c 1 * S₁ γ d + 2 * (c 0 / d) * (c 2 / d) * (d * J γ d ^ 2 / 2 - N γ d / 2)
        + 2 * (c 0 / d) * c 3 * (d * J γ d - B γ d) + 2 * c 1 * (c 2 / d) * (J γ d ^ 2 / 2)
        + 2 * c 1 * c 3 * J γ d + 2 * (c 2 / d) * c 3 * B γ d := by
    have x : ∀ t, (c 0 / d * (t * γ t) + c 1 * γ t + c 2 / d * J γ t + c 3) ^ 2
        = (c 0 / d) ^ 2 * (t ^ 2 * γ t ^ 2) + c 1 ^ 2 * γ t ^ 2 + (c 2 / d) ^ 2 * J γ t ^ 2 + c 3 ^ 2
          + 2 * (c 0 / d) * c 1 * (t * γ t ^ 2) + 2 * (c 0 / d) * (c 2 / d) * (t * γ t * J γ t)
          + 2 * (c 0 / d) * c 3 * (t * γ t) + 2 * c 1 * (c 2 / d) * (γ t * J γ t)
          + 2 * c 1 * c 3 * γ t + 2 * (c 2 / d) * c 3 * J γ t := fun t => by ring
    simp only [x]
    have a1 : IntervalIntegrable (fun t => (c 0 / d) ^ 2 * (t ^ 2 * γ t ^ 2)) volume 0 d := ii (by fun_prop)
    have a2 : IntervalIntegrable (fun t => c 1 ^ 2 * γ t ^ 2) volume 0 d := ii (by fun_prop)
    have a3 : IntervalIntegrable (fun t => (c 2 / d) ^ 2 * J γ t ^ 2) volume 0 d := ii (by fun_prop)
    have a4 : IntervalIntegrable (fun _ : ℝ => c 3 ^ 2) volume 0 d := by simp
    have a5 : IntervalIntegrable (fun t => 2 * (c 0 / d) * c 1 * (t * γ t ^ 2)) volume 0 d := ii (by fun_prop)
    have a6 : IntervalIntegrable (fun t => 2 * (c 0 / d) * (c 2 / d) * (t * γ t * J γ t)) volume 0 d := ii (by fun_prop)
    have a7 : IntervalIntegrable (fun t => 2 * (c 0 / d) * c 3 * (t * γ t)) volume 0 d := ii (by fun_prop)
    have a8 : IntervalIntegrable (fun t => 2 * c 1 * (c 2 / d) * (γ t * J γ t)) volume 0 d := ii (by fun_prop)
    have a9 : IntervalIntegrable (fun t => 2 * c 1 * c 3 * γ t) volume 0 d := ii (by fun_prop)
    have a10 : IntervalIntegrable (fun t => 2 * (c 2 / d) * c 3 * J γ t) volume 0 d := ii (by fun_prop)
    have b2 := a1.add a2
    have b3 := b2.add a3
    have b4 := b3.add a4
    have b5 := b4.add a5
    have b6 := b5.add a6
    have b7 := b6.add a7
    have b8 := b7.add a8
    have b9 := b8.add a9
    rw [integral_add b9 a10, integral_add b8 a9, integral_add b7 a8, integral_add b6 a7, integral_add b5 a6,
      integral_add b4 a5, integral_add b3 a4, integral_add b2 a3, integral_add a1 a2]
    simp only [intervalIntegral.integral_const_mul, intervalIntegral.integral_const, smul_eq_mul, sub_zero]
    have y1 : ∫ t in (0 : ℝ)..d, t ^ 2 * γ t ^ 2 = S₀ γ d := rfl
    have y2 : ∫ t in (0 : ℝ)..d, γ t ^ 2 = G γ d := rfl
    have y3 : ∫ t in (0 : ℝ)..d, J γ t ^ 2 = N γ d := rfl
    have y4 : ∫ t in (0 : ℝ)..d, t * γ t ^ 2 = S₁ γ d := rfl
    have y5 : ∫ t in (0 : ℝ)..d, γ t = J γ d := rfl
    have y6 : ∫ t in (0 : ℝ)..d, J γ t = B γ d := rfl
    rw [i1, i2, i3, y1, y2, y3, y4, y5, y6]; ring
  rw [ev] at pos
  refine le_of_le_of_eq (div_nonneg pos hd.le) ?_
  have eG : G γ d = P γ d + J γ d ^ 2 / d := by unfold P; ring
  rw [eG]
  simp only [dotProduct, mulVec, Pi.star_apply, star_trivial]
  simp [Fin.sum_univ_succ, Cut.T]
  field_simp
  ring

/-- `rateC + VV′ ≥ 0`. -/
theorem rateC_add_deriv (hγ : Continuous γ) {a d : ℝ} (ha : 0 ≤ a) (hd : 0 < d) :
    ∃ V', HasDerivAt (VV γ a) V' d ∧ 0 ≤ rateC γ a d + V' := by
  have H := scaledFlow hγ hd
  have i := hasDerivAt_id' d
  have h0 := Cut.v0_deriv H
  have h1 := Cut.v1_deriv H
  have h2 := Cut.v2_deriv H
  refine ⟨_, (((i.fun_pow 3).fun_mul h0).fun_add (((i.fun_pow 2).const_mul a).fun_mul h1)).fun_add
    ((i.const_mul (a ^ 2)).fun_mul h2), ?_⟩
  have A := Cut.inner (g := γ d) (r := a / d) (gramT_psd hγ hd) (div_nonneg (P_nonneg hγ hd) hd.le)
    (div_nonneg (N_nonneg hd) (by positivity)) (div_nonneg (S₀_nonneg hd) (by positivity))
    (div_nonneg (S₁_nonneg hd) (by positivity)) (by positivity)
  refine (mul_nonneg (sq_nonneg d) A).trans_eq ?_
  generalize Cut.v0 _ _ _ _ _ _ = x0
  generalize Cut.v1 _ _ _ _ _ _ = x1
  generalize Cut.v2 _ _ _ _ _ _ = x2
  generalize Cut.w0 _ _ _ _ _ _ _ = y0
  generalize Cut.w1 _ _ _ _ _ _ _ = y1
  generalize Cut.w2 _ _ _ _ _ _ _ = y2
  simp only [rateC]
  push_cast
  field_simp
  ring

/-- `rateC` in bounded variables. -/
noncomputable def rateCn (a : ℝ) (x : Fin 7 → ℝ) : ℝ :=
  x 0 ^ 2 * (x 3 * (x 5 + x 1 ^ 2 - x 4) + x 1 ^ 4 / 2) + a * x 0 * (2 * x 3 * (x 6 - x 1 * x 2)) + a ^ 2 * x 3 ^ 2

noncomputable def VVn (a : ℝ) (x : Fin 7 → ℝ) : ℝ :=
  x 0 ^ 2 * Cut.v0 (x 1) (x 2) (x 3) (x 4) (x 5) (x 6) + a * x 0 * Cut.v1 (x 1) (x 2) (x 3) (x 4) (x 5) (x 6)
    + a ^ 2 * Cut.v2 (x 1) (x 2) (x 3) (x 4) (x 5) (x 6)

theorem box7 (h : Profile γ C) {D d : ℝ} (hd : 0 < d) (hD : d ≤ D) (i : Fin 7) :
    |(![d, J γ d / d, B γ d / d ^ 2, P γ d / d, N γ d / d ^ 3, S₀ γ d / d ^ 3, S₁ γ d / d ^ 2] : Fin 7 → ℝ) i|
      ≤ D + C + C ^ 2 := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h.near hd
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  have D0 : 0 < D := by linarith
  have h8 : |d| ≤ D := by rwa [abs_of_pos hd]
  fin_cases i
  · exact h8.trans (by linarith)
  · exact h1.trans (by linarith)
  · exact h2.trans (by linarith)
  · exact h3.trans (by linarith)
  · exact h4.trans (by linarith)
  · exact h5.trans (by linarith)
  · exact h6.trans (by linarith)

theorem rateC_cont (h : Profile γ C) (a : ℝ) : ContinuousOn (rateC γ a) (Ioi 0) := by
  have cc : ∀ {f f' : ℝ → ℝ}, (∀ d, HasDerivAt f (f' d) d) → ContinuousOn f (Ioi 0) := fun hf d _ =>
    (hf d).continuousAt.continuousWithinAt
  have p := P_cont h.cont
  have j := cc (J_deriv h.cont)
  have b := cc (B_deriv h.cont)
  have n := cc (N_deriv h.cont)
  have s0 := cc (S₀_deriv h.cont)
  have s1 := cc (S₁_deriv h.cont)
  have i : ContinuousOn (fun d : ℝ => d) (Ioi 0) := continuousOn_id
  have ne : ∀ d ∈ Ioi (0 : ℝ), d ≠ 0 := fun d hd => ne_of_gt hd
  have ne2 : ∀ d ∈ Ioi (0 : ℝ), d ^ 2 ≠ 0 := fun d hd => pow_ne_zero 2 (ne d hd)
  have c : ∀ x : ℝ, ContinuousOn (fun _ : ℝ => x) (Ioi 0) := fun _ => continuousOn_const
  exact ((((p.fun_mul ((s0.fun_add ((j.fun_pow 2).fun_mul i)).fun_sub n)).div (i.fun_pow 2) ne2).fun_add
    ((j.fun_pow 4).div ((c 2).fun_mul (i.fun_pow 2)) fun d hd => mul_ne_zero two_ne_zero (ne2 d hd))).fun_add
    ((c a).fun_mul ((((c 2).fun_mul p).fun_mul (s1.fun_sub ((j.fun_mul b).div i ne))).div (i.fun_pow 2) ne2))).fun_add
    ((c (a ^ 2)).fun_mul ((p.fun_pow 2).div (i.fun_pow 2) ne2))

theorem rateC_bd (h : Profile γ C) (a : ℝ) {D : ℝ} : ∃ k, ∀ d, 0 < d → d ≤ D → |rateC γ a d| ≤ k := by
  obtain ⟨k, -, hk⟩ := box_bound (Ψ := rateCn a) (by unfold rateCn; fun_prop) (D + C + C ^ 2)
  refine ⟨k, fun d hd hD => ?_⟩
  have := hk _ (box7 h hd hD)
  refine le_of_eq_of_le ?_ this
  congr 1
  simp only [rateCn, rateC, Matrix.cons_val]
  field_simp

/-- **Inner part**: `∫₀^D rateC ≥ −VV(D)`. -/
theorem inner_ge (h : Profile γ C) {a D : ℝ} (ha : 0 ≤ a) (hD : 0 < D) :
    -VV γ a D ≤ ∫ d in (0 : ℝ)..D, rateC γ a d := by
  obtain ⟨k, hk⟩ := rateC_bd h a (D := D)
  have hc := rateC_cont h a
  have dF : ∀ d ∈ Ioc 0 D, HasDerivAt (fun d => ∫ t in (0 : ℝ)..d, rateC γ a t) (rateC γ a d) d := fun d hd =>
    deriv_of (k := k) hd.1 hc fun z hz hzd => hk z hz (hzd.trans hd.2)
  have ex : ∀ d ∈ Ioc 0 D, ∃ V', HasDerivAt (VV γ a) V' d ∧ 0 ≤ rateC γ a d + V' := fun d hd =>
    rateC_add_deriv h.cont ha hd.1
  choose! V' hV' using ex
  have mono : MonotoneOn (fun d => (∫ t in (0 : ℝ)..d, rateC γ a t) + VV γ a d) (Ioc 0 D) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioc 0 D)
      (fun d hd => ((dF d hd).fun_add (hV' d hd).1).continuousAt.continuousWithinAt) ?_ ?_
    · intro d hd; rw [interior_Ioc] at hd
      have hd := Ioo_subset_Ioc_self hd
      exact ((dF d hd).fun_add (hV' d hd).1).differentiableAt.differentiableWithinAt
    · intro d hd; rw [interior_Ioc] at hd
      have hd := Ioo_subset_Ioc_self hd
      rw [((dF d hd).fun_add (hV' d hd).1).deriv]; exact (hV' d hd).2
  obtain ⟨K, K0, hK⟩ := box_bound (Ψ := VVn a)
    (by unfold VVn Cut.v0 Cut.v1 Cut.v2; fun_prop) (D + C + C ^ 2)
  have lim : Tendsto (fun d => (∫ t in (0 : ℝ)..d, rateC γ a t) + VV γ a d) (𝓝[>] 0) (𝓝 0) := by
    have z : Tendsto (fun d => (k + K) * d) (𝓝[>] 0) (𝓝 0) := by
      have : Continuous fun d => (k + K) * d := by fun_prop
      have := (this.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0)); simpa using this
    refine squeeze_zero_norm' ?_ z
    filter_upwards [Ioc_mem_nhdsGT hD] with d hd
    have b1 := sup_bd (k := k) hd.1.le fun z hz hzd => hk z hz (hzd.trans hd.2)
    have b2 : |VV γ a d| ≤ K * d := by
      have := hK _ (box7 h hd.1 hd.2)
      have e : VV γ a d = d * VVn a ![d, J γ d / d, B γ d / d ^ 2, P γ d / d, N γ d / d ^ 3, S₀ γ d / d ^ 3,
          S₁ γ d / d ^ 2] := by simp only [VV, VVn, Matrix.cons_val]; ring
      rw [e, abs_mul, abs_of_pos hd.1, mul_comm]
      have := hd.1; gcongr
    rw [sub_zero] at b1
    exact (abs_add_le _ _).trans (by linarith)
  have : 0 ≤ (∫ t in (0 : ℝ)..D, rateC γ a t) + VV γ a D := by
    refine le_of_tendsto lim ?_
    filter_upwards [Ioc_mem_nhdsGT hD] with d hd
    exact mono hd ⟨hD, le_rfl⟩ hd.2
  linarith

/-- **Outer part**: `OO ≥ VV(D)`. -/
theorem outer_ge (h : Profile γ C) {a D : ℝ} (ha : 0 ≤ a) (hD : 0 < D) : VV γ a D ≤ OO γ a D := by
  set η := fun t => γ (D * t) with hη
  have H := dil_profile h hD
  rw [OO_scale γ a hD]
  have e : ∀ s, γ (D * s) = 1 * η s := fun s => by rw [one_mul]
  have hn := hD.ne'
  have hJ : ∀ s, J γ (D * s) = D * J η s := fun s => by have := scale_int e s; simpa [J] using this
  have hB : B γ (D * 1) = D * D * B η 1 := scale_int hJ 1
  have hN : N γ (D * 1) = D ^ 2 * D * N η 1 := scale_int (fun s => by rw [hJ]; ring) 1
  have h0 : S₀ γ (D * 1) = D ^ 2 * D * S₀ η 1 := scale_int (fun s => by rw [e]; ring) 1
  have h1 : S₁ γ (D * 1) = D * D * S₁ η 1 := scale_int (fun s => by rw [e]; ring) 1
  have hG : G γ (D * 1) = D * G η 1 := by
    have := scale_int (k := 1) (f := fun t => γ t ^ 2) (φ := fun t => η t ^ 2) (a := D) (fun s => by rw [e]; ring) 1
    simpa [G] using this
  have hJ1 := hJ 1
  rw [mul_one] at hJ1 hB hN h0 h1 hG
  have x1 : J γ D / D = J η 1 := by rw [hJ1]; field_simp
  have x2 : B γ D / D ^ 2 = B η 1 := by rw [hB]; field_simp
  have x3 : P γ D / D = P η 1 := by unfold P; rw [hG, hJ1]; field_simp
  have x4 : N γ D / D ^ 3 = N η 1 := by rw [hN]; field_simp
  have x5 : S₀ γ D / D ^ 3 = S₀ η 1 := by rw [h0]; field_simp
  have x6 : S₁ γ D / D ^ 2 = S₁ η 1 := by rw [h1]; field_simp
  have T := gramT_psd H.cont one_pos
  simp only [div_one, one_pow] at T
  have p := P_nonneg H.cont one_pos
  have m := N_nonneg (γ := η) one_pos
  have s0 := S₀_nonneg (γ := η) one_pos
  have s1 := S₁_nonneg (γ := η) one_pos
  have r : 0 ≤ a / D := by positivity
  obtain ⟨z1, z2⟩ := outer_zero H p
  have key : Cut.v0 (J η 1) (B η 1) (P η 1) (N η 1) (S₀ η 1) (S₁ η 1)
      + a / D * Cut.v1 (J η 1) (B η 1) (P η 1) (N η 1) (S₀ η 1) (S₁ η 1)
      + (a / D) ^ 2 * Cut.v2 (J η 1) (B η 1) (P η 1) (N η 1) (S₀ η 1) (S₁ η 1) ≤ OO η (a / D) 1 := by
    rcases le_total (N η 1) (S₀ η 1) with c | c
    · have := Cut.outer_pos T p m s0 s1 r c
      have o := outer_one H r (z1 c)
      linarith
    · have := Cut.outer_neg T p m s0 s1 r c
      have o := outer_one H r (z2 c)
      linarith
  have := mul_le_mul_of_nonneg_left key (by positivity : 0 ≤ D ^ 3)
  refine le_of_eq_of_le ?_ this
  unfold VV
  rw [x1, x2, x3, x4, x5, x6]; field_simp

/-- `Y`: primitive of `srcP − E e + ½e² − rateC`. -/
noncomputable def Yf (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  d * P γ d ^ 2 / 2 + 3 / 2 * a * P γ d ^ 2 + a ^ 2 * (P γ d / d * P γ d) - E γ ^ 2 * d / 2

set_option maxHeartbeats 3000000 in
/-- **The identity on one cone**: `Φ = ∫₀^D rateC + OO`. -/
theorem PhiC_eq {D' : ℝ} (h : LipProfile γ C D') {a D : ℝ} (ha : 0 < a) (hD : 0 < D)
    (ik : IntegrableOn (kern γ γ a) (Ioi 0)) (ip : IntegrableOn (selfPart γ γ a) (Ioi 0)) :
    PhiC γ a D = (∫ d in (0 : ℝ)..D, rateC γ a d) + OO γ a D := by
  have hp := h.toProfile
  have hC := h.C_nonneg
  obtain ⟨ck, dZ, Z0, -⟩ := cone_pack h h ha
  obtain ⟨k, hk⟩ := rateC_bd hp a (D := D)
  have hc := rateC_cont hp a
  have ct := hp.tail_continuousOn
  have r0 : ∀ {f : ℝ → ℝ}, IntegrableOn f (Ioi 0) → IntervalIntegrable f volume 0 D := fun hf =>
    (intervalIntegrable_iff_integrableOn_Ioc_of_le hD.le).2 (hf.mono_set fun _ h => h.1)
  have iR : IntervalIntegrable (rateC γ a) volume 0 D := ii_of hD.le hc hk
  have iT : IntervalIntegrable (fun t => E γ * tail γ t) volume 0 D := (continuous_const.mul ct).intervalIntegrable _ _
  have iT2 : IntervalIntegrable (fun t => 1 / 2 * tail γ t ^ 2) volume 0 D :=
    (continuous_const.mul (ct.pow 2)).intervalIntegrable _ _
  -- first part: on `(0,D)`
  have dY : ∀ d, 0 < d → HasDerivAt (Yf γ a) (srcP γ γ a d - E γ * tail γ d + 1 / 2 * tail γ d ^ 2 - rateC γ a d) d :=
    fun d hd => by
      have hn := hd.ne'
      have i := hasDerivAt_id' d
      have p := hp.P_deriv hd
      refine ((((i.fun_mul (p.fun_pow 2)).div_const 2).fun_add ((p.fun_pow 2).const_mul (3 / 2 * a))).fun_add
        (((p.fun_div i hn).fun_mul p).const_mul (a ^ 2))).fun_sub ((i.const_mul (E γ ^ 2)).div_const 2)
        |>.congr_deriv ?_
      have e : tail γ d = E γ - P γ d - J γ d ^ 2 / d := by unfold tail P; ring
      simp only [srcP, TwoField.brk, rateC, e]
      push_cast
      field_simp
      ring
  have Y0 : Tendsto (Yf γ a) (𝓝[>] 0) (𝓝 0) := by
    obtain ⟨p, -⟩ := TwoField.P_zero hp
    have i : Tendsto (fun d : ℝ => d) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
    have m : Tendsto (fun d => P γ d / d * P γ d) (𝓝[>] 0) (𝓝 0) := by
      refine squeeze_zero_norm' (a := fun d => C ^ 2 * |P γ d|) ?_ (by simpa using p.abs.const_mul (C ^ 2))
      filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
      rw [norm_mul]; exact mul_le_mul_of_nonneg_right (hp.near hd).2.2.1 (abs_nonneg _)
    have := ((((i.mul (p.pow 2)).div_const 2).add ((p.pow 2).const_mul (3 / 2 * a))).add
      (m.const_mul (a ^ 2))).sub ((i.const_mul (E γ ^ 2)).div_const 2)
    simp only [mul_zero, zero_div, add_zero, sub_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow] at this
    exact this
  have F1 := integral_eq_sub_of_hasDerivAt_of_tendsto (f := fun t => Zf γ γ a t + Yf γ a t)
    (f' := fun t => kern γ γ a t + selfPart γ γ a t - E γ * tail γ t + 1 / 2 * tail γ t ^ 2 - rateC γ a t) hD
    (fun t ht => ((dZ t ht.1).fun_add (dY t ht.1)).congr_deriv (by ring))
    ((((r0 ik).add (r0 ip)).sub iT).add iT2 |>.sub iR) (by simpa using Z0.add Y0)
    (((dZ D hD).fun_add (dY D hD)).continuousAt.tendsto.mono_left nhdsWithin_le_nhds)
  have f1 := integral_sub ((((r0 ik).add (r0 ip)).sub iT).add iT2) iR
  have f2 := integral_add (((r0 ik).add (r0 ip)).sub iT) iT2
  have f3 := integral_sub ((r0 ik).add (r0 ip)) iT
  have f4 := integral_add (r0 ik) (r0 ip)
  rw [f1, f2, f3, f4, intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, sub_zero] at F1
  -- second part: on `(D,∞)`
  have sub : Ioi D ⊆ Ioi 0 := Ioi_subset_Ioi hD.le
  have cs := slope_cont h.cont
  have cP := P_cont h.cont
  have cU : ContinuousOn (fun s => J γ s / s) (Ioi 0) :=
    (J_cont h.cont).continuousOn.div continuousOn_id fun _ h => ne_of_gt h
  obtain ⟨-, i0⟩ := h.weighted (X := fun _ => 1) (x := 1) continuousOn_const (by simp)
  obtain ⟨-, iA⟩ := h.weighted (X := fun s => ((a + s) * slope γ s) ^ 2) (x := ((a + 1) * (D' + 2 * C)) ^ 2)
    (((continuousOn_const.add continuousOn_id).mul cs).pow 2) fun s hs => by
      rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (scale_slope_bound h ha hs) 2
  obtain ⟨-, iJ2⟩ := h.weighted (X := fun s => (J γ s / s) ^ 2) (x := C ^ 2) (cU.pow 2) fun s hs => by
    rw [abs_pow]; exact pow_le_pow_left₀ (abs_nonneg _) (hp.near hs).1 2
  obtain ⟨-, iJ⟩ := h.weighted (X := fun s => J γ s / s) (x := C) cU fun s hs => (hp.near hs).1
  obtain ⟨-, iP⟩ := h.weighted (X := P γ) (x := C ^ 2) cP fun s hs => (hp.far hs).2.1
  obtain ⟨-, iP1⟩ := h.weighted (X := fun s => P γ s / s) (x := C ^ 2)
    (cP.div continuousOn_id fun _ h => ne_of_gt h) fun s hs => (hp.near hs).2.2.1
  simp only [mul_one] at i0
  replace i0 := i0.mono_set sub
  replace iA := iA.mono_set sub
  replace iJ2 := iJ2.mono_set sub
  replace iJ := iJ.mono_set sub
  replace iP := iP.mono_set sub
  replace iP1 := iP1.mono_set sub
  have iS := ip.mono_set sub
  set w0 := ∫ s in Ioi D, P γ s / s ^ 2 with hw0
  set wA := ∫ s in Ioi D, P γ s / s ^ 2 * ((a + s) * slope γ s) ^ 2 with hwA
  set wJ2 := ∫ s in Ioi D, P γ s / s ^ 2 * (J γ s / s) ^ 2 with hwJ2
  set wJ := ∫ s in Ioi D, P γ s / s ^ 2 * (J γ s / s) with hwJ
  set wP := ∫ s in Ioi D, P γ s / s ^ 2 * P γ s with hwP
  set wP1 := ∫ s in Ioi D, P γ s / s ^ 2 * (P γ s / s) with hwP1
  set wS := ∫ s in Ioi D, selfPart γ γ a s with hwS
  -- `OO` in these integrals
  have eO : OO γ a D = (S₀ γ D + D ^ 2 * tail γ D - N γ D) * w0
      + a * ((2 * S₁ γ D + 2 * D * tail γ D) * w0 - 2 * B γ D * wJ + D * wP)
      + a ^ 2 * (E γ * w0 - 1 / 2 * wP - D * wJ2 + D * wP1) := by
    have x : ∀ s, P γ s / s ^ 2 * ((S₀ γ D + D ^ 2 * tail γ D - N γ D)
        + a * (2 * S₁ γ D + 2 * D * tail γ D - 2 * J γ s * B γ D / s + D * P γ s)
        + a ^ 2 * (E γ - P γ s / 2 - D * J γ s ^ 2 / s ^ 2 + D * P γ s / s))
        = ((S₀ γ D + D ^ 2 * tail γ D - N γ D) + a * (2 * S₁ γ D + 2 * D * tail γ D) + a ^ 2 * E γ) * (P γ s / s ^ 2)
          + (-(2 * a * B γ D)) * (P γ s / s ^ 2 * (J γ s / s)) + (a * D - a ^ 2 / 2) * (P γ s / s ^ 2 * P γ s)
          + (-(a ^ 2 * D)) * (P γ s / s ^ 2 * (J γ s / s) ^ 2) + a ^ 2 * D * (P γ s / s ^ 2 * (P γ s / s)) :=
      fun s => by ring
    unfold OO
    simp only [x]
    have q1 := i0.const_mul ((S₀ γ D + D ^ 2 * tail γ D - N γ D) + a * (2 * S₁ γ D + 2 * D * tail γ D) + a ^ 2 * E γ)
    have q2 := q1.add (iJ.const_mul (-(2 * a * B γ D)))
    have q3 := q2.add (iP.const_mul (a * D - a ^ 2 / 2))
    have q4 := q3.add (iJ2.const_mul (-(a ^ 2 * D)))
    have r1 := MeasureTheory.integral_add q4 (iP1.const_mul (a ^ 2 * D))
    have r2 := MeasureTheory.integral_add q3 (iJ2.const_mul (-(a ^ 2 * D)))
    have r3 := MeasureTheory.integral_add q2 (iP.const_mul (a * D - a ^ 2 / 2))
    have r4 := MeasureTheory.integral_add q1 (iJ.const_mul (-(2 * a * B γ D)))
    simp only [Pi.add_apply] at r1 r2 r3 r4
    rw [r1, r2, r3, r4]
    simp only [MeasureTheory.integral_const_mul]
    rw [← hw0, ← hwJ, ← hwP, ← hwJ2, ← hwP1]; ring
  -- fundamental theorem on `(D,∞)`
  set f4 := fun τ => slope γ τ ^ 2 * (a + τ) / τ with hf4
  have c4 : ContinuousOn f4 (Ioi 0) :=
    ((cs.pow 2).mul (continuousOn_const.add continuousOn_id)).div continuousOn_id fun _ h => ne_of_gt h
  have i4 : IntegrableOn f4 (Ioi 0) := by
    have hD0 := h.D_nonneg
    refine integrable_of_bounds (r := -2) (k := D' ^ 2 * (a + 1)) (k' := (2 * C) ^ 2 * (a + 1)) (by norm_num) c4 ?_ ?_
    · intro d hd h1
      have hs := h.slope_near hd h1
      rw [hf4]; dsimp only
      rw [abs_div, abs_mul, abs_pow, abs_of_pos hd, abs_of_pos (by linarith : 0 < a + d), div_le_iff₀ hd]
      calc _ ≤ (D' * d) ^ 2 * (a + 1) := by gcongr
        _ = D' ^ 2 * (a + 1) * (d * d) := by ring
        _ ≤ D' ^ 2 * (a + 1) * (1 * d) := by gcongr
        _ = _ := by ring
    · intro d h1
      have hd : 0 < d := by linarith
      have hs := hp.slope_far h1
      rw [Real.rpow_neg hd.le, show d ^ (2 : ℝ) = d ^ 2 by norm_cast, hf4]; dsimp only
      rw [abs_div, abs_mul, abs_pow, abs_of_pos hd, abs_of_pos (by linarith : 0 < a + d)]
      calc _ ≤ (2 * C / d) ^ 2 * (a * d + d) / d := by gcongr; nlinarith
        _ = _ := by field_simp
  set M := fun t => ∫ τ in (0 : ℝ)..t, f4 τ with hM
  let V : ℝ → ℝ := fun s => -(a * ((E γ - P γ s) * M s)) - a * (E γ - P γ s) ^ 2 / 2 - a ^ 2 * ((E γ - P γ s) ^ 2 / (2 * s))
    + D * (P γ s ^ 2 / 2 + a * (P γ s ^ 2 / s) + a ^ 2 * (P γ s ^ 2 / (2 * s ^ 2))) + a ^ 2 * E γ ^ 2 / (2 * s)
  have dV : ∀ s ∈ Ici D, HasDerivAt V (selfPart γ γ a s + D * (P γ s / s ^ 2 * ((a + s) * slope γ s) ^ 2)
      - a * D * (P γ s / s ^ 2 * P γ s) - a ^ 2 * (E γ * (P γ s / s ^ 2) - 1 / 2 * (P γ s / s ^ 2 * P γ s))
      - a ^ 2 * D * (P γ s / s ^ 2 * (P γ s / s))) s := fun s hs => by
    have s0 : 0 < s := hD.trans_le hs
    have hn := s0.ne'
    have i := hasDerivAt_id' s
    have p := hp.P_deriv s0
    have q := p.const_sub (E γ)
    have dM : HasDerivAt M (slope γ s ^ 2 * (a + s) / s) s := prim_deriv c4 i4 s0
    have h2 : 2 * s ≠ 0 := by positivity
    have h3 : 2 * s ^ 2 ≠ 0 := by positivity
    refine ((((((q.fun_mul dM).const_mul a).fun_neg).fun_sub (((q.fun_pow 2).const_mul a).div_const 2)).fun_sub
      (((q.fun_pow 2).fun_div (i.const_mul 2) h2).const_mul (a ^ 2))).fun_add
      (((((p.fun_pow 2).div_const 2).fun_add (((p.fun_pow 2).fun_div i hn).const_mul a)).fun_add
        (((p.fun_pow 2).fun_div ((i.fun_pow 2).const_mul 2) h3).const_mul (a ^ 2))).const_mul D)).fun_add
      ((hasDerivAt_const s (a ^ 2 * E γ ^ 2)).fun_div (i.const_mul 2) h2) |>.congr_deriv ?_
    have eS : selfPart γ γ a s = a * slope γ s ^ 2 * M s := rfl
    rw [eS]
    simp only [slope]
    generalize M s = x
    push_cast
    field_simp
    ring
  have Vt : Tendsto V atTop (𝓝 (D * E γ ^ 2 / 2)) := by
    have inv : Tendsto (fun t : ℝ => t⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
    have pE := hp.P_tendsto
    have q : Tendsto (fun s => E γ - P γ s) atTop (𝓝 0) := by simpa using (tendsto_const_nhds (x := E γ)).sub pE
    have mt : Tendsto M atTop (𝓝 (∫ τ in Ioi (0 : ℝ), f4 τ)) := intervalIntegral_tendsto_integral_Ioi 0 i4 tendsto_id
    have := ((((q.mul mt).const_mul a).neg.sub (((q.pow 2).const_mul a).div_const 2)).sub
      (((q.pow 2).mul inv).const_mul (a ^ 2 / 2))).add
      ((((pE.pow 2).div_const 2).add (((pE.pow 2).mul inv).const_mul a)).add
        (((pE.pow 2).mul (inv.mul inv)).const_mul (a ^ 2 / 2)) |>.const_mul D) |>.add
      (inv.const_mul (a ^ 2 * E γ ^ 2 / 2))
    have e0 : -(a * (0 * ∫ τ in Ioi (0 : ℝ), f4 τ)) - a * 0 ^ 2 / 2 - a ^ 2 / 2 * (0 ^ 2 * 0)
        + D * (E γ ^ 2 / 2 + a * (E γ ^ 2 * 0) + a ^ 2 / 2 * (E γ ^ 2 * (0 * 0))) + a ^ 2 * E γ ^ 2 / 2 * 0
        = D * E γ ^ 2 / 2 := by ring
    rw [e0] at this
    refine this.congr fun s => ?_
    simp only [V, div_eq_mul_inv, mul_inv]; ring
  have iV := (((iS.add (iA.const_mul D)).sub (iP.const_mul (a * D))).sub
    (((i0.const_mul (E γ)).sub (iP.const_mul (1 / 2))).const_mul (a ^ 2))).sub (iP1.const_mul (a ^ 2 * D))
  have F2 := integral_Ioi_of_hasDerivAt_of_tendsto' dV iV Vt
  have g1 := MeasureTheory.integral_sub (((iS.add (iA.const_mul D)).sub (iP.const_mul (a * D))).sub
    (((i0.const_mul (E γ)).sub (iP.const_mul (1 / 2))).const_mul (a ^ 2))) (iP1.const_mul (a ^ 2 * D))
  have g2 := MeasureTheory.integral_sub ((iS.add (iA.const_mul D)).sub (iP.const_mul (a * D)))
    (((i0.const_mul (E γ)).sub (iP.const_mul (1 / 2))).const_mul (a ^ 2))
  have g3 := MeasureTheory.integral_sub (iS.add (iA.const_mul D)) (iP.const_mul (a * D))
  have g4 := MeasureTheory.integral_add iS (iA.const_mul D)
  have g5 := MeasureTheory.integral_sub (i0.const_mul (E γ)) (iP.const_mul (1 / 2))
  simp only [Pi.add_apply, Pi.sub_apply] at g1 g2 g3 g4 g5
  rw [g1, g2, g3, g4] at F2
  simp only [MeasureTheory.integral_const_mul] at F2 g5
  rw [g5, ← hwS, ← hwA, ← hwP, ← hw0, ← hwP1] at F2
  -- collect
  have split : ∫ t in Ioi (0 : ℝ), selfPart γ γ a t = (∫ t in (0 : ℝ)..D, selfPart γ γ a t) + wS := by
    rw [hwS, tail_int ip hD.le]; ring
  have eZ : Zf γ γ a D = (tail γ D * (D ^ 2 + 2 * a * D) + S₀ γ D + 2 * a * S₁ γ D) * w0 + D * wA
      - a ^ 2 * (D * wJ2) - 2 * a * (B γ D * wJ) - N γ D * w0
      + (a ^ 2 * ((E γ - P γ D) * (P γ D / D)) - a * ((E γ - P γ D) * M D) + a * ((E γ - P γ D) * P γ D)) := rfl
  have eV : V D = -(a * ((E γ - P γ D) * M D)) - a * (E γ - P γ D) ^ 2 / 2 - a ^ 2 * ((E γ - P γ D) ^ 2 / (2 * D))
    + D * (P γ D ^ 2 / 2 + a * (P γ D ^ 2 / D) + a ^ 2 * (P γ D ^ 2 / (2 * D ^ 2))) + a ^ 2 * E γ ^ 2 / (2 * D) := rfl
  have hn := hD.ne'
  unfold PhiC
  rw [split, eO]
  have t1 : (∫ t in (0 : ℝ)..D, kern γ γ a t) + (∫ t in (0 : ℝ)..D, selfPart γ γ a t)
      - E γ * (∫ t in (0 : ℝ)..D, tail γ t) + 1 / 2 * (∫ t in (0 : ℝ)..D, tail γ t ^ 2)
      = (∫ t in (0 : ℝ)..D, rateC γ a t) + Zf γ γ a D + Yf γ a D := by linarith
  have t2 : wS = D * E γ ^ 2 / 2 - V D - D * wA + a * D * wP + a ^ 2 * (E γ * w0 - 1 / 2 * wP) + a ^ 2 * D * wP1 := by
    linarith
  have t3 : Zf γ γ a D + Yf γ a D + wS - 1 / 2 * a * E γ ^ 2
      = (S₀ γ D + D ^ 2 * tail γ D - N γ D) * w0
      + a * ((2 * S₁ γ D + 2 * D * tail γ D) * w0 - 2 * B γ D * wJ + D * wP)
      + a ^ 2 * (E γ * w0 - 1 / 2 * wP - D * wJ2 + D * wP1) := by
    rw [t2, eV, eZ]; unfold Yf
    generalize M D = x
    field_simp; ring
  linarith

/-- **Positivity on one cone.** -/
theorem PhiC_nonneg {D' : ℝ} (h : LipProfile γ C D') {a D : ℝ} (ha : 0 < a) (hD : 0 < D)
    (ik : IntegrableOn (kern γ γ a) (Ioi 0)) (ip : IntegrableOn (selfPart γ γ a) (Ioi 0)) : 0 ≤ PhiC γ a D := by
  rw [PhiC_eq h ha hD ik ip]
  have := inner_ge h.toProfile ha.le hD
  have := outer_ge h.toProfile ha.le hD
  linarith

end Certificates
