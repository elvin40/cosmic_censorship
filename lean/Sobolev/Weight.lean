import Mathlib

/-! # The weight `w n = (1 + |n|²)^{1/2}` on `ℤ^d`

Elementary inequalities, summability of `w^{-2ρ}` for `2ρ > d`, and the weighted convolution
estimate in `ℓ²` on which all product and commutator estimates of this library rest. -/

namespace Sobolev
open scoped ENNReal

variable {d : Type*} [Fintype d]

/-- `(1 + |n|²)^{1/2}` with the Euclidean norm of `n`. -/
noncomputable def w (n : d → ℤ) : ℝ := √(1 + ∑ i, (n i : ℝ) ^ 2)

lemma w_sq (n : d → ℤ) : w n ^ 2 = 1 + ∑ i, (n i : ℝ) ^ 2 := Real.sq_sqrt (by positivity)

lemma one_le_w (n : d → ℤ) : 1 ≤ w n :=
  Real.one_le_sqrt.2 (le_add_of_nonneg_right (by positivity))

lemma w_pos (n : d → ℤ) : 0 < w n := one_pos.trans_le (one_le_w n)

lemma w_neg (n : d → ℤ) : w (-n) = w n := by
  unfold w; congr 2; exact Finset.sum_congr rfl fun i _ => by rw [Pi.neg_apply, Int.cast_neg, neg_sq]

lemma abs_le_w (n : d → ℤ) (i : d) : |(n i : ℝ)| ≤ w n := by
  refine Real.abs_le_sqrt ?_
  have := Finset.single_le_sum (f := fun i => (n i : ℝ) ^ 2) (fun _ _ => by positivity)
    (Finset.mem_univ i)
  linarith

lemma w_add_le (m l : d → ℤ) : w (m + l) ≤ w m + w l := by
  have h0 := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => (m i : ℝ)) (fun i => (l i : ℝ))
  have h1 : (∑ i, (m i : ℝ) * l i) ≤ w m * w l := by
    refine abs_le_of_sq_le_sq' ?_ (mul_pos (w_pos m) (w_pos l)).le |>.2
    rw [mul_pow, w_sq, w_sq]
    have a := Finset.sum_nonneg (s := Finset.univ) fun i _ => sq_nonneg (m i : ℝ)
    have b := Finset.sum_nonneg (s := Finset.univ) fun i _ => sq_nonneg (l i : ℝ)
    nlinarith
  refine Real.sqrt_le_iff.2 ⟨(add_pos (w_pos m) (w_pos l)).le, ?_⟩
  have h2 : ∑ i, ((m + l) i : ℝ) ^ 2
      = ∑ i, (m i : ℝ) ^ 2 + 2 * ∑ i, (m i : ℝ) * l i + ∑ i, (l i : ℝ) ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    push_cast [Pi.add_apply]; ring
  rw [h2, add_sq, w_sq, w_sq]
  linarith

/-- `|w(m+l) - w(l)| ≤ w(m)`. -/
lemma abs_w_sub_le (m l : d → ℤ) : |w (m + l) - w l| ≤ w m := by
  have h1 := w_add_le m l
  have h2 := w_add_le (-m) (m + l)
  rw [neg_add_cancel_left, w_neg] at h2
  exact abs_le.2 ⟨by linarith, by linarith⟩

/-- `(x + y)^s ≤ 2^s (x^s + y^s)`. -/
lemma add_rpow_le {x y s : ℝ} (hx : 0 < x) (hy : 0 < y) (hs : 0 ≤ s) :
    (x + y) ^ s ≤ 2 ^ s * (x ^ s + y ^ s) := by
  wlog h : y ≤ x generalizing x y
  · rw [add_comm x, add_comm (x ^ s)]; exact this hy hx (le_of_not_ge h)
  calc (x + y) ^ s ≤ (2 * x) ^ s := Real.rpow_le_rpow (by positivity) (by linarith) hs
    _ = 2 ^ s * x ^ s := Real.mul_rpow (by norm_num) hx.le
    _ ≤ _ := by gcongr; exact le_add_of_nonneg_right (by positivity)

/-- **Peetre's inequality.** -/
lemma w_add_rpow_le (m l : d → ℤ) {s : ℝ} (hs : 0 ≤ s) :
    w (m + l) ^ s ≤ 2 ^ s * (w m ^ s + w l ^ s) :=
  (Real.rpow_le_rpow (w_pos _).le (w_add_le m l) hs).trans (add_rpow_le (w_pos m) (w_pos l) hs)

/-- `x^{-p} y^{-q} ≤ x^{-ρ} + y^{-ρ}` for `x, y ≥ 1`, `p, q ≥ 0`, `p + q ≥ ρ`. -/
lemma rpow_mul_rpow_le {x y p q ρ : ℝ} (hx : 1 ≤ x) (hy : 1 ≤ y) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (h : ρ ≤ p + q) : x ^ (-p) * y ^ (-q) ≤ x ^ (-ρ) + y ^ (-ρ) := by
  have hx0 := one_pos.trans_le hx
  have hy0 := one_pos.trans_le hy
  rcases le_total x y with hxy | hxy
  · calc x ^ (-p) * y ^ (-q) ≤ x ^ (-p) * x ^ (-q) := by
          gcongr x ^ (-p) * ?_
          exact Real.rpow_le_rpow_of_nonpos hx0 hxy (by linarith)
      _ = x ^ (-(p + q)) := by rw [← Real.rpow_add hx0]; ring_nf
      _ ≤ x ^ (-ρ) := Real.rpow_le_rpow_of_exponent_le hx (by linarith)
      _ ≤ _ := le_add_of_nonneg_right (by positivity)
  · calc x ^ (-p) * y ^ (-q) ≤ y ^ (-p) * y ^ (-q) := by
          gcongr ?_ * y ^ (-q)
          exact Real.rpow_le_rpow_of_nonpos hy0 hxy (by linarith)
      _ = y ^ (-(p + q)) := by rw [← Real.rpow_add hy0]; ring_nf
      _ ≤ y ^ (-ρ) := Real.rpow_le_rpow_of_exponent_le hy (by linarith)
      _ ≤ _ := le_add_of_nonneg_left (by positivity)

/-- `|x^r - y^r| ≤ r |x - y| (x^{r-1} + y^{r-1})` for `r ≥ 1`. -/
lemma abs_rpow_sub_le {x y r : ℝ} (hx : 0 < x) (hy : 0 < y) (hr : 1 ≤ r) :
    |x ^ r - y ^ r| ≤ r * |x - y| * (x ^ (r - 1) + y ^ (r - 1)) := by
  wlog h : y ≤ x generalizing x y
  · rw [abs_sub_comm, abs_sub_comm x, add_comm (x ^ _)]; exact this hy hx (le_of_not_ge h)
  have hmem : ∀ z ∈ Set.Icc y x, 0 < z := fun z hz => hy.trans_le hz.1
  have := (convex_Icc y x).norm_image_sub_le_of_norm_hasDerivWithin_le (C := r * x ^ (r - 1))
    (f := fun z : ℝ => z ^ r) (f' := fun z => r * z ^ (r - 1))
    (fun z hz => (Real.hasDerivAt_rpow_const (Or.inl (hmem z hz).ne')).hasDerivWithinAt)
    (fun z hz => by
      have hz0 := hmem z hz
      rw [Real.norm_of_nonneg (by positivity)]
      gcongr
      exact hz.2) (Set.left_mem_Icc.2 h) (Set.right_mem_Icc.2 h)
  rw [Real.norm_eq_abs, Real.norm_eq_abs] at this
  refine this.trans ?_
  have : 0 ≤ r * |x - y| * y ^ (r - 1) := by positivity
  linarith

/-- `∑ w(n)^{-2ρ} < ∞` for `2ρ > d`. -/
theorem summable_w {ρ : ℝ} (hρ : (Fintype.card d : ℝ) < 2 * ρ) :
    Summable fun n : d → ℤ => (w n ^ (-ρ)) ^ 2 := by
  classical
  let b := Pi.basisFun ℝ d
  let L := Submodule.span ℤ (Set.range b)
  have hL : Module.finrank ℤ L = Fintype.card d := by
    rw [ZLattice.rank ℝ L, Module.finrank_pi]
  have hmem : ∀ n : d → ℤ, (fun i => (n i : ℝ)) ∈ L := fun n => by
    rw [Module.Basis.mem_span_iff_repr_mem]
    exact fun i => ⟨n i, by simp [b]⟩
  let φ : (d → ℤ) → L := fun n => ⟨fun i => (n i : ℝ), hmem n⟩
  have hφ : Function.Injective φ := fun m n h => by
    funext i
    have := congrFun (congrArg Subtype.val h) i
    exact Int.cast_injective this
  have h1 := (ZLattice.summable_norm_rpow L (-(2 * ρ)) (by rw [hL]; linarith)).comp_injective hφ
  refine Summable.of_norm_bounded_eventually h1 ?_
  refine (Set.finite_singleton (0 : d → ℤ)).subset fun n hn => ?_
  by_contra h0
  refine hn ?_
  show ‖(w n ^ (-ρ)) ^ 2‖ ≤ ‖φ n‖ ^ (-(2 * ρ))
  have hpos : 0 < ‖φ n‖ := norm_pos_iff.2 fun h => h0 (hφ (h.trans (by ext i; simp [φ])))
  have hle : ‖φ n‖ ≤ w n := (pi_norm_le_iff_of_nonneg (w_pos n).le).2 fun i => abs_le_w n i
  have hw := w_pos n
  rw [Real.norm_of_nonneg (by positivity), ← Real.rpow_natCast, ← Real.rpow_mul hw.le]
  refine (le_of_eq (by push_cast; ring_nf)).trans
    (Real.rpow_le_rpow_of_nonpos hpos hle (z := -(2 * ρ)) ?_)
  have : (0 : ℝ) ≤ Fintype.card d := by positivity
  linarith

/-! ## Weighted convolution in `ℓ²` -/

/-- Cauchy–Schwarz for sums in `[0, ∞]`. -/
lemma tsum_mul_sq_le {ι : Type*} (f g : ι → ℝ≥0∞) :
    (∑' i, f i * g i) ^ 2 ≤ (∑' i, f i ^ 2) * ∑' i, g i ^ 2 := by
  let _ : MeasurableSpace ι := ⊤
  have h := ENNReal.lintegral_mul_le_Lp_mul_Lq (MeasureTheory.Measure.count (α := ι))
    Real.HolderConjugate.two_two (f := f) (g := g) (measurable_from_top.aemeasurable)
    (measurable_from_top.aemeasurable)
  simp only [MeasureTheory.lintegral_count, Pi.mul_apply, ENNReal.rpow_ofNat] at h
  refine (pow_le_pow_left h 2).trans (le_of_eq ?_)
  rw [mul_pow, ← ENNReal.rpow_natCast, ← ENNReal.rpow_natCast, ← ENNReal.rpow_mul,
    ← ENNReal.rpow_mul]
  norm_num

/-- **The basic estimate**: convolution with a kernel at most `φ(m) + φ(n-m)`, `φ ∈ ℓ²`. -/
theorem conv_sq_le {ι : Type*} [AddCommGroup ι] (φ A B : ι → ℝ≥0∞) :
    ∑' n, (∑' m, (φ m + φ (n - m)) * (A m * B (n - m))) ^ 2
      ≤ 4 * (∑' m, φ m ^ 2) * ((∑' m, A m ^ 2) * ∑' m, B m ^ 2) := by
  have hs : ∀ (ψ : ι → ℝ≥0∞) (n : ι), ∑' m, ψ (n - m) = ∑' m, ψ m := fun ψ n =>
    (Equiv.subLeft n).tsum_eq ψ
  have h1 : ∀ n, ∑' m, (φ m + φ (n - m)) ^ 2 ≤ 4 * ∑' m, φ m ^ 2 := fun n => by
    have : ∀ m, (φ m + φ (n - m)) ^ 2 ≤ 2 * (φ m ^ 2 + φ (n - m) ^ 2) := fun m => by
      have := ENNReal.rpow_add_le_mul_rpow_add_rpow (φ m) (φ (n - m)) (p := 2) one_le_two
      norm_num at this
      exact this
    refine (tsum_le_tsum this).trans (le_of_eq ?_)
    rw [ENNReal.tsum_mul_left, tsum_add, hs fun m => φ m ^ 2]
    ring
  calc _ ≤ ∑' n, (4 * ∑' m, φ m ^ 2) * ∑' m, (A m * B (n - m)) ^ 2 :=
        tsum_le_tsum fun n => (tsum_mul_sq_le _ _).trans (by gcongr; exact h1 n)
    _ = _ := by
        rw [ENNReal.tsum_mul_left, tsum_comm, ← ENNReal.tsum_mul_right]
        congr 2
        funext m
        simp only [mul_pow]
        rw [ENNReal.tsum_mul_left]
        exact congrArg _ ((Equiv.subRight m).tsum_eq fun l => B l ^ 2)

end Sobolev
