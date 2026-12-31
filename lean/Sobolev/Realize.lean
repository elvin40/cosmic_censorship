import Sobolev.Inner

/-! # From Fourier coefficients to functions

For `s > d/2`, `ev u x = ∑ û(n) e^{2πi n·x}` is a continuous function (Sobolev embedding). This file
shows that the operations on coefficients are the usual ones: `mul` is the pointwise product, `D i` is
the partial derivative, `coef` are Mathlib's Fourier coefficients, the pairing of `H^0` is the `L²`
pairing. It also proves the coercivity needed for the energy inequality from pointwise ellipticity. -/

namespace Sobolev.H
open scoped ENNReal ComplexConjugate
open UnitAddTorus MeasureTheory

/-- As in Mathlib's `AddCircleMulti`: the measure on `ℝ/ℤ` has total mass 1. -/
noncomputable local instance : MeasureSpace UnitAddCircle := ⟨AddCircle.haarAddCircle⟩
local instance : IsProbabilityMeasure (volume : Measure UnitAddCircle) :=
  inferInstanceAs (IsProbabilityMeasure AddCircle.haarAddCircle)

variable {d : Type*} [Fintype d] {E F G : Type*}

section Basic
variable [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup F] [NormedSpace ℂ F]
  [NormedAddCommGroup G] [NormedSpace ℂ G] {s s₀ s₁ s₂ t : ℝ}

/-- `H^s ⊂ ℓ¹` on the Fourier side, `s > d/2`. -/
theorem tsum_enorm_coef_le (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) :
    ∑' n, ‖coef u n‖ₑ ≤ ENNReal.ofReal (SS d s * ‖u‖) := by
  have hw : ∀ (n : d → ℤ) (r : ℝ), 0 ≤ w n ^ r := fun n r => Real.rpow_nonneg (w_pos n).le r
  have h1 : ∀ n, ‖coef u n‖ₑ = ENNReal.ofReal (w n ^ (-s)) * wt s (coef u) n := fun n => by
    rw [wt, ← mul_assoc, ← ENNReal.ofReal_mul (hw _ _), ← Real.rpow_add (w_pos n)]; simp
  have hS : ∑' m : d → ℤ, ENNReal.ofReal (w m ^ (-s)) ^ 2 = ENNReal.ofReal (SS d s) ^ 2 := by
    rw [← ENNReal.ofReal_pow SS_nonneg, SS, Real.sq_sqrt (tsum_nonneg fun n => by positivity),
      ENNReal.ofReal_tsum_of_nonneg (fun n => by positivity) (summable_w hs)]
    exact tsum_congr fun n => (ENNReal.ofReal_pow (hw _ _) 2).symm
  have h2 := tsum_mul_sq_le (fun n : d → ℤ => ENNReal.ofReal (w n ^ (-s))) (wt s (coef u))
  rw [hS, ← enorm_sq, ← mul_pow, ENNReal.pow_le_pow_left_iff two_ne_zero] at h2
  rw [tsum_congr h1, ENNReal.ofReal_mul SS_nonneg, ofReal_norm]
  exact h2

lemma summable_norm_coef (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) :
    Summable fun n => ‖coef u n‖ :=
  tsum_eNorm_ne_top_iff_summable_norm.1 ((tsum_enorm_coef_le hs u).trans_lt ENNReal.ofReal_lt_top).ne

lemma tsum_norm_coef_le (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) :
    ∑' n, ‖coef u n‖ ≤ SS d s * ‖u‖ := by
  have h := tsum_enorm_coef_le hs u
  have h1 := ENNReal.ofReal_tsum_of_nonneg (fun n => norm_nonneg (coef u n)) (summable_norm_coef hs u)
  simp only [ofReal_norm] at h1
  rw [← h1] at h
  exact (ENNReal.ofReal_le_ofReal_iff (mul_nonneg SS_nonneg (norm_nonneg _))).1 h

lemma norm_mF (n : d → ℤ) (x : UnitAddTorus d) : ‖mFourier n x‖ = 1 := by
  simp only [mFourier, AddCircle.fourier_apply, ContinuousMap.coe_mk, norm_prod, Circle.norm_coe,
    Finset.prod_const_one]

lemma norm_term (u : H d E s) (n : d → ℤ) (x : UnitAddTorus d) :
    ‖mFourier n x • coef u n‖ = ‖coef u n‖ := by rw [norm_smul, norm_mF, one_mul]

variable [CompleteSpace E]

lemma summable_term (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) (x : UnitAddTorus d) :
    Summable fun n => mFourier n x • coef u n :=
  Summable.of_norm (by simpa only [norm_term] using summable_norm_coef hs u)

/-- **Sobolev embedding** `H^s ⊂ C^0`, `s > d/2`, as a bounded linear map. -/
noncomputable def ev (hs : (Fintype.card d : ℝ) < 2 * s) : H d E s →L[ℂ] C(UnitAddTorus d, E) :=
  LinearMap.mkContinuous
    { toFun := fun u => ⟨fun x => ∑' n, mFourier n x • coef u n,
        continuous_tsum (fun n => (mFourier n).continuous.smul continuous_const) (summable_norm_coef hs u)
          fun n x => (norm_term u n x).le⟩
      map_add' := fun u v => by
        ext x
        simp only [ContinuousMap.coe_mk, coef_add, smul_add, _root_.add_apply]
        exact (summable_term hs u x).tsum_add (summable_term hs v x)
      map_smul' := fun c u => by
        ext x
        simp only [ContinuousMap.coe_mk, coef_smul, smul_comm _ c, _root_.smul_apply,
          RingHom.id_apply]
        exact (summable_term hs u x).tsum_const_smul c } (SS d s) fun u => by
    refine (ContinuousMap.norm_le _ (mul_nonneg SS_nonneg (norm_nonneg _))).2 fun x => ?_
    refine le_trans ?_ (tsum_norm_coef_le hs u)
    exact tsum_of_norm_bounded (summable_norm_coef hs u).hasSum fun n => (norm_term u n x).le

lemma ev_apply (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) (x : UnitAddTorus d) :
    ev hs u x = ∑' n, mFourier n x • coef u n := rfl

theorem norm_ev_le (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) (x : UnitAddTorus d) :
    ‖ev hs u x‖ ≤ SS d s * ‖u‖ :=
  (tsum_of_norm_bounded (summable_norm_coef hs u).hasSum fun n => (norm_term u n x).le).trans
    (tsum_norm_coef_le hs u)

/-- **`mul` is the pointwise product.** -/
theorem ev_mul [CompleteSpace F] [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀)
    (h₁ : (Fintype.card d : ℝ) < 2 * s₁) (h₂ : (Fintype.card d : ℝ) < 2 * s₂)
    (h₀ : (Fintype.card d : ℝ) < 2 * s₀) (u : H d E s₁) (v : H d F s₂) (x : UnitAddTorus d) :
    ev h₀ (mul M h u v) x = M (ev h₁ u x) (ev h₂ v x) := by
  let f : (d → ℤ) × (d → ℤ) → G := fun p =>
    M (mFourier p.1 x • coef u p.1) (mFourier p.2 x • coef v p.2)
  have hf : Summable f := by
    refine Summable.of_norm_bounded (((summable_norm_coef h₁ u).mul_of_nonneg (summable_norm_coef h₂ v)
      (fun _ => norm_nonneg _) (fun _ => norm_nonneg _)).mul_left ‖M‖) fun p => ?_
    refine (M.le_opNorm₂ _ _).trans (le_of_eq ?_)
    rw [norm_term, norm_term, mul_assoc]
  have e1 : ∑' p, f p = M (ev h₁ u x) (ev h₂ v x) := by
    rw [hf.tsum_prod, ev_apply, ev_apply, ContinuousLinearMap.map_tsum _ (summable_term h₁ u x)]
    have := (ContinuousLinearMap.apply ℂ G (∑' n, mFourier n x • coef v n)).map_tsum
      ((summable_term h₁ u x).mapL M)
    simp only [ContinuousLinearMap.apply_apply] at this
    rw [this]
    exact tsum_congr fun m => ((M (mFourier m x • coef u m)).map_tsum (summable_term h₂ v x)).symm
  let e : (d → ℤ) × (d → ℤ) ≃ (d → ℤ) × (d → ℤ) :=
    { toFun := fun p => (p.2, p.1 - p.2)
      invFun := fun p => (p.1 + p.2, p.1)
      left_inv := fun p => by ext <;> simp
      right_inv := fun p => by ext <;> simp }
  have e2 : ∑' p, f (e p) = ∑' p, f p := e.tsum_eq f
  have e3 : Summable fun p => f (e p) := e.summable_iff.2 hf
  rw [← e1, ← e2, e3.tsum_prod, ev_apply]
  refine tsum_congr fun n => ?_
  rw [coef_mul, ← (mul_summable M h u v n).tsum_const_smul]
  refine tsum_congr fun m => ?_
  show _ = M (mFourier m x • coef u m) (mFourier (n - m) x • coef v (n - m))
  rw [map_smul, map_smul, _root_.smul_apply, smul_smul, mul_comm, ← mFourier_add, add_sub_cancel]

lemma mFourier_line [DecidableEq d] (n : d → ℤ) (x : UnitAddTorus d) (i : d) (y : ℝ) :
    mFourier n (x + Pi.single i (y : UnitAddCircle))
      = mFourier n x * AddCircle.fourier (n i) (y : UnitAddCircle) := by
  simp only [mFourier, ContinuousMap.coe_mk, Pi.add_apply]
  have h : ∀ j, AddCircle.fourier (n j) (x j + Pi.single (M := fun _ => UnitAddCircle) i (y : UnitAddCircle) j)
      = AddCircle.fourier (n j) (x j) * if j = i then AddCircle.fourier (n i) (y : UnitAddCircle) else 1 :=
    fun j => by
      split_ifs with hj
      · subst hj
        rw [Pi.single_eq_same]
        simp only [AddCircle.fourier_apply, smul_add, AddCircle.toCircle_add, Circle.coe_mul]
      · rw [Pi.single_eq_of_ne hj, add_zero, mul_one]
  rw [Finset.prod_congr rfl fun j _ => h j, Finset.prod_mul_distrib, Finset.prod_ite_eq' Finset.univ i]
  simp

/-- **`D i` is the partial derivative.** -/
theorem hasDerivAt_ev [DecidableEq d] (i : d) (h : t + 1 ≤ s) (ht : (Fintype.card d : ℝ) < 2 * t)
    (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d E s) (x : UnitAddTorus d) (y : ℝ) :
    HasDerivAt (fun y : ℝ => ev hs u (x + Pi.single i (y : UnitAddCircle)))
      (ev ht (D i h u) (x + Pi.single i (y : UnitAddCircle))) y := by
  let G : (d → ℤ) → ℝ → E := fun n y => mFourier n (x + Pi.single i (y : UnitAddCircle)) • coef u n
  let G' : (d → ℤ) → ℝ → E := fun n y =>
    mFourier n (x + Pi.single i (y : UnitAddCircle)) • coef (D i h u) n
  have h1 : ∀ n y, HasDerivAt (G n) (G' n y) y := fun n y => by
    have h1 := AddCircle.hasDerivAt_fourier 1 (n i) y
    have h2 := (h1.const_mul (mFourier n x)).smul_const (coef u n)
    simp only [G, G', mFourier_line]
    refine h2.congr_deriv ?_
    rw [coef_D, smul_smul]
    congr 1
    simp only [symD]
    push_cast; ring
  have h2 : ∀ n y, ‖G' n y‖ ≤ ‖coef (D i h u) n‖ := fun n y => (norm_term (D i h u) n _).le
  have h3 : Summable (fun n => G n 0) := summable_term hs u _
  exact hasDerivAt_tsum (summable_norm_coef ht (D i h u)) h1 h2 h3 y

end Basic

/-! ## Agreement with Mathlib's Fourier coefficients -/

section Coeff
variable {s : ℝ}

lemma hasSum_ev (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d ℂ s) :
    HasSum (fun n => coef u n • (mFourier n : C(UnitAddTorus d, ℂ))) (ev hs u) := by
  have h : Summable fun n => coef u n • (mFourier n : C(UnitAddTorus d, ℂ)) :=
    Summable.of_norm (by simpa only [norm_smul, mFourier_norm, mul_one] using summable_norm_coef hs u)
  have : ∑' n, coef u n • (mFourier n : C(UnitAddTorus d, ℂ)) = ev hs u := by
    ext x
    rw [ev_apply, _root_.tsum_apply h]
    exact tsum_congr fun n => mul_comm _ _
  rw [← this]; exact h.hasSum

/-- `coef u n` is the `n`-th Fourier coefficient of the function `ev u`. -/
theorem mFourierCoeff_ev (hs : (Fintype.card d : ℝ) < 2 * s) (u : H d ℂ s) (n : d → ℤ) :
    mFourierCoeff (ev hs u) n = coef u n := by
  classical
  rw [← mFourierCoeff_toLp, ← mFourierBasis_repr]
  have h1 := (hasSum_ev hs u).mapL (ContinuousMap.toLp (E := ℂ) 2 (volume : Measure (UnitAddTorus d)) ℂ)
  have h2 := h1.mapL (innerSL ℂ (mFourierLp (d := d) 2 n))
  rw [HilbertBasis.repr_apply_apply, coe_mFourierBasis]
  refine h2.unique ?_
  refine (hasSum_ite_eq n (coef u n)).congr_fun fun m => ?_
  rw [map_smul, innerSL_apply_apply, inner_smul_right]
  have := orthonormal_iff_ite.1 (orthonormal_mFourier (d := d)) n m
  rw [show inner ℂ (mFourierLp 2 n) (ContinuousMap.toLp 2 volume ℂ (mFourier m)) = _ from this]
  by_cases h : m = n
  · simp [h]
  · simp [h, Ne.symm h]

/-- Each continuous function whose Fourier coefficients satisfy `∑ (1+|n|²)^s |f̂(n)|² < ∞` is in the
image of `H^s`. -/
theorem ev_ofCoef (hs : (Fintype.card d : ℝ) < 2 * s) (f : C(UnitAddTorus d, ℂ))
    (hf : ∑' n, wt s (mFourierCoeff f) n ^ 2 ≠ ⊤) : ev hs (ofCoef s (mFourierCoeff f) hf) = f := by
  have h1 : Summable (mFourierCoeff f) := by
    have := (summable_norm_coef hs (ofCoef s (mFourierCoeff f) hf)).of_norm
    rwa [coef_ofCoef] at this
  ext x
  rw [ev_apply, coef_ofCoef, ← (hasSum_mFourier_series_apply_of_summable h1 x).tsum_eq]
  exact tsum_congr fun n => mul_comm _ _

/-- `IsReal` means that the function is real-valued. -/
theorem conj_ev (hs : (Fintype.card d : ℝ) < 2 * s) {g : H d ℂ s} (hg : IsReal g) (x : UnitAddTorus d) :
    conj (ev hs g x) = ev hs g x := by
  have h := (Complex.conjCLE.toContinuousLinearMap.map_tsum (summable_term hs g x))
  refine Eq.trans h ?_
  rw [ev_apply, ← (Equiv.neg (d → ℤ)).tsum_eq]
  refine tsum_congr fun n => ?_
  show conj (mFourier (-n) x • coef g (-n)) = _
  rw [hg, smul_eq_mul, map_mul, Complex.conj_conj, mFourier_neg, Complex.conj_conj]; rfl

end Coeff

/-! ## Parseval for vector-valued functions, and coercivity -/

section Coercive
variable [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E] {s σ : ℝ}

local notation "⟪" x ", " y "⟫" => inner ℂ x y

omit [CompleteSpace E] in
lemma emb_sing [DecidableEq d] {t : ℝ} (h : t ≤ s) (n : d → ℤ) (e : E) :
    emb h (sing n e : H d E s) = sing n e := by ext m; rw [coef_emb, coef_sing, coef_sing]

lemma ev_sing [DecidableEq d] (hs : (Fintype.card d : ℝ) < 2 * s) (n : d → ℤ) (e : E)
    (x : UnitAddTorus d) : ev hs (sing n e) x = mFourier n x • e := by
  rw [ev_apply, tsum_eq_single n fun m hm => by rw [coef_sing, ite_eq_right hm, smul_zero], coef_sing,
    ite_eq_left rfl]

lemma integral_mF [DecidableEq d] (n m : d → ℤ) :
    ∫ x : UnitAddTorus d, conj (mFourier n x) * mFourier m x = if n = m then 1 else 0 := by
  rw [← orthonormal_iff_ite.1 (orthonormal_mFourier (d := d)) n m, ContinuousMap.inner_toLp]
  exact integral_congr_ae (Filter.Eventually.of_forall fun x => mul_comm _ _)

lemma integrable_ev (hs : (Fintype.card d : ℝ) < 2 * s) (u v : H d E s) :
    Integrable (fun x => ⟪ev hs u x, ev hs v x⟫) (volume : Measure (UnitAddTorus d)) := by
  have hc : Continuous fun x => ⟪ev hs u x, ev hs v x⟫ :=
    (ev hs u).continuous.inner (ev hs v).continuous
  exact (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))

/-- **Parseval**: the pairing of `H^0` is `∫ ⟪u(x), v(x)⟫ dx`. -/
theorem inner_eq_integral (hs : (Fintype.card d : ℝ) < 2 * s) (h0 : 0 ≤ s) (u v : H d E s) :
    ⟪(emb h0 u : H d E 0), emb h0 v⟫ = ∫ x : UnitAddTorus d, ⟪ev hs u x, ev hs v x⟫ := by
  classical
  have hb : ∀ a b : H d E s, ‖∫ x : UnitAddTorus d, ⟪ev hs a x, ev hs b x⟫‖ ≤ SS d s ^ 2 * ‖a‖ * ‖b‖ :=
    fun a b => by
    refine (norm_integral_le_of_norm_le_const (C := SS d s ^ 2 * ‖a‖ * ‖b‖)
      (Filter.Eventually.of_forall fun x => ?_)).trans (by simp)
    refine (norm_inner_le_norm _ _).trans ((mul_le_mul (norm_ev_le hs a x) (norm_ev_le hs b x)
      (norm_nonneg _) (mul_nonneg SS_nonneg (norm_nonneg _))).trans (le_of_eq (by ring)))
  let I : H d E s →L⋆[ℂ] H d E s →L[ℂ] ℂ := LinearMap.mkContinuous₂
    (LinearMap.mk₂'ₛₗ (starRingEnd ℂ) (RingHom.id ℂ) (fun a b => ∫ x : UnitAddTorus d, ⟪ev hs a x, ev hs b x⟫)
      (fun a a' b => by
        simp only [map_add, _root_.add_apply, inner_add_left]
        exact integral_add (integrable_ev hs a b) (integrable_ev hs a' b))
      (fun c a b => by
        simp only [map_smul, _root_.smul_apply, inner_smul_left]
        exact integral_const_mul _ _)
      (fun a b b' => by
        simp only [map_add, _root_.add_apply, inner_add_right]
        exact integral_add (integrable_ev hs a b) (integrable_ev hs a b'))
      (fun c a b => by
        simp only [map_smul, _root_.smul_apply, inner_smul_right, RingHom.id_apply]
        exact integral_const_mul _ _)) (SS d s ^ 2) hb
  have hsing : ∀ n m (a b : E), I (sing n a) (sing m b) = ⟪(sing n a : H d E 0), sing m b⟫ := fun n m a b => by
    show ∫ x : UnitAddTorus d, ⟪ev hs (sing n a) x, ev hs (sing m b) x⟫ = _
    simp only [ev_sing, inner_smul_left, inner_smul_right]
    rw [inner_sing, coef_sing]
    have : ∀ x : UnitAddTorus d, mFourier m x * (conj (mFourier n x) * ⟪a, b⟫)
        = (conj (mFourier n x) * mFourier m x) * ⟪a, b⟫ := fun x => by ring
    rw [integral_congr_ae (Filter.Eventually.of_forall this), integral_mul_const, integral_mF]
    by_cases h : n = m
    · simp [h]
    · simp [h, Ne.symm h]
  show _ = I u v
  have k1 : ∀ m b, ⟪(emb h0 u : H d E 0), sing m b⟫ = I u (sing m b) := fun m b => by
    have a1 := ((hasSum_sing u).mapL (emb h0 : H d E s →L[ℂ] H d E 0)).mapL (innerSL ℂ (sing m b : H d E 0))
    have a2 := (a1.map (starRingEnd ℂ) Complex.continuous_conj)
    have a3 := ((hasSum_sing u).map I.toLinearMap.toAddMonoidHom I.continuous).mapL
      (ContinuousLinearMap.apply ℂ ℂ (sing m b : H d E s))
    simp only [Function.comp_def, innerSL_apply_apply, inner_conj_symm, emb_sing] at a2
    refine a2.unique (a3.congr_fun fun n => ?_)
    exact (hsing n m _ _).symm
  have a1 := ((hasSum_sing v).mapL (emb h0 : H d E s →L[ℂ] H d E 0)).mapL (innerSL ℂ (emb h0 u : H d E 0))
  have a2 := (hasSum_sing v).mapL (I u)
  simp only [innerSL_apply_apply, emb_sing] at a1
  exact a1.unique (a2.congr_fun fun n => k1 n _)

omit [CompleteSpace E] in
lemma denseRange_emb (h0 : 0 ≤ s) : DenseRange (emb h0 : H d E s → H d E 0) := fun u => by
  classical
  refine mem_closure_of_tendsto (hasSum_sing u) (Filter.Eventually.of_forall fun S => ?_)
  exact ⟨∑ n ∈ S, sing n (coef u n), by rw [map_sum]; simp only [emb_sing]⟩

/-- **Coercivity from pointwise ellipticity.** If `c ∑ |ξ_i|² ≤ ∑ g_ij(x) ξ_j·ξ_i` for each `x`, then the
form on `L²` is coercive. This gives the field `g_coer` of `Coef.Hyp`. -/
theorem coercive_of_pointwise (hσ : (Fintype.card d : ℝ) < 2 * σ) (h0 : PA d σ 0 0)
    {g : d → d → H d ℂ σ} {c : ℝ}
    (hg : ∀ (x : UnitAddTorus d) (ξ : d → E),
      c * ∑ i, ‖ξ i‖ ^ 2 ≤ ∑ i, ∑ j, (⟪ev hσ (g i j) x • ξ j, ξ i⟫).re) (q : d → H d E 0) :
    c * ∑ i, ‖q i‖ ^ 2 ≤ ∑ i, ∑ j, (⟪sm h0 (g i j) (q j), q i⟫).re := by
  have hσ0 : 0 ≤ σ := h0.le₁
  have hd : DenseRange (Pi.map fun _ : d => (emb hσ0 : H d E σ → H d E 0)) :=
    DenseRange.piMap fun _ => denseRange_emb hσ0
  refine hd.induction_on q (isClosed_le ?_ ?_) fun Q => ?_
  · fun_prop
  · fun_prop
  · simp only [Pi.map_apply]
    have hA := PA.algebra hσ
    have e1 : ∀ i j, (⟪sm h0 (g i j) (emb hσ0 (Q j)), (emb hσ0 (Q i) : H d E 0)⟫).re
        = ∫ x : UnitAddTorus d, (⟪ev hσ (g i j) x • ev hσ (Q j) x, ev hσ (Q i) x⟫).re := fun i j => by
      rw [← emb_sm hA h0, inner_eq_integral hσ hσ0]
      rw [show (∫ x : UnitAddTorus d, ⟪ev hσ (sm hA (g i j) (Q j)) x, ev hσ (Q i) x⟫).re
        = ∫ x : UnitAddTorus d, (⟪ev hσ (sm hA (g i j) (Q j)) x, ev hσ (Q i) x⟫).re from
          (integral_re (integrable_ev hσ (sm hA (g i j) (Q j)) (Q i))).symm]
      refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
      simp only
      rw [sm, ev_mul _ hA hσ hσ hσ]; rfl
    have e2 : ∀ i, ‖(emb hσ0 (Q i) : H d E 0)‖ ^ 2 = ∫ x : UnitAddTorus d, ‖ev hσ (Q i) x‖ ^ 2 := fun i => by
      rw [norm_sq_eq_re_inner (𝕜 := ℂ), inner_eq_integral hσ hσ0]
      refine (integral_re (integrable_ev hσ (Q i) (Q i))).symm.trans ?_
      refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
      exact (norm_sq_eq_re_inner (𝕜 := ℂ) _).symm
    have i1 : ∀ i, Integrable (fun x => ‖ev hσ (Q i) x‖ ^ 2) (volume : Measure (UnitAddTorus d)) :=
      fun i => ((ev hσ (Q i)).continuous.norm.pow 2).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    have i2 : ∀ i j, Integrable (fun x => (⟪ev hσ (g i j) x • ev hσ (Q j) x, ev hσ (Q i) x⟫).re)
        (volume : Measure (UnitAddTorus d)) := fun i j =>
      (Complex.continuous_re.comp (((ev hσ (g i j)).continuous.smul (ev hσ (Q j)).continuous).inner
        (ev hσ (Q i)).continuous)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    simp only [e1, e2]
    rw [← integral_finsetSum _ fun i _ => i1 i, ← integral_const_mul]
    have : ∑ i, ∑ j, ∫ x : UnitAddTorus d, (⟪ev hσ (g i j) x • ev hσ (Q j) x, ev hσ (Q i) x⟫).re
        = ∫ x : UnitAddTorus d, ∑ i, ∑ j, (⟪ev hσ (g i j) x • ev hσ (Q j) x, ev hσ (Q i) x⟫).re := by
      rw [integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => i2 i j]
      exact Finset.sum_congr rfl fun i _ => (integral_finsetSum _ fun j _ => i2 i j).symm
    rw [this]
    exact integral_mono ((integrable_finsetSum _ fun i _ => i1 i).const_mul c)
      (integrable_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => i2 i j)
      fun x => hg x fun i => ev hσ (Q i) x

end Coercive
end Sobolev.H
