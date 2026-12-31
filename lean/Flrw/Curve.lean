import Flrw.Cone

/-! # Timelike curves, length, and time separation for a continuous metric on a subset of `ℝ^(1+n)`

`TL g U γ x y`: `γ : [0,1] → U` is a future directed piecewise `C¹` timelike curve from `x` to `y`,
with timelike one-sided derivatives (definition in 2.0 of `feedback/VOLUME_BLIND.md`, with the
convention on corners of Section 2 of `feedback/REVIEW_VOLUME_BLIND.md`). `sep` is the supremum of
the lengths, with a weight `Ω` for conformal factors that vanish somewhere. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw

variable {n : ℕ}

/-- A field of bilinear forms on `ℝ^(1+n)`. -/
abbrev Met (n : ℕ) := V n → V n →L[ℝ] V n →L[ℝ] ℝ

/-- Future timelike vectors of `g` at `x`. The time orientation is `0 < v 0`. -/
def FutAt (g : Met n) (x v : V n) : Prop := 0 < v 0 ∧ g x v v < 0

/-- Future directed piecewise `C¹` timelike curves in `U`. -/
structure TL (g : Met n) (U : Set (V n)) (γ : ℝ → V n) (x y : V n) : Prop where
  cont : ContinuousOn γ (Icc 0 1)
  src : γ 0 = x
  tgt : γ 1 = y
  mem : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ U
  pw : ∃ S : Set ℝ, S.Finite ∧ ∀ t ∈ Ioo (0 : ℝ) 1, t ∉ S → ContDiffAt ℝ 1 γ t
  right : ∀ t ∈ Ico (0 : ℝ) 1, ∃ v, FutAt g (γ t) v ∧ Tendsto (deriv γ) (𝓝[>] t) (𝓝 v)
  left : ∀ t ∈ Ioc (0 : ℝ) 1, ∃ v, FutAt g (γ t) v ∧ Tendsto (deriv γ) (𝓝[<] t) (𝓝 v)

/-- Weighted length `∫ Ω √(-g(γ',γ'))`. -/
noncomputable def length (g : Met n) (Ω : V n → ℝ) (γ : ℝ → V n) : ℝ :=
  ∫ t in (0 : ℝ)..1, Ω (γ t) * √(-g (γ t) (deriv γ t) (deriv γ t))

/-- Time separation: the supremum of the lengths of the timelike curves in `U` from `x` to `y`.
It is `0` if there is no such curve. -/
noncomputable def sep (g : Met n) (U : Set (V n)) (Ω : V n → ℝ) (x y : V n) : ℝ :=
  sSup {L | ∃ γ, TL g U γ x y ∧ L = length g Ω γ}

theorem sep_le {g : Met n} {U : Set (V n)} {Ω : V n → ℝ} {x y : V n} {B : ℝ} (hB : 0 ≤ B)
    (h : ∀ γ, TL g U γ x y → length g Ω γ ≤ B) : sep g U Ω x y ≤ B :=
  Real.sSup_le (by rintro _ ⟨γ, hγ, rfl⟩; exact h γ hγ) hB

theorem le_sep {g : Met n} {U : Set (V n)} {Ω : V n → ℝ} {x y : V n} {B : ℝ}
    (h : ∀ γ, TL g U γ x y → length g Ω γ ≤ B) {γ : ℝ → V n} (hγ : TL g U γ x y) :
    length g Ω γ ≤ sep g U Ω x y :=
  le_csSup ⟨B, by rintro _ ⟨γ, hγ, rfl⟩; exact h γ hγ⟩ ⟨γ, hγ, rfl⟩

theorem sep_eq_zero {g : Met n} {U : Set (V n)} {Ω : V n → ℝ} {x y : V n}
    (h : ∀ γ, ¬ TL g U γ x y) : sep g U Ω x y = 0 := by
  have : {L | ∃ γ, TL g U γ x y ∧ L = length g Ω γ} = ∅ := by
    ext L; simp only [mem_ofPred_eq, mem_empty_iff_false, iff_false]
    rintro ⟨γ, hγ, _⟩; exact h γ hγ
  rw [sep, this, Real.sSup_empty]

theorem exists_of_sep_pos {g : Met n} {U : Set (V n)} {Ω : V n → ℝ} {x y : V n}
    (h : 0 < sep g U Ω x y) : ∃ γ, TL g U γ x y := by
  by_contra h0
  push Not at h0
  exact h.ne' (sep_eq_zero h0)

theorem continuousAt_deriv_of {γ : ℝ → V n} {t : ℝ} (h : ContDiffAt ℝ 1 γ t) :
    ContinuousAt (deriv γ) t := by
  have h1 : ContinuousAt (fderiv ℝ γ) t := (h.fderiv_right (m := 0) (by norm_num)).continuousAt
  have h2 : deriv γ = fun s => fderiv ℝ γ s 1 := by funext s; simp
  rw [h2]
  exact h1.clm_apply continuousAt_const

/-- A `C¹` curve with timelike velocity on `[0,1]`. -/
theorem TL.of_smooth {g : Met n} {U : Set (V n)} {γ : ℝ → V n}
    (hd : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 γ t) (hU : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ U)
    (hf : ∀ t ∈ Icc (0 : ℝ) 1, FutAt g (γ t) (deriv γ t)) : TL g U γ (γ 0) (γ 1) where
  cont := fun t ht => (hd t ht).continuousAt.continuousWithinAt
  src := rfl
  tgt := rfl
  mem := hU
  pw := ⟨∅, finite_empty, fun t ht _ => hd t (Ioo_subset_Icc_self ht)⟩
  right t ht := ⟨_, hf t (Ico_subset_Icc_self ht),
    (continuousAt_deriv_of (hd t (Ico_subset_Icc_self ht))).tendsto.mono_left nhdsWithin_le_nhds⟩
  left t ht := ⟨_, hf t (Ioc_subset_Icc_self ht),
    (continuousAt_deriv_of (hd t (Ioc_subset_Icc_self ht))).tendsto.mono_left nhdsWithin_le_nhds⟩

theorem deriv_seg (x v : V n) : deriv (fun t : ℝ => x + t • v) = fun _ => v := by
  funext t
  have : HasDerivAt (fun t : ℝ => x + t • v) ((1 : ℝ) • v) t :=
    ((hasDerivAt_id t).smul_const v).const_add x
  simpa using this.deriv

/-- Straight segments. -/
theorem TL.seg {g : Met n} {U : Set (V n)} {x y : V n}
    (hU : ∀ t ∈ Icc (0 : ℝ) 1, x + t • (y - x) ∈ U)
    (hf : ∀ t ∈ Icc (0 : ℝ) 1, FutAt g (x + t • (y - x)) (y - x)) :
    TL g U (fun t : ℝ => x + t • (y - x)) x y := by
  have := TL.of_smooth (g := g) (U := U) (γ := fun t : ℝ => x + t • (y - x))
    (fun t _ => by fun_prop) hU (by rw [deriv_seg]; exact hf)
  simpa using this

namespace TL

variable {g : Met n} {U : Set (V n)} {γ : ℝ → V n} {x y : V n}

theorem deriv_bdd (h : TL g U γ x y) : ∃ C, ∀ t ∈ Icc (0 : ℝ) 1, ‖deriv γ t‖ ≤ C := by
  refine isCompact_Icc.induction_on (p := fun s => ∃ C, ∀ t ∈ s, ‖deriv γ t‖ ≤ C)
    ⟨0, by simp⟩ (fun s t hst ⟨C, hC⟩ => ⟨C, fun u hu => hC u (hst hu)⟩) ?_ ?_
  · rintro s t ⟨C, hC⟩ ⟨C', hC'⟩
    refine ⟨max C C', fun u hu => ?_⟩
    rcases hu with hu | hu
    exacts [(hC u hu).trans (le_max_left _ _), (hC' u hu).trans (le_max_right _ _)]
  · intro t ht
    have h1 : ∃ C, ∀ᶠ s in 𝓝[>] t, s ∈ Icc (0 : ℝ) 1 → ‖deriv γ s‖ ≤ C := by
      rcases ht.2.lt_or_eq with h1 | h1
      · obtain ⟨v, _, hv⟩ := h.right t ⟨ht.1, h1⟩
        exact ⟨‖v‖ + 1, (hv.norm.eventually (gt_mem_nhds (lt_add_one _))).mono fun _ h _ => h.le⟩
      · exact ⟨0, by filter_upwards [self_mem_nhdsWithin] with s hs hs'
                     exact absurd hs'.2 (by rw [← h1]; exact not_le.2 hs)⟩
    have h2 : ∃ C, ∀ᶠ s in 𝓝[<] t, s ∈ Icc (0 : ℝ) 1 → ‖deriv γ s‖ ≤ C := by
      rcases ht.1.lt_or_eq with h1 | h1
      · obtain ⟨v, _, hv⟩ := h.left t ⟨h1, ht.2⟩
        exact ⟨‖v‖ + 1, (hv.norm.eventually (gt_mem_nhds (lt_add_one _))).mono fun _ h _ => h.le⟩
      · exact ⟨0, by filter_upwards [self_mem_nhdsWithin] with s hs hs'
                     exact absurd hs'.1 (by rw [h1]; exact not_le.2 hs)⟩
    obtain ⟨C1, h1⟩ := h1
    obtain ⟨C2, h2⟩ := h2
    refine ⟨{s | s ∈ Icc (0 : ℝ) 1 → ‖deriv γ s‖ ≤ max (max C1 C2) ‖deriv γ t‖} ∩ Icc 0 1, ?_,
      _, fun s hs => hs.1 hs.2⟩
    refine inter_mem (mem_nhdsWithin_of_mem_nhds ?_) self_mem_nhdsWithin
    rw [← nhdsNE_sup_pure, ← nhdsLT_sup_nhdsGT]
    refine mem_sup.2 ⟨mem_sup.2 ⟨?_, ?_⟩, mem_pure.2 fun _ => le_max_right _ _⟩
    · filter_upwards [h2] with s hs hs' using (hs hs').trans (by simp)
    · filter_upwards [h1] with s hs hs' using (hs hs').trans (by simp)

theorem mem_image (_ : TL g U γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : γ t ∈ γ '' Icc 0 1 :=
  mem_image_of_mem _ ht

/-- A continuous function of position and velocity is integrable along the curve. -/
theorem integrable (h : TL g U γ x y) {Φ : V n × V n → ℝ}
    (hΦ : ContinuousOn Φ ((γ '' Icc 0 1) ×ˢ univ)) :
    IntegrableOn (fun t => Φ (γ t, deriv γ t)) (Icc 0 1) := by
  obtain ⟨C, hC⟩ := h.deriv_bdd
  let K : Set (V n × V n) := (γ '' Icc 0 1) ×ˢ Metric.closedBall 0 C
  have hK : IsCompact K := (isCompact_Icc.image_of_continuousOn h.cont).prod (isCompact_closedBall _ _)
  have hΦK : ContinuousOn Φ K := hΦ.mono (prod_mono subset_rfl (subset_univ _))
  have hmem : ∀ t ∈ Icc (0 : ℝ) 1, (γ t, deriv γ t) ∈ K := fun t ht =>
    ⟨mem_image_of_mem _ ht, by simpa using hC t ht⟩
  obtain ⟨B, hB⟩ := hK.exists_bound_of_continuousOn hΦK
  have hm : AEMeasurable (fun t => (γ t, deriv γ t)) (volume.restrict (Icc 0 1)) :=
    (h.cont.aemeasurable measurableSet_Icc).prodMk (measurable_deriv γ).aemeasurable
  have hΦm : Measurable (K.indicator Φ) := by
    classical
    rw [← piecewise_eq_indicator]
    exact hΦK.measurable_piecewise continuousOn_const hK.measurableSet
  have hae : AEStronglyMeasurable (fun t => Φ (γ t, deriv γ t)) (volume.restrict (Icc 0 1)) := by
    refine (hΦm.comp_aemeasurable hm).aestronglyMeasurable.congr ?_
    filter_upwards [ae_restrict_mem measurableSet_Icc] with t ht
    exact indicator_of_mem (hmem t ht) _
  refine IntegrableOn.of_bound (by simp) hae B ?_
  filter_upwards [ae_restrict_mem measurableSet_Icc] with t ht using hB _ (hmem t ht)

/-- The exceptional set is finite, and off this set the velocity is timelike. -/
theorem good (h : TL g U γ x y) : ∃ S : Set ℝ, S.Finite ∧ ∀ t ∈ Ioo (0 : ℝ) 1, t ∉ S →
    HasDerivAt γ (deriv γ t) t ∧ FutAt g (γ t) (deriv γ t) := by
  obtain ⟨S, hS, hd⟩ := h.pw
  refine ⟨S, hS, fun t ht hts => ⟨((hd t ht hts).differentiableAt (by norm_num)).hasDerivAt, ?_⟩⟩
  obtain ⟨v, hv, hl⟩ := h.right t ⟨ht.1.le, ht.2⟩
  rwa [tendsto_nhds_unique ((continuousAt_deriv_of (hd t ht hts)).tendsto.mono_left
    nhdsWithin_le_nhds) hl]

theorem ae_good (h : TL g U γ x y) : ∀ᵐ t ∂volume.restrict (Ioc (0 : ℝ) 1),
    t ∈ Icc (0 : ℝ) 1 ∧ HasDerivAt γ (deriv γ t) t ∧ FutAt g (γ t) (deriv γ t) := by
  obtain ⟨S, hS, hd⟩ := h.good
  have h1 : ∀ᵐ t ∂volume.restrict (Ioc (0 : ℝ) 1), t ∉ insert 1 S :=
    ae_restrict_of_ae ((hS.insert 1).countable.ae_notMem _)
  filter_upwards [h1, ae_restrict_mem measurableSet_Ioc] with t ht ht'
  rw [mem_insert_iff, not_or] at ht
  exact ⟨Ioc_subset_Icc_self ht', hd t ⟨ht'.1, lt_of_le_of_ne ht'.2 ht.1⟩ ht.2⟩

theorem continuousOn_dF {F : V n → ℝ} (hF : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 F (γ t)) :
    ContinuousOn (fun p : V n × V n => fderiv ℝ F p.1 p.2) ((γ '' Icc 0 1) ×ˢ univ) := by
  rintro ⟨_, v⟩ ⟨⟨t, ht, rfl⟩, _⟩
  have h1 : ContinuousAt (fderiv ℝ F) (γ t) :=
    ((hF t ht).fderiv_right (m := 0) (by norm_num)).continuousAt
  exact ((h1.comp (f := Prod.fst) (x := (γ t, v)) continuousAt_fst).clm_apply
    continuousAt_snd).continuousWithinAt

/-- Fundamental theorem of calculus along the curve. -/
theorem ftc (h : TL g U γ x y) {F : V n → ℝ} (hF : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 F (γ t))
    {s t : ℝ} (hs : 0 ≤ s) (hst : s ≤ t) (ht : t ≤ 1) :
    IntervalIntegrable (fun τ => fderiv ℝ F (γ τ) (deriv γ τ)) volume s t ∧
    ∫ τ in s..t, fderiv ℝ F (γ τ) (deriv γ τ) = F (γ t) - F (γ s) := by
  obtain ⟨S, hS, hd⟩ := h.good
  have hsub : Icc s t ⊆ Icc 0 1 := Icc_subset_Icc hs ht
  have hi : IntervalIntegrable (fun τ => fderiv ℝ F (γ τ) (deriv γ τ)) volume s t :=
    (intervalIntegrable_iff_integrableOn_Icc_of_le hst).2
      ((h.integrable (continuousOn_dF hF)).mono_set hsub)
  refine ⟨hi, integral_eq_of_hasDerivAt_off_countable_of_le (fun τ => F (γ τ)) _ hst hS.countable
    ?_ ?_ hi⟩
  · intro τ hτ
    exact ((hF τ (hsub hτ)).continuousAt.comp_continuousWithinAt (h.cont τ (hsub hτ))).mono hsub
  · intro τ hτ
    have h1 : τ ∈ Ioo (0 : ℝ) 1 := ⟨hs.trans_lt hτ.1.1, hτ.1.2.trans_le ht⟩
    exact ((hF τ (Ioo_subset_Icc_self h1)).differentiableAt (by norm_num)).hasFDerivAt.comp_hasDerivAt
      τ (hd τ h1 hτ.2).1

/-- **Calibration.** If the weighted norm is at most `dF` on future timelike vectors along the
curve, the length is at most the difference of `F`. -/
theorem length_le (h : TL g U γ x y) {Ω F : V n → ℝ}
    (hF : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 F (γ t)) (h0 : ∀ t ∈ Icc (0 : ℝ) 1, 0 ≤ Ω (γ t))
    (hle : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt g (γ t) v →
      Ω (γ t) * √(-g (γ t) v v) ≤ fderiv ℝ F (γ t) v) :
    length g Ω γ ≤ F y - F x := by
  obtain ⟨hi, he⟩ := h.ftc hF le_rfl zero_le_one le_rfl
  rw [h.src, h.tgt] at he
  rw [← he, length, intervalIntegral.integral_of_le zero_le_one,
    intervalIntegral.integral_of_le zero_le_one]
  refine integral_mono_of_nonneg ?_ ((intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).1 hi) ?_
  · filter_upwards [ae_restrict_mem measurableSet_Ioc] with t ht
    exact mul_nonneg (h0 t (Ioc_subset_Icc_self ht)) (Real.sqrt_nonneg _)
  · filter_upwards [h.ae_good] with t ht using hle t ht.1 _ ht.2.2

/-- A linear function that is positive on future timelike vectors increases along the curve. -/
theorem linear_lt (h : TL g U γ x y) (ℓ : V n →L[ℝ] ℝ)
    (hℓ : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt g (γ t) v → 0 < ℓ v) {s t : ℝ} (hs : 0 ≤ s) (hst : s < t)
    (ht : t ≤ 1) : ℓ (γ s) < ℓ (γ t) := by
  obtain ⟨S, hS, hd⟩ := h.good
  obtain ⟨hi, he⟩ := h.ftc (F := ℓ) (fun _ _ => ℓ.contDiff.contDiffAt) hs hst.le ht
  rw [← sub_pos, ← he, intervalIntegral.integral_of_le hst.le]
  have hae : ∀ᵐ τ ∂volume.restrict (Ioc s t), 0 < fderiv ℝ ℓ (γ τ) (deriv γ τ) := by
    have h1 := h.ae_good
    rw [ae_restrict_iff' measurableSet_Ioc] at h1 ⊢
    filter_upwards [h1] with τ h1 hτ
    have h2 := h1 ⟨hs.trans_lt hτ.1, hτ.2.trans ht⟩
    rw [ℓ.fderiv]; exact hℓ τ h2.1 _ h2.2.2
  refine (setIntegral_pos_iff_support_of_nonneg_ae (hae.mono fun _ h => h.le)
    ((intervalIntegrable_iff_integrableOn_Ioc_of_le hst.le).1 hi)).2 ?_
  have h3 : volume (Ioc s t) ≤ volume (Function.support (fun τ => fderiv ℝ ℓ (γ τ) (deriv γ τ)) ∩
      Ioc s t) := by
    refine measure_mono_ae ?_
    rw [ae_restrict_iff' measurableSet_Ioc] at hae
    filter_upwards [hae] with τ h1 (h2 : τ ∈ Ioc s t)
    exact ⟨(h1 h2).ne', h2⟩
  exact (by simp [hst] : (0 : ENNReal) < volume (Ioc s t)).trans_le h3

/-- **Transport by a `C¹` map** that respects the cones. -/
theorem map (h : TL g U γ x y) {g' : Met n} {U' : Set (V n)} {φ : V n → V n}
    (hφ : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 φ (γ t))
    (hU : ∀ t ∈ Icc (0 : ℝ) 1, φ (γ t) ∈ U')
    (hc : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt g (γ t) v → FutAt g' (φ (γ t)) (fderiv ℝ φ (γ t) v)) :
    TL g' U' (φ ∘ γ) (φ x) (φ y) := by
  have key : ∀ t ∈ Icc (0 : ℝ) 1, ∀ {l : Filter ℝ} {v : V n}, Tendsto γ l (𝓝 (γ t)) →
      FutAt g (γ t) v → Tendsto (deriv γ) l (𝓝 v) →
      Tendsto (deriv (φ ∘ γ)) l (𝓝 (fderiv ℝ φ (γ t) v)) := by
    intro t ht l v hγ hv hl
    have h1 : ContinuousAt (fderiv ℝ φ) (γ t) :=
      ((hφ t ht).fderiv_right (m := 0) (by norm_num)).continuousAt
    have h0 : Continuous fun p : (V n →L[ℝ] V n) × V n => p.1 p.2 :=
      isBoundedBilinearMap_apply.continuous
    refine ((h0.tendsto (_, _)).comp ((h1.tendsto.comp hγ).prodMk_nhds hl)).congr' ?_
    have h2 : ∀ᶠ z in 𝓝 (γ t), DifferentiableAt ℝ φ z :=
      ((hφ t ht).eventually (by simp)).mono fun z hz => hz.differentiableAt (by norm_num)
    have h3 : ∀ᶠ s in l, deriv γ s ≠ 0 := hl.eventually_ne fun h0 => by
      have := hv.1; simp [h0] at this
    filter_upwards [hγ.eventually h2, h3] with s h2 h3
    have h4 : DifferentiableAt ℝ γ s := by
      by_contra h5; exact h3 (deriv_zero_of_not_differentiableAt h5)
    exact ((h2.hasFDerivAt).comp_hasDerivAt s h4.hasDerivAt).deriv.symm
  refine ⟨fun t ht => (hφ t ht).continuousAt.comp_continuousWithinAt (h.cont t ht), by simp [h.src],
    by simp [h.tgt], hU, ?_, fun t ht => ?_, fun t ht => ?_⟩
  · obtain ⟨S, hS, hd⟩ := h.pw
    exact ⟨S, hS, fun t ht hts => (hφ t (Ioo_subset_Icc_self ht)).comp t (hd t ht hts)⟩
  · obtain ⟨v, hv, hl⟩ := h.right t ht
    have ht' := Ico_subset_Icc_self ht
    refine ⟨_, hc t ht' v hv, key t ht' ?_ hv hl⟩
    refine (h.cont t ht').tendsto.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsGT ht.2]
    exact nhdsWithin_mono _ fun s hs => ⟨ht.1.trans hs.1.le, hs.2.le⟩
  · obtain ⟨v, hv, hl⟩ := h.left t ht
    have ht' := Ioc_subset_Icc_self ht
    refine ⟨_, hc t ht' v hv, key t ht' ?_ hv hl⟩
    refine (h.cont t ht').tendsto.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsLT ht.1]
    exact nhdsWithin_mono _ fun s hs => ⟨hs.1.le, hs.2.le.trans ht.2⟩

/-- Length of the transported curve if `φ` multiplies the weighted norm by `ρ`. -/
theorem length_map (h : TL g U γ x y) {g' : Met n} {Ω Ω' : V n → ℝ} {φ : V n → V n} {ρ : ℝ}
    (hφ : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 φ (γ t))
    (hc : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt g (γ t) v →
      Ω' (φ (γ t)) * √(-g' (φ (γ t)) (fderiv ℝ φ (γ t) v) (fderiv ℝ φ (γ t) v)) =
        ρ * (Ω (γ t) * √(-g (γ t) v v))) :
    length g' Ω' (φ ∘ γ) = ρ * length g Ω γ := by
  rw [length, length, ← intervalIntegral.integral_const_mul,
    intervalIntegral.integral_of_le zero_le_one, intervalIntegral.integral_of_le zero_le_one]
  refine integral_congr_ae ?_
  filter_upwards [h.ae_good] with t ⟨ht, hd, hv⟩
  have : deriv (φ ∘ γ) t = fderiv ℝ φ (γ t) (deriv γ t) :=
    (((hφ t ht).differentiableAt (by norm_num)).hasFDerivAt.comp_hasDerivAt t hd).deriv
  rw [this]
  exact hc t ht _ hv

end TL

end Flrw
