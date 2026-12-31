/-
Singh–Zheng, arXiv:2605.16095v1, Lemma 5.36: exponent arithmetic and the regularity test.
q_k = 1 - k^2.  The ingoing exponent is -(k^2 + σ)/q_k (printed in (5.48), (5.61)).
-/
import Mathlib

open Set Filter Topology

namespace SinghZheng

/-- The ingoing exponent `-(k² + σ)/q_k` of (5.48) and (5.61), for real σ. -/
noncomputable def ingoingExp (k σ : ℝ) : ℝ := -(k ^ 2 + σ) / (1 - k ^ 2)

theorem ingoingExp_eq_one_iff {k σ : ℝ} (hk : k ^ 2 < 1) : ingoingExp k σ = 1 ↔ σ = -1 := by
  have : 1 - k ^ 2 ≠ 0 := by linarith
  rw [ingoingExp, div_eq_one_iff_eq this]
  constructor <;> intro h <;> linarith

theorem ingoingExp_eq_zero_iff {k σ : ℝ} (hk : k ^ 2 < 1) : ingoingExp k σ = 0 ↔ σ = -k ^ 2 := by
  have : 1 - k ^ 2 ≠ 0 := by linarith
  rw [ingoingExp, div_eq_zero_iff]
  constructor
  · rintro (h | h)
    · linarith
    · exact absurd h this
  · intro h; left; linarith

/-- At the only value that Lemma 5.36 excludes, σ = -q_k, the exponent is `(1 - 2k²)/(1 - k²)`. -/
theorem ingoingExp_at_neg_q (k : ℝ) :
    ingoingExp k (-(1 - k ^ 2)) = (1 - 2 * k ^ 2) / (1 - k ^ 2) := by
  rw [ingoingExp]; ring_nf

/-- That value is not an integer for 0 < k² < 1/3: it lies strictly between 0 and 1. -/
theorem ingoingExp_at_neg_q_mem {k : ℝ} (h0 : 0 < k ^ 2) (h1 : k ^ 2 < 1 / 3) :
    ingoingExp k (-(1 - k ^ 2)) ∈ Ioo (0 : ℝ) 1 := by
  have : 0 < 1 - k ^ 2 := by linarith
  rw [ingoingExp_at_neg_q]
  exact ⟨div_pos (by linarith) this, by rw [div_lt_one this]; linarith⟩

/-- The α of Lemma 5.36, "the smallest integer larger than" x. -/
noncomputable def lemmaAlpha (x : ℝ) : ℕ := (⌊x⌋ + 1).toNat

theorem lemmaAlpha_isLeast {x : ℝ} (hx : 0 ≤ x) : IsLeast {n : ℕ | x < n} (lemmaAlpha x) := by
  have h0 : 0 ≤ ⌊x⌋ := Int.floor_nonneg.mpr hx
  have hc : ((lemmaAlpha x : ℕ) : ℤ) = ⌊x⌋ + 1 := Int.toNat_of_nonneg (by omega)
  constructor
  · have := Int.lt_floor_add_one x
    have h2 : ((lemmaAlpha x : ℕ) : ℝ) = (⌊x⌋ : ℝ) + 1 := by exact_mod_cast hc
    simp only [mem_ofPred_eq, h2]; exact this
  · intro n hn
    have : ⌊x⌋ < (n : ℤ) := Int.floor_lt.mpr (by exact_mod_cast hn)
    omega

theorem lemmaAlpha_at_neg_one {k : ℝ} (hk : k ^ 2 < 1) : lemmaAlpha (ingoingExp k (-1)) = 2 := by
  rw [(ingoingExp_eq_one_iff hk).mpr rfl, lemmaAlpha]; norm_num

/-- σ = -1: the ingoing factor times any C² function is C² up to z = 0. The proof of Lemma 5.36
writes the ingoing solution as `(-z)^{-(k²+σ)/q_k}` times functions that are "C² up to z = 0". -/
theorem ingoing_C2_at_neg_one {k : ℝ} (hk : k ^ 2 < 1) {E : ℝ → ℝ}
    (hE : ContDiffOn ℝ 2 E (Icc (-1) 0)) :
    ContDiffOn ℝ 2 (fun z => (-z) ^ ingoingExp k (-1) * E z) (Icc (-1) 0) := by
  rw [(ingoingExp_eq_one_iff hk).mpr rfl]
  simp only [Real.rpow_one]
  exact contDiffOn_id.neg.mul hE

/-- For 0 < p < 1 (α = 1) the test works: `(-z)^p` is not C¹ up to z = 0. -/
theorem not_C1_rpow {p : ℝ} (h0 : 0 < p) (h1 : p < 1) :
    ¬ ContDiffOn ℝ 1 (fun z : ℝ => (-z) ^ p) (Icc (-1) 0) := by
  intro h
  have hd := (h.differentiableOn (by norm_num) 0 (by simp)).hasDerivWithinAt
  have hs := hasDerivWithinAt_iff_tendsto_slope.mp hd
  have hO := hs.norm.isBoundedUnder_le
  obtain ⟨C, hC⟩ := hO
  rw [eventually_map] at hC
  have hsub : 𝓝[Ioo (-1) 0] (0 : ℝ) ≤ 𝓝[Icc (-1) 0 \ {0}] 0 :=
    nhdsWithin_mono _ fun z hz => ⟨⟨hz.1.le, hz.2.le⟩, hz.2.ne⟩
  have hC' := hsub hC
  have ht : Tendsto (fun z : ℝ => (-z) ^ (1 - p) * C) (𝓝[Ioo (-1) 0] 0) (𝓝 0) := by
    have : Tendsto (fun z : ℝ => (-z) ^ (1 - p)) (𝓝 0) (𝓝 0) := by
      have hc : ContinuousAt (fun z : ℝ => (-z) ^ (1 - p)) 0 :=
        continuousAt_id.neg.rpow_const (Or.inr (by linarith))
      have := hc.tendsto
      rwa [neg_zero, Real.zero_rpow (by linarith)] at this
    simpa using (this.mono_left nhdsWithin_le_nhds).mul_const C
  have hne : (𝓝[Ioo (-1) 0] (0 : ℝ)).NeBot := by
    rw [nhdsWithin_Ioo_eq_nhdsLT (by norm_num)]; infer_instance
  have hle : ∀ᶠ z in 𝓝[Ioo (-1) 0] (0 : ℝ), (1 : ℝ) ≤ (-z) ^ (1 - p) * C := by
    filter_upwards [hC', self_mem_nhdsWithin] with z hz hzI
    have hz0 : 0 < -z := by linarith [hzI.2]
    rw [slope_def_field, neg_zero, Real.zero_rpow h0.ne', sub_zero, sub_zero, norm_div,
      Real.norm_of_nonneg (Real.rpow_nonneg hz0.le p), Real.norm_of_nonpos hzI.2.le,
      div_le_iff₀ hz0] at hz
    have e : (-z) ^ (1 - p) * (-z) ^ p = -z := by
      rw [← Real.rpow_add hz0]; simp
    have hp := Real.rpow_pos_of_pos hz0 (1 - p)
    have := mul_le_mul_of_nonneg_left hz hp.le
    rw [e] at this
    nlinarith
  have := ge_of_tendsto ht hle
  norm_num at this

/-- For 1 < p < 2 (α = 2) the test works: `(-z)^p` is not C² up to z = 0. -/
theorem not_C2_rpow {p : ℝ} (h0 : 1 < p) (h1 : p < 2) :
    ¬ ContDiffOn ℝ 2 (fun z : ℝ => (-z) ^ p) (Icc (-1) 0) := by
  intro h
  have hu : UniqueDiffOn ℝ (Icc (-1 : ℝ) 0) := uniqueDiffOn_Icc (by norm_num)
  have h2 : ContDiffOn ℝ 1 (derivWithin (fun z : ℝ => (-z) ^ p) (Icc (-1) 0)) (Icc (-1) 0) :=
    h.derivWithin hu (by norm_num)
  have h3 : ContDiffOn ℝ 1 (fun z : ℝ => (-z) ^ (p - 1)) (Icc (-1) 0) := by
    refine ((contDiffOn_const (c := -(1 / p))).mul h2).congr fun z hz => ?_
    have hd : HasDerivAt (fun z : ℝ => (-z) ^ p) (-1 * p * (-z) ^ (p - 1)) z :=
      (hasDerivAt_neg z).rpow_const (Or.inr h0.le)
    rw [hd.hasDerivWithinAt.derivWithin (hu z hz)]
    field_simp
  exact not_C1_rpow (by linarith) (by linarith) h3

/-- Summary for real σ in the strip: the smoothness test excludes the pure power
`(-z)^{-(k²+σ)/q_k}` when the exponent lies in (0,1) ∪ (1,2), and does not exclude it at σ = -1. -/
theorem regularity_test {k : ℝ} (hk : k ^ 2 < 1) :
    (∀ σ, ingoingExp k σ ∈ Ioo (0 : ℝ) 1 ∪ Ioo 1 2 →
      ¬ ContDiffOn ℝ (lemmaAlpha (ingoingExp k σ)) (fun z : ℝ => (-z) ^ ingoingExp k σ)
        (Icc (-1) 0)) ∧
    ContDiffOn ℝ (lemmaAlpha (ingoingExp k (-1))) (fun z : ℝ => (-z) ^ ingoingExp k (-1))
        (Icc (-1) 0) := by
  constructor
  · rintro σ (h | h)
    · have : ⌊ingoingExp k σ⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨h.1.le, h.2⟩
      rw [show lemmaAlpha (ingoingExp k σ) = 1 by simp [lemmaAlpha, this]]
      exact_mod_cast not_C1_rpow h.1 h.2
    · have : ⌊ingoingExp k σ⌋ = 1 := Int.floor_eq_iff.mpr ⟨by exact_mod_cast h.1.le, by
        have := h.2; push_cast; linarith⟩
      rw [show lemmaAlpha (ingoingExp k σ) = 2 by simp [lemmaAlpha, this]]
      exact_mod_cast not_C2_rpow h.1 h.2
  · rw [lemmaAlpha_at_neg_one hk]
    have := ingoing_C2_at_neg_one hk (E := fun _ => 1) contDiffOn_const
    simpa using this

end SinghZheng
