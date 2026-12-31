import Interior.Hilbert
import Interior.Chart
import Interior.Theorems

/-! # The hypotheses `Hyp`, `DiffHyp`, `ChartHyp` from a shorter list

`Reduced` replaces the fields on `P`, (5.2), the chart, and (4.1) by: two-level estimates for the
linear map on each level, compact embeddings, no multiplier of modulus `ρ`, and a `C²` constraint map
with a bounded right inverse on each level. -/

namespace Interior
open Metric Set Filter Topology Module

/-- The linear hypotheses on one level `V = X^j`. `Pr` is the projection onto `Z^j`, `ι` is the
inclusion into the next lower level. -/
structure LevelHyp {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W] (T Pr : V →L[ℝ] V) (ι : V →L[ℝ] W) (ρ : ℝ) : Prop where
  idem : ∀ v, Pr (Pr v) = Pr v
  inv : ∀ v, Pr v = v → Pr (T v) = T v
  compact : IsCompactOperator ι                                   -- Rellich
  noMult : ∀ a b : ℝ, a ^ 2 + b ^ 2 = ρ ^ 2 → ∀ x y, Pr x = x → Pr y = y →
    T x = a • x - b • y → T y = b • x + a • y → x = 0 ∧ y = 0     -- Theorem 3, on `Z` only
  two : ∃ n > 0, ∃ a ≥ 0, ∃ C ≥ 0, a < ρ ^ n ∧ ∀ v, Pr v = v →
    ‖(T ^ n) v‖ ≤ a * ‖v‖ + C * ‖ι v‖                             -- (3.6), linear, one `n`

variable {V W V' W' : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup V'] [InnerProductSpace ℝ V']
  [NormedAddCommGroup W'] [NormedSpace ℝ W']

namespace LevelHyp
variable {T Pr : V →L[ℝ] V} {ι : V →L[ℝ] W} {ρ : ℝ}

lemma mem_range (h : LevelHyp T Pr ι ρ) {v : V} : v ∈ Pr.range ↔ Pr v = v :=
  ⟨by rintro ⟨w, rfl⟩; exact h.idem w, fun hv => ⟨v, hv⟩⟩

/-- `T` on `Z`. -/
def res (h : LevelHyp T Pr ι ρ) : Pr.range →L[ℝ] Pr.range :=
  (T.comp Pr.range.subtypeL).codRestrict Pr.range fun v =>
    h.mem_range.2 (h.inv _ (h.mem_range.1 v.2))

lemma res_pow (h : LevelHyp T Pr ι ρ) (m : ℕ) (z : Pr.range) : (((h.res ^ m) z : Pr.range) : V) = (T ^ m) z := by
  induction m generalizing z with
  | zero => rfl
  | succ m ih => rw [pow_succ, pow_succ]; exact ih _

theorem split [CompleteSpace V] (h : LevelHyp T Pr ι ρ) (hρ : 0 < ρ) :
    ∃ P : Pr.range →L[ℝ] Pr.range, Split h.res ρ P ∧ FiniteDimensional ℝ P.range := by
  have hcl : IsClosed (Pr.range : Set V) := by
    have : (Pr.range : Set V) = {v | Pr v = v} := by ext v; exact h.mem_range
    rw [this]; exact isClosed_eq Pr.continuous continuous_id
  have : CompleteSpace Pr.range := hcl.completeSpace_coe
  obtain ⟨n, hn, a, ha, C, hC, haρ, h2⟩ := h.two
  refine exists_split h.res (ι.comp Pr.range.subtypeL) (h.compact.comp_clm _) hρ ?_ hn ha hC haρ
    fun u => ?_
  · intro a b hab x y hx hy
    have := h.noMult a b hab x y (h.mem_range.1 x.2) (h.mem_range.1 y.2)
      (congrArg Subtype.val hx) (congrArg Subtype.val hy)
    exact ⟨Subtype.ext this.1, Subtype.ext this.2⟩
  · have := h2 u (h.mem_range.1 u.2)
    rwa [← h.res_pow] at this

end LevelHyp

/-- An inclusion of levels that is compatible with the linear map and with `Π`. -/
structure LevelMap (T Pr : V →L[ℝ] V) (T' Pr' : V' →L[ℝ] V') (J : V →L[ℝ] V') : Prop where
  map : ∀ v, J (T v) = T' (J v)
  proj : ∀ v, J (Pr v) = Pr' (J v)

/-- Transfer to a lower level: agreement of the projections, and (5.2) in the lower norm. -/
theorem lower_52 {T Pr : V →L[ℝ] V} {T' Pr' : V' →L[ℝ] V'} {ι : V →L[ℝ] W} {ι' : V' →L[ℝ] W'}
    {J : V →L[ℝ] V'} {ρ : ℝ} (hρ : 0 < ρ) [CompleteSpace V'] (h : LevelHyp T Pr ι ρ)
    (h' : LevelHyp T' Pr' ι' ρ) (hJ : LevelMap T Pr T' Pr' J)
    {P : Pr.range →L[ℝ] Pr.range} (hP : Split h.res ρ P) :
    (∃ C ≥ 0, ∀ z : Pr.range, ‖J (P z)‖ ≤ C * ‖J z‖) ∧ ∀ᶠ n : ℕ in atTop,
      (∀ z : Pr.range, ‖J ((T ^ n) (z - P z))‖ ≤ ρ ^ n / 4 * ‖J z‖) ∧
      ∀ p : Pr.range, P p = p → 4 * ρ ^ n * ‖J p‖ ≤ ‖J ((T ^ n) p)‖ := by
  obtain ⟨P', hP', -⟩ := h'.split hρ
  let B : Pr.range →L[ℝ] Pr'.range := (J.comp Pr.range.subtypeL).codRestrict Pr'.range fun z =>
    h'.mem_range.2 (by
      show Pr' (J z) = J z
      rw [← hJ.proj, h.mem_range.1 z.2])
  have hB : ∀ z, B (h.res z) = h'.res (B z) := fun z => Subtype.ext (hJ.map z)
  have hBP := hP.intertwine hP' B hB
  have hTm : ∀ (m : ℕ) v, J ((T ^ m) v) = (T' ^ m) (J v) := fun m v => by
    induction m generalizing v with
    | zero => rfl
    | succ m ih =>
      rw [pow_succ, pow_succ]
      show J ((T ^ m) (T v)) = (T' ^ m) (T' (J v)); rw [ih, hJ.map]
  refine ⟨⟨‖P'‖, norm_nonneg P', fun z => ?_⟩, ?_⟩
  · have h1 : ‖B (P z)‖ ≤ ‖P'‖ * ‖B z‖ := by rw [hBP]; exact P'.le_opNorm _
    exact h1
  · filter_upwards [hP'.eventually_52] with n hn
    refine ⟨fun z => ?_, fun p hp => ?_⟩
    · have h1 := hn.1 (B z)
      rw [← hBP, ← map_sub] at h1
      have h2 : (((h'.res ^ n) (B (z - P z)) : Pr'.range) : V') = J ((T ^ n) (z - P z)) := by
        rw [h'.res_pow, hTm]; rfl
      rw [← h2]; exact h1
    · have h1 := hn.2 (B p) (by rw [← hBP, hp])
      have h2 : (((h'.res ^ n) (B p) : Pr'.range) : V') = J ((T ^ n) p) := by
        rw [h'.res_pow, hTm]; rfl
      rw [← h2]; exact h1

/-- A constraint map on one level with a bounded right inverse (4.1, Lemma 4.1). -/
structure ConstraintHyp {V Q : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [NormedAddCommGroup Q] [NormedSpace ℝ Q] (c : V → Q) (R : Q →L[ℝ] V) (Pr : V →L[ℝ] V) : Prop where
  smooth : ContDiffAt ℝ 2 c 0                                     -- `𝒞` is `C²` near 0
  zero : c 0 = 0                                                  -- `𝒞(0) = 0`
  right : ∀ q, fderiv ℝ c 0 (R q) = q                             -- `D𝒞(0) R = 1`
  proj : ∀ v, Pr v = v - R (fderiv ℝ c 0 v)                       -- definition of `Π`

/-- **The reduced list of hypotheses for existence.** `Y = X^k`, `Y₁ = X^{k-1}`, `Y₂ = X^{k-2}`.
`Φ` is the half-period map, `T = DΦ(0)`. The constants in the nonlinear estimates may depend on `n`. -/
structure Reduced {Y Y₁ Y₂ Q Q₁ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
    [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [NormedSpace ℝ Y₂]
    [NormedAddCommGroup Q] [NormedSpace ℝ Q] [NormedAddCommGroup Q₁] [NormedSpace ℝ Q₁]
    (Φ : Y → Y) (T Pr : Y →L[ℝ] Y) (T₁ Pr₁ : Y₁ →L[ℝ] Y₁) (J : Y →L[ℝ] Y₁) (J₁ : Y₁ →L[ℝ] Y₂)
    (c : Y → Q) (R : Q →L[ℝ] Y) (c₁ : Y₁ → Q₁) (R₁ : Q₁ →L[ℝ] Y₁) (jQ : Q →L[ℝ] Q₁) (ρ : ℝ) : Prop where
  ρ_pos : 0 < ρ
  J_inj : Function.Injective J
  J_norm : ∀ u, ‖J u‖ ≤ ‖u‖
  level : LevelHyp T Pr J ρ                                       -- level `k`
  level₁ : LevelHyp T₁ Pr₁ J₁ ρ                                   -- level `k-1`
  J_map : LevelMap T Pr T₁ Pr₁ J
  constr : ConstraintHyp c R Pr
  constr₁ : ConstraintHyp c₁ R₁ Pr₁
  c_comp : ∀ u, c₁ (J u) = jQ (c u)
  R_comp : ∀ q, J (R q) = R₁ (jQ q)
  top : ∀ᶠ n : ℕ in atTop, ∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε →
    ‖Φ^[n] u‖ ≤ ρ ^ n / 4 * ‖u‖ + C * ‖J u‖                       -- (5.3) = (3.6), nonlinear
  quad : ∀ n : ℕ, ∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε →
    ‖J (Φ^[n] u - (T ^ n) u)‖ ≤ C * ‖J u‖ * ‖u‖                   -- (5.4)
  cont : ∀ n : ℕ, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ∀ η > 0, ∃ δ > 0, ∀ u', ‖u'‖ ≤ ε →
    ‖J (u' - u)‖ < δ → ‖J (Φ^[n] u' - Φ^[n] u)‖ < η               -- (5.5)
  inv : ∀ n : ℕ, ∃ ε > 0, ∀ u, c u = 0 → ‖u‖ ≤ ε → c (Φ^[n] u) = 0 -- Lemma 2.1

section Build
variable {Y Y₁ Y₂ Q Q₁ : Type*} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
    [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [NormedSpace ℝ Y₂]
    [NormedAddCommGroup Q] [NormedSpace ℝ Q] [NormedAddCommGroup Q₁] [NormedSpace ℝ Q₁]
    {Φ : Y → Y} {T Pr : Y →L[ℝ] Y} {T₁ Pr₁ : Y₁ →L[ℝ] Y₁} {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂}
    {c : Y → Q} {R : Q →L[ℝ] Y} {c₁ : Y₁ → Q₁} {R₁ : Q₁ →L[ℝ] Y₁} {jQ : Q →L[ℝ] Q₁} {ρ : ℝ}

/-- The unstable space, as a subspace of `Y₁`, so that it carries the norm of `X^{k-1}`. -/
abbrev ESp (J : Y →L[ℝ] Y₁) (Pr : Y →L[ℝ] Y) (P : Pr.range →L[ℝ] Pr.range) : Submodule ℝ Y₁ :=
  P.range.map ((J : Y →ₗ[ℝ] Y₁) ∘ₗ Pr.range.subtype)

/-- `J` identifies `ran P ⊂ X^k` with its image in `X^{k-1}`. -/
noncomputable def eqvE (J : Y →L[ℝ] Y₁) (hJ : Function.Injective J) (Pr : Y →L[ℝ] Y)
    (P : Pr.range →L[ℝ] Pr.range) : P.range ≃ₗ[ℝ] ESp J Pr P :=
  Submodule.equivMapOfInjective ((J : Y →ₗ[ℝ] Y₁) ∘ₗ Pr.range.subtype)
    (hJ.comp Subtype.val_injective) P.range

/-- The system of `Statement.lean` built from the reduced data. -/
noncomputable def mkSystem (Φ : Y → Y) (T Pr : Y →L[ℝ] Y) (J : Y →L[ℝ] Y₁)
    (hJ : Function.Injective J) (c : Y → Q) (Psi : Y → Y) (P : Pr.range →L[ℝ] Pr.range) (n : ℕ) :
    System Y (ESp J Pr P) where
  low := (normSeminorm ℝ Y₁).comp (J : Y →ₗ[ℝ] Y₁)
  F := Φ^[n]
  S := ((T ^ n : Y →L[ℝ] Y) : Y →ₗ[ℝ] Y)
  M := {u | c u = 0}
  Pr := (Pr : Y →ₗ[ℝ] Y)
  Psi := Psi
  e := Pr.range.subtype ∘ₗ P.range.subtype ∘ₗ
    (eqvE J hJ Pr P).symm.toLinearMap
  P := (eqvE J hJ Pr P).toLinearMap ∘ₗ
    ((P : Pr.range →ₗ[ℝ] Pr.range).rangeRestrict) ∘ₗ ((Pr : Y →ₗ[ℝ] Y).rangeRestrict)

/-- **Reduction theorem for existence.** For all large `n₀` the hypotheses `Hyp` hold with
`F = Φ^{n₀}` and `r = ρ^{n₀}`. -/
theorem Reduced.hyp [CompleteSpace Y] [CompleteSpace Y₁]
    (h : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ) :
    ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), Split h.level.res ρ P ∧
      FiniteDimensional ℝ (ESp J Pr P) ∧
      (∃ δ > 0, ∀ u, ‖u‖ ≤ δ → c u = 0 → Psi (Pr u) = u) ∧
      ∀ᶠ n : ℕ in atTop, ∃ C ε₁ : ℝ,
        Hyp (mkSystem Φ T Pr J h.J_inj c Psi P n) (ρ ^ n) C ε₁ := by
  obtain ⟨P, hP, hfin⟩ := h.level.split h.ρ_pos
  obtain ⟨⟨CP, hCP, hPb⟩, h52⟩ := lower_52 h.ρ_pos h.level h.level₁ h.J_map hP
  obtain ⟨Psi, KΨ, hKΨ, δΨ, hδΨ, hΨ, hΨ'⟩ := chart h.constr.smooth h.constr.zero R h.constr.right
  obtain ⟨Kt, hKt, δt, hδt, ht⟩ := tangent_lower h.constr.smooth R J jQ h.constr₁.smooth R₁
    h.c_comp h.R_comp
  refine ⟨P, Psi, hP, inferInstance, ⟨δΨ, hδΨ, fun u hu hc => by
    rw [h.constr.proj]; exact hΨ' u hu hc⟩, ?_⟩
  filter_upwards [h52, h.top, eventually_gt_atTop 0] with n h52 htop hn
  obtain ⟨Ct, hCt, εt, hεt, htop⟩ := htop
  obtain ⟨Cq, hCq, εq, hεq, hquad⟩ := h.quad n
  obtain ⟨εc, hεc, hcont⟩ := h.cont n
  obtain ⟨εi, hεi, hinv⟩ := h.inv n
  -- facts on the built system
  set D := mkSystem Φ T Pr J h.J_inj c Psi P n with hD
  have hlow : ∀ u, D.low u = ‖J u‖ := fun u => rfl
  have hS : ∀ u, D.S u = (T ^ n) u := fun u => rfl
  have hJT : ∀ (m : ℕ) v, J ((T ^ m) v) = (T₁ ^ m) (J v) := fun m v => by
    induction m generalizing v with
    | zero => rfl
    | succ m ih =>
      rw [pow_succ, pow_succ]
      show J ((T ^ m) (T v)) = (T₁ ^ m) (T₁ (J v)); rw [ih, h.J_map.map]
  have heP : ∀ (z : Y) (hz : Pr z = z), D.e (D.P z) = P ⟨z, h.level.mem_range.2 hz⟩ := fun z hz => by
    have e1 : (Pr : Y →ₗ[ℝ] Y).rangeRestrict z = ⟨z, h.level.mem_range.2 hz⟩ := Subtype.ext hz
    show (((eqvE J h.J_inj Pr P).symm ((eqvE J h.J_inj Pr P)
      ((P : Pr.range →ₗ[ℝ] Pr.range).rangeRestrict ((Pr : Y →ₗ[ℝ] Y).rangeRestrict z))) : P.range)
        : Pr.range).1 = _
    rw [LinearEquiv.symm_apply_apply, e1]; rfl
  have hE : ∀ p, ∃ w : Pr.range, P w = w ∧ D.e p = w := fun p =>
    ⟨((eqvE J h.J_inj Pr P).symm p : P.range), by
        obtain ⟨y, hy⟩ := ((eqvE J h.J_inj Pr P).symm p).2
        rw [← hy]; exact hP.idem y, rfl⟩
  have hJe : ∀ p, J (D.e p) = p := fun p =>
    congrArg Subtype.val ((eqvE J h.J_inj Pr P).apply_symm_apply p)
  have hEn : ∀ p, ‖J (D.e p)‖ = ‖p‖ := fun p => by rw [hJe]; rfl
  have hPrT : ∀ (m : ℕ) z, Pr z = z → Pr ((T ^ m) z) = (T ^ m) z := fun m => by
    induction m with
    | zero => exact fun z hz => hz
    | succ m ih =>
      intro z hz; rw [pow_succ]; exact ih (T z) (h.level.inv z hz)
  have hzc : ∀ z, Pr z = z ↔ fderiv ℝ c 0 z = 0 := fun z => by
    constructor
    · intro hz
      have e1 : R (fderiv ℝ c 0 z) = 0 := by
        have := h.constr.proj z; rw [hz] at this
        exact (sub_eq_self.1 this.symm)
      rw [← h.constr.right (fderiv ℝ c 0 z), e1, map_zero]
    · intro hz; rw [h.constr.proj, hz, map_zero, sub_zero]
  set C := ‖Pr₁‖ + ‖T₁ ^ n‖ + CP + Ct + Cq + KΨ + Kt with hC
  have hPr1 := norm_nonneg Pr₁
  have hT1 := norm_nonneg (T₁ ^ n)
  have mono : ∀ {a x : ℝ}, 0 ≤ x → a ≤ C → a * x ≤ C * x := fun hx ha =>
    mul_le_mul_of_nonneg_right ha hx
  refine ⟨C, min (min (min εt εq) (min εc εi)) (min δΨ δt), ?_⟩
  have small : ∀ {x : ℝ}, x ≤ min (min (min εt εq) (min εc εi)) (min δΨ δt) →
      x ≤ εt ∧ x ≤ εq ∧ x ≤ εc ∧ x ≤ εi ∧ x ≤ δΨ ∧ x ≤ δt := fun hx => by
    simp only [le_min_iff] at hx; tauto
  constructor
  · exact pow_pos h.ρ_pos n
  · positivity
  · positivity
  · exact h.J_norm
  · exact h.level.idem
  · intro u
    show ‖J (Pr u)‖ ≤ C * ‖J u‖
    rw [h.J_map.proj]
    exact (Pr₁.le_opNorm _).trans (mono (norm_nonneg _) (by linarith))
  · intro u
    show ‖J ((T ^ n) u)‖ ≤ C * ‖J u‖
    rw [hJT]
    exact ((T₁ ^ n).le_opNorm _).trans (mono (norm_nonneg _) (by linarith))
  · exact hPrT n
  · exact hEn
  · intro p
    obtain ⟨w, -, hw⟩ := hE p
    show Pr (D.e p) = D.e p
    rw [hw]; exact h.level.mem_range.1 w.2
  · intro p
    obtain ⟨w, hw, hw'⟩ := hE p
    have hz : Pr (D.e p) = D.e p := by rw [hw']; exact h.level.mem_range.1 w.2
    have e1 : D.e (D.P (D.e p)) = D.e p := by
      rw [heP _ hz]
      have : (⟨D.e p, h.level.mem_range.2 hz⟩ : Pr.range) = w := Subtype.ext hw'
      rw [this, hw, hw']
    have e2 := congrArg J e1
    rw [hJe, hJe] at e2
    exact Subtype.ext e2
  · intro z hz
    rw [← hEn, heP z hz]
    exact (hPb _).trans (mono (norm_nonneg _) (by linarith))
  · intro z hz
    have hz' : Pr ((T ^ n) z) = (T ^ n) z := hPrT n z hz
    show D.e (D.P ((T ^ n) z)) = (T ^ n) (D.e (D.P z))
    rw [heP _ hz', heP _ hz, ← h.level.res_pow, ← hP.pow_comm]
    exact congrArg (fun w => ((P w : Pr.range) : Y)) 
      (Subtype.ext (h.level.res_pow n ⟨z, h.level.mem_range.2 hz⟩).symm)
  · intro z hz
    show ‖J ((T ^ n) (z - D.e (D.P z)))‖ ≤ _
    rw [heP z hz]; exact h52.1 ⟨z, _⟩
  · intro p
    obtain ⟨w, hw, hw'⟩ := hE p
    show 4 * ρ ^ n * ‖J (D.e p)‖ ≤ ‖J ((T ^ n) (D.e p))‖
    rw [hw']; exact h52.2 w hw
  · intro u hu
    exact (htop u (small hu).1).trans (add_le_add le_rfl (mono (norm_nonneg _) (by linarith)))
  · intro u hu
    refine (hquad u (small hu).2.1).trans ?_
    show _ ≤ C * ‖J u‖ * ‖u‖
    exact mul_le_mul_of_nonneg_right (mono (norm_nonneg _) (by linarith)) (norm_nonneg _)
  · intro u hu η hη
    obtain ⟨δ, hδ, h1⟩ := hcont u (small hu).2.2.1 η hη
    exact ⟨δ, hδ, fun u' hu' => h1 u' (small hu').2.2.1⟩
  · exact h.constr.zero
  · exact fun u hu hs => hinv u hu (small hs).2.2.2.1
  · exact fun z hz hs => (hΨ z ((hzc z).1 hz) (small hs).2.2.2.2.1).1
  · intro z hz hs
    exact (h.constr.proj _).trans (hΨ z ((hzc z).1 hz) (small hs).2.2.2.2.1).2.1
  · intro z hz hs
    exact (hΨ z ((hzc z).1 hz) (small hs).2.2.2.2.1).2.2.trans (mono (by positivity) (by linarith))
  · intro u hu u' hu' hs hs'
    have h1 := ht u u' ((h.J_norm u).trans (small hs).2.2.2.2.2)
      ((h.J_norm u').trans (small hs').2.2.2.2.2) hu hu'
    rw [← h.constr.proj] at h1
    refine h1.trans ?_
    show Kt * (‖J u‖ + ‖J u'‖) * ‖J (u - u')‖ ≤ C * (‖J u‖ + ‖J u'‖) * ‖J (u - u')‖
    exact mul_le_mul_of_nonneg_right (mono (by positivity) (by linarith)) (norm_nonneg _)

/-- **Existence from the reduced list.** -/
theorem Reduced.existence [CompleteSpace Y] [CompleteSpace Y₁] (hρ : ρ < 1)
    (h : Reduced Φ T Pr T₁ Pr₁ J J₁ c R c₁ R₁ jQ ρ) :
    ∃ (P : Pr.range →L[ℝ] Pr.range) (Psi : Y → Y), FiniteDimensional ℝ (ESp J Pr P) ∧
      ∀ᶠ n : ℕ in atTop, ∃ ε₁ > 0,
        Existence (mkSystem Φ T Pr J h.J_inj c Psi P n) (ρ ^ n) ε₁ := by
  obtain ⟨P, Psi, -, hfin, -, hn⟩ := h.hyp
  refine ⟨P, Psi, hfin, (hn.and (eventually_gt_atTop 0)).mono fun n hn => ?_⟩
  obtain ⟨hn, hn0⟩ := hn
  obtain ⟨C, ε₁, hyp⟩ := hn
  exact ⟨ε₁, hyp.ε₁_pos, Interior.existence hyp (pow_lt_one₀ h.ρ_pos.le hρ hn0.ne')⟩

end Build
end Interior
