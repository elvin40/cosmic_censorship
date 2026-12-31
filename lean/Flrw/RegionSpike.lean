import Flrw.RegionSpeed

/-! # Exceptional angles with cone bounds in a wedge only

* `LowAt 𝔥 θ`: Kasner-like bounds on a strip of angles around `θ`.
* `WedgeAt 𝔥 θ`: bounds only in the wedge `|θ' - θ| < 4t`, for a metric with the same light cones as `𝔥`.
* `no_corner_of_wedge`: each angle has `LowAt`, or it has `WedgeAt` and is isolated. Then no chart has a boundary point at which the
  time tends to `0`.
* `no_big_bang_point_torus_wedge`: the same for the quotient.

At an exceptional angle the chart contains a point `X` with `θ(X) < θ₀ - 3t/2` and time `t`. Below `X` there is a boundary point
with an angle smaller than `θ₀`. This angle has `LowAt`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {𝔥 : Met 3} {T C c : ℝ}

/-- Kasner-like bounds on a strip of angles around `θ₁`. -/
def LowAt (𝔥 : Met 3) (θ₁ : ℝ) : Prop := ∃ T₁ > 0, ∃ ρ > 0, Nonempty (KasnerOn (strip θ₁ T₁ ρ) 𝔥)

/-- The wedge `0 < t ≤ T₁`, `|θ - θ₀| < 4t`. -/
def wedgeT (θ₀ T₁ : ℝ) : Set (V 3) := {z | 0 < z 0 ∧ z 0 ≤ T₁ ∧ |z 1 - θ₀| < 4 * z 0}

/-- Bounds in a wedge at `θ₀`, for a metric `𝔥₁` with the same light cones; the speed in `θ` is at most `1`. -/
def WedgeAt (𝔥 : Met 3) (θ₀ : ℝ) : Prop := ∃ T₁ > 0, ∃ 𝔥₁ : Met 3, (∀ z ∈ wedgeT θ₀ T₁, ∀ v, FutAt 𝔥₁ z v ↔ FutAt 𝔥 z v) ∧
  ∃ K : KasnerOn (wedgeT θ₀ T₁) 𝔥₁, K.C = 1 ∧ K.a 0 = 0

theorem tl_congr {n : ℕ} {S : Set (V n)} {𝔥 𝔥₁ : Met n} (h : ∀ z ∈ S, ∀ v, FutAt 𝔥₁ z v ↔ FutAt 𝔥 z v) {γ : ℝ → V n} {x y : V n} :
    TL 𝔥₁ S γ x y ↔ TL 𝔥 S γ x y := by
  constructor <;> intro H
  · exact ⟨H.cont, H.src, H.tgt, H.mem, H.pw,
      fun t ht => (H.right t ht).imp fun v hv => ⟨(h _ (H.mem t (Ico_subset_Icc_self ht)) v).1 hv.1, hv.2⟩,
      fun t ht => (H.left t ht).imp fun v hv => ⟨(h _ (H.mem t (Ioc_subset_Icc_self ht)) v).1 hv.1, hv.2⟩⟩
  · exact ⟨H.cont, H.src, H.tgt, H.mem, H.pw,
      fun t ht => (H.right t ht).imp fun v hv => ⟨(h _ (H.mem t (Ico_subset_Icc_self ht)) v).2 hv.1, hv.2⟩,
      fun t ht => (H.left t ht).imp fun v hv => ⟨(h _ (H.mem t (Ioc_subset_Icc_self ht)) v).2 hv.1, hv.2⟩⟩

/-- A smaller cube around the boundary point. -/
theorem SCorner.shrink {n : ℕ} {M : Set (V n)} {𝔥 : Met n} {F : OChart M 𝔥} {R r : ℝ} (H : SCorner F R) (hr : 0 < r) (hrR : r ≤ R) :
    ∃ F' : OChart M 𝔥, SCorner F' r ∧ F'.W = F.W ∩ Metric.ball 0 r ∧ F'.ψ = F.ψ := by
  have hsub : Metric.ball (0 : V n) r ⊆ F.U := by rw [H.U_eq]; exact Metric.ball_subset_ball hrR
  have hW : F.W ∩ Metric.ball 0 r ∩ F.ψ ⁻¹' M = F.W ∩ Metric.ball 0 r := inter_eq_left.2 fun z hz => F.maps z hz.1
  let F' : OChart M 𝔥 := { F.toExtChart.restrict subset_rfl Metric.isOpen_ball hsub
      (by rw [hW]; exact F.isOpen_W.inter Metric.isOpen_ball) with
    near := fun z hz => F.near z (hsub hz)
    orient := fun z hz => F.orient z hz.1.1 }
  have hW' : F'.W = F.W ∩ Metric.ball 0 r := hW
  refine ⟨F', ⟨⟨hr, rfl, H.zero, fun h => H.not_mem h.1.1, ?_⟩, fun γ x y hγ hx t ht => ?_⟩, hW', rfl⟩
  · rw [hW']
    exact mem_closure_iff_nhds.2 fun O hO => by
      obtain ⟨z, hz, hzW⟩ := mem_closure_iff_nhds.1 H.mem_cl _ (inter_mem hO (Metric.ball_mem_nhds 0 hr))
      exact ⟨z, hz.1, hzW, hz.2⟩
  · rw [hW'] at hx ⊢
    exact ⟨H.stay (hγ.mono (R := F.U) fun s hs => hsub (hγ.mem s hs)) hx.1 t ht, hγ.mem t ht⟩

/-- **A boundary point over an angle with `LowAt` is excluded.** The angle is the limit of `θ` on the vertical segment. -/
theorem no_low_point {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R : ℝ} (hc : 0 < c) (H : SCorner F R) {θ₁ : ℝ} (hlow : LowAt 𝔥 θ₁) {z : V 3}
    (hz : z ∈ F.U) (hzW : z ∉ F.W) {ρ : ℝ} (hρ : 0 < ρ) (hW : ∀ v, 0 < v → v ≤ ρ → z + v • (e0 : V 3) ∈ F.W)
    (hz0 : Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 0))
    (hz1 : Tendsto (fun v : ℝ => F.ψ (z + v • e0) 1) (𝓝[>] 0) (𝓝 θ₁)) : False := by
  obtain ⟨T₁, hT₁, ρ₁, hρ₁, ⟨K₂⟩⟩ := hlow
  have hS0 : tslab 3 (Ioo 0 c) ⊆ pos 3 := fun z hz => hz.1
  -- the vertical line is in the strip near its end
  have ev : ∀ᶠ v in 𝓝[>] (0 : ℝ), z + v • (e0 : V 3) ∈ F.W ∧ F.ψ (z + v • e0) ∈ strip θ₁ T₁ ρ₁ := by
    have h1 : ∀ᶠ v in 𝓝[>] (0 : ℝ), |F.ψ (z + v • e0) 1 - θ₁| < ρ₁ :=
      (hz1.sub_const θ₁).abs.eventually (gt_mem_nhds (by rw [sub_self, abs_zero]; exact hρ₁))
    filter_upwards [Ioo_mem_nhdsGT hρ, hz0.eventually (gt_mem_nhds hT₁), h1] with v a1 a2 a3
    have := hW v a1.1 a1.2.le
    exact ⟨this, (F.maps _ this).1, a2.le, a3⟩
  obtain ⟨ρ₂, hρ₂, hev⟩ := (mem_nhdsGT_iff_exists_Ioo_subset' (zero_lt_one (α := ℝ))).1 ev
  obtain ⟨Q, hQ⟩ := K₂.limit_past (fun z hz => hz.1) hρ₂ (f := fun v => F.ψ (z + v • e0)) fun s t h1 h2 h3 => by
    have m1 := (hev ⟨h1, h2.trans h3⟩).1
    have m2 := (hev ⟨h1.trans h2, h3⟩).1
    have e : z + t • (e0 : V 3) - (z + s • e0) = (t - s) • e0 := by module
    have hst : 0 < t - s := sub_pos.2 h2
    have hs := H.seg_tl (F.W_sub m1) (F.W_sub m2) (by rw [e, smul_e0_zero]; exact hst) (by
      rw [e, smul_e0_zero, sdot_e0, mul_zero]; exact pow_pos hst 2)
    refine ⟨_, (OChart.push (hs.mono (H.stay hs m1))).mono fun u hu => ?_⟩
    have e2 : z + s • (e0 : V 3) + u • (z + t • (e0 : V 3) - (z + s • e0)) = z + (s + u * (t - s)) • e0 := by module
    change F.ψ (z + s • (e0 : V 3) + u • (z + t • (e0 : V 3) - (z + s • e0))) ∈ _
    rw [e2]
    exact (hev ⟨by nlinarith [hu.1], by nlinarith [hu.2]⟩).2
  have hQ0 : Q 0 = 0 := tendsto_nhds_unique (tendsto_pi_nhds.1 hQ 0) hz0
  have hQ1 : Q 1 = θ₁ := tendsto_nhds_unique (tendsto_pi_nhds.1 hQ 1) hz1
  have eQ := vc_eta Q
  rw [hQ0] at eQ
  have hup : Tendsto (fun v : ℝ => z + v • (e0 : V 3)) (𝓝[>] 0) (𝓝[F.W] z) :=
    tendsto_nhdsWithin_iff.2 ⟨tendsto_up z, ev.mono fun v hv => hv.1⟩
  have hnear : KasnerNear (tslab 3 (Ioo 0 c)) 𝔥 fun j => Q j.succ := by
    refine ⟨min T₁ (c / 2), lt_min hT₁ (by linarith), ρ₁, hρ₁,
      fun y hy => ⟨hy.1, (hy.2.1.trans (min_le_right _ _)).trans_lt (by linarith)⟩, ⟨K₂.mono fun y hy => ?_⟩⟩
    have h1 : |y 1 - Q 1| < ρ₁ := hy.2.2 0
    exact ⟨hy.1, hy.2.1.trans (min_le_left _ _), hQ1 ▸ h1⟩
  refine no_past_point hS0 hnear F.toExtChart z
    ⟨hz, hzW, ?_, ?_⟩
  · -- the time tends to `0` at `z`
    rw [tendsto_iff_seq_tendsto]
    intro y hy
    obtain ⟨hy1, hy2⟩ := tendsto_nhdsWithin_iff.1 hy
    obtain ⟨N, hN⟩ := eventually_atTop.1 hy2
    rw [← tendsto_add_atTop_iff_nat N]
    refine tendsto_order.2 ⟨fun a ha => .of_forall fun k => ha.trans (F.maps _ (hN _ (Nat.le_add_left _ _))).1, fun a ha => ?_⟩
    obtain ⟨w, hw, hw'⟩ := ((hz0.eventually (gt_mem_nhds ha)).and ev).exists
    obtain ⟨w', hw1, hw2⟩ := ((hz0.eventually (gt_mem_nhds ha)).and (Ioo_mem_nhdsGT hρ)).exists
    refine (H.near_step (x := fun k => y (k + N)) (fun k => hN _ (Nat.le_add_left _ _))
      (hy1.comp (tendsto_add_atTop_nat N)) hw2.1 (F.W_sub (hW w' hw2.1 hw2.2.le))).mono fun k hk => ?_
    exact (SCorner.push_rel hk.2).time_lt.trans hw1
  · rw [eQ]
    exact MapClusterPt.of_comp hup hQ.mapClusterPt

/-- **No boundary point with `t → 0` in a chart.** See the text at the top. -/
theorem no_corner_of_wedge (K : SpeedBd 𝔥 T C) (hcT : c ≤ T) (hc : 0 < c)
    (hang : ∀ θ, LowAt 𝔥 θ ∨ WedgeAt 𝔥 θ ∧ ∀ᶠ θ' in 𝓝[≠] θ, LowAt 𝔥 θ') {F₀ : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R₀ : ℝ}
    (H₀ : SCorner F₀ R₀) (ht₀ : Tendsto (fun z => F₀.ψ z 0) (𝓝[F₀.W] 0) (𝓝 0)) : False := by
  have hR₀ := H₀.R_pos
  -- the angle of the boundary point
  obtain ⟨θ₀, a1, a2, a3⟩ := H₀.bottom_speed K hcT H₀.zero_mem H₀.not_mem (ρ := R₀ / 4) (by linarith) fun v h1 h2 => by
    rw [zero_add]; exact H₀.vert_mem h1 (by linarith)
  rcases hang θ₀ with h | ⟨⟨T₁, hT₁, 𝔥₁, hcong, K₁, hK1, hK2⟩, hiso⟩
  · exact no_low_point hc H₀ h H₀.zero_mem H₀.not_mem (ρ := R₀ / 4) (by linarith) (fun v h1 h2 => by
      rw [zero_add]; exact H₀.vert_mem h1 (by linarith)) a1 a2
  -- a smaller time, and a smaller chart
  have hid : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have e2 : ∀ᶠ t in 𝓝[>] (0 : ℝ), K₁.B * t ^ K₁.e < 1 / 2 := by
    have := (hid.rpow_const (p := K₁.e) (Or.inr K₁.e_pos.le)).const_mul K₁.B
    rw [Real.zero_rpow K₁.e_pos.ne', mul_zero] at this
    exact this.eventually (gt_mem_nhds (by norm_num))
  obtain ⟨T₂, hs2, hT₂'⟩ := (e2.and (Ioo_mem_nhdsGT (lt_min hT₁ hc))).exists
  have hT₂ : 0 < T₂ ∧ T₂ < T₁ := ⟨hT₂'.1, hT₂'.2.trans_le (min_le_left _ _)⟩
  have hT₂c : T₂ < c := hT₂'.2.trans_le (min_le_right _ _)
  have hsub : wedgeT θ₀ T₂ ⊆ wedgeT θ₀ T₁ := fun z hz => ⟨hz.1, hz.2.1.trans hT₂.2.le, hz.2.2⟩
  let K₂ : KasnerOn (wedgeT θ₀ T₂) 𝔥₁ := K₁.mono hsub
  obtain ⟨O, hO, hOo, h0O⟩ := mem_nhds_iff.1 (eventually_nhdsWithin_iff.1 (ht₀.eventually (gt_mem_nhds hT₂.1)))
  obtain ⟨r', hr', hrO⟩ := Metric.isOpen_iff.1 hOo 0 h0O
  obtain ⟨F, H, hFW, hFψ⟩ := H₀.shrink (lt_min hr' hR₀) (min_le_right r' R₀)
  set R := min r' R₀ with hR
  have hR0 := H.R_pos
  have hB : ∀ z ∈ F.W, F.ψ z 0 ≤ T₂ := fun z hz => by
    rw [hFW] at hz; rw [hFψ]
    exact le_of_lt (hO (hrO (Metric.ball_subset_ball (min_le_left _ _) hz.2)) hz.1)
  have hW : ∀ v, 0 < v → v ≤ R / 4 → 0 + v • (e0 : V 3) ∈ F.W := fun v h1 h2 => by
    rw [zero_add]; exact H.vert_mem h1 (by linarith)
  have hRR : R / 4 ≤ R₀ / 4 := by linarith [min_le_right r' R₀]
  have hM : ∀ {z : V 3}, z ∈ F.W → 0 < F.ψ z 0 := fun hz => (F.maps _ hz).1
  have a1' : Tendsto (fun v : ℝ => F.ψ (0 + v • e0) 0) (𝓝[>] 0) (𝓝 0) := by rw [hFψ]; exact a1
  have a2' : Tendsto (fun v : ℝ => F.ψ (0 + v • e0) 1) (𝓝[>] 0) (𝓝 θ₀) := by rw [hFψ]; exact a2
  have a3' : ∀ v, 0 < v → v ≤ R / 4 → |F.ψ (0 + v • e0) 1 - θ₀| ≤ F.ψ (0 + v • e0) 0 := fun v h1 h2 => by
    rw [hFψ]; exact a3 v h1 (h2.trans hRR)
  have hSS : ∀ v, 0 < v → v ≤ R / 4 → F.ψ (0 + v • e0) ∈ wedgeT θ₀ T₂ := fun v h1 h2 =>
    ⟨hM (hW v h1 h2), hB _ (hW v h1 h2), (a3' v h1 h2).trans_lt (by linarith [hM (hW v h1 h2)])⟩
  have hcg : ∀ {γ : ℝ → V 3} {x y : V 3}, TL 𝔥₁ (wedgeT θ₀ T₂) γ x y ↔ TL 𝔥 (wedgeT θ₀ T₂) γ x y :=
    tl_congr fun z hz => hcong z (hsub hz)
  have hpos : wedgeT θ₀ T₂ ⊆ pos 3 := fun z hz => hz.1
  have hR4 : 0 < R / 4 := by linarith
  have hrel : ∀ {s t : ℝ}, 0 < s → s < t → t ≤ R / 4 → Rel 𝔥₁ (wedgeT θ₀ T₂) (F.ψ (0 + s • e0)) (F.ψ (0 + t • e0)) := fun a b d => by
    obtain ⟨β, hβ, _⟩ := Reg.line_param H hcg hW hSS a b d; exact ⟨β, hβ⟩
  obtain ⟨L, hL⟩ := K₂.limit_past hpos hR4 (f := fun v => F.ψ (0 + v • e0)) fun s t h1 h2 h3 => hrel h1 h2 h3.le
  have hL0 : L 0 = 0 := tendsto_nhds_unique (tendsto_pi_nhds.1 hL 0) a1'
  have hL1 : L 1 = θ₀ := tendsto_nhds_unique (tendsto_pi_nhds.1 hL 1) a2'
  let x₀ : Fin 3 → ℝ := fun j => L j.succ
  have hx0 : x₀ 0 = θ₀ := hL1
  have hLx : L = vc 0 x₀ := by have := vc_eta L; rw [hL0] at this; exact this.symm
  have hrad : ∀ t, K₂.rad 0 t = t := fun t => by
    change K₁.C * ctime (K₁.a 0) t = t
    rw [hK1, hK2, ctime]; simp
  have room : Reg.Room K₂ x₀ T₂ (tslab 3 (Ioo 0 c)) 𝔥 :=
    { pos := hpos
      sub := fun z hz => ⟨hz.1, hz.2.1.trans_lt hT₂c⟩
      Mpos := fun z hz => hz.1
      fill := fun z h0 h1 ho => ⟨h0, h1, by
        have h2 := ho 0
        rw [hrad, hx0] at h2
        have h2 : |z 1 - θ₀| ≤ z 0 := h2
        linarith⟩
      le := fun z hz => hz.2.1
      small := fun z hz => by
        have h1 := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (le_of_lt hz.1) hz.2.1 K₁.e_pos.le) K₁.B_nonneg
        change K₁.B * z 0 ^ K₁.e ≤ 1 / 2
        linarith
      cong := hcg }
  have L₀ : Reg.Line F K₂ x₀ T₂ 0 (R / 4) := by
    refine ⟨hR4, hW, fun v h1 h2 j => ?_, fun v h1 h2 => hB _ (hW v h1 h2), hLx ▸ hL⟩
    refine le_of_tendsto ((tendsto_pi_nhds.1 hL j.succ).const_sub _).abs ?_
    filter_upwards [Ioo_mem_nhdsGT h1] with s hs
    obtain ⟨γ, hγ⟩ := hrel hs.1 hs.2 h2
    linarith [K₂.dx_le hpos hγ j, K₂.rad_nonneg j (hM (hW s hs.1 (hs.2.le.trans h2))).le]
  -- capture of a point `X` to the left of the wedge of the possible angles
  have hδ : 0 < R / 8 := by linarith
  have hcap := Reg.capture_wedge H room hrad (fun z h0 h1 h2 => ⟨h0, h1, by rwa [hx0] at h2⟩) (fun hγ => K.dtheta hcT hγ) hB L₀ hδ
    (by linarith)
  obtain ⟨ε, hε, hlow⟩ := Metric.mem_nhdsWithin_iff.1 hiso
  obtain ⟨v, hcap, hvε, hv⟩ := (hcap.and ((a1'.eventually (gt_mem_nhds (show 0 < ε / 5 by linarith))).and (Ioo_mem_nhdsGT hR4))).exists
  have hb := a3' v hv.1 hv.2.le
  have ht0 := hM (hW v hv.1 hv.2.le)
  rw [zero_add] at hvε hb ht0
  set t := F.ψ (v • e0) 0 with ht
  obtain ⟨X, ⟨hXW, hXb⟩, hX⟩ := hcap (-(5 / 2 * t)) (by rw [abs_neg, abs_of_pos (by linarith)])
  have X0 : F.ψ X 0 = t := by rw [hX]; simp [t]
  have X1 : F.ψ X 1 = F.ψ (v • e0) 1 - 5 / 2 * t := by rw [hX, Pi.add_apply, Pi.single_eq_same]; ring
  -- the boundary point below `X`
  set y : V 3 := X + (-(X 0)) • (e0 : V 3) with hy
  have hy0 : y 0 = 0 := by rw [hy, up_zero]; ring
  have hXy : X = y + X 0 • (e0 : V 3) := by rw [hy]; module
  have hys : sdot y y ≤ (R / 8) ^ 2 := by rw [hy, up_sdot]; exact hXb.1.le
  obtain ⟨f, f1, f2, f3, f4⟩ := H.vert_exists hδ (by linarith) hy0 hys
  have hzU : y + f • (e0 : V 3) ∈ F.U := H.mem_U ((cbox_norm hδ.le
    ⟨by rw [up_sdot]; exact hys, by rw [up_zero, hy0, zero_add]; exact abs_le.2 ⟨f1, f2.le⟩⟩).trans_lt (by linarith))
  have es : ∀ w : ℝ, y + f • (e0 : V 3) + w • e0 = y + (f + w) • e0 := fun w => by module
  have hρ : 0 < 2 * (R / 8) - f := by linarith
  have hzW : ∀ w, 0 < w → w ≤ 2 * (R / 8) - f → y + f • (e0 : V 3) + w • e0 ∈ F.W := fun w h1 h2 => by
    rw [es]; exact f4 _ (by linarith) (by linarith)
  obtain ⟨Θ, g1, g2, g3⟩ := H.bottom_speed K hcT hzU f3 hρ hzW
  have hXb0 := abs_lt.1 hXb.2
  have hfX : f < X 0 := by
    by_contra h
    rcases (not_lt.1 h).eq_or_lt with h1 | h1
    · exact f3 (by rw [← h1, ← hXy]; exact hXW)
    · obtain ⟨γ, hγ⟩ := H.step_up (z := y) (s := X 0) (t := f) (by rw [← hXy]; exact hXW) hzU h1
      exact f3 (hγ.tgt ▸ hγ.mem 1 (by simp))
  have hXΘ := g3 (X 0 - f) (by linarith) (by linarith [hXb0.2])
  rw [es, add_sub_cancel, ← hXy, X0, X1] at hXΘ
  have b1 := abs_le.1 hXΘ
  have b2 := abs_le.1 hb
  have hΘlt : Θ < θ₀ := by linarith [b1.1, b2.2]
  refine no_low_point hc H (hlow ⟨?_, ne_of_lt hΘlt⟩) hzU f3 hρ hzW g1 g2
  rw [Metric.mem_ball, Real.dist_eq, abs_lt]
  constructor <;> linarith [b1.2, b2.1]

/-- **Torus form.** `𝔥` is periodic, `t` is a time function, the speeds are at most `C/t`, and each angle has `LowAt`, or has
`WedgeAt` and is isolated. Then no continuous extension of `(0,∞) × T³` contains a limit of points with `t → 0`. -/
theorem no_big_bang_point_torus_wedge (K : SpeedBd 𝔥 T C) (hT : 0 < T)
    (hang : ∀ θ, LowAt 𝔥 θ ∨ WedgeAt 𝔥 θ ∧ ∀ᶠ θ' in 𝓝[≠] θ, LowAt 𝔥 θ') {Λ : Fin 3 → ℝ} (hΛ : ∀ j, 0 < Λ j)
    (hper : ∀ k z, 𝔥 (z + lat Λ k) = 𝔥 z) (hs : ∀ z ∈ tslab 3 (Ioi 0), ∀ w : V 3, w 0 = 0 → 0 ≤ 𝔥 z w w)
    (E : TorusChart Λ (Ioi 0) 𝔥) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  intro hfr
  obtain ⟨E', δ, hδ, h0U, h0W, ht, hax⟩ := E.exists_lifted hΛ hper hs subset_rfl hT (c := T) (fun t ht => ht.1) hq hqW hfr
  -- a neighborhood in which the time is small
  have hin := eventually_nhdsWithin_iff.1 (ht.eventually (gt_mem_nhds (half_pos hT)))
  obtain ⟨O, hO, hOo, h0O⟩ := mem_nhds_iff.1 (inter_mem hin (E'.isOpen_U.mem_nhds h0U))
  have hWe : E'.W ∩ O ∩ E'.ψ ⁻¹' tslab 3 (Ioo 0 T) = E'.W ∩ O := inter_eq_left.2 fun z hz => E'.maps z hz.1
  let E₂ : ExtChart (tslab 3 (Ioo 0 T)) 𝔥 := E'.restrict subset_rfl hOo (fun z hz => (hO hz).2)
    (by rw [hWe]; exact E'.isOpen_W.inter hOo)
  have hnh : 𝓝[E₂.W] (0 : V 3) = 𝓝[E'.W] 0 := by
    rw [show E₂.W = E'.W ∩ O from hWe, nhdsWithin_inter_of_mem' (mem_nhdsWithin_of_mem_nhds (hOo.mem_nhds h0O))]
  have hne : (𝓝[E₂.W] (0 : V 3)).NeBot := by
    rw [hnh]
    have : Tendsto (fun v : ℝ => v • (e0 : V 3)) (𝓝[>] 0) (𝓝[E'.W] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V 3), ?_⟩
      filter_upwards [Ioo_mem_nhdsGT hδ] with v hv using (hax v hv).1
    exact this.neBot
  obtain ⟨F, R, Φ, hcor, hΦ, hψ, hΦW, _⟩ := E₂.exists_corner (fun z (hz : z 0 ∈ Ioo 0 T) => hs z hz.1) (q := 0) h0O (fun h => h0W h.1.1)
    (P := univ) (Frequently.of_forall fun _ => mem_univ _)
  have hB : ∀ X ∈ F.W, F.ψ X 0 ≤ T / 2 := fun X hX => by
    have := hΦW X hX
    rw [hψ]; exact le_of_lt ((hO this.1.2).1 this.1.1)
  have hstay : F.Stay := stay_of_speed K le_rfl (by linarith) hB
  exact no_corner_of_wedge K le_rfl hT hang { hcor with stay := hstay }
    (((ht.comp (hnh ▸ hΦ))).congr fun X => by rw [hψ]; rfl)

end Flrw.Gen
