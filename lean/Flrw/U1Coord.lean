import Flrw.U1Flow
import Flrw.U1Columns

/-! # Local space coordinates adapted to the contracting line field

* `KasnerUpToCoord.of_localDiffeo`: it suffices to have a local `C¹` diffeomorphism `Ψ` with `KasnerOn` for the pullback metric.
* `coord_of_columns`: the map `Ψ(t,x) = (t, x^a → X(x^b,x^a))`, `X` the flow of `exists_flow` for the function `m`. In the new coordinates the
  columns of the coframe are `g ω^I_a` and `ω^I_b - m ω^I_a`. This is steps 3 and 4 of Lemma U. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The pullback of a metric. -/
noncomputable def pull {n : ℕ} (Ψ : V n → V n) (𝔥 : Met n) : Met n := fun w => (𝔥 (Ψ w)).bilinearComp (fderiv ℝ Ψ w) (fderiv ℝ Ψ w)

theorem exists_cyl {n : ℕ} {x₀ : Fin n → ℝ} {U : Set (V n)} (hU : U ∈ 𝓝 (vc 0 x₀ : V n)) : ∃ δ > 0, ∀ T ≤ δ, ∀ ρ ≤ δ, cyl x₀ T ρ ⊆ U := by
  obtain ⟨r, hr, h⟩ := Metric.mem_nhds_iff.1 hU
  refine ⟨r / 2, half_pos hr, fun T hT ρ hρ z hz => h ?_⟩
  rw [Metric.mem_ball, dist_pi_lt_iff hr]
  refine Fin.cases ?_ fun j => ?_
  · rw [vc_zero, Real.dist_eq, sub_zero, abs_of_pos hz.1]; linarith [hz.2.1]
  · rw [vc_succ, Real.dist_eq]; linarith [hz.2.2 j]

/-- **A local diffeomorphism that fixes `(0,x₀)` and preserves `t`.** -/
theorem KasnerUpToCoord.of_localDiffeo {n : ℕ} {𝔥 : Met n} {x₀ : Fin n → ℝ} {Ψ : V n → V n} {O : Set (V n)} (hO : IsOpen O) (h0 : vc 0 x₀ ∈ O)
    (h1 : ∀ w ∈ O, ContDiffAt ℝ 1 Ψ w ∧ (∃ D : V n ≃L[ℝ] V n, HasFDerivAt Ψ (D : V n →L[ℝ] V n) w) ∧ Ψ w 0 = w 0) (h2 : Ψ (vc 0 x₀) = vc 0 x₀)
    {T₀ ρ₀ : ℝ} (hT₀ : 0 < T₀) (hρ₀ : 0 < ρ₀) (K : Nonempty (KasnerOn (cyl x₀ T₀ ρ₀) (pull Ψ 𝔥))) : KasnerUpToCoord 𝔥 x₀ := by
  intro τ hτ
  obtain ⟨K⟩ := K
  obtain ⟨c0, ⟨D₀, hD₀⟩, _⟩ := h1 _ h0
  let e := c0.toOpenPartialHomeomorph Ψ hD₀ one_ne_zero
  have he : ∀ w, e w = Ψ w := fun _ => rfl
  have hes : vc 0 x₀ ∈ e.source := c0.mem_toOpenPartialHomeomorph_source hD₀ one_ne_zero
  have het : vc 0 x₀ ∈ e.target := by have := c0.image_mem_toOpenPartialHomeomorph_target hD₀ one_ne_zero; rwa [h2] at this
  have hinv : e.symm (vc 0 x₀) = vc 0 x₀ := by have := e.left_inv hes; rwa [he, h2] at this
  have hc := e.symm.continuousAt het
  have hN : e.target ∩ e.symm ⁻¹' O ∈ 𝓝 (vc 0 x₀ : V n) :=
    inter_mem (e.open_target.mem_nhds het) (hc.preimage_mem_nhds (by rw [hinv]; exact hO.mem_nhds h0))
  obtain ⟨δ, hδ, hcyl⟩ := exists_cyl hN
  set T := min δ (τ / 2) with hT
  have hT0 : 0 < T := lt_min hδ (half_pos hτ)
  have hsub : cyl x₀ T δ ⊆ e.target ∩ e.symm ⁻¹' O := hcyl T (min_le_left _ _) δ le_rfl
  have hr : ∀ z ∈ cyl x₀ T δ, Ψ (e.symm z) = z := fun z hz => e.right_inv (hsub hz).1
  refine ⟨T, hT0, (min_le_right _ _).trans_lt (half_lt_self hτ), δ, hδ, e.symm, Ψ, pull Ψ 𝔥, x₀, fun z hz => ?_, ?_, ?_, ?_⟩
  · obtain ⟨c1, ⟨D, hD⟩, c3⟩ := h1 _ (hsub hz).2
    refine ⟨e.contDiffAt_symm (hsub hz).1 hD c1, hr z hz, ?_, fun u v => ?_⟩
    · have := c3; rw [hr z hz] at this; exact this.symm
    · have k1 := (e.hasFDerivAt_symm (hsub hz).1 hD).fderiv
      rw [pull, ContinuousLinearMap.bilinearComp_apply, k1, hD.fderiv, hr z hz]
      simp
  · rintro _ ⟨z, hz, rfl⟩; exact (h1 _ (hsub hz).2).1.continuousAt.continuousWithinAt
  · have := hc.tendsto; rw [hinv] at this; exact this.mono_left nhdsWithin_le_nhds
  · have hG : {w : V n | ∀ j : Fin n, |w j.succ - x₀ j| < δ} ∈ 𝓝 (Ψ (vc 0 x₀)) := by
      rw [h2]
      have : IsOpen {w : V n | ∀ j : Fin n, |w j.succ - x₀ j| < δ} := by
        simp only [ofPred_forall]
        exact isOpen_iInter_of_finite fun j => isOpen_lt (by fun_prop) continuous_const
      exact this.mem_nhds fun j => by rw [vc_succ, sub_self, abs_zero]; exact hδ
    obtain ⟨δ', hδ', hcyl'⟩ := exists_cyl (inter_mem (inter_mem (e.open_source.mem_nhds hes) (hO.mem_nhds h0)) (c0.continuousAt.preimage_mem_nhds hG))
    have hT' : 0 < min (min δ' T₀) T := lt_min (lt_min hδ' hT₀) hT0
    refine ⟨_, hT', _, lt_min hδ' hρ₀, fun w hw => ?_, ⟨K.mono (cyl_mono ((min_le_left _ _).trans (min_le_right _ _)) fun j => by
      rw [sub_self, abs_zero, zero_add]; exact min_le_right _ _)⟩⟩
    obtain ⟨⟨w1, w2⟩, w3⟩ := hcyl' _ ((min_le_left _ _).trans (min_le_left _ _)) _ (min_le_left _ _) hw
    have w4 := (h1 w w2).2.2
    exact ⟨Ψ w, ⟨by rw [w4]; exact hw.1, by rw [w4]; exact hw.2.1.trans (min_le_right _ _), w3⟩, e.left_inv w1⟩

/-! ## The shear map -/

theorem sum3 {a b : Fin 3} (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) (f : Fin 3 → ℝ) : ∑ j, f j = f a + f b + f 2 := by
  rw [Fin.sum_univ_three]
  fin_cases a <;> fin_cases b <;> simp_all
  ring

/-- `(t,x) ↦ (t,x + (X(x^b,x^a) - x^a) e_a)`. -/
noncomputable def shear (a b : Fin 3) (X : ℝ → ℝ → ℝ) (w : V 3) : V 3 := w + (X (w b.succ) (w a.succ) - w a.succ) • Pi.single a.succ 1

section
variable {a b : Fin 3} {X : ℝ → ℝ → ℝ}

theorem shear_self (w : V 3) : shear a b X w a.succ = X (w b.succ) (w a.succ) := by simp [shear]

theorem shear_other (w : V 3) {i : Fin 4} (h : i ≠ a.succ) : shear a b X w i = w i := by simp [shear, h]

/-- The derivative of the shear map and its inverse. -/
noncomputable def shearD (a b : Fin 3) (g m : ℝ) : V 3 →L[ℝ] V 3 :=
  ContinuousLinearMap.id ℝ (V 3) + (g • npr a.succ - m • npr b.succ - npr a.succ).smulRight (Pi.single a.succ 1)

theorem shearD_apply (g m : ℝ) (u : V 3) : shearD a b g m u = u + (g * u a.succ - m * u b.succ - u a.succ) • Pi.single a.succ 1 := rfl

noncomputable def shearE (hab : a ≠ b) {g : ℝ} (hg : g ≠ 0) (m : ℝ) : V 3 ≃L[ℝ] V 3 :=
  ContinuousLinearEquiv.ofContinuousLinearMap (shearD a b g m) (shearD a b g⁻¹ (-(g⁻¹ * m)))
    (ContinuousLinearMap.ext fun u => by
      have h : b.succ ≠ a.succ := fun h => hab (Fin.succ_injective _ h).symm
      ext i
      by_cases hi : i = a.succ
      · subst hi; simp [shearD_apply, h]; field_simp; ring
      · simp [shearD_apply, hi])
    (ContinuousLinearMap.ext fun u => by
      have h : b.succ ≠ a.succ := fun h => hab (Fin.succ_injective _ h).symm
      ext i
      by_cases hi : i = a.succ
      · subst hi; simp [shearD_apply, h]; field_simp; ring
      · simp [shearD_apply, hi])

theorem shearE_coe (hab : a ≠ b) {g : ℝ} (hg : g ≠ 0) (m : ℝ) : (shearE hab hg m : V 3 →L[ℝ] V 3) = shearD a b g m := rfl

/-- The shear map is `C¹` where `X` has continuous partial derivatives. -/
theorem shear_diff {M g : ℝ → ℝ → ℝ} {J : Set ℝ} (hJ : IsOpen J)
    (h1 : ∀ r ∈ J, ∀ y, HasDerivAt (fun r => X r y) (-M r (X r y)) r ∧ HasDerivAt (X r) (g r y) y)
    (hM : ContinuousOn (fun q : ℝ × ℝ => M q.1 (X q.1 q.2)) (J ×ˢ univ)) (hg : ContinuousOn (fun q : ℝ × ℝ => g q.1 q.2) (J ×ˢ univ))
    {w : V 3} (hw : w b.succ ∈ J) : HasFDerivAt (shear a b X) (shearD a b (g (w b.succ) (w a.succ)) (M (w b.succ) (shear a b X w a.succ))) w ∧
      ContDiffAt ℝ 1 (shear a b X) w := by
  have hU : IsOpen (J ×ˢ (univ : Set ℝ)) := hJ.prod isOpen_univ
  let f' : ℝ × ℝ → ℝ × ℝ →L[ℝ] ℝ := fun q => (-M q.1 (X q.1 q.2)) • ContinuousLinearMap.fst ℝ ℝ ℝ + g q.1 q.2 • ContinuousLinearMap.snd ℝ ℝ ℝ
  have hf : ∀ q ∈ J ×ˢ (univ : Set ℝ), HasFDerivAt (fun q : ℝ × ℝ => X q.1 q.2) (f' q) q := fun q hq => by
    have hn := hU.mem_nhds hq
    have := hasStrictFDerivAt_uncurry_coprod (𝕜 := ℝ) (f := X) (u := q) (f₁ := fun r y => (-M r (X r y)) • ContinuousLinearMap.id ℝ ℝ)
      (f₂ := fun r y => g r y • ContinuousLinearMap.id ℝ ℝ)
      (by filter_upwards [hn] with v hv
          refine (h1 v.1 hv.1 v.2).1.hasFDerivAt.congr_fderiv ?_
          ext; simp [Function.HasUncurry.uncurry])
      (by filter_upwards [hn] with v hv
          refine (h1 v.1 hv.1 v.2).2.hasFDerivAt.congr_fderiv ?_
          ext; simp [Function.HasUncurry.uncurry])
      ((hM.continuousAt hn).neg.smul continuousAt_const) ((hg.continuousAt hn).smul continuousAt_const)
    refine this.hasFDerivAt.congr_fderiv ?_
    ext <;> simp [f', Function.HasUncurry.uncurry]
  have hc : ContinuousOn f' (J ×ˢ univ) := (hM.neg.smul continuousOn_const).add (hg.smul continuousOn_const)
  have hX : ∀ q ∈ J ×ˢ (univ : Set ℝ), ContDiffAt ℝ 1 (fun q : ℝ × ℝ => X q.1 q.2) q := fun q hq =>
    contDiffAt_one_iff.2 ⟨f', _, hU.mem_nhds hq, hc, hf⟩
  let P : V 3 →L[ℝ] ℝ × ℝ := (npr b.succ).prod (npr a.succ)
  have hq : P w ∈ J ×ˢ (univ : Set ℝ) := ⟨hw, mem_univ _⟩
  constructor
  · have k1 : HasFDerivAt (fun w : V 3 => X (w b.succ) (w a.succ)) ((f' (P w)).comp P) w := (hf _ hq).comp w P.hasFDerivAt
    have k2 := (hasFDerivAt_id w).add ((k1.sub (npr a.succ).hasFDerivAt).smul_const (Pi.single a.succ (1 : ℝ) : V 3))
    refine k2.congr_fderiv ?_
    rw [shear_self]
    ext1 u
    have : ((f' (P w)).comp P) u = g (w b.succ) (w a.succ) * u a.succ - M (w b.succ) (X (w b.succ) (w a.succ)) * u b.succ := by
      change -M (w b.succ) (X (w b.succ) (w a.succ)) * u b.succ + g (w b.succ) (w a.succ) * u a.succ = _
      ring
    rw [shearD_apply, ← this]; rfl
  · have k1 : ContDiffAt ℝ 1 (fun w : V 3 => X (w b.succ) (w a.succ)) w := ContDiffAt.comp (g := fun q : ℝ × ℝ => X q.1 q.2) w (hX _ hq) P.contDiff.contDiffAt
    exact contDiffAt_id.add ((k1.sub (npr a.succ).contDiff.contDiffAt).smul contDiffAt_const)

end

end Flrw.Gen
