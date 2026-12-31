import Assemble.Main

/-! # The hypotheses of `thin` are consistent

`Y = ℂ` (real inner product space), `Φ z = 8 (re z) - i (im z)`, no constraint. The symmetry is the
shift `A g z = z + g i`, with `Φ ∘ A g = A (-g) ∘ Φ`. The data are real. This only shows that the
hypothesis list is not contradictory. -/

namespace Assemble.Example
open Spectral Interior Filter Topology Complex

abbrev Z := Fin 0 → ℝ

noncomputable def T : ℂ →L[ℝ] ℂ := (8 : ℝ) • (ofRealCLM.comp reCLM) - I • (ofRealCLM.comp imCLM)
noncomputable abbrev Φ : ℂ → ℂ := T
noncomputable abbrev one : ℂ →L[ℝ] ℂ := ContinuousLinearMap.id ℝ ℂ
def c : ℂ → Z := fun _ => 0

lemma it (n : ℕ) (u : ℂ) : Φ^[n] u = (T ^ n) u := (congrFun (FunLike.coe_pow_eq_iterate T n) u).symm

lemma level (ρ : ℝ) (hρ : 0 < ρ) : LevelEst T one one ρ := by
  refine ⟨fun _ => rfl, fun _ _ => rfl, ?_, 1, one_pos, 0, le_rfl, ‖T‖, norm_nonneg _, by
    simpa using hρ, fun v _ => ?_⟩
  · exact ⟨_, isCompact_closedBall (0 : ℂ) 1, continuous_id.continuousAt.preimage_mem_nhds
      (Metric.closedBall_mem_nhds _ one_pos)⟩
  · rw [pow_one, zero_mul, zero_add]; exact T.le_opNorm v

lemma constr : ConstraintHyp c (0 : Z →L[ℝ] ℂ) one := by
  have d : fderiv ℝ c 0 = 0 := by unfold c; simp
  exact ⟨contDiffAt_const, rfl, fun q => Subsingleton.elim _ _, fun v => by simp⟩

lemma red : Reduced₀ Φ T one T one one one c (0 : Z →L[ℝ] ℂ) c (0 : Z →L[ℝ] ℂ)
    (0 : Z →L[ℝ] Z) (1 / 2) where
  ρ_pos := by norm_num
  J_inj := Function.injective_id
  J_norm _ := le_rfl
  level := level _ (by norm_num)
  level₁ := level _ (by norm_num)
  J_map := ⟨fun _ => rfl, fun _ => rfl⟩
  constr := constr
  constr₁ := constr
  c_comp _ := rfl
  R_comp _ := rfl
  top := Eventually.of_forall fun n => ⟨‖T ^ n‖, norm_nonneg _, 1, one_pos, fun u _ => by
    rw [it]
    exact ((T ^ n).le_opNorm u).trans (le_add_of_nonneg_left (by positivity))⟩
  quad n := ⟨0, le_rfl, 1, one_pos, fun u _ => by rw [it, sub_self, map_zero]; simp⟩
  cont n := ⟨1, one_pos, fun u _ η hη => by
    have h : Continuous (Φ^[n]) := T.continuous.iterate n
    obtain ⟨δ, hδ, h1⟩ := Metric.continuous_iff.1 h u η hη
    refine ⟨δ, hδ, fun u' _ hu' => ?_⟩
    have := h1 u' (by rw [dist_eq_norm]; exact hu')
    rwa [dist_eq_norm] at this⟩
  inv _ := ⟨1, one_pos, fun _ _ _ => rfl⟩

lemma second : Second Φ T one T one one one one c (0 : Z →L[ℝ] ℂ) c (0 : Z →L[ℝ] ℂ)
    (0 : Z →L[ℝ] Z) (1 / 2) where
  J₁_inj := Function.injective_id
  J₁_norm _ := le_rfl
  level₂ := level _ (by norm_num)
  J₂_map := ⟨fun _ => rfl, fun _ => rfl⟩
  constr₂ := constr
  c_comp₂ _ := rfl
  R_comp₂ _ := rfl
  diff2 n := ⟨0, le_rfl, 1, one_pos, fun u u' _ _ => by
    rw [it, it, map_sub (T ^ n), sub_self, map_zero, map_zero]; simp⟩
  diff1 := Eventually.of_forall fun n => ⟨‖T ^ n‖, norm_nonneg _, 1, one_pos, fun u u' _ _ => by
    rw [it, it, ← map_sub]
    exact ((T ^ n).le_opNorm _).trans (le_add_of_nonneg_left (by positivity))⟩

noncomputable def s : ℝ →L[ℝ] ℂ := (ContinuousLinearMap.id ℝ ℝ).smulRight I
noncomputable def A (g : ℝ) (u : ℂ) : ℂ := u + s g

lemma lip (p : Seminorm ℝ ℂ) : OpLip (fun _ : ℝ => LinearMap.id) p :=
  ⟨0, le_rfl, 1, one_pos, fun g g' _ _ w => by simp⟩

lemma T_A (g : ℝ) (u : ℂ) : T (A g u) = A (-g) (T u) := by
  apply Complex.ext <;> simp [A, s, T, add_comm]

lemma sym : AffineSym Φ c one one one one A (fun _ => LinearMap.id) s (-ContinuousLinearMap.id ℝ ℝ) where
  affine _ _ := rfl
  A_zero u := by simp [A]
  A_add g g' u := by simp only [A, map_add]; abel
  smooth := s.contDiff.contDiffAt
  lip := lip _
  lip₁ := lip _
  lip₂ := lip _
  conj n := ⟨1, one_pos, fun g u _ => by
    have key : ∀ g u, Φ^[n] (A g u) = A ((fun x : ℝ => -x)^[n] g) (Φ^[n] u) := by
      induction n with
      | zero => exact fun _ _ => rfl
      | succ n ih =>
        intro g u
        rw [Function.iterate_succ_apply, Function.iterate_succ_apply, Function.iterate_succ_apply,
          show Φ (A g u) = A (-g) (Φ u) from T_A g u]
        exact ih _ _
    exact key g u⟩
  A_c _ _ _ := rfl
  proper η hη := ⟨η / 2, by positivity, fun u g h1 h2 => by
    have a := norm_sub_le (A g u) u
    rw [show A g u - u = s g by simp [A], show ‖s g‖ = ‖g‖ by simp [s]] at a
    linarith⟩
  modes := by
    rw [ContinuousLinearMap.fderiv]
    intro g g' h
    simpa [s] using congrArg Complex.im h
  proj₁₂ _ := rfl

/-- No parameters. -/
def U (_ : Z) (z : ℝ) : ℂ := z

lemma data : Data T one one c (fderiv ℝ s 0) U (1 : ℝ) 1 (0 : Z →L[ℝ] ℂ) 2 1 1 where
  C_nonneg := zero_le_one
  ε_pos := one_pos
  mem _ _ _ _ := rfl
  size θ z _ _ := by simp [U]
  line ν _ θ θ' z h hθ _ _ _ := by
    have h0 : 0 ≤ ν := (norm_nonneg θ).trans hθ
    have e : U θ (z + h • (1 : ℝ)) - U θ' z - (h • (1 : ℂ) + (0 : Z →L[ℝ] ℂ) (θ - θ')) = 0 := by
      simp [U]
    rw [e, map_zero, norm_zero]; positivity
  indep h θ g B hb := by
    refine ⟨by_contra fun h0 => ?_, Subsingleton.elim _ _⟩
    have T8 : ∀ r : ℝ, T r = ((8 * r : ℝ) : ℂ) := fun r => by apply Complex.ext <;> simp [T]
    have pw : ∀ m : ℕ, (T ^ m) (h : ℂ) = ((8 ^ m * h : ℝ) : ℂ) := fun m => by
      induction m with
      | zero => simp
      | succ m ih =>
        rw [pow_succ']; show T ((T ^ m) (h : ℂ)) = _
        rw [ih, T8, pow_succ', mul_assoc]
    have low : ∀ m : ℕ, 8 ^ m * |h| ≤ B * 2 ^ m := fun m => by
      refine le_trans ?_ (hb m)
      have e : (T ^ m) (one (h • (1 : ℂ) + (0 : Z →L[ℝ] ℂ) θ)) = ((8 ^ m * h : ℝ) : ℂ) := by
        rw [← pw]; simp
      rw [e, ContinuousLinearMap.fderiv]
      refine le_trans (le_of_eq ?_) (Complex.abs_re_le_norm _)
      rw [Complex.sub_re, ofReal_re, show (s (g m)).re = 0 by simp [s], sub_zero, abs_mul,
        abs_of_pos (by positivity : (0 : ℝ) < 8 ^ m)]
    have big := (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 4)).eventually_gt_atTop
      (B / |h|)
    obtain ⟨m, hm⟩ := big.exists
    rw [div_lt_iff₀ (abs_pos.2 h0)] at hm
    have := low m
    rw [show (8 : ℝ) ^ m = 4 ^ m * 2 ^ m by rw [← mul_pow]; norm_num, mul_right_comm] at this
    exact absurd (le_of_mul_le_mul_right this (by positivity)) (not_le.2 hm)
  U_cont θ z θ₀ z₀ _ _ _ hz := by
    have e : ∀ j, ‖one (U (θ j) (z j) - U θ₀ z₀)‖ = ‖z j - z₀‖ := fun j => by
      show ‖(z j : ℂ) - z₀‖ = _
      rw [← ofReal_sub, Complex.norm_real]
    simp only [e]
    exact tendsto_iff_norm_sub_tendsto_zero.1 hz
  ball_closed u u₀ M hM h :=
    le_of_tendsto' (tendsto_iff_norm_sub_tendsto_zero.2 h).norm hM

theorem thin_example : ∃ ν₀ > 0, ∀ ν ≤ ν₀, ∃ K : Set ℝ, BadSet Φ A U ν ⊆ K ∧ IsClosed K ∧
    LineThin K 1 :=
  thin red second sym data (by norm_num) (by norm_num)

end Assemble.Example

#print axioms Assemble.Example.thin_example
