import Towers.Chain
import Mathlib.Topology.GDelta.Basic
import Mathlib.Topology.Maps.Proper.Basic

/-!
# Limit sets are stable at a residual set of data

`COMBINE.md` Theorem 2 = `REVIEW_TOWERS.md` Theorem 2′, for one continuous map, and the abstract form
of `MARGIN.md` Theorem 2 and Corollary 1 (one hidden limit piece).
-/

open Set Filter Topology

namespace Towers

/-! ### One hidden limit piece -/

section Hidden
variable {K : Type*} [PseudoMetricSpace K] {S : K → K}

/-- **One hidden limit piece is sufficient** (`MARGIN.md` Theorem 2, abstract part). If the limit set
meets the open set `H`, the orbit is in `H` at arbitrarily late stages. No compactness is used. -/
theorem frequently_hidden {H : Set K} (hH : IsOpen H) {y : K} (h : (limitSet S y ∩ H).Nonempty) :
    ∃ᶠ n in atTop, S^[n] y ∈ H := by
  obtain ⟨z, hz, hzH⟩ := h
  exact mem_limitSet.1 hz H (hH.mem_nhds hzH)

/-- **All pieces hidden** (`MARGIN.md` Corollary 1, abstract part). `H m` = "hidden with margin
number `m`", increasing in `m`. If every limit piece is hidden with some margin, one margin serves
all limit pieces and every late stage of the orbit. -/
theorem eventually_hidden [CompactSpace K] {H : ℕ → Set K} (hH : ∀ m, IsOpen (H m))
    (hmono : Monotone H) {y : K} (h : limitSet S y ⊆ ⋃ m, H m) :
    ∃ m, limitSet S y ⊆ H m ∧ ∀ᶠ n in atTop, S^[n] y ∈ H m := by
  have hc : IsCompact (limitSet S y) := by
    rw [limitSet_eq_omegaLimit]; exact (isClosed_omegaLimit _ _ _).isCompact
  obtain ⟨m, hm⟩ := hc.elim_directed_cover H hH h hmono.directed_le
  refine ⟨m, hm, ?_⟩
  by_contra hcon
  -- A cluster point of the late stages outside `H m` is a limit piece outside `H m`.
  have hf : ∃ᶠ n in atTop, S^[n] y ∈ (H m)ᶜ := not_eventually.1 hcon
  obtain ⟨z, hz, hcl⟩ := (hH m).isClosed_compl.isCompact.exists_mapClusterPt_of_frequently hf
  exact hz (hm hcl)

end Hidden

/-! ### The category step -/

variable {X P K : Type*} [TopologicalSpace X] [PseudoMetricSpace P] [CompactSpace P]
  [PseudoMetricSpace K] {S : K → K} {π : P → K} {Γ : X → Set P}

/-- Projection along the compact factor: the data with an element of `Γ` in a closed set `C`. -/
lemma isClosed_project (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1}) {C : Set P} (hC : IsClosed C) :
    IsClosed {x | ∃ T ∈ Γ x, T ∈ C} := by
  convert isClosedMap_fst_of_compactSpace _ (hΓ.inter (hC.preimage continuous_snd)) using 1
  ext x; simp

/-- **`COMBINE.md` Theorem 2 = `REVIEW_TOWERS.md` Theorem 2′.** Let `K` and `P` be compact metric
spaces, `S : K → K` and `π : P → K` continuous, and let `Γ` have a closed graph. There is a residual
set `G` of data with this property. For `x ∈ G`, `T ∈ Γ x`, each neighborhood `V` of the chain
component of the limit set, and each neighborhood `B` of `T`, every `y` near `x` has an element
`T' ∈ Γ y ∩ B` with limit set in `V`. The space `X` of data is an arbitrary topological space. -/
theorem stable_limit_sets [CompactSpace K] (hS : Continuous S) (hπ : Continuous π)
    (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1}) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ T ∈ Γ x, ∀ V ∈ 𝓝ˢ (chainComp S (π T)), ∀ B ∈ 𝓝 T,
      ∀ᶠ y in 𝓝 x, ∃ T' ∈ Γ y, T' ∈ B ∧ limitSet S (π T') ⊆ V := by
  classical
  let Z : Finset (Finset (TopologicalSpace.countableBasis K)) × TopologicalSpace.countableBasis P →
      Set X := fun c =>
    {x | ∃ T ∈ Γ x, T ∈ closure (c.2 : Set P) ∩ {T | ∀ s ∈ c.1, π T ∉ basin S (cell s)}}
  have hZ : ∀ c, IsClosed (Z c) := fun c => by
    refine isClosed_project hΓ (isClosed_closure.inter ?_)
    simp only [ofPred_forall]
    exact isClosed_biInter fun s _ =>
      ((isOpen_basin hS (isOpen_cell s)).preimage hπ).isClosed_compl
  refine ⟨⋂ c, (frontier (Z c))ᶜ, countable_iInter_mem.2 fun c =>
    residual_of_dense_open isClosed_frontier.isOpen_compl
      (interior_eq_empty_iff_dense_compl.1 (interior_frontier (hZ c))), ?_⟩
  intro x hx T hT V hV B hB
  obtain ⟨F, N, hF, hN, hcode⟩ := exists_finite_code hS (π T) hV
  have hW : B ∩ ⋂ s ∈ F, π ⁻¹' basin S (cell s) ∈ 𝓝 T :=
    inter_mem hB ((Finset.iInter_mem_sets F).2 fun s hs =>
      ((isOpen_basin hS (isOpen_cell s)).preimage hπ).mem_nhds (hF s hs))
  obtain ⟨C, hC, hCc, hCW⟩ := exists_mem_nhds_isClosed_subset hW
  obtain ⟨b, hb, hTb, hbC⟩ :=
    (TopologicalSpace.isBasis_countableBasis P).mem_nhds_iff.1 hC
  have hsub : closure b ⊆ B ∩ ⋂ s ∈ F, π ⁻¹' basin S (cell s) :=
    (closure_minimal hbC hCc).trans hCW
  have hxZ : x ∈ Z (N, ⟨b, hb⟩) := ⟨T, hT, subset_closure hTb, hN⟩
  have hint : x ∈ interior (Z (N, ⟨b, hb⟩)) := by
    by_contra h
    exact mem_iInter.1 hx (N, ⟨b, hb⟩) ⟨subset_closure hxZ, h⟩
  filter_upwards [mem_interior_iff_mem_nhds.1 hint] with y hy
  obtain ⟨T', hT', hT'b, hT'N⟩ := hy
  have := hsub hT'b
  exact ⟨T', hT', this.1, hcode _ (fun s hs => mem_iInter₂.1 this.2 s hs) hT'N⟩

end Towers
