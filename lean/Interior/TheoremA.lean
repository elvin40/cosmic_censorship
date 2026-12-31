import Interior.Theorems

/-! # Theorem A of NEXT_INTERIOR.md, abstract form

`Hyp` and `DiffHyp` are used with any `r > 0`. For `r < 1` the set below consists of data that
converge at rate `rⁿ`. For `r ≥ 1` (splitting radius `ρ ≥ 1`) it consists of all data whose orbit
stays small for all time; no convergence and no rate is assumed. -/

namespace Interior
open Metric Set Filter Topology MeasureTheory

section Generic
variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]

/-- `S` meets each line in the direction `y` in at most one point. -/
def LineThin (S : Set W) (y : W) : Prop := ∀ z (h : ℝ), z ∈ S → z + h • y ∈ S → h = 0

/-- Shy (Haar-null) sets, Christensen / Hunt–Sauer–Yorke: some compactly supported probability measure
gives measure zero to every translate of a measurable set that contains `S`. Mathlib has no such
notion (Dec 2026). -/
def Shy [MeasurableSpace W] (S : Set W) : Prop :=
  ∃ μ : Measure W, IsProbabilityMeasure μ ∧ (∃ K, IsCompact K ∧ μ Kᶜ = 0) ∧
    ∃ S', S ⊆ S' ∧ MeasurableSet S' ∧ ∀ x : W, μ ((fun w => w + x) ⁻¹' S') = 0

lemma LineThin.y_ne {S : Set W} {y : W} (h : LineThin S y) (hS : S.Nonempty) : y ≠ 0 := by
  rintro rfl
  obtain ⟨z, hz⟩ := hS
  exact one_ne_zero (h z 1 hz (by simpa using hz))

lemma LineThin.subsingleton {S : Set W} {y : W} (h : LineThin S y) (x : W) :
    {t : ℝ | x + t • y ∈ S}.Subsingleton := fun s hs t ht => by
  have h1 := h (x + s • y) (t - s) hs (by
    have : x + s • y + (t - s) • y = x + t • y := by rw [sub_smul]; abel
    rw [this]; exact ht)
  linarith

/-- A set that meets each `y`-line at most once has empty interior. -/
lemma LineThin.interior_empty {S : Set W} {y : W} (h : LineThin S y) : interior S = ∅ := by
  by_contra hne
  obtain ⟨z, hz⟩ := ne_empty_iff_nonempty.1 hne
  have hc : Tendsto (fun t : ℝ => z + t • y) (𝓝 0) (𝓝 z) := by
    have : Continuous fun t : ℝ => z + t • y := by fun_prop
    simpa using this.tendsto 0
  have h1 := hc.eventually (isOpen_interior.mem_nhds hz)
  obtain ⟨ε, hε, h2⟩ := Metric.eventually_nhds_iff.1 h1
  have h3 := h z (ε / 2) (interior_subset hz) (interior_subset (h2 (by
    rw [Real.dist_eq, sub_zero, abs_of_pos (by positivity)]; linarith)))
  linarith

/-- A measurable set that meets each `y`-line at most once is shy, with the segment `[0,1]y` as
probe. -/
lemma LineThin.shy [MeasurableSpace W] [BorelSpace W] {S : Set W} {y : W} (h : LineThin S y)
    (hS : MeasurableSet S) : Shy S := by
  have hc : Continuous fun t : ℝ => t • y := by fun_prop
  have hm : Measurable fun t : ℝ => t • y := hc.measurable
  have hK : IsCompact ((fun t : ℝ => t • y) '' Icc 0 1) := isCompact_Icc.image hc
  refine ⟨(volume.restrict (Icc (0 : ℝ) 1)).map fun t => t • y, ⟨?_⟩, ⟨_, hK, ?_⟩, S,
    Subset.rfl, hS, fun x => ?_⟩
  · rw [Measure.map_apply hm MeasurableSet.univ]; simp
  · rw [Measure.map_apply hm hK.isClosed.measurableSet.compl,
      Measure.restrict_apply (hm hK.isClosed.measurableSet.compl)]
    convert measure_empty (μ := (volume : Measure ℝ))
    ext t
    simp only [mem_inter_iff, mem_preimage, mem_compl_iff, mem_empty_iff_false, iff_false, not_and]
    exact fun h1 h2 => h1 ⟨t, h2, rfl⟩
  · have hpre : MeasurableSet ((fun w : W => w + x) ⁻¹' S) :=
      (by fun_prop : Continuous fun w : W => w + x).measurable hS
    rw [Measure.map_apply hm hpre]
    refine measure_mono_null (fun t ht => ?_ : _ ⊆ {t : ℝ | x + t • y ∈ S}) ?_
    · have : t • y + x ∈ S := ht
      rwa [add_comm] at this
    · exact (Measure.absolutelyContinuous_of_le Measure.restrict_le_self)
        ((h.subsingleton x).measure_zero _)

/-- Theorem A (iii): if, given `z'`, the law `κ z'` of the coefficient `p` has no atoms, then
`z' + p y` is almost surely not in `S`. -/
lemma LineThin.random [MeasurableSpace W] [BorelSpace W] {S : Set W} {y : W} (h : LineThin S y)
    (hS : MeasurableSet S) (hadd : Measurable fun q : W × ℝ => q.1 + q.2 • y)
    (μ : Measure W) [SFinite μ] (κ : ProbabilityTheory.Kernel W ℝ)
    [ProbabilityTheory.IsSFiniteKernel κ] (hκ : ∀ z p, κ z {p} = 0) :
    (μ.compProd κ) {q | q.1 + q.2 • y ∈ S} = 0 := by
  rw [show {q : W × ℝ | q.1 + q.2 • y ∈ S} = (fun q : W × ℝ => q.1 + q.2 • y) ⁻¹' S from rfl,
    Measure.compProd_apply (hadd hS)]
  refine (lintegral_congr fun z => ?_).trans lintegral_zero
  show κ z {t : ℝ | z + t • y ∈ S} = 0
  rcases (h.subsingleton z).eq_empty_or_singleton with e | ⟨t, e⟩
  · rw [e, measure_empty]
  · rw [e]; exact hκ z t

end Generic

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {D : System Y E} {low2 : Seminorm ℝ Y} {r C ε₁ : ℝ}

/-- **Two orbits that stay small** (IP 5.5, NEXT 3.3 in a stronger form). `ν` bounds both orbits, and
both are `O(rⁿ)` with any constant. Then the unstable component of the difference at time 0 is at most
`Lν` times the difference. -/
theorem two_orbits (h : Hyp D r C ε₁) (h' : DiffHyp D low2 r C ε₁) :
    ∃ ν₀ > 0, ∃ L ≥ 0, ν₀ ≤ ε₁ ∧ ∀ ν ≤ ν₀, ∀ u ∈ D.M, ∀ u' ∈ D.M,
      (∀ n, ‖D.F^[n] u‖ ≤ ν) → (∀ n, ‖D.F^[n] u'‖ ≤ ν) →
      (∃ B, ∀ n, ‖D.F^[n] u‖ ≤ B * r ^ n) → (∃ B, ∀ n, ‖D.F^[n] u'‖ ≤ B * r ^ n) →
      ‖D.un (u - u')‖ ≤ L * ν * D.low (u - u') := by
  have hr := h.r_pos
  have hC := h.C_nonneg
  set K₂ := (1 + C) * (2 * C ^ 3 + 2 * C ^ 2) + 2 * C ^ 2 with hK₂
  have hK₂0 : 0 ≤ K₂ := by positivity
  obtain ⟨η, hη, hηC⟩ := exists_small C (by positivity : 0 < r / 8)
  replace hηC := hηC η hη.le le_rfl
  obtain ⟨e1, he1, h1⟩ := exists_small (K₂ * (1 + η)) (by positivity : 0 < η * r / 8)
  refine ⟨min ε₁ e1, lt_min h.ε₁_pos he1, C * (K₂ / (η * r) * (C + C * C + η)), by positivity,
    min_le_left _ _, fun ν hν u hu u' hu' ho ho' hB hB' => ?_⟩
  obtain ⟨B, hB⟩ := hB
  obtain ⟨B', hB'⟩ := hB'
  have hν0 : 0 ≤ ν := (norm_nonneg _).trans (ho 0)
  have hνε := hν.trans (min_le_left _ _)
  replace h1 := h1 ν hν0 (hν.trans (min_le_right _ _))
  have hMem : ∀ v ∈ D.M, (∀ n, ‖D.F^[n] v‖ ≤ ν) → ∀ n, D.F^[n] v ∈ D.M := fun v hv hvo n => by
    induction n with
    | zero => exact hv
    | succ n ih => rw [Function.iterate_succ_apply']; exact h.M_inv _ ih ((hvo n).trans hνε)
  set d : ℕ → Y := fun n => D.F^[n] u - D.F^[n] u' with hd
  have hdsucc : ∀ n, d (n + 1) = D.F (D.F^[n] u) - D.F (D.F^[n] u') := fun n => by
    simp only [hd, Function.iterate_succ_apply']
  have hstep := fun n => h.diff_step h' (hMem u hu ho n) (hMem u' hu' ho' n) (ho n) (ho' n) hνε
  have hunle : ∀ v, ‖D.un v‖ ≤ C * (C * D.low v) := fun v => by
    have a1 := h.un_sub_le v 0
    have a2 : D.un (0 : Y) = 0 := by simp only [System.un, map_zero]
    rwa [a2, sub_zero, sub_zero] at a1
  have hcone := cone' (a := fun n => low2 (D.e (D.un (d n)))) (c := fun n => low2 (D.st (d n)))
    (d := fun n => D.low (d n)) (r := r) (C := C) (σ := K₂ * ν) (η := η)
    (B := C * (C * (B + B'))) hr hη (by positivity) (by linarith) (by linarith)
    (fun n => apply_nonneg _ _) (fun n => apply_nonneg _ _) (fun n => apply_nonneg _ _)
    (fun n => by simp only [hdsucc]; exact (hstep n).1)
    (fun n => by simp only [hdsucc]; exact (hstep n).2.1)
    (fun n => by simp only [hdsucc]; exact (hstep n).2.2)
    (fun n => by
      refine (h'.low2_le _).trans ?_
      rw [h.e_norm]
      refine (hunle _).trans ?_
      have a3 : D.low (d n) ≤ (B + B') * r ^ n :=
        (h.low_le _).trans ((norm_sub_le _ _).trans (by linarith [hB n, hB' n]))
      calc C * (C * D.low (d n)) ≤ C * (C * ((B + B') * r ^ n)) := by gcongr
        _ = _ := by ring)
  have hd0 : d 0 = u - u' := rfl
  simp only [hd0] at hcone
  set x := D.low (u - u') with hx
  have hx0 : 0 ≤ x := apply_nonneg _ _
  have b1 : low2 (D.st (u - u')) ≤ (C + C * C) * x := by
    refine (h'.low2_le _).trans ((map_sub_le_add D.low _ _).trans ?_)
    rw [h.e_norm]
    have := hunle (u - u')
    linarith [h.Pr_low (u - u')]
  have b2 : ‖D.un (u - u')‖ ≤ C * low2 (D.e (D.un (u - u'))) := by
    have := h'.P_low2 (D.e (D.un (u - u'))) (h.e_Z _)
    rwa [h.P_e] at this
  calc _ ≤ C * (K₂ * ν / (η * r) * ((C + C * C) * x + η * x)) := by
        refine b2.trans (mul_le_mul_of_nonneg_left (hcone.trans ?_) hC)
        gcongr
    _ = _ := by ring

variable {W Θ : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]
  [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]

/-- Data with parameters: `U θ z = u₀(θ; Ψ(z))` of NEXT 3.1 — the constraint chart, then a change of
coordinates, a scaling, and a shift with parameters `θ`. `W = Z^{k+2}(B')`, `y` is the direction `Y`.
`y₀ ∈ E` and `G : Θ → E` are the components in `E` of `y` and of the parameter directions. The two line
estimates follow from NEXT (3.1). The direction `y` itself need not lie in `E`; only its component `y₀`
matters. (This covers the directions `V` of the referee report, 5.3.) -/
structure Family (D : System Y E) (U : Θ → W → Y) (y : W) (y₀ : E) (G : Θ →L[ℝ] E) (C ε : ℝ) :
    Prop where
  C_nonneg : 0 ≤ C
  ε_pos : 0 < ε
  mem : ∀ θ z, ‖θ‖ ≤ ε → ‖z‖ ≤ ε → U θ z ∈ D.M
  indep : ∃ c > 0, ∀ (h : ℝ) θ, c * (|h| + ‖θ‖) ≤ ‖h • y₀ + G θ‖   -- transversality
  line_low : ∀ ν ≤ ε, ∀ θ θ' z (h : ℝ), ‖θ‖ ≤ ν → ‖θ'‖ ≤ ν → ‖z‖ ≤ ν → ‖z + h • y‖ ≤ ν →
    D.low (U θ (z + h • y) - U θ' z) ≤ C * (|h| + ‖θ - θ'‖)
  line_un : ∀ ν ≤ ε, ∀ θ θ' z (h : ℝ), ‖θ‖ ≤ ν → ‖θ'‖ ≤ ν → ‖z‖ ≤ ν → ‖z + h • y‖ ≤ ν →
    ‖D.un (U θ (z + h • y) - U θ' z) - (h • y₀ + G (θ - θ'))‖ ≤ C * ν * (|h| + ‖θ - θ'‖)

/-- The set `𝒮`: small `z` such that, for some small parameter, the orbit obeys the bounds `b n`. -/
def StaySet (D : System Y E) (U : Θ → W → Y) (ν : ℝ) (b : ℕ → ℝ) : Set W :=
  {z | ‖z‖ ≤ ν ∧ ∃ θ, ‖θ‖ ≤ ν ∧ ∀ n, ‖D.F^[n] (U θ z)‖ ≤ b n}

/-- **Theorem A (i).** `ν₀` does not depend on the constant `B` in `b n ≤ B rⁿ`. The two points of the
line may have different parameters. -/
theorem stay_lineThin (h : Hyp D r C ε₁) (h' : DiffHyp D low2 r C ε₁) {U : Θ → W → Y} {y : W}
    {y₀ : E} {G : Θ →L[ℝ] E} {C' ε : ℝ} (hU : Family D U y y₀ G C' ε) :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, ∀ b : ℕ → ℝ, (∀ n, b n ≤ ν) → (∃ B, ∀ n, b n ≤ B * r ^ n) →
      LineThin (StaySet D U ν b) y := by
  have hC := h.C_nonneg
  have hC' := hU.C_nonneg
  obtain ⟨ν₁, hν₁, L, hL, hν₁ε, H⟩ := two_orbits h h'
  obtain ⟨c, hc, hind⟩ := hU.indep
  obtain ⟨e1, he1, h1⟩ := exists_small (L * C' + C') (by positivity : 0 < c / 2)
  refine ⟨min (min ν₁ ε) e1, lt_min (lt_min hν₁ hU.ε_pos) he1,
    fun ν hν b hb hbr z t hz hz' => ?_⟩
  obtain ⟨hzν, θ', hθ', ho'⟩ := hz
  obtain ⟨hzν', θ, hθ, ho⟩ := hz'
  have hν0 : 0 ≤ ν := (norm_nonneg _).trans hzν
  have a1 := hν.trans ((min_le_left _ _).trans (min_le_left _ _))
  have a2 := hν.trans ((min_le_left _ _).trans (min_le_right _ _))
  have a3 := h1 ν hν0 (hν.trans (min_le_right _ _))
  obtain ⟨B, hB⟩ := hbr
  have k1 := H ν a1 _ (hU.mem θ _ (hθ.trans a2) (hzν'.trans a2)) _
    (hU.mem θ' z (hθ'.trans a2) (hzν.trans a2)) (fun n => (ho n).trans (hb n))
    (fun n => (ho' n).trans (hb n)) ⟨B, fun n => (ho n).trans (hB n)⟩
    ⟨B, fun n => (ho' n).trans (hB n)⟩
  have k4 := hU.line_low ν a2 θ θ' z t hθ hθ' hzν hzν'
  have k5 := hU.line_un ν a2 θ θ' z t hθ hθ' hzν hzν'
  set u := U θ (z + t • y) with hu
  set u' := U θ' z with hu'
  set w := t • y₀ + G (θ - θ') with hw
  set m := |t| + ‖θ - θ'‖ with hm
  have hm0 : 0 ≤ m := by positivity
  have k6 : c * m ≤ ‖w‖ := hind t (θ - θ')
  have k7 : ‖w‖ ≤ ‖D.un (u - u')‖ + ‖D.un (u - u') - w‖ := by
    have := norm_sub_le (D.un (u - u')) (D.un (u - u') - w)
    rwa [sub_sub_cancel] at this
  have k8 : L * ν * D.low (u - u') ≤ L * ν * (C' * m) :=
    mul_le_mul_of_nonneg_left k4 (by positivity)
  have k9 := mul_le_mul_of_nonneg_right a3 hm0
  have k10 : c * m ≤ c / 2 * m := by
    refine le_trans ?_ k9
    calc c * m ≤ L * ν * (C' * m) + C' * ν * m := by linarith
      _ = _ := by ring
  have k11 : m ≤ 0 := by nlinarith
  exact abs_eq_zero.1 (le_antisymm (by have := norm_nonneg (θ - θ'); linarith) (abs_nonneg t))

/-- What is needed for closedness: `U` is continuous into `X^{k-1}`, and balls of `X^k` are closed in
the `X^{k-1}` norm (true for Sobolev spaces, by weak compactness). -/
structure ClosedHyp (D : System Y E) (U : Θ → W → Y) (ε : ℝ) : Prop where
  U_cont : ∀ (θ : ℕ → Θ) (z : ℕ → W) θ₀ z₀, (∀ j, ‖θ j‖ ≤ ε) → (∀ j, ‖z j‖ ≤ ε) →
    Tendsto θ atTop (𝓝 θ₀) → Tendsto z atTop (𝓝 z₀) →
    Tendsto (fun j => D.low (U (θ j) (z j) - U θ₀ z₀)) atTop (𝓝 0)
  ball_closed : ∀ (u : ℕ → Y) u₀ (R : ℝ), (∀ j, ‖u j‖ ≤ R) →
    Tendsto (fun j => D.low (u j - u₀)) atTop (𝓝 0) → ‖u₀‖ ≤ R

omit [NormedSpace ℝ W] in
/-- **Theorem A (ii), closedness.** -/
theorem stay_closed [FiniteDimensional ℝ Θ] (h : Hyp D r C ε₁) {U : Θ → W → Y} {ε ν : ℝ}
    (hU : ClosedHyp D U ε) (hν : ν ≤ ε) (hν1 : ν ≤ ε₁) {b : ℕ → ℝ} (hb : ∀ n, b n ≤ ν) :
    IsClosed (StaySet D U ν b) := by
  refine isClosed_of_closure_subset fun z₀ hz₀ => ?_
  obtain ⟨z, hz, hlim⟩ := mem_closure_iff_seq_limit.1 hz₀
  choose hzν θ hθ ho using hz
  have : ProperSpace Θ := FiniteDimensional.proper ℝ Θ
  obtain ⟨θ₀, hθ₀, φ, hφ, hθlim⟩ := (isCompact_closedBall (0 : Θ) ν).tendsto_subseq
    (x := θ) fun j => by simpa using hθ j
  have hz' := hlim.comp hφ.tendsto_atTop
  have hz₀ν : ‖z₀‖ ≤ ν := le_of_tendsto' hlim.norm hzν
  refine ⟨hz₀ν, θ₀, by simpa using hθ₀, ?_⟩
  have key : ∀ n, Tendsto (fun j => D.low (D.F^[n] (U (θ (φ j)) (z (φ j))) - D.F^[n] (U θ₀ z₀)))
      atTop (𝓝 0) := by
    intro n
    induction n with
    | zero => exact hU.U_cont _ _ _ _ (fun j => (hθ _).trans hν) (fun j => (hzν _).trans hν) hθlim hz'
    | succ n ih =>
      have h1 : ‖D.F^[n] (U θ₀ z₀)‖ ≤ ε₁ :=
        (hU.ball_closed _ _ (b n) (fun j => ho (φ j) n) ih).trans ((hb n).trans hν1)
      rw [Metric.tendsto_atTop]
      intro η hη
      obtain ⟨δ, hδ, h2⟩ := h.cont _ h1 η hη
      obtain ⟨N, hN⟩ := Metric.tendsto_atTop.1 ih δ hδ
      refine ⟨N, fun j hj => ?_⟩
      have h3 := hN j hj
      rw [Real.dist_eq, sub_zero, abs_of_nonneg (apply_nonneg _ _)] at h3 ⊢
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      exact h2 _ ((ho (φ j) n).trans ((hb n).trans hν1)) h3
  exact fun n => hU.ball_closed _ _ (b n) (fun j => ho (φ j) n) (key n)

/-- **Theorem A, abstract form.** -/
theorem theoremA [FiniteDimensional ℝ Θ] [MeasurableSpace W] [BorelSpace W] (h : Hyp D r C ε₁)
    (h' : DiffHyp D low2 r C ε₁) {U : Θ → W → Y} {y : W} {y₀ : E} {G : Θ →L[ℝ] E} {C' ε : ℝ}
    (hU : Family D U y y₀ G C' ε) (hcl : ClosedHyp D U ε) :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, ∀ b : ℕ → ℝ, (∀ n, b n ≤ ν) → (∃ B, ∀ n, b n ≤ B * r ^ n) →
      LineThin (StaySet D U ν b) y ∧ IsClosed (StaySet D U ν b) ∧
      IsNowhereDense (StaySet D U ν b) ∧ Shy (StaySet D U ν b) := by
  obtain ⟨ν₀, hν₀, H⟩ := stay_lineThin h h' hU
  refine ⟨min ν₀ (min ε ε₁), lt_min hν₀ (lt_min hU.ε_pos h.ε₁_pos), fun ν hν b hb hbr => ?_⟩
  have h1 := H ν (hν.trans (min_le_left _ _)) b hb hbr
  have h2 := stay_closed h hcl (hν.trans ((min_le_right _ _).trans (min_le_left _ _)))
    (hν.trans ((min_le_right _ _).trans (min_le_right _ _))) hb
  exact ⟨h1, h2, by rw [IsNowhereDense, h2.closure_eq]; exact h1.interior_empty, h1.shy h2.measurableSet⟩

/-- **Theorem A without a rate.** If `r ≥ 1`, the set of data whose orbit stays in the `ν`-ball for all
time has the same properties. Here the hypothesis "expanding" is used: `y₀ ∈ E` for `ρ ≥ 1` means that
`Y` is a mode with multiplier of modulus larger than 1. -/
theorem theoremA_bounded [FiniteDimensional ℝ Θ] [MeasurableSpace W] [BorelSpace W]
    (h : Hyp D r C ε₁) (hr : 1 ≤ r) (h' : DiffHyp D low2 r C ε₁) {U : Θ → W → Y} {y : W} {y₀ : E}
    {G : Θ →L[ℝ] E} {C' ε : ℝ} (hU : Family D U y y₀ G C' ε) (hcl : ClosedHyp D U ε) :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, 0 ≤ ν → LineThin (StaySet D U ν fun _ => ν) y ∧
      IsClosed (StaySet D U ν fun _ => ν) ∧ IsNowhereDense (StaySet D U ν fun _ => ν) ∧
      Shy (StaySet D U ν fun _ => ν) := by
  obtain ⟨ν₀, hν₀, H⟩ := theoremA h h' hU hcl
  exact ⟨ν₀, hν₀, fun ν hν h0 => H ν hν _ (fun _ => le_rfl)
    ⟨ν, fun n => le_mul_of_one_le_right h0 (one_le_pow₀ hr)⟩⟩

end Interior
