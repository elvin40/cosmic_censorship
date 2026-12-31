import Interior.Selection

/-! # Brouwer's fixed point theorem (Milnor–Rogers proof)

Mathlib has no Brouwer theorem and no topological degree at the pinned version. The proof here uses
the change of variables formula: for a `C¹` retraction `f` of the ball onto the sphere, the volume of
the image of `x + t (f x - x)` is a polynomial in `t`, constant for small `t`, and zero for `t = 1`. -/

namespace Interior
open Metric Set MeasureTheory Module

section Euclid
variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F] [FiniteDimensional ℝ F]

/-- `t ↦ det (1 + tA)` is a polynomial of degree at most `dim F`; its value at 1 is a fixed
combination of its values at given nodes. -/
lemma det_interp (v : Fin (finrank ℝ F + 1) → ℝ) (hv : Function.Injective v) :
    ∃ w : Fin (finrank ℝ F + 1) → ℝ, ∑ i, w i = 1 ∧ ∀ A : F →L[ℝ] F,
      (1 + A).det = ∑ i, w i * (1 + v i • A).det := by
  classical
  refine ⟨fun i => (Lagrange.basis Finset.univ v i).eval 1, ?_, fun A => ?_⟩
  · rw [← Polynomial.eval_finsetSum, Lagrange.sum_basis hv.injOn Finset.univ_nonempty,
      Polynomial.eval_one]
  · let b := finBasis ℝ F
    let N := LinearMap.toMatrix b b (A : F →ₗ[ℝ] F)
    let q : Polynomial ℝ := ((Polynomial.X : Polynomial ℝ) • N.map Polynomial.C +
      (1 : Matrix _ _ ℝ).map Polynomial.C).det
    have hq : ∀ t : ℝ, (1 + t • A).det = q.eval t := fun t => by
      have h1 : (1 + t • A).det = (1 + t • N).det := by
        rw [ContinuousLinearMap.det, ← LinearMap.det_toMatrix b]
        congr 1
        simp only [N]
        rw [← map_smul, ← LinearMap.toMatrix_one b, ← map_add]
        rfl
      rw [h1, show q.eval t = Polynomial.evalRingHom t q from rfl, RingHom.map_det]
      congr 1
      ext i j
      by_cases hij : i = j <;> simp [hij, add_comm, mul_comm t]
    have hdeg : q.degree < (Finset.univ : Finset (Fin (finrank ℝ F + 1))).card := by
      refine lt_of_le_of_lt Polynomial.degree_le_natDegree ?_
      have := Polynomial.natDegree_det_X_add_C_le N 1
      simp only [Fintype.card_fin] at this
      simp only [Finset.card_univ, Fintype.card_fin]
      exact_mod_cast Nat.lt_succ_of_le this
    have h2 := Lagrange.eq_interpolate (f := q) (s := Finset.univ) (v := v) hv.injOn hdeg
    have h3 := congrArg (Polynomial.eval 1) h2
    rw [Lagrange.interpolate_apply, Polynomial.eval_finsetSum] at h3
    have h4 := hq 1
    rw [one_smul] at h4
    rw [h4, h3]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Polynomial.eval_mul, Polynomial.eval_C, hq, mul_comm]

omit [FiniteDimensional ℝ F] in
/-- Extension by zero of a Lipschitz map that vanishes on the unit sphere. -/
lemma lip_extend {g : F → F} {L : ℝ} (hL : 0 ≤ L)
    (hg : ∀ x ∈ closedBall (0 : F) 1, ∀ y ∈ closedBall (0 : F) 1, ‖g x - g y‖ ≤ L * ‖x - y‖)
    (h0 : ∀ x, ‖x‖ = 1 → g x = 0) (hout : ∀ x, 1 < ‖x‖ → g x = 0) (x y : F) :
    ‖g x - g y‖ ≤ L * ‖x - y‖ := by
  have key : ∀ x y : F, ‖x‖ ≤ 1 → 1 < ‖y‖ → ‖g x - g y‖ ≤ L * ‖x - y‖ := by
    intro x y hx hy
    have hc : ContinuousOn (fun t : ℝ => ‖x + t • (y - x)‖) (Icc 0 1) := by fun_prop
    obtain ⟨t, ht, hts⟩ := intermediate_value_Icc zero_le_one hc
      (show (1 : ℝ) ∈ Icc _ _ by simpa using ⟨hx, hy.le⟩)
    simp only at hts
    have h1 := hg x (by simpa using hx) (x + t • (y - x)) (by simp [hts])
    rw [h0 _ hts] at h1
    rw [hout y hy]
    refine h1.trans (mul_le_mul_of_nonneg_left ?_ hL)
    rw [sub_add_cancel_left, norm_neg, norm_smul, Real.norm_of_nonneg ht.1, norm_sub_rev x y]
    exact mul_le_of_le_one_left (norm_nonneg _) ht.2
  rcases le_or_gt ‖x‖ 1 with hx | hx <;> rcases le_or_gt ‖y‖ 1 with hy | hy
  · exact hg x (by simpa using hx) y (by simpa using hy)
  · exact key x y hx hy
  · rw [norm_sub_rev, norm_sub_rev x y]; exact key y x hy hx
  · rw [hout x hx, hout y hy]; simpa using mul_nonneg hL (norm_nonneg (x - y))

/-- There is no `C¹` retraction of the closed unit ball onto the unit sphere. -/
theorem no_retraction (f : F → F) (U : Set F) (hU : IsOpen U) (hBU : closedBall (0 : F) 1 ⊆ U)
    (hf : ContDiffOn ℝ 1 f U) (h1 : ∀ x ∈ closedBall (0 : F) 1, ‖f x‖ = 1)
    (h2 : ∀ x, ‖x‖ = 1 → f x = x) : False := by
  classical
  borelize F
  let μ : Measure F := Measure.addHaar
  obtain ⟨L', hL'⟩ := ((hf.mono hBU).sub contDiffOn_id).exists_lipschitzOnWith one_ne_zero
    (convex_closedBall _ _) (isCompact_closedBall _ _)
  set L : ℝ := NNReal.toReal L' with hLdef
  have hL : 0 ≤ L := L'.2
  let g : F → F := fun x => if ‖x‖ ≤ 1 then f x - x else 0
  have hgin : ∀ x, ‖x‖ ≤ 1 → g x = f x - x := fun x hx => ite_eq_left hx
  have hgout : ∀ x, 1 < ‖x‖ → g x = 0 := fun x hx => ite_eq_right (not_le.2 hx)
  have hg0 : ∀ x, ‖x‖ = 1 → g x = 0 := fun x hx => by rw [hgin x hx.le, h2 x hx, sub_self]
  have hlip := lip_extend hL (g := g) (fun x hx y hy => by
    have := hL'.dist_le_mul x hx y hy
    rw [dist_eq_norm, dist_eq_norm] at this
    rw [hgin x (by simpa using hx), hgin y (by simpa using hy)]
    exact this) hg0 hgout
  let B : F → F →L[ℝ] F := fun x => fderiv ℝ f x - 1
  have hball : ball (0 : F) 1 ⊆ closedBall 0 1 := ball_subset_closedBall
  have hfd : ∀ x ∈ ball (0 : F) 1, HasFDerivAt f (fderiv ℝ f x) x := fun x hx =>
    ((hf.differentiableOn one_ne_zero).differentiableAt (hU.mem_nhds (hBU (hball hx)))).hasFDerivAt
  have hgd : ∀ x ∈ ball (0 : F) 1, HasFDerivAt g (B x) x := fun x hx => by
    refine ((hfd x hx).sub (hasFDerivAt_id x)).congr_of_eventuallyEq ?_
    filter_upwards [isOpen_ball.mem_nhds hx] with y hy
    exact hgin y (by simpa using (hball hy))
  have hBL : ∀ x ∈ ball (0 : F) 1, ‖B x‖ ≤ L := fun x hx =>
    (hgd x hx).le_of_lip hL (Filter.Eventually.of_forall fun y => hlip y x)
  set t₀ : ℝ := 1 / (2 * (L + 1)) with ht₀
  have ht₀pos : 0 < t₀ := by positivity
  have ht₀L : t₀ * L ≤ 1 / 2 := by
    rw [ht₀, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]; linarith
  have ht₀1 : t₀ < 1 := by
    rw [ht₀, div_lt_one (by positivity)]; linarith
  -- determinant is positive for small `t`
  have hdet : ∀ x ∈ ball (0 : F) 1, ∀ t, 0 ≤ t → t ≤ t₀ → 0 < (1 + t • B x).det := by
    intro x hx t ht0 ht
    have hne : ∀ s ∈ Icc 0 t, (1 + s • B x).det ≠ 0 := by
      intro s hs hzero
      obtain ⟨y, hy, hy0⟩ := (Submodule.ne_bot_iff _).1 (LinearMap.det_eq_zero_iff_ker_ne_bot.1 hzero)
      have h3 : y + s • B x y = 0 := by simpa using hy
      have h4 : ‖y‖ = s * ‖B x y‖ := by
        have h5 := congrArg norm (eq_neg_of_add_eq_zero_left h3)
        rwa [norm_neg, norm_smul, Real.norm_of_nonneg hs.1] at h5
      have h5 : s * ‖B x y‖ ≤ t₀ * (L * ‖y‖) := by
        have := (B x).le_of_opNorm_le (hBL x hx) y
        exact mul_le_mul (hs.2.trans ht) this (norm_nonneg _) ht₀pos.le
      have h6 := norm_pos_iff.2 hy0
      nlinarith
    by_contra hcon
    push Not at hcon
    have hc : ContinuousOn (fun s : ℝ => (1 + s • B x).det) (Icc 0 t) := by
      refine (ContinuousLinearMap.continuous_det.comp ?_).continuousOn
      fun_prop
    obtain ⟨s, hs, hs0⟩ := intermediate_value_Icc' ht0 hc
      (show (0 : ℝ) ∈ Icc _ _ by
        refine ⟨hcon, ?_⟩
        simp [ContinuousLinearMap.det])
    exact hne s hs hs0
  -- the image of the open ball is the open ball, for small `t`
  have himg : ∀ t, 0 < t → t ≤ t₀ → InjOn (fun x => x + t • g x) (ball 0 1) ∧
      (fun x => x + t • g x) '' ball 0 1 = ball 0 1 := by
    intro t ht0 ht
    have htL : t * L ≤ 1 / 2 := (mul_le_mul_of_nonneg_right ht hL).trans ht₀L
    constructor
    · intro x _ y _ hxy
      simp only at hxy
      have h3 : x - y = t • (g y - g x) := by
        rw [smul_sub, sub_eq_sub_iff_add_eq_add, hxy, add_comm]
      have h4 : ‖x - y‖ ≤ t * (L * ‖x - y‖) := by
        calc ‖x - y‖ = t * ‖g y - g x‖ := by
              conv_lhs => rw [h3]
              rw [norm_smul, Real.norm_of_nonneg ht0.le]
          _ ≤ t * (L * ‖y - x‖) := by gcongr; exact hlip y x
          _ = _ := by rw [norm_sub_rev]
      have h5 : ‖x - y‖ ≤ 0 := by nlinarith [norm_nonneg (x - y)]
      exact sub_eq_zero.1 (norm_le_zero_iff.1 h5)
    · apply Subset.antisymm
      · rintro _ ⟨x, hx, rfl⟩
        have hx1 : ‖x‖ < 1 := by simpa using hx
        have h3 : x + t • g x = (1 - t) • x + t • f x := by
          rw [hgin x hx1.le, smul_sub, sub_smul, one_smul]; abel
        have h4 := norm_add_le ((1 - t) • x) (t • f x)
        have h6 : 0 < 1 - t := by linarith
        rw [norm_smul, norm_smul, h1 x (hball hx), Real.norm_of_nonneg ht0.le,
          Real.norm_of_nonneg h6.le] at h4
        simp only [mem_ball, dist_zero_right, h3]
        nlinarith
      · intro y hy
        have hy1 : ‖y‖ < 1 := by simpa using hy
        have hcon : ContractingWith (1 / 2 : NNReal) (fun x => y - t • g x) := by
          refine ⟨by rw [← NNReal.coe_lt_coe]; norm_num, LipschitzWith.of_dist_le_mul fun a b => ?_⟩
          rw [dist_eq_norm, dist_eq_norm]
          have h3 : y - t • g a - (y - t • g b) = t • (g b - g a) := by rw [smul_sub]; abel
          rw [h3, norm_smul, Real.norm_of_nonneg ht0.le]
          have h4 := mul_le_mul_of_nonneg_left (hlip b a) ht0.le
          rw [norm_sub_rev b a] at h4
          have h5 := mul_le_mul_of_nonneg_right htL (norm_nonneg (a - b))
          have h6 : ((1 / 2 : NNReal) : ℝ) = 1 / 2 := by norm_num
          rw [h6]; linarith
        have hfix := hcon.fixedPoint_isFixedPt
        set x := ContractingWith.fixedPoint _ hcon with hx
        have h3 : x + t • g x = y := by
          have h4 : y - t • g x = x := hfix
          rw [← eq_sub_iff_add_eq, h4]
        refine ⟨x, ?_, h3⟩
        by_contra hxb
        have hxb' : 1 ≤ ‖x‖ := by simpa using hxb
        have h5 : g x = 0 := by
          rcases hxb'.eq_or_lt with h6 | h6
          · exact hg0 x h6.symm
          · exact hgout x h6
        rw [h5, smul_zero, add_zero] at h3
        rw [h3] at hxb'
        linarith
  -- the integral of the determinant is the volume, for small `t`
  have hint : ∀ t, 0 < t → t ≤ t₀ →
      ∫ x in ball (0 : F) 1, (1 + t • B x).det ∂μ = μ.real (ball 0 1) := by
    intro t ht0 ht
    obtain ⟨hinj, him⟩ := himg t ht0 ht
    have h3 := integral_image_eq_integral_abs_det_fderiv_smul μ measurableSet_ball
      (f := fun x => x + t • g x) (f' := fun x => 1 + t • B x)
      (fun x hx => ((hasFDerivAt_id x).add ((hgd x hx).const_smul t)).hasFDerivWithinAt)
      hinj (fun _ => (1 : ℝ))
    rw [him] at h3
    simp only [smul_eq_mul, mul_one, setIntegral_const] at h3
    rw [h3]
    exact setIntegral_congr_fun measurableSet_ball fun x hx =>
      (abs_of_pos (hdet x hx t ht0.le ht)).symm
  -- the determinant is zero for `t = 1`
  have hzero : ∀ x ∈ ball (0 : F) 1, (1 + B x).det = 0 := by
    intro x hx
    have h3 : (1 : F →L[ℝ] F) + B x = fderiv ℝ f x := by simp [B]
    rw [h3]
    by_contra hne
    have hsurj : Function.Surjective (fderiv ℝ f x : F →ₗ[ℝ] F) := by
      have := (LinearMap.isUnit_iff_isUnit_det (fderiv ℝ f x : F →ₗ[ℝ] F)).2 (isUnit_iff_ne_zero.2 hne)
      exact ((Module.End.isUnit_iff _).1 this).2
    obtain ⟨v, hv⟩ := hsurj (f x)
    have h4 := (hfd x hx).norm_sq
    have h5 : HasFDerivAt (fun y => ‖f y‖ ^ 2) (0 : F →L[ℝ] ℝ) x := by
      refine (hasFDerivAt_const (1 : ℝ) x).congr_of_eventuallyEq ?_
      filter_upwards [isOpen_ball.mem_nhds hx] with y hy
      rw [h1 y (hball hy)]; norm_num
    have h6 := congrArg (fun A : F →L[ℝ] ℝ => A v) (h4.unique h5)
    have h7 : fderiv ℝ f x v = f x := hv
    have h8 : 2 * inner ℝ (f x) (fderiv ℝ f x v) = 0 := by simpa using h6
    rw [h7, real_inner_self_eq_norm_sq, h1 x (hball hx)] at h8
    norm_num at h8
  -- interpolation
  set n := finrank ℝ F
  let v : Fin (n + 1) → ℝ := fun i => t₀ / ((i : ℕ) + 1)
  have hv : Function.Injective v := fun i j hij => by
    simp only [v] at hij
    rw [div_eq_div_iff (by positivity) (by positivity)] at hij
    have := mul_left_cancel₀ ht₀pos.ne' hij
    exact Fin.ext (by exact_mod_cast (add_right_cancel this).symm)
  have hvpos : ∀ i, 0 < v i ∧ v i ≤ t₀ := fun i =>
    ⟨by positivity, div_le_self ht₀pos.le (by linarith [Nat.cast_nonneg (α := ℝ) (i : ℕ)])⟩
  obtain ⟨w, hw1, hw⟩ := det_interp v hv
  have hBc : ContinuousOn B (closedBall 0 1) :=
    ((hf.continuousOn_fderiv_of_isOpen hU le_rfl).mono hBU).sub continuousOn_const
  have hI : ∀ i, IntegrableOn (fun x => w i * (1 + v i • B x).det) (ball 0 1) μ := fun i => by
    refine IntegrableOn.mono_set (ContinuousOn.integrableOn_compact (isCompact_closedBall _ _) ?_) hball
    exact continuousOn_const.mul (ContinuousLinearMap.continuous_det.comp_continuousOn
      (continuousOn_const.add (hBc.const_smul (v i))))
  have hfin : ∫ x in ball (0 : F) 1, (1 + B x).det ∂μ = μ.real (ball 0 1) := by
    calc _ = ∫ x in ball (0 : F) 1, ∑ i, w i * (1 + v i • B x).det ∂μ := by
          exact integral_congr_ae (Filter.Eventually.of_forall fun x => hw (B x))
      _ = ∑ i, ∫ x in ball (0 : F) 1, w i * (1 + v i • B x).det ∂μ :=
          integral_finsetSum _ fun i _ => hI i
      _ = ∑ i, w i * μ.real (ball 0 1) := by
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [integral_const_mul, hint _ (hvpos i).1 (hvpos i).2]
      _ = _ := by rw [← Finset.sum_mul, hw1, one_mul]
  rw [setIntegral_congr_fun measurableSet_ball hzero] at hfin
  have hpos : 0 < μ.real (ball (0 : F) 1) :=
    ENNReal.toReal_pos (measure_ball_pos μ _ one_pos).ne' measure_ball_lt_top.ne
  simp at hfin
  linarith

/-- A smooth map of the closed unit ball into the open unit ball has a fixed point. -/
lemma brouwer_smooth (h : F → F) (hh : ContDiff ℝ 1 h)
    (hb : ∀ x ∈ closedBall (0 : F) 1, ‖h x‖ < 1) : ∃ x ∈ closedBall (0 : F) 1, h x = x := by
  by_contra hcon
  push Not at hcon
  let v : F → F := fun x => x - h x
  let a : F → ℝ := fun x => ‖v x‖ ^ 2
  let b : F → ℝ := fun x => inner ℝ x (v x)
  let q : F → ℝ := fun x => b x ^ 2 + a x * (1 - ‖x‖ ^ 2)
  let l : F → ℝ := fun x => (-b x + √(q x)) / a x
  have hv : ContDiff ℝ 1 v := contDiff_id.sub hh
  have ha : ContDiff ℝ 1 a := hv.norm_sq ℝ
  have hbc : ContDiff ℝ 1 b := contDiff_id.inner ℝ hv
  have hq : ContDiff ℝ 1 q := (hbc.pow 2).add (ha.mul (contDiff_const.sub (contDiff_id.norm_sq ℝ)))
  have hapos : ∀ x ∈ closedBall (0 : F) 1, 0 < a x := fun x hx => by
    have : v x ≠ 0 := sub_ne_zero.2 (hcon x hx).symm
    positivity
  have hbpos : ∀ x, ‖x‖ = 1 → 0 < b x := fun x hx => by
    have h1 := hb x (by simp [hx])
    have h2 := real_inner_le_norm x (h x)
    simp only [b, v, inner_sub_right, real_inner_self_eq_norm_sq]
    rw [hx] at h2 ⊢
    linarith
  have hqpos : ∀ x ∈ closedBall (0 : F) 1, 0 < q x := fun x hx => by
    have h1 : ‖x‖ ≤ 1 := by simpa using hx
    rcases h1.eq_or_lt with h2 | h2
    · have := hbpos x h2
      simp only [q, h2]; norm_num; positivity
    · have h3 : 0 < 1 - ‖x‖ ^ 2 := by nlinarith [norm_nonneg x]
      have := hapos x hx
      simp only [q]; positivity
  refine no_retraction (fun x => x + l x • v x) ({x | 0 < a x} ∩ {x | 0 < q x})
    ((isOpen_lt continuous_const ha.continuous).inter (isOpen_lt continuous_const hq.continuous))
    (fun x hx => ⟨hapos x hx, hqpos x hx⟩) ?_ ?_ ?_
  · refine contDiffOn_id.add (ContDiffOn.smul (ContDiffOn.div ?_ ha.contDiffOn
      fun x hx => ne_of_gt hx.1) hv.contDiffOn)
    exact hbc.contDiffOn.neg.add (hq.contDiffOn.sqrt fun x hx => ne_of_gt hx.2)
  · intro x hx
    have h1 := hapos x hx
    have h2 := Real.sq_sqrt (hqpos x hx).le
    have h3 : ‖x + l x • v x‖ ^ 2 = 1 := by
      rw [norm_add_sq_real, inner_smul_right, norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
      show ‖x‖ ^ 2 + 2 * (l x * b x) + l x ^ 2 * a x = 1
      have h4 : l x * a x = -b x + √(q x) := div_mul_cancel₀ _ h1.ne'
      have h5 : a x * (‖x‖ ^ 2 + 2 * (l x * b x) + l x ^ 2 * a x - 1) = 0 := by
        have : a x * (‖x‖ ^ 2 + 2 * (l x * b x) + l x ^ 2 * a x - 1)
            = (l x * a x + b x) ^ 2 - (b x ^ 2 + a x * (1 - ‖x‖ ^ 2)) := by ring
        rw [this, h4]
        have h6 : (-b x + √(q x) + b x) ^ 2 = √(q x) ^ 2 := by ring
        rw [h6, h2]; simp only [q]; ring
      have := (mul_eq_zero.1 h5).resolve_left h1.ne'
      linarith
    exact (sq_eq_sq₀ (norm_nonneg _) zero_le_one).1 (by rw [h3]; norm_num)
  · intro x hx
    have h1 := hbpos x hx
    have h2 : q x = b x ^ 2 := by simp only [q, hx]; ring
    have h3 : l x = 0 := by
      simp only [l]; rw [h2, Real.sqrt_sq h1.le]; simp
    simp only [h3, zero_smul, add_zero]

/-- A continuous map of `F` into the closed unit ball has a fixed point. -/
lemma brouwer_euclid (g : F → F) (hg : Continuous g) (hb : ∀ x, ‖g x‖ ≤ 1) : ∃ x, g x = x := by
  by_contra hcon
  push Not at hcon
  obtain ⟨x₀, -, hx₀⟩ := (isCompact_closedBall (0 : F) 1).exists_isMinOn
    ⟨0, by simp⟩ (f := fun x => ‖g x - x‖) (by fun_prop)
  set m := ‖g x₀ - x₀‖ with hm
  have hmpos : 0 < m := norm_pos_iff.2 (sub_ne_zero.2 (hcon x₀))
  set η := m / 2 with hη
  have hηpos : 0 < η := by positivity
  obtain ⟨h, h1, h2, -⟩ := hg.exists_contDiff_approx 1 (ε := fun _ => η) (by fun_prop)
    (fun _ => hηpos)
  have h3 : ∀ x, ‖h x‖ < 1 + η := fun x => by
    have a1 := h2 x
    rw [dist_eq_norm] at a1
    have a2 := norm_add_le (g x) (h x - g x)
    rw [add_sub_cancel] at a2
    linarith [hb x]
  obtain ⟨x, hx, hfx⟩ := brouwer_smooth (fun x => (1 + η)⁻¹ • h x)
    (contDiff_const.smul (by exact_mod_cast h1)) (fun x _ => by
      rw [norm_smul, Real.norm_of_nonneg (by positivity), inv_mul_lt_iff₀ (by positivity)]
      simpa using h3 x)
  have h4 : h x = (1 + η) • x := by
    conv_rhs => rw [← hfx]
    rw [smul_smul, mul_inv_cancel₀ (by positivity), one_smul]
  have h5 : ‖x‖ ≤ 1 := by simpa using hx
  have h6 : ‖g x - x‖ < m := by
    have a1 := h2 x
    rw [dist_eq_norm, norm_sub_rev] at a1
    have a2 : g x - x = (g x - h x) + η • x := by rw [h4, add_smul, one_smul]; abel
    rw [a2]
    refine (norm_add_le _ _).trans_lt ?_
    rw [norm_smul, Real.norm_of_nonneg hηpos.le]
    nlinarith
  exact absurd (hx₀ hx) (not_le.2 h6)

end Euclid

/-- **Brouwer's fixed point theorem** for closed balls in a finite-dimensional normed space. -/
theorem brouwer (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E] :
    BrouwerProperty E := by
  intro R hR φ hφ hφb
  let f : BoundedContinuousFunction (closedBall (0 : E) R) E :=
    BoundedContinuousFunction.ofNormedAddCommGroup (fun b => φ b)
      (continuousOn_iff_continuous_domRestrict.1 hφ) R fun b => by simpa using hφb b.2
  obtain ⟨g, hgn, hgf⟩ :=
    BoundedContinuousFunction.exists_norm_eq_domRestrict_eq isClosed_closedBall ℝ f
  have hgb : ∀ b, ‖g b‖ ≤ R := fun b =>
    (g.norm_coe_le_norm b).trans (hgn.trans_le
      (BoundedContinuousFunction.norm_ofNormedAddCommGroup_le _ hR.le _))
  have hgφ : ∀ b ∈ closedBall (0 : E) R, g b = φ b := fun b hb =>
    congrArg (fun F : BoundedContinuousFunction (closedBall (0 : E) R) E => F ⟨b, hb⟩) hgf
  let T := toEuclidean (E := E)
  set c : ℝ := ‖T.toContinuousLinearMap‖ * R + 1 with hc
  have hcpos : 0 < c := by positivity
  obtain ⟨y, hy⟩ := brouwer_euclid (fun y => c⁻¹ • T (g (T.symm (c • y))))
    (by have := g.continuous; fun_prop) (fun y => by
      rw [norm_smul, Real.norm_of_nonneg (by positivity), inv_mul_le_iff₀ hcpos, mul_one]
      have h1 := T.toContinuousLinearMap.le_opNorm (g (T.symm (c • y)))
      have h2 := mul_le_mul_of_nonneg_left (hgb (T.symm (c • y))) (norm_nonneg T.toContinuousLinearMap)
      have h3 : ‖T (g (T.symm (c • y)))‖ ≤ ‖T.toContinuousLinearMap‖ * ‖g (T.symm (c • y))‖ := h1
      linarith)
  have h1 : g (T.symm (c • y)) = T.symm (c • y) := by
    apply T.injective
    rw [T.apply_symm_apply]
    conv_rhs => rw [← hy]
    rw [smul_smul, mul_inv_cancel₀ hcpos.ne', one_smul]
  have h2 : T.symm (c • y) ∈ closedBall (0 : E) R := by
    rw [mem_closedBall, dist_zero_right, ← h1]; exact hgb _
  exact ⟨_, h2, by rw [← hgφ _ h2, h1]⟩

end Interior
