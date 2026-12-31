import Interior.Splitting

/-! # The splitting on a real Hilbert space from one two-level estimate

Input: `‖Tⁿu‖ ≤ a‖u‖ + C‖ιu‖` for one `n ≥ 1`, with `a < ρⁿ` and `ι` compact, and no multiplier of
modulus `ρ`. This is the statement (3.6) for `Sⁿ`. Neither Nussbaum's formula nor the essential
spectral radius is used. -/

namespace Interior
open Metric Set Filter Topology Module

section Compact
variable {H W : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H]
  [NormedAddCommGroup W] [NormedSpace ℝ W]

omit [CompleteSpace H] in
/-- A compact operator is small on the orthogonal complement of a finite-dimensional space. -/
lemma compact_small (ι : H →L[ℝ] W) (hι : IsCompactOperator ι) {δ : ℝ} (hδ : 0 < δ) :
    ∃ V : Submodule ℝ H, FiniteDimensional ℝ V ∧ ∀ u ∈ Vᗮ, ‖ι u‖ ≤ δ * ‖u‖ := by
  by_contra hcon
  push Not at hcon
  obtain ⟨f, hf1, hf2⟩ := exists_seq_of_forall_finset_exists
    (fun x : H => ‖x‖ = 1 ∧ δ < ‖ι x‖) (fun x y => inner ℝ x y = 0) fun s _ => by
      obtain ⟨u, hu, hu'⟩ := hcon (Submodule.span ℝ (s : Set H))
        (FiniteDimensional.span_of_finite ℝ s.finite_toSet)
      have hu0 : 0 < ‖u‖ := by
        rw [norm_pos_iff]; rintro rfl; simp at hu'
      refine ⟨‖u‖⁻¹ • u, ⟨?_, ?_⟩, fun x hx => ?_⟩
      · rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hu0.ne']
      · rw [map_smul, norm_smul, norm_inv, norm_norm, lt_inv_mul_iff₀ hu0]; linarith
      · rw [inner_smul_right, (Submodule.mem_orthogonal _ _).1 hu x (Submodule.subset_span hx),
          mul_zero]
  obtain ⟨S, hS, hfS⟩ := hι.image_closedBall_subset_compact 1
  obtain ⟨y, -, φ, hφ, hlim⟩ := hS.tendsto_subseq
    (x := fun n => ι (f n)) fun n => hfS ⟨f n, by simp [(hf1 n).1], rfl⟩
  obtain ⟨N, hN⟩ := Metric.cauchySeq_iff'.1 hlim.cauchySeq (δ / 2) (by positivity)
  let g : ℕ → H := fun i => f (φ (N + i))
  have hg : ∀ i j, inner ℝ (g i) (g j) = if i = j then (1 : ℝ) else 0 := fun i j => by
    rcases lt_trichotomy i j with h | h | h
    · rw [ite_eq_right h.ne]; exact hf2 _ _ (hφ (by omega))
    · subst h; rw [ite_eq_left rfl, real_inner_self_eq_norm_sq, (hf1 _).1]; norm_num
    · rw [ite_eq_right h.ne', real_inner_comm]; exact hf2 _ _ (hφ (by omega))
  have hsum : ∀ M : ℕ, ‖∑ i ∈ Finset.range M, g i‖ ^ 2 = M := fun M => by
    rw [← real_inner_self_eq_norm_sq, sum_inner]
    simp only [inner_sum, hg]
    rw [Finset.sum_congr rfl fun i hi => by rw [Finset.sum_ite_eq, ite_eq_left hi]]
    simp
  have hlow : ∀ M : ℕ, (M : ℝ) * (δ / 2) ≤ ‖ι (∑ i ∈ Finset.range M, g i)‖ := fun M => by
    have e1 : ι (∑ i ∈ Finset.range M, g i)
        = (M : ℝ) • ι (g 0) + ∑ i ∈ Finset.range M, (ι (g i) - ι (g 0)) := by
      rw [map_sum, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, Nat.cast_smul_eq_nsmul]
      abel
    have e2 : ‖∑ i ∈ Finset.range M, (ι (g i) - ι (g 0))‖ ≤ M * (δ / 2) := by
      refine (norm_sum_le_of_le _ (fun i _ => ?_)).trans (by simp : ∑ i ∈ Finset.range M, δ / 2 ≤ _)
      have := (hN (N + i) (by omega)).le
      rwa [dist_eq_norm] at this
    have e3 : (M : ℝ) * δ ≤ ‖(M : ℝ) • ι (g 0)‖ := by
      rw [norm_smul, Real.norm_natCast]
      exact mul_le_mul_of_nonneg_left (hf1 _).2.le (Nat.cast_nonneg M)
    rw [e1]
    have e4 := norm_sub_le_norm_add ((M : ℝ) • ι (g 0)) (∑ i ∈ Finset.range M, (ι (g i) - ι (g 0)))
    linarith
  obtain ⟨M, hM⟩ := exists_nat_gt ((2 * ‖ι‖ / δ) ^ 2)
  have hM0 : (0 : ℝ) < M := lt_of_le_of_lt (by positivity) hM
  have h1 := (hlow M).trans (ι.le_opNorm _)
  have h2 := pow_le_pow_left₀ (by positivity) h1 2
  rw [mul_pow, mul_pow, hsum] at h2
  rw [div_pow, div_lt_iff₀ (by positivity)] at hM
  nlinarith

omit [CompleteSpace H] in
/-- A two-level estimate gives "compact plus small". -/
lemma compact_plus_small (A : H →L[ℝ] H) (ι : H →L[ℝ] W) (hι : IsCompactOperator ι) {a b C : ℝ}
    (hC : 0 ≤ C) (ha : 0 ≤ a) (hab : a < b) (h : ∀ u, ‖A u‖ ≤ a * ‖u‖ + C * ‖ι u‖) :
    ∃ K L : H →L[ℝ] H, IsCompactOperator K ∧ A = K + L ∧ ‖L‖ < b := by
  obtain ⟨V, hV, hsm⟩ := compact_small ι hι (δ := (b - a) / (2 * (C + 1)))
    (div_pos (by linarith) (by positivity))
  refine ⟨A * V.starProjection, A * Vᗮ.starProjection, ?_, ?_, ?_⟩
  · exact (((isCompactOperator_id (E := V)).comp_clm V.orthogonalProjectionOnto).clm_comp
      V.subtypeL).clm_comp A
  · ext u
    show A u = A (V.starProjection u) + A (Vᗮ.starProjection u)
    rw [← map_add, Submodule.starProjection_add_starProjection_orthogonal]
  · refine lt_of_le_of_lt (ContinuousLinearMap.opNorm_le_bound _ (M := (a + b) / 2) (by linarith)
      fun u => ?_) (by linarith)
    set v := Vᗮ.starProjection u with hv
    have h1 : ‖v‖ ≤ ‖u‖ := by
      have := Vᗮ.starProjection.le_of_opNorm_le (Vᗮ.starProjection_norm_le) u
      rwa [one_mul] at this
    have h2 := hsm v (Submodule.starProjection_apply_mem _ u)
    have h3 : C * ((b - a) / (2 * (C + 1)) * ‖v‖) ≤ (b - a) / 2 * ‖v‖ := by
      rw [← mul_assoc]
      refine mul_le_mul_of_nonneg_right ?_ (norm_nonneg v)
      rw [mul_div_assoc', div_le_iff₀ (by positivity)]
      nlinarith
    have h4 := mul_le_mul_of_nonneg_left h2 hC
    calc ‖A v‖ ≤ a * ‖v‖ + C * ‖ι v‖ := h v
      _ ≤ (a + b) / 2 * ‖v‖ := by linarith
      _ ≤ _ := by have : 0 ≤ (a + b) / 2 := by linarith
                  gcongr

end Compact

set_option linter.unusedSectionVars false

/-! ## Complexification of a real Hilbert space -/

/-- `H ⊕ iH` with the norm `(‖x‖² + ‖y‖²)^{1/2}`. -/
def Cx (H : Type*) := WithLp 2 (H × H)

namespace Cx
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

noncomputable instance : NormedAddCommGroup (Cx H) := inferInstanceAs (NormedAddCommGroup (WithLp 2 (H × H)))
instance [CompleteSpace H] : CompleteSpace (Cx H) := inferInstanceAs (CompleteSpace (WithLp 2 (H × H)))

def mk (x y : H) : Cx H := WithLp.toLp 2 (x, y)
def re (w : Cx H) : H := (WithLp.ofLp w).1
def im (w : Cx H) : H := (WithLp.ofLp w).2

lemma ext' {w w' : Cx H} (h1 : re w = re w') (h2 : im w = im w') : w = w' :=
  WithLp.ofLp_injective 2 (Prod.ext h1 h2)

@[simp] lemma re_mk (x y : H) : re (mk x y) = x := rfl
@[simp] lemma im_mk (x y : H) : im (mk x y) = y := rfl
@[simp] lemma re_add (w w' : Cx H) : re (w + w') = re w + re w' := rfl
@[simp] lemma im_add (w w' : Cx H) : im (w + w') = im w + im w' := rfl

lemma norm_sq (w : Cx H) : ‖w‖ ^ 2 = ‖re w‖ ^ 2 + ‖im w‖ ^ 2 := WithLp.prod_norm_sq_eq_of_L2 (α := H) (β := H) w

noncomputable instance : SMul ℂ (Cx H) :=
  ⟨fun c w => mk (c.re • re w - c.im • im w) (c.im • re w + c.re • im w)⟩

@[simp] lemma re_smul (c : ℂ) (w : Cx H) : re (c • w) = c.re • re w - c.im • im w := rfl
@[simp] lemma im_smul (c : ℂ) (w : Cx H) : im (c • w) = c.im • re w + c.re • im w := rfl

noncomputable instance : Module ℂ (Cx H) where
  one_smul w := ext' (by simp) (by simp)
  mul_smul a b w := ext' (by simp [sub_smul, add_smul, smul_sub, smul_add, smul_smul]; abel)
    (by simp [sub_smul, add_smul, smul_sub, smul_add, smul_smul]; abel)
  smul_zero a := ext' (by show a.re • (0 : H) - a.im • (0 : H) = 0; simp)
    (by show a.im • (0 : H) + a.re • (0 : H) = 0; simp)
  smul_add a w w' := ext' (by simp only [re_smul, re_add, im_add, smul_add]; abel)
    (by simp only [im_smul, re_add, im_add, smul_add]; abel)
  add_smul a b w := ext' (by simp only [re_smul, re_add, Complex.add_re, Complex.add_im, add_smul]; abel)
    (by simp only [im_smul, im_add, Complex.add_re, Complex.add_im, add_smul]; abel)
  zero_smul w := ext' (by show (0 : ℝ) • re w - (0 : ℝ) • im w = 0; simp)
    (by show (0 : ℝ) • re w + (0 : ℝ) • im w = 0; simp)

noncomputable instance : NormedSpace ℂ (Cx H) where
  norm_smul_le c w := by
    refine le_of_eq ((sq_eq_sq₀ (norm_nonneg _) (by positivity)).1 ?_)
    rw [mul_pow, norm_sq, norm_sq, re_smul, im_smul, norm_sub_sq_real, norm_add_sq_real]
    simp only [norm_smul, mul_pow, Real.norm_eq_abs, sq_abs, inner_smul_left, inner_smul_right]
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp
    ring

lemma norm_re_le (w : Cx H) : ‖re w‖ ≤ ‖w‖ :=
  (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).1 (by rw [norm_sq]; nlinarith [sq_nonneg ‖im w‖])
lemma norm_im_le (w : Cx H) : ‖im w‖ ≤ ‖w‖ :=
  (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).1 (by rw [norm_sq]; nlinarith [sq_nonneg ‖re w‖])

lemma re_rsmul (t : ℝ) (w : Cx H) : re (t • w) = t • re w := by
  refine (re_smul (t : ℂ) w).trans ?_
  rw [Complex.ofReal_re, Complex.ofReal_im, zero_smul, sub_zero]
lemma im_rsmul (t : ℝ) (w : Cx H) : im (t • w) = t • im w := by
  refine (im_smul (t : ℂ) w).trans ?_
  rw [Complex.ofReal_re, Complex.ofReal_im, zero_smul, zero_add]

noncomputable def reL : Cx H →L[ℝ] H :=
  LinearMap.mkContinuous ⟨⟨re, re_add⟩, re_rsmul⟩ 1 fun w => by simpa using norm_re_le w
noncomputable def imL : Cx H →L[ℝ] H :=
  LinearMap.mkContinuous ⟨⟨im, im_add⟩, im_rsmul⟩ 1 fun w => by simpa using norm_im_le w
/-- `x ↦ x + 0i`. -/
noncomputable def inc : H →L[ℝ] Cx H :=
  LinearMap.mkContinuous ⟨⟨fun x => mk x 0, fun x y => ext' (by simp) (by simp)⟩,
    fun t x => ext' (by simp [re_rsmul]) (by simp [im_rsmul])⟩ 1 fun x => by
      have : ‖mk x (0 : H)‖ ^ 2 = ‖x‖ ^ 2 := by rw [norm_sq]; simp
      rw [one_mul]
      exact ((sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 this).le
/-- Complex conjugation. -/
noncomputable def conj : Cx H →L[ℝ] Cx H :=
  LinearMap.mkContinuous ⟨⟨fun w => mk (re w) (-im w), fun x y => ext' (by simp) (by simp; abel)⟩,
    fun t x => ext' (by simp [re_rsmul]) (by simp [im_rsmul])⟩ 1 fun w => by
      have : ‖mk (re w) (-im w)‖ ^ 2 = ‖w‖ ^ 2 := by rw [norm_sq, norm_sq w]; simp
      rw [one_mul]
      exact ((sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 this).le

/-- The complex-linear extension of a real operator. -/
noncomputable def lift (A : H →L[ℝ] H) : Cx H →L[ℂ] Cx H :=
  LinearMap.mkContinuous ⟨⟨fun w => mk (A (re w)) (A (im w)), fun x y => ext' (by simp) (by simp)⟩,
    fun c w => ext' (by simp) (by simp)⟩ ‖A‖ fun w => by
      refine (sq_le_sq₀ (norm_nonneg _) (by positivity)).1 ?_
      show ‖mk (A (re w)) (A (im w))‖ ^ 2 ≤ _
      rw [mul_pow, norm_sq, norm_sq, mul_add, ← mul_pow, ← mul_pow]
      exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) (A.le_opNorm _) 2)
        (pow_le_pow_left₀ (norm_nonneg _) (A.le_opNorm _) 2)

@[simp] lemma re_lift (A : H →L[ℝ] H) (w : Cx H) : re (lift A w) = A (re w) := rfl
@[simp] lemma im_lift (A : H →L[ℝ] H) (w : Cx H) : im (lift A w) = A (im w) := rfl

lemma norm_lift (A : H →L[ℝ] H) : ‖lift A‖ ≤ ‖A‖ := LinearMap.mkContinuous_norm_le _ (norm_nonneg _) _

lemma lift_pow (A : H →L[ℝ] H) (m : ℕ) : (lift A) ^ m = lift (A ^ m) := by
  induction m with
  | zero => ext w; exact ext' rfl rfl
  | succ m ih => rw [pow_succ, ih, pow_succ]; ext w; exact ext' rfl rfl

lemma lift_add (A B : H →L[ℝ] H) : lift (A + B) = lift A + lift B := by
  ext w; exact ext' rfl rfl

lemma lift_compact {K : H →L[ℝ] H} (hK : IsCompactOperator K) : IsCompactOperator (lift K) := by
  have h1 : IsCompactOperator (fun w : Cx H => inc (K (reL w))) := (hK.comp_clm reL).clm_comp inc
  have h2 : IsCompactOperator (fun w : Cx H => Complex.I • inc (K (imL w))) :=
    ((hK.comp_clm imL).clm_comp inc).continuous_comp (continuous_const_smul Complex.I)
  refine cast (congrArg IsCompactOperator ?_) (h1.add h2)
  funext w
  refine ext' ?_ ?_
  · show K (re w) + ((0 : ℝ) • K (im w) - (1 : ℝ) • (0 : H)) = K (re w); simp
  · show (0 : H) + ((1 : ℝ) • K (im w) + (0 : ℝ) • (0 : H)) = K (im w); simp

end Cx

/-- "`T` has no multiplier of modulus `ρ`", for a real operator, in real terms:
`x + iy` is an eigenvector for `a + ib` exactly if `Tx = ax - by`, `Ty = bx + ay`. -/
def NoMultiplier {H : Type*} [NormedAddCommGroup H] [NormedSpace ℝ H] (T : H →L[ℝ] H) (ρ : ℝ) : Prop :=
  ∀ a b : ℝ, a ^ 2 + b ^ 2 = ρ ^ 2 → ∀ x y : H, T x = a • x - b • y → T y = b • x + a • y →
    x = 0 ∧ y = 0

/-- **Theorem 2, abstract form.** -/
theorem exists_split {H W : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] [CompleteSpace H]
    [NormedAddCommGroup W] [NormedSpace ℝ W] (T : H →L[ℝ] H) (ι : H →L[ℝ] W)
    (hι : IsCompactOperator ι) {ρ : ℝ} (hρ : 0 < ρ) (hne : NoMultiplier T ρ)
    {n : ℕ} (hn : 0 < n) {a C : ℝ} (ha : 0 ≤ a) (hC : 0 ≤ C) (haρ : a < ρ ^ n)
    (h : ∀ u, ‖(T ^ n) u‖ ≤ a * ‖u‖ + C * ‖ι u‖) :
    ∃ P : H →L[ℝ] H, Split T ρ P ∧ FiniteDimensional ℝ P.range := by
  obtain ⟨K, L, hK, hKL, hL⟩ := compact_plus_small (T ^ n) ι hι hC ha haρ h
  obtain ⟨Pc, hPc⟩ := split_complex (Cx.lift T) hρ hn (Cx.lift_compact hK)
    (by rw [Cx.lift_pow, hKL, Cx.lift_add]) ((Cx.norm_lift L).trans_lt hL) fun z w hz hw => by
      have h1 := hne z.re z.im (by rw [← hz, Complex.sq_norm, Complex.normSq_apply]; ring)
        (Cx.re w) (Cx.im w) (by have := congrArg Cx.re hw; simpa using this)
        (by have := congrArg Cx.im hw; simpa using this)
      exact Cx.ext' h1.1 h1.2
  -- `P` commutes with conjugation, so it is real
  have hconj : ∀ w, Cx.conj (Pc w) = Pc (Cx.conj w) :=
    hPc.intertwine hPc Cx.conj fun w => Cx.ext' rfl (map_neg T _).symm
  have hreal : ∀ x : H, Cx.inc (Cx.re (Pc (Cx.inc x))) = Pc (Cx.inc x) := fun x => by
    have h1 : Cx.conj (Cx.inc x) = Cx.inc x := Cx.ext' rfl neg_zero
    have h2 := hconj (Cx.inc x)
    rw [h1] at h2
    have h3 : -Cx.im (Pc (Cx.inc x)) = Cx.im (Pc (Cx.inc x)) := congrArg Cx.im h2
    have h4 : (2 : ℝ) • Cx.im (Pc (Cx.inc x)) = 0 := by
      rw [two_smul]; nth_rewrite 1 [← h3]; exact neg_add_cancel _
    exact Cx.ext' rfl ((smul_eq_zero.1 h4).resolve_left two_ne_zero).symm
  let P : H →L[ℝ] H := (Cx.reL.comp (Pc.restrictScalars ℝ)).comp Cx.inc
  have hTc : ∀ (m : ℕ) w, (((Cx.lift T).restrictScalars ℝ) ^ m) w = Cx.lift (T ^ m) w := fun m w => by
    rw [← Cx.lift_pow]
    induction m generalizing w with
    | zero => rfl
    | succ m ih => rw [pow_succ, pow_succ]; exact ih _
  have hinc : ∀ (m : ℕ) x, Cx.inc ((T ^ m) x) = (((Cx.lift T).restrictScalars ℝ) ^ m) (Cx.inc x) :=
    fun m x => by rw [hTc]; exact Cx.ext' rfl (map_zero (T ^ m)).symm
  have hn1 : ‖(Cx.inc : H →L[ℝ] Cx H)‖ ≤ 1 := LinearMap.mkContinuous_norm_le _ zero_le_one _
  have hincb : ∀ x : H, ‖Cx.inc x‖ ≤ ‖x‖ := fun x => by
    have := Cx.inc.le_of_opNorm_le hn1 x; rwa [one_mul] at this
  have hsplit : Split T ρ P := by
    obtain ⟨r₁, r₂, C', h1, h1ρ, hρ2, hC', hs, hu⟩ := hPc.rates
    refine ⟨fun x => ?_, fun x => ?_, r₁, r₂, C', h1, h1ρ, hρ2, hC', fun m x => ?_, fun m => ?_⟩
    · show Cx.re (Pc (Cx.inc (Cx.re (Pc (Cx.inc x))))) = Cx.re (Pc (Cx.inc x))
      rw [hreal]; exact congrArg Cx.re (hPc.idem (Cx.inc x))
    · have e1 : Cx.inc (T x) = Cx.lift T (Cx.inc x) := Cx.ext' rfl (map_zero T).symm
      show Cx.re (Pc (Cx.inc (T x))) = T (Cx.re (Pc (Cx.inc x)))
      rw [e1]; exact congrArg Cx.re (hPc.comm (Cx.inc x))
    · have e1 := hs m (Cx.inc x)
      have e2 : (((Cx.lift T).restrictScalars ℝ) ^ m) (Cx.inc x - (Pc.restrictScalars ℝ) (Cx.inc x))
          = Cx.inc ((T ^ m) (x - P x)) := by
        rw [hinc, map_sub Cx.inc x (P x)]; exact congrArg _ (congrArg _ (hreal x).symm)
      rw [e2] at e1
      exact (Cx.norm_re_le (Cx.inc ((T ^ m) (x - P x)))).trans (e1.trans
        (mul_le_mul_of_nonneg_left (hincb x) (by positivity)))
    · obtain ⟨V, hV1, hV2, hVb⟩ := hu m
      refine ⟨(Cx.reL.comp V).comp Cx.inc, fun x => ?_, fun x => ?_, fun x => ?_⟩
      · show Cx.re (V (Cx.inc ((T ^ m) x))) = _
        rw [hinc, hV1]; rfl
      · have := congrArg Cx.re (hV2 (Cx.inc x))
        rw [hTc] at this; exact this
      · exact (Cx.norm_re_le _).trans ((hVb _).trans
          (mul_le_mul_of_nonneg_left (hincb x) (by have := h1.trans (h1ρ.trans hρ2); positivity)))
  exact ⟨P, hsplit, hsplit.finite hn hK hKL hL⟩

end Interior
