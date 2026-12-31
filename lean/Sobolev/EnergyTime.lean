import Sobolev.EnergyCore

/-! # The energy inequality on a time interval -/

namespace Sobolev.H
open scoped ENNReal ComplexConjugate
open Set

variable {d : Type*} [Fintype d] {E : Type*}

section Norms
variable [NormedAddCommGroup E] [NormedSpace ℂ E] {s t r : ℝ}

/-- The norm of `H^s` as a real series. -/
lemma hasSum_norm_sq (u : H d E s) : HasSum (fun n => (w n ^ s * ‖coef u n‖) ^ 2) (‖u‖ ^ 2) := by
  have h := lp.hasSum_norm (E := fun _ : d → ℤ => E) (p := 2) (by norm_num) u
  simp only [ENNReal.toReal_ofNat, Real.rpow_ofNat] at h
  refine h.congr_fun fun n => ?_
  show _ = ‖raw u n‖ ^ 2
  rw [raw_eq, norm_smul, Complex.norm_of_nonneg (Real.rpow_nonneg (w_pos n).le _)]

/-- `‖v‖_r = ‖Λ^r v‖`. -/
lemma norm_Lam_eq (v : H d E r) : ‖(Lam r (zero_add r).le v : H d E 0)‖ = ‖v‖ := by
  have h : ‖(Lam r (zero_add r).le v : H d E 0)‖ ^ 2 = ‖v‖ ^ 2 := by
    refine (hasSum_norm_sq _).unique ((hasSum_norm_sq v).congr_fun fun n => ?_)
    rw [coef_Lam, norm_smul, Complex.norm_of_nonneg (Real.rpow_nonneg (w_pos n).le _), Real.rpow_zero,
      one_mul]
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 h

/-- `‖u‖²_{r+1} ≤ ‖Λ^r u‖² + ∑ ‖Λ^r ∂_i u‖²`. -/
lemma norm_sq_le_grad (u : H d E (r + 1)) :
    ‖u‖ ^ 2 ≤ ‖(Lam r (by linarith) u : H d E 0)‖ ^ 2
      + ∑ i, ‖(Lam r (zero_add r).le (D i le_rfl u : H d E r) : H d E 0)‖ ^ 2 := by
  refine hasSum_le (fun n => ?_) (hasSum_norm_sq u)
    ((hasSum_norm_sq _).add (hasSum_sum fun i _ => hasSum_norm_sq _))
  have hr := Real.rpow_nonneg (w_pos n).le r
  simp only [coef_Lam, coef_D, norm_smul, Complex.norm_of_nonneg hr, Real.rpow_zero, one_mul, norm_symD]
  rw [Real.rpow_add_one (w_pos n).ne']
  have h1 : (w n ^ r * w n * ‖coef u n‖) ^ 2 = (w n ^ r * ‖coef u n‖) ^ 2
      + ∑ i, (w n ^ r * ‖coef u n‖) ^ 2 * (n i : ℝ) ^ 2 := by
    rw [← Finset.mul_sum, mul_right_comm, mul_pow _ (w n), w_sq]; ring
  rw [h1]
  gcongr with i
  have h2 : (w n ^ r * (2 * Real.pi * |(n i : ℝ)| * ‖coef u n‖)) ^ 2
      = (w n ^ r * ‖coef u n‖) ^ 2 * (n i : ℝ) ^ 2 * (2 * Real.pi) ^ 2 := by
    rw [← sq_abs (n i : ℝ)]; ring
  rw [h2]
  exact le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by linarith [Real.pi_gt_three]))

end Norms

variable [NormedAddCommGroup E] [InnerProductSpace ℂ E] {s t r σ κ : ℝ}

local notation "⟪" x ", " y "⟫" => inner ℂ x y

section Deriv
variable {X Y : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [NormedAddCommGroup Y] [NormedSpace ℂ Y]

lemma clm_deriv (A : X →L[ℂ] Y) {f : ℝ → X} {f' : X} {I : Set ℝ} {x : ℝ}
    (h : HasDerivWithinAt f f' I x) : HasDerivWithinAt (fun y => A (f y)) (A f') I x :=
  (A.restrictScalars ℝ).hasFDerivAt.comp_hasDerivWithinAt x h

omit [Fintype d] in
lemma re_inner_deriv {f g : ℝ → H d E s} {f' g' : H d E s} {I : Set ℝ} {x : ℝ}
    (hf : HasDerivWithinAt f f' I x) (hg : HasDerivWithinAt g g' I x) :
    HasDerivWithinAt (fun y => (⟪f y, g y⟫).re) ((⟪f x, g'⟫).re + (⟪f', g x⟫).re) I x :=
  (Complex.reCLM.hasFDerivAt.comp_hasDerivWithinAt x (hf.inner ℂ hg)).congr_deriv (Complex.add_re _ _)
end Deriv

variable [CompleteSpace E]

lemma CA.pos (h : CA d σ r) : 1 ≤ σ := h.one_le.trans h.le
lemma CA.pa (h : CA d σ r) (ht : 0 ≤ t) (hts : t ≤ σ) : PA d σ t t :=
  ⟨ht, hts, le_rfl, by linarith [h.gt]⟩
lemma CA.pa0 (h : CA d σ r) : PA d σ 0 0 := h.pa le_rfl (zero_le_one.trans h.pos)
lemma CA.pa' (h : CA d σ r) : PA d (σ - 1) 0 0 :=
  ⟨le_rfl, by linarith [h.pos], le_rfl, by linarith [h.gt]⟩

/-- `Λ^r(g ∂_i w) = g ∂_i Λ^r w + [Λ^r, g]∂_i w`. -/
lemma Lam_sm_D (h : CA d σ r) (hκ : r ≤ κ) (hκσ : κ ≤ σ) (i : d) (g : H d ℂ σ) (x : H d E (κ + 1)) :
    Lam r (by linarith) (sm (h.pa (by linarith [h.one_le]) hκσ) g (D i le_rfl x))
      = sm h.pa0 g (D0 i (Lam r (by linarith) x)) + comm (smulM E) h i g (emb (by linarith) x) := by
  rw [sm, Lam_mul_D (smulM E) h i le_rfl (by linarith) _ h.pa0]
  congr 2
  ext n
  rw [coef_D, coef_Lam, coef_Lam, coef_D, smul_comm]

/-- The constant of the commutator estimate. -/
noncomputable def CC (d E : Type*) [Fintype d] [NormedAddCommGroup E] [NormedSpace ℂ E] (σ r : ℝ) : ℝ :=
  2 * (4 * Real.pi * r * (2 ^ (r - 1) + 1)) * ‖smulM E‖ * SS d (σ - 1)

lemma CA.alg (h : CA d σ r) : PA d σ σ σ := h.pa (zero_le_one.trans h.pos) le_rfl

omit [CompleteSpace E] in
/-- `∂_i ∂_j = ∂_j ∂_i`, in the form used for `q_i = Λ^r ∂_i u`. -/
lemma curl {κ : ℝ} (i j : d) (hr : 1 + r ≤ κ + 1) (u : H d E (κ + 2)) :
    D0 i (Lam r hr (D j (by linarith) u : H d E (κ + 1)))
      = D0 j (Lam r hr (D i (by linarith) u : H d E (κ + 1))) := by
  ext n
  rw [coef_D, coef_Lam, coef_D, coef_D, coef_Lam, coef_D, smul_smul, smul_smul, smul_smul, smul_smul]
  congr 1; ring

set_option maxHeartbeats 3200000 in
/-- **Energy inequality.** Let `u ∈ H^{κ+2}`, `v ∈ H^{κ+1}` solve on `[0, T]`
`∂_t u = v`, `(∂_t - ∑ b_i ∂_i)² u = ∑ h_ij ∂_i ∂_j u + Φ` up to lower order, that is
`∂_t v = ∑ (h_ij - b_i b_j) ∂_i ∂_j u + ∑ 2 b_i ∂_i v + Φ`, and `1 ≤ r ≤ κ ≤ σ`, `σ > d/2 + 1`.
`b` is the shift, and `h_ij` is `(lapse)²` times the inverse spatial metric. Only `h` is assumed
coercive, so the slices are space-like but `∂_t` need not be time-like.
Then `‖u‖²_{r+1} + ‖v‖²_r ≤ C (initial value + m²)`, and `C` depends on the bounds only. -/
theorem energy_ineq (hC : CA d σ r) (hκ : r ≤ κ) (hκσ : κ ≤ σ) {T c M L : ℝ} (hT : 0 ≤ T)
    (hc : 0 < c) (hM : 0 ≤ M) (hL : 0 ≤ L) :
    ∃ C ≥ 0, ∀ (g g' : d → d → ℝ → H d ℂ σ) (b b' : d → ℝ → H d ℂ σ) (u : ℝ → H d E (κ + 2))
      (v : ℝ → H d E (κ + 1)) (Φ : ℝ → H d E κ) (m : ℝ), 0 ≤ m →
      (∀ t ∈ Icc 0 T, ∀ i j, IsReal (g i j t) ∧ g i j t = g j i t ∧ ‖g i j t‖ ≤ M ∧ ‖g' i j t‖ ≤ M ∧
        HasDerivWithinAt (g i j) (g' i j t) (Icc 0 T) t) →
      (∀ t ∈ Icc 0 T, ∀ i, IsReal (b i t) ∧ ‖b i t‖ ≤ M ∧ ‖b' i t‖ ≤ M ∧
        HasDerivWithinAt (b i) (b' i t) (Icc 0 T) t) →
      (∀ t ∈ Icc 0 T, ∀ q : d → H d E 0,
        c * ∑ i, ‖q i‖ ^ 2 ≤ ∑ i, ∑ j, (⟪sm hC.pa0 (g i j t) (q j), q i⟫).re) →
      (∀ t ∈ Icc 0 T, HasDerivWithinAt (fun x => (emb (by linarith) (u x) : H d E (κ + 1))) (v t)
        (Icc 0 T) t) →
      (∀ t ∈ Icc 0 T, HasDerivWithinAt (fun x => (emb (by linarith) (v x) : H d E κ))
        (∑ i, ∑ j, sm (hC.pa (by linarith [hC.one_le]) hκσ) (g i j t - ml hC.alg (b i t) (b j t))
            (D i le_rfl (D j (by linarith) (u t) : H d E (κ + 1)))
          + ∑ i, sm (hC.pa (by linarith [hC.one_le]) hκσ) (b i t + b i t) (D i le_rfl (v t)) + Φ t)
        (Icc 0 T) t) →
      (∀ t ∈ Icc 0 T, ‖(emb hκ (Φ t) : H d E r)‖ ≤ L * (‖(emb (by linarith) (u t) : H d E (r + 1))‖
        + ‖(emb (by linarith) (v t) : H d E r)‖) + m) →
      ∀ t ∈ Icc 0 T, ‖(emb (by linarith) (u t) : H d E (r + 1))‖ ^ 2
          + ‖(emb (by linarith) (v t) : H d E r)‖ ^ 2
        ≤ C * (‖(emb (by linarith) (u 0) : H d E (r + 1))‖ ^ 2
          + ‖(emb (by linarith) (v 0) : H d E r)‖ ^ 2 + m ^ 2) := by
  have hr := hC.one_le
  have hpi := Real.pi_pos
  have h1 : PA d σ 1 1 := hC.pa zero_le_one hC.pos
  have hP0 := PC_nonneg (d := d) (s₁ := σ) (s₂ := 0) (s₀ := 0)
  have hP1 := PC_nonneg (d := d) (s₁ := σ - 1) (s₂ := 0) (s₀ := 0)
  have hPA := PC_nonneg (d := d) (s₁ := σ) (s₂ := σ) (s₀ := σ)
  have hσ1 : σ - 1 + 1 ≤ σ := by linarith
  have hCC : 0 ≤ CC d E σ r := by
    have := SS_nonneg (d := d) (ρ := σ - 1)
    have := ker_comm hC
    rw [CC]; positivity
  set N : ℝ := (Fintype.card d : ℝ) with hN
  have hN0 : 0 ≤ N := by positivity
  -- `B0`: norm of multiplication by `b` on `L²`; `B1`: by `∂b`; `Mg`, `KY`, `KN`, `KS`: see below
  set B0 := PC d σ 0 0 * M with hB0
  have hB00 : 0 ≤ B0 := by positivity
  set B1 := PC d (σ - 1) 0 0 * (2 * Real.pi * M) with hB1
  have hB10 : 0 ≤ B1 := by positivity
  set Mg := M + PC d σ σ σ * M * M with hMg
  have hMg0 : 0 ≤ Mg := by positivity
  set KY := 1 + N * B0 with hKY
  have hKY0 : 0 ≤ KY := by positivity
  set KN := 1 + KY ^ 2 with hKN
  set KR := N * (N * (CC d E σ r * Mg * (2 * Real.pi))) + N * (CC d E σ r * (M + M) * KY) + L * (1 + KY)
    + N * (N * (B0 * B1)) + N * B0 with hKR
  have hKR0 : 0 ≤ KR := by positivity
  set K1 := ((2 * N ^ 2 * (PC d (σ - 1) 0 0 * (2 * Real.pi * M))
          + N * (PC d (σ - 1) 0 0 * (2 * Real.pi * M))
          + N ^ 2 * (PC d σ 0 0 * M) + 2)
          + N ^ 2 * (N * (PC d (σ - 1) 0 0 * (2 * Real.pi * (PC d σ σ σ * M * M)))
            + 2 * (PC d σ 0 0 * M * (N * B1))) + 2 * (N * B0)) + (2 * KR + 1) with hK1
  have hK10 : 0 ≤ K1 := by positivity
  set c0 := min 1 c with hc0
  have hc0' : 0 < c0 := lt_min one_pos hc
  set KE := 1 + N ^ 2 * (PC d σ 0 0 * M) with hKE
  set KS := 2 + N * (2 * Real.pi) ^ 2 + 2 * (N * (B0 * (2 * Real.pi))) ^ 2 with hKS
  set X := Real.exp ((K1 / c0 + 1) * T) with hX
  have hX0 : 0 < X := Real.exp_pos _
  refine ⟨KN * ((KE * KS + 1) * X / c0), by positivity, ?_⟩
  intro g g' b b' u v Φ m hm hg hb hco hu hv hΦ
  -- the unknowns after `Λ^r`; `P` is the derivative along the unit normal, up to the lapse
  let p : ℝ → H d E 1 := fun t => Lam r (by linarith) (v t)
  let q : d → ℝ → H d E 1 := fun i t => Lam r (by linarith) (D i (by linarith) (u t) : H d E (κ + 1))
  let z : ℝ → H d E 0 := fun t => Lam r (by linarith) (u t)
  let P : ℝ → H d E 1 := fun t => p t - ∑ k, sm h1 (b k t) (q k t)
  let x : ℝ → ℝ := fun t => ‖(emb (by linarith) (u t) : H d E (r + 1))‖
  let y : ℝ → ℝ := fun t => ‖(emb (by linarith) (v t) : H d E r)‖
  let S : ℝ → ℝ := fun t => ‖e0 (P t)‖ ^ 2 + ∑ i, ‖e0 (q i t)‖ ^ 2 + ‖z t‖ ^ 2
  have hx0 : ∀ t, 0 ≤ x t := fun t => norm_nonneg _
  have hy0 : ∀ t, 0 ≤ y t := fun t => norm_nonneg _
  have hSum : ∀ t, 0 ≤ ∑ i, ‖e0 (q i t)‖ ^ 2 := fun t => Finset.sum_nonneg fun i _ => by positivity
  have hS0 : ∀ t, 0 ≤ S t := fun t => by have := hSum t; simp only [S]; positivity
  have ez : ∀ t, z t = Lam r (by linarith) (emb (by linarith) (u t) : H d E (r + 1)) := fun t => by
    ext n; simp [z]
  have eq0 : ∀ i t, e0 (q i t) = Lam r (zero_add r).le
      (D i le_rfl (emb (by linarith) (u t) : H d E (r + 1)) : H d E r) := fun i t => by
    ext n; simp [q]
  have ep : ∀ t, e0 (p t) = Lam r (zero_add r).le (emb (by linarith) (v t) : H d E r) := fun t => by
    ext n; simp [p]
  have eP : ∀ t, e0 (P t) = e0 (p t) - ∑ k, sm hC.pa0 (b k t) (e0 (q k t)) := fun t => by
    simp only [P, map_sub, map_sum]
    congr 1
    exact Finset.sum_congr rfl fun k _ => emb_sm h1 hC.pa0 _ _ _
  have np : ∀ t, ‖e0 (p t)‖ = y t := fun t => by rw [ep, norm_Lam_eq]
  have nz : ∀ t, ‖z t‖ ≤ x t := fun t => by rw [ez]; exact norm_Lam_le _ _
  have nq : ∀ i t, ‖e0 (q i t)‖ ≤ 2 * Real.pi * x t := fun i t => by
    rw [eq0, norm_Lam_eq]; exact norm_D_le _ _ _
  have qS : ∀ i t, ‖e0 (q i t)‖ ≤ √(S t) := fun i t => Real.le_sqrt_of_sq_le (by
    have := Finset.single_le_sum (f := fun i => ‖e0 (q i t)‖ ^ 2) (fun _ _ => by positivity)
      (Finset.mem_univ i)
    simp only [S]; nlinarith [sq_nonneg ‖e0 (P t)‖, sq_nonneg ‖z t‖])
  have pS : ∀ t, ‖e0 (P t)‖ ≤ √(S t) := fun t => Real.le_sqrt_of_sq_le (by
    simp only [S]; nlinarith [hSum t, sq_nonneg ‖z t‖])
  have nb : ∀ t ∈ Icc 0 T, ∀ k (w : H d E 0), ‖sm hC.pa0 (b k t) w‖ ≤ B0 * ‖w‖ := fun t ht k w =>
    (norm_sm_le hC.pa0 _ _).trans (by rw [hB0]; gcongr; exact (hb t ht k).2.1)
  have nbs : ∀ t ∈ Icc 0 T, ∀ a : ℝ, (∀ k, ‖e0 (q k t)‖ ≤ a) →
      ‖∑ k, sm hC.pa0 (b k t) (e0 (q k t))‖ ≤ N * (B0 * a) := fun t ht a ha => by
    have := norm_sum_le_of_le Finset.univ fun k _ =>
      (nb t ht k (e0 (q k t))).trans (mul_le_mul_of_nonneg_left (ha k) hB00)
    simpa only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] using this
  have xS : ∀ t, x t ^ 2 ≤ S t := fun t => by
    have := norm_sq_le_grad (emb (by linarith) (u t) : H d E (r + 1))
    simp only [S, ez, eq0]
    simp only [x]
    linarith [sq_nonneg ‖e0 (P t)‖]
  have xS' : ∀ t, x t ≤ √(S t) := fun t => Real.le_sqrt_of_sq_le (xS t)
  have yS : ∀ t ∈ Icc 0 T, y t ≤ KY * √(S t) := fun t ht => by
    have h2 := nbs t ht _ (fun k => qS k t)
    have h3 : e0 (p t) = e0 (P t) + ∑ k, sm hC.pa0 (b k t) (e0 (q k t)) := by rw [eP]; abel
    rw [← np, h3]
    refine (norm_add_le _ _).trans ((add_le_add (pS t) h2).trans (le_of_eq ?_))
    rw [hKY]; ring
  have hS1 : ∀ t ∈ Icc 0 T, x t ^ 2 + y t ^ 2 ≤ KN * S t := fun t ht => by
    have h2 := pow_le_pow_left₀ (hy0 t) (yS t ht) 2
    rw [mul_pow, Real.sq_sqrt (hS0 t)] at h2
    rw [hKN]; linarith [xS t]
  have hS2 : ∀ t ∈ Icc 0 T, S t ≤ KS * (x t ^ 2 + y t ^ 2) := fun t ht => by
    have h2 : ∑ i, ‖e0 (q i t)‖ ^ 2 ≤ N * ((2 * Real.pi) ^ 2 * x t ^ 2) := by
      refine (Finset.sum_le_sum fun i _ => pow_le_pow_left₀ (norm_nonneg _) (nq i t) 2).trans ?_
      rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_pow]
    have h3 : ‖z t‖ ^ 2 ≤ x t ^ 2 := pow_le_pow_left₀ (norm_nonneg _) (nz t) 2
    have h4 : 0 ≤ N * (2 * Real.pi) ^ 2 * y t ^ 2 := by positivity
    have h5 : ‖e0 (P t)‖ ≤ y t + N * (B0 * (2 * Real.pi)) * x t := by
      rw [eP]
      refine (norm_sub_le _ _).trans (add_le_add (np t).le ?_)
      exact (nbs t ht _ (fun k => nq k t)).trans (le_of_eq (by ring))
    set A := N * (B0 * (2 * Real.pi)) with hAdef
    have hA0 : 0 ≤ A := by positivity
    have h6 : ‖e0 (P t)‖ ^ 2 ≤ 2 * y t ^ 2 + 2 * A ^ 2 * x t ^ 2 := by
      refine (pow_le_pow_left₀ (norm_nonneg _) h5 2).trans ?_
      nlinarith [sq_nonneg (y t - A * x t)]
    have h7 : 0 ≤ 2 * A ^ 2 * y t ^ 2 := by positivity
    simp only [S, hKS]
    nlinarith [sq_nonneg (x t), sq_nonneg (y t)]
  -- the energy
  let En : ℝ → ℝ := fun t => (⟪e0 (P t), e0 (P t)⟫).re
    + ∑ i, ∑ j, (⟪sm hC.pa0 (g i j t) (e0 (q j t)), e0 (q i t)⟫).re + (⟪z t, z t⟫).re
  have hself : ∀ a : H d E 0, (⟪a, a⟫).re = ‖a‖ ^ 2 := fun a => (norm_sq_eq_re_inner (𝕜 := ℂ) a).symm
  have hE1 : ∀ t ∈ Icc 0 T, c0 * S t ≤ En t := fun t ht => by
    have h2 := hco t ht fun i => e0 (q i t)
    have h3 : c0 ≤ 1 := min_le_left _ _
    have h4 : c0 ≤ c := min_le_right _ _
    simp only [En, S, hself]
    nlinarith [sq_nonneg ‖e0 (P t)‖, sq_nonneg ‖z t‖, mul_le_mul_of_nonneg_right h4 (hSum t),
      mul_le_mul_of_nonneg_right h3 (sq_nonneg ‖e0 (P t)‖),
      mul_le_mul_of_nonneg_right h3 (sq_nonneg ‖z t‖)]
  have hE2 : ∀ t ∈ Icc 0 T, En t ≤ KE * S t := fun t ht => by
    have ss := Real.mul_self_sqrt (hS0 t)
    have h2 : ∑ i, ∑ j, (⟪sm hC.pa0 (g i j t) (e0 (q j t)), e0 (q i t)⟫).re
        ≤ ∑ _i : d, ∑ _j : d, PC d σ 0 0 * M * S t := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
      refine (Complex.re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
      refine (mul_le_mul_of_nonneg_right (norm_sm_le hC.pa0 (g i j t) (e0 (q j t))) (norm_nonneg _)).trans ?_
      rw [mul_assoc]
      refine mul_le_mul ?_ ((mul_le_mul (qS j t) (qS i t) (norm_nonneg _) (Real.sqrt_nonneg _)).trans ss.le)
        (by positivity) (by positivity)
      gcongr; exact (hg t ht i j).2.2.1
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h2
    have h6 : ‖e0 (P t)‖ ^ 2 + ‖z t‖ ^ 2 ≤ S t := by simp only [S]; linarith [hSum t]
    simp only [En, hself, hKE]
    linarith
  -- the derivatives
  let R : ℝ → H d E 0 := fun t =>
    ∑ i, ∑ j, comm (smulM E) hC i (g i j t - ml hC.alg (b i t) (b j t))
        (emb (by linarith) (D j (by linarith) (u t) : H d E (κ + 1)))
      + ∑ i, comm (smulM E) hC i (b i t + b i t) (emb (by linarith) (v t)) + Lam r (by linarith) (Φ t)
      + ∑ i, ∑ k, sm hC.pa0 (b i t) (sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t)))
      - ∑ k, sm hC.pa0 (b' k t) (e0 (q k t))
  let P' : ℝ → H d E 0 := fun t => ∑ i, ∑ j, sm hC.pa0 (g i j t) (D0 i (q j t))
    + ∑ i, sm hC.pa0 (b i t) (D0 i (P t)) + R t
  let Q : d → ℝ → H d E 0 := fun i t => ∑ k, sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t))
  let q' : d → ℝ → H d E 0 := fun i t =>
    D0 i (P t) + (∑ k, sm hC.pa0 (b k t) (D0 k (q i t)) + Q i t)
  let Z : ℝ → H d E 0 := fun t => ∑ k, sm hC.pa0 (b k t) (e0 (q k t))
  have hcurl : ∀ i k t, D0 i (q k t) = D0 k (q i t) := fun i k t => curl i k (by linarith) (u t)
  have Dp : ∀ i t, D0 i (p t) = D0 i (P t) + ∑ k, sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t))
      + ∑ k, sm hC.pa0 (b k t) (D0 i (q k t)) := fun i t => by
    have h2 : p t = P t + ∑ k, sm h1 (b k t) (q k t) := by simp only [P]; abel
    have h3 : ∀ k, D0 i (sm h1 (b k t) (q k t)) = sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t))
      + sm hC.pa0 (b k t) (D0 i (q k t)) := fun k => D_sm i hσ1 h1 hC.pa0 hC.pa' _ _
    rw [h2, map_add, map_sum]
    simp only [h3, Finset.sum_add_distrib]
    abel
  have dq : ∀ i, ∀ t ∈ Icc 0 T, HasDerivWithinAt (fun t => e0 (q i t)) (q' i t) (Icc 0 T) t :=
    fun i t ht => by
    have h2 := clm_deriv ((Lam r (by linarith) : H d E κ →L[ℂ] H d E 0).comp (D i le_rfl)) (hu t ht)
    refine (h2.congr_deriv ?_).congr (fun x _ => ?_) ?_
    · have h3 : ((Lam r (by linarith) : H d E κ →L[ℂ] H d E 0).comp (D i le_rfl)) (v t) = D0 i (p t) := by
        ext n
        show coef (Lam r (by linarith) (D i le_rfl (v t) : H d E κ) : H d E 0) n
          = coef (D i (zero_add (1 : ℝ)).le (Lam r (by linarith) (v t) : H d E 1)) n
        rw [coef_D, coef_Lam, coef_Lam, coef_D, smul_comm]
      rw [h3, Dp]
      simp only [q', Q, hcurl i]
      abel
    · ext n; simp [q]
    · ext n; simp [q]
  have dp : ∀ t ∈ Icc 0 T, HasDerivWithinAt (fun t => e0 (P t)) (P' t) (Icc 0 T) t := fun t ht => by
    have h2 := clm_deriv (Lam r (by linarith) : H d E κ →L[ℂ] H d E 0) (hv t ht)
    have h3 : HasDerivWithinAt (fun t => ∑ k, sm hC.pa0 (b k t) (e0 (q k t)))
        (∑ k, (sm hC.pa0 (b k t) (q' k t) + sm hC.pa0 (b' k t) (e0 (q k t)))) (Icc 0 T) t :=
      HasDerivWithinAt.fun_sum fun k _ =>
        ((sm hC.pa0 : H d ℂ σ →L[ℂ] H d E 0 →L[ℂ] H d E 0).bilinearRestrictScalars ℝ
          ℝ).hasDerivWithinAt_of_bilinear (hb t ht k).2.2.2 (dq k t ht)
    refine ((h2.sub h3).congr_deriv ?_).congr (fun x _ => ?_) ?_
    · have e1 : ∀ i j, sm hC.pa0 (g i j t - ml hC.alg (b i t) (b j t)) (D0 i (q j t))
          = sm hC.pa0 (g i j t) (D0 i (q j t))
            - sm hC.pa0 (b i t) (sm hC.pa0 (b j t) (D0 i (q j t))) := fun i j => by
        rw [map_sub, _root_.sub_apply, sm_ml]
      have e2 : ∀ i, sm hC.pa0 (b i t + b i t) (D0 i (p t))
          = sm hC.pa0 (b i t) (D0 i (p t)) + sm hC.pa0 (b i t) (D0 i (p t)) := fun i => by
        rw [map_add, _root_.add_apply]
      have e3 : ∀ k, q' k t = D0 k (p t) := fun k => by
        rw [Dp]; simp only [q', Q, hcurl k]; abel
      have e4 : ∀ i, sm hC.pa0 (b i t) (D0 i (p t)) = sm hC.pa0 (b i t) (D0 i (P t))
          + ∑ k, sm hC.pa0 (b i t) (sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t)))
          + ∑ k, sm hC.pa0 (b i t) (sm hC.pa0 (b k t) (D0 i (q k t))) := fun i => by
        rw [Dp]; simp only [map_add, map_sum]
      have e5 : Lam r (by linarith) (∑ i, ∑ j, sm (hC.pa (by linarith [hC.one_le]) hκσ)
            (g i j t - ml hC.alg (b i t) (b j t)) (D i le_rfl (D j (by linarith) (u t) : H d E (κ + 1)))
          + ∑ i, sm (hC.pa (by linarith [hC.one_le]) hκσ) (b i t + b i t) (D i le_rfl (v t)) + Φ t)
          = ∑ i, ∑ j, sm hC.pa0 (g i j t - ml hC.alg (b i t) (b j t)) (D0 i (q j t))
            + ∑ i, ∑ j, comm (smulM E) hC i (g i j t - ml hC.alg (b i t) (b j t))
              (emb (by linarith) (D j (by linarith) (u t) : H d E (κ + 1)))
            + (∑ i, sm hC.pa0 (b i t + b i t) (D0 i (p t))
              + ∑ i, comm (smulM E) hC i (b i t + b i t) (emb (by linarith) (v t)))
            + Lam r (by linarith) (Φ t) := by
        simp only [map_add (Lam r _), map_sum (Lam r _), Lam_sm_D hC hκ hκσ, Finset.sum_add_distrib, p, q]
      rw [e5]
      simp only [e1, e2, e3, Finset.sum_add_distrib, Finset.sum_sub_distrib, P', R]
      rw [Finset.sum_congr rfl fun i _ => e4 i]
      simp only [Finset.sum_add_distrib]
      abel
    · rw [eP]; congr 1; ext n; simp [p]
    · rw [eP]; congr 1; ext n; simp [p]
  have dz : ∀ t ∈ Icc 0 T, HasDerivWithinAt z (e0 (P t) + Z t) (Icc 0 T) t := fun t ht => by
    have h2 := clm_deriv (Lam r (by linarith) : H d E (κ + 1) →L[ℂ] H d E 0) (hu t ht)
    refine (h2.congr_deriv ?_).congr (fun x _ => ?_) ?_
    · rw [eP]; simp only [Z, sub_add_cancel]; ext n; simp [p]
    · ext n; simp [z]
    · ext n; simp [z]
  let En' : ℝ → ℝ := fun t => 2 * (⟪P' t, e0 (P t)⟫).re
    + ∑ i, ∑ j, ((⟪sm hC.pa0 (g i j t) (e0 (q j t)), q' i t⟫).re
        + (⟪sm hC.pa0 (g i j t) (q' j t) + sm hC.pa0 (g' i j t) (e0 (q j t)), e0 (q i t)⟫).re)
    + 2 * (⟪z t, e0 (P t) + Z t⟫).re
  have hswap : ∀ a b : H d E 0, (⟪a, b⟫).re = (⟪b, a⟫).re := fun a b => by
    rw [← inner_conj_symm, Complex.conj_re]
  have dE : ∀ t ∈ Icc 0 T, HasDerivWithinAt En (En' t) (Icc 0 T) t := fun t ht => by
    have h2 := re_inner_deriv (dp t ht) (dp t ht)
    have h3 := re_inner_deriv (dz t ht) (dz t ht)
    have h4 : HasDerivWithinAt (fun t => ∑ i, ∑ j, (⟪sm hC.pa0 (g i j t) (e0 (q j t)), e0 (q i t)⟫).re)
        (∑ i, ∑ j, ((⟪sm hC.pa0 (g i j t) (e0 (q j t)), q' i t⟫).re
        + (⟪sm hC.pa0 (g i j t) (q' j t) + sm hC.pa0 (g' i j t) (e0 (q j t)), e0 (q i t)⟫).re))
        (Icc 0 T) t := by
      refine HasDerivWithinAt.fun_sum fun i _ => HasDerivWithinAt.fun_sum fun j _ => ?_
      have h5 := ((sm hC.pa0 : H d ℂ σ →L[ℂ] H d E 0 →L[ℂ] H d E 0).bilinearRestrictScalars ℝ
        ℝ).hasDerivWithinAt_of_bilinear (hg t ht i j).2.2.2.2 (dq j t ht)
      exact re_inner_deriv h5 (dq i t ht)
    refine ((h2.add h4).add h3).congr_deriv ?_
    simp only [En']
    rw [hswap (e0 (P t)) (P' t), hswap (e0 (P t) + Z t) (z t)]
    ring
  -- bounds of the lower-order terms
  have nD : ∀ t ∈ Icc 0 T, ∀ i k, ‖sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t))‖ ≤ B1 * √(S t) :=
    fun t ht i k => by
    refine (norm_sm_le hC.pa' _ _).trans ?_
    rw [hB1]
    refine mul_le_mul (mul_le_mul_of_nonneg_left ((norm_D_le _ _ _).trans ?_) hP1) (qS k t)
      (norm_nonneg _) (by positivity)
    exact mul_le_mul_of_nonneg_left (hb t ht k).2.1 (by positivity)
  have hQ : ∀ t ∈ Icc 0 T, ∀ i, ‖Q i t‖ ≤ N * B1 * √(S t) := fun t ht i => by
    have := norm_sum_le_of_le Finset.univ fun k _ => nD t ht i k
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at this
    exact this.trans (le_of_eq (by ring))
  have hZ : ∀ t ∈ Icc 0 T, ‖Z t‖ ≤ N * B0 * √(S t) := fun t ht =>
    (nbs t ht _ (fun k => qS k t)).trans (le_of_eq (by ring))
  have hR : ∀ t ∈ Icc 0 T, ‖R t‖ ≤ KR * √(S t) + m := fun t ht => by
    have s0 := Real.sqrt_nonneg (S t)
    have bg : ∀ i j, ‖g i j t - ml hC.alg (b i t) (b j t)‖ ≤ Mg := fun i j => by
      refine (norm_sub_le _ _).trans (add_le_add (hg t ht i j).2.2.1 ((norm_sm_le hC.alg _ _).trans ?_))
      gcongr
      · exact (hb t ht i).2.1
      · exact (hb t ht j).2.1
    have b1 : ∀ i j, ‖comm (smulM E) hC i (g i j t - ml hC.alg (b i t) (b j t)) (emb (by linarith)
        (D j (by linarith) (u t) : H d E (κ + 1)))‖ ≤ CC d E σ r * Mg * (2 * Real.pi) * √(S t) :=
      fun i j => by
      refine (norm_bil_le _ (ker_comm hC i) _ _).trans ?_
      have e : (emb (by linarith) (D j (by linarith) (u t) : H d E (κ + 1)) : H d E r)
          = D j le_rfl (emb (by linarith) (u t) : H d E (r + 1)) := by ext n; simp
      rw [e, mul_assoc (CC d E σ r * Mg)]
      refine mul_le_mul (mul_le_mul_of_nonneg_left (bg i j) hCC) ?_ (norm_nonneg _) (by positivity)
      exact (norm_D_le _ _ _).trans (mul_le_mul_of_nonneg_left (xS' t) (by positivity))
    have b2 : ∀ i, ‖comm (smulM E) hC i (b i t + b i t) (emb (by linarith) (v t))‖
        ≤ CC d E σ r * (M + M) * (KY * √(S t)) := fun i => by
      refine (norm_bil_le _ (ker_comm hC i) _ _).trans ?_
      exact mul_le_mul (mul_le_mul_of_nonneg_left ((norm_add_le _ _).trans
        (add_le_add (hb t ht i).2.1 (hb t ht i).2.1)) hCC) (yS t ht) (norm_nonneg _) (by positivity)
    have b3 : ‖(Lam r (by linarith) (Φ t) : H d E 0)‖ ≤ L * (1 + KY) * √(S t) + m := by
      have e : (Lam r (by linarith) (Φ t) : H d E 0) = Lam r (zero_add r).le (emb hκ (Φ t) : H d E r) := by
        ext n; simp
      rw [e]
      refine (norm_Lam_le _ _).trans ((hΦ t ht).trans ?_)
      have := mul_le_mul_of_nonneg_left (add_le_add (xS' t) (yS t ht)) hL
      linarith
    have b4 : ∀ i k, ‖sm hC.pa0 (b i t) (sm hC.pa' (D i hσ1 (b k t)) (e0 (q k t)))‖
        ≤ B0 * (B1 * √(S t)) := fun i k =>
      (nb t ht i _).trans (mul_le_mul_of_nonneg_left (nD t ht i k) hB00)
    have b5 : ∀ k, ‖sm hC.pa0 (b' k t) (e0 (q k t))‖ ≤ B0 * √(S t) := fun k => by
      refine (norm_sm_le hC.pa0 _ _).trans ?_
      rw [hB0]
      exact mul_le_mul (mul_le_mul_of_nonneg_left (hb t ht k).2.2.1 hP0) (qS k t) (norm_nonneg _)
        (by positivity)
    have b1' := norm_sum_le_of_le Finset.univ fun i _ => norm_sum_le_of_le Finset.univ fun j _ => b1 i j
    have b2' := norm_sum_le_of_le Finset.univ fun i _ => b2 i
    have b4' := norm_sum_le_of_le Finset.univ fun i _ => norm_sum_le_of_le Finset.univ fun j _ => b4 i j
    have b5' := norm_sum_le_of_le Finset.univ fun i _ => b5 i
    simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at b1' b2' b4' b5'
    refine (norm_sub_le _ _).trans ((add_le_add ((norm_add_le _ _).trans
      (add_le_add ((norm_add₃_le).trans (add_le_add (add_le_add b1' b2') b3)) b4')) b5').trans (le_of_eq ?_))
    rw [hKR]; ring
  have hE' : ∀ t ∈ Icc 0 T, En' t ≤ (K1 / c0 + 1) * En t + m ^ 2 := fun t ht => by
    have h2 := deriv_le2 (τ := σ - 1) hσ1 h1 hC.pa0 hC.pa' hC.alg (fun i j => (hg t ht i j).1)
      (fun i j => (hg t ht i j).2.1) (fun i => (hb t ht i).1) (fun i j => (hg t ht i j).2.2.1)
      (fun i j => (hg t ht i j).2.2.2.1) (fun i => (hb t ht i).2.1) hM (P t) (fun i => q i t) (z t) (R t)
      (P' t) (Z t) (fun i => Q i t) (fun i => q' i t) rfl (fun i => rfl) (S := S t) le_rfl
      (hQ t ht) (hZ t ht)
    have h3 : 2 * (‖R t‖ * ‖e0 (P t)‖) ≤ (2 * KR + 1) * S t + m ^ 2 := by
      have h4 : ‖R t‖ * ‖e0 (P t)‖ ≤ (KR * √(S t) + m) * √(S t) :=
        mul_le_mul (hR t ht) (pS t) (norm_nonneg _) (by positivity)
      have h5 := Real.mul_self_sqrt (hS0 t)
      nlinarith [sq_nonneg (√(S t) - m)]
    have h6 : En' t ≤ K1 * S t + m ^ 2 := by
      refine h2.trans ?_
      rw [hK1]; linarith
    have h7 : S t ≤ En t / c0 := (le_div_iff₀ hc0').2 (by linarith [hE1 t ht])
    have h8 : 0 ≤ En t := (mul_nonneg hc0'.le (hS0 t)).trans (hE1 t ht)
    calc En' t ≤ K1 * (En t / c0) + m ^ 2 := h6.trans (by gcongr)
      _ = K1 / c0 * En t + m ^ 2 := by ring
      _ ≤ _ := by linarith
  have hT0 : (0 : ℝ) ∈ Icc 0 T := ⟨le_rfl, hT⟩
  have hEn0 : 0 ≤ En 0 := (mul_nonneg hc0'.le (hS0 0)).trans (hE1 0 hT0)
  intro t ht
  have h2 := gronwall (le_add_of_nonneg_left (by positivity)) (sq_nonneg m) hEn0 dE hE' t ht
  have h3 : En 0 ≤ KE * KS * (x 0 ^ 2 + y 0 ^ 2) := by
    refine (hE2 0 hT0).trans ?_
    rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (hS2 0 hT0) (by positivity)
  show x t ^ 2 + y t ^ 2 ≤ KN * ((KE * KS + 1) * X / c0) * (x 0 ^ 2 + y 0 ^ 2 + m ^ 2)
  have h9 : S t ≤ (KE * KS + 1) * X / c0 * (x 0 ^ 2 + y 0 ^ 2 + m ^ 2) := by
    rw [div_mul_eq_mul_div, le_div_iff₀ hc0']
    have h5 : 0 ≤ KE * KS := by positivity
    have h6 : En 0 + m ^ 2 ≤ (KE * KS + 1) * (x 0 ^ 2 + y 0 ^ 2 + m ^ 2) := by
      nlinarith [sq_nonneg (x 0), sq_nonneg (y 0), mul_nonneg h5 (sq_nonneg m)]
    have h4 : (En 0 + m ^ 2) * X ≤ (KE * KS + 1) * X * (x 0 ^ 2 + y 0 ^ 2 + m ^ 2) := by
      calc _ ≤ (KE * KS + 1) * (x 0 ^ 2 + y 0 ^ 2 + m ^ 2) * X := by gcongr
        _ = _ := by ring
    linarith [hE1 t ht]
  have hKN0 : 0 ≤ KN := by positivity
  rw [mul_assoc]
  exact (hS1 t ht).trans (mul_le_mul_of_nonneg_left h9 hKN0)

end Sobolev.H
