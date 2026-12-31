import Interior.Example
import Interior.Example2

/-! # Axiom audit. The build prints the axioms of every main theorem. -/

-- round 1
#print axioms Interior.brouwer
#print axioms Interior.selection
#print axioms Interior.Hyp.bootstrap
#print axioms Interior.existence
#print axioms Interior.lipschitz
#print axioms Interior.graph
#print axioms Interior.Example.graph_example
-- round 2
#print axioms Interior.chart
#print axioms Interior.tangent_lower
#print axioms Interior.Split.intertwine
#print axioms Interior.exists_split
#print axioms Interior.Reduced.hyp
#print axioms Interior.reduced_hyps
#print axioms Interior.reduced_main
#print axioms Interior.two_orbits
#print axioms Interior.theoremA
#print axioms Interior.theoremA_bounded
#print axioms Interior.LineThin.shy
#print axioms Interior.LineThin.random
#print axioms Interior.selection_param
#print axioms Interior.theorem4
#print axioms Interior.Example2.main_example
#print axioms Interior.Example2.theoremA_example
