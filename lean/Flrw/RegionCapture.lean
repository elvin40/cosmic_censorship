import Flrw.RegionBridge

/-! # Points of the chart near a boundary point over `x₀`: bounds on a region only

* `Line F K x₀ T z r`: the vertical segment above `z` is in the chart, over `x₀`, and tends to `(0,x₀)`.
* `end_unique`: two boundary points of the chart with such segments are equal.
* `capture_wedge`: bounds in the wedge `|θ - θ₀| < 4t` are sufficient for the chart to contain `ψ(v e₀) + l ∂_θ`, `|l| ≤ 2t`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen.Reg

open KasnerOn (slide)

variable {n : ℕ} {M S : Set (V n)} {𝔥 𝔥₁ : Met n} {x₀ : Fin n → ℝ} {T : ℝ}

/-- See the text above. -/
structure Line (F : OChart M 𝔥) (K : KasnerOn S 𝔥₁) (x₀ : Fin n → ℝ) (T : ℝ) (z : V n) (r : ℝ) : Prop where
  r_pos : 0 < r
  mem : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W
  fill : ∀ v, 0 < v → v ≤ r → Over K x₀ (F.ψ (z + v • e0))
  le : ∀ v, 0 < v → v ≤ r → F.ψ (z + v • e0) 0 ≤ T
  lim : Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))

theorem Line.mem_S {F : OChart M 𝔥} {K : KasnerOn S 𝔥₁} {z : V n} {r : ℝ} (L : Line F K x₀ T z r) (H₀ : Room K x₀ T M 𝔥) (v : ℝ)
    (h1 : 0 < v) (h2 : v ≤ r) : F.ψ (z + v • e0) ∈ S :=
  H₀.fill _ (H₀.Mpos (F.maps _ (L.mem v h1 h2))) (L.le v h1 h2) (L.fill v h1 h2)

variable {F : OChart M 𝔥} {R : ℝ} {K : KasnerOn S 𝔥₁} (H : SCorner F R)
include H

/-- A part of a vertical segment, in the coordinates of `M`, parametrized by the time. -/
theorem line_param (hcong : ∀ {γ : ℝ → V n} {x y : V n}, TL 𝔥₁ S γ x y ↔ TL 𝔥 S γ x y) {z : V n} {r : ℝ}
    (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) (hS : ∀ v, 0 < v → v ≤ r → F.ψ (z + v • e0) ∈ S)
    {s t : ℝ} (hs : 0 < s) (hst : s < t) (ht : t ≤ r) : ∃ β, TL 𝔥₁ S β (F.ψ (z + s • e0)) (F.ψ (z + t • e0)) ∧
      (∀ u ∈ Icc (0 : ℝ) 1, β u 0 = F.ψ (z + s • e0) 0 + (F.ψ (z + t • e0) 0 - F.ψ (z + s • e0) 0) * u) ∧
      ∀ u ∈ Icc (0 : ℝ) 1, β u ∈ F.ψ '' F.W := by
  have m1 := hW s hs (hst.le.trans ht)
  have m2 := hW t (hs.trans hst) ht
  have e : z + t • (e0 : V n) - (z + s • e0) = (t - s) • e0 := by module
  have hts : 0 < t - s := sub_pos.2 hst
  have h1 := H.seg_tl (F.W_sub m1) (F.W_sub m2) (by rw [e, smul_e0_zero]; exact hts) (by
    rw [e, smul_e0_zero, sdot_e0, mul_zero]; exact pow_pos hts 2)
  have e2 : ∀ u : ℝ, z + s • (e0 : V n) + u • (z + t • (e0 : V n) - (z + s • e0)) = z + (s + u * (t - s)) • e0 := fun u => by module
  have hu : ∀ u ∈ Icc (0 : ℝ) 1, 0 < s + u * (t - s) ∧ s + u * (t - s) ≤ r := fun u hu =>
    ⟨by nlinarith [hu.1], by nlinarith [hu.2]⟩
  have h2 := h1.mono (R := F.W) fun u hu' => by rw [e2]; exact hW _ (hu u hu').1 (hu u hu').2
  have h3 := (OChart.push h2).mono (R := S) fun u hu' => by
    change F.ψ (z + s • (e0 : V n) + u • (z + t • (e0 : V n) - (z + s • e0))) ∈ S
    rw [e2]
    obtain ⟨a, b⟩ := hu u hu'
    exact hS _ a b
  obtain ⟨β, h4, h5, h6, _⟩ := (hcong.2 h3).reparam
  refine ⟨β, h4, h5, fun u hu' => ?_⟩
  obtain ⟨w, hw, e3⟩ := h6 u hu'
  rw [← e3]; exact mem_image_of_mem _ (h2.mem w hw)

set_option maxHeartbeats 800000 in
/-- **Boundary points with the same end are equal.** -/
theorem end_unique (H₀ : Room K x₀ T M 𝔥) {z : V n} {r₁ r₀ : ℝ} (L₀ : Line F K x₀ T 0 r₁) (L : Line F K x₀ T z r₀) : z = 0 := by
  have hr₀ := L.r_pos
  have hr₁ := L₀.r_pos
  have hW := L.mem
  have hz := L.lim
  have hR := H.R_pos
  have hS := H₀.Mpos
  have hB := K.B_nonneg
  have hpow : ∀ {f : ℝ → ℝ}, Tendsto f (𝓝[>] 0) (𝓝 0) → Tendsto (fun v => 4 * (K.B * f v ^ K.e)) (𝓝[>] 0) (𝓝 0) := fun hf => by
    have := ((hf.rpow_const (p := K.e) (Or.inr K.e_pos.le)).const_mul K.B).const_mul 4
    rwa [Real.zero_rpow K.e_pos.ne', mul_zero, mul_zero] at this
  have key : ∀ r ∈ Ioo 0 (min (R / 20) r₁), ‖z‖ ≤ 10 * r := by
    intro r hr
    have hr2 := hr.2.trans_le (min_le_right _ _)
    replace hr : r ∈ Ioo 0 (R / 20) := ⟨hr.1, hr.2.trans_le (min_le_left _ _)⟩
    have hU : Metric.closedBall (0 : V n) (10 * r) ⊆ F.U := by
      rw [H.U_eq]; exact Metric.closedBall_subset_ball (by linarith [hr.2])
    have hrW := L₀.mem _ (half_pos hr.1) (by linarith [hr.1])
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
    filter_upwards [ev1, hq.eventually (gt_mem_nhds one_pos), hz0.eventually (gt_mem_nhds (hS (F.maps _ hrW))),
      Ioo_mem_nhdsGT hr₀] with v c1 c2 c3 hv
    have hvW := hW v hv.1 hv.2.le
    by_contra hcon
    rw [not_le] at hcon
    obtain ⟨η', hη', hY⟩ := exists_box_of_nhds (O := {E | 10 * r < ‖F.χ E‖}) (P := F.ψ (z + v • e0))
      ((ExtChart.χ_good hvW).2.1.continuousAt.norm.eventually (lt_mem_nhds (by beta_reduce; rw [ExtChart.χ_ψ hvW]; exact hcon)))
    set Y₁ := F.ψ (z + v • e0) with hY₁
    have hY10 : 0 < Y₁ 0 := hS (F.maps _ hvW)
    have ha0 : Tendsto (fun s : ℝ => F.ψ (0 + s • e0) 0) (𝓝[>] 0) (𝓝 0) := tendsto_pi_nhds.1 L₀.lim 0
    have hq' := hpow ha0
    have ev2 : ∀ᶠ s in 𝓝[>] (0 : ℝ), ∀ j : Fin n, 2 * K.rad j (F.ψ (0 + s • e0) 0) +
        4 * (K.B * F.ψ (0 + s • e0) 0 ^ K.e) * K.rad j (Y₁ 0) < η' := eventually_all.2 fun j => by
      have := ((K.rad_tendsto j ha0).const_mul 2).add (hq'.mul_const (K.rad j (Y₁ 0)))
      rw [mul_zero, zero_mul, add_zero] at this
      exact this.eventually (gt_mem_nhds hη')
    obtain ⟨s, d1, d2, hs⟩ := (ev2.and ((ha0.eventually (gt_mem_nhds hY10)).and (Ioo_mem_nhdsGT (half_pos hr.1)))).exists
    have hsR : s ≤ r₁ := by linarith [hs.2, hr.1]
    have hsW := L₀.mem _ hs.1 hsR
    set A := F.ψ (0 + s • e0) with hAdef
    have hA0 : 0 < A 0 := hS (F.maps _ hsW)
    -- the point of the second line with the same time
    obtain ⟨w₁, g1, g2⟩ := ((hz0.eventually (gt_mem_nhds hA0)).and (Ioo_mem_nhdsGT hv.1)).exists
    have hc : ContinuousOn (fun w : ℝ => F.ψ (z + w • e0) 0) (Icc w₁ v) :=
      (continuous_apply (0 : Fin (n + 1))).comp_continuousOn (F.contOn_ψ.comp (by fun_prop) fun w hw =>
        hW w (g2.1.trans_le hw.1) (hw.2.trans hv.2.le))
    obtain ⟨w, hw, ew⟩ := intermediate_value_Icc g2.2.le hc ⟨g1.le, d2.le⟩
    have ew : F.ψ (z + w • e0) 0 = A 0 := ew
    have hwv : w < v := lt_of_le_of_ne hw.2 fun h => by rw [h] at ew; exact d2.ne ew.symm
    have hw0 := g2.1.trans_le hw.1
    obtain ⟨βX, hX, tX, hXW⟩ := line_param H H₀.cong L₀.mem (L₀.mem_S H₀) hs.1 hs.2 (by linarith [hr.1])
    obtain ⟨βY, hY', tY, _⟩ := line_param H H₀.cong L.mem (L.mem_S H₀) hw0 hwv hv.2.le
    have oA : Over K x₀ A := L₀.fill _ hs.1 hsR
    have oY : Over K x₀ (F.ψ (z + w • e0)) := L.fill _ hw0 (hwv.le.trans hv.2.le)
    have hsn : ‖F.χ A‖ ≤ 2 * r := by
      rw [ExtChart.χ_ψ hsW, zero_add]; exact (Corner.norm_e0 hs.1.le).trans (by linarith [hs.2, hr.1])
    have main := (bridge H₀ hU hX tX hY' tY ew c3 oA oY hXW c2 hsn fun E hE => by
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
    have b5 := K.dx_le H₀.pos hY' j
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
  have h2 := key (min (min (R / 40) (r₁ / 2)) (‖z‖ / 20)) ⟨lt_min (lt_min (by linarith) (by linarith)) (by linarith),
    (min_le_left _ _).trans_lt (lt_min ((min_le_left _ _).trans_lt (by linarith)) ((min_le_right _ _).trans_lt (by linarith)))⟩
  linarith [min_le_right (min (R / 40) (r₁ / 2)) (‖z‖ / 20)]

end Flrw.Gen.Reg
