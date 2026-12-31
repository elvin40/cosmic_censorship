import Flrw.Conformal

/-! # A continuous metric near a point where it is the Minkowski metric

Lemma 5(a) of `feedback/VOLUME_BLIND.md`, with the localization of Lemma 1: if `g` is continuous at
`0` and `g 0 = m₀`, then `r⁻¹ d_g(r X, r Y) → d₀(X,Y)` as `r → 0`, in the sense of continuous
convergence on bounded sets, and the rescaled diamonds converge to the Minkowski diamond. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

/-- The linear map `(T,X) ↦ (√(1+ε) T, √(1-ε) X)`. -/
noncomputable def scale (ε : ℝ) : V n →L[ℝ] V n :=
  ContinuousLinearMap.pi fun i => (if i = 0 then √(1 + ε) else √(1 - ε)) •
    ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i

theorem scale_zero (ε : ℝ) (z : V n) : scale ε z 0 = √(1 + ε) * z 0 := by simp [scale]

theorem scale_succ (ε : ℝ) (z : V n) (i : Fin n) : scale ε z i.succ = √(1 - ε) * z i.succ := by
  simp [scale]

theorem η_scale {ε : ℝ} (h : |ε| ≤ 1) (z : V n) :
    η (scale ε z) (scale ε z) = -((1 + ε) * z 0 ^ 2) + (1 - ε) * sdot z z := by
  have h1 := abs_le.1 h
  have e1 := Real.mul_self_sqrt (show 0 ≤ 1 + ε by linarith)
  have e2 := Real.mul_self_sqrt (show 0 ≤ 1 - ε by linarith)
  rw [η_eq, scale_zero]
  have : sdot (scale ε z) (scale ε z) = (1 - ε) * sdot z z := by
    simp only [sdot, scale_succ, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by linear_combination z i.succ * z i.succ * e2
  rw [this]; linear_combination -(z 0 ^ 2) * e1

theorem scale_id (z : V n) : scale 0 z = z := by
  funext i; refine Fin.cases ?_ (fun j => ?_) i
  · rw [scale_zero]; simp
  · rw [scale_succ]; simp

theorem tendsto_scale {α : Type*} {l : Filter α} {e : α → ℝ} {f : α → V n} {z : V n}
    (he : Tendsto e l (𝓝 0)) (hf : Tendsto f l (𝓝 z)) :
    Tendsto (fun a => scale (e a) (f a)) l (𝓝 z) := by
  rw [← scale_id z]
  refine tendsto_pi_nhds.2 fun i => ?_
  have h2 := tendsto_pi_nhds.1 hf
  refine Fin.cases ?_ (fun j => ?_) i
  · simp only [scale_zero]; exact ((he.const_add 1).sqrt).mul (h2 0)
  · simp only [scale_succ]; exact ((he.const_sub 1).sqrt).mul (h2 _)

/-- `|g_z(v,v) - m₀(v,v)| ≤ ε |v|²`. -/
def Near (g : Met n) (ε : ℝ) (z : V n) : Prop :=
  ∀ v : V n, |g z v v - η v v| ≤ ε * (v 0 ^ 2 + sdot v v)

theorem Near.fut {g : Met n} {ε : ℝ} {z v : V n} (h : Near g ε z) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2)
    (hv : FutAt g z v) : Fut (scale ε v) ∧ √(-g z v v) ≤ len (scale ε v) := by
  have h2 := (abs_le.1 (h v)).1
  have e := η_scale (z := v) (abs_le.2 ⟨by linarith, by linarith⟩ : |ε| ≤ 1)
  have h3 : η (scale ε v) (scale ε v) ≤ g z v v := by rw [e, ]; rw [η_eq] at h2; nlinarith
  refine ⟨⟨by rw [scale_zero]; exact mul_pos (Real.sqrt_pos.2 (by linarith)) hv.1,
    h3.trans_lt hv.2⟩, Real.sqrt_le_sqrt (by linarith)⟩

theorem Near.of_fut {g : Met n} {ε : ℝ} {z v : V n} (h : Near g ε z) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2)
    (hv : Fut (scale (-ε) v)) : FutAt g z v ∧ len (scale (-ε) v) ≤ √(-g z v v) := by
  have h2 := (abs_le.1 (h v)).2
  have e := η_scale (z := v) (abs_le.2 ⟨by linarith, by linarith⟩ : |-ε| ≤ 1)
  have h3 : g z v v ≤ η (scale (-ε) v) (scale (-ε) v) := by rw [e]; rw [η_eq] at h2; nlinarith
  have h4 := hv.1
  rw [scale_zero] at h4
  exact ⟨⟨(mul_pos_iff_of_pos_left (Real.sqrt_pos.2 (by linarith))).1 h4, h3.trans_lt hv.2⟩,
    Real.sqrt_le_sqrt (by linarith)⟩

section curves
variable {g : Met n} {U : Set (V n)} {γ : ℝ → V n} {x y : V n} {ε : ℝ}

/-- A `g`-timelike curve is timelike for the wider flat cone. -/
theorem TL.scale (h : TL g U γ x y) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, Near g ε (γ t)) :
    TL flat univ (scale ε ∘ γ) (Flrw.scale ε x) (Flrw.scale ε y) :=
  h.map (fun _ _ => (Flrw.scale ε).contDiff.contDiffAt) (fun _ _ => mem_univ _) fun t ht v hv => by
    rw [(Flrw.scale ε).fderiv]; exact ((hn t ht).fut h0 h1 hv).1

/-- Upper bound for the length. -/
theorem TL.length_le_scale (h : TL g U γ x y) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, Near g ε (γ t)) :
    length g (fun _ => 1) γ ≤ d0 (Flrw.scale ε x) (Flrw.scale ε y) := by
  have hs := h.scale h0 h1 hn
  have hf := hs.fut
  have hu := fut_unit hf
  let ℓ : V n →L[ℝ] ℝ := (lin (unit (Flrw.scale ε y - Flrw.scale ε x))).comp (Flrw.scale ε)
  have hlu : len (unit (Flrw.scale ε y - Flrw.scale ε x)) = 1 := by rw [len, η_unit hf]; simp
  have := h.length_le (Ω := fun _ => 1) (F := ℓ) (fun _ _ => ℓ.contDiff.contDiffAt)
    (fun _ _ => zero_le_one) (fun t ht v hv => by
      rw [ℓ.fderiv, one_mul]
      obtain ⟨a1, a2⟩ := (hn t ht).fut h0 h1 hv
      have a3 := len_mul_le a1.cfut hu.cfut
      rw [hlu, mul_one, ← lin_apply] at a3
      exact a2.trans a3)
  refine this.trans (le_of_eq ?_)
  rw [d0_of_fut hf, ← map_sub]
  change lin _ (Flrw.scale ε (y - x)) = _
  rw [map_sub, lin_apply]
  have h3 := hf.len_pos
  have h2 := len_sq hf.2.le
  simp only [unit, map_smul, smul_eq_mul]
  field_simp; linarith

/-- Lower bound for the separation by the straight segment. -/
theorem le_sep_scale (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) (hg : ContinuousOn g U)
    (hn : ∀ z ∈ U, Near g (1 / 2) z)
    (hU : ∀ t ∈ Icc (0 : ℝ) 1, x + t • (y - x) ∈ U ∧ Near g ε (x + t • (y - x)))
    (hf : Fut (Flrw.scale (-ε) (y - x))) :
    TL g U (fun t : ℝ => x + t • (y - x)) x y ∧
      len (Flrw.scale (-ε) (y - x)) ≤ sep g U (fun _ => 1) x y := by
  have hs : TL g U (fun t : ℝ => x + t • (y - x)) x y :=
    TL.seg (fun t ht => (hU t ht).1) fun t ht => ((hU t ht).2.of_fut h0 h1 hf).1
  refine ⟨hs, le_trans ?_ (le_sep (B := d0 (Flrw.scale (1 / 2) x) (Flrw.scale (1 / 2) y))
    (fun γ hγ => hγ.length_le_scale (by norm_num) le_rfl fun t ht => hn _ (hγ.mem t ht)) hs)⟩
  rw [length, deriv_seg]
  have e : len (Flrw.scale (-ε) (y - x)) = ∫ _ in (0 : ℝ)..1, len (Flrw.scale (-ε) (y - x)) := by simp
  rw [e]
  refine intervalIntegral.integral_mono_on zero_le_one (by simp)
    (ContinuousOn.intervalIntegrable ?_) fun t ht => ?_
  · rw [uIcc_of_le zero_le_one]
    have hc : ContinuousOn (fun t : ℝ => g (x + t • (y - x))) (Icc 0 1) :=
      hg.comp (by fun_prop) fun t ht => (hU t ht).1
    exact continuousOn_const.mul ((hc.clm_apply continuousOn_const).clm_apply
      continuousOn_const).neg.sqrt
  · rw [one_mul]; exact ((hU t ht).2.of_fut h0 h1 hf).2

end curves

/-- The metric of a chart at a boundary point: a neighborhood `U` of `0`, `g` continuous on `U`,
`g 0 = m₀`, and `g` close to `m₀` on `U`. -/
structure NearMinkowski (g : Met n) (U : Set (V n)) : Prop where
  nhds : U ∈ 𝓝 0
  cont : ContinuousOn g U
  zero : g 0 = ηL
  near : ∀ z ∈ U, Near g (1 / 2) z

/-- Points between `0` and `P` for the `g`-timelike curves in `U`: the open diamond. -/
def dia (g : Met n) (U : Set (V n)) (P : V n) : Set (V n) :=
  {z | (∃ γ, TL g U γ 0 z) ∧ ∃ γ, TL g U γ z P}

theorem norm_sq_le (v : V n) : ‖v‖ ^ 2 ≤ v 0 ^ 2 + sdot v v := by
  have h0 := sdot_self_nonneg v
  have h : ‖v‖ ≤ √(v 0 ^ 2 + sdot v v) := by
    refine (pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _)).2 fun i => Real.abs_le_sqrt ?_
    refine Fin.cases (by linarith) (fun j => ?_) i
    have : v j.succ * v j.succ ≤ sdot v v :=
      Finset.single_le_sum (f := fun i : Fin n => v i.succ * v i.succ)
        (fun _ _ => mul_self_nonneg _) (Finset.mem_univ j)
    nlinarith [sq_nonneg (v 0)]
  calc ‖v‖ ^ 2 ≤ √(v 0 ^ 2 + sdot v v) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) h 2
    _ = _ := Real.sq_sqrt (by positivity)

/-- Size of a vector in the wide cone. -/
theorem norm_le_of_cfut {v : V n} (h : CFut (scale (1 / 2) v)) : 0 ≤ v 0 ∧ ‖v‖ ≤ 2 * v 0 := by
  have h1 := h.1
  rw [scale_zero] at h1
  have h2 : 0 ≤ v 0 := nonneg_of_mul_nonneg_right h1 (Real.sqrt_pos.2 (by norm_num))
  have h3 := h.2
  rw [η_scale (by norm_num [abs_le])] at h3
  refine ⟨h2, (abs_le_of_sq_le_sq' (by linarith [norm_sq_le v]) (by linarith)).2⟩

namespace NearMinkowski

variable {g : Met n} {U : Set (V n)} (H : NearMinkowski g U)
include H

set_option maxSynthPendingDepth 4 in
theorem near_small {ε : ℝ} (hε : 0 < ε) : ∃ R > 0, ∀ z : V n, ‖z‖ < R → z ∈ U ∧ Near g ε z := by
  have h1 : ContinuousAt g 0 := H.cont.continuousAt H.nhds
  have h2 := (Metric.tendsto_nhds.1 h1.tendsto ε hε).and H.nhds
  obtain ⟨R, hR, h3⟩ := Metric.eventually_nhds_iff.1 h2
  refine ⟨R, hR, fun z hz => ?_⟩
  obtain ⟨h4, h5⟩ := h3 (y := z) (by simpa using hz)
  refine ⟨h5, fun v => ?_⟩
  rw [H.zero, dist_eq_norm] at h4
  obtain ⟨A, hA⟩ : ∃ A : V n →L[ℝ] V n →L[ℝ] ℝ, A = g z - ηL := ⟨_, rfl⟩
  have h6 : g z v v - η v v = A v v := by rw [hA]; rfl
  rw [← hA] at h4
  rw [h6, ← Real.norm_eq_abs]
  calc ‖A v v‖ ≤ ‖A‖ * ‖v‖ * ‖v‖ := A.le_opNorm₂ v v
    _ = ‖A‖ * ‖v‖ ^ 2 := by ring
    _ ≤ ε * (v 0 ^ 2 + sdot v v) := mul_le_mul h4.le (norm_sq_le v) (sq_nonneg _) hε.le

/-- **Localization (Lemma 1).** Curves in `U` between points of size `2r` have size at most `10r`. -/
theorem curve_small {r : ℝ} {x y : V n} (hx : ‖x‖ ≤ 2 * r) (hy : ‖y‖ ≤ 2 * r)
    {γ : ℝ → V n} (h : TL g U γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : ‖γ t‖ ≤ 10 * r := by
  have hs := h.scale (ε := 1 / 2) (by norm_num) le_rfl fun t ht => H.near _ (h.mem t ht)
  have h1 := hs.after ht
  have h2 := hs.before ht
  simp only [Function.comp, ← map_sub] at h1 h2
  obtain ⟨_, b1⟩ := norm_le_of_cfut h1
  obtain ⟨a2, _⟩ := norm_le_of_cfut h2
  have h3 := (abs_le.1 ((norm_le_pi_norm x 0).trans hx)).1
  have h4 := (abs_le.1 ((norm_le_pi_norm y 0).trans hy)).2
  simp only [Pi.sub_apply] at b1 a2
  have h5 : γ t = x + (γ t - x) := by abel
  rw [h5]
  exact (norm_add_le _ _).trans (by linarith)

/-- Two-sided bound for the rescaled separation at small scales. -/
theorem eventually_sandwich {ε : ℝ} (hε : 0 < ε) (hε' : ε ≤ 1 / 2) : ∀ᶠ r : ℝ in 𝓝[>] 0,
    0 < r ∧ ∀ X Y : V n, ‖X‖ ≤ 2 → ‖Y‖ ≤ 2 →
      (∀ γ, TL g U γ (r • X) (r • Y) → Fut (scale ε (Y - X))) ∧
      (Fut (scale (-ε) (Y - X)) → ∃ γ, TL g U γ (r • X) (r • Y)) ∧
      d0 (scale (-ε) X) (scale (-ε) Y) ≤ r⁻¹ * sep g U (fun _ => 1) (r • X) (r • Y) ∧
      r⁻¹ * sep g U (fun _ => 1) (r • X) (r • Y) ≤ d0 (scale ε X) (scale ε Y) := by
  obtain ⟨R, hR, hz⟩ := H.near_small hε
  have h1 : ∀ᶠ r : ℝ in 𝓝[>] 0, r < R / 20 :=
    (tendsto_id.mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds (by positivity))
  filter_upwards [h1, self_mem_nhdsWithin] with r hr hr0
  have hr0 : 0 < r := hr0
  refine ⟨hr0, fun X Y hX hY => ?_⟩
  have sz : ∀ Z : V n, ‖Z‖ ≤ 2 → ‖r • Z‖ ≤ 2 * r := fun Z hZ => by
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos hr0]; nlinarith
  have hd : ∀ e : ℝ, d0 (scale e (r • X)) (scale e (r • Y)) = r * d0 (scale e X) (scale e Y) := by
    intro e
    by_cases h : Fut (scale e Y - scale e X)
    · have h2 : scale e (r • Y) - scale e (r • X) = r • (scale e Y - scale e X) := by
        rw [map_smul, map_smul, smul_sub]
      rw [d0_of_fut h, d0_of_fut (by rw [h2]; exact h.smul hr0), h2, len_smul _ hr0.le]
    · have h2 : ¬ Fut (scale e (r • Y) - scale e (r • X)) := fun h3 => h (by
        rw [map_smul, map_smul, ← smul_sub] at h3
        have := h3.smul (inv_pos.2 hr0)
        rwa [smul_smul, inv_mul_cancel₀ hr0.ne', one_smul] at this)
      rw [d0_eq_zero h, d0_eq_zero h2, mul_zero]
  have hcurve : ∀ γ, TL g U γ (r • X) (r • Y) → ∀ t ∈ Icc (0 : ℝ) 1, Near g ε (γ t) := fun γ hγ t ht =>
    (hz _ ((H.curve_small (sz X hX) (sz Y hY) hγ ht).trans_lt (by linarith))).2
  have hseg : ∀ t ∈ Icc (0 : ℝ) 1, r • X + t • (r • Y - r • X) ∈ U ∧
      Near g ε (r • X + t • (r • Y - r • X)) := fun t ht => by
    have e : r • X + t • (r • Y - r • X) = (1 - t) • (r • X) + t • (r • Y) := by module
    refine hz _ (lt_of_le_of_lt (b := 4 * r) ?_ (by linarith))
    rw [e]
    refine (norm_add_le _ _).trans ?_
    rw [norm_smul (1 - t), norm_smul t, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg ht.1,
      abs_of_nonneg (by linarith [ht.2] : 0 ≤ 1 - t)]
    nlinarith [sz X hX, sz Y hY, ht.1, ht.2, norm_nonneg (r • X), norm_nonneg (r • Y)]
  have hs2 : r • Y - r • X = r • (Y - X) := (smul_sub _ _ _).symm
  have lower : Fut (scale (-ε) (Y - X)) → _ := fun h =>
    le_sep_scale (x := r • X) (y := r • Y) hε.le hε' H.cont H.near hseg
      (by rw [hs2, map_smul]; exact h.smul hr0)
  refine ⟨fun γ hγ => ?_, fun h => ⟨_, (lower h).1⟩, ?_, ?_⟩
  · have := (hγ.scale hε.le hε' (hcurve γ hγ)).fut
    rw [← map_sub, hs2, map_smul] at this
    have := this.smul (inv_pos.2 hr0)
    rwa [smul_smul, inv_mul_cancel₀ hr0.ne', one_smul] at this
  · rw [← div_eq_inv_mul, le_div_iff₀' hr0]
    by_cases h : Fut (scale (-ε) (Y - X))
    · have h2 := (lower h).2
      rw [hs2, map_smul, len_smul _ hr0.le] at h2
      rwa [d0_of_fut (by rwa [← map_sub]), ← map_sub]
    · rw [d0_eq_zero (by rwa [← map_sub]), mul_zero]
      refine Real.sSup_nonneg ?_
      rintro _ ⟨γ, _, rfl⟩
      exact intervalIntegral.integral_nonneg zero_le_one fun t _ =>
        mul_nonneg zero_le_one (Real.sqrt_nonneg _)
  · rw [← div_eq_inv_mul, div_le_iff₀' hr0, ← hd]
    exact sep_le (d0_nonneg _ _) fun γ hγ => hγ.length_le_scale hε.le hε' (hcurve γ hγ)

/-- **Lemma 5(a).** The rescaled separations converge to the Minkowski separation. -/
theorem contConv : ContConv (𝓝[>] (0 : ℝ)) (Metric.closedBall (0 : V n) 2)
    (fun r X Y => r⁻¹ * sep g U (fun _ => 1) (r • X) (r • Y)) d0 := by
  intro X hX Y hY
  rw [Metric.tendsto_nhds]
  intro e he
  have cont : ∀ s : ℝ, Tendsto (fun q : ℝ × V n × V n => d0 (scale (s * q.1) q.2.1)
      (scale (s * q.1) q.2.2)) (𝓝 0 ×ˢ (𝓝 X ×ˢ 𝓝 Y)) (𝓝 (d0 X Y)) := by
    intro s
    have t0 : Tendsto (fun q : ℝ × V n × V n => s * q.1) (𝓝 0 ×ˢ (𝓝 X ×ˢ 𝓝 Y)) (𝓝 0) := by
      simpa using (tendsto_fst (f := 𝓝 (0 : ℝ)) (g := 𝓝 X ×ˢ 𝓝 Y)).const_mul s
    have t1 := tendsto_scale t0 (tendsto_fst.comp (tendsto_snd (f := 𝓝 (0 : ℝ)) (g := 𝓝 X ×ˢ 𝓝 Y)))
    have t2 := tendsto_scale t0 (tendsto_snd.comp (tendsto_snd (f := 𝓝 (0 : ℝ)) (g := 𝓝 X ×ˢ 𝓝 Y)))
    have a1 := (continuous_d0 (n := n)).tendsto (X, Y)
    have a2 := t1.prodMk_nhds t2
    have a3 := a1.comp a2
    exact a3
  have h1 := (Metric.tendsto_nhds.1 (cont 1) e he).and (Metric.tendsto_nhds.1 (cont (-1)) e he)
  obtain ⟨pa, ha, pb, hb, hab⟩ := eventually_prod_iff.1 h1
  obtain ⟨ε, h2, h3, h4⟩ := ((ha.filter_mono nhdsWithin_le_nhds).and
    (Ioo_mem_nhdsGT (show (0 : ℝ) < 1 / 2 by norm_num))).exists
  have hK : ∀ᶠ p : V n × V n in 𝓝[Metric.closedBall 0 2] X ×ˢ 𝓝[Metric.closedBall 0 2] Y,
      p.1 ∈ Metric.closedBall (0 : V n) 2 ∧ p.2 ∈ Metric.closedBall (0 : V n) 2 :=
    prod_mem_prod self_mem_nhdsWithin self_mem_nhdsWithin
  have hb' := hb.filter_mono (prod_mono (nhdsWithin_le_nhds (s := Metric.closedBall 0 2))
    (nhdsWithin_le_nhds (s := Metric.closedBall 0 2)))
  filter_upwards [(H.eventually_sandwich h3 h4.le).prod_mk (hb'.and hK)] with q ⟨⟨_, hq⟩, hq1, hq2, hq3⟩
  obtain ⟨_, _, l, u⟩ := hq q.2.1 q.2.2 (by simpa using hq2) (by simpa using hq3)
  have h5 := hab h2 hq1
  simp only [one_mul, neg_one_mul, Real.dist_eq] at h5
  have h6 := (abs_lt.1 h5.1).2
  have h7 := (abs_lt.1 h5.2).1
  rw [Real.dist_eq, abs_lt]; constructor <;> linarith

/-- The rescaled diamonds are bounded. -/
theorem dia_bdd {r : ℝ} (hr : 0 < r) {X : V n} (hX : r • X ∈ dia g U (r • e0)) : ‖X‖ ≤ 2 := by
  obtain ⟨⟨γ, hγ⟩, ⟨γ', hγ'⟩⟩ := hX
  have h1 := (hγ.scale (ε := 1 / 2) (by norm_num) le_rfl fun t ht => H.near _ (hγ.mem t ht)).fut
  have h2 := (hγ'.scale (ε := 1 / 2) (by norm_num) le_rfl fun t ht => H.near _ (hγ'.mem t ht)).fut
  rw [← map_sub, sub_zero, map_smul] at h1
  rw [← map_sub, ← smul_sub, map_smul] at h2
  have h1 := h1.smul (inv_pos.2 hr)
  have h2 := h2.smul (inv_pos.2 hr)
  rw [smul_smul, inv_mul_cancel₀ hr.ne', one_smul] at h1 h2
  obtain ⟨_, a1⟩ := norm_le_of_cfut h1.cfut
  obtain ⟨a2, _⟩ := norm_le_of_cfut h2.cfut
  simp [e0] at a2
  linarith

omit H in
theorem e0_norm : ‖(e0 : V n)‖ ≤ 2 := by
  refine (pi_norm_le_iff_of_nonneg zero_le_two).2 fun i => ?_
  by_cases h : i = 0 <;> simp [e0, h]

/-- Points of `J` are finally in the rescaled diamonds. -/
theorem mem_dia {X : V n} (hX : X ∈ diamond n) : ∀ᶠ r : ℝ in 𝓝[>] 0, r • X ∈ dia g U (r • e0) := by
  have t : ∀ z : V n, Fut z → ∀ᶠ ε : ℝ in 𝓝[>] 0, Fut (scale (-ε) z) := fun z hz => by
    have h1 : Tendsto (fun ε : ℝ => -ε) (𝓝[>] 0) (𝓝 0) := by
      simpa using ((continuous_neg (G := ℝ)).tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    exact (tendsto_scale h1 tendsto_const_nhds).eventually ((isOpen_fut continuous_id).mem_nhds hz)
  obtain ⟨ε, ⟨h1, h2⟩, h3, h4⟩ := (((t _ hX.1).and (t _ hX.2)).and
    (Ioo_mem_nhdsGT (show (0 : ℝ) < 1 / 2 by norm_num))).exists
  have hXn : ‖X‖ ≤ 2 := by
    have a1 := norm_sq_le X
    have a2 := hX.1.2
    have a3 := hX.2.1
    have a4 := hX.1.1
    rw [η_eq] at a2
    simp [e0] at a3
    exact (abs_le_of_sq_le_sq' (by nlinarith) zero_le_two).2
  filter_upwards [H.eventually_sandwich h3 h4.le] with r ⟨_, hr⟩
  refine ⟨?_, (hr X e0 hXn e0_norm).2.1 h2⟩
  simpa using (hr 0 X (by simp) hXn).2.1 (by simpa using h1)

/-- Limit points of the rescaled diamonds are in the closed diamond. -/
theorem limit_mem {X : V n}
    (h : ∀ W ∈ 𝓝 X, ∃ᶠ r : ℝ in 𝓝[>] 0, ({Y | r • Y ∈ dia g U (r • e0)} ∩ W).Nonempty) :
    X ∈ cdia n := by
  have key : ∀ ε ∈ Ioo (0 : ℝ) (1 / 2), CFut (scale ε X) ∧ CFut (scale ε (e0 - X)) := by
    intro ε hε
    let C : Set (V n) := {Y | CFut (scale ε Y) ∧ CFut (scale ε (e0 - Y))}
    have hC : IsClosed C := (isClosed_cfut.preimage (scale ε).continuous).inter
      (isClosed_cfut.preimage (f := fun Y : V n => scale ε (e0 - Y)) (by fun_prop))
    by_contra hX
    have h1 : ∀ᶠ r : ℝ in 𝓝[>] 0, ∀ Y : V n, r • Y ∈ dia g U (r • e0) → Y ∈ C := by
      filter_upwards [H.eventually_sandwich hε.1 hε.2.le] with r ⟨hr0, hr⟩ Y hY
      have hYn := H.dia_bdd hr0 hY
      obtain ⟨⟨γ, hγ⟩, ⟨γ', hγ'⟩⟩ := hY
      constructor
      · have := (hr 0 Y (by simp) hYn).1 γ (by simpa using hγ)
        rw [sub_zero] at this; exact this.cfut
      · exact ((hr Y e0 hYn e0_norm).1 γ' hγ').cfut
    obtain ⟨r, ⟨Y, hY, hYC⟩, h2⟩ := ((h Cᶜ (hC.isOpen_compl.mem_nhds hX)).and_eventually h1).exists
    exact hYC (h2 Y hY)
  have t : ∀ z : V n, Tendsto (fun ε : ℝ => scale ε z) (𝓝[>] 0) (𝓝 z) := fun z =>
    tendsto_scale (tendsto_id.mono_left nhdsWithin_le_nhds) tendsto_const_nhds
  have hev := Ioo_mem_nhdsGT (show (0 : ℝ) < 1 / 2 by norm_num)
  exact ⟨isClosed_cfut.mem_of_tendsto (t X) (by filter_upwards [hev] with ε h using (key ε h).1),
    isClosed_cfut.mem_of_tendsto (t _) (by filter_upwards [hev] with ε h using (key ε h).2)⟩

end NearMinkowski

end Flrw
