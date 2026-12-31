import Mathlib.Dynamics.OmegaLimit
import Mathlib.Topology.MetricSpace.Thickening
import Mathlib.Topology.UniformSpace.HeineCantor
import Mathlib.Topology.Metrizable.Basic

/-!
# Chains, chain components, and trapping sets of one continuous map

`K` is a compact metric space, `S : K → K` is continuous. In the application `K` is the space `X̂`
of rescaled towers and `S` is the shift (`feedback/REVIEW_TOWERS.md` 2.4 (iv)).
This file proves the facts on attractors that `REVIEW_TOWERS.md` 2.5 lists. An attractor is
represented by a *trapping set*: an open `U` with `S (closure U) ⊆ U`.
No hypothesis of this file is about gravity.
-/

open Set Filter Topology Relation

namespace Towers

variable {K : Type*} [PseudoMetricSpace K] {S : K → K}

/-- The limit set of the orbit of `y`: all cluster points of `y, S y, S² y, …`. -/
def limitSet (S : K → K) (y : K) : Set K := {z | MapClusterPt z atTop fun n : ℕ => S^[n] y}

/-- `limitSet` is the omega-limit set of Mathlib. -/
theorem limitSet_eq_omegaLimit (y : K) :
    limitSet S y = omegaLimit atTop (fun n : ℕ => S^[n]) {y} := by
  ext z; exact (mem_omegaLimit_singleton_iff_mapClusterPt _ _ _ _).symm

/-- There is an `ε`-chain of length at least one from `a` to `b`. -/
def Reach (S : K → K) (ε : ℝ) : K → K → Prop := TransGen fun a b => dist (S a) b < ε

/-- `z` is chain recurrent. -/
def ChainRec (S : K → K) (z : K) : Prop := ∀ ε > 0, Reach S ε z z

/-- The chain component that contains the limit set of `y` (`C(𝒯) ⊃ ω(𝒯)` in the reports). -/
def chainComp (S : K → K) (y : K) : Set K :=
  {z | ∀ w ∈ limitSet S y, ∀ ε > 0, Reach S ε w z ∧ Reach S ε z w}

/-- A trapping set: open, and the closure is mapped into the set. -/
def Trapping (S : K → K) (U : Set K) : Prop := IsOpen U ∧ MapsTo S (closure U) U

/-- The basin of `U`: the orbits that enter `U`. -/
def basin (S : K → K) (U : Set K) : Set K := {y | ∃ n, S^[n] y ∈ U}

lemma isOpen_basin (hS : Continuous S) {U : Set K} (hU : IsOpen U) : IsOpen (basin S U) := by
  simp only [basin, ofPred_exists]
  exact isOpen_iUnion fun n => hU.preimage (hS.iterate n)

lemma mem_limitSet {y z : K} :
    z ∈ limitSet S y ↔ ∀ V ∈ 𝓝 z, ∃ᶠ n in atTop, S^[n] y ∈ V := mapClusterPt_iff_frequently

lemma limitSet_nonempty [CompactSpace K] (y : K) : (limitSet S y).Nonempty :=
  exists_clusterPt_of_compactSpace _

/-! ### Changing the end points of a chain -/

lemma Reach.end_mono {ε δ : ℝ} {a b b' : K} (h : Reach S ε a b) (hb : dist b b' < δ) (hδ : 0 < δ) :
    Reach S (ε + δ) a b' := by
  have mono : ∀ c d : K, dist (S c) d < ε → dist (S c) d < ε + δ := fun _ _ h => by linarith
  cases h with
  | single h => exact .single ((dist_triangle _ _ _).trans_lt (add_lt_add h hb))
  | tail h h' =>
    exact (TransGen.mono mono _ _ h).tail ((dist_triangle _ _ _).trans_lt (add_lt_add h' hb))

lemma Reach.start_mono {ε δ : ℝ} {a a' b : K} (h : Reach S ε a b) (ha : dist (S a') (S a) < δ)
    (hδ : 0 < δ) : Reach S (ε + δ) a' b := by
  have mono : ∀ c d : K, dist (S c) d < ε → dist (S c) d < ε + δ := fun _ _ h => by linarith
  have key : ∀ c, dist (S a) c < ε → dist (S a') c < ε + δ := fun c hc => by
    linarith [dist_triangle (S a') (S a) c]
  rcases TransGen.head'_iff.1 h with ⟨c, hc, hcb⟩
  exact TransGen.head' (key c hc) (ReflTransGen.mono mono _ _ hcb)

/-- The orbit is an exact chain. -/
lemma reach_iterate {ε : ℝ} (hε : 0 < ε) (y : K) {n m : ℕ} (h : n < m) :
    Reach S ε (S^[n] y) (S^[m] y) := by
  induction m, h using Nat.le_induction with
  | base => exact .single (by simpa [Function.iterate_succ_apply'] using hε)
  | succ m _ ih => exact ih.tail (by simpa [Function.iterate_succ_apply'] using hε)

/-- Two points of one limit set are joined by chains of every size. -/
lemma reach_of_mem_limitSet (hS : Continuous S) {y w z : K} (hw : w ∈ limitSet S y)
    (hz : z ∈ limitSet S y) {ε : ℝ} (hε : 0 < ε) : Reach S ε w z := by
  have h3 : 0 < ε / 3 := by positivity
  obtain ⟨n, hn⟩ := (mem_limitSet.1 hw _
    (hS.continuousAt.preimage_mem_nhds (Metric.ball_mem_nhds _ h3))).exists
  obtain ⟨m, hm, hnm⟩ := ((mem_limitSet.1 hz _ (Metric.ball_mem_nhds _ h3)).and_eventually
    (eventually_gt_atTop n)).exists
  have : Reach S (ε / 3 + ε / 3 + ε / 3) w z := ((reach_iterate h3 y hnm).end_mono hm h3).start_mono
    (by rw [dist_comm]; exact hn) h3
  rwa [add_thirds] at this

lemma limitSet_subset_chainComp (hS : Continuous S) (y : K) : limitSet S y ⊆ chainComp S y :=
  fun _ hz _ hw _ hε => ⟨reach_of_mem_limitSet hS hw hz hε, reach_of_mem_limitSet hS hz hw hε⟩

lemma chainRec_of_mem_limitSet (hS : Continuous S) {y z : K} (hz : z ∈ limitSet S y) :
    ChainRec S z := fun _ hε => reach_of_mem_limitSet hS hz hz hε

lemma isClosed_chainRec (hS : Continuous S) : IsClosed {z | ChainRec S z} := by
  refine isClosed_of_closure_subset fun z hz ε hε => ?_
  have h3 : 0 < ε / 3 := by positivity
  obtain ⟨x, ⟨h1, h2⟩, hx⟩ := mem_closure_iff_nhds.1 hz _ (inter_mem (Metric.ball_mem_nhds z h3)
    (hS.continuousAt.preimage_mem_nhds (Metric.ball_mem_nhds (S z) h3)))
  have : Reach S (ε / 3 + ε / 3 + ε / 3) z z := ((hx _ h3).end_mono (Metric.mem_ball.1 h1) h3).start_mono
    (by rw [dist_comm]; exact h2) h3
  rwa [add_thirds] at this

lemma isOpen_reach {ε : ℝ} (y : K) : IsOpen {z | Reach S ε y z} := by
  refine isOpen_iff_mem_nhds.2 fun z hz => ?_
  rcases TransGen.tail'_iff.1 hz with ⟨c, hc, hcz⟩
  filter_upwards [(isOpen_lt (continuous_const.dist continuous_id) continuous_const).mem_nhds hcz]
    with x hx
  exact TransGen.tail' hc hx

/-- `S (closure N_ε(y)) ⊆ N_ε(y)` (`REVIEW_TOWERS.md` 2.5, first fact). -/
lemma mapsTo_closure_reach (hS : Continuous S) {ε : ℝ} (hε : 0 < ε) (y : K) :
    MapsTo S (closure {z | Reach S ε y z}) {z | Reach S ε y z} := by
  intro z hz
  obtain ⟨x, hx, hr⟩ := mem_closure_iff_nhds.1 hz _
    (hS.continuousAt.preimage_mem_nhds (Metric.ball_mem_nhds (S z) hε))
  exact TransGen.tail hr hx

section Compact
variable [CompactSpace K]

/-- If `z` is chain recurrent, chains from `y` to `z` can start one step later. -/
lemma reach_succ (hS : Continuous S) {y z : K} (hz : ChainRec S z)
    (h : ∀ ε > 0, Reach S ε y z) : ∀ ε > 0, Reach S ε (S y) z := by
  intro ε hε
  have h2 : 0 < ε / 2 := by positivity
  obtain ⟨δ, hδ, hu⟩ := Metric.uniformContinuous_iff.1
    (CompactSpace.uniformContinuous_of_continuous hS) _ h2
  obtain ⟨a, ha, haz⟩ := TransGen.head'_iff.1 (h (min δ (ε / 2)) (by positivity))
  have : Reach S (ε / 2) a z := TransGen.mono (fun _ _ h => h.trans_le (min_le_right _ _)) _ _
      (TransGen.trans_right haz (hz (min δ (ε / 2)) (by positivity)))
  simpa using this.start_mono (hu (ha.trans_le (min_le_left _ _))) h2

lemma reach_iterate_left (hS : Continuous S) {z : K} (hz : ChainRec S z) (n : ℕ) :
    ∀ ε > 0, Reach S ε (S^[n] z) z := by
  induction n with
  | zero => exact hz
  | succ n ih => rw [Function.iterate_succ_apply']; exact reach_succ hS hz ih

/-- Small chains do not leave a trapping set. -/
lemma Trapping.exists_eps (hS : Continuous S) {U : Set K} (hU : Trapping S U) :
    ∃ ε > 0, ∀ a ∈ U, ∀ b, Reach S ε a b → b ∈ U := by
  obtain ⟨ε, hε, h⟩ := (isClosed_closure.isCompact.image hS).exists_thickening_subset_open hU.1
    hU.2.image_subset
  refine ⟨ε, hε, fun a ha b hb => ?_⟩
  have step : ∀ c ∈ U, ∀ d, dist (S c) d < ε → d ∈ U := fun c hc d hd =>
    h (Metric.mem_thickening_iff.2 ⟨S c, mem_image_of_mem _ (subset_closure hc), by rwa [dist_comm]⟩)
  induction hb with
  | single h => exact step a ha _ h
  | tail _ h ih => exact step _ ih _ h

/-- A chain recurrent point of the basin is in the trapping set (`REVIEW_TOWERS.md` 2.5: "if `z` is
chain recurrent and `z ∈ W(A)`, then `z ∈ A`"). -/
lemma Trapping.mem_of_basin (hS : Continuous S) {U : Set K} (hU : Trapping S U) {z : K}
    (hz : ChainRec S z) (hb : z ∈ basin S U) : z ∈ U := by
  obtain ⟨n, hn⟩ := hb
  obtain ⟨ε, hε, h⟩ := hU.exists_eps hS
  exact h _ hn _ (reach_iterate_left hS hz n ε hε)

/-- On the chain recurrent set a trapping set is relatively closed. -/
lemma Trapping.mem_of_closure (hS : Continuous S) {U : Set K} (hU : Trapping S U) {z : K}
    (hz : ChainRec S z) (hc : z ∈ closure U) : z ∈ U :=
  hU.mem_of_basin hS hz ⟨1, hU.2 hc⟩

omit [CompactSpace K] in
lemma Trapping.iterate {U : Set K} (hU : Trapping S U) {y : K} {n m : ℕ} (hnm : n ≤ m)
    (h : S^[n] y ∈ U) : S^[m] y ∈ U := by
  induction m, hnm using Nat.le_induction with
  | base => exact h
  | succ m _ ih => rw [Function.iterate_succ_apply']; exact hU.2 (subset_closure ih)

omit [CompactSpace K] in
/-- The limit set of an orbit of the basin is in the closure. -/
lemma Trapping.limitSet_subset {U : Set K} (hU : Trapping S U) {y : K} (h : y ∈ basin S U) :
    limitSet S y ⊆ closure U := by
  obtain ⟨n, hn⟩ := h
  intro z hz
  refine mem_closure_iff_nhds.2 fun V hV => ?_
  obtain ⟨m, hm, hnm⟩ := ((mem_limitSet.1 hz V hV).and_eventually (eventually_ge_atTop n)).exists
  exact ⟨_, hm, hU.iterate hnm hn⟩

omit [CompactSpace K] in
lemma mem_basin_of_limitSet {U : Set K} (hU : IsOpen U) {y w : K} (hw : w ∈ limitSet S y)
    (h : w ∈ U) : y ∈ basin S U := (mem_limitSet.1 hw U (hU.mem_nhds h)).exists

end Compact

/-! ### Countably many trapping sets separate the chain components -/

/-- Finite unions of a countable basis. -/
def cell [SecondCountableTopology K] (s : Finset (TopologicalSpace.countableBasis K)) : Set K :=
  ⋃ b ∈ s, (b : Set K)

lemma isOpen_cell [SecondCountableTopology K] (s : Finset (TopologicalSpace.countableBasis K)) :
    IsOpen (cell s) :=
  isOpen_biUnion fun b _ => TopologicalSpace.isOpen_of_mem_countableBasis b.2

lemma exists_cell [SecondCountableTopology K] {C N : Set K} (hC : IsCompact C) (hN : IsOpen N)
    (h : C ⊆ N) : ∃ s : Finset (TopologicalSpace.countableBasis K), C ⊆ cell s ∧ cell s ⊆ N := by
  classical
  let I := {b : TopologicalSpace.countableBasis K // (b : Set K) ⊆ N}
  obtain ⟨t, ht⟩ := hC.elim_finite_subcover (fun b : I => ((b : TopologicalSpace.countableBasis K) :
    Set K)) (fun b => TopologicalSpace.isOpen_of_mem_countableBasis b.1.2) fun x hx => by
      obtain ⟨b, hb, hxb, hbN⟩ := (TopologicalSpace.isBasis_countableBasis K).exists_subset_of_mem_open
        (h hx) hN
      exact mem_iUnion.2 ⟨⟨⟨b, hb⟩, hbN⟩, hxb⟩
  refine ⟨t.image Subtype.val, fun x hx => ?_, fun x hx => ?_⟩
  · obtain ⟨b, hb, hxb⟩ := mem_iUnion₂.1 (ht hx)
    exact mem_iUnion₂.2 ⟨b.1, Finset.mem_image_of_mem _ hb, hxb⟩
  · obtain ⟨b, hb, hxb⟩ := mem_iUnion₂.1 hx
    obtain ⟨c, _, rfl⟩ := Finset.mem_image.1 hb
    exact c.2 hxb

variable [CompactSpace K]

/-- A trapping cell between `S (closure N_ε(y))` and `N_ε(y)`. -/
lemma exists_trapping (hS : Continuous S) {ε : ℝ} (hε : 0 < ε) (y : K) :
    ∃ s : Finset (TopologicalSpace.countableBasis K), Trapping S (cell s) ∧
      cell s ⊆ {z | Reach S ε y z} ∧ y ∈ basin S (cell s) := by
  have hm := mapsTo_closure_reach hS hε y
  obtain ⟨s, h1, h2⟩ := exists_cell (isClosed_closure.isCompact.image hS) (isOpen_reach (ε := ε) y)
    hm.image_subset
  have key : MapsTo S (closure (cell s)) (cell s) := fun x hx =>
    h1 (mem_image_of_mem _ (closure_mono h2 hx))
  have hy : S y ∈ {z | Reach S ε y z} := .single (by simpa using hε)
  exact ⟨s, ⟨isOpen_cell s, key⟩, h2, 2, h1 ⟨S y, subset_closure hy, rfl⟩⟩

/-- **Finitely many trapping cells confine the limit set** (`COMBINE.md` 3.2, step 3). For each
neighborhood `V` of the chain component of the orbit of `y` there are finite sets `F₊`, `F₋` of
trapping cells such that `y` is in every basin of `F₊` and in no basin of `F₋`, and every orbit with
the same two properties has its limit set in `V`. -/
theorem exists_finite_code (hS : Continuous S) (y : K) {V : Set K} (hV : V ∈ 𝓝ˢ (chainComp S y)) :
    ∃ P N : Finset (Finset (TopologicalSpace.countableBasis K)),
      (∀ s ∈ P, y ∈ basin S (cell s)) ∧ (∀ s ∈ N, y ∉ basin S (cell s)) ∧
      ∀ y', (∀ s ∈ P, y' ∈ basin S (cell s)) → (∀ s ∈ N, y' ∉ basin S (cell s)) →
        limitSet S y' ⊆ V := by
  classical
  obtain ⟨V', hV'o, hCV', hV'V⟩ := mem_nhdsSet_iff_exists.1 hV
  obtain ⟨w, hw⟩ := limitSet_nonempty (S := S) y
  have hwr := chainRec_of_mem_limitSet hS hw
  let T := {s : Finset (TopologicalSpace.countableBasis K) // Trapping S (cell s)}
  let O : T → Set K := fun s => if w ∈ cell s.1 then (closure (cell s.1))ᶜ else cell s.1
  have hO : ∀ s, IsOpen (O s) := fun s => by
    dsimp only [O]; split_ifs
    · exact isClosed_closure.isOpen_compl
    · exact isOpen_cell _
  have hcov : {z | ChainRec S z} \ V' ⊆ ⋃ s, O s := by
    rintro z ⟨hz, hzV⟩
    have hz' : z ∉ chainComp S y := fun h => hzV (hCV' h)
    have : ∃ ε > 0, ¬ Reach S ε w z ∨ ¬ Reach S ε z w := by
      by_contra hcon
      push Not at hcon
      refine hz' fun w' hw' ε hε => ?_
      exact ⟨(reach_of_mem_limitSet hS hw' hw hε).trans (hcon ε hε).1,
        (hcon ε hε).2.trans (reach_of_mem_limitSet hS hw hw' hε)⟩
    obtain ⟨ε, hε, h | h⟩ := this
    · obtain ⟨s, hs, hsub, hb⟩ := exists_trapping hS hε w
      refine mem_iUnion.2 ⟨⟨s, hs⟩, ?_⟩
      have : w ∈ cell s := hs.mem_of_basin hS hwr hb
      simp only [O, this, ite_true]
      exact fun hc => h (hsub (hs.mem_of_closure hS hz hc))
    · obtain ⟨s, hs, hsub, hb⟩ := exists_trapping hS hε z
      refine mem_iUnion.2 ⟨⟨s, hs⟩, ?_⟩
      have : w ∉ cell s := fun hc => h (hsub hc)
      simp only [O, this, ite_false]
      exact hs.mem_of_basin hS hz hb
  obtain ⟨t, ht⟩ := ((isClosed_chainRec hS).sdiff hV'o).isCompact.elim_finite_subcover O hO hcov
  refine ⟨(t.filter fun s => w ∈ cell s.1).image Subtype.val,
    (t.filter fun s => w ∉ cell s.1).image Subtype.val, ?_, ?_, ?_⟩
  · intro s hs
    simp only [Finset.mem_image, Finset.mem_filter] at hs
    obtain ⟨s, ⟨_, h⟩, rfl⟩ := hs
    exact mem_basin_of_limitSet (isOpen_cell _) hw h
  · intro s hs hy
    simp only [Finset.mem_image, Finset.mem_filter] at hs
    obtain ⟨s, ⟨_, h⟩, rfl⟩ := hs
    exact h (s.2.mem_of_closure hS hwr (s.2.limitSet_subset hy hw))
  · intro y' hP hN z hz
    by_contra hzV
    have hzr := chainRec_of_mem_limitSet hS hz
    obtain ⟨s, hst, hzs⟩ := mem_iUnion₂.1 (ht ⟨hzr, fun h => hzV (hV'V h)⟩)
    by_cases h : w ∈ cell s.1
    · simp only [O, h, ite_true] at hzs
      exact hzs (s.2.limitSet_subset (hP _ (Finset.mem_image_of_mem _
        (Finset.mem_filter.2 ⟨hst, h⟩))) hz)
    · simp only [O, h, ite_false] at hzs
      exact hN _ (Finset.mem_image_of_mem _ (Finset.mem_filter.2 ⟨hst, h⟩))
        (mem_basin_of_limitSet (isOpen_cell _) hz hzs)

end Towers
