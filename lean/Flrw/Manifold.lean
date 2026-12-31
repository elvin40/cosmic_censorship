import Flrw.GenChart
import Mathlib.Geometry.Manifold.VectorBundle.Tangent
import Mathlib.Geometry.Manifold.MFDeriv.Atlas
import Mathlib.Topology.VectorBundle.Hom

/-! # Continuous Lorentzian extensions as manifolds

`LorentzMetric X`: a continuous field of Lorentzian forms on the tangent bundle of a `C¹` manifold `X`.
`ManifoldExtension M 𝔥 X`: an isometric `C¹` embedding of `(M,𝔥)`, `M ⊆ ℝ^(1+n)`, onto a proper subset of a
connected Hausdorff `C¹` manifold `X` of dimension `1+n` with a continuous Lorentzian metric.
`ManifoldExtension.exists_local`: such an extension gives a `LocalExtension M 𝔥`. This is the step from the manifold
to the chart that was a paper argument in `Flrw/Extension.lean`.

**Regularity.** `C¹` is the least class for which the definition has a meaning in Mathlib: the transition maps must be
`C¹`, so that the tangent bundle is a continuous vector bundle and "continuous metric" does not depend on the chart.
The compatibility of the metric under a change of charts is not a field: it is part of the topology of the bundle.
Manifolds of class `C^k`, `k ≥ 1`, or `C^∞` are covered (`IsManifold.of_le`). Second countability is not assumed. -/

open Set Filter Topology Rigidity Bundle
open scoped Manifold ContDiff

namespace Flrw.Gen

variable {n : ℕ}

/-- **A continuous Lorentzian metric** on a `C¹` manifold `X` modelled on `ℝ^(1+n)`. -/
structure LorentzMetric (n : ℕ) (X : Type*) [TopologicalSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X] where
  /-- A bilinear form on each tangent space. -/
  G : ∀ x : X, TangentSpace 𝓘(ℝ, V n) x →L[ℝ] TangentSpace 𝓘(ℝ, V n) x →L[ℝ] ℝ
  /-- The form is a continuous section of the bundle of bilinear forms. -/
  cont : Continuous fun x : X => TotalSpace.mk' (V n →L[ℝ] V n →L[ℝ] ℝ)
    (E := fun x : X => TangentSpace 𝓘(ℝ, V n) x →L[ℝ] TangentSpace 𝓘(ℝ, V n) x →L[ℝ] ℝ) x (G x)
  /-- In a suitable basis of each tangent space the form is the Minkowski form. -/
  lorentz : ∀ x : X, ∃ A : V n ≃L[ℝ] TangentSpace 𝓘(ℝ, V n) x, ∀ u v, G x (A u) (A v) = η u v

/-- **A continuous Lorentzian extension of `(M,𝔥)`**, `M ⊆ ℝ^(1+n)` open: a connected Hausdorff `C¹` manifold `X` of
dimension `1+n` with a continuous Lorentzian metric, and a `C¹` isometric embedding `ι` of `M` whose image is not `X`.
That `ι(M)` is open and that `ι⁻¹` is `C¹` are consequences (`isOpen_image_of_immersion`). The values of `ι` outside
`M` have no meaning. No time orientation, symmetry, or field equation is assumed. -/
structure ManifoldExtension (M : Set (V n)) (𝔥 : Met n) (X : Type*) [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X] extends LorentzMetric n X where
  /-- The embedding. -/
  ι : V n → X
  smooth : ContMDiffOn 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 ι M
  inj : InjOn ι M
  /-- The derivative is injective. This is part of "embedding"; it follows from `isometry` if `𝔥` is not degenerate. -/
  immersion : ∀ z ∈ M, Function.Injective (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) ι z)
  /-- `ι` is an isometry: `ι^* G = 𝔥`. -/
  isometry : ∀ z ∈ M, ∀ u v : V n, G (ι z) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) ι z u) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) ι z v) = 𝔥 z u v
  /-- The extension is proper. -/
  proper : ι '' M ≠ univ

variable {X : Type*} [TopologicalSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]

/-! ## The metric in a chart -/

namespace LorentzMetric

variable (L : LorentzMetric n X)

/-- The components of the metric in the chart at `q`. -/
noncomputable def inChart (q : X) : Met n := fun z =>
  let B : V n →L[ℝ] V n →L[ℝ] ℝ := L.G ((extChartAt 𝓘(ℝ, V n) q).symm z)
  let D : V n →L[ℝ] V n := mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (extChartAt 𝓘(ℝ, V n) q).symm z
  B.bilinearComp D D

theorem inChart_apply (q : X) (z u v : V n) : L.inChart q z u v = L.G ((extChartAt 𝓘(ℝ, V n) q).symm z)
    (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (extChartAt 𝓘(ℝ, V n) q).symm z u)
    (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (extChartAt 𝓘(ℝ, V n) q).symm z v) := rfl

omit [IsManifold 𝓘(ℝ, V n) 1 X] in
theorem symm_mem {q : X} {z : V n} (hz : z ∈ (extChartAt 𝓘(ℝ, V n) q).target) :
    (extChartAt 𝓘(ℝ, V n) q).symm z ∈ (chartAt (V n) q).source := by
  rw [← extChartAt_source 𝓘(ℝ, V n)]; exact (extChartAt 𝓘(ℝ, V n) q).map_target hz

theorem continuousOn_inChart (q : X) : ContinuousOn (L.inChart q) (extChartAt 𝓘(ℝ, V n) q).target := by
  have key : ∀ u v : V n, ContinuousOn (fun z => L.inChart q z u v) (extChartAt 𝓘(ℝ, V n) q).target := fun u v => by
    let t := trivializationAt (V n) (TangentSpace 𝓘(ℝ, V n) : X → Type _) q
    have hs : ∀ w : V n, ContinuousOn (fun x : X => (⟨x, t.symmL ℝ x w⟩ : TangentBundle 𝓘(ℝ, V n) X))
        (chartAt (V n) q).source := fun w => by
      have h1 : ContinuousOn (fun x : X => t.toOpenPartialHomeomorph.symm (x, w)) (chartAt (V n) q).source :=
        t.toOpenPartialHomeomorph.continuousOn_symm.comp (by fun_prop) fun x hx => by
          rw [t.target_eq]; exact ⟨hx, mem_univ _⟩
      refine h1.congr fun x hx => ?_
      have hb : x ∈ t.baseSet := hx
      exact (congrArg (TotalSpace.mk x) (t.symmL_apply (R := ℝ) hb w)).trans (t.mk_symm hb w)
    have h1 := (L.cont.continuousOn (s := (chartAt (V n) q).source)).clm_bundle_apply₂ (F₁ := V n) (F₂ := V n) (hs u) (hs v)
    have h2 : ContinuousOn (fun x : X => L.G x (t.symmL ℝ x u) (t.symmL ℝ x v)) (chartAt (V n) q).source := by
      intro x hx
      have h3 := h1 x hx
      simp only [FiberBundle.continuousWithinAt_totalSpace] at h3
      exact h3.2
    refine (h2.comp (continuousOn_extChartAt_symm q) fun z hz => symm_mem hz).congr fun z hz => ?_
    have h3 := TangentBundle.symmL_trivializationAt (I := 𝓘(ℝ, V n)) (symm_mem hz)
    rw [(extChartAt 𝓘(ℝ, V n) q).right_inv hz, ModelWithCorners.range_eq_univ, mfderivWithin_univ] at h3
    rw [inChart_apply, ← h3]; rfl
  exact continuousOn_clm_apply.2 fun u => continuousOn_clm_apply.2 fun v => key u v

theorem lorentzAt_inChart {q : X} {z : V n} (hz : z ∈ (extChartAt 𝓘(ℝ, V n) q).target) : LorentzAt (L.inChart q) z := by
  obtain ⟨A, hA⟩ := L.lorentz ((extChartAt 𝓘(ℝ, V n) q).symm z)
  have h := isInvertible_mfderivWithin_extChartAt_symm (I := 𝓘(ℝ, V n)) hz
  rw [ModelWithCorners.range_eq_univ, mfderivWithin_univ] at h
  obtain ⟨B, hB⟩ := h
  refine ⟨A.trans B.symm, fun u v => ?_⟩
  rw [inChart_apply, ← hA, ← hB]
  congr 1
  · congr 1; exact B.apply_symm_apply _
  · exact B.apply_symm_apply _

end LorentzMetric

/-! ## Inverse of an immersion of full dimension -/

/-- **Inverse function theorem in the chart at `q`.** An immersion `F` of a neighborhood of `p ∈ ℝ^(1+n)` with `F p` in
the chart at `q` has a `C¹` local inverse in this chart. -/
theorem exists_chart_inverse {F : V n → X} {p : V n} {q : X} (hF : ContMDiffAt 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 F p)
    (hi : Function.Injective (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F p)) (hq : F p ∈ (chartAt (V n) q).source) :
    ∃ ψ : V n → V n, ContDiffAt ℝ 1 ψ (extChartAt 𝓘(ℝ, V n) q (F p)) ∧ ψ (extChartAt 𝓘(ℝ, V n) q (F p)) = p ∧
      ∀ᶠ y in 𝓝 (extChartAt 𝓘(ℝ, V n) q (F p)), F (ψ y) = (extChartAt 𝓘(ℝ, V n) q).symm y := by
  set e := extChartAt 𝓘(ℝ, V n) q with he
  have hq' : F p ∈ e.source := by rw [he, extChartAt_source]; exact hq
  have hsm : ContMDiffAt 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 e (F p) := contMDiffAt_extChartAt' hq
  have hf : ContDiffAt ℝ 1 (e ∘ F) p := (hsm.comp p hF).contDiffAt
  have hd : fderiv ℝ (e ∘ F) p = (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) e (F p)).comp (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F p) := by
    exact mfderiv_eq_fderiv.symm.trans (mfderiv_comp p (hsm.mdifferentiableAt one_ne_zero) (hF.mdifferentiableAt one_ne_zero))
  have hinj : Function.Injective (fderiv ℝ (e ∘ F) p) := by
    obtain ⟨B, hB⟩ := isInvertible_mfderiv_extChartAt (I := 𝓘(ℝ, V n)) hq'
    rw [hd, ← hB]; exact B.injective.comp hi
  let f := (LinearEquiv.ofInjectiveEndo (fderiv ℝ (e ∘ F) p : V n →ₗ[ℝ] V n) hinj).toContinuousLinearEquiv
  have hff : HasFDerivAt (e ∘ F) (f : V n →L[ℝ] V n) p := by
    have h1 := (hf.differentiableAt one_ne_zero).hasFDerivAt
    have e1 : (f : V n →L[ℝ] V n) = fderiv ℝ (e ∘ F) p := by ext v; rfl
    rwa [e1]
  have hst : HasStrictFDerivAt (e ∘ F) (f : V n →L[ℝ] V n) p := hf.hasStrictFDerivAt hff one_ne_zero
  have hl := hf.to_localInverse hff one_ne_zero
  have h0 : hf.localInverse hff one_ne_zero (e (F p)) = p := hst.localInverse_apply_image
  refine ⟨hf.localInverse hff one_ne_zero, hl, h0, ?_⟩
  have h1 : ∀ᶠ y in 𝓝 (e (F p)), F (hf.localInverse hff one_ne_zero y) ∈ e.source := by
    have hc : ContinuousAt (fun y => F (hf.localInverse hff one_ne_zero y)) (e (F p)) :=
      ContinuousAt.comp (g := F) (by rw [h0]; exact hF.continuousAt) hl.continuousAt
    exact hc.eventually_mem (by rw [h0]; exact extChartAt_source_mem_nhds' hq')
  have h2 : ∀ᶠ y in 𝓝 (e (F p)), (e ∘ F) (hf.localInverse hff one_ne_zero y) = y := hst.eventually_right_inverse
  filter_upwards [h1, h2] with y h1 h2
  rw [← e.left_inv h1]; exact congrArg e.symm h2

/-- The image of an immersion of full dimension is open. -/
theorem isOpen_image_of_immersion {F : V n → X} {M : Set (V n)} (hM : IsOpen M)
    (hF : ContMDiffOn 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 F M)
    (hi : ∀ z ∈ M, Function.Injective (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F z)) : IsOpen (F '' M) := by
  rw [isOpen_iff_mem_nhds]
  rintro _ ⟨p, hp, rfl⟩
  obtain ⟨ψ, h1, h2, h3⟩ := exists_chart_inverse (q := F p) (hF.contMDiffAt (hM.mem_nhds hp)) (hi p hp) (mem_chart_source _ _)
  have h4 : ∀ᶠ y in 𝓝 (extChartAt 𝓘(ℝ, V n) (F p) (F p)), ψ y ∈ M :=
    h1.continuousAt.eventually_mem (by rw [h2]; exact hM.mem_nhds hp)
  filter_upwards [(continuousAt_extChartAt (I := 𝓘(ℝ, V n)) (F p)).eventually (h3.and h4),
    extChartAt_source_mem_nhds (I := 𝓘(ℝ, V n)) (F p)] with x hx hxs
  exact ⟨_, hx.2, by rw [hx.1, (extChartAt 𝓘(ℝ, V n) (F p)).left_inv hxs]⟩

/-- A local inverse `ψ` of an isometry `F` is an isometry for the metric in the chart. -/
theorem LorentzMetric.isometry_inverse (L : LorentzMetric n X) {F : V n → X} {ψ : V n → V n} {𝔥 : Met n} {z : V n} {q : X}
    (hF : ContMDiffAt 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 F (ψ z)) (hψ : ContDiffAt ℝ 1 ψ z)
    (h : ∀ᶠ y in 𝓝 z, F (ψ y) = (extChartAt 𝓘(ℝ, V n) q).symm y)
    (hi : ∀ u v : V n, L.G (F (ψ z)) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F (ψ z) u) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F (ψ z) v) =
      𝔥 (ψ z) u v) (u v : V n) :
    𝔥 (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z v) = L.inChart q z u v := by
  have hd : mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (F ∘ ψ) z =
      (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F (ψ z)).comp (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) ψ z) :=
    mfderiv_comp z (hF.mdifferentiableAt one_ne_zero) (hψ.contMDiffAt.mdifferentiableAt one_ne_zero)
  have h' : F ∘ ψ =ᶠ[𝓝 z] (extChartAt 𝓘(ℝ, V n) q).symm := h
  have hm : ∀ w : V n, (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (extChartAt 𝓘(ℝ, V n) q).symm z w : V n) =
      mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F (ψ z) (fderiv ℝ ψ z w) := fun w => by
    have h1 : (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (F ∘ ψ) z : V n →L[ℝ] V n) =
      mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (extChartAt 𝓘(ℝ, V n) q).symm z := h'.mfderiv_eq
    exact (congrArg (fun T : V n →L[ℝ] V n => T w) h1).symm.trans ((congrArg (fun T : V n →L[ℝ] V n => T w) hd).trans
      (congrArg (fun T : V n →L[ℝ] V n => mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F (ψ z) (T w)) mfderiv_eq_fderiv))
  have hG : ∀ (x y : X) (_ : x = y) (a b : V n), L.G x a b = L.G y a b := by rintro x _ rfl a b; rfl
  rw [← hi, L.inChart_apply]
  refine (hG _ _ h.self_of_nhds _ _).trans ?_
  exact (congrArg₂ (fun a b : V n => L.G ((extChartAt 𝓘(ℝ, V n) q).symm z) a b) (hm u) (hm v)).symm

/-- The field `immersion` is not an additional condition: it follows from `isometry` if `𝔥 z` is not degenerate. -/
theorem injective_of_isometry (L : LorentzMetric n X) {F : V n → X} {𝔥 : Met n} {z : V n}
    (hi : ∀ u v : V n, L.G (F z) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F z u) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F z v) = 𝔥 z u v)
    (hd : ∀ u : V n, (∀ v, 𝔥 z u v = 0) → u = 0) : Function.Injective (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) F z) := by
  rw [injective_iff_map_eq_zero]
  intro u hu
  refine hd u fun v => (hi u v).symm.trans ?_
  rw [hu]; simp

/-! ## From the manifold to the chart -/

/-- A nonempty open proper subset of a connected space has a boundary point. -/
theorem exists_boundary_point [ConnectedSpace X] {S : Set X} (hS : IsOpen S) (hne : S.Nonempty) (hp : S ≠ univ) :
    ∃ q, q ∈ closure S ∧ q ∉ S := by
  by_contra hcon
  push Not at hcon
  exact (isClopen_iff.1 ⟨isClosed_of_closure_subset hcon, hS⟩).elim hne.ne_empty hp

namespace ManifoldExtension

variable [T2Space X] [ConnectedSpace X] {M : Set (V n)} {𝔥 : Met n} (E : ManifoldExtension M 𝔥 X)

theorem isOpen_image (hM : IsOpen M) : IsOpen (E.ι '' M) := isOpen_image_of_immersion hM E.smooth E.immersion

open Classical in
/-- **The chart of the extension at a point `q`**, with all fields of `ExtChart`. -/
noncomputable def toExtChart (hM : IsOpen M) (q : X) : ExtChart M 𝔥 :=
  have : Nonempty (V n) := ⟨0⟩
  have inv : ∀ p ∈ M, Function.invFunOn E.ι M (E.ι p) = p := fun p hp => E.inj.leftInvOn_invFunOn hp
  have key : ∀ z ∈ (extChartAt 𝓘(ℝ, V n) q).target ∩ (extChartAt 𝓘(ℝ, V n) q).symm ⁻¹' (E.ι '' M),
      ∃ ψ : V n → V n, ContDiffAt ℝ 1 ψ z ∧ ψ z ∈ M ∧ (∀ᶠ y in 𝓝 z, E.ι (ψ y) = (extChartAt 𝓘(ℝ, V n) q).symm y) ∧
        (fun y => Function.invFunOn E.ι M ((extChartAt 𝓘(ℝ, V n) q).symm y)) =ᶠ[𝓝 z] ψ := by
    rintro z ⟨hz, p, hp, hpz⟩
    have hs : E.ι p ∈ (chartAt (V n) q).source := by rw [hpz]; exact LorentzMetric.symm_mem hz
    obtain ⟨ψ, h1, h2, h3⟩ := exists_chart_inverse (E.smooth.contMDiffAt (hM.mem_nhds hp)) (E.immersion p hp) hs
    rw [hpz, (extChartAt 𝓘(ℝ, V n) q).right_inv hz] at h1 h2 h3
    refine ⟨ψ, h1, h2 ▸ hp, h3, ?_⟩
    filter_upwards [h3, h1.continuousAt.eventually_mem (by rw [h2]; exact hM.mem_nhds hp)] with y a b
    rw [← a, inv _ b]
  { U := (extChartAt 𝓘(ℝ, V n) q).target
    isOpen_U := isOpen_extChartAt_target q
    g := E.inChart q
    cont := E.continuousOn_inChart q
    lorentz := fun z hz => E.lorentzAt_inChart hz
    W := (extChartAt 𝓘(ℝ, V n) q).target ∩ (extChartAt 𝓘(ℝ, V n) q).symm ⁻¹' (E.ι '' M)
    isOpen_W := (continuousOn_extChartAt_symm q).isOpen_inter_preimage (isOpen_extChartAt_target q) (E.isOpen_image hM)
    W_sub := inter_subset_left
    ψ := fun y => Function.invFunOn E.ι M ((extChartAt 𝓘(ℝ, V n) q).symm y)
    smooth := fun z hz => by obtain ⟨ψ, h1, _, _, h4⟩ := key z hz; exact h1.congr_of_eventuallyEq h4
    maps := fun z hz => Function.invFunOn_mem hz.2
    inj := fun z hz w hw h => by
      have := congrArg E.ι h
      simp only [Function.invFunOn_eq hz.2, Function.invFunOn_eq hw.2] at this
      exact (extChartAt 𝓘(ℝ, V n) q).symm.injOn hz.1 hw.1 this
    isometry := fun z hz u v => by
      obtain ⟨ψ, h1, h2, h3, h4⟩ := key z hz
      rw [h4.fderiv_eq, show Function.invFunOn E.ι M ((extChartAt 𝓘(ℝ, V n) q).symm z) = ψ z from h4.self_of_nhds]
      exact E.isometry_inverse (E.smooth.contMDiffAt (hM.mem_nhds h2)) h1 h3 (E.isometry _ h2) u v
    closed := fun x z P hx hl hz hP hlP => by
      refine ⟨hz, P, hP, ?_⟩
      have a1 := ((continuousAt_extChartAt_symm'' hz).tendsto.comp hl)
      have a2 := ((E.smooth.continuousOn.continuousAt (hM.mem_nhds hP)).tendsto.comp hlP)
      refine tendsto_nhds_unique a2 (a1.congr fun k => ?_)
      exact (Function.invFunOn_eq (hx k).2).symm }

/-- **From the manifold to the chart.** A continuous Lorentzian extension of `(M,𝔥)` as a manifold gives a
`LocalExtension`. The boundary point exists because the manifold is connected; `closed` holds because it is Hausdorff. -/
theorem exists_local (E : ManifoldExtension M 𝔥 X) (hM : IsOpen M) (hne : M.Nonempty) : Nonempty (LocalExtension M 𝔥) := by
  obtain ⟨q, hq, hqn⟩ := exists_boundary_point (E.isOpen_image hM) (hne.image _) E.proper
  have hl := (extChartAt 𝓘(ℝ, V n) q).left_inv (mem_extChartAt_source (I := 𝓘(ℝ, V n)) q)
  refine ⟨{ E.toExtChart hM q with
    q := extChartAt 𝓘(ℝ, V n) q q
    q_mem := mem_extChartAt_target q
    q_closure := ?_
    q_not_mem := fun h => hqn (hl ▸ h.2) }⟩
  refine mem_closure_iff_frequently.2 ((continuousAt_extChartAt (I := 𝓘(ℝ, V n)) q).tendsto.frequently
    (((mem_closure_iff_frequently.1 hq).and_eventually (extChartAt_source_mem_nhds (I := 𝓘(ℝ, V n)) q)).mono ?_))
  rintro x ⟨hx, hxs⟩
  exact ⟨(extChartAt 𝓘(ℝ, V n) q).map_source hxs, by rw [mem_preimage, (extChartAt 𝓘(ℝ, V n) q).left_inv hxs]; exact hx⟩

end ManifoldExtension

/-- No chart form implies no manifold form. -/
theorem isEmpty_manifoldExtension [T2Space X] [ConnectedSpace X] {M : Set (V n)} {𝔥 : Met n} (hM : IsOpen M)
    (hne : M.Nonempty) (h : ¬ Nonempty (LocalExtension M 𝔥)) : IsEmpty (ManifoldExtension M 𝔥 X) :=
  ⟨fun E => h (E.exists_local hM hne)⟩

end Flrw.Gen
