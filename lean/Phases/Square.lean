import Phases.Adjacency
import Mathlib.Analysis.Complex.BranchLogRoot
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Topology.UrysohnsLemma
import Mathlib.Topology.Separation.Regular

/-!
# Two parameters: a continuum in the boundary that joins opposite sides

`feedback/THRESHOLD_STRUCTURE.md`, Theorem 2. The separation theorem for the square is cited there.
Here it is proved with a continuous logarithm on the square.
-/

open Set Filter Topology Complex
open scoped unitInterval

namespace Phases

/-- A nonvanishing continuous function on the square has a continuous logarithm. -/
theorem exists_log (g : I × I → ℂ) (hg : Continuous g) (h0 : ∀ z, g z ≠ 0) :
    ∃ f : I × I → ℂ, Continuous f ∧ ∀ z, exp (f z) = g z := by
  let q : ℝ × ℝ → I × I := fun z => (projIcc 0 1 zero_le_one z.1, projIcc 0 1 zero_le_one z.2)
  have hq : Continuous q := by
    exact (continuous_projIcc.comp continuous_fst).prodMk (continuous_projIcc.comp continuous_snd)
  have hsc : IsSimplyConnected (univ : Set (ℝ × ℝ)) := by
    have : ContractibleSpace (univ : Set (ℝ × ℝ)) := convex_univ.contractibleSpace univ_nonempty
    exact (inferInstance : SimplyConnectedSpace (univ : Set (ℝ × ℝ)))
  obtain ⟨f, hf, hfg⟩ := exists_continuousOn_eqOn_exp_comp hsc isOpen_univ
    (g := g ∘ q) (hg.comp hq).continuousOn (by rintro ⟨z, -, hz⟩; exact h0 _ hz)
  refine ⟨fun z => f ((z.1 : ℝ), (z.2 : ℝ)), (continuousOn_univ.1 hf).comp (by fun_prop), fun z => ?_⟩
  have := hfg (mem_univ ((z.1 : ℝ), (z.2 : ℝ)))
  simpa [q] using this

/-- Two continuous logarithms of one function differ by a constant on a connected set. -/
theorem log_sub_const {Y : Type*} [TopologicalSpace Y] {S : Set Y} (hS : IsPreconnected S)
    {a b : Y → ℂ} (ha : ContinuousOn a S) (hb : ContinuousOn b S)
    (h : ∀ x ∈ S, exp (a x) = exp (b x)) {x y : Y} (hx : x ∈ S) (hy : y ∈ S) :
    a x - b x = a y - b y := by
  have hπ : (2 * Real.pi) ≠ 0 := by positivity
  have hn : ∀ z ∈ S, ∃ n : ℤ, a z - b z = n * (2 * Real.pi * Complex.I) := fun z hz => by
    obtain ⟨n, hn⟩ := exp_eq_exp_iff_exists_int.1 (h z hz)
    exact ⟨n, by rw [hn]; ring⟩
  let r : Y → ℝ := fun z => (a z - b z).im / (2 * Real.pi)
  have hr : ContinuousOn r S :=
    (Complex.continuous_im.comp_continuousOn (ha.sub hb)).div_const _
  have hrn : ∀ z ∈ S, ∀ n : ℤ, a z - b z = n * (2 * Real.pi * Complex.I) → r z = n := by
    intro z _ n hz
    simp only [r, hz]
    have : ((n : ℂ) * (2 * Real.pi * Complex.I)).im = n * (2 * Real.pi) := by simp
    rw [this]
    field_simp
  have hord := (hS.image r hr).ordConnected
  have key : ∀ x ∈ S, ∀ y ∈ S, ∀ m n : ℤ, r x = m → r y = n → ¬ m < n := by
    intro x hx y hy m n hm hn' hmn
    have hmn' : (m : ℝ) + 1 ≤ n := by exact_mod_cast hmn
    obtain ⟨z, hz, hzr⟩ := hord.out (mem_image_of_mem r hx) (mem_image_of_mem r hy)
      (show (m : ℝ) + 1 / 2 ∈ Icc (r x) (r y) by rw [hm, hn']; constructor <;> linarith)
    obtain ⟨k, hk⟩ := hn z hz
    rw [hrn z hz k hk] at hzr
    have h1 : (m : ℝ) < k := by linarith
    have h2 : (k : ℝ) < m + 1 := by linarith
    have h1' : m < k := by exact_mod_cast h1
    have h2' : k < m + 1 := by exact_mod_cast h2
    omega
  obtain ⟨m, hm⟩ := hn x hx
  obtain ⟨n, hn'⟩ := hn y hy
  have e1 := key x hx y hy m n (hrn x hx m hm) (hrn y hy n hn')
  have e2 := key y hy x hx n m (hrn y hy n hn') (hrn x hx m hm)
  have : m = n := by omega
  rw [hm, hn', this]

/-- Separation theorem for the square. Let `U` contain the left side and not meet the right side. The
boundary of `U` is not a union of two disjoint closed sets, one without points of the top side and one
without points of the bottom side. -/
theorem no_separation {U F₁ F₂ : Set (I × I)} (hl : ∀ t, ((0 : I), t) ∈ U)
    (hr : ∀ t, ((1 : I), t) ∉ U) (h1 : IsClosed F₁) (h2 : IsClosed F₂) (hd : Disjoint F₁ F₂)
    (hU : frontier U ⊆ F₁ ∪ F₂) (htop : ∀ s, (s, (1 : I)) ∉ F₁) (hbot : ∀ s, (s, (0 : I)) ∉ F₂) :
    False := by
  classical
  have cbot : IsClosed {z : I × I | z.2 = 0} := isClosed_eq continuous_snd continuous_const
  have ctop : IsClosed {z : I × I | z.2 = 1} := isClosed_eq continuous_snd continuous_const
  have hdis : Disjoint (F₁ ∪ {z : I × I | z.2 = 0}) (F₂ ∪ {z : I × I | z.2 = 1}) := by
    rw [disjoint_left]
    rintro ⟨s, t⟩ (h | h) (h' | h')
    · exact disjoint_left.1 hd h h'
    · obtain rfl : t = 1 := h'
      exact htop s h
    · obtain rfl : t = 0 := h
      exact hbot s h'
    · obtain rfl : t = 0 := h
      exact zero_ne_one (α := I) h'
  obtain ⟨φ, hφ0, hφ1, -⟩ := exists_continuous_zero_one_of_isClosed (h1.union cbot) (h2.union ctop) hdis
  let w : I × I → ℂ := fun z => Real.pi * Complex.I * (φ z : ℂ)
  have hw : Continuous w := by
    have := φ.continuous
    fun_prop
  have hpi : exp (-(Real.pi * Complex.I)) = exp (Real.pi * Complex.I) := by
    rw [exp_neg, exp_pi_mul_I]; norm_num
  let g : I × I → ℂ := fun z => if z ∈ U then exp (w z) else exp (-w z)
  have hg : Continuous g := by
    refine Continuous.if (fun z hz => ?_) (continuous_exp.comp hw) (continuous_exp.comp hw.neg)
    rcases hU hz with h | h
    · have : φ z = 0 := hφ0 (Or.inl h)
      simp [w, this]
    · have : φ z = 1 := hφ1 (Or.inl h)
      simp only [w, this, ofReal_one, mul_one]
      exact hpi.symm
  obtain ⟨f, hf, hfg⟩ := exists_log g hg (fun z => by simp only [g]; split_ifs <;> exact exp_ne_zero _)
  have hφb : ∀ s, φ (s, (0 : I)) = 0 := fun s => hφ0 (Or.inr rfl)
  have hφt : ∀ s, φ (s, (1 : I)) = 1 := fun s => hφ1 (Or.inr rfl)
  have hv : ∀ s : I, IsPreconnected (range fun t : I => (s, t)) := fun s =>
    isPreconnected_range (by fun_prop)
  have hh : ∀ t : I, IsPreconnected (range fun s : I => (s, t)) := fun t =>
    isPreconnected_range (by fun_prop)
  -- bottom side: the logarithm is constant
  have eb := log_sub_const (hh 0) (b := fun _ => 0) hf.continuousOn continuousOn_const
    (by rintro _ ⟨s, rfl⟩; rw [hfg]; simp [g, w, hφb]) (mem_range_self 0) (mem_range_self 1)
  -- top side: the logarithm is constant
  have et := log_sub_const (hh 1) (b := fun _ => Real.pi * Complex.I) hf.continuousOn
    continuousOn_const (by
      rintro _ ⟨s, rfl⟩
      rw [hfg]
      simp only [g, w, hφt, ofReal_one, mul_one]
      split_ifs
      · rfl
      · exact hpi) (mem_range_self 0) (mem_range_self 1)
  -- left side: it increases by `π i`
  have el := log_sub_const (hv 0) (b := w) hf.continuousOn hw.continuousOn
    (by rintro _ ⟨t, rfl⟩; rw [hfg]; simp [g, hl]) (mem_range_self 0) (mem_range_self 1)
  -- right side: it decreases by `π i`
  have er := log_sub_const (hv 1) (b := fun z => -w z) hf.continuousOn hw.neg.continuousOn
    (by rintro _ ⟨t, rfl⟩; rw [hfg]; simp [g, hr]) (mem_range_self 0) (mem_range_self 1)
  simp only [w, hφb, hφt, ofReal_zero, ofReal_one, mul_zero, mul_one, sub_zero, neg_zero] at eb et el er
  have : (Real.pi : ℂ) * Complex.I = 0 := by linear_combination (el - er - eb + et) / 2
  exact mul_ne_zero (ofReal_ne_zero.2 Real.pi_ne_zero) I_ne_zero this

/-- In a compact Hausdorff space, closed sets that no component joins are separated by a clopen set. -/
theorem exists_isClopen_separating {B : Type*} [TopologicalSpace B] [CompactSpace B] [T2Space B]
    {P R : Set B} (hP : IsClosed P) (hR : IsClosed R)
    (h : ∀ x ∈ P, Disjoint (connectedComponent x) R) : ∃ C, IsClopen C ∧ P ⊆ C ∧ Disjoint C R := by
  have key : ∀ x ∈ P, ∃ C, IsClopen C ∧ x ∈ C ∧ Disjoint C R := by
    intro x hx
    have H1 := hR.isCompact.inter_iInter_nonempty
      (fun s : { s : Set B // IsClopen s ∧ x ∈ s } => s) fun s => s.property.1.1
    rw [← connectedComponent_eq_iInter_isClopen] at H1
    by_contra hno
    push Not at hno
    have := H1 fun u => by
      have := hno (⋂ U ∈ u, Subtype.val U) (isClopen_biInter_finset fun s _ => s.property.1)
        (mem_iInter₂.2 fun s _ => s.property.2)
      rwa [disjoint_comm, not_disjoint_iff_nonempty_inter] at this
    exact not_disjoint_iff_nonempty_inter.2 this (h x hx).symm
  refine hP.isCompact.induction_on (p := fun S => ∃ C, IsClopen C ∧ S ⊆ C ∧ Disjoint C R)
    ⟨∅, isClopen_empty, Subset.rfl, disjoint_bot_left⟩ ?_ ?_ ?_
  · rintro s t hst ⟨C, hC, hs, hd⟩
    exact ⟨C, hC, hst.trans hs, hd⟩
  · rintro s t ⟨C, hC, hs, hd⟩ ⟨C', hC', ht, hd'⟩
    exact ⟨C ∪ C', hC.union hC', union_subset_union hs ht, hd.union_left hd'⟩
  · intro x hx
    obtain ⟨C, hC, hxC, hd⟩ := key x hx
    exact ⟨C, mem_nhdsWithin_of_mem_nhds (hC.isOpen.mem_nhds hxC), C, hC, Subset.rfl, hd⟩

/-- A set in the square that contains the left side and does not meet the right side has a boundary
component that meets the bottom side and the top side. -/
theorem exists_crossing_component {U : Set (I × I)} (hl : ∀ t, ((0 : I), t) ∈ U)
    (hr : ∀ t, ((1 : I), t) ∉ U) :
    ∃ x ∈ frontier U, (∃ s, (s, (0 : I)) ∈ connectedComponentIn (frontier U) x) ∧
      ∃ s, (s, (1 : I)) ∈ connectedComponentIn (frontier U) x := by
  by_contra hno
  have : CompactSpace (frontier U) := isCompact_iff_compactSpace.1 isClosed_frontier.isCompact
  obtain ⟨C, hC, hPC, hCR⟩ := exists_isClopen_separating (B := frontier U)
    (P := {z | z.1.2 = 0}) (R := {z | z.1.2 = 1})
    (isClosed_eq (by fun_prop) continuous_const) (isClosed_eq (by fun_prop) continuous_const) (by
      intro x hx
      rw [disjoint_left]
      intro y hy hy1
      refine hno ⟨x, x.2, ⟨x.1.1, ?_⟩, ⟨y.1.1, ?_⟩⟩
      · have : (x.1.1, (0 : I)) = x.1 := Prod.ext rfl (Eq.symm hx)
        rw [this]
        exact mem_connectedComponentIn x.2
      · have : (y.1.1, (1 : I)) = y.1 := Prod.ext rfl (Eq.symm hy1)
        rw [this, connectedComponentIn_eq_image x.2]
        exact mem_image_of_mem _ hy)
  have hemb := isClosed_frontier (s := U).isClosedEmbedding_subtypeVal
  refine no_separation hl hr (hemb.isClosedMap _ hC.isClosed) (hemb.isClosedMap _ hC.compl.isClosed)
    ((disjoint_image_iff Subtype.val_injective).2 disjoint_compl_right) ?_ ?_ ?_
  · intro z hz
    by_cases h : (⟨z, hz⟩ : frontier U) ∈ C
    · exact Or.inl ⟨_, h, rfl⟩
    · exact Or.inr ⟨_, h, rfl⟩
  · rintro s ⟨z, hz, hzs⟩
    exact disjoint_left.1 hCR hz (show z.1.2 = 1 by rw [hzs])
  · rintro s ⟨z, hz, hzs⟩
    exact hz (hPC (show z.1.2 = 0 by rw [hzs]))

instance : LocallyConnectedSpace I :=
  have : LocallyPathConnectedSpace I :=
    (isQuotientMap_projIcc (h := zero_le_one' ℝ)).locallyPathConnectedSpace
  inferInstance

variable {X : Type*} [TopologicalSpace X] {D V H : Set X}

/-- The component of `p⁻¹(D)` that contains the left side. -/
noncomputable def leftPhase (D : Set X) (p : C(I × I, X)) : Set (I × I) := connectedComponentIn (p ⁻¹' D) (0, 0)

/-- Theorem 2 (a): a component `K` of the boundary of the left phase meets the bottom side and the top
side, and `p(K) ⊆ ∂D`. -/
theorem square_continuum (hD : IsOpen D) (p : C(I × I, X)) (hl : ∀ t, p (0, t) ∈ D)
    (hr : ∀ t, p (1, t) ∉ D) :
    ∃ x ∈ frontier (leftPhase D p),
      (∃ s, (s, (0 : I)) ∈ connectedComponentIn (frontier (leftPhase D p)) x) ∧
      (∃ s, (s, (1 : I)) ∈ connectedComponentIn (frontier (leftPhase D p)) x) ∧
      p '' connectedComponentIn (frontier (leftPhase D p)) x ⊆ frontier D := by
  have hopen : IsOpen (p ⁻¹' D) := hD.preimage p.continuous
  have hsub : leftPhase D p ⊆ p ⁻¹' D := connectedComponentIn_subset _ _
  have hleft : ∀ t, ((0 : I), t) ∈ leftPhase D p := fun t =>
    (isPreconnected_range (f := fun t : I => ((0 : I), t)) (by fun_prop)).subset_connectedComponentIn
      (mem_range_self 0) (by rintro _ ⟨t, rfl⟩; exact hl t) (mem_range_self t)
  obtain ⟨x, hx, h0, h1⟩ := exists_crossing_component hleft (fun t h => hr t (hsub h))
  refine ⟨x, hx, h0, h1, ?_⟩
  rintro _ ⟨y, hy, rfl⟩
  have hy' : y ∈ frontier (leftPhase D p) := connectedComponentIn_subset _ _ hy
  have hUo : IsOpen (leftPhase D p) := hopen.connectedComponentIn
  rw [hUo.frontier_eq] at hy'
  rw [hD.frontier_eq]
  refine ⟨p.continuous.closure_preimage_subset _ (closure_mono hsub hy'.1), fun hyD => hy'.2 ?_⟩
  obtain ⟨z, hz, hzU⟩ := mem_closure_iff.1 hy'.1 _ (hopen.connectedComponentIn (x := y))
    (mem_connectedComponentIn hyD)
  rw [leftPhase, connectedComponentIn_eq hzU, ← connectedComponentIn_eq hz]
  exact mem_connectedComponentIn hyD

/-- Theorem 2 (b) and (c): let a component `K` of the boundary of the left phase border both other
phases. Then `K` contains a point whose image is a common limit of the three phases, and the closures of
`D` and `V` meet, or `K` contains a point with a neighborhood without points of the other two phases. -/
theorem triple_point (p : C(I × I, X)) {x : I × I}
    (hV : (connectedComponentIn (frontier (leftPhase D p)) x ∩ closure (p ⁻¹' V)).Nonempty)
    (hH : (connectedComponentIn (frontier (leftPhase D p)) x ∩ closure (p ⁻¹' H)).Nonempty) :
    (∃ y ∈ connectedComponentIn (frontier (leftPhase D p)) x,
      y ∈ closure (p ⁻¹' V) ∩ closure (p ⁻¹' H) ∧ p y ∈ closure D ∩ closure V ∩ closure H ∧
      (closure D ∩ closure V).Nonempty) ∨
    ∃ y ∈ connectedComponentIn (frontier (leftPhase D p)) x,
      ∃ W, IsOpen W ∧ y ∈ W ∧ Disjoint W (p ⁻¹' (V ∪ H)) := by
  by_cases hc : connectedComponentIn (frontier (leftPhase D p)) x ⊆
      closure (p ⁻¹' V) ∪ closure (p ⁻¹' H)
  · left
    obtain ⟨y, hyK, hyV, hyH⟩ := isPreconnected_closed_iff.1 isPreconnected_connectedComponentIn _ _
      isClosed_closure isClosed_closure hc hV hH
    have hyD : p y ∈ closure D := p.continuous.closure_preimage_subset _ (closure_mono
      (connectedComponentIn_subset _ _) (frontier_subset_closure (connectedComponentIn_subset _ _ hyK)))
    have hV' : p y ∈ closure V := p.continuous.closure_preimage_subset _ hyV
    exact ⟨y, hyK, ⟨hyV, hyH⟩, ⟨⟨hyD, hV'⟩, p.continuous.closure_preimage_subset _ hyH⟩,
      ⟨_, hyD, hV'⟩⟩
  · right
    obtain ⟨y, hyK, hy⟩ := not_subset.1 hc
    refine ⟨y, hyK, _, (isClosed_closure.union isClosed_closure).isOpen_compl, hy, ?_⟩
    rw [disjoint_left]
    exact fun z hz hz' => hz (hz'.imp (fun h => subset_closure h) (fun h => subset_closure h))

end Phases
