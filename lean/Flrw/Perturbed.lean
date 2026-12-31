import Flrw.PerturbedSlice

/-! # No continuous extension at a big bang point: metrics with Kasner-like bounds

* `PastPoint E q x₀`: `q` is a past boundary point over `x₀`, in the chart `E`.
* `KasnerNear M 𝔥 x₀`: `(M,𝔥)` has Kasner-like bounds (`KasnerOn`) near the point `(0,x₀)`.
* `no_past_point`: under `KasnerNear M 𝔥 x₀` there is no past boundary point over `x₀`.
* `no_local_extension_kas_neg_of_perturbed`: the exact solutions, as a special case. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

/-- **A past boundary point over `x₀`.** `E` is a chart of an extension of `(M,𝔥)` (`ExtChart`): `W` is the part of
the chart that belongs to `M`, and `ψ = (t,x)` are the coordinates of `M` on `W`. -/
structure PastPoint (E : ExtChart M 𝔥) (q : V n) (x₀ : Fin n → ℝ) : Prop where
  /-- `q` is a point of the chart. -/
  mem : q ∈ E.U
  /-- `q` does not belong to `M`. -/
  not_mem : q ∉ E.W
  /-- The time tends to `0` at `q`, along the points of `M`. -/
  time : Tendsto (fun z => E.ψ z 0) (𝓝[E.W] q) (𝓝 0)
  /-- There are points of `M` that converge to `q` in the chart, and to `(0,x₀)` in the coordinates of `M`. -/
  accum : MapClusterPt (vc 0 x₀) (𝓝[E.W] q) E.ψ

/-- **Kasner-like bounds near `(0,x₀)`**: they hold for `0 < t ≤ T`, `|xⱼ - x₀ⱼ| < ρ`, with some `T, ρ > 0`. -/
def KasnerNear (M : Set (V n)) (𝔥 : Met n) (x₀ : Fin n → ℝ) : Prop :=
  ∃ T > 0, ∃ ρ > 0, cyl x₀ T ρ ⊆ M ∧ Nonempty (KasnerOn (cyl x₀ T ρ) 𝔥)

/-! ## Restriction and orientation of charts -/

/-- The part of a chart in an open set `O` that belongs to a smaller region `S ⊆ M`. -/
def ExtChart.restrict (E : ExtChart M 𝔥) {S O : Set (V n)} (hS : S ⊆ M) (hO : IsOpen O) (hOU : O ⊆ E.U)
    (hW : IsOpen (E.W ∩ O ∩ E.ψ ⁻¹' S)) : ExtChart S 𝔥 where
  U := O
  isOpen_U := hO
  g := E.g
  cont := E.cont.mono hOU
  lorentz z hz := E.lorentz z (hOU hz)
  W := E.W ∩ O ∩ E.ψ ⁻¹' S
  isOpen_W := hW
  W_sub _ hz := hz.1.2
  ψ := E.ψ
  smooth z hz := E.smooth z hz.1.1
  maps _ hz := hz.2
  inj := E.inj.mono fun _ hz => hz.1.1
  isometry z hz := E.isometry z hz.1.1
  closed := by
    intro x z P hx hl hz hP hlP
    have h1 := E.closed x z P (fun k => (hx k).1.1) hl (hOU hz) (hS hP) hlP
    refine ⟨⟨h1, hz⟩, ?_⟩
    rw [mem_preimage, tendsto_nhds_unique ((E.smooth z h1).continuousAt.tendsto.comp hl) hlP]; exact hP

/-- An oriented chart at a boundary point `q`. The time orientation is chosen such that points with a given
property `P` accumulate at `q` in the oriented part. -/
theorem ExtChart.exists_corner (hs : ∀ z ∈ M, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (E : ExtChart M 𝔥) {q : V n}
    (hq : q ∈ E.U) (hqW : q ∉ E.W) {P : Set (V n)} (hP : ∃ᶠ z in 𝓝[E.W] q, E.ψ z ∈ P) :
    ∃ (F : OChart M 𝔥) (R : ℝ) (Φ : V n → V n), Corner F R ∧ Tendsto Φ (𝓝[F.W] 0) (𝓝[E.W] q) ∧
      (∀ X, F.ψ X = E.ψ (Φ X)) ∧ (∀ X ∈ F.W, Φ X ∈ E.W) ∧ ∃ᶠ X in 𝓝[F.W] 0, F.ψ X ∈ P := by
  have hP := frequently_nhdsWithin_iff.1 hP
  obtain ⟨A, hA⟩ := E.lorentz q hq
  have key : ∀ B : V n ≃L[ℝ] V n, (∀ u v, E.g q (B u) (B v) = η u v) →
      (∃ᶠ z in 𝓝 q, (E.ψ z ∈ P ∧ z ∈ E.W) ∧ 0 < fderiv ℝ E.ψ z (B e0) 0) →
      ∃ (F : OChart M 𝔥) (R : ℝ) (Φ : V n → V n), Corner F R ∧ Tendsto Φ (𝓝[F.W] 0) (𝓝[E.W] q) ∧
      (∀ X, F.ψ X = E.ψ (Φ X)) ∧ (∀ X ∈ F.W, Φ X ∈ E.W) ∧ ∃ᶠ X in 𝓝[F.W] 0, F.ψ X ∈ P := by
    intro B hB hf
    obtain ⟨F, R, hR, hU, hg, hW, hψ, _⟩ := E.exists_ochart_of hs hq B hB
    have ht : Tendsto (fun z => B.symm (z - q)) (𝓝 q) (𝓝 0) := by
      have : Continuous fun z => B.symm (z - q) := by fun_prop
      simpa using this.tendsto q
    have hfr : ∃ᶠ X in 𝓝 (0 : V n), F.ψ X ∈ P ∧ X ∈ F.W := by
      refine ht.frequently ((hf.and_eventually (ht.eventually (Metric.ball_mem_nhds 0 hR))).mono fun z hz => ?_)
      have e : q + B (B.symm (z - q)) = z := by rw [B.apply_symm_apply, add_sub_cancel]
      refine ⟨by rw [hψ, e]; exact hz.1.1.1, (hW _).2 ⟨hz.2, ?_⟩⟩
      rw [e]; exact ⟨hz.1.1.2, hz.1.2⟩
    have hΦ : Tendsto (fun X => q + B X) (𝓝[F.W] 0) (𝓝[E.W] q) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Continuous fun X => q + B X := by fun_prop
        simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with X hX using ((hW X).1 hX).2.1
    exact ⟨F, R, _, ⟨hR, hU, hg, fun h => hqW (by simpa using ((hW 0).1 h).2.1),
      mem_closure_iff_frequently.2 (hfr.mono fun _ h => h.2)⟩, hΦ, hψ, fun X hX => ((hW X).1 hX).2.1,
      frequently_nhdsWithin_iff.2 hfr⟩
  have hne : ∀ᶠ z in 𝓝 q, E.g z (A e0) (A e0) < 0 := by
    have h1 : ContinuousAt (fun z => E.g z (A e0) (A e0)) q :=
      ((E.cont.continuousAt (E.isOpen_U.mem_nhds hq)).clm_apply continuousAt_const).clm_apply continuousAt_const
    exact h1.eventually (gt_mem_nhds (by change E.g q (A e0) (A e0) < 0; rw [hA, η_e0]; norm_num))
  have h2 : ∃ᶠ z in 𝓝 q, ((E.ψ z ∈ P ∧ z ∈ E.W) ∧ 0 < fderiv ℝ E.ψ z (A e0) 0) ∨
      ((E.ψ z ∈ P ∧ z ∈ E.W) ∧ 0 < fderiv ℝ E.ψ z ((refl.trans A) e0) 0) := by
    refine (hP.and_eventually hne).mono fun z hz => ?_
    have e : (refl.trans A) e0 = -(A e0) := by
      rw [ContinuousLinearEquiv.trans_apply, refl_apply, ← map_neg]; congr 1
      simp [e0]; module
    rcases lt_or_gt_of_ne (ExtChart.time_ne_of hs hz.1.2 hz.2) with h | h
    · right; refine ⟨hz.1, ?_⟩; rw [e, map_neg]; simpa using h
    · left; exact ⟨hz.1, h⟩
  rcases frequently_or_distrib.1 h2 with h | h
  · exact key A hA h
  · exact key _ (fun u v => by
      rw [ContinuousLinearEquiv.trans_apply, ContinuousLinearEquiv.trans_apply, hA, η_refl]) h

/-! ## The main theorem -/

theorem cyl_mono {x₀ x₁ : Fin n → ℝ} {T T' ρ ρ' : ℝ} (hT : T' ≤ T) (hx : ∀ j, |x₁ j - x₀ j| + ρ' ≤ ρ) :
    cyl x₁ T' ρ' ⊆ cyl x₀ T ρ := fun z hz => ⟨hz.1, hz.2.1.trans hT, fun j => by
  linarith [hz.2.2 j, hx j, abs_sub_le (z j.succ) (x₁ j) (x₀ j)]⟩

/-- First form: the coordinates converge at the boundary point. -/
theorem no_past_point_of_lim (hM0 : M ⊆ pos n) {x₀ : Fin n → ℝ} (h : KasnerNear M 𝔥 x₀) (E : ExtChart M 𝔥) {q : V n}
    (hq : q ∈ E.U) (hqW : q ∉ E.W) (hcl : (𝓝[E.W] q).NeBot) (hl : Tendsto E.ψ (𝓝[E.W] q) (𝓝 (vc 0 x₀))) : False := by
  obtain ⟨T, hT, ρ, hρ, hM, ⟨K⟩⟩ := h
  -- the final time
  have hid : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have e1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ j, K.rad j t < ρ / 2 := eventually_all.2 fun j =>
    (K.rad_tendsto j hid).eventually (gt_mem_nhds (half_pos hρ))
  have e2 : ∀ᶠ t in 𝓝[>] (0 : ℝ), K.B * t ^ K.e < 1 / 2 := by
    have := (hid.rpow_const (p := K.e) (Or.inr K.e_pos.le)).const_mul K.B
    rw [Real.zero_rpow K.e_pos.ne', mul_zero] at this
    exact this.eventually (gt_mem_nhds (by norm_num))
  obtain ⟨τ, h1, h2, hτ⟩ := (e1.and (e2.and (Ioo_mem_nhdsGT hT))).exists
  have hSM : cyl x₀ τ ρ ⊆ cyl x₀ T ρ := cyl_mono hτ.2.le fun j => by simp
  let K' : KasnerOn (cyl x₀ τ ρ) 𝔥 := K.mono hSM
  -- a small neighborhood of `q`
  have hin : ∀ᶠ z in 𝓝 q, z ∈ E.W → E.ψ z 0 < τ ∧ ∀ j : Fin n, |E.ψ z j.succ - x₀ j| < ρ / 2 := by
    refine eventually_nhdsWithin_iff.1 (((tendsto_pi_nhds.1 hl 0).eventually (gt_mem_nhds hτ.1)).and
      (eventually_all.2 fun j => ?_))
    have := ((tendsto_pi_nhds.1 hl j.succ).sub_const (x₀ j)).abs
    rw [vc_succ, sub_self, abs_zero] at this
    exact this.eventually (gt_mem_nhds (half_pos hρ))
  obtain ⟨O, hO, hOo, hqO⟩ := mem_nhds_iff.1 (inter_mem hin (E.isOpen_U.mem_nhds hq))
  have hpos : ∀ z ∈ E.W, z ∈ O → E.ψ z ∈ cyl x₀ τ ρ := fun z hz hzO => by
    obtain ⟨a, b⟩ := (hO hzO).1 hz
    exact ⟨hM0 (E.maps z hz), a.le, fun j => by linarith [b j]⟩
  have hWe : E.W ∩ O ∩ E.ψ ⁻¹' cyl x₀ τ ρ = E.W ∩ O := inter_eq_left.2 fun z hz => hpos z hz.1 hz.2
  let E' : ExtChart (cyl x₀ τ ρ) 𝔥 := E.restrict (hSM.trans hM) hOo (fun z hz => (hO hz).2)
    (by rw [hWe]; exact E.isOpen_W.inter hOo)
  have hE'W : E'.W = E.W ∩ O := hWe
  have hnh : 𝓝[E'.W] q = 𝓝[E.W] q := by
    rw [hE'W, nhdsWithin_inter_of_mem' (mem_nhdsWithin_of_mem_nhds (hOo.mem_nhds hqO))]
  obtain ⟨F, R, Φ, hc, hΦ, hψ, hΦW, _⟩ := E'.exists_corner K'.spacelike (q := q) hqO (fun h => hqW h.1.1) (P := univ)
    (by rw [hnh]; exact Frequently.of_forall fun _ => mem_univ _)
  have hinner : ∀ X ∈ F.W, F.ψ X 0 < τ ∧ ∀ j : Fin n, |F.ψ X j.succ - x₀ j| < ρ / 2 := fun X hX => by
    have := hΦW X hX
    rw [hψ]; exact (hO this.1.2).1 this.1.1
  have hstay : F.Stay := OChart.stay_of K' (cyl_sub_pos _ _ _) (B := τ) (fun X hX => (hinner X hX).1.le)
    fun X hX L hL h0 _ => by
      have h3 : L ∈ {z : V n | z 0 ≤ τ ∧ ∀ j : Fin n, |z j.succ - x₀ j| ≤ ρ / 2} := by
        refine closure_minimal ?_ ?_ hL
        · rintro _ ⟨Y, hY, rfl⟩; exact ⟨(hinner Y hY).1.le, fun j => ((hinner Y hY).2 j).le⟩
        · have e : {z : V n | z 0 ≤ τ ∧ ∀ j : Fin n, |z j.succ - x₀ j| ≤ ρ / 2} =
              {z : V n | z 0 ≤ τ} ∩ ⋂ j : Fin n, {z : V n | |z j.succ - x₀ j| ≤ ρ / 2} := by ext z; simp
          rw [e]
          exact (isClosed_le (continuous_apply 0) continuous_const).inter
            (isClosed_iInter fun j => isClosed_le (by fun_prop) continuous_const)
      exact ⟨(F.maps X hX).1.trans_le h0, h3.1, fun j => by linarith [h3.2 j]⟩
  have H : Apex F R K' :=
    { hc with
      stay := hstay
      lim := by
        have h3 := hl.comp (hnh ▸ hΦ)
        exact h3.congr fun X => (hψ X).symm
      ρ_pos := hρ
      inner := fun X hX j => ((hinner X hX).2 j).le
      room := fun j => (h1 j).le
      small := fun z hz => by
        have := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hz.1.le hz.2.1 K.e_pos.le) K.B_nonneg
        change K.B * z 0 ^ K.e ≤ 1 / 2
        linarith }
  exact H.no_apex

/-- **Main theorem.** Let `(M,𝔥)` have Kasner-like bounds near `(0,x₀)`. Then no continuous extension of `(M,𝔥)` has a
past boundary point over `x₀`. -/
theorem no_past_point (hM0 : M ⊆ pos n) {x₀ : Fin n → ℝ} (h : KasnerNear M 𝔥 x₀) (E : ExtChart M 𝔥) (q : V n) :
    ¬ PastPoint E q x₀ := by
  intro hP
  obtain ⟨T, hT, ρ, hρ, hM, ⟨K⟩⟩ := h
  have hid : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have e1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ j, K.rad j t < ρ / 2 := eventually_all.2 fun j =>
    (K.rad_tendsto j hid).eventually (gt_mem_nhds (half_pos hρ))
  obtain ⟨τ, h1, hτ⟩ := (e1.and (Ioo_mem_nhdsGT hT)).exists
  -- a region that future directed timelike curves leave only through `t = τ`
  let S : Set (V n) := {z | 0 < z 0 ∧ z 0 ≤ τ ∧ ∀ j : Fin n, |z j.succ - x₀ j| < ρ / 2 + K.rad j (z 0)}
  have hSc : S ⊆ cyl x₀ T ρ := fun z hz => ⟨hz.1, hz.2.1.trans hτ.2.le, fun j => by
    linarith [hz.2.2 j, h1 j, K.rad_mono j hz.1.le hz.2.1]⟩
  have hS0 : S ⊆ pos n := fun z hz => hz.1
  let K' : KasnerOn S 𝔥 := K.mono hSc
  have hin := eventually_nhdsWithin_iff.1 (hP.time.eventually (gt_mem_nhds hτ.1))
  obtain ⟨O, hO, hOo, hqO⟩ := mem_nhds_iff.1 (inter_mem hin (E.isOpen_U.mem_nhds hP.mem))
  let G : Set (V n) := {z | ∀ j : Fin n, |z j.succ - x₀ j| < ρ / 2 + K.rad j (z 0)}
  have hG : IsOpen G := by
    simp only [G, ofPred_forall]
    refine isOpen_iInter_of_finite fun j => isOpen_lt (by fun_prop) ?_
    exact continuous_const.add ((K.rad_continuous j).comp (continuous_apply 0))
  have hWe : E.W ∩ O ∩ E.ψ ⁻¹' S = E.W ∩ O ∩ E.ψ ⁻¹' G := by
    ext z
    refine and_congr_right fun hz => ⟨fun h => h.2.2, fun h => ⟨hM0 (E.maps z hz.1), ?_, h⟩⟩
    exact le_of_lt ((hO hz.2).1 hz.1)
  have hcE : ContinuousOn E.ψ E.W := fun z hz => (E.smooth z hz).continuousAt.continuousWithinAt
  let E' : ExtChart S 𝔥 := E.restrict (hSc.trans hM) hOo (fun z hz => (hO hz).2) (by
    rw [hWe]; exact (hcE.mono inter_subset_left).isOpen_inter_preimage (E.isOpen_W.inter hOo) hG)
  -- points near `(0,x₀)`
  let P : Set (V n) := {z | ∀ j : Fin n, |z j.succ - x₀ j| < ρ / 8}
  have hP1 : ∀ᶠ y in 𝓝 (vc 0 x₀ : V n), y ∈ P := by
    refine IsOpen.mem_nhds ?_ fun j => ?_
    · simp only [P, ofPred_forall]
      exact isOpen_iInter_of_finite fun j => isOpen_lt (by fun_prop) continuous_const
    · rw [vc_succ, sub_self, abs_zero]; linarith
  have hfr : ∃ᶠ z in 𝓝[E'.W] q, E'.ψ z ∈ P := by
    have h2 := frequently_nhdsWithin_iff.1 (mapClusterPt_iff_frequently.1 hP.accum P hP1)
    refine frequently_nhdsWithin_iff.2 ((h2.and_eventually (hOo.mem_nhds hqO)).mono fun z hz => ⟨hz.1.1, ⟨hz.1.2, hz.2⟩, ?_⟩)
    have h0 := hM0 (E.maps z hz.1.2)
    refine ⟨h0, le_of_lt ((hO hz.2).1 hz.1.2), fun j => ?_⟩
    have h3 : |E.ψ z j.succ - x₀ j| < ρ / 8 := hz.1.1 j
    linarith [K.rad_nonneg j (le_of_lt h0)]
  obtain ⟨F, R, Φ, hc, hΦ, hψ, hΦW, hFP⟩ := E'.exists_corner K'.spacelike (q := q) hqO (fun h => hP.not_mem h.1.1) hfr
  have hstay : F.Stay := by
    refine OChart.stay_of K' hS0 (B := τ) (fun X hX => (F.maps X hX).2.1) fun X hX L hL h0 hd => ?_
    have h3 : L ∈ {z : V n | z 0 ≤ τ} := by
      refine closure_minimal ?_ (isClosed_le (continuous_apply 0) continuous_const) hL
      rintro _ ⟨Y, hY, rfl⟩; exact (F.maps Y hY).2.1
    refine ⟨(F.maps X hX).1.trans_le h0, h3, fun j => ?_⟩
    have h4 := (F.maps X hX).2.2 j
    have h5 := hd j
    change |L j.succ - F.ψ X j.succ| ≤ K.rad j (L 0) - K.rad j (F.ψ X 0) at h5
    linarith [abs_sub_le (L j.succ) (F.ψ X j.succ) (x₀ j)]
  have H : SCorner F R := { hc with stay := hstay }
  have hΦE : Tendsto Φ (𝓝[F.W] 0) (𝓝[E.W] q) := hΦ.mono_right (nhdsWithin_mono _ fun z hz => hz.1.1)
  obtain ⟨x₁, hx₁⟩ := H.exists_lim K' hS0 ((hP.time.comp hΦE).congr fun X => by rw [hψ]; rfl)
  -- the limit is close to `x₀`
  have hx : ∀ j, |x₁ j - x₀ j| ≤ ρ / 8 := fun j => by
    by_contra h
    rw [not_le] at h
    have h3 := ((tendsto_pi_nhds.1 hx₁ j.succ).sub_const (x₀ j)).abs.eventually (lt_mem_nhds h)
    obtain ⟨X, h4, h5⟩ := (hFP.and_eventually h3).exists
    exact absurd (h4 j) (not_lt.2 h5.le)
  have hsub : cyl x₁ τ (ρ / 8) ⊆ S := fun z hz => ⟨hz.1, hz.2.1, fun j => by
    linarith [hz.2.2 j, hx j, abs_sub_le (z j.succ) (x₁ j) (x₀ j), K.rad_nonneg j hz.1.le]⟩
  exact no_past_point_of_lim hS0 ⟨τ, hτ.1, ρ / 8, by linarith, hsub, ⟨K'.mono hsub⟩⟩ F.toExtChart H.zero_mem H.not_mem
    (mem_closure_iff_nhdsWithin_neBot.1 H.mem_cl) hx₁

/-- **Uniform form.** Let the bounds hold for all `x` and `0 < t ≤ T`. Then no continuous extension has a boundary
point at which the time tends to `0`. No limit `x₀` is assumed. -/
theorem no_past_point_uniform {T : ℝ} (hT : 0 < T) (hM0 : M ⊆ pos n) (hM : {z : V n | 0 < z 0 ∧ z 0 ≤ T} ⊆ M)
    (K : KasnerOn {z : V n | 0 < z 0 ∧ z 0 ≤ T} 𝔥) (E : LocalExtension M 𝔥)
    (ht : Tendsto (fun z => E.ψ z 0) (𝓝[E.W] E.q) (𝓝 0)) : False := by
  have hin := eventually_nhdsWithin_iff.1 (ht.eventually (gt_mem_nhds hT))
  obtain ⟨O, hO, hOo, hqO⟩ := mem_nhds_iff.1 (inter_mem hin (E.isOpen_U.mem_nhds E.q_mem))
  have hS0 : {z : V n | 0 < z 0 ∧ z 0 ≤ T} ⊆ pos n := fun z hz => hz.1
  have hWe : E.W ∩ O ∩ E.ψ ⁻¹' {z : V n | 0 < z 0 ∧ z 0 ≤ T} = E.W ∩ O :=
    inter_eq_left.2 fun z hz => ⟨hM0 (E.maps z hz.1), le_of_lt ((hO hz.2).1 hz.1)⟩
  let E' := E.toExtChart.restrict hM hOo (fun z hz => (hO hz).2) (by rw [hWe]; exact E.isOpen_W.inter hOo)
  have hnh : 𝓝[E'.W] E.q = 𝓝[E.W] E.q := by
    rw [show E'.W = E.W ∩ O from hWe,
      nhdsWithin_inter_of_mem' (mem_nhdsWithin_of_mem_nhds (hOo.mem_nhds hqO))]
  have hne := mem_closure_iff_nhdsWithin_neBot.1 E.q_closure
  obtain ⟨F, R, Φ, hc, hΦ, hψ, hΦW, _⟩ := E'.exists_corner K.spacelike (q := E.q) hqO (fun h => E.q_not_mem h.1.1)
    (P := univ) (by rw [hnh]; exact Frequently.of_forall fun _ => mem_univ _)
  have hstay : F.Stay := by
    refine OChart.stay_of K hS0 (B := T) (fun X hX => (F.maps X hX).2) fun X hX L hL h0 _ => ?_
    have h3 : L ∈ {z : V n | z 0 ≤ T} := by
      refine closure_minimal ?_ (isClosed_le (continuous_apply 0) continuous_const) hL
      rintro _ ⟨Y, hY, rfl⟩; exact (F.maps Y hY).2
    exact ⟨(F.maps X hX).1.trans_le h0, h3⟩
  have H : SCorner F R := { hc with stay := hstay }
  obtain ⟨x₁, hx₁⟩ := H.exists_lim K hS0 ((ht.comp (hnh ▸ hΦ)).congr fun X => by rw [hψ]; rfl)
  have hsub : cyl x₁ T 1 ⊆ {z : V n | 0 < z 0 ∧ z 0 ≤ T} := fun z hz => ⟨hz.1, hz.2.1⟩
  exact no_past_point_of_lim hS0 ⟨T, hT, 1, one_pos, hsub, ⟨K.mono hsub⟩⟩ F.toExtChart H.zero_mem H.not_mem
    (mem_closure_iff_nhdsWithin_neBot.1 H.mem_cl) hx₁

/-! ## The exact solutions -/

/-- `-dt² + Σ t^{2pⱼ} dxⱼ²` has the bounds on all of `t > 0`, if `pⱼ < 1` for all `j` and `pᵢ < 0`. The cones do not
depend on `x`, so `L = 0`. -/
theorem kasnerOn_kas {p : Fin n → ℝ} (h1 : ∀ i, p i < 1) {i : Fin n} (hi : p i < 0) :
    Nonempty (KasnerOn (pos n) (kas p)) := by
  have he : ∀ᶠ e in 𝓝[>] (0 : ℝ), ∀ j, p j + e < 1 := eventually_all.2 fun j => by
    have : Tendsto (fun e : ℝ => p j + e) (𝓝[>] 0) (𝓝 (p j + 0)) := (tendsto_const_nhds.add tendsto_id).mono_left nhdsWithin_le_nhds
    exact this.eventually (gt_mem_nhds (by rw [add_zero]; exact h1 j))
  obtain ⟨e, he, he0⟩ := (he.and self_mem_nhdsWithin).exists
  have sq2 : ∀ {t : ℝ}, 0 < t → ∀ j, t ^ (2 * p j) = (t ^ p j) ^ 2 := fun ht j => by
    rw [← Real.rpow_natCast, ← Real.rpow_mul ht.le]; congr 1; push_cast; ring
  have single : ∀ {z : V n}, z ∈ pos n → ∀ (w : V n) j, (z 0 ^ p j * w j.succ) ^ 2 ≤ nsq p (z 0) fun j => w j.succ :=
    fun {z} hz w j => by
      rw [mul_pow, ← sq2 hz]
      exact Finset.single_le_sum (f := fun j => z 0 ^ (2 * p j) * w j.succ ^ 2)
        (fun _ _ => mul_nonneg (Real.rpow_nonneg (le_of_lt hz) _) (sq_nonneg _)) (Finset.mem_univ j)
  exact ⟨{
    a := p, C := 1, e := e, L := 0, i := i, κ := -p i, c := 1, Λ := fun _ => 1
    C_nonneg := zero_le_one, L_nonneg := le_rfl, e_pos := he0, κ_pos := by linarith, c_pos := one_pos
    a_le := fun j => (he j).le
    speed := fun z hz v hv j => by
      obtain ⟨h2, h3⟩ := futAt_kas.1 hv
      have hq := Real.rpow_pos_of_pos (show 0 < z 0 from hz) (p j)
      have h4 : |z 0 ^ p j * v j.succ| ≤ v 0 := abs_le_of_sq_le_sq ((single hz v j).trans h3.le) h2.le
      rw [abs_mul, abs_of_pos hq] at h4
      rw [one_mul, Real.rpow_neg (le_of_lt hz), ← div_eq_inv_mul, le_div_iff₀ hq]; linarith
    cones := fun z hz z' hz' h0 θ hθ hθ1 _ v hv => by
      obtain ⟨h2, h3⟩ := futAt_kas.1 hv
      refine futAt_kas.2 ⟨h2, ?_⟩
      have e2 : nsq p (z' 0) (fun j => (vc (v 0) fun j => (1 - θ) * v j.succ : V n) j.succ) =
          (1 - θ) ^ 2 * nsq p (z 0) fun j => v j.succ := by
        rw [h0, nsq, nsq, Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by rw [vc_succ]; ring
      rw [e2, vc_zero]
      have h4 := nsq_nonneg (p := p) hz fun j => v j.succ
      have h5 : (1 - θ) ^ 2 ≤ 1 := by nlinarith
      exact (mul_le_of_le_one_left h4 h5).trans_lt h3
    expand := fun z hz w => by
      rw [kas_self, neg_neg]
      linarith [single hz w i] }⟩

/-- The exact solutions again (`no_local_extension_kas_neg`), as a special case of `no_past_point`. The facts
`Causal` are used only to show that the time tends to `0` at each boundary point. -/
theorem no_local_extension_kas_neg_of_perturbed {p : Fin n → ℝ} (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1)
    (hneg : ∃ i, p i < 0) : ¬ Nonempty (LocalExtension (pos n) (kas p)) := by
  rintro ⟨E⟩
  obtain ⟨i, hi⟩ := hneg
  obtain ⟨K⟩ := kasnerOn_kas h1 hi
  have hC := causal_kas_gen h0 h1
  obtain ⟨F, R, hR, hU, hg, hn, hc⟩ := E.exists_ochart hC
  have H : SCorner F R := ⟨⟨hR, hU, hg, hn, hc⟩, fun _ _ _ hγ hx => OChart.stay hC hγ hx⟩
  -- the time tends to `0`
  obtain ⟨x, hx⟩ := H.toCorner.vert_lim hC h1 H.zero_mem H.not_mem (r := R / 4) (by linarith) fun v a b => by
    rw [zero_add]; exact H.vert_mem a (by linarith)
  have hR4 : 0 < R / 4 := by linarith
  have ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0) := by
    rw [tendsto_iff_seq_tendsto]
    intro y hy
    obtain ⟨hy1, hy2⟩ := tendsto_nhdsWithin_iff.1 hy
    obtain ⟨N, hN⟩ := eventually_atTop.1 hy2
    rw [← tendsto_add_atTop_iff_nat N]
    refine tendsto_order.2 ⟨fun a ha => .of_forall fun k => ha.trans (F.maps _ (hN _ (Nat.le_add_left _ _))), fun a ha => ?_⟩
    obtain ⟨v, hv, hv'⟩ := (((tendsto_pi_nhds.1 hx 0).eventually (gt_mem_nhds ha)).and (Ioo_mem_nhdsGT hR4)).exists
    refine (H.near_step (x := fun k => y (k + N)) (fun k => hN _ (Nat.le_add_left _ _))
      (hy1.comp (tendsto_add_atTop_nat N)) hv'.1 (by
        rw [zero_add]; exact F.W_sub (H.vert_mem hv'.1 (by linarith [hv'.2])))).mono fun k hk => ?_
    exact (SCorner.push_rel hk.2).time_lt.trans hv
  obtain ⟨x₀, hl⟩ := H.exists_lim K subset_rfl ht
  have hne := mem_closure_iff_nhdsWithin_neBot.1 H.mem_cl
  have hsub := cyl_sub_pos x₀ 1 1
  exact no_past_point subset_rfl ⟨1, one_pos, 1, one_pos, hsub, ⟨K.mono hsub⟩⟩ F.toExtChart 0
    ⟨H.zero_mem, H.not_mem, ht, hl.mapClusterPt⟩

end Flrw.Gen
