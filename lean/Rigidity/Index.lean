import Rigidity.Segment
import Rigidity.Example
import Rigidity.Boost
import Rigidity.Volume

/-! # Axiom check for the main theorems. Table: `feedback/LEAN_RIGIDITY.md`. -/

open Rigidity

-- Section 48: rigidity
#print axioms lorentz_of_linear
#print axioms lorentz_of_linear_cone
#print axioms lorentz_of_continuous_additive
#print axioms lorentz_of_additive
#print axioms lorentz_of_dense
#print axioms eq_of_eqOn_dense
#print axioms LimitData.F_smul
#print axioms LimitData.F_diff
#print axioms LimitData.exists_lorentz
#print axioms LimitData.flat
#print axioms LimitData.derivatives_vanish
#print axioms LimitData.riemann_zero
#print axioms equality_flat
#print axioms flat_limitData
-- Section 49: Kasner
#print axioms IsKasner.repeated
#print axioms IsKasner.exactly_one_neg
#print axioms IsKasner.eig_ne
#print axioms tidalZero_at_most_once
#print axioms pointwise_fails
#print axioms christoffel_kasner
#print axioms riemann_kasner
#print axioms kasner_ricci
#print axioms curv_kasner
#print axioms momentum_const
#print axioms kasner_no_tidal_free_null_segment
-- Section 46: boosts and volume
#print axioms IsBoost.isLorentz
#print axioms exists_boost
#print axioms IsBoost.esq_le
#print axioms IsBoost.bivSq_le
#print axioms IsBoost.wsq_le
#print axioms gauss_projection
#print axioms boosted_error
#print axioms boosted_curvature
#print axioms tidal_scaling
#print axioms second_chord
#print axioms flat_volume
#print axioms mean_t_sq
#print axioms mean_x_sq
#print axioms volume_coefficient
#print axioms excess
#print axioms volume_contradiction
