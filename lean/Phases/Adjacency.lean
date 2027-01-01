import Phases.Threshold

/-!
# The adjacency alternative

Abstract form of `feedback/THRESHOLD_STRUCTURE.md`, Theorem 1.
-/

open Set Filter Topology
open scoped unitInterval

namespace Phases

variable {X : Type*} [TopologicalSpace X] {D V : Set X}

/-- The complement of the two closures. -/
def third (D V : Set X) : Set X := (closure D ∪ closure V)ᶜ

theorem isOpen_third : IsOpen (third D V) := (isClosed_closure.union isClosed_closure).isOpen_compl

/-- Steps 2 and 3: a path from `D` to `V` without a common point of the closures has a nonempty open
interval of parameters in the third set. -/
theorem interval_in_third (γ : C(I, X)) (h0 : γ 0 ∈ D) (h1 : γ 1 ∈ V)
    (hγ : ∀ t, γ t ∉ closure D ∩ closure V) : ∃ a b : I, a < b ∧ ∀ t ∈ Ioo a b, γ t ∈ third D V := by
  have cD : IsClosed (γ ⁻¹' closure D) := isClosed_closure.preimage γ.continuous
  have cV : IsClosed (γ ⁻¹' closure V) := isClosed_closure.preimage γ.continuous
  obtain ⟨b, hb, hbmin⟩ := cV.isCompact.exists_isLeast ⟨1, subset_closure h1⟩
  obtain ⟨a, ha, hamax⟩ := (cD.inter isClosed_Iic).isCompact.exists_isGreatest
    (s := γ ⁻¹' closure D ∩ Iic b) ⟨0, subset_closure h0, unitInterval.nonneg'⟩
  refine ⟨a, b, lt_of_le_of_ne ha.2 (fun h => hγ b ⟨h ▸ ha.1, hb⟩), fun t ht h => ?_⟩
  rcases h with h | h
  · exact absurd (hamax ⟨h, ht.2.le⟩) ht.1.not_ge
  · exact absurd (hbmin h) ht.2.not_ge

/-- Step 1: the common points of the closures lie in `∂D ∩ ∂V`. -/
theorem common_subset (hD : IsOpen D) (hV : IsOpen V) (hDV : Disjoint D V) :
    closure D ∩ closure V ⊆ frontier D ∩ frontier V := by
  rintro x ⟨hxD, hxV⟩
  rw [hD.frontier_eq, hV.frontier_eq]
  exact ⟨⟨hxD, fun h => disjoint_left.1 (hDV.closure_right hD) h hxV⟩,
    ⟨hxV, fun h => disjoint_left.1 (hDV.closure_left hV) hxD h⟩⟩

/-- Theorem 1: exactly one of the two cases holds, if some path joins `D` to `V`. -/
theorem adjacency (hD : IsOpen D) (hV : IsOpen V) (hDV : Disjoint D V)
    (hpath : ∃ γ : C(I, X), γ 0 ∈ D ∧ γ 1 ∈ V) :
    Xor ((closure D ∩ closure V).Nonempty ∧ closure D ∩ closure V ⊆ frontier D ∩ frontier V)
      (closure D ∩ closure V = ∅ ∧ IsOpen (third D V) ∧ (third D V).Nonempty ∧
        ∀ γ : C(I, X), γ 0 ∈ D → γ 1 ∈ V → ∃ a b : I, a < b ∧ ∀ t ∈ Ioo a b, γ t ∈ third D V) := by
  rcases (closure D ∩ closure V).eq_empty_or_nonempty with h | h
  · have key : ∀ γ : C(I, X), γ 0 ∈ D → γ 1 ∈ V →
        ∃ a b : I, a < b ∧ ∀ t ∈ Ioo a b, γ t ∈ third D V :=
      fun γ h0 h1 => interval_in_third γ h0 h1 fun t ht => by simp [h] at ht
    obtain ⟨γ, h0, h1⟩ := hpath
    obtain ⟨a, b, hab, ht⟩ := key γ h0 h1
    obtain ⟨t, hat, htb⟩ := exists_between hab
    exact Or.inr ⟨⟨h, isOpen_third, ⟨_, ht t ⟨hat, htb⟩⟩, key⟩, fun h' => h'.1.ne_empty h⟩
  · exact Or.inl ⟨⟨h, common_subset hD hV hDV⟩, fun h' => h.ne_empty h'.1⟩

/-- The third set is not empty in a connected space if the closures are disjoint. No path is needed. -/
theorem third_nonempty [PreconnectedSpace X] (hDne : D.Nonempty) (hVne : V.Nonempty)
    (h : closure D ∩ closure V = ∅) : (third D V).Nonempty := by
  by_contra hne
  rw [not_nonempty_iff_eq_empty, third, compl_empty_iff] at hne
  have := isPreconnected_closed_iff.1 (isPreconnected_univ (X := X)) _ _ isClosed_closure
    isClosed_closure hne.ge (by simpa using hDne.closure) (by simpa using hVne.closure)
  simp [h] at this

/-- Step 4: if `D` is the interior of `F`, points outside `F` are dense in the third set. -/
theorem incomplete_dense {F : Set X} (hF : D = interior F) : third D V ⊆ closure (third D V ∩ Fᶜ) := by
  intro x hx
  rw [mem_closure_iff]
  intro W hW hxW
  by_contra hne
  have hsub : W ∩ third D V ⊆ F := fun y hy => by
    by_contra hyF
    exact hne ⟨y, hy.1, hy.2, hyF⟩
  have hxD : x ∈ D := hF ▸ interior_maximal hsub (hW.inter isOpen_third) ⟨hxW, hx⟩
  exact hx (Or.inl (subset_closure hxD))

/-- Topological part of the last statement: let `N` contain the common points. Each path from `D` to
`V` that avoids `N` has an open interval of parameters in the third set. -/
theorem third_of_avoiding {N : Set X} (hN : closure D ∩ closure V ⊆ N) (γ : C(I, X)) (h0 : γ 0 ∈ D)
    (h1 : γ 1 ∈ V) (hγ : ∀ t, γ t ∉ N) :
    (third D V).Nonempty ∧ ∃ a b : I, a < b ∧ ∀ t ∈ Ioo a b, γ t ∈ third D V := by
  obtain ⟨a, b, hab, ht⟩ := interval_in_third γ h0 h1 fun t h => hγ t (hN h)
  obtain ⟨t, hat, htb⟩ := exists_between hab
  exact ⟨⟨_, ht t ⟨hat, htb⟩⟩, a, b, hab, ht⟩

end Phases
