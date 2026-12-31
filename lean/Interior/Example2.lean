import Interior.TheoremA
import Interior.Theorem4
import Interior.Levels2

/-! # The hypotheses of the second round are consistent

1. `Φ(u) = 2u + u²` on `ℝ` satisfies the reduced list for every `0 < ρ < 2`, so for `ρ < 1`
   (Theorem 3) and for `ρ > 1` (Theorem A without a rate).
2. `F(u) = 8u + u²` on `ℝ` with `r = 1` satisfies the hypotheses of `theoremA_bounded`. -/

namespace Interior.Example2
open Filter Topology Set

/-! ## 1. The reduced list -/

noncomputable def Φ (u : ℝ) : ℝ := 2 * u + u ^ 2
noncomputable def T : ℝ →L[ℝ] ℝ := (2 : ℝ) • ContinuousLinearMap.id ℝ ℝ
noncomputable abbrev I1 : ℝ →L[ℝ] ℝ := ContinuousLinearMap.id ℝ ℝ

lemma T_pow (n : ℕ) (u : ℝ) : (T ^ n) u = 2 ^ n * u := by
  induction n generalizing u with
  | zero => simp
  | succ n ih => rw [pow_succ]; refine (ih (T u)).trans ?_; simp [T]; ring

lemma Φ0 (n : ℕ) : Φ^[n] 0 = 0 := Function.iterate_fixed (by simp [Φ]) n

lemma smoothΦ (n : ℕ) : ContDiff ℝ 2 (Φ^[n]) := by
  induction n with
  | zero => exact contDiff_id
  | succ n ih =>
    rw [Function.iterate_succ']
    exact (by unfold Φ; fun_prop : ContDiff ℝ 2 Φ).comp ih

lemma derivΦ (n : ℕ) : fderiv ℝ (Φ^[n]) 0 = T ^ n := by
  refine HasFDerivAt.fderiv ?_
  induction n with
  | zero => exact hasFDerivAt_id 0
  | succ n ih =>
    rw [Function.iterate_succ', pow_succ']
    refine HasFDerivAt.comp (0 : ℝ) ?_ ih
    rw [Φ0]
    have h1 : HasDerivAt Φ (2 * 1 + 2 * 0) 0 := by
      have := ((hasDerivAt_id (0 : ℝ)).const_mul 2).add ((hasDerivAt_id (0 : ℝ)).pow 2)
      refine this.congr_deriv ?_; simp
    refine h1.hasFDerivAt.congr_fderiv ?_
    ext; simp [T]

lemma two_point (n : ℕ) : ∃ C ≥ 0, ∃ ε > 0, ∀ u u' : ℝ, ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
    ‖Φ^[n] u - Φ^[n] u' - (T ^ n) (u - u')‖ ≤ C * (‖u‖ + ‖u'‖) * ‖u - u'‖ := by
  have := c2_bound (smoothΦ n).contDiffAt
  rwa [derivΦ] at this

lemma lip (n : ℕ) : ∃ C ≥ 0, ∃ ε > 0, ∀ u u' : ℝ, ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
    ‖Φ^[n] u - Φ^[n] u'‖ ≤ C * ‖u - u'‖ := by
  obtain ⟨C, hC, ε, hε, h⟩ := two_point n
  refine ⟨C * (ε + ε) + 2 ^ n, by positivity, ε, hε, fun u u' hu hu' => ?_⟩
  have h1 := h u u' hu hu'
  have h2 := norm_add_le (Φ^[n] u - Φ^[n] u' - (T ^ n) (u - u')) ((T ^ n) (u - u'))
  rw [sub_add_cancel, T_pow, norm_mul, norm_pow, Real.norm_ofNat] at h2
  have h3 : C * (‖u‖ + ‖u'‖) * ‖u - u'‖ ≤ C * (ε + ε) * ‖u - u'‖ := by gcongr
  rw [T_pow] at h1
  linarith

lemma level {ρ : ℝ} (hρ : 0 < ρ) (hρ2 : ρ < 2) : LevelHyp T I1 I1 ρ where
  idem _ := rfl
  inv _ _ := rfl
  compact := isCompactOperator_id
  noMult a b hab x y _ _ hx hy := by
    have h1 : 2 * x = a * x - b * y := hx
    have h2 : 2 * y = b * x + a * y := hy
    have h3 : 0 < (2 - a) ^ 2 + b ^ 2 := by
      have : a < 2 := by nlinarith [sq_nonneg b]
      have : 0 < 2 - a := by linarith
      positivity
    have h4 : ((2 - a) ^ 2 + b ^ 2) * x = 0 := by linear_combination (2 - a) * h1 - b * h2
    have h5 : ((2 - a) ^ 2 + b ^ 2) * y = 0 := by linear_combination (2 - a) * h2 + b * h1
    exact ⟨(mul_eq_zero.1 h4).resolve_left h3.ne', (mul_eq_zero.1 h5).resolve_left h3.ne'⟩
  two := ⟨1, one_pos, 0, le_rfl, 2, by norm_num, by simpa using hρ, fun v _ => by
    rw [T_pow, norm_mul]; simp⟩

/-- Trivial constraints: `Q` is a point. -/
lemma constr : ConstraintHyp (fun _ : ℝ => PUnit.unit.{1}) (0 : PUnit.{1} →L[ℝ] ℝ) I1 where
  smooth := contDiffAt_const
  zero := rfl
  right _ := rfl
  proj v := by simp

lemma map : LevelMap T I1 T I1 I1 := ⟨fun _ => rfl, fun _ => rfl⟩

theorem reduced {ρ : ℝ} (hρ : 0 < ρ) (hρ2 : ρ < 2) :
    Reduced Φ T I1 T I1 I1 I1 (fun _ : ℝ => PUnit.unit.{1}) 0 (fun _ : ℝ => PUnit.unit.{1}) 0
      (0 : PUnit.{1} →L[ℝ] PUnit.{1}) ρ where
  ρ_pos := hρ
  J_inj := Function.injective_id
  J_norm _ := le_rfl
  level := level hρ hρ2
  level₁ := level hρ hρ2
  J_map := map
  constr := constr
  constr₁ := constr
  c_comp _ := rfl
  R_comp _ := rfl
  top := Eventually.of_forall fun n => by
    obtain ⟨C, hC, ε, hε, h⟩ := lip n
    refine ⟨C, hC, ε, hε, fun u hu => ?_⟩
    have := h u 0 hu (by simpa using hε.le)
    rw [Φ0, sub_zero, sub_zero] at this
    exact this.trans (le_add_of_nonneg_left (by positivity))
  quad n := by
    obtain ⟨C, hC, ε, hε, h⟩ := two_point n
    refine ⟨C, hC, ε, hε, fun u hu => ?_⟩
    have := h u 0 hu (by simpa using hε.le)
    rw [Φ0, sub_zero, sub_zero, norm_zero, add_zero] at this
    exact this
  cont n := by
    obtain ⟨C, hC, ε, hε, h⟩ := lip n
    refine ⟨ε, hε, fun u hu η hη => ⟨η / (C + 1), by positivity, fun u' hu' hd => ?_⟩⟩
    have h1 := h u' u hu' hu
    have h2 : ‖u' - u‖ < η / (C + 1) := hd
    rw [lt_div_iff₀ (by positivity)] at h2
    have := norm_nonneg (u' - u)
    exact h1.trans_lt (by linarith)
  inv _ := ⟨1, one_pos, fun _ _ _ => rfl⟩

theorem reduced₂ {ρ : ℝ} (hρ : 0 < ρ) (hρ2 : ρ < 2) :
    Reduced₂ Φ T I1 T I1 I1 I1 I1 (fun _ : ℝ => PUnit.unit.{1}) 0 (fun _ : ℝ => PUnit.unit.{1}) 0
      (0 : PUnit.{1} →L[ℝ] PUnit.{1}) ρ where
  J₁_inj := Function.injective_id
  J₁_norm _ := le_rfl
  level₂ := level hρ hρ2
  J₂_map := map
  constr₂ := constr
  c_comp₂ _ := rfl
  R_comp₂ _ := rfl
  diff2 n := two_point n
  diff1 := Eventually.of_forall fun n => by
    obtain ⟨C, hC, ε, hε, h⟩ := lip n
    exact ⟨C, hC, ε, hε, fun u u' hu hu' =>
      (h u u' hu hu').trans (le_add_of_nonneg_left (by positivity))⟩

def main_example := reduced_main (ρ := 1 / 2) (by norm_num)
  (reduced (by norm_num) (by norm_num)) (reduced₂ (by norm_num) (by norm_num))

/-- The same reduced list also holds with `ρ > 1`. -/
def hyps_example := reduced_hyps (ρ := 3 / 2)
  (reduced (by norm_num) (by norm_num)) (reduced₂ (by norm_num) (by norm_num))

/-! ## 2. Theorem A without a rate -/

noncomputable def D : System ℝ ℝ where
  low := normSeminorm ℝ ℝ
  F u := 8 * u + u ^ 2
  S := (8 : ℝ) • LinearMap.id
  M := univ
  Pr := LinearMap.id
  Psi := id
  e := LinearMap.id
  P := LinearMap.id

lemma F_diff (u u' : ℝ) : |8 * u + u ^ 2 - (8 * u' + u' ^ 2) - 8 * (u - u')|
    ≤ (|u| + |u'|) * |u - u'| := by
  have : 8 * u + u ^ 2 - (8 * u' + u' ^ 2) - 8 * (u - u') = (u + u') * (u - u') := by ring
  rw [this, abs_mul]
  exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (abs_nonneg _)

lemma F_lip (u u' : ℝ) (h : |u| ≤ 1) (h' : |u'| ≤ 1) :
    |8 * u + u ^ 2 - (8 * u' + u' ^ 2)| ≤ 10 * |u - u'| := by
  have h1 := F_diff u u'
  have h2 := abs_add_le (8 * u + u ^ 2 - (8 * u' + u' ^ 2) - 8 * (u - u')) (8 * (u - u'))
  rw [sub_add_cancel, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 8)] at h2
  have h3 : (|u| + |u'|) * |u - u'| ≤ 2 * |u - u'| :=
    mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)
  linarith

theorem hyp : Hyp D 1 10 1 where
  r_pos := one_pos
  C_nonneg := by norm_num
  ε₁_pos := one_pos
  low_le _ := le_rfl
  Pr_idem _ := rfl
  Pr_low u := by show |u| ≤ 10 * |u|; linarith [abs_nonneg u]
  S_low u := by
    show |8 * u| ≤ 10 * |u|
    rw [abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 8)]; linarith [abs_nonneg u]
  S_Z _ _ := rfl
  e_norm _ := rfl
  e_Z _ := rfl
  P_e _ := rfl
  P_low u _ := by show |u| ≤ 10 * |u|; linarith [abs_nonneg u]
  P_S _ _ := rfl
  contract z _ := by
    show |8 * (z - z)| ≤ 1 / 4 * |z|
    rw [sub_self, mul_zero, abs_zero]; positivity
  expand p := by
    show 4 * 1 * |p| ≤ |8 * p|
    rw [abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 8)]; linarith [abs_nonneg p]
  top u hu := by
    have := F_lip u 0 hu (by simp)
    show |8 * u + u ^ 2| ≤ 1 / 4 * |u| + 10 * |u|
    simp only [mul_zero, sub_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
      add_zero] at this
    linarith [abs_nonneg u]
  quad u _ := by
    show |8 * u + u ^ 2 - 8 * u| ≤ 10 * |u| * |u|
    rw [add_sub_cancel_left, abs_pow]; nlinarith [abs_nonneg u]
  cont u hu η hη := ⟨η / 10, by positivity, fun u' hu' h => by
    have h1 := F_lip u' u hu' hu
    have h2 : |u' - u| < η / 10 := h
    show |8 * u' + u' ^ 2 - (8 * u + u ^ 2)| < η
    linarith⟩
  M_zero := trivial
  M_inv _ _ _ := trivial
  Psi_M _ _ _ := trivial
  Pr_Psi _ _ _ := rfl
  Psi_quad z _ _ := by show |z - z| ≤ _; rw [sub_self, abs_zero]; positivity
  tangent u _ u' _ _ _ := by
    show |(u - u') - (u - u')| ≤ 10 * (|u| + |u'|) * |u - u'|
    rw [sub_self, abs_zero]; positivity

theorem diffHyp : DiffHyp D D.low 1 10 1 where
  low2_le _ := le_rfl
  Pr_low2 := hyp.Pr_low
  S_low2 := hyp.S_low
  P_low2 := hyp.P_low
  contract2 := hyp.contract
  expand2 := hyp.expand
  diff_low2 u u' _ _ := by
    refine (F_diff u u').trans ?_
    show _ ≤ 10 * (|u| + |u'|) * |u - u'|
    have : 0 ≤ (|u| + |u'|) * |u - u'| := by positivity
    linarith
  diff_low u u' h h' := by
    show |8 * u + u ^ 2 - (8 * u' + u' ^ 2)| ≤ 1 / 4 * |u - u'| + 10 * |u - u'|
    linarith [F_lip u u' h h', abs_nonneg (u - u')]
  tangent2 := hyp.tangent

/-- No parameters (`Θ` is a point), `y = 1`. -/
def U (_ : Fin 0 → ℝ) (z : ℝ) : ℝ := z

theorem family : Family D U 1 (1 : ℝ) (0 : (Fin 0 → ℝ) →L[ℝ] ℝ) 1 1 where
  C_nonneg := zero_le_one
  ε_pos := one_pos
  mem _ _ _ _ := trivial
  indep := ⟨1, one_pos, fun h θ => by
    have : θ = 0 := Subsingleton.elim _ _
    subst this; simp⟩
  line_low ν _ θ θ' z h _ _ _ _ := by
    show |z + h • (1 : ℝ) - z| ≤ 1 * (|h| + ‖θ - θ'‖)
    simp
  line_un ν hν θ θ' z h hθ _ _ _ := by
    show |z + h • (1 : ℝ) - z - (h • (1 : ℝ) + 0)| ≤ _
    have : 0 ≤ ν := (norm_nonneg θ).trans hθ
    simp only [smul_eq_mul, mul_one, add_zero, add_sub_cancel_left, sub_self, abs_zero]
    positivity

theorem closedHyp : ClosedHyp D U 1 where
  U_cont θ z θ₀ z₀ _ _ _ hz := by
    show Tendsto (fun j => |z j - z₀|) atTop (𝓝 0)
    have := (hz.sub_const z₀).abs
    simpa using this
  ball_closed u u₀ R hR h := by
    have h1 : Tendsto (fun j => ‖u j - u₀‖) atTop (𝓝 0) := h
    exact le_of_tendsto' (tendsto_iff_norm_sub_tendsto_zero.2 h1).norm hR

def theoremA_example := theoremA_bounded hyp le_rfl diffHyp family closedHyp

end Interior.Example2
