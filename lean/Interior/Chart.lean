import Interior.Statement

/-! # The constraint chart (INTERIOR_PROOF.md, Lemma 4.2) from a bounded right inverse

Input: a constraint map `c` that is `C²` at `0`, `c 0 = 0`, and a bounded right inverse `R` of
`L = Dc(0)`. Output: the chart `Ψ` and both estimates in (4.1). The inverse function theorem of
Mathlib is applied to `G(u) = Πu + R c(u)`, `Π = 1 - R L`, whose derivative at `0` is the identity. -/

namespace Interior
open Metric Set Filter Topology

variable {X Q : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
  [NormedAddCommGroup Q] [NormedSpace ℝ Q]

/-- Two-point quadratic bound for the remainder of a `C²` map. -/
lemma c2_bound {c : X → Q} (hc : ContDiffAt ℝ 2 c 0) :
    ∃ K ≥ 0, ∃ δ > 0, ∀ u u', ‖u‖ ≤ δ → ‖u'‖ ≤ δ →
      ‖c u - c u' - fderiv ℝ c 0 (u - u')‖ ≤ K * (‖u‖ + ‖u'‖) * ‖u - u'‖ := by
  obtain ⟨K, t, ht, hK⟩ := (hc.fderiv_right (m := 1) (by norm_num)).exists_lipschitzOnWith
  have hd : ∀ᶠ x in 𝓝 (0 : X), DifferentiableAt ℝ c x :=
    (hc.eventually (by simp)).mono fun x hx => hx.differentiableAt (by norm_num)
  obtain ⟨δ, hδ, hsub⟩ := Metric.nhds_basis_closedBall.mem_iff.1 (inter_mem ht hd)
  refine ⟨K, K.2, δ, hδ, fun u u' hu hu' => ?_⟩
  set m := max ‖u‖ ‖u'‖ with hm
  have hmδ : closedBall (0 : X) m ⊆ closedBall 0 δ := closedBall_subset_closedBall (max_le hu hu')
  have h1 := (convex_closedBall (0 : X) m).norm_image_sub_le_of_norm_hasFDerivWithin_le'
    (f := c) (f' := fderiv ℝ c) (φ := fderiv ℝ c 0) (C := K * m)
    (fun x hx => (hsub (hmδ hx)).2.hasFDerivAt.hasFDerivWithinAt)
    (fun x hx => by
      have h2 := hK.dist_le_mul x (hsub (hmδ hx)).1 0 (mem_of_mem_nhds ht)
      rw [dist_eq_norm, dist_zero_right] at h2
      exact h2.trans (mul_le_mul_of_nonneg_left (by simpa using hx) K.2))
    (show u' ∈ _ by simp [hm]) (show u ∈ _ by simp [hm])
  refine h1.trans ?_
  have : m ≤ ‖u‖ + ‖u'‖ := max_le (by linarith [norm_nonneg u']) (by linarith [norm_nonneg u])
  gcongr

/-- The two-point form of (4.1). It needs no chart and no completeness. -/
theorem tangent_bound {c : X → Q} (hc : ContDiffAt ℝ 2 c 0) (R : Q →L[ℝ] X) :
    ∃ K ≥ 0, ∃ δ > 0, ∀ u u', ‖u‖ ≤ δ → ‖u'‖ ≤ δ → c u = 0 → c u' = 0 →
      ‖R (fderiv ℝ c 0 (u - u'))‖ ≤ K * (‖u‖ + ‖u'‖) * ‖u - u'‖ := by
  obtain ⟨K, hK, δ, hδ, h⟩ := c2_bound hc
  refine ⟨‖R‖ * K, by positivity, δ, hδ, fun u u' hu hu' h0 h0' => ?_⟩
  have h1 := h u u' hu hu'
  rw [h0, h0', sub_self, zero_sub, norm_neg] at h1
  calc _ ≤ ‖R‖ * ‖fderiv ℝ c 0 (u - u')‖ := R.le_opNorm _
    _ ≤ ‖R‖ * (K * (‖u‖ + ‖u'‖) * ‖u - u'‖) := by gcongr
    _ = _ := by ring

/-- **Lemma 4.2 (chart).** -/
theorem chart [CompleteSpace X] {c : X → Q} (hc : ContDiffAt ℝ 2 c 0) (h0 : c 0 = 0)
    (R : Q →L[ℝ] X) (hR : ∀ q, fderiv ℝ c 0 (R q) = q) :
    ∃ Ψ : X → X, ∃ K ≥ 0, ∃ δ > 0,
      (∀ z, fderiv ℝ c 0 z = 0 → ‖z‖ ≤ δ →
        c (Ψ z) = 0 ∧ Ψ z - R (fderiv ℝ c 0 (Ψ z)) = z ∧ ‖Ψ z - z‖ ≤ K * ‖z‖ ^ 2) ∧
      ∀ u, ‖u‖ ≤ δ → c u = 0 → Ψ (u - R (fderiv ℝ c 0 u)) = u := by
  set L := fderiv ℝ c 0 with hL
  let G : X → X := fun u => u - R (L u) + R (c u)
  have hcs : HasStrictFDerivAt c L 0 := ContDiffAt.hasStrictFDerivAt hc
    (hc.differentiableAt (by norm_num)).hasFDerivAt (by norm_num)
  have hG : HasStrictFDerivAt G ((ContinuousLinearEquiv.refl ℝ X : X ≃L[ℝ] X) : X →L[ℝ] X) 0 := by
    have h1 := ((hasStrictFDerivAt_id (𝕜 := ℝ) (0 : X)).sub
      ((R.comp L).hasStrictFDerivAt (x := 0))).add (R.hasStrictFDerivAt.comp (0 : X) hcs)
    refine h1.congr_fderiv ?_
    ext v; simp
  have hG0 : G 0 = 0 := by simp [G, h0]
  let Ψ := hG.localInverse G _ 0
  have hΨc : ContinuousAt Ψ 0 := by have := hG.localInverse_continuousAt; rwa [hG0] at this
  have hΨ0 : Ψ 0 = 0 := by have := hG.localInverse_apply_image; rwa [hG0] at this
  have hr : ∀ᶠ z in 𝓝 (0 : X), G (Ψ z) = z := by
    have := hG.eventually_right_inverse; rwa [hG0] at this
  have hl : ∀ᶠ u in 𝓝 (0 : X), Ψ (G u) = u := hG.eventually_left_inverse
  obtain ⟨K, hK, δ, hδ, hq⟩ := c2_bound hc
  have hsm : ∀ᶠ z in 𝓝 (0 : X), ‖Ψ z‖ ≤ min δ (1 / (2 * (‖R‖ * K + 1))) := by
    have h1 : Tendsto (fun z => ‖Ψ z‖) (𝓝 0) (𝓝 0) := by
      have := hΨc.norm; rwa [ContinuousAt, hΨ0, norm_zero] at this
    exact h1.eventually (Iic_mem_nhds (by positivity))
  obtain ⟨δ', hδ', hsub⟩ := Metric.nhds_basis_closedBall.mem_iff.1 (inter_mem (inter_mem hr hl) hsm)
  refine ⟨Ψ, 4 * (‖R‖ * K), by positivity, δ', hδ', fun z hz hzδ => ?_, fun u hu hcu => ?_⟩
  · obtain ⟨⟨h1, -⟩, h2⟩ : (G (Ψ z) = z ∧ Ψ (G z) = z) ∧ ‖Ψ z‖ ≤ min δ (1 / (2 * (‖R‖ * K + 1))) :=
      hsub (show z ∈ closedBall 0 δ' by simpa using hzδ)
    set u := Ψ z with hu
    have h1' : u - R (L u) + R (c u) = z := h1
    have hcu : c u = 0 := by
      have h3 := congrArg L h1'
      rw [map_add, map_sub, hR, hR, hz] at h3
      simpa using h3
    have hz' : u - R (L u) = z := by simpa [hcu] using h1'
    refine ⟨hcu, hz', ?_⟩
    have h4 := hq u 0 (h2.trans (min_le_left _ _)) (by simpa using hδ.le)
    rw [hcu, h0, sub_zero, sub_zero, zero_sub, norm_neg, norm_zero, add_zero] at h4
    have h5 : ‖u - z‖ ≤ ‖R‖ * K * ‖u‖ * ‖u‖ := by
      have : u - z = R (L u) := by rw [← hz']; abel
      rw [this]
      calc _ ≤ ‖R‖ * ‖L u‖ := R.le_opNorm _
        _ ≤ ‖R‖ * (K * ‖u‖ * ‖u‖) := by gcongr
        _ = _ := by ring
    have h6 : ‖R‖ * K * ‖u‖ ≤ 1 / 2 := by
      have h7 := h2.trans (min_le_right _ _)
      rw [le_div_iff₀ (by positivity)] at h7
      nlinarith [norm_nonneg u, norm_nonneg R]
    have h8 : ‖u‖ ≤ 2 * ‖z‖ := by
      have h9 := norm_le_norm_add_norm_sub' u z
      have h10 := mul_le_mul_of_nonneg_right h6 (norm_nonneg u)
      linarith
    calc _ ≤ ‖R‖ * K * (‖u‖ * ‖u‖) := by rw [← mul_assoc]; exact h5
      _ ≤ ‖R‖ * K * (2 * ‖z‖ * (2 * ‖z‖)) := by gcongr
      _ = _ := by ring
  · obtain ⟨⟨-, h1⟩, -⟩ : (G (Ψ u) = u ∧ Ψ (G u) = u) ∧ ‖Ψ u‖ ≤ min δ (1 / (2 * (‖R‖ * K + 1))) :=
      hsub (show u ∈ closedBall 0 δ' by simpa using hu)
    have : G u = u - R (L u) := by simp [G, hcu]
    rwa [this] at h1

/-- The constraint part of `Hyp`, `DiffHyp`, `ChartHyp`, derived. `Y = X^k`; `J : X^k → X^{l}` is an
inclusion into a lower level with its own constraint map `cl` and right inverse `Rl`. The compatibility
hypotheses say that the lower level objects restrict to the upper ones. -/
theorem tangent_lower {Xl Ql : Type*} [NormedAddCommGroup Xl] [NormedSpace ℝ Xl]
    [NormedAddCommGroup Ql] [NormedSpace ℝ Ql] {c : X → Q} (hc : ContDiffAt ℝ 2 c 0)
    (R : Q →L[ℝ] X) (J : X →L[ℝ] Xl) (jQ : Q →L[ℝ] Ql) {cl : Xl → Ql} (hcl : ContDiffAt ℝ 2 cl 0)
    (Rl : Ql →L[ℝ] Xl) (hcc : ∀ u, cl (J u) = jQ (c u)) (hRR : ∀ q, J (R q) = Rl (jQ q)) :
    ∃ K ≥ 0, ∃ δ > 0, ∀ u u', ‖J u‖ ≤ δ → ‖J u'‖ ≤ δ → c u = 0 → c u' = 0 →
      ‖J ((u - u') - ((u - u') - R (fderiv ℝ c 0 (u - u'))))‖
        ≤ K * (‖J u‖ + ‖J u'‖) * ‖J (u - u')‖ := by
  obtain ⟨K, hK, δ, hδ, h⟩ := tangent_bound hcl Rl
  refine ⟨K, hK, δ, hδ, fun u u' hu hu' h0 h0' => ?_⟩
  have hder : ∀ v, fderiv ℝ cl 0 (J v) = jQ (fderiv ℝ c 0 v) := by
    have h1 : HasFDerivAt (fun u => cl (J u)) ((fderiv ℝ cl 0).comp J) 0 := by
      have h2 : HasFDerivAt cl (fderiv ℝ cl 0) (J 0) := by
        rw [map_zero]; exact (hcl.differentiableAt (by norm_num)).hasFDerivAt
      exact h2.comp 0 J.hasFDerivAt
    have h3 : HasFDerivAt (fun u => cl (J u)) (jQ.comp (fderiv ℝ c 0)) 0 := by
      simp only [hcc]
      exact jQ.hasFDerivAt.comp 0 (hc.differentiableAt (by norm_num)).hasFDerivAt
    exact fun v => congrArg (fun A : X →L[ℝ] Ql => A v) (h1.unique h3)
  have h4 := h (J u) (J u') hu hu' (by rw [hcc, h0, map_zero]) (by rw [hcc, h0', map_zero])
  rw [← map_sub, hder, ← hRR] at h4
  rwa [sub_sub_cancel]

end Interior
