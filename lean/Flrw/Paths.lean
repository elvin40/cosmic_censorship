import Flrw.Curve

/-! # Operations on timelike curves: smaller target set, restriction to `[a,b]`, concatenation -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ} {g : Met n} {U : Set (V n)}

theorem FutAt.smul {x v : V n} (h : FutAt g x v) {c : ℝ} (hc : 0 < c) : FutAt g x (c • v) := by
  refine ⟨by simpa using mul_pos hc h.1, ?_⟩
  simp only [map_smul, smul_apply, smul_eq_mul]
  nlinarith [mul_pos hc hc, h.2, mul_pos (mul_pos hc hc) (neg_pos.2 h.2)]

theorem tendsto_aff_right {a c t : ℝ} (hc : 0 < c) :
    Tendsto (fun s => a + c * s) (𝓝[>] t) (𝓝[>] (a + c * t)) :=
  tendsto_nhdsWithin_iff.2 ⟨((by fun_prop : Continuous fun s => a + c * s).tendsto t).mono_left
    nhdsWithin_le_nhds, by
      filter_upwards [self_mem_nhdsWithin] with s hs
      have : t < s := hs
      change a + c * t < a + c * s; nlinarith⟩

theorem tendsto_aff_left {a c t : ℝ} (hc : 0 < c) :
    Tendsto (fun s => a + c * s) (𝓝[<] t) (𝓝[<] (a + c * t)) :=
  tendsto_nhdsWithin_iff.2 ⟨((by fun_prop : Continuous fun s => a + c * s).tendsto t).mono_left
    nhdsWithin_le_nhds, by
      filter_upwards [self_mem_nhdsWithin] with s hs
      have : s < t := hs
      change a + c * s < a + c * t; nlinarith⟩

theorem deriv_aff (γ : ℝ → V n) (a c : ℝ) :
    deriv (fun t => γ (a + c * t)) = fun t => c • deriv γ (a + c * t) := by
  funext t
  rw [deriv_comp_mul_left c (fun s => γ (a + s)) t, deriv_comp_const_add]

namespace TL

variable {γ : ℝ → V n} {x y z : V n}

theorem mono (h : TL g U γ x y) {R : Set (V n)} (hR : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ R) :
    TL g R γ x y := ⟨h.cont, h.src, h.tgt, hR, h.pw, h.right, h.left⟩

/-- Restriction to `[a,b]`, parametrized by `[0,1]`. -/
theorem sub (h : TL g U γ x y) {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) (hb : b ≤ 1) :
    TL g U (fun t => γ (a + (b - a) * t)) (γ a) (γ b) := by
  have hc : 0 < b - a := sub_pos.2 hab
  have hm : ∀ t ∈ Icc (0 : ℝ) 1, a + (b - a) * t ∈ Icc (0 : ℝ) 1 := fun t ht =>
    ⟨by nlinarith [ht.1, ht.2], by nlinarith [ht.1, ht.2]⟩
  refine ⟨h.cont.comp (by fun_prop) hm, by simp, by simp, fun t ht => h.mem _ (hm t ht), ?_, ?_, ?_⟩
  · obtain ⟨S, hS, hd⟩ := h.pw
    refine ⟨(fun t => a + (b - a) * t) ⁻¹' S, hS.preimage (fun s _ t _ hst => ?_), fun t ht hts => ?_⟩
    · simpa [hc.ne'] using hst
    · exact ContDiffAt.comp (g := γ) t (hd _ ⟨by nlinarith [ht.1, ht.2], by nlinarith [ht.1, ht.2]⟩ hts)
        (by fun_prop)
  · intro t ht
    obtain ⟨v, hv, hl⟩ := h.right (a + (b - a) * t) ⟨(hm t ⟨ht.1, ht.2.le⟩).1, by nlinarith [ht.2]⟩
    exact ⟨_, hv.smul hc, by rw [deriv_aff]; exact (hl.comp (tendsto_aff_right hc)).const_smul _⟩
  · intro t ht
    obtain ⟨v, hv, hl⟩ := h.left (a + (b - a) * t) ⟨by nlinarith [ht.1], (hm t ⟨ht.1.le, ht.2⟩).2⟩
    exact ⟨_, hv.smul hc, by rw [deriv_aff]; exact (hl.comp (tendsto_aff_left hc)).const_smul _⟩

/-- Concatenation, with the formula for the new curve. -/
theorem trans_eq {γ' : ℝ → V n} (h : TL g U γ x y) (h' : TL g U γ' y z) :
    ∃ β, TL g U β x z ∧ (∀ t : ℝ, t ≤ 1 / 2 → β t = γ (0 + 2 * t)) ∧
      ∀ t : ℝ, 1 / 2 ≤ t → β t = γ' (-1 + 2 * t) := by
  classical
  let β : ℝ → V n := fun t => if t ≤ 1 / 2 then γ (0 + 2 * t) else γ' (-1 + 2 * t)
  have two : (0 : ℝ) < 2 := two_pos
  have e1 : ∀ t : ℝ, t ≤ 1 / 2 → β t = γ (0 + 2 * t) := fun t ht => ite_eq_left ht
  have e2 : ∀ t : ℝ, 1 / 2 ≤ t → β t = γ' (-1 + 2 * t) := fun t ht => by
    rcases ht.eq_or_lt with rfl | ht
    · rw [e1 _ le_rfl]; norm_num [h.tgt, h'.src]
    · exact ite_eq_right (not_le.2 ht)
  have d1 : ∀ t : ℝ, t < 1 / 2 → β =ᶠ[𝓝 t] fun t => γ (0 + 2 * t) := fun t ht => by
    filter_upwards [Iio_mem_nhds ht] with s hs using e1 s (le_of_lt hs)
  have d2 : ∀ t : ℝ, 1 / 2 < t → β =ᶠ[𝓝 t] fun t => γ' (-1 + 2 * t) := fun t ht => by
    filter_upwards [Ioi_mem_nhds ht] with s hs using e2 s (le_of_lt hs)
  have d1' : ∀ t : ℝ, t < 1 / 2 → deriv β t = (2 : ℝ) • deriv γ (0 + 2 * t) := fun t ht => by
    rw [(d1 t ht).deriv_eq, deriv_aff]
  have d2' : ∀ t : ℝ, 1 / 2 < t → deriv β t = (2 : ℝ) • deriv γ' (-1 + 2 * t) := fun t ht => by
    rw [(d2 t ht).deriv_eq, deriv_aff]
  refine ⟨β, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩, e1, e2⟩
  · have c1 : ContinuousOn β (Icc 0 (1 / 2)) :=
      (h.cont.comp (f := fun t : ℝ => 0 + 2 * t) (by fun_prop)
        fun t ht => ⟨by linarith [ht.1], by linarith [ht.2]⟩).congr fun t ht => e1 t ht.2
    have c2 : ContinuousOn β (Icc (1 / 2) 1) :=
      (h'.cont.comp (f := fun t : ℝ => -1 + 2 * t) (by fun_prop)
        fun t ht => ⟨by linarith [ht.1], by linarith [ht.2]⟩).congr fun t ht => e2 t ht.1
    have := c1.union_of_isClosed c2 isClosed_Icc isClosed_Icc
    rwa [Icc_union_Icc_eq_Icc (by norm_num) (by norm_num)] at this
  · rw [e1 _ (by norm_num)]; simp [h.src]
  · rw [e2 _ (by norm_num)]; norm_num [h'.tgt]
  · intro t ht
    rcases le_total t (1 / 2) with h1 | h1
    · rw [e1 t h1]; exact h.mem _ ⟨by linarith [ht.1], by linarith⟩
    · rw [e2 t h1]; exact h'.mem _ ⟨by linarith, by linarith [ht.2]⟩
  · obtain ⟨S, hS, hd⟩ := h.pw
    obtain ⟨S', hS', hd'⟩ := h'.pw
    refine ⟨insert (1 / 2) (((fun t : ℝ => 0 + 2 * t) ⁻¹' S) ∪ ((fun t : ℝ => -1 + 2 * t) ⁻¹' S')),
      ((hS.preimage (fun s _ t _ hst => by simpa using hst)).union
        (hS'.preimage (fun s _ t _ hst => by simpa using hst))).insert _, fun t ht hts => ?_⟩
    simp only [mem_insert_iff, mem_union, not_or] at hts
    rcases lt_or_gt_of_ne hts.1 with h1 | h1
    · refine ContDiffAt.congr_of_eventuallyEq ?_ (d1 t h1)
      exact ContDiffAt.comp (g := γ) t (hd _ ⟨by linarith [ht.1], by linarith⟩ hts.2.1) (by fun_prop)
    · refine ContDiffAt.congr_of_eventuallyEq ?_ (d2 t h1)
      exact ContDiffAt.comp (g := γ') t (hd' _ ⟨by linarith, by linarith [ht.2]⟩ hts.2.2) (by fun_prop)
  · intro t ht
    rcases lt_or_ge t (1 / 2) with h1 | h1
    · obtain ⟨v, hv, hl⟩ := h.right (0 + 2 * t) ⟨by linarith [ht.1], by linarith⟩
      refine ⟨_, by rw [e1 t h1.le]; exact hv.smul two,
        ((hl.comp (tendsto_aff_right two)).const_smul (2 : ℝ)).congr' ?_⟩
      filter_upwards [mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds h1)] with s hs using (d1' s hs).symm
    · obtain ⟨v, hv, hl⟩ := h'.right (-1 + 2 * t) ⟨by linarith, by linarith [ht.2]⟩
      refine ⟨_, by rw [e2 t h1]; exact hv.smul two,
        ((hl.comp (tendsto_aff_right two)).const_smul (2 : ℝ)).congr' ?_⟩
      filter_upwards [self_mem_nhdsWithin] with s hs using (d2' s (lt_of_le_of_lt h1 hs)).symm
  · intro t ht
    rcases le_or_gt t (1 / 2) with h1 | h1
    · obtain ⟨v, hv, hl⟩ := h.left (0 + 2 * t) ⟨by linarith [ht.1], by linarith⟩
      refine ⟨_, by rw [e1 t h1]; exact hv.smul two,
        ((hl.comp (tendsto_aff_left two)).const_smul (2 : ℝ)).congr' ?_⟩
      filter_upwards [self_mem_nhdsWithin] with s hs using (d1' s (lt_of_lt_of_le hs h1)).symm
    · obtain ⟨v, hv, hl⟩ := h'.left (-1 + 2 * t) ⟨by linarith, by linarith [ht.2]⟩
      refine ⟨_, by rw [e2 t h1.le]; exact hv.smul two,
        ((hl.comp (tendsto_aff_left two)).const_smul (2 : ℝ)).congr' ?_⟩
      filter_upwards [mem_nhdsWithin_of_mem_nhds (Ioi_mem_nhds h1)] with s hs using (d2' s hs).symm

/-- Concatenation. The image of the new curve contains both images. -/
theorem trans {γ' : ℝ → V n} (h : TL g U γ x y) (h' : TL g U γ' y z) :
    ∃ β, TL g U β x z ∧ (∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ β '' Icc 0 1) ∧
      ∀ t ∈ Icc (0 : ℝ) 1, γ' t ∈ β '' Icc 0 1 := by
  obtain ⟨β, hβ, e1, e2⟩ := h.trans_eq h'
  refine ⟨β, hβ, ?_, ?_⟩
  · intro t ht
    refine ⟨t / 2, ⟨by linarith [ht.1], by linarith [ht.2]⟩, ?_⟩
    rw [e1 _ (by linarith [ht.2])]; congr 1; ring
  · intro t ht
    refine ⟨(t + 1) / 2, ⟨by linarith [ht.1], by linarith [ht.2]⟩, ?_⟩
    rw [e2 _ (by linarith [ht.1])]; congr 1; ring

end TL

end Flrw
