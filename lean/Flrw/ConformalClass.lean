import Flrw.Criterion
import Flrw.NoIsometry

/-! # The metrics `b² (-dt² + t^{2p}|dx|²)`, `b` continuous and positive up to `t = 0`

Theorem A′ of `feedback/VOLUME_BLIND.md` for `K = 0` and `a = t^p`, from the criterion
`Gen.no_local_extension`. `b` is any function of `(t,x)`, so the metrics have no symmetry in general.
The case `b = 1` gives `Flrw.no_local_extension` again. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

/-! ## Weights and conformal factors -/

theorem length_mono {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 M γ x y) (h𝔥 : ContinuousOn 𝔥 M)
    {Ω Ω' : V n → ℝ} (hΩ : ContinuousOn Ω M) (hΩ' : ContinuousOn Ω' M)
    (hle : ∀ t ∈ Icc (0 : ℝ) 1, Ω (γ t) ≤ Ω' (γ t)) : length 𝔥 Ω γ ≤ length 𝔥 Ω' γ := by
  have hs : γ '' Icc 0 1 ⊆ M := by rintro _ ⟨t, ht, rfl⟩; exact h.mem t ht
  have int : ∀ {Ω : V n → ℝ}, ContinuousOn Ω M → IntervalIntegrable
      (fun t => Ω (γ t) * √(-𝔥 (γ t) (deriv γ t) (deriv γ t))) volume 0 1 := fun {Ω} hΩ => by
    refine (intervalIntegrable_iff_integrableOn_Icc_of_le zero_le_one).2 ?_
    refine h.integrable (Φ := fun p => Ω p.1 * √(-𝔥 p.1 p.2 p.2)) ?_
    have c1 : ContinuousOn (fun p : V n × V n => Ω p.1) ((γ '' Icc 0 1) ×ˢ univ) :=
      hΩ.comp continuousOn_fst fun p hp => hs hp.1
    have c2 : ContinuousOn (fun p : V n × V n => 𝔥 p.1) ((γ '' Icc 0 1) ×ˢ univ) :=
      h𝔥.comp continuousOn_fst fun p hp => hs hp.1
    exact c1.mul ((c2.clm_apply continuousOn_snd).clm_apply continuousOn_snd).neg.sqrt
  exact intervalIntegral.integral_mono_on zero_le_one (int hΩ) (int hΩ') fun t ht =>
    mul_le_mul_of_nonneg_right (hle t ht) (Real.sqrt_nonneg _)

theorem length_const (k : ℝ) (γ : ℝ → V n) : length 𝔥 (fun _ => k) γ = k * length 𝔥 (fun _ => 1) γ := by
  simp only [length, one_mul, intervalIntegral.integral_const_mul]

/-- Bounds for a weight along all curves give bounds for the separation. -/
theorem sep_between {b : V n → ℝ} {x y : V n} {k K B : ℝ} (hk : 0 < k) (hK : 0 ≤ K)
    (hB : ∀ γ, TL 𝔥 M γ x y → length 𝔥 (fun _ => 1) γ ≤ B)
    (h : ∀ γ, TL 𝔥 M γ x y → k * length 𝔥 (fun _ => 1) γ ≤ length 𝔥 b γ ∧
      length 𝔥 b γ ≤ K * length 𝔥 (fun _ => 1) γ) :
    k * tsep 𝔥 M x y ≤ sep 𝔥 M b x y ∧ sep 𝔥 M b x y ≤ K * tsep 𝔥 M x y := by
  have hB' : ∀ γ, TL 𝔥 M γ x y → length 𝔥 b γ ≤ K * B := fun γ hγ =>
    (h γ hγ).2.trans (mul_le_mul_of_nonneg_left (hB γ hγ) hK)
  constructor
  · rw [← le_div_iff₀' hk]
    refine sep_le (div_nonneg (Real.sSup_nonneg ?_) hk.le) fun γ hγ => ?_
    · rintro _ ⟨γ, hγ, rfl⟩
      exact (mul_nonneg hk.le (length_nonneg γ)).trans (h γ hγ).1
    · rw [le_div_iff₀' hk]; exact (h γ hγ).1.trans (le_sep hB' hγ)
  · refine sep_le (mul_nonneg hK (Real.sSup_nonneg ?_)) fun γ hγ =>
      (h γ hγ).2.trans (mul_le_mul_of_nonneg_left (le_sep hB hγ) hK)
    rintro _ ⟨γ, _, rfl⟩; exact length_nonneg γ

/-- The metric `b² 𝔥`. -/
noncomputable def cmul (b : V n → ℝ) (𝔥 : Met n) : Met n := fun z => b z ^ 2 • 𝔥 z

theorem cmul_apply (b : V n → ℝ) (z u v : V n) : cmul b 𝔥 z u v = b z ^ 2 * 𝔥 z u v := rfl

section cmul
variable {b : V n → ℝ} (hb : ∀ z ∈ M, 0 < b z)
include hb

theorem futAt_cmul {z v : V n} (hz : z ∈ M) : FutAt (cmul b 𝔥) z v ↔ FutAt 𝔥 z v := by
  have := pow_pos (hb z hz) 2
  rw [FutAt, FutAt, cmul_apply]
  exact and_congr_right fun _ => ⟨fun h => by by_contra h1; push Not at h1; nlinarith [mul_nonneg this.le h1],
    fun h => mul_neg_of_pos_of_neg this h⟩

theorem tl_cmul {γ : ℝ → V n} {x y : V n} : TL (cmul b 𝔥) M γ x y ↔ TL 𝔥 M γ x y := by
  constructor <;> intro h
  · exact ⟨h.cont, h.src, h.tgt, h.mem, h.pw,
      fun t ht => (h.right t ht).imp fun v hv => ⟨(futAt_cmul hb (h.mem t (Ico_subset_Icc_self ht))).1 hv.1, hv.2⟩,
      fun t ht => (h.left t ht).imp fun v hv => ⟨(futAt_cmul hb (h.mem t (Ioc_subset_Icc_self ht))).1 hv.1, hv.2⟩⟩
  · exact ⟨h.cont, h.src, h.tgt, h.mem, h.pw,
      fun t ht => (h.right t ht).imp fun v hv => ⟨(futAt_cmul hb (h.mem t (Ico_subset_Icc_self ht))).2 hv.1, hv.2⟩,
      fun t ht => (h.left t ht).imp fun v hv => ⟨(futAt_cmul hb (h.mem t (Ioc_subset_Icc_self ht))).2 hv.1, hv.2⟩⟩

theorem length_cmul {γ : ℝ → V n} (h : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ M) :
    length (cmul b 𝔥) (fun _ => 1) γ = length 𝔥 b γ := by
  refine intervalIntegral.integral_congr fun t ht => ?_
  rw [uIcc_of_le zero_le_one] at ht
  simp only [cmul_apply]
  rw [one_mul, ← mul_neg, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (hb _ (h t ht)).le]

theorem tsep_cmul (x y : V n) : tsep (cmul b 𝔥) M x y = sep 𝔥 M b x y := by
  unfold tsep sep
  congr 1; ext L
  constructor
  · rintro ⟨γ, hγ, rfl⟩; exact ⟨γ, (tl_cmul hb).1 hγ, length_cmul hb hγ.mem⟩
  · rintro ⟨γ, hγ, rfl⟩; exact ⟨γ, (tl_cmul hb).2 hγ, (length_cmul hb hγ.mem).symm⟩

end cmul

/-- (H-a) is stable under multiplication by a continuous factor with a positive lower bound. -/
theorem Causal.cmul (hC : Causal M 𝔥) (h𝔥 : ContinuousOn 𝔥 M) {b : V n → ℝ} {c : ℝ} (hc : 0 < c)
    (hb : ∀ z ∈ M, c ≤ b z) (hbc : ContinuousOn b M) : Causal M (cmul b 𝔥) := by
  have hb' : ∀ z ∈ M, 0 < b z := fun z hz => hc.trans_le (hb z hz)
  refine ⟨fun z hz w hw => mul_nonneg (sq_nonneg _) (hC.spacelike z hz w hw), ?_, ?_⟩
  · intro α β P Q hα hβ
    obtain ⟨H, h1, h2⟩ := hC.homotopy ((tl_cmul hb').1 hα) ((tl_cmul hb').1 hβ)
    exact ⟨H, fun u hu => (tl_cmul hb').2 (h1 u hu), h2⟩
  · intro γ hγ
    refine (hC.complete γ fun s t hs hst ht => (tl_cmul hb').1 (hγ s t hs hst ht)).imp_right ?_
    intro h s hs C
    obtain ⟨t, ht, β, hβ, hl⟩ := h s hs (C / c)
    refine ⟨t, ht, β, (tl_cmul hb').2 hβ, ?_⟩
    rw [length_cmul hb' hβ.mem]
    refine lt_of_lt_of_le ?_ (length_mono hβ h𝔥 (Ω := fun _ => c) continuousOn_const hbc
      fun t ht => hb _ (hβ.mem t ht))
    rw [length_const, mul_comm]; exact (div_lt_iff₀ hc).1 hl

/-! ## FLRW has the causal facts -/

variable {p : ℝ}

set_option maxSynthPendingDepth 4 in
theorem flrw_continuousOn : ContinuousOn (flrw p : Met n) (pos n) := by
  have h1 : ContinuousOn (fun z : V n => z 0 ^ (2 * p)) (pos n) :=
    (continuous_apply (0 : Fin (n + 1))).continuousOn.rpow_const fun z hz => Or.inl (ne_of_gt hz)
  exact continuousOn_const.add (h1.smul continuousOn_const)

/-- (H-a) for FLRW. -/
theorem causal_flrw (h0 : 0 < p) (h1 : p < 1) : Causal (pos n) (flrw p) where
  spacelike z hz w hw := flrw_spacelike hz w hw
  homotopy := by
    intro α β P Q hα hβ
    have ha := hα.toConf h1
    have hb := hβ.toConf h1
    have hP : P ∈ pos n := hα.src ▸ hα.mem 0 (by simp)
    have hQ : Q ∈ pos n := hα.tgt ▸ hα.mem 1 (by simp)
    refine ⟨fun u t => Flrw.ofConf p ((1 - u) • (Flrw.toConf p ∘ α) t + u • (Flrw.toConf p ∘ β) t),
      fun u hu => ?_, ?_, fun t ht => ?_, fun t ht => ?_⟩
    · have := (ha.combo hb hu).ofConf h1
      rwa [ofConf_toConf h1 hP, ofConf_toConf h1 hQ] at this
    · rintro ⟨u, t⟩ ⟨hu, ht⟩
      have c0 : ContinuousOn (fun q : ℝ × ℝ => (1 - q.1) • (Flrw.toConf p ∘ α) q.2 +
          q.1 • (Flrw.toConf p ∘ β) q.2) (Icc 0 1 ×ˢ Icc 0 1) := by
        have t2 := ha.cont.comp (continuousOn_snd (s := Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1)) fun q hq => hq.2
        have t3 := hb.cont.comp (continuousOn_snd (s := Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1)) fun q hq => hq.2
        exact ((continuousOn_const.sub continuousOn_fst).smul t2).add (continuousOn_fst.smul t3)
      exact ContinuousAt.comp_continuousWithinAt (f := fun q : ℝ × ℝ =>
        (1 - q.1) • (Flrw.toConf p ∘ α) q.2 + q.1 • (Flrw.toConf p ∘ β) q.2)
        (ofConf_good h1 ((ha.combo hb hu).mem t ht)).1.continuousAt (c0 (u, t) ⟨hu, ht⟩)
    · simp only [sub_zero, one_smul, zero_smul, add_zero, Function.comp]
      exact ⟨t, ht, (ofConf_toConf h1 (hα.mem t ht)).symm⟩
    · refine ⟨t, ht, ?_⟩
      simp only [sub_self, one_smul, zero_smul, zero_add, Function.comp]
      exact ofConf_toConf h1 (hβ.mem t ht)
  complete := by
    intro γ hγ
    let z : ℝ → V n := fun t => Flrw.toConf p (γ t)
    have inc : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 → Fut (z t - z s) := fun s t hs hst ht =>
      ((hγ s t hs hst ht).toConf h1).fut
    have hm : ∀ t ∈ Ioo (0 : ℝ) 1, γ t ∈ pos n := fun t ht => by
      have h2 := hγ 0 t le_rfl ht.1 ht.2
      exact h2.tgt ▸ h2.mem 1 (by simp)
    have zpos : ∀ t ∈ Ioo (0 : ℝ) 1, z t ∈ pos n := fun t ht => toConf_mem h1 (hm t ht)
    by_cases hb : ∃ B, ∀ t ∈ Ioo (0 : ℝ) 1, z t 0 ≤ B
    · left
      obtain ⟨B, hB⟩ := hb
      obtain ⟨L, hL⟩ := exists_limit (f := z) (fun s hs t ht hst => by
        rcases hst.eq_or_lt with rfl | hst
        · rw [sub_self]; exact CFut.zero
        · exact (inc s t hs.1.le hst ht.2).cfut) hB
      have half : (1 / 2 : ℝ) ∈ Ioo (0 : ℝ) 1 := ⟨by norm_num, by norm_num⟩
      have hL0 : L ∈ pos n := by
        have h2 : 0 < z (1 / 2) 0 := zpos _ half
        refine h2.trans_le (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
        filter_upwards [Ioo_mem_nhdsLT half.2] with t ht
        have := (inc _ t half.1.le ht.1 ht.2).1
        simp only [Pi.sub_apply] at this; linarith
      refine ⟨Flrw.ofConf p L, ofConf_mem h1 hL0, ?_⟩
      refine ((ofConf_good h1 hL0).1.continuousAt.tendsto.comp hL).congr' ?_
      filter_upwards [Ioo_mem_nhdsLT (zero_lt_one (α := ℝ))] with t ht
      exact ofConf_toConf h1 (hm t ht)
    · right
      push Not at hb
      intro s0 hs0 C
      obtain ⟨s1, hs1, hs1'⟩ := exists_between hs0.2
      have hu := inc s0 s1 hs0.1.le hs1 hs1'
      obtain ⟨κ, hκ, hκf⟩ := exists_margin hu
      have hz0 := zpos s0 hs0
      have hc : 0 < cfac p (z s0) :=
        mul_pos (Real.rpow_pos_of_pos (by linarith) _) (Real.rpow_pos_of_pos hz0 _)
      obtain ⟨s, hs, hsB⟩ := hb (z s1 0 + (C / cfac p (z s0)) ^ 2 / (2 * κ))
      have hp2 : 0 ≤ (C / cfac p (z s0)) ^ 2 / (2 * κ) := by positivity
      have hs1s : s1 < s := by
        by_contra h
        rcases (not_lt.1 h).eq_or_lt with h | h
        · rw [h] at hsB; linarith
        · have := (inc s s1 hs.1.le h hs1').1
          simp only [Pi.sub_apply] at this; linarith
      have hv := inc s1 s (hs0.1.trans hs1).le hs1s hs.2
      have hΔ := inc s0 s hs0.1.le (hs1.trans hs1s) hs.2
      obtain ⟨β, hβ, hβl⟩ := le_length_ofConf h0 h1 hz0 hΔ
      rw [ofConf_toConf h1 (hm s0 hs0), ofConf_toConf h1 (hm s hs)] at hβ
      refine ⟨s, ⟨hs1.trans hs1s, hs.2⟩, β, hβ, lt_of_lt_of_le ?_ hβl⟩
      have h6 : 2 * κ * (z s 0 - z s1 0) ≤ len (z s - z s0) ^ 2 := by
        have h7 := margin_le hu hv hκf
        rwa [show z s1 - z s0 + (z s - z s1) = z s - z s0 by abel, ← len_sq hΔ.2.le] at h7
      have h12 : (C / cfac p (z s0)) ^ 2 < 2 * κ * (z s 0 - z s1 0) := by
        rw [← div_lt_iff₀' (by positivity)]; linarith
      rw [← div_lt_iff₀' hc]
      exact lt_of_pow_lt_pow_left₀ 2 (Real.sqrt_nonneg _) (h12.trans_le h6)

/-! ## (H-b) for the conformal class -/

/-- A past end of FLRW converges to a point `(0,x₀)` of the big bang, in conformal coordinates. -/
theorem exists_apex (h1 : p < 1) {σ : ℝ → V n} {r₀ : ℝ} (hr₀ : 0 < r₀)
    (hσ : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → ∃ γ, TL (flrw p) (pos n) γ (σ s) (σ s'))
    (hinext : ¬ ∃ P ∈ pos n, Tendsto σ (𝓝[>] 0) (𝓝 P)) : ∃ x₀ : Fin n → ℝ,
    Tendsto (fun s : ℝ => toConf p (σ s)) (𝓝[>] 0) (𝓝 (apex x₀)) ∧
      ∀ s ∈ Ioo 0 r₀, σ s ∈ pos n ∧ Fut (toConf p (σ s) - apex x₀) := by
  let z : ℝ → V n := fun s => toConf p (σ s)
  have inc : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → Fut (z s' - z s) := fun s s' a b c => by
    obtain ⟨α, hα⟩ := hσ s s' a b c
    exact (hα.toConf h1).fut
  have hm : ∀ s ∈ Ioo 0 r₀, σ s ∈ pos n := fun s hs => by
    obtain ⟨α, hα⟩ := hσ (s / 2) s (half_pos hs.1) (by linarith [hs.1]) hs.2
    exact hα.tgt ▸ hα.mem 1 (by simp)
  have zpos : ∀ s ∈ Ioo 0 r₀, 0 < z s 0 := fun s hs => toConf_mem h1 (hm s hs)
  obtain ⟨L, hL⟩ := exists_limit (f := fun t => -z (r₀ * (1 - t))) (B := 0)
    (fun s hs t ht hst => by
      rcases hst.eq_or_lt with rfl | hst
      · rw [sub_self]; exact CFut.zero
      · have := inc (r₀ * (1 - t)) (r₀ * (1 - s)) (mul_pos hr₀ (by linarith [ht.2]))
          (by nlinarith) (by nlinarith [hs.1])
        rw [neg_sub_neg]; exact this.cfut)
    (fun t ht => by
      have := zpos (r₀ * (1 - t)) ⟨mul_pos hr₀ (by linarith [ht.2]), by nlinarith [ht.1]⟩
      simp only [Pi.neg_apply]; linarith)
  have hlim : Tendsto z (𝓝[>] 0) (𝓝 (-L)) := by
    have h2 : Tendsto (fun s : ℝ => 1 - s / r₀) (𝓝[>] 0) (𝓝[<] 1) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Continuous fun s : ℝ => 1 - s / r₀ := by fun_prop
        simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with s hs
        have : 0 < s / r₀ := div_pos hs hr₀
        change 1 - s / r₀ < 1; linarith
    refine (hL.comp h2).neg.congr fun s => ?_
    simp only [Function.comp, neg_neg]
    rw [sub_sub_cancel, mul_div_cancel₀ _ hr₀.ne']
  have hIoo : Ioo 0 r₀ ∈ 𝓝[>] (0 : ℝ) := Ioo_mem_nhdsGT hr₀
  have hL0 : (-L) 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hinext ⟨ofConf p (-L), ofConf_mem h1 h, ?_⟩)
      (ge_of_tendsto (tendsto_pi_nhds.1 hlim 0) ?_)
    · refine ((ofConf_good h1 h).1.continuousAt.tendsto.comp hlim).congr' ?_
      filter_upwards [hIoo] with s hs using ofConf_toConf h1 (hm s hs)
    · filter_upwards [hIoo] with s hs using (zpos s hs).le
  have hap : apex (fun i : Fin n => (-L) i.succ) = -L := by
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · rw [hL0]; rfl
    · rfl
  refine ⟨fun i => (-L) i.succ, by rw [hap]; exact hlim, fun s hs => ⟨hm s hs, ?_⟩⟩
  rw [hap]
  have h3 : CFut (z (s / 2) - -L) := by
    refine isClosed_cfut.mem_of_tendsto (hlim.const_sub (z (s / 2))) ?_
    filter_upwards [Ioo_mem_nhdsGT (half_pos hs.1)] with s' hs'
    exact (inc s' (s / 2) hs'.1 hs'.2 (by linarith [hs.1, hs.2])).cfut
  have h4 := fut_add (inc (s / 2) s (half_pos hs.1) (by linarith [hs.1]) hs.2) h3
  rwa [sub_add_sub_cancel] at h4

/-- FLRW lengths are at most the difference of `t`. -/
theorem flrw_length_le {γ : ℝ → V n} {x y : V n} (h : TL (flrw p) (pos n) γ x y) :
    length (flrw p) (fun _ => 1) γ ≤ y 0 - x 0 := by
  let π : V n →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0
  refine h.length_le (F := π) (fun _ _ => π.contDiff.contDiffAt) (fun _ _ => zero_le_one)
    fun t ht v hv => ?_
  rw [π.fderiv, one_mul]
  refine Real.sqrt_le_iff.2 ⟨hv.1.le, ?_⟩
  have := mul_nonneg (Real.rpow_nonneg (le_of_lt (h.mem t ht)) (2 * p)) (sdot_self_nonneg v)
  rw [flrw_apply]; change _ ≤ v 0 ^ 2; nlinarith

/-- The points between `(0,x₀)` and `σ(r)` converge to `(0,x₀)`. -/
theorem eventually_near (h1 : p < 1) {σ : ℝ → V n} {x₀ : Fin n → ℝ}
    (hlim : Tendsto (fun s : ℝ => toConf p (σ s)) (𝓝[>] 0) (𝓝 (apex x₀))) {N : Set (V n)}
    (hN : N ∈ 𝓝[pos n] (apex x₀)) : ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ pos n,
      CFut (toConf p A - apex x₀) → CFut (toConf p (σ r) - toConf p A) → A ∈ N := by
  have hq : 0 < 1 / (1 - p) := by have : 0 < 1 - p := by linarith
                                  positivity
  have c1 : ContinuousAt (ofConf p : V n → V n) (apex x₀) := by
    have c2 : Continuous (ptime p) := by
      unfold ptime; exact (by fun_prop : Continuous fun s : ℝ => (1 - p) * s).rpow_const fun _ => Or.inr hq.le
    have : Continuous (ofConf p : V n → V n) := by
      unfold ofConf tmap
      exact continuous_id.add (((c2.comp (continuous_apply 0)).sub (continuous_apply 0)).smul
        continuous_const)
    exact this.continuousAt
  have e1 : ofConf p (apex x₀) = apex x₀ := by
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · rw [ofConf, tmap_zero]; simp [apex, ptime, Real.zero_rpow (by simpa using hq.ne' : (1 - p)⁻¹ ≠ 0)]
    · rw [ofConf, tmap_succ]
  obtain ⟨N', hN', hsub⟩ := mem_nhdsWithin_iff_exists_mem_nhds_inter.1 hN
  have c3 := c1.tendsto
  rw [e1] at c3
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.1 (c3 hN')
  have h2 := (tendsto_pi_nhds.1 hlim 0).eventually (gt_mem_nhds (show apex x₀ 0 < ε from hε))
  filter_upwards [h2] with r hr A hA h3 h4
  have h5 := h3.norm_le
  have h6 := h4.1
  have e0' : (apex x₀ : V n) 0 = 0 := rfl
  simp only [Pi.sub_apply, e0'] at h5 h6
  have h7 : ofConf p (toConf p A) ∈ N' := hball (by
    rw [mem_ball_iff_norm]; linarith)
  rw [ofConf_toConf h1 hA] at h7
  exact hsub ⟨h7, hA⟩

/-- **(H-b) for `b² (-dt² + t^{2p}|dx|²)`.** -/
theorem obstructed_cmul_flrw (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) {b : V n → ℝ} {c : ℝ} (hc : 0 < c)
    (hb : ∀ z ∈ pos n, c ≤ b z) (hbc : ContinuousOn b (pos n))
    (hlim : ∀ x₀ : Fin n → ℝ, ∃ b₀, Tendsto b (𝓝[pos n] apex x₀) (𝓝 b₀)) {σ : ℝ → V n}
    (hσ : PastEnd (pos n) (cmul b (flrw p)) σ) : Obstructed (pos n) (cmul b (flrw p)) σ := by
  classical
  have hb' : ∀ z ∈ pos n, 0 < b z := fun z hz => hc.trans_le (hb z hz)
  have hm : 0 < cexp p := div_pos h0 (by linarith)
  obtain ⟨r₀, hr₀, hcurve⟩ := hσ.curve
  have hcurve' : ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ → ∃ γ, TL (flrw p) (pos n) γ (σ s) (σ s') :=
    fun s s' a b c => ⟨_, (tl_cmul hb').1 (hcurve s s' a b c)⟩
  obtain ⟨x₀, hl, hap⟩ := exists_apex h1 hr₀ hcurve' hσ.inext
  obtain ⟨b₀, hb₀⟩ := hlim x₀
  -- `D r` is the set of points between `(0,x₀)` and `σ r`
  let D : ℝ → Set (V n) := fun r => horizon p x₀ ∩ {z | ∃ γ, TL (flrw p) (pos n) γ z (σ r)}
  have hD : ∀ r, ∀ A ∈ D r, A ∈ pos n ∧ Fut (toConf p A - apex x₀) ∧ Fut (toConf p (σ r) - toConf p A) := by
    rintro r A ⟨hA, γ, hγ⟩
    exact ⟨hA.1, (mem_horizon h1 hA.1).1 hA, (hγ.toConf h1).fut⟩
  have hDσ : ∀ r ∈ Ioo 0 r₀, ∀ s ∈ Ioo 0 r, σ s ∈ D r := fun r hr s hs => by
    obtain ⟨a1, a2⟩ := hap s ⟨hs.1, hs.2.trans hr.2⟩
    exact ⟨(mem_horizon h1 a1).2 a2, hcurve' s r hs.1 hs.2 hr.2⟩
  have hDe : ∀ r ∈ Ioo 0 r₀, D r ⊆ endDia (pos n) (cmul b (flrw p)) σ r := by
    rintro r hr A hA
    obtain ⟨a1, a2, _⟩ := hD r A hA
    have hcn : Continuous fun Y : V n => toConf p A - Y := by fun_prop
    have ho : {Y : V n | Fut (toConf p A - Y)} ∈ 𝓝 (apex x₀) := (isOpen_fut hcn).mem_nhds a2
    obtain ⟨s, h2, hs⟩ := ((hl.eventually_mem ho).and (Ioo_mem_nhdsGT hr.1)).exists
    obtain ⟨γ, hγ⟩ := (flrw_chron h1 (hap s ⟨hs.1, hs.2.trans hr.2⟩).1 a1).2 h2
    obtain ⟨γ', hγ'⟩ := hA.2
    exact ⟨⟨s, hs, γ, (tl_cmul hb').2 hγ⟩, γ', (tl_cmul hb').2 hγ'⟩
  -- the factor is close to `b₀` on the diamonds
  have hb₀c : c ≤ b₀ := by
    by_contra h
    have hN : {z | b z < c} ∈ 𝓝[pos n] (apex x₀) := hb₀ (Iio_mem_nhds (not_le.1 h))
    obtain ⟨r, h2, h3⟩ := ((eventually_near h1 hl hN).and (Ioo_mem_nhdsGT hr₀)).exists
    obtain ⟨a1, a2⟩ := hap r h3
    exact absurd (hb _ a1) (not_le.2 (h2 _ a1 a2.cfut (by rw [sub_self]; exact CFut.zero)))
  have hb₀p : 0 < b₀ := hc.trans_le hb₀c
  have hsep : ∀ ε ∈ Ioo 0 b₀, ∀ᶠ r in 𝓝[>] (0 : ℝ), ∀ A ∈ D r, ∀ B ∈ D r,
      (b₀ - ε) * tsep (flrw p) (pos n) A B ≤ tsep (cmul b (flrw p)) (pos n) A B ∧
        tsep (cmul b (flrw p)) (pos n) A B ≤ (b₀ + ε) * tsep (flrw p) (pos n) A B := by
    intro ε hε
    have hN : {z | b z ∈ Icc (b₀ - ε) (b₀ + ε)} ∈ 𝓝[pos n] (apex x₀) :=
      hb₀ (Icc_mem_nhds (by linarith [hε.1]) (by linarith [hε.1]))
    filter_upwards [eventually_near h1 hl hN] with r hr A hA B hB
    rw [tsep_cmul hb']
    refine sep_between (by linarith [hε.2]) (by linarith [hε.1]) (fun γ hγ => flrw_length_le hγ)
      fun γ hγ => ?_
    have hin : ∀ t ∈ Icc (0 : ℝ) 1, b (γ t) ∈ Icc (b₀ - ε) (b₀ + ε) := fun t ht => by
      have hc := hγ.toConf h1
      have e1 := (hD r A hA).2.1.cfut.add (hc.after ht)
      have e2 := (hc.before ht).add (hD r B hB).2.2.cfut
      simp only [Function.comp] at e1 e2
      rw [add_comm, sub_add_sub_cancel] at e1
      rw [add_comm, sub_add_sub_cancel] at e2
      exact hr _ (hγ.mem t ht) e1 e2
    rw [← length_const (b₀ - ε), ← length_const (b₀ + ε)]
    exact ⟨length_mono hγ flrw_continuousOn continuousOn_const hbc fun t ht => (hin t ht).1,
      length_mono hγ flrw_continuousOn hbc continuousOn_const fun t ht => (hin t ht).2⟩
  -- formula (1) for each `r`
  have hex : ∀ r, ∃ (ξ : V n) (ρ : ℝ) (Θ : V n → V n), r ∈ Ioo 0 r₀ → ξ ∈ Xi n ∧ 0 < ρ ∧
      BijOn Θ (diamond n) (D r) ∧ ∀ X ∈ diamond n, ∀ Y ∈ diamond n,
        tsep (flrw p) (pos n) (Θ X) (Θ Y) = ρ * delta (cexp p) ξ X Y := fun r => by
    by_cases hr : r ∈ Ioo 0 r₀
    · obtain ⟨ξ, a, ρ, b, Θ, c, d⟩ := flrw_sep h1 h0 ((mem_horizon h1 (hap r hr).1).2 (hap r hr).2)
      exact ⟨ξ, ρ, Θ, fun _ => ⟨a, b, c, d⟩⟩
    · exact ⟨0, 0, id, fun h => absurd h hr⟩
  choose ξ ρ Θ hall using hex
  let 𝒰 : Ultrafilter ℝ := Ultrafilter.of (𝓝[>] (0 : ℝ))
  have hU : (𝒰 : Filter ℝ) ≤ 𝓝[>] 0 := Ultrafilter.of_le _
  have hr : ∀ᶠ r in (𝒰 : Filter ℝ), r ∈ Ioo 0 r₀ := Eventually.filter_mono hU (Ioo_mem_nhdsGT hr₀)
  obtain ⟨ξ₀, hξ₀, hξl⟩ := exists_lim (𝒰 := 𝒰) isCompact_Xi ξ (hr.mono fun r h => (hall r h).1)
  have d_le : ∀ r ∈ Ioo 0 r₀, ∀ X ∈ diamond n, ∀ Y ∈ diamond n, delta (cexp p) (ξ r) X Y ≤ 1 := by
    intro r hr X hX Y hY
    refine (delta_le_d0 hm.le (hall r hr).1 (diamond_sub hX) (diamond_sub hY)).trans ?_
    by_cases h : Fut (Y - X)
    · rw [d0_of_fut h]
      have h5 : (Y - X) 0 ≤ 1 := by
        have a := hY.2.1; have b := hX.1.1
        simp [e0] at a ⊢; linarith
      have h6 : len (Y - X) ≤ √1 := Real.sqrt_le_sqrt (by
        rw [η_eq]; nlinarith [sdot_self_nonneg (Y - X), h.1])
      simpa using h6
    · rw [d0_eq_zero h]; exact zero_le_one
  refine ⟨diamond n, 𝒰, fun r X => Θ r X, ρ, 1 / (8 * b₀), fun X Y => b₀ * delta (cexp p) ξ₀ X Y,
    inferInstance, hU, by positivity, ?_, fun X => ?_, fun X Y => ?_, ?_⟩
  · -- lower bound for the scale
    have h2 := (hσ.unit (1 / 4) (3 / 4) (by norm_num) (by norm_num) (by norm_num)).eventually
      (lt_mem_nhds (show (1 : ℝ) / 4 < 3 / 4 - 1 / 4 by norm_num))
    filter_upwards [hr, h2.filter_mono hU,
      (hsep (b₀ / 2) ⟨by positivity, by linarith⟩).filter_mono hU] with r hr h2 h3
    obtain ⟨a1, a2, a3, a4⟩ := hall r hr
    have q1 := hDσ r hr (r * (1 / 4)) ⟨by linarith [hr.1], by linarith [hr.1]⟩
    have q2 := hDσ r hr (r * (3 / 4)) ⟨by linarith [hr.1], by linarith [hr.1]⟩
    have h4 := (h3 _ q1 _ q2).2
    obtain ⟨X, hX, eX⟩ := a3.surjOn q1
    obtain ⟨Y, hY, eY⟩ := a3.surjOn q2
    rw [← eX, ← eY, a4 X hX Y hY] at h4
    rw [← eX, ← eY, ← div_eq_inv_mul, lt_div_iff₀ hr.1] at h2
    have h5 := mul_le_mul_of_nonneg_left (d_le r hr X hX Y hY) a2.le
    have h6 := mul_le_mul_of_nonneg_left h5 (show 0 ≤ b₀ + b₀ / 2 by positivity)
    rw [one_div, ← div_eq_inv_mul, div_le_iff₀ (by positivity)]
    nlinarith
  · filter_upwards [hr] with r hr using hDe r hr ((hall r hr).2.2.1.mapsTo X.2)
  · have t : Tendsto (fun r => delta (cexp p) (ξ r) X Y) 𝒰 (𝓝 (delta (cexp p) ξ₀ X Y)) :=
      tendsto_delta hm.le hξ₀ (diamond_sub X.2) (diamond_sub Y.2) hξl tendsto_const_nhds
        tendsto_const_nhds (hr.mono fun r h => (hall r h).1) (.of_forall fun _ => diamond_sub X.2)
        (.of_forall fun _ => diamond_sub Y.2)
    have t2 : Tendsto (fun r => (ρ r)⁻¹ * tsep (cmul b (flrw p)) (pos n) (Θ r X) (Θ r Y) -
        b₀ * delta (cexp p) (ξ r) X Y) 𝒰 (𝓝 0) := by
      rw [Metric.tendsto_nhds]
      intro ε hε
      have hε' : min ε b₀ / 2 ∈ Ioo 0 b₀ :=
        ⟨by positivity, by linarith [min_le_right ε b₀]⟩
      filter_upwards [hr, (hsep _ hε').filter_mono hU] with r hr h3
      obtain ⟨a1, a2, a3, a4⟩ := hall r hr
      obtain ⟨l1, l2⟩ := h3 _ (a3.mapsTo X.2) _ (a3.mapsTo Y.2)
      rw [a4 _ X.2 _ Y.2] at l1 l2
      have d1 := d_le r hr _ X.2 _ Y.2
      have d2 : 0 ≤ delta (cexp p) (ξ r) X Y := delta_nonneg
      have m1 := min_le_left ε b₀
      set T := tsep (cmul b (flrw p)) (pos n) (Θ r X) (Θ r Y)
      set d := delta (cexp p) (ξ r) X Y
      have l1' : (b₀ - min ε b₀ / 2) * d ≤ (ρ r)⁻¹ * T := by
        rw [← div_eq_inv_mul, le_div_iff₀ a2]; linarith
      have l2' : (ρ r)⁻¹ * T ≤ (b₀ + min ε b₀ / 2) * d := by
        rw [← div_eq_inv_mul, div_le_iff₀ a2]; linarith
      have h5 := mul_le_mul_of_nonneg_left d1 hε'.1.le
      rw [Real.dist_eq, sub_zero, abs_lt]; constructor <;> nlinarith
    simpa using t2.add (t.const_mul b₀)
  · rintro ⟨g, μ, hμ, h⟩
    refine no_embedding hm hξ₀ hn (mul_pos hμ hb₀p)
      ⟨fun x => if hx : x ∈ diamond n then g ⟨x, hx⟩ else 0, fun x hx y hy => ?_⟩
    simp only [hx, hy, dite_true]
    rw [h, mul_assoc]

/-- **No continuous extension for a conformal class of metrics.** Let `n ≥ 2`, `0 < p < 1`, and let `b` be
continuous on `t > 0`, with a positive lower bound and a limit at each point `(0,x₀)`. Then
`b² (-dt² + t^{2p}|dx|²)` has no continuous extension. No symmetry of `b` is assumed. -/
theorem no_local_extension_cmul (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) {b : V n → ℝ} {c : ℝ}
    (hc : 0 < c) (hb : ∀ z ∈ pos n, c ≤ b z) (hbc : ContinuousOn b (pos n))
    (hlim : ∀ x₀ : Fin n → ℝ, ∃ b₀, Tendsto b (𝓝[pos n] apex x₀) (𝓝 b₀)) :
    ¬ Nonempty (LocalExtension (pos n) (cmul b (flrw p))) :=
  no_local_extension ((causal_flrw h0 h1).cmul flrw_continuousOn hc hb hbc)
    fun _ hσ => obstructed_cmul_flrw hn h0 h1 hc hb hbc hlim hσ

/-- `Flrw.no_local_extension` as a corollary of the criterion. -/
theorem no_local_extension_flrw (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    ¬ Nonempty (Flrw.LocalExtension n p) := fun ⟨E⟩ => by
  have e : cmul (fun _ => 1) (flrw p) = (flrw p : Met n) := by funext z; simp [cmul]
  have := no_local_extension_cmul hn h0 h1 (b := fun _ => 1) one_pos (fun _ _ => le_rfl)
    continuousOn_const fun _ => ⟨1, tendsto_const_nhds⟩
  rw [e] at this
  exact this ⟨{ E with }⟩

end Flrw.Gen
