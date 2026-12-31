import Flrw.U1Adapted

/-! # Polarized `U(1)`-symmetric vacuum solutions near every nonflat Kasner solution

Source: [FRS] = arXiv:2012.05888v2, see `Flrw/U1Frame.lean`.

* `FRSBounds₂`: `FRSBounds` and the estimates of (6.3a) with one and two space derivatives of `ω`, `k`, and the lapse, that is, (6.3a) with
  `N₀ = 2`. **These are hypotheses.**
* `FRSBounds₂.kasnerUpToCoord`: **Lemma U** of `feedback/LEAN_U1.md`. The property `KasnerUpToCoord` follows from `FRSBounds₂`.
* `no_big_bang_point_U1_all`: no point of a continuous extension is a limit of points with `t → 0`. No condition on the sign of `q̃₃`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- `∂_j f`, for a function of the space coordinates. -/
noncomputable def pd (j : Fin 3) (f : (Fin 3 → ℝ) → ℝ) (x : Fin 3 → ℝ) : ℝ := fderiv ℝ f x (Pi.single j 1)

/-- **The estimates of [FRS], Theorem 6.6, with `N₀ = 2`.** The norm `W^{N₀,∞}(Σ_t)` in (6.3a) is `Σ_{|ι| ≤ N₀} ‖∂^ι v‖_{L^∞(Σ_t)}`, with the derivatives in
the transported coordinates. The background quantities do not depend on `x`, so their derivatives are zero. -/
structure FRSBounds₂ (Λ p : Fin 3 → ℝ) (q σ A : ℝ) (N : V 3 → ℝ) (e ω k : Fin 3 → Fin 3 → V 3 → ℝ) : Prop extends FRSBounds Λ p q σ A N e ω k where
  /-- `ω(t,·)` is `C²`: the norm of order `N` in (6.3b) is finite, and `N` is large. -/
  reg_ω : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I i, ContDiff ℝ 2 fun x => ω I i (vc t x)
  /-- `k(t,·)` is `C²`: the norm of order `N` in (6.3b) is finite, and `N` is large. -/
  reg_k : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I J, ContDiff ℝ 2 fun x => k I J (vc t x)
  /-- `n(t,·)` is `C²`: the norm of order `N` in (6.3b) is finite, and `N` is large. -/
  reg_N : ∀ t ∈ Ioc (0 : ℝ) 1, ContDiff ℝ 2 fun x => N (vc t x)
  /-- (6.3a), second term, order `1`: `t^q |∂_j ω_i^I| ≤ C α̊`. Used at `t = 1` only. -/
  ω_bd1 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I i j x, t ^ q * |pd j (fun x => ω I i (vc t x)) x| ≤ A
  /-- (6.3a), second term, order `2`: `t^q |∂_l ∂_j ω_i^I| ≤ C α̊`. Used at `t = 1` only. -/
  ω_bd2 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I i j l x, t ^ q * |pd l (pd j fun x => ω I i (vc t x)) x| ≤ A
  /-- (6.3a), fourth term, order `1`: `t |∂_j k_IJ| ≤ C α̊`. -/
  k_bd1 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I J j x, t * |pd j (fun x => k I J (vc t x)) x| ≤ A
  /-- (6.3a), fourth term, order `2`: `t |∂_l ∂_j k_IJ| ≤ C α̊`. -/
  k_bd2 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I J j l x, t * |pd l (pd j fun x => k I J (vc t x)) x| ≤ A
  /-- (6.3a), term of the lapse, order `1`: `t^{-σ} |∂_j n| ≤ C α̊`. -/
  N_bd1 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ j x, t ^ (-σ) * |pd j (fun x => N (vc t x)) x| ≤ A
  /-- (6.3a), term of the lapse, order `2`: `t^{-σ} |∂_l ∂_j n| ≤ C α̊`. -/
  N_bd2 : ∀ t ∈ Ioc (0 : ℝ) 1, ∀ j l x, t ^ (-σ) * |pd l (pd j fun x => N (vc t x)) x| ≤ A

/-! ## From derivatives to `Bd1` -/

theorem lip_of_pd {f : (Fin 3 → ℝ) → ℝ} {B : ℝ} (hf : Differentiable ℝ f) (h : ∀ j x, |pd j f x| ≤ B) (x x' : Fin 3 → ℝ) :
    |f x' - f x| ≤ B * ∑ j, |x' j - x j| := by
  have hd : ∀ s : ℝ, HasDerivAt (fun s : ℝ => f (x + s • (x' - x))) (fderiv ℝ f (x + s • (x' - x)) (x' - x)) s := fun s => by
    have h1 : HasDerivAt (fun s : ℝ => x + s • (x' - x)) (x' - x) s := by simpa using ((hasDerivAt_id s).smul_const (x' - x)).const_add x
    exact (hf _).hasFDerivAt.comp_hasDerivAt s h1
  have hb : ∀ y, |fderiv ℝ f y (x' - x)| ≤ B * ∑ j, |x' j - x j| := fun y => by
    have e : x' - x = ∑ j, (x' j - x j) • (Pi.single j 1 : Fin 3 → ℝ) := by
      ext i; simp [Finset.sum_apply, Pi.single_apply]
    rw [e, map_sum, Finset.mul_sum]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
    rw [map_smul, smul_eq_mul, abs_mul, mul_comm]
    exact mul_le_mul_of_nonneg_right (h j y) (abs_nonneg _)
  have := (convex_Icc (0 : ℝ) 1).norm_image_sub_le_of_norm_hasDerivWithin_le (fun s _ => (hd s).hasDerivWithinAt)
    (fun s _ => hb _) (left_mem_Icc.2 zero_le_one) (right_mem_Icc.2 zero_le_one)
  simpa using this

theorem line_deriv (a : Fin 3) (y : Fin 3 → ℝ) (s : ℝ) : HasDerivAt (fun s : ℝ => y + Pi.single a s) (Pi.single a 1 : Fin 3 → ℝ) s :=
  hasDerivAt_pi.2 fun i => by
    by_cases h : i = a
    · subst h; simpa using (hasDerivAt_id s).const_add (y i)
    · simpa [h] using hasDerivAt_const s (y i)

theorem Bd1.of_pd {a : Fin 3} {I : Set ℝ} {f : V 3 → ℝ} {B : ℝ} (hB : 0 ≤ B) (hf : ∀ t ∈ I, ContDiff ℝ 2 fun x => f (vc t x))
    (h0 : ∀ t ∈ I, ∀ x, |f (vc t x)| ≤ B) (h1 : ∀ t ∈ I, ∀ j x, |pd j (fun x => f (vc t x)) x| ≤ B)
    (h2 : ∀ t ∈ I, ∀ j l x, |pd l (pd j fun x => f (vc t x)) x| ≤ B) : Bd1 a I 0 f := by
  have d1 : ∀ t ∈ I, Differentiable ℝ fun x => f (vc t x) := fun t ht => (hf t ht).differentiable (by norm_num)
  have d2 : ∀ t ∈ I, Differentiable ℝ (pd a fun x => f (vc t x)) := fun t ht =>
    ((((hf t ht).fderiv_right (m := 1) (by norm_num)).clm_apply contDiff_const).differentiable (by norm_num))
  have L1 : ∀ t ∈ I, ∀ x x', |f (vc t x') - f (vc t x)| ≤ B * ∑ j, |x' j - x j| := fun t ht x x' => lip_of_pd (d1 t ht) (h1 t ht) x x'
  have L2 : ∀ t ∈ I, ∀ x x', |pd a (fun x => f (vc t x)) x' - pd a (fun x => f (vc t x)) x| ≤ B * ∑ j, |x' j - x j| :=
    fun t ht x x' => lip_of_pd (d2 t ht) (h2 t ht a) x x'
  refine ⟨Bd.of_vc hB fun _ t ht x x' => ?_, Bd.of_vc hB fun h t ht x x' => ?_⟩
  · rw [Real.rpow_zero, mul_one]; exact ⟨h0 t ht x, L1 t ht x x'⟩
  · rw [Real.rpow_zero, mul_one]
    have sd : ∀ y : Fin 3 → ℝ, ∀ s : ℝ, HasDerivAt (fun s : ℝ => f (vc t (y + Pi.single a s))) (pd a (fun x => f (vc t x)) (y + Pi.single a s)) s :=
      fun y s => ((d1 t ht) _).hasFDerivAt.comp_hasDerivAt s (line_deriv a y s)
    have div : ∀ {X B' : ℝ}, 0 ≤ B' → |X| ≤ B' * |h| → |X / h| ≤ B' := fun {X B'} hB' hX => by
      rw [abs_div]; exact div_le_of_le_mul₀ (abs_nonneg _) hB' hX
    simp only [Dq, shf_vc]
    constructor
    · have k1 := L1 t ht x (x + Pi.single a h)
      have k2 : ∑ j, |(x + Pi.single a h : Fin 3 → ℝ) j - x j| = |h| := by simp [Pi.single_apply, apply_ite abs]
      rw [k2] at k1
      exact div hB k1
    · rw [← sub_div]
      apply div (mul_nonneg hB (Finset.sum_nonneg fun _ _ => abs_nonneg _))
      have k2 := (convex_univ (𝕜 := ℝ) (E := ℝ)).norm_image_sub_le_of_norm_hasDerivWithin_le
        (f := fun s => f (vc t (x' + Pi.single a s)) - f (vc t (x + Pi.single a s))) (C := B * ∑ j, |x' j - x j|)
        (fun s _ => ((sd x' s).sub (sd x s)).hasDerivWithinAt) (fun s _ => by
          have := L2 t ht (x + Pi.single a s) (x' + Pi.single a s)
          simpa only [Pi.add_apply, add_sub_add_right_eq_sub, Real.norm_eq_abs] using this) (mem_univ (0 : ℝ)) (mem_univ (h : ℝ))
      simp only [Pi.single_zero, add_zero, sub_zero, Real.norm_eq_abs] at k2
      refine le_trans (le_of_eq ?_) k2
      congr 1; ring

/-! ## Kasner exponents -/

section
variable {p : Fin 3 → ℝ}

/-- A nonflat Kasner solution has a negative exponent. -/
theorem exists_neg_exp (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) : ∃ I, p I < 0 := by
  by_contra h
  push Not at h
  rw [Fin.sum_univ_three] at h1 h2
  have k : ∀ I, 0 ≤ p I * (1 - p I) := fun I => mul_nonneg (h I) (by linarith [h3 I])
  have e : ∀ I, p I * (1 - p I) = 0 → p I = 0 := fun I hI => (mul_eq_zero.1 hI).resolve_right (by linarith [h3 I])
  have k0 := k 0; have k1 := k 1; have k2 := k 2
  have := e 0 (by nlinarith); have := e 1 (by nlinarith); have := e 2 (by nlinarith)
  linarith

/-- No exponent of a nonflat Kasner solution is zero. -/
theorem exp_ne_zero (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) (I : Fin 3) : p I ≠ 0 := by
  intro h
  rw [Fin.sum_univ_three] at h1 h2
  have a0 := h3 0; have a1 := h3 1; have a2 := h3 2
  have key : ∀ x y : ℝ, x + y = 1 → x ^ 2 + y ^ 2 = 1 → x < 1 → y < 1 → False := fun x y e1 e2 l1 l2 => by
    have : x * y = 0 := by nlinarith
    rcases mul_eq_zero.1 this with h | h <;> linarith
  fin_cases I <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] at h
  · exact key (p 1) (p 2) (by linarith) (by rw [h] at h2; linarith) a1 a2
  · exact key (p 0) (p 2) (by linarith) (by rw [h] at h2; linarith) a0 a2
  · exact key (p 0) (p 1) (by linarith) (by rw [h] at h2; linarith) a0 a1

end

/-! ## Lemma U -/

namespace FRSBounds₂

variable {Λ p : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ} (X : FRSBounds₂ Λ p q σ A N e ω k)
include X

theorem N_Bd1 (a : Fin 3) : Bd1 a (Ioc 0 1) 0 N := by
  have hA := X.A_nonneg
  have fin : ∀ {t Y : ℝ}, t ∈ Ioc (0 : ℝ) 1 → t ^ (-σ) * |Y| ≤ A → |Y| ≤ 1 + A := fun {t Y} ht h =>
    (le_mul_of_one_le_left (abs_nonneg _) (Real.one_le_rpow_of_pos_of_le_one_of_nonpos ht.1 ht.2 (by linarith [X.σ_pos]))).trans (h.trans (by linarith))
  refine Bd1.of_pd (B := 1 + A) (by linarith) X.reg_N (fun t ht x => ?_) (fun t ht j x => fin ht (X.N_bd1 t ht j x))
    fun t ht j l x => fin ht (X.N_bd2 t ht j l x)
  have := abs_le.1 (X.lapse (z := vc t x) ht.1 ht.2)
  rw [abs_le]; constructor <;> linarith

/-- `t k_IJ`, with the bound of order zero in the form `|t k_IJ + q̃_I δ_IJ| ≤ A`. -/
theorem tk {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) (x : Fin 3 → ℝ) (I J : Fin 3) : |t * k I J (vc t x) + if I = J then p I else 0| ≤ A := by
  have h1 := X.k_bd (vc t x) ht.1 ht.2 I J
  rw [vc_zero] at h1
  refine le_trans (le_of_eq ?_) h1
  rw [show ∀ Y : ℝ, t * |Y| = |t * Y| from fun Y => by rw [abs_mul, abs_of_pos ht.1]]
  congr 1
  split_ifs
  · rw [mul_sub, mul_div_cancel₀ _ ht.1.ne']; ring
  · ring

theorem p_abs (I : Fin 3) : |p I| ≤ 1 := by linarith [X.lt_q I, X.q_lt, X.σ_pos]

omit X in
theorem pd_const_mul (t : ℝ) (j : Fin 3) (f : (Fin 3 → ℝ) → ℝ) : (pd j fun x => t * f x) = fun x => t * pd j f x := by
  ext x
  have : fderiv ℝ (t • f) x = t • fderiv ℝ f x := congrFun (fderiv_const_smul_field t) x
  exact congrArg (fun L : (Fin 3 → ℝ) →L[ℝ] ℝ => L (Pi.single j 1)) this

theorem tk_Bd1 (a I J : Fin 3) : Bd1 a (Ioc 0 1) 0 fun z => z 0 * k I J z := by
  have hA := X.A_nonneg
  have e1 : ∀ t j, (pd j fun x => (vc t x : V 3) 0 * k I J (vc t x)) = fun x => t * pd j (fun x => k I J (vc t x)) x := fun t j => pd_const_mul _ _ _
  have e2 : ∀ t j l, (pd l (pd j fun x => (vc t x : V 3) 0 * k I J (vc t x))) = fun x => t * pd l (pd j fun x => k I J (vc t x)) x := fun t j l => by
    rw [e1]; exact pd_const_mul _ _ _
  refine Bd1.of_pd (B := 1 + A) (by linarith) (fun t ht => ?_) (fun t ht x => ?_) (fun t ht j x => ?_) fun t ht j l x => ?_
  · simp only [vc_zero]; exact contDiff_const.mul (X.reg_k t ht I J)
  · have h1 := abs_le.1 (X.tk ht x I J)
    have h2 := abs_le.1 (X.p_abs I)
    rw [vc_zero, abs_le]
    split_ifs at h1 <;> constructor <;> linarith
  · rw [e1, abs_mul, abs_of_pos ht.1]; linarith [X.k_bd1 t ht I J j x]
  · rw [e2, abs_mul, abs_of_pos ht.1]; linarith [X.k_bd2 t ht I J j l x]

theorem ω_Bd1 (a I i : Fin 3) : Bd1 a {1} 0 (ω I i) := by
  have hA := X.A_nonneg
  have h1 : ∀ t ∈ ({1} : Set ℝ), t ∈ Ioc (0 : ℝ) 1 ∧ t = 1 := fun t ht => ⟨by rw [mem_singleton_iff.1 ht]; exact right_mem_Ioc.2 one_pos, ht⟩
  refine Bd1.of_pd (B := 1 + A) (by linarith) (fun t ht => X.reg_ω t (h1 t ht).1 I i) (fun t ht x => ?_) (fun t ht j x => ?_) fun t ht j l x => ?_
  · have := X.ω_bd (vc t x) (h1 t ht).1.1 (h1 t ht).1.2 I i
    rw [vc_zero, (h1 t ht).2, Real.one_rpow, one_mul, Real.one_rpow] at this
    rw [(h1 t ht).2]
    have := abs_le.1 this
    rw [abs_le]
    split_ifs at this <;> constructor <;> linarith
  · have := X.ω_bd1 t (h1 t ht).1 I i j x
    rw [(h1 t ht).2, Real.one_rpow, one_mul] at this
    rw [(h1 t ht).2]; linarith
  · have := X.ω_bd2 t (h1 t ht).1 I i j l x
    rw [(h1 t ht).2, Real.one_rpow, one_mul] at this
    rw [(h1 t ht).2]; linarith

/-- The deviation of the matrix `-t n k` from `diag(q̃)`. -/
theorem dev {z : V 3} (hz : z ∈ tslab 3 (Ioc 0 1)) (hA1 : A ≤ 1) (I J : Fin 3) :
    |-(N z * (z 0 * k I J z)) - if I = J then p I else 0| ≤ 3 * A := by
  have hA := X.A_nonneg
  have h1 := X.tk hz (fun j => z j.succ) I J
  rw [vc_eta] at h1
  have h2 := X.lapse hz.1 hz.2
  have h3 : |if I = J then p I else 0| ≤ 1 := by
    split_ifs
    · exact X.p_abs I
    · simp
  set P : ℝ := if I = J then p I else 0
  rw [show -(N z * (z 0 * k I J z)) - P = -(z 0 * k I J z + P) + (-((N z - 1) * (z 0 * k I J z + P)) + (N z - 1) * P) by ring]
  have h4 := mul_le_mul h2 h1 (abs_nonneg _) hA
  have h5 := mul_le_mul h2 h3 (abs_nonneg _) hA
  rw [← abs_mul] at h4 h5
  have h6 := abs_add_le (-(z 0 * k I J z + P)) (-((N z - 1) * (z 0 * k I J z + P)) + (N z - 1) * P)
  have h7 := abs_add_le (-((N z - 1) * (z 0 * k I J z + P))) ((N z - 1) * P)
  rw [abs_neg] at h6 h7
  nlinarith

theorem dev_Bd1 (a I J : Fin 3) : Bd1 a (Ioc 0 1) 0 fun z => -(N z * (z 0 * k I J z)) - if I = J then p I else 0 := by
  have := ((X.N_Bd1 a).mul (subset_refl _) (X.tk_Bd1 a I J)).neg
  rw [add_zero] at this
  exact this.sub (Bd1.const _)

set_option maxHeartbeats 1600000 in
/-- **Lemma U**, with the direction `a` of the negative exponent and the other direction `b` in the plane `(x¹,x²)`. -/
theorem kasnerUpToCoord_aux {a b : Fin 3} (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) (hj : ∀ j : Fin 3, j = a ∨ j = b ∨ j = 2)
    (hpa : p a < 0) (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I) (x₀ : Fin 3 → ℝ) : KasnerUpToCoord (frsMet N ω) x₀ := by
  have hA0 := X.A_nonneg
  have hs1 : p a + p b + p 2 = 1 := by have := X.sum_one; rwa [sum3 hab ha hb] at this
  have hpb : 0 ≤ p b := by by_contra h; linarith [X.lt_one 2]
  -- the margin
  obtain ⟨ε, hε, m1, m2, m3⟩ : ∃ ε > 0, 150 * ε ≤ -p a ∧ (∀ j, 150 * ε ≤ 1 - p j) ∧ 24 * A ≤ ε := by
    have h0 := X.lt_one 0; have h1 := X.lt_one 1; have h2 := X.lt_one 2
    refine ⟨min (-p a) (min (1 - p 0) (min (1 - p 1) (1 - p 2))) / 150, ?_, ?_, fun j => ?_, ?_⟩
    · exact div_pos (lt_min (by linarith) (lt_min (by linarith) (lt_min (by linarith) (by linarith)))) (by norm_num)
    · rw [mul_div_cancel₀ _ (by norm_num)]; exact min_le_left _ _
    · rw [mul_div_cancel₀ _ (by norm_num)]
      refine (min_le_right _ _).trans ?_
      fin_cases j
      exacts [min_le_left _ _, (min_le_right _ _).trans (min_le_left _ _), (min_le_right _ _).trans (min_le_right _ _)]
    · rw [le_div_iff₀ (by norm_num)]
      have k1 := (hA a).1
      rw [abs_of_neg hpa] at k1
      exact le_min (by linarith) (le_min (by linarith [(hA 0).2]) (le_min (by linarith [(hA 1).2]) (by linarith [(hA 2).2])))
  have hεs : ε ≤ 1 / 100 := by linarith [m2 b]
  have hA1 : A ≤ 1 / 8 := by linarith
  have hS := tslab_unit (subset_refl (Ioc (0 : ℝ) 1))
  let E : Fin 3 → Fin 3 → V 3 → ℝ := fun I J z => -(N z * (z 0 * k I J z)) - if I = J then p I else 0
  have hE : ∀ I J, ∀ z ∈ tslab 3 (Ioc 0 1), |E I J z| ≤ ε / 8 := fun I J z hz => (X.dev hz (by linarith) I J).trans (by linarith)
  have hEB : ∀ I J, Bd1 a (Ioc 0 1) 0 (E I J) := fun I J => X.dev_Bd1 a I J
  -- the pole conditions
  have pol : ∀ z ∈ tslab 3 (Ioc 0 1), ω 2 a z = 0 ∧ ω 2 b z = 0 ∧ ω a 2 z = 0 ∧ ω b 2 z = 0 := fun z hz => by
    obtain ⟨p1, p2, p3, p4⟩ := X.pol_ω z hz.1 hz.2
    clear * - p1 p2 p3 p4 hab ha hb
    fin_cases a <;> fin_cases b <;> simp_all
  -- the evolution of the columns `a` and `b`
  have ode : ∀ I i, i = a ∨ i = b → ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => ω I i (vc s x))
      ((((if I = a then p I * ω a i (vc t x) else 0) + (if I = b then p I * ω b i (vc t x) else 0)) +
        (E I a (vc t x) * ω a i (vc t x) + E I b (vc t x) * ω b i (vc t x))) / t) (Ioc 0 1) t := fun I i hi x t ht => by
    have h2 : ω 2 i (vc t x) = 0 := by
      obtain ⟨p1, p2, _, _⟩ := pol _ (vc_mem ht x)
      rcases hi with rfl | rfl
      exacts [p1, p2]
    refine (X.ev x t ht I i).congr_deriv ?_
    have ht0 := ht.1.ne'
    rw [sum3 hab ha hb, h2]
    simp only [E, vc_zero]
    split_ifs <;> field_simp <;> ring
  have oa : ∀ i, i = a ∨ i = b → ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => ω a i (vc s x))
      ((p a * ω a i (vc t x) + (E a a (vc t x) * ω a i (vc t x) + E a b (vc t x) * ω b i (vc t x))) / t) (Ioc 0 1) t := fun i hi x t ht =>
    (ode a i hi x t ht).congr_deriv (by rw [ite_eq_left rfl, ite_eq_right hab, add_zero])
  have ob : ∀ i, i = a ∨ i = b → ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => ω b i (vc s x))
      ((p b * ω b i (vc t x) + (E b a (vc t x) * ω a i (vc t x) + E b b (vc t x) * ω b i (vc t x))) / t) (Ioc 0 1) t := fun i hi x t ht =>
    (ode b i hi x t ht).congr_deriv (by rw [ite_eq_left rfl, ite_eq_right hab.symm, zero_add])
  -- the values at `t = 1`
  have i1 : ∀ x I i, |ω I i (vc 1 x) - if I = i then 1 else 0| ≤ A := fun x I i => by
    have := X.ω_bd (vc 1 x) (by simp) (by simp) I i
    simpa only [vc_zero, Real.one_rpow, one_mul] using this
  have iaa : ∀ x, 1 - A ≤ ω a a (vc 1 x) := fun x => by have := i1 x a a; rw [ite_eq_left rfl] at this; linarith [(abs_le.1 this).1]
  have ibb : ∀ x, 1 - A ≤ ω b b (vc 1 x) := fun x => by have := i1 x b b; rw [ite_eq_left rfl] at this; linarith [(abs_le.1 this).1]
  have iab : ∀ x, |ω a b (vc 1 x)| ≤ A := fun x => by have := i1 x a b; rwa [ite_eq_right hab, sub_zero] at this
  have iba : ∀ x, |ω b a (vc 1 x)| ≤ A := fun x => by have := i1 x b a; rwa [ite_eq_right hab.symm, sub_zero] at this
  obtain ⟨m, hm, hmB, a₁, a₂, u₁, u₂, ld⟩ := system_decay (a := a) (q₁ := p a) (q₂ := p b) hε (by linarith) (oa a (.inl rfl)) (ob a (.inl rfl))
    (oa b (.inr rfl)) (ob b (.inr rfl)) (fun z hz => ⟨hE _ _ z hz, hE _ _ z hz, hE _ _ z hz, hE _ _ z hz⟩) (hEB _ _) (hEB _ _) (hEB _ _) (hEB _ _)
    (X.ω_Bd1 a a a) (X.ω_Bd1 a b a) (X.ω_Bd1 a a b) (X.ω_Bd1 a b b) (fun x => by
      have k1 := pow_le_pow_left₀ (by linarith) (iaa x) 2
      have k2 := pow_le_pow_left₀ (abs_nonneg _) (iba x) 2
      rw [sq_abs] at k2
      nlinarith) (fun x => by
      have k1 := mul_le_mul (iaa x) (ibb x) (by linarith) (by linarith [iaa x])
      have k2 := mul_le_mul (iba x) (iab x) (abs_nonneg _) hA0
      rw [← abs_mul] at k2
      refine pow_le_pow_left₀ (by norm_num) ?_ 2
      nlinarith [(abs_le.1 k2).2])
  -- the direction `x³`
  have oc : ∀ x, ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt (fun s => ω 2 2 (vc s x))
      ((p 2 * ω 2 2 (vc t x) + (E 2 2 (vc t x) * ω 2 2 (vc t x) + 0 * 0)) / t) (Ioc 0 1) t := fun x t ht => by
    obtain ⟨_, _, p3, p4⟩ := pol _ (vc_mem ht x)
    refine (X.ev x t ht 2 2).congr_deriv ?_
    have ht0 := ht.1.ne'
    rw [sum3 hab ha hb, p3, p4]
    simp only [E, vc_zero, ite_true]
    field_simp; ring
  have c₁ : Bd1 a (Ioc 0 1) (p 2 - 2 * ε) (ω 2 2) :=
    (Bd1.ode (v₂ := fun _ => 0) (E₂₁ := fun _ => 0) (E₂₂ := fun _ => 0) (E₁₂ := fun _ => 0) (b := p 2 - 2 * ε) (ε := ε / 4) (η := ε / 4)
      (q₂ := p 2) (by linarith) (by linarith) oc (fun x t _ => (hasDerivWithinAt_const _ _ _).congr_deriv (by simp))
      (fun z hz => ⟨(hE 2 2 z hz).trans (by linarith), by simp; linarith, by simp; linarith, by simp; linarith⟩)
      (hEB 2 2) (Bd1.const 0) (Bd1.const 0) (Bd1.const 0) (X.ω_Bd1 a 2 2) (Bd1.const 0) (by linarith) (by linarith)).1
  have lc : ∀ z ∈ tslab 3 (Ioc 0 1), 1 / 2 * z 0 ^ (p 2 + ε) ≤ |ω 2 2 z| := fun z hz => by
    have := ode_lower (η := ε / 4) (δ := ε) (q₁ := p 2) (q₂ := p 2 + 2 * ε) (v₂ := fun _ => 0) (g₂ := fun _ => 0) (c := 1 / 2) (by linarith) (by linarith)
      (by linarith) (oc fun j => z j.succ) (fun t _ => (hasDerivWithinAt_const _ _ _).congr_deriv (by simp)) (fun s hs => ?_) (fun s hs => ?_) ?_ hz
    · rwa [vc_eta] at this
    · rw [add_sub_cancel_left, mul_zero, add_zero, abs_mul, abs_zero, add_zero]
      exact mul_le_mul_of_nonneg_right ((hE 2 2 _ (vc_mem hs _)).trans (by linarith)) (abs_nonneg _)
    · simp only [mul_zero, sub_zero, abs_zero, add_zero]; positivity
    · have k1 := i1 (fun j => z j.succ) 2 2
      rw [ite_eq_left rfl] at k1
      have k2 := pow_le_pow_left₀ (by linarith) (show 1 - A ≤ ω 2 2 (vc 1 fun j => z j.succ) by linarith [(abs_le.1 k1).1]) 2
      nlinarith
  have hm2 : ∀ x s, m (x + Pi.single 2 s) = m x := fun x s => by
    refine tendsto_nhds_unique (hm _) ((hm x).congr fun t => ?_)
    rw [← shf_vc, shf, X.symm_ω, X.symm_ω]
  have weak : ∀ {s Y t : ℝ}, 0 < t → t ≤ 1 → 1 / 2 * t ^ (s + ε) ≤ Y → 1 / 2 * t ^ (s + 24 * ε) ≤ Y := fun h0 h1 h =>
    (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge h0 h1 (by linarith)) (by norm_num)).trans h
  exact coord_of_columns hab ha hb hj (p := p) (ε := 24 * ε) (c := 1 / 2) (by linarith) hmB hm2
    (fun z hz => by have := abs_le.1 (X.lapse hz.1 hz.2); constructor <;> linarith) (X.N_Bd1 a).1 pol
    (a₁.1.mono hS (by linarith)) (a₂.1.mono hS (by linarith)) u₁ u₂ (c₁.1.mono hS (by linarith)) (by norm_num)
    (fun z hz => weak hz.1 hz.2 (ld z hz)) (fun z hz => weak hz.1 hz.2 (lc z hz)) (fun j => by linarith [m2 j]) (by linarith) x₀

/-- **Lemma U.** If the exponent of the symmetry direction is not negative, then near each point of `T³` there are space coordinates in which the
bounds `KasnerOn` hold. -/
theorem kasnerUpToCoord (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I) (h : 0 ≤ p 2) (x₀ : Fin 3 → ℝ) : KasnerUpToCoord (frsMet N ω) x₀ := by
  obtain ⟨a, hpa⟩ := exists_neg_exp X.sum_one X.sum_sq X.lt_one
  fin_cases a
  · exact X.kasnerUpToCoord_aux (a := 0) (b := 1) (by decide) (by decide) (by decide) (by decide) hpa hA x₀
  · exact X.kasnerUpToCoord_aux (a := 1) (b := 0) (by decide) (by decide) (by decide) (by decide) hpa hA x₀
  · exact absurd hpa (not_lt.2 h)

end FRSBounds₂

variable {Λ p : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ}

/-- **All nonflat vacuum Kasner backgrounds**, with an explicit smallness condition. `X` is the published theorem, [FRS] Theorem 6.6 with `N₀ = 2`.
There is no condition on the sign of the exponent of the symmetry direction, and no hypothesis on coordinates. -/
theorem no_big_bang_point_U1_all (X : FRSBounds₂ Λ p q σ A N e ω k) (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I) (hΛ : ∀ j, 0 < Λ j) {I : Set ℝ}
    (hI1 : I ⊆ Ioc 0 1) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3} (hq : q₀ ∈ E.U)
    (hqW : q₀ ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε := by
  have h0 := X.A_nonneg
  refine no_big_bang_point_U1 X.toFRSBounds ?_ (fun h => ?_) (fun h => X.kasnerUpToCoord hA h) hΛ hI1 hc hI E hq hqW
  · linarith [(hA 0).1, X.p_abs 0]
  · have := (hA 2).1
    rw [abs_of_neg h] at this
    linarith

/-- **The same with the quantifiers of the source**: for each nonflat vacuum Kasner solution there is a size `A₀ > 0` of the perturbation that is
sufficient. `A₀` depends on the exponents only. -/
theorem no_big_bang_point_U1_all' (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) : ∃ A₀ > 0,
    ∀ {Λ : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ}, FRSBounds₂ Λ p q σ A N e ω k → A ≤ A₀ → (∀ j, 0 < Λ j) →
    ∀ {I : Set ℝ}, I ⊆ Ioc 0 1 → ∀ {c : ℝ}, 0 < c → Ioc 0 c ⊆ I → ∀ (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3}, q₀ ∈ E.U → q₀ ∉ E.W →
      ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε := by
  obtain ⟨B, hB, hB'⟩ : ∃ B > 0, ∀ I, B ≤ |p I| ∧ B ≤ 1 - p I := by
    have k : ∀ I, 0 < min |p I| (1 - p I) := fun I => lt_min (abs_pos.2 (exp_ne_zero h1 h2 h3 I)) (by linarith [h3 I])
    refine ⟨min (min |p 0| (1 - p 0)) (min (min |p 1| (1 - p 1)) (min |p 2| (1 - p 2))), lt_min (k 0) (lt_min (k 1) (k 2)), fun I => ?_⟩
    rw [← le_min_iff]
    fin_cases I
    exacts [min_le_left _ _, (min_le_right _ _).trans (min_le_left _ _), (min_le_right _ _).trans (min_le_right _ _)]
  refine ⟨B / 3600, by positivity, fun X hA hΛ _ hI1 _ hc hI E _ hq hqW => no_big_bang_point_U1_all X (fun I => ?_) hΛ hI1 hc hI E hq hqW⟩
  rw [le_div_iff₀ (by norm_num)] at hA
  exact ⟨by linarith [(hB' I).1], by linarith [(hB' I).2]⟩

/-- **The hypotheses can be satisfied**: the exact Kasner solutions, with `A = 0`. -/
theorem frsBounds₂_kasner {p : Fin 3 → ℝ} (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) (Λ : Fin 3 → ℝ) {q σ : ℝ}
    (hσ : 0 < σ) (hq : ∀ I, 2 * σ + |p I| < q) (hq1 : q < 1 - 2 * σ) :
    FRSBounds₂ Λ p q σ 0 (fun _ => 1) (fun I i z => if I = i then z 0 ^ (-p I) else 0) (fun I i z => if I = i then z 0 ^ p I else 0)
      fun I J z => if I = J then -p I / z 0 else 0 := by
  have z1 : ∀ (c : ℝ) j x, pd j (fun _ => c) x = 0 := fun c j x => by simp [pd]
  have z2 : ∀ (c : ℝ) j l x, pd l (pd j fun _ => c) x = 0 := fun c j l x => by rw [show (pd j fun _ => c) = fun _ => 0 from funext (z1 c j)]; exact z1 0 l x
  exact { frsBounds_kasner h1 h2 h3 Λ hσ hq hq1 with
    reg_ω := fun t _ I i => by simp only [vc_zero]; exact contDiff_const
    reg_k := fun t _ I J => by simp only [vc_zero]; exact contDiff_const
    reg_N := fun _ _ => contDiff_const
    ω_bd1 := fun t _ I i j x => by simp only [vc_zero]; rw [z1]; simp
    ω_bd2 := fun t _ I i j l x => by simp only [vc_zero]; rw [z2]; simp
    k_bd1 := fun t _ I J j x => by simp only [vc_zero]; rw [z1]; simp
    k_bd2 := fun t _ I J j l x => by simp only [vc_zero]; rw [z2]; simp
    N_bd1 := fun t _ j x => by rw [z1]; simp
    N_bd2 := fun t _ j l x => by rw [z2]; simp }

end Flrw.Gen
