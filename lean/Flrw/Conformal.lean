import Flrw.Curve
import Flrw.Limit

/-! # The time separation of the metrics `ω^{2m} m₀` on the unit diamond

`ω(z) = -m₀(z,ξ)` with `ξ` future causal and `ξ⁰ = 1`. In the notation of 2.5 of
`feedback/VOLUME_BLIND.md`: `ω = T + bX¹`, `Ω_b = ω^m`, `b = |ξ'|` after a rotation. The null case
`b = 1` is included. The set of the `ξ` is compact. Lemma 5(b) of the report (joint continuity of
the separation) is `tendsto_delta`. The proof uses conformal Lorentz maps near the identity and does
not use the theorem of Arzelà and Ascoli. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw

variable {n : ℕ}

/-- The Minkowski metric as a constant field. -/
noncomputable def flat : Met n := fun _ => ηL

theorem futAt_flat {x v : V n} : FutAt flat x v ↔ Fut v := Iff.rfl

theorem flat_apply (x u v : V n) : flat x u v = η u v := rfl

/-- `-m₀(·,u)` as a continuous linear form. -/
noncomputable def lin (u : V n) : V n →L[ℝ] ℝ := -(ηL u)

theorem lin_apply (u z : V n) : lin u z = -η z u := by
  rw [η_symm]; rfl

/-! ## Curves of the flat cone -/

theorem fut_of_dual {z : V n} (h : ∀ u : V n, CFut u → u ≠ 0 → η z u < 0) : Fut z := by
  have h0 : 0 < z 0 := by
    have := h e0 cfut_e0 e0_ne
    simpa [η_apply, e0] using this
  refine ⟨h0, ?_⟩
  by_contra h1
  push Not at h1
  rw [η_eq] at h1
  let r := √(sdot z z)
  have hr : r ^ 2 = sdot z z := Real.sq_sqrt (sdot_self_nonneg z)
  have hr0 : 0 ≤ r := Real.sqrt_nonneg _
  have hrz : z 0 ≤ r := (abs_le_of_sq_le_sq' (by rw [hr]; nlinarith) hr0).2
  let u : V n := Fin.cons r fun i => z i.succ
  have hu0 : u 0 = r := rfl
  have hus : ∀ w : V n, sdot w u = sdot w z := fun w => rfl
  have huu : sdot u u = sdot z z := rfl
  have := h u ⟨by rw [hu0]; exact hr0, by rw [η_eq, hu0, huu]; nlinarith⟩
    (fun h2 => by have := congrFun h2 0; rw [hu0] at this; simp at this; linarith)
  rw [η_eq, hu0, hus] at this
  nlinarith

section curve
variable {U : Set (V n)} {γ : ℝ → V n} {x y : V n}

theorem TL.fut_sub (h : TL flat U γ x y) {s t : ℝ} (hs : 0 ≤ s) (hst : s < t) (ht : t ≤ 1) :
    Fut (γ t - γ s) := by
  refine fut_of_dual fun u hu h0 => ?_
  have := h.linear_lt (lin u) (fun _ _ v hv => by
    rw [lin_apply]; linarith [η_neg (futAt_flat.1 hv) hu h0]) hs hst ht
  rw [lin_apply, lin_apply] at this
  rw [map_sub, LinearMap.sub_apply]; linarith

theorem TL.fut (h : TL flat U γ x y) : Fut (y - x) := by
  have := h.fut_sub le_rfl zero_lt_one le_rfl
  rwa [h.src, h.tgt] at this

theorem TL.after (h : TL flat U γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : CFut (γ t - x) := by
  rcases ht.1.eq_or_lt with h0 | h0
  · rw [← h0, h.src, sub_self]; exact CFut.zero
  · rw [← h.src]; exact (h.fut_sub le_rfl h0 ht.2).cfut

theorem TL.before (h : TL flat U γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : CFut (y - γ t) := by
  rcases ht.2.eq_or_lt with h0 | h0
  · rw [h0, h.tgt, sub_self]; exact CFut.zero
  · rw [← h.tgt]; exact (h.fut_sub ht.1 h0 le_rfl).cfut

/-- **Reverse triangle inequality for curves**, with a bound on the weight. -/
theorem TL.length_le_len (h : TL flat U γ x y) {Ω : V n → ℝ} {M : ℝ}
    (h0 : ∀ t ∈ Icc (0 : ℝ) 1, 0 ≤ Ω (γ t)) (hM : ∀ t ∈ Icc (0 : ℝ) 1, Ω (γ t) ≤ M) :
    length flat Ω γ ≤ M * len (y - x) := by
  have hf := h.fut
  have hM0 : 0 ≤ M := (h0 0 (by simp)).trans (hM 0 (by simp))
  have hu := fut_unit hf
  have hlu : len (unit (y - x)) = 1 := by rw [len, η_unit hf]; simp
  have := h.length_le (Ω := Ω) (F := fun z => M * lin (unit (y - x)) z)
    (fun _ _ => by fun_prop) h0 (fun t ht v hv => by
      rw [fderiv_const_mul (lin _).differentiableAt, (lin _).fderiv]
      have h1 := len_mul_le (futAt_flat.1 hv).cfut hu.cfut
      rw [hlu, mul_one] at h1
      exact mul_le_mul (hM t ht) (h1.trans (lin_apply _ v).ge)
        (Real.sqrt_nonneg _) hM0)
  refine this.trans (le_of_eq ?_)
  rw [← mul_sub, ← map_sub, lin_apply]
  congr 1
  have h1 := hf.len_pos
  have h2 := len_sq hf.2.le
  simp only [unit, map_smul, smul_eq_mul]
  field_simp; linarith

theorem TL.integrable_flat (h : TL flat U γ x y) {Ω : V n → ℝ} (hΩ : Continuous Ω) :
    IntervalIntegrable (fun t => Ω (γ t) * √(-flat (γ t) (deriv γ t) (deriv γ t))) volume 0 1 := by
  refine (intervalIntegrable_iff_integrableOn_Icc_of_le zero_le_one).2 ?_
  refine h.integrable (Φ := fun p => Ω p.1 * √(-η p.2 p.2)) (Continuous.continuousOn ?_)
  exact (hΩ.comp continuous_fst).mul ((continuous_snd.eta continuous_snd).neg.sqrt)

theorem TL.length_add (h : TL flat U γ x y) {Ω Ω' : V n → ℝ} (hΩ : Continuous Ω)
    (hΩ' : Continuous Ω') {ε : ℝ} (hle : ∀ t ∈ Icc (0 : ℝ) 1, Ω (γ t) ≤ Ω' (γ t) + ε) :
    length flat Ω γ ≤ length flat Ω' γ + ε * length flat (fun _ => 1) γ := by
  rw [length, length, length, ← intervalIntegral.integral_const_mul,
    ← intervalIntegral.integral_add (h.integrable_flat hΩ')
      ((h.integrable_flat continuous_const).const_mul ε)]
  refine intervalIntegral.integral_mono_on zero_le_one (h.integrable_flat hΩ)
    ((h.integrable_flat hΩ').add ((h.integrable_flat continuous_const).const_mul ε)) fun t ht => ?_
  have := mul_le_mul_of_nonneg_right (hle t ht) (Real.sqrt_nonneg (-flat (γ t) (deriv γ t) (deriv γ t)))
  linarith

end curve

/-- Straight segments of the flat cone. -/
theorem TL.seg_flat {x y : V n} (h : Fut (y - x)) :
    TL flat univ (fun t : ℝ => x + t • (y - x)) x y :=
  TL.seg (fun _ _ => mem_univ _) fun _ _ => h

theorem length_seg (Ω : V n → ℝ) (x y : V n) : length flat Ω (fun t : ℝ => x + t • (y - x)) =
    ∫ t in (0 : ℝ)..1, Ω (x + t • (y - x)) * len (y - x) := by
  rw [length, deriv_seg]; rfl

/-! ## The Minkowski separation -/

/-- `((ΔT₊)² - |ΔX|²)₊^{1/2}`. -/
noncomputable def d0 (x y : V n) : ℝ := √((max ((y - x) 0) 0) ^ 2 - sdot (y - x) (y - x))

theorem continuous_d0 : Continuous fun p : V n × V n => d0 p.1 p.2 := by
  unfold d0 sdot; fun_prop

theorem d0_of_fut {x y : V n} (h : Fut (y - x)) : d0 x y = len (y - x) := by
  rw [d0, len, max_eq_left h.1.le, η_eq]; congr 1; ring

theorem d0_pos {x y : V n} : 0 < d0 x y ↔ Fut (y - x) := by
  refine ⟨fun h => ?_, fun h => d0_of_fut h ▸ h.len_pos⟩
  have h1 := Real.sqrt_pos.1 h
  have h2 := sdot_self_nonneg (y - x)
  have h3 : 0 < (y - x) 0 := by
    by_contra h4
    rw [max_eq_right (not_lt.1 h4)] at h1; linarith
  rw [max_eq_left h3.le] at h1
  exact ⟨h3, by rw [η_eq]; linarith⟩

theorem d0_nonneg (x y : V n) : 0 ≤ d0 x y := Real.sqrt_nonneg _

theorem d0_eq_zero {x y : V n} (h : ¬ Fut (y - x)) : d0 x y = 0 :=
  le_antisymm (not_lt.1 fun h1 => h (d0_pos.1 h1)) (d0_nonneg _ _)

/-! ## The closed diamond -/

/-- The closed diamond `J̄` between `0` and `e₀`. The open diamond `J` is `Rigidity.diamond n`. -/
def cdia (n : ℕ) : Set (V n) := {z | CFut z ∧ CFut (e0 - z)}

theorem isClosed_cdia : IsClosed (cdia n) :=
  isClosed_cfut.inter (isClosed_cfut.preimage (f := fun z : V n => e0 - z) (by fun_prop))

theorem isCompact_cdia : IsCompact (cdia n) := by
  refine Metric.isCompact_of_isClosed_isBounded isClosed_cdia
    ((Metric.isBounded_closedBall (x := (0 : V n)) (r := 1)).subset fun z hz => ?_)
  · rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
    have h1 := hz.1.1
    have h2 : z 0 ≤ 1 := by have := hz.2.1; simp [e0] at this; exact this
    refine Fin.cases (by rw [Real.norm_eq_abs, abs_of_nonneg h1]; exact h2) fun i => ?_
    have h3 := hz.1.2
    rw [η_eq] at h3
    have h4 : z i.succ * z i.succ ≤ sdot z z :=
      Finset.single_le_sum (f := fun i : Fin n => z i.succ * z i.succ)
        (fun _ _ => mul_self_nonneg _) (Finset.mem_univ i)
    rw [Real.norm_eq_abs]
    exact abs_le_of_sq_le_sq (by nlinarith) zero_le_one

theorem diamond_sub : diamond n ⊆ cdia n := fun _ h => ⟨h.1.cfut, h.2.cfut⟩

theorem TL.mem_cdia {U : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL flat U γ x y)
    (hx : x ∈ cdia n) (hy : y ∈ cdia n) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : γ t ∈ cdia n := by
  constructor
  · have := hx.1.add (h.after ht); rwa [add_sub_cancel] at this
  · have := hy.2.add (h.before ht); rwa [sub_add_sub_cancel] at this

/-- `J` with any separation that detects the relation `≪` satisfies the hypotheses of the limit
lemma. -/
theorem core_diamond {d : V n → V n → ℝ}
    (hd : ∀ x ∈ cdia n, ∀ y ∈ cdia n, 0 < d x y ↔ Fut (y - x)) : Core (cdia n) (diamond n) d where
  sub := diamond_sub
  inner x hx := by
    have h1 : (1 / 2 : ℝ) • x ∈ diamond n := by
      refine ⟨hx.1.smul (by norm_num), ?_⟩
      have : (e0 : V n) - (1 / 2 : ℝ) • x = (1 / 2 : ℝ) • (e0 - x) + (1 / 2 : ℝ) • e0 := by module
      rw [this]; exact fut_add (hx.2.smul (by norm_num)) (cfut_e0.smul (by norm_num))
    have h2 : (1 / 2 : ℝ) • (x + e0) ∈ diamond n := by
      constructor
      · rw [smul_add]; exact fut_add (hx.1.smul (by norm_num)) (cfut_e0.smul (by norm_num))
      · have : (e0 : V n) - (1 / 2 : ℝ) • (x + e0) = (1 / 2 : ℝ) • (e0 - x) := by module
        rw [this]; exact hx.2.smul (by norm_num)
    refine ⟨_, h1, _, h2, (hd _ (diamond_sub h1) _ (diamond_sub hx)).2 ?_,
      (hd _ (diamond_sub hx) _ (diamond_sub h2)).2 ?_⟩
    · have : x - (1 / 2 : ℝ) • x = (1 / 2 : ℝ) • x := by module
      rw [this]; exact hx.1.smul (by norm_num)
    · have : (1 / 2 : ℝ) • (x + e0) - x = (1 / 2 : ℝ) • (e0 - x) := by module
      rw [this]; exact hx.2.smul (by norm_num)
  detect x₁ h₁ x hx x₂ h₂ p₁ p₂ := by
    have h1 := fut_add ((hd _ h₁ _ hx).1 p₁) h₁.1
    have h2 := fut_add ((hd _ hx _ h₂).1 p₂) h₂.2
    rw [sub_add_cancel] at h1
    rw [add_comm, sub_add_sub_cancel] at h2
    exact ⟨h1, h2⟩
  separate := by
    have key : ∀ x ∈ diamond n, ∀ y ∈ diamond n, (∀ z ∈ diamond n, d x z = d y z) →
        CFut (x - y) := by
      intro x hx y hy h
      have hc : Tendsto (fun t : ℝ => x + t • (e0 - x)) (𝓝[>] 0) (𝓝 x) := by
        simpa using tendsto_const_nhds.add (tendsto_smul_zero (e0 - x))
      refine isClosed_cfut.mem_of_tendsto (hc.sub_const y) ?_
      filter_upwards [hc.eventually (isOpen_diamond.mem_nhds hx), self_mem_nhdsWithin] with t h1 h2
      have h3 : 0 < d x (x + t • (e0 - x)) := (hd _ (diamond_sub hx) _ (diamond_sub h1)).2 (by
        rw [add_sub_cancel_left]; exact hx.2.smul h2)
      rw [h _ h1] at h3
      exact ((hd _ (diamond_sub hy) _ (diamond_sub h1)).1 h3).cfut
    intro x hx y hy h
    refine sub_eq_zero.1 ((key x hx y hy fun z hz => (h z hz).1).antisymm ?_)
    rw [neg_sub]; exact key y hy x hx fun z hz => (h z hz).1.symm

theorem core_flat : Core (cdia n) (diamond n) d0 := core_diamond fun _ _ _ _ => d0_pos

/-! ## The conformal factors -/

/-- The parameter set: `ξ` future causal with `ξ⁰ = 1`. -/
def Xi (n : ℕ) : Set (V n) := {ξ | ξ 0 = 1 ∧ CFut ξ}

theorem Xi_ne {ξ : V n} (h : ξ ∈ Xi n) : ξ ≠ 0 := by rintro rfl; simpa using h.1

theorem isCompact_Xi : IsCompact (Xi n) := by
  refine Metric.isCompact_of_isClosed_isBounded
    ((isClosed_eq (continuous_apply 0) continuous_const).inter isClosed_cfut)
    ((Metric.isBounded_closedBall (x := (0 : V n)) (r := 1)).subset fun z hz => ?_)
  · rw [mem_closedBall_zero_iff, pi_norm_le_iff_of_nonneg zero_le_one]
    refine Fin.cases (by rw [hz.1]; simp) fun i => ?_
    have h3 := hz.2.2
    rw [η_eq, hz.1] at h3
    have h4 : z i.succ * z i.succ ≤ sdot z z :=
      Finset.single_le_sum (f := fun i : Fin n => z i.succ * z i.succ)
        (fun _ _ => mul_self_nonneg _) (Finset.mem_univ i)
    rw [Real.norm_eq_abs]
    exact abs_le_of_sq_le_sq (by nlinarith) zero_le_one

/-- The conformal factor `ω^m`, `ω = -m₀(·,ξ)`, continued by `0` to `ω < 0`. -/
noncomputable def wt (m : ℝ) (ξ z : V n) : ℝ := (max (lin ξ z) 0) ^ m

theorem lin_nonneg {ξ z : V n} (hξ : CFut ξ) (hz : CFut z) : 0 ≤ lin ξ z := by
  rw [lin_apply]; linarith [hz.η_nonpos hξ]

theorem lin_pos {ξ z : V n} (hξ : ξ ∈ Xi n) (hz : Fut z) : 0 < lin ξ z := by
  rw [lin_apply]; linarith [η_neg hz hξ.2 (Xi_ne hξ)]

theorem lin_e0 {ξ : V n} (hξ : ξ ∈ Xi n) : lin ξ e0 = 1 := by
  rw [lin_apply]; simp [η_apply, e0, hξ.1]

theorem wt_nonneg (m : ℝ) (ξ z : V n) : 0 ≤ wt m ξ z := Real.rpow_nonneg (le_max_right _ _) _

theorem wt_le_one {m : ℝ} (hm : 0 ≤ m) {ξ z : V n} (hξ : ξ ∈ Xi n) (hz : z ∈ cdia n) :
    wt m ξ z ≤ 1 := by
  have h1 := lin_nonneg hξ.2 hz.2
  rw [map_sub, lin_e0 hξ] at h1
  exact Real.rpow_le_one (le_max_right _ _) (max_le (by linarith) zero_le_one) hm

theorem wt_of_pos {m : ℝ} {ξ z : V n} (h : 0 ≤ lin ξ z) : wt m ξ z = lin ξ z ^ m := by
  rw [wt, max_eq_left h]

theorem tendsto_wt {m : ℝ} (hm : 0 ≤ m) {α : Type*} {l : Filter α} {f g : α → V n} {ξ z : V n}
    (hf : Tendsto f l (𝓝 ξ)) (hg : Tendsto g l (𝓝 z)) :
    Tendsto (fun a => wt m (f a) (g a)) l (𝓝 (wt m ξ z)) := by
  have h1 : Tendsto (fun a => max (lin (f a) (g a)) 0) l (𝓝 (max (lin ξ z) 0)) := by
    simp only [lin_apply]
    exact (tendsto_eta hg hf).neg.max tendsto_const_nhds
  exact h1.rpow_const (Or.inr hm)

theorem continuous_wt {m : ℝ} (hm : 0 ≤ m) (ξ : V n) : Continuous (wt m ξ) :=
  continuous_iff_continuousAt.2 fun _ => tendsto_wt hm tendsto_const_nhds tendsto_id

/-- The time separation `δ_ξ` of `ω^{2m} m₀`. -/
noncomputable def delta (m : ℝ) (ξ x y : V n) : ℝ := sep flat univ (wt m ξ) x y

section delta
variable {m : ℝ} (hm : 0 ≤ m) {ξ x y : V n} (hξ : ξ ∈ Xi n) (hx : x ∈ cdia n) (hy : y ∈ cdia n)
include hm hξ hx hy

theorem length_le_d0 (γ : ℝ → V n) (h : TL flat univ γ x y) : length flat (wt m ξ) γ ≤ d0 x y := by
  rw [d0_of_fut h.fut, ← one_mul (len _)]
  exact h.length_le_len (fun _ _ => wt_nonneg _ _ _) fun t ht => wt_le_one hm hξ (h.mem_cdia hx hy ht)

theorem delta_le_d0 : delta m ξ x y ≤ d0 x y :=
  sep_le (d0_nonneg _ _) (length_le_d0 hm hξ hx hy)

theorem length_le_delta {γ : ℝ → V n} (h : TL flat univ γ x y) :
    length flat (wt m ξ) γ ≤ delta m ξ x y := le_sep (length_le_d0 hm hξ hx hy) h

omit hm hξ hx hy in
theorem delta_nonneg : 0 ≤ delta m ξ x y := by
  refine Real.sSup_nonneg ?_
  rintro _ ⟨γ, _, rfl⟩
  exact intervalIntegral.integral_nonneg zero_le_one fun t _ =>
    mul_nonneg (wt_nonneg _ _ _) (Real.sqrt_nonneg _)

/-- Lemma 5(b), positivity: `δ_ξ(x,y) > 0` if and only if `x ≪ y`. -/
theorem delta_pos : 0 < delta m ξ x y ↔ Fut (y - x) := by
  constructor
  · intro h
    obtain ⟨γ, hγ⟩ := exists_of_sep_pos h
    exact hγ.fut
  · intro h
    refine lt_of_lt_of_le ?_ (length_le_delta hm hξ hx hy (TL.seg_flat h))
    rw [length_seg]
    refine intervalIntegral.intervalIntegral_pos_of_pos_on (Continuous.intervalIntegrable ?_ _ _)
      (fun t ht => ?_) zero_lt_one
    · exact ((continuous_wt hm ξ).comp (by fun_prop)).mul continuous_const
    · refine mul_pos (Real.rpow_pos_of_pos (lt_max_of_lt_left ?_) _) h.len_pos
      rw [map_add, map_smul, smul_eq_mul]
      have := lin_nonneg hξ.2 hx.1
      have := mul_pos ht.1 (lin_pos hξ h)
      linarith

/-- A lower bound by the straight segment. -/
theorem le_delta {w : ℝ} (h : Fut (y - x))
    (hw : ∀ t ∈ Icc (0 : ℝ) 1, w ≤ wt m ξ (x + t • (y - x))) : w * len (y - x) ≤ delta m ξ x y := by
  refine le_trans ?_ (length_le_delta hm hξ hx hy (TL.seg_flat h))
  rw [length_seg]
  have : w * len (y - x) = ∫ _ in (0 : ℝ)..1, w * len (y - x) := by simp
  rw [this]
  refine intervalIntegral.integral_mono_on zero_le_one (by simp)
    (Continuous.intervalIntegrable ?_ _ _) fun t ht =>
      mul_le_mul_of_nonneg_right (hw t ht) h.len_pos.le
  exact ((continuous_wt hm ξ).comp (by fun_prop)).mul continuous_const

omit hξ in
/-- **Comparison by a conformal Lorentz map.** -/
theorem delta_compare {ξ' x' y' : V n} (hξ' : ξ' ∈ Xi n) (hx' : x' ∈ cdia n) (hy' : y' ∈ cdia n)
    (h : Fut (y - x)) (h' : Fut (y' - x')) {ε : ℝ} (hε : 0 ≤ ε)
    (hle : ∀ z ∈ cdia n, wt m ξ z ≤ len (y' - x') / len (y - x) *
      wt m ξ' (x' + conf (y - x) (y' - x') (z - x)) + ε) :
    delta m ξ x y ≤ delta m ξ' x' y' + ε := by
  refine sep_le (add_nonneg delta_nonneg hε) fun γ hγ => ?_
  let L : V n →L[ℝ] V n := (conf (y - x) (y' - x')).toContinuousLinearMap
  let A : V n → V n := fun z => x' + L (z - x)
  have hA : ∀ z, HasFDerivAt A L z := fun z =>
    ((L.hasFDerivAt).comp z ((hasFDerivAt_id z).sub_const x)).const_add x'
  have hAf : ∀ z, fderiv ℝ A z = L := fun z => (hA z).fderiv
  have hAs : ∀ z, ContDiffAt ℝ 1 A z := fun z => by
    have : ContDiff ℝ 1 A := contDiff_const.add (L.contDiff.comp (contDiff_id.sub contDiff_const))
    exact this.contDiffAt
  have hAx : A x = x' := by simp [A]
  have hAy : A y = y' := by
    simp only [A, L, LinearMap.coe_toContinuousLinearMap', conf_self h h', add_sub_cancel]
  have hcurve : TL flat univ (A ∘ γ) x' y' := by
    have := hγ.map (g' := flat) (U' := univ) (φ := A) (fun t _ => hAs _) (fun _ _ => mem_univ _)
      (fun t _ v hv => by rw [hAf]; exact conf_fut h h' (futAt_flat.1 hv))
    rwa [hAx, hAy] at this
  have hlen := hγ.length_map (g' := flat) (φ := A) (ρ := 1)
    (Ω := fun z => len (y' - x') / len (y - x) * wt m ξ' (A z)) (Ω' := wt m ξ') (fun t _ => hAs _)
    (fun t _ v _ => by
      rw [hAf]
      have e : √(-flat (A (γ t)) (L v) (L v)) = len (y' - x') / len (y - x) * len v := conf_len h h' v
      have e' : √(-flat (γ t) v v) = len v := rfl
      rw [e, e']; ring)
  have hAc : Continuous A := continuous_iff_continuousAt.2 fun z => (hA z).continuousAt
  have h1 := hγ.length_add (Ω := wt m ξ)
    (Ω' := fun z => len (y' - x') / len (y - x) * wt m ξ' (A z)) (continuous_wt hm ξ)
    (continuous_const.mul ((continuous_wt hm ξ').comp hAc)) (ε := ε)
    (fun t ht => hle _ (hγ.mem_cdia hx hy ht))
  have h2 : length flat (fun _ => 1) γ ≤ 1 := by
    have h3 := hγ.length_le_len (Ω := fun _ => 1) (M := 1) (by simp) (by simp)
    have h4 : len (y - x) ≤ 1 := by
      have h5 : (y - x) 0 ≤ 1 := by
        have a := hy.2.1; have b := hx.1.1
        simp [e0] at a ⊢; linarith
      have h6 : len (y - x) ≤ √1 := Real.sqrt_le_sqrt (by
        rw [η_eq]; nlinarith [sdot_self_nonneg (y - x), h.1])
      simpa using h6
    linarith
  rw [one_mul] at hlen
  have h3 := length_le_delta hm hξ' hx' hy' hcurve
  nlinarith

end delta

theorem eventually_forall {α β : Type*} [TopologicalSpace β] {l : Filter α} {K : Set β}
    (hK : IsCompact K) {P : α → β → Prop}
    (h : ∀ z ∈ K, ∀ᶠ q : α × β in l ×ˢ 𝓝 z, P q.1 q.2) : ∀ᶠ a in l, ∀ z ∈ K, P a z := by
  refine hK.induction_on (p := fun s => ∀ᶠ a in l, ∀ z ∈ s, P a z) (by simp)
    (fun s t hst ht => ht.mono fun a h z hz => h z (hst hz)) (fun s t hs ht => ?_) fun z hz => ?_
  · filter_upwards [hs, ht] with a h1 h2 z hz using hz.elim (h1 z) (h2 z)
  · obtain ⟨pa, ha, pb, hb, hab⟩ := eventually_prod_iff.1 (h z hz)
    exact ⟨{w | pb w}, mem_nhdsWithin_of_mem_nhds hb, ha.mono fun a h1 w h2 => hab h1 h2⟩

/-- **Lemma 5(b).** Joint continuity of the separation in the parameter and in both points, on the
closed diamond, the vertices and `b = 1` included. -/
theorem tendsto_delta {m : ℝ} (hm : 0 ≤ m) {α : Type*} {l : Filter α} {ξ x y : α → V n}
    {ξ₀ x₀ y₀ : V n} (hξ₀ : ξ₀ ∈ Xi n) (hx₀ : x₀ ∈ cdia n) (hy₀ : y₀ ∈ cdia n)
    (hξ : Tendsto ξ l (𝓝 ξ₀)) (hx : Tendsto x l (𝓝 x₀)) (hy : Tendsto y l (𝓝 y₀))
    (mξ : ∀ᶠ a in l, ξ a ∈ Xi n) (mx : ∀ᶠ a in l, x a ∈ cdia n) (my : ∀ᶠ a in l, y a ∈ cdia n) :
    Tendsto (fun a => delta m (ξ a) (x a) (y a)) l (𝓝 (delta m ξ₀ x₀ y₀)) := by
  by_cases h : Fut (y₀ - x₀)
  · have hv : Tendsto (fun a => y a - x a) l (𝓝 (y₀ - x₀)) := hy.sub hx
    have mv : ∀ᶠ a in l, Fut (y a - x a) := hv.eventually ((isOpen_fut continuous_id).mem_nhds h)
    have hl : Tendsto (fun a => len (y a - x a)) l (𝓝 (len (y₀ - x₀))) :=
      (continuous_len.tendsto _).comp hv
    rw [Metric.tendsto_nhds]
    intro ε hε
    have h1 : ∀ᶠ a in l, ∀ z ∈ cdia n, wt m ξ₀ z ≤ len (y a - x a) / len (y₀ - x₀) *
        wt m (ξ a) (x a + conf (y₀ - x₀) (y a - x a) (z - x₀)) + ε / 2 := by
      refine eventually_forall isCompact_cdia fun z _ => ?_
      have t0 : Tendsto (fun q : α × V n => q.2) (l ×ˢ 𝓝 z) (𝓝 z) := tendsto_snd
      have t1 := tendsto_conf h h tendsto_const_nhds (hv.comp tendsto_fst) (t0.sub_const x₀)
      have t2 := tendsto_wt hm (hξ.comp tendsto_fst) ((hx.comp tendsto_fst).add t1)
      have t3 := ((hl.comp (tendsto_fst (g := 𝓝 z))).div_const (len (y₀ - x₀))).mul t2
      have t4 := (tendsto_wt hm (tendsto_const_nhds (x := ξ₀)) t0).sub t3
      rw [conf_refl h, add_sub_cancel, div_self h.len_pos.ne', one_mul, sub_self] at t4
      filter_upwards [t4.eventually (gt_mem_nhds (half_pos hε))] with q hq
      simp only [Function.comp] at hq
      linarith
    have h2 : ∀ᶠ a in l, ∀ z ∈ cdia n, wt m (ξ a) z ≤ len (y₀ - x₀) / len (y a - x a) *
        wt m ξ₀ (x₀ + conf (y a - x a) (y₀ - x₀) (z - x a)) + ε / 2 := by
      refine eventually_forall isCompact_cdia fun z _ => ?_
      have t0 : Tendsto (fun q : α × V n => q.2) (l ×ˢ 𝓝 z) (𝓝 z) := tendsto_snd
      have t1 := tendsto_conf h h (hv.comp tendsto_fst) tendsto_const_nhds
        (t0.sub (hx.comp tendsto_fst))
      have t2 := tendsto_wt hm (tendsto_const_nhds (x := ξ₀)) (t1.const_add x₀)
      have t3 := ((tendsto_const_nhds (x := len (y₀ - x₀))).div (hl.comp (tendsto_fst (g := 𝓝 z)))
        h.len_pos.ne').mul t2
      have t4 := (tendsto_wt hm (hξ.comp tendsto_fst) t0).sub t3
      rw [conf_refl h, add_sub_cancel, div_self h.len_pos.ne', one_mul, sub_self] at t4
      filter_upwards [t4.eventually (gt_mem_nhds (half_pos hε))] with q hq
      simp only [Function.comp, Pi.div_apply] at hq
      linarith
    filter_upwards [h1, h2, mξ, mx, my, mv] with a h1 h2 mξ mx my mv
    have a1 := delta_compare hm hx₀ hy₀ mξ mx my h mv (half_pos hε).le h1
    have a2 := delta_compare hm mx my hξ₀ hx₀ hy₀ mv h (half_pos hε).le h2
    rw [Real.dist_eq, abs_lt]; constructor <;> linarith
  · have h0 : delta m ξ₀ x₀ y₀ = 0 := le_antisymm
      ((delta_le_d0 hm hξ₀ hx₀ hy₀).trans (d0_eq_zero h).le) delta_nonneg
    rw [h0]
    have t : Tendsto (fun a => d0 (x a) (y a)) l (𝓝 0) := by
      rw [← d0_eq_zero h]
      have a1 := continuous_d0.tendsto (x₀, y₀)
      have a2 := hx.prodMk_nhds hy
      have a3 := a1.comp a2
      exact a3
    refine squeeze_zero' (.of_forall fun _ => delta_nonneg) ?_ t
    filter_upwards [mξ, mx, my] with a h1 h2 h3 using delta_le_d0 hm h1 h2 h3

theorem core_delta {m : ℝ} (hm : 0 ≤ m) {ξ : V n} (hξ : ξ ∈ Xi n) :
    Core (cdia n) (diamond n) (delta m ξ) :=
  core_diamond fun _ hx _ hy => delta_pos hm hξ hx hy

/-- Lemma 5(b) in the form that the limit lemma needs. -/
theorem contConv_delta {m : ℝ} (hm : 0 ≤ m) {ι : Type*} {l : Filter ι} {ξ : ι → V n} {ξ₀ : V n}
    (hξ₀ : ξ₀ ∈ Xi n) (hξ : Tendsto ξ l (𝓝 ξ₀)) (mξ : ∀ᶠ i in l, ξ i ∈ Xi n) :
    ContConv l (cdia n) (fun i => delta m (ξ i)) (delta m ξ₀) := by
  intro x hx y hy
  have f1 : Tendsto (fun q : ι × V n × V n => q.1) (l ×ˢ (𝓝[cdia n] x ×ˢ 𝓝[cdia n] y)) l :=
    tendsto_fst
  have f2 : Tendsto (fun q : ι × V n × V n => q.2.1) (l ×ˢ (𝓝[cdia n] x ×ˢ 𝓝[cdia n] y))
    (𝓝[cdia n] x) := tendsto_fst.comp tendsto_snd
  have f3 : Tendsto (fun q : ι × V n × V n => q.2.2) (l ×ˢ (𝓝[cdia n] x ×ˢ 𝓝[cdia n] y))
    (𝓝[cdia n] y) := tendsto_snd.comp tendsto_snd
  exact tendsto_delta hm hξ₀ hx hy (hξ.comp f1) (tendsto_nhdsWithin_iff.1 f2).1
    (tendsto_nhdsWithin_iff.1 f3).1 (f1.eventually mξ) (tendsto_nhdsWithin_iff.1 f2).2
    (tendsto_nhdsWithin_iff.1 f3).2

end Flrw
