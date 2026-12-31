import Certificates.Small
import Certificates.Cut
import Certificates.OneConeLink
import Certificates.TwoFieldSum
import Certificates.RayMean

/-! # Axiom audit. The build prints the axioms of every reported theorem. -/

open Certificates
-- statements about solutions of the equations
#print axioms solution_exists_unique
#print axioms positivity
#print axioms above_quadratic
#print axioms two_fields
#print axioms system_exists
#print axioms system_unique
#print axioms raymean_solutions
#print axioms raymean_two_solutions
#print axioms BondiSystem.good
#print axioms expansion
#print axioms expansion_system
#print axioms fourth_order_positivity
#print axioms flat_solution
-- the functional
#print axioms reduction
#print axioms reduction₂
#print axioms cone_swap
#print axioms Profile.by_parts
#print axioms W₄_eq
#print axioms theorem_B
#print axioms theorem_B_data
#print axioms raymean_theorem_1
#print axioms onecone_lemma_1
-- two fields
#print axioms TwoField.one_cone_two_fields
#print axioms TwoField.theorem_C
#print axioms TwoField.raymean_two_fields
-- finite certificates
#print axioms OneField.algebra
#print axioms OneField.one_cone
#print axioms OneCone.algebra
#print axioms OneCone.one_cone
#print axioms TwoField.algebra
#print axioms Cut.inner
#print axioms Cut.outer_pos
#print axioms Cut.outer_neg
#print axioms Small.lemma2_first
#print axioms Small.lemma2_second
#print axioms Small.final_arithmetic
