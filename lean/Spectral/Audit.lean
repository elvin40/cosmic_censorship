import Spectral.Radii
import Spectral.Energy
import Spectral.ParamExample
import Spectral.TubeExample
import Spectral.SliceLevel

/-! # Axiom audit -/

namespace Spectral

/-- Sanity check: a compact operator is quasi-compact at every radius `ρ > 0`. So the theorems contain
the classical Riesz theory of compact operators. -/
theorem QCAt.of_compact {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] {T : E →L[ℂ] E}
    (hT : IsCompactOperator T) {ρ : ℝ} (hρ : 0 < ρ) : QCAt T ρ :=
  ⟨hρ, 1, one_pos, 0, le_rfl, by simpa using hρ, by
    rw [pow_one]; exact QuasiCompact.of_add (L := 0) hT (add_zero T).symm (by simp)⟩

end Spectral

#print axioms Spectral.QCAt.exists_eigenvector
#print axioms Spectral.QCAt.finite_genSpace
#print axioms Spectral.QCAt.finite_spectrum
#print axioms Spectral.QCAt.isolated
#print axioms Spectral.exists_spectral_projection
#print axioms Spectral.genSpace_levels
#print axioms Spectral.finite_bad_radii
#print axioms Spectral.Reduced₀.finite_bad
#print axioms Spectral.Reduced₀.existence
#print axioms Spectral.Reduced₀.main
#print axioms Spectral.lipschitz₁
#print axioms Spectral.quadratic
#print axioms Spectral.difference
#print axioms Spectral.fields_of_energy
#print axioms Spectral.EnergyExample.example_difference
#print axioms Spectral.ParamExample.paramHyp
#print axioms Spectral.exists_slice
#print axioms Spectral.slice_hyp
#print axioms Spectral.track
#print axioms Spectral.param_subset_tube
#print axioms Spectral.tube_theorem
#print axioms Spectral.TubeExample.tube_example
#print axioms Spectral.LevelEst.slice
#print axioms Spectral.QCAt.of_compact
