import Flrw.GenChart
import Flrw.Boundary

/-! # The boundary point of a continuous extension of `(M,𝔥)`

Lemma 1, F1, and Lemma 4(a) of `feedback/VOLUME_BLIND.md` for a general metric with the facts
`Causal`. Same proofs as in `Flrw/Boundary.lean` and `Flrw/NoExtension.lean`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

theorem ExtChart.continuousAt_dψ {E : ExtChart M 𝔥} {z : V n} (hz : z ∈ E.W) (v : V n) :
    ContinuousAt (fun z => fderiv ℝ E.ψ z v 0) z := by
  have h1 : ContinuousAt (fderiv ℝ E.ψ) z :=
    ((E.smooth z hz).fderiv_right (m := 0) (by norm_num)).continuousAt
  exact (continuous_apply (0 : Fin (n + 1))).continuousAt.comp (h1.clm_apply continuousAt_const)

theorem ExtChart.time_ne_of (hs : ∀ z ∈ M, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) {E : ExtChart M 𝔥} {z : V n}
    (hz : z ∈ E.W) {v : V n} (hv : E.g z v v < 0) : fderiv ℝ E.ψ z v 0 ≠ 0 := fun h => by
  have := hs _ (E.maps z hz) _ h
  rw [E.isometry z hz] at this; linarith

theorem ExtChart.time_ne (hC : Causal M 𝔥) {E : ExtChart M 𝔥} {z : V n} (hz : z ∈ E.W) {v : V n}
    (hv : E.g z v v < 0) : fderiv ℝ E.ψ z v 0 ≠ 0 := time_ne_of hC.spacelike hz hv

set_option maxSynthPendingDepth 4 in
/-- **Lemma 1**, with the formula for the new coordinates. Of the causal facts only `spacelike` is used. -/
theorem ExtChart.exists_ochart_of (hs : ∀ z ∈ M, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (E : ExtChart M 𝔥) {q : V n}
    (hq : q ∈ E.U) (A : V n ≃L[ℝ] V n) (hA : ∀ u v, E.g q (A u) (A v) = η u v) : ∃ F : OChart M 𝔥, ∃ R > 0,
      F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ (∀ X, X ∈ F.W ↔
        X ∈ Metric.ball (0 : V n) R ∧ q + A X ∈ E.W ∧ 0 < fderiv ℝ E.ψ (q + A X) (A e0) 0) ∧
      (∀ X, F.ψ X = E.ψ (q + A X)) ∧ F.g = pullMet E.g q A ∧ ∀ X ∈ Metric.ball (0 : V n) R, q + A X ∈ E.U := by
  let Φ : V n → V n := fun X => q + A X
  have hΦ : Continuous Φ := continuous_const.add A.continuous
  have hΦ0 : Φ 0 = q := by simp [Φ]
  let g₂ := pullMet E.g q A
  have hc : ContinuousOn g₂ (Φ ⁻¹' E.U) := by
    have h1 : ContinuousOn (fun X => E.g (Φ X)) (Φ ⁻¹' E.U) :=
      E.cont.comp hΦ.continuousOn fun _ h => h
    exact continuousOn_const.clm_comp (h1.clm_comp continuousOn_const)
  have hO : IsOpen (Φ ⁻¹' E.U) := E.isOpen_U.preimage hΦ
  have hz : g₂ 0 = ηL := by
    ext u v
    change E.g (Φ 0) (A u) (A v) = η u v
    rw [hΦ0, hA]
  obtain ⟨R, hR, hRU⟩ : ∃ R > 0, ∀ X ∈ Metric.ball (0 : V n) R, X ∈ Φ ⁻¹' E.U ∧ Near g₂ (1 / 2) X := by
    have h0 : (0 : V n) ∈ Φ ⁻¹' E.U := by rw [mem_preimage, hΦ0]; exact hq
    have h1 : ContinuousAt g₂ 0 := hc.continuousAt (hO.mem_nhds h0)
    obtain ⟨R, hR, h3⟩ := Metric.eventually_nhds_iff.1
      ((Metric.tendsto_nhds.1 h1.tendsto (1 / 2) (by norm_num)).and (hO.mem_nhds h0))
    refine ⟨R, hR, fun X hX => ?_⟩
    obtain ⟨h4, h5⟩ := h3 (y := X) hX
    refine ⟨h5, fun v => ?_⟩
    rw [hz, dist_eq_norm] at h4
    obtain ⟨D, hD⟩ : ∃ D : V n →L[ℝ] V n →L[ℝ] ℝ, D = g₂ X - ηL := ⟨_, rfl⟩
    have h6 : g₂ X v v - η v v = D v v := by rw [hD]; rfl
    rw [← hD] at h4
    rw [h6, ← Real.norm_eq_abs]
    calc ‖D v v‖ ≤ ‖D‖ * ‖v‖ * ‖v‖ := D.le_opNorm₂ v v
      _ = ‖D‖ * ‖v‖ ^ 2 := by ring
      _ ≤ 1 / 2 * (v 0 ^ 2 + sdot v v) := mul_le_mul h4.le (norm_sq_le v) (sq_nonneg _) (by norm_num)
  let W₂ : Set (V n) := {X | X ∈ Metric.ball (0 : V n) R ∧ Φ X ∈ E.W ∧ 0 < fderiv ℝ E.ψ (Φ X) (A e0) 0}
  have hD : ∀ X, Φ X ∈ E.W → HasFDerivAt (E.ψ ∘ Φ) ((fderiv ℝ E.ψ (Φ X)).comp (A : V n →L[ℝ] V n)) X :=
    fun X hX => (((E.smooth _ hX).differentiableAt (by norm_num)).hasFDerivAt).comp X
      (A.hasFDerivAt.const_add q)
  have hiso : ∀ X ∈ W₂, ∀ u v, 𝔥 ((E.ψ ∘ Φ) X) (fderiv ℝ (E.ψ ∘ Φ) X u) (fderiv ℝ (E.ψ ∘ Φ) X v) =
      g₂ X u v := fun X hX u v => by
    rw [(hD X hX.2.1).fderiv]; exact E.isometry _ hX.2.1 _ _
  have hlor : ∀ X ∈ Metric.ball (0 : V n) R, LorentzAt g₂ X := fun X hX => by
    obtain ⟨B, hB⟩ := E.lorentz _ (hRU X hX).1
    refine ⟨B.trans A.symm, fun u v => ?_⟩
    change E.g (Φ X) (A (A.symm (B u))) (A (A.symm (B v))) = _
    rw [A.apply_symm_apply, A.apply_symm_apply, hB]
  let F : OChart M 𝔥 :=
    { U := Metric.ball 0 R
      isOpen_U := Metric.isOpen_ball
      g := g₂
      cont := hc.mono fun X hX => (hRU X hX).1
      lorentz := hlor
      W := W₂
      isOpen_W := by
        refine isOpen_iff_mem_nhds.2 fun X hX => ?_
        have h1 := hΦ.continuousAt.eventually (E.isOpen_W.mem_nhds hX.2.1)
        have h2 := ((ExtChart.continuousAt_dψ hX.2.1 (A e0)).tendsto.comp
          hΦ.continuousAt.tendsto).eventually (lt_mem_nhds hX.2.2)
        filter_upwards [Metric.isOpen_ball.mem_nhds hX.1, h1, h2] with Y a b c using ⟨a, b, c⟩
      W_sub := fun X hX => hX.1
      ψ := E.ψ ∘ Φ
      smooth := fun X hX => (E.smooth _ hX.2.1).comp X
        (contDiffAt_const.add (A : V n →L[ℝ] V n).contDiff.contDiffAt)
      maps := fun X hX => E.maps _ hX.2.1
      inj := fun X hX Y hY h => by
        have := E.inj hX.2.1 hY.2.1 h
        exact A.injective (add_left_cancel this)
      isometry := hiso
      closed := by
        intro x z P hx hl hzU hP hlP
        have h1 := (hΦ.tendsto z).comp hl
        have h2 := E.closed _ _ P (fun k => (hx k).2.1) h1 (hRU z hzU).1 hP hlP
        refine ⟨hzU, h2, lt_of_le_of_ne ?_ (Ne.symm ?_)⟩
        · exact ge_of_tendsto' ((ExtChart.continuousAt_dψ h2 (A e0)).tendsto.comp h1)
            fun k => (hx k).2.2.le
        · exact ExtChart.time_ne_of hs h2 (near_e0 (hRU z hzU).2).2
      near := fun X hX => (hRU X hX).2
      orient := by
        intro X hX v hv
        have hn := (hRU X hX.1).2
        have he := near_e0 hn
        have h1 := time_sign (fun u v => (hlor X hX.1).symm u v) hn.spacelike he.2 hv.2 he.1
        have h2 : g₂ X e0 v < 0 := by
          by_contra h; exact absurd h1 (not_lt.2 (mul_nonneg hv.1.le (not_lt.1 h)))
        have h3 : 0 < fderiv ℝ (E.ψ ∘ Φ) X e0 0 := by
          rw [(hD X hX.2.1).fderiv]; exact hX.2.2
        have h4 := time_sign (B := 𝔥 ((E.ψ ∘ Φ) X)) (ExtChart.symm hX.2.1)
          (hs _ (E.maps _ hX.2.1)) (a := fderiv ℝ (E.ψ ∘ Φ) X e0)
          (b := fderiv ℝ (E.ψ ∘ Φ) X v) (by rw [hiso X hX]; exact he.2)
          (by rw [hiso X hX]; exact hv.2) h3
        rw [hiso X hX] at h4
        by_contra h; exact absurd h4 (not_lt.2 (mul_nonneg_of_nonpos_of_nonpos (not_lt.1 h) h2.le)) }
  exact ⟨F, R, hR, rfl, hz, fun X => Iff.rfl, fun X => rfl, rfl, fun X hX => (hRU X hX).1⟩

/-- **Lemma 1.** -/
theorem ExtChart.exists_ochart (hC : Causal M 𝔥) (E : ExtChart M 𝔥) {q : V n} (hq : q ∈ E.U) (A : V n ≃L[ℝ] V n)
    (hA : ∀ u v, E.g q (A u) (A v) = η u v) : ∃ F : OChart M 𝔥, ∃ R > 0,
      F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ ∀ X, X ∈ F.W ↔
        X ∈ Metric.ball (0 : V n) R ∧ q + A X ∈ E.W ∧ 0 < fderiv ℝ E.ψ (q + A X) (A e0) 0 := by
  obtain ⟨F, R, h1, h2, h3, h4, _⟩ := E.exists_ochart_of hC.spacelike hq A hA
  exact ⟨F, R, h1, h2, h3, h4⟩

/-- An oriented chart at the boundary point. The orientation of the chart is chosen such that `W`
accumulates at the boundary point. -/
theorem LocalExtension.exists_ochart (hC : Causal M 𝔥) (E : LocalExtension M 𝔥) : ∃ F : OChart M 𝔥, ∃ R > 0,
    F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ 0 ∉ F.W ∧ 0 ∈ closure F.W := by
  obtain ⟨A, hA⟩ := E.lorentz E.q E.q_mem
  have key : ∀ B : V n ≃L[ℝ] V n, (∀ u v, E.g E.q (B u) (B v) = η u v) →
      (∃ᶠ z in 𝓝 E.q, z ∈ E.W ∧ 0 < fderiv ℝ E.ψ z (B e0) 0) → ∃ F : OChart M 𝔥, ∃ R > 0,
      F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ 0 ∉ F.W ∧ 0 ∈ closure F.W := by
    intro B hB hf
    obtain ⟨F, R, hR, hU, hg, hW⟩ := E.toExtChart.exists_ochart hC E.q_mem B hB
    refine ⟨F, R, hR, hU, hg, fun h => E.q_not_mem (by simpa using ((hW 0).1 h).2.1), ?_⟩
    have ht : Tendsto (fun z => B.symm (z - E.q)) (𝓝 E.q) (𝓝 0) := by
      have : Continuous fun z => B.symm (z - E.q) := by fun_prop
      simpa using this.tendsto E.q
    refine mem_closure_iff_frequently.2 (ht.frequently ?_)
    refine (hf.and_eventually (ht.eventually (Metric.ball_mem_nhds 0 hR))).mono fun z hz => ?_
    refine (hW _).2 ⟨hz.2, ?_⟩
    rw [B.apply_symm_apply, add_sub_cancel]; exact hz.1
  have hne : ∀ᶠ z in 𝓝 E.q, E.g z (A e0) (A e0) < 0 := by
    have h1 : ContinuousAt (fun z => E.g z (A e0) (A e0)) E.q :=
      ((E.cont.continuousAt (E.isOpen_U.mem_nhds E.q_mem)).clm_apply continuousAt_const).clm_apply
        continuousAt_const
    exact h1.eventually (gt_mem_nhds (by change E.g E.q (A e0) (A e0) < 0; rw [hA, η_e0]; norm_num))
  have hf := (mem_closure_iff_frequently.1 E.q_closure).and_eventually hne
  have h2 : ∃ᶠ z in 𝓝 E.q, (z ∈ E.W ∧ 0 < fderiv ℝ E.ψ z (A e0) 0) ∨
      (z ∈ E.W ∧ 0 < fderiv ℝ E.ψ z ((refl.trans A) e0) 0) := by
    refine hf.mono fun z hz => ?_
    have e : (refl.trans A) e0 = -(A e0) := by
      rw [ContinuousLinearEquiv.trans_apply, refl_apply, ← map_neg]; congr 1
      simp [e0]; module
    rcases lt_or_gt_of_ne (ExtChart.time_ne hC hz.1 hz.2) with h | h
    · right; refine ⟨hz.1, ?_⟩; rw [e, map_neg]; simpa using h
    · left; exact ⟨hz.1, h⟩
  rcases frequently_or_distrib.1 h2 with h | h
  · exact key A hA h
  · exact key _ (fun u v => by
      rw [ContinuousLinearEquiv.trans_apply, ContinuousLinearEquiv.trans_apply, hA, η_refl]) h

/-- An oriented chart, a cube, with `g(0) = m₀` and a boundary point at `0`. -/
structure Corner (F : OChart M 𝔥) (R : ℝ) : Prop where
  R_pos : 0 < R
  U_eq : F.U = Metric.ball 0 R
  zero : F.g 0 = ηL
  not_mem : 0 ∉ F.W
  mem_cl : 0 ∈ closure F.W

namespace Corner

variable {F : OChart M 𝔥} {R : ℝ} (H : Corner F R)
include H

theorem mem_U {X : V n} (h : ‖X‖ < R) : X ∈ F.U := by rw [H.U_eq]; simpa using h

theorem zero_mem : (0 : V n) ∈ F.U := H.mem_U (by simpa using H.R_pos)

theorem nearMinkowski : NearMinkowski F.g F.U :=
  ⟨F.isOpen_U.mem_nhds H.zero_mem, F.cont, H.zero, F.near⟩

omit H in
theorem norm_e0 {s : ℝ} (hs : 0 ≤ s) : ‖s • (e0 : V n)‖ ≤ 2 * s := by
  rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hs]
  nlinarith [NearMinkowski.e0_norm (n := n)]

theorem seg_mem {X Y : V n} (hX : X ∈ F.U) (hY : Y ∈ F.U) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    X + t • (Y - X) ∈ F.U := by
  rw [H.U_eq] at *
  exact (convex_ball (0 : V n) R).add_smul_sub_mem hX hY ht

/-- Vertical segments. -/
theorem vert {s s' : ℝ} (h0 : 0 ≤ s) (hs : s < s') (h1 : s' < R / 2) :
    TL F.g F.U (fun t : ℝ => s • e0 + t • (s' • (e0 : V n) - s • e0)) (s • e0) (s' • e0) := by
  have m1 : s • (e0 : V n) ∈ F.U := H.mem_U ((norm_e0 h0).trans_lt (by linarith))
  have m2 : s' • (e0 : V n) ∈ F.U := H.mem_U ((norm_e0 (h0.trans hs.le)).trans_lt (by linarith))
  refine TL.seg (fun t ht => H.seg_mem m1 m2 ht) fun t ht => ?_
  have := (near_e0 (F.near _ (H.seg_mem m1 m2 ht))).smul (sub_pos.2 hs)
  rwa [sub_smul] at this

/-- **F1.** The vertical segment above the boundary point is in FLRW. So each boundary point is a
past boundary point. If `s e₀` were not in `W`, the segment from a point of `W` near `0` to `s e₀`
would leave `W`, against Lemma 3. -/
theorem vert_mem (hC : Causal M 𝔥) {s : ℝ} (hs : 0 < s) (hsR : s < R / 2) :
    s • (e0 : V n) ∈ F.W := by
  have m2 : s • (e0 : V n) ∈ F.U := H.mem_U ((norm_e0 hs.le).trans_lt (by linarith))
  have hf : Fut (scale (-(1 / 2)) (s • (e0 : V n) - 0)) := by
    rw [sub_zero, map_smul]
    refine Fut.smul ⟨?_, ?_⟩ hs
    · rw [scale_zero]; simp only [e0, Pi.single_eq_same, mul_one]
      exact Real.sqrt_pos.2 (by norm_num)
    · rw [η_scale (by norm_num [abs_le])]; simp [sdot, e0]; norm_num
  have hc : Continuous fun X : V n => scale (-(1 / 2)) (s • (e0 : V n) - X) := by fun_prop
  have ho : {X : V n | Fut (scale (-(1 / 2)) (s • (e0 : V n) - X))} ∈ 𝓝 (0 : V n) :=
    (isOpen_fut hc).mem_nhds hf
  obtain ⟨X, hX, hXW⟩ := mem_closure_iff_nhds.1 H.mem_cl _ ho
  have hγ : TL F.g F.U (fun t : ℝ => X + t • (s • (e0 : V n) - X)) X (s • e0) :=
    TL.seg (fun t ht => H.seg_mem (F.W_sub hXW) m2 ht) fun t ht =>
      ((F.near _ (H.seg_mem (F.W_sub hXW) m2 ht)).of_fut (by norm_num) le_rfl hX).1
  have := OChart.stay hC hγ hXW 1 (by simp)
  rwa [hγ.tgt] at this

theorem vertW (hC : Causal M 𝔥) {s s' : ℝ} (hs0 : 0 < s) (hs : s < s') (hR : s' < R / 2) :
    ∃ α, TL F.g F.W α (s • e0) (s' • e0) :=
  ⟨_, (H.vert hs0.le hs hR).mono (OChart.stay hC (H.vert hs0.le hs hR)
    (H.vert_mem hC hs0 (hs.trans hR)))⟩

/-- **Lemma 4(a).** A point `z` in the future of the boundary point is in FLRW, and it is in the
future of `s e₀` for small `s`. -/
theorem enter (hC : Causal M 𝔥) {c : ℝ → V n} {z : V n} (hc : TL F.g F.U c 0 z) :
    z ∈ F.W ∧ ∀ᶠ s : ℝ in 𝓝[>] 0, ∃ α, TL F.g F.W α (s • e0) z := by
  obtain ⟨v, hv, hl⟩ := hc.right 0 (by simp)
  rw [hc.src] at hv
  -- the right derivative of `c` at `0`
  have hcont : Tendsto c (𝓝[>] 0) (𝓝 0) := by
    have := (hc.cont 0 (by simp)).tendsto
    rw [hc.src] at this
    refine this.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsGT zero_lt_one]
    exact nhdsWithin_mono _ Ioo_subset_Icc_self
  have hslope : Tendsto (fun τ : ℝ => τ⁻¹ • c τ) (𝓝[>] 0) (𝓝 v) := by
    have hne : v ≠ 0 := by rintro rfl; simpa using hv.1
    have hdiff : ∀ᶠ τ in 𝓝[>] (0 : ℝ), DifferentiableAt ℝ c τ := by
      filter_upwards [hl.eventually_ne hne] with τ hτ
      by_contra h5; exact hτ (deriv_zero_of_not_differentiableAt h5)
    have hw : HasDerivWithinAt c v (Ici 0) 0 := by
      refine hasDerivWithinAt_Ici_of_tendsto_deriv (s := {τ | DifferentiableAt ℝ c τ} ∩ Ioi 0)
        (fun τ hτ => hτ.1.differentiableWithinAt) ?_ (inter_mem hdiff self_mem_nhdsWithin) hl
      change Tendsto c _ (𝓝 (c 0))
      rw [hc.src]
      exact hcont.mono_left (nhdsWithin_mono _ inter_subset_right)
    have h2 := (hasDerivWithinAt_iff_tendsto_slope' (notMem_Ioi.2 le_rfl)).1 hw.Ioi_of_Ici
    refine h2.congr fun τ => ?_
    rw [slope_def_module, hc.src, sub_zero, sub_zero]
  -- a neighborhood of `(0,v)` of timelike vectors
  have hN : ∀ᶠ q : V n × V n in 𝓝 (0, v), FutAt F.g q.1 q.2 := by
    have g1 : ContinuousAt F.g 0 := F.cont.continuousAt (F.isOpen_U.mem_nhds H.zero_mem)
    have g2 : ContinuousAt (fun q : V n × V n => F.g q.1) (0, v) :=
      ContinuousAt.comp (f := Prod.fst) (x := ((0, v) : V n × V n)) g1 continuousAt_fst
    have g3 : ContinuousAt (fun q : V n × V n => F.g q.1 q.2 q.2) (0, v) :=
      (g2.clm_apply continuousAt_snd).clm_apply continuousAt_snd
    have g4 : ContinuousAt (fun q : V n × V n => q.2 0) (0, v) :=
      ((continuous_apply 0).comp continuous_snd).continuousAt
    exact (g4.eventually (lt_mem_nhds hv.1)).and (g3.eventually (gt_mem_nhds hv.2))
  rw [nhds_prod_eq] at hN
  obtain ⟨N₁, hN₁, N₂, hN₂, hNN⟩ := mem_prod_iff.1 hN
  obtain ⟨δ, hδ, hδN⟩ := Metric.mem_nhds_iff.1
    (inter_mem hN₁ (F.isOpen_U.mem_nhds H.zero_mem))
  obtain ⟨N₃, hN₃, hN₃o, hvN₃⟩ := mem_nhds_iff.1 hN₂
  obtain ⟨τ, ⟨h2, h3⟩, h4, h5⟩ := (((hcont.eventually_mem (Metric.ball_mem_nhds 0 hδ)).and
    (hslope.eventually_mem (hN₃o.mem_nhds hvN₃))).and (Ioo_mem_nhdsGT zero_lt_one)).exists
  -- segments from points near `0` to `c τ`
  have hseg : ∀ X ∈ Metric.ball (0 : V n) δ, τ⁻¹ • (c τ - X) ∈ N₃ →
      TL F.g F.U (fun t : ℝ => X + t • (c τ - X)) X (c τ) := fun X hX hX3 => by
    have hm : ∀ t ∈ Icc (0 : ℝ) 1, X + t • (c τ - X) ∈ Metric.ball (0 : V n) δ := fun t ht =>
      (convex_ball (0 : V n) δ).add_smul_sub_mem hX h2 ht
    refine TL.seg (fun t ht => (hδN (hm t ht)).2) fun t ht => ?_
    have h6 : FutAt F.g (X + t • (c τ - X)) (τ⁻¹ • (c τ - X)) :=
      hNN (mk_mem_prod (hδN (hm t ht)).1 (hN₃ hX3))
    have := h6.smul h4
    rwa [smul_smul, mul_inv_cancel₀ h4.ne', one_smul] at this
  have ht0 : Tendsto (fun s : ℝ => s • (e0 : V n)) (𝓝[>] 0) (𝓝 0) := tendsto_smul_zero _
  have hev : ∀ᶠ s : ℝ in 𝓝[>] 0, ∃ α, TL F.g F.W α (s • e0) (c τ) := by
    have h6 : Tendsto (fun s : ℝ => τ⁻¹ • (c τ - s • (e0 : V n))) (𝓝[>] 0) (𝓝 (τ⁻¹ • c τ)) := by
      simpa using (ht0.const_sub (c τ)).const_smul τ⁻¹
    filter_upwards [ht0.eventually_mem (Metric.ball_mem_nhds 0 hδ),
      h6.eventually_mem (hN₃o.mem_nhds h3), Ioo_mem_nhdsGT (half_pos H.R_pos)] with s a1 a2 a3
    exact ⟨_, (hseg _ a1 a2).mono (OChart.stay hC (hseg _ a1 a2) (H.vert_mem hC a3.1 a3.2))⟩
  have hcτ : c τ ∈ F.W := by
    obtain ⟨s, α, hα⟩ := hev.exists
    rw [← hα.tgt]; exact hα.mem 1 (by simp)
  have hrest := hc.sub h4.le h5 le_rfl
  rw [hc.tgt] at hrest
  have hrW := hrest.mono (OChart.stay hC hrest hcτ)
  refine ⟨by rw [← hrW.tgt]; exact hrW.mem 1 (by simp), hev.mono fun s ⟨α, hα⟩ => ?_⟩
  obtain ⟨β, hβ, _⟩ := hα.trans hrW
  exact ⟨β, hβ⟩

end Corner

end Flrw.Gen
