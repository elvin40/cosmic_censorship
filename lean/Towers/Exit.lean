import Towers.Main

/-!
# M4′ in the signed form, and enclosures with a size and a quality number

Part 1: the stability theorem on closed graphs (`feedback/REVERSE_ORDER.md` Theorem 2, as signed in
`feedback/REVIEW_REVERSE.md` 2.2), the signed M4′ (3.3 there), and weak censorship from it.
Part 2: the setting in which an enclosure counts at scale `s` only if its quality number is below
`ν s` (`feedback/TOP_DOWN_4.md` Definitions 1, 2; `feedback/REVIEW_ENCLOSED.md`). The index set gets
one more countable factor `κ : ℕ`. No statement about the Einstein equations is proved here.
-/
open Set Filter Topology
namespace Towers

section Abstract
variable {X P K : Type*} [TopologicalSpace X] [PseudoMetricSpace P] [CompactSpace P]
  [PseudoMetricSpace K] {Γ : X → Set P}

/-- Generic stability of countably many closed conditions. No dynamics. -/
theorem stable_closed {J : Type*} [Countable J] (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1})
    {D : J → Set P} (hD : ∀ j, IsClosed (D j)) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ j, (∃ T ∈ Γ x, T ∈ D j) → ∀ᶠ y in 𝓝 x, ∃ T ∈ Γ y, T ∈ D j := by
  have hZ := fun j => isClosed_project hΓ (hD j)
  refine ⟨⋂ j, (frontier {x | ∃ T ∈ Γ x, T ∈ D j})ᶜ, countable_iInter_mem.2 fun j =>
    residual_of_dense_open isClosed_frontier.isOpen_compl
      (interior_eq_empty_iff_dense_compl.1 (interior_frontier (hZ j))), fun x hx j h => ?_⟩
  have : x ∈ interior {x | ∃ T ∈ Γ x, T ∈ D j} := by
    by_contra hn
    exact mem_iInter.1 hx j ⟨subset_closure h, hn⟩
  exact mem_interior_iff_mem_nhds.1 this

/-- REVERSE_ORDER Theorem 2 for any sequence of continuous maps. -/
theorem stable_tails [CompactSpace K] {f : ℕ → P → K} (hf : ∀ n, Continuous (f n))
    (hΓ : IsClosed {p : X × P | p.2 ∈ Γ p.1}) :
    ∃ G ∈ residual X, ∀ x ∈ G, ∀ T ∈ Γ x, ∀ V, IsOpen V → ∀ n₀,
      closure {z | ∃ n ≥ n₀, f n T = z} ⊆ V → ∀ B ∈ 𝓝 T,
      ∀ᶠ y in 𝓝 x, ∃ T' ∈ Γ y, T' ∈ B ∧ ∀ n ≥ n₀, f n T' ∈ V := by
  let D : ℕ × Finset (TopologicalSpace.countableBasis K) × TopologicalSpace.countableBasis P →
      Set P := fun c => closure (c.2.2 : Set P) ∩ {T | ∀ n ≥ c.1, f n T ∉ cell c.2.1}
  have hD : ∀ c, IsClosed (D c) := fun c => by
    refine isClosed_closure.inter ?_
    simp only [ofPred_forall]
    exact isClosed_iInter fun n => isClosed_iInter fun _ =>
      ((isOpen_cell _).preimage (hf n)).isClosed_compl
  obtain ⟨G, hG, h⟩ := stable_closed hΓ hD
  refine ⟨G, hG, fun x hx T hT V hV n₀ hC B hB => ?_⟩
  obtain ⟨s, h1, h2⟩ := exists_cell hV.isClosed_compl.isCompact
    (isClosed_closure (s := {z | ∃ n ≥ n₀, f n T = z})).isOpen_compl (compl_subset_compl.2 hC)
  obtain ⟨C, hCn, hCc, hCB⟩ := exists_mem_nhds_isClosed_subset hB
  obtain ⟨b, hb, hTb, hbC⟩ :=
    (TopologicalSpace.isBasis_countableBasis P).mem_nhds_iff.1 hCn
  filter_upwards [h x hx (n₀, s, ⟨b, hb⟩) ⟨T, hT, subset_closure hTb, fun n hn hc =>
    h2 hc (subset_closure ⟨n, hn, rfl⟩)⟩] with y ⟨T', hT', hb', hn'⟩
  refine ⟨T', hT', hCB (closure_minimal hbC hCc hb'), fun n hn => ?_⟩
  by_contra hv
  exact hn' n hn (h1 hv)

/-- If the orbit is in the open set `V ⊇ ω` from stage `n₀` on, so is the closure of that tail. -/
lemma closure_tail_subset {S : K → K} {y : K} {V : Set K} (hV : IsOpen V)
    (hω : limitSet S y ⊆ V) {n₀ : ℕ} (h : ∀ n ≥ n₀, S^[n] y ∈ V) :
    closure {z | ∃ n ≥ n₀, S^[n] y = z} ⊆ V := by
  intro z hz
  by_contra hzV
  have hz' : z ∉ limitSet S y := fun hc => hzV (hω hc)
  rw [mem_limitSet] at hz'
  push Not at hz'
  obtain ⟨W, hW, hf⟩ := hz'
  obtain ⟨N, hN⟩ := eventually_atTop.1 hf
  have hF : ∀ n ∈ Finset.Ico n₀ N, ∃ U ∈ 𝓝 z, S^[n] y ∉ U := fun n hn => by
    obtain ⟨C, hC, hCc, hCV⟩ := exists_mem_nhds_isClosed_subset
      (hV.mem_nhds (h n (Finset.mem_Ico.1 hn).1))
    exact ⟨Cᶜ, hCc.isOpen_compl.mem_nhds fun hc => hzV (hCV hc), fun hc => hc (mem_of_mem_nhds hC)⟩
  choose! U hU hUn using hF
  obtain ⟨_, ⟨hw, hu⟩, n, hn, rfl⟩ := mem_closure_iff_nhds.1 hz _
    (inter_mem hW ((Finset.iInter_mem_sets _).2 hU))
  by_cases hnN : N ≤ n
  · exact hN n hnN hw
  · have hm := Finset.mem_Ico.2 ⟨hn, not_le.1 hnN⟩
    exact hUn n hm (mem_iInter₂.1 hu n hm)
end Abstract

namespace TowerSetting
variable {X : Type*} [TopologicalSpace X] {ι : Type*} {K P : ι → Type*}
  [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)] (A : TowerSetting X K P)

/-- Towers `T` of `x` whose end meets no enclosure of diameter `< 1/(m+1)` after the point `q_l`. -/
def unenc (i : ι) (l m : ℕ) (x : X) : Set (P i) := {T | ∃ E : A.End x, A.IsTower i E T ∧
  ∀ Ω : A.Encl x, A.diam Ω < 1 / ((m : ℝ) + 1) → ¬ (A.region Ω ∩ A.pts E ∩ A.fut (A.base i x T l)).Nonempty}

/-- M4′ as signed: ONE tower; each nearby tower leaves `V` once after `n₀`, OR its end is enclosed. -/
def M4Exit (R : Set X) : Prop := ∀ x ∈ R, x ∈ A.badTower →
  ∃ i l m, ∃ T ∈ A.unenc i l m x, ∃ V, IsOpen V ∧ limitSet (A.S i) (A.π i T) ⊆ V ∧
    ∃ n₀, (∀ n ≥ n₀, (A.S i)^[n] (A.π i T) ∈ V) ∧ ∃ B ∈ 𝓝 T, ∃ᶠ y in 𝓝 x,
      ∀ T' ∈ A.unenc i l m y, T' ∈ B → ∃ n ≥ n₀, (A.S i)^[n] (A.π i T') ∉ V

/-- M4′ of REVERSE_ORDER 3.2 for the data in `R`. -/
def M4Prime (R : Set X) : Prop := ∀ i, ∀ x ∈ R, ∀ (E : A.End x) (T : P i), A.IsTower i E T →
  A.IntStart i x T → ¬ A.Enclosed E → Disjoint (limitSet (A.S i) (A.π i T)) (A.Hid i) →
  ∃ V, IsOpen V ∧ limitSet (A.S i) (A.π i T) ⊆ V ∧ ∃ n₀, (∀ n ≥ n₀, (A.S i)^[n] (A.π i T) ∈ V) ∧
    ∃ B ∈ 𝓝 T, ∃ᶠ y in 𝓝 x, ∀ T' ∈ A.towers i y, T' ∈ B → ∃ n ≥ n₀, (A.S i)^[n] (A.π i T') ∉ V

/-- An unenclosed end with a tower has an unenclosed base point with a number. -/
lemma exists_unenc (htr : ∀ {x} {a b : A.Pt x}, a ∈ A.fut b → A.fut a ⊆ A.fut b)
    {i x} {E : A.End x} {T} (hT : A.IsTower i E T) (hE : ¬ A.Enclosed E) :
    ∃ l m, T ∈ A.unenc i l m x := by
  unfold Enclosed at hE
  push Not at hE
  obtain ⟨q, hq, ε, hε, h⟩ := hE
  obtain ⟨l, hl⟩ := (A.base_cofinal hT q hq).exists
  obtain ⟨m, hm⟩ := exists_nat_one_div_lt hε
  refine ⟨l, m, E, hT, fun Ω hΩ hne => ?_⟩
  have := h Ω (hΩ.trans hm)
  exact (hne.mono (inter_subset_inter_right _ (htr hl.2))).ne_empty this

/-- M4 ⇒ M4′ at the same data. -/
theorem M4.prime [∀ i, CompactSpace (K i)] {R : Set X} (h4 : A.M4 R) : A.M4Prime R := by
  intro i x hx E T hT hs hE hd
  obtain ⟨V₁, hV₁, B, hB, hf⟩ := h4 i x hx E T hT hs hE hd
  have hc : IsCompact (limitSet (A.S i) (A.π i T)) := by
    rw [limitSet_eq_omegaLimit]; exact (isClosed_omegaLimit _ _ _).isCompact
  obtain ⟨U, hUo, hCU, hUV⟩ := mem_nhdsSet_iff_exists.1 hV₁
  obtain ⟨V, hVo, h1, h2⟩ := hc.exists_isOpen_closure_subset
    (hUo.mem_nhdsSet.2 ((limitSet_subset_chainComp (A.continuous_S i) _).trans hCU))
  have hev : ∀ᶠ n in atTop, (A.S i)^[n] (A.π i T) ∈ V := by
    obtain ⟨_, _, h⟩ := eventually_hidden (S := A.S i) (H := fun _ : ℕ => V) (fun _ => hVo)
      monotone_const (y := A.π i T) (h1.trans (subset_iUnion (fun _ : ℕ => V) 0))
    exact h
  obtain ⟨n₀, hn₀⟩ := eventually_atTop.1 hev
  refine ⟨V, hVo, h1, n₀, hn₀, B, hB, hf.mono fun y hy T' hT' hB' => ?_⟩
  by_contra hcon
  push Not at hcon
  refine hy ⟨T', hT', hB', fun z hz => hUV (h2 (mem_closure_iff_nhds.2 fun W hW => ?_))⟩
  obtain ⟨n, hnW, hn⟩ := ((mem_limitSet.1 hz W hW).and_eventually (eventually_ge_atTop n₀)).exists
  exact ⟨_, hnW, hcon n hn⟩

/-- M4′ ⇒ the signed form. -/
theorem M4Prime.exit (htr : ∀ {x} {a b : A.Pt x}, a ∈ A.fut b → A.fut a ⊆ A.fut b)
    {R : Set X} (h4 : A.M4Prime R) : A.M4Exit R := by
  rintro x hx ⟨E, hE, hp⟩
  obtain ⟨i, T, hT, hs⟩ := A.tower_of_pre E hp
  have hdis : Disjoint (limitSet (A.S i) (A.π i T)) (A.Hid i) := by
    by_contra h
    exact hE (A.enclosed_of_hidden hT (not_disjoint_iff_nonempty_inter.1 h))
  obtain ⟨l, m, hu⟩ := A.exists_unenc htr hT hE
  obtain ⟨V, hV, hω, n₀, hn, B, hB, hf⟩ := h4 i x hx E T hT hs hE hdis
  exact ⟨i, l, m, T, hu, V, hV, hω, n₀, hn, B, hB,
    hf.mono fun y hy T' ⟨E', h', _⟩ => hy T' ⟨E', h'⟩⟩

variable [Countable ι] [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)]

/-- Category step with the signed form. New input `hU`: "unenclosed with numbers `l, m`" is closed. -/
theorem badTower_meagre_of_exit
    (hU : ∀ i l m, IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1})
    {R : Set X} (hR : R ∈ residual X) (h4 : A.M4Exit R) : IsMeagre A.badTower := by
  choose G hG hst using fun c : ι × ℕ × ℕ => stable_tails
    (f := fun n T => (A.S c.1)^[n] (A.π c.1 T))
    (fun n => ((A.continuous_S c.1).iterate n).comp (A.continuous_π c.1)) (hU c.1 c.2.1 c.2.2)
  refine mem_of_superset (inter_mem hR (countable_iInter_mem.2 hG)) ?_
  rintro x ⟨hxR, hxG⟩ hb
  obtain ⟨i, l, m, T, hT, V, hV, hω, n₀, hn, B, hB, hf⟩ := h4 x hxR hb
  refine hf ((hst (i, l, m) x (mem_iInter.1 hxG _) T hT V hV n₀
    (closure_tail_subset hV hω hn) B hB).mono fun y hy hall => ?_)
  obtain ⟨T', hT', hB', hs⟩ := hy
  obtain ⟨n, hn, hne⟩ := hall T' hT' hB'
  exact hne (hs n hn)

/-- At a residual set of data the signed form says exactly `L_t`, as M4 does. -/
theorem exists_exit_iff (hU : ∀ i l m, IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1}) :
    (∃ R ∈ residual X, A.M4Exit R) ↔ ∃ R ∈ residual X, A.M4 R :=
  ⟨fun ⟨_, hR, h⟩ => A.exists_M4_iff.2 (A.badTower_meagre_of_exit hU hR h),
    fun h => ⟨A.badTowerᶜ, A.exists_M4_iff.1 h, fun _ hx hb => absurd hb hx⟩⟩
omit [Countable ι] [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)] in
/-- `E_t` is the union of the projections of the closed graphs. New geometric input: `q_l ∈ P`. -/
theorem badTower_eq (htr : ∀ {x} {a b : A.Pt x}, a ∈ A.fut b → A.fut a ⊆ A.fut b)
    (hb : ∀ {i x} {E : A.End x} {T}, A.IsTower i E T → ∀ l, A.base i x T l ∈ A.pts E) :
    A.badTower = ⋃ c : ι × ℕ × ℕ, {x | ∃ T ∈ A.unenc c.1 c.2.1 c.2.2 x, T ∈ (univ : Set (P c.1))} := by
  ext x
  simp only [mem_iUnion, mem_ofPred_eq, mem_univ, and_true, Prod.exists]
  constructor
  · rintro ⟨E, hE, hp⟩
    obtain ⟨i, T, hT, -⟩ := A.tower_of_pre E hp
    obtain ⟨l, m, h⟩ := A.exists_unenc htr hT hE
    exact ⟨i, l, m, T, h⟩
  · rintro ⟨i, l, m, T, E, hT, h⟩
    refine ⟨E, fun hE => ?_, A.pre_of_tower hT⟩
    obtain ⟨Ω, h1, h2⟩ := hE _ (hb hT l) _ (Nat.one_div_pos_of_nat (n := m))
    exact h Ω h1 h2

omit [∀ i, CompactSpace (K i)] in
/-- `L_t` is a density statement: "genericity = density" for unenclosed ends with towers. -/
theorem badTower_meagre_iff_dense [BaireSpace X]
    (hU : ∀ i l m, IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1})
    (htr : ∀ {x} {a b : A.Pt x}, a ∈ A.fut b → A.fut a ⊆ A.fut b)
    (hb : ∀ {i x} {E : A.End x} {T}, A.IsTower i E T → ∀ l, A.base i x T l ∈ A.pts E) :
    IsMeagre A.badTower ↔ Dense A.badTowerᶜ := by
  refine ⟨fun h => dense_of_mem_residual h, fun h => ?_⟩
  rw [A.badTower_eq htr hb] at h ⊢
  refine isMeagre_iUnion fun c => ?_
  have hc := isClosed_project (hU c.1 c.2.1 c.2.2) isClosed_univ
  refine residual_of_dense_open hc.isOpen_compl (h.mono ?_)
  exact compl_subset_compl.2 (subset_iUnion_of_subset c Subset.rfl)

/-- The signed form at EVERY datum is equivalent to `L_t`. No residual set is needed. -/
theorem exit_univ_iff [BaireSpace X]
    (hU : ∀ i l m, IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1})
    (htr : ∀ {x} {a b : A.Pt x}, a ∈ A.fut b → A.fut a ⊆ A.fut b)
    (hb : ∀ {i x} {E : A.End x} {T}, A.IsTower i E T → ∀ l, A.base i x T l ∈ A.pts E) :
    A.M4Exit univ ↔ IsMeagre A.badTower := by
  refine ⟨fun h => A.badTower_meagre_of_exit hU univ_mem h, fun h x _ hx => ?_⟩
  have hx' := hx
  rw [A.badTower_eq htr hb] at hx'
  obtain ⟨⟨i, l, m⟩, T, hT, -⟩ := mem_iUnion.1 hx'
  refine ⟨i, l, m, T, hT, univ, isOpen_univ, subset_univ _, 0, fun _ _ => mem_univ _, univ,
    univ_mem, (mem_closure_iff_frequently.1 (dense_of_mem_residual h x)).mono fun y hy T' hT' _ => ?_⟩
  refine absurd ?_ hy
  rw [A.badTower_eq htr hb]
  exact mem_iUnion.2 ⟨(i, l, m), T', hT', mem_univ _⟩
end TowerSetting

/-- Weak censorship from M1′, (C_σ), and the signed form of M4′. -/
theorem weak_censorship_exit {X : Type*} [TopologicalSpace X] {ι : Type*} {K P : ι → Type*}
    [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)] [Countable ι]
    [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)] (Λ : Lifetimes X) (A : TowerSetting X K P)
    (hU : ∀ i l m, IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1})
    {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' A) (hC : A.CSigma) (h4 : A.M4Exit R) :
    Λ.complete ∈ residual X :=
  Λ.complete_residual_of_no_open fun O hO hne R' m hb => h1 O hO hne R' m hb
    ((A.proposition4.2 ⟨hC, A.badTower_meagre_of_exit hU hR h4⟩).mono inter_subset_left)

/-! ## Part 2: size and quality number -/

namespace TowerSetting
variable {X : Type*} [TopologicalSpace X] {ι : Type*} {K P : ι → Type*}
  [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)] (A : TowerSetting X K P)

/-- The closedness of the graph of `unenc` follows from the closed graph of the towers and one
openness statement: if an enclosure of diameter `< 1/(m+1)` meets the end of a tower after `q_l`,
the same holds for all towers near it, of data near `x` (Cauchy stability). -/
theorem isClosed_unenc {i : ι} {l m : ℕ}
    (h : ∀ x (T : P i) (E : A.End x), A.IsTower i E T →
      (∃ Ω : A.Encl x, A.diam Ω < 1 / ((m : ℝ) + 1) ∧
        (A.region Ω ∩ A.pts E ∩ A.fut (A.base i x T l)).Nonempty) →
      ∀ᶠ p : X × P i in 𝓝 (x, T), ∀ E' : A.End p.1, A.IsTower i E' p.2 →
        ∃ Ω : A.Encl p.1, A.diam Ω < 1 / ((m : ℝ) + 1) ∧
          (A.region Ω ∩ A.pts E' ∩ A.fut (A.base i p.1 p.2 l)).Nonempty) :
    IsClosed {p : X × P i | p.2 ∈ A.unenc i l m p.1} := by
  refine isClosed_of_closure_subset fun p hp => ?_
  have hsub : {p : X × P i | p.2 ∈ A.unenc i l m p.1} ⊆
      {p : X × P i | ∃ E : A.End p.1, A.IsTower i E p.2} := fun _ ⟨E, h, _⟩ => ⟨E, h⟩
  obtain ⟨E, hE⟩ := closure_minimal hsub (A.closed_graph i) hp
  refine ⟨E, hE, fun Ω hΩ hne => ?_⟩
  obtain ⟨p', hp', E', hE', hno⟩ := mem_closure_iff_nhds.1 hp _ (h p.1 p.2 E hE ⟨Ω, hΩ, hne⟩)
  obtain ⟨Ω', h1, h2⟩ := hp' E' hE'
  exact hno Ω' h1 h2

/-- Version A of `REVIEW_STRONG.md` 1.4: every enclosure counts, of any size. -/
def anySize : TowerSetting X K P where
  __ := A
  diam _ := 0
  enclosure i := ⟨0, fun hT j hj => by
    obtain ⟨_, hC⟩ := A.enclosure i
    obtain ⟨Ω, h, _⟩ := hC hT j hj
    exact ⟨Ω, h, by simp⟩⟩

/-- Sizes and quality numbers of the enclosures (`TOP_DOWN_4.md` Definition 1). -/
structure Grading where
  /-- The scale `s` of the enclosure `(s, Φ, Ω)`. -/
  size : ∀ {x}, A.Encl x → ℝ
  /-- The quality number `N(Φ, Ω; s)`. -/
  quality : ∀ {x}, A.Encl x → ℝ
  /-- The slowly growing function. -/
  ν : ℝ → ℝ
  size_pos : ∀ {x} (Ω : A.Encl x), 0 < size Ω
  /-- `ν s → ∞` for `s → 0`: scales with `ν s ≤ κ` are bounded below. No other property is used. -/
  ν_large : ∀ κ : ℕ, ∃ σ > 0, ∀ s, 0 < s → ν s ≤ κ → σ ≤ s
  /-- Towers whose stage 0 has an outer trapped ball around the base point, quality number `< κ`. -/
  HidQ : ∀ i, ℕ → Set (K i)
  isOpen_HidQ : ∀ i κ, IsOpen (HidQ i κ)
  /-- A stage `j` in `HidQ i κ` gives an enclosure of scale `s_j` and quality number `< κ`. -/
  enclosureQ : ∀ i κ {x} {E : A.End x} {T}, A.IsTower i E T → ∀ j,
    (A.S i)^[j] (A.π i T) ∈ HidQ i κ →
      ∃ Ω : A.Encl x, A.base i x T j ∈ A.region Ω ∧ size Ω = A.scale i T j ∧ quality Ω < κ

namespace Grading
variable {A} (g : A.Grading)

open Classical in
/-- The setting of `TOP_DOWN_4.md` 1.5: index `(i, κ)`; an enclosure with quality number `≥ ν s`
gets the diameter `1`, so it never counts as small. -/
noncomputable def setting :
    TowerSetting X (fun c : ι × ℕ => K c.1) (fun c : ι × ℕ => P c.1) where
  End := A.End
  Pt := A.Pt
  Encl := A.Encl
  pts := A.pts
  fut := A.fut
  region := A.region
  diam Ω := if g.quality Ω < g.ν (g.size Ω) then g.size Ω else 1
  Pre := A.Pre
  IsTower c := A.IsTower c.1
  IntStart c := A.IntStart c.1
  S c := A.S c.1
  π c := A.π c.1
  Hid c := g.HidQ c.1 c.2
  scale c := A.scale c.1
  base c := A.base c.1
  tower_of_pre E h := let ⟨i, T, hT⟩ := A.tower_of_pre E h; ⟨(i, 0), T, hT⟩
  pre_of_tower h := A.pre_of_tower h
  closed_graph c := A.closed_graph c.1
  continuous_S c := A.continuous_S c.1
  continuous_π c := A.continuous_π c.1
  isOpen_Hid c := g.isOpen_HidQ c.1 c.2
  scale_tendsto c := A.scale_tendsto c.1
  base_cofinal h := A.base_cofinal h
  enclosure c := by
    obtain ⟨σ, hσ, h⟩ := g.ν_large c.2
    refine ⟨max 1 σ⁻¹, fun {x E T} hT j hj => ?_⟩
    obtain ⟨Ω, hb, hs, hq⟩ := g.enclosureQ c.1 c.2 hT j hj
    have hp := g.size_pos Ω
    refine ⟨Ω, hb, ?_⟩
    rw [← hs]
    split_ifs with hN
    · exact le_mul_of_one_le_left hp.le (le_max_left _ _)
    · have : σ ≤ g.size Ω := h _ hp ((not_lt.1 hN).trans hq.le)
      calc (1 : ℝ) = σ⁻¹ * σ := (inv_mul_cancel₀ hσ.ne').symm
        _ ≤ max 1 σ⁻¹ * g.size Ω := by gcongr; exact le_max_right _ _

/-- Small diameter in the new setting = admissible and of small scale. -/
lemma diam_lt_iff {x : X} (Ω : A.Encl x) {ε : ℝ} (hε : ε ≤ 1) :
    g.setting.diam (x := x) Ω < ε ↔ g.quality Ω < g.ν (g.size Ω) ∧ g.size Ω < ε := by
  change (if g.quality Ω < g.ν (g.size Ω) then g.size Ω else 1) < ε ↔ _
  split_ifs with h
  · exact ⟨fun h' => ⟨h, h'⟩, fun h' => h'.2⟩
  · exact ⟨fun h' => absurd h' (not_lt.2 hε), fun h' => absurd h'.1 h⟩

/-- `Enclosed` in the new setting is Definition 2 of `TOP_DOWN_4.md`, word for word. -/
theorem enclosed_iff {x : X} (E : A.End x) : g.setting.Enclosed (x := x) E ↔
    ∀ q ∈ A.pts E, ∀ ε > 0, ∃ Ω : A.Encl x, g.quality Ω < g.ν (g.size Ω) ∧ g.size Ω < ε ∧
      (A.region Ω ∩ A.pts E ∩ A.fut q).Nonempty := by
  constructor
  · intro h q hq ε hε
    obtain ⟨Ω, h1, h2⟩ := h q hq (min ε 1) (lt_min hε one_pos)
    obtain ⟨h3, h4⟩ := (g.diam_lt_iff Ω (min_le_right _ _)).1 h1
    exact ⟨Ω, h3, h4.trans_le (min_le_left _ _), h2⟩
  · intro h q hq ε hε
    obtain ⟨Ω, h1, h2, h3⟩ := h q hq (min ε 1) (lt_min hε one_pos)
    exact ⟨Ω, ((g.diam_lt_iff Ω (min_le_right _ _)).2 ⟨h1, h2⟩).trans_le (min_le_left _ _), h3⟩

/-- The set `Γ_{l,m}` in the new setting does not depend on `κ`: no admissible enclosure of scale
`< 1/(m+1)` meets the end after `q_l`. One number `m` is sufficient. -/
theorem mem_unenc_iff {c : ι × ℕ} {l m : ℕ} {x : X} {T : P c.1} :
    T ∈ g.setting.unenc c l m x ↔ ∃ E : A.End x, A.IsTower c.1 E T ∧ ∀ Ω : A.Encl x,
      g.quality Ω < g.ν (g.size Ω) → g.size Ω < 1 / ((m : ℝ) + 1) →
        ¬ (A.region Ω ∩ A.pts E ∩ A.fut (A.base c.1 x T l)).Nonempty := by
  have hm : 1 / ((m : ℝ) + 1) ≤ 1 := by
    rw [div_le_one (by positivity)]; linarith [Nat.cast_nonneg (α := ℝ) m]
  exact exists_congr fun E => and_congr Iff.rfl (forall_congr' fun Ω =>
    ⟨fun h h1 h2 => h ((g.diam_lt_iff Ω hm).2 ⟨h1, h2⟩),
      fun h h' => h ((g.diam_lt_iff Ω hm).1 h').1 ((g.diam_lt_iff Ω hm).1 h').2⟩)

/-- `E_A ⊆ E`: an end that no enclosure meets late is unenclosed in the new sense. -/
theorem bad_anySize_subset : A.anySize.bad ⊆ g.setting.bad := by
  rintro x ⟨E, hE⟩
  refine ⟨E, fun h => hE fun q hq ε hε => ?_⟩
  obtain ⟨Ω, _, h2⟩ := h q hq 1 one_pos
  exact ⟨Ω, hε, h2⟩

/-- Theorem L in the new sense implies Theorem L for enclosures of any size. -/
theorem theoremL_anySize (h : g.setting.TheoremL) : A.anySize.TheoremL := h.mono g.bad_anySize_subset

/-- M1′ becomes weaker in the new sense. -/
theorem m1'_of_anySize (Λ : Lifetimes X) (h : Λ.M1' A.anySize) : Λ.M1' g.setting :=
  fun O hO hne R m hb hm => h O hO hne R m hb (hm.mono (inter_subset_inter_left _ g.bad_anySize_subset))

/-- The three statements together become stronger: M1′ and Theorem L in the new sense imply both
statements for enclosures of any size. So for weak censorship alone "any size" asks for less. -/
theorem anySize_of_graded [BaireSpace X] (Λ : Lifetimes X) (h1 : Λ.M1' g.setting)
    (hL : g.setting.TheoremL) : Λ.M1' A.anySize ∧ A.anySize.TheoremL :=
  have hA := g.theoremL_anySize hL
  ⟨(Λ.m1'_iff A.anySize hA).2 ((Λ.m1'_iff g.setting hL).1 h1), hA⟩

end Grading
end TowerSetting

/-- Weak censorship with Definition 2 of `TOP_DOWN_4.md` in M1′, (C_σ), and the signed M4′.
`hU`: for each `l, m` the towers that no admissible enclosure of scale `< 1/(m+1)` meets after `q_l`
have a closed graph. The number `κ` does not occur in `hU`. -/
theorem weak_censorship_graded {X : Type*} [TopologicalSpace X] {ι : Type*} {K P : ι → Type*}
    [∀ i, PseudoMetricSpace (K i)] [∀ i, PseudoMetricSpace (P i)] [Countable ι]
    [∀ i, CompactSpace (K i)] [∀ i, CompactSpace (P i)] (Λ : Lifetimes X) {A : TowerSetting X K P}
    (g : A.Grading)
    (hU : ∀ i l m, IsClosed {p : X × P i | ∃ E : A.End p.1, A.IsTower i E p.2 ∧
      ∀ Ω : A.Encl p.1, g.quality Ω < g.ν (g.size Ω) → g.size Ω < 1 / ((m : ℝ) + 1) →
        ¬ (A.region Ω ∩ A.pts E ∩ A.fut (A.base i p.1 p.2 l)).Nonempty})
    {R : Set X} (hR : R ∈ residual X) (h1 : Λ.M1' g.setting) (hC : g.setting.CSigma)
    (h4 : g.setting.M4Exit R) : Λ.complete ∈ residual X := by
  refine weak_censorship_exit Λ g.setting (fun c l m => ?_) hR h1 hC h4
  convert hU c.1 l m using 1
  ext p
  exact g.mem_unenc_iff

end Towers
