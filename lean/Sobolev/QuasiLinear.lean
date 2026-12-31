import Sobolev.State
import Spectral.Energy

/-! # `EnergyHyp` for quasilinear wave systems on the torus

The system is `∂_t²U = ∑ (g_ij - X_i X_j)(t,U) ∂_i∂_jU + ∑ 2 X_i(t,U) ∂_i∂_tU + ∑ a_i(t,U,∂_tU) ∂_iU
+ b(t,U,∂_tU) ∂_tU + e(t,U,∂_tU) U` on `[0,T] × (ℝ/ℤ)^d`, that is
`(∂_t - X·∂)²U = ∑ g_ij ∂_i∂_jU + lower order`. For a Lorentz metric with lapse `N`, shift `X`, and spatial
metric `γ`, `g_ij = N² γ^{ij}`. Only `g` must be coercive: the slices are space-like, and `∂_t` may be
null or space-like. With `k = κ + 2` the state is in
`X^k = H^k × H^{k-1}`. This file proves the four analytic fields of `Spectral.EnergyHyp`
(`energy₁`, `energy₂`, `prod₁`, `prod₂`) for this system. The coefficients are maps between Sobolev
spaces; `Coef.Hyp` lists what they must satisfy on a small ball. They may contain spatial derivatives
of `U` in `a`, `b`, `e`, because these take values in `H^{k-2}` and depend on `X^{k-1}`. -/

namespace Sobolev
open H Set

variable {d : Type*} [Fintype d] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {r κ T M c₀ ε : ℝ}

/-- The coefficients. `g'`, `X'` are the derivatives of `g`, `X` in `(t, U)`. -/
structure Coef (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (κ : ℝ) where
  g : d → d → ℝ → H d E (κ + 1) → H d ℂ (κ + 1)
  g' : d → d → ℝ → H d E (κ + 1) → (ℝ × H d E (κ + 1) →L[ℝ] H d ℂ (κ + 1))
  X : d → ℝ → H d E (κ + 1) → H d ℂ (κ + 1)
  X' : d → ℝ → H d E (κ + 1) → (ℝ × H d E (κ + 1) →L[ℝ] H d ℂ (κ + 1))
  a : d → ℝ → St d E (κ + 1) κ → H d (E →L[ℂ] E) κ
  b : ℝ → St d E (κ + 1) κ → H d (E →L[ℂ] E) κ
  e : ℝ → St d E (κ + 1) κ → H d (E →L[ℂ] E) κ

lemma fst_le {a b : ℝ} (x : St d E a b) : ‖x.fst‖ ≤ ‖x‖ := WithLp.norm_fst_le (p := 2) _ x
lemma snd_le {a b : ℝ} (x : St d E a b) : ‖x.snd‖ ≤ ‖x‖ := WithLp.norm_snd_le (p := 2) _ x

variable [CompleteSpace E]

/-- The hypotheses on the coefficients, for `t ∈ [0,T]` and arguments of norm at most `ε`. -/
structure Coef.Hyp (h : Lev d κ) (c : Coef d E κ) (T M c₀ ε : ℝ) : Prop where
  T_nonneg : 0 ≤ T
  M_nonneg : 0 ≤ M
  c₀_pos : 0 < c₀
  ε_pos : 0 < ε
  g_real : ∀ i j, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → IsReal (c.g i j t u)
  g_symm : ∀ i j, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → c.g i j t u = c.g j i t u
  g_bd : ∀ i j, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → ‖c.g i j t u‖ ≤ M
  g_deriv : ∀ i j, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε →
    HasFDerivWithinAt (fun x : ℝ × H d E (κ + 1) => c.g i j x.1 x.2) (c.g' i j t u)
      (Icc 0 T ×ˢ Metric.closedBall 0 ε) (t, u) ∧ ‖c.g' i j t u‖ ≤ M
  g_coer : ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → ∀ q : d → H d E 0, c₀ * ∑ i, ‖q i‖ ^ 2
    ≤ ∑ i, ∑ j, (inner ℂ (sm (h.pa1 le_rfl (by linarith [h.two_le])) (c.g i j t u) (q j)) (q i)).re
  X_real : ∀ i, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → IsReal (c.X i t u)
  X_bd : ∀ i, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε → ‖c.X i t u‖ ≤ M
  X_deriv : ∀ i, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε →
    HasFDerivWithinAt (fun x : ℝ × H d E (κ + 1) => c.X i x.1 x.2) (c.X' i t u)
      (Icc 0 T ×ˢ Metric.closedBall 0 ε) (t, u) ∧ ‖c.X' i t u‖ ≤ M
  a_bd : ∀ i, ∀ t ∈ Icc 0 T, ∀ y, ‖y‖ ≤ ε → ‖c.a i t y‖ ≤ M
  a_lip : ∀ i, ∀ t ∈ Icc 0 T, ∀ y y', ‖y‖ ≤ ε → ‖y'‖ ≤ ε → ‖c.a i t y - c.a i t y'‖ ≤ M * ‖y - y'‖
  b_bd : ∀ t ∈ Icc 0 T, ∀ y, ‖y‖ ≤ ε → ‖c.b t y‖ ≤ M
  b_lip : ∀ t ∈ Icc 0 T, ∀ y y', ‖y‖ ≤ ε → ‖y'‖ ≤ ε → ‖c.b t y - c.b t y'‖ ≤ M * ‖y - y'‖
  e_bd : ∀ t ∈ Icc 0 T, ∀ y, ‖y‖ ≤ ε → ‖c.e t y‖ ≤ M
  e_lip : ∀ t ∈ Icc 0 T, ∀ y y', ‖y‖ ≤ ε → ‖y'‖ ≤ ε → ‖c.e t y - c.e t y'‖ ≤ M * ‖y - y'‖

variable (h : Lev d κ) (c : Coef d E κ)

omit [CompleteSpace E] in
lemma Lev.alg (h : Lev d κ) : PA d (κ + 1) (κ + 1) (κ + 1) :=
  ⟨by linarith [h.two_le], le_rfl, le_rfl, by linarith [h.gt]⟩

/-- The right side of `∂_t v = …` with coefficients at `y`, as an additive map in the state `w`. -/
noncomputable def Coef.op (t : ℝ) (y : St d E (κ + 1) κ) : St d E (κ + 2) (κ + 1) →+ H d E κ :=
  AddMonoidHom.mk' (fun w => top h (fun i j => c.g i j t y.fst - ml h.alg (c.X i t y.fst) (c.X j t y.fst))
      (fun i => c.X i t y.fst + c.X i t y.fst) w
    + low h (fun i => c.a i t y) (c.b t y) (c.e t y) w) fun w w' => by rw [top_add, low_add]; abel

/-- `X^k ⊂ X^{k-1}`. -/
noncomputable abbrev Ja (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (κ : ℝ) :
    St d E (κ + 2) (κ + 1) →L[ℝ] St d E (κ + 1) κ := J (by linarith) (by linarith)
/-- `X^{k-1} ⊂ X^{k-2}`. -/
noncomputable abbrev Jb (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (κ : ℝ) :
    St d E (κ + 1) κ →L[ℝ] St d E (κ - 1 + 1) (κ - 1) := J (by linarith) (by linarith)

/-- `W' = (W₂, op(t,y(t)) W + f)` on `[0,T]`, in `X^{k-1}`. -/
def Coef.Solves (hT : 0 ≤ T) (y : Icc 0 T → St d E (κ + 1) κ) (W : Icc 0 T → St d E (κ + 2) (κ + 1))
    (f : Icc 0 T → H d E κ) : Prop := ∀ t : Icc 0 T,
  HasDerivWithinAt (fun x => (emb (by linarith) (W (projIcc 0 T hT x)).fst : H d E (κ + 1)))
    (W t).snd (Icc 0 T) t ∧
  HasDerivWithinAt (fun x => (emb (by linarith) (W (projIcc 0 T hT x)).snd : H d E κ))
    (c.op h t (y t) (W t) + f t) (Icc 0 T) t

/-- The perturbation `B(v)w` of the linearized operator. -/
noncomputable def Coef.B (t : Icc 0 T) (v : St d E (κ + 2) (κ + 1)) :
    St d E (κ + 2) (κ + 1) →+ H d E κ := c.op h t (Ja d E κ v) - c.op h t 0

omit [CompleteSpace E] in
lemma norm_emb_mono {s t t' : ℝ} {F : Type*} [NormedAddCommGroup F] [NormedSpace ℂ F]
    (h : t ≤ t') (h' : t' ≤ s) (u : H d F s) : ‖(emb (h.trans h') u : H d F t)‖ ≤ ‖(emb h' u : H d F t')‖ := by
  have : (emb (h.trans h') u : H d F t) = emb h (emb h' u) := by ext n; simp
  rw [this]; exact norm_emb_le _ _

variable {h c}

/-- The linear energy inequality with coefficients at a state `V` that satisfies `∂_t V₁ = V₂`. -/
theorem Coef.Hyp.energy (hc : c.Hyp h T M c₀ ε) (hr : 1 ≤ r) (hrκ : r ≤ κ) :
    ∃ C ≥ 0, ∀ (V W : Icc 0 T → St d E (κ + 2) (κ + 1)) (f : Icc 0 T → H d E κ) (m : ℝ),
      (∀ t : Icc 0 T, HasDerivWithinAt
        (fun x => (emb (by linarith) (V (projIcc 0 T hc.T_nonneg x)).fst : H d E (κ + 1)))
        (V t).snd (Icc 0 T) t) → (∀ t, ‖V t‖ ≤ ε) →
      c.Solves h hc.T_nonneg (fun t => Ja d E κ (V t)) W f → (∀ t, ‖(emb hrκ (f t) : H d E r)‖ ≤ m) →
      ∀ t, ‖(J (by linarith) (by linarith) (W t) : St d E (r + 1) r)‖
        ≤ C * (‖(J (by linarith) (by linarith) (W ⟨0, le_rfl, hc.T_nonneg⟩) : St d E (r + 1) r)‖ + m) := by
  have hT := hc.T_nonneg
  have hM := hc.M_nonneg
  have hε := hc.ε_pos
  have hTC := TC_nonneg (d := d) (κ := κ) (r := r)
  obtain ⟨C, hC, hE⟩ := energy_ineq (E := E) (h.ca hr hrκ) hrκ (by linarith : κ ≤ κ + 1) hT hc.c₀_pos
    (M := M * (1 + ε)) (L := TC d κ r * M) (by positivity) (by positivity)
  refine ⟨√C, Real.sqrt_nonneg _, fun V W f m hV hVε hW hf t => ?_⟩
  have hm : 0 ≤ m := (norm_nonneg _).trans (hf t)
  have pr : ∀ x : Icc (0 : ℝ) T, projIcc 0 T hT x = x := fun x => projIcc_val hT x
  have hVJ : ∀ x, ‖Ja d E κ (V x)‖ ≤ ε := fun x => (norm_J_le _ _ _).trans (hVε x)
  have hV1 : ∀ x, ‖(emb (by linarith) (V x).fst : H d E (κ + 1))‖ ≤ ε := fun x =>
    (norm_emb_le _ _).trans ((fst_le _).trans (hVε x))
  have hV2 : ∀ x, ‖(V x).snd‖ ≤ ε := fun x => (snd_le _).trans (hVε x)
  have hM1 : M ≤ M * (1 + ε) := le_mul_of_one_le_right hM (by linarith)
  have hbd : ∀ (A : ℝ × H d E (κ + 1) →L[ℝ] H d ℂ (κ + 1)) (x : ℝ), ‖A‖ ≤ M →
      ‖A (1, (V (projIcc 0 T hT x)).snd)‖ ≤ M * (1 + ε) := fun A x hA => by
    refine (ContinuousLinearMap.le_opNorm _ _).trans (mul_le_mul hA ?_ (norm_nonneg _) hM)
    rw [Prod.norm_def]
    exact max_le (by rw [norm_one]; linarith) ((hV2 _).trans (by linarith))
  -- the chain rule along the state `V`
  have hch : ∀ (f : ℝ → H d E (κ + 1) → H d ℂ (κ + 1)) (A : ℝ × H d E (κ + 1) →L[ℝ] H d ℂ (κ + 1))
      (x : ℝ), x ∈ Icc 0 T → HasFDerivWithinAt (fun p : ℝ × H d E (κ + 1) => f p.1 p.2) A
        (Icc 0 T ×ˢ Metric.closedBall 0 ε) (x, emb (by linarith) (V (projIcc 0 T hT x)).fst) →
      HasDerivWithinAt (fun x => f x (emb (by linarith) (V (projIcc 0 T hT x)).fst))
        (A (1, (V (projIcc 0 T hT x)).snd)) (Icc 0 T) x := fun f A x hx d1 => by
    have hγ : HasDerivWithinAt
        (fun x => (x, (emb (by linarith) (V (projIcc 0 T hT x)).fst : H d E (κ + 1))))
        (1, (V (projIcc 0 T hT x)).snd) (Icc 0 T) x := by
      refine (hasDerivWithinAt_id x _).prodMk ?_
      have := hV (projIcc 0 T hT x)
      rw [projIcc_of_mem hT hx] at this ⊢
      exact this
    have hmaps : MapsTo (fun x => (x, (emb (by linarith) (V (projIcc 0 T hT x)).fst : H d E (κ + 1))))
        (Icc 0 T) (Icc 0 T ×ˢ Metric.closedBall 0 ε) := fun x' hx' => ⟨hx', by
      rw [Metric.mem_closedBall, dist_zero_right]; exact hV1 _⟩
    exact d1.comp_hasDerivWithinAt x hγ hmaps
  have key := hE
    (fun i j x => c.g i j x (emb (by linarith) (V (projIcc 0 T hT x)).fst))
    (fun i j x => c.g' i j x (emb (by linarith) (V (projIcc 0 T hT x)).fst) (1, (V (projIcc 0 T hT x)).snd))
    (fun i x => c.X i x (emb (by linarith) (V (projIcc 0 T hT x)).fst))
    (fun i x => c.X' i x (emb (by linarith) (V (projIcc 0 T hT x)).fst) (1, (V (projIcc 0 T hT x)).snd))
    (fun x => (W (projIcc 0 T hT x)).fst) (fun x => (W (projIcc 0 T hT x)).snd)
    (fun x => low h (fun i => c.a i x (Ja d E κ (V (projIcc 0 T hT x))))
      (c.b x (Ja d E κ (V (projIcc 0 T hT x)))) (c.e x (Ja d E κ (V (projIcc 0 T hT x))))
      (W (projIcc 0 T hT x)) + f (projIcc 0 T hT x)) m hm ?_ ?_ ?_ ?_ ?_ ?_ t t.2
  · have p0 : projIcc 0 T hT 0 = ⟨0, le_rfl, hT⟩ := projIcc_left hT
    simp only [pr, p0] at key
    have h1 := norm_J_sq (show r + 1 ≤ κ + 2 by linarith) (show r ≤ κ + 1 by linarith) (W t)
    have h2 := norm_J_sq (show r + 1 ≤ κ + 2 by linarith) (show r ≤ κ + 1 by linarith) (W ⟨0, le_rfl, hT⟩)
    rw [← h1, ← h2] at key
    set A := ‖(J (by linarith) (by linarith) (W t) : St d E (r + 1) r)‖
    set A0 := ‖(J (by linarith) (by linarith) (W ⟨0, le_rfl, hT⟩) : St d E (r + 1) r)‖
    have hA : 0 ≤ A := norm_nonneg _
    have hA0 : 0 ≤ A0 := norm_nonneg _
    refine (sq_le_sq₀ hA (by positivity)).1 ?_
    rw [mul_pow, Real.sq_sqrt hC]
    refine key.trans (mul_le_mul_of_nonneg_left ?_ hC)
    nlinarith [mul_nonneg hA0 hm]
  · intro x hx i j
    have hv := hV1 (projIcc 0 T hT x)
    obtain ⟨d1, d2⟩ := hc.g_deriv i j x hx _ hv
    exact ⟨hc.g_real i j x hx _ hv, hc.g_symm i j x hx _ hv, (hc.g_bd i j x hx _ hv).trans hM1,
      hbd _ x d2, hch _ _ x hx d1⟩
  · intro x hx i
    have hv := hV1 (projIcc 0 T hT x)
    obtain ⟨d1, d2⟩ := hc.X_deriv i x hx _ hv
    exact ⟨hc.X_real i x hx _ hv, (hc.X_bd i x hx _ hv).trans hM1, hbd _ x d2, hch _ _ x hx d1⟩
  · intro x hx q
    exact hc.g_coer x hx _ (hV1 _) q
  · intro x hx
    have := (hW ⟨x, hx⟩).1
    simpa only [projIcc_of_mem hT hx] using this
  · intro x hx
    have := (hW ⟨x, hx⟩).2
    simp only [projIcc_of_mem hT hx]
    refine this.congr_deriv ?_
    show top h _ _ _ + low h _ _ _ _ + _ = _
    rw [top, add_assoc]
    rfl
  · intro x hx
    rw [map_add]
    refine (norm_add_le _ _).trans (add_le_add ?_ (hf _))
    exact low_le h (by linarith) hrκ hM (fun i => hc.a_bd i x hx _ (hVJ _)) (hc.b_bd x hx _ (hVJ _))
      (hc.e_bd x hx _ (hVJ _)) _

omit [CompleteSpace E] in
/-- A map with a bounded derivative in `(t, u)` is Lipschitz in `u` on the ball. -/
lemma lip_of_deriv (hM : 0 ≤ M) {f : ℝ → H d E (κ + 1) → H d ℂ (κ + 1)}
    {f' : ℝ → H d E (κ + 1) → (ℝ × H d E (κ + 1) →L[ℝ] H d ℂ (κ + 1))} {t : ℝ} (ht : t ∈ Icc 0 T)
    (hf : ∀ u, ‖u‖ ≤ ε → HasFDerivWithinAt (fun x : ℝ × H d E (κ + 1) => f x.1 x.2) (f' t u)
      (Icc 0 T ×ˢ Metric.closedBall 0 ε) (t, u) ∧ ‖f' t u‖ ≤ M) {u u' : H d E (κ + 1)}
    (hu : ‖u‖ ≤ ε) (hu' : ‖u'‖ ≤ ε) : ‖f t u - f t u'‖ ≤ M * ‖u - u'‖ := by
  refine (convex_closedBall (0 : H d E (κ + 1)) ε).norm_image_sub_le_of_norm_hasFDerivWithin_le (𝕜 := ℝ)
    (f := f t) (f' := fun x => (f' t x).comp (ContinuousLinearMap.inr ℝ ℝ _))
    (fun x hx => ?_) (fun x hx => ?_) (by simpa using hu') (by simpa using hu)
  · have hx' : ‖x‖ ≤ ε := by simpa using hx
    exact (hf x hx').1.comp x (hasFDerivAt_prodMk_right t x).hasFDerivWithinAt fun y hy => ⟨ht, hy⟩
  · have hx' : ‖x‖ ≤ ε := by simpa using hx
    refine ContinuousLinearMap.opNorm_le_bound _ hM fun y => ?_
    refine ((f' t x).le_opNorm _).trans (mul_le_mul (hf x hx').2 ?_ (norm_nonneg _) hM)
    simp [Prod.norm_def]

/-- The Lipschitz constant of all coefficients of `op`. -/
noncomputable def MM (d : Type*) [Fintype d] (κ M : ℝ) : ℝ :=
  2 * M + 2 * (PC d (κ + 1) (κ + 1) (κ + 1) * M * M)

omit [CompleteSpace E] in
lemma MM_nonneg (hM : 0 ≤ M) : 0 ≤ MM d κ M := by
  have := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := κ + 1) (s₀ := κ + 1)
  rw [MM]; positivity

/-- Both product estimates, at level `r`. -/
theorem Coef.Hyp.diff (hc : c.Hyp h T M c₀ ε) (hr : 0 ≤ r) (hrκ : r ≤ κ) {t : ℝ} (ht : t ∈ Icc 0 T)
    {y y' : St d E (κ + 1) κ} (hy : ‖y‖ ≤ ε) (hy' : ‖y'‖ ≤ ε) (x : St d E (κ + 2) (κ + 1)) :
    ‖(emb hrκ (c.op h t y x - c.op h t y' x) : H d E r)‖ ≤ 2 * TC d κ r * MM d κ M * ‖y - y'‖ *
      (‖(emb (by linarith) x.fst : H d E (r + 2))‖ + ‖(emb (by linarith) x.snd : H d E (r + 1))‖) := by
  have hM := hc.M_nonneg
  have hMM := MM_nonneg (d := d) (κ := κ) hM
  have hTC := TC_nonneg (d := d) (κ := κ) (r := r)
  have hPA := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := κ + 1) (s₀ := κ + 1)
  set n := ‖y - y'‖ with hn
  have hn0 : 0 ≤ n := norm_nonneg _
  have hδ : 0 ≤ MM d κ M * n := by positivity
  have f1 : ∀ z : St d E (κ + 1) κ, ‖z‖ ≤ ε → ‖z.fst‖ ≤ ε := fun z hz => (fst_le _).trans hz
  have f2 : M * ‖y.fst - y'.fst‖ ≤ M * n := mul_le_mul_of_nonneg_left (fst_le (y - y')) hM
  have p0 : 0 ≤ PC d (κ + 1) (κ + 1) (κ + 1) * M * M * n := by positivity
  have p1 : 0 ≤ M * n := by positivity
  have f3 : M * n ≤ MM d κ M * n := by rw [MM]; linarith
  have lg : ∀ i j, ‖c.g i j t y.fst - c.g i j t y'.fst‖ ≤ M * n := fun i j =>
    (lip_of_deriv hM ht (f' := c.g' i j) (fun u hu => hc.g_deriv i j t ht u hu) (f1 y hy) (f1 y' hy')).trans f2
  have lX : ∀ i, ‖c.X i t y.fst - c.X i t y'.fst‖ ≤ M * n := fun i =>
    (lip_of_deriv hM ht (f' := c.X' i) (fun u hu => hc.X_deriv i t ht u hu) (f1 y hy) (f1 y' hy')).trans f2
  have lXX : ∀ i j, ‖ml h.alg (c.X i t y.fst) (c.X j t y.fst) - ml h.alg (c.X i t y'.fst) (c.X j t y'.fst)‖
      ≤ 2 * (PC d (κ + 1) (κ + 1) (κ + 1) * M * M) * n := fun i j => by
    have e : ml h.alg (c.X i t y.fst) (c.X j t y.fst) - ml h.alg (c.X i t y'.fst) (c.X j t y'.fst)
        = ml h.alg (c.X i t y.fst - c.X i t y'.fst) (c.X j t y.fst)
          + ml h.alg (c.X i t y'.fst) (c.X j t y.fst - c.X j t y'.fst) := by
      simp only [ml, map_sub, _root_.sub_apply]; abel
    rw [e]
    have a1 := (norm_sm_le h.alg (c.X i t y.fst - c.X i t y'.fst) (c.X j t y.fst)).trans
      (mul_le_mul (mul_le_mul_of_nonneg_left (lX i) hPA) (hc.X_bd j t ht _ (f1 y hy)) (norm_nonneg _)
        (by positivity))
    have a2 := (norm_sm_le h.alg (c.X i t y'.fst) (c.X j t y.fst - c.X j t y'.fst)).trans
      (mul_le_mul (mul_le_mul_of_nonneg_left (hc.X_bd i t ht _ (f1 y' hy')) hPA) (lX j) (norm_nonneg _)
        (by positivity))
    refine (norm_add_le _ _).trans ((add_le_add a1 a2).trans (le_of_eq (by ring)))
  have e1 : c.op h t y x - c.op h t y' x
      = top h (fun i j => (c.g i j t y.fst - ml h.alg (c.X i t y.fst) (c.X j t y.fst))
            - (c.g i j t y'.fst - ml h.alg (c.X i t y'.fst) (c.X j t y'.fst)))
          (fun i => (c.X i t y.fst + c.X i t y.fst) - (c.X i t y'.fst + c.X i t y'.fst)) x
        + low h (fun i => c.a i t y - c.a i t y') (c.b t y - c.b t y') (c.e t y - c.e t y') x := by
    rw [← top_sub, ← low_sub]
    show (top h _ _ x + low h _ _ _ x) - (top h _ _ x + low h _ _ _ x) = _
    abel
  have lG : ∀ i j, ‖(c.g i j t y.fst - ml h.alg (c.X i t y.fst) (c.X j t y.fst))
      - (c.g i j t y'.fst - ml h.alg (c.X i t y'.fst) (c.X j t y'.fst))‖ ≤ MM d κ M * n := fun i j => by
    rw [sub_sub_sub_comm]
    refine (norm_sub_le _ _).trans ((add_le_add (lg i j) (lXX i j)).trans ?_)
    rw [MM]; linarith
  have lY : ∀ i, ‖(c.X i t y.fst + c.X i t y.fst) - (c.X i t y'.fst + c.X i t y'.fst)‖ ≤ MM d κ M * n :=
    fun i => by
    rw [add_sub_add_comm]
    refine (norm_add_le _ _).trans ((add_le_add (lX i) (lX i)).trans ?_)
    rw [MM]; linarith
  have b1 := top_le h hr hrκ hδ lG lY x
  have b2 := low_le h hr hrκ hδ (fun i => (hc.a_lip i t ht _ _ hy hy').trans f3)
    ((hc.b_lip t ht _ _ hy hy').trans f3) ((hc.e_lip t ht _ _ hy hy').trans f3) x
  have m1 := norm_emb_mono (show r + 1 ≤ r + 2 by linarith) (by linarith) x.fst
  have m2 := norm_emb_mono (show r ≤ r + 1 by linarith) (by linarith) x.snd
  rw [e1, map_add]
  refine (norm_add_le _ _).trans ((add_le_add b1 (b2.trans
    (mul_le_mul_of_nonneg_left (add_le_add m1 m2) (by positivity)))).trans (le_of_eq (by ring)))

variable (h c)

/-- "`W` solves the linearized system with source `f`": the coefficients are taken at `0`. -/
def Coef.Sol (hT : 0 ≤ T) (W : Icc 0 T → St d E (κ + 2) (κ + 1)) (f : Icc 0 T → H d E κ) : Prop :=
  c.Solves h hT (fun _ => 0) W f

/-- The inclusion `H^κ ⊂ H^{κ-1}` over `ℝ`. -/
noncomputable abbrev Js (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (κ : ℝ) :
    H d E κ →L[ℝ] H d E (κ - 1) := (emb (by linarith)).restrictScalars ℝ

variable {h c}

/-- **`EnergyHyp` is a theorem for quasilinear wave systems on the torus.** -/
theorem Coef.Hyp.energyHyp (hc : c.Hyp h T M c₀ ε) : ∃ C, Spectral.EnergyHyp
    (c.Sol h hc.T_nonneg) (c.B h) ⟨0, le_rfl, hc.T_nonneg⟩
    (normSeminorm ℝ (St d E (κ + 2) (κ + 1)))
    ((normSeminorm ℝ (St d E (κ + 1) κ)).comp (Ja d E κ : _ →ₗ[ℝ] _))
    ((normSeminorm ℝ (St d E (κ - 1 + 1) (κ - 1))).comp (((Jb d E κ).comp (Ja d E κ) : _ →L[ℝ] _) : _ →ₗ[ℝ] _))
    (normSeminorm ℝ (H d E κ)) ((normSeminorm ℝ (H d E (κ - 1))).comp (Js d E κ : _ →ₗ[ℝ] _)) C ε := by
  have hT := hc.T_nonneg
  have hM := MM_nonneg (d := d) (κ := κ) hc.M_nonneg
  have h2 := h.two_le
  obtain ⟨C₁, hC₁, E₁⟩ := hc.energy (r := κ) (by linarith) le_rfl
  obtain ⟨C₂, hC₂, E₂⟩ := hc.energy (r := κ - 1) (by linarith) (by linarith)
  have hP₁ : 0 ≤ 4 * TC d κ κ * MM d κ M := by have := TC_nonneg (d := d) (κ := κ) (r := κ); positivity
  have hP₂ : 0 ≤ 4 * TC d κ (κ - 1) * MM d κ M := by
    have := TC_nonneg (d := d) (κ := κ) (r := κ - 1); positivity
  have hJJ : ∀ x, (Jb d E κ) (Ja d E κ x) = J (by linarith) (by linarith) x := fun x => by
    refine WithLp.ofLp_injective 2 (Prod.ext ?_ ?_)
    · show emb _ (emb _ x.fst) = emb _ x.fst
      ext n; simp
    · show emb _ (emb _ x.snd) = emb _ x.snd
      ext n; simp
  refine ⟨C₁ + C₂ + 4 * TC d κ κ * MM d κ M + 4 * TC d κ (κ - 1) * MM d κ M, ?_⟩
  set C := C₁ + C₂ + 4 * TC d κ κ * MM d κ M + 4 * TC d κ (κ - 1) * MM d κ M with hCdef
  have l1 : C₁ ≤ C := by linarith
  have l2 : C₂ ≤ C := by linarith
  have l3 : 4 * TC d κ κ * MM d κ M ≤ C := by linarith
  have l4 : 4 * TC d κ (κ - 1) * MM d κ M ≤ C := by linarith
  have hC : 0 ≤ C := by linarith
  refine
    { C_nonneg := hC
      ε_pos := hc.ε_pos
      n10 := fun u => norm_J_le _ _ u
      s21 := fun f => norm_emb_le (by linarith) f
      sub := ?_
      B_zero := ?_
      energy₁ := ?_
      energy₂ := ?_
      prod₁ := ?_
      prod₂ := ?_ }
  · intro W W' f f' hW hW' t
    have a1 := (hW t).1.sub (hW' t).1
    have a2 := (hW t).2.sub (hW' t).2
    constructor
    · refine (a1.congr_deriv ?_).congr (fun x _ => ?_) ?_
      · rfl
      · exact map_sub (emb _) _ _
      · exact map_sub (emb _) _ _
    · refine (a2.congr_deriv ?_).congr (fun x _ => ?_) ?_
      · rw [map_sub]; exact add_sub_add_comm _ _ _ _
      · exact map_sub (emb _) _ _
      · exact map_sub (emb _) _ _
  · intro t w
    show c.op h t (Ja d E κ 0) w - c.op h t 0 w = 0
    rw [map_zero, sub_self]
  · intro V W f m hV hVε hW hf t
    have hm : 0 ≤ m := (apply_nonneg _ _).trans (hf t)
    have := E₁ V W f m (fun t => (hV t).1) hVε (fun t => ⟨(hW t).1, (hW t).2.congr_deriv (by
      show c.op h t 0 (W t) + ((c.op h t (Ja d E κ (V t)) (W t) - c.op h t 0 (W t)) + f t) = _
      abel)⟩) (fun t => (norm_emb_le _ _).trans (hf t)) t
    exact this.trans (mul_le_mul_of_nonneg_right l1 (add_nonneg (norm_nonneg _) hm))
  · intro W f m hW hf t
    have hm : 0 ≤ m := (apply_nonneg _ _).trans (hf t)
    have := E₂ (fun _ => 0) W f m (fun t => by
        have := hasDerivWithinAt_const (t : ℝ) (Icc 0 T) (0 : H d E (κ + 1))
        refine (this.congr_deriv rfl).congr (fun x _ => ?_) ?_
        · exact map_zero (emb _)
        · exact map_zero (emb _)) (fun _ => by rw [norm_zero]; exact hc.ε_pos.le)
      (by simp only [map_zero]; exact hW) hf t
    have n2 : ∀ x : St d E (κ + 2) (κ + 1), ((normSeminorm ℝ (St d E (κ - 1 + 1) (κ - 1))).comp
        (((Jb d E κ).comp (Ja d E κ) : _ →L[ℝ] _) : _ →ₗ[ℝ] _)) x
          = ‖(J (by linarith) (by linarith) x : St d E (κ - 1 + 1) (κ - 1))‖ := fun x =>
      congrArg norm (hJJ x)
    rw [n2, n2]
    exact this.trans (mul_le_mul_of_nonneg_right l2 (add_nonneg (norm_nonneg _) hm))
  · intro t v v' w hv hv'
    have a1 := hc.diff (r := κ) (by linarith) le_rfl t.2 (y := Ja d E κ v) (y' := Ja d E κ v')
      ((norm_J_le _ _ _).trans hv) ((norm_J_le _ _ _).trans hv') w
    have e1 : c.B h t v w - c.B h t v' w = c.op h t (Ja d E κ v) w - c.op h t (Ja d E κ v') w := by
      show (c.op h t (Ja d E κ v) w - c.op h t 0 w) - (c.op h t (Ja d E κ v') w - c.op h t 0 w) = _
      abel
    have e2 : ∀ z : H d E κ, (emb le_rfl z : H d E κ) = z := fun z => by ext n; simp
    have n1 : ‖(emb (by linarith) w.fst : H d E (κ + 2))‖ ≤ ‖w‖ :=
      (norm_emb_le _ _).trans (fst_le _)
    have n2 : ‖(emb (by linarith) w.snd : H d E (κ + 1))‖ ≤ ‖w‖ :=
      (norm_emb_le _ _).trans (snd_le _)
    rw [e2, ← map_sub] at a1
    show ‖c.B h t v w - c.B h t v' w‖ ≤ C * ‖Ja d E κ (v - v')‖ * ‖w‖
    rw [e1]
    have hT0 := TC_nonneg (d := d) (κ := κ) (r := κ)
    calc _ ≤ 2 * TC d κ κ * MM d κ M * ‖Ja d E κ (v - v')‖ * (‖w‖ + ‖w‖) := a1.trans (by gcongr)
      _ = 4 * TC d κ κ * MM d κ M * ‖Ja d E κ (v - v')‖ * ‖w‖ := by ring
      _ ≤ _ := by gcongr
  · intro t v w hv
    have a1 := hc.diff (r := κ - 1) (by linarith) (by linarith) t.2 (y := Ja d E κ v) (y' := 0)
      ((norm_J_le _ _ _).trans hv) (by rw [norm_zero]; exact hc.ε_pos.le) w
    have n1 : ‖(emb (by linarith) w.fst : H d E (κ - 1 + 2))‖ ≤ ‖Ja d E κ w‖ :=
      (norm_emb_mono (by linarith) (by linarith) w.fst).trans (fst_le (Ja d E κ w))
    have n2 : ‖(emb (by linarith) w.snd : H d E (κ - 1 + 1))‖ ≤ ‖Ja d E κ w‖ :=
      (norm_emb_mono (by linarith) (by linarith) w.snd).trans (snd_le (Ja d E κ w))
    have n3 : ‖Ja d E κ v‖ ≤ ‖v‖ := norm_J_le _ _ _
    rw [sub_zero] at a1
    show ‖(emb (by linarith) (c.op h t (Ja d E κ v) w - c.op h t 0 w) : H d E (κ - 1))‖ ≤ C * ‖v‖ * ‖Ja d E κ w‖
    have hT0 := TC_nonneg (d := d) (κ := κ) (r := κ - 1)
    calc _ ≤ 2 * TC d κ (κ - 1) * MM d κ M * ‖v‖ * (‖Ja d E κ w‖ + ‖Ja d E κ w‖) := a1.trans (by gcongr)
      _ = 4 * TC d κ (κ - 1) * MM d κ M * ‖v‖ * ‖Ja d E κ w‖ := by ring
      _ ≤ _ := by gcongr

/-- **(5.4), (5.5), (5.8) for quasilinear wave systems on the torus**, from local well-posedness and
the bound (2.5) at the top level only (`FlowHyp`). `F`, `S` are the time-`T` maps. -/
theorem Coef.Hyp.estimates (hc : c.Hyp h T M c₀ ε) {K ε₁ : ℝ}
    {nl li : St d E (κ + 2) (κ + 1) → Icc 0 T → St d E (κ + 2) (κ + 1)}
    {F S : St d E (κ + 2) (κ + 1) → St d E (κ + 2) (κ + 1)}
    (hF : Spectral.FlowHyp (c.Sol h hc.T_nonneg) (c.B h) ⟨0, le_rfl, hc.T_nonneg⟩
      (normSeminorm ℝ (St d E (κ + 2) (κ + 1))) nl li K ε₁)
    (hb : ∀ u, nl u ⟨T, hc.T_nonneg, le_rfl⟩ = F u) (hb' : ∀ u, li u ⟨T, hc.T_nonneg, le_rfl⟩ = S u) :
    (∃ C ≥ 0, ∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ‖Ja d E κ (F u - S u)‖ ≤ C * ‖Ja d E κ u‖ * ‖u‖) ∧
    (∃ ε > 0, ∀ u, ‖u‖ ≤ ε → ∀ η > 0, ∃ δ > 0, ∀ u', ‖u'‖ ≤ ε →
      ‖Ja d E κ (u' - u)‖ < δ → ‖Ja d E κ (F u' - F u)‖ < η) ∧
    ∃ C ≥ 0, ∃ ε > 0, ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε →
      ‖Jb d E κ (Ja d E κ (F u - F u' - S (u - u')))‖ ≤ C * (‖u‖ + ‖u'‖) * ‖Ja d E κ (u - u')‖ := by
  obtain ⟨C, hE⟩ := hc.energyHyp
  exact Spectral.fields_of_energy _ hE hF hb hb'

end Sobolev
