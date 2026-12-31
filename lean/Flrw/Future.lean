import Flrw.Homotopy

/-! # Lemma 3 and Lemma 4(a) of `feedback/VOLUME_BLIND.md`

`no_future_exit`: a future directed timelike curve of the chart does not leave FLRW. `stay`: so it
remains in `W` if it starts in `W`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {p : ℝ}

theorem CFut.norm_le {v : V n} (h : CFut v) : ‖v‖ ≤ v 0 := by
  refine (pi_norm_le_iff_of_nonneg h.1).2 fun i => ?_
  refine Fin.cases (by rw [Real.norm_eq_abs, abs_of_nonneg h.1]) (fun j => ?_) i
  have h2 := h.2
  rw [η_eq] at h2
  have : v j.succ * v j.succ ≤ sdot v v :=
    Finset.single_le_sum (f := fun i : Fin n => v i.succ * v i.succ)
      (fun _ _ => mul_self_nonneg _) (Finset.mem_univ j)
  exact abs_le_of_sq_le_sq (by nlinarith) h.1

/-- A causal monotone family with bounded time component converges. -/
theorem exists_limit {f : ℝ → V n}
    (hf : ∀ s ∈ Ioo (0 : ℝ) 1, ∀ t ∈ Ioo (0 : ℝ) 1, s ≤ t → CFut (f t - f s)) {B : ℝ}
    (hB : ∀ t ∈ Ioo (0 : ℝ) 1, f t 0 ≤ B) : ∃ L, Tendsto f (𝓝[<] 1) (𝓝 L) := by
  have hm : MonotoneOn (fun t => f t 0) (Ioo 0 1) := fun s hs t ht hst => by
    have := (hf s hs t ht hst).1
    simp only [Pi.sub_apply] at this ⊢; linarith
  have h1 := hm.tendsto_nhdsWithin_Ioo_left (nonempty_Ioo.2 zero_lt_one)
    ⟨B, by rintro _ ⟨t, ht, rfl⟩; exact hB t ht⟩
  refine cauchy_map_iff_exists_tendsto.1 (Metric.cauchy_iff.2 ⟨inferInstance, fun ε hε => ?_⟩)
  have h2 := Metric.tendsto_nhds.1 h1 (ε / 2) (half_pos hε)
  refine ⟨_, image_mem_map (inter_mem h2 (Ioo_mem_nhdsLT zero_lt_one)), ?_⟩
  have key : ∀ s ∈ Ioo (0 : ℝ) 1, ∀ t ∈ Ioo (0 : ℝ) 1, s ≤ t → dist (f s) (f t) ≤ dist (f s 0) (f t 0) := by
    intro s hs t ht hst
    have h3 := hf s hs t ht hst
    rw [dist_comm, dist_eq_norm, dist_comm, Real.dist_eq]
    exact h3.norm_le.trans (le_abs_self _)
  rintro _ ⟨s, ⟨hs, hs'⟩, rfl⟩ _ ⟨t, ⟨ht, ht'⟩, rfl⟩
  have h4 : dist (f s 0) (f t 0) < ε := by
    have := dist_triangle_right (f s 0) (f t 0) (sSup ((fun t => f t 0) '' Ioo 0 1))
    simp only [mem_ofPred_eq] at hs ht
    linarith
  rcases le_total s t with h | h
  · exact (key s hs' t ht' h).trans_lt h4
  · rw [dist_comm] at h4 ⊢; exact (key t ht' s hs' h).trans_lt h4

theorem exists_margin {u : V n} (hu : Fut u) : ∃ κ : ℝ, 0 < κ ∧ Fut (u - κ • e0) := by
  have h2 : Continuous fun κ : ℝ => u - κ • (e0 : V n) := by fun_prop
  have h3 : {κ : ℝ | Fut (u - κ • e0)} ∈ 𝓝 (0 : ℝ) := (isOpen_fut h2).mem_nhds (by simpa using hu)
  have h4 : {κ : ℝ | Fut (u - κ • e0)} ∈ 𝓝[>] (0 : ℝ) := mem_nhdsWithin_of_mem_nhds h3
  obtain ⟨κ, h5, h6⟩ := Filter.nonempty_of_mem (inter_mem h4 self_mem_nhdsWithin)
  exact ⟨κ, h6, h5⟩

theorem margin_le {u v : V n} {κ : ℝ} (hu : Fut u) (hv : Fut v) (h : Fut (u - κ • e0)) :
    2 * κ * v 0 ≤ -η (u + v) (u + v) := by
  have h7 := h.cfut.η_nonpos hv.cfut
  have h8 : η (e0 : V n) v = -(v 0) := by simp [η_apply, e0]
  have h9 := hu.2; have h10 := hv.2
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, h8] at h7
  simp only [map_add, LinearMap.add_apply, η_symm v u]
  linarith

theorem exists_d0_bound (x y : V n) (r : ℝ) : ∃ C, ∀ X ∈ Metric.closedBall y r,
    d0 (Flrw.scale (1 / 2) x) (Flrw.scale (1 / 2) X) ≤ C := by
  let F : V n → V n × V n := fun X => (Flrw.scale (1 / 2) x, Flrw.scale (1 / 2) X)
  have h1 : Continuous F := continuous_const.prodMk (Flrw.scale (1 / 2)).continuous
  have h2 := (continuous_d0 (n := n)).comp h1
  obtain ⟨C, hC⟩ := (isCompact_closedBall y r).exists_bound_of_continuousOn h2.continuousOn
  exact ⟨C, fun X hX => (le_abs_self _).trans (hC X hX)⟩

/-- Length of the straight segment of conformal coordinates, from below. -/
theorem le_length_ofConf (h0 : 0 < p) (h1 : p < 1) {P Q : V n} (hP : P ∈ pos n) (h : Fut (Q - P)) :
    ∃ β, TL (flrw p) (pos n) β (Flrw.ofConf p P) (Flrw.ofConf p Q) ∧
      cfac p P * len (Q - P) ≤ length (flrw p) (fun _ => 1) β := by
  have hP0 : 0 < P 0 := hP
  have hmem : ∀ t ∈ Icc (0 : ℝ) 1, P 0 ≤ (P + t • (Q - P)) 0 := fun t ht => by
    have := mul_nonneg ht.1 h.1.le
    change P 0 ≤ P 0 + t * (Q - P) 0; linarith
  have hs : TL flat (pos n) (fun t : ℝ => P + t • (Q - P)) P Q :=
    TL.seg (fun t ht => hP0.trans_le (hmem t ht)) fun _ _ => h
  refine ⟨_, hs.ofConf h1, ?_⟩
  rw [hs.length_map (Ω := cfac p) (ρ := 1) (fun t ht => (ofConf_good h1 (hs.mem t ht)).1)
    (fun t ht v hv => ((ofConf_good h1 (hs.mem t ht)).2.2 v hv).2), one_mul, length, deriv_seg]
  have hm : 0 < cexp p := div_pos h0 (by linarith)
  have hC : 0 < (1 - p) ^ cexp p := Real.rpow_pos_of_pos (by linarith) _
  have e : cfac p P * len (Q - P) = ∫ _ in (0 : ℝ)..1, cfac p P * len (Q - P) := by simp
  rw [e]
  refine intervalIntegral.integral_mono_on zero_le_one (by simp)
    (Continuous.intervalIntegrable ?_ _ _) fun t ht => ?_
  · change Continuous fun t : ℝ => cfac p (P + t • (Q - P)) * len (Q - P)
    refine Continuous.mul (continuous_const.mul (Continuous.rpow_const ?_ fun _ => Or.inr hm.le))
      continuous_const
    fun_prop
  · refine mul_le_mul_of_nonneg_right ?_ (Real.sqrt_nonneg _)
    exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hP0.le (hmem t ht) hm.le) hC.le

namespace OChart

variable {E : OChart n p}

/-- **Lemma 3 (no future boundary).** -/
theorem no_future_exit (h0 : 0 < p) (h1 : p < 1) {γ : ℝ → V n} {x y : V n}
    (hγ : TL E.g E.U γ x y) (hW : ∀ t ∈ Ico (0 : ℝ) 1, γ t ∈ E.W) : y ∈ E.W := by
  let z : ℝ → V n := fun t => Flrw.toConf p (E.ψ (γ t))
  have hsub : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 →
      TL E.g E.W (fun τ => γ (s + (t - s) * τ)) (γ s) (γ t) := fun s t hs hst ht =>
    (hγ.sub hs hst ht.le).mono fun τ hτ =>
      hW _ ⟨by nlinarith [hτ.1, hτ.2], by nlinarith [hτ.1, hτ.2]⟩
  have inc : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 → Fut (z t - z s) := fun s t hs hst ht =>
    ((push (hsub s t hs hst ht)).toConf h1).fut
  have zpos : ∀ t ∈ Ico (0 : ℝ) 1, z t ∈ pos n := fun t ht => toConf_mem h1 (E.maps _ (hW t ht))
  have hyU : y ∈ E.U := hγ.tgt ▸ hγ.mem 1 (by simp)
  have hγ1 : Tendsto γ (𝓝[Icc 0 1] 1) (𝓝 y) := by
    have := (hγ.cont 1 (by simp)).tendsto; rwa [hγ.tgt] at this
  by_cases hb : ∃ B, ∀ t ∈ Ioo (0 : ℝ) 1, z t 0 ≤ B
  · obtain ⟨B, hB⟩ := hb
    obtain ⟨L, hL⟩ := exists_limit (f := z) (fun s hs t ht hst => by
      rcases hst.eq_or_lt with rfl | hst
      · rw [sub_self]; exact CFut.zero
      · exact (inc s t hs.1.le hst ht.2).cfut) hB
    have half : (1 / 2 : ℝ) ∈ Ico (0 : ℝ) 1 := ⟨by norm_num, by norm_num⟩
    have hL0 : L ∈ pos n := by
      have h2 : 0 < z (1 / 2) 0 := zpos _ half
      refine h2.trans_le (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
      filter_upwards [Ioo_mem_nhdsLT (show (1 / 2 : ℝ) < 1 by norm_num)] with t ht
      have := (inc _ t half.1 ht.1 ht.2).1
      simp only [Pi.sub_apply] at this; linarith
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictMono_tendsto' (zero_lt_one (α := ℝ))
    have hul1 : Tendsto u atTop (𝓝[<] 1) :=
      tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).2⟩
    have hul2 : Tendsto u atTop (𝓝[Icc 0 1] 1) :=
      tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => Ioo_subset_Icc_self (hu k)⟩
    refine E.closed (fun k => γ (u k)) y (Flrw.ofConf p L) (fun k => hW _ (Ioo_subset_Ico_self (hu k)))
      (hγ1.comp hul2) hyU (ofConf_mem h1 hL0) ?_
    refine ((ofConf_good h1 hL0).1.continuousAt.tendsto.comp (hL.comp hul1)).congr fun k => ?_
    exact ofConf_toConf h1 (E.maps _ (hW _ (Ioo_subset_Ico_self (hu k))))
  · exfalso
    push Not at hb
    obtain ⟨R, hR, hRU⟩ := Metric.isOpen_iff.1 E.isOpen_U y hyU
    obtain ⟨r, hr, hrU⟩ : ∃ r > 0, Metric.closedBall y (10 * r) ⊆ E.U :=
      ⟨R / 20, by positivity, (Metric.closedBall_subset_ball (by linarith)).trans hRU⟩
    have hnear : ∀ᶠ t in 𝓝[<] (1 : ℝ), γ t ∈ Metric.closedBall y (2 * r) := by
      have h2 := hγ1.eventually_mem (Metric.closedBall_mem_nhds y (by positivity : 0 < 2 * r))
      rw [← nhdsWithin_Ioo_eq_nhdsLT zero_lt_one]
      exact h2.filter_mono (nhdsWithin_mono _ Ioo_subset_Icc_self)
    obtain ⟨a, ha, haI⟩ := (mem_nhdsLT_iff_exists_Ioo_subset' zero_lt_one).1 hnear
    have ha' : a < 1 := ha
    let s0 := (max a 0 + 1) / 2
    have hm : max a 0 < 1 := max_lt ha' zero_lt_one
    have hs0 : max a 0 < s0 := by simp only [s0]; linarith
    have hs0' : s0 < 1 := by simp only [s0]; linarith
    have hs00 : 0 < s0 := (le_max_right _ _).trans_lt hs0
    have hball : ∀ s, s0 ≤ s → s < 1 → ‖γ s - y‖ ≤ 2 * r := fun s h2 h3 =>
      mem_closedBall_iff_norm.1 (haI ⟨(le_max_left _ _).trans_lt (hs0.trans_le h2), h3⟩)
    let s1 := (s0 + 1) / 2
    have hs1 : s0 < s1 := by simp only [s1]; linarith
    have hs1' : s1 < 1 := by simp only [s1]; linarith
    have hu := inc s0 s1 hs00.le hs1 hs1'
    obtain ⟨κ, hκ, hκf⟩ := exists_margin hu
    obtain ⟨C, hC⟩ := exists_d0_bound (γ s0) y (2 * r)
    have hz0 := zpos s0 ⟨hs00.le, hs0'⟩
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
    have hv := inc s1 s (hs00.trans hs1).le hs1s hs.2
    have hΔ := inc s0 s hs00.le (hs1.trans hs1s) hs.2
    -- upper bound for the length of the segment
    obtain ⟨β, hβ, hβl⟩ := le_length_ofConf h0 h1 hz0 hΔ
    rw [ofConf_toConf h1 (E.maps _ (hW s0 ⟨hs00.le, hs0'⟩)),
      ofConf_toConf h1 (E.maps _ (hW s ⟨hs.1.le, hs.2⟩))] at hβ
    have hin := homotopy h1 hrU (hball s0 le_rfl hs0') (hball s (hs1.trans hs1s).le hs.2)
      (hsub s0 s hs00.le (hs1.trans hs1s) hs.2) hβ
    obtain ⟨hp, hpl⟩ := pull hβ hin
    rw [ExtChart.χ_ψ (hW s0 ⟨hs00.le, hs0'⟩), ExtChart.χ_ψ (hW s ⟨hs.1.le, hs.2⟩)] at hp
    have hup := hp.length_le_scale (ε := 1 / 2) (by norm_num) le_rfl
      fun t ht => E.near _ (E.W_sub (hp.mem t ht))
    have hup2 := hup.trans (hC _ (mem_closedBall_iff_norm.2 (hball s (hs1.trans hs1s).le hs.2)))
    rw [hpl] at hup2
    have h5 : len (z s - z s0) ≤ C / cfac p (z s0) := by
      rw [le_div_iff₀' hc]; exact hβl.trans hup2
    -- lower bound
    have h6 : 2 * κ * (z s 0 - z s1 0) ≤ len (z s - z s0) ^ 2 := by
      have h7 := margin_le hu hv hκf
      rwa [show z s1 - z s0 + (z s - z s1) = z s - z s0 by abel, ← len_sq hΔ.2.le] at h7
    have h11 : len (z s - z s0) ^ 2 ≤ (C / cfac p (z s0)) ^ 2 :=
      pow_le_pow_left₀ (Real.sqrt_nonneg _) h5 2
    have h12 : (C / cfac p (z s0)) ^ 2 < 2 * κ * (z s 0 - z s1 0) := by
      rw [← div_lt_iff₀' (by positivity)]; linarith
    linarith

/-- **Lemma 4(a), first exit.** A future directed timelike curve of the chart that starts in `W`
stays in `W`. -/
theorem stay (h0 : 0 < p) (h1 : p < 1) {γ : ℝ → V n} {x y : V n} (hγ : TL E.g E.U γ x y)
    (hx : x ∈ E.W) : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ E.W := by
  by_contra h
  push Not at h
  obtain ⟨t, ht, htW⟩ := h
  let S : Set ℝ := Icc 0 1 ∩ γ ⁻¹' E.Wᶜ
  have hS : IsClosed S := hγ.cont.preimage_isClosed_of_isClosed isClosed_Icc E.isOpen_W.isClosed_compl
  have hSc : IsCompact S := isCompact_Icc.of_isClosed_subset hS inter_subset_left
  obtain ⟨⟨hs, hsW⟩, hmin⟩ := hSc.isLeast_sInf ⟨t, ht, htW⟩
  set s := sInf S
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsW (by rw [← h, hγ.src]; exact hx)
  refine hsW (no_future_exit h0 h1 (hγ.sub le_rfl hs0 hs.2) fun τ hτ => ?_)
  by_contra h2
  have := hmin ⟨⟨by nlinarith [hτ.1], by nlinarith [hτ.1, hτ.2, hs.2]⟩, h2⟩
  nlinarith [hτ.2]

end OChart

end Flrw
