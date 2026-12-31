import Sobolev.Space

/-! # Embeddings, derivatives, products, commutators, and Rellich's theorem -/

namespace Sobolev.H
open scoped ENNReal

variable {d : Type*} [Fintype d] {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F] [NormedAddCommGroup G] [NormedSpace ℂ G]
  {s s₀ s₁ s₂ t ρ r σ : ℝ}

lemma norm_mult_le {μ : (d → ℤ) → ℂ} {C : ℝ} (hC : 0 ≤ C)
    (hμ : ∀ n, ‖μ n‖ * w n ^ t ≤ C * w n ^ s) (u : H d E s) : ‖mult μ C hμ u‖ ≤ C * ‖u‖ :=
  (mult μ C hμ).le_of_opNorm_le (LinearMap.mkContinuous_norm_le _ hC _) u

/-! ## Embeddings and derivatives -/

lemma emb_aux (h : t ≤ s) (n : d → ℤ) : ‖(1 : ℂ)‖ * w n ^ t ≤ 1 * w n ^ s := by
  rw [norm_one, one_mul, one_mul]; exact Real.rpow_le_rpow_of_exponent_le (one_le_w n) h

/-- The inclusion `H^s ⊂ H^t`, `t ≤ s`. -/
noncomputable def emb (h : t ≤ s) : H d E s →L[ℂ] H d E t := mult (fun _ => 1) 1 (emb_aux h)

@[simp] lemma coef_emb (h : t ≤ s) (u : H d E s) (n : d → ℤ) : coef (emb h u) n = coef u n := by
  rw [emb, coef_mult, one_smul]

lemma norm_emb_le (h : t ≤ s) (u : H d E s) : ‖emb h u‖ ≤ ‖u‖ :=
  (norm_mult_le zero_le_one (emb_aux h) u).trans_eq (one_mul _)

lemma emb_injective (h : t ≤ s) : Function.Injective (emb h : H d E s → H d E t) := fun u v huv =>
  ext fun n => by simpa using congrArg (fun x => coef x n) huv

/-- The symbol `2πi n_i` of `∂_i`. -/
noncomputable def symD (i : d) (n : d → ℤ) : ℂ := 2 * Real.pi * Complex.I * n i

omit [Fintype d] in
lemma norm_symD (i : d) (n : d → ℤ) : ‖symD i n‖ = 2 * Real.pi * |(n i : ℝ)| := by
  rw [symD, norm_mul, norm_mul, norm_mul, Complex.norm_I, Complex.norm_real, Complex.norm_ofNat,
    Real.norm_of_nonneg Real.pi_pos.le, mul_one, ← Complex.ofReal_intCast, Complex.norm_real,
    Real.norm_eq_abs]

lemma norm_symD_le (i : d) (n : d → ℤ) : ‖symD i n‖ ≤ 2 * Real.pi * w n := by
  rw [norm_symD]; have := Real.pi_pos; gcongr; exact abs_le_w n i

lemma D_aux (h : t + 1 ≤ s) (i : d) (n : d → ℤ) :
    ‖symD i n‖ * w n ^ t ≤ 2 * Real.pi * w n ^ s := by
  have hw := w_pos n
  have := Real.pi_pos
  calc _ ≤ 2 * Real.pi * w n * w n ^ t := by gcongr; exact norm_symD_le i n
    _ = 2 * Real.pi * w n ^ (t + 1) := by rw [Real.rpow_add_one hw.ne']; ring
    _ ≤ _ := by gcongr; exact one_le_w n

/-- `∂_i : H^s → H^t`, `t + 1 ≤ s`. -/
noncomputable def D (i : d) (h : t + 1 ≤ s) : H d E s →L[ℂ] H d E t :=
  mult (symD i) (2 * Real.pi) (D_aux h i)

@[simp] lemma coef_D (i : d) (h : t + 1 ≤ s) (u : H d E s) (n : d → ℤ) :
    coef (D i h u) n = symD i n • coef u n := coef_mult _ _ _ _ _

lemma norm_D_le (i : d) (h : t + 1 ≤ s) (u : H d E s) : ‖D i h u‖ ≤ 2 * Real.pi * ‖u‖ :=
  norm_mult_le (by positivity) _ u

lemma Lam_aux (h : t + r ≤ s) (n : d → ℤ) :
    ‖((w n ^ r : ℝ) : ℂ)‖ * w n ^ t ≤ 1 * w n ^ s := by
  rw [Complex.norm_of_nonneg (Real.rpow_nonneg (w_pos n).le _), one_mul, ← Real.rpow_add (w_pos n)]
  exact Real.rpow_le_rpow_of_exponent_le (one_le_w n) (by linarith)

/-- `Λ^r = (1 + |D|²)^{r/2} : H^s → H^t`, `t + r ≤ s`. -/
noncomputable def Lam (r : ℝ) (h : t + r ≤ s) : H d E s →L[ℂ] H d E t :=
  mult (fun n => ((w n ^ r : ℝ) : ℂ)) 1 (Lam_aux h)

@[simp] lemma coef_Lam (h : t + r ≤ s) (u : H d E s) (n : d → ℤ) :
    coef (Lam r h u) n = ((w n ^ r : ℝ) : ℂ) • coef u n := coef_mult _ _ _ _ _

lemma norm_Lam_le (h : t + r ≤ s) (u : H d E s) : ‖Lam r h u‖ ≤ ‖u‖ :=
  (norm_mult_le zero_le_one (Lam_aux h) u).trans_eq (one_mul _)

/-! ## Products -/

lemma dom {x y a b : ℝ} (hx : 1 ≤ x) (hy : 1 ≤ y) (ha : a ≤ s₁) (hb : b ≤ s₂)
    (h : ρ ≤ (s₁ - a) + (s₂ - b)) :
    x ^ a * y ^ b ≤ (x ^ (-ρ) + y ^ (-ρ)) * (x ^ s₁ * y ^ s₂) := by
  have hx0 := one_pos.trans_le hx
  have hy0 := one_pos.trans_le hy
  have h1 := rpow_mul_rpow_le hx hy (sub_nonneg.2 ha) (sub_nonneg.2 hb) h
  calc x ^ a * y ^ b = (x ^ (-(s₁ - a)) * y ^ (-(s₂ - b))) * (x ^ s₁ * y ^ s₂) := by
        rw [mul_mul_mul_comm, ← Real.rpow_add hx0, ← Real.rpow_add hy0]; ring_nf
    _ ≤ _ := by gcongr

/-- The condition for `H^{s₁} · H^{s₂} ⊂ H^{s₀}`: `0 ≤ s₀ ≤ s₁, s₂` and `s₁ + s₂ - s₀ > d/2`. -/
structure PA (d : Type*) [Fintype d] (s₁ s₂ s₀ : ℝ) : Prop where
  nonneg : 0 ≤ s₀
  le₁ : s₀ ≤ s₁
  le₂ : s₀ ≤ s₂
  gt : (Fintype.card d : ℝ) < 2 * (s₁ + s₂ - s₀)

lemma ker_one (h : PA d s₁ s₂ s₀) :
    Ker (d := d) (fun _ _ => 1) s₁ s₂ s₀ (s₁ + s₂ - s₀) (2 * 2 ^ s₀) := by
  refine ⟨by positivity, h.gt, fun m l => ?_⟩
  have h1 := dom (s₁ := s₁) (s₂ := s₂) (ρ := s₁ + s₂ - s₀) (one_le_w m) (one_le_w l) h.le₁
    (h.nonneg.trans h.le₂) (le_of_eq (by ring))
  have h2 := dom (s₁ := s₁) (s₂ := s₂) (ρ := s₁ + s₂ - s₀) (one_le_w m) (one_le_w l)
    (h.nonneg.trans h.le₁) h.le₂ (le_of_eq (by ring))
  rw [Real.rpow_zero, mul_one] at h1
  rw [Real.rpow_zero, one_mul] at h2
  rw [norm_one, mul_one]
  have h3 : (0 : ℝ) ≤ 2 ^ s₀ := by positivity
  nlinarith [w_add_rpow_le m l h.nonneg, mul_le_mul_of_nonneg_left (add_le_add h1 h2) h3]

/-- The product `H^{s₁} × H^{s₂} → H^{s₀}` induced by a bounded bilinear map `M`. -/
noncomputable def mul [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀) :
    H d E s₁ →L[ℂ] H d F s₂ →L[ℂ] H d G s₀ := bil M (ker_one h)

lemma coef_mul [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀) (u : H d E s₁)
    (v : H d F s₂) (n : d → ℤ) : coef (mul M h u v) n = ∑' m, M (coef u m) (coef v (n - m)) := by
  simp only [mul, coef_bil, one_smul]

lemma mul_summable [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀) (u : H d E s₁)
    (v : H d F s₂) (n : d → ℤ) : Summable fun m => M (coef u m) (coef v (n - m)) := by
  simpa only [one_smul] using bil_summable M (ker_one h) u v n

/-- The constant of the product estimate. -/
noncomputable def PC (d : Type*) [Fintype d] (s₁ s₂ s₀ : ℝ) : ℝ :=
  4 * 2 ^ s₀ * SS d (s₁ + s₂ - s₀)

lemma PC_nonneg : 0 ≤ PC d s₁ s₂ s₀ := mul_nonneg (by positivity) SS_nonneg

/-- **Product estimate**: `‖uv‖_{s₀} ≤ C ‖u‖_{s₁} ‖v‖_{s₂}` for `0 ≤ s₀ ≤ s₁, s₂`, `s₁+s₂-s₀ > d/2`. -/
theorem norm_mul_le [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀) (u : H d E s₁)
    (v : H d F s₂) : ‖mul M h u v‖ ≤ PC d s₁ s₂ s₀ * ‖M‖ * ‖u‖ * ‖v‖ :=
  (norm_bil_le M (ker_one h) u v).trans (le_of_eq (by rw [PC]; ring))

/-- **`H^s` is an algebra** for `s > d/2`. -/
theorem PA.algebra (hs : (Fintype.card d : ℝ) < 2 * s) : PA d s s s :=
  have : (0 : ℝ) ≤ Fintype.card d := by positivity
  ⟨by linarith, le_rfl, le_rfl, by linarith⟩

/-- **Two levels**: `H^j · H^s ⊂ H^j` for `0 ≤ j ≤ s`, `s > d/2`. -/
theorem PA.two_level {j : ℝ} (hj : 0 ≤ j) (hjs : j ≤ s) (hs : (Fintype.card d : ℝ) < 2 * s) :
    PA d j s j := ⟨hj, le_rfl, hjs, by linarith⟩

/-- **The variant of 2.3**: `H^j · H^{k-2} ⊂ H^{j-1}` for `1 ≤ j ≤ k-1`, `k - 1 > d/2`. -/
theorem PA.shifted {j k : ℝ} (hj : 1 ≤ j) (hjk : j ≤ k - 1)
    (hk : (Fintype.card d : ℝ) < 2 * (k - 1)) : PA d j (k - 2) (j - 1) :=
  ⟨by linarith, by linarith, by linarith, by linarith⟩

/-! ## Commutators -/

/-- The condition for `[Λ^r, a]∂_i : H^r → L²`, `a ∈ H^σ`: `1 ≤ r ≤ σ` and `σ > d/2 + 1`. -/
structure CA (d : Type*) [Fintype d] (σ r : ℝ) : Prop where
  one_le : 1 ≤ r
  le : r ≤ σ
  gt : (Fintype.card d : ℝ) < 2 * (σ - 1)

/-- The kernel of `v ↦ Λ^r(a ∂_i v) - a Λ^r ∂_i v`. -/
noncomputable def commKer (r : ℝ) (i : d) (m l : d → ℤ) : ℂ :=
  ((w (m + l) ^ r - w l ^ r : ℝ) : ℂ) * symD i l

lemma ker_comm (h : CA d σ r) (i : d) :
    Ker (commKer r i) σ r 0 (σ - 1) (4 * Real.pi * r * (2 ^ (r - 1) + 1)) := by
  have hr : 0 ≤ r := zero_le_one.trans h.one_le
  have hp := Real.pi_pos
  refine ⟨by positivity, h.gt, fun m l => ?_⟩
  have hm := w_pos m
  have hl := w_pos l
  have h1 := dom (s₁ := σ) (s₂ := r) (ρ := σ - 1) (one_le_w m) (one_le_w l) h.le h.one_le
    (le_of_eq (by ring))
  have h2 := dom (s₁ := σ) (s₂ := r) (ρ := σ - 1) (one_le_w m) (one_le_w l) (h.one_le.trans h.le)
    le_rfl (le_of_eq (by ring))
  rw [Real.rpow_one] at h1 h2
  have h3 : |w (m + l) ^ r - w l ^ r| ≤ r * w m * ((2 ^ (r - 1) + 1) * (w m ^ (r - 1) + w l ^ (r - 1))) := by
    refine (abs_rpow_sub_le (w_pos _) hl h.one_le).trans ?_
    have h4 := w_add_rpow_le m l (sub_nonneg.2 h.one_le)
    have h5 : w (m + l) ^ (r - 1) + w l ^ (r - 1)
        ≤ (2 ^ (r - 1) + 1) * (w m ^ (r - 1) + w l ^ (r - 1)) := by
      have : 0 ≤ w m ^ (r - 1) := by positivity
      linarith
    have := abs_w_sub_le m l
    have := (w_pos (m + l)).le
    gcongr
  have e1 : w m ^ (r - 1) * w m = w m ^ r := by
    rw [← Real.rpow_add_one hm.ne', sub_add_cancel]
  have e2 : w l ^ (r - 1) * w l = w l ^ r := by
    rw [← Real.rpow_add_one hl.ne', sub_add_cancel]
  rw [Real.rpow_zero, one_mul, commKer, norm_mul, Complex.norm_real, Real.norm_eq_abs]
  calc _ ≤ (r * w m * ((2 ^ (r - 1) + 1) * (w m ^ (r - 1) + w l ^ (r - 1)))) * (2 * Real.pi * w l) := by
        gcongr; exact norm_symD_le i l
    _ = 2 * Real.pi * r * (2 ^ (r - 1) + 1) * (w m ^ r * w l + w m * w l ^ r) := by
        rw [← e1, ← e2]; ring
    _ ≤ 2 * Real.pi * r * (2 ^ (r - 1) + 1) * (2 * ((w m ^ (-(σ - 1)) + w l ^ (-(σ - 1))) *
          (w m ^ σ * w l ^ r))) := by gcongr; linarith
    _ = _ := by ring

/-- The commutator `[Λ^r, a] ∂_i v ∈ L²` for `a ∈ H^σ`, `v ∈ H^r`. -/
noncomputable def comm [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : CA d σ r) (i : d) :
    H d E σ →L[ℂ] H d F r →L[ℂ] H d G 0 := bil M (ker_comm h i)

/-- **`comm` is the commutator**: `Λ^r(a ∂_i v) = a Λ^r ∂_i v + comm a v`. -/
theorem Lam_mul_D [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (h : CA d σ r) (i : d)
    (hs : t + 1 ≤ s) (ht : 0 + r ≤ t) (h1 : PA d σ t t) (h2 : PA d σ 0 0) (a : H d E σ) (v : H d F s) :
    Lam r ht (mul M h1 a (D i hs v))
      = mul M h2 a (Lam r ht (D i hs v)) + comm M h i a (emb (by linarith) v) := by
  ext n
  have e : ∀ m, commKer r i m (n - m) • M (coef a m) (coef v (n - m))
      = ((w n ^ r : ℝ) : ℂ) • M (coef a m) (coef (D i hs v) (n - m))
        - M (coef a m) (coef (Lam r ht (D i hs v) : H d F 0) (n - m)) := fun m => by
    simp only [commKer, add_sub_cancel, coef_D, coef_Lam, map_smul, smul_smul, Complex.ofReal_sub,
      sub_mul, sub_smul]
  rw [coef_Lam, coef_add, coef_mul, coef_mul, comm, coef_bil]
  simp only [coef_emb]
  rw [tsum_congr e, ((mul_summable M h1 a (D i hs v) n).const_smul _).tsum_sub
    (mul_summable M h2 a (Lam r ht (D i hs v)) n),
    (mul_summable M h1 a (D i hs v) n).tsum_const_smul]
  abel

/-! ## Single modes, and Rellich's theorem -/

/-- `e ↦ e · e^{2πi n·x}`. -/
noncomputable def sing [DecidableEq d] (n : d → ℤ) : E →L[ℂ] H d E s :=
  ((w n ^ s : ℝ) : ℂ) • (lp.singleContinuousLinearMap ℂ (fun _ : d → ℤ => E) 2 n :
    E →L[ℂ] lp (fun _ : d → ℤ => E) 2)

lemma coef_sing [DecidableEq d] (n m : d → ℤ) (e : E) :
    coef (sing n e : H d E s) m = if m = n then e else 0 := by
  show ((w m ^ (-s) : ℝ) : ℂ) • ((w n ^ s : ℝ) : ℂ) • (lp.single (E := fun _ : d → ℤ => E) 2 n e) m = _
  split_ifs with h
  · subst h
    rw [lp.single_apply_self, smul_smul, ← Complex.ofReal_mul, ← Real.rpow_add (w_pos m)]
    simp
  · rw [lp.single_apply_ne _ _ _ h, smul_zero, smul_zero]

/-- The Fourier series converges in `H^s`. -/
theorem hasSum_sing [DecidableEq d] (u : H d E s) : HasSum (fun n => (sing n (coef u n) : H d E s)) u := by
  have := lp.hasSum_single (E := fun _ : d → ℤ => E) (p := 2) (by norm_num) u
  refine this.congr_fun fun n => ?_
  refine raw_ext fun m => ?_
  rw [raw_eq, coef_sing]
  show _ = (lp.single (E := fun _ : d → ℤ => E) 2 n (raw u n)) m
  split_ifs with h
  · subst h; rw [lp.single_apply_self, ← raw_eq]
  · rw [lp.single_apply_ne _ _ _ h, smul_zero]

/-- `u ↦ û(n)` as a bounded map. -/
noncomputable def coefL (n : d → ℤ) : H d E s →L[ℂ] E :=
  LinearMap.mkContinuous ⟨⟨fun u => coef u n, fun u v => coef_add u v n⟩, fun c u => coef_smul c u n⟩
    (w n ^ (-s)) fun u => by
      have h := Real.rpow_nonneg (w_pos n).le (-s)
      show ‖coef u n‖ ≤ _
      rw [coef, norm_smul, Complex.norm_of_nonneg h]
      gcongr
      exact norm_raw_le u n

lemma finite_w_le (R : ℝ) : {n : d → ℤ | w n ≤ R}.Finite := by
  classical
  refine (Set.finite_Icc (fun _ : d => -⌈R⌉) (fun _ => ⌈R⌉)).subset fun n hn => ?_
  have h : ∀ i, |n i| ≤ ⌈R⌉ := fun i => by
    have : |(n i : ℝ)| ≤ ⌈R⌉ := (abs_le_w n i).trans (le_trans hn (Int.le_ceil R))
    exact_mod_cast this
  exact ⟨fun i => (abs_le.1 (h i)).1, fun i => (abs_le.1 (h i)).2⟩

/-- **Rellich's theorem on the torus**: `H^s ⊂ H^t` is compact for `t < s`. -/
theorem emb_compact [FiniteDimensional ℂ E] (h : t < s) :
    IsCompactOperator (emb h.le : H d E s →L[ℂ] H d E t) := by
  classical
  have : CompleteSpace E := FiniteDimensional.completeSpace ℂ E
  have hw : ∀ n : d → ℤ, 0 < w n := w_pos
  let S : ℕ → Finset (d → ℤ) := fun N => (finite_w_le (d := d) ((N + 1 : ℝ) ^ (1 / (s - t)))).toFinset
  let A : ℕ → H d E s →L[ℂ] H d E t := fun N => ∑ n ∈ S N, (sing n).comp (coefL n)
  have hc : ∀ N u m, coef (A N u) m = if m ∈ S N then coef u m else 0 := fun N u m => by
    have : A N u = ∑ n ∈ S N, sing n (coef u n) := by
      simp only [A, FunLike.coe_sum, Finset.sum_apply]; rfl
    rw [this, coef_sum]
    simp only [coef_sing, Finset.sum_ite_eq]
  have hA : ∀ N, IsCompactOperator (A N) := fun N => by
    have : ∀ T : Finset (d → ℤ), IsCompactOperator (∑ n ∈ T, (sing n).comp (coefL n) : H d E s →L[ℂ] H d E t) := by
      intro T
      induction T using Finset.induction_on with
      | empty => simpa using! isCompactOperator_zero
      | insert a T ha ih =>
        rw [Finset.sum_insert ha]
        have h1 : IsCompactOperator ((sing a).comp (coefL a) : H d E s →L[ℂ] H d E t) :=
          (((isCompactOperator_id (E := E)).comp_clm (coefL a)).clm_comp (sing a) :)
        exact h1.add ih
    exact this _
  refine isCompactOperator_of_tendsto (F := A) (l := Filter.atTop) ?_ (Filter.Eventually.of_forall hA)
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero (fun _ => norm_nonneg _) (fun N => ?_) tendsto_one_div_add_atTop_nhds_zero_nat
  refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun u => ?_
  have hμ : ∀ n : d → ℤ, ‖(if n ∈ S N then 0 else -1 : ℂ)‖ * w n ^ t ≤ 1 / (N + 1 : ℝ) * w n ^ s := by
    intro n
    split_ifs with hn
    · rw [norm_zero, zero_mul]; have := hw n; positivity
    · have h1 : (N + 1 : ℝ) ^ (1 / (s - t)) < w n := not_le.1 fun h' => hn (by
        rw [Set.Finite.mem_toFinset]; exact h')
      have h2 : (0 : ℝ) < s - t := sub_pos.2 h
      have h3 := Real.rpow_le_rpow (by positivity) h1.le h2.le
      rw [← Real.rpow_mul (by positivity), one_div_mul_cancel h2.ne', Real.rpow_one] at h3
      have h4 : w n ^ s = w n ^ (s - t) * w n ^ t := by rw [← Real.rpow_add (hw n)]; ring_nf
      rw [norm_neg, norm_one, one_mul, h4, one_div, ← mul_assoc]
      refine le_mul_of_one_le_left (Real.rpow_nonneg (hw n).le _) ?_
      rw [inv_mul_eq_div, one_le_div (by positivity)]
      exact h3
  have h5 : (A N - emb h.le : H d E s →L[ℂ] H d E t) u = mult _ _ hμ u := by
    ext n
    rw [show (A N - emb h.le : H d E s →L[ℂ] H d E t) u = A N u - emb h.le u from rfl, coef_sub, hc, coef_emb, coef_mult]
    split_ifs <;> simp
  rw [h5]
  exact norm_mult_le (by positivity) hμ u

end Sobolev.H
