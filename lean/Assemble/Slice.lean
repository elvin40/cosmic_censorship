import Spectral.Tube
import Spectral.Radii

/-! # The spectral splitting on the slice

`Q = 1 - σπ`. The two-level estimate passes from `T` on `Z` to `QT` on `Z ∩ ker π` on each level.
The splitting of `QT` then gives `Spectral.SliceSplit`, which `tube_theorem` took as an input. -/

namespace Assemble
open Spectral Interior Filter Topology Metric Module Set

section Level
variable {V W Γ : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]
  {σ : Γ →L[ℝ] V} {π : V →L[ℝ] Γ} {T Pr : V →L[ℝ] V} {a : Γ → Γ}

/-- `QT`, `Q = 1 - σπ`. -/
def qc (σ : Γ →L[ℝ] V) (π : V →L[ℝ] Γ) (T : V →L[ℝ] V) : V →L[ℝ] V := T - (σ.comp π).comp T

lemma qc_apply (v : V) : qc σ π T v = T v - σ (π (T v)) := rfl

lemma qc_fix (hπσ : ∀ g, π (σ g) = g) (hπP : ∀ v, π (Pr v) = π v) (v : V) :
    qc σ π Pr v = v ↔ Pr v = v ∧ π v = 0 := by
  rw [qc_apply, hπP]
  constructor
  · intro h
    have e : π v = 0 := by rw [← h, map_sub, hπP, hπσ, sub_self]
    exact ⟨by rwa [e, map_zero, sub_zero] at h, e⟩
  · rintro ⟨h1, h2⟩; rw [h1, h2, map_zero, sub_zero]

lemma qc_pow (hπσ : ∀ g, π (σ g) = g) (hTσ : ∀ g, T (σ g) = σ (a g)) (m : ℕ) (v : V) :
    (qc σ π T ^ (m + 1)) v = (T ^ (m + 1)) v - σ (π ((T ^ (m + 1)) v)) := by
  have aσ : ∀ v g, qc σ π T (v - σ g) = qc σ π T v := fun v g => by
    rw [qc_apply, qc_apply, map_sub, hTσ, map_sub, hπσ, map_sub]; abel
  induction m with
  | zero => simp only [zero_add, pow_one]; rfl
  | succ m ih =>
    rw [pow_succ' (qc σ π T), pow_succ' T]
    show qc σ π T ((qc σ π T ^ (m + 1)) v) = T ((T ^ (m + 1)) v) - σ (π (T ((T ^ (m + 1)) v)))
    rw [ih, aσ, qc_apply]

/-- **The two-level estimate passes to the slice.** The finite-rank correction is put into the
compact map, so `π` must be bounded on this level only. -/
lemma levelEst_slice [FiniteDimensional ℝ Γ] {ι : V →L[ℝ] W} {ρ₀ : ℝ} (h : LevelEst T Pr ι ρ₀)
    (hπσ : ∀ g, π (σ g) = g) (hPσ : ∀ g, Pr (σ g) = σ g) (hπP : ∀ v, π (Pr v) = π v)
    (hTσ : ∀ g, T (σ g) = σ (a g)) :
    ∃ ι' : V →L[ℝ] W × Γ, LevelEst (qc σ π T) (qc σ π Pr) ι' ρ₀ := by
  obtain ⟨n, hn, b, hb, C, hC, hbρ, h2⟩ := h.two
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  have : ProperSpace Γ := FiniteDimensional.proper ℝ Γ
  set f : V →L[ℝ] Γ := π.comp (T ^ (m + 1)) with hf
  have hfc : IsCompactOperator f := ⟨closedBall 0 1, isCompact_closedBall 0 1,
    f.continuous.continuousAt.preimage_mem_nhds (by rw [map_zero]; exact closedBall_mem_nhds _ one_pos)⟩
  refine ⟨ι.prod f, fun v => ?_, fun v hv => ?_, ?_, m + 1, hn, b, hb, C + ‖σ‖, by positivity, hbρ,
    fun v hv => ?_⟩
  · have e : π (qc σ π Pr v) = 0 := by rw [qc_apply, map_sub, hπP, hπσ, sub_self]
    rw [qc_apply (T := Pr) (qc σ π Pr v), hπP, e, map_zero, sub_zero, qc_apply, hπP, map_sub,
      h.idem, hPσ]
  · obtain ⟨a1, -⟩ := (qc_fix hπσ hπP v).1 hv
    rw [qc_fix hπσ hπP, qc_apply, map_sub, h.inv v a1, hPσ, map_sub, hπσ, sub_self]
    exact ⟨rfl, rfl⟩
  · have e : ⇑(ι.prod f) = ⇑((ContinuousLinearMap.inl ℝ W Γ).comp ι)
        + ⇑((ContinuousLinearMap.inr ℝ W Γ).comp f) := by
      funext v; ext
      · show ι v = ι v + 0; rw [add_zero]
      · show f v = 0 + f v; rw [zero_add]
    rw [e]
    exact (h.compact.clm_comp (ContinuousLinearMap.inl ℝ W Γ)).add
      (hfc.clm_comp (ContinuousLinearMap.inr ℝ W Γ))
  · have a1 := h2 v ((qc_fix hπσ hπP v).1 hv).1
    have a2 : ‖ι v‖ ≤ ‖ι.prod f v‖ := norm_fst_le (ι.prod f v)
    have a3 : ‖σ (π ((T ^ (m + 1)) v))‖ ≤ ‖σ‖ * ‖ι.prod f v‖ :=
      (σ.le_opNorm _).trans (mul_le_mul_of_nonneg_left (norm_snd_le (ι.prod f v)) (norm_nonneg _))
    rw [qc_pow hπσ hTσ]
    refine (norm_sub_le _ _).trans ((add_le_add a1 a3).trans ?_)
    have := mul_le_mul_of_nonneg_left a2 hC
    linarith

end Level

universe v
variable {Y Y₂ W W₁ W₂ Γ : Type*} {Y₁ : Type v} [NormedAddCommGroup Y] [InnerProductSpace ℝ Y]
  [NormedAddCommGroup Y₁] [InnerProductSpace ℝ Y₁] [NormedAddCommGroup Y₂] [InnerProductSpace ℝ Y₂]
  [NormedAddCommGroup W] [NormedSpace ℝ W] [NormedAddCommGroup W₁] [NormedSpace ℝ W₁]
  [NormedAddCommGroup W₂] [NormedSpace ℝ W₂] [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]
  [CompleteSpace Y] [CompleteSpace Y₁] [CompleteSpace Y₂]
  {T Pr : Y →L[ℝ] Y} {T₁ Pr₁ : Y₁ →L[ℝ] Y₁} {T₂ Pr₂ : Y₂ →L[ℝ] Y₂}
  {J : Y →L[ℝ] Y₁} {J₁ : Y₁ →L[ℝ] Y₂} {σ : Γ →L[ℝ] Y} {π : Y →L[ℝ] Γ} {π₁ : Y₁ →L[ℝ] Γ}
  {π₂ : Y₂ →L[ℝ] Γ} {a : Γ → Γ} {ρ : ℝ}

/-- **The slice splitting.** Input: `LevelHyp` for `QT` on three levels (from `levelEst_slice` and
`LevelEst.finite_bad`). Output: `E, e, P` with `SliceSplit` for `n` large, and the decay of
`ker P`. -/
theorem slice_split {ι : Y →L[ℝ] W} {ι₁ : Y₁ →L[ℝ] W₁} {ι₂ : Y₂ →L[ℝ] W₂}
    (hρ : 0 < ρ) (hJ : Function.Injective J) (hJ₁ : Function.Injective J₁) (hJn : ∀ u, ‖J u‖ ≤ ‖u‖)
    (hπσ : ∀ g, π (σ g) = g) (hπP : ∀ v, π (Pr v) = π v) (hTσ : ∀ g, T (σ g) = σ (a g))
    (h0 : LevelHyp (qc σ π T) (qc σ π Pr) ι ρ)
    (h1 : LevelHyp (qc (J.comp σ) π₁ T₁) (qc (J.comp σ) π₁ Pr₁) ι₁ ρ)
    (h2 : LevelHyp (qc ((J₁.comp J).comp σ) π₂ T₂) (qc ((J₁.comp J).comp σ) π₂ Pr₂) ι₂ ρ)
    (m1 : LevelMap (qc σ π T) (qc σ π Pr) (qc (J.comp σ) π₁ T₁) (qc (J.comp σ) π₁ Pr₁) J)
    (m2 : LevelMap (qc σ π T) (qc σ π Pr) (qc ((J₁.comp J).comp σ) π₂ T₂)
      (qc ((J₁.comp J).comp σ) π₂ Pr₂) (J₁.comp J)) :
    ∃ (E : Submodule ℝ Y₁) (e : E →ₗ[ℝ] Y) (P : Y →ₗ[ℝ] E), FiniteDimensional ℝ E ∧
      (∀ x, Pr x = x → π x = 0 → P x = 0 →
        ∃ B ≥ 0, ∀ m : ℕ, ‖(T ^ m) x - σ (π ((T ^ m) x))‖ ≤ B * ρ ^ m) ∧
      ∀ᶠ n : ℕ in atTop, ∃ Cs : ℝ, ∀ C ≥ Cs, ∀ {E₀ : Type v} [NormedAddCommGroup E₀]
        [NormedSpace ℝ E₀] (D : System Y E₀), (∀ u, D.low u = ‖J u‖) → (∀ u, D.Pr u = Pr u) →
        (∀ u, D.S u = (T ^ n) u) →
        SliceSplit D ((normSeminorm ℝ Y₂).comp ((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂))
          (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) e P (ρ ^ n) C := by
  set T' := qc σ π T with hT'
  set Pr' := qc σ π Pr with hPr'
  obtain ⟨Ps, hP, hfin⟩ := h0.split hρ
  obtain ⟨-, h52⟩ := lower_52 hρ h0 h1 m1 hP
  obtain ⟨⟨CP, hCP, hPb⟩, h52'⟩ := lower_52 hρ h0 h2 m2 hP
  set S₀ := mkSystem (Q := ℝ) (fun _ => (0 : Y)) T' Pr' J hJ (fun _ => 0) id Ps 0 with hS₀
  have fix : ∀ z, Pr' z = z ↔ Pr z = z ∧ π z = 0 := qc_fix hπσ hπP
  have heP : ∀ (z : Y) (hz : Pr' z = z), S₀.e (S₀.P z) = Ps ⟨z, h0.mem_range.2 hz⟩ := fun z hz => by
    have e1 : (Pr' : Y →ₗ[ℝ] Y).rangeRestrict z = ⟨z, h0.mem_range.2 hz⟩ := Subtype.ext hz
    show (((eqvE J hJ Pr' Ps).symm ((eqvE J hJ Pr' Ps)
      ((Ps : Pr'.range →ₗ[ℝ] Pr'.range).rangeRestrict ((Pr' : Y →ₗ[ℝ] Y).rangeRestrict z))) : Ps.range)
        : Pr'.range).1 = _
    rw [LinearEquiv.symm_apply_apply, e1]; rfl
  have hE : ∀ p, ∃ w : Pr'.range, Ps w = w ∧ S₀.e p = w := fun p =>
    ⟨((eqvE J hJ Pr' Ps).symm p : Ps.range), by
        obtain ⟨y, hy⟩ := ((eqvE J hJ Pr' Ps).symm p).2
        rw [← hy]; exact hP.idem y, rfl⟩
  have hJe : ∀ p, J (S₀.e p) = p := fun p =>
    congrArg Subtype.val ((eqvE J hJ Pr' Ps).apply_symm_apply p)
  have hEn : ∀ p, ‖J (S₀.e p)‖ = ‖p‖ := fun p => by rw [hJe]; rfl
  have hez : ∀ p, Pr (S₀.e p) = S₀.e p ∧ π (S₀.e p) = 0 := fun p => by
    obtain ⟨w, -, hw⟩ := hE p
    rw [← fix, hw]; exact h0.mem_range.1 w.2
  have hPe : ∀ p, S₀.P (S₀.e p) = p := fun p => by
    obtain ⟨w, hw, hw'⟩ := hE p
    have hz : Pr' (S₀.e p) = S₀.e p := (fix _).2 (hez p)
    have e1 : S₀.e (S₀.P (S₀.e p)) = S₀.e p := by
      rw [heP _ hz]
      have : (⟨S₀.e p, h0.mem_range.2 hz⟩ : Pr'.range) = w := Subtype.ext hw'
      rw [this, hw, hw']
    have e2 := congrArg J e1
    rw [hJe, hJe] at e2
    exact Subtype.ext e2
  have : FiniteDimensional ℝ (ESp J Pr' Ps) := inferInstance
  refine ⟨_, S₀.e, S₀.P, this, fun x hx hπx hPx => ?_, ?_⟩
  · have hz : Pr' x = x := (fix _).2 ⟨hx, hπx⟩
    have hPs : Ps ⟨x, h0.mem_range.2 hz⟩ = 0 := by
      apply Subtype.ext
      rw [← heP x hz, hPx, map_zero]; rfl
    obtain ⟨r₁, r₂, C, hr1, hr1ρ, -, hC, hst, -⟩ := hP.rates
    refine ⟨C * ‖x‖, by positivity, fun m => ?_⟩
    have a1 := hst m ⟨x, h0.mem_range.2 hz⟩
    rw [hPs, sub_zero] at a1
    have a2 : (T' ^ m) x = (T ^ m) x - σ (π ((T ^ m) x)) := by
      cases m with
      | zero => simp [hπx]
      | succ m => exact qc_pow hπσ hTσ m x
    have a3 : ‖(T' ^ m) x‖ ≤ C * r₁ ^ m * ‖x‖ := by rw [← h0.res_pow m ⟨x, h0.mem_range.2 hz⟩]; exact a1
    rw [← a2]
    refine a3.trans ?_
    have := pow_le_pow_left₀ hr1.le hr1ρ.le m
    calc C * r₁ ^ m * ‖x‖ = C * ‖x‖ * r₁ ^ m := by ring
      _ ≤ C * ‖x‖ * ρ ^ m := by gcongr
  -- on the finite-dimensional space `ran P` all norms are equivalent
  obtain ⟨K₀, -, hK⟩ := LinearMap.exists_antilipschitzWith
    (((J₁.comp J : Y →L[ℝ] Y₂) : Y →ₗ[ℝ] Y₂) ∘ₗ Pr'.range.subtype ∘ₗ Ps.range.subtype) (by
      rw [LinearMap.ker_eq_bot]
      exact (hJ₁.comp hJ).comp (Subtype.val_injective.comp Subtype.val_injective))
  have hKn : ∀ z : Pr'.range, ‖J (Ps z)‖ ≤ K₀ * ‖J₁ (J (Ps z))‖ := fun z => by
    have a1 := hK.le_mul_dist (⟨Ps z, z, rfl⟩ : Ps.range) 0
    rw [dist_zero_right, map_zero, dist_zero_right] at a1
    exact (hJn _).trans a1
  filter_upwards [h52, h52', eventually_gt_atTop 0] with n h52 h52' hn
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  refine ⟨K₀ * CP, fun C hC E₀ _ _ D hlow hPr hS => ?_⟩
  have hQS : ∀ x, D.S x - σ (π (D.S x)) = (T' ^ (m + 1)) x := fun x => by
    rw [hS, hT', qc_pow hπσ hTσ]
  constructor
  · intro p; rw [hlow]; exact hEn p
  · intro p; rw [hPr]; exact (hez p).1
  · intro p; exact (hez p).2
  · exact hPe
  · intro z hz hπz
    have hz' : Pr' z = z := (fix _).2 ⟨by rwa [hPr] at hz, hπz⟩
    have a1 : ‖S₀.P z‖ = ‖J (Ps ⟨z, h0.mem_range.2 hz'⟩)‖ := by rw [← heP z hz', hEn]
    rw [a1]
    refine (hKn _).trans ((mul_le_mul_of_nonneg_left (hPb ⟨z, _⟩) K₀.2).trans ?_)
    rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hC (norm_nonneg _)
  · intro z hz hπz
    have hz' : Pr' z = z := (fix _).2 ⟨by rwa [hPr] at hz, hπz⟩
    have hTz : Pr' ((T' ^ (m + 1)) z) = (T' ^ (m + 1)) z := by
      rw [← h0.res_pow (m + 1) ⟨z, h0.mem_range.2 hz'⟩]
      exact h0.mem_range.1 (Subtype.prop _)
    show S₀.e (S₀.P (D.S z - σ (π (D.S z)))) = D.S (S₀.e (S₀.P z)) - σ (π (D.S (S₀.e (S₀.P z))))
    rw [hQS, hQS, heP _ hTz, heP _ hz', ← h0.res_pow (m + 1), ← hP.pow_comm]
    exact congrArg (fun w => ((Ps w : Pr'.range) : Y))
      (Subtype.ext (h0.res_pow (m + 1) ⟨z, h0.mem_range.2 hz'⟩).symm)
  · intro z hz hπz w hw
    have hz' : Pr' z = z := (fix _).2 ⟨by rwa [hPr] at hz, hπz⟩
    show D.low (w - σ (π w)) ≤ _
    rw [hw, hQS, hlow, hlow, heP z hz']
    exact h52.1 ⟨z, _⟩
  · intro p w hw
    obtain ⟨v, hv, hv'⟩ := hE p
    show _ ≤ D.low (w - σ (π w))
    rw [hw, hQS, hlow, hlow, hv']
    exact h52.2 v hv
  · intro z hz hπz w hw
    have hz' : Pr' z = z := (fix _).2 ⟨by rwa [hPr] at hz, hπz⟩
    show ‖J₁ (J (w - σ (π w)))‖ ≤ ρ ^ (m + 1) / 4 * ‖J₁ (J z)‖
    rw [hw, hQS, heP z hz']
    exact h52'.1 ⟨z, _⟩
  · intro p w hw
    obtain ⟨v, hv, hv'⟩ := hE p
    show 4 * ρ ^ (m + 1) * ‖J₁ (J (S₀.e p))‖ ≤ ‖J₁ (J (w - σ (π w)))‖
    rw [hw, hQS, hv']
    exact h52'.2 v hv

end Assemble
