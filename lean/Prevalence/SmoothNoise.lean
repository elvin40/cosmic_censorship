/-
feedback/SMOOTHNOISE.md Theorems A and B (abstract), Lemma 1 (ii),
and Steps 3 and 5 of WCC.md Theorem 3.
-/
import Prevalence.Gaussian
import Countable.Echoing

open MeasureTheory ProbabilityTheory Set Filter Real
open scoped Topology ENNReal NNReal

namespace Prevalence

/-! ### Theorem B: almost every amplitude -/

section Amplitude
variable {Ω : Type*} [MeasurableSpace Ω] [SMul ℝ Ω] [MeasurableSMul₂ ℝ Ω]
variable {μ : Measure Ω} [IsProbabilityMeasure μ] {A : Set Ω}

lemma measurableSet_amp (hA : MeasurableSet A) :
    MeasurableSet {p : ℝ × Ω | p.1 • p.2 ∈ A} := measurable_smul hA

/-- Theorem B: the amplitudes `s > 0` with positive probability form a Lebesgue null set. -/
theorem ae_amplitude (hA : MeasurableSet A)
    (amp : ∀ᵐ z ∂μ, volume {s : ℝ | 0 < s ∧ s • z ∈ A} = 0) :
    volume {s : ℝ | 0 < s ∧ μ {z | s • z ∈ A} ≠ 0} = 0 := by
  set B : Set (ℝ × Ω) := {p | 0 < p.1 ∧ p.1 • p.2 ∈ A}
  have hB : MeasurableSet B := by
    have h1 : MeasurableSet {p : ℝ × Ω | 0 < p.1} :=
      measurableSet_lt measurable_const measurable_fst
    exact h1.inter (measurableSet_amp hA)
  have h0 : (volume.prod μ) B = 0 := by
    rw [Measure.prod_apply_symm hB]; exact lintegral_eq_zero_of_ae_eq_zero amp
  have h1 := (Measure.measure_prod_null hB).mp h0
  rw [Filter.EventuallyEq, ae_iff] at h1
  refine measure_mono_null (fun s hs => ?_) h1
  have : Prod.mk s ⁻¹' B = {z | s • z ∈ A} := by ext z; simp [B, hs.1]
  simpa [this] using hs.2

/-- Theorem B for countable sections: all amplitudes outside a countable set.
No Lusin-Novikov theorem is needed. -/
theorem countable_amplitude (hA : MeasurableSet A)
    (amp : ∀ z : Ω, {s : ℝ | s • z ∈ A}.Countable) :
    {s : ℝ | μ {z | s • z ∈ A} ≠ 0}.Countable := by
  set S := {s : ℝ | μ {z | s • z ∈ A} ≠ 0} with hS
  have hf : Measurable fun s : ℝ => μ {z | s • z ∈ A} :=
    measurable_measure_prodMk_left (measurableSet_amp hA)
  have hSm : MeasurableSet S := (hf (measurableSet_singleton 0)).compl
  by_contra hc
  have := hSm.standardBorel
  have hu : ¬ Countable S := fun h => hc (countable_coe_iff.mp h)
  let e : ℝ ≃ᵐ S := PolishSpace.measurableEquivOfNotCountable
    (by exact not_countable) hu
  set ν : Measure ℝ := (volume.restrict (Icc (0:ℝ) 1)).map fun t => (e t : ℝ)
  have he : Measurable fun t => (e t : ℝ) := measurable_subtypeVal.comp e.measurable
  have : IsProbabilityMeasure (volume.restrict (Icc (0:ℝ) 1)) := ⟨by simp⟩
  have : IsProbabilityMeasure ν := inferInstance
  have : NullSingletonClass ν := by
    refine ⟨fun x => ?_⟩
    rw [Measure.map_apply he (measurableSet_singleton x)]
    refine Set.Subsingleton.measure_zero (fun a ha b hb => ?_) _
    exact e.injective (Subtype.ext (ha.trans hb.symm))
  have h0 : (ν.prod μ) {p : ℝ × Ω | p.1 • p.2 ∈ A} = 0 := by
    rw [Measure.prod_apply_symm (measurableSet_amp hA)]
    exact lintegral_eq_zero_of_ae_eq_zero
      (Eventually.of_forall fun z => (amp z).measure_zero ν)
  have h1 := (Measure.measure_prod_null (measurableSet_amp hA)).mp h0
  have h2 : ∀ᵐ s ∂ν, s ∉ S := by
    filter_upwards [h1] with s hs
    exact fun h => h hs
  have h3 : ∀ᵐ s ∂ν, s ∈ S :=
    (ae_map_iff he.aemeasurable (p := fun s => s ∈ S) hSm).mpr
      (Eventually.of_forall fun t => (e t).2)
  obtain ⟨s, a, b⟩ := (h2.and h3).exists
  exact a b

end Amplitude

/-! ### Theorem A -/

/-- The inputs of SMOOTHNOISE.md Theorem A, for one radius `R`.
`Ω` is the path space on `[0, ∞)`, `μ` the law of the noise `Z`, `E r` the set `𝓔_r`
(pulled back to `Ω` by restriction to `[0, r]`), `D l z = z(l ·)`, `p = n + 1/2`. -/
structure SmoothNoise (Ω : Type*) [MeasurableSpace Ω] [SMul ℝ Ω] (μ : Measure Ω)
    (E : ℝ → Set Ω) (D : ℝ → Ω → Ω) (p R : ℝ) : Prop where
  R_nonneg : 0 ≤ R
  p_pos : 0 < p
  /-- Lemma 2 (a). -/
  borel : MeasurableSet (E R)
  /-- Lemma 2 (c). -/
  mono : ∀ l, 1 ≤ l → E R ⊆ E (l * R)
  /-- Lemma 2 (b). -/
  dil : ∀ l, 1 ≤ l → ∀ z, D l z ∈ E R ↔ z ∈ E (l * R)
  D_meas : ∀ l, Measurable (D l)
  /-- `D l` is linear: it commutes with the amplitude. -/
  D_smul : ∀ l (a : ℝ) z, D l (a • z) = a • D l z
  /-- Lemma 1 (only for almost every random line, remark 4.3.3). -/
  amp : ∀ᵐ z ∂μ, volume {s : ℝ | 0 < s ∧ s • z ∈ E R} = 0
  /-- Step 4. Only this direction of the equivalence is used. -/
  equiv : ∀ l, 1 ≤ l → μ.map (D l) ≪ μ.map (fun z => (l ^ p) • z)

/-- Theorem A, the case `h₀ = 0` (Steps 2, 3, 5). -/
theorem SmoothNoise.null {Ω : Type*} [MeasurableSpace Ω] [MulAction ℝ Ω] [MeasurableSMul₂ ℝ Ω]
    {μ : Measure Ω} [IsProbabilityMeasure μ] {E : ℝ → Set Ω} {D : ℝ → Ω → Ω} {p R : ℝ}
    (h : SmoothNoise Ω μ E D p R) {a : ℝ} (ha : 0 < a) : μ {z | a • z ∈ E R} = 0 := by
  by_contra hpos
  have hm : ∀ c : ℝ, MeasurableSet {z : Ω | c • z ∈ E R} := fun c =>
    (measurable_const_smul c) h.borel
  have key : Ici a ⊆ {s : ℝ | 0 < s ∧ μ {z | s • z ∈ E R} ≠ 0} := by
    intro s hs
    have hs0 : 0 < s := ha.trans_le hs
    refine ⟨hs0, ?_⟩
    set l := (s / a) ^ p⁻¹ with hl
    have hl1 : 1 ≤ l := one_le_rpow ((one_le_div ha).mpr hs) (inv_nonneg.mpr h.p_pos.le)
    have hlp : l ^ p = s / a := rpow_inv_rpow (div_pos hs0 ha).le h.p_pos.ne'
    have h1 : μ.map (D l) {z | a • z ∈ E R} ≠ 0 := by
      rw [Measure.map_apply (h.D_meas l) (hm a)]
      refine fun h0 => hpos (measure_mono_null (fun z hz => ?_) h0)
      change a • D l z ∈ E R
      rw [← h.D_smul, h.dil l hl1]
      exact h.mono l hl1 hz
    have h2 := fun h0 => h1 (h.equiv l hl1 h0)
    rw [Measure.map_apply (measurable_const_smul _) (hm a)] at h2
    have : (fun z : Ω => (l ^ p) • z) ⁻¹' {z | a • z ∈ E R} = {z | s • z ∈ E R} := by
      ext z
      simp only [mem_preimage, mem_setOf_eq, smul_smul, hlp]
      rw [mul_div_cancel₀ _ ha.ne']
    rwa [this] at h2
  have := measure_mono_null key (ae_amplitude h.borel h.amp)
  simp at this

/-- Theorem A with a Cameron-Martin base datum (Step 1). `X = Cⁿ([0,R])`, `res` is restriction,
`A = 𝓔_R`, and `μ.map res = γ_{n,R}` is Gaussian. -/
theorem SmoothNoise.shifted {Ω : Type*} [MeasurableSpace Ω] [MulAction ℝ Ω] [MeasurableSMul₂ ℝ Ω]
    {μ : Measure Ω} [IsProbabilityMeasure μ] {E : ℝ → Set Ω} {D : ℝ → Ω → Ω} {p R : ℝ}
    (h : SmoothNoise Ω μ E D p R)
    {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X] [CompleteSpace X]
    [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
    (res : Ω → X) (hres : Measurable res) (hlin : ∀ (a : ℝ) z, res (a • z) = a • res z)
    [IsGaussian (μ.map res)] {A : Set X} (hA : MeasurableSet A) (hE : E R = res ⁻¹' A)
    {a : ℝ} (ha : 0 < a) {h₀ : X} {f : X → ℝ} (hcm : CMPair (μ.map res) h₀ f) :
    μ {z | h₀ + a • res z ∈ A} = 0 := by
  have h0 : (μ.map res) ((fun x => a • x) ⁻¹' A) = 0 := by
    rw [Measure.map_apply hres (hA.preimage (measurable_const_smul a))]
    convert h.null ha using 2
    ext z; simp [hE, hlin]
  have hcm' : CMPair (μ.map res) (a⁻¹ • h₀) (a⁻¹ • f) := by
    refine ⟨hcm.memLp.const_smul _, ?_, fun L => ?_⟩
    · obtain ⟨L, hL⟩ := hcm.approx
      refine ⟨fun n => a⁻¹ • L n, ?_⟩
      have e : ∀ n, ⇑(a⁻¹ • L n) - a⁻¹ • f = a⁻¹ • (⇑(L n) - f) := by
        intro n; rw [smul_sub]; rfl
      simp only [e, eLpNorm_const_smul]
      simpa using ENNReal.Tendsto.const_mul hL (Or.inr (by simp : ‖a⁻¹‖ₑ ≠ ∞))
    · rw [covariance_smul_right, hcm.cov, map_smul, smul_eq_mul]
  have h1 := hcm'.quasiInvariant h0
  rw [Measure.map_apply (measurable_add_const _) (hA.preimage (measurable_const_smul a)),
    Measure.map_apply hres ((hA.preimage (measurable_const_smul a)).preimage
      (measurable_add_const _))] at h1
  convert h1 using 2
  ext z
  simp [smul_add, smul_inv_smul₀ ha.ne', add_comm]

/-- Step 4: `Z = P + W` with `P`, `W` independent, `D P ≪ c P` in law, `D W = c W` in law. -/
theorem step4 {α β V : Type*} [MeasurableSpace α] [MeasurableSpace β] [MeasurableSpace V]
    [Add V] [MeasurableAdd₂ V] (ρ : Measure α) (ν : Measure β) [IsFiniteMeasure ρ]
    [IsFiniteMeasure ν] (P : α → V) (W : β → V) (D c : V → V) (hP : Measurable P)
    (hW : Measurable W) (hD : Measurable D) (hc : Measurable c)
    (hDa : ∀ x y, D (x + y) = D x + D y) (hca : ∀ x y, c (x + y) = c x + c y)
    (acP : ρ.map (D ∘ P) ≪ ρ.map (c ∘ P)) (lawW : ν.map (D ∘ W) = ν.map (c ∘ W)) :
    ((ρ.prod ν).map fun q => P q.1 + W q.2).map D ≪
      ((ρ.prod ν).map fun q => P q.1 + W q.2).map c := by
  have key : ∀ g : V → V, Measurable g → (∀ x y, g (x + y) = g x + g y) →
      ((ρ.prod ν).map fun q => P q.1 + W q.2).map g
        = ((ρ.map (g ∘ P)).prod (ν.map (g ∘ W))).map fun v => v.1 + v.2 := by
    intro g hg ga
    rw [Measure.map_prod_map ρ ν (hg.comp hP) (hg.comp hW),
      Measure.map_map hg (by fun_prop),
      Measure.map_map measurable_add ((hg.comp hP).prodMap (hg.comp hW))]
    congr 1
    funext q
    exact ga _ _
  rw [key D hD hDa, key c hc hca, lawW]
  exact (acP.prod Measure.AbsolutelyContinuous.rfl).map measurable_add

lemma pi_absolutelyContinuous : ∀ (n : ℕ) (μ ν : Fin n → Measure ℝ) [∀ i, SigmaFinite (μ i)]
    [∀ i, SigmaFinite (ν i)], (∀ i, μ i ≪ ν i) → Measure.pi μ ≪ Measure.pi ν
  | 0, μ, ν, _, _, _ => by
    rw [Measure.pi_of_empty μ, Measure.pi_of_empty ν]
  | n + 1, μ, ν, _, _, h => by
    rw [← (measurePreserving_piFinSuccAbove μ 0).symm.map_eq,
      ← (measurePreserving_piFinSuccAbove ν 0).symm.map_eq]
    exact ((h 0).prod (pi_absolutelyContinuous n _ _ fun i => h _)).map
      (MeasurableEquiv.measurable _)

/-- The finite-dimensional part of Step 4: independent centered Gaussians with any two choices of
nonzero variances have equivalent laws (here one direction; swap `a` and `b` for the other). -/
theorem gaussian_pi_equiv (n : ℕ) (a b : Fin n → ℝ≥0) (ha : ∀ i, a i ≠ 0) (hb : ∀ i, b i ≠ 0) :
    Measure.pi (fun i => gaussianReal 0 (a i)) ≪ Measure.pi (fun i => gaussianReal 0 (b i)) :=
  pi_absolutelyContinuous n _ _ fun i =>
    (gaussianReal_absolutelyContinuous 0 (ha i)).trans (gaussianReal_absolutelyContinuous' 0 (hb i))

/-! ### Lemma 1 (ii): fast growth -/

open Countable1 in
/-- One piece of Lemma 1 (ii): labels in `[c, d]` with `c > 0`, amplitudes at most `b`. -/
lemma fast_piece {S T : Set ℝ} {V : ℝ → ℝ} {K : ℝ → ℝ → ℝ} (h : Line S V K) (hT : T ⊆ S)
    {β j b c d η₀ : ℝ} (hβ : 1 < β) (hb : 0 < b) (hc : 0 < c) (hcd : c ≤ d) (hη : 0 < η₀)
    (hsb : ∀ s ∈ T, s ≤ b) (hV : ∀ s ∈ T, V s ∈ Icc c d)
    (hK : ∀ s ∈ T, ∀ η, 0 < η → η ≤ η₀ → β * log (1 / η) - j ≤ K (V s - η) s) :
    volume T = 0 := by
  set C := b * exp j * 2 ^ β
  have hC : 0 ≤ C := by positivity
  have est : ∀ N : ℕ, 0 < N → 2 * ((d - c + 1) / N) ≤ min c η₀ →
      volume T ≤ ENNReal.ofReal (C * (d - c + 1) ^ β * (N:ℝ) ^ (1 - β)) := by
    intro N hN hδ
    have hNr : (0:ℝ) < N := by exact_mod_cast hN
    set δ := (d - c + 1) / N with hδd
    have hδ0 : 0 < δ := div_pos (by linarith) hNr
    set P : ℕ → Set ℝ := fun i => {s ∈ T | V s ∈ Icc (c + i * δ) (c + (i + 1) * δ)}
    have cover : T ⊆ ⋃ i ∈ Finset.range N, P i := by
      intro s hs
      obtain ⟨h1, h2⟩ := hV s hs
      have hx : 0 ≤ (V s - c) / δ := div_nonneg (by linarith) hδ0.le
      refine mem_iUnion₂.mpr ⟨⌊(V s - c) / δ⌋₊, ?_, hs, ?_, ?_⟩
      · rw [Finset.mem_range, Nat.floor_lt hx, div_lt_iff₀ hδ0, hδd,
          mul_div_cancel₀ _ hNr.ne']
        linarith
      · have := (le_div_iff₀ hδ0).mp (Nat.floor_le hx); linarith
      · have := (div_lt_iff₀ hδ0).mp (Nat.lt_floor_add_one ((V s - c) / δ)); linarith
    have diam : ∀ i, volume (P i) ≤ ENNReal.ofReal (C * δ ^ β) := by
      intro i
      have key : ∀ s ∈ P i, ∀ s' ∈ P i, s < s' → s' - s ≤ C * δ ^ β := by
        rintro s ⟨hs, hsl⟩ s' ⟨hs', hsl'⟩ hlt
        have hsS := hT hs
        have hs'S := hT hs'
        have h0 := h.s_pos s hsS
        have h0' := h.s_pos s' hs'S
        have hanti := h.strictAntiOn hsS hs'S hlt
        have hdiff : V s - V s' ≤ δ := by
          have := hsl.2; have := hsl'.1; nlinarith
        have h2δc : 2 * δ ≤ c := hδ.trans (min_le_left _ _)
        have h2δη : 2 * δ ≤ η₀ := hδ.trans (min_le_right _ _)
        have hy0 : 0 ≤ V s - 2 * δ := by linarith [(hV s hs).1]
        have hord := h.order s hsS s' hs'S hlt (V s - 2 * δ) hy0 (by linarith) (by linarith)
        have h2 : (1 - exp (-K (V s - 2 * δ) s')) / s' ^ 2 < 1 / s' ^ 2 := by
          gcongr; linarith [exp_pos (-K (V s - 2 * δ) s')]
        have h3 := hord.trans_lt h2
        rw [div_lt_iff₀ (by positivity)] at h3
        have h4 : 1 - s ^ 2 / s' ^ 2 < exp (-K (V s - 2 * δ) s) := by
          have e : 1 / s' ^ 2 * s ^ 2 = s ^ 2 / s' ^ 2 := by ring
          linarith
        have h5 : exp (-K (V s - 2 * δ) s) ≤ exp j * (2 * δ) ^ β := by
          have := hK s hs (2 * δ) (by positivity) h2δη
          rw [rpow_def_of_pos (by positivity), ← exp_add, exp_le_exp]
          rw [one_div, log_inv] at this
          nlinarith
        have h6 : (s' - s) / s' ≤ 1 - s ^ 2 / s' ^ 2 := by
          have e : 1 - s ^ 2 / s' ^ 2 - (s' - s) / s' = s * (s' - s) / s' ^ 2 := by
            field_simp; ring
          have : 0 ≤ s * (s' - s) / s' ^ 2 :=
            div_nonneg (mul_nonneg h0.le (by linarith)) (by positivity)
          linarith
        have h7 : s' - s ≤ exp j * (2 * δ) ^ β * s' :=
          (div_le_iff₀ h0').mp (h6.trans (h4.le.trans h5))
        calc s' - s ≤ exp j * (2 * δ) ^ β * s' := h7
          _ ≤ exp j * (2 * δ) ^ β * b := by
              exact mul_le_mul_of_nonneg_left (hsb s' hs') (by positivity)
          _ = C * δ ^ β := by
              rw [mul_rpow (by norm_num) hδ0.le]; ring
      refine (Real.volume_le_diam _).trans (Metric.ediam_le_of_forall_dist_le fun x hx y hy => ?_)
      rw [Real.dist_eq]
      rcases lt_trichotomy x y with hxy | rfl | hxy
      · rw [abs_sub_comm, abs_of_pos (by linarith)]; exact key x hx y hy hxy
      · simp; positivity
      · rw [abs_of_pos (by linarith)]; exact key y hy x hx hxy
    refine (measure_mono cover).trans ((measure_biUnion_finset_le _ _).trans ?_)
    refine (Finset.sum_le_sum fun i _ => diam i).trans (le_of_eq ?_)
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, ← ENNReal.ofReal_natCast,
      ← ENNReal.ofReal_mul (by positivity), hδd, div_rpow (by linarith) hNr.le,
      rpow_sub hNr, rpow_one]
    congr 1; ring
  have lim : Tendsto (fun N : ℕ => ENNReal.ofReal (C * (d - c + 1) ^ β * (N:ℝ) ^ (1 - β)))
      atTop (𝓝 0) := by
    have a : Tendsto (fun N : ℕ => (N:ℝ) ^ (1 - β)) atTop (𝓝 0) := by
      have := (tendsto_rpow_neg_atTop (by linarith : 0 < β - 1)).comp
        (tendsto_natCast_atTop_atTop (R := ℝ))
      simpa [Function.comp_def, neg_sub] using this
    simpa using ENNReal.tendsto_ofReal (a.const_mul (C * (d - c + 1) ^ β))
  have ev : ∀ᶠ N : ℕ in atTop, volume T ≤
      ENNReal.ofReal (C * (d - c + 1) ^ β * (N:ℝ) ^ (1 - β)) := by
    have t : Tendsto (fun N : ℕ => 2 * ((d - c + 1) / N)) atTop (𝓝 0) := by
      simpa using (tendsto_const_div_atTop_nhds_zero_nat (d - c + 1)).const_mul 2
    filter_upwards [t.eventually_le_const (lt_min hc hη), eventually_gt_atTop 0] with N h1 h2
    exact est N h2 h1
  exact le_antisymm (ge_of_tendsto lim ev) zero_le

open Countable1 in
/-- Lemma 1 (ii): the fast growth amplitudes of one line form a null set. -/
theorem fast_growth_null {S : Set ℝ} {V : ℝ → ℝ} {K : ℝ → ℝ → ℝ} (h : Line S V K) :
    volume {s ∈ S | ∃ β > (1:ℝ), ∃ j : ℝ, ∃ η₀ > (0:ℝ),
      ∀ η, 0 < η → η ≤ η₀ → β * log (1 / η) - j ≤ K (V s - η) s} = 0 := by
  set T : ℕ → ℕ → Set ℝ := fun m k => {s ∈ S | s ≤ k + 1 ∧ V s ∈ Icc (1 / ((k:ℝ) + 1)) (k + 1) ∧
    ∀ η, 0 < η → η ≤ 1 / ((k:ℝ) + 1) →
      (1 + 1 / ((m:ℝ) + 1)) * log (1 / η) - k ≤ K (V s - η) s}
  have h0 : ∀ m k, volume (T m k) = 0 := by
    intro m k
    have hk : (0:ℝ) < k + 1 := by positivity
    refine fast_piece h (fun s hs => hs.1) (β := 1 + 1 / ((m:ℝ) + 1)) (j := k) (b := k + 1)
      (c := 1 / ((k:ℝ) + 1)) (d := k + 1) (η₀ := 1 / ((k:ℝ) + 1)) ?_ hk (by positivity) ?_
      (by positivity) (fun s hs => hs.2.1) (fun s hs => hs.2.2.1) (fun s hs => hs.2.2.2)
    · have : (0:ℝ) < 1 / ((m:ℝ) + 1) := by positivity
      linarith
    · have : (0:ℝ) ≤ k := Nat.cast_nonneg k
      rw [div_le_iff₀ hk]; nlinarith
  refine measure_mono_null ?_ (measure_iUnion_null fun m => measure_iUnion_null (h0 m))
  rintro s ⟨hs, β, hβ, j, η₀, hη, hK⟩
  obtain ⟨m, hm⟩ := exists_nat_one_div_lt (show (0:ℝ) < β - 1 by linarith)
  have hVs := h.V_pos s hs
  obtain ⟨k, hk⟩ := exists_nat_ge (max (max s (V s)) (max (max j (1 / η₀)) (max (1 / V s) 1)))
  simp only [max_le_iff] at hk
  obtain ⟨⟨k1, k2⟩, ⟨k3, k4⟩, k5, k6⟩ := hk
  have hk0 : (0:ℝ) < k + 1 := by positivity
  have inv : ∀ x : ℝ, 0 < x → 1 / x ≤ k → 1 / ((k:ℝ) + 1) ≤ x := by
    intro x hx hxk
    rw [div_le_iff₀ hk0]; rw [div_le_iff₀ hx] at hxk; nlinarith
  refine mem_iUnion₂.mpr ⟨m, k, hs, by linarith, ⟨inv _ hVs k5, by linarith⟩, fun η h1 h2 => ?_⟩
  have h3 := hK η h1 (h2.trans (inv _ hη k4))
  have h4 : η ≤ 1 := h2.trans (by
    rw [div_le_one hk0]; linarith [Nat.cast_nonneg (α := ℝ) k])
  have h5 : 0 ≤ log (1 / η) := log_nonneg (by rw [le_div_iff₀ h1]; linarith)
  have h6 : (1 + 1 / ((m:ℝ) + 1)) * log (1 / η) ≤ β * log (1 / η) :=
    mul_le_mul_of_nonneg_right (by linarith) h5
  linarith

/-! ### WCC.md Theorem 3, the abstract Steps 3 and 5 -/

/-- Step 3 (resampling). `a` is the past up to `V`, `b`, `b'` two independent futures. -/
theorem null_of_resample {α β : Type*} [MeasurableSpace α] [MeasurableSpace β] (ρ : Measure α)
    (ν : Measure β) [SFinite ρ] [SFinite ν] {A : Set (α × β)} (hA : MeasurableSet A)
    (h : ∀ a, (ν.prod ν) ((Prod.mk a ⁻¹' A) ×ˢ (Prod.mk a ⁻¹' A)) = 0) :
    (ρ.prod ν) A = 0 := by
  rw [Measure.prod_apply hA]
  refine lintegral_eq_zero_of_ae_eq_zero (Eventually.of_forall fun a => ?_)
  have := h a
  rw [Measure.prod_prod, mul_eq_zero] at this
  exact this.elim id id

/-- Step 5 (the Fatou step): a set that lies eventually in events of vanishing probability. -/
theorem null_of_eventually {β : Type*} [MeasurableSpace β] (ν : Measure β) {S : Set β}
    {E : ℕ → Set β} (hS : ∀ x ∈ S, ∀ᶠ n in atTop, x ∈ E n)
    (hE : Tendsto (fun n => ν (E n)) atTop (𝓝 0)) : ν S = 0 := by
  have h0 : ∀ N, ν (⋂ n ≥ N, E n) = 0 := fun N =>
    le_antisymm (ge_of_tendsto hE (eventually_atTop.mpr
      ⟨N, fun n hn => measure_mono (iInter₂_subset n hn)⟩)) zero_le
  refine measure_mono_null (fun x hx => ?_) (measure_iUnion_null h0)
  obtain ⟨N, hN⟩ := eventually_atTop.mp (hS x hx)
  exact mem_iUnion.mpr ⟨N, mem_iInter₂.mpr hN⟩

end Prevalence
