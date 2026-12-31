import Sobolev.Product

/-! # The `L²` pairing: self-adjoint multiplication, integration by parts, Leibniz rule

`H d E 0` is `L²`. These are the identities used in the energy inequality. -/

namespace Sobolev.H
open scoped ENNReal ComplexConjugate

variable {d : Type*} [Fintype d] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {s t r σ : ℝ}

noncomputable instance : InnerProductSpace ℂ (H d E s) := inferInstanceAs (InnerProductSpace ℂ (lp _ 2))

local notation "⟪" x ", " y "⟫" => inner ℂ x y

lemma raw_zero (u : H d E 0) (n : d → ℤ) : raw u n = coef u n := by rw [raw_eq]; simp

/-- Parseval's identity: the pairing of `H^0 = L²` in Fourier coefficients. -/
lemma hasSum_inner (u v : H d E 0) : HasSum (fun n => ⟪coef u n, coef v n⟫) ⟪u, v⟫ := by
  have := lp.hasSum_inner (𝕜 := ℂ) (G := fun _ : d → ℤ => E) u v
  refine this.congr_fun fun n => ?_
  rw [← raw_zero, ← raw_zero]; rfl

lemma inner_sing [DecidableEq d] (u : H d E 0) (n : d → ℤ) (e : E) : ⟪u, sing n e⟫ = ⟪coef u n, e⟫ := by
  refine (hasSum_inner u (sing n e)).unique ?_
  have := hasSum_ite_eq n ⟪coef u n, e⟫
  refine this.congr_fun fun m => ?_
  rw [coef_sing]
  split_ifs with h
  · rw [h]
  · rw [inner_zero_right]

/-- Multiplication `ℂ × E → E`. -/
noncomputable abbrev smulM (E : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] : ℂ →L[ℂ] E →L[ℂ] E :=
  ContinuousLinearMap.lsmul ℂ ℂ

/-- The function with coefficients `g` is real-valued. -/
def IsReal (g : H d ℂ s) : Prop := ∀ n, coef g (-n) = conj (coef g n)

variable [CompleteSpace E]

/-- The product of a scalar function `g ∈ H^σ` with `v ∈ H^t`. -/
noncomputable def sm (h : PA d σ t t) : H d ℂ σ →L[ℂ] H d E t →L[ℂ] H d E t := mul (smulM E) h

lemma coef_sm (h : PA d σ t t) (g : H d ℂ σ) (v : H d E t) (n : d → ℤ) :
    coef (sm h g v) n = ∑' m, coef g m • coef v (n - m) := coef_mul _ _ _ _ _

lemma sm_summable (h : PA d σ t t) (g : H d ℂ σ) (v : H d E t) (n : d → ℤ) :
    Summable fun m => coef g m • coef v (n - m) := mul_summable (smulM E) h g v n

lemma norm_sm_le (h : PA d σ t t) (g : H d ℂ σ) (v : H d E t) :
    ‖sm h g v‖ ≤ PC d σ t t * ‖g‖ * ‖v‖ := by
  refine (norm_mul_le (smulM E) h g v).trans ?_
  have h1 := ContinuousLinearMap.opNorm_lsmul_le (𝕜 := ℂ) (R := ℂ) (E := E)
  have h2 := PC_nonneg (d := d) (s₁ := σ) (s₂ := t) (s₀ := t)
  gcongr
  exact mul_le_of_le_one_right h2 h1

/-- The product does not depend on the level. -/
lemma emb_sm {t' : ℝ} (h : PA d σ t t) (h' : PA d σ t' t') (ht : t' ≤ t) (g : H d ℂ σ) (v : H d E t) :
    emb ht (sm h g v) = sm h' g (emb ht v) := by
  ext n; simp only [coef_emb, coef_sm]

/-- **Multiplication by a real function is symmetric on `L²`.** -/
theorem sm_symm (h : PA d σ 0 0) {g : H d ℂ σ} (hg : IsReal g) (p q : H d E 0) :
    ⟪sm h g p, q⟫ = ⟪p, sm h g q⟫ := by
  classical
  have h1 : ∀ n (e : E), ⟪sm h g p, sing n e⟫ = ⟪p, sm h g (sing n e)⟫ := fun n e => by
    rw [inner_sing, coef_sm]
    have hs := (sm_summable h g p n).hasSum
    have h2 : HasSum (fun m => ⟪coef g m • coef p (n - m), e⟫) ⟪∑' m, coef g m • coef p (n - m), e⟫ := by
      have := (hs.mapL (innerSL ℂ e)).map (starRingEnd ℂ) Complex.continuous_conj
      refine cast ?_ this
      simp only [Function.comp_def, innerSL_apply_apply, inner_conj_symm]
    refine h2.unique ?_
    have h3 := hasSum_inner p (sm h g (sing n e))
    rw [← (Equiv.subLeft n).hasSum_iff] at h3
    refine h3.congr_fun fun m => ?_
    have h4 : coef (sm h g (sing n e : H d E 0)) (n - m) = conj (coef g m) • e := by
      rw [coef_sm, tsum_eq_single (-m)]
      · rw [coef_sing, ite_eq_left (by abel), hg]
      · intro l hl
        rw [coef_sing, ite_eq_right, smul_zero]
        intro h5; exact hl (by rw [← sub_eq_zero] at h5 ⊢; rw [← neg_eq_zero, ← h5]; abel)
    show _ = ⟪coef p (n - m), coef (sm h g (sing n e : H d E 0)) (n - m)⟫
    rw [h4, inner_smul_left, inner_smul_right]
  have h2 := (hasSum_sing q).mapL (innerSL ℂ (sm h g p))
  have h3 := ((hasSum_sing q).mapL (sm h g)).mapL (innerSL ℂ p)
  refine h2.unique (h3.congr_fun fun n => ?_)
  simpa only [innerSL_apply_apply] using h1 n _

omit [CompleteSpace E] in
/-- Integration by parts. -/
theorem inner_D (i : d) (p q : H d E 1) :
    ⟪D i (zero_add (1 : ℝ)).le p, emb zero_le_one q⟫ = -⟪emb zero_le_one p, D i (zero_add (1 : ℝ)).le q⟫ := by
  refine (hasSum_inner _ _).unique ((hasSum_inner _ _).neg.congr_fun fun n => ?_)
  simp only [coef_D, coef_emb, inner_smul_left, inner_smul_right]
  have : conj (symD i n) = -symD i n := by
    simp only [symD, map_mul, Complex.conj_I, Complex.conj_ofReal, map_intCast, map_ofNat]; ring
  rw [this]; ring

/-- The Leibniz rule. -/
theorem D_sm {τ : ℝ} (i : d) (hσ : τ + 1 ≤ σ) (h1 : PA d σ 1 1) (h0 : PA d σ 0 0) (h : PA d τ 0 0)
    (g : H d ℂ σ) (v : H d E 1) :
    D i (zero_add (1 : ℝ)).le (sm h1 g v) = sm h (D i hσ g) (emb zero_le_one v)
      + sm h0 g (D i (zero_add (1 : ℝ)).le v) := by
  ext n
  rw [coef_D, coef_add, coef_sm, coef_sm, coef_sm, ← (sm_summable h _ _ n).tsum_add (sm_summable h0 _ _ n),
    ← (sm_summable h1 g v n).tsum_const_smul]
  refine tsum_congr fun m => ?_
  simp only [coef_D, coef_emb, smul_smul, ← add_smul]
  congr 1
  simp only [symD, Pi.sub_apply, Int.cast_sub]; ring

/-- The two top-order terms cancel up to `∂_i g`. -/
theorem cross {τ : ℝ} (i : d) (hσ : τ + 1 ≤ σ) (h1 : PA d σ 1 1) (h0 : PA d σ 0 0) (h : PA d τ 0 0)
    (g : H d ℂ σ) (q p : H d E 1) :
    ⟪sm h0 g (D i (zero_add (1 : ℝ)).le q), emb zero_le_one p⟫
      + ⟪sm h0 g (emb zero_le_one q), D i (zero_add (1 : ℝ)).le p⟫
      = -⟪sm h (D i hσ g) (emb zero_le_one q), emb zero_le_one p⟫ := by
  have e1 := inner_D i (sm h1 g q) p
  rw [D_sm i hσ h1 h0 h, inner_add_left, emb_sm h1 h0] at e1
  linear_combination e1

/-- Bound for the cross terms. -/
theorem cross_le {τ : ℝ} (i : d) (hσ : τ + 1 ≤ σ) (h1 : PA d σ 1 1) (h0 : PA d σ 0 0) (h : PA d τ 0 0)
    (g : H d ℂ σ) (q p : H d E 1) :
    (⟪sm h0 g (D i (zero_add (1 : ℝ)).le q), emb zero_le_one p⟫).re
      + (⟪sm h0 g (emb zero_le_one q), D i (zero_add (1 : ℝ)).le p⟫).re
      ≤ PC d τ 0 0 * (2 * Real.pi * ‖g‖) * ‖(emb zero_le_one q : H d E 0)‖
        * ‖(emb zero_le_one p : H d E 0)‖ := by
  rw [← Complex.add_re, cross i hσ h1 h0 h]
  refine (Complex.re_le_norm _).trans ?_
  rw [norm_neg]
  refine (norm_inner_le_norm _ _).trans ?_
  have h2 := norm_sm_le h (D i hσ g) (emb zero_le_one q : H d E 0)
  have h3 := norm_D_le i hσ g
  have h4 := PC_nonneg (d := d) (s₁ := τ) (s₂ := 0) (s₀ := 0)
  gcongr
  refine h2.trans ?_
  gcongr

end Sobolev.H
