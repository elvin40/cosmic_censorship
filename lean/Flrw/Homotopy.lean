import Flrw.Extension

/-! # Lemma 2 of `feedback/VOLUME_BLIND.md`: interior curves do not leave the chart

The homotopy is linear in conformal coordinates `(η,x)`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {p : ℝ}

theorem eventually_differentiable {a : ℝ → V n} {l : Filter ℝ} {v : V n} (hv : Fut v)
    (h : Tendsto (deriv a) l (𝓝 v)) : ∀ᶠ s in l, DifferentiableAt ℝ a s := by
  have h0 : v ≠ 0 := by rintro rfl; simpa using hv.1
  filter_upwards [h.eventually_ne h0] with s hs
  by_contra h5; exact hs (deriv_zero_of_not_differentiableAt h5)

theorem fut_combo {v w : V n} (hv : Fut v) (hw : Fut w) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    Fut ((1 - u) • v + u • w) := by
  rcases hu.2.lt_or_eq with h | h
  · exact fut_add (hv.smul (by linarith)) (hw.cfut.smul hu.1)
  · rw [h]; simpa using hw

theorem combo_deriv {a b : ℝ → V n} {l : Filter ℝ} {v w : V n} (hv : Fut v) (hw : Fut w)
    (h : Tendsto (deriv a) l (𝓝 v)) (h' : Tendsto (deriv b) l (𝓝 w)) (u : ℝ) :
    Tendsto (deriv fun t => (1 - u) • a t + u • b t) l (𝓝 ((1 - u) • v + u • w)) := by
  refine ((h.const_smul (1 - u)).add (h'.const_smul u)).congr' ?_
  filter_upwards [eventually_differentiable hv h, eventually_differentiable hw h'] with s h1 h2
  exact ((h1.hasDerivAt.const_smul (1 - u)).add (h2.hasDerivAt.const_smul u)).deriv.symm

/-- Convex combinations of two timelike curves of Minkowski space with common endpoints. -/
theorem TL.combo {a b : ℝ → V n} {P Q : V n} (ha : TL flat (pos n) a P Q)
    (hb : TL flat (pos n) b P Q) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    TL flat (pos n) (fun t => (1 - u) • a t + u • b t) P Q := by
  have hc : ContinuousOn (fun t => (1 - u) • a t + u • b t) (Icc 0 1) := by
    have h1 := ha.cont.const_smul (1 - u)
    have h2 := hb.cont.const_smul u
    exact h1.add h2
  refine ⟨hc, ?_, ?_, fun t ht => ?_, ?_, ?_, ?_⟩
  · simp only [ha.src, hb.src]; module
  · simp only [ha.tgt, hb.tgt]; module
  · have h1 : 0 < a t 0 := ha.mem t ht
    have h2 : 0 < b t 0 := hb.mem t ht
    change 0 < (1 - u) * a t 0 + u * b t 0
    rcases hu.2.lt_or_eq with h | h
    · exact add_pos_of_pos_of_nonneg (mul_pos (by linarith) h1) (mul_nonneg hu.1 h2.le)
    · rw [h]; linarith
  · obtain ⟨S, hS, hd⟩ := ha.pw
    obtain ⟨S', hS', hd'⟩ := hb.pw
    refine ⟨S ∪ S', hS.union hS', fun t ht hts => ?_⟩
    rw [mem_union, not_or] at hts
    exact ((hd t ht hts.1).const_smul (1 - u)).add ((hd' t ht hts.2).const_smul u)
  · intro t ht
    obtain ⟨v, hv, hl⟩ := ha.right t ht
    obtain ⟨w, hw, hl'⟩ := hb.right t ht
    exact ⟨_, fut_combo hv hw hu, combo_deriv hv hw hl hl' u⟩
  · intro t ht
    obtain ⟨v, hv, hl⟩ := ha.left t ht
    obtain ⟨w, hw, hl'⟩ := hb.left t ht
    exact ⟨_, fut_combo hv hw hu, combo_deriv hv hw hl hl' u⟩

theorem TL.toConf {β : ℝ → V n} {P Q : V n} (h1 : p < 1) (h : TL (flrw p) (pos n) β P Q) :
    TL flat (pos n) (Flrw.toConf p ∘ β) (Flrw.toConf p P) (Flrw.toConf p Q) :=
  h.map (fun t ht => (toConf_good h1 (h.mem t ht)).1) (fun t ht => (toConf_good h1 (h.mem t ht)).2.1)
    (fun t ht v hv => ((toConf_good h1 (h.mem t ht)).2.2 v hv).1)

theorem TL.ofConf {β : ℝ → V n} {P Q : V n} (h1 : p < 1) (h : TL flat (pos n) β P Q) :
    TL (flrw p) (pos n) (Flrw.ofConf p ∘ β) (Flrw.ofConf p P) (Flrw.ofConf p Q) :=
  h.map (fun t ht => (ofConf_good h1 (h.mem t ht)).1) (fun t ht => (ofConf_good h1 (h.mem t ht)).2.1)
    (fun t ht v hv => ((ofConf_good h1 (h.mem t ht)).2.2 v hv).1)

namespace OChart

variable {E : OChart n p}

/-- **Lemma 2.** Let `x`, `y` be close to `c` and joined by a timelike curve in `W`. Then every
timelike curve of FLRW from `x` to `y` stays in the chart. -/
theorem homotopy (h1 : p < 1) {c : V n} {r : ℝ} (hr : Metric.closedBall c (10 * r) ⊆ E.U)
    {x y : V n} (hx : ‖x - c‖ ≤ 2 * r) (hy : ‖y - c‖ ≤ 2 * r) {α β : ℝ → V n}
    (hα : TL E.g E.W α x y) (hβ : TL (flrw p) (pos n) β (E.ψ x) (E.ψ y)) :
    ∀ t ∈ Icc (0 : ℝ) 1, β t ∈ E.ψ '' E.W := by
  have hxW : x ∈ E.W := hα.src ▸ hα.mem 0 (by simp)
  have hyW : y ∈ E.W := hα.tgt ▸ hα.mem 1 (by simp)
  have hα' := push hα
  have ha := hα'.toConf h1
  have hb := hβ.toConf h1
  set a := Flrw.toConf p ∘ E.ψ ∘ α with hadef
  set b := Flrw.toConf p ∘ β with hbdef
  let H : ℝ → ℝ → V n := fun u t => (1 - u) • a t + u • b t
  have hH : ∀ u ∈ Icc (0 : ℝ) 1, TL (flrw p) (pos n) (Flrw.ofConf p ∘ H u) (E.ψ x) (E.ψ y) := by
    intro u hu
    have := (ha.combo hb hu).ofConf h1
    rwa [ofConf_toConf h1 (E.maps x hxW), ofConf_toConf h1 (E.maps y hyW)] at this
  let S : Set ℝ := {u | ∀ t ∈ Icc (0 : ℝ) 1, Flrw.ofConf p (H u t) ∈ E.ψ '' E.W}
  have hS0 : (0 : ℝ) ∈ S := fun t ht => by
    have : H 0 t = a t := by simp [H]
    rw [this, hadef, Function.comp, ofConf_toConf h1 (hα'.mem t ht)]
    exact mem_image_of_mem _ (hα.mem t ht)
  have hopen : ∀ u ∈ S ∩ Ico (0 : ℝ) 1, S ∈ 𝓝[>] u := by
    rintro u ⟨huS, hu⟩
    have hu' := Ico_subset_Icc_self hu
    refine mem_nhdsWithin_of_mem_nhds ?_
    have := isCompact_Icc.eventually_forall_of_forall_eventually (K := Icc (0 : ℝ) 1) (x₀ := u)
      (P := fun u t => t ∈ Icc (0 : ℝ) 1 → Flrw.ofConf p (H u t) ∈ E.ψ '' E.W) (fun t ht => by
        have c1 : Tendsto (fun q : ℝ × ℝ => H q.1 q.2) (𝓝 u ×ˢ 𝓝[Icc 0 1] t) (𝓝 (H u t)) := by
          have t1 : Tendsto (fun q : ℝ × ℝ => q.1) (𝓝 u ×ˢ 𝓝[Icc 0 1] t) (𝓝 u) := tendsto_fst
          have t2 := (ha.cont t ht).tendsto.comp (tendsto_snd (f := 𝓝 u) (g := 𝓝[Icc 0 1] t))
          have t3 := (hb.cont t ht).tendsto.comp (tendsto_snd (f := 𝓝 u) (g := 𝓝[Icc 0 1] t))
          exact ((t1.const_sub 1).smul t2).add (t1.smul t3)
        have c2 : ContinuousAt (Flrw.ofConf p) (H u t) :=
          (ofConf_good h1 ((ha.combo hb hu').mem t ht)).1.continuousAt
        have c3 := (c2.tendsto.comp c1).eventually_mem (ExtChart.isOpen_image.mem_nhds (huS t ht))
        rw [← nhdsWithin_univ u, ← nhdsWithin_prod_eq, eventually_nhdsWithin_iff] at c3
        filter_upwards [c3] with q hq hq2 using hq ⟨mem_univ _, hq2⟩)
    filter_upwards [this] with u' hu' t ht using hu' t ht ht
  have hclosed : IsClosed (S ∩ Icc 0 1) := by
    refine IsSeqClosed.isClosed fun u u₀ hu hlim => ?_
    have hu₀ : u₀ ∈ Icc (0 : ℝ) 1 := isClosed_Icc.mem_of_tendsto hlim (.of_forall fun k => (hu k).2)
    refine ⟨fun t ht => ?_, hu₀⟩
    have hP : Flrw.ofConf p (H u₀ t) ∈ pos n := (hH u₀ hu₀).mem t ht
    have hcont : Tendsto (fun k => Flrw.ofConf p (H (u k) t)) atTop (𝓝 (Flrw.ofConf p (H u₀ t))) := by
      have c2 : ContinuousAt (Flrw.ofConf p) (H u₀ t) :=
        (ofConf_good h1 ((ha.combo hb hu₀).mem t ht)).1.continuousAt
      exact c2.tendsto.comp (((hlim.const_sub 1).smul_const _).add (hlim.smul_const _))
    have hz : ∀ k, E.χ (Flrw.ofConf p (H (u k) t)) ∈ Metric.closedBall c (10 * r) := fun k => by
      have h2 := (pull (hH _ (hu k).2) (hu k).1).1
      rw [ExtChart.χ_ψ hxW, ExtChart.χ_ψ hyW] at h2
      have h3 := curve_small hx hy (h2.mono fun t ht => E.W_sub (h2.mem t ht)) ht
      rwa [mem_closedBall_iff_norm]
    obtain ⟨Z, hZ, φ, hφ, hZl⟩ := (isCompact_closedBall c (10 * r)).tendsto_subseq hz
    have hw := fun k => E.χ_mem ((hu (φ k)).1 t ht)
    have hl2 := hcont.comp hφ.tendsto_atTop
    have hZW : Z ∈ E.W := E.closed _ Z _ (fun k => (hw k).1) hZl (hr hZ) hP
      (hl2.congr fun k => (hw k).2.symm)
    exact ⟨Z, hZW, tendsto_nhds_unique
      ((E.smooth Z hZW).continuousAt.tendsto.comp hZl) (hl2.congr fun k => (hw k).2.symm)⟩
  have hall := hclosed.Icc_subset_of_forall_mem_nhdsWithin hS0 hopen (right_mem_Icc.2 zero_le_one)
  intro t ht
  have := hall t ht
  have e : H 1 t = b t := by simp [H]
  rwa [e, hbdef, Function.comp, ofConf_toConf h1 (hβ.mem t ht)] at this

end OChart

end Flrw
