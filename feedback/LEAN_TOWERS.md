# Lean: the abstract weak-censorship chain (`lean/Towers`) (2026-12-31)

One author (AI). Short names: [TD3] TOP_DOWN_3, [RT] REVIEW_TOWERS, [Comb] COMBINE, [Mar] MARGIN, [Red] FULL_WCC_REDUCTION.

## 0. Result
1. Lean checks this implication: M1′, (C_σ), and M4 (repaired) imply that the data with complete null infinity are residual, and dense on a Baire space. The hypotheses of the abstract setting are Lemma A, Lemma 2, openness of trapping, and openness of {Λ_R > A}.
2. [Comb] Theorem 2 = [RT] Theorem 2′ is **proved in Lean in full** for a continuous map, with the facts on attractors and chains. It is not a hypothesis.
3. **Weak censorship is not proved.** All PDE content is hypothesis (`lean/INDEX.md` 5.5.1 to 5.5.3).

**Implication:** the logic between the assumptions and the conclusion has no gap. The open work is only in M1′, (C_σ), M4, and in the unformalized proofs of Lemma A. **Verdict: good for the structure, neutral for the conjecture.**

## 1. Files
- `lean/Towers.lean`; `lean/Towers/Chain.lean` (chains, trapping sets); `Stability.lean` (Theorem 2′, hidden pieces); `Main.lean` (setting, Proposition 4, Theorem L, T-W); `Example.lean`.
- Changed: `lakefile.toml` (one entry), `Censorship/Index.lean` (import, headlines, library list of the axiom check), `INDEX.md` 5.5.

## 2. Findings about the mathematics
1. **F is closed but not nowhere dense in general.** F also contains data whose towers belong to enclosed ends. So "F_n closed and nowhere dense" is not a correct summary of the category step, and it is not proved. The correct statement: the set A of data with a tower of an *unenclosed* end is outside a residual set, which is the complement of the boundaries of countably many closed sets Z_{F,j}. [RT] row 19 already has this distinction.
2. **Theorem L needs less than [RT] uses.** The Banach category theorem, the Baire property, and the open set 𝒪′ ⊂ F are not needed. Theorem 2′ holds on all of X, for any topological space X. The Baire property is used only for "residual ⇒ dense" and for "generic censorship ⇒ M1′".
3. **Only 𝒪 = X in (C_σ) is used for Theorem L.** The weaker assumption "E nonmeagre ⇒ E_t nonmeagre" is sufficient.
4. **M4 at a residual set of data is equivalent to L_t** (`exists_M4_iff`). [RT] 2.6 permits the addition "x is in a given residual set". If the residual set may be chosen freely, M4 then says exactly "data with an unenclosed end that has a tower are meagre". M4 at *every* datum is formally stronger than necessary.
5. Consequence with Proposition 4: Theorem L ⇔ (C_σ) ∧ (M4 at some residual set). Given Theorem L, M1′ ⇔ generic censorship on a Baire space. So the three assumptions, with M4 at a residual set, are together equivalent to "Theorem L and generic censorship". They are a division of the conclusion, and none is stronger than that conclusion.
6. The clause "the limit set has no hidden germ" in M4 costs nothing. It follows from "finally unenclosed" by `enclosed_of_hidden`.

No repaired statement of [RT] had to be weakened to be provable.

## 3. Choices of the formalization
- "y_k → x" in M4 is `∃ᶠ y in 𝓝 x`. This follows from the sequence form, so the Lean hypothesis is not stronger.
- C(𝒯) = the points z with chains of every size from z to each point of ω(𝒯) and back.
- R and the bound m in M1′ are natural numbers. Complete = "Λ_R = ∞ for all R ∈ ℕ"; this equals lim Λ_R = ∞ if Λ_R is nonincreasing (`mem_complete_iff_tendsto`).
- Only a map (the shift), not a semiflow in continuous time, is treated.
- `enclosure` has one constant C for each parameter set and box. The geometric fact is [RT] Theorem L step 3.
- (C_σ) uses the predicate `Pre` = (T1) to (T3). The step to a full tower is the field `tower_of_pre`.

## 4. Not verified
Lemma 1, 2, 3, Lemma A, [Mar] Theorem 1 and (E), [Red] Lemma 2.1, the Baire property of X_R, and M1′, (C_σ), M4. The types for ends, points, and enclosures carry no geometry. The toy example shows consistency only.

## 5. Build and axioms
- `lake build Towers`: "Build completed successfully (3632 jobs)."
- `lake build Censorship`: "6003 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" and "Build completed successfully (18774 jobs)."
- `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of the 20 headline theorems of `Towers`. No `sorry`, no `axiom`, no `native_decide`.

## 6. Lean statements
Variables: `X` a topological space; `K P : ι → Type*` families of pseudometric spaces; `A : TowerSetting X K P`; `Λ : Lifetimes X`. From `badTower_meagre` on (except `proposition4`, `complete_residual_iff_dense`, and `m1'_iff`): `ι` countable, each `K i` and `P i` compact. In `stable_limit_sets`: `P` compact.
```lean
def Enclosed {x : X} (E : A.End x) : Prop :=
  ∀ q ∈ A.pts E, ∀ ε > 0, ∃ Ω : A.Encl x, A.diam Ω < ε ∧ (A.region Ω ∩ A.pts E ∩ A.fut q).Nonempty

def bad : Set X := {x | ∃ E : A.End x, ¬ A.Enclosed E}

def badTower : Set X := {x | ∃ E : A.End x, ¬ A.Enclosed E ∧ A.Pre E}

def towers (i : ι) (x : X) : Set (P i) := {T | ∃ E : A.End x, A.IsTower i E T}

def TheoremL : Prop := IsMeagre A.bad

def CSigma : Prop := ∀ O : Set X, IsOpen O → ¬ IsMeagre (A.bad ∩ O) → ¬ IsMeagre (A.badTower ∩ O)

def M4 (R : Set X) : Prop :=
  ∀ i, ∀ x ∈ R, ∀ (E : A.End x) (T : P i), A.IsTower i E T → A.IntStart i x T → ¬ A.Enclosed E →
    Disjoint (limitSet (A.S i) (A.π i T)) (A.Hid i) →
    ∃ V ∈ 𝓝ˢ (chainComp (A.S i) (A.π i T)), ∃ B ∈ 𝓝 T, ∃ᶠ y in 𝓝 x,
      ¬ ∃ T' ∈ A.towers i y, T' ∈ B ∧ limitSet (A.S i) (A.π i T') ⊆ V

def complete : Set X := ⋂ R, Reduction.InfSet (Λ.L R)

def M1' : Prop := ∀ O : Set X, IsOpen O → O.Nonempty → ∀ (R m : ℕ), (∀ x ∈ O, Λ.L R x ≤ m) →
  ¬ IsMeagre (A.bad ∩ O)

theorem stable_limit_sets [CompactSpace K] (hS : Continuous S) (hπ : Continuous π)
    (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1}) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ T ∈ Γ x, ∀ V ∈ 𝓝ˢ (chainComp S (π T)), ∀ B ∈ 𝓝 T,
      ∀ᶠ y in 𝓝 x, ∃ T' ∈ Γ y, T' ∈ B ∧ limitSet S (π T') ⊆ V

theorem enclosed_of_hidden {i : ι} {x : X} {E : A.End x} {T : P i} (hT : A.IsTower i E T)
    (h : (limitSet (A.S i) (A.π i T) ∩ A.Hid i).Nonempty) : A.Enclosed E

theorem badTower_meagre {R : Set X} (hR : R ∈ residual X) (h4 : A.M4 R) : IsMeagre A.badTower

theorem exists_M4_iff : (∃ R ∈ residual X, A.M4 R) ↔ IsMeagre A.badTower

theorem proposition4 : A.TheoremL ↔ A.CSigma ∧ IsMeagre A.badTower

theorem theoremL {R : Set X} (hR : R ∈ residual X) (hC : A.CSigma) (h4 : A.M4 R) : A.TheoremL

theorem cSigma_iff_theoremL {R : Set X} (hR : R ∈ residual X) (h4 : A.M4 R) :
    A.CSigma ↔ A.TheoremL

theorem complete_residual_iff_dense [BaireSpace X] :
    Λ.complete ∈ residual X ↔ Dense Λ.complete

theorem m1'_iff [BaireSpace X] (hL : A.TheoremL) : Λ.M1' A ↔ Λ.complete ∈ residual X

theorem weak_censorship {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' A) (hC : A.CSigma)
    (h4 : A.M4 R) : Λ.complete ∈ residual X

theorem weak_censorship_dense [BaireSpace X] {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' A)
    (hC : A.CSigma) (h4 : A.M4 R) : Dense Λ.complete
```
