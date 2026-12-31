import Towers.Main

/-!
# The hypotheses are consistent, and M4 is a real hypothesis

Data `x ∈ ℝ`. The data in a closed set `Z` have one end, with one tower and no enclosure. The other
data have no end. The lifetime is `0` on `Z` and `∞` outside. This is not a model of gravity.
-/

open Set Filter Topology
open scoped ENNReal

namespace Towers.Example

/-- One end for each datum of `Z`. -/
noncomputable def A {Z : Set ℝ} (hZ : IsClosed Z) :
    TowerSetting ℝ (fun _ : Unit => Unit) (fun _ : Unit => Unit) where
  End x := PLift (x ∈ Z)
  Pt _ := ℕ
  Encl _ := Empty
  pts _ := univ
  fut q := Ioi q
  region Ω := Ω.elim
  diam Ω := Ω.elim
  Pre _ := True
  IsTower _ _ _ _ := True
  IntStart _ _ _ := True
  S _ := id
  π _ := id
  Hid _ := ∅
  scale _ _ j := (1 / 2) ^ j
  base _ _ _ j := j
  tower_of_pre _ _ := ⟨(), (), trivial, trivial⟩
  pre_of_tower _ := trivial
  closed_graph _ := by
    convert hZ.preimage (continuous_fst (X := ℝ) (Y := Unit)) using 1
    ext p; exact ⟨fun ⟨E, _⟩ => E.down, fun h => ⟨⟨h⟩, trivial⟩⟩
  continuous_S _ := continuous_id
  continuous_π _ := continuous_id
  isOpen_Hid _ := isOpen_empty
  scale_tendsto _ _ := tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  base_cofinal _ q _ := (eventually_gt_atTop q).mono fun _ h => ⟨mem_univ _, h⟩
  enclosure _ := ⟨0, fun _ _ h => h.elim⟩

lemma bad_eq {Z : Set ℝ} (hZ : IsClosed Z) : (A hZ).bad = Z := by
  ext x
  refine ⟨fun ⟨E, _⟩ => E.down, fun h => ⟨⟨h⟩, fun hE => ?_⟩⟩
  obtain ⟨Ω, _⟩ := hE (0 : ℕ) (mem_univ _) 1 one_pos
  exact Ω.elim

lemma badTower_eq {Z : Set ℝ} (hZ : IsClosed Z) : (A hZ).badTower = Z := by
  refine (Subset.antisymm (A hZ).badTower_subset ?_).trans (bad_eq hZ)
  exact fun _ ⟨E, h⟩ => ⟨E, h, trivial⟩

open Classical in
/-- Lifetime `0` on `Z`, `∞` outside. -/
noncomputable def L {Z : Set ℝ} (hZ : IsClosed Z) : Lifetimes ℝ where
  L _ x := if x ∈ Z then 0 else ∞
  openSuperlevels _ B := by
    by_cases hB : B = ∞
    · simp [hB]
    · convert hZ.isOpen_compl using 1
      ext x; by_cases hx : x ∈ Z <;> simp [hx, lt_top_iff_ne_top, hB]

lemma complete_eq {Z : Set ℝ} (hZ : IsClosed Z) : (L hZ).complete = Zᶜ := by
  ext x; by_cases hx : x ∈ Z <;> simp [Lifetimes.complete, Reduction.InfSet, L, hx]

lemma cSigma {Z : Set ℝ} (hZ : IsClosed Z) : (A hZ).CSigma := fun O _ h => by
  rwa [badTower_eq hZ, ← bad_eq hZ]

lemma m1' {Z : Set ℝ} (hZ : IsClosed Z) : (L hZ).M1' (A hZ) := fun O hO hne R m hb => by
  have hOZ : O ⊆ Z := fun x hx => by
    by_contra h
    have := hb x hx
    simp [L, h] at this
  rw [bad_eq, inter_eq_right.2 hOZ]
  exact not_isMeagre_of_isOpen hO hne

lemma zero_closed : IsClosed ({0} : Set ℝ) := isClosed_singleton

/-- `Z = {0}`: M1′, (C_σ), and M4 (at every datum) hold, and a bad datum exists. -/
theorem consistent : (L zero_closed).M1' (A zero_closed) ∧
    (A zero_closed).CSigma ∧
    (A zero_closed).M4 univ ∧
    (0 : ℝ) ∈ (A zero_closed).badTower := by
  refine ⟨m1' _, cSigma _, ?_, by rw [badTower_eq]; rfl⟩
  intro i x _ E T _ _ _ _
  refine ⟨univ, univ_mem, univ, univ_mem, ?_⟩
  have hx : x = 0 := E.down
  subst hx
  have h : ∃ᶠ y in 𝓝 (0 : ℝ), y ∈ ({0}ᶜ : Set ℝ) :=
    mem_closure_iff_frequently.1 (dense_compl_singleton (0 : ℝ) 0)
  exact h.mono fun y hy ⟨_, ⟨E', _⟩, _⟩ => hy E'.down

/-- `Z = ℝ` (a stable unenclosed end): M1′ and (C_σ) hold, M4 fails at every residual set, and no
datum has complete null infinity. So M4 does not follow from the rest of the setting. -/
theorem m4_needed : (L isClosed_univ).M1' (A isClosed_univ) ∧ (A isClosed_univ).CSigma ∧
    (¬ ∃ R ∈ residual ℝ, (A isClosed_univ).M4 R) ∧ (L isClosed_univ).complete = ∅ := by
  refine ⟨m1' _, cSigma _, ?_, by rw [complete_eq, compl_univ]⟩
  rw [TowerSetting.exists_M4_iff, badTower_eq]
  exact not_isMeagre_of_isOpen isOpen_univ univ_nonempty

end Towers.Example
