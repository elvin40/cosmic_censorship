import Flrw.Manifold
import Flrw.NoExtension
import Flrw.ConformalClass
import Flrw.KasnerEnd
import Flrw.VacuumFlat

/-! # The exact models: extensions as manifolds

FLRW `-dt² + t^(2p)|dx|²` with `0 < p < 1`, `n ≥ 2`, and the Kasner metrics on `(0,∞) × ℝⁿ`: statements about
`ManifoldExtension`, without a paper step. `kasner_manifoldExtension_iff`: a vacuum Kasner solution has a continuous
Lorentzian extension exactly if it is flat. In the flat case the extension is Minkowski space. -/

open Set Filter Topology Rigidity Bundle
open scoped Manifold ContDiff

namespace Flrw.Gen

variable {n : ℕ}

theorem isOpen_pos' : IsOpen (pos n) := isOpen_lt continuous_const (continuous_apply 0)

theorem pos_nonempty : (pos n).Nonempty := ⟨fun _ => 1, one_pos (α := ℝ)⟩

section Models

variable {X : Type*} [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]

/-- **FLRW is `C⁰`-inextendible.** For `0 < p < 1` and `n ≥ 2` no connected Hausdorff manifold with a continuous
Lorentzian metric contains `((0,∞) × ℝⁿ, -dt² + t^(2p)|dx|²)` as an isometrically embedded proper subset. -/
theorem no_manifoldExtension_flrw {p : ℝ} (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    IsEmpty (ManifoldExtension (pos n) (flrw p) X) :=
  isEmpty_manifoldExtension isOpen_pos' pos_nonempty fun ⟨E⟩ => Flrw.no_local_extension hn h0 h1 ⟨{ E with }⟩

/-- The same for the metrics `b² · flrw p`, `b ≥ c > 0` continuous with limits at `t → 0`. -/
theorem no_manifoldExtension_cmul {p : ℝ} (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) {b : V n → ℝ} {c : ℝ}
    (hc : 0 < c) (hb : ∀ z ∈ pos n, c ≤ b z) (hbc : ContinuousOn b (pos n))
    (hlim : ∀ x₀ : Fin n → ℝ, ∃ b₀, Tendsto b (𝓝[pos n] apex x₀) (𝓝 b₀)) :
    IsEmpty (ManifoldExtension (pos n) (cmul b (flrw p)) X) :=
  isEmpty_manifoldExtension isOpen_pos' pos_nonempty (no_local_extension_cmul hn h0 h1 hc hb hbc hlim)

/-- Anisotropic metrics with all exponents in `(0,1)`. -/
theorem no_manifoldExtension_kas {p : Fin n → ℝ} (hn : 2 ≤ n) (h0 : ∀ i, 0 < p i) (h1 : ∀ i, p i < 1) :
    IsEmpty (ManifoldExtension (pos n) (kas p) X) :=
  isEmpty_manifoldExtension isOpen_pos' pos_nonempty (no_local_extension_kas hn h0 h1)

/-- **Vacuum Kasner solutions that are not flat are `C⁰`-inextendible.** -/
theorem no_manifoldExtension_kasner_vacuum {p : Fin n → ℝ} (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1)
    (hflat : ∀ i, p ≠ Pi.single i 1) : IsEmpty (ManifoldExtension (pos n) (kas p) X) :=
  isEmpty_manifoldExtension isOpen_pos' pos_nonempty (no_local_extension_kasner_vacuum h1 h2 hflat)

end Models

/-! ## The flat case -/

/-- On `ℝ^(1+n)` a section of the bundle of bilinear forms is continuous if it is continuous as a function. -/
theorem continuous_section (s : ∀ x : V n, TangentSpace 𝓘(ℝ, V n) x →L[ℝ] TangentSpace 𝓘(ℝ, V n) x →L[ℝ] ℝ)
    (hs : Continuous (X := V n) (Y := V n →L[ℝ] V n →L[ℝ] ℝ) s) :
    Continuous fun x : V n => TotalSpace.mk' (V n →L[ℝ] V n →L[ℝ] ℝ)
      (E := fun x : V n => TangentSpace 𝓘(ℝ, V n) x →L[ℝ] TangentSpace 𝓘(ℝ, V n) x →L[ℝ] ℝ) x (s x) := by
  rw [continuous_iff_continuousAt]
  intro x
  rw [FiberBundle.continuousAt_totalSpace]
  refine ⟨continuousAt_id, ?_⟩
  have key : ∀ (z : V n) (v w : V n), ((trivializationAt (V n →L[ℝ] V n →L[ℝ] ℝ)
      (fun x : V n => TangentSpace 𝓘(ℝ, V n) x →L[ℝ] TangentSpace 𝓘(ℝ, V n) x →L[ℝ] ℝ) x) ⟨z, s z⟩).2 v w =
        s z (show TangentSpace 𝓘(ℝ, V n) z from v) (show TangentSpace 𝓘(ℝ, V n) z from w) := fun z v w => by
    rw [hom_trivializationAt_apply]
    simp [hom_trivializationAt_apply, ContinuousLinearMap.inCoordinates]
    rfl
  exact ContinuousAt.congr (f := (s : V n → V n →L[ℝ] V n →L[ℝ] ℝ)) hs.continuousAt (.of_forall fun z =>
    ContinuousLinearMap.ext fun v => ContinuousLinearMap.ext fun w => (key z v w).symm)

/-- A continuous Lorentzian metric in the coordinates of `ℝ^(1+n)`, as a `LorentzMetric`. -/
noncomputable def LorentzMetric.ofMet (g : Met n) (hg : Continuous g) (hl : ∀ z, LorentzAt g z) : LorentzMetric n (V n) where
  G := g
  cont := continuous_section g hg
  lorentz := hl

/-- A chart with domain `ℝ^(1+n)` that contains all of `M`, but is not contained in `M`, is an extension as a manifold. -/
noncomputable def ExtChart.toManifold {M : Set (V n)} {𝔥 : Met n} (E : ExtChart M 𝔥) (hU : E.U = univ)
    (hM : M ⊆ E.ψ '' E.W) (hW : E.W ≠ univ) : ManifoldExtension M 𝔥 (V n) where
  toLorentzMetric := .ofMet E.g (continuousOn_univ.1 (hU ▸ E.cont)) fun z => E.lorentz z (hU ▸ mem_univ z)
  ι := E.χ
  smooth := fun P hP => by
    obtain ⟨z, hz, rfl⟩ := hM hP
    exact (χ_good hz).2.1.contMDiffAt.contMDiffWithinAt
  inj := fun P hP Q hQ h => by rw [← (χ_mem (hM hP)).2, h, (χ_mem (hM hQ)).2]
  immersion := fun P hP => by
    obtain ⟨z, hz, rfl⟩ := hM hP
    have h := (χ_good hz).2.2
    have : Function.Injective (fderiv ℝ E.χ (E.ψ z)) := Function.LeftInverse.injective h
    have e : (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) E.χ (E.ψ z) : V n →L[ℝ] V n) = fderiv ℝ E.χ (E.ψ z) := mfderiv_eq_fderiv
    exact fun a b hab => this ((congrArg (fun T : V n →L[ℝ] V n => T a) e).symm.trans
      (hab.trans (congrArg (fun T : V n →L[ℝ] V n => T b) e)))
  isometry := fun P hP u v => by
    obtain ⟨z, hz, rfl⟩ := hM hP
    have h := (χ_good hz).2.2
    have e : (mfderiv 𝓘(ℝ, V n) 𝓘(ℝ, V n) E.χ (E.ψ z) : V n →L[ℝ] V n) = fderiv ℝ E.χ (E.ψ z) := mfderiv_eq_fderiv
    have h1 : E.g (E.χ (E.ψ z)) (fderiv ℝ E.χ (E.ψ z) u) (fderiv ℝ E.χ (E.ψ z) v) = 𝔥 (E.ψ z) u v := by
      rw [χ_ψ hz, ← E.isometry z hz, h, h]
    exact (congrArg (fun T : V n →L[ℝ] V n => E.g (E.χ (E.ψ z)) (T u) (T v)) e).trans h1
  proper := fun h => hW (eq_univ_of_univ_subset fun z _ => by
    obtain ⟨P, hP, rfl⟩ := h.symm ▸ mem_univ z
    exact (χ_mem (hM hP)).1)

namespace Milne

/-- The coordinates `(t,x)` take all values in `(0,∞) × ℝⁿ` on the wedge. -/
theorem surj (i₀ : Fin n) : pos n ⊆ ψ i₀ '' W i₀ := by
  intro P hP
  have hP : 0 < P 0 := hP
  let z : V n := vc (P 0 * Real.cosh (P i₀.succ)) fun j => if j = i₀ then P 0 * Real.sinh (P i₀.succ) else P j.succ
  have z0 : z 0 = P 0 * Real.cosh (P i₀.succ) := rfl
  have z1 : z i₀.succ = P 0 * Real.sinh (P i₀.succ) := by change (if i₀ = i₀ then _ else _) = _; rw [ite_eq_left rfl]
  have a1 : z 0 + z i₀.succ = P 0 * Real.exp (P i₀.succ) := by rw [z0, z1, ← mul_add, Real.cosh_add_sinh]
  have a2 : z 0 - z i₀.succ = P 0 * Real.exp (-P i₀.succ) := by rw [z0, z1, ← mul_sub, Real.cosh_sub_sinh]
  refine ⟨z, ⟨by rw [a1]; positivity, by rw [a2]; positivity⟩, ?_⟩
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · change √((z 0 + z i₀.succ) * (z 0 - z i₀.succ)) = P 0
    rw [a1, a2, show P 0 * Real.exp (P i₀.succ) * (P 0 * Real.exp (-P i₀.succ)) =
      P 0 ^ 2 * (Real.exp (P i₀.succ) * Real.exp (-P i₀.succ)) by ring, ← Real.exp_add, add_neg_cancel, Real.exp_zero, mul_one,
      Real.sqrt_sq hP.le]
  · change X i₀ j z = P j.succ
    by_cases hj : j = i₀
    · rw [X, ite_eq_left hj, a1, a2, Real.log_mul hP.ne' (Real.exp_ne_zero _), Real.log_mul hP.ne' (Real.exp_ne_zero _),
        Real.log_exp, Real.log_exp, hj]
      ring
    · rw [X, ite_eq_right hj]; change (if j = i₀ then _ else _) = _; rw [ite_eq_right hj]

/-- **Minkowski space, as a manifold, is an extension of the flat Kasner solution.** -/
noncomputable def manifoldExt (i₀ : Fin n) : ManifoldExtension (pos n) (kas (Pi.single i₀ 1)) (V n) :=
  (ext i₀).toExtChart.toManifold rfl (surj i₀) fun h => (ext i₀).q_not_mem (h ▸ mem_univ _)

end Milne

/-- **Vacuum Kasner solutions: a continuous Lorentzian extension, as a manifold, exists exactly in the flat case.** For
the direction "extension implies flat" with a manifold in any universe see `no_manifoldExtension_kasner_vacuum`. -/
theorem kasner_manifoldExtension_iff {p : Fin n → ℝ} (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    (∃ (X : Type) (_ : TopologicalSpace X) (_ : T2Space X) (_ : ConnectedSpace X) (_ : ChartedSpace (V n) X)
      (_ : IsManifold 𝓘(ℝ, V n) 1 X), Nonempty (ManifoldExtension (pos n) (kas p) X)) ↔ ∃ i, p = Pi.single i 1 := by
  refine ⟨fun ⟨X, _, _, _, _, _, ⟨E⟩⟩ => (kasner_extension_iff h1 h2).1 (E.exists_local isOpen_pos' pos_nonempty), ?_⟩
  rintro ⟨i, rfl⟩
  exact ⟨V n, inferInstance, inferInstance, inferInstance, inferInstance, inferInstance, ⟨Milne.manifoldExt i⟩⟩

end Flrw.Gen
