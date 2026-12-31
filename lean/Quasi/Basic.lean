import Sobolev.Example

/-! # Coefficient maps that are `C¹` near the background, and pointwise tools

`Adm T f`: the map `f(t, u)` is `C¹` at each point `(t, 0)`, `0 ≤ t ≤ T`. The segment `[0,T] × {0}` is
compact, so `f` and its derivative are bounded on `[0,T] × {‖u‖ ≤ ε}` for some `ε > 0` (`Adm.unif`).
`post φ u = φ ∘ u` for a bounded linear `φ`. `cst s e` is the constant function `e`. -/

namespace Sobolev
open H Set Filter Topology
open scoped ENNReal ComplexConjugate

section Adm
variable {V W W' W'' : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [NormedAddCommGroup W]
  [NormedSpace ℝ W] [NormedAddCommGroup W'] [NormedSpace ℝ W'] [NormedAddCommGroup W'']
  [NormedSpace ℝ W''] {T : ℝ}

/-- A property that holds near each `(t, 0)` holds for all small `u`, uniformly in `t ∈ [0,T]`. -/
lemma unif_small {P : ℝ × V → Prop} (h : ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, (0 : V)), P p) :
    ∃ ε > 0, ∀ t ∈ Icc 0 T, ∀ u : V, ‖u‖ ≤ ε → P (t, u) := by
  obtain ⟨a, b, -, hb, ha, h0, hab⟩ := generalized_tube_lemma (isCompact_Icc (a := (0 : ℝ)) (b := T))
    (isCompact_singleton (x := (0 : V))) (n := interior {p | P p}) isOpen_interior (by
      rintro ⟨t, u⟩ ⟨ht, hu⟩
      rw [mem_singleton_iff] at hu
      simp only at hu
      subst hu
      exact mem_interior_iff_mem_nhds.2 (h t ht))
  obtain ⟨ε, hε, hεb⟩ := Metric.isOpen_iff.1 hb 0 (h0 rfl)
  refine ⟨ε / 2, by positivity, fun t ht u hu => ?_⟩
  have h1 : (t, u) ∈ interior {p | P p} :=
    hab ⟨ha ht, hεb (by rw [Metric.mem_ball, dist_zero_right]; linarith)⟩
  exact interior_subset h1

/-- `C¹` near the background. -/
def Adm (T : ℝ) (f : ℝ × V → W) : Prop := ∀ t ∈ Icc 0 T, ContDiffAt ℝ 1 f (t, 0)

lemma Adm.unif {f : ℝ × V → W} (hf : Adm T f) : ∃ M ≥ 0, ∃ ε > 0, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε →
    ‖f (t, u)‖ ≤ M ∧ HasFDerivAt f (fderiv ℝ f (t, u)) (t, u) ∧ ‖fderiv ℝ f (t, u)‖ ≤ M := by
  -- a bound at the points `(t, 0)`
  have c1 : ContinuousOn (fun t => ‖f (t, 0)‖ + ‖fderiv ℝ f (t, 0)‖) (Icc 0 T) := fun t ht => by
    have a := (hf t ht).continuousAt
    have b := (hf t ht).continuousAt_fderiv one_ne_zero
    have c : ContinuousAt (fun t : ℝ => (t, (0 : V))) t := by fun_prop
    exact ((ContinuousAt.comp (f := fun t : ℝ => (t, (0 : V))) a c).norm.add
      (ContinuousAt.comp (f := fun t : ℝ => (t, (0 : V))) b c).norm).continuousWithinAt
  obtain ⟨B, hB⟩ := isCompact_Icc.exists_bound_of_continuousOn c1
  have hB' : ∀ t ∈ Icc 0 T, ‖f (t, 0)‖ ≤ B ∧ ‖fderiv ℝ f (t, 0)‖ ≤ B := fun t ht => by
    have := (le_abs_self _).trans (hB t ht)
    constructor <;> linarith [norm_nonneg (f (t, 0)), norm_nonneg (fderiv ℝ f (t, 0))]
  have key : ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, (0 : V)), ‖f p‖ ≤ |B| + 1 ∧
      HasFDerivAt f (fderiv ℝ f p) p ∧ ‖fderiv ℝ f p‖ ≤ |B| + 1 := fun t ht => by
    have a := (hf t ht).continuousAt.norm.eventually_lt continuousAt_const
      (show ‖f (t, 0)‖ < |B| + 1 by linarith [(hB' t ht).1, le_abs_self B])
    have b := ((hf t ht).continuousAt_fderiv one_ne_zero).norm.eventually_lt continuousAt_const
      (show ‖fderiv ℝ f (t, 0)‖ < |B| + 1 by linarith [(hB' t ht).2, le_abs_self B])
    filter_upwards [a, b, (hf t ht).eventually (by simp)] with p h1 h2 h3
    exact ⟨h1.le, (h3.differentiableAt one_ne_zero).hasFDerivAt, h2.le⟩
  obtain ⟨ε, hε, h⟩ := unif_small key
  exact ⟨|B| + 1, by positivity, ε, hε, h⟩

lemma eventually_le {ε : ℝ} (h : 0 < ε) : ∀ᶠ δ in 𝓝[>] (0 : ℝ), δ ≤ ε :=
  mem_of_superset (Ioc_mem_nhdsGT h) fun _ hx => hx.2

lemma unif_small' {P : ℝ × V → Prop} (h : ∀ t ∈ Icc 0 T, ∀ᶠ p in 𝓝 (t, (0 : V)), P p) :
    ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ t ∈ Icc 0 T, ∀ u : V, ‖u‖ ≤ ε → P (t, u) := by
  obtain ⟨ε, hε, h⟩ := unif_small h
  filter_upwards [eventually_le hε] with δ hδ t ht u hu using h t ht u (hu.trans hδ)

/-- `Adm.unif` for finitely many maps. -/
lemma Adm.unif_fin {ι : Type*} [Finite ι] {f : ι → ℝ × V → W} (hf : ∀ i, Adm T (f i)) :
    ∃ M ≥ 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ i, ∀ t ∈ Icc 0 T, ∀ u, ‖u‖ ≤ ε →
      ‖f i (t, u)‖ ≤ M ∧ HasFDerivAt (f i) (fderiv ℝ (f i) (t, u)) (t, u) ∧ ‖fderiv ℝ (f i) (t, u)‖ ≤ M := by
  have := Fintype.ofFinite ι
  choose M hM ε hε h using fun i => (hf i).unif
  have hle : ∀ i, M i ≤ ∑ i, M i := fun i => Finset.single_le_sum (fun i _ => hM i) (Finset.mem_univ i)
  refine ⟨∑ i, M i, Finset.sum_nonneg fun i _ => hM i, ?_⟩
  filter_upwards [eventually_all.2 fun i => eventually_le (hε i)] with δ hδ i t ht u hu
  obtain ⟨h1, h2, h3⟩ := h i t ht u (hu.trans (hδ i))
  exact ⟨h1.trans (hle i), h2, h3.trans (hle i)⟩

/-- The Lipschitz bound on the ball. -/
lemma lip_of_fderiv {f : ℝ × V → W} {M ε t : ℝ} (hM : 0 ≤ M)
    (h : ∀ u, ‖u‖ ≤ ε → HasFDerivAt f (fderiv ℝ f (t, u)) (t, u) ∧ ‖fderiv ℝ f (t, u)‖ ≤ M)
    {u u' : V} (hu : ‖u‖ ≤ ε) (hu' : ‖u'‖ ≤ ε) : ‖f (t, u) - f (t, u')‖ ≤ M * ‖u - u'‖ := by
  refine (convex_closedBall (0 : V) ε).norm_image_sub_le_of_norm_hasFDerivWithin_le (𝕜 := ℝ)
    (f := fun u => f (t, u)) (f' := fun x => (fderiv ℝ f (t, x)).comp (ContinuousLinearMap.inr ℝ ℝ _))
    (fun x hx => ?_) (fun x hx => ?_) (by simpa using hu') (by simpa using hu)
  · exact ((h x (by simpa using hx)).1.comp x (hasFDerivAt_prodMk_right t x)).hasFDerivWithinAt
  · refine ContinuousLinearMap.opNorm_le_bound _ hM fun y => ?_
    refine ((fderiv ℝ f (t, x)).le_opNorm _).trans
      (mul_le_mul (h x (by simpa using hx)).2 ?_ (norm_nonneg _) hM)
    simp [Prod.norm_def]

lemma Adm.add {f g : ℝ × V → W} (hf : Adm T f) (hg : Adm T g) : Adm T fun p => f p + g p :=
  fun t ht => (hf t ht).add (hg t ht)
lemma Adm.sub {f g : ℝ × V → W} (hf : Adm T f) (hg : Adm T g) : Adm T fun p => f p - g p :=
  fun t ht => (hf t ht).sub (hg t ht)
lemma Adm.neg {f : ℝ × V → W} (hf : Adm T f) : Adm T fun p => -f p := fun t ht => (hf t ht).neg
lemma Adm.sum {ι : Type*} {S : Finset ι} {f : ι → ℝ × V → W} (hf : ∀ i, Adm T (f i)) :
    Adm T fun p => ∑ i ∈ S, f i p := fun t ht => ContDiffAt.sum fun i _ => hf i t ht
lemma Adm.clm {f : ℝ × V → W} (L : W →L[ℝ] W') (hf : Adm T f) : Adm T fun p => L (f p) :=
  fun t ht => L.contDiff.contDiffAt.comp (t, (0 : V)) (hf t ht)
lemma Adm.bil {f : ℝ × V → W} {g : ℝ × V → W'} (B : W →L[ℝ] W' →L[ℝ] W'') (hf : Adm T f)
    (hg : Adm T g) : Adm T fun p => B (f p) (g p) := fun t ht =>
  B.isBoundedBilinearMap.contDiff.contDiffAt.comp₂ (g := fun p : W × W' => B p.1 p.2) (hf t ht) (hg t ht)
lemma Adm.bilC {X Y Z : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [NormedAddCommGroup Y] [NormedSpace ℂ Y]
    [NormedAddCommGroup Z] [NormedSpace ℂ Z] {f : ℝ × V → X} {g : ℝ × V → Y} (B : X →L[ℂ] Y →L[ℂ] Z)
    (hf : Adm T f) (hg : Adm T g) : Adm T fun p => B (f p) (g p) := hf.bil (B.bilinearRestrictScalars ℝ ℝ) hg
lemma Adm.clmC {X Y : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [NormedAddCommGroup Y] [NormedSpace ℂ Y]
    {f : ℝ × V → X} (B : X →L[ℂ] Y) (hf : Adm T f) : Adm T fun p => B (f p) := hf.clm (B.restrictScalars ℝ)
lemma Adm.time {f : ℝ → W} (hf : ContDiff ℝ 1 f) : Adm T fun p : ℝ × V => f p.1 :=
  fun _ _ => (hf.comp contDiff_fst).contDiffAt
lemma Adm.state (L : V →L[ℝ] W) : Adm T fun p : ℝ × V => L p.2 :=
  fun _ _ => (L.contDiff.comp contDiff_snd).contDiffAt
lemma Adm.const (c : W) : Adm T fun _ : ℝ × V => c := fun _ _ => contDiffAt_const
lemma Adm.pull {V' : Type*} [NormedAddCommGroup V'] [NormedSpace ℝ V'] {f : ℝ × V → W} (L : V' →L[ℝ] V)
    (hf : Adm T f) : Adm T fun p : ℝ × V' => f (p.1, L p.2) := fun t ht => by
  have h : ContDiffAt ℝ 1 (fun p : ℝ × V' => (p.1, L p.2)) (t, 0) :=
    (contDiff_fst.prodMk (L.contDiff.comp contDiff_snd)).contDiffAt
  exact ContDiffAt.comp (t, (0 : V')) (by simpa using hf t ht) h

end Adm

namespace H
variable {d : Type*} [Fintype d] {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F] [NormedAddCommGroup G] [NormedSpace ℂ G] {s t s₁ s₂ s₀ : ℝ}

/-! ## Composition with a linear map -/

lemma post_bound (φ : E →L[ℂ] F) (u : H d E s) :
    ∑' n, wt s (fun n => φ (coef u n)) n ^ 2 ≤ ENNReal.ofReal (‖φ‖ * ‖u‖) ^ 2 := by
  rw [ENNReal.ofReal_mul (norm_nonneg _), ofReal_norm u, mul_pow, enorm_sq, ← ENNReal.tsum_mul_left]
  refine tsum_le_tsum fun n => ?_
  simp only
  rw [← mul_pow]
  gcongr
  rw [wt, wt, ← mul_assoc, mul_comm (ENNReal.ofReal ‖φ‖), mul_assoc]
  gcongr
  rw [← ofReal_norm, ← ofReal_norm, ← ENNReal.ofReal_mul (norm_nonneg _)]
  exact ENNReal.ofReal_le_ofReal (φ.le_opNorm _)

/-- `u ↦ φ ∘ u`. -/
noncomputable def post (φ : E →L[ℂ] F) : H d E s →L[ℂ] H d F s :=
  LinearMap.mkContinuous
    { toFun := fun u => ofCoef s (fun n => φ (coef u n)) ((post_bound φ u).trans_lt (by finiteness)).ne
      map_add' := fun u v => by ext n; simp
      map_smul' := fun c u => by ext n; simp } ‖φ‖ fun u =>
    norm_le_of (by positivity) (by simpa using post_bound φ u)

@[simp] lemma coef_post (φ : E →L[ℂ] F) (u : H d E s) (n : d → ℤ) : coef (post φ u) n = φ (coef u n) :=
  congrFun (coef_ofCoef ((post_bound φ u).trans_lt (by finiteness)).ne) n

lemma emb_post (h : t ≤ s) (φ : E →L[ℂ] F) (u : H d E s) : emb h (post φ u) = post φ (emb h u) := by
  ext n; simp

lemma emb_mul [CompleteSpace G] {s₁' s₂' s₀' : ℝ} (M : E →L[ℂ] F →L[ℂ] G) (h : PA d s₁ s₂ s₀)
    (h' : PA d s₁' s₂' s₀') (h1 : s₁' ≤ s₁) (h2 : s₂' ≤ s₂) (h0 : s₀' ≤ s₀) (u : H d E s₁) (v : H d F s₂) :
    emb h0 (mul M h u v) = mul M h' (emb h1 u) (emb h2 v) := by
  ext n; simp only [coef_emb, coef_mul]

lemma emb_D (i : d) {s' t' : ℝ} (h : t + 1 ≤ s) (h' : t' + 1 ≤ s') (h1 : s' ≤ s) (h2 : t' ≤ t) (u : H d E s) :
    emb h2 (D i h u) = D i h' (emb h1 u) := by ext n; simp

variable (hs : (Fintype.card d : ℝ) < 2 * s)

lemma ev_post [CompleteSpace E] [CompleteSpace F] (φ : E →L[ℂ] F) (u : H d E s) (x : UnitAddTorus d) :
    ev hs (post φ u) x = φ (ev hs u x) := by
  rw [ev_apply, ev_apply, φ.map_tsum (summable_term hs u x)]
  exact tsum_congr fun n => by rw [coef_post, map_smul]

lemma ev_emb [CompleteSpace E] (ht : (Fintype.card d : ℝ) < 2 * t) (h : t ≤ s) (u : H d E s)
    (x : UnitAddTorus d) : ev ht (emb h u) x = ev hs u x := by
  rw [ev_apply, ev_apply]; exact tsum_congr fun n => by rw [coef_emb]

/-- An element of `H^s`, `s > d/2`, is determined by its values. -/
lemma ev_inj [CompleteSpace E] {u v : H d E s} (h : ∀ x, ev hs u x = ev hs v x) : u = v := by
  ext n
  refine (SeparatingDual.eq_iff_forall_dual_eq (R := ℂ)).2 fun φ => ?_
  have : ev hs (post φ u) = ev hs (post φ v) := by ext x; rw [ev_post, ev_post, h]
  rw [← coef_post, ← coef_post, ← mFourierCoeff_ev hs, ← mFourierCoeff_ev hs, this]

lemma ev_cj (u : H d ℂ s) (x : UnitAddTorus d) : ev hs (cj u) x = conj (ev hs u x) := by
  refine Eq.trans ?_ (Complex.conjCLE.toContinuousLinearMap.map_tsum (summable_term hs u x)).symm
  rw [ev_apply, ← (Equiv.neg (d → ℤ)).tsum_eq]
  refine tsum_congr fun n => ?_
  show UnitAddTorus.mFourier (-n) x • coef (cj u) (-n) = conj (UnitAddTorus.mFourier n x • coef u n)
  rw [coef_cj, neg_neg, UnitAddTorus.mFourier_neg, smul_eq_mul, smul_eq_mul, map_mul]

lemma isReal_of_ev {g : H d ℂ s} (h : ∀ x, conj (ev hs g x) = ev hs g x) : IsReal g := fun n => by
  have : cj g = g := ev_inj hs fun x => by rw [ev_cj, h]
  conv_lhs => rw [← this]
  rw [coef_cj, neg_neg]

lemma ev_sm {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E] {σ : ℝ}
    (hσ : (Fintype.card d : ℝ) < 2 * σ) (h : PA d σ s s) (g : H d ℂ σ) (v : H d E s) (x : UnitAddTorus d) :
    ev hs (sm h g v) x = ev hσ g x • ev hs v x := ev_mul (smulM E) h hσ hs hs g v x

/-! ## Constant functions -/
variable [DecidableEq d]

/-- The constant function `e`. -/
noncomputable def cst (s : ℝ) (e : E) : H d E s := sing 0 e

lemma ev_cst [CompleteSpace E] (e : E) (x : UnitAddTorus d) : ev hs (cst s e) x = e := by
  have h : ev hs (sing 0 e : H d E s) x = (UnitAddTorus.mFourier 0 x) • e := by
    rw [ev_apply, tsum_eq_single 0 fun m hm => by rw [coef_sing, ite_eq_right hm, smul_zero], coef_sing,
      ite_eq_left rfl]
  rw [cst, h, UnitAddTorus.mFourier_zero]; simp

end H
end Sobolev
