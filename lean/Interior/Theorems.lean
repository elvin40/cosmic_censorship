import Interior.Main
import Interior.Brouwer

/-! # The abstract theorems without any topological hypothesis -/

namespace Interior
variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
variable {D : System Y E} {low2 : Seminorm ℝ Y} {r C ε₁ : ℝ}

theorem existence (h : Hyp D r C ε₁) (hr : r < 1) : Existence D r ε₁ :=
  h.existence_of_brouwer hr (brouwer E)

theorem lipschitz (h : Hyp D r C ε₁) (hr : r < 1) (h' : DiffHyp D low2 r C ε₁) : Lipschitz D r :=
  h.lipschitz hr h'

theorem graph (h : Hyp D r C ε₁) (hr : r < 1) (h' : DiffHyp D low2 r C ε₁) (hc : ChartHyp D C ε₁) :
    Graph D r := h.graph_of_brouwer hr (brouwer E) h' hc

end Interior
