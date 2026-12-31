import Interior.Levels

/-! # The uniqueness hypotheses from the reduced list (three levels, `k ≥ 6`) -/

namespace Interior
open Metric Set Filter Topology Module

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The constant can be enlarged and the radius can be reduced. -/
lemma Hyp.mono {D : System Y E} {r C C' ε ε' : ℝ} (h : Hyp D r C ε) (hC : C ≤ C') (h0 : 0 < ε')
    (hε : ε' ≤ ε) : Hyp D r C' ε' where
  r_pos := h.r_pos
  C_nonneg := h.C_nonneg.trans hC
  ε₁_pos := h0
  low_le := h.low_le
  Pr_idem := h.Pr_idem
  Pr_low u := (h.Pr_low u).trans (mul_le_mul_of_nonneg_right hC (apply_nonneg _ _))
  S_low u := (h.S_low u).trans (mul_le_mul_of_nonneg_right hC (apply_nonneg _ _))
  S_Z := h.S_Z
  e_norm := h.e_norm
  e_Z := h.e_Z
  P_e := h.P_e
  P_low z hz := (h.P_low z hz).trans (mul_le_mul_of_nonneg_right hC (apply_nonneg _ _))
  P_S := h.P_S
  contract := h.contract
  expand := h.expand
  top u hu := (h.top u (hu.trans hε)).trans
    (add_le_add le_rfl (mul_le_mul_of_nonneg_right hC (apply_nonneg _ _)))
  quad u hu := (h.quad u (hu.trans hε)).trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right hC (apply_nonneg _ _)) (norm_nonneg _))
  cont u hu η hη := by
    obtain ⟨δ, hδ, h1⟩ := h.cont u (hu.trans hε) η hη
    exact ⟨δ, hδ, fun u' hu' => h1 u' (hu'.trans hε)⟩
  M_zero := h.M_zero
  M_inv u hu hs := h.M_inv u hu (hs.trans hε)
  Psi_M z hz hs := h.Psi_M z hz (hs.trans hε)
  Pr_Psi z hz hs := h.Pr_Psi z hz (hs.trans hε)
  Psi_quad z hz hs := (h.Psi_quad z hz (hs.trans hε)).trans
    (mul_le_mul_of_nonneg_right hC (by positivity))
  tangent u hu u' hu' hs hs' := (h.tangent u hu u' hu' (hs.trans hε) (hs'.trans hε)).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hC
      (add_nonneg (apply_nonneg _ _) (apply_nonneg _ _))) (apply_nonneg _ _))

/-- Additional reduced hypotheses for uniqueness. `Y₂ = X^{k-2}` now has its own linear data, and
`J₂ : X^{k-2} → X^{k-3}` is compact. -/
structure Reduced₂ {Y Y₁ Y₂ Y₃ Q Q₂ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
    [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [InnerProductSpace ℝ Y₂]
    [NormedAddCommGroup Y₃] [NormedSpace ℝ Y₃] [NormedAddCommGroup Q] [NormedSpace ℝ Q]
    [NormedAddCommGroup Q₂] [NormedSpace ℝ Q₂]
    (Φ : Y → Y) (T Pr : Y →L[ℝ] Y) (T₂ Pr₂ : Y₂ →L[ℝ] Y₂) (J : Y →L[ℝ] Y₁) (J₁ : Y₁ →L[ℝ] Y₂)
    (J₂ : Y₂ →L[ℝ] Y₃) (c : Y → Q) (R : Q →L[ℝ] Y) (c₂ : Y₂ → Q₂) (R₂ : Q₂ →L[ℝ] Y₂)
    (jQ : Q →L[ℝ] Q₂) (ρ : ℝ) : Prop where
  J₁_inj : Function.Injective J₁
  J₁_norm : ∀ u, ‖J₁ u‖ ≤ ‖u‖
  level₂ : LevelHyp T₂ Pr₂ J₂ ρ                                   -- level `k-2`
  J₂_map : LevelMap T Pr T₂ Pr₂ (J₁.comp J)
  constr₂ : ConstraintHyp c₂ R₂ Pr₂
  c_comp₂ : ∀ u, c₂ (J₁ (J u)) = jQ (c u)
  R_comp₂ : ∀ q, J₁ (J (R q)) = R₂ (jQ q)
  diff2 : ∀ n : ℕ, ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
    ‖J₁ (J (Φ^[n] u - Φ^[n] u' - (T ^ n) (u - u')))‖ ≤ C * (‖u‖ + ‖u'‖) * ‖J (u - u')‖ -- (5.8)
  diff1 : ∀ᶠ n : ℕ in atTop, ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
    ‖J (Φ^[n] u - Φ^[n] u')‖ ≤ ρ ^ n / 4 * ‖J (u - u')‖ + C * ‖J₁ (J (u - u'))‖        -- (5.9)

section Build
variable {Y Y₁ Y₂ Y₃ Q Q₁ Q₂ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
    [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [InnerProductSpace ℝ Y₂]
    [NormedAddCommGroup Y₃] [NormedSpace ℝ Y₃] [NormedAddCommGroup Q] [NormedSpace ℝ Q]
    [NormedAddCommGroup Q₁] [NormedSpace ℝ Q₁] [NormedAddCommGroup Q₂] [NormedSpace ℝ Q₂]
    {Φ : Y → Y} {T Pr : Y →L[ℝ] Y} {T₁ Pr₁ : Y₁ →L[ℝ] Y₁} {T₂ Pr₂ : Y₂ →L[ℝ] Y₂}
    {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂} {J₂ : Y₂ →L[ℝ] Y₃}
    {c : Y → Q} {R : Q →L[ℝ] Y} {c₁ : Y₁ → Q₁} {R₁ : Q₁ →L[ℝ] Y₁} {jQ₁ : Q →L[ℝ] Q₁}
    {c₂ : Y₂ → Q₂} {R₂ : Q₂ →L[ℝ] Y₂} {jQ : Q →L[ℝ] Q₂} {ρ : ℝ}

theorem Reduced₂.diffHyp [CompleteSpace Y₂]
    (h : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ)
    (h₂ : Reduced₂ Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ ρ)
    {P : Pr.range →L[ℝ] Pr.range} (hP : Split h.level.res ρ P) (hfin : FiniteDimensional ℝ P.range)
    (Psi : Y → Y) :
    ∀ᶠ n : ℕ in atTop, ∃ C ε₁ : ℝ, 0 ≤ C ∧ 0 < ε₁ ∧ ∀ C' ≥ C, ∀ ε' ≤ ε₁,
      DiffHyp (mkSystem Φ T Pr J h.J_inj c Psi P n)
        ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂)) (ρ ^ n) C' ε' := by
  obtain ⟨⟨CP, hCP, hPb⟩, h52⟩ := lower_52 h.ρ_pos h.level h₂.level₂ h₂.J₂_map hP
  obtain ⟨Kt, hKt, δt, hδt, ht⟩ := tangent_lower h.constr.smooth R (J₁.comp J) jQ
    h₂.constr₂.smooth R₂ h₂.c_comp₂ h₂.R_comp₂
  -- on the finite-dimensional space `ran P` all norms are equivalent
  obtain ⟨Kn₀, -, hKn⟩ := LinearMap.exists_antilipschitzWith
    (((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂) ∘ₗ Pr.range.subtype ∘ₗ P.range.subtype) (by
      rw [LinearMap.ker_eq_bot]
      exact (h₂.J₁_inj.comp h.J_inj).comp (Subtype.val_injective.comp Subtype.val_injective))
  obtain ⟨Kn, hKn0, hKn'⟩ : ∃ Kn : ℝ, 0 ≤ Kn ∧ ∀ z : Pr.range, ‖J (P z)‖ ≤ Kn * ‖J₁ (J (P z))‖ := by
    refine ⟨Kn₀, Kn₀.2, fun z => ?_⟩
    have h1 := hKn.le_mul_dist (⟨P z, z, rfl⟩ : P.range) 0
    rw [dist_zero_right, map_zero, dist_zero_right] at h1
    exact (h.J_norm _).trans h1
  filter_upwards [h52, h₂.diff1] with n h52 hd1
  obtain ⟨C₁, hC₁, ε₁, hε₁, hd1⟩ := hd1
  obtain ⟨C₂, hC₂, ε₂, hε₂, hd2⟩ := h₂.diff2 n
  have hJT : ∀ (m : ℕ) v, J₁ (J ((T ^ m) v)) = (T₂ ^ m) (J₁ (J v)) := fun m v => by
    induction m generalizing v with
    | zero => rfl
    | succ m ih =>
      rw [pow_succ, pow_succ]
      show J₁ (J ((T ^ m) (T v))) = (T₂ ^ m) (T₂ (J₁ (J v)))
      rw [ih]; exact congrArg _ (h₂.J₂_map.map v)
  have heP : ∀ (z : Y) (hz : Pr z = z), (mkSystem Φ T Pr J h.J_inj c Psi P n).e
      ((mkSystem Φ T Pr J h.J_inj c Psi P n).P z) = P ⟨z, h.level.mem_range.2 hz⟩ := fun z hz => by
    have e1 : (Pr : Y →ₗ[ℝ] Y).rangeRestrict z = ⟨z, h.level.mem_range.2 hz⟩ := Subtype.ext hz
    show (((eqvE J h.J_inj Pr P).symm ((eqvE J h.J_inj Pr P)
      ((P : Pr.range →ₗ[ℝ] Pr.range).rangeRestrict ((Pr : Y →ₗ[ℝ] Y).rangeRestrict z))) : P.range)
        : Pr.range).1 = _
    rw [LinearEquiv.symm_apply_apply, e1]; rfl
  have hPn : ∀ (z : Y) (hz : Pr z = z), ‖(mkSystem Φ T Pr J h.J_inj c Psi P n).P z‖
      = ‖J (P ⟨z, h.level.mem_range.2 hz⟩)‖ := fun z hz => by
    have e1 : (Pr : Y →ₗ[ℝ] Y).rangeRestrict z = ⟨z, h.level.mem_range.2 hz⟩ := Subtype.ext hz
    show ‖J (P ((Pr : Y →ₗ[ℝ] Y).rangeRestrict z) : Pr.range)‖ = _
    rw [e1]
  have hE : ∀ p, ∃ w : Pr.range, P w = w ∧ (mkSystem Φ T Pr J h.J_inj c Psi P n).e p = w := fun p =>
    ⟨((eqvE J h.J_inj Pr P).symm p : P.range), by
        obtain ⟨y, hy⟩ := ((eqvE J h.J_inj Pr P).symm p).2
        rw [← hy]; exact hP.idem y, rfl⟩
  have hPr1 := norm_nonneg Pr₂
  have hT1 := norm_nonneg (T₂ ^ n)
  have hKC : 0 ≤ Kn * CP := mul_nonneg hKn0 hCP
  refine ⟨‖Pr₂‖ + ‖T₂ ^ n‖ + Kn * CP + C₁ + C₂ + Kt, min (min ε₁ ε₂) δt, by positivity, by positivity,
    fun C hC ε hε => ?_⟩
  have mono : ∀ {a x : ℝ}, 0 ≤ x → a ≤ C → a * x ≤ C * x := fun hx ha =>
    mul_le_mul_of_nonneg_right ha hx
  have small : ∀ {x : ℝ}, x ≤ ε → x ≤ ε₁ ∧ x ≤ ε₂ ∧ x ≤ δt := fun hx => by
    have := hx.trans hε; simp only [le_min_iff] at this; tauto
  constructor
  · exact fun u => h₂.J₁_norm (J u)
  · intro u
    show ‖J₁ (J (Pr u))‖ ≤ C * ‖J₁ (J u)‖
    rw [show J₁ (J (Pr u)) = Pr₂ (J₁ (J u)) from h₂.J₂_map.proj u]
    exact (Pr₂.le_opNorm _).trans (mono (norm_nonneg _) (by linarith))
  · intro u
    show ‖J₁ (J ((T ^ n) u))‖ ≤ C * ‖J₁ (J u)‖
    rw [hJT]
    exact ((T₂ ^ n).le_opNorm _).trans (mono (norm_nonneg _) (by linarith))
  · intro z hz
    rw [hPn z hz]
    show _ ≤ C * ‖J₁ (J z)‖
    refine (hKn' _).trans ((mul_le_mul_of_nonneg_left (hPb ⟨z, _⟩) hKn0).trans ?_)
    rw [← mul_assoc]; exact mono (norm_nonneg _) (by linarith)
  · intro z hz
    show ‖J₁ (J ((T ^ n) (z - (mkSystem Φ T Pr J h.J_inj c Psi P n).e _)))‖ ≤ _
    rw [heP z hz]; exact h52.1 ⟨z, _⟩
  · intro p
    obtain ⟨w, hw, hw'⟩ := hE p
    show 4 * ρ ^ n * ‖J₁ (J ((mkSystem Φ T Pr J h.J_inj c Psi P n).e p))‖
      ≤ ‖J₁ (J ((T ^ n) ((mkSystem Φ T Pr J h.J_inj c Psi P n).e p)))‖
    rw [hw']; exact h52.2 w hw
  · intro u u' hu hu'
    refine (hd2 u u' (small hu).2.1 (small hu').2.1).trans ?_
    show _ ≤ C * (‖u‖ + ‖u'‖) * ‖J (u - u')‖
    exact mul_le_mul_of_nonneg_right (mono (by positivity) (by linarith)) (norm_nonneg _)
  · intro u u' hu hu'
    exact (hd1 u u' (small hu).1 (small hu').1).trans
      (add_le_add le_rfl (mono (norm_nonneg _) (by linarith)))
  · intro u hu u' hu' hs hs'
    have hn1 : ∀ v, ‖(J₁.comp J) v‖ ≤ ‖v‖ := fun v => (h₂.J₁_norm _).trans (h.J_norm v)
    have h1 := ht u u' ((hn1 u).trans (small hs).2.2) ((hn1 u').trans (small hs').2.2) hu hu'
    rw [← h.constr.proj] at h1
    refine h1.trans ?_
    show Kt * (‖J₁ (J u)‖ + ‖J₁ (J u')‖) * ‖J₁ (J (u - u'))‖ ≤ C * (‖J₁ (J u)‖ + ‖J₁ (J u')‖) * ‖J₁ (J (u - u'))‖
    exact mul_le_mul_of_nonneg_right (mono (by positivity) (by linarith)) (norm_nonneg _)

/-- **The three hypothesis structures from the reduced list**, for every `ρ > 0`. (`ρ < 1` for
Theorem 3, `ρ > 1` for `theoremA_bounded`.) -/
theorem reduced_hyps [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂]
    (h : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ)
    (h₂ : Reduced₂ Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ ρ) :
    ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), Split h.level.res ρ P ∧
      FiniteDimensional ℝ P.range ∧ ∀ᶠ n : ℕ in atTop, ∃ C ε₁ : ℝ,
        let D := mkSystem Φ T Pr J h.J_inj c Psi P n
        Hyp D (ρ ^ n) C ε₁ ∧ DiffHyp D ((normSeminorm ℝ Y₂).comp
          ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂)) (ρ ^ n) C ε₁ ∧ ChartHyp D C ε₁ := by
  obtain ⟨P, Psi, hP, hfE, ⟨δ, hδ, hPsi⟩, hyp⟩ := h.hyp
  have hfin : FiniteDimensional ℝ P.range := (eqvE J h.J_inj Pr P).symm.finiteDimensional
  refine ⟨P, Psi, hP, hfin, ?_⟩
  filter_upwards [hyp, Reduced₂.diffHyp h h₂ hP hfin Psi] with n hyp hdiff
  obtain ⟨C, ε, hyp⟩ := hyp
  obtain ⟨C', ε', hC', hε', hdiff⟩ := hdiff
  have hC := hyp.C_nonneg
  have hε := hyp.ε₁_pos
  have hpr := norm_nonneg Pr
  set K := C + C' + ‖Pr‖ with hK
  set e := min (min ε ε') δ with he
  have he0 : 0 < e := by positivity
  exact ⟨K, e, hyp.mono (by linarith) he0 ((min_le_left _ _).trans (min_le_left _ _)),
    hdiff K (by linarith) e ((min_le_left _ _).trans (min_le_right _ _)),
    fun u => (Pr.le_opNorm u).trans (mul_le_mul_of_nonneg_right (by linarith) (norm_nonneg u)),
    fun u hu hs => hPsi u (hs.trans (min_le_right _ _)) hu⟩

/-- **Theorem 3 from the reduced list**: existence, Lipschitz dependence, and the graph. -/
theorem reduced_main [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂] (hρ : ρ < 1)
    (h : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ₁ ρ)
    (h₂ : Reduced₂ Φ T Pr T₂ Pr₂ J J₁ J₂ c R c₂ R₂ jQ ρ) :
    ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), Split h.level.res ρ P ∧
      FiniteDimensional ℝ P.range ∧ ∀ᶠ n : ℕ in atTop, ∃ ε₁ > 0,
        let D := mkSystem Φ T Pr J h.J_inj c Psi P n
        Existence D (ρ ^ n) ε₁ ∧ Lipschitz D (ρ ^ n) ∧ Graph D (ρ ^ n) := by
  obtain ⟨P, Psi, hP, hfin, H⟩ := reduced_hyps h h₂
  refine ⟨P, Psi, hP, hfin, ?_⟩
  filter_upwards [H, eventually_gt_atTop 0] with n hn hn0
  obtain ⟨C, ε, h1, h2, h3⟩ := hn
  have hr1 : ρ ^ n < 1 := pow_lt_one₀ h.ρ_pos.le hρ hn0.ne'
  exact ⟨ε, h1.ε₁_pos, Interior.existence h1 hr1, Interior.lipschitz h1 hr1 h2,
    Interior.graph h1 hr1 h2 h3⟩

end Build
end Interior
