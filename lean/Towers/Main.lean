import Towers.Stability
import Reduction.Lifetime

/-!
# Weak censorship from M1′, (C_σ), and M4: the abstract chain

Sources: `feedback/TOP_DOWN_3.md` 2.1 to 2.5, `feedback/REVIEW_TOWERS.md` 2.4 to 2.6 (repaired
statements). Every analytic input is a field of `TowerSetting` or `Lifetimes`, or one of the
propositions `M1'`, `CSigma`, `M4`. Nothing in this file proves a statement about the Einstein
equations.
-/

open Set Filter Topology
open scoped ENNReal

namespace Towers

/-- The abstract setting. `X` = data. `ι` = the parameters and start boxes `(𝐩, β)`.
`K i` = the space `X̂` of rescaled towers. `P i` = the space `𝒫` of towers with their start. -/
structure TowerSetting (X : Type*) [TopologicalSpace X] {ι : Type*} (K P : ι → Type*)
    [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)] where
  /-- The singular TIPs with compact trace of the maximal development `M(x)`. -/
  End : X → Type
  /-- The points of `M(x)`. -/
  Pt : X → Type
  /-- The outer trapped enclosures of `M(x)` (`TOP_DOWN_3.md` 2.1). -/
  Encl : X → Type
  /-- The points of a TIP. -/
  pts : ∀ {x}, End x → Set (Pt x)
  /-- The chronological future `I⁺(q)`. -/
  fut : ∀ {x}, Pt x → Set (Pt x)
  /-- The points of an enclosure `Ω`. -/
  region : ∀ {x}, Encl x → Set (Pt x)
  /-- The diameter of an enclosure in its slice. -/
  diam : ∀ {x}, Encl x → ℝ
  /-- (T1) to (T3) hold for all stages of some sequence with past set `E`, for some parameters. -/
  Pre : ∀ {x}, End x → Prop
  /-- `T` is a tower of the end `E` with parameters and start box `i`, that is (T1) to (T5) hold and
  `E = ⋃ I⁻(q_j)` (`REVIEW_TOWERS.md` 2.1, 2.6; Lemma A (ii): each tower has such an end). -/
  IsTower : ∀ i {x}, End x → P i → Prop
  /-- The start of the tower is in the interior of the box, and `x ∈ int 𝒰_β`. -/
  IntStart : ∀ i, X → P i → Prop
  /-- The shift `j ↦ j+1`. -/
  S : ∀ i, K i → K i
  /-- The projection `𝒫 → X̂`. -/
  π : ∀ i, P i → K i
  /-- The rescaled towers whose stage 0 contains an outer trapped ball around the base point. -/
  Hid : ∀ i, Set (K i)
  /-- The scale `s_j`. -/
  scale : ∀ i, P i → ℕ → ℝ
  /-- The base point `q_j`. -/
  base : ∀ i x, P i → ℕ → Pt x
  /-- Lemma A (i) with Lemma 2: an end with (T1) to (T3) has a tower, after a move of the start
  (`REVIEW_TOWERS.md` 2.3, 2.4 (i), and step 1 of Theorem L). -/
  tower_of_pre : ∀ {x} (E : End x), Pre E → ∃ i T, IsTower i E T ∧ IntStart i x T
  /-- A tower satisfies (T1) to (T3). This is a part of the definition. -/
  pre_of_tower : ∀ {i x} {E : End x} {T}, IsTower i E T → Pre E
  /-- Lemma A (iii): the graph is closed. -/
  closed_graph : ∀ i, IsClosed {p : X × P i | ∃ E : End p.1, IsTower i E p.2}
  /-- Lemma A (iv): the shift is continuous. -/
  continuous_S : ∀ i, Continuous (S i)
  /-- Lemma A (iv): the projection is continuous. -/
  continuous_π : ∀ i, Continuous (π i)
  /-- `θ⁺ < 0` on a sphere around the base point is an open condition: C¹ openness for σ > ½
  (`REVIEW_TOWERS.md` step 3 of Theorem L), or `MARGIN.md` Theorem 1. -/
  isOpen_Hid : ∀ i, IsOpen (Hid i)
  /-- `s_j = θ^j s₀`, `θ < 1`. -/
  scale_tendsto : ∀ i T, Tendsto (scale i T) atTop (𝓝 0)
  /-- `E = ⋃ I⁻(q_j)` with an increasing chain `q_j`. -/
  base_cofinal : ∀ {i x} {E : End x} {T}, IsTower i E T → ∀ q ∈ pts E,
    ∀ᶠ j in atTop, base i x T j ∈ pts E ∩ fut q
  /-- A hidden stage `j` gives an outer trapped enclosure that contains `q_j`, of diameter `≤ C s_j`,
  in `M(x)` (`REVIEW_TOWERS.md` step 3 of Theorem L; `MARGIN.md` 1.3 (E)). -/
  enclosure : ∀ i, ∃ C : ℝ, ∀ {x} {E : End x} {T}, IsTower i E T → ∀ j,
    (S i)^[j] (π i T) ∈ Hid i → ∃ Ω : Encl x, base i x T j ∈ region Ω ∧ diam Ω ≤ C * scale i T j

variable {X : Type*} [TopologicalSpace X] {ι : Type*} {K P : ι → Type*}
  [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)]

namespace TowerSetting

variable (A : TowerSetting X K P)

/-- "Enclosed at small scales" (`TOP_DOWN_3.md` 2.1), word for word. -/
def Enclosed {x : X} (E : A.End x) : Prop :=
  ∀ q ∈ A.pts E, ∀ ε > 0, ∃ Ω : A.Encl x, A.diam Ω < ε ∧ (A.region Ω ∩ A.pts E ∩ A.fut q).Nonempty

/-- `E` of the report: the data with a finally unenclosed singular TIP with compact trace. -/
def bad : Set X := {x | ∃ E : A.End x, ¬ A.Enclosed E}

/-- `E_t` of the report: the data with such an end that has a tower. -/
def badTower : Set X := {x | ∃ E : A.End x, ¬ A.Enclosed E ∧ A.Pre E}

/-- The towers of `x`: the set `Γ(x)` of `REVIEW_TOWERS.md` 2.4. -/
def towers (i : ι) (x : X) : Set (P i) := {T | ∃ E : A.End x, A.IsTower i E T}

/-- The conclusion of Theorem L. -/
def TheoremL : Prop := IsMeagre A.bad

/-- **(C_σ)**, final form of `REVIEW_TOWERS.md` 2.6. [ASSUMED there] -/
def CSigma : Prop := ∀ O : Set X, IsOpen O → ¬ IsMeagre (A.bad ∩ O) → ¬ IsMeagre (A.badTower ∩ O)

/-- **M4, repaired** (`REVIEW_TOWERS.md` 2.6) [ASSUMED there], for data in a given set `R`, with the
permitted extra hypothesis "the limit set has no hidden germ". "There are `y_k → x`" is written with
`∃ᶠ y in 𝓝 x`. A sequence gives this by `Filter.Tendsto.frequently`. -/
def M4 (R : Set X) : Prop :=
  ∀ i, ∀ x ∈ R, ∀ (E : A.End x) (T : P i), A.IsTower i E T → A.IntStart i x T → ¬ A.Enclosed E →
    Disjoint (limitSet (A.S i) (A.π i T)) (A.Hid i) →
    ∃ V ∈ 𝓝ˢ (chainComp (A.S i) (A.π i T)), ∃ B ∈ 𝓝 T, ∃ᶠ y in 𝓝 x,
      ¬ ∃ T' ∈ A.towers i y, T' ∈ B ∧ limitSet (A.S i) (A.π i T') ⊆ V

lemma badTower_subset : A.badTower ⊆ A.bad := fun _ ⟨E, h, _⟩ => ⟨E, h⟩

/-- `F_{𝐩,β}` is closed (Lemma A (iii), last sentence). It is not nowhere dense in general: it also
contains data whose towers belong to enclosed ends. -/
theorem isClosed_F [∀ i, CompactSpace (P i)] (i : ι) : IsClosed {x | (A.towers i x).Nonempty} := by
  convert isClosed_project (A.closed_graph i) (Γ := fun x => A.towers i x) isClosed_univ using 1
  ext x; simp [Set.Nonempty]

/-- **One hidden limit piece encloses the end** (`MARGIN.md` Theorem 2; `REVIEW_TOWERS.md` step 3 of
Theorem L). -/
theorem enclosed_of_hidden {i : ι} {x : X} {E : A.End x} {T : P i} (hT : A.IsTower i E T)
    (h : (limitSet (A.S i) (A.π i T) ∩ A.Hid i).Nonempty) : A.Enclosed E := by
  intro q hq ε hε
  obtain ⟨C, hC⟩ := A.enclosure i
  have hlim : Tendsto (fun j => C * A.scale i T j) atTop (𝓝 0) := by
    simpa using (A.scale_tendsto i T).const_mul C
  obtain ⟨j, hj, hb, hs⟩ := ((frequently_hidden (A.isOpen_Hid i) h).and_eventually
    ((A.base_cofinal hT q hq).and (hlim.eventually_lt_const hε))).exists
  obtain ⟨Ω, hΩ, hd⟩ := hC hT j hj
  exact ⟨Ω, hd.trans_lt hs, _, ⟨hΩ, hb.1⟩, hb.2⟩

section Category
variable [Countable ι] [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)]

/-- **The category step.** M4 at a residual set of data implies that the data with a finally
unenclosed end that has a tower are meagre (the statement `L_t`). (C_σ) is not used. -/
theorem badTower_meagre {R : Set X} (hR : R ∈ residual X) (h4 : A.M4 R) : IsMeagre A.badTower := by
  choose G hG hst using fun i => stable_limit_sets (A.continuous_S i) (A.continuous_π i)
    (Γ := fun x => A.towers i x) (A.closed_graph i)
  refine mem_of_superset (inter_mem hR (countable_iInter_mem.2 hG)) ?_
  rintro x ⟨hxR, hxG⟩ ⟨E, hE, hp⟩
  obtain ⟨i, T, hT, hs⟩ := A.tower_of_pre E hp
  have hdis : Disjoint (limitSet (A.S i) (A.π i T)) (A.Hid i) := by
    by_contra h
    exact hE (A.enclosed_of_hidden hT (not_disjoint_iff_nonempty_inter.1 h))
  obtain ⟨V, hV, B, hB, hf⟩ := h4 i x hxR E T hT hs hE hdis
  exact hf ((hst i x (mem_iInter.1 hxG i) T ⟨E, hT⟩ V hV B hB).mono fun _ h => not_not_intro h)

/-- **M4 "at a residual set" is exactly `L_t`.** -/
theorem exists_M4_iff : (∃ R ∈ residual X, A.M4 R) ↔ IsMeagre A.badTower :=
  ⟨fun ⟨_, hR, h⟩ => A.badTower_meagre hR h, fun h => ⟨A.badTowerᶜ, h,
    fun _ _ hx E _ hT _ hE _ => absurd ⟨E, hE, A.pre_of_tower hT⟩ hx⟩⟩

end Category

/-- **Proposition 4 of `REVIEW_TOWERS.md`.** Theorem L ⇔ (C_σ) ∧ `L_t`. -/
theorem proposition4 : A.TheoremL ↔ A.CSigma ∧ IsMeagre A.badTower := by
  refine ⟨fun h => ⟨fun O _ hO => absurd (h.mono inter_subset_left) hO,
    h.mono A.badTower_subset⟩, fun ⟨hC, ht⟩ => ?_⟩
  by_contra h
  exact hC univ isOpen_univ (by rwa [inter_univ]) (by rwa [inter_univ])

variable [Countable ι] [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)]

/-- **Theorem L** (`TOP_DOWN_3.md` 2.2, `REVIEW_TOWERS.md` 2.6). -/
theorem theoremL {R : Set X} (hR : R ∈ residual X) (hC : A.CSigma) (h4 : A.M4 R) : A.TheoremL :=
  A.proposition4.2 ⟨hC, A.badTower_meagre hR h4⟩

/-- Theorem L, positive form: for generic data every singular TIP with compact trace is enclosed at
small scales. On a Baire space these data are dense. -/
theorem generic_enclosed [BaireSpace X] {R : Set X} (hR : R ∈ residual X) (hC : A.CSigma)
    (h4 : A.M4 R) : {x | ∀ E : A.End x, A.Enclosed E} ∈ residual X ∧
      Dense {x | ∀ E : A.End x, A.Enclosed E} := by
  have : {x | ∀ E : A.End x, A.Enclosed E} ∈ residual X := by
    have h : A.badᶜ ∈ residual X := A.theoremL hR hC h4
    convert h using 1
    ext x; simp [bad]
  exact ⟨this, dense_of_mem_residual this⟩

/-- Given M4, the assumption (C_σ) and Theorem L are equivalent. -/
theorem cSigma_iff_theoremL {R : Set X} (hR : R ∈ residual X) (h4 : A.M4 R) :
    A.CSigma ↔ A.TheoremL :=
  ⟨fun hC => A.theoremL hR hC h4, fun h => (A.proposition4.1 h).1⟩

end TowerSetting

/-! ### Null infinity (Definition W) -/

/-- The lifetimes `Λ_R(x)` of null infinity, `R ∈ ℕ`. -/
structure Lifetimes (X : Type*) [TopologicalSpace X] where
  /-- `Λ_R(x) = sup {ℓ_B(x) : B ⊃ B_R}` (`FULL_WCC_REDUCTION.md` 1.2). -/
  L : ℕ → X → ℝ≥0∞
  /-- `FULL_WCC_REDUCTION.md` Lemma 2.1: `{Λ_R > A}` is open (Cauchy stability). -/
  openSuperlevels : ∀ R, Reduction.OpenSuperlevels (L R)

namespace Lifetimes

variable (Λ : Lifetimes X) (A : TowerSetting X K P)

/-- The data with complete future null infinity: `Λ_R = ∞` for every `R`. The report has
`Λ = lim Λ_R = ∞`. This is the same, since `Λ_R` is nonincreasing in `R`. -/
def complete : Set X := ⋂ R, Reduction.InfSet (Λ.L R)

/-- `Λ_R` nonincreasing: `complete` is `{lim Λ_R = ∞}`. -/
theorem mem_complete_iff_tendsto (hmono : ∀ x, Antitone fun R => Λ.L R x) (x : X) :
    x ∈ Λ.complete ↔ Tendsto (fun R => Λ.L R x) atTop (𝓝 ∞) := by
  have h := tendsto_atTop_iInf (hmono x)
  simp only [complete, Reduction.InfSet, mem_iInter, mem_ofPred_eq]
  rw [← iInf_eq_top]
  exact ⟨fun e => e ▸ h, fun e => tendsto_nhds_unique h e⟩

/-- **M1′** (`TOP_DOWN_3.md` 2.4). [ASSUMED there] If `Λ_R` is bounded on a nonempty open set `O`,
then nonmeagre many data in `O` have a finally unenclosed singular TIP with compact trace. -/
def M1' : Prop := ∀ O : Set X, IsOpen O → O.Nonempty → ∀ (R m : ℕ), (∀ x ∈ O, Λ.L R x ≤ m) →
  ¬ IsMeagre (A.bad ∩ O)

/-- Theorem A (iii) ⇒ (i) of `FULL_WCC_REDUCTION.md`: no open set of bounded lifetime implies
generic completeness. No Baire property is used. -/
theorem complete_residual_of_no_open
    (h : ∀ O : Set X, IsOpen O → O.Nonempty → ∀ R m : ℕ, ¬ ∀ x ∈ O, Λ.L R x ≤ m) :
    Λ.complete ∈ residual X := by
  refine countable_iInter_mem.2 fun R => ?_
  rw [Reduction.infSet_eq_iInter]
  refine countable_iInter_mem.2 fun m => residual_of_dense_open (Λ.openSuperlevels R m) ?_
  refine dense_iff_inter_open.2 fun O hO hne => ?_
  have := h O hO hne R m
  push Not at this
  obtain ⟨x, hx, hlt⟩ := this
  exact ⟨x, hx, hlt⟩

/-- "Genericity = density" (Theorem A (i) ⇔ (ii)), from `Reduction.isGδ_infSet`. -/
theorem complete_residual_iff_dense [BaireSpace X] :
    Λ.complete ∈ residual X ↔ Dense Λ.complete :=
  ⟨dense_of_mem_residual, fun h => mem_residual.2 ⟨_, Subset.rfl,
    IsGδ.iInter fun R => Reduction.isGδ_infSet (Λ.openSuperlevels R), h⟩⟩

/-- Given Theorem L, M1′ is equivalent to generic censorship (`TOP_DOWN_3.md` 2.4,
`REVIEW_TOWERS.md` row 25). -/
theorem m1'_iff [BaireSpace X] (hL : A.TheoremL) : Λ.M1' A ↔ Λ.complete ∈ residual X := by
  refine ⟨fun h => Λ.complete_residual_of_no_open fun O hO hne R m hb =>
    h O hO hne R m hb (hL.mono inter_subset_left), fun h O hO hne R m hb => ?_⟩
  obtain ⟨x, hx, hc⟩ := (dense_of_mem_residual h).inter_open_nonempty O hO hne
  have : Λ.L R x = ∞ := mem_iInter.1 hc R
  exact absurd (this ▸ hb x hx) (by simp)

variable [Countable ι] [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)]

/-- **Theorem T-W** (`TOP_DOWN_3.md` 2.5): M1′, (C_σ), and M4 imply that the data with complete
future null infinity are residual. M4 is needed only at a residual set `R` of data. -/
theorem weak_censorship {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' A) (hC : A.CSigma)
    (h4 : A.M4 R) : Λ.complete ∈ residual X :=
  Λ.complete_residual_of_no_open fun O hO hne R' m hb =>
    h1 O hO hne R' m hb ((A.theoremL hR hC h4).mono inter_subset_left)

/-- Theorem T-W in the density form: every datum is a limit of data with complete null infinity. -/
theorem weak_censorship_dense [BaireSpace X] {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' A)
    (hC : A.CSigma) (h4 : A.M4 R) : Dense Λ.complete :=
  Λ.complete_residual_iff_dense.1 (Λ.weak_censorship A hR h1 hC h4)

end Lifetimes

end Towers
