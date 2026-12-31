import Flrw.Future

/-! # Lemma 1 of `feedback/VOLUME_BLIND.md`

A linear change of coordinates makes `g(q) = m₀` and `g` close to `m₀` near `q`. The time orientation
of the chart is chosen such that FLRW points of the same orientation accumulate at `q`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {p : ℝ}

/-! ## Lemma 1: an oriented chart with `g(0) = m₀` -/

theorem ExtChart.continuousAt_dψ {E : ExtChart n p} {z : V n} (hz : z ∈ E.W) (v : V n) :
    ContinuousAt (fun z => fderiv ℝ E.ψ z v 0) z := by
  have h1 : ContinuousAt (fderiv ℝ E.ψ) z :=
    ((E.smooth z hz).fderiv_right (m := 0) (by norm_num)).continuousAt
  exact (continuous_apply (0 : Fin (n + 1))).continuousAt.comp (h1.clm_apply continuousAt_const)

theorem ExtChart.time_ne {E : ExtChart n p} {z : V n} (hz : z ∈ E.W) {v : V n}
    (hv : E.g z v v < 0) : fderiv ℝ E.ψ z v 0 ≠ 0 := fun h => by
  have := flrw_spacelike (p := p) (E.maps z hz) _ h
  rw [E.isometry z hz] at this; linarith

/-- The metric in the coordinates `X`, `z = q + A X`. -/
noncomputable def pullMet (g : Met n) (q : V n) (A : V n ≃L[ℝ] V n) : Met n := fun X =>
  ((ContinuousLinearMap.compL ℝ (V n) (V n) ℝ).flip (A : V n →L[ℝ] V n)).comp
    ((g (q + A X)).comp (A : V n →L[ℝ] V n))

theorem pullMet_apply (g : Met n) (q : V n) (A : V n ≃L[ℝ] V n) (X u v : V n) :
    pullMet g q A X u v = g (q + A X) (A u) (A v) := rfl

theorem near_e0 {g : Met n} {z : V n} (h : Near g (1 / 2) z) : FutAt g z e0 := by
  have h1 := (abs_le.1 (h e0)).2
  have h2 : sdot (e0 : V n) e0 = 0 := by simp [sdot, e0]
  rw [η_eq, h2] at h1
  simp only [e0, Pi.single_eq_same] at h1
  exact ⟨by simp [e0], by change g z (Pi.single 0 1) (Pi.single 0 1) < 0; linarith⟩

set_option maxSynthPendingDepth 4 in
/-- **Lemma 1.** -/
theorem ExtChart.exists_ochart (E : ExtChart n p) {q : V n} (hq : q ∈ E.U) (A : V n ≃L[ℝ] V n)
    (hA : ∀ u v, E.g q (A u) (A v) = η u v) : ∃ F : OChart n p, ∃ R > 0,
      F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ ∀ X, X ∈ F.W ↔
        X ∈ Metric.ball (0 : V n) R ∧ q + A X ∈ E.W ∧ 0 < fderiv ℝ E.ψ (q + A X) (A e0) 0 := by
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
  have hiso : ∀ X ∈ W₂, ∀ u v, flrw p ((E.ψ ∘ Φ) X) (fderiv ℝ (E.ψ ∘ Φ) X u) (fderiv ℝ (E.ψ ∘ Φ) X v) =
      g₂ X u v := fun X hX u v => by
    rw [(hD X hX.2.1).fderiv]; exact E.isometry _ hX.2.1 _ _
  have hlor : ∀ X ∈ Metric.ball (0 : V n) R, LorentzAt g₂ X := fun X hX => by
    obtain ⟨B, hB⟩ := E.lorentz _ (hRU X hX).1
    refine ⟨B.trans A.symm, fun u v => ?_⟩
    change E.g (Φ X) (A (A.symm (B u))) (A (A.symm (B v))) = _
    rw [A.apply_symm_apply, A.apply_symm_apply, hB]
  let F : OChart n p :=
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
        · exact ExtChart.time_ne h2 (near_e0 (hRU z hzU).2).2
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
        have h4 := time_sign (B := flrw p ((E.ψ ∘ Φ) X)) (flrw_symm _)
          (flrw_spacelike (E.maps _ hX.2.1)) (a := fderiv ℝ (E.ψ ∘ Φ) X e0)
          (b := fderiv ℝ (E.ψ ∘ Φ) X v) (by rw [hiso X hX]; exact he.2)
          (by rw [hiso X hX]; exact hv.2) h3
        rw [hiso X hX] at h4
        by_contra h; exact absurd h4 (not_lt.2 (mul_nonneg_of_nonpos_of_nonpos (not_lt.1 h) h2.le)) }
  exact ⟨F, R, hR, rfl, hz, fun X => Iff.rfl⟩

/-- Time reflection. -/
noncomputable def refl : V n ≃L[ℝ] V n :=
  (LinearEquiv.ofInvolutive
    ({ toFun := fun v => v - (2 * v 0) • e0
       map_add' := fun x y => by simp only [Pi.add_apply]; module
       map_smul' := fun c x => by simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; module } :
      V n →ₗ[ℝ] V n)
    (fun v => by simp [e0]; module)).toContinuousLinearEquiv

theorem refl_apply (v : V n) : refl v = v - (2 * v 0) • e0 := rfl

theorem η_refl (u v : V n) : η (refl u) (refl v) = η u v := by
  have h1 : (refl u) 0 = -u 0 := by simp [refl_apply, e0]; ring
  have h2 : (refl v) 0 = -v 0 := by simp [refl_apply, e0]; ring
  have h3 : sdot (refl u) (refl v) = sdot u v := by simp [sdot, refl_apply, e0]
  rw [η_eq, η_eq, h1, h2, h3]; ring

/-- An oriented chart at the boundary point. The orientation of the chart is chosen such that `W`
accumulates at the boundary point. -/
theorem LocalExtension.exists_ochart (E : LocalExtension n p) : ∃ F : OChart n p, ∃ R > 0,
    F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ 0 ∉ F.W ∧ 0 ∈ closure F.W := by
  obtain ⟨A, hA⟩ := E.lorentz E.q E.q_mem
  have key : ∀ B : V n ≃L[ℝ] V n, (∀ u v, E.g E.q (B u) (B v) = η u v) →
      (∃ᶠ z in 𝓝 E.q, z ∈ E.W ∧ 0 < fderiv ℝ E.ψ z (B e0) 0) → ∃ F : OChart n p, ∃ R > 0,
      F.U = Metric.ball 0 R ∧ F.g 0 = ηL ∧ 0 ∉ F.W ∧ 0 ∈ closure F.W := by
    intro B hB hf
    obtain ⟨F, R, hR, hU, hg, hW⟩ := E.toExtChart.exists_ochart E.q_mem B hB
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
    rcases lt_or_gt_of_ne (ExtChart.time_ne hz.1 hz.2) with h | h
    · right; refine ⟨hz.1, ?_⟩; rw [e, map_neg]; simpa using h
    · left; exact ⟨hz.1, h⟩
  rcases frequently_or_distrib.1 h2 with h | h
  · exact key A hA h
  · exact key _ (fun u v => by
      rw [ContinuousLinearEquiv.trans_apply, ContinuousLinearEquiv.trans_apply, hA, η_refl]) h

end Flrw
