import Mathlib.Topology.Baire.Lemmas
import Mathlib.Topology.Semicontinuity.Basic
import Mathlib.Analysis.SpecificLimits.Basic

/-!
# Baire-category parts of the restricted form of strong censorship

Abstract parts of `feedback/RESTRICTED_SCC.md`, Theorem 2, and of `feedback/RESTRICTED_SCC_2.md`,
Corollary 2′, Theorem 2 (d′), and Theorem C.
-/

open Set Filter Topology
open scoped ENNReal

namespace Phases

variable {X : Type*} [TopologicalSpace X]

/-! ### The countable intersection -/

/-- If each `O L Λ` is open and dense, and `P` holds on the intersection, then `P` holds on a residual
set, and this set is dense in a Baire space. -/
theorem residual_of_open_dense [BaireSpace X] {O : ℕ → ℕ → Set X} (ho : ∀ L Λ, IsOpen (O L Λ))
    (hd : ∀ L Λ, Dense (O L Λ)) {P : X → Prop} (hP : ∀ x ∈ ⋂ L, ⋂ Λ, O L Λ, P x) :
    {x | P x} ∈ residual X ∧ Dense {x | P x} := by
  have h : {x | P x} ∈ residual X := mem_of_superset
    (countable_iInter_mem.2 fun L => countable_iInter_mem.2 fun Λ =>
      residual_of_dense_open (ho L Λ) (hd L Λ)) hP
  exact ⟨h, dense_of_mem_residual h⟩

/-- The intersection is dense if and only if each `O L Λ` is dense. -/
theorem dense_iInter_iff [BaireSpace X] {O : ℕ → ℕ → Set X} (ho : ∀ L Λ, IsOpen (O L Λ)) :
    Dense (⋂ L, ⋂ Λ, O L Λ) ↔ ∀ L Λ, Dense (O L Λ) :=
  ⟨fun h L Λ => h.mono ((iInter_subset _ L).trans (iInter_subset _ Λ)),
    fun h => (residual_of_open_dense ho h (P := (· ∈ ⋂ L, ⋂ Λ, O L Λ)) fun _ hx => hx).2⟩

/-- Kuratowski–Ulam for a dense open set: for a residual set of `x` the section is open and dense. -/
theorem residual_section {Y : Type*} [TopologicalSpace Y] [SecondCountableTopology Y]
    {A : Set (X × Y)} (ho : IsOpen A) (hd : Dense A) :
    ∀ᶠ x in residual X, IsOpen {y | (x, y) ∈ A} ∧ Dense {y | (x, y) ∈ A} := by
  have hb := TopologicalSpace.isBasis_countableBasis Y
  have key : ∀ W ∈ TopologicalSpace.countableBasis Y, ∀ᶠ x in residual X, ∃ y ∈ W, (x, y) ∈ A := by
    intro W hW
    have hWo := hb.isOpen hW
    have hset : {x | ∃ y ∈ W, (x, y) ∈ A} = Prod.fst '' (A ∩ univ ×ˢ W) := by
      ext x; constructor
      · rintro ⟨y, hy, hA⟩; exact ⟨(x, y), ⟨hA, mem_univ _, hy⟩, rfl⟩
      · rintro ⟨⟨x', y⟩, ⟨hA, -, hy⟩, rfl⟩; exact ⟨y, hy, hA⟩
    refine residual_of_dense_open (s := {x | ∃ y ∈ W, (x, y) ∈ A}) ?_ ?_
    · rw [hset]
      exact isOpenMap_fst _ (ho.inter (isOpen_univ.prod hWo))
    · rw [dense_iff_inter_open]
      rintro G hG ⟨x, hx⟩
      obtain ⟨y, hy⟩ := TopologicalSpace.nonempty_of_mem_countableBasis hW
      obtain ⟨⟨x', y'⟩, ⟨hx', hy'⟩, hA⟩ := hd.inter_open_nonempty _ (hG.prod hWo) ⟨(x, y), hx, hy⟩
      exact ⟨x', hx', y', hy', hA⟩
  have hall := (eventually_countable_ball (TopologicalSpace.countable_countableBasis Y)).2 key
  filter_upwards [hall] with x hx
  refine ⟨ho.preimage (by fun_prop), hb.dense_iff.2 fun W hW _ => ?_⟩
  obtain ⟨y, hy, hA⟩ := hx W hW
  exact ⟨y, hy, hA⟩

/-- Corollary 2′ in abstract form. `X` is the space of data and `Y` the space of lapses. If each `O L Λ`
is open and dense in the product, then for a residual set of data `x` the set of lapses for which `P x`
fails is meager. -/
theorem residual_lapse {Y : Type*} [TopologicalSpace Y] [SecondCountableTopology Y]
    {O : ℕ → ℕ → Set (X × Y)} (ho : ∀ L Λ, IsOpen (O L Λ)) (hd : ∀ L Λ, Dense (O L Λ))
    {P : X → Y → Prop} (hP : ∀ x y, (x, y) ∈ ⋂ L, ⋂ Λ, O L Λ → P x y) :
    ∀ᶠ x in residual X, IsMeagre {y | ¬ P x y} := by
  have h : ∀ᶠ x in residual X, ∀ L Λ, IsOpen {y | (x, y) ∈ O L Λ} ∧ Dense {y | (x, y) ∈ O L Λ} :=
    eventually_countable_forall.2 fun L => eventually_countable_forall.2 fun Λ =>
      residual_section (ho L Λ) (hd L Λ)
  filter_upwards [h] with x hx
  have h' : ∀ᶠ y in residual Y, ∀ L Λ, (x, y) ∈ O L Λ :=
    eventually_countable_forall.2 fun L => eventually_countable_forall.2 fun Λ =>
      residual_of_dense_open (hx L Λ).1 (hx L Λ).2
  refine mem_of_superset h' fun y hy => ?_
  simpa using hP x y (mem_iInter₂.2 hy)

/-- Theorem 2 (d′), first sentence: the set of data whose product with a compact set of lapses lies in
an open set is open. -/
theorem isOpen_forall_lapse {Y : Type*} [TopologicalSpace Y] {K : Set Y} (hK : IsCompact K)
    {A : Set (X × Y)} (ho : IsOpen A) : IsOpen {x | ∀ y ∈ K, (x, y) ∈ A} := by
  rw [isOpen_iff_mem_nhds]
  intro x hx
  obtain ⟨V, W, hV, -, hxV, hKW, hVW⟩ := generalized_tube_lemma (isCompact_singleton (x := x)) hK ho
    (by rintro ⟨a, y⟩ ⟨ha, hy⟩; obtain rfl : a = x := ha; exact hx y hy)
  exact mem_of_superset (hV.mem_nhds (hxV rfl)) fun a ha y hy => hVW ⟨ha, hKW hy⟩

/-- Theorem 2 (d′), second sentence: if these sets are dense for a sequence of compact sets that covers
all lapses, then for a residual set of data `P` holds for all lapses. -/
theorem residual_all_lapses {Y : Type*} [TopologicalSpace Y] {K : ℕ → Set Y}
    (hK : ∀ k, IsCompact (K k)) (hcov : ∀ y, ∃ k, y ∈ K k) {O : ℕ → ℕ → Set (X × Y)}
    (ho : ∀ L Λ, IsOpen (O L Λ)) (hd : ∀ k L Λ, Dense {x | ∀ y ∈ K k, (x, y) ∈ O L Λ})
    {P : X → Y → Prop} (hP : ∀ x y, (x, y) ∈ ⋂ L, ⋂ Λ, O L Λ → P x y) :
    ∀ᶠ x in residual X, ∀ y, P x y := by
  have h : ∀ᶠ x in residual X, ∀ k L Λ, ∀ y ∈ K k, (x, y) ∈ O L Λ :=
    eventually_countable_forall.2 fun k => eventually_countable_forall.2 fun L =>
      eventually_countable_forall.2 fun Λ =>
        residual_of_dense_open (isOpen_forall_lapse (hK k) (ho L Λ)) (hd k L Λ)
  filter_upwards [h] with x hx y
  obtain ⟨k, hk⟩ := hcov y
  exact hP x y (mem_iInter₂.2 fun L Λ => hx k L Λ y hk)

/-! ### Theorem C: density and decrease -/

/-- `F = inf_j Φ_j` is upper semicontinuous under the conclusion of the proof of Theorem A (a): if
`Φ_j(x) < ε`, some `Φ_j'` is `< ε` near `x`. The value `∞` is allowed, for example for pairs of a surface
and a datum that do not fit. -/
theorem upperSemicontinuous_iInf {J : Type*} {Φ : J → X → ℝ≥0∞}
    (h : ∀ j x ε, Φ j x < ε → ∃ j', ∀ᶠ y in 𝓝 x, Φ j' y < ε) :
    UpperSemicontinuous fun x => ⨅ j, Φ j x := by
  intro x ε hx
  obtain ⟨j, hj⟩ := iInf_lt_iff.1 hx
  obtain ⟨j', hj'⟩ := h j x ε hj
  exact hj'.mono fun y hy => (iInf_le _ j').trans_lt hy

/-- (Drop) at `x`: there are `x_n → x` with `lim inf F(x_n) < F(x)`. -/
def Drop (F : X → ℝ≥0∞) (x : X) : Prop :=
  ∃ u : ℕ → X, Tendsto u atTop (𝓝 x) ∧ liminf (fun n => F (u n)) atTop < F x

theorem Drop.frequently {F : X → ℝ≥0∞} {x : X} (h : Drop F x) :
    ∃ c < F x, ∃ᶠ y in 𝓝 x, F y < c := by
  obtain ⟨u, hu, hl⟩ := h
  obtain ⟨c, hlc, hc⟩ := exists_between hl
  refine ⟨c, hc, hu.frequently (p := fun y => F y < c) fun hev => hlc.not_ge ?_⟩
  exact le_liminf_of_le (by isBoundedDefault) (hev.mono fun n hn => not_lt.1 hn)

theorem drop_of_frequently [FirstCountableTopology X] {F : X → ℝ≥0∞} {x : X} {c : ℝ≥0∞}
    (hc : c < F x) (h : ∃ᶠ y in 𝓝 x, F y < c) : Drop F x := by
  obtain ⟨u, hu, hlt⟩ := exists_seq_forall_of_frequently h
  exact ⟨u, hu, (liminf_le_of_frequently_le'
    (Frequently.of_forall fun n => (hlt n).le)).trans_lt hc⟩

/-- Main step of Theorem C: if (Drop) holds at each point of `U` with `F n x ≠ 0`, for each `n`, then
all `F n` vanish on `U` up to a meager set. -/
theorem residual_zero_of_drop {F : ℕ → X → ℝ≥0∞} (hF : ∀ n, UpperSemicontinuous (F n)) {U : Set X}
    (h : ∀ n, ∀ x ∈ U, F n x ≠ 0 → Drop (F n) x) :
    ∀ᶠ x in residual X, x ∈ U → ∀ n, F n x = 0 := by
  have hopen : ∀ n (q : ℚ), IsOpen {x | F n x < ENNReal.ofReal q} := fun n q =>
    isOpen_iff_mem_nhds.2 fun x hx => hF n x _ hx
  have hres : ∀ᶠ x in residual X, ∀ n, ∀ q : ℚ, x ∉ frontier {x | F n x < ENNReal.ofReal q} :=
    eventually_countable_forall.2 fun n => eventually_countable_forall.2 fun q => by
      refine residual_of_dense_open (s := (frontier {x | F n x < ENNReal.ofReal q})ᶜ)
        isClosed_frontier.isOpen_compl ?_
      rw [← interior_eq_empty_iff_dense_compl, ← frontier_compl]
      exact interior_frontier (hopen n q).isClosed_compl
  filter_upwards [hres] with x hx hxU n
  by_contra hne
  obtain ⟨c, hc, hfreq⟩ := (h n x hxU hne).frequently
  obtain ⟨q, -, hcq, hqF⟩ := ENNReal.lt_iff_exists_rat_btwn.1 hc
  refine hx n q ?_
  rw [(hopen n q).frontier_eq]
  refine ⟨mem_closure_iff_frequently.2 (hfreq.mono fun y hy => hy.trans hcq), ?_⟩
  exact fun hlt => absurd hlt hqF.not_gt

/-- Theorem C: on an open set `U` of a first-countable Baire space, all sets `{F n < ε}` are dense in `U`
if and only if (Drop) holds at each point of `U` where `F n` is not zero. -/
theorem dense_iff_drop [BaireSpace X] [FirstCountableTopology X] {F : ℕ → X → ℝ≥0∞}
    (hF : ∀ n, UpperSemicontinuous (F n)) {U : Set X} (hU : IsOpen U) :
    (∀ n, ∀ ε > 0, U ⊆ closure (U ∩ {x | F n x < ε})) ↔
      ∀ n, ∀ x ∈ U, F n x ≠ 0 → Drop (F n) x := by
  constructor
  · intro h n x hxU hne
    obtain ⟨c, hc0, hc⟩ := exists_between (pos_iff_ne_zero.2 hne)
    exact drop_of_frequently hc ((mem_closure_iff_frequently.1 (h n c hc0 hxU)).mono fun y hy => hy.2)
  · intro h n ε hε x hxU
    rw [mem_closure_iff]
    intro W hW hxW
    obtain ⟨y, hy, hz⟩ := (dense_of_mem_residual (residual_zero_of_drop hF h)).inter_open_nonempty
      (W ∩ U) (hW.inter hU) ⟨x, hxW, hxU⟩
    exact ⟨y, hy.1, hy.2, by simpa [hz hy.2 n] using hε⟩

/-- Variant with one fixed fraction `θ`. It needs neither semicontinuity nor Baire's theorem. -/
theorem dense_iff_fraction {F : X → ℝ≥0∞} (hfin : ∀ x, F x ≠ ∞) {θ : ℝ≥0∞} (h0 : θ ≠ 0) (h1 : θ < 1)
    {U : Set X} (hU : IsOpen U) :
    (∀ ε > 0, U ⊆ closure (U ∩ {x | F x < ε})) ↔
      ∀ x ∈ U, F x ≠ 0 → ∃ᶠ y in 𝓝 x, F y ≤ θ * F x := by
  constructor
  · intro h x hxU hne
    exact (mem_closure_iff_frequently.1 (h (θ * F x) (pos_iff_ne_zero.2 (mul_ne_zero h0 hne)) hxU)).mono
      fun y hy => hy.2.le
  · intro h ε hε x hxU
    rw [mem_closure_iff]
    intro W hW hxW
    have iter : ∀ n : ℕ, ∃ y ∈ W ∩ U, F y ≤ θ ^ n * F x := by
      intro n
      induction n with
      | zero => exact ⟨x, ⟨hxW, hxU⟩, by simp⟩
      | succ n ih =>
        obtain ⟨y, hy, hyF⟩ := ih
        by_cases hz : F y = 0
        · exact ⟨y, hy, by simp [hz]⟩
        · obtain ⟨z, hz, hzW⟩ := ((h y hy.2 hz).and_eventually ((hW.inter hU).mem_nhds hy)).exists
          refine ⟨z, hzW, hz.trans ?_⟩
          calc θ * F y ≤ θ * (θ ^ n * F x) := by gcongr
            _ = θ ^ (n + 1) * F x := by ring
    have hlim : Tendsto (fun n : ℕ => θ ^ n * F x) atTop (𝓝 0) := by
      simpa using ENNReal.Tendsto.mul_const (ENNReal.tendsto_pow_atTop_nhds_zero_of_lt_one h1)
        (Or.inr (hfin x))
    obtain ⟨n, hn⟩ := (hlim.eventually (gt_mem_nhds hε)).exists
    obtain ⟨y, hy, hyF⟩ := iter n
    exact ⟨y, hy.1, hy.2, hyF.trans_lt hn⟩

end Phases
