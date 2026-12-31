import Flrw.PerturbedUnique

/-! # The chart contains a neighborhood of a big bang point: metrics with Kasner-like bounds

* `Apex`: the situation at a boundary point over `x₀`, with constants chosen small.
* `Apex.end_unique`: two boundary points of the chart with the same end `(0,x₀)` are equal.
* `Apex.capture`: for all small `s` and `0 ≤ l ≤ η`, the point `ψ(s e₀) + l ∂ⱼ` is in the chart near `0`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

open KasnerOn (slide)

variable {n : ℕ} {𝔥 : Met n} {x₀ : Fin n → ℝ} {T ρ : ℝ}

/-- A boundary point over `x₀`, in an oriented chart. The last three fields hold after a restriction to a small
neighborhood. -/
structure Apex (F : OChart (cyl x₀ T ρ) 𝔥) (R : ℝ) (K : KasnerOn (cyl x₀ T ρ) 𝔥) : Prop extends SCorner F R where
  /-- The Kasner coordinates converge to `(0,x₀)` at the boundary point. -/
  lim : Tendsto F.ψ (𝓝[F.W] 0) (𝓝 (vc 0 x₀))
  ρ_pos : 0 < ρ
  /-- The chart does not reach the side of the cylinder. -/
  inner : ∀ z ∈ F.W, ∀ j : Fin n, |F.ψ z j.succ - x₀ j| ≤ ρ / 2
  room : ∀ j, K.rad j T ≤ ρ / 2
  small : ∀ z ∈ cyl x₀ T ρ, K.B * z 0 ^ K.e ≤ 1 / 2

theorem exists_box_of_nhds {P : V n} {O : Set (V n)} (h : O ∈ 𝓝 P) : ∃ η > 0, ∀ E : V n, (∀ i, |E i - P i| < η) → E ∈ O := by
  obtain ⟨η, hη, h1⟩ := Metric.mem_nhds_iff.1 h
  exact ⟨η, hη, fun E hE => h1 ((dist_pi_lt_iff hη).2 hE)⟩

namespace Apex

variable {F : OChart (cyl x₀ T ρ) 𝔥} {R : ℝ} {K : KasnerOn (cyl x₀ T ρ) 𝔥} (H : Apex F R K)
include H

theorem line_rel {z : V n} {r : ℝ} (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) {s t : ℝ} (hs : 0 < s) (hst : s < t)
    (ht : t ≤ r) : Rel F.g F.W (z + s • e0) (z + t • e0) :=
  H.step_up (hW s hs (hst.le.trans ht)) (F.W_sub (hW t (hs.trans hst) ht)) hst

/-- Points on a line with end `(0,x₀)` are at most one horizon radius from `x₀`. -/
theorem line_over {z : V n} {r : ℝ} (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W)
    (hz : Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))) {v : ℝ} (hv : 0 < v) (hvr : v ≤ r) :
    K.Over (F.ψ (z + v • e0)) := fun j => by
  refine le_of_tendsto ((tendsto_pi_nhds.1 hz j.succ).const_sub _).abs ?_
  filter_upwards [Ioo_mem_nhdsGT hv] with s hs
  obtain ⟨γ, hγ⟩ := SCorner.push_rel (H.line_rel hW hs.1 hs.2 hvr)
  linarith [K.dx_le (cyl_sub_pos _ _ _) hγ j,
    K.rad_nonneg j (le_of_lt (F.maps _ (hW s hs.1 (hs.2.le.trans hvr))).1)]

/-- On the vertical line above each boundary point of the chart the time tends to `0`. -/
theorem vert_lim {z : V n} (hz : z ∈ F.U) (hzW : z ∉ F.W) {r : ℝ} (hr : 0 < r)
    (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) :
    ∃ x₁ : Fin n → ℝ, Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₁)) := by
  obtain ⟨L, hL⟩ := K.limit_past (cyl_sub_pos _ _ _) hr (f := fun v => F.ψ (z + v • e0)) fun s t h1 h2 h3 =>
    SCorner.push_rel (H.line_rel hW h1 h2 h3.le)
  have hev : ∀ᶠ v in 𝓝[>] (0 : ℝ), z + v • (e0 : V n) ∈ F.W := by
    filter_upwards [Ioo_mem_nhdsGT hr] with v hv using hW v hv.1 hv.2.le
  have hL0 : L 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hzW ?_) (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
    · have hLS : L ∈ cyl x₀ T ρ := by
        refine ⟨h, le_of_tendsto (tendsto_pi_nhds.1 hL 0) (hev.mono fun v hv => (F.maps _ hv).2.1), fun j => ?_⟩
        have := le_of_tendsto ((tendsto_pi_nhds.1 hL j.succ).sub_const (x₀ j)).abs (hev.mono fun v hv => H.inner _ hv j)
        linarith [H.ρ_pos]
      obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hr
      have hu1 : Tendsto u atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
      exact F.closed (fun k => z + u k • e0) z L (fun k => hW _ (hu k).1 (hu k).2.le) ((tendsto_up z).comp hu1) hz hLS
        (hL.comp hu1)
    · exact hev.mono fun v hv => (F.maps _ hv).1.le
  have e := vc_eta L
  rw [hL0] at e
  exact ⟨fun i => L i.succ, by rwa [e]⟩

/-- A limit in the chart of points with images tending to `(0,x₀)` is a boundary point with end `(0,x₀)`. -/
theorem cluster {x : ℕ → V n} {z : V n} (hx : ∀ k, x k ∈ F.W) (hxz : Tendsto x atTop (𝓝 z)) (hz : z ∈ F.U)
    (hψ : Tendsto (fun k => F.ψ (x k)) atTop (𝓝 (vc 0 x₀))) {r : ℝ} (hr : 0 < r)
    (hU : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.U) :
    (∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) ∧
      Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀)) := by
  have hzW : z ∉ F.W := fun h => by
    have h1 := tendsto_nhds_unique hψ ((F.smooth z h).continuousAt.tendsto.comp hxz)
    have h2 : 0 < F.ψ z 0 := (F.maps z h).1
    rw [← h1] at h2; exact lt_irrefl _ h2
  have key := fun v (hv : 0 < v) (hvr : v ≤ r) => H.near_step hx hxz hv (hU v hv hvr)
  have hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W := fun v hv hvr => (key v hv hvr).exists.elim fun _ h => h.1
  refine ⟨hW, ?_⟩
  obtain ⟨x₁, h1⟩ := H.vert_lim hz hzW hr hW
  have e : x₁ = x₀ := by
    funext j
    have h2 : ∀ᶠ v in 𝓝[>] (0 : ℝ), |F.ψ (z + v • e0) j.succ - x₀ j| ≤ K.rad j (F.ψ (z + v • e0) 0) := by
      filter_upwards [Ioo_mem_nhdsGT hr] with v hv
      refine le_of_tendsto ((tendsto_pi_nhds.1 hψ j.succ).const_sub _).abs
        ((key v hv.1 hv.2.le).mono fun k h => ?_)
      obtain ⟨γ, hγ⟩ := SCorner.push_rel h.2
      linarith [K.dx_le (cyl_sub_pos _ _ _) hγ j, K.rad_nonneg j (F.maps _ (hx k)).1.le]
    have h3 := le_of_tendsto_of_tendsto ((tendsto_pi_nhds.1 h1 j.succ).sub_const (x₀ j)).abs
      (K.rad_tendsto j (tendsto_pi_nhds.1 h1 0)) h2
    exact sub_eq_zero.1 (abs_eq_zero.1 (le_antisymm h3 (abs_nonneg _)))
  rwa [e] at h1

theorem axis_mem {v : ℝ} (hv : 0 < v) (hvR : v ≤ R / 4) : 0 + v • (e0 : V n) ∈ F.W := by
  rw [zero_add]; exact H.vert_mem hv (by linarith [H.R_pos])

theorem axis_lim : Tendsto (fun v : ℝ => F.ψ (0 + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀)) := by
  refine H.lim.comp (tendsto_nhdsWithin_iff.2 ⟨tendsto_up 0, ?_⟩)
  filter_upwards [Ioo_mem_nhdsGT (show 0 < R / 4 by linarith [H.R_pos])] with v hv using H.axis_mem hv.1 hv.2.le

omit H in
/-- A chart curve, in the coordinates of `S`, parametrized by an affine function of the time. -/
theorem param {x y : V n} (h : Rel F.g F.W x y) : ∃ β, TL 𝔥 (cyl x₀ T ρ) β (F.ψ x) (F.ψ y) ∧
    (∀ t ∈ Icc (0 : ℝ) 1, β t 0 = F.ψ x 0 + (F.ψ y 0 - F.ψ x 0) * t) ∧ ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ F.ψ '' F.W := by
  obtain ⟨γ, hγ⟩ := h
  obtain ⟨β, h1, h2, h3, _⟩ := (OChart.push hγ).reparam
  refine ⟨β, h1, h2, fun t ht => ?_⟩
  obtain ⟨s, hs, e⟩ := h3 t ht
  rw [← e]; exact mem_image_of_mem _ (hγ.mem s hs)

set_option maxHeartbeats 800000 in
/-- **Boundary points with the same end are equal.** -/
theorem end_unique {z : V n} {r₀ : ℝ} (hr₀ : 0 < r₀) (hW : ∀ v, 0 < v → v ≤ r₀ → z + v • (e0 : V n) ∈ F.W)
    (hz : Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))) : z = 0 := by
  have hR := H.R_pos
  have hB := K.B_nonneg
  have hpow : ∀ {f : ℝ → ℝ}, Tendsto f (𝓝[>] 0) (𝓝 0) → Tendsto (fun v => 4 * (K.B * f v ^ K.e)) (𝓝[>] 0) (𝓝 0) := fun hf => by
    have := ((hf.rpow_const (p := K.e) (Or.inr K.e_pos.le)).const_mul K.B).const_mul 4
    rwa [Real.zero_rpow K.e_pos.ne', mul_zero, mul_zero] at this
  have key : ∀ r ∈ Ioo 0 (R / 20), ‖z‖ ≤ 10 * r := by
    intro r hr
    have hU : Metric.closedBall (0 : V n) (10 * r) ⊆ F.U := by
      rw [H.U_eq]; exact Metric.closedBall_subset_ball (by linarith [hr.2])
    have hrW := H.axis_mem (half_pos hr.1) (by linarith [hr.1, hr.2])
    set p : V n := 0 + (r / 2) • (e0 : V n) with hp
    have hpn : ‖p‖ < 2 * r := by
      rw [hp, zero_add]; exact (Corner.norm_e0 (half_pos hr.1).le).trans_lt (by linarith [hr.1])
    obtain ⟨η, hη, hP⟩ := exists_box_of_nhds (O := {E | ‖F.χ E‖ < 2 * r}) (P := F.ψ p)
      ((ExtChart.χ_good hrW).2.1.continuousAt.norm.eventually (gt_mem_nhds (by beta_reduce; rw [ExtChart.χ_ψ hrW]; exact hpn)))
    refine le_of_tendsto (tendsto_up z).norm ?_
    have hz0 : Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 0) := tendsto_pi_nhds.1 hz 0
    have hq := hpow hz0
    have ev1 : ∀ᶠ v in 𝓝[>] (0 : ℝ), ∀ j : Fin n, 2 * K.rad j (F.ψ (z + v • e0) 0) +
        4 * (K.B * F.ψ (z + v • e0) 0 ^ K.e) * K.rad j (F.ψ p 0) < η := eventually_all.2 fun j => by
      have := ((K.rad_tendsto j hz0).const_mul 2).add (hq.mul_const (K.rad j (F.ψ p 0)))
      rw [mul_zero, zero_mul, add_zero] at this
      exact this.eventually (gt_mem_nhds hη)
    filter_upwards [ev1, hq.eventually (gt_mem_nhds one_pos), hz0.eventually (gt_mem_nhds (F.maps _ hrW).1),
      Ioo_mem_nhdsGT hr₀] with v c1 c2 c3 hv
    have hvW := hW v hv.1 hv.2.le
    by_contra hcon
    rw [not_le] at hcon
    obtain ⟨η', hη', hY⟩ := exists_box_of_nhds (O := {E | 10 * r < ‖F.χ E‖}) (P := F.ψ (z + v • e0))
      ((ExtChart.χ_good hvW).2.1.continuousAt.norm.eventually (lt_mem_nhds (by beta_reduce; rw [ExtChart.χ_ψ hvW]; exact hcon)))
    set Y₁ := F.ψ (z + v • e0) with hY₁
    have hY10 : 0 < Y₁ 0 := (F.maps _ hvW).1
    have ha0 : Tendsto (fun s : ℝ => F.ψ (0 + s • e0) 0) (𝓝[>] 0) (𝓝 0) := tendsto_pi_nhds.1 H.axis_lim 0
    have hq' := hpow ha0
    have ev2 : ∀ᶠ s in 𝓝[>] (0 : ℝ), ∀ j : Fin n, 2 * K.rad j (F.ψ (0 + s • e0) 0) +
        4 * (K.B * F.ψ (0 + s • e0) 0 ^ K.e) * K.rad j (Y₁ 0) < η' := eventually_all.2 fun j => by
      have := ((K.rad_tendsto j ha0).const_mul 2).add (hq'.mul_const (K.rad j (Y₁ 0)))
      rw [mul_zero, zero_mul, add_zero] at this
      exact this.eventually (gt_mem_nhds hη')
    obtain ⟨s, d1, d2, hs⟩ := (ev2.and ((ha0.eventually (gt_mem_nhds hY10)).and (Ioo_mem_nhdsGT (half_pos hr.1)))).exists
    have hsR : s ≤ R / 4 := by linarith [hs.2, hr.2]
    have hsW := H.axis_mem hs.1 hsR
    set A := F.ψ (0 + s • e0) with hAdef
    have hA0 : 0 < A 0 := (F.maps _ hsW).1
    -- the point of the second line with the same time
    obtain ⟨w₁, g1, g2⟩ := ((hz0.eventually (gt_mem_nhds hA0)).and (Ioo_mem_nhdsGT hv.1)).exists
    have hc : ContinuousOn (fun w : ℝ => F.ψ (z + w • e0) 0) (Icc w₁ v) :=
      (continuous_apply (0 : Fin (n + 1))).comp_continuousOn (F.contOn_ψ.comp (by fun_prop) fun w hw =>
        hW w (g2.1.trans_le hw.1) (hw.2.trans hv.2.le))
    obtain ⟨w, hw, ew⟩ := intermediate_value_Icc g2.2.le hc ⟨g1.le, d2.le⟩
    have ew : F.ψ (z + w • e0) 0 = A 0 := ew
    have hwv : w < v := lt_of_le_of_ne hw.2 fun h => by rw [h] at ew; exact d2.ne ew.symm
    have hw0 := g2.1.trans_le hw.1
    obtain ⟨βX, hX, tX, hXW⟩ := param (H.line_rel (z := 0) (r := R / 4) (fun v a b => H.axis_mem a b) hs.1 hs.2
      (by linarith [hr.1, hr.2]))
    obtain ⟨βY, hY', tY, _⟩ := param (H.line_rel hW hw0 hwv hv.2.le)
    have oA : K.Over A := H.line_over (z := 0) (fun v a b => H.axis_mem a b) H.axis_lim hs.1 hsR
    have oY : K.Over (F.ψ (z + w • e0)) := H.line_over hW hz hw0 (hwv.le.trans hv.2.le)
    have hsn : ‖F.χ A‖ ≤ 2 * r := by
      rw [ExtChart.χ_ψ hsW, zero_add]; exact (Corner.norm_e0 hs.1.le).trans (by linarith [hs.2, hr.1])
    have main := (bridge K H.room H.ρ_pos H.small hU hX tX hY' tY ew c3 oA oY hXW c2 hsn fun E hE => by
      refine le_of_lt (hP E fun i => ?_)
      refine (hE i).trans_lt ?_
      exact Fin.cases hη (fun j => c1 j) i).2
    refine absurd main (not_le.2 (hY _ fun i => ?_))
    refine Fin.cases (by change |Y₁ 0 - Y₁ 0| < η'; rw [sub_self, abs_zero]; exact hη') (fun j => ?_) i
    refine lt_of_le_of_lt ?_ (d1 j)
    -- the slid point is close to `Y₁`
    set Y₀ := F.ψ (z + w • e0)
    have b0 : ∀ j : Fin n, |A j.succ - Y₀ j.succ| ≤ 2 * K.rad j (Y₀ 0) := fun j => by
      have b1 := oA j; have b2 := oY j
      rw [ew] at b2; rw [ew]
      have := abs_sub_le (A j.succ) (x₀ j) (Y₀ j.succ)
      rw [abs_sub_comm (x₀ j)] at this; linarith
    have hY00 : 0 < Y₀ 0 := by rw [ew]; exact hA0
    have b3 := K.off_le hY00 b0
    have b4 := K.off_nonneg (x := A) hY00
    have b5 := K.dx_le (cyl_sub_pos _ _ _) hY' j
    have b6 := K.rad_nonneg j hY00.le
    have e : slide A Y₀ (K.off A Y₀) Y₁ j.succ - Y₁ j.succ = (A j.succ - Y₀ j.succ) - K.off A Y₀ * (Y₁ j.succ - Y₀ j.succ) := by
      simp only [slide, vc_succ]; ring
    have b7 : |K.off A Y₀ * (Y₁ j.succ - Y₀ j.succ)| ≤ 4 * (K.B * A 0 ^ K.e) * K.rad j (Y₁ 0) := by
      rw [abs_mul, abs_of_nonneg b4]
      refine mul_le_mul ?_ (by linarith) (abs_nonneg _) (by have := Real.rpow_nonneg hA0.le K.e; positivity)
      rw [ew] at b3; linarith
    rw [e]
    have b8 := b0 j
    rw [ew] at b8
    linarith [abs_sub (A j.succ - Y₀ j.succ) (K.off A Y₀ * (Y₁ j.succ - Y₀ j.succ))]
  by_contra h
  have h1 := norm_pos_iff.2 h
  have h2 := key (min (R / 40) (‖z‖ / 20)) ⟨lt_min (by linarith) (by linarith), (min_le_left _ _).trans_lt (by linarith)⟩
  linarith [min_le_right (R / 40) (‖z‖ / 20)]

omit H in
/-- A path that starts in the image of the box, and is later not in it, has a point on the image of the edge. -/
theorem edge {δ : ℝ} (hδ : 0 < δ) (hU : cbox n δ ⊆ F.U) {u : ℝ → V n} (hu : Continuous u)
    (hS : ∀ s ∈ Icc (0 : ℝ) 1, u s ∈ cyl x₀ T ρ) (h0 : u 0 ∈ F.ψ '' (F.W ∩ box n δ))
    {s₁ : ℝ} (hs₁ : s₁ ∈ Icc (0 : ℝ) 1) (h1 : u s₁ ∉ F.ψ '' (F.W ∩ box n δ)) :
    ∃ s ∈ Icc (0 : ℝ) 1, ∃ z ∈ F.W, z ∈ cbox n δ ∧ z ∉ box n δ ∧ F.ψ z = u s := by
  have hO : IsOpen (F.ψ '' (F.W ∩ box n δ)) := by
    refine isOpen_iff_mem_nhds.2 ?_
    rintro _ ⟨z, ⟨hz, hzO⟩, rfl⟩
    obtain ⟨h1, h2, _⟩ := ExtChart.χ_good hz
    have h3 : F.χ ⁻¹' box n δ ∈ 𝓝 (F.ψ z) := h2.continuousAt.preimage_mem_nhds (by
      rw [ExtChart.χ_ψ hz]; exact (isOpen_box δ).mem_nhds hzO)
    filter_upwards [h1, h3] with P a1 a2
    exact ⟨F.χ P, ⟨(ExtChart.χ_mem a1).1, a2⟩, (ExtChart.χ_mem a1).2⟩
  have hK : IsCompact (Icc (0 : ℝ) 1 ∩ u ⁻¹' (F.ψ '' (F.W ∩ box n δ))ᶜ) :=
    isCompact_Icc.inter_right (hO.isClosed_compl.preimage hu)
  obtain ⟨s, ⟨hs, hsO⟩, hmin⟩ := hK.exists_isLeast ⟨s₁, hs₁, h1⟩
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsO (by rw [← h]; exact h0)
  obtain ⟨t, _, ht, htl⟩ := exists_seq_strictMono_tendsto' hs0
  have htO : ∀ k, u (t k) ∈ F.ψ '' (F.W ∩ box n δ) := fun k => by
    by_contra h
    exact absurd (hmin ⟨⟨(ht k).1.le, (ht k).2.le.trans hs.2⟩, h⟩) (not_le.2 (ht k).2)
  choose z hz hzt using htO
  obtain ⟨Z, hZ, φ, hφ, hl⟩ := (isCompact_cbox (n := n) hδ.le).tendsto_subseq (x := z)
    fun k => ⟨(hz k).2.1.le, (hz k).2.2.le⟩
  have hlu : Tendsto (fun k => F.ψ (z (φ k))) atTop (𝓝 (u s)) := by
    simp only [hzt]
    exact ((hu.tendsto s).comp htl).comp hφ.tendsto_atTop
  have hZW := F.closed _ Z _ (fun k => (hz (φ k)).1) hl (hU hZ) (hS s hs) hlu
  have e := tendsto_nhds_unique ((F.smooth Z hZW).continuousAt.tendsto.comp hl) hlu
  exact ⟨s, hs, Z, hZW, hZ, fun h => hsO ⟨Z, ⟨hZW, h⟩, e⟩, e⟩

/-- **The chart contains coordinate segments of a fixed length at all small times.** -/
theorem capture (j : Fin n) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R / 2) : ∃ η > 0, ∀ᶠ s in 𝓝[>] (0 : ℝ),
    F.ψ (0 + s • e0) + Pi.single j.succ η ∈ F.ψ '' (F.W ∩ box n δ) := by
  have hR := H.R_pos
  have hU : cbox n δ ⊆ F.U := fun z hz => H.mem_U ((cbox_norm hδ.le hz).trans_lt (by linarith))
  by_contra hcon
  push Not at hcon
  have hρ := H.ρ_pos
  have hstep : ∀ k : ℕ, ∃ s ∈ Ioo (0 : ℝ) (min (δ / 2) (1 / ((k : ℝ) + 1))), ∃ l ∈ Icc (0 : ℝ) (1 / ((k : ℝ) + 1)),
      ∃ z ∈ F.W, z ∈ cbox n δ ∧ z ∉ box n δ ∧ F.ψ z = F.ψ (0 + s • e0) + Pi.single j.succ l := fun k => by
    have hk : 0 < 1 / ((k : ℝ) + 1) := by positivity
    have hη : 0 < min (1 / ((k : ℝ) + 1)) (ρ / 4) := lt_min hk (by linarith)
    obtain ⟨s, hs1, hs⟩ := ((hcon _ hη).and_eventually (Ioo_mem_nhdsGT (lt_min (half_pos hδ) hk))).exists
    have hsδ := hs.2.trans_le (min_le_left _ _)
    have hsW := H.axis_mem hs.1 (by linarith)
    set η := min (1 / ((k : ℝ) + 1)) (ρ / 4)
    obtain ⟨t, ht, z, hz, h1, h2, h3⟩ := edge hδ hU (u := fun t => F.ψ (0 + s • e0) + Pi.single j.succ (t * η))
      (by
        refine continuous_const.add ?_
        exact (continuous_single (A := fun _ : Fin (n + 1) => ℝ) j.succ).comp (by fun_prop))
      (fun t ht => by
        have m := F.maps _ hsW
        have e : (F.ψ (0 + s • e0) + Pi.single j.succ (t * η) : V n) 0 = F.ψ (0 + s • e0) 0 := by simp
        refine ⟨by rw [e]; exact m.1, by rw [e]; exact m.2.1, fun i => ?_⟩
        have h4 := H.inner _ hsW i
        have h5 : 0 ≤ t * η := mul_nonneg ht.1 hη.le
        have h6 : t * η ≤ ρ / 4 := (mul_le_of_le_one_left hη.le ht.2).trans (min_le_right _ _)
        by_cases hij : i = j
        · subst hij
          have h7 := abs_le.1 h4
          rw [Pi.add_apply, Pi.single_eq_same, abs_lt]; constructor <;> linarith [h7.1, h7.2]
        · rw [Pi.add_apply, Pi.single_eq_of_ne (by simpa using hij), add_zero]; linarith)
      (by
        simp only [zero_mul, Pi.single_zero, add_zero]
        refine mem_image_of_mem _ ⟨hsW, ?_, ?_⟩
        · rw [zero_add, sdot_e0]; positivity
        · rw [zero_add, smul_e0_zero, abs_of_pos hs.1]; linarith)
      (s₁ := 1) (by simp) (by rw [one_mul]; exact hs1)
    exact ⟨s, hs, t * η, ⟨mul_nonneg ht.1 hη.le, (mul_le_of_le_one_left hη.le ht.2).trans (min_le_left _ _)⟩, z, hz, h1, h2, h3⟩
  choose s hs l hl z hz hzc hzb hzs using hstep
  have t0 := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
  have ls : Tendsto s atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2
    ⟨squeeze_zero (fun k => (hs k).1.le) (fun k => (hs k).2.le.trans (min_le_right _ _)) t0, .of_forall fun k => (hs k).1⟩
  have ll : Tendsto l atTop (𝓝 0) := squeeze_zero (fun k => (hl k).1) (fun k => (hl k).2) t0
  have lψ : Tendsto (fun k => F.ψ (z k)) atTop (𝓝 (vc 0 x₀)) := by
    have h1 := (H.axis_lim.comp ls).add
      (((continuous_single (A := fun _ : Fin (n + 1) => ℝ) j.succ).tendsto 0).comp ll)
    rw [Pi.single_zero, add_zero] at h1
    exact h1.congr fun k => (hzs k).symm
  obtain ⟨Z, hZ, φ, hφ, hlim⟩ := (isCompact_cbox (n := n) hδ.le).tendsto_subseq hzc
  have hZb : Z ∉ box n δ := (isOpen_box δ).isClosed_compl.mem_of_tendsto hlim (.of_forall fun k => hzb _)
  have hr : 0 < R / 2 := by linarith
  obtain ⟨h1, h2⟩ := H.cluster (fun k => hz (φ k)) hlim (hU hZ) (lψ.comp hφ.tendsto_atTop) hr fun v h1 h2 => H.mem_U (by
    have := norm_add_le Z (v • (e0 : V n))
    have h3 : ‖v • (e0 : V n)‖ ≤ v := by
      refine (pi_norm_le_iff_of_nonneg h1.le).2 fun i => ?_
      refine Fin.cases ?_ (fun i => ?_) i
      · rw [smul_e0_zero, Real.norm_of_nonneg h1.le]
      · simp [e0, h1.le]
    linarith [cbox_norm hδ.le hZ])
  refine hZb ?_
  rw [H.end_unique hr h1 h2]
  exact ⟨by rw [sdot_zero]; positivity, by simpa using hδ⟩

end Apex

end Flrw.Gen
