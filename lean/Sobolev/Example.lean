import Sobolev.QuasiLinear
import Sobolev.Realize

/-! # Consistency: `(∂_t - ν ∑ ∂_i)²u = (1 + |u|²) Δu` satisfies `Coef.Hyp` on every ball

So the hypotheses of `Coef.Hyp.energyHyp` hold for a quasilinear equation, with `d` arbitrary and
`κ ≥ 2`, `κ > d/2`. The constant shift `ν` is arbitrary; for large `ν` the field `∂_t` is space-like. -/

namespace Sobolev
open H Set
open scoped ComplexConjugate ENNReal

variable {d : Type*} [Fintype d] {s κ : ℝ}

namespace H

lemma conj_aux (u : H d ℂ s) : ∑' n, wt s (fun n => conj (coef u (-n))) n ^ 2 = ‖u‖ₑ ^ 2 := by
  rw [enorm_sq, ← (Equiv.neg (d → ℤ)).tsum_eq]
  refine tsum_congr fun n => ?_
  show (ENNReal.ofReal (w (-n) ^ s) * ‖conj (coef u (- -n))‖ₑ) ^ 2 = (ENNReal.ofReal (w n ^ s) * ‖coef u n‖ₑ) ^ 2
  rw [neg_neg, w_neg, ← ofReal_norm (conj (coef u n)), RCLike.norm_conj, ofReal_norm]

lemma conj_ne_top (u : H d ℂ s) : ∑' n, wt s (fun n => conj (coef u (-n))) n ^ 2 ≠ ⊤ := by
  rw [conj_aux]; exact ENNReal.pow_ne_top eNorm_ne_top

lemma coef_real_smul (c : ℝ) (u : H d ℂ s) (n : d → ℤ) : coef (c • u) n = (c : ℂ) * coef u n :=
  coef_smul (c : ℂ) u n

/-- Complex conjugation `u ↦ ū` on `H^s`. -/
noncomputable def cj : H d ℂ s →L[ℝ] H d ℂ s :=
  LinearMap.mkContinuous
    { toFun := fun u => ofCoef s _ (conj_ne_top u)
      map_add' := fun u v => by ext n; simp
      map_smul' := fun c u => by
        ext n
        rw [RingHom.id_apply, coef_real_smul, coef_ofCoef, coef_ofCoef]
        simp only [coef_real_smul, map_mul, Complex.conj_ofReal] } 1 fun u => by
    refine norm_le_of (by positivity) (le_of_eq ?_)
    rw [one_mul, ofReal_norm, ← conj_aux u]
    show ∑' n, wt s (coef (ofCoef s _ (conj_ne_top u))) n ^ 2 = _
    rw [coef_ofCoef]

lemma coef_cj (u : H d ℂ s) (n : d → ℤ) : coef (cj u) n = conj (coef u (-n)) :=
  congrFun (coef_ofCoef (conj_ne_top u)) n

lemma norm_cj_le (u : H d ℂ s) : ‖cj u‖ ≤ ‖u‖ := by
  refine norm_le_of (norm_nonneg _) (le_of_eq ?_)
  rw [ofReal_norm, ← conj_aux u, show coef (cj u) = fun n => conj (coef u (-n)) from funext (coef_cj u)]

/-- `|u|²`. -/
noncomputable def sqB (h : PA d s s s) : H d ℂ s →L[ℝ] H d ℂ s →L[ℝ] H d ℂ s :=
  ((ContinuousLinearMap.compL ℝ (H d ℂ s) (H d ℂ s) (H d ℂ s)).flip cj).comp
    ((sm (E := ℂ) h).bilinearRestrictScalars ℝ ℝ)

lemma sqB_apply (h : PA d s s s) (u v : H d ℂ s) : sqB h u v = sm h u (cj v) := rfl

lemma sq_real (h : PA d s s s) (u : H d ℂ s) : IsReal (sqB h u u) := fun n => by
  rw [sqB_apply, coef_sm, coef_sm, Complex.conj_tsum, ← (Equiv.subRight n).tsum_eq]
  refine tsum_congr fun m => ?_
  simp only [Equiv.subRight_apply, coef_cj, smul_eq_mul, map_mul, Complex.conj_conj]
  rw [mul_comm]
  congr 2
  · abel_nf
  · abel_nf

end H

section
variable [DecidableEq d]

/-- The constant function `1`. -/
noncomputable def oneH (d : Type*) [Fintype d] [DecidableEq d] (s : ℝ) : H d ℂ s := sing 0 1

lemma one_real : IsReal (oneH d s) := fun n => by
  rw [oneH, coef_sing, coef_sing]
  by_cases h : n = 0 <;> simp [h]

variable (h : Lev d κ) (ν : ℝ)

/-- The coefficients of `(∂_t - ν ∑ ∂_i)²u = (1 + |u|²) Δu`. -/
noncomputable def exC : Coef d ℂ κ where
  g i j _ u := if i = j then oneH d _ + sqB h.alg u u else 0
  g' i j _ u := if i = j then
    ((sqB h.alg u + (sqB h.alg).flip u).comp (ContinuousLinearMap.snd ℝ ℝ _)) else 0
  X _ _ _ := (ν : ℂ) • oneH d _
  X' _ _ _ := 0
  a _ _ _ := 0
  b _ _ := 0
  e _ _ := 0

theorem exC_hyp {T ε : ℝ} (hT : 0 ≤ T) (hε : 0 < ε) :
    ∃ M, (exC h ν).Hyp h T M 1 ε := by
  have hκ : (Fintype.card d : ℝ) < 2 * (κ + 1) := by linarith [h.gt]
  set B := sqB h.alg with hB
  have hb : ∀ u v : H d ℂ (κ + 1), ‖B u v‖ ≤ ‖B‖ * ‖u‖ * ‖v‖ := B.le_opNorm₂
  set M₀ := ‖oneH d (κ + 1)‖ + ‖B‖ * ε * ε + 2 * (‖B‖ * ε) with hM₀
  have hM₀0 : 0 ≤ M₀ := by positivity
  set M := M₀ + ‖(ν : ℂ) • oneH d (κ + 1)‖ with hM
  have hν := norm_nonneg ((ν : ℂ) • oneH d (κ + 1))
  have hM0 : 0 ≤ M := by positivity
  refine ⟨M, ?_⟩
  refine
    { T_nonneg := hT, M_nonneg := hM0, c₀_pos := one_pos, ε_pos := hε
      g_real := ?_, g_symm := ?_, g_bd := ?_, g_deriv := ?_, g_coer := ?_
      X_real := fun i t _ u _ n => by
        simp only [exC, coef_smul, smul_eq_mul, map_mul, Complex.conj_ofReal]; rw [one_real n]
      X_bd := fun i t _ u _ => le_add_of_nonneg_left hM₀0
      X_deriv := fun i t _ u _ => ⟨hasFDerivWithinAt_const _ _ _, by
        show ‖(0 : _ →L[ℝ] _)‖ ≤ M
        rw [norm_zero]; exact hM0⟩
      a_bd := fun i t _ u _ => by simpa [exC] using hM0
      a_lip := fun i t _ u u' _ _ => by
        have : 0 ≤ M * ‖u - u'‖ := by positivity
        simpa [exC] using this
      b_bd := fun t _ u _ => by simpa [exC] using hM0
      b_lip := fun t _ u u' _ _ => by
        have : 0 ≤ M * ‖u - u'‖ := by positivity
        simpa [exC] using this
      e_bd := fun t _ u _ => by simpa [exC] using hM0
      e_lip := fun t _ u u' _ _ => by
        have : 0 ≤ M * ‖u - u'‖ := by positivity
        simpa [exC] using this }
  · intro i j t _ u _ n
    by_cases hij : i = j
    · simp only [exC, ite_eq_left hij, coef_add, map_add]
      rw [one_real n, sq_real h.alg u n]
    · simp only [exC, ite_eq_right hij, coef_zero, map_zero]
  · intro i j t _ u _
    simp only [exC, eq_comm]
  · intro i j t _ u hu
    by_cases hij : i = j
    · simp only [exC, ite_eq_left hij]
      refine (norm_add_le _ _).trans ?_
      have h1 : ‖B u u‖ ≤ ‖B‖ * ε * ε := (hb u u).trans (by gcongr)
      have h2 : 0 ≤ ‖B‖ * ε := by positivity
      linarith
    · simpa only [exC, ite_eq_right hij, norm_zero] using hM0
  · intro i j t _ u hu
    by_cases hij : i = j
    · simp only [exC, ite_eq_left hij]
      constructor
      · have h1 : HasFDerivAt (fun x : ℝ × H d ℂ (κ + 1) => x.2) (ContinuousLinearMap.snd ℝ ℝ _) (t, u) :=
          hasFDerivAt_snd
        have h2 := (B.hasFDerivAt_of_bilinear h1 h1).const_add (oneH d (κ + 1))
        refine (h2.congr_fderiv ?_).hasFDerivWithinAt
        ext x <;> simp [hB]
      · refine ContinuousLinearMap.opNorm_le_bound _ hM0 fun x => ?_
        have h3 : ‖x.2‖ ≤ ‖x‖ := norm_snd_le x
        show ‖B u x.2 + B x.2 u‖ ≤ M * ‖x‖
        refine (norm_add_le _ _).trans ((add_le_add (hb _ _) (hb _ _)).trans ?_)
        have h4 : ‖B‖ * ‖u‖ * ‖x.2‖ ≤ ‖B‖ * ε * ‖x‖ := by gcongr
        have h5 : 0 ≤ (‖oneH d (κ + 1)‖ + ‖B‖ * ε * ε) * ‖x‖ := by positivity
        rw [hM, hM₀]
        have h6 : 0 ≤ ‖(ν : ℂ) • oneH d (κ + 1)‖ * ‖x‖ := by positivity
        linarith
    · simp only [exC, ite_eq_right hij]
      exact ⟨hasFDerivWithinAt_const _ _ _, by simpa using hM0⟩
  · intro t _ u _ q
    refine coercive_of_pointwise hκ _ (fun x ξ => ?_) q
    rw [one_mul]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [Finset.sum_eq_single i (fun j _ hj => by
        simp only [exC, ite_eq_right (Ne.symm hj), map_zero]; simp) (by simp)]
    simp only [exC, ite_eq_left]
    have e1 : ev hκ (oneH d (κ + 1) + B u u) x = 1 + ev hκ u x * conj (ev hκ u x) := by
      have e2 : ev hκ (cj u) x = conj (ev hκ u x) := by
        refine Eq.trans ?_ (Complex.conjCLE.toContinuousLinearMap.map_tsum (summable_term hκ u x)).symm
        rw [ev_apply, ← (Equiv.neg (d → ℤ)).tsum_eq]
        refine tsum_congr fun n => ?_
        show UnitAddTorus.mFourier (-n) x • coef (cj u) (-n) = conj (UnitAddTorus.mFourier n x • coef u n)
        rw [coef_cj, neg_neg, UnitAddTorus.mFourier_neg, smul_eq_mul, smul_eq_mul, map_mul]
      rw [map_add]
      show ev hκ (oneH d (κ + 1)) x + ev hκ (sm h.alg u (cj u)) x = _
      rw [oneH, ev_sing, sm, ev_mul _ h.alg hκ hκ hκ, e2, UnitAddTorus.mFourier_zero]
      simp
    rw [e1, Complex.mul_conj, inner_smul_left, inner_self_eq_norm_sq_to_K]
    have : (0 : ℝ) ≤ Complex.normSq (ev hκ u x) := Complex.normSq_nonneg _
    have e3 : (conj (1 + (Complex.normSq (ev hκ u x) : ℂ)) * ((‖ξ i‖ : ℝ) : ℂ) ^ 2).re
        = (1 + Complex.normSq (ev hκ u x)) * ‖ξ i‖ ^ 2 := by
      rw [map_add, map_one, Complex.conj_ofReal, ← Complex.ofReal_one, ← Complex.ofReal_add,
        ← Complex.ofReal_pow, ← Complex.ofReal_mul, Complex.ofReal_re]
    refine le_trans ?_ (le_of_eq e3.symm)
    nlinarith [sq_nonneg ‖ξ i‖]

/-- `EnergyHyp` holds for `(∂_t - ν ∑ ∂_i)²u = (1 + |u|²) Δu`, for every real `ν`, on balls of every size and for every `T`. -/
theorem example_energyHyp {T ε : ℝ} (hT : 0 ≤ T) (hε : 0 < ε) : ∃ C, Spectral.EnergyHyp
    ((exC h ν).Sol h hT) ((exC h ν).B h) ⟨0, le_rfl, hT⟩
    (normSeminorm ℝ (St d ℂ (κ + 2) (κ + 1)))
    ((normSeminorm ℝ (St d ℂ (κ + 1) κ)).comp (Ja d ℂ κ : _ →ₗ[ℝ] _))
    ((normSeminorm ℝ (St d ℂ (κ - 1 + 1) (κ - 1))).comp (((Jb d ℂ κ).comp (Ja d ℂ κ) : _ →L[ℝ] _) : _ →ₗ[ℝ] _))
    (normSeminorm ℝ (H d ℂ κ)) ((normSeminorm ℝ (H d ℂ (κ - 1))).comp (Js d ℂ κ : _ →ₗ[ℝ] _)) C ε := by
  obtain ⟨M, hM⟩ := exC_hyp h ν hT hε
  exact hM.energyHyp

end

/-- The level condition holds for `d = 3` and `k = κ + 2 = 5`. -/
example : Lev (Fin 3) 3 := ⟨by norm_num, by norm_num⟩

end Sobolev
