import Mathlib.Topology.UnitInterval
import Mathlib.Topology.ContinuousMap.Basic
import Mathlib.Topology.Connected.Clopen

/-!
# The threshold between two disjoint open phases

Abstract part of `feedback/DISPERSAL_THRESHOLD.md`, Theorem 2. `X` is a topological space (the data),
`D` is the dispersal phase, and `V` is the visible phase. A path is a continuous map from `[0,1]`.
Openness and disjointness of the phases are hypotheses.
-/

open Set Filter Topology
open scoped unitInterval

namespace Phases

variable {X : Type*} [TopologicalSpace X] {D V : Set X}

/-- `λ* = sup {λ : γ μ ∈ D for all μ ≤ λ}`. -/
noncomputable def exitTime (D : Set X) (γ : C(I, X)) : I := sSup {t | ∀ s ≤ t, γ s ∈ D}

theorem mem_of_lt_exitTime {γ : C(I, X)} {s : I} (h : s < exitTime D γ) : γ s ∈ D := by
  obtain ⟨t, ht, hst⟩ := lt_sSup_iff.1 h
  exact ht s hst.le

/-- On a path that starts in `D` and ends outside `D`, `λ* > 0` and the datum at `λ*` is in `∂D`. -/
theorem exitTime_spec (hD : IsOpen D) (γ : C(I, X)) (h0 : γ 0 ∈ D) (h1 : γ 1 ∉ D) :
    0 < exitTime D γ ∧ γ (exitTime D γ) ∈ frontier D := by
  set l := exitTime D γ with hl
  have hopen : IsOpen (γ ⁻¹' D) := hD.preimage γ.continuous
  have hnot : γ l ∉ D := by
    intro hlD
    have hl1 : l < 1 := lt_of_le_of_ne unitInterval.le_one' (fun h => h1 (h ▸ hlD))
    obtain ⟨u, hu, hsub⟩ := exists_Ico_subset_of_mem_nhds (hopen.mem_nhds hlD) ⟨1, hl1⟩
    obtain ⟨m, hlm, hmu⟩ := exists_between hu
    have hm : m ≤ l := le_sSup (show ∀ s ≤ m, γ s ∈ D from fun s hs => by
      rcases lt_or_ge s l with h | h
      · exact mem_of_lt_exitTime h
      · exact hsub ⟨h, hs.trans_lt hmu⟩)
    exact absurd hlm hm.not_gt
  have hpos : 0 < l := lt_of_le_of_ne unitInterval.nonneg' (fun h => hnot (h ▸ h0))
  refine ⟨hpos, ?_⟩
  have hne : (𝓝[<] l).NeBot := nhdsLT_neBot_of_exists_lt ⟨0, hpos⟩
  rw [hD.frontier_eq]
  refine ⟨mem_closure_of_tendsto (b := 𝓝[<] l) (γ.continuous.continuousAt.mono_left inf_le_left) ?_,
    hnot⟩
  filter_upwards [self_mem_nhdsWithin] with s hs using mem_of_lt_exitTime hs

/-- `∂D` does not meet an open set that is disjoint from `D`. -/
theorem frontier_disjoint (hV : IsOpen V) (hDV : Disjoint D V) : Disjoint (frontier D) V :=
  (hDV.closure_left hV).mono_left frontier_subset_closure

/-- Theorem 2 (b): `0 < λ* < 1`, and the datum at `λ*` is in `∂D`, hence outside `D ∪ V`. -/
theorem threshold_on_path (hD : IsOpen D) (hV : IsOpen V) (hDV : Disjoint D V) (γ : C(I, X))
    (h0 : γ 0 ∈ D) (h1 : γ 1 ∈ V) :
    0 < exitTime D γ ∧ exitTime D γ < 1 ∧ γ (exitTime D γ) ∈ frontier D ∧
      γ (exitTime D γ) ∉ D ∪ V := by
  obtain ⟨hpos, hf⟩ := exitTime_spec hD γ h0 (disjoint_right.1 hDV h1)
  have hnV : γ (exitTime D γ) ∉ V := disjoint_left.1 (frontier_disjoint hV hDV) hf
  refine ⟨hpos, lt_of_le_of_ne unitInterval.le_one' (fun h => hnV (h ▸ h1)), hf, ?_⟩
  rw [hD.frontier_eq] at hf
  exact fun h => h.elim hf.2 hnV

/-- Theorem 2 (b), second sentence: if the data with parameter `≥ l₁` are not in `D`, `λ* ≤ l₁`. -/
theorem exitTime_le {γ : C(I, X)} {l₁ : I} (h : ∀ t, l₁ ≤ t → γ t ∉ D) : exitTime D γ ≤ l₁ :=
  le_of_not_gt fun hlt => h l₁ le_rfl (mem_of_lt_exitTime hlt)

/-- Theorem 2 (a): `∂D` is closed, has empty interior, and is disjoint from `D` and from every open
set that does not meet `D`. -/
theorem threshold_set (hD : IsOpen D) :
    IsClosed (frontier D) ∧ interior (frontier D) = ∅ ∧ Disjoint (frontier D) D ∧
      ∀ W, IsOpen W → Disjoint D W → Disjoint (frontier D) W := by
  refine ⟨isClosed_frontier, ?_, ?_, fun W hW h => frontier_disjoint hW h⟩
  · rw [← frontier_compl]
    exact interior_frontier hD.isClosed_compl
  · rw [hD.frontier_eq]
    exact disjoint_sdiff_left

/-- Theorem 2 (a): `∂D` is not empty if a path joins `D` to its complement. -/
theorem frontier_nonempty (hD : IsOpen D) (γ : C(I, X)) (h0 : γ 0 ∈ D) (h1 : γ 1 ∉ D) :
    (frontier D).Nonempty :=
  ⟨_, (exitTime_spec hD γ h0 h1).2⟩

/-- Theorem 2 (a): `∂D` is invariant under a homeomorphism (a dilation) that preserves `D`. -/
theorem frontier_invariant (e : X ≃ₜ X) (he : e '' D = D) : e '' frontier D = frontier D := by
  rw [e.image_frontier, he]

/-- The closed complement of two disjoint nonempty open sets is not empty if the space is connected.
No path is needed. -/
theorem compl_union_nonempty [PreconnectedSpace X] (hD : IsOpen D) (hV : IsOpen V)
    (hDV : Disjoint D V) (hDne : D.Nonempty) (hVne : V.Nonempty) :
    IsClosed (D ∪ V)ᶜ ∧ ((D ∪ V)ᶜ).Nonempty := by
  refine ⟨(hD.union hV).isClosed_compl, ?_⟩
  by_contra h
  rw [not_nonempty_iff_eq_empty, compl_empty_iff] at h
  obtain ⟨x, -, hx⟩ := isPreconnected_univ D V hD hV h.ge (by simpa using hDne) (by simpa using hVne)
  exact disjoint_left.1 hDV hx.1 hx.2

/-- Topological part of Theorem 2 (c): if some path from `D` to `V` avoids `N`, then `∂D` is not
contained in `N`. That such a path exists for codimension at least 2 is not formalized. -/
theorem frontier_not_subset {N : Set X} (hD : IsOpen D) (γ : C(I, X)) (h0 : γ 0 ∈ D) (h1 : γ 1 ∉ D)
    (hN : ∀ t, γ t ∉ N) : ¬ frontier D ⊆ N :=
  fun h => hN _ (h (exitTime_spec hD γ h0 h1).2)

end Phases
