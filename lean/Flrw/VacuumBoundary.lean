import Flrw.VacuumCausal

/-! # The past boundary of an extension of `-dt² + Σ t^{2pᵢ} dxᵢ²`, `pᵢ < 1`

Let `0` be a boundary point in an oriented chart, and let `σ(s) = ψ(s e₀)` converge to the point `(0,x₀)` of the
big bang.
* `Corner.vert_lim`: on each vertical line the time tends to `0` at the boundary.
* `Corner.end_unique`: two boundary points of the chart with the same limit `(0,x₀)` are equal.
* `Corner.capture_shift`: the curves `σ + (0,w)`, for all small `w`, stay in the chart near `0`.
So the chart contains a neighborhood of `(0,x₀)` in `t > 0`, also if the boundary is null at some points. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {p : Fin n → ℝ}

theorem Chr.dx_le (hp : ∀ i, p i < 1) {x y : V n} (h : Chr p x y) (i : Fin n) :
    |y i.succ - x i.succ| ≤ ctime (p i) (y 0) := by
  have h1 := ctime_pos (hp i) h.pos_left
  obtain ⟨γ, hγ⟩ := h
  linarith [kas_dx_le hp hγ i]

theorem Chr.time_lt {x y : V n} (h : Chr p x y) : x 0 < y 0 := by obtain ⟨γ, hγ⟩ := h; exact hγ.time_lt

theorem ctime_tendsto {q : ℝ} (hq : q < 1) {ι : Type*} {l : Filter ι} {f : ι → ℝ} (hf : Tendsto f l (𝓝 0)) :
    Tendsto (fun s => ctime q (f s)) l (𝓝 0) := by
  have h2 : 0 < 1 - q := by linarith
  have h3 := (hf.rpow_const (p := 1 - q) (Or.inr h2.le)).div_const (1 - q)
  rw [Real.zero_rpow h2.ne', zero_div] at h3
  exact h3

/-! ## Two curves with the same end -/

/-- If two curves tend to the same point `(0,x₀)`, early points of one are before each point of the other. -/
theorem chr_of_same_end {a b : ℝ → V n} {r : ℝ} {x₀ : Fin n → ℝ}
    (ha : ∀ s t : ℝ, 0 < s → s < t → t < r → Chr p (a s) (a t)) (hac : ContinuousOn a (Ioo 0 r))
    (hal : Tendsto a (𝓝[>] 0) (𝓝 (vc 0 x₀))) (hb0 : ∀ᶠ s in 𝓝[>] (0 : ℝ), 0 < b s 0)
    (hbl : Tendsto b (𝓝[>] 0) (𝓝 (vc 0 x₀))) {s₁ : ℝ} (hs₁ : s₁ ∈ Ioo 0 r) :
    ∀ᶠ s in 𝓝[>] (0 : ℝ), Chr p (b s) (a s₁) := by
  have h2 : 0 < s₁ / 2 := half_pos hs₁.1
  obtain ⟨η, hη, hnear⟩ := (ha (s₁ / 2) s₁ h2 (half_lt_self hs₁.1) hs₁.2).near_left
  have ev : ∀ c : ℝ → V n, Tendsto c (𝓝[>] 0) (𝓝 (vc 0 x₀)) →
      ∀ᶠ s in 𝓝[>] (0 : ℝ), ∀ i : Fin n, |c s i.succ - x₀ i| < η / 2 := fun c hc =>
    eventually_all.2 fun i => by
      have h3 := ((tendsto_pi_nhds.1 hc i.succ).sub_const (x₀ i)).abs
      rw [vc_succ, sub_self, abs_zero] at h3
      exact h3.eventually (gt_mem_nhds (half_pos hη))
  obtain ⟨u, hu, hus⟩ := mem_nhdsGT_iff_exists_Ioc_subset.1 (ev a hal)
  let ρ := min u (s₁ / 4)
  have hρ : 0 < ρ := lt_min hu (by linarith)
  have hρ1 : ρ ≤ s₁ / 4 := min_le_right _ _
  have hρr : ρ < r := by linarith [hs₁.2]
  have haρ : 0 < a ρ 0 := (ha (ρ / 2) ρ (half_pos hρ) (half_lt_self hρ) hρr).pos_right
  have hb1 : ∀ᶠ s in 𝓝[>] (0 : ℝ), b s 0 < a ρ 0 := (tendsto_pi_nhds.1 hbl 0).eventually (gt_mem_nhds haρ)
  filter_upwards [hb0, hb1, ev b hbl] with s g1 g2 g3
  obtain ⟨s₂, g4, g5⟩ := (((tendsto_pi_nhds.1 hal 0).eventually (gt_mem_nhds g1)).and (Ioo_mem_nhdsGT hρ)).exists
  have hc : ContinuousOn (fun s => a s 0) (Icc s₂ ρ) :=
    (continuous_apply (0 : Fin (n + 1))).comp_continuousOn
      (hac.mono fun s hs => ⟨g5.1.trans_le hs.1, hs.2.trans_lt hρr⟩)
  obtain ⟨s', hs', e⟩ := intermediate_value_Icc g5.2.le hc ⟨g4.le, g2.le⟩
  have hs'0 := g5.1.trans_le hs'.1
  let w : Fin n → ℝ := fun i => b s i.succ - a s' i.succ
  have hw : a s' + vc 0 w = b s := by
    funext i; refine Fin.cases ?_ (fun i => ?_) i
    · simpa using e
    · simp [w]
  have h3 := (ha s' (s₁ / 2) hs'0 (by linarith [hs'.2]) (by linarith [hs₁.2])).add w
  rw [hw] at h3
  refine h3.trans (hnear w fun i => ?_)
  have h4 := abs_lt.1 (g3 i)
  have h5 := abs_lt.1 (hus ⟨hs'0, hs'.2.trans (min_le_left _ _)⟩ i)
  simp only [w]; rw [abs_le]; constructor <;> linarith [h4.1, h4.2, h5.1, h5.2]

/-! ## Boxes -/

/-- The box `|x| < δ`, `|x⁰| < 2δ`, with the Euclidean norm of the space part. -/
def box (n : ℕ) (δ : ℝ) : Set (V n) := {z | sdot z z < δ ^ 2 ∧ |z 0| < 2 * δ}

/-- The closed box. -/
def cbox (n : ℕ) (δ : ℝ) : Set (V n) := {z | sdot z z ≤ δ ^ 2 ∧ |z 0| ≤ 2 * δ}

theorem continuous_sdot : Continuous fun z : V n => sdot z z := by unfold sdot; fun_prop

theorem isOpen_box (δ : ℝ) : IsOpen (box n δ) :=
  (isOpen_lt continuous_sdot continuous_const).inter (isOpen_lt (continuous_apply 0).abs continuous_const)

theorem cbox_norm {δ : ℝ} (hδ : 0 ≤ δ) {z : V n} (hz : z ∈ cbox n δ) : ‖z‖ ≤ 2 * δ := by
  refine (pi_norm_le_iff_of_nonneg (by linarith)).2 fun i => ?_
  refine Fin.cases hz.2 (fun i => ?_) i
  have h1 : z i.succ * z i.succ ≤ sdot z z :=
    Finset.single_le_sum (f := fun i : Fin n => z i.succ * z i.succ) (fun _ _ => mul_self_nonneg _) (Finset.mem_univ i)
  rw [Real.norm_eq_abs]
  exact abs_le_of_sq_le_sq (by nlinarith [hz.1]) (by linarith)

theorem isCompact_cbox {δ : ℝ} (hδ : 0 ≤ δ) : IsCompact (cbox n δ) := by
  refine Metric.isCompact_of_isClosed_isBounded ?_ ?_
  · exact (isClosed_le continuous_sdot continuous_const).inter (isClosed_le (continuous_apply 0).abs continuous_const)
  · exact (Metric.isBounded_closedBall (x := (0 : V n)) (r := 2 * δ)).subset fun z hz =>
      mem_closedBall_zero_iff.2 (cbox_norm hδ hz)

theorem up_zero (z : V n) (v : ℝ) : (z + v • (e0 : V n)) 0 = z 0 + v := by simp [e0]
theorem up_succ (z : V n) (v : ℝ) (i : Fin n) : (z + v • (e0 : V n)) i.succ = z i.succ := by simp [e0]
theorem up_sdot (z : V n) (v : ℝ) : sdot (z + v • (e0 : V n)) (z + v • (e0 : V n)) = sdot z z := by
  simp only [sdot, up_succ]
theorem sdot_zero : sdot (0 : V n) 0 = 0 := by simp [sdot]
theorem sdot_e0 (v : ℝ) : sdot (v • (e0 : V n)) (v • (e0 : V n)) = 0 := by simp [sdot, e0]
theorem smul_e0_zero (v : ℝ) : (v • (e0 : V n)) 0 = v := by simp [e0]

theorem tendsto_up (z : V n) : Tendsto (fun v : ℝ => z + v • (e0 : V n)) (𝓝[>] 0) (𝓝 z) := by
  have : Continuous fun v : ℝ => z + v • (e0 : V n) := by fun_prop
  simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds

/-! ## Vertical lines -/

theorem OChart.continuousOn_ψ (F : OChart (pos n) (kas p)) : ContinuousOn F.ψ F.W := fun z hz =>
  (F.smooth z hz).continuousAt.continuousWithinAt

theorem OChart.isOpen_image_inter (F : OChart (pos n) (kas p)) {O : Set (V n)} (hO : IsOpen O) :
    IsOpen (F.ψ '' (F.W ∩ O)) := by
  refine isOpen_iff_mem_nhds.2 ?_
  rintro _ ⟨z, ⟨hz, hzO⟩, rfl⟩
  obtain ⟨h1, h2, _⟩ := ExtChart.χ_good hz
  have h3 : F.χ ⁻¹' O ∈ 𝓝 (F.ψ z) := h2.continuousAt.preimage_mem_nhds (by
    rw [ExtChart.χ_ψ hz]; exact hO.mem_nhds hzO)
  filter_upwards [h1, h3] with P a1 a2
  exact ⟨F.χ P, ⟨(ExtChart.χ_mem a1).1, a2⟩, (ExtChart.χ_mem a1).2⟩

namespace Corner

variable {F : OChart (pos n) (kas p)} {R : ℝ} (H : Corner F R)
include H

theorem seg_tl {x y : V n} (hx : x ∈ F.U) (hy : y ∈ F.U) (h0 : 0 < (y - x) 0)
    (h : 3 * sdot (y - x) (y - x) < (y - x) 0 ^ 2) : TL F.g F.U (fun t : ℝ => x + t • (y - x)) x y :=
  TL.seg (fun _ ht => H.seg_mem hx hy ht) fun t ht => ⟨h0, by
    have := (abs_le.1 (F.near _ (H.seg_mem hx hy ht) (y - x))).2
    rw [η_eq] at this; linarith⟩

theorem step (hC : Causal (pos n) (kas p)) {x y : V n} (hx : x ∈ F.W) (hy : y ∈ F.U) (h0 : 0 < (y - x) 0)
    (h : 3 * sdot (y - x) (y - x) < (y - x) 0 ^ 2) : y ∈ F.W ∧ Chr p (F.ψ x) (F.ψ y) := by
  have hs := H.seg_tl (F.W_sub hx) hy h0 h
  have hW := OChart.stay hC hs hx
  exact ⟨by have := hW 1 (by simp); rwa [hs.tgt] at this, _, OChart.push (hs.mono hW)⟩

theorem step_up (hC : Causal (pos n) (kas p)) {z : V n} {s t : ℝ} (hs : z + s • (e0 : V n) ∈ F.W)
    (ht : z + t • (e0 : V n) ∈ F.U) (hst : s < t) : Chr p (F.ψ (z + s • e0)) (F.ψ (z + t • e0)) := by
  have e : z + t • (e0 : V n) - (z + s • e0) = (t - s) • e0 := by module
  refine (H.step hC hs ht ?_ ?_).2
  · rw [e, smul_e0_zero]; linarith
  · rw [e, smul_e0_zero, sdot_e0, mul_zero]; exact pow_pos (sub_pos.2 hst) 2

/-- Each vertical line in the box meets the boundary of `F.W`. -/
theorem vert_exists (hC : Causal (pos n) (kas p)) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) {y : V n} (hy0 : y 0 = 0)
    (hy : sdot y y ≤ δ ^ 2) : ∃ f : ℝ, -(2 * δ) ≤ f ∧ f < 2 * δ ∧ y + f • (e0 : V n) ∉ F.W ∧
      ∀ v, f < v → v ≤ 2 * δ → y + v • (e0 : V n) ∈ F.W := by
  have hU : ∀ v : ℝ, |v| ≤ 2 * δ → y + v • (e0 : V n) ∈ F.U := fun v hv =>
    H.mem_U ((cbox_norm hδ.le ⟨by rwa [up_sdot], by rwa [up_zero, hy0, zero_add]⟩).trans_lt hδR)
  have hcone : ∀ v : ℝ, |v| = 2 * δ → 3 * sdot y y < v ^ 2 := fun v hv => by
    rw [← sq_abs, hv]; nlinarith
  have hc : Continuous fun v : ℝ => y + v • (e0 : V n) := by fun_prop
  have hK : IsCompact (Icc (-(2 * δ)) (2 * δ) ∩ (fun v : ℝ => y + v • (e0 : V n)) ⁻¹' F.Wᶜ) :=
    isCompact_Icc.inter_right (F.isOpen_W.isClosed_compl.preimage hc)
  have h1 : -(2 * δ) ∈ Icc (-(2 * δ)) (2 * δ) ∩ (fun v : ℝ => y + v • (e0 : V n)) ⁻¹' F.Wᶜ := by
    refine ⟨⟨le_rfl, by linarith⟩, fun h => H.not_mem ?_⟩
    have ha : |-(2 * δ)| = 2 * δ := by rw [abs_neg, abs_of_pos (by linarith)]
    have e : ∀ i : Fin n, (0 - (y + (-(2 * δ)) • (e0 : V n))) i.succ = -y i.succ := fun i => by
      rw [Pi.sub_apply, up_succ]; simp
    have e1 : (0 - (y + (-(2 * δ)) • (e0 : V n))) 0 = 2 * δ := by rw [Pi.sub_apply, up_zero, hy0]; simp
    refine (H.step hC h H.zero_mem (by rw [e1]; linarith) ?_).1
    have := hcone _ ha
    rw [e1]; simp only [sdot, e, neg_mul_neg]; simpa [sdot] using this
  have h2 : y + (2 * δ) • (e0 : V n) ∈ F.W := by
    have ha : |2 * δ| = 2 * δ := abs_of_pos (by linarith)
    refine (H.enter hC (H.seg_tl H.zero_mem (hU _ ha.le) ?_ ?_)).1
    · rw [sub_zero, up_zero, hy0]; linarith
    · rw [sub_zero, up_zero, hy0, up_sdot, zero_add]; exact hcone _ ha
  obtain ⟨f, ⟨hf, hfW⟩, hmax⟩ := hK.exists_isGreatest ⟨_, h1⟩
  refine ⟨f, hf.1, lt_of_le_of_ne hf.2 fun h => hfW (by rw [h]; exact h2), hfW, fun v hv hv2 => ?_⟩
  by_contra h
  exact absurd (hmax ⟨⟨hf.1.trans hv.le, hv2⟩, h⟩) (not_le.2 hv)

/-- On a vertical line above a boundary point the limit is a point `(0,x₀)`: the time tends to `0`. In
particular no boundary point has a positive time, and none is at infinite distance in space. -/
theorem vert_lim (hC : Causal (pos n) (kas p)) (hp : ∀ i, p i < 1) {z : V n} (hz : z ∈ F.U) (hzW : z ∉ F.W) {r : ℝ}
    (hr : 0 < r) (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) :
    ∃ x₀ : Fin n → ℝ, Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀)) := by
  obtain ⟨L, hL⟩ := kas_limit_past hp hr (f := fun v => F.ψ (z + v • e0)) fun s t h1 h2 h3 =>
    H.step_up hC (hW s h1 (h2.trans h3).le) (F.W_sub (hW t (h1.trans h2) h3.le)) h2
  have hL0 : L 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hzW ?_) (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_)
    · obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hr
      have hu1 : Tendsto u atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
      exact F.closed (fun k => z + u k • e0) z L (fun k => hW _ (hu k).1 (hu k).2.le) ((tendsto_up z).comp hu1) hz h
        (hL.comp hu1)
    · filter_upwards [Ioo_mem_nhdsGT hr] with v hv using le_of_lt (F.maps _ (hW v hv.1 hv.2.le))
  have e := vc_eta L
  rw [hL0] at e
  exact ⟨fun i => L i.succ, by rwa [e]⟩

/-- A limit in the chart of points with images tending to `(0,x₀)` is a boundary point with end `(0,x₀)`. -/
theorem cluster (hC : Causal (pos n) (kas p)) (hp : ∀ i, p i < 1) {x : ℕ → V n} {z : V n} {x₀ : Fin n → ℝ}
    (hx : ∀ k, x k ∈ F.W) (hxz : Tendsto x atTop (𝓝 z)) (hz : z ∈ F.U)
    (hψ : Tendsto (fun k => F.ψ (x k)) atTop (𝓝 (vc 0 x₀))) {r : ℝ} (hr : 0 < r)
    (hU : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.U) :
    (∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W) ∧
      Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀)) := by
  have hzW : z ∉ F.W := fun h => by
    have h1 := tendsto_nhds_unique hψ ((F.smooth z h).continuousAt.tendsto.comp hxz)
    have h2 : 0 < F.ψ z 0 := F.maps z h
    rw [← h1] at h2; exact lt_irrefl _ h2
  have key : ∀ v, 0 < v → v ≤ r → ∀ᶠ k in atTop, z + v • (e0 : V n) ∈ F.W ∧
      Chr p (F.ψ (x k)) (F.ψ (z + v • e0)) := fun v hv hvr => by
    have h1 : Tendsto (fun k => z + v • (e0 : V n) - x k) atTop (𝓝 (v • e0)) := by
      simpa using hxz.const_sub (z + v • (e0 : V n))
    have h2 := tendsto_pi_nhds.1 h1 0
    have h3 := (continuous_sdot.tendsto _).comp h1
    rw [smul_e0_zero] at h2
    rw [sdot_e0] at h3
    have h4 : ∀ᶠ k in atTop, 3 * sdot (z + v • (e0 : V n) - x k) (z + v • (e0 : V n) - x k) <
        (z + v • (e0 : V n) - x k) 0 ^ 2 :=
      (h3.const_mul 3).eventually_lt (h2.pow 2) (by rw [mul_zero]; positivity)
    filter_upwards [h4, h2.eventually (lt_mem_nhds hv)] with k h5 h6
    exact H.step hC (hx k) (hU v hv hvr) h6 h5
  have hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W := fun v hv hvr => (key v hv hvr).exists.elim fun _ h => h.1
  refine ⟨hW, ?_⟩
  obtain ⟨x₁, h1⟩ := H.vert_lim hC hp hz hzW hr hW
  have e : x₁ = x₀ := by
    funext i
    have h2 : ∀ᶠ v in 𝓝[>] (0 : ℝ), |F.ψ (z + v • e0) i.succ - x₀ i| ≤ ctime (p i) (F.ψ (z + v • e0) 0) := by
      filter_upwards [Ioo_mem_nhdsGT hr] with v hv
      exact le_of_tendsto ((tendsto_pi_nhds.1 hψ i.succ).const_sub _).abs
        ((key v hv.1 hv.2.le).mono fun k h => h.2.dx_le hp i)
    have h3 := le_of_tendsto_of_tendsto ((tendsto_pi_nhds.1 h1 i.succ).sub_const (x₀ i)).abs
      (ctime_tendsto (hp i) (tendsto_pi_nhds.1 h1 0)) h2
    exact sub_eq_zero.1 (abs_eq_zero.1 (le_antisymm h3 (abs_nonneg _)))
  rwa [e] at h1

/-- **Boundary points with the same end are equal.** -/
theorem end_unique (hC : Causal (pos n) (kas p)) {x₀ : Fin n → ℝ}
    (hσ : Tendsto (fun v : ℝ => F.ψ (v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))) {z : V n} {r : ℝ} (hr : 0 < r)
    (hW : ∀ v, 0 < v → v ≤ r → z + v • (e0 : V n) ∈ F.W)
    (hz : Tendsto (fun v : ℝ => F.ψ (z + v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))) : z = 0 := by
  have hR := H.R_pos
  let r' := min r (R / 20)
  have hr' : 0 < r' := lt_min hr (by linarith)
  have hr1 : r' ≤ r := min_le_left _ _
  have hr2 : r' ≤ R / 20 := min_le_right _ _
  have hW0 : ∀ v, 0 < v → v < r' → v • (e0 : V n) ∈ F.W := fun v h1 h2 => H.vert_mem hC h1 (by linarith)
  have a1 : ∀ s t : ℝ, 0 < s → s < t → t < r' → Chr p (F.ψ (s • e0)) (F.ψ (t • e0)) := fun s t h1 h2 h3 => by
    have := H.step_up hC (z := 0) (s := s) (t := t) (by rw [zero_add]; exact hW0 s h1 (h2.trans h3))
      (by rw [zero_add]; exact F.W_sub (hW0 t (h1.trans h2) h3)) h2
    rwa [zero_add, zero_add] at this
  have a2 : ∀ s t : ℝ, 0 < s → s < t → t < r' → Chr p (F.ψ (z + s • e0)) (F.ψ (z + t • e0)) := fun s t h1 h2 h3 =>
    H.step_up hC (hW s h1 (by linarith)) (F.W_sub (hW t (h1.trans h2) (by linarith))) h2
  have c1 : ContinuousOn (fun v : ℝ => F.ψ (v • e0)) (Ioo 0 r') :=
    F.continuousOn_ψ.comp (by fun_prop) fun v hv => hW0 v hv.1 hv.2
  have c2 : ContinuousOn (fun v : ℝ => F.ψ (z + v • e0)) (Ioo 0 r') :=
    F.continuousOn_ψ.comp (by fun_prop) fun v hv => hW v hv.1 (by linarith [hv.2])
  have p1 : ∀ᶠ v in 𝓝[>] (0 : ℝ), 0 < F.ψ (v • e0) 0 := by
    filter_upwards [Ioo_mem_nhdsGT hr'] with v hv using F.maps _ (hW0 v hv.1 hv.2)
  have p2 : ∀ᶠ v in 𝓝[>] (0 : ℝ), 0 < F.ψ (z + v • e0) 0 := by
    filter_upwards [Ioo_mem_nhdsGT hr'] with v hv using F.maps _ (hW v hv.1 (by linarith [hv.2]))
  have key : ∀ r₁ ∈ Ioo 0 r', ‖z‖ ≤ 2 * r₁ := fun r₁ hr₁ => by
    refine le_of_tendsto (tendsto_up z).norm ?_
    filter_upwards [chr_of_same_end a1 c1 hσ p2 hz hr₁, Ioo_mem_nhdsGT hr'] with v h1 hv
    obtain ⟨s, h2, h3⟩ := ((chr_of_same_end a2 c2 hz p1 hσ hv).and (Ioo_mem_nhdsGT hr₁.1)).exists
    have h4 := (H.endDia_sub hC ⟨hr₁.1, by linarith [hr₁.2]⟩ (A := F.ψ (z + v • e0)) ⟨⟨s, h3, h2⟩, h1⟩).2
    rw [ExtChart.χ_ψ (hW v hv.1 (by linarith [hv.2]))] at h4
    have h5 := H.nearMinkowski.dia_bdd hr₁.1 (X := r₁⁻¹ • (z + v • e0)) (by
      rwa [smul_smul, mul_inv_cancel₀ hr₁.1.ne', one_smul])
    rw [norm_smul, norm_inv, Real.norm_of_nonneg hr₁.1.le, inv_mul_le_iff₀ hr₁.1] at h5
    linarith
  by_contra h
  have h1 := norm_pos_iff.2 h
  have h2 := key (min (r' / 2) (‖z‖ / 4)) ⟨lt_min (by linarith) (by linarith),
    (min_le_left _ _).trans_lt (by linarith)⟩
  linarith [min_le_right (r' / 2) (‖z‖ / 4)]

omit H in
/-- A curve that is partly in the image of the box, and partly not, has a point on the image of the edge. -/
theorem edge {δ : ℝ} (hδ : 0 < δ) (hU : cbox n δ ⊆ F.U) {u : ℝ → V n} (hu : ContinuousOn u (Ioo 0 δ))
    (hpos : ∀ s ∈ Ioo 0 δ, u s ∈ pos n) {s₀ s₁ : ℝ} (hs₀ : s₀ ∈ Ioo 0 δ) (h0 : u s₀ ∈ F.ψ '' (F.W ∩ box n δ))
    (hs₁ : s₁ ∈ Ioo 0 δ) (h1 : u s₁ ∉ F.ψ '' (F.W ∩ box n δ)) :
    ∃ s ∈ Ioo 0 δ, ∃ z ∈ F.W, z ∈ cbox n δ ∧ z ∉ box n δ ∧ F.ψ z = u s := by
  have hO := hu.isOpen_inter_preimage isOpen_Ioo (F.isOpen_image_inter (isOpen_box δ))
  set S := Ioo 0 δ ∩ u ⁻¹' (F.ψ '' (F.W ∩ box n δ)) with hS
  obtain ⟨s, hs, hsδ, hsS⟩ : ∃ s, s ∈ closure S ∧ s ∈ Ioo 0 δ ∧ s ∉ S := by
    by_contra hcon
    push Not at hcon
    exact h1 ((isPreconnected_Ioo.subset_of_closure_inter_subset hO ⟨s₀, hs₀, hs₀, h0⟩
      fun s hs => hcon s hs.1 hs.2) hs₁).2
  obtain ⟨t, ht, htl⟩ := mem_closure_iff_seq_limit.1 hs
  choose z hz hzt using fun k => (ht k).2
  obtain ⟨Z, hZ, φ, hφ, hl⟩ := (isCompact_cbox (n := n) hδ.le).tendsto_subseq (x := z)
    fun k => ⟨(hz k).2.1.le, (hz k).2.2.le⟩
  have hlu : Tendsto (fun k => F.ψ (z (φ k))) atTop (𝓝 (u s)) := by
    simp only [hzt]
    exact ((hu.continuousAt (isOpen_Ioo.mem_nhds hsδ)).tendsto.comp htl).comp hφ.tendsto_atTop
  have hZW := F.closed _ Z _ (fun k => (hz (φ k)).1) hl (hU hZ) (hpos s hsδ) hlu
  have e := tendsto_nhds_unique ((F.smooth Z hZW).continuousAt.tendsto.comp hl) hlu
  exact ⟨s, hsδ, Z, hZW, hZ, fun h => hsS ⟨hsδ, Z, ⟨hZW, h⟩, e⟩, e⟩

/-- **The chart contains a neighborhood of the end `(0,x₀)`.** For all small `w` the curve `σ + (0,w)` stays in
the image of the box. -/
theorem capture_shift (hC : Causal (pos n) (kas p)) (hp : ∀ i, p i < 1) {x₀ : Fin n → ℝ}
    (hσ : Tendsto (fun v : ℝ => F.ψ (v • e0)) (𝓝[>] 0) (𝓝 (vc 0 x₀))) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R / 2) :
    ∃ η > 0, ∀ w : Fin n → ℝ, (∀ i, |w i| ≤ η) → ∀ s ∈ Ioo 0 δ,
      F.ψ (s • e0) + vc 0 w ∈ F.ψ '' (F.W ∩ box n δ) := by
  have hR := H.R_pos
  have hU : cbox n δ ⊆ F.U := fun z hz => H.mem_U ((cbox_norm hδ.le hz).trans_lt (by linarith))
  have hW0 : ∀ v, 0 < v → v ≤ δ → v • (e0 : V n) ∈ F.W := fun v h1 h2 => H.vert_mem hC h1 (by linarith)
  have hb : ∀ v, 0 ≤ v → v ≤ δ → v • (e0 : V n) ∈ box n δ := fun v h1 h2 =>
    ⟨by rw [sdot_e0]; positivity, by rw [smul_e0_zero, abs_of_nonneg h1]; linarith⟩
  have hd : δ / 2 ∈ Ioo 0 δ := ⟨by linarith, by linarith⟩
  have hvc : Continuous fun w : Fin n → ℝ => (vc 0 w : V n) :=
    continuous_pi fun i => Fin.cases continuous_const (fun i => continuous_apply i) i
  have hvc0 : (vc 0 0 : V n) = 0 := by funext i; refine Fin.cases rfl (fun i => rfl) i
  by_contra hcon
  push Not at hcon
  choose w hw t ht hbad using fun k : ℕ => hcon (1 / ((k : ℝ) + 1)) (by positivity)
  have hwl : Tendsto (fun k => (vc 0 (w k) : V n)) atTop (𝓝 0) := by
    rw [← hvc0]
    refine (hvc.tendsto 0).comp (tendsto_pi_nhds.2 fun i => ?_)
    exact squeeze_zero_norm (fun k => hw k i) tendsto_one_div_add_atTop_nhds_zero_nat
  have hgood : ∀ᶠ k in atTop, F.ψ ((δ / 2) • e0) + vc 0 (w k) ∈ F.ψ '' (F.W ∩ box n δ) := by
    have h1 := hwl.const_add (F.ψ ((δ / 2) • e0))
    rw [add_zero] at h1
    exact h1.eventually_mem ((F.isOpen_image_inter (isOpen_box δ)).mem_nhds
      ⟨_, ⟨hW0 _ hd.1 hd.2.le, hb _ hd.1.le hd.2.le⟩, rfl⟩)
  obtain ⟨N, hN⟩ := eventually_atTop.1 hgood
  have hσc : ContinuousOn (fun v : ℝ => F.ψ (v • e0)) (Ioo 0 δ) :=
    F.continuousOn_ψ.comp (by fun_prop) fun v hv => hW0 v hv.1 hv.2.le
  have hedge : ∀ k, ∃ s ∈ Ioo 0 δ, ∃ z ∈ F.W, z ∈ cbox n δ ∧ z ∉ box n δ ∧ F.ψ z = F.ψ (s • e0) + vc 0 (w (N + k)) :=
    fun k => edge hδ hU (u := fun s => F.ψ (s • e0) + vc 0 (w (N + k)))
      (hσc.add continuousOn_const)
      (fun s hs => by
        have : 0 < F.ψ (s • e0) 0 := F.maps _ (hW0 s hs.1 hs.2.le)
        change 0 < (F.ψ (s • e0) + vc 0 (w (N + k))) 0
        rwa [Pi.add_apply, vc_zero, add_zero]) hd (hN _ (Nat.le_add_right _ _)) (ht (N + k)) (hbad (N + k))
  choose s hs z hz hzc hzb hzs using hedge
  obtain ⟨⟨s', Z⟩, ⟨hs', hZ⟩, φ, hφ, hl⟩ := (isCompact_Icc.prod (isCompact_cbox (n := n) hδ.le)).tendsto_subseq
    (x := fun k => (s k, z k)) fun k => ⟨Ioo_subset_Icc_self (hs k), hzc k⟩
  have l1 : Tendsto (fun k => s (φ k)) atTop (𝓝 s') := (continuous_fst.tendsto _).comp hl
  have l2 : Tendsto (fun k => z (φ k)) atTop (𝓝 Z) := (continuous_snd.tendsto _).comp hl
  have l3 : Tendsto (fun k => (vc 0 (w (N + φ k)) : V n)) atTop (𝓝 0) :=
    hwl.comp (tendsto_atTop_mono (fun k => Nat.le_add_left _ _) hφ.tendsto_atTop)
  have hZb : Z ∉ box n δ := (isOpen_box δ).isClosed_compl.mem_of_tendsto l2 (.of_forall fun k => hzb _)
  refine hZb ?_
  have hs' : s' ∈ Icc 0 δ := hs'
  rcases hs'.1.eq_or_lt with h | h
  · -- the limit is on the boundary
    have l4 : Tendsto (fun k => F.ψ (s (φ k) • e0)) atTop (𝓝 (vc 0 x₀)) :=
      hσ.comp (tendsto_nhdsWithin_iff.2 ⟨by rwa [← h] at l1, .of_forall fun k => (hs _).1⟩)
    have l5 := l4.add l3
    rw [add_zero] at l5
    have hr : 0 < R / 2 := by linarith
    obtain ⟨h1, h2⟩ := H.cluster hC hp (fun k => hz (φ k)) l2 (hU hZ) (l5.congr fun k => (hzs _).symm) hr
      fun v h1 h2 => H.mem_U (by
        have := norm_add_le Z (v • (e0 : V n))
        have h3 : ‖v • (e0 : V n)‖ ≤ v := by
          refine (pi_norm_le_iff_of_nonneg h1.le).2 fun i => ?_
          refine Fin.cases ?_ (fun i => ?_) i
          · rw [smul_e0_zero, Real.norm_of_nonneg h1.le]
          · simp [e0, h1.le]
        linarith [cbox_norm hδ.le hZ])
    rw [H.end_unique hC hσ hr h1 h2]
    simpa using hb 0 le_rfl hδ.le
  · -- the limit is on the axis
    have hsW := hW0 s' h hs'.2
    have l4 : Tendsto (fun k => F.ψ (s (φ k) • e0)) atTop (𝓝 (F.ψ (s' • e0))) :=
      (F.smooth _ hsW).continuousAt.tendsto.comp (l1.smul_const e0)
    have l5 := l4.add l3
    rw [add_zero] at l5
    have l6 := l5.congr fun k => (hzs (φ k)).symm
    have hZW := F.closed _ Z _ (fun k => hz (φ k)) l2 (hU hZ) (F.maps _ hsW) l6
    have := tendsto_nhds_unique ((F.smooth Z hZW).continuousAt.tendsto.comp l2) l6
    rw [F.inj hZW hsW this]
    exact hb s' h.le hs'.2

end Corner

end Flrw.Gen
