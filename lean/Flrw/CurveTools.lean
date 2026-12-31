import Flrw.Kasner

/-! # Tools for timelike curves of a general continuous metric

Lower bounds of lengths, length of a concatenation, slack in the light cones, and parametrization by
the time coordinate. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n} {γ : ℝ → V n} {x y : V n}

/-! ## General facts on timelike curves -/

theorem tendsto_clm {F ι : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] {l : Filter ι}
    {A : ι → V n →L[ℝ] F} {v : ι → V n} {a : V n →L[ℝ] F} {b : V n} (hA : Tendsto A l (𝓝 a))
    (hv : Tendsto v l (𝓝 b)) : Tendsto (fun i => A i (v i)) l (𝓝 (a b)) :=
  ((isBoundedBilinearMap_apply (𝕜 := ℝ) (E := V n) (F := F)).continuous.tendsto (a, b)).comp
    (hA.prodMk_nhds hv)

theorem _root_.Flrw.TL.tendsto_right (h : TL 𝔥 M γ x y) {t : ℝ} (ht : t ∈ Ico (0 : ℝ) 1) :
    Tendsto γ (𝓝[>] t) (𝓝[M] (γ t)) := by
  refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
  · refine (h.cont t (Ico_subset_Icc_self ht)).tendsto.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsGT ht.2]
    exact nhdsWithin_mono _ fun s hs => ⟨ht.1.trans hs.1.le, hs.2.le⟩
  · filter_upwards [Ioo_mem_nhdsGT ht.2] with s hs using h.mem s ⟨ht.1.trans hs.1.le, hs.2.le⟩

theorem _root_.Flrw.TL.tendsto_left (h : TL 𝔥 M γ x y) {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) :
    Tendsto γ (𝓝[<] t) (𝓝[M] (γ t)) := by
  refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
  · refine (h.cont t (Ioc_subset_Icc_self ht)).tendsto.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsLT ht.1]
    exact nhdsWithin_mono _ fun s hs => ⟨hs.1.le, hs.2.le.trans ht.2⟩
  · filter_upwards [Ioo_mem_nhdsLT ht.1] with s hs using h.mem s ⟨hs.1.le, hs.2.le.trans ht.2⟩

theorem _root_.Flrw.TL.integrable_len (h : TL 𝔥 M γ x y) (h𝔥 : ContinuousOn 𝔥 M) : IntervalIntegrable
    (fun t => (1 : ℝ) * √(-𝔥 (γ t) (deriv γ t) (deriv γ t))) volume 0 1 := by
  have hs : γ '' Icc 0 1 ⊆ M := by rintro _ ⟨t, ht, rfl⟩; exact h.mem t ht
  refine (intervalIntegrable_iff_integrableOn_Icc_of_le zero_le_one).2 ?_
  refine h.integrable (Φ := fun p => 1 * √(-𝔥 p.1 p.2 p.2)) ?_
  have c2 : ContinuousOn (fun p : V n × V n => 𝔥 p.1) ((γ '' Icc 0 1) ×ˢ univ) :=
    h𝔥.comp continuousOn_fst fun p hp => hs hp.1
  exact continuousOn_const.mul ((c2.clm_apply continuousOn_snd).clm_apply continuousOn_snd).neg.sqrt

/-- Lower bound of the length by a function. The cone condition may be that of another metric `g`. -/
theorem _root_.Flrw.TL.le_length {g : Met n} (hg : TL g M γ x y) (h : TL 𝔥 M γ x y) (h𝔥 : ContinuousOn 𝔥 M)
    {F : V n → ℝ} (hF : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 F (γ t))
    (hle : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, FutAt g (γ t) v →
      fderiv ℝ F (γ t) v ≤ √(-𝔥 (γ t) v v)) : F y - F x ≤ length 𝔥 (fun _ => 1) γ := by
  obtain ⟨hi, he⟩ := hg.ftc hF le_rfl zero_le_one le_rfl
  rw [hg.src, hg.tgt] at he
  rw [← he, length, intervalIntegral.integral_of_le zero_le_one,
    intervalIntegral.integral_of_le zero_le_one]
  refine integral_mono_ae ((intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).1 hi)
    ((intervalIntegrable_iff_integrableOn_Ioc_of_le zero_le_one).1 (h.integrable_len h𝔥)) ?_
  filter_upwards [hg.ae_good] with t ht
  rw [one_mul]; exact hle t ht.1 _ ht.2.2

/-- Concatenation adds the lengths. -/
theorem _root_.Flrw.TL.trans_length {z : V n} {γ' : ℝ → V n} (h𝔥 : ContinuousOn 𝔥 M) (h : TL 𝔥 M γ x y)
    (h' : TL 𝔥 M γ' y z) : ∃ β, TL 𝔥 M β x z ∧ length 𝔥 (fun _ => 1) β =
      length 𝔥 (fun _ => 1) γ + length 𝔥 (fun _ => 1) γ' := by
  obtain ⟨β, hβ, e1, e2⟩ := h.trans_eq h'
  have hi := hβ.integrable_len h𝔥
  have key : ∀ (a : ℝ) (c : ℝ → V n) (t : ℝ), β =ᶠ[𝓝 t] (fun t => c (a + 2 * t)) →
      (1 : ℝ) * √(-𝔥 (β t) (deriv β t) (deriv β t)) =
        2 * (1 * √(-𝔥 (c (a + 2 * t)) (deriv c (a + 2 * t)) (deriv c (a + 2 * t)))) := by
    intro a c t he
    rw [he.deriv_eq, deriv_aff, he.eq_of_nhds]
    simp only [map_smul, smul_apply, smul_eq_mul]
    have : ∀ X : ℝ, √(-(2 * (2 * X))) = 2 * √(-X) := fun X => by
      rw [show -(2 * (2 * X)) = 2 ^ 2 * -X by ring, Real.sqrt_mul (by norm_num), Real.sqrt_sq zero_le_two]
    rw [this]; ring
  refine ⟨β, hβ, ?_⟩
  have hh : (1 / 2 : ℝ) ∈ uIcc (0 : ℝ) 1 := by rw [uIcc_of_le zero_le_one]; constructor <;> norm_num
  rw [length, ← intervalIntegral.integral_add_adjacent_intervals
    (hi.mono_set (uIcc_subset_uIcc_left hh)) (hi.mono_set (uIcc_subset_uIcc_right hh))]
  congr 1
  · rw [intervalIntegral.integral_congr_Ioo_of_le (g := fun t => 2 * (1 * √(-𝔥 (γ (0 + 2 * t)) (deriv γ (0 + 2 * t))
      (deriv γ (0 + 2 * t))))) (by norm_num) fun t ht => key 0 γ t (by
        filter_upwards [Iio_mem_nhds ht.2] with s hs using e1 s (le_of_lt hs)),
      intervalIntegral.integral_const_mul,
      intervalIntegral.mul_integral_comp_add_mul (f := fun s => 1 * √(-𝔥 (γ s) (deriv γ s) (deriv γ s)))]
    norm_num [length]
  · rw [intervalIntegral.integral_congr_Ioo_of_le (g := fun t => 2 * (1 * √(-𝔥 (γ' (-1 + 2 * t)) (deriv γ' (-1 + 2 * t))
      (deriv γ' (-1 + 2 * t))))) (by norm_num) fun t ht => key (-1) γ' t (by
        filter_upwards [Ioi_mem_nhds ht.1] with s hs using e2 s (le_of_lt hs)),
      intervalIntegral.integral_const_mul,
      intervalIntegral.mul_integral_comp_add_mul (f := fun s => 1 * √(-𝔥 (γ' s) (deriv γ' s) (deriv γ' s)))]
    norm_num [length]

/-- The metric with narrower light cones `𝔥 + θ dt²`. -/
noncomputable def narrow (𝔥 : Met n) (θ : ℝ) : Met n := fun z => 𝔥 z + θ • dt2

theorem narrow_apply (θ : ℝ) (z v : V n) : narrow 𝔥 θ z v v = 𝔥 z v v + θ * v 0 ^ 2 := by
  change 𝔥 z v v + θ * (v 0 * v 0) = _; ring

/-- **Slack.** A timelike curve is timelike for narrower light cones. -/
theorem _root_.Flrw.TL.slack (h𝔥 : ContinuousOn 𝔥 M) (h : TL 𝔥 M γ x y) :
    ∃ θ ∈ Ioo (0 : ℝ) 1, TL (narrow 𝔥 θ) M γ x y := by
  let Good : ℝ → ℝ → Prop := fun θ t => ∀ v : V n, 0 < v 0 →
    ((t < 1 ∧ Tendsto (deriv γ) (𝓝[>] t) (𝓝 v)) ∨ (0 < t ∧ Tendsto (deriv γ) (𝓝[<] t) (𝓝 v))) →
    𝔥 (γ t) v v + θ * v 0 ^ 2 < 0
  -- transfer of a strict inequality to limits
  have trans : ∀ {l : Filter ℝ} [l.NeBot] {t : ℝ} {v : V n} {θ : ℝ}, 0 < θ → 0 < v 0 → t ∈ Icc (0 : ℝ) 1 →
      Tendsto γ l (𝓝[M] (γ t)) → Tendsto (deriv γ) l (𝓝 v) →
      (∀ᶠ τ in l, 𝔥 (γ τ) (deriv γ τ) (deriv γ τ) + 2 * θ * deriv γ τ 0 ^ 2 < 0) →
      𝔥 (γ t) v v + θ * v 0 ^ 2 < 0 := by
    intro l _ t v θ hθ hv ht h1 h2 h3
    have a1 : Tendsto (fun τ => 𝔥 (γ τ)) l (𝓝 (𝔥 (γ t))) := (h𝔥 _ (h.mem t ht)).tendsto.comp h1
    have h4 : Tendsto (fun τ => 𝔥 (γ τ) (deriv γ τ) (deriv γ τ) + 2 * θ * deriv γ τ 0 ^ 2) l
        (𝓝 (𝔥 (γ t) v v + 2 * θ * v 0 ^ 2)) :=
      (tendsto_clm (tendsto_clm a1 h2) h2).add
        (((tendsto_pi_nhds.1 h2 0).pow 2).const_mul _)
    have h5 := le_of_tendsto h4 (h3.mono fun _ h => h.le)
    nlinarith [mul_pos hθ (pow_pos hv 2)]
  have local' : ∀ {l : Filter ℝ} {t : ℝ} {v : V n}, FutAt 𝔥 (γ t) v → t ∈ Icc (0 : ℝ) 1 →
      Tendsto γ l (𝓝[M] (γ t)) → Tendsto (deriv γ) l (𝓝 v) → ∃ θ > 0,
      ∀ᶠ τ in l, 𝔥 (γ τ) (deriv γ τ) (deriv γ τ) + 2 * θ * deriv γ τ 0 ^ 2 < 0 := by
    intro l t v hv ht h1 h2
    refine ⟨-𝔥 (γ t) v v / (4 * v 0 ^ 2), div_pos (neg_pos.2 hv.2) (by have := hv.1; positivity), ?_⟩
    have a1 : Tendsto (fun τ => 𝔥 (γ τ)) l (𝓝 (𝔥 (γ t))) := (h𝔥 _ (h.mem t ht)).tendsto.comp h1
    have h4 : Tendsto (fun τ => 𝔥 (γ τ) (deriv γ τ) (deriv γ τ) +
        2 * (-𝔥 (γ t) v v / (4 * v 0 ^ 2)) * deriv γ τ 0 ^ 2) l
        (𝓝 (𝔥 (γ t) v v + 2 * (-𝔥 (γ t) v v / (4 * v 0 ^ 2)) * v 0 ^ 2)) :=
      (tendsto_clm (tendsto_clm a1 h2) h2).add
        (((tendsto_pi_nhds.1 h2 0).pow 2).const_mul _)
    refine h4.eventually (gt_mem_nhds ?_)
    have h5 : v 0 ≠ 0 := hv.1.ne'
    have : 𝔥 (γ t) v v + 2 * (-𝔥 (γ t) v v / (4 * v 0 ^ 2)) * v 0 ^ 2 = 𝔥 (γ t) v v / 2 := by
      field_simp; ring
    rw [this]; linarith [hv.2]
  have hmono : ∀ {θ θ' t : ℝ}, θ' ≤ θ → Good θ t → Good θ' t := fun hle hG v hv hh => by
    nlinarith [hG v hv hh, mul_le_mul_of_nonneg_right hle (sq_nonneg (v 0))]
  have main : ∃ θ > 0, ∀ t ∈ Icc (0 : ℝ) 1, Good θ t := by
    refine isCompact_Icc.induction_on (p := fun s => ∃ θ > 0, ∀ t ∈ s, Good θ t)
      ⟨1, one_pos, by simp⟩ (fun s t hst ⟨θ, h0, h1⟩ => ⟨θ, h0, fun u hu => h1 u (hst hu)⟩) ?_ ?_
    · rintro s t ⟨θ, h0, h1⟩ ⟨θ', h0', h1'⟩
      refine ⟨min θ θ', lt_min h0 h0', fun u hu => ?_⟩
      rcases hu with hu | hu
      exacts [hmono (min_le_left _ _) (h1 u hu), hmono (min_le_right _ _) (h1' u hu)]
    · intro t ht
      have near : ∀ {s : ℝ} {θ : ℝ}, 0 < θ → s ∈ Icc (0 : ℝ) 1 →
          (∀ᶠ τ in 𝓝 s, 𝔥 (γ τ) (deriv γ τ) (deriv γ τ) + 2 * θ * deriv γ τ 0 ^ 2 < 0) → Good θ s := by
        rintro s θ hθ hs h1 v hv (⟨h2, h3⟩ | ⟨h2, h3⟩)
        · exact trans hθ hv hs (h.tendsto_right ⟨hs.1, h2⟩) h3 (h1.filter_mono nhdsWithin_le_nhds)
        · exact trans hθ hv hs (h.tendsto_left ⟨h2, hs.2⟩) h3 (h1.filter_mono nhdsWithin_le_nhds)
      have hR : ∃ θ > 0, (∀ᶠ s in 𝓝[>] t, s ∈ Icc (0 : ℝ) 1 → Good θ s) ∧ ∀ v : V n, 0 < v 0 →
          t < 1 → Tendsto (deriv γ) (𝓝[>] t) (𝓝 v) → 𝔥 (γ t) v v + θ * v 0 ^ 2 < 0 := by
        rcases ht.2.lt_or_eq with h1 | h1
        · obtain ⟨v, hv, hl⟩ := h.right t ⟨ht.1, h1⟩
          obtain ⟨θ, hθ, hev⟩ := local' hv ht (h.tendsto_right ⟨ht.1, h1⟩) hl
          refine ⟨θ, hθ, ?_, fun w hw _ hl' => trans hθ hw ht (h.tendsto_right ⟨ht.1, h1⟩) hl' hev⟩
          filter_upwards [eventually_eventually_nhdsWithin.2 hev, self_mem_nhdsWithin] with s hs hs' hsI
          rw [isOpen_Ioi.nhdsWithin_eq hs'] at hs
          exact near hθ hsI hs
        · refine ⟨1, one_pos, ?_, fun v hv h2 => absurd h2 (by rw [h1]; exact lt_irrefl _)⟩
          filter_upwards [self_mem_nhdsWithin] with s hs hs'
          exact absurd hs'.2 (by rw [← h1]; exact not_le.2 hs)
      have hL : ∃ θ > 0, (∀ᶠ s in 𝓝[<] t, s ∈ Icc (0 : ℝ) 1 → Good θ s) ∧ ∀ v : V n, 0 < v 0 →
          0 < t → Tendsto (deriv γ) (𝓝[<] t) (𝓝 v) → 𝔥 (γ t) v v + θ * v 0 ^ 2 < 0 := by
        rcases ht.1.lt_or_eq with h1 | h1
        · obtain ⟨v, hv, hl⟩ := h.left t ⟨h1, ht.2⟩
          obtain ⟨θ, hθ, hev⟩ := local' hv ht (h.tendsto_left ⟨h1, ht.2⟩) hl
          refine ⟨θ, hθ, ?_, fun w hw _ hl' => trans hθ hw ht (h.tendsto_left ⟨h1, ht.2⟩) hl' hev⟩
          filter_upwards [eventually_eventually_nhdsWithin.2 hev, self_mem_nhdsWithin] with s hs hs' hsI
          rw [isOpen_Iio.nhdsWithin_eq hs'] at hs
          exact near hθ hsI hs
        · refine ⟨1, one_pos, ?_, fun v hv h2 => absurd h2 (by rw [← h1]; exact lt_irrefl _)⟩
          filter_upwards [self_mem_nhdsWithin] with s hs hs'
          exact absurd hs'.1 (by rw [h1]; exact not_le.2 hs)
      obtain ⟨θ₁, p1, r1, r1'⟩ := hR
      obtain ⟨θ₂, p2, r2, r2'⟩ := hL
      refine ⟨{s | s ∈ Icc (0 : ℝ) 1 → Good (min θ₁ θ₂) s} ∩ Icc 0 1, ?_, _, lt_min p1 p2,
        fun s hs => hs.1 hs.2⟩
      refine inter_mem (mem_nhdsWithin_of_mem_nhds ?_) self_mem_nhdsWithin
      rw [← nhdsNE_sup_pure, ← nhdsLT_sup_nhdsGT]
      refine mem_sup.2 ⟨mem_sup.2 ⟨?_, ?_⟩, mem_pure.2 fun _ v hv hh => ?_⟩
      · filter_upwards [r2] with s hs hs' using hmono (min_le_right _ _) (hs hs')
      · filter_upwards [r1] with s hs hs' using hmono (min_le_left _ _) (hs hs')
      · rcases hh with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · nlinarith [r1' v hv h1 h2, mul_le_mul_of_nonneg_right (min_le_left θ₁ θ₂) (sq_nonneg (v 0))]
        · nlinarith [r2' v hv h1 h2, mul_le_mul_of_nonneg_right (min_le_right θ₁ θ₂) (sq_nonneg (v 0))]
  obtain ⟨θ, hθ, hG⟩ := main
  have hG' : ∀ t ∈ Icc (0 : ℝ) 1, Good (min θ (1 / 2)) t := fun t ht => hmono (min_le_left _ _) (hG t ht)
  refine ⟨min θ (1 / 2), ⟨by positivity, (min_le_right _ _).trans_lt (by norm_num)⟩,
    h.cont, h.src, h.tgt, h.mem, h.pw, fun t ht => ?_, fun t ht => ?_⟩
  · obtain ⟨v, hv, hl⟩ := h.right t ht
    exact ⟨v, ⟨hv.1, by
      rw [narrow_apply]; exact hG' t (Ico_subset_Icc_self ht) v hv.1 (.inl ⟨ht.2, hl⟩)⟩, hl⟩
  · obtain ⟨v, hv, hl⟩ := h.left t ht
    exact ⟨v, ⟨hv.1, by
      rw [narrow_apply]; exact hG' t (Ioc_subset_Icc_self ht) v hv.1 (.inr ⟨ht.1, hl⟩)⟩, hl⟩

/-! ## Parametrization by time -/

/-- **A timelike curve can be parametrized by an affine function of the time coordinate.** The one-sided
velocities then have a constant time component. -/
theorem _root_.Flrw.TL.reparam (h : TL 𝔥 M γ x y) : ∃ β, TL 𝔥 M β x y ∧
    (∀ t ∈ Icc (0 : ℝ) 1, β t 0 = x 0 + (y 0 - x 0) * t) ∧
    (∀ t ∈ Icc (0 : ℝ) 1, β t ∈ γ '' Icc 0 1) ∧ ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ β '' Icc 0 1 := by
  have hL : 0 < y 0 - x 0 := sub_pos.2 h.time_lt
  set L := y 0 - x 0 with hLdef
  have hlt : ∀ s t : ℝ, 0 ≤ s → s < t → t ≤ 1 → γ s 0 < γ t 0 := fun s t hs hst ht =>
    h.linear_lt (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0)
      (fun _ _ v hv => hv.1) hs hst ht
  let pr : ℝ → ℝ := fun t => max 0 (min 1 t)
  have prI : ∀ t, pr t ∈ Icc (0 : ℝ) 1 := fun t => ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
  have pre : ∀ t ∈ Icc (0 : ℝ) 1, pr t = t := fun t ht => by
    simp only [pr]; rw [min_eq_right ht.2, max_eq_right ht.1]
  have prc : Continuous pr := by fun_prop
  let g : ℝ → ℝ := fun t => (γ (pr t) 0 - x 0) / L + (t - pr t)
  have hge : ∀ t ∈ Icc (0 : ℝ) 1, g t = (γ t 0 - x 0) / L := fun t ht => by simp only [g]; rw [pre t ht]; ring
  have g0 : g 0 = 0 := by rw [hge 0 (by simp), h.src]; simp
  have g1 : g 1 = 1 := by rw [hge 1 (by simp), h.tgt]; exact div_self hL.ne'
  have hgc : Continuous g := by
    have c1 : Continuous fun t => γ (pr t) := h.cont.comp_continuous prc prI
    exact (((continuous_apply 0).comp c1).sub continuous_const).div_const _ |>.add (continuous_id.sub prc)
  have hgm : StrictMono g := by
    intro s t hst
    have a1 : pr s ≤ pr t := max_le_max le_rfl (min_le_min le_rfl hst.le)
    have a2 : pr t - pr s ≤ t - s := by
      simp only [pr]
      rcases le_total 1 s with q | q <;> rcases le_total 1 t with q' | q' <;>
      rcases le_total 0 s with r | r <;> rcases le_total 0 t with r' | r' <;>
      simp only [min_eq_left, min_eq_right, max_eq_left, max_eq_right, zero_le_one, q, q', r, r'] <;> linarith
    simp only [g]
    rcases a1.eq_or_lt with h1 | h1
    · rw [h1]; linarith
    · have := div_lt_div_of_pos_right (sub_lt_sub_right (hlt _ _ (prI s).1 h1 (prI t).2) (x 0)) hL
      linarith
  have hgs : Function.Surjective g := by
    refine hgc.surjective ?_ ?_
    · refine tendsto_atTop_mono' _ ?_ tendsto_id
      filter_upwards [eventually_ge_atTop 1] with t ht
      have e : pr t = 1 := by simp only [pr]; rw [min_eq_left ht]; simp
      simp only [g, e, h.tgt, id]; rw [← hLdef, div_self hL.ne']; linarith
    · refine tendsto_atBot_mono' _ ?_ tendsto_id
      filter_upwards [eventually_le_atBot 0] with t ht
      have e : pr t = 0 := by simp only [pr]; rw [min_eq_right (ht.trans zero_le_one), max_eq_left ht]
      simp only [g, e, h.src, id]; simp
  let e : ℝ ≃ₜ ℝ := (hgm.orderIsoOfSurjective g hgs).toHomeomorph
  have he : ∀ t, e t = g t := fun _ => rfl
  let φ : ℝ → ℝ := e.symm
  have hφg : ∀ t, g (φ t) = t := fun t => e.apply_symm_apply t
  have hgφ : ∀ t, φ (g t) = t := fun t => e.symm_apply_apply t
  have hφm : StrictMono φ := fun s t hst => hgm.lt_iff_lt.1 (by rw [hφg, hφg]; exact hst)
  have φ0 : φ 0 = 0 := by rw [← g0, hgφ, g0]
  have φ1 : φ 1 = 1 := by rw [← g1, hgφ, g1]
  have hφc : Continuous φ := e.symm.continuous
  have φI : ∀ t ∈ Icc (0 : ℝ) 1, φ t ∈ Icc (0 : ℝ) 1 := fun t ht =>
    ⟨φ0 ▸ hφm.monotone ht.1, φ1 ▸ hφm.monotone ht.2⟩
  have φI' : ∀ t ∈ Ioo (0 : ℝ) 1, φ t ∈ Ioo (0 : ℝ) 1 := fun t ht => ⟨φ0 ▸ hφm ht.1, φ1 ▸ hφm ht.2⟩
  obtain ⟨S, hS, hd⟩ := h.pw
  obtain ⟨S₂, hS₂, hd₂⟩ := h.good
  let S' : Set ℝ := g '' (S ∪ S₂)
  have hS' : S'.Finite := (hS.union hS₂).image g
  -- derivatives off the finite set
  have key : ∀ t ∈ Ioo (0 : ℝ) 1, t ∉ S' → ContDiffAt ℝ 1 φ t ∧ ContDiffAt ℝ 1 γ (φ t) ∧
      deriv (γ ∘ φ) t = (L / deriv γ (φ t) 0) • deriv γ (φ t) := by
    intro t ht htS
    have h1 : φ t ∉ S ∪ S₂ := fun h2 => htS ⟨φ t, h2, hφg t⟩
    rw [mem_union, not_or] at h1
    have h2 := hd _ (φI' t ht) h1.1
    obtain ⟨h3, h4⟩ := hd₂ _ (φI' t ht) h1.2
    have h5 : g =ᶠ[𝓝 (φ t)] fun s => (γ s 0 - x 0) / L := by
      filter_upwards [Ioo_mem_nhds (φI' t ht).1 (φI' t ht).2] with s hs using hge s (Ioo_subset_Icc_self hs)
    have h6 : HasDerivAt g (deriv γ (φ t) 0 / L) (φ t) :=
      (((hasDerivAt_pi.1 h3 0).sub_const (x 0)).div_const L).congr_of_eventuallyEq h5
    have h7 : ContDiffAt ℝ 1 g (φ t) :=
      (((contDiffAt_pi.1 h2 0).sub contDiffAt_const).div_const L).congr_of_eventuallyEq h5
    have h8 : deriv γ (φ t) 0 / L ≠ 0 := (div_pos h4.1 hL).ne'
    have c1 : ContDiffAt ℝ 1 φ t :=
      e.toOpenPartialHomeomorph.contDiffAt_symm_deriv h8 (mem_univ t) h6 h7
    have c2 : HasDerivAt φ (deriv γ (φ t) 0 / L)⁻¹ t :=
      e.toOpenPartialHomeomorph.hasDerivAt_symm (mem_univ t) h8 h6
    refine ⟨c1, h2, ?_⟩
    rw [(h3.scomp t c2).deriv, inv_div]
  have lim : ∀ {l : Filter ℝ} {t : ℝ} {v : V n}, FutAt 𝔥 (γ (φ t)) v →
      (∀ᶠ s in l, s ∈ Ioo (0 : ℝ) 1 ∧ s ∉ S') → Tendsto (fun s => deriv γ (φ s)) l (𝓝 v) →
      FutAt 𝔥 (γ (φ t)) ((L / v 0) • v) ∧ Tendsto (deriv (γ ∘ φ)) l (𝓝 ((L / v 0) • v)) := by
    intro l t v hv hev hl
    refine ⟨hv.smul (div_pos hL hv.1), ?_⟩
    refine (((tendsto_const_nhds (x := L)).div (tendsto_pi_nhds.1 hl 0) hv.1.ne').smul hl).congr' ?_
    filter_upwards [hev] with s hs using (key s hs.1 hs.2).2.2.symm
  have hfin : ∀ t : ℝ, ∀ᶠ s in 𝓝[≠] t, s ∉ S' := fun t => by
    have : (S' \ {t})ᶜ ∈ 𝓝 t := (hS'.sdiff (t := {t})).isClosed.isOpen_compl.mem_nhds (by simp)
    filter_upwards [mem_nhdsWithin_of_mem_nhds this, self_mem_nhdsWithin] with s h1 h2 h3
    exact h1 ⟨h3, h2⟩
  refine ⟨γ ∘ φ, ⟨h.cont.comp hφc.continuousOn φI, by simp [φ0, h.src], by simp [φ1, h.tgt],
    fun t ht => h.mem _ (φI t ht), ⟨S', hS', fun t ht htS => ?_⟩, fun t ht => ?_, fun t ht => ?_⟩,
    fun t ht => ?_, fun t ht => ⟨φ t, φI t ht, rfl⟩, fun t ht => ⟨g t, ?_, ?_⟩⟩
  · obtain ⟨c1, c2, _⟩ := key t ht htS
    exact c2.comp t c1
  · have ht' : φ t ∈ Ico (0 : ℝ) 1 := ⟨(φI t (Ico_subset_Icc_self ht)).1, φ1 ▸ hφm ht.2⟩
    obtain ⟨v, hv, hl⟩ := h.right (φ t) ht'
    refine ⟨_, lim hv ?_ (hl.comp (tendsto_nhdsWithin_iff.2
      ⟨hφc.continuousAt.tendsto.mono_left nhdsWithin_le_nhds, ?_⟩))⟩
    · filter_upwards [Ioo_mem_nhdsGT ht.2, (hfin t).filter_mono (nhdsWithin_mono _ fun s hs => ne_of_gt hs)]
        with s h1 h2 using ⟨⟨ht.1.trans_lt h1.1, h1.2⟩, h2⟩
    · filter_upwards [self_mem_nhdsWithin] with s hs using hφm hs
  · have ht' : φ t ∈ Ioc (0 : ℝ) 1 := ⟨φ0 ▸ hφm ht.1, (φI t (Ioc_subset_Icc_self ht)).2⟩
    obtain ⟨v, hv, hl⟩ := h.left (φ t) ht'
    refine ⟨_, lim hv ?_ (hl.comp (tendsto_nhdsWithin_iff.2
      ⟨hφc.continuousAt.tendsto.mono_left nhdsWithin_le_nhds, ?_⟩))⟩
    · filter_upwards [Ioo_mem_nhdsLT ht.1, (hfin t).filter_mono (nhdsWithin_mono _ fun s hs => ne_of_lt hs)]
        with s h1 h2 using ⟨⟨h1.1, h1.2.trans_le ht.2⟩, h2⟩
    · filter_upwards [self_mem_nhdsWithin] with s hs using hφm hs
  · have h1 := hge _ (φI t ht)
    rw [hφg, eq_div_iff hL.ne'] at h1
    simp only [Function.comp]; linarith
  · exact ⟨g0 ▸ hgm.monotone ht.1, g1 ▸ hgm.monotone ht.2⟩
  · simp only [Function.comp, hgφ]

/-- If the time component of the curve is affine, the velocities have the corresponding time component. -/
theorem _root_.Flrw.TL.time_comp (h : TL 𝔥 M γ x y) {L : ℝ}
    (hL : ∀ t ∈ Icc (0 : ℝ) 1, γ t 0 = x 0 + L * t) :
    (∀ t ∈ Ico (0 : ℝ) 1, ∃ v, FutAt 𝔥 (γ t) v ∧ v 0 = L ∧ Tendsto (deriv γ) (𝓝[>] t) (𝓝 v)) ∧
    ∀ t ∈ Ioc (0 : ℝ) 1, ∃ v, FutAt 𝔥 (γ t) v ∧ v 0 = L ∧ Tendsto (deriv γ) (𝓝[<] t) (𝓝 v) := by
  have key : ∀ {l : Filter ℝ} [l.NeBot] {v : V n}, 0 < v 0 → (∀ᶠ s in l, s ∈ Ioo (0 : ℝ) 1) →
      Tendsto (deriv γ) l (𝓝 v) → v 0 = L := by
    intro l _ v hv hev hl
    refine tendsto_nhds_unique (tendsto_pi_nhds.1 hl 0) (tendsto_const_nhds.congr' ?_)
    have hne : v ≠ 0 := by rintro rfl; simp at hv
    filter_upwards [hev, hl.eventually_ne hne] with s hs h1
    have hd : DifferentiableAt ℝ γ s := by
      by_contra h5; exact h1 (deriv_zero_of_not_differentiableAt h5)
    have h2 := hasDerivAt_pi.1 hd.hasDerivAt 0
    have h3 : HasDerivAt (fun s => γ s 0) L s := by
      have : HasDerivAt (fun s => x 0 + L * s) L s := by
        simpa using ((hasDerivAt_id s).const_mul L).const_add (x 0)
      refine this.congr_of_eventuallyEq ?_
      filter_upwards [Ioo_mem_nhds hs.1 hs.2] with τ hτ using hL τ (Ioo_subset_Icc_self hτ)
    exact h3.unique h2
  constructor
  · intro t ht
    obtain ⟨v, hv, hl⟩ := h.right t ht
    exact ⟨v, hv, key hv.1 (by filter_upwards [Ioo_mem_nhdsGT ht.2] with s hs using
      ⟨ht.1.trans_lt hs.1, hs.2⟩) hl, hl⟩
  · intro t ht
    obtain ⟨v, hv, hl⟩ := h.left t ht
    exact ⟨v, hv, key hv.1 (by filter_upwards [Ioo_mem_nhdsLT ht.1] with s hs using
      ⟨hs.1, hs.2.trans_le ht.2⟩) hl, hl⟩

end Flrw.Gen
