import Mathlib.Topology.Baire.Lemmas
import Mathlib.Topology.Semicontinuity.Basic
import Mathlib.Topology.Instances.ENNReal.Lemmas
import Mathlib.Topology.GDelta.Basic
import Mathlib.Topology.Baire.CompleteMetrizable
import Mathlib.Topology.Instances.Real.Lemmas

/-!
# The lifetime reduction: a statement of general topology

`X` is a Baire topological space. `l : X → ℝ≥0∞` is a function with values in `[0, ∞]`.

* `OpenSuperlevels l` is hypothesis (L): for every `B`, the set `{x | B < l x}` is open.
  (For `B = ∞` the set is empty, so only finite `B` carry content.)
* `Jump l` is hypothesis (J): at every point `x` with `l x < ∞` there is a gain `c > 0`,
  which may depend on `x`, such that every neighborhood of `x` contains a point `y` with
  `l x + c ≤ l y`.

Main results: `{x | l x = ∞}` is a G_δ set; it is residual if and only if it is dense; under
(L) on a Baire space it is dense if and only if (J) holds.

This file contains no geometry. It says nothing about whether (L) or (J) holds for any
particular function `l`.
-/

open Set Filter Topology
open scoped ENNReal

namespace Reduction

variable {X : Type*} [TopologicalSpace X]

/-- Hypothesis (L): for every threshold `B` in `[0, ∞]`, the set of points where `l` is
strictly greater than `B` is open. -/
def OpenSuperlevels (l : X → ℝ≥0∞) : Prop :=
  ∀ B : ℝ≥0∞, IsOpen {x | B < l x}

/-- Hypothesis (J), the jump hypothesis: at every point `x` where `l x` is finite there is a
gain `c > 0` (it may depend on `x`) such that every neighborhood of `x` contains a point `y`
with `l x + c ≤ l y`. -/
def Jump (l : X → ℝ≥0∞) : Prop :=
  ∀ x, l x ≠ ∞ → ∃ c : ℝ≥0∞, 0 < c ∧ ∀ U ∈ 𝓝 x, ∃ y ∈ U, l x + c ≤ l y

/-- The set where the lifetime is infinite. -/
def InfSet (l : X → ℝ≥0∞) : Set X := {x | l x = ∞}

/-- Hypothesis (L) is the same statement as "`l` is lower semicontinuous". -/
theorem openSuperlevels_iff_lowerSemicontinuous (l : X → ℝ≥0∞) :
    OpenSuperlevels l ↔ LowerSemicontinuous l :=
  (lowerSemicontinuous_iff_isOpen_preimage (f := l)).symm

/-- Sequence form of (J): if at every point `x` with `l x` finite there are `c > 0` and a
sequence `u n → x` with `l x + c ≤ l (u n)` for all `n`, then (J) holds. -/
theorem jump_of_seq {l : X → ℝ≥0∞}
    (h : ∀ x, l x ≠ ∞ → ∃ c : ℝ≥0∞, 0 < c ∧ ∃ u : ℕ → X,
      Tendsto u atTop (𝓝 x) ∧ ∀ n, l x + c ≤ l (u n)) : Jump l := by
  intro x hx
  obtain ⟨c, hc, u, hu, hle⟩ := h x hx
  refine ⟨c, hc, fun U hU => ?_⟩
  obtain ⟨n, hn⟩ := (hu.eventually hU).exists
  exact ⟨u n, hn, hle n⟩

omit [TopologicalSpace X] in
/-- The set `{l = ∞}` is the intersection over natural numbers `n` of the sets `{n < l}`. -/
theorem infSet_eq_iInter (l : X → ℝ≥0∞) : InfSet l = ⋂ n : ℕ, {x | (n : ℝ≥0∞) < l x} := by
  ext x
  simp only [InfSet, mem_ofPred_eq, mem_iInter]
  constructor
  · intro h n
    rw [h]
    exact ENNReal.natCast_lt_top n
  · intro h
    exact ENNReal.eq_top_of_forall_nnreal_le fun r => by
      obtain ⟨n, hn⟩ := exists_nat_ge r
      exact le_trans (by exact_mod_cast hn) (h n).le

/-- Under (L), the set `{l = ∞}` is a G_δ set (a countable intersection of open sets). No
hypothesis on the space is needed. -/
theorem isGδ_infSet {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) : IsGδ (InfSet l) := by
  rw [infSet_eq_iInter]
  exact IsGδ.iInter_of_isOpen fun n => hL n

/-- Under (L) on a Baire space, the set `{l = ∞}` is residual (comeagre) if and only if it is
dense. -/
theorem residual_iff_dense [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    InfSet l ∈ residual X ↔ Dense (InfSet l) :=
  ⟨dense_of_mem_residual, fun h => mem_residual.2 ⟨InfSet l, Subset.rfl, isGδ_infSet hL, h⟩⟩

/-- If (J) holds, then no point with finite `l` is a point of continuity of `l`. This step
needs neither (L) nor the Baire property. -/
theorem not_continuousAt_of_jump {l : X → ℝ≥0∞} (hJ : Jump l) (x : X) (hx : l x ≠ ∞) :
    ¬ ContinuousAt l x := by
  intro hc
  obtain ⟨c, hc0, hU⟩ := hJ x hx
  have hlt : l x < l x + c := ENNReal.lt_add_right hx hc0.ne'
  obtain ⟨y, hy, hle⟩ := hU _ (hc.eventually_lt_const hlt)
  exact absurd hle (not_le.2 hy)

/-- Under (L) on a Baire space, the points of continuity of `l` are dense. -/
theorem dense_continuousAt [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    Dense {x | ContinuousAt l x} := by
  -- For each rational threshold `q`, the closed set `{l ≤ q}` has a nowhere dense frontier.
  let F : ℚ → Set X := fun q => {x | l x ≤ (Real.toNNReal q : ℝ≥0∞)}
  have hF : ∀ q, IsClosed (F q) := fun q => by
    have : F q = {x | (Real.toNNReal q : ℝ≥0∞) < l x}ᶜ := by ext x; simp [F]
    rw [this]; exact (hL _).isClosed_compl
  have hD : Dense (⋂ q, (frontier (F q))ᶜ) :=
    dense_iInter_of_isOpen (fun q => isClosed_frontier.isOpen_compl)
      (fun q => by
        rw [← interior_eq_empty_iff_dense_compl]
        exact interior_frontier (hF q))
  refine hD.mono fun x hx => ?_
  rw [mem_iInter] at hx
  refine tendsto_order.2 ⟨fun a ha => (hL a).mem_nhds ha, fun a ha => ?_⟩
  obtain ⟨q, -, hq1, hq2⟩ := ENNReal.lt_iff_exists_rat_btwn.1 ha
  have hxF : x ∈ F q := hq1.le
  have hint : x ∈ interior (F q) := by
    by_contra h
    exact hx q ⟨subset_closure hxF, h⟩
  filter_upwards [mem_interior_iff_mem_nhds.1 hint] with y hy
  exact lt_of_le_of_lt hy hq2

/-- Under (L) on a Baire space: if no point with finite `l` is a point of continuity of `l`,
then `{l = ∞}` is dense. -/
theorem dense_of_no_finite_continuity [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l)
    (h : ∀ x, l x ≠ ∞ → ¬ ContinuousAt l x) : Dense (InfSet l) :=
  (dense_continuousAt hL).mono fun x hx => by
    by_contra hne
    exact h x hne hx

/-- **Main direction.** Under (L) on a Baire space, the jump hypothesis (J) implies that
`{l = ∞}` is dense. The gain `c` in (J) may depend on the point. The proof uses the Baire
category theorem and does not iterate the jump. -/
theorem dense_of_jump [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) (hJ : Jump l) :
    Dense (InfSet l) :=
  dense_of_no_finite_continuity hL (not_continuousAt_of_jump hJ)

/-- **Converse.** If `{l = ∞}` is dense, then (J) holds, with gain `c = 1` at every point.
This direction needs neither (L) nor the Baire property. -/
theorem jump_of_dense {l : X → ℝ≥0∞} (hd : Dense (InfSet l)) : Jump l := by
  intro x _
  refine ⟨1, one_pos, fun U hU => ?_⟩
  obtain ⟨V, hVU, hVo, hxV⟩ := mem_nhds_iff.1 hU
  obtain ⟨y, hyV, hy⟩ := hd.inter_open_nonempty V hVo ⟨x, hxV⟩
  exact ⟨y, hVU hyV, by rw [show l y = ∞ from hy]; exact le_top⟩

/-- **The reduction.** Let `X` be a Baire space and let `l : X → [0, ∞]` satisfy (L). Then
the set `{l = ∞}` is a G_δ set, and these three statements are equivalent: `{l = ∞}` is
residual; `{l = ∞}` is dense; the jump hypothesis (J) holds. -/
theorem reduction [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l) :
    IsGδ (InfSet l) ∧
      (InfSet l ∈ residual X ↔ Dense (InfSet l)) ∧ (Dense (InfSet l) ↔ Jump l) :=
  ⟨isGδ_infSet hL, residual_iff_dense hL, jump_of_dense, dense_of_jump hL⟩

/-- **The reduction, one line.** On a Baire space, (L) and (J) together imply that
`{l = ∞}` is residual. -/
theorem residual_of_jump [BaireSpace X] {l : X → ℝ≥0∞} (hL : OpenSuperlevels l)
    (hJ : Jump l) : InfSet l ∈ residual X :=
  (residual_iff_dense hL).2 (dense_of_jump hL hJ)

/-- **Localized reduction (the form the geometric argument needs).** Let `X` be a Baire
space, covered by countably many open sets `U k`. On each `U k` let a function `l k` be given
(its values outside `U k` are not used). Suppose that for each `k`:

* (L) on `U k`: for every `B`, the set of points of `U k` with `B < l k x` is open;
* (J) on `U k`: at every point `x` of `U k` with `l k x` finite there is a gain `c > 0` such
  that every neighborhood of `x` contains a point `y` of `U k` with `l k x + c ≤ l k y`.

Let `G` be any set that contains every point `x` of every `U k` with `l k x = ∞`. Then `G` is
residual in `X`. -/
theorem residual_of_local_jump [BaireSpace X] {U : ℕ → Set X} {l : ℕ → X → ℝ≥0∞} {G : Set X}
    (hU : ∀ k, IsOpen (U k)) (hcov : ⋃ k, U k = univ)
    (hL : ∀ k, ∀ B : ℝ≥0∞, IsOpen {x | x ∈ U k ∧ B < l k x})
    (hJ : ∀ k, ∀ x ∈ U k, l k x ≠ ∞ →
      ∃ c : ℝ≥0∞, 0 < c ∧ ∀ V ∈ 𝓝 x, ∃ y ∈ V, y ∈ U k ∧ l k x + c ≤ l k y)
    (hG : ∀ k, ∀ x ∈ U k, l k x = ∞ → x ∈ G) : G ∈ residual X := by
  classical
  -- Extend `l k` by zero outside `U k`. The extension satisfies (L) on all of `X`.
  let m : ℕ → X → ℝ≥0∞ := fun k x => if x ∈ U k then l k x else 0
  have hm : ∀ k, OpenSuperlevels (m k) := fun k B => by
    have : {x | B < m k x} = {x | x ∈ U k ∧ B < l k x} := by
      ext x
      by_cases hx : x ∈ U k <;> simp [m, hx]
    rw [this]; exact hL k B
  -- `S k` = points of `U k` with infinite lifetime, together with the exterior of `U k`.
  let S : ℕ → Set X := fun k => InfSet (m k) ∪ (closure (U k))ᶜ
  have hS : ∀ k, S k ∈ residual X := fun k => by
    refine mem_residual.2 ⟨S k, Subset.rfl,
      (isGδ_infSet (hm k)).union isClosed_closure.isOpen_compl.isGδ, ?_⟩
    refine dense_iff_inter_open.2 fun W hW hne => ?_
    by_cases hWU : (W ∩ U k).Nonempty
    · obtain ⟨x, ⟨hxW, hxU⟩, hxc⟩ :=
        (dense_continuousAt (hm k)).inter_open_nonempty _ (hW.inter (hU k)) hWU
      refine ⟨x, hxW, Or.inl ?_⟩
      have hmx : m k x = l k x := by simp [m, hxU]
      by_contra hne'
      have hfin : l k x ≠ ∞ := fun h => hne' (hmx.trans h)
      obtain ⟨c, hc0, hV⟩ := hJ k x hxU hfin
      have hlt : m k x < l k x + c := by
        rw [hmx]; exact ENNReal.lt_add_right hfin hc0.ne'
      obtain ⟨y, hy, hyU, hle⟩ := hV _ (hxc.eventually_lt_const hlt)
      have hmy : m k y = l k y := by simp [m, hyU]
      rw [mem_ofPred_eq, hmy] at hy
      exact absurd hle (not_le.2 hy)
    · obtain ⟨x, hx⟩ := hne
      refine ⟨x, hx, Or.inr fun hcl => hWU ?_⟩
      exact mem_closure_iff.1 hcl W hW hx
  refine mem_of_superset (countable_iInter_mem.2 hS) fun x hx => ?_
  rw [mem_iInter] at hx
  obtain ⟨k, hk⟩ := mem_iUnion.1 (hcov ▸ mem_univ x)
  rcases hx k with h | h
  · exact hG k x hk (by simpa [InfSet, m, hk] using h)
  · exact absurd (subset_closure hk) h

/-! ## Checks against vacuity -/

/-- Example 1 (both hypotheses hold, conclusion nontrivial). On the real line let `l 0 = 0`
and `l x = ∞` for `x ≠ 0`. Then (L) and (J) hold, and `{l = ∞}` is the set of nonzero reals,
which is a proper dense subset. -/
noncomputable def exL : ℝ → ℝ≥0∞ := fun x => if x = 0 then 0 else ∞

theorem exL_openSuperlevels : OpenSuperlevels exL := by
  intro B
  by_cases hB : B = ∞
  · simp [hB]
  · have : {x : ℝ | B < exL x} = {0}ᶜ := by
      ext x
      by_cases hx : x = 0
      · simp [exL, hx]
      · simp [exL, hx, lt_top_iff_ne_top, hB]
    rw [this]
    exact isOpen_compl_singleton

theorem exL_jump : Jump exL := by
  intro x hx
  have hx0 : x = 0 := by
    by_contra h
    exact hx (by simp [exL, h])
  subst hx0
  refine ⟨1, one_pos, fun U hU => ?_⟩
  obtain ⟨ε, hε, hεU⟩ := Metric.mem_nhds_iff.1 hU
  refine ⟨ε / 2, hεU (by
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_pos (half_pos hε)]; linarith), ?_⟩
  have : ε / 2 ≠ 0 := by positivity
  simp [exL, this]

/-- In Example 1 the main theorem applies and the conclusion is not trivial: the origin is
not in `{l = ∞}`. -/
theorem exL_residual_and_proper : InfSet exL ∈ residual ℝ ∧ (0 : ℝ) ∉ InfSet exL :=
  ⟨residual_of_jump exL_openSuperlevels exL_jump, by simp [InfSet, exL]⟩

/-- Example 2 ((J) is not automatic). The constant function `0` satisfies (L), but (J) fails
and `{l = ∞}` is empty. So (J) is a real hypothesis. -/
theorem const_zero_not_jump : OpenSuperlevels (fun _ : ℝ => (0 : ℝ≥0∞)) ∧
    ¬ Jump (fun _ : ℝ => (0 : ℝ≥0∞)) ∧ InfSet (fun _ : ℝ => (0 : ℝ≥0∞)) = ∅ := by
  refine ⟨fun B => by simp, fun hJ => ?_, by simp [InfSet]⟩
  obtain ⟨c, hc, h⟩ := hJ 0 (by simp)
  obtain ⟨y, -, hy⟩ := h univ univ_mem
  simp at hy
  exact hc.ne' hy

end Reduction
