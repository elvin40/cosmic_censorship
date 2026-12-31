import Flrw.PerturbedLift

/-! # No continuous extension at the big bang for metrics on `(0,T) × Tⁿ`

`TorusChart.exists_lifted`: at a boundary point at which the time takes arbitrarily small values, a chart of an
extension of the quotient gives a chart of an extension of the covering space, on a smaller contractible part.
`no_big_bang_point_torus`: if a periodic metric has Kasner-like bounds near `(0,x₀)` for each `x₀`, then no
continuous extension of the quotient contains a limit of points with `t → 0`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {P : Fin n → ℝ} {I : Set ℝ} {𝔥 : Met n}

namespace TorusChart

/-- The time coordinate of the quotient in the chart. -/
def time (E : TorusChart P I 𝔥) (z : V n) : ℝ := (E.φ z).1

theorem time_spec (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (E : TorusChart P I 𝔥) {z : V n}
    (hz : z ∈ E.W) : ContDiffAt ℝ 1 E.time z ∧ ∀ u, E.g z u u < 0 → fderiv ℝ E.time z u ≠ 0 := by
  obtain ⟨ψ, h1, h2, h3⟩ := E.lift z hz
  have e : E.time =ᶠ[𝓝 z] fun y => ψ y 0 := by
    filter_upwards [h2] with y hy; rw [time, ← hy]; rfl
  refine ⟨((contDiffAt_pi.1 h1) 0).congr_of_eventuallyEq e, fun u hu h => ?_⟩
  have h4 := hasFDerivAt_pi'.1 ((h1.differentiableAt (by norm_num)).hasFDerivAt) 0
  rw [e.fderiv_eq, h4.fderiv] at h
  have hm : ψ z ∈ tslab n I := by
    have := E.maps z hz
    rw [← h2.self_of_nhds] at this; exact this
  have : 0 ≤ 𝔥 (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z u) := hs _ hm _ h
  rw [h3] at this; linarith

/-- **Compactness of the torus.** A limit in the chart of points with times in a compact part of `I` belongs to `W`. -/
theorem mem_of_time (hP : ∀ j, 0 < P j) (E : TorusChart P I 𝔥) {a b : ℝ} (hI : Icc a b ⊆ I) {x : ℕ → V n} {z : V n}
    (hx : ∀ k, x k ∈ E.W) (hl : Tendsto x atTop (𝓝 z)) (hz : z ∈ E.U) (ht : ∀ k, E.time (x k) ∈ Icc a b) : z ∈ E.W := by
  have : ∀ j, Fact (0 < P j) := fun j => ⟨hP j⟩
  have hK : IsCompact (Icc a b ×ˢ (univ : Set (Torus P))) := isCompact_Icc.prod isCompact_univ
  obtain ⟨Q, hQ, φ, hφ, hQl⟩ := hK.tendsto_subseq (x := fun k => E.φ (x k)) fun k => ⟨ht k, mem_univ _⟩
  exact E.closed (fun k => x (φ k)) z Q (fun k => hx _) (hl.comp hφ.tendsto_atTop) hz (hI hQ.1) hQl

set_option maxHeartbeats 1000000 in
/-- **Lift of a chart to the covering space.** Let the time take arbitrarily small values near the boundary point `q`.
Then there is a chart of an extension of `((0,c) × ℝⁿ, 𝔥)`, with a boundary point `0` at which the time tends to
`0`, and the vertical segment above `0` is a future directed timelike curve of the covering space. -/
theorem exists_lifted (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W)
    (hfr : ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ E.time z < ε) :
    ∃ (E' : ExtChart (tslab n (Ioo 0 c)) 𝔥) (δ : ℝ), 0 < δ ∧ 0 ∈ E'.U ∧ 0 ∉ E'.W ∧
      Tendsto (fun z => E'.ψ z 0) (𝓝[E'.W] 0) (𝓝 0) ∧
      ∀ v ∈ Ioo 0 δ, v • (e0 : V n) ∈ E'.W ∧ 0 < fderiv ℝ E'.ψ (v • e0) e0 0 ∧ E'.g (v • e0) e0 e0 < 0 := by
  -- times near `q` are smaller than `c/3` or larger than `2c/3`
  have hgap : ∀ᶠ z in 𝓝 q, z ∈ E.W → E.time z < c / 3 ∨ 2 * c / 3 < E.time z := by
    by_contra hcon
    have h1 : ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ E.time z ∈ Icc (c / 3) (2 * c / 3) :=
      (not_eventually.1 hcon).mono fun z hz => by
        push Not at hz; exact hz
    obtain ⟨x, hx, hxl⟩ := mem_closure_iff_seq_limit.1
      (mem_closure_iff_frequently.2 h1 : q ∈ closure {z | z ∈ E.W ∧ E.time z ∈ Icc (c / 3) (2 * c / 3)})
    exact hqW (E.mem_of_time hP (fun t ht => hI ⟨by linarith [ht.1], by linarith [ht.2]⟩) (fun k => (hx k).1) hxl hq
      fun k => (hx k).2)
  -- choice of a basis at `q`
  obtain ⟨A, hA⟩ := E.lorentz q hq
  obtain ⟨B, hB, hBf⟩ : ∃ B : V n ≃L[ℝ] V n, (∀ u v, E.g q (B u) (B v) = η u v) ∧
      ∃ᶠ z in 𝓝 q, (z ∈ E.W ∧ E.time z < c / 3) ∧ 0 < fderiv ℝ E.time z (B e0) := by
    have hne : ∀ᶠ z in 𝓝 q, E.g z (A e0) (A e0) < 0 := by
      have h1 : ContinuousAt (fun z => E.g z (A e0) (A e0)) q :=
        ((E.cont.continuousAt (E.isOpen_U.mem_nhds hq)).clm_apply continuousAt_const).clm_apply continuousAt_const
      exact h1.eventually (gt_mem_nhds (by change E.g q (A e0) (A e0) < 0; rw [hA, η_e0]; norm_num))
    have h2 : ∃ᶠ z in 𝓝 q, ((z ∈ E.W ∧ E.time z < c / 3) ∧ 0 < fderiv ℝ E.time z (A e0)) ∨
        ((z ∈ E.W ∧ E.time z < c / 3) ∧ 0 < fderiv ℝ E.time z ((refl.trans A) e0)) := by
      refine ((hfr (c / 3) (by linarith)).and_eventually hne).mono fun z hz => ?_
      have e : (refl.trans A) e0 = -(A e0) := by
        rw [ContinuousLinearEquiv.trans_apply, refl_apply, ← map_neg]; congr 1
        simp [e0]; module
      rcases lt_or_gt_of_ne ((E.time_spec hs hz.1.1).2 _ hz.2) with h | h
      · right; refine ⟨hz.1, ?_⟩; rw [e, map_neg]; linarith
      · left; exact ⟨hz.1, h⟩
    rcases frequently_or_distrib.1 h2 with h | h
    · exact ⟨A, hA, h⟩
    · exact ⟨_, fun u v => by
        rw [ContinuousLinearEquiv.trans_apply, ContinuousLinearEquiv.trans_apply, hA, η_refl], h⟩
  -- the metric in this basis, from `exists_ochart_of` for a chart with empty `W`
  let E₀ : ExtChart (tslab n I) 𝔥 :=
    { U := E.U, isOpen_U := E.isOpen_U, g := E.g, cont := E.cont, lorentz := E.lorentz, W := ∅, isOpen_W := isOpen_empty
      W_sub := empty_subset _, ψ := id, smooth := fun z hz => hz.elim, maps := fun z hz => hz.elim, inj := injOn_empty _
      isometry := fun z hz => hz.elim, closed := fun x z Q hx => (hx 0).elim }
  obtain ⟨F, R, hR, hU, _, _, _, hFg, hball⟩ := E₀.exists_ochart_of hs hq B hB
  let Φ : V n → V n := fun X => q + B X
  have hΦ : Continuous Φ := by fun_prop
  have hΦ0 : Φ 0 = q := by simp [Φ]
  have hΦi : Function.Injective Φ := fun X Y h => B.injective (add_left_cancel h)
  have hdΦ : ∀ X, HasFDerivAt Φ (B : V n →L[ℝ] V n) X := fun X => B.hasFDerivAt.const_add q
  have hsΦ : ∀ X, ContDiffAt ℝ 1 Φ X := fun X => contDiffAt_const.add (B : V n →L[ℝ] V n).contDiff.contDiffAt
  obtain ⟨R', hR', hR'R, hgap'⟩ : ∃ R' > 0, R' ≤ R ∧ ∀ X ∈ Metric.ball (0 : V n) R', Φ X ∈ E.W →
      E.time (Φ X) < c / 3 ∨ 2 * c / 3 < E.time (Φ X) := by
    have h1 := (hΦ.tendsto 0).eventually (by rw [hΦ0]; exact hgap)
    obtain ⟨r, hr, h2⟩ := Metric.mem_nhds_iff.1 h1
    exact ⟨min r R, lt_min hr hR, min_le_right _ _, fun X hX => h2 (Metric.ball_subset_ball (min_le_left _ _) hX)⟩
  have hbU : ∀ X ∈ Metric.ball (0 : V n) R', X ∈ F.U := fun X hX => by
    rw [hU]; exact Metric.ball_subset_ball hR'R hX
  let τ : V n → ℝ := fun X => E.time (Φ X)
  let Ω : Set (V n) := {X | X ∈ Metric.ball (0 : V n) R' ∧ Φ X ∈ E.W ∧ τ X < 2 * c / 3}
  have hΩ3 : ∀ X ∈ Ω, τ X < c / 3 := fun X hX => (hgap' X hX.1 hX.2.1).resolve_right (not_lt.2 hX.2.2.le)
  have hτs : ∀ X, Φ X ∈ E.W → ContDiffAt ℝ 1 τ X := fun X hX => (E.time_spec hs hX).1.comp X (hsΦ X)
  have hτd : ∀ X, Φ X ∈ E.W → ∀ v, fderiv ℝ τ X v = fderiv ℝ E.time (Φ X) (B v) := fun X hX v => by
    have := (((E.time_spec hs hX).1.differentiableAt (by norm_num)).hasFDerivAt).comp X (hdΦ X)
    have e : fderiv ℝ τ X = _ := this.fderiv
    rw [e]; rfl
  have hgF : ∀ X u v, F.g X u v = E.g (Φ X) (B u) (B v) := fun X u v => by rw [hFg]; rfl
  have H : TimeRegion F.g R' Ω τ :=
    { isOpen := isOpen_iff_mem_nhds.2 fun X hX => by
        filter_upwards [Metric.isOpen_ball.mem_nhds hX.1, hΦ.continuousAt.preimage_mem_nhds (E.isOpen_W.mem_nhds hX.2.1),
          (hτs X hX.2.1).continuousAt.eventually (gt_mem_nhds hX.2.2)] with Y a b c using ⟨a, b, c⟩
      sub := fun X hX => hX.1
      smooth := fun X hX => hτs X hX.2.1
      near := fun X hX => F.near X (hbU X hX)
      time_ne := fun X hX v hv => by
        rw [hτd X hX.2.1]
        exact (E.time_spec hs hX.2.1).2 _ (by rw [← hgF]; exact hv)
      closed := fun x X s hs0 hx hl hX ht => by
        have h1 : Φ X ∈ E.W := E.mem_of_time hP (a := s) (b := c / 3) (fun t ht => hI ⟨by linarith [ht.1], by linarith [ht.2]⟩)
          (fun k => (hx k).2.1) ((hΦ.tendsto X).comp hl) (hball X (Metric.ball_subset_ball hR'R hX))
          fun k => ⟨ht k, (hΩ3 _ (hx k)).le⟩
        refine ⟨hX, h1, lt_of_le_of_lt (le_of_tendsto' ((hτs X h1).continuousAt.tendsto.comp hl)
          fun k => (hΩ3 _ (hx k)).le) (by linarith)⟩
      pos := fun X hX => hI0 (E.maps _ hX.2.1)
      zero := fun h => hqW (hΦ0 ▸ h.2.1) }
  have hcl : (0 : V n) ∈ closure (TimeRegion.up Ω τ) := by
    have ht : Tendsto (fun z => B.symm (z - q)) (𝓝 q) (𝓝 0) := by
      have : Continuous fun z => B.symm (z - q) := by fun_prop
      simpa using this.tendsto q
    refine mem_closure_iff_frequently.2 (ht.frequently
      ((hBf.and_eventually (ht.eventually (Metric.ball_mem_nhds 0 hR'))).mono fun z hz => ?_))
    have e : Φ (B.symm (z - q)) = z := by change q + B (B.symm (z - q)) = z; rw [B.apply_symm_apply, add_sub_cancel]
    have hW : Φ (B.symm (z - q)) ∈ E.W := by rw [e]; exact hz.1.1.1
    refine ⟨⟨hz.2, hW, ?_⟩, ?_⟩
    · change E.time (Φ _) < _; rw [e]; linarith [hz.1.1.2]
    · rw [hτd _ hW, e]; exact hz.1.2
  -- the box, and the lift of the coordinates
  set δ := R' / 4 with hδd
  have hδ : 0 < δ := by positivity
  have hδR : 2 * δ < R' := by rw [hδd]; linarith
  set D := TimeRegion.up Ω τ ∩ box n δ with hD
  have hDo : IsOpen D := H.isOpen_up.inter (isOpen_box δ)
  have hbox : ∀ X ∈ box n δ, X ∈ Metric.ball (0 : V n) R' := fun X hX =>
    mem_ball_zero_iff.2 ((cbox_norm hδ.le ⟨hX.1.le, hX.2.le⟩).trans_lt hδR)
  have hDW : ∀ X ∈ D, Φ X ∈ E.W := fun X hX => hX.1.1.2.1
  have hl : ∀ X ∈ D, ∃ ψ : V n → V n, ContDiffAt ℝ 1 ψ X ∧ (∀ᶠ y in 𝓝 X, cov P (ψ y) = E.φ (Φ y)) ∧
      ∀ u v, 𝔥 (ψ X) (fderiv ℝ ψ X u) (fderiv ℝ ψ X v) = F.g X u v := fun X hX => by
    obtain ⟨ψ, h1, h2, h3⟩ := E.lift _ (hDW X hX)
    refine ⟨ψ ∘ Φ, h1.comp X (hsΦ X), (hΦ.tendsto X).eventually h2, fun u v => ?_⟩
    rw [((h1.differentiableAt (by norm_num)).hasFDerivAt.comp X (hdΦ X)).fderiv, hgF]
    exact h3 _ _
  obtain ⟨Ψ, hΨ, hΨl⟩ := exists_lift hP hDo (H.contractible hcl hδ hδR) (φ := fun X => E.φ (Φ X)) fun X hX => by
    obtain ⟨ψ, h1, h2, _⟩ := hl X hX; exact ⟨ψ, h1, h2⟩
  have hloc : ∀ X ∈ D, ContDiffAt ℝ 1 Ψ X ∧
      ∀ u v, 𝔥 (Ψ X) (fderiv ℝ Ψ X u) (fderiv ℝ Ψ X v) = F.g X u v := fun X hX => by
    obtain ⟨ψ, h1, h2, h3⟩ := hl X hX
    obtain ⟨k, hk⟩ := hΨl X hX ψ h1.continuousAt h2
    have hk' : Ψ =ᶠ[𝓝 X] fun y => ψ y + lat P k := hk
    refine ⟨(h1.add contDiffAt_const).congr_of_eventuallyEq hk', fun u v => ?_⟩
    rw [hk'.fderiv_eq, fderiv_add_const, hk'.self_of_nhds, hper]; exact h3 u v
  have hΨ0 : ∀ X ∈ D, Ψ X 0 = τ X := fun X hX => congrArg Prod.fst (hΨ X hX)
  let E' : ExtChart (tslab n (Ioo 0 c)) 𝔥 :=
    { U := box n δ
      isOpen_U := isOpen_box δ
      g := F.g
      cont := F.cont.mono fun X hX => hbU X (hbox X hX)
      lorentz := fun X hX => F.lorentz X (hbU X (hbox X hX))
      W := D
      isOpen_W := hDo
      W_sub := fun X hX => hX.2
      ψ := Ψ
      smooth := fun X hX => (hloc X hX).1
      maps := fun X hX => by
        change Ψ X 0 ∈ Ioo 0 c
        rw [hΨ0 X hX]; exact ⟨H.pos X hX.1.1, by linarith [hΩ3 X hX.1.1]⟩
      inj := fun X hX Y hY h => hΦi (E.inj (hDW X hX) (hDW Y hY) (by rw [← hΨ X hX, ← hΨ Y hY, h]))
      isometry := fun X hX => (hloc X hX).2
      closed := fun x X Q hx hl hX hQ hlQ => by
        have hQ0 : 0 < Q 0 := hQ.1
        have h1 := (tendsto_pi_nhds.1 hlQ 0).eventually (lt_mem_nhds (half_lt_self hQ0))
        obtain ⟨N, hN⟩ := eventually_atTop.1 h1
        refine ⟨H.up_closed (x := fun k => x (k + N)) (half_pos hQ0) (fun k => (hx _).1)
          (hl.comp (tendsto_add_atTop_nat N)) (hbox X hX) fun k => ?_, hX⟩
        rw [← hΨ0 _ (hx _)]; exact (hN _ (Nat.le_add_left _ _)).le }
  refine ⟨E', δ, hδ, ⟨by rw [sdot_zero]; positivity, by simpa using hδ⟩, fun h => H.zero h.1.1, ?_, fun v hv => ?_⟩
  · refine (H.time_lim.mono_left (nhdsWithin_mono _ (show D ⊆ Ω from fun X hX => hX.1.1))).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with X hX using (hΨ0 X hX).symm
  · have hvb : v • (e0 : V n) ∈ box n δ := ⟨by rw [sdot_e0]; positivity, by
      rw [smul_e0_zero, abs_of_pos hv.1]; linarith [hv.2]⟩
    have hvD : v • (e0 : V n) ∈ D := ⟨H.push_zero hcl (Strong.smul_e0 hv.1) (hbox _ hvb), hvb⟩
    refine ⟨hvD, ?_, strong_e0.timelike (H.near _ (hbox _ hvb))⟩
    have h1 : (fun y => Ψ y 0) =ᶠ[𝓝 (v • (e0 : V n))] τ := by
      filter_upwards [hDo.mem_nhds hvD] with y hy using hΨ0 y hy
    have h2 := hasFDerivAt_pi'.1 (((hloc _ hvD).1.differentiableAt (by norm_num)).hasFDerivAt) 0
    have h3 : fderiv ℝ Ψ (v • e0) e0 0 = fderiv ℝ τ (v • e0) e0 := by rw [← h1.fderiv_eq, h2.fderiv]; rfl
    change 0 < fderiv ℝ Ψ (v • e0) e0 0
    rw [h3]; exact hvD.1.2

end TorusChart

/-! ## The theorem -/

/-- A timelike curve that starts near `x₀` at a small time stays near `x₀` as long as the time is small. -/
theorem stay_near {S : Set (V n)} (hS : S ⊆ pos n) {x₀ : Fin n → ℝ} {T ρ : ℝ} (hρ : 0 < ρ) (K : KasnerOn (cyl x₀ T ρ) 𝔥)
    {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) (hx : ∀ j : Fin n, |x j.succ - x₀ j| < ρ / 4) (hyT : y 0 ≤ T)
    (hr : ∀ j, K.rad j (y 0) ≤ ρ / 4) (j : Fin n) : |y j.succ - x₀ j| < ρ / 2 := by
  have hx0 : 0 < x 0 := hS (h.src ▸ h.mem 0 (by simp))
  have hle : ∀ t ∈ Icc (0 : ℝ) 1, γ t 0 ≤ y 0 := fun t ht => by
    rcases ht.2.eq_or_lt with h1 | h1
    · rw [h1, h.tgt]
    · have := (h.sub ht.1 h1 le_rfl).time_lt
      rw [h.tgt] at this; exact this.le
  have hK : IsClosed (Icc (0 : ℝ) 1 ∩ γ ⁻¹' {z : V n | ∃ j : Fin n, ρ / 2 ≤ |z j.succ - x₀ j|}) := by
    refine h.cont.preimage_isClosed_of_isClosed isClosed_Icc ?_
    have : {z : V n | ∃ j : Fin n, ρ / 2 ≤ |z j.succ - x₀ j|} = ⋃ j : Fin n, {z : V n | ρ / 2 ≤ |z j.succ - x₀ j|} := by
      ext z; simp
    rw [this]
    exact isClosed_iUnion_of_finite fun j => isClosed_le continuous_const (by fun_prop)
  by_contra hcon
  obtain ⟨s, ⟨hs, i, hi⟩, hmin⟩ := (isCompact_Icc.of_isClosed_subset hK inter_subset_left).exists_isLeast
    ⟨1, by simp, j, by rw [h.tgt]; exact not_lt.1 hcon⟩
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h0 => by
    rw [← h0, h.src] at hi; linarith [hx i]
  -- before `s` the curve is in the cylinder
  have hlt : ∀ t ∈ Icc (0 : ℝ) 1, t < s → ∀ j : Fin n, |γ t j.succ - x₀ j| < ρ / 2 := fun t ht hts j => by
    by_contra h2
    exact absurd (hmin ⟨ht, j, not_lt.1 h2⟩) (not_le.2 hts)
  have hs2 : ∀ j : Fin n, |γ s j.succ - x₀ j| ≤ ρ / 2 := fun j => by
    have h1 : Tendsto (fun t => |γ t j.succ - x₀ j|) (𝓝[<] s) (𝓝 |γ s j.succ - x₀ j|) :=
      ((tendsto_pi_nhds.1 ((h.tendsto_left ⟨hs0, hs.2⟩).mono_right nhdsWithin_le_nhds) j.succ).sub_const _).abs
    refine le_of_tendsto h1 ?_
    filter_upwards [Ioo_mem_nhdsLT hs0] with t ht using (hlt t ⟨ht.1.le, ht.2.le.trans hs.2⟩ ht.2 j).le
  have h1 := (h.sub le_rfl hs0 hs.2).mono (R := cyl x₀ T ρ) fun t ht => by
    have hts : 0 + (s - 0) * t ∈ Icc (0 : ℝ) s := ⟨by nlinarith [ht.1], by nlinarith [ht.2]⟩
    have ht1 : 0 + (s - 0) * t ∈ Icc (0 : ℝ) 1 := ⟨hts.1, hts.2.trans hs.2⟩
    refine ⟨hS (h.mem _ ht1), (hle _ ht1).trans hyT, fun j => ?_⟩
    rcases hts.2.eq_or_lt with h2 | h2
    · rw [h2]; linarith [hs2 j]
    · linarith [hlt _ ht1 h2 j]
  have h2 := K.dx_le (cyl_sub_pos _ _ _) h1 i
  rw [h.src] at h2
  have hγs : 0 < γ s 0 := hS (h.mem s hs)
  linarith [abs_sub_le (γ s i.succ) (x i.succ) (x₀ i), hx i, hr i, K.rad_mono i hγs.le (hle s hs), K.rad_nonneg i hx0.le]

/-- **Theorem for the torus.** Let `𝔥` be a metric on `I × ℝⁿ`, periodic in the space directions, for which `t` is a
time function. Let it have Kasner-like bounds near `(0,x₀)` for each `x₀`. Then in a continuous extension of the
quotient `I × Tⁿ` no point `q` outside `I × Tⁿ` is a limit of points with `t → 0`. -/
theorem no_big_bang_point_torus (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (hK : ∀ x₀, KasnerNear (tslab n I) 𝔥 x₀) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  intro hfr
  have : ∀ j, Fact (0 < P j) := fun j => ⟨hP j⟩
  obtain ⟨E', δ, hδ, h0U, h0W, ht, hax⟩ := E.exists_lifted hP hper hs hI0 hc hI hq hqW hfr
  have hS0 : tslab n (Ioo 0 c) ⊆ pos n := fun z hz => hz.1
  have hK' : ∀ x₀, KasnerNear (tslab n (Ioo 0 c)) 𝔥 x₀ := fun x₀ => by
    obtain ⟨T, hT, ρ, hρ, _, ⟨K⟩⟩ := hK x₀
    have hsub : cyl x₀ (min T (c / 2)) ρ ⊆ cyl x₀ T ρ := cyl_mono (min_le_left _ _) fun j => by simp
    exact ⟨min T (c / 2), lt_min hT (by linarith), ρ, hρ,
      fun z hz => ⟨hz.1, (hz.2.1.trans (min_le_right _ _)).trans_lt (by linarith)⟩, ⟨K.mono hsub⟩⟩
  -- the axis
  let σ : ℝ → V n := fun v => E'.ψ (v • e0)
  have hσW : Tendsto (fun v : ℝ => v • (e0 : V n)) (𝓝[>] 0) (𝓝[E'.W] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V n), ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hδ] with v hv using (hax v hv).1
  have hσt : Tendsto (fun v => σ v 0) (𝓝[>] 0) (𝓝 0) := ht.comp hσW
  have hrel : ∀ s t : ℝ, 0 < s → s < t → t < δ → TL 𝔥 (tslab n (Ioo 0 c)) (fun u : ℝ => σ (s + (t - s) * u)) (σ s) (σ t) := by
    intro s t h1 h2 h3
    have hI1 : ∀ u ∈ Icc (0 : ℝ) 1, s + (t - s) * u ∈ Ioo 0 δ := fun u hu =>
      ⟨by nlinarith [hu.1, hu.2], by nlinarith [hu.1, hu.2]⟩
    have hd : ∀ u ∈ Icc (0 : ℝ) 1, HasDerivAt (fun u : ℝ => σ (s + (t - s) * u))
        (fderiv ℝ E'.ψ ((s + (t - s) * u) • e0) ((t - s) • e0)) u := fun u hu => by
      have h4 : HasDerivAt (fun u : ℝ => (s + (t - s) * u) • (e0 : V n)) ((t - s) • (e0 : V n)) u := by
        have := (((hasDerivAt_id u).const_mul (t - s)).const_add s).smul_const (e0 : V n)
        simpa using this
      exact (((E'.smooth _ (hax _ (hI1 u hu)).1).differentiableAt (by norm_num)).hasFDerivAt).comp_hasDerivAt u h4
    have := TL.of_smooth (g := 𝔥) (U := tslab n (Ioo 0 c)) (γ := fun u : ℝ => σ (s + (t - s) * u)) (fun u hu =>
      ContDiffAt.comp (g := E'.ψ) (f := fun u : ℝ => (s + (t - s) * u) • (e0 : V n)) u (E'.smooth _ (hax _ (hI1 u hu)).1)
        (by fun_prop)) (fun u hu => E'.maps _ (hax _ (hI1 u hu)).1) (fun u hu => by
          rw [(hd u hu).deriv]
          obtain ⟨a1, a2, a3⟩ := hax _ (hI1 u hu)
          have hpos : 0 < t - s := sub_pos.2 h2
          have hf : FutAt 𝔥 (σ (s + (t - s) * u)) (fderiv ℝ E'.ψ ((s + (t - s) * u) • e0) e0) :=
            ⟨a2, by rw [E'.isometry _ a1]; exact a3⟩
          rw [map_smul]; exact hf.smul hpos)
    simpa using this
  -- a limit in the torus
  let v : ℕ → ℝ := fun k => δ / 2 * (1 / ((k : ℝ) + 1))
  have hv0 : ∀ k, 0 < v k := fun k => by positivity
  have hvδ : ∀ k, v k < δ := fun k => by
    have : 1 / ((k : ℝ) + 1) ≤ 1 := (div_le_one (by positivity)).2 (by linarith [Nat.cast_nonneg (α := ℝ) k])
    change δ / 2 * (1 / ((k : ℝ) + 1)) < δ; nlinarith
  have hvl : Tendsto v atTop (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, .of_forall hv0⟩
    have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).const_mul (δ / 2)
    rwa [mul_zero] at this
  obtain ⟨Q, _, φ, hφ, hQ⟩ := (isCompact_univ (X := Torus P)).tendsto_subseq
    (x := fun k => (cov P (σ (v k))).2) fun _ => mem_univ _
  choose x₀ hx₀ using fun j => QuotientAddGroup.mk_surjective (Q j)
  obtain ⟨T, hT, ρ, hρ, _, ⟨K⟩⟩ := hK' x₀
  -- a fixed point of the axis at a small time
  have e1 : ∀ᶠ w in 𝓝[>] (0 : ℝ), ∀ j, K.rad j (σ w 0) < ρ / 4 := eventually_all.2 fun j =>
    (K.rad_tendsto j hσt).eventually (gt_mem_nhds (by linarith))
  obtain ⟨w, hw1, hw2, hw⟩ := (e1.and ((hσt.eventually (gt_mem_nhds hT)).and (Ioo_mem_nhdsGT hδ))).exists
  have hvφ : Tendsto (fun k => v (φ k)) atTop (𝓝[>] 0) := hvl.comp hφ.tendsto_atTop
  have e2 : ∀ᶠ k in atTop, ∀ j : Fin n, ∃ m : ℤ, |σ (v (φ k)) j.succ + m * P j - x₀ j| < ρ / 4 := eventually_all.2 fun j => by
    refine close_of_tendsto (r := fun k => σ (v (φ k)) j.succ) ?_ (by linarith)
    have := tendsto_pi_nhds.1 hQ j
    rw [← hx₀ j] at this; exact this
  have hbdd : ∀ᶠ k in atTop, σ (v (φ k)) ∈ Metric.closedBall (σ w) (ρ + c) := by
    filter_upwards [e2, hvφ.eventually (Ioo_mem_nhdsGT hw.1)] with k hk hkw
    choose m hm using hk
    have h1 := hrel _ _ hkw.1 hkw.2 hw.2
    -- translate the curve by a lattice vector
    have h2 := h1.map (g' := 𝔥) (U' := tslab n (Ioo 0 c)) (φ := fun z => z + lat P m)
      (fun t _ => by fun_prop) (fun t ht => by
        change (_ + lat P m : V n) 0 ∈ Ioo 0 c
        have := h1.mem t ht
        rw [Pi.add_apply, lat, vc_zero, add_zero]; exact this) (fun t ht u hu => by
        rw [fderiv_add_const, fderiv_fun_id]
        exact ⟨hu.1, by rw [hper]; exact hu.2⟩)
    have e0' : (σ w + lat P m) 0 = σ w 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
    have h3 := stay_near hS0 hρ K h2 (fun j => hm j) (by rw [e0']; exact hw2.le) fun j => by rw [e0']; exact (hw1 j).le
    have m1 := E'.maps _ (hax _ ⟨hv0 (φ k), hvδ _⟩).1
    have m2 := E'.maps _ (hax _ hw).1
    have m1 : σ (v (φ k)) 0 ∈ Ioo 0 c := m1
    have m2 : σ w 0 ∈ Ioo 0 c := m2
    rw [Metric.mem_closedBall, dist_pi_le_iff (by linarith)]
    intro i
    rw [Real.dist_eq]
    refine Fin.cases ?_ (fun j => ?_) i
    · rw [abs_le]; constructor <;> linarith [m1.1, m1.2, m2.1, m2.2]
    · have h4 := abs_lt.1 (hm j)
      have h5 : |σ w j.succ + m j * P j - x₀ j| < ρ / 2 := h3 j
      have h5 := abs_lt.1 h5
      rw [abs_le]; constructor <;> linarith [h4.1, h4.2, h5.1, h5.2]
  obtain ⟨L, _, φ', hφ', hL⟩ := (isCompact_closedBall (σ w) (ρ + c)).tendsto_subseq' hbdd.frequently
  have hvφ' : Tendsto (fun k => v (φ (φ' k))) atTop (𝓝[>] 0) := hvφ.comp hφ'.tendsto_atTop
  have hL0 : L 0 = 0 := tendsto_nhds_unique (tendsto_pi_nhds.1 hL 0) (hσt.comp hvφ')
  have e := vc_eta L
  rw [hL0] at e
  refine no_past_point hS0 (hK' fun j => L j.succ) E' 0 ⟨h0U, h0W, ht, ?_⟩
  rw [e]
  exact MapClusterPt.of_comp (hσW.comp hvφ') (Tendsto.mapClusterPt hL)

end Flrw.Gen
