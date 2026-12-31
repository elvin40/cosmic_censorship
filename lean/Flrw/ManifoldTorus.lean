import Flrw.Manifold
import Flrw.PerturbedTorus

/-! # Continuous Lorentzian extensions of quotients `I × Tⁿ`, as manifolds

`TorusExtension P I 𝔥 X`: an isometric `C¹` embedding of `(I × Tⁿ, 𝔥)`, `𝔥` periodic, onto a proper subset of a
connected Hausdorff `C¹` manifold `X` with a continuous Lorentzian metric. `TorusExtension.toTorusChart`: the chart of
such an extension at each point is a `TorusChart`. `TorusExtension.away_from_zero`, `TorusExtension.time_large`: the
theorems on `TorusChart` in terms of the manifold. -/

open Set Filter Topology Rigidity Bundle
open scoped Manifold ContDiff

namespace Flrw.Gen

variable {n : ℕ}

/-- The covering map is open. -/
theorem isOpenMap_cov (P : Fin n → ℝ) : IsOpenMap (cov P) := by
  have h1 : IsOpenMap fun z : V n => (z 0, fun j : Fin n => z j.succ) :=
    IsOpenMap.of_inverse (f' := fun Q : ℝ × (Fin n → ℝ) => vc Q.1 Q.2)
      (continuous_pi fun i => Fin.cases continuous_fst (fun j => (continuous_apply j).comp continuous_snd) i)
      (fun _ => rfl) fun z => vc_eta z
  have h2 : IsOpenMap (Pi.map fun j => ((↑) : ℝ → AddCircle (P j))) :=
    IsOpenMap.piMap (fun j => QuotientAddGroup.isOpenMap_coe) (.of_forall fun j => QuotientAddGroup.mk_surjective)
  exact (IsOpenMap.id.prodMap h2).comp h1

theorem cov_surjective (P : Fin n → ℝ) (Q : ℝ × Torus P) : ∃ z, cov P z = Q := by
  choose x hx using fun j => QuotientAddGroup.mk_surjective (Q.2 j)
  exact ⟨vc Q.1 x, Prod.ext rfl (funext hx)⟩

/-- **A continuous Lorentzian extension of `(I × Tⁿ, 𝔥)`**, `𝔥` periodic with periods `Pⱼ`: as `ManifoldExtension`, with
an embedding `ι` of `I × Tⁿ`. The covering map `cov P : ℝ × ℝⁿ → ℝ × Tⁿ` is a local diffeomorphism, so smoothness,
immersion, and isometry are stated for `ι ∘ cov P`. The values of `ι` outside `I × Tⁿ` have no meaning. -/
structure TorusExtension (P : Fin n → ℝ) (I : Set ℝ) (𝔥 : Met n) (X : Type*) [TopologicalSpace X] [T2Space X]
    [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X] extends LorentzMetric n X where
  /-- The embedding. -/
  ι : ℝ × Torus P → X
  smooth : ContMDiffOn 𝓘(ℝ, V n) 𝓘(ℝ, V n) 1 (ι ∘ cov P) (tslab n I)
  inj : InjOn ι {Q | Q.1 ∈ I}
  immersion : ∀ z ∈ tslab n I, Function.Injective (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (ι ∘ cov P) z)
  isometry : ∀ z ∈ tslab n I, ∀ u v : V n, G ((ι ∘ cov P) z) (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (ι ∘ cov P) z u)
    (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) (ι ∘ cov P) z v) = 𝔥 z u v
  /-- The extension is proper. -/
  proper : ι '' {Q | Q.1 ∈ I} ≠ univ

namespace TorusExtension

variable {X : Type*} [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]
  {P : Fin n → ℝ} {I : Set ℝ} {𝔥 : Met n} (E : TorusExtension P I 𝔥 X)

/-- The part of `X` that belongs to `I × Tⁿ`. -/
def range : Set X := E.ι '' {Q | Q.1 ∈ I}

theorem range_eq : E.range = (E.ι ∘ cov P) '' tslab n I := by
  ext x
  constructor
  · rintro ⟨Q, hQ, rfl⟩
    obtain ⟨z, rfl⟩ := cov_surjective P Q
    exact ⟨z, hQ, rfl⟩
  · rintro ⟨z, hz, rfl⟩; exact ⟨cov P z, hz, rfl⟩

theorem isOpen_tslab (hI : IsOpen I) : IsOpen (tslab n I) := hI.preimage (continuous_apply 0)

theorem isOpen_range (hI : IsOpen I) : IsOpen E.range := by
  rw [E.range_eq]; exact isOpen_image_of_immersion (isOpen_tslab hI) E.smooth E.immersion

theorem continuousAt (hI : IsOpen I) {Q : ℝ × Torus P} (hQ : Q.1 ∈ I) : ContinuousAt E.ι Q := by
  obtain ⟨z, rfl⟩ := cov_surjective P Q
  have h : Tendsto (E.ι ∘ cov P) (𝓝 z) (𝓝 (E.ι (cov P z))) :=
    (E.smooth.contMDiffAt ((isOpen_tslab hI).mem_nhds hQ)).continuousAt
  exact (tendsto_map'_iff.2 h).mono_left ((isOpenMap_cov P).nhds_le z)

/-- **The chart of the extension at a point `q`**, with all fields of `TorusChart`. -/
noncomputable def toTorusChart (hI : IsOpen I) (q : X) : TorusChart P I 𝔥 :=
  { U := (extChartAt 𝓘(ℝ, V n) q).target
    isOpen_U := isOpen_extChartAt_target q
    g := E.inChart q
    cont := E.continuousOn_inChart q
    lorentz := fun z hz => E.lorentzAt_inChart hz
    W := (extChartAt 𝓘(ℝ, V n) q).target ∩ (extChartAt 𝓘(ℝ, V n) q).symm ⁻¹' E.range
    isOpen_W := (continuousOn_extChartAt_symm q).isOpen_inter_preimage (isOpen_extChartAt_target q) (E.isOpen_range hI)
    W_sub := inter_subset_left
    φ := fun y => Function.invFunOn E.ι {Q | Q.1 ∈ I} ((extChartAt 𝓘(ℝ, V n) q).symm y)
    maps := fun z hz => Function.invFunOn_mem hz.2
    inj := fun z hz w hw h => by
      have := congrArg E.ι h
      simp only [Function.invFunOn_eq hz.2, Function.invFunOn_eq hw.2] at this
      exact (extChartAt 𝓘(ℝ, V n) q).symm.injOn hz.1 hw.1 this
    lift := by
      rintro z ⟨hz, hzr⟩
      rw [mem_preimage, E.range_eq] at hzr
      obtain ⟨p, hp, hpz⟩ := hzr
      have hM := isOpen_tslab (n := n) hI
      have hs : (E.ι ∘ cov P) p ∈ (chartAt (V n) q).source := by rw [hpz]; exact LorentzMetric.symm_mem hz
      obtain ⟨ψ, h1, h2, h3⟩ := exists_chart_inverse (E.smooth.contMDiffAt (hM.mem_nhds hp)) (E.immersion p hp) hs
      rw [hpz, (extChartAt 𝓘(ℝ, V n) q).right_inv hz] at h1 h2 h3
      refine ⟨ψ, h1, ?_, ?_⟩
      · filter_upwards [h3, h1.continuousAt.eventually_mem (by rw [h2]; exact hM.mem_nhds hp)] with y a b
        rw [← a]; exact (E.inj.leftInvOn_invFunOn (show cov P (ψ y) ∈ {Q | Q.1 ∈ I} from b)).symm
      · have hp' : ψ z ∈ tslab n I := h2 ▸ hp
        exact E.isometry_inverse (E.smooth.contMDiffAt (hM.mem_nhds hp')) h1 h3 (E.isometry _ hp')
    closed := fun x z Q hx hl hz hQ hlQ => by
      refine ⟨hz, Q, hQ, ?_⟩
      have a1 := ((continuousAt_extChartAt_symm'' hz).tendsto.comp hl)
      have a2 := ((E.continuousAt hI hQ).tendsto.comp hlQ)
      refine tendsto_nhds_unique a2 (a1.congr fun k => ?_)
      exact (Function.invFunOn_eq (hx k).2).symm }

end TorusExtension

/-- The conclusion of the theorems on `TorusChart`: no point outside `I × Tⁿ` is a limit of points with `t → 0`. -/
def NoBigBangPoint (P : Fin n → ℝ) (I : Set ℝ) (𝔥 : Met n) : Prop :=
  ∀ (C : TorusChart P I 𝔥) (q : V n), q ∈ C.U → q ∉ C.W → ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ C.W ∧ (C.φ z).1 < ε

namespace TorusExtension

variable {X : Type*} [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]
  {P : Fin n → ℝ} {I : Set ℝ} {𝔥 : Met n}

/-- **No point at the big bang.** Each point `q` of the extension outside `I × Tⁿ` has a neighborhood in which the
time of the points of `I × Tⁿ` is at least some `ε > 0`. -/
theorem away_from_zero (h : NoBigBangPoint P I 𝔥) (hI : IsOpen I) (E : TorusExtension P I 𝔥 X) {q : X} (hq : q ∉ E.range) :
    ∃ ε > 0, ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus P, Q.1 ∈ I → E.ι Q = x → ε ≤ Q.1 := by
  have hl := (extChartAt 𝓘(ℝ, V n) q).left_inv (mem_extChartAt_source (I := 𝓘(ℝ, V n)) q)
  have h1 := h (E.toTorusChart hI q) (extChartAt 𝓘(ℝ, V n) q q) (mem_extChartAt_target q) fun h => hq (hl ▸ h.2)
  push Not at h1
  obtain ⟨ε, hε, h2⟩ := h1
  refine ⟨ε, hε, ?_⟩
  filter_upwards [(continuousAt_extChartAt (I := 𝓘(ℝ, V n)) q).eventually h2,
    extChartAt_source_mem_nhds (I := 𝓘(ℝ, V n)) q] with x hx hxs Q hQ hQx
  have e1 := (extChartAt 𝓘(ℝ, V n) q).left_inv hxs
  have h3 := hx ⟨(extChartAt 𝓘(ℝ, V n) q).map_source hxs, by rw [mem_preimage, e1]; exact ⟨Q, hQ, hQx⟩⟩
  have e2 : (E.toTorusChart hI q).φ (extChartAt 𝓘(ℝ, V n) q x) = Q := by
    change Function.invFunOn E.ι _ ((extChartAt 𝓘(ℝ, V n) q).symm _) = Q
    rw [e1, ← hQx]; exact E.inj.leftInvOn_invFunOn hQ
  rwa [e2] at h3

/-- **On `(0,∞) × Tⁿ` the time tends to `∞` at each boundary point**: times in a compact interval are excluded because
the torus is compact and `X` is Hausdorff. -/
theorem time_large (hP : ∀ j, 0 < P j) (h : NoBigBangPoint P (Ioi 0) 𝔥) (E : TorusExtension P (Ioi 0) 𝔥 X) {q : X}
    (hq : q ∉ E.range) (R : ℝ) : ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus P, 0 < Q.1 → E.ι Q = x → R < Q.1 := by
  have : ∀ j, Fact (0 < P j) := fun j => ⟨hP j⟩
  obtain ⟨ε, hε, h1⟩ := E.away_from_zero h isOpen_Ioi hq
  have hK : IsCompact (E.ι '' (Icc ε R ×ˢ (univ : Set (Torus P)))) :=
    (isCompact_Icc.prod isCompact_univ).image_of_continuousOn fun Q hQ =>
      (E.continuousAt isOpen_Ioi (hε.trans_le hQ.1.1)).continuousWithinAt
  have hqK : q ∉ E.ι '' (Icc ε R ×ˢ (univ : Set (Torus P))) := by
    rintro ⟨Q, hQ, rfl⟩; exact hq ⟨Q, hε.trans_le hQ.1.1, rfl⟩
  filter_upwards [h1, hK.isClosed.isOpen_compl.mem_nhds hqK] with x a b Q hQ hQx
  by_contra hR
  exact b ⟨Q, ⟨⟨a Q hQ hQx, not_lt.1 hR⟩, mem_univ _⟩, hQx⟩

/-- **Named hypothesis, not proved here**: the extension has no boundary point at which the time tends to `∞`. -/
def NoPointAtInfinity (E : TorusExtension P (Ioi 0) 𝔥 X) : Prop :=
  ¬ ∃ q ∈ closure E.range, q ∉ E.range ∧ ∀ R : ℝ, ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus P, 0 < Q.1 → E.ι Q = x → R < Q.1

/-- **Inextendibility of `(0,∞) × Tⁿ`**, if the expanding direction gives no boundary point. -/
theorem isEmpty_of_noPointAtInfinity (hP : ∀ j, 0 < P j) (h : NoBigBangPoint P (Ioi 0) 𝔥)
    (hinf : ∀ E : TorusExtension P (Ioi 0) 𝔥 X, E.NoPointAtInfinity) : IsEmpty (TorusExtension P (Ioi 0) 𝔥 X) :=
  ⟨fun E => by
    obtain ⟨q, hq, hqn⟩ := exists_boundary_point (E.isOpen_range isOpen_Ioi)
      (Set.Nonempty.image _ ⟨(1, 0), one_pos (α := ℝ)⟩) E.proper
    exact hinf E ⟨q, hq, hqn, E.time_large hP h hqn⟩⟩

end TorusExtension

end Flrw.Gen
