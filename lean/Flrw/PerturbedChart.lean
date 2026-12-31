import Flrw.PerturbedCurve

/-! # The boundary chart for a metric with Kasner-like bounds

The facts `Causal` (homotopy and completeness) are not available for these metrics: two timelike curves with
the same end points need not be homotopic, and the time is bounded. The proofs here use only `Stay`: future
directed timelike curves of the chart that start in `W` do not leave `W`. This follows from the speed bound,
because the time is bounded in the chart (`stay_of`). `confine` is the homotopy argument for one given family
of curves. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {S : Set (V n)} {𝔥 : Met n}

/-- Points `(t,x)` with `0 < t ≤ T` and `|xⱼ - x₀ⱼ| < ρ` for each `j`. -/
def cyl (x₀ : Fin n → ℝ) (T ρ : ℝ) : Set (V n) := {z | 0 < z 0 ∧ z 0 ≤ T ∧ ∀ j : Fin n, |z j.succ - x₀ j| < ρ}

theorem cyl_sub_pos (x₀ : Fin n → ℝ) (T ρ : ℝ) : cyl x₀ T ρ ⊆ pos n := fun _ h => h.1

namespace OChart

variable {F : OChart S 𝔥}

/-- Future directed timelike curves of the chart that start in `W` stay in `W`. -/
def Stay (F : OChart S 𝔥) : Prop :=
  ∀ ⦃γ : ℝ → V n⦄ ⦃x y : V n⦄, TL F.g F.U γ x y → x ∈ F.W → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ F.W

theorem contOn_ψ (F : OChart S 𝔥) : ContinuousOn F.ψ F.W := fun z hz =>
  (F.smooth z hz).continuousAt.continuousWithinAt

/-- `Stay` holds if the time is bounded on `W` and the limits of timelike curves are in `S`. -/
theorem stay_of (K : KasnerOn S 𝔥) (hS : S ⊆ pos n) {B : ℝ} (hB : ∀ z ∈ F.W, F.ψ z 0 ≤ B)
    (hcl : ∀ x ∈ F.W, ∀ L ∈ closure (F.ψ '' F.W), F.ψ x 0 ≤ L 0 →
      (∀ j : Fin n, |L j.succ - F.ψ x j.succ| ≤ K.rad j (L 0) - K.rad j (F.ψ x 0)) → L ∈ S) : F.Stay := by
  have exit : ∀ {γ : ℝ → V n} {x y : V n}, TL F.g F.U γ x y → (∀ t ∈ Ico (0 : ℝ) 1, γ t ∈ F.W) → y ∈ F.W := by
    intro γ x y hγ hW
    have hrel : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 → TL 𝔥 S (F.ψ ∘ fun τ => γ (s + (t - s) * τ)) (F.ψ (γ s)) (F.ψ (γ t)) :=
      fun s t hs hst ht => push ((hγ.sub hs hst ht.le).mono fun τ hτ =>
        hW _ ⟨by nlinarith [hτ.1, hτ.2], by nlinarith [hτ.1, hτ.2]⟩)
    obtain ⟨L, hL⟩ := K.limit_fut hS (f := fun t => F.ψ (γ t)) (fun s t h1 h2 h3 => ⟨_, hrel s t h1.le h2 h3⟩)
      (B := B) fun t ht => hB _ (hW t (Ioo_subset_Ico_self ht))
    have hγ1 : Tendsto γ (𝓝[<] 1) (𝓝 y) := by
      have := (hγ.cont 1 (by simp)).tendsto
      rw [hγ.tgt] at this
      rw [← nhdsWithin_Ioo_eq_nhdsLT zero_lt_one]
      exact this.mono_left (nhdsWithin_mono _ Ioo_subset_Icc_self)
    have h0 := hW 0 (by simp)
    have hev : ∀ᶠ t in 𝓝[<] (1 : ℝ), t ∈ Ioo (0 : ℝ) 1 := Ioo_mem_nhdsLT one_pos
    have hLS : L ∈ S := by
      refine hcl _ h0 L (mem_closure_of_tendsto hL ?_) ?_ fun j => ?_
      · filter_upwards [hev] with t ht using mem_image_of_mem _ (hW t (Ioo_subset_Ico_self ht))
      · refine ge_of_tendsto (tendsto_pi_nhds.1 hL 0) ?_
        filter_upwards [hev] with t ht using (hrel 0 t le_rfl ht.1 ht.2).time_lt.le
      · refine le_of_tendsto_of_tendsto ((tendsto_pi_nhds.1 hL j.succ).sub_const _).abs
          ((((K.rad_continuous j).tendsto _).comp (tendsto_pi_nhds.1 hL 0)).sub_const _) ?_
        filter_upwards [hev] with t ht using K.dx_le hS (hrel 0 t le_rfl ht.1 ht.2) j
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictMono_tendsto' (zero_lt_one (α := ℝ))
    have hul1 : Tendsto u atTop (𝓝[<] 1) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).2⟩
    exact F.closed (fun k => γ (u k)) y L (fun k => hW _ (Ioo_subset_Ico_self (hu k)))
      (hγ1.comp hul1) (hγ.tgt ▸ hγ.mem 1 (by simp)) hLS (hL.comp hul1)
  intro γ x y hγ hx
  by_contra h
  push Not at h
  obtain ⟨t, ht, htW⟩ := h
  let Z : Set ℝ := Icc 0 1 ∩ γ ⁻¹' F.Wᶜ
  have hZ : IsClosed Z := hγ.cont.preimage_isClosed_of_isClosed isClosed_Icc F.isOpen_W.isClosed_compl
  obtain ⟨⟨hs, hsW⟩, hmin⟩ := (isCompact_Icc.of_isClosed_subset hZ inter_subset_left).isLeast_sInf ⟨t, ht, htW⟩
  set s := sInf Z
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsW (by rw [← h, hγ.src]; exact hx)
  refine hsW (exit (hγ.sub le_rfl hs0 hs.2) fun τ hτ => ?_)
  by_contra h2
  have := hmin ⟨⟨by nlinarith [hτ.1], by nlinarith [hτ.1, hτ.2, hs.2]⟩, h2⟩
  nlinarith [hτ.2]

/-- **Homotopy argument for one family of curves.** The first curve is in the chart. If each curve that is in
the chart is in a fixed compact ball of the chart, then all curves are in the chart. -/
theorem confine {c : V n} {r : ℝ} (hr : Metric.closedBall c r ⊆ F.U) {H : ℝ → ℝ → V n}
    (hcont : ContinuousOn (fun q : ℝ × ℝ => H q.1 q.2) (Icc 0 1 ×ˢ Icc 0 1))
    (hHS : ∀ u ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ S)
    (h0 : ∀ t ∈ Icc (0 : ℝ) 1, H 0 t ∈ F.ψ '' F.W)
    (hb : ∀ u ∈ Icc (0 : ℝ) 1, (∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ F.ψ '' F.W) →
      ∀ t ∈ Icc (0 : ℝ) 1, ‖F.χ (H u t) - c‖ ≤ r) :
    ∀ u ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ F.ψ '' F.W := by
  let Z : Set ℝ := {u | u ∈ Icc (0 : ℝ) 1 → ∀ t ∈ Icc (0 : ℝ) 1, H u t ∈ F.ψ '' F.W}
  have hopen : ∀ u ∈ Z ∩ Ico (0 : ℝ) 1, Z ∈ 𝓝[>] u := by
    rintro u ⟨huS, hu⟩
    have hu' := Ico_subset_Icc_self hu
    refine mem_nhdsWithin_of_mem_nhds ?_
    have := isCompact_Icc.eventually_forall_of_forall_eventually (K := Icc (0 : ℝ) 1) (x₀ := u)
      (P := fun u t => (u, t) ∈ Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1 → H u t ∈ F.ψ '' F.W) (fun t ht => by
        have c3 := (hcont (u, t) ⟨hu', ht⟩).eventually_mem
          (ExtChart.isOpen_image.mem_nhds (huS hu' t ht))
        exact eventually_nhdsWithin_iff.1 c3)
    filter_upwards [this] with u' hu' hu2 t ht using hu' t ht ⟨hu2, ht⟩
  have hclosed : IsClosed (Z ∩ Icc 0 1) := by
    refine IsSeqClosed.isClosed fun u u₀ hu hlim => ?_
    have hu₀ : u₀ ∈ Icc (0 : ℝ) 1 := isClosed_Icc.mem_of_tendsto hlim (.of_forall fun k => (hu k).2)
    refine ⟨fun _ t ht => ?_, hu₀⟩
    have hc : Tendsto (fun k => H (u k) t) atTop (𝓝 (H u₀ t)) :=
      (hcont (u₀, t) ⟨hu₀, ht⟩).tendsto.comp (tendsto_nhdsWithin_iff.2
        ⟨hlim.prodMk_nhds tendsto_const_nhds, .of_forall fun k => ⟨(hu k).2, ht⟩⟩)
    have hz : ∀ k, F.χ (H (u k) t) ∈ Metric.closedBall c r := fun k =>
      mem_closedBall_iff_norm.2 (hb _ (hu k).2 ((hu k).1 (hu k).2) t ht)
    obtain ⟨Y, hY, φ, hφ, hYl⟩ := (isCompact_closedBall c r).tendsto_subseq hz
    have hw := fun k => F.χ_mem ((hu (φ k)).1 (hu (φ k)).2 t ht)
    have hl2 := (hc.comp hφ.tendsto_atTop).congr fun k => (hw k).2.symm
    have hYW : Y ∈ F.W := F.closed _ Y _ (fun k => (hw k).1) hYl (hr hY) (hHS u₀ hu₀ t ht) hl2
    exact ⟨Y, hYW, tendsto_nhds_unique ((F.smooth Y hYW).continuousAt.tendsto.comp hYl) hl2⟩
  exact fun u hu => hclosed.Icc_subset_of_forall_mem_nhdsWithin (fun _ => h0) hopen hu hu

end OChart

/-! ## Vertical lines -/

/-- A `Corner` with the property `Stay`. -/
structure SCorner (F : OChart S 𝔥) (R : ℝ) : Prop extends Corner F R where
  stay : F.Stay

namespace SCorner

variable {F : OChart S 𝔥} {R : ℝ} (H : SCorner F R)
include H

theorem seg_tl {x y : V n} (hx : x ∈ F.U) (hy : y ∈ F.U) (h0 : 0 < (y - x) 0)
    (h : 3 * sdot (y - x) (y - x) < (y - x) 0 ^ 2) : TL F.g F.U (fun t : ℝ => x + t • (y - x)) x y :=
  TL.seg (fun _ ht => H.seg_mem hx hy ht) fun t ht => ⟨h0, by
    have := (abs_le.1 (F.near _ (H.seg_mem hx hy ht) (y - x))).2
    rw [η_eq] at this; linarith⟩

theorem step {x y : V n} (hx : x ∈ F.W) (hy : y ∈ F.U) (h0 : 0 < (y - x) 0)
    (h : 3 * sdot (y - x) (y - x) < (y - x) 0 ^ 2) : y ∈ F.W ∧ Rel F.g F.W x y := by
  have hs := H.seg_tl (F.W_sub hx) hy h0 h
  have hW := H.stay hs hx
  exact ⟨by have := hW 1 (by simp); rwa [hs.tgt] at this, _, hs.mono hW⟩

theorem step_up {z : V n} {s t : ℝ} (hs : z + s • (e0 : V n) ∈ F.W) (ht : z + t • (e0 : V n) ∈ F.U) (hst : s < t) :
    Rel F.g F.W (z + s • e0) (z + t • e0) := by
  have e : z + t • (e0 : V n) - (z + s • e0) = (t - s) • e0 := by module
  refine (H.step hs ht ?_ ?_).2
  · rw [e, smul_e0_zero]; linarith
  · rw [e, smul_e0_zero, sdot_e0, mul_zero]; exact pow_pos (sub_pos.2 hst) 2

omit H in
theorem push_rel {x y : V n} (h : Rel F.g F.W x y) : Rel 𝔥 S (F.ψ x) (F.ψ y) := by
  obtain ⟨γ, hγ⟩ := h; exact ⟨_, OChart.push hγ⟩

/-- Points near a point `z` are before each point above `z` on the vertical line. -/
theorem near_step {x : ℕ → V n} {z : V n} (hx : ∀ k, x k ∈ F.W) (hxz : Tendsto x atTop (𝓝 z)) {v : ℝ} (hv : 0 < v)
    (hU : z + v • (e0 : V n) ∈ F.U) :
    ∀ᶠ k in atTop, z + v • (e0 : V n) ∈ F.W ∧ Rel F.g F.W (x k) (z + v • e0) := by
  have h1 : Tendsto (fun k => z + v • (e0 : V n) - x k) atTop (𝓝 (v • e0)) := by
    simpa using hxz.const_sub (z + v • (e0 : V n))
  have h2 := tendsto_pi_nhds.1 h1 0
  have h3 := (continuous_sdot.tendsto _).comp h1
  rw [smul_e0_zero] at h2
  rw [sdot_e0] at h3
  have h4 : ∀ᶠ k in atTop, 3 * sdot (z + v • (e0 : V n) - x k) (z + v • (e0 : V n) - x k) <
      (z + v • (e0 : V n) - x k) 0 ^ 2 :=
    (h3.const_mul 3).eventually_lt (h2.pow 2) (by rw [mul_zero]; positivity)
  filter_upwards [h4, h2.eventually (lt_mem_nhds hv)] with k h5 h6 using H.step (hx k) hU h6 h5

/-- The vertical segment above the boundary point is in `W`. -/
theorem vert_mem {s : ℝ} (hs : 0 < s) (hsR : s < R / 2) : s • (e0 : V n) ∈ F.W := by
  obtain ⟨x, hx, hxl⟩ := mem_closure_iff_seq_limit.1 H.mem_cl
  have hU : 0 + s • (e0 : V n) ∈ F.U := by
    rw [zero_add]; exact H.mem_U ((Corner.norm_e0 hs.le).trans_lt (by linarith))
  obtain ⟨k, hk, _⟩ := (H.near_step hx hxl hs hU).exists
  rwa [zero_add] at hk

/-- Each vertical line in the box meets the boundary of `F.W`. -/
theorem vert_exists {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) {y : V n} (hy0 : y 0 = 0)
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
    refine (H.step h H.zero_mem (by rw [e1]; linarith) ?_).1
    have := hcone _ ha
    rw [e1]; simp only [sdot, e, neg_mul_neg]; simpa [sdot] using this
  have h2 : y + (2 * δ) • (e0 : V n) ∈ F.W := by
    have ha : |2 * δ| = 2 * δ := abs_of_pos (by linarith)
    obtain ⟨x, hx, hxl⟩ := mem_closure_iff_seq_limit.1 H.mem_cl
    have h3 : Tendsto (fun k => y + (2 * δ) • (e0 : V n) - x k) atTop (𝓝 (y + (2 * δ) • (e0 : V n))) := by
      simpa using hxl.const_sub (y + (2 * δ) • (e0 : V n))
    have h4 := tendsto_pi_nhds.1 h3 0
    have h5 := (continuous_sdot.tendsto _).comp h3
    rw [up_zero, hy0, zero_add] at h4
    rw [up_sdot] at h5
    obtain ⟨k, h6, h7⟩ := (((h5.const_mul 3).eventually_lt (h4.pow 2) (hcone _ ha)).and
      (h4.eventually (lt_mem_nhds (show 0 < 2 * δ by linarith)))).exists
    exact (H.step (hx k) (hU _ ha.le) h7 h6).1
  obtain ⟨f, ⟨hf, hfW⟩, hmax⟩ := hK.exists_isGreatest ⟨_, h1⟩
  refine ⟨f, hf.1, lt_of_le_of_ne hf.2 fun h => hfW (by rw [h]; exact h2), hfW, fun v hv hv2 => ?_⟩
  by_contra h
  exact absurd (hmax ⟨⟨hf.1.trans hv.le, hv2⟩, h⟩) (not_le.2 hv)

/-- Points with the same time are not timelike related. -/
theorem achronal {x y : V n} (hx : x ∈ F.W) (hy : y ∈ F.W) (h : F.ψ x 0 = F.ψ y 0) :
    (y - x) 0 ^ 2 ≤ 3 * sdot (y - x) (y - x) := by
  by_contra hcon
  rw [not_le] at hcon
  have h1 : (y - x) 0 ≠ 0 := fun h2 => by
    rw [h2] at hcon; have := sdot_self_nonneg (y - x); norm_num at hcon; linarith
  have e : ∀ i, (x - y) i = -(y - x) i := fun i => by simp
  rcases lt_or_gt_of_ne h1 with h2 | h2
  · refine (push_rel (H.step hy (F.W_sub hx) (by rw [e]; linarith) ?_).2).time_lt.ne' h
    rw [e, neg_sq]; simpa only [sdot, e, neg_mul_neg] using hcon
  · exact (push_rel (H.step hx (F.W_sub hy) h2 hcon).2).time_lt.ne h

/-- **Limit at the boundary point.** If the time tends to `0` at the boundary point `0`, then the space
coordinates converge there. -/
theorem exists_lim (K : KasnerOn S 𝔥) (hS : S ⊆ pos n) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0)) :
    ∃ x₀ : Fin n → ℝ, Tendsto F.ψ (𝓝[F.W] 0) (𝓝 (vc 0 x₀)) := by
  have hR : 0 < R / 2 := half_pos H.R_pos
  have hσW : ∀ v ∈ Ioo 0 (R / 2), v • (e0 : V n) ∈ F.W := fun v hv => H.vert_mem hv.1 hv.2
  have hσ0 : Tendsto (fun v : ℝ => v • (e0 : V n)) (𝓝[>] 0) (𝓝[F.W] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V n), ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hR] with v hv using hσW v hv
  obtain ⟨L, hL⟩ := K.limit_past hS hR (f := fun v => F.ψ (v • e0)) fun s t h1 h2 h3 => by
    have := H.step_up (z := 0) (s := s) (t := t) (by rw [zero_add]; exact hσW s ⟨h1, h2.trans h3⟩)
      (by rw [zero_add]; exact F.W_sub (hσW t ⟨h1.trans h2, h3⟩)) h2
    rw [zero_add, zero_add] at this
    exact push_rel this
  have hT := ht.comp hσ0
  have hL0 : L 0 = 0 := tendsto_nhds_unique (tendsto_pi_nhds.1 hL 0) hT
  refine ⟨fun j => L j.succ, tendsto_pi_nhds.2 fun i => ?_⟩
  refine Fin.cases ht (fun j => ?_) i
  rw [vc_succ, tendsto_iff_seq_tendsto]
  intro x hx
  obtain ⟨hx1, hx2⟩ := tendsto_nhdsWithin_iff.1 hx
  obtain ⟨N, hN⟩ := eventually_atTop.1 hx2
  rw [← tendsto_add_atTop_iff_nat N, Metric.tendsto_atTop]
  intro ε hε
  have h1 := ((tendsto_pi_nhds.1 hL j.succ).eventually (Metric.ball_mem_nhds _ (half_pos hε))).and
    (((K.rad_tendsto j hT).eventually (gt_mem_nhds (half_pos hε))).and (Ioo_mem_nhdsGT hR))
  obtain ⟨v, h2, h3, h4⟩ := h1.exists
  have h5 := H.near_step (x := fun k => x (k + N)) (fun k => hN _ (Nat.le_add_left _ _))
    (hx1.comp (tendsto_add_atTop_nat N)) h4.1 (by rw [zero_add]; exact F.W_sub (hσW v h4))
  obtain ⟨N', hN'⟩ := eventually_atTop.1 h5
  refine ⟨N', fun k hk => ?_⟩
  obtain ⟨_, γ, hγ⟩ := hN' k hk
  have h6 := K.dx_le hS (OChart.push hγ) j
  rw [zero_add] at h6
  have h7 := K.rad_nonneg j (t := F.ψ (x (k + N)) 0) (le_of_lt (hS (F.maps _ (hN _ (Nat.le_add_left _ _)))))
  have h8 := abs_lt.1 (show |F.ψ (v • e0) j.succ - L j.succ| < ε / 2 from h2)
  simp only [Function.comp] at h3
  have h9 := abs_le.1 h6
  change |F.ψ (x (k + N)) j.succ - L j.succ| < ε
  rw [abs_lt]; constructor <;> linarith [h8.1, h8.2, h9.1, h9.2]

end SCorner

end Flrw.Gen
