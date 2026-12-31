import Sobolev.KleinGordon
import Interior.Levels

/-! # Axiom check, and the connection to `Interior.LevelHyp` -/

namespace Sobolev
open H

variable {d E : Type*} [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E]

/-- `X^{k-1}` is a real Hilbert space, and `ι : X^{k-1} ⊂ X^{k-2}` can be used in
`Interior.LevelHyp`; its field `compact` (Rellich) is `J_compact`. -/
theorem levelHyp_compact [FiniteDimensional ℂ E] {κ ρ : ℝ} {T Pr : St d E (κ + 1) κ →L[ℝ] St d E (κ + 1) κ}
    (idem : ∀ v, Pr (Pr v) = Pr v) (inv : ∀ v, Pr v = v → Pr (T v) = T v)
    (noMult : ∀ a b : ℝ, a ^ 2 + b ^ 2 = ρ ^ 2 → ∀ x y, Pr x = x → Pr y = y →
      T x = a • x - b • y → T y = b • x + a • y → x = 0 ∧ y = 0)
    (two : ∃ n > 0, ∃ a ≥ 0, ∃ C ≥ 0, a < ρ ^ n ∧ ∀ v, Pr v = v →
      ‖(T ^ n) v‖ ≤ a * ‖v‖ + C * ‖Jb d E κ v‖) :
    @Interior.LevelHyp (St d E (κ + 1) κ) (St d E (κ - 1 + 1) (κ - 1)) _ _ _ _ T Pr (Jb d E κ) ρ :=
  ⟨idem, inv, J_compact (by linarith) (by linarith), noMult, two⟩

end Sobolev

#print axioms Sobolev.levelHyp_compact
#print axioms Sobolev.summable_w
#print axioms Sobolev.H.norm_mul_le
#print axioms Sobolev.H.PA.algebra
#print axioms Sobolev.H.PA.two_level
#print axioms Sobolev.H.PA.shifted
#print axioms Sobolev.H.Lam_mul_D
#print axioms Sobolev.H.emb_compact
#print axioms Sobolev.J_compact
#print axioms Sobolev.H.norm_ev_le
#print axioms Sobolev.H.ev_mul
#print axioms Sobolev.H.hasDerivAt_ev
#print axioms Sobolev.H.mFourierCoeff_ev
#print axioms Sobolev.H.ev_ofCoef
#print axioms Sobolev.H.inner_eq_integral
#print axioms Sobolev.H.coercive_of_pointwise
#print axioms Sobolev.H.deriv_le2
#print axioms Sobolev.H.energy_ineq
#print axioms Sobolev.Coef.Hyp.energyHyp
#print axioms Sobolev.Coef.Hyp.estimates
#print axioms Sobolev.example_energyHyp
#print axioms Sobolev.kg_flowHyp
#print axioms Sobolev.kg_consistent
