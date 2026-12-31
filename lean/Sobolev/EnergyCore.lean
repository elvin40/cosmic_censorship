import Sobolev.Inner

/-! # The energy inequality for linear wave systems with variable coefficients

`∂_t u = v`, `∂_t v = ∑ (g_ij - b_i b_j) ∂_i ∂_j u + ∑ 2 b_i ∂_i v + Φ` on `[0, T] × (ℝ/ℤ)^d`.
The coefficients `g_ij = g_ji`, `b_i` are real and in `H^σ`, `σ > d/2 + 1`, with bounded time
derivatives; the form `∑ g_ij ξ_i ξ_j` is coercive. `Φ` contains lower-order terms and the source.
`deriv_le` is the energy identity without transport terms, `deriv_le2` with them.
The solution has one derivative more than the norm in the estimate, so no regularization is needed. -/

namespace Sobolev.H
open scoped ENNReal ComplexConjugate
open Set

variable {d : Type*} [Fintype d] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [CompleteSpace E] {s t r σ τ : ℝ}

local notation "⟪" x ", " y "⟫" => inner ℂ x y

/-- `H^1 ⊂ L²`. -/
noncomputable abbrev e0 : H d E 1 →L[ℂ] H d E 0 := emb zero_le_one
/-- `∂_i : H^1 → L²`. -/
noncomputable abbrev D0 (i : d) : H d E 1 →L[ℂ] H d E 0 := D i (zero_add (1 : ℝ)).le

/-- **The energy identity at a fixed time**, as an inequality. -/
theorem deriv_le (hσ : τ + 1 ≤ σ) (h1 : PA d σ 1 1) (h0 : PA d σ 0 0) (h : PA d τ 0 0) {M : ℝ}
    {g g' : d → d → H d ℂ σ} {β : d → H d ℂ σ} (hgr : ∀ i j, IsReal (g i j))
    (hgs : ∀ i j, g i j = g j i) (hβr : ∀ i, IsReal (β i)) (hg : ∀ i j, ‖g i j‖ ≤ M)
    (hg' : ∀ i j, ‖g' i j‖ ≤ M) (hβ : ∀ i, ‖β i‖ ≤ M) (p : H d E 1) (q : d → H d E 1) (z R p' : H d E 0)
    (hp' : p' = ∑ i, ∑ j, sm h0 (g i j) (D0 i (q j)) + ∑ i, sm h0 (β i) (D0 i p) + R) {S : ℝ}
    (hS : ‖e0 p‖ ^ 2 + ∑ i, ‖e0 (q i)‖ ^ 2 + ‖z‖ ^ 2 ≤ S) :
    2 * (⟪p', e0 p⟫).re + ∑ i, ∑ j, ((⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re
        + (⟪sm h0 (g i j) (D0 j p) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re)
        + 2 * (⟪z, e0 p⟫).re
      ≤ (2 * Fintype.card d ^ 2 * (PC d τ 0 0 * (2 * Real.pi * M))
          + Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * M))
          + Fintype.card d ^ 2 * (PC d σ 0 0 * M) + 2) * S + 2 * (‖R‖ * ‖e0 p‖) := by
  have hq0 : 0 ≤ ∑ i, ‖e0 (q i)‖ ^ 2 := Finset.sum_nonneg fun i _ => by positivity
  have hS0 : 0 ≤ S := le_trans (by positivity) hS
  have sp : ‖e0 p‖ ≤ √S := Real.le_sqrt_of_sq_le (by nlinarith [sq_nonneg ‖z‖])
  have sz : ‖z‖ ≤ √S := Real.le_sqrt_of_sq_le (by nlinarith [sq_nonneg ‖e0 p‖])
  have sq' : ∀ i, ‖e0 (q i)‖ ≤ √S := fun i => Real.le_sqrt_of_sq_le (by
    have := Finset.single_le_sum (f := fun i => ‖e0 (q i)‖ ^ 2) (fun _ _ => by positivity)
      (Finset.mem_univ i)
    nlinarith [sq_nonneg ‖e0 p‖, sq_nonneg ‖z‖])
  have ss : √S * √S = S := Real.mul_self_sqrt hS0
  have hP1 := PC_nonneg (d := d) (s₁ := τ) (s₂ := 0) (s₀ := 0)
  have hP0 := PC_nonneg (d := d) (s₁ := σ) (s₂ := 0) (s₀ := 0)
  have hpi := Real.pi_pos
  -- cross terms
  have c1 : ∀ i j, (⟪sm h0 (g i j) (D0 i (q j)), e0 p⟫).re + (⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re
      ≤ PC d τ 0 0 * (2 * Real.pi * M) * S := fun i j => by
    refine (cross_le i hσ h1 h0 h (g i j) (q j) p).trans ?_
    have hM : 0 ≤ M := (norm_nonneg _).trans (hg i j)
    rw [mul_assoc]
    refine mul_le_mul ?_ ((mul_le_mul (sq' j) sp (norm_nonneg _) (Real.sqrt_nonneg _)).trans ss.le)
      (by positivity) (by positivity)
    gcongr; exact hg i j
  have c2 : ∀ i, 2 * (⟪sm h0 (β i) (D0 i p), e0 p⟫).re ≤ PC d τ 0 0 * (2 * Real.pi * M) * S := fun i => by
    have h2 := cross_le i hσ h1 h0 h (β i) p p
    have h3 : (⟪sm h0 (β i) (e0 p), D0 i p⟫).re = (⟪sm h0 (β i) (D0 i p), e0 p⟫).re := by
      rw [sm_symm h0 (hβr i), ← inner_conj_symm, Complex.conj_re]
    have hM : 0 ≤ M := (norm_nonneg _).trans (hβ i)
    rw [show (⟪sm h0 (β i) (emb zero_le_one p), D i (zero_add (1 : ℝ)).le p⟫).re = _ from h3] at h2
    refine (le_of_eq (two_mul _)).trans (h2.trans ?_)
    rw [mul_assoc]
    refine mul_le_mul ?_ ((mul_le_mul sp sp (norm_nonneg _) (Real.sqrt_nonneg _)).trans ss.le)
      (by positivity) (by positivity)
    gcongr; exact hβ i
  have c3 : ∀ i j, (⟪sm h0 (g i j) (D0 j p), e0 (q i)⟫).re = (⟪sm h0 (g j i) (e0 (q i)), D0 j p⟫).re :=
    fun i j => by rw [sm_symm h0 (hgr i j), ← inner_conj_symm, Complex.conj_re, hgs i j]
  have c4 : ∀ i j, (⟪sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re ≤ PC d σ 0 0 * M * S := fun i j => by
    have hM : 0 ≤ M := (norm_nonneg _).trans (hg' i j)
    refine (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
    refine (mul_le_mul_of_nonneg_right (norm_sm_le h0 (g' i j) (e0 (q j))) (norm_nonneg _)).trans ?_
    rw [mul_assoc]
    refine mul_le_mul ?_ ((mul_le_mul (sq' j) (sq' i) (norm_nonneg _) (Real.sqrt_nonneg _)).trans ss.le)
      (by positivity) (by positivity)
    gcongr; exact hg' i j
  have c5 : (⟪z, e0 p⟫).re ≤ S := (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans
    ((mul_le_mul sz sp (norm_nonneg _) (Real.sqrt_nonneg _)).trans ss.le))
  have c6 : (⟪R, e0 p⟫).re ≤ ‖R‖ * ‖e0 p‖ := (Complex.re_le_norm _).trans (norm_inner_le_norm _ _)
  have s1 := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) =>
    Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => c1 i j
  have s2 := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => c2 i
  have s4 := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) =>
    Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => c4 i j
  have s3 : ∑ i, ∑ j, (⟪sm h0 (g i j) (D0 j p), e0 (q i)⟫).re
      = ∑ i, ∑ j, (⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re := by
    rw [Finset.sum_comm]; simp only [c3]
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Finset.sum_add_distrib,
    ← Finset.mul_sum] at s1 s2 s4
  rw [hp']
  simp only [inner_add_left, sum_inner, Complex.add_re, Complex.re_sum, Finset.sum_add_distrib]
  rw [s3]
  linarith

/-! ## Transport terms

Where `∂_t` is not time-like, the energy must use the unit normal of the slices. This gives terms
`∑ b_k ∂_k` (derivative along the shift) in the equation for `q_i`. -/

/-- The product of two scalar functions in the algebra `H^σ`. -/
noncomputable abbrev ml (hA : PA d σ σ σ) (g b : H d ℂ σ) : H d ℂ σ := sm (E := ℂ) hA g b

/-- `(g b) v = g (b v)` on `L²`. -/
lemma sm_ml (hA : PA d σ σ σ) (h0 : PA d σ 0 0) (g b : H d ℂ σ) (v : H d E 0) :
    sm h0 (ml hA g b) v = sm h0 g (sm h0 b v) := by
  classical
  have h1 : ∀ n (e : E), sm h0 (ml hA g b) (sing n e) = sm h0 g (sm h0 b (sing n e)) := fun n e => by
    have h2 : ∀ (c : H d ℂ σ) (m : d → ℤ), coef (sm h0 c (sing n e : H d E 0)) m = coef c (m - n) • e :=
      fun c m => by
        rw [coef_sm, tsum_eq_single (m - n), coef_sing, ite_eq_left (by abel)]
        intro l hl
        rw [coef_sing, ite_eq_right, smul_zero]
        intro h5; exact hl (by rw [← h5]; abel)
    ext m
    rw [h2, coef_sm, coef_sm]
    simp only [h2]
    have h3 := (sm_summable (E := ℂ) hA g b (m - n)).tsum_smul_const e
    rw [← h3]
    refine tsum_congr fun l => ?_
    rw [smul_smul, smul_eq_mul, sub_right_comm]
  have a1 := (hasSum_sing v).mapL (sm h0 (ml hA g b))
  have a2 := ((hasSum_sing v).mapL (sm h0 b)).mapL (sm h0 g)
  exact a1.unique (a2.congr_fun fun n => h1 n _)

lemma ml_comm (hA : PA d σ σ σ) (g b : H d ℂ σ) : ml hA g b = ml hA b g := by
  ext n
  rw [coef_sm, coef_sm, ← (Equiv.subLeft n).tsum_eq]
  refine tsum_congr fun m => ?_
  simp only [Equiv.subLeft_apply, sub_sub_cancel, smul_eq_mul, mul_comm]

/-- **The energy identity with transport terms**, as an inequality. -/
theorem deriv_le2 (hσ : τ + 1 ≤ σ) (h1 : PA d σ 1 1) (h0 : PA d σ 0 0) (h : PA d τ 0 0)
    (hA : PA d σ σ σ) {M K₁ K₂ : ℝ}
    {g g' : d → d → H d ℂ σ} {b : d → H d ℂ σ} (hgr : ∀ i j, IsReal (g i j))
    (hgs : ∀ i j, g i j = g j i) (hbr : ∀ i, IsReal (b i)) (hg : ∀ i j, ‖g i j‖ ≤ M)
    (hg' : ∀ i j, ‖g' i j‖ ≤ M) (hb : ∀ i, ‖b i‖ ≤ M) (hM : 0 ≤ M) (p : H d E 1) (q : d → H d E 1)
    (z R p' Z : H d E 0) (Q q' : d → H d E 0)
    (hp' : p' = ∑ i, ∑ j, sm h0 (g i j) (D0 i (q j)) + ∑ i, sm h0 (b i) (D0 i p) + R)
    (hq' : ∀ i, q' i = D0 i p + (∑ k, sm h0 (b k) (D0 k (q i)) + Q i)) {S : ℝ}
    (hS : ‖e0 p‖ ^ 2 + ∑ i, ‖e0 (q i)‖ ^ 2 + ‖z‖ ^ 2 ≤ S) (hQ : ∀ i, ‖Q i‖ ≤ K₁ * √S)
    (hZ : ‖Z‖ ≤ K₂ * √S) :
    2 * (⟪p', e0 p⟫).re + ∑ i, ∑ j, ((⟪sm h0 (g i j) (e0 (q j)), q' i⟫).re
        + (⟪sm h0 (g i j) (q' j) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re)
        + 2 * (⟪z, e0 p + Z⟫).re
      ≤ ((2 * Fintype.card d ^ 2 * (PC d τ 0 0 * (2 * Real.pi * M))
          + Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * M))
          + Fintype.card d ^ 2 * (PC d σ 0 0 * M) + 2)
          + Fintype.card d ^ 2 * (Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)))
            + 2 * (PC d σ 0 0 * M * K₁)) + 2 * K₂) * S + 2 * (‖R‖ * ‖e0 p‖) := by
  have base := deriv_le hσ h1 h0 h hgr hgs hbr hg hg' hb p q z R p' hp' hS
  have hq0 : 0 ≤ ∑ i, ‖e0 (q i)‖ ^ 2 := Finset.sum_nonneg fun i _ => by positivity
  have hS0 : 0 ≤ S := le_trans (by positivity) hS
  have sz : ‖z‖ ≤ √S := Real.le_sqrt_of_sq_le (by nlinarith [sq_nonneg ‖e0 p‖])
  have sq' : ∀ i, ‖e0 (q i)‖ ≤ √S := fun i => Real.le_sqrt_of_sq_le (by
    have := Finset.single_le_sum (f := fun i => ‖e0 (q i)‖ ^ 2) (fun _ _ => by positivity)
      (Finset.mem_univ i)
    nlinarith [sq_nonneg ‖e0 p‖, sq_nonneg ‖z‖])
  have ss : √S * √S = S := Real.mul_self_sqrt hS0
  have s0 : 0 ≤ √S := Real.sqrt_nonneg _
  have hP1 := PC_nonneg (d := d) (s₁ := τ) (s₂ := 0) (s₀ := 0)
  have hP0 := PC_nonneg (d := d) (s₁ := σ) (s₂ := 0) (s₀ := 0)
  have hPA := PC_nonneg (d := d) (s₁ := σ) (s₂ := σ) (s₀ := σ)
  have hpi := Real.pi_pos
  have c1 : ∀ i j k, (⟪sm h0 (g i j) (e0 (q j)), sm h0 (b k) (D0 k (q i))⟫).re
      + (⟪sm h0 (g i j) (sm h0 (b k) (D0 k (q j))), e0 (q i)⟫).re
      ≤ PC d τ 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)) * S := fun i j k => by
    have e1 : ⟪sm h0 (g i j) (e0 (q j)), sm h0 (b k) (D0 k (q i))⟫
        = ⟪sm h0 (ml hA (g i j) (b k)) (e0 (q j)), D0 k (q i)⟫ := by
      rw [ml_comm, sm_ml, sm_symm h0 (hbr k)]
    rw [e1, ← sm_ml hA, add_comm]
    refine (cross_le k hσ h1 h0 h _ (q j) (q i)).trans ?_
    rw [mul_assoc]
    refine mul_le_mul ?_ ((mul_le_mul (sq' j) (sq' i) (norm_nonneg _) s0).trans ss.le)
      (by positivity) (by positivity)
    have : ‖ml hA (g i j) (b k)‖ ≤ PC d σ σ σ * M * M := (norm_sm_le hA _ _).trans (by
      gcongr
      · exact hg i j
      · exact hb k)
    gcongr
  have nn : ∀ i j (v : H d E 0), ‖sm h0 (g i j) v‖ ≤ PC d σ 0 0 * M * ‖v‖ := fun i j v =>
    (norm_sm_le h0 _ _).trans (by gcongr; exact hg i j)
  have K1S : ∀ i, 0 ≤ K₁ * √S := fun i => (norm_nonneg _).trans (hQ i)
  have c2 : ∀ i j, (⟪sm h0 (g i j) (e0 (q j)), Q i⟫).re ≤ PC d σ 0 0 * M * K₁ * S := fun i j => by
    refine (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
    calc _ ≤ (PC d σ 0 0 * M * √S) * (K₁ * √S) := mul_le_mul ((nn i j _).trans (by gcongr; exact sq' j))
          (hQ i) (norm_nonneg _) (by positivity)
      _ = PC d σ 0 0 * M * K₁ * (√S * √S) := by ring
      _ = _ := by rw [ss]
  have c3 : ∀ i j, (⟪sm h0 (g i j) (Q j), e0 (q i)⟫).re ≤ PC d σ 0 0 * M * K₁ * S := fun i j => by
    refine (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
    calc _ ≤ (PC d σ 0 0 * M * (K₁ * √S)) * √S := mul_le_mul ((nn i j _).trans (by gcongr; exact hQ j))
          (sq' i) (norm_nonneg _) (mul_nonneg (by positivity) (K1S i))
      _ = PC d σ 0 0 * M * K₁ * (√S * √S) := by ring
      _ = _ := by rw [ss]
  have c4 : (⟪z, Z⟫).re ≤ K₂ * S := by
    refine (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
    calc _ ≤ √S * (K₂ * √S) := mul_le_mul sz hZ (norm_nonneg _) s0
      _ = K₂ * (√S * √S) := by ring
      _ = _ := by rw [ss]
  have c5 : ∀ i j, (⟪sm h0 (g i j) (e0 (q j)), q' i⟫).re
        + (⟪sm h0 (g i j) (q' j) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re
      ≤ ((⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re
        + (⟪sm h0 (g i j) (D0 j p) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re)
        + (Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)))
            + 2 * (PC d σ 0 0 * M * K₁)) * S := fun i j => by
    have s1 := Finset.sum_le_sum fun k (_ : k ∈ Finset.univ) => c1 i j k
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Finset.sum_add_distrib] at s1
    rw [hq' i, hq' j]
    simp only [map_add, map_sum, inner_add_left, inner_add_right, sum_inner, inner_sum, Complex.add_re,
      Complex.re_sum]
    linarith [c2 i j, c3 i j]
  have s5 := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) =>
    Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => c5 i j
  have e6 : ∑ i, ∑ j, (((⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re
        + (⟪sm h0 (g i j) (D0 j p) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re)
        + (Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)))
            + 2 * (PC d σ 0 0 * M * K₁)) * S)
      = ∑ i, ∑ j, ((⟪sm h0 (g i j) (e0 (q j)), D0 i p⟫).re
        + (⟪sm h0 (g i j) (D0 j p) + sm h0 (g' i j) (e0 (q j)), e0 (q i)⟫).re)
        + Fintype.card d ^ 2 * ((Fintype.card d * (PC d τ 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)))
            + 2 * (PC d σ 0 0 * M * K₁)) * S) := by
    simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]; ring
  rw [e6] at s5
  rw [inner_add_right, Complex.add_re]
  linarith

/-- Grönwall's inequality in the form used here. -/
lemma gronwall {f f' : ℝ → ℝ} {T K ε : ℝ} (hK : 1 ≤ K) (hε : 0 ≤ ε) (h0 : 0 ≤ f 0)
    (hf : ∀ t ∈ Icc 0 T, HasDerivWithinAt f (f' t) (Icc 0 T) t)
    (h : ∀ t ∈ Icc 0 T, f' t ≤ K * f t + ε) : ∀ t ∈ Icc 0 T, f t ≤ (f 0 + ε) * Real.exp (K * T) := by
  intro t ht
  have h1 := le_gronwallBound_of_liminf_deriv_right_le (f := f) (f' := f') (δ := f 0) (K := K) (ε := ε)
    (a := 0) (b := T) (fun x hx => (hf x hx).continuousWithinAt)
    (fun x hx r hr => ((hf x (Ico_subset_Icc_self hx)).mono_of_mem_nhdsWithin
      (Icc_mem_nhdsGE_of_mem hx)).liminf_right_slope_le hr) le_rfl
    (fun x hx => h x (Ico_subset_Icc_self hx)) t ht
  refine h1.trans ?_
  have hK0 : 0 < K := one_pos.trans_le hK
  rw [gronwallBound_of_K_ne_0 hK0.ne', sub_zero]
  have h2 : ε / K ≤ ε := div_le_self hε hK
  have h3 : Real.exp (K * t) ≤ Real.exp (K * T) := Real.exp_le_exp.2 (by nlinarith [ht.2])
  have h4 : 1 ≤ Real.exp (K * t) := Real.one_le_exp (mul_nonneg hK0.le ht.1)
  have h5 : ε / K * (Real.exp (K * t) - 1) ≤ ε * Real.exp (K * t) :=
    mul_le_mul h2 (by linarith) (by linarith) hε
  calc _ ≤ (f 0 + ε) * Real.exp (K * t) := by linarith
    _ ≤ _ := by gcongr

end Sobolev.H
