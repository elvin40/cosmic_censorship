import Flrw.GenBoundary

/-! # A criterion for the absence of continuous extensions of a general metric

`(M,𝔥)`: a metric on a subset `M` of `ℝ^(1+n)`. No symmetry, field equation, or explicit form of `𝔥` is
used. The criterion has two hypotheses:
* (H-a) `Causal M 𝔥` (`Flrw/GenChart.lean`);
* (H-b) `Obstructed M 𝔥 σ` for each past end `σ`: some configuration of points in the diamonds of
  `σ` has rescaled separations with a limit that has no isometric image in Minkowski space.

`LocalExtension.exists_end` is Theorem B′ of `feedback/VOLUME_BLIND.md` (form R6 of the review) with a
weaker hypothesis: only a part of the diamond is used, only pointwise limits, and no bijection. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {M : Set (V n)} {𝔥 : Met n}

/-- Time separation of `(M,𝔥)`. -/
noncomputable abbrev tsep (𝔥 : Met n) (M : Set (V n)) : V n → V n → ℝ := sep 𝔥 M fun _ => 1

theorem length_nonneg (γ : ℝ → V n) : 0 ≤ length 𝔥 (fun _ => 1) γ :=
  intervalIntegral.integral_nonneg zero_le_one fun _ _ => mul_nonneg zero_le_one (Real.sqrt_nonneg _)

/-- The points of `M` after some `σ(s)`, `0 < s < r`, and before `σ(r)`. -/
def endDia (M : Set (V n)) (𝔥 : Met n) (σ : ℝ → V n) (r : ℝ) : Set (V n) :=
  {z | (∃ s ∈ Ioo 0 r, ∃ γ, TL 𝔥 M γ (σ s) z) ∧ ∃ γ, TL 𝔥 M γ z (σ r)}

/-- **A past end of `(M,𝔥)`** that a boundary point can have: a timelike curve `σ(s)`, `s → 0`, without
limit in `M`, on which the separation is asymptotic to the parameter. -/
structure PastEnd (M : Set (V n)) (𝔥 : Met n) (σ : ℝ → V n) : Prop where
  curve : ∃ r₀ > 0, ∀ s s' : ℝ, 0 < s → s < s' → s' < r₀ →
    TL 𝔥 M (fun τ => σ (s + (s' - s) * τ)) (σ s) (σ s')
  inext : ¬ ∃ P ∈ M, Tendsto σ (𝓝[>] 0) (𝓝 P)
  unit : ∀ a b : ℝ, 0 < a → a < b → b < 1 →
    Tendsto (fun r => r⁻¹ * tsep 𝔥 M (σ (r * a)) (σ (r * b))) (𝓝[>] 0) (𝓝 (b - a))

/-- **(H-b)** Points `G r z`, `z ∈ Z`, of the diamond of `σ` at `σ(r)`, a scale `ρ r ≥ c r`, and a limit
`δ` of the separations divided by `ρ r`, along some sequence (filter) `r → 0`, such that no map `g`
into Minkowski space satisfies `d₀(g z, g w) = μ δ(z,w)` with a constant `μ > 0`. -/
def Obstructed (M : Set (V n)) (𝔥 : Met n) (σ : ℝ → V n) : Prop :=
  ∃ (Z : Type) (l : Filter ℝ) (G : ℝ → Z → V n) (ρ : ℝ → ℝ) (c : ℝ) (δ : Z → Z → ℝ),
    l.NeBot ∧ l ≤ 𝓝[>] 0 ∧ 0 < c ∧ (∀ᶠ r in l, c * r ≤ ρ r) ∧
    (∀ z, ∀ᶠ r in l, G r z ∈ endDia M 𝔥 σ r) ∧
    (∀ z w, Tendsto (fun r => (ρ r)⁻¹ * tsep 𝔥 M (G r z) (G r w)) l (𝓝 (δ z w))) ∧
    ¬ ∃ (g : Z → V n) (μ : ℝ), 0 < μ ∧ ∀ z w, d0 (g z) (g w) = μ * δ z w

namespace Corner

variable {F : OChart M 𝔥} {R : ℝ} (H : Corner F R)
include H

/-- **Lemma 2 with repair R1.** Curves of `(M,𝔥)` between two points of the vertical segment stay in the
chart. -/
theorem capture (hC : Causal M 𝔥) {s r : ℝ} (hs : 0 < s) (hsr : s < r) (hr : r < R / 20)
    {c : ℝ → V n} (hc : TL 𝔥 M c (F.ψ (s • e0)) (F.ψ (r • e0))) :
    ∀ t ∈ Icc (0 : ℝ) 1, c t ∈ F.ψ '' F.W := by
  have hR := H.R_pos
  obtain ⟨α, hα⟩ := H.vertW hC hs hsr (by linarith)
  have hU : Metric.closedBall (0 : V n) (10 * (R / 20)) ⊆ F.U := by
    rw [H.U_eq]; exact Metric.closedBall_subset_ball (by linarith)
  exact OChart.homotopy hC (c := 0) hU (by rw [sub_zero]; exact (norm_e0 hs.le).trans (by linarith))
    (by rw [sub_zero]; exact (norm_e0 (hs.trans hsr).le).trans (by linarith)) hα hc

/-- **Lemma 4(d).** A point of the diamond of `σ(s) = ψ(s e₀)` is in the chart, and there it is in the
diamond of the boundary point. -/
theorem endDia_sub (hC : Causal M 𝔥) {r : ℝ} (hr : r ∈ Ioo 0 (R / 20)) {A : V n}
    (hA : A ∈ endDia M 𝔥 (fun s => F.ψ (s • e0)) r) :
    A ∈ F.ψ '' F.W ∧ F.χ A ∈ dia F.g F.U (r • e0) := by
  obtain ⟨⟨s, hs, a, ha⟩, β, hβ⟩ := hA
  have hR := H.R_pos
  obtain ⟨c, hc, i1, i2⟩ := ha.trans hβ
  have hcap := H.capture hC hs.1 hs.2 hr.2 hc
  have haW : ∀ t ∈ Icc (0 : ℝ) 1, a t ∈ F.ψ '' F.W := fun t ht => by
    obtain ⟨τ, hτ, e⟩ := i1 t ht; rw [← e]; exact hcap τ hτ
  have hβW : ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ F.ψ '' F.W := fun t ht => by
    obtain ⟨τ, hτ, e⟩ := i2 t ht; rw [← e]; exact hcap τ hτ
  have b1 := (OChart.pull hβ hβW).1
  have b2 := (OChart.pull ha haW).1
  have hsR : s < R / 2 := by linarith [hs.2, hr.2]
  rw [ExtChart.χ_ψ (H.vert_mem hC hr.1 (by linarith [hr.2]))] at b1
  rw [ExtChart.χ_ψ (H.vert_mem hC hs.1 hsR)] at b2
  have b3 := H.vert le_rfl hs.1 hsR
  rw [zero_smul] at b3
  obtain ⟨c', hc', _⟩ := b3.trans (b2.mono fun t ht => F.W_sub (b2.mem t ht))
  exact ⟨by rw [← hβ.src]; exact hβW 0 (by simp),
    ⟨c', hc'⟩, _, b1.mono fun t ht => F.W_sub (b1.mem t ht)⟩

/-- **Formula (2).** The separations of the chart and of `(M,𝔥)` agree on the diamond. -/
theorem sep_eq (hC : Causal M 𝔥) {r : ℝ} (hr : r ∈ Ioo 0 (R / 20)) {X Y : V n}
    (hX : X ∈ dia F.g F.U (r • e0)) (hY : Y ∈ dia F.g F.U (r • e0)) :
    tsep 𝔥 M (F.ψ X) (F.ψ Y) = tsep F.g F.U X Y := by
  obtain ⟨⟨a, ha⟩, _⟩ := hX
  obtain ⟨⟨b, hb⟩, c, hc⟩ := hY
  obtain ⟨hXW, hev⟩ := H.enter hC ha
  have hYW := (H.enter hC hb).1
  have hcW := hc.mono (OChart.stay hC hc hYW)
  have := sep_transport (g := F.g) (g' := 𝔥) (U := F.U) (U' := M) (R := F.W)
    (R' := F.ψ '' F.W) (Ω := fun _ => 1) (Ω' := fun _ => 1) (φ := F.ψ) (ψ := F.χ) (x := X) (y := Y)
    (B := d0 (scale (1 / 2) X) (scale (1 / 2) Y)) one_pos
    (fun γ hγ => hγ.length_le_scale (by norm_num) le_rfl fun t ht => F.near _ (hγ.mem t ht))
    (fun γ hγ => OChart.stay hC hγ hXW)
    (fun γ hγ t ht => by
      obtain ⟨s, ⟨α, hα⟩, hs⟩ := (hev.and (Ioo_mem_nhdsGT hr.1)).exists
      obtain ⟨β, hβ, i1, _⟩ := hγ.trans (OChart.push hcW)
      obtain ⟨β', hβ', _, i2⟩ := (OChart.push hα).trans hβ
      obtain ⟨τ, hτ, e⟩ := i1 t ht
      obtain ⟨τ', hτ', e'⟩ := i2 τ hτ
      rw [← e, ← e']; exact H.capture hC hs.1 hs.2 hr.2 hβ' τ' hτ')
    (fun z hz => ⟨F.smooth z hz, F.maps z hz, fun v hv => ⟨OChart.push_vec hz hv, by
      rw [F.isometry z hz]; ring⟩⟩)
    (by
      rintro _ ⟨z, hz, rfl⟩
      refine ⟨(ExtChart.χ_good hz).2.1, by rw [ExtChart.χ_ψ hz]; exact F.W_sub hz, fun v hv => ?_⟩
      obtain ⟨b1, b2⟩ := OChart.pull_vec hz hv
      rw [ExtChart.χ_ψ hz]
      exact ⟨b1, by rw [b2]; ring⟩)
    (ExtChart.χ_ψ hXW) (ExtChart.χ_ψ hYW) (fun _ _ => zero_le_one)
  rw [tsep, this.2, one_mul]

theorem pastEnd (hC : Causal M 𝔥) : PastEnd M 𝔥 fun s => F.ψ (s • e0) where
  curve := by
    refine ⟨R / 2, half_pos H.R_pos, fun s s' hs hss hs' => ?_⟩
    have := OChart.push ((H.vert hs.le hss hs').mono
      (OChart.stay hC (H.vert hs.le hss hs') (H.vert_mem hC hs (hss.trans hs'))))
    refine (?_ : (fun τ : ℝ => F.ψ ((s + (s' - s) * τ) • e0)) = _) ▸ this
    funext τ; simp only [Function.comp]; congr 1; module
  inext := by
    rintro ⟨P, hP, hl⟩
    have hR := half_pos H.R_pos
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hR
    have hu1 : Tendsto u atTop (𝓝[>] 0) :=
      tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
    exact H.not_mem (F.closed (fun k => u k • e0) 0 P (fun k => H.vert_mem hC (hu k).1 (hu k).2)
      ((tendsto_smul_zero _).comp hu1) H.zero_mem hP (hl.comp hu1))
  unit a b ha hab hb := by
    have ma : a • (e0 : V n) ∈ diamond n := smul_e0_mem ha (hab.trans hb)
    have mb : b • (e0 : V n) ∈ diamond n := smul_e0_mem (ha.trans hab) hb
    have hle : len (e0 : V n) = 1 := by rw [len, η_e0]; simp
    have e : d0 (a • (e0 : V n)) (b • e0) = b - a := by
      rw [d0_of_fut (by rw [← sub_smul]; exact fut_e0.smul (sub_pos.2 hab)), ← sub_smul,
        len_smul _ (sub_pos.2 hab).le, hle, mul_one]
    have ball : ∀ x : ℝ, 0 < x → x < 1 → x • (e0 : V n) ∈ Metric.closedBall (0 : V n) 2 :=
      fun x h0 h1 => by
        rw [mem_closedBall_zero_iff]; exact (norm_e0 h0.le).trans (by linarith)
    have t := (H.nearMinkowski.contConv _ (ball a ha (hab.trans hb)) _ (ball b (ha.trans hab) hb)).comp
      (tendsto_id.prodMk ((tendsto_const_nhdsWithin (ball a ha (hab.trans hb))).prodMk
        (tendsto_const_nhdsWithin (ball b (ha.trans hab) hb))))
    rw [e] at t
    refine t.congr' ?_
    filter_upwards [H.nearMinkowski.mem_dia ma, H.nearMinkowski.mem_dia mb,
      Ioo_mem_nhdsGT (show (0 : ℝ) < R / 20 by linarith [H.R_pos])] with r h1 h2 hr
    simp only [Function.comp, id, mul_smul]
    rw [H.sep_eq hC hr h1 h2]

/-- **The limit map.** Rescaled separations in the diamonds of the end have limits in Minkowski space. -/
theorem limit_map (hC : Causal M 𝔥) {Z : Type*} {l : Filter ℝ} [l.NeBot] (hl : l ≤ 𝓝[>] 0)
    {G : ℝ → Z → V n} (hG : ∀ z, ∀ᶠ r in l, G r z ∈ endDia M 𝔥 (fun s => F.ψ (s • e0)) r) :
    ∃ (𝒰 : Ultrafilter ℝ) (g : Z → V n), (𝒰 : Filter ℝ) ≤ l ∧ (∀ z, g z ∈ cdia n) ∧
      ∀ z w, Tendsto (fun r => r⁻¹ * tsep 𝔥 M (G r z) (G r w)) 𝒰 (𝓝 (d0 (g z) (g w))) := by
  let 𝒰 : Ultrafilter ℝ := Ultrafilter.of l
  have hU : (𝒰 : Filter ℝ) ≤ l := Ultrafilter.of_le l
  have hU0 := hU.trans hl
  have hr : ∀ᶠ r in (𝒰 : Filter ℝ), r ∈ Ioo 0 (R / 20) :=
    Eventually.filter_mono hU0 (Ioo_mem_nhdsGT (by linarith [H.R_pos]))
  let X : Z → ℝ → V n := fun z r => r⁻¹ • F.χ (G r z)
  have eX : ∀ z r, r ∈ Ioo 0 (R / 20) → r • X z r = F.χ (G r z) := fun z r hr => by
    simp only [X]; rw [smul_smul, mul_inv_cancel₀ hr.1.ne', one_smul]
  have hX : ∀ z, ∀ᶠ r in (𝒰 : Filter ℝ), r • X z r ∈ dia F.g F.U (r • e0) ∧ F.ψ (F.χ (G r z)) = G r z :=
    fun z => by
      filter_upwards [hr, (hG z).filter_mono hU] with r hr h
      obtain ⟨h1, h2⟩ := H.endDia_sub hC hr h
      rw [eX z r hr]; exact ⟨h2, (F.χ_mem h1).2⟩
  have hXb : ∀ z, ∀ᶠ r in (𝒰 : Filter ℝ), X z r ∈ Metric.closedBall (0 : V n) 2 := fun z => by
    filter_upwards [hr, hX z] with r hr h
    rw [mem_closedBall_zero_iff]; exact H.nearMinkowski.dia_bdd hr.1 h.1
  choose g hg hgl using fun z => exists_lim (𝒰 := 𝒰) (isCompact_closedBall (0 : V n) 2) (X z) (hXb z)
  refine ⟨𝒰, g, hU, fun z => ?_, fun z w => ?_⟩
  · exact mem_of_freq (l := 𝓝[>] (0 : ℝ)) (A := fun r => {Y | r • Y ∈ dia F.g F.U (r • e0)}) hU0
      (fun y hy => H.nearMinkowski.limit_mem hy) (X z) (g z) ((hX z).mono fun r h => h.1) (hgl z)
  · have t := (H.nearMinkowski.contConv _ (hg z) _ (hg w)).comp
      ((tendsto_id.mono_right hU0).prodMk ((tendsto_nhdsWithin_iff.2 ⟨hgl z, hXb z⟩).prodMk
        (tendsto_nhdsWithin_iff.2 ⟨hgl w, hXb w⟩)))
    refine t.congr' ?_
    filter_upwards [hr, hX z, hX w] with r hr h1 h2
    simp only [Function.comp, id]
    change r⁻¹ * tsep F.g F.U (r • X z r) (r • X w r) = _
    rw [← H.sep_eq hC hr h1.1 h2.1, eX z r hr, eX w r hr, h1.2, h2.2]

end Corner

/-- **The necessary condition.** A continuous extension of `(M,𝔥)` gives a past end `σ` that is not
obstructed: each limit `δ` of rescaled separations in the diamonds of `σ` is the Minkowski separation of
some points of the closed unit diamond, up to a constant factor. -/
theorem LocalExtension.exists_end (hC : Causal M 𝔥) (E : LocalExtension M 𝔥) :
    ∃ σ, PastEnd M 𝔥 σ ∧ ¬ Obstructed M 𝔥 σ := by
  obtain ⟨F, R, hR, hU, hg, hn, hc⟩ := E.exists_ochart hC
  have H : Corner F R := ⟨hR, hU, hg, hn, hc⟩
  refine ⟨_, H.pastEnd hC, ?_⟩
  rintro ⟨Z, l, G, ρ, c, δ, hl, hl0, hc, hρ, hG, hδ, hno⟩
  obtain ⟨𝒰, g, hUl, _, hlim⟩ := H.limit_map hC hl0 hG
  have hU0 : ∀ᶠ r in (𝒰 : Filter ℝ), 0 < r := Eventually.filter_mono (hUl.trans hl0) self_mem_nhdsWithin
  by_cases h0 : ∀ z w, δ z w = 0
  · refine hno ⟨fun _ => 0, 1, one_pos, fun z w => ?_⟩
    rw [h0, d0_eq_zero (by rw [sub_self]; exact fun h => by simpa using h.1), mul_zero]
  push Not at h0
  obtain ⟨z₁, w₁, h1⟩ := h0
  have hν : Tendsto (fun r => r⁻¹ * ρ r) 𝒰 (𝓝 (d0 (g z₁) (g w₁) / δ z₁ w₁)) := by
    have t := (hlim z₁ w₁).div ((hδ z₁ w₁).mono_left hUl) h1
    refine t.congr' ?_
    filter_upwards [((hδ z₁ w₁).mono_left hUl).eventually_ne h1] with r hr
    have h2 := left_ne_zero_of_mul hr
    have h3 := right_ne_zero_of_mul hr
    have h4 : ρ r ≠ 0 := fun h => h2 (by rw [h, inv_zero])
    simp only [Pi.div_apply]; field_simp
  refine hno ⟨g, _, hc.trans_le (ge_of_tendsto hν ?_), fun z w => ?_⟩
  · filter_upwards [hU0, hρ.filter_mono hUl] with r h2 h3
    rw [← div_eq_inv_mul, le_div_iff₀ h2]; exact h3
  · refine tendsto_nhds_unique (hlim z w) ((hν.mul ((hδ z w).mono_left hUl)).congr' ?_)
    filter_upwards [hU0, hρ.filter_mono hUl] with r h2 h3
    have : ρ r ≠ 0 := ((mul_pos hc h2).trans_le h3).ne'
    field_simp

/-- **The criterion.** If `(M,𝔥)` has the causal facts (H-a), and each past end is obstructed (H-b), then
`(M,𝔥)` has no continuous extension. -/
theorem no_local_extension (hC : Causal M 𝔥) (hb : ∀ σ, PastEnd M 𝔥 σ → Obstructed M 𝔥 σ) :
    ¬ Nonempty (LocalExtension M 𝔥) := fun ⟨E⟩ => by
  obtain ⟨σ, h1, h2⟩ := E.exists_end hC
  exact h2 (hb σ h1)

end Flrw.Gen
