/-
Gaussian noise (REVIEW_NEXT_INTERIOR.md 5.3, SMOOTHNOISE.md 4.2 Step 1).
For a Gaussian measure on a separable Banach space and a Cameron-Martin vector `Y`, the
coordinate along `Y` splits off as an independent, absolutely continuous real variable.
-/
import Prevalence.Probe

open MeasureTheory ProbabilityTheory Set Filter Complex
open scoped Topology ENNReal NNReal

namespace Prevalence

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X] [CompleteSpace X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
variable {μ : Measure X} [IsGaussian μ]

/-- `Y` is in the Cameron-Martin space of `μ`, with Paley-Wiener variable `f`:
`f` is an `L²` limit of continuous linear functionals and `L Y = cov (L, f)`. -/
structure CMPair (μ : Measure X) (Y : X) (f : X → ℝ) : Prop where
  memLp : MemLp f 2 μ
  approx : ∃ L : ℕ → StrongDual ℝ X, Tendsto (fun n => eLpNorm (⇑(L n) - f) 2 μ) atTop (𝓝 0)
  cov : ∀ L : StrongDual ℝ X, cov[L, f; μ] = L Y

/-- An `L²` limit of real Gaussian variables is Gaussian. -/
lemma gaussian_of_tendsto {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {g : ℕ → Ω → ℝ} {f : Ω → ℝ} (hg : ∀ n, HasGaussianLaw (g n) P) (hgm : ∀ n, MemLp (g n) 2 P)
    (hf : MemLp f 2 P) (h : Tendsto (fun n => eLpNorm (g n - f) 2 P) atTop (𝓝 0)) :
    P.map f = gaussianReal (∫ x, f x ∂P) (Var[f; P]).toNNReal := by
  have hL : Tendsto (fun n => (hgm n).toLp (g n)) atTop (𝓝 (hf.toLp f)) := by
    rw [Lp.tendsto_Lp_iff_tendsto_eLpNorm'' (fun n => g n) hgm f hf]; exact h
  have hmean : Tendsto (fun n => ∫ x, g n x ∂P) atTop (𝓝 (∫ x, f x ∂P)) := by
    refine tendsto_integral_of_L1' f
      (Eventually.of_forall fun n => (hgm n).integrable one_le_two) ?_
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h (fun _ => zero_le)
      fun n => eLpNorm_le_eLpNorm_of_exponent_le one_le_two
  have hsq : ∀ (u : Ω → ℝ) (hu : MemLp u 2 P), ‖hu.toLp u‖ ^ 2 = ∫ x, u x ^ 2 ∂P := by
    intro u hu
    rw [← real_inner_self_eq_norm_sq, L2.inner_def]
    refine integral_congr_ae ?_
    filter_upwards [hu.coeFn_toLp] with x hx
    rw [hx, real_inner_self_eq_norm_sq, Real.norm_eq_abs, sq_abs]
  have hm2 : Tendsto (fun n => ∫ x, g n x ^ 2 ∂P) atTop (𝓝 (∫ x, f x ^ 2 ∂P)) := by
    simpa only [hsq] using (hL.norm.pow 2)
  have hvar : Tendsto (fun n => Var[g n; P]) atTop (𝓝 (Var[f; P])) := by
    simp only [variance_eq_sub (hgm _), variance_eq_sub hf, Pi.pow_apply]
    exact hm2.sub (hmean.pow 2)
  have : IsProbabilityMeasure (P.map f) :=
    inferInstance
  obtain ⟨ns, hns, hae⟩ := (tendstoInMeasure_of_tendsto_eLpNorm (p := 2) two_ne_zero h).exists_seq_tendsto_ae
  refine Measure.ext_of_charFun (funext fun t => ?_)
  have hchar : ∀ u : Ω → ℝ, AEMeasurable u P →
      charFun (P.map u) t = ∫ x, cexp (t * u x * I) ∂P := by
    intro u hu
    rw [charFun_apply_real, integral_map hu (by fun_prop)]
  have h1 : Tendsto (fun n => charFun (P.map (g (ns n))) t) atTop (𝓝 (charFun (P.map f) t)) := by
    simp only [hchar _ (hgm _).aemeasurable, hchar _ hf.aemeasurable]
    refine tendsto_integral_of_dominated_convergence (fun _ => 1) (fun n => ?_)
      (integrable_const _) (fun n => Eventually.of_forall fun x => ?_) ?_
    · have := (hgm (ns n)).aemeasurable
      exact (show AEMeasurable (fun x => cexp (t * g (ns n) x * I)) P by
        fun_prop).aestronglyMeasurable
    · rw [← ofReal_mul, norm_exp_ofReal_mul_I]
    · filter_upwards [hae] with x hx
      exact (Continuous.tendsto (f := fun r : ℝ => cexp (t * r * I)) (by fun_prop) _).comp hx
  have h2 : Tendsto (fun n => charFun (P.map (g (ns n))) t) atTop
      (𝓝 (charFun (gaussianReal (∫ x, f x ∂P) (Var[f; P]).toNNReal) t)) := by
    simp only [(hg _).map_eq_gaussianReal, charFun_gaussianReal]
    have a : Tendsto (fun n => ((∫ x, g (ns n) x ∂P : ℝ) : ℂ)) atTop
        (𝓝 ((∫ x, f x ∂P : ℝ) : ℂ)) :=
      (continuous_ofReal.tendsto _).comp (hmean.comp hns.tendsto_atTop)
    have b : Tendsto (fun n => (((Var[g (ns n); P]).toNNReal : ℝ) : ℂ)) atTop
        (𝓝 (((Var[f; P]).toNNReal : ℝ) : ℂ)) :=
      (continuous_ofReal.tendsto _).comp ((NNReal.continuous_coe.tendsto _).comp
        ((continuous_real_toNNReal.tendsto _).comp (hvar.comp hns.tendsto_atTop)))
    exact (((a.const_mul _).mul_const _).sub ((b.mul_const _).div_const _)).cexp
  exact tendsto_nhds_unique h1 h2

/-- `(x, f x)` is jointly Gaussian. -/
lemma CMPair.joint {Y : X} {f : X → ℝ} (h : CMPair μ Y f) :
    HasGaussianLaw (fun x => (x, f x)) μ := by
  have hm : AEMeasurable (fun x => (x, f x)) μ := aemeasurable_id.prodMk h.memLp.aemeasurable
  refine ⟨hm, ⟨fun M => ?_⟩⟩
  obtain ⟨L, hL⟩ := h.approx
  set ℓ : StrongDual ℝ X := M ∘L .inl ℝ X ℝ
  set c : ℝ := M (0, 1)
  have hM : ∀ (x : X) (r : ℝ), M (x, r) = ℓ x + c * r := by
    intro x r
    have : ((x, r) : X × ℝ) = (x, 0) + r • ((0:X), (1:ℝ)) := by simp
    rw [this, map_add, map_smul, smul_eq_mul, mul_comm]; rfl
  have hMf : MemLp (fun x => M (x, f x)) 2 μ := by
    simp only [hM]
    exact (IsGaussian.memLp_dual μ ℓ 2 (by simp)).add (h.memLp.const_mul c)
  have key := gaussian_of_tendsto (P := μ) (g := fun n => ⇑(ℓ + c • L n))
    (f := fun x => M (x, f x))
    (fun n => (IsGaussian.hasGaussianLaw_id (μ := μ)).map (ℓ + c • L n))
    (fun n => IsGaussian.memLp_dual μ _ 2 (by simp)) hMf (by
      have e : ∀ n, ⇑(ℓ + c • L n) - (fun x => M (x, f x)) = c • (⇑(L n) - f) := by
        intro n; funext x
        simp [hM]; ring
      simp only [e, eLpNorm_const_smul]
      simpa using ENNReal.Tendsto.const_mul hL (Or.inr (by simp : ‖c‖ₑ ≠ ∞)))
  rw [AEMeasurable.map_map_of_aemeasurable M.continuous.aemeasurable hm,
    integral_map hm M.continuous.aestronglyMeasurable,
    variance_map M.continuous.aemeasurable hm]
  exact key

/-- Every functional `L₀` gives a Cameron-Martin pair: `Y` is the covariance of `L₀` with `x`.
These directions are dense in the Cameron-Martin space. -/
lemma cmPair_dual (L₀ : StrongDual ℝ X) :
    CMPair μ (∫ x, (L₀ x - μ[L₀]) • x ∂μ) L₀ := by
  have h2 : ∀ L : StrongDual ℝ X, MemLp L 2 μ := fun L => IsGaussian.memLp_dual μ L 2 (by simp)
  refine ⟨h2 L₀, ⟨fun _ => L₀, by simp⟩, fun L => ?_⟩
  have hc : MemLp (fun x => L₀ x - μ[L₀]) 2 μ := (h2 L₀).sub (memLp_const _)
  have hi : Integrable (fun x => (L₀ x - μ[L₀]) • x) μ :=
    memLp_one_iff_integrable.mp (hc.smul (IsGaussian.memLp_two_id (μ := μ)))
  rw [← L.integral_comp_comm hi, covariance]
  simp only [map_smul, smul_eq_mul]
  have a : Integrable (fun x => (L₀ x - μ[L₀]) * L x) μ := hc.integrable_mul (h2 L)
  have b : Integrable (fun x => (L₀ x - μ[L₀]) * μ[L]) μ :=
    (hc.integrable one_le_two).mul_const _
  have z : ∫ x, (L₀ x - μ[L₀]) ∂μ = 0 := by
    rw [integral_sub ((h2 L₀).integrable one_le_two) (integrable_const _)]; simp
  have e : ∫ x, (L x - μ[L]) * (L₀ x - μ[L₀]) ∂μ
      = ∫ x, ((L₀ x - μ[L₀]) * L x - (L₀ x - μ[L₀]) * μ[L]) ∂μ := by
    congr 1; funext x; ring
  rw [e, integral_sub a b, integral_mul_const, z, zero_mul, sub_zero]

/-- **Splitting.** `μ` is the law of `W + T • Y` with `T` real, independent of `W`, and Gaussian
with nonzero variance. -/
theorem CMPair.split {Y : X} {f : X → ℝ} (h : CMPair μ Y f) (hY : Y ≠ 0) :
    ∃ (ρ : Measure X) (m : ℝ) (v : ℝ≥0), IsProbabilityMeasure ρ ∧ v ≠ 0 ∧
      μ = (ρ.prod (gaussianReal m v)).map (fun p => p.1 + p.2 • Y) := by
  set σ := Var[f; μ] with hσ
  have h2 : ∀ L : StrongDual ℝ X, MemLp L 2 μ := fun L => IsGaussian.memLp_dual μ L 2 (by simp)
  have hσ0 : σ ≠ 0 := by
    intro h0
    refine hY (SeparatingDual.eq_zero_of_forall_dual_eq_zero (R := ℝ) fun L => ?_)
    have hc : f =ᵐ[μ] fun _ => μ[f] :=
      (evariance_eq_zero_iff h.memLp.aemeasurable).mp (by
        rw [← h.memLp.ofReal_variance_eq, ← hσ, h0, ENNReal.ofReal_zero])
    have : cov[L, f; μ] = cov[L, fun _ => μ[f]; μ] := by
      unfold covariance
      refine integral_congr_ae ?_
      filter_upwards [hc] with x hx
      rw [hx]; simp
    rw [← h.cov L, this, covariance_const_right]
  have hσpos : 0 < σ := lt_of_le_of_ne (variance_nonneg _ _) hσ0.symm
  set T : X → ℝ := fun x => σ⁻¹ * f x with hT
  set Wf : X → X := fun x => x - T x • Y with hW
  have hj := h.joint
  have hjW : HasGaussianLaw (fun x => (Wf x, T x)) μ := by
    let Φ : X × ℝ →L[ℝ] X × ℝ :=
      (ContinuousLinearMap.fst ℝ X ℝ -
          (σ⁻¹ • ContinuousLinearMap.snd ℝ X ℝ).smulRight Y).prod
        (σ⁻¹ • ContinuousLinearMap.snd ℝ X ℝ)
    have e : (fun x => (Wf x, T x)) = Φ ∘ fun x => (x, f x) := by
      funext x; simp [Φ, hW, hT]
    rw [e]; exact hj.map Φ
  have hind : IndepFun Wf T μ := by
    refine hjW.indepFun_of_covariance_strongDual fun L₁ L₂ => ?_
    have e1 : L₁ ∘ Wf = (L₁ : X → ℝ) - fun x => (σ⁻¹ * L₁ Y) * f x := by
      funext x; simp [hW, hT, mul_right_comm]
    have e2 : L₂ ∘ T = fun x => (σ⁻¹ * L₂ 1) * f x := by
      funext x
      have : T x = T x • (1:ℝ) := by simp
      rw [Function.comp_apply, this, map_smul, smul_eq_mul]; simp only [hT]; ring
    rw [e1, e2, covariance_const_mul_right,
      covariance_sub_left (h2 L₁) (h.memLp.const_mul _) h.memLp,
      covariance_const_mul_left, covariance_self h.memLp.aemeasurable, h.cov, ← hσ]
    field_simp
    ring
  have hWm : AEMeasurable Wf μ := hjW.fst.aemeasurable
  have hTm : AEMeasurable T μ := hjW.snd.aemeasurable
  have : IsProbabilityMeasure (μ.map Wf) := inferInstance
  refine ⟨μ.map Wf, ∫ x, T x ∂μ, (Var[T; μ]).toNNReal, this, ?_, ?_⟩
  · have : Var[T; μ] = σ⁻¹ ^ 2 * σ := by rw [hT, variance_const_mul, ← hσ]
    rw [this, Ne, Real.toNNReal_eq_zero, not_le]
    exact mul_pos (pow_pos (inv_pos.mpr hσpos) 2) hσpos
  · rw [← hjW.snd.map_eq_gaussianReal,
      ← (indepFun_iff_map_prod_eq_prod_map_map hWm hTm).mp hind,
      AEMeasurable.map_map_of_aemeasurable
        (show Measurable fun p : X × ℝ => p.1 + p.2 • Y from
          measurable_line (z := (id : X → X)) measurable_id Y).aemeasurable (hWm.prodMk hTm)]
    have : ((fun p : X × ℝ => p.1 + p.2 • Y) ∘ fun x => (Wf x, T x)) = id := by
      funext x; simp [hW]
    refine Measure.map_id.symm.trans (congrArg (fun g => μ.map g) this.symm)

/-- **Item 4.** Null sections along a Cameron-Martin vector: the set is null for *every*
translate of `μ`, not only for Cameron-Martin translates. -/
theorem CMPair.translate_null {Y : X} {f : X → ℝ} (h : CMPair μ Y f) (hY : Y ≠ 0)
    {A : Set X} (hA : MeasurableSet A) (hl : ∀ x : X, volume {t : ℝ | x + t • Y ∈ A} = 0)
    (a : X) : μ ((fun x => x + a) ⁻¹' A) = 0 := by
  obtain ⟨ρ, m, v, _, hv, e⟩ := h.split hY
  rw [e]
  refine null_of_null_lines ρ _ (gaussianReal_absolutelyContinuous m hv) (z := id)
    measurable_id ((measurable_add_const a) hA) fun x => ?_
  have : {t : ℝ | x + t • Y ∈ (fun x => x + a) ⁻¹' A} = {t : ℝ | (x + a) + t • Y ∈ A} := by
    ext t; simp [add_right_comm]
  rw [this]; exact hl _

/-- REVIEW 5.3 in a chart: `Ψ (z₀ + x) ∉ S` almost surely. The line condition must hold in the
direction `Y` that belongs to the noise (the `V` of 5.3). -/
theorem CMPair.chart_null {Y : X} {f : X → ℝ} (h : CMPair μ Y f) (hY : Y ≠ 0)
    {M : Type*} [TopologicalSpace M] {U : Set X} {Ψ : X → M} {S : Set M}
    (hA : MeasurableSet (U ∩ Ψ ⁻¹' S))
    (hline : ∀ (z : X) (p q : ℝ), z + p • Y ∈ U → z + q • Y ∈ U →
      Ψ (z + p • Y) ∈ S → Ψ (z + q • Y) ∈ S → p = q) (z₀ : X) :
    μ {x | x + z₀ ∈ U ∧ Ψ (x + z₀) ∈ S} = 0 :=
  h.translate_null hY hA (fun z =>
    (show {t : ℝ | z + t • Y ∈ U ∩ Ψ ⁻¹' S}.Subsingleton from
      fun p hp q hq => hline z p q hp.1 hq.1 hp.2 hq.2).countable.measure_zero _) z₀

/-- **Cameron-Martin theorem** (absolute continuity direction): `μ(· - Y) ≪ μ`. -/
theorem CMPair.quasiInvariant {Y : X} {f : X → ℝ} (h : CMPair μ Y f) :
    μ.map (fun x => x + Y) ≪ μ := by
  by_cases hY : Y = 0
  · have : (fun x : X => x + Y) = id := by funext x; simp [hY]
    rw [this, Measure.map_id]
  obtain ⟨ρ, m, v, _, hv, e⟩ := h.split hY
  have hl := measurable_line (z := (id : X → X)) measurable_id Y
  have shift : (gaussianReal m v).map (· + 1) ≪ gaussianReal m v := by
    rw [gaussianReal_map_add_const]
    exact (gaussianReal_absolutelyContinuous _ hv).trans (gaussianReal_absolutelyContinuous' _ hv)
  have key : μ.map (fun x => x + Y)
      = (ρ.prod ((gaussianReal m v).map (· + 1))).map (fun p => p.1 + p.2 • Y) := by
    conv_lhs => rw [e]
    have hp : ρ.prod ((gaussianReal m v).map (· + 1))
        = (ρ.prod (gaussianReal m v)).map (Prod.map id (· + 1)) := by
      rw [← Measure.map_prod_map ρ (gaussianReal m v) measurable_id (measurable_add_const 1),
        Measure.map_id]
    have hl' : Measurable fun p : X × ℝ => p.1 + p.2 • Y := hl
    rw [hp, Measure.map_map (measurable_add_const Y) hl',
      Measure.map_map hl' (measurable_id.prodMap (measurable_add_const 1))]
    congr 1
    funext p
    simp [add_smul, add_assoc]
  rw [key]
  conv_rhs => rw [e]
  exact ((Measure.AbsolutelyContinuous.rfl).prod shift).map hl

end Prevalence
