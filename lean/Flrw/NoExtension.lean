import Flrw.Boundary
import Flrw.Assembly

/-! # Flat FLRW `a = t^p`, `0 < p < 1`, `n ≥ 2`, has no continuous extension

F1 and Lemma 4 of `feedback/VOLUME_BLIND.md`, R1 of `feedback/REVIEW_VOLUME_BLIND.md`, the
construction of a `BoundaryChart` from a `LocalExtension`, and the theorem `no_local_extension`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {p : ℝ}

/-- An oriented chart, a cube, with `g(0) = m₀` and a boundary point at `0`. -/
structure Corner (F : OChart n p) (R : ℝ) : Prop where
  R_pos : 0 < R
  U_eq : F.U = Metric.ball 0 R
  zero : F.g 0 = ηL
  not_mem : 0 ∉ F.W
  mem_cl : 0 ∈ closure F.W

namespace Corner

variable {F : OChart n p} {R : ℝ} (H : Corner F R)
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
theorem vert_mem (h0 : 0 < p) (h1 : p < 1) {s : ℝ} (hs : 0 < s) (hsR : s < R / 2) :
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
  have := OChart.stay h0 h1 hγ hXW 1 (by simp)
  rwa [hγ.tgt] at this

theorem vertW (h0 : 0 < p) (h1 : p < 1) {s s' : ℝ} (hs0 : 0 < s) (hs : s < s') (hR : s' < R / 2) :
    ∃ α, TL F.g F.W α (s • e0) (s' • e0) :=
  ⟨_, (H.vert hs0.le hs hR).mono (OChart.stay h0 h1 (H.vert hs0.le hs hR)
    (H.vert_mem h0 h1 hs0 (hs.trans hR)))⟩

/-- **Lemma 4(a).** A point `z` in the future of the boundary point is in FLRW, and it is in the
future of `s e₀` for small `s`. -/
theorem enter (h0 : 0 < p) (h1 : p < 1) {c : ℝ → V n} {z : V n} (hc : TL F.g F.U c 0 z) :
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
    exact ⟨_, (hseg _ a1 a2).mono (OChart.stay h0 h1 (hseg _ a1 a2) (H.vert_mem h0 h1 a3.1 a3.2))⟩
  have hcτ : c τ ∈ F.W := by
    obtain ⟨s, α, hα⟩ := hev.exists
    rw [← hα.tgt]; exact hα.mem 1 (by simp)
  have hrest := hc.sub h4.le h5 le_rfl
  rw [hc.tgt] at hrest
  have hrW := hrest.mono (OChart.stay h0 h1 hrest hcτ)
  refine ⟨by rw [← hrW.tgt]; exact hrW.mem 1 (by simp), hev.mono fun s ⟨α, hα⟩ => ?_⟩
  obtain ⟨β, hβ, _⟩ := hα.trans hrW
  exact ⟨β, hβ⟩

/-- **Lemma 4(c).** The FLRW coordinates of `s e₀` converge to a point `(0,x₀)` of the big bang. -/
theorem exists_apex (h0 : 0 < p) (h1 : p < 1) : ∃ x₀ : Fin n → ℝ,
    Tendsto (fun s : ℝ => toConf p (F.ψ (s • e0))) (𝓝[>] 0) (𝓝 (apex x₀)) ∧
      ∀ s ∈ Ioo 0 (R / 2), Fut (toConf p (F.ψ (s • e0)) - apex x₀) := by
  have hR := half_pos H.R_pos
  let z : ℝ → V n := fun s => toConf p (F.ψ (s • e0))
  have inc : ∀ s s' : ℝ, 0 < s → s < s' → s' < R / 2 → Fut (z s' - z s) := fun s s' a b c => by
    obtain ⟨α, hα⟩ := H.vertW h0 h1 a b c
    exact ((OChart.push hα).toConf h1).fut
  have zpos : ∀ s ∈ Ioo 0 (R / 2), 0 < z s 0 := fun s hs =>
    toConf_mem h1 (F.maps _ (H.vert_mem h0 h1 hs.1 hs.2))
  obtain ⟨L, hL⟩ := exists_limit (f := fun t => -z (R / 2 * (1 - t))) (B := 0)
    (fun s hs t ht hst => by
      rcases hst.eq_or_lt with rfl | hst
      · rw [sub_self]; exact CFut.zero
      · have := inc (R / 2 * (1 - t)) (R / 2 * (1 - s)) (mul_pos hR (by linarith [ht.2]))
          (by nlinarith) (by nlinarith [hs.1])
        rw [neg_sub_neg]; exact this.cfut)
    (fun t ht => by
      have := zpos (R / 2 * (1 - t)) ⟨mul_pos hR (by linarith [ht.2]), by nlinarith [ht.1]⟩
      simp only [Pi.neg_apply]; linarith)
  have hlim : Tendsto z (𝓝[>] 0) (𝓝 (-L)) := by
    have h2 : Tendsto (fun s : ℝ => 1 - s / (R / 2)) (𝓝[>] 0) (𝓝[<] 1) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Continuous fun s : ℝ => 1 - s / (R / 2) := by fun_prop
        simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with s hs
        have : 0 < s / (R / 2) := div_pos hs hR
        change 1 - s / (R / 2) < 1; linarith
    refine (hL.comp h2).neg.congr fun s => ?_
    simp only [Function.comp, neg_neg]
    rw [sub_sub_cancel, mul_div_cancel₀ _ hR.ne']
  have hIoo : Ioo 0 (R / 2) ∈ 𝓝[>] (0 : ℝ) := Ioo_mem_nhdsGT hR
  have hL0 : (-L) 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => H.not_mem ?_) (ge_of_tendsto (tendsto_pi_nhds.1 hlim 0) ?_)
    · obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hR
      have hu1 : Tendsto u atTop (𝓝[>] 0) :=
        tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
      refine F.closed (fun k => u k • e0) 0 (ofConf p (-L))
        (fun k => H.vert_mem h0 h1 (hu k).1 (hu k).2) ((tendsto_smul_zero _).comp hu1) H.zero_mem
        (ofConf_mem h1 h) ?_
      refine ((ofConf_good h1 h).1.continuousAt.tendsto.comp (hlim.comp hu1)).congr fun k => ?_
      exact ofConf_toConf h1 (F.maps _ (H.vert_mem h0 h1 (hu k).1 (hu k).2))
    · filter_upwards [hIoo] with s hs using (zpos s hs).le
  have hap : apex (fun i : Fin n => (-L) i.succ) = -L := by
    funext i
    refine Fin.cases ?_ (fun j => ?_) i
    · rw [hL0]; rfl
    · rfl
  refine ⟨fun i => (-L) i.succ, by rw [hap]; exact hlim, fun s hs => ?_⟩
  rw [hap]
  have h3 : CFut (z (s / 2) - -L) := by
    refine isClosed_cfut.mem_of_tendsto (hlim.const_sub (z (s / 2))) ?_
    filter_upwards [Ioo_mem_nhdsGT (half_pos hs.1)] with s' hs'
    exact (inc s' (s / 2) hs'.1 hs'.2 (by linarith [hs.1, hs.2])).cfut
  have h4 := fut_add (inc (s / 2) s (half_pos hs.1) (by linarith [hs.1]) hs.2) h3
  rwa [sub_add_sub_cancel] at h4

section apex
variable {x₀ : Fin n → ℝ}
  (hlim : Tendsto (fun s : ℝ => toConf p (F.ψ (s • e0))) (𝓝[>] 0) (𝓝 (apex x₀)))
  (hap : ∀ s ∈ Ioo 0 (R / 2), Fut (toConf p (F.ψ (s • e0)) - apex x₀))

include hap in
theorem mem_horizon_of (h0 : 0 < p) (h1 : p < 1) {c : ℝ → V n} {z : V n}
    (hc : TL F.g F.U c 0 z) : F.ψ z ∈ horizon p x₀ := by
  obtain ⟨hz, hev⟩ := H.enter h0 h1 hc
  obtain ⟨s, ⟨α, hα⟩, hs⟩ := (hev.and (Ioo_mem_nhdsGT (half_pos H.R_pos))).exists
  refine (mem_horizon h1 (F.maps z hz)).2 ?_
  have := fut_add ((OChart.push hα).toConf h1).fut (hap s hs).cfut
  rwa [sub_add_sub_cancel] at this

include hlim in
/-- **Lemma 2 with repair R1.** FLRW timelike curves from a point `A` in the future of `(0,x₀)` to
`P_r = r e₀` stay in the chart, also if they are continued to the past up to some `s e₀`. -/
theorem capture (h0 : 0 < p) (h1 : p < 1) {r : ℝ} (hr : r ∈ Ioo 0 (R / 20)) {A : V n}
    (hA : A ∈ horizon p x₀) {β : ℝ → V n} (hβ : TL (flrw p) (pos n) β A (F.ψ (r • e0))) :
    (∀ t ∈ Icc (0 : ℝ) 1, β t ∈ F.ψ '' F.W) ∧ ∃ s ∈ Ioo 0 r, ∃ a,
      TL (flrw p) (pos n) a (F.ψ (s • e0)) A ∧ ∀ t ∈ Icc (0 : ℝ) 1, a t ∈ F.ψ '' F.W := by
  have hR := H.R_pos
  have hf := (mem_horizon h1 hA.1).1 hA
  have hc : Continuous fun Y : V n => toConf p A - Y := by fun_prop
  have ho : {Y : V n | Fut (toConf p A - Y)} ∈ 𝓝 (apex x₀) := (isOpen_fut hc).mem_nhds hf
  obtain ⟨s, h2, hs⟩ := ((hlim.eventually_mem ho).and (Ioo_mem_nhdsGT hr.1)).exists
  have hsW := H.vert_mem h0 h1 hs.1 (by linarith [hs.2, hr.2])
  obtain ⟨a, ha⟩ := (flrw_chron h1 (F.maps _ hsW) hA.1).2 h2
  obtain ⟨β', hβ', i1, i2⟩ := ha.trans hβ
  obtain ⟨α, hα⟩ := H.vertW h0 h1 hs.1 hs.2 (by linarith [hr.2])
  have hU : Metric.closedBall (0 : V n) (10 * (R / 20)) ⊆ F.U := by
    rw [H.U_eq]; exact Metric.closedBall_subset_ball (by linarith)
  have hh := OChart.homotopy h1 (c := 0) hU
    (by rw [sub_zero]; exact (norm_e0 hs.1.le).trans (by linarith [hs.2, hr.2]))
    (by rw [sub_zero]; exact (norm_e0 hr.1.le).trans (by linarith [hr.2])) hα hβ'
  refine ⟨fun t ht => ?_, s, hs, a, ha, fun t ht => ?_⟩
  · obtain ⟨τ, hτ, e⟩ := i2 t ht; rw [← e]; exact hh τ hτ
  · obtain ⟨τ, hτ, e⟩ := i1 t ht; rw [← e]; exact hh τ hτ

end apex

/-- **The boundary chart of a continuous extension.** All fields are proved. -/
theorem boundaryChart (h0 : 0 < p) (h1 : p < 1) : Nonempty (BoundaryChart n p) := by
  obtain ⟨x₀, hlim, hap⟩ := H.exists_apex h0 h1
  have hR := H.R_pos
  have hP : ∀ r ∈ Ioo 0 (R / 20), ∃ γ, TL F.g F.U γ 0 (r • (e0 : V n)) := fun r hr => by
    have := H.vert le_rfl hr.1 (by linarith [hr.2])
    rw [zero_smul] at this; exact ⟨_, this⟩
  have hPW : ∀ r ∈ Ioo 0 (R / 20), r • (e0 : V n) ∈ F.W := fun r hr =>
    H.vert_mem h0 h1 hr.1 (by linarith [hr.2])
  have hexit : ∀ r ∈ Ioo 0 (R / 20), ∀ X ∈ dia F.g F.U (r • e0), X ∈ F.W ∧
      ∀ Y γ, TL F.g F.U γ X Y → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ F.W := fun r _ X hX => by
    obtain ⟨⟨γ, hγ⟩, _⟩ := hX
    have := (H.enter h0 h1 hγ).1
    exact ⟨this, fun Y c hc => OChart.stay h0 h1 hc this⟩
  have hup : ∀ r ∈ Ioo 0 (R / 20), ∀ X ∈ dia F.g F.U (r • e0), F.ψ X ∈ horizon p x₀ ∧
      ∃ γ, TL (flrw p) (pos n) γ (F.ψ X) (F.ψ (r • e0)) := fun r hr X hX => by
    obtain ⟨⟨γ, hγ⟩, c, hc⟩ := id hX
    exact ⟨H.mem_horizon_of hap h0 h1 hγ, _, OChart.push (hc.mono ((hexit r hr X hX).2 _ c hc))⟩
  exact ⟨{
    U := F.U
    g := F.g
    chart := H.nearMinkowski
    W := F.W
    ψ := F.ψ
    χ := F.χ
    isom := fun z hz => ⟨F.smooth z hz, F.maps z hz, ExtChart.χ_ψ hz, fun v hv =>
      ⟨F.orient z hz v hv, F.isometry z hz v v⟩⟩
    isom_inv := fun z hz => ⟨(ExtChart.χ_good hz).2.1, fun v hv =>
      ⟨(OChart.pull_vec hz hv).1.1, (OChart.pull_vec hz hv).2⟩⟩
    W_sub := F.W_sub
    x₀ := x₀
    r₀ := R / 20
    r₀_pos := by positivity
    first_exit := hexit
    homotopy := fun r hr X hX Y hY γ hγ t ht => by
      obtain ⟨hXh, _⟩ := hup r hr X hX
      obtain ⟨_, c, hc⟩ := hup r hr Y hY
      obtain ⟨β, hβ, i1, _⟩ := hγ.trans hc
      obtain ⟨τ, hτ, e⟩ := i1 t ht
      rw [← e]; exact (H.capture hlim h0 h1 hr hXh hβ).1 τ hτ
    vertex := fun r hr => by
      obtain ⟨γ, hγ⟩ := hP r hr
      exact H.mem_horizon_of hap h0 h1 hγ
    diamond := fun r hr => by
      refine Subset.antisymm ?_ ?_
      · rintro _ ⟨X, hX, rfl⟩; exact hup r hr X hX
      · rintro Z ⟨hZ, β, hβ⟩
        obtain ⟨hβW, s, hs, a, ha, haW⟩ := H.capture hlim h0 h1 hr hZ hβ
        obtain ⟨X, hX, e⟩ : Z ∈ F.ψ '' F.W := by rw [← hβ.src]; exact hβW 0 (by simp)
        have b1 := (OChart.pull hβ hβW).1
        have b2 := (OChart.pull ha haW).1
        have hsR : s < R / 2 := by linarith [hs.2, hr.2]
        rw [← e, ExtChart.χ_ψ hX, ExtChart.χ_ψ (hPW r hr)] at b1
        rw [← e, ExtChart.χ_ψ hX, ExtChart.χ_ψ (H.vert_mem h0 h1 hs.1 hsR)] at b2
        have b3 := H.vert le_rfl hs.1 hsR
        rw [zero_smul] at b3
        obtain ⟨c, hc, _⟩ := b3.trans (b2.mono fun t ht => F.W_sub (b2.mem t ht))
        exact ⟨X, ⟨⟨c, hc⟩, _, b1.mono fun t ht => F.W_sub (b1.mem t ht)⟩, e⟩ }⟩

end Corner

/-- A continuous extension has a `BoundaryChart`, in every dimension `n`. -/
theorem LocalExtension.boundaryChart (E : LocalExtension n p) (h0 : 0 < p) (h1 : p < 1) :
    Nonempty (BoundaryChart n p) := by
  obtain ⟨F, R, hR, hU, hg, hn, hc⟩ := E.exists_ochart
  exact Corner.boundaryChart ⟨hR, hU, hg, hn, hc⟩ h0 h1

/-- **Flat FLRW with `a(t) = t^p`, `0 < p < 1`, in `n ≥ 2` space dimensions has no continuous
extension.** There is no further hypothesis. -/
theorem no_local_extension (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    ¬ Nonempty (LocalExtension n p) := fun ⟨E⟩ =>
  (E.boundaryChart h0 h1).elim (no_boundary_chart hn h0 h1).false

end Flrw
