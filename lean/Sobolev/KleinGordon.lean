import Sobolev.Example

/-! # Consistency of `EnergyHyp` and `FlowHyp` together: `∂_t²u = Δu - u`

The solution is written in Fourier coefficients. It solves the equation in the sense of `Coef.Sol`
(derivatives in the norm of the lower space), so the definition of `Sol` admits the true solutions. -/

namespace Sobolev
open H Set Filter Topology

variable {d : Type*} [Fintype d] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {s t κ : ℝ}

namespace H

/-- Differentiation of a family of Fourier multipliers in the parameter, in the norm of `H^t`. -/
theorem mult_deriv [DecidableEq d] {μ μ' : ℝ → (d → ℤ) → ℂ} {C C' : ℝ} (hC' : 0 ≤ C')
    (hμ : ∀ τ n, ‖μ τ n‖ * w n ^ t ≤ C * w n ^ s) (hμ' : ∀ τ n, ‖μ' τ n‖ * w n ^ t ≤ C' * w n ^ s)
    (h : ∀ n τ, HasDerivAt (fun τ => μ τ n) (μ' τ n) τ) (u : H d E s) (τ : ℝ) :
    HasDerivAt (fun τ => mult (μ τ) C (hμ τ) u) (mult (μ' τ) C' (hμ' τ) u) τ := by
  have hS := hasSum_sing u
  have e : ∀ (ν : (d → ℤ) → ℂ) (K : ℝ) (hν : ∀ n, ‖ν n‖ * w n ^ t ≤ K * w n ^ s) (n : d → ℤ),
      mult ν K hν (sing n (coef u n)) = ν n • (sing n (coef u n) : H d E t) := fun ν K hν n => by
    ext m
    rw [coef_mult, coef_smul, coef_sing, coef_sing]
    split_ifs with hm
    · rw [hm]
    · rw [smul_zero, smul_zero]
  refine hasDerivAt_of_tendstoUniformly (l := atTop) (g := fun τ => mult (μ τ) C (hμ τ) u)
    (g' := fun τ => mult (μ' τ) C' (hμ' τ) u)
    (f := fun (S : Finset (d → ℤ)) τ => mult (μ τ) C (hμ τ) (∑ n ∈ S, sing n (coef u n)))
    (f' := fun (S : Finset (d → ℤ)) τ => mult (μ' τ) C' (hμ' τ) (∑ n ∈ S, sing n (coef u n)))
    ?_ (Eventually.of_forall fun S x => ?_) (fun x => ?_) τ
  · rw [Metric.tendstoUniformly_iff]
    intro ε hε
    have h1 := (Metric.tendsto_nhds.1 hS) (ε / (C' + 1)) (by positivity)
    filter_upwards [h1] with S hS' x
    rw [dist_eq_norm, ← map_sub]
    refine (norm_mult_le hC' (hμ' x) _).trans_lt ?_
    rw [dist_eq_norm, norm_sub_rev, lt_div_iff₀ (by positivity)] at hS'
    have := norm_nonneg (u - ∑ n ∈ S, sing n (coef u n))
    linarith
  · simp only [map_sum, e]
    exact HasDerivAt.fun_sum fun n _ => (h n x).smul_const _
  · exact ((mult (μ x) C (hμ x)).continuous.tendsto u).comp hS

variable {F G : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F] [NormedAddCommGroup G] [NormedSpace ℂ G]

/-- The product with a constant function. -/
lemma coef_mul_const {E' : Type*} [NormedAddCommGroup E'] [NormedSpace ℂ E'] [DecidableEq d]
    [CompleteSpace G] {s₁ s₂ s₀ : ℝ} (M : E' →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀) (e : E') (v : H d F s₂) (n : d → ℤ) :
    coef (mul M h (sing 0 e) v) n = M e (coef v n) := by
  rw [coef_mul, tsum_eq_single 0 fun m hm => by rw [coef_sing, ite_eq_right hm, map_zero]; rfl,
    coef_sing, ite_eq_left rfl, sub_zero]

/-- The frequency `ω(n) = (1 + 4π²|n|²)^{1/2}`. -/
noncomputable def om (n : d → ℤ) : ℝ := √(1 + ∑ i, (2 * Real.pi * n i) ^ 2)

lemma om_sq (n : d → ℤ) : om n ^ 2 = 1 + ∑ i, (2 * Real.pi * n i) ^ 2 := Real.sq_sqrt (by positivity)

lemma w_le_om (n : d → ℤ) : w n ≤ om n := by
  refine Real.sqrt_le_sqrt (add_le_add le_rfl (Finset.sum_le_sum fun i _ => ?_))
  rw [mul_pow]
  exact le_mul_of_one_le_left (sq_nonneg _) (one_le_pow₀ (by linarith [Real.pi_gt_three]))

lemma om_pos (n : d → ℤ) : 0 < om n := (w_pos n).trans_le (w_le_om n)

lemma om_le (n : d → ℤ) : om n ≤ 2 * Real.pi * w n := by
  have h1 := w_pos n
  have hp := Real.pi_gt_three
  refine (sq_le_sq₀ (om_pos n).le (by positivity)).1 ?_
  rw [om_sq, mul_pow, w_sq, mul_add, Finset.mul_sum]
  refine add_le_add (by rw [mul_one]; exact one_le_pow₀ (by linarith)) (le_of_eq ?_)
  exact Finset.sum_congr rfl fun i _ => mul_pow _ _ _

lemma sum_symD (n : d → ℤ) : ∑ i, symD i n * symD i n = 1 - ((om n ^ 2 : ℝ) : ℂ) := by
  rw [om_sq]
  push_cast
  rw [sub_add_cancel_left, ← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [symD]
  linear_combination (4 * (Real.pi : ℂ) ^ 2 * (n i : ℂ) ^ 2) * Complex.I_sq

/-- The four symbols: `cos(ωτ)`, `sin(ωτ)/ω`, `-ω sin(ωτ)`. -/
noncomputable def cS (τ : ℝ) (n : d → ℤ) : ℂ := (Real.cos (om n * τ) : ℝ)
noncomputable def sS (τ : ℝ) (n : d → ℤ) : ℂ := (Real.sin (om n * τ) / om n : ℝ)
noncomputable def dS (τ : ℝ) (n : d → ℤ) : ℂ := (-(om n * Real.sin (om n * τ)) : ℝ)

lemma cS_le {t : ℝ} (h : t ≤ s) (τ : ℝ) (n : d → ℤ) : ‖cS τ n‖ * w n ^ t ≤ 1 * w n ^ s := by
  have h1 : ‖cS τ n‖ ≤ 1 := by rw [cS, Complex.norm_real]; exact Real.abs_cos_le_one _
  have := Real.rpow_nonneg (w_pos n).le t
  exact mul_le_mul h1 (Real.rpow_le_rpow_of_exponent_le (one_le_w n) h) this zero_le_one

lemma sS_le {t : ℝ} (h : t ≤ s + 1) (τ : ℝ) (n : d → ℤ) : ‖sS τ n‖ * w n ^ t ≤ 1 * w n ^ s := by
  have hw := w_pos n
  have h1 : ‖sS τ n‖ * w n ≤ 1 := by
    rw [sS, Complex.norm_real, Real.norm_eq_abs, abs_div, abs_of_pos (om_pos n), div_mul_eq_mul_div,
      div_le_one (om_pos n)]
    calc _ ≤ 1 * om n := mul_le_mul (Real.abs_sin_le_one _) (w_le_om n) hw.le zero_le_one
      _ = _ := one_mul _
  calc _ ≤ ‖sS τ n‖ * w n ^ (s + 1) := by gcongr; exact one_le_w n
    _ = ‖sS τ n‖ * w n * w n ^ s := by rw [Real.rpow_add_one hw.ne']; ring
    _ ≤ _ := by gcongr

lemma dS_le {t : ℝ} (h : t + 1 ≤ s) (τ : ℝ) (n : d → ℤ) :
    ‖dS τ n‖ * w n ^ t ≤ 2 * Real.pi * w n ^ s := by
  have hw := w_pos n
  have hp := Real.pi_pos
  have h1 : ‖dS τ n‖ ≤ 2 * Real.pi * w n := by
    rw [dS, Complex.norm_real, Real.norm_eq_abs, abs_neg, abs_mul, abs_of_pos (om_pos n)]
    calc _ ≤ om n * 1 := mul_le_mul_of_nonneg_left (Real.abs_sin_le_one _) (om_pos n).le
      _ ≤ _ := by rw [mul_one]; exact om_le n
  calc _ ≤ 2 * Real.pi * w n * w n ^ t := by gcongr
    _ = 2 * Real.pi * w n ^ (t + 1) := by rw [Real.rpow_add_one hw.ne']; ring
    _ ≤ _ := by gcongr; exact one_le_w n

lemma cS_deriv (n : d → ℤ) (τ : ℝ) : HasDerivAt (fun τ => cS τ n) (dS τ n) τ := by
  have h := ((hasDerivAt_id τ).const_mul (om n)).cos.ofReal_comp
  refine h.congr_deriv ?_
  simp only [dS, id]; congr 1; ring

lemma sS_deriv (n : d → ℤ) (τ : ℝ) : HasDerivAt (fun τ => sS τ n) (cS τ n) τ := by
  have h := (((hasDerivAt_id τ).const_mul (om n)).sin.div_const (om n)).ofReal_comp
  refine h.congr_deriv ?_
  have := (om_pos n).ne'
  simp only [cS, id]; congr 1; field_simp

/-- `d/dτ (-ω sin ωτ) = -ω² cos ωτ`. -/
noncomputable def eS (τ : ℝ) (n : d → ℤ) : ℂ := (-(om n ^ 2 * Real.cos (om n * τ)) : ℝ)

lemma eS_le {t : ℝ} (h : t + 2 ≤ s) (τ : ℝ) (n : d → ℤ) :
    ‖eS τ n‖ * w n ^ t ≤ (2 * Real.pi) ^ 2 * w n ^ s := by
  have hw := w_pos n
  have hp := Real.pi_pos
  have h1 : ‖eS τ n‖ ≤ (2 * Real.pi) ^ 2 * w n ^ 2 := by
    rw [eS, Complex.norm_real, Real.norm_eq_abs, abs_neg, abs_mul, abs_of_nonneg (sq_nonneg (om n))]
    calc _ ≤ om n ^ 2 * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (sq_nonneg _)
      _ ≤ _ := by rw [mul_one, ← mul_pow]; exact pow_le_pow_left₀ (om_pos n).le (om_le n) 2
  calc _ ≤ (2 * Real.pi) ^ 2 * w n ^ 2 * w n ^ t := by gcongr
    _ = (2 * Real.pi) ^ 2 * w n ^ (t + 2) := by
        rw [Real.rpow_add hw, Real.rpow_ofNat]; ring
    _ ≤ _ := by gcongr; exact one_le_w n

lemma dS_deriv (n : d → ℤ) (τ : ℝ) : HasDerivAt (fun τ => dS τ n) (eS τ n) τ := by
  have h := ((((hasDerivAt_id τ).const_mul (om n)).sin.const_mul (om n)).neg).ofReal_comp
  refine h.congr_deriv ?_
  simp only [eS, id]; congr 1; ring

end H

section Flow
variable [DecidableEq d] [CompleteSpace E]

/-- The solution of `∂_t²u = Δu - u` with data `x`. -/
noncomputable def kg (x : St d E (κ + 2) (κ + 1)) (τ : ℝ) : St d E (κ + 2) (κ + 1) :=
  WithLp.toLp 2 (mult (cS τ) 1 (cS_le le_rfl τ) x.fst + mult (sS τ) 1 (sS_le (by linarith) τ) x.snd,
    mult (dS τ) (2 * Real.pi) (dS_le (by linarith) τ) x.fst + mult (cS τ) 1 (cS_le le_rfl τ) x.snd)

/-- The coefficients of `∂_t²u = Δu - u`. -/
noncomputable def kgC (d E : Type*) [Fintype d] [DecidableEq d] [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (κ : ℝ) : Coef d E κ where
  g i j _ _ := if i = j then oneH d _ else 0
  g' _ _ _ _ := 0
  X _ _ _ := 0
  X' _ _ _ := 0
  a _ _ _ := 0
  b _ _ := 0
  e _ _ := sing 0 (-(ContinuousLinearMap.id ℂ E))

lemma sm_one {σ t : ℝ} (h : PA d σ t t) (v : H d E t) : sm h (oneH d σ) v = v := by
  ext n; rw [sm, oneH, coef_mul_const]; exact one_smul _ _

theorem kgC_hyp (h : Lev d κ) {T : ℝ} (hT : 0 ≤ T) : ∃ M, (kgC d E κ).Hyp h T M 1 1 := by
  set e : H d (E →L[ℂ] E) κ := sing 0 (-(ContinuousLinearMap.id ℂ E)) with he
  set M := ‖oneH d (κ + 1)‖ + ‖e‖ with hM
  have hM0 : 0 ≤ M := by positivity
  have hz : ∀ x : ℝ, 0 ≤ x → 0 ≤ M * x := fun x hx => mul_nonneg hM0 hx
  refine ⟨M, ?_⟩
  refine
    { T_nonneg := hT, M_nonneg := hM0, c₀_pos := one_pos, ε_pos := one_pos
      g_real := fun i j t _ u _ n => ?_
      g_symm := fun i j t _ u _ => by simp only [kgC, eq_comm]
      g_bd := fun i j t _ u _ => ?_
      g_deriv := fun i j t _ u _ => ⟨hasFDerivWithinAt_const _ _ _, by
        show ‖(0 : _ →L[ℝ] _)‖ ≤ M
        rw [norm_zero]; exact hM0⟩
      g_coer := fun t _ u _ q => ?_
      X_real := fun i t _ u _ n => by simp [kgC]
      X_bd := fun i t _ u _ => by simpa [kgC] using hM0
      X_deriv := fun i t _ u _ => ⟨hasFDerivWithinAt_const _ _ _, by
        show ‖(0 : _ →L[ℝ] _)‖ ≤ M
        rw [norm_zero]; exact hM0⟩
      a_bd := fun i t _ u _ => by simpa [kgC] using hM0
      a_lip := fun i t _ u u' _ _ => by simpa [kgC] using hz _ (norm_nonneg (u - u'))
      b_bd := fun t _ u _ => by simpa [kgC] using hM0
      b_lip := fun t _ u u' _ _ => by simpa [kgC] using hz _ (norm_nonneg (u - u'))
      e_bd := fun t _ u _ => le_add_of_nonneg_left (norm_nonneg _)
      e_lip := fun t _ u u' _ _ => by simpa [kgC] using hz _ (norm_nonneg (u - u')) }
  · by_cases hij : i = j
    · simp only [kgC, ite_eq_left hij]; exact one_real n
    · simp only [kgC, ite_eq_right hij, coef_zero, map_zero]
  · by_cases hij : i = j
    · simp only [kgC, ite_eq_left hij]; exact le_add_of_nonneg_right (norm_nonneg _)
    · simpa only [kgC, ite_eq_right hij, norm_zero] using hM0
  · rw [one_mul]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [Finset.sum_eq_single i (fun j _ hj => by
        simp only [kgC, ite_eq_right (Ne.symm hj), map_zero]; simp) (by simp)]
    simp only [kgC, ite_eq_left, sm_one]
    exact (norm_sq_eq_re_inner (𝕜 := ℂ) (q i)).le

lemma kg_op (h : Lev d κ) (t : ℝ) (y : St d E (κ + 1) κ) (x : St d E (κ + 2) (κ + 1)) (n : d → ℤ) :
    coef ((kgC d E κ).op h t y x) n = -((om n ^ 2 : ℝ) : ℂ) • coef x.fst n := by
  show coef (top h _ _ x + low h _ _ _ x) n = _
  have h0 : ∀ i j, (kgC d E κ).g i j t y.fst - ml h.alg ((kgC d E κ).X i t y.fst) ((kgC d E κ).X j t y.fst)
      = (kgC d E κ).g i j t y.fst := fun i j => by
    have h3 : ml h.alg (0 : H d ℂ (κ + 1)) ((kgC d E κ).X j t y.fst) = 0 := by
      show (sm h.alg 0) _ = 0
      rw [map_zero]; rfl
    exact (congrArg _ h3).trans (sub_zero _)
  have h1 : ∀ i, ∑ j, coef (sm (h.pa1 (by linarith [h.two_le]) (by linarith)) ((kgC d E κ).g i j t y.fst)
      (D i le_rfl (D j (by linarith) x.fst : H d E (κ + 1)) : H d E κ)) n
      = (symD i n * symD i n) • coef x.fst n := fun i => by
    rw [Finset.sum_eq_single i (fun j _ hj => by
      rw [show (kgC d E κ).g i j t y.fst = 0 from ite_eq_right (Ne.symm hj), map_zero]
      exact coef_zero n) (by simp),
      show (kgC d E κ).g i i t y.fst = oneH d _ from ite_eq_left rfl, sm_one, coef_D, coef_D, smul_smul]
  have h2 : ∀ v : H d E κ, coef (mul (matM E) (h.pa (by linarith [h.two_le]) le_rfl)
      ((kgC d E κ).e t y) v) n = -coef v n := fun v => by
    rw [show (kgC d E κ).e t y = sing 0 (-(ContinuousLinearMap.id ℂ E)) from rfl, coef_mul_const]; rfl
  simp only [top, low, h0, coef_add, coef_sum, h1, h2, coef_emb]
  simp only [kgC, map_zero, _root_.zero_apply, coef_zero, Finset.sum_const_zero, add_zero, zero_add]
  rw [← Finset.sum_smul, sum_symD, sub_smul, one_smul, neg_smul]
  abel

theorem kg_solves (h : Lev d κ) {T : ℝ} (hT : 0 ≤ T) (x : St d E (κ + 2) (κ + 1)) :
    (kgC d E κ).Sol h hT (fun t => kg x t) (fun _ => 0) := by
  intro t
  have d1 := (mult_deriv (t := κ + 1) (by positivity) (fun τ => cS_le (by linarith) τ)
      (fun τ => dS_le (by linarith) τ) cS_deriv x.fst t).add
    (mult_deriv (t := κ + 1) zero_le_one (fun τ => sS_le (by linarith) τ)
      (fun τ => cS_le le_rfl τ) sS_deriv x.snd t)
  have d2 := (mult_deriv (t := κ) (by positivity) (fun τ => dS_le (by linarith) τ)
      (fun τ => eS_le (by linarith) τ) dS_deriv x.fst t).add
    (mult_deriv (t := κ) (by positivity) (fun τ => cS_le (by linarith) τ)
      (fun τ => dS_le (by linarith) τ) cS_deriv x.snd t)
  have pr : ∀ y ∈ Icc 0 T, ((projIcc 0 T hT y : Icc 0 T) : ℝ) = y := fun y hy => by
    rw [projIcc_of_mem hT hy]
  constructor
  · refine (d1.hasDerivWithinAt.congr_deriv ?_).congr (fun y hy => ?_) ?_
    · ext n; simp [kg]
    · ext n; simp [kg, pr y hy]
    · ext n; simp [kg]
  · refine (d2.hasDerivWithinAt.congr_deriv ?_).congr (fun y hy => ?_) ?_
    · ext n
      have e0 : (kgC d E κ).op h t 0 (kg x t) + (0 : H d E κ) = (kgC d E κ).op h t 0 (kg x t) := add_zero _
      show _ = coef ((kgC d E κ).op h t 0 (kg x t) + 0) n
      rw [e0, kg_op]
      have : (om n : ℂ) ≠ 0 := by exact_mod_cast (om_pos n).ne'
      simp only [kg, coef_add, coef_mult, smul_add, smul_smul, WithLp.toLp_fst]
      congr 2
      · simp only [eS, cS]; push_cast; ring
      · simp only [dS, sS]; push_cast; field_simp
    · ext n; simp [kg, pr y hy]
    · ext n; simp [kg]

theorem kg_flowHyp (h : Lev d κ) {T : ℝ} (hT : 0 ≤ T) :
    Spectral.FlowHyp ((kgC d E κ).Sol h hT) ((kgC d E κ).B h) ⟨0, le_rfl, hT⟩
      (normSeminorm ℝ (St d E (κ + 2) (κ + 1))) (fun x t => kg x t) (fun x t => kg x t)
      (2 + 2 * (2 * Real.pi)) 1 := by
  have hp := Real.pi_pos
  have init : ∀ x : St d E (κ + 2) (κ + 1), kg x 0 = x := fun x => by
    refine WithLp.ofLp_injective 2 (Prod.ext ?_ ?_)
    · show mult _ _ _ x.fst + mult _ _ _ x.snd = x.fst
      ext n; simp [cS, sS]
    · show mult _ _ _ x.fst + mult _ _ _ x.snd = x.snd
      ext n; simp [cS, dS]
  have hB : ∀ t v w, (kgC d E κ).B h (T := T) t v w = 0 := fun t v w => by
    show (kgC d E κ).op h t (Ja d E κ v) w - (kgC d E κ).op h t 0 w = 0
    ext n; rw [coef_sub, kg_op, kg_op, sub_self, coef_zero]
  exact
    { K_nonneg := by positivity
      ε₁_pos := one_pos
      nl_init := init
      li_init := init
      li_sol := kg_solves h hT
      nl_sol := fun u _ => by simp only [hB]; exact kg_solves h hT u
      nl_bound := fun x _ t => by
        have h1 := fst_le x
        have h2 := snd_le x
        have b1 := norm_mult_le zero_le_one (cS_le (le_refl (κ + 2)) t) x.fst
        have b2 := norm_mult_le zero_le_one (sS_le (s := κ + 1) (t := κ + 2) (by linarith) t) x.snd
        have b3 := norm_mult_le (by positivity) (dS_le (s := κ + 2) (t := κ + 1) (by linarith) t) x.fst
        have b4 := norm_mult_le zero_le_one (cS_le (le_refl (κ + 1)) t) x.snd
        have hx := norm_nonneg x
        have c1 : ‖(kg x t).fst‖ ≤ 2 * ‖x‖ := (norm_add_le _ _).trans ((add_le_add b1 b2).trans (by linarith))
        have c2 : ‖(kg x t).snd‖ ≤ (2 * Real.pi + 1) * ‖x‖ := (norm_add_le _ _).trans ((add_le_add b3 b4).trans (by
          have := mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ 2 * Real.pi)
          linarith))
        show ‖kg x t‖ ≤ _ * ‖x‖
        refine (sq_le_sq₀ (norm_nonneg _) (by positivity)).1 ?_
        rw [WithLp.prod_norm_sq_eq_of_L2]
        have c1' := pow_le_pow_left₀ (norm_nonneg _) c1 2
        have c2' := pow_le_pow_left₀ (norm_nonneg _) c2 2
        refine (add_le_add c1' c2').trans ?_
        rw [mul_pow, mul_pow, mul_pow, ← add_mul]
        refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
        nlinarith [Real.pi_gt_three] }

/-- All hypotheses of `Coef.Hyp.estimates` hold for `∂_t²u = Δu - u`. -/
theorem kg_consistent (h : Lev d κ) {T : ℝ} (hT : 0 ≤ T) :
    ∃ C ≥ 0, ∃ ε > 0, ∀ u u' : St d E (κ + 2) (κ + 1), ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
      ‖Jb d E κ (Ja d E κ (kg u T - kg u' T - kg (u - u') T))‖
        ≤ C * (‖u‖ + ‖u'‖) * ‖Ja d E κ (u - u')‖ := by
  obtain ⟨M, hM⟩ := kgC_hyp (E := E) h hT
  exact (hM.estimates (F := fun u => kg u T) (S := fun u => kg u T) (kg_flowHyp h hT) (fun _ => rfl)
    fun _ => rfl).2.2

end Flow
end Sobolev
