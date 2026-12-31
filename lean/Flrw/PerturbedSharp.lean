import Flrw.PerturbedTorus

/-! # Controls: the hypotheses cannot be reduced to pointwise bounds of the components

`comparable_not_sufficient`: on `(0,∞) × ℝ` the metric `-dt² + f² dx²` with
`f = 1 / (t · clamp(3x/t² - 1))`, `clamp` = projection to `[1,3]`, satisfies `(1/3) t^{-1} ≤ f ≤ t^{-1}`. So it is comparable
to the exact metric with exponent `-1`. It has a continuous extension with a past boundary point over `x = 0`.
Its light cones vary by a fixed factor over the horizon distance, so `KasnerOn.cones` fails.

In the coordinates `U = t³`, `V = (x - t²)/t³` the metric is `2 dU dV / (3(2+3Vt)) + (t²/(2+3Vt))² dV²`. This is
continuous and not degenerate at `U = 0`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

theorem dmet_apply {n : ℕ} (N : V n → ℝ) (f : Fin n → V n → ℝ) (z u v : V n) :
    dmet N f z u v = -(N z ^ 2 * (u 0 * v 0)) + ∑ j : Fin n, f j z ^ 2 * (u j.succ * v j.succ) := by
  have : dmet N f z u v = -(N z ^ 2 * (u 0 * v 0)) + (∑ j, f j z ^ 2 •
      (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ).smulRight
        (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ) : V n →L[ℝ] V n →L[ℝ] ℝ) u v := rfl
  rw [this, _root_.sum_apply, _root_.sum_apply]
  rfl

/-- The coefficient of the example. -/
noncomputable def fex (z : V 1) : ℝ := 1 / (z 0 * max 1 (min 3 (3 * z 1 / z 0 ^ 2 - 1)))

theorem fex_bounds {z : V 1} (hz : z ∈ pos 1) : 1 / 3 * z 0 ^ (-1 : ℝ) ≤ fex z ∧ fex z ≤ 1 * z 0 ^ (-1 : ℝ) := by
  have h0 : 0 < z 0 := hz
  have h1 : 1 ≤ max 1 (min 3 (3 * z 1 / z 0 ^ 2 - 1)) := le_max_left _ _
  have h3 : max 1 (min 3 (3 * z 1 / z 0 ^ 2 - 1)) ≤ 3 := max_le (by norm_num) (min_le_left _ _)
  rw [Real.rpow_neg_one, fex]
  set m := max 1 (min 3 (3 * z 1 / z 0 ^ 2 - 1))
  constructor
  · rw [← one_div, ← one_div_mul_one_div_rev, one_div_mul_one_div_rev, one_div_mul_one_div_rev]
    exact one_div_le_one_div_of_le (by positivity) (by nlinarith)
  · rw [one_mul, ← one_div]
    exact one_div_le_one_div_of_le h0 (by nlinarith)

theorem fex_continuousOn : ContinuousOn fex (pos 1) := by
  have h0 : ∀ z ∈ pos 1, z 0 ≠ 0 := fun z hz => ne_of_gt hz
  refine continuousOn_const.div ?_ fun z hz => ?_
  · have c1 : ContinuousOn (fun z : V 1 => 3 * z 1 / z 0 ^ 2 - 1) (pos 1) :=
      ((continuous_const.mul (continuous_apply (1 : Fin 2))).continuousOn.div
        ((continuous_apply (0 : Fin 2)).pow 2).continuousOn fun z hz => pow_ne_zero 2 (h0 z hz)).sub continuousOn_const
    have c2 : Continuous fun s : ℝ => max 1 (min 3 s) := continuous_const.max (continuous_const.min continuous_id)
    exact (continuous_apply (0 : Fin 2)).continuousOn.mul (c2.comp_continuousOn c1)
  · exact mul_ne_zero (h0 z hz) (lt_of_lt_of_le one_pos (le_max_left _ _)).ne'

/-- `t = U^{1/3}` for `U > 0`, and `0` for `U ≤ 0`. -/
noncomputable def tex (z : V 1) : ℝ := max (z 0) 0 ^ (1 / 3 : ℝ)

theorem tex_continuous : Continuous tex :=
  ((continuous_apply 0).max continuous_const).rpow_const fun _ => Or.inr (by norm_num)

theorem tex_nonneg (z : V 1) : 0 ≤ tex z := Real.rpow_nonneg (le_max_right _ _) _

theorem tex_cube (z : V 1) : tex z ^ 3 = max (z 0) 0 := by
  rw [tex, ← Real.rpow_natCast, ← Real.rpow_mul (le_max_right _ _)]; norm_num

/-- The domain of the chart. -/
def Uex : Set (V 1) := {z | |z 1| < 1 ∧ z 0 < 1 / 27}

theorem tex_lt {z : V 1} (hz : z ∈ Uex) : tex z < 1 / 3 := by
  by_contra h
  have h1 := pow_le_pow_left₀ (by norm_num) (not_lt.1 h) 3
  rw [tex_cube] at h1
  have : max (z 0) 0 < 1 / 27 := max_lt hz.2 (by norm_num)
  norm_num at h1 this
  rcases h1 with h1 | h1 <;> linarith [hz.2]

/-- `2 + 3 V t`, between `1` and `3`. -/
noncomputable def sex (z : V 1) : ℝ := 2 + 3 * (z 1 * tex z)

theorem sex_bounds {z : V 1} (hz : z ∈ Uex) : 1 < sex z ∧ sex z < 3 := by
  have h1 : |z 1 * tex z| < 1 / 3 := by
    rw [abs_mul, abs_of_nonneg (tex_nonneg z)]
    calc |z 1| * tex z ≤ 1 * tex z := mul_le_mul_of_nonneg_right hz.1.le (tex_nonneg z)
      _ < 1 / 3 := by rw [one_mul]; exact tex_lt hz
  have := abs_lt.1 h1
  rw [sex]; constructor <;> linarith [this.1, this.2]

/-- The coordinate functions. -/
noncomputable def pr (i : Fin 2) : V 1 →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) i

/-- `dU dV + dV dU`. -/
noncomputable def T₁ : V 1 →L[ℝ] V 1 →L[ℝ] ℝ := (pr 0).smulRight (pr 1) + (pr 1).smulRight (pr 0)

/-- `dV²`. -/
noncomputable def T₂ : V 1 →L[ℝ] V 1 →L[ℝ] ℝ := (pr 1).smulRight (pr 1)

/-- The metric of the extension: `b (dU dV + dV dU) + w² dV²`, `b = 1/(3 s)`, `w = t²/s`. -/
noncomputable def gex : Met 1 := fun z => (1 / (3 * sex z)) • T₁ + (tex z ^ 2 / sex z) ^ 2 • T₂

theorem gex_apply (z u v : V 1) : gex z u v =
    1 / (3 * sex z) * (u 0 * v 1 + u 1 * v 0) + (tex z ^ 2 / sex z) ^ 2 * (u 1 * v 1) := rfl

theorem combo_cont {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] (A B : F) {a b : V 1 → ℝ} {s : Set (V 1)}
    (ha : ContinuousOn a s) (hb : ContinuousOn b s) : ContinuousOn (fun z => a z • A + b z • B) s :=
  (ha.smul continuousOn_const).add (hb.smul continuousOn_const)

theorem gex_cont : ContinuousOn gex Uex := by
  have hs : Continuous sex := continuous_const.add (continuous_const.mul ((continuous_apply 1).mul tex_continuous))
  have h0 : ∀ z ∈ Uex, sex z ≠ 0 := fun z hz => (one_pos.trans (sex_bounds hz).1).ne'
  have c1 : ContinuousOn (fun z => 1 / (3 * sex z)) Uex := continuousOn_const.div (continuous_const.mul hs).continuousOn
    fun z hz => mul_ne_zero three_ne_zero (h0 z hz)
  have c2 : ContinuousOn (fun z => (tex z ^ 2 / sex z) ^ 2) Uex :=
    (((tex_continuous.pow 2).continuousOn).div hs.continuousOn h0).pow 2
  exact combo_cont T₁ T₂ c1 c2

theorem gex_lorentz {z : V 1} (hz : z ∈ Uex) : LorentzAt gex z := by
  have hs := one_pos.trans (sex_bounds hz).1
  set b := 1 / (3 * sex z) with hb
  set c := (tex z ^ 2 / sex z) ^ 2 with hc
  have hb0 : 0 < b := by positivity
  -- `A u = (u₁ + u₀, …)` in a null basis `e_U`, `e_V - (c/2b) e_U`
  let r := √(1 / (2 * b))
  have hr : r ^ 2 * (2 * b) = 1 := by rw [Real.sq_sqrt (by positivity)]; field_simp
  have hr0 : r ≠ 0 := (Real.sqrt_pos.2 (by positivity)).ne'
  let L : V 1 →ₗ[ℝ] V 1 :=
    { toFun := fun u => ![r * (u 1 + u 0) - c / (2 * b) * (r * (u 1 - u 0)), r * (u 1 - u 0)]
      map_add' := fun u v => by funext i; fin_cases i <;> simp <;> ring
      map_smul' := fun a u => by funext i; fin_cases i <;> simp <;> ring }
  have hL0 : ∀ u, L u 0 = r * (u 1 + u 0) - c / (2 * b) * (r * (u 1 - u 0)) := fun _ => rfl
  have hL1 : ∀ u, L u 1 = r * (u 1 - u 0) := fun _ => rfl
  have key : ∀ u v, gex z (L u) (L v) = η u v := fun u v => by
    have e : η u v = -(u 0 * v 0) + u 1 * v 1 := by rw [η_eq]; simp [sdot]
    rw [gex_apply, hL0, hL0, hL1, hL1, ← hb, ← hc, e]
    have e2 : c / (2 * b) * (2 * b) = c := by field_simp
    linear_combination (u 1 * v 1 - u 0 * v 0) * hr - r ^ 2 * (u 1 - u 0) * (v 1 - v 0) * e2
  have hinj : Function.Injective L := by
    rw [injective_iff_map_eq_zero]
    intro u hu
    exact η_nondeg fun y => by rw [← key, hu]; simp
  let A := (LinearEquiv.ofInjectiveEndo L hinj).toContinuousLinearEquiv
  exact ⟨A, key⟩

/-- The coordinates `t = U^{1/3}`, `x = t² + V t³`. -/
noncomputable def ψex (z : V 1) : V 1 := vc (tex z) fun _ => tex z ^ 2 + z 1 * tex z ^ 3

theorem tex_pos {z : V 1} (hz : 0 < z 0) : 0 < tex z := Real.rpow_pos_of_pos (lt_max_of_lt_left hz) _

theorem tex_deriv {z : V 1} (hz : 0 < z 0) : ContDiffAt ℝ 1 tex z ∧
    HasFDerivAt tex ((1 / (3 * tex z ^ 2)) • ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) 0) z := by
  have e : tex =ᶠ[𝓝 z] fun y => y 0 ^ (1 / 3 : ℝ) := by
    filter_upwards [(continuous_apply 0).continuousAt.eventually (lt_mem_nhds hz)] with y hy
    rw [tex, max_eq_left (le_of_lt hy)]
  have h1 : HasFDerivAt (fun y : V 1 => y 0) (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) 0) z :=
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) 0).hasFDerivAt
  refine ⟨(ContDiffAt.rpow_const_of_ne (f := fun y : V 1 => y 0) (contDiffAt_pi.1 contDiffAt_id 0) hz.ne').congr_of_eventuallyEq e, ?_⟩
  refine ((h1.rpow_const (p := 1 / 3) (Or.inl hz.ne')).congr_of_eventuallyEq e).congr_fderiv ?_
  congr 1
  have ht : tex z = z 0 ^ (1 / 3 : ℝ) := by rw [tex, max_eq_left hz.le]
  have h2 : tex z ^ 2 = z 0 ^ (2 / 3 : ℝ) := by
    rw [ht, ← Real.rpow_natCast, ← Real.rpow_mul hz.le]; norm_num
  rw [h2, one_div (3 * _), mul_inv, ← Real.rpow_neg hz.le]; norm_num

theorem ψex_deriv {z : V 1} (hz : 0 < z 0) : ContDiffAt ℝ 1 ψex z ∧ ∀ u : V 1,
    fderiv ℝ ψex z u 0 = u 0 / (3 * tex z ^ 2) ∧
    fderiv ℝ ψex z u 1 = (2 * tex z + 3 * z 1 * tex z ^ 2) * (u 0 / (3 * tex z ^ 2)) + tex z ^ 3 * u 1 := by
  obtain ⟨h1, h2⟩ := tex_deriv hz
  have h3 : HasFDerivAt (fun y : V 1 => y 1) (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) 1) z :=
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 2 => ℝ) 1).hasFDerivAt
  have hs : ContDiffAt ℝ 1 ψex z := by
    refine contDiffAt_pi.2 fun i => ?_
    refine Fin.cases h1 (fun j => ?_) i
    exact (h1.pow 2).add ((by fun_prop : ContDiffAt ℝ 1 (fun y : V 1 => y 1) z).mul (h1.pow 3))
  refine ⟨hs, fun u => ?_⟩
  have hd := hasFDerivAt_pi'.1 (hs.differentiableAt (by norm_num)).hasFDerivAt
  constructor
  · have := (hd 0).unique h2
    have h4 := congrArg (fun A : V 1 →L[ℝ] ℝ => A u) this
    refine h4.trans ?_
    change 1 / (3 * tex z ^ 2) * u 0 = _; ring
  · have := (hd 1).unique ((h2.pow 2).add (h3.mul (h2.pow 3)))
    have h4 := congrArg (fun A : V 1 →L[ℝ] ℝ => A u) this
    refine h4.trans ?_
    simp only [add_apply, smul_apply, ContinuousLinearMap.proj_apply, smul_eq_mul]
    norm_num; ring

theorem ψex_isometry {z : V 1} (hz : z ∈ Uex) (h0 : 0 < z 0) (u v : V 1) :
    dmet (fun _ => 1) (fun _ => fex) (ψex z) (fderiv ℝ ψex z u) (fderiv ℝ ψex z v) = gex z u v := by
  have ht := tex_pos h0
  obtain ⟨hs1, hs3⟩ := sex_bounds hz
  have hf : fex (ψex z) = 1 / (tex z * sex z) := by
    have e : 3 * (ψex z) 1 / (ψex z) 0 ^ 2 - 1 = sex z := by
      change 3 * (tex z ^ 2 + z 1 * tex z ^ 3) / tex z ^ 2 - 1 = 2 + 3 * (z 1 * tex z)
      field_simp; ring
    rw [fex, e, min_eq_right hs3.le, max_eq_right hs1.le]; rfl
  obtain ⟨u0, u1⟩ := (ψex_deriv h0).2 u
  obtain ⟨v0, v1⟩ := (ψex_deriv h0).2 v
  rw [dmet_apply, Fin.sum_univ_one, hf, gex_apply]
  change -(1 ^ 2 * (fderiv ℝ ψex z u 0 * fderiv ℝ ψex z v 0)) +
    (1 / (tex z * sex z)) ^ 2 * (fderiv ℝ ψex z u 1 * fderiv ℝ ψex z v 1) = _
  rw [u0, u1, v0, v1]
  have e : 2 * tex z + 3 * z 1 * tex z ^ 2 = tex z * sex z := by rw [sex]; ring
  have hs0 : sex z ≠ 0 := (one_pos.trans hs1).ne'
  rw [e]
  field_simp
  ring

/-- The extension of the example. -/
theorem fex_pastPoint : ∃ (E : ExtChart (pos 1) (dmet (fun _ => 1) fun _ => fex)) (q : V 1), PastPoint E q 0 := by
  have hU : IsOpen Uex := (isOpen_lt (continuous_apply (1 : Fin 2)).abs continuous_const).inter
    (isOpen_lt (continuous_apply (0 : Fin 2)) continuous_const)
  let E : ExtChart (pos 1) (dmet (fun _ => 1) fun _ => fex) :=
    { U := Uex
      isOpen_U := hU
      g := gex
      cont := gex_cont
      lorentz := fun z hz => gex_lorentz hz
      W := Uex ∩ {z | 0 < z 0}
      isOpen_W := hU.inter (isOpen_lt continuous_const (continuous_apply 0))
      W_sub := inter_subset_left
      ψ := ψex
      smooth := fun z hz => (ψex_deriv hz.2).1
      maps := fun z hz => tex_pos hz.2
      inj := fun z hz y hy h => by
        have h0 : tex z = tex y := congrFun h 0
        have h1 : tex z ^ 2 + z 1 * tex z ^ 3 = tex y ^ 2 + y 1 * tex y ^ 3 := congrFun h 1
        have ht := tex_pos hy.2
        have e0 : z 0 = y 0 := by
          have := tex_cube z
          rw [h0, tex_cube, max_eq_left (le_of_lt hy.2), max_eq_left (le_of_lt hz.2)] at this; exact this.symm
        have e1 : z 1 = y 1 := by
          rw [h0] at h1
          exact mul_right_cancel₀ (pow_pos ht 3).ne' (add_left_cancel h1)
        funext i; fin_cases i
        exacts [e0, e1]
      isometry := fun z hz u v => ψex_isometry hz.1 hz.2 u v
      closed := fun x z Q hx hl hz hQ hlQ => by
        refine ⟨hz, ?_⟩
        have h1 := tendsto_nhds_unique (tendsto_pi_nhds.1 hlQ 0) ((tex_continuous.tendsto z).comp hl)
        by_contra h
        have h2 : tex z = 0 := by rw [tex, max_eq_right (not_lt.1 h)]; norm_num
        rw [h2] at h1
        exact absurd hQ (by change ¬ 0 < Q 0; rw [h1]; exact lt_irrefl _) }
  have hψ : Continuous ψex := by
    refine continuous_pi fun i => ?_
    refine Fin.cases tex_continuous (fun j => ?_) i
    exact (tex_continuous.pow 2).add ((continuous_apply 1).mul (tex_continuous.pow 3))
  have ht0 : tex 0 = 0 := by rw [tex]; norm_num
  have hψ0 : ψex 0 = vc 0 0 := by
    funext i; refine Fin.cases ht0 (fun j => ?_) i
    change tex 0 ^ 2 + (0 : V 1) 1 * tex 0 ^ 3 = 0; rw [ht0]; norm_num
  have hU0 : (0 : V 1) ∈ Uex := ⟨by simp, by simp⟩
  have hl : Tendsto ψex (𝓝[E.W] 0) (𝓝 (vc 0 0)) := by rw [← hψ0]; exact hψ.continuousAt.continuousWithinAt
  have hcl : (𝓝[E.W] (0 : V 1)).NeBot := by
    refine mem_closure_iff_nhdsWithin_neBot.1 (mem_closure_iff_seq_limit.2
      ⟨fun k => (1 / 28 * (1 / ((k : ℝ) + 1))) • (e0 : V 1), fun k => ?_, ?_⟩)
    · have h1 : 1 / ((k : ℝ) + 1) ≤ 1 := (div_le_one (by positivity)).2 (by linarith [Nat.cast_nonneg (α := ℝ) k])
      refine ⟨⟨?_, ?_⟩, ?_⟩
      · have : ((1 / 28 * (1 / ((k : ℝ) + 1))) • (e0 : V 1)) 1 = 0 := by simp [e0]
        change |((1 / 28 * (1 / ((k : ℝ) + 1))) • (e0 : V 1)) 1| < 1
        rw [this]; simp
      · change ((1 / 28 * (1 / ((k : ℝ) + 1))) • (e0 : V 1)) 0 < 1 / 27
        rw [smul_e0_zero]; linarith
      · change 0 < ((1 / 28 * (1 / ((k : ℝ) + 1))) • (e0 : V 1)) 0
        rw [smul_e0_zero]; positivity
    · have := ((tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul (1 / 28)).smul_const (e0 : V 1)
      rwa [mul_zero, zero_smul] at this
  exact ⟨E, 0, hU0, fun h => absurd h.2 (lt_irrefl (0 : ℝ)), by simpa using tendsto_pi_nhds.1 hl 0, hl.mapClusterPt⟩

/-- **Pointwise comparability with an exact solution is not sufficient.** The metric is `-dt² + f² dx²` on `t > 0`,
`x ∈ ℝ`, with `f` continuous and `(1/3) t^{-1} ≤ f ≤ t^{-1}`. -/
theorem comparable_not_sufficient : ∃ f : V 1 → ℝ, ContinuousOn f (pos 1) ∧
    (∀ z ∈ pos 1, 1 / 3 * z 0 ^ (-1 : ℝ) ≤ f z ∧ f z ≤ 1 * z 0 ^ (-1 : ℝ)) ∧
    ∃ (E : ExtChart (pos 1) (dmet (fun _ => 1) fun _ => f)) (q : V 1), PastPoint E q 0 :=
  ⟨fex, fex_continuousOn, fun _ hz => fex_bounds hz, fex_pastPoint⟩

/-- So the example does not have the bounds `KasnerNear`. The conditions `speed` and `expand` follow
from `fex_bounds` (with `a = -1`, `C = 3`, `κ = 1`, `c = 1/9`; not stated in Lean), so `cones` cannot be omitted. -/
theorem fex_not_kasnerNear : ¬ KasnerNear (pos 1) (dmet (fun _ => 1) fun _ => fex) 0 := fun h => by
  obtain ⟨E, q, hq⟩ := fex_pastPoint
  exact no_past_point subset_rfl h E q hq

end Flrw.Gen
