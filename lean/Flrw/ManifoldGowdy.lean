import Flrw.ManifoldTorus
import Flrw.PerturbedGowdyTorus
import Flrw.GowdyNPGeneric
import Flrw.U1All

/-! # Gowdy, polarized `U(1)`, and Kasner metrics on `I × T³`: statements about extensions as manifolds

The theorems on `TorusChart` transferred by `TorusExtension.away_from_zero`. The hypotheses on the metrics (expansions,
bounds of the stability theorem) are those of the theorems used. For `(0,∞) × T³` the direction `t → ∞` is not treated:
`TorusExtension.NoPointAtInfinity` is a named hypothesis. -/

open Set Filter Topology Rigidity
open scoped Manifold

namespace Flrw.Gen

/-! ## The hypothesis `NoBigBangPoint` for each family -/

theorem noBigBangPoint_kas {n : ℕ} {p : Fin n → ℝ} (h1 : ∀ i, p i < 1) (hneg : ∃ i, p i < 0) {Λ : Fin n → ℝ}
    (hΛ : ∀ j, 0 < Λ j) : NoBigBangPoint Λ (Ioi 0) (kas p) :=
  fun C _ hq hqW => no_big_bang_point_kas_torus h1 hneg hΛ C hq hqW

/-- Generic polarized Gowdy metrics. -/
theorem noBigBangPoint_polarized_gowdy {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ : Fin 3 → ℝ} {τ₀ C : ℝ}
    (X : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C) (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0)
    (hΛ : ∀ j, 0 < Λ j) :
    NoBigBangPoint Λ (Ioi 0) (gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ) :=
  fun E _ hq hqW => no_big_bang_point_generic_polarized_gowdy X hgen hΛ E hq hqW

/-- Generic Gowdy metrics with two polarizations. -/
theorem noBigBangPoint_gowdy {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : Fin 3 → ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0))
    {spikes : Finset ℝ} (Y : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j) :
    NoBigBangPoint Λ (Ioi 0) (gowdyτ P Q lam) :=
  fun E _ hq hqW => no_big_bang_point_generic_gowdy X Y hΛ E hq hqW

/-! ## Statements about the manifold -/

section

variable {X : Type*} [TopologicalSpace X] [T2Space X] [ConnectedSpace X]

/-- **Vacuum Kasner solutions on `(0,∞) × Tⁿ`, exponents `< 1`, one of them negative**: at a point of an extension outside
`(0,∞) × Tⁿ` the time tends to `∞`. -/
theorem kas_torus_time_large {n : ℕ} [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X] {p : Fin n → ℝ} (h1 : ∀ i, p i < 1)
    (hneg : ∃ i, p i < 0) {Λ : Fin n → ℝ} (hΛ : ∀ j, 0 < Λ j) (E : TorusExtension Λ (Ioi 0) (kas p) X) {q : X}
    (hq : q ∉ E.range) (R : ℝ) : ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus Λ, 0 < Q.1 → E.ι Q = x → R < Q.1 :=
  E.time_large hΛ (noBigBangPoint_kas h1 hneg hΛ) hq R

variable [ChartedSpace (V 3) X] [IsManifold 𝓘(ℝ, V 3) 1 X]

/-- **Generic polarized Gowdy metrics**: at a point of an extension outside `(0,∞) × T³` the time tends to `∞`. -/
theorem polarized_gowdy_time_large {P lam Pt Pθ : ℝ → ℝ → ℝ} {v φ : ℝ → ℝ} {Λ : Fin 3 → ℝ} {τ₀ C : ℝ}
    (Y : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C) (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0)
    (hΛ : ∀ j, 0 < Λ j)
    (E : TorusExtension Λ (Ioi 0) (gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ) X) {q : X}
    (hq : q ∉ E.range) (R : ℝ) : ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus Λ, 0 < Q.1 → E.ι Q = x → R < Q.1 :=
  E.time_large hΛ (noBigBangPoint_polarized_gowdy Y hgen hΛ) hq R

/-- **Generic Gowdy metrics with two polarizations**: the same. -/
theorem gowdy_time_large {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : Fin 3 → ℝ} (Y : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0))
    {spikes : Finset ℝ} (Z : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j)
    (E : TorusExtension Λ (Ioi 0) (gowdyτ P Q lam) X) {q : X}
    (hq : q ∉ E.range) (R : ℝ) : ∀ᶠ x in 𝓝 q, ∀ Q : ℝ × Torus Λ, 0 < Q.1 → E.ι Q = x → R < Q.1 :=
  E.time_large hΛ (noBigBangPoint_gowdy Y Z hΛ) hq R

/-- Generic Gowdy metrics with two polarizations have no continuous Lorentzian extension, **if** no extension has a boundary
point at which the time tends to `∞` (hypothesis `hinf`, not proved here). -/
theorem gowdy_inextendible_of {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : Fin 3 → ℝ} (Y : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0))
    {spikes : Finset ℝ} (Z : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j)
    (hinf : ∀ E : TorusExtension Λ (Ioi 0) (gowdyτ P Q lam) X, E.NoPointAtInfinity) :
    IsEmpty (TorusExtension Λ (Ioi 0) (gowdyτ P Q lam) X) :=
  TorusExtension.isEmpty_of_noPointAtInfinity hΛ (noBigBangPoint_gowdy Y Z hΛ) hinf

/-- **Polarized `U(1)`-symmetric metrics near a vacuum Kasner solution that is not flat**, on `(0,1) × T³`: each point of an
extension outside `(0,1) × T³` has a neighborhood in which the time is at least some `ε > 0`. Boundary points
with `t → 1` are not treated. -/
theorem U1_away_from_zero {p : Fin 3 → ℝ} (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) : ∃ A₀ > 0,
    ∀ {Λ : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ}, FRSBounds₂ Λ p q σ A N e ω k → A ≤ A₀ →
    (∀ j, 0 < Λ j) → ∀ (E : TorusExtension Λ (Ioo 0 1) (frsMet N ω) X) {q₀ : X}, q₀ ∉ E.range →
      ∃ ε > 0, ∀ᶠ x in 𝓝 q₀, ∀ Q : ℝ × Torus Λ, Q.1 ∈ Ioo (0 : ℝ) 1 → E.ι Q = x → ε ≤ Q.1 := by
  obtain ⟨A₀, hA₀, H⟩ := no_big_bang_point_U1_all' h1 h2 h3
  exact ⟨A₀, hA₀, fun Y hA hΛ E _ hq => E.away_from_zero (fun C _ hq hqW => H Y hA hΛ Ioo_subset_Ioc_self (c := 1 / 2)
    (by norm_num) (fun t ht => ⟨ht.1, by linarith [ht.2]⟩) C hq hqW) isOpen_Ioo hq⟩

end

end Flrw.Gen
