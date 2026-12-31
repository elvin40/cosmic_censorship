import Spectral.Tube

/-! # The closed superset of the tube set -/

namespace Assemble
open Spectral Set Filter Topology Metric Interior MeasureTheory

variable {Y E E₀ Γ : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup E₀] [NormedSpace ℝ E₀]
  [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]
variable {D : System Y E₀} {low2 : Seminorm ℝ Y} {A : Γ → Y → Y} {α : Γ →+ Γ} {σ : Γ →ₗ[ℝ] Y}
  {π : Y →ₗ[ℝ] Γ} {C ε r r₀ K δ η : ℝ} {γ : Y → Γ} {e : E →ₗ[ℝ] Y} {P : Y →ₗ[ℝ] E}

variable {W Θ : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]
  [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]

/-- `Spectral.tube_theorem` with one more conclusion: the set lies in a closed set that meets each
`y`-line at most once. The proof is a copy of the proof there; only the last lines differ (the
original theorem drops this set, and measurability is needed for the noise statements). -/
theorem tube_closed [CompleteSpace Γ] [FiniteDimensional ℝ E] [FiniteDimensional ℝ Θ]
    [MeasurableSpace W] [BorelSpace W]
    (h0 : Hyp D r₀ C ε) (hd : DiffHyp D low2 r₀ C ε) (h : SymHyp D low2 A α σ π C ε)
    (hs : SliceSplit D low2 σ π e P r C) (hr : 2 * r₀ ≤ r)
    {U : Θ → W → Y} {y : W} {Y₀ : Y} {G₀ : Θ →L[ℝ] Y} {C' ε' : ℝ}
    (hU : FamilyMod D σ π P U y Y₀ G₀ C' ε') (hcl : ClosedHyp D U ε') :
    ∃ ν₀ > 0, ∀ ν ≤ ν₀, ∀ b : ℕ → ℝ, (∀ n, b n ≤ ν) → (∃ B, ∀ n, b n ≤ B * r ^ n) →
      ∃ K : Set W, TubeSet D A U ν b ⊆ K ∧ IsClosed K ∧ LineThin K y := by
  have hl2 : ∀ u, low2 u ≤ ‖u‖ := fun u => (hd.low2_le u).trans (h0.low_le u)
  obtain ⟨γ, K, δ, η, hg⟩ := exists_slice h h0.low_le hd.low2_le
  obtain ⟨C₁, ε₁, H, H'⟩ := slice_hyp h0 hd h hs hg hr
  set D' := sliceSystem D A γ σ π e P with hD'
  have hC := h.C_nonneg
  have hK := hg.K_nonneg
  have hδ := hg.δ_pos
  have hC' := hU.C_nonneg
  have hε' := hU.ε_pos
  have hC₁ := H.C_nonneg
  obtain ⟨ν₁, hν₁, htrack⟩ := track (e := e) (P := P) h hg h0 hl2
  obtain ⟨e1, he1, H1⟩ := exists_small (2 * C') (lt_min hδ hν₁)
  set ε₂ := min ε' e1 with hε₂
  have hε₂0 : 0 < ε₂ := lt_min hε' he1
  have hUs : ∀ ν ≤ ε₂, ∀ θ z, ‖θ‖ ≤ ν → ‖z‖ ≤ ν → ‖U θ z‖ ≤ 2 * C' * ν := fun ν hν θ z hθ hz => by
    refine (hU.size θ z (hθ.trans (hν.trans (min_le_left _ _)))
      (hz.trans (hν.trans (min_le_left _ _)))).trans ?_
    calc C' * (‖θ‖ + ‖z‖) ≤ C' * (ν + ν) := by gcongr
      _ = _ := by ring
  have hUδ : ∀ θ z, ‖θ‖ ≤ ε₂ → ‖z‖ ≤ ε₂ → ‖U θ z‖ ≤ δ ∧ ‖U θ z‖ ≤ ν₁ := fun θ z hθ hz =>
    le_min_iff.1 ((hUs ε₂ le_rfl θ z hθ hz).trans (H1 ε₂ hε₂0.le (min_le_right _ _)))
  set M₂ := 1 + C * C + 2 * K * δ with hM₂
  have hM₂0 : 0 ≤ M₂ := by positivity
  set m₀ := C' * ε' + ‖Y₀‖ + ‖G₀‖ with hm₀
  have hm₀0 : 0 ≤ m₀ := by positivity
  let U' : Θ → W → Y := fun θ z => A (γ (U θ z)) (U θ z)
  let L : Y →ₗ[ℝ] E := D'.P ∘ₗ D'.Pr
  have hLQ : ∀ w, L (w - σ (π w)) = L w := fun w => by
    show P (D.Pr (w - σ (π w)) - σ (π (D.Pr (w - σ (π w))))) = P (D.Pr w - σ (π (D.Pr w)))
    rw [map_sub D.Pr, h.Pr_σ, map_sub π, h.π_σ, h.π_Pr, sub_self, map_zero, sub_zero]
  have hLb : ∀ w, ‖L w‖ ≤ C₁ * (C₁ * D.low w) := fun w => by
    have := H.un_sub_le w 0
    rw [sub_zero, show D'.un (0 : Y) = 0 from map_zero L, sub_zero] at this
    exact this
  -- the two line estimates
  have hlow : ∀ ν ≤ ε₂, ∀ θ θ' z (t : ℝ), ‖θ‖ ≤ ν → ‖θ'‖ ≤ ν → ‖z‖ ≤ ν → ‖z + t • y‖ ≤ ν →
      D.low (U θ (z + t • y) - U θ' z) ≤ m₀ * (|t| + ‖θ - θ'‖) := fun ν hν θ θ' z t a1 a2 a3 a4 => by
    have b0 := hν.trans (min_le_left _ _)
    have b1 := hU.line ν b0 θ θ' z t a1 a2 a3 a4
    have b2 := map_add_le_add D.low (U θ (z + t • y) - U θ' z - (t • Y₀ + G₀ (θ - θ')))
      (t • Y₀ + G₀ (θ - θ'))
    rw [sub_add_cancel] at b2
    have b3 : ‖t • Y₀ + G₀ (θ - θ')‖ ≤ (‖Y₀‖ + ‖G₀‖) * (|t| + ‖θ - θ'‖) := by
      refine (norm_add_le _ _).trans ?_
      rw [norm_smul, Real.norm_eq_abs]
      have c1 := G₀.le_opNorm (θ - θ')
      have c2 : 0 ≤ ‖Y₀‖ * ‖θ - θ'‖ := by positivity
      have c3 : 0 ≤ ‖G₀‖ * |t| := by positivity
      linarith
    have b4 : C' * ν * (|t| + ‖θ - θ'‖) ≤ C' * ε' * (|t| + ‖θ - θ'‖) := by gcongr
    have b5 := (h0.low_le _).trans b3
    rw [hm₀]; linarith
  have hlow' := fun ν hν θ θ' z (t : ℝ) a1 a2 a3 a4 =>
    (slice_low h hg h0.low_le hd.low2_le (U θ (z + t • y)) (U θ' z)
      (hUδ θ _ (le_trans a1 hν) (le_trans a4 hν)).1 (hUδ θ' z (le_trans a2 hν) (le_trans a3 hν)).1).trans
      (mul_le_mul_of_nonneg_left (hlow ν hν θ θ' z t a1 a2 a3 a4) hM₂0)
  set N := C₁ * (C₁ * (K * (4 * C') * m₀)) + C₁ * (C₁ * C') with hN
  have hN0 : 0 ≤ N := by positivity
  let G : Θ →L[ℝ] E := (L ∘ₗ (G₀ : Θ →ₗ[ℝ] Y)).toContinuousLinearMap
  have hGa : ∀ θ, G θ = L (G₀ θ) := fun θ => rfl
  have hfam : Family D' U' y (L Y₀) G (M₂ * m₀ + N) ε₂ := by
    refine ⟨by positivity, hε₂0, fun θ z hθ hz => ⟨h.A_M _ _ (hU.mem θ z (hθ.trans (min_le_left _ _))
      (hz.trans (min_le_left _ _))), hg.mem _ (hUδ θ z hθ hz).1⟩, ?_, ?_, ?_⟩
    · obtain ⟨c, hc, hi⟩ := hU.indep
      refine ⟨c, hc, fun t θ => ?_⟩
      rw [hGa, ← map_smul, ← map_add]; exact hi t θ
    · intro ν hν θ θ' z t a1 a2 a3 a4
      refine (hlow' ν hν θ θ' z t a1 a2 a3 a4).trans ?_
      have : 0 ≤ N * (|t| + ‖θ - θ'‖) := by positivity
      linarith
    · intro ν hν θ θ' z t a1 a2 a3 a4
      have hν0 : 0 ≤ ν := (norm_nonneg _).trans a1
      set v := U θ (z + t • y) with hv
      set v' := U θ' z with hv'
      set w := t • Y₀ + G₀ (θ - θ') with hw
      set m := |t| + ‖θ - θ'‖ with hm
      have hm0 : 0 ≤ m := by positivity
      have b1 := hg.est _ (Or.inr (Or.inl rfl)) v v' (hUδ θ _ (a1.trans hν) (a4.trans hν)).1
        (hUδ θ' z (a2.trans hν) (a3.trans hν)).1
      have b2 := hUs ν hν θ _ a1 a4
      have b3 := hUs ν hν θ' z a2 a3
      have b4 := hlow ν hν θ θ' z t a1 a2 a3 a4
      have b5 : D.low (A (γ v) v - A (γ v') v' - ((v - v') - σ (π (v - v'))))
          ≤ K * (4 * C') * m₀ * (ν * m) := by
        refine b1.trans ?_
        calc K * (‖v‖ + ‖v'‖) * D.low (v - v') ≤ K * (2 * C' * ν + 2 * C' * ν) * (m₀ * m) := by
              gcongr
          _ = _ := by ring
      have b6 := hU.line ν (hν.trans (min_le_left _ _)) θ θ' z t a1 a2 a3 a4
      have b7 : D'.un (U' θ (z + t • y) - U' θ' z) - (t • L Y₀ + G (θ - θ'))
          = L (A (γ v) v - A (γ v') v' - ((v - v') - σ (π (v - v')))) + L (v - v' - w) := by
        rw [map_sub L _ ((v - v') - σ (π (v - v'))), hLQ, map_sub L (v - v') w, hw, map_add, map_smul, hGa]
        show L (A (γ v) v - A (γ v') v') - _ = _
        abel
      rw [b7]
      refine (norm_add_le _ _).trans ((add_le_add ((hLb _).trans (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left b5 hC₁) hC₁)) ((hLb _).trans (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left b6 hC₁) hC₁))).trans ?_)
      have b8 : 0 ≤ M₂ * m₀ * (ν * m) := by positivity
      calc _ = N * (ν * m) := by rw [hN]; ring
        _ ≤ (M₂ * m₀ + N) * ν * m := by linarith
  have hclosed : ClosedHyp D' U' ε₂ := by
    refine ⟨fun θ z θ₀ z₀ hθ hz hθl hzl => ?_, hcl.ball_closed⟩
    have b1 := hcl.U_cont θ z θ₀ z₀ (fun j => (hθ j).trans (min_le_left _ _))
      (fun j => (hz j).trans (min_le_left _ _)) hθl hzl
    have hθ₀ : ‖θ₀‖ ≤ ε₂ := le_of_tendsto' hθl.norm hθ
    have hz₀ : ‖z₀‖ ≤ ε₂ := le_of_tendsto' hzl.norm hz
    have b2 := b1.const_mul M₂
    rw [mul_zero] at b2
    exact squeeze_zero (fun j => apply_nonneg _ _) (fun j => slice_low h hg h0.low_le hd.low2_le _ _
      (hUδ _ _ (hθ j) (hz j)).1 (hUδ _ _ hθ₀ hz₀).1) b2
  obtain ⟨ν₂, hν₂, T⟩ := theoremA H H' hfam hclosed
  -- pass from the tube to the slice
  set K₂ := 1 + C * C + K * δ with hK₂
  have hK₂1 : 1 ≤ K₂ := by have : 0 ≤ C * C + K * δ := by positivity
                           rw [hK₂]; linarith
  obtain ⟨e2, he2, H2⟩ := exists_small K₂ hν₂
  refine ⟨min (min e2 ε₂) (min ν₁ δ), by positivity, fun ν hν b hb hbr => ?_⟩
  simp only [le_min_iff] at hν
  obtain ⟨⟨n1, n2⟩, n3, n4⟩ := hν
  rcases lt_or_ge ν 0 with hneg | hν0
  · have : TubeSet D A U ν b = ∅ := eq_empty_of_forall_notMem fun z hz =>
      absurd ((norm_nonneg z).trans hz.1) (not_le.2 hneg)
    exact ⟨∅, this.subset, isClosed_empty, fun z t hz => hz.elim⟩
  obtain ⟨B, hB⟩ := hbr
  obtain ⟨t1, t2, t3, t4⟩ := T (K₂ * ν) (H2 ν hν0 n1) (fun n => K₂ * b n)
    (fun n => mul_le_mul_of_nonneg_left (hb n) (by linarith))
    ⟨K₂ * B, fun n => by
      have := mul_le_mul_of_nonneg_left (hB n) (by linarith : 0 ≤ K₂); linarith⟩
  have hνK : ν ≤ K₂ * ν := le_mul_of_one_le_left hν0 hK₂1
  have hsub : TubeSet D A U ν b ⊆ StaySet D' U' (K₂ * ν) (fun n => K₂ * b n) := by
    rintro z ⟨hz, θ, hθ, ho⟩
    refine ⟨hz.trans hνK, θ, hθ.trans hνK, fun n => ?_⟩
    choose g hgo using ho
    have b1 := htrack (U θ z) (hUδ θ z (hθ.trans n2) (hz.trans n2)).2 (fun n => A (g n) (D.F^[n] (U θ z)))
      (fun n => ⟨g n, rfl⟩) (fun n => (hgo n).trans ((hb n).trans n3)) n
    show ‖D'.F^[n] (A (γ (U θ z)) (U θ z))‖ ≤ K₂ * b n
    rw [b1]
    exact (slice_norm h hg hl2 _ ((hgo n).trans ((hb n).trans n4))).trans
      (mul_le_mul_of_nonneg_left (hgo n) (by linarith))
  exact ⟨StaySet D' U' (K₂ * ν) (fun n => K₂ * b n), hsub, t2, t1⟩

end Assemble
