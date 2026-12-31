import Mathlib

/-!
# Steps 3 and 4 of VERIFY.md Section 3.4: Jensen, Tonelli, Chebyshev

The exponent `s` of the extension enters the proof here and only here.
-/

namespace KerrW1s

open MeasureTheory Set ENNReal

/-- **Jensen's inequality on a probability space**, exponent `s ≥ 1`:
`(∫ f)^s ≤ ∫ f^s`. -/
theorem lintegral_rpow_le_of_prob {α : Type*} [MeasurableSpace α] (μ : Measure α)
    [IsProbabilityMeasure μ] {f : α → ℝ≥0∞} (hf : AEMeasurable f μ) {s : ℝ} (hs : 1 ≤ s) :
    (∫⁻ a, f a ∂μ) ^ s ≤ ∫⁻ a, f a ^ s ∂μ := by
  rcases eq_or_lt_of_le hs with rfl | hs1
  · simp
  have hs0 : 0 < s := by linarith
  have hpq := Real.HolderConjugate.conjExponent hs1
  have h := ENNReal.lintegral_mul_le_Lp_mul_Lq μ hpq hf (aemeasurable_const (b := (1:ℝ≥0∞)))
  simp only [Pi.mul_apply, mul_one, ENNReal.one_rpow, lintegral_const, measure_univ] at h
  calc (∫⁻ a, f a ∂μ) ^ s ≤ ((∫⁻ a, f a ^ s ∂μ) ^ (1 / s)) ^ s :=
        ENNReal.rpow_le_rpow h hs0.le
    _ = ∫⁻ a, f a ^ s ∂μ := by
        rw [← ENNReal.rpow_mul, one_div, inv_mul_cancel₀ hs0.ne', ENNReal.rpow_one]

/-- **Bound (3.4): Jensen on `[0,1]` and Tonelli.**

`f ω σ ≥ 0` is the integrand of an edge integral (in the application: the stopped pointwise
norm of the chart Christoffel array at the point of the edge with parameter `σ`). If for every
`σ ∈ [0,1]` the slice satisfies `∫ f(·,σ)^s dν ≤ A` (the output of the change of variables),
then `I(ω) = ∫_0^1 f(ω,σ) dσ` satisfies `∫ I^s dν ≤ A`. -/
theorem edge_integral_rpow_le {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [SFinite ν]
    {f : Ω → ℝ → ℝ≥0∞} (hf : Measurable (Function.uncurry f)) {s : ℝ} (hs : 1 ≤ s) {A : ℝ≥0∞}
    (hslice : ∀ σ ∈ Icc (0:ℝ) 1, ∫⁻ ω, f ω σ ^ s ∂ν ≤ A) :
    ∫⁻ ω, (∫⁻ σ in Icc (0:ℝ) 1, f ω σ) ^ s ∂ν ≤ A := by
  have : IsProbabilityMeasure (volume.restrict (Icc (0:ℝ) 1)) :=
    ⟨by simp⟩
  have hfs : Measurable (Function.uncurry fun ω σ => f ω σ ^ s) :=
    hf.pow_const s
  calc ∫⁻ ω, (∫⁻ σ in Icc (0:ℝ) 1, f ω σ) ^ s ∂ν
      ≤ ∫⁻ ω, (∫⁻ σ in Icc (0:ℝ) 1, f ω σ ^ s) ∂ν :=
        lintegral_mono fun ω => lintegral_rpow_le_of_prob _
          (hf.comp measurable_prodMk_left).aemeasurable hs
    _ = ∫⁻ σ in Icc (0:ℝ) 1, (∫⁻ ω, f ω σ ^ s ∂ν) :=
        lintegral_lintegral_swap hfs.aemeasurable
    _ ≤ ∫⁻ _σ in Icc (0:ℝ) 1, A :=
        setLIntegral_mono measurable_const hslice
    _ = A := by simp

/-- **Exceptional set (3.2): Chebyshev with exponent `s`, and the union over the edges.**

`ι` is the finite set of edges (4 edges × 3 fields × `N-1` sizes in the application).
For every edge `e`, `f e ω σ ≥ 0` is jointly measurable and its slices satisfy
`∫ f(·,σ)^s dν ≤ A` for `σ ∈ [0,1]`. `R ∈ (0,∞)` is the threshold. Then the set of `ω` for
which some edge integral `∫_0^1 f e ω σ dσ` exceeds `R` has measure at most `#ι · A / R^s`.
Jensen (exponent `s ≥ 1`), Tonelli and Chebyshev are inside the proof. -/
theorem exceptional_set_bound {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [SFinite ν]
    {ι : Type*} [Fintype ι] {f : ι → Ω → ℝ → ℝ≥0∞}
    (hf : ∀ e, Measurable (Function.uncurry (f e))) {s : ℝ} (hs : 1 ≤ s) {A R : ℝ≥0∞}
    (hR0 : R ≠ 0) (hRtop : R ≠ ∞)
    (hslice : ∀ e, ∀ σ ∈ Icc (0:ℝ) 1, ∫⁻ ω, f e ω σ ^ s ∂ν ≤ A) :
    ν {ω | ∃ e, R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ} ≤ Fintype.card ι * (A / R ^ s) := by
  have hs0 : 0 < s := by linarith
  have hRs0 : R ^ s ≠ 0 := (ENNReal.rpow_pos (pos_iff_ne_zero.mpr hR0) hRtop).ne'
  have hRstop : R ^ s ≠ ∞ := ENNReal.rpow_ne_top_of_nonneg hs0.le hRtop
  have hone : ∀ e, ν {ω | R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ} ≤ A / R ^ s := by
    intro e
    have hI : Measurable fun ω => ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ :=
      (hf e).lintegral_prod_right'
    have hsub : {ω | R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ}
        ⊆ {ω | R ^ s ≤ (∫⁻ σ in Icc (0:ℝ) 1, f e ω σ) ^ s} :=
      fun ω hω => ENNReal.rpow_le_rpow (le_of_lt hω) hs0.le
    have hcheb := mul_meas_ge_le_lintegral (μ := ν) (hI.pow_const s) (R ^ s)
    have hint := edge_integral_rpow_le ν (hf e) hs (hslice e)
    rw [ENNReal.le_div_iff_mul_le (Or.inl hRs0) (Or.inl hRstop), mul_comm]
    exact (mul_le_mul' le_rfl (measure_mono hsub)).trans (hcheb.trans hint)
  have hunion : {ω | ∃ e, R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ}
      = ⋃ e, {ω | R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ} := by
    ext ω; simp
  rw [hunion]
  calc ν (⋃ e, {ω | R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ})
      ≤ ∑ e, ν {ω | R < ∫⁻ σ in Icc (0:ℝ) 1, f e ω σ} := measure_iUnion_fintype_le _ _
    _ ≤ ∑ _e : ι, A / R ^ s := Finset.sum_le_sum fun e _ => hone e
    _ = Fintype.card ι * (A / R ^ s) := by simp

/-- **Change of variables (VERIFY.md 3.4, Step 3), abstract form.**

`S c` are disjoint pieces of the parameter space (one for each chart `c`), `pos : Ω → Y` is the
chart position, `g c ≥ 0` is the pointwise norm of the Christoffel array of chart `c` with
`∫ (g c)^s dμ ≤ b`. The hypothesis `hcov` is the inequality `dν ≤ κ dμ` under `pos` on `S c`,
tested against the function `(g c)^s`. Then the slice integral is at most `#charts · κ · b`. -/
theorem slice_bound_of_pushforward {Ω Y : Type*} [MeasurableSpace Ω] [MeasurableSpace Y]
    (ν : Measure Ω) (μ : Measure Y) {κ b : ℝ≥0∞} {n : ℕ} {s : ℝ}
    (S : Fin n → Set Ω) (hS : ∀ c, MeasurableSet (S c))
    (hdisj : Pairwise fun c c' => Disjoint (S c) (S c'))
    (pos : Ω → Y) (g : Fin n → Y → ℝ≥0∞) (F : Ω → ℝ≥0∞)
    (hF : ∀ ω, F ω ≤ ∑ c, (S c).indicator (fun ω => g c (pos ω)) ω)
    (hcov : ∀ c, ∫⁻ ω in S c, g c (pos ω) ^ s ∂ν ≤ κ * ∫⁻ y, g c y ^ s ∂μ)
    (hg : ∀ c, ∫⁻ y, g c y ^ s ∂μ ≤ b) (hs : 0 < s) :
    ∫⁻ ω, F ω ^ s ∂ν ≤ n * (κ * b) := by
  -- at each point at most one indicator is nonzero
  have hpt : ∀ ω, F ω ^ s ≤ ∑ c, (S c).indicator (fun ω => g c (pos ω) ^ s) ω := by
    intro ω
    by_cases h : ∃ c, ω ∈ S c
    · obtain ⟨c, hc⟩ := h
      have huniq : ∀ c', c' ≠ c → ω ∉ S c' := fun c' hne hc' =>
        (Set.disjoint_left.mp (hdisj hne) hc') hc
      have e1 : ∑ c', (S c').indicator (fun ω => g c' (pos ω)) ω = g c (pos ω) := by
        rw [Finset.sum_eq_single c]
        · simp [hc]
        · intro c' _ hne; simp [huniq c' hne]
        · simp
      have e2 : ∑ c', (S c').indicator (fun ω => g c' (pos ω) ^ s) ω = g c (pos ω) ^ s := by
        rw [Finset.sum_eq_single c]
        · simp [hc]
        · intro c' _ hne; simp [huniq c' hne]
        · simp
      rw [e2]
      exact ENNReal.rpow_le_rpow ((hF ω).trans e1.le) hs.le
    · push Not at h
      have e1 : F ω = 0 := by
        have := hF ω
        simpa [h] using this
      rw [e1, ENNReal.zero_rpow_of_pos hs]; simp
  set Φ : Ω → ℝ≥0∞ := fun ω => ∑ c, (S c).indicator (fun ω => g c (pos ω) ^ s) ω with hΦ
  have hΦsupp : ∀ ω, Φ ω = (⋃ c, S c).indicator Φ ω := by
    intro ω
    by_cases h : ω ∈ ⋃ c, S c
    · rw [Set.indicator_of_mem h]
    · rw [Set.indicator_of_notMem h]
      have h' : ∀ c, ω ∉ S c := fun c hc => h (Set.mem_iUnion.mpr ⟨c, hc⟩)
      simp [hΦ, h']
  have hΦon : ∀ c, ∀ ω ∈ S c, Φ ω = g c (pos ω) ^ s := by
    intro c ω hc
    have huniq : ∀ c', c' ≠ c → ω ∉ S c' := fun c' hne hc' =>
      (Set.disjoint_left.mp (hdisj hne) hc') hc
    simp only [hΦ]
    rw [Finset.sum_eq_single c]
    · simp [hc]
    · intro c' _ hne; simp [huniq c' hne]
    · simp
  calc ∫⁻ ω, F ω ^ s ∂ν ≤ ∫⁻ ω, Φ ω ∂ν := lintegral_mono hpt
    _ = ∫⁻ ω in ⋃ c, S c, Φ ω ∂ν := by
        rw [← lintegral_indicator (MeasurableSet.iUnion hS)]
        exact lintegral_congr hΦsupp
    _ = ∑ c, ∫⁻ ω in S c, Φ ω ∂ν := by
        rw [lintegral_iUnion hS hdisj, tsum_fintype]
    _ = ∑ c, ∫⁻ ω in S c, g c (pos ω) ^ s ∂ν := by
        refine Finset.sum_congr rfl fun c _ => ?_
        exact setLIntegral_congr_fun (hS c) (hΦon c)
    _ ≤ ∑ _c : Fin n, κ * b := Finset.sum_le_sum fun c _ =>
        (hcov c).trans (mul_le_mul' le_rfl (hg c))
    _ = n * (κ * b) := by simp

/-- **Change of variables (VERIFY.md 3.4, Step 3), Jacobian form.**

`φ` is injective and differentiable on the measurable set `S` (in the application: the map
`x ↦ ψ_c(ι(x + c_e(σ)))`), and its Jacobian determinant satisfies `|det φ'| ≥ c > 0` on `S`
(in the application `c = r / (C0² B²)`, from the isometry and the volume factor (3.1)).
Then `∫_S g(φ x) dx ≤ c⁻¹ ∫ g(y) dy` for every `g ≥ 0`. Only the determinant is used; no bound
on the Jacobian matrix is needed. No measurability of `g` is needed. -/
theorem change_of_variables_le {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] (μ : Measure E)
    [μ.IsAddHaarMeasure] {S : Set E} (hS : MeasurableSet S) {φ : E → E} {φ' : E → E →L[ℝ] E}
    (hφ : ∀ x ∈ S, HasFDerivWithinAt φ (φ' x) S x) (hinj : InjOn φ S) {c : ℝ} (hc : 0 < c)
    (hdet : ∀ x ∈ S, c ≤ |(φ' x).det|) (g : E → ℝ≥0∞) :
    ∫⁻ x in S, g (φ x) ∂μ ≤ ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ := by
  have hpt : ∀ x ∈ S, g (φ x) ≤ ENNReal.ofReal c⁻¹ * (ENNReal.ofReal |(φ' x).det| * g (φ x)) := by
    intro x hx
    have h1 : (1:ℝ) ≤ c⁻¹ * |(φ' x).det| := by
      rw [inv_mul_eq_div, le_div_iff₀ hc, one_mul]; exact hdet x hx
    rw [← mul_assoc, ← ENNReal.ofReal_mul (inv_nonneg.mpr hc.le)]
    calc g (φ x) = 1 * g (φ x) := (one_mul _).symm
      _ ≤ ENNReal.ofReal (c⁻¹ * |(φ' x).det|) * g (φ x) :=
          mul_le_mul' (by rw [← ENNReal.ofReal_one]; exact ENNReal.ofReal_le_ofReal h1) le_rfl
  calc ∫⁻ x in S, g (φ x) ∂μ
      ≤ ∫⁻ x in S, ENNReal.ofReal c⁻¹ * (ENNReal.ofReal |(φ' x).det| * g (φ x)) ∂μ := by
        apply lintegral_mono_ae
        rw [ae_restrict_iff' hS]
        exact Filter.Eventually.of_forall hpt
    _ = ENNReal.ofReal c⁻¹ * ∫⁻ x in S, ENNReal.ofReal |(φ' x).det| * g (φ x) ∂μ :=
        lintegral_const_mul' _ _ ENNReal.ofReal_ne_top
    _ = ENNReal.ofReal c⁻¹ * ∫⁻ y in φ '' S, g y ∂μ := by
        rw [lintegral_image_eq_lintegral_abs_det_fderiv_mul μ hS hφ hinj]
    _ ≤ ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ :=
        mul_le_mul' le_rfl (setLIntegral_le_lintegral _ _)

/-- **Change of variables with the parameter `m` (VERIFY.md 3.4, Step 3).**

The parameter space is a product `E × F` (points `(x, m)`) with the product measure. `S` is a
measurable set of parameter points whose `m`-components are in `Q0`, `η(Q0) ≤ q0`, and whose
`x`-components are in a measurable set `U` on which the position map `φ` is injective and
differentiable with `|det φ'| ≥ c > 0`. Then
`∫_S g(φ(x)) dx dm ≤ q0 c⁻¹ ∫ g(y) dy` for every `g ≥ 0`.
With `c = r / (C0² B²)` this is the inequality `change_of_variables` of the holonomy datum.
No measurability of `g` is needed. -/
theorem change_of_variables_fiber {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] (μ : Measure E)
    [μ.IsAddHaarMeasure] [MeasurableSpace F] (η : Measure F) [SFinite η]
    {S : Set (E × F)} (hS : MeasurableSet S) {Q0 : Set F} (hQ0 : MeasurableSet Q0)
    {q0 : ℝ≥0∞} (hη : η Q0 ≤ q0) (hSQ : ∀ z ∈ S, z.2 ∈ Q0)
    {U : Set E} (hU : MeasurableSet U) (hSU : ∀ z ∈ S, z.1 ∈ U)
    {φ : E → E} {φ' : E → E →L[ℝ] E} (hφ : ∀ x ∈ U, HasFDerivWithinAt φ (φ' x) U x)
    (hinj : InjOn φ U) {c : ℝ} (hc : 0 < c) (hdet : ∀ x ∈ U, c ≤ |(φ' x).det|)
    (g : E → ℝ≥0∞) :
    ∫⁻ z in S, g (φ z.1) ∂(μ.prod η) ≤ q0 * (ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ) := by
  set f : E × F → ℝ≥0∞ := S.indicator fun z => g (φ z.1) with hf
  set K : ℝ≥0∞ := ENNReal.ofReal c⁻¹ * ∫⁻ y, g y ∂μ with hK
  have hslice : ∀ m, ∫⁻ x, f (x, m) ∂μ ≤ Q0.indicator (fun _ => K) m := by
    intro m
    by_cases hm : m ∈ Q0
    · rw [Set.indicator_of_mem hm]
      calc ∫⁻ x, f (x, m) ∂μ ≤ ∫⁻ x, U.indicator (fun x => g (φ x)) x ∂μ := by
            refine lintegral_mono fun x => ?_
            simp only [hf]
            by_cases hz : (x, m) ∈ S
            · rw [Set.indicator_of_mem hz, Set.indicator_of_mem (hSU _ hz)]
            · rw [Set.indicator_of_notMem hz]; simp
        _ = ∫⁻ x in U, g (φ x) ∂μ := lintegral_indicator hU _
        _ ≤ K := change_of_variables_le μ hU hφ hinj hc hdet g
    · rw [Set.indicator_of_notMem hm]
      have : ∀ x, f (x, m) = 0 := by
        intro x
        simp only [hf]
        exact Set.indicator_of_notMem (fun hz => hm (hSQ _ hz)) _
      simp [this]
  calc ∫⁻ z in S, g (φ z.1) ∂(μ.prod η) = ∫⁻ z, f z ∂(μ.prod η) :=
        (lintegral_indicator hS _).symm
    _ = ∫⁻ z, f z.swap ∂(η.prod μ) := (lintegral_prod_swap f).symm
    _ ≤ ∫⁻ m, ∫⁻ x, f (x, m) ∂μ ∂η := lintegral_prod_le _
    _ ≤ ∫⁻ m, Q0.indicator (fun _ => K) m ∂η := lintegral_mono hslice
    _ = K * η Q0 := by rw [lintegral_indicator hQ0, setLIntegral_const]
    _ ≤ q0 * K := by rw [mul_comm]; exact mul_le_mul' hη le_rfl

end KerrW1s
