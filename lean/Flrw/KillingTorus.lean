import Flrw.KillingCapture

/-! # No continuous extension at the big bang for quotients: two theorems

* `no_big_bang_point_torus_killing`: the metric has a translation symmetry in a direction that expands without bound toward `t = 0`.
  No condition on the variation of the light cones, and no rate for the speeds.
* `no_big_bang_point_torus_coord`: the speeds are integrable, and near each `x₀` there are space coordinates in which the bounds `KasnerOn`
  hold (`KasnerUpToCoord`). The coordinates can depend on `x₀`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {𝔥 : Met n} {T c : ℝ} {P : Fin n → ℝ} {I : Set ℝ}

/-- A boundary point of the quotient with `t → 0` gives a corner of the covering space. -/
theorem TorusChart.exists_corner (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (K : LocSpeed 𝔥 c) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W)
    (hfr : ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε) :
    ∃ (F : OChart (tslab n (Ioo 0 c)) 𝔥) (R : ℝ), SCorner F R ∧ Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0) := by
  obtain ⟨E', δ, hδ, h0U, h0W, ht, hax⟩ := E.exists_lifted hP hper hs hI0 hc hI hq hqW hfr
  -- a neighborhood in which the time is small
  have hin := eventually_nhdsWithin_iff.1 (ht.eventually (gt_mem_nhds (half_pos hc)))
  obtain ⟨O, hO, hOo, h0O⟩ := mem_nhds_iff.1 (inter_mem hin (E'.isOpen_U.mem_nhds h0U))
  have hWe : E'.W ∩ O ∩ E'.ψ ⁻¹' tslab n (Ioo 0 c) = E'.W ∩ O := inter_eq_left.2 fun z hz => E'.maps z hz.1
  let E₂ : ExtChart (tslab n (Ioo 0 c)) 𝔥 := E'.restrict subset_rfl hOo (fun z hz => (hO hz).2)
    (by rw [hWe]; exact E'.isOpen_W.inter hOo)
  have hnh : 𝓝[E₂.W] (0 : V n) = 𝓝[E'.W] 0 := by
    rw [show E₂.W = E'.W ∩ O from hWe, nhdsWithin_inter_of_mem' (mem_nhdsWithin_of_mem_nhds (hOo.mem_nhds h0O))]
  have hne : (𝓝[E₂.W] (0 : V n)).NeBot := by
    rw [hnh]
    have : Tendsto (fun v : ℝ => v • (e0 : V n)) (𝓝[>] 0) (𝓝[E'.W] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V n), ?_⟩
      filter_upwards [Ioo_mem_nhdsGT hδ] with v hv using (hax v hv).1
    exact this.neBot
  obtain ⟨F, R, Φ, hcor, hΦ, hψ, hΦW, _⟩ := E₂.exists_corner
    (fun z (hz : z 0 ∈ Ioo 0 c) => hs z (hI ⟨hz.1, hz.2.le⟩)) (q := 0) h0O (fun h => h0W h.1.1)
    (P := univ) (Frequently.of_forall fun _ => mem_univ _)
  have hB : ∀ X ∈ F.W, F.ψ X 0 ≤ c / 2 := fun X hX => by
    have := hΦW X hX
    rw [hψ]; exact le_of_lt ((hO this.1.2).1 this.1.1)
  exact ⟨F, R, { hcor with stay := stay_of_loc K le_rfl (by linarith) hB }, (ht.comp (hnh ▸ hΦ)).congr fun X => by rw [hψ]; rfl⟩

/-- **Theorem for a symmetry in the expanding direction.** `𝔥` is periodic and does not depend on `xᵢ`; `t` is a time function; the
speeds are bounded away from `t = 0`; and `𝔥 ≥ m(t)² dxᵢ²` on the slices, `m(t) → ∞` for `t → 0`. Then no point outside `I × Tⁿ` in a
continuous extension is a limit of points with `t → 0`. -/
theorem no_big_bang_point_torus_killing (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    {i : Fin n} {m Λ : ℝ → ℝ} (K : KillingGrowth 𝔥 c i m Λ) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  intro hfr
  obtain ⟨F, R, H, _⟩ := E.exists_corner hP hper hs hI0 hc hI K.speed hq hqW hfr
  exact H.no_corner_of_killing K le_rfl

/-! ## Bounds in other space coordinates -/

/-- The speeds are at most `C t^{-a}` with `a < 1`: integrable up to `t = 0`. -/
def IntSpeed (𝔥 : Met n) (T : ℝ) : Prop := ∃ a < (1 : ℝ), ∃ C : ℝ, ∀ z : V n, 0 < z 0 → z 0 ≤ T → ∀ v, FutAt 𝔥 z v →
  ∀ j : Fin n, |v j.succ| ≤ C * z 0 ^ (-a) * v 0

theorem IntSpeed.loc (K : IntSpeed 𝔥 T) : LocSpeed 𝔥 T := by
  obtain ⟨a, _, C, hC⟩ := K
  intro τ hτ
  have hcont : ContinuousOn (fun t : ℝ => C * t ^ (-a)) (Icc τ T) :=
    continuousOn_const.mul (continuousOn_id.rpow_const fun t ht => Or.inl (ne_of_gt (hτ.trans_le ht.1)))
  obtain ⟨B, hB⟩ := (isCompact_Icc.image_of_continuousOn hcont).bddAbove
  refine ⟨B, fun z h1 h2 v hv j => (hC z (hτ.trans_le h1) h2 v hv j).trans ?_⟩
  exact mul_le_mul_of_nonneg_right (hB (mem_image_of_mem _ ⟨h1, h2⟩)) hv.1.le

/-- With integrable speeds the coordinates converge on the vertical line above the boundary point. -/
theorem SCorner.axis_limit {F : OChart (tslab n (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R) (K : IntSpeed 𝔥 T) (hc : c ≤ T) :
    ∃ x₀ : Fin n → ℝ, Tendsto (fun v : ℝ => F.ψ (v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀)) := by
  have hR : 0 < R / 4 := by linarith [H.R_pos]
  have hW : ∀ v, 0 < v → v ≤ R / 4 → v • (e0 : V n) ∈ F.W := fun v h1 h2 => H.vert_mem h1 (by linarith)
  have h0 := H.vert_time K.loc hc H.zero_mem H.not_mem hR fun v h1 h2 => by rw [zero_add]; exact hW v h1 h2
  simp only [zero_add] at h0
  obtain ⟨a, ha, C, hC⟩ := K
  have hd : ∀ (j : Fin n) (s t : ℝ), 0 < s → s < t → t ≤ R / 4 → |F.ψ (t • e0) j.succ - F.ψ (s • e0) j.succ| ≤
      C * ctime a (F.ψ (t • e0) 0) - C * ctime a (F.ψ (s • e0) 0) := fun j s t h1 h2 h3 => by
    have h4 := H.step_up (z := 0) (s := s) (t := t) (by rw [zero_add]; exact hW s h1 (h2.le.trans h3))
      (by rw [zero_add]; exact F.W_sub (hW t (h1.trans h2) h3)) h2
    rw [zero_add, zero_add] at h4
    obtain ⟨γ, hγ⟩ := push_rel h4
    exact dx_gen (S := tslab n (Ioo 0 c)) (φ := fun t => C * ctime a t) (φ' := fun t => C * t ^ (-a)) j
      (fun z hz => (hasDerivAt_ctime ha hz.1).const_mul C) (fun z hz => contDiffAt_const.mul (contDiffAt_ctime hz.1))
      (fun z hz v hv => hC z hz.1 (hz.2.le.trans hc) v hv j) hγ
  have hg := (ctime_tendsto ha h0).const_mul C
  have key : ∀ j : Fin n, ∃ L, Tendsto (fun v : ℝ => F.ψ (v • e0) j.succ) (𝓝[>] 0) (𝓝 L) := fun j =>
    KasnerOn.exists_lim_of_dom hg (Ioo_mem_nhdsGT hR) fun s hs t ht => by
      rcases lt_trichotomy s t with h | h | h
      · rw [abs_sub_comm, abs_sub_comm (C * _)]; exact (hd j s t hs.1 h ht.2.le).trans (le_abs_self _)
      · rw [h]; simp
      · exact (hd j t s ht.1 h hs.2.le).trans (le_abs_self _)
  choose x₀ hx₀ using key
  exact ⟨x₀, tendsto_pi_nhds.2 fun i => Fin.cases h0 (fun j => hx₀ j) i⟩

/-- **The bounds `KasnerOn` hold near `(0,x₀)` in some space coordinates.** `Φ` is a `C¹` change of coordinates on
`{0 < t ≤ T, |xⱼ - x₀ⱼ| < ρ}`, for `T` as small as one likes, that does not change `t`. `𝔥'` is the metric in the new coordinates. -/
def KasnerUpToCoord (𝔥 : Met n) (x₀ : Fin n → ℝ) : Prop := ∀ τ > 0, ∃ T > 0, T < τ ∧ ∃ ρ > 0, ∃ (Φ Φ' : V n → V n) (𝔥' : Met n)
  (x₀' : Fin n → ℝ), (∀ z ∈ cyl x₀ T ρ, ContDiffAt ℝ 1 Φ z ∧ Φ' (Φ z) = z ∧ Φ z 0 = z 0 ∧
    ∀ u v, 𝔥' (Φ z) (fderiv ℝ Φ z u) (fderiv ℝ Φ z v) = 𝔥 z u v) ∧ ContinuousOn Φ' (Φ '' cyl x₀ T ρ) ∧
  Tendsto Φ (𝓝[cyl x₀ T ρ] (vc 0 x₀)) (𝓝 (vc 0 x₀')) ∧ KasnerNear (Φ '' cyl x₀ T ρ) 𝔥' x₀'

/-- The condition contains the case in which the bounds hold in the given coordinates. -/
theorem KasnerUpToCoord.of_near {x₀ : Fin n → ℝ} (h : KasnerNear (pos n) 𝔥 x₀) : KasnerUpToCoord 𝔥 x₀ := by
  obtain ⟨T₀, hT₀, ρ, hρ, _, ⟨K⟩⟩ := h
  intro τ hτ
  have hT : 0 < min T₀ (τ / 2) := lt_min hT₀ (half_pos hτ)
  refine ⟨_, hT, (min_le_right _ _).trans_lt (half_lt_self hτ), ρ, hρ, id, id, 𝔥, x₀, fun z _ => ⟨contDiffAt_id, rfl, rfl, fun u v => ?_⟩,
    continuousOn_id, nhdsWithin_le_nhds, ?_⟩
  · rw [fderiv_id]; rfl
  · rw [image_id]
    exact ⟨_, hT, ρ, hρ, subset_rfl, ⟨K.mono (cyl_mono (min_le_left _ _) fun j => by simp)⟩⟩

/-- `no_past_point`, with the bounds in other space coordinates. -/
theorem no_past_point_of_coord (hc : 0 < c) {x₀ : Fin n → ℝ} (h : KasnerUpToCoord 𝔥 x₀) (E : ExtChart (tslab n (Ioo 0 c)) 𝔥) (q : V n) :
    ¬ PastPoint E q x₀ := by
  intro hP
  obtain ⟨T, hT, hTc, ρ, hρ, Φ, Φ', 𝔥', x₀', hΦ, hΦ', hlim, hK⟩ := h c hc
  have hSM : cyl x₀ T ρ ⊆ tslab n (Ioo 0 c) := fun z hz => ⟨hz.1, hz.2.1.trans_lt hTc⟩
  obtain ⟨O, hO, hOo, hqO⟩ := mem_nhds_iff.1 (inter_mem (eventually_nhdsWithin_iff.1 (hP.time.eventually (gt_mem_nhds hT)))
    (E.isOpen_U.mem_nhds hP.mem))
  let G : Set (V n) := {z | ∀ j : Fin n, |z j.succ - x₀ j| < ρ}
  have hG : IsOpen G := by
    simp only [G, ofPred_forall]
    exact isOpen_iInter_of_finite fun j => isOpen_lt (by fun_prop) continuous_const
  have hWe : E.W ∩ O ∩ E.ψ ⁻¹' cyl x₀ T ρ = E.W ∩ O ∩ E.ψ ⁻¹' G := by
    ext z
    exact and_congr_right fun hz => ⟨fun h => h.2.2, fun h => ⟨(E.maps z hz.1).1, le_of_lt ((hO hz.2).1 hz.1), h⟩⟩
  have hcE : ContinuousOn E.ψ E.W := fun z hz => (E.smooth z hz).continuousAt.continuousWithinAt
  let E₁ : ExtChart (cyl x₀ T ρ) 𝔥 := E.restrict hSM hOo (fun z hz => (hO hz).2) (by
    rw [hWe]; exact (hcE.mono inter_subset_left).isOpen_inter_preimage (E.isOpen_W.inter hOo) hG)
  let E₂ : ExtChart (Φ '' cyl x₀ T ρ) 𝔥' :=
    { U := E₁.U, isOpen_U := E₁.isOpen_U, g := E₁.g, cont := E₁.cont, lorentz := E₁.lorentz
      W := E₁.W, isOpen_W := E₁.isOpen_W, W_sub := E₁.W_sub
      ψ := Φ ∘ E₁.ψ
      smooth := fun z hz => (hΦ _ (E₁.maps z hz)).1.comp z (E₁.smooth z hz)
      maps := fun z hz => mem_image_of_mem _ (E₁.maps z hz)
      inj := fun z hz z' hz' h => E₁.inj hz hz' (by
        have := congrArg Φ' h
        rwa [Function.comp, Function.comp, (hΦ _ (E₁.maps z hz)).2.1, (hΦ _ (E₁.maps z' hz')).2.1] at this)
      isometry := fun z hz u v => by
        obtain ⟨h1, _, _, h4⟩ := hΦ _ (E₁.maps z hz)
        rw [fderiv_comp z (h1.differentiableAt (by norm_num)) ((E₁.smooth z hz).differentiableAt (by norm_num))]
        exact (h4 _ _).trans (E₁.isometry z hz u v)
      closed := by
        rintro x z _ hx hl hz ⟨Q, hQ, rfl⟩ hlQ
        have h1 := (hΦ' (Φ Q) (mem_image_of_mem _ hQ)).tendsto.comp
          (tendsto_nhdsWithin_iff.2 ⟨hlQ, .of_forall fun k => mem_image_of_mem _ (E₁.maps _ (hx k))⟩)
        rw [(hΦ Q hQ).2.1] at h1
        exact E₁.closed x z Q hx hl hz hQ (h1.congr fun k => (hΦ _ (E₁.maps _ (hx k))).2.1) }
  have hsub : 𝓝[E₁.W] q ≤ 𝓝[E.W] q := nhdsWithin_mono _ fun z hz => hz.1.1
  refine no_past_point (M := Φ '' cyl x₀ T ρ) ?_ hK E₂ q ⟨hqO, fun h => hP.not_mem h.1.1, ?_, ?_⟩
  · rintro _ ⟨z, hz, rfl⟩; change 0 < Φ z 0; rw [(hΦ z hz).2.2.1]; exact hz.1
  · refine (hP.time.mono_left hsub).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with z hz using ((hΦ _ (E₁.maps z hz)).2.2.1).symm
  · refine mapClusterPt_iff_frequently.2 fun N hN => ?_
    obtain ⟨N', hN', hsubN⟩ := mem_nhdsWithin_iff_exists_mem_nhds_inter.1 (hlim hN)
    have hG0 : G ∈ 𝓝 (vc 0 x₀ : V n) := hG.mem_nhds fun j => by rw [vc_succ, sub_self, abs_zero]; exact hρ
    have h1 := frequently_nhdsWithin_iff.1 (mapClusterPt_iff_frequently.1 hP.accum _ (inter_mem hN' hG0))
    refine frequently_nhdsWithin_iff.2 ((h1.and_eventually (hOo.mem_nhds hqO)).mono fun z hz => ?_)
    have hzW : z ∈ E₁.W := by
      change z ∈ E.W ∩ O ∩ E.ψ ⁻¹' cyl x₀ T ρ
      rw [hWe]; exact ⟨⟨hz.1.2, hz.2⟩, hz.1.1.2⟩
    exact ⟨hsubN ⟨hz.1.1.1, E₁.maps z hzW⟩, hzW⟩

/-- **Theorem with local coordinates.** `𝔥` is periodic, `t` is a time function, and the speeds are integrable. Near each `x₀` there are
space coordinates in which the bounds `KasnerOn` hold. Then no point outside `I × Tⁿ` in a continuous extension is a limit of points
with `t → 0`. -/
theorem no_big_bang_point_torus_coord (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (K : IntSpeed 𝔥 c) (hK : ∀ x₀, KasnerUpToCoord 𝔥 x₀) (E : TorusChart P I 𝔥) {q : V n} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  intro hfr
  obtain ⟨F, R, H, ht⟩ := E.exists_corner hP hper hs hI0 hc hI K.loc hq hqW hfr
  obtain ⟨x₀, hx₀⟩ := H.axis_limit K le_rfl
  refine no_past_point_of_coord hc (hK x₀) F.toExtChart 0 ⟨H.zero_mem, H.not_mem, ht, ?_⟩
  refine MapClusterPt.of_comp (tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V n), ?_⟩) hx₀.mapClusterPt
  filter_upwards [Ioo_mem_nhdsGT (show 0 < R / 2 by linarith [H.R_pos])] with v hv using H.vert_mem hv.1 hv.2

end Flrw.Gen
