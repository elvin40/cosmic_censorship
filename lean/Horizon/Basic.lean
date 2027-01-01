import Mathlib

/-!
# Abstract causal spaces with a Cauchy surface

Lorentzian geometry is not in Mathlib. `CausalSpace` lists the standard facts of the causal theory of a
globally hyperbolic spacetime that the horizon arguments use. Each field names its source theorem.
Everything else in this file is proved.
-/

open Set Filter Topology
open scoped NNReal

namespace Horizon

/-- A spacetime `M` with its causal relation `J`, chronological relation `I`, and Cauchy surface `Sig`. -/
structure CausalSpace (M : Type*) [TopologicalSpace M] where
  /-- `J p q`: there is a future causal curve from `p` to `q`, or `p = q`. -/
  J : M → M → Prop
  /-- `I p q`: there is a future timelike curve from `p` to `q`. -/
  I : M → M → Prop
  /-- The Cauchy surface `Σ`. -/
  Sig : Set M
  /-- Definition of `J`. -/
  J_refl : ∀ p, J p p
  /-- Concatenation of causal curves. -/
  J_trans : ∀ {p q s}, J p q → J q s → J p s
  /-- Causality: there is no closed causal curve (part of global hyperbolicity). -/
  J_antisymm : ∀ {p q}, J p q → J q p → p = q
  /-- In a globally hyperbolic spacetime the relation `J` is closed. -/
  J_closed : IsClosed {x : M × M | J x.1 x.2}
  /-- A timelike curve is causal. -/
  I_J : ∀ {p q}, I p q → J p q
  /-- Push-up property: `I` followed by `J` is `I`. -/
  I_of_I_J : ∀ {p q s}, I p q → J q s → I p s
  /-- Chronological futures are open. -/
  I_future_open : ∀ p, IsOpen {q | I p q}
  /-- Chronological pasts are open. -/
  I_past_open : ∀ q, IsOpen {p | I p q}
  /-- Each point is a limit of points in its chronological past (short timelike curves). -/
  mem_closure_past : ∀ p, p ∈ closure {q | I q p}
  /-- Each point has a nonempty chronological future (short timelike curves). -/
  future_nonempty : ∀ p, ∃ q, I p q
  /-- A Cauchy surface is closed. -/
  Sig_closed : IsClosed Sig
  /-- Global hyperbolicity: `J⁻(p) ∩ J⁺(Σ)` is compact for each point `p`. -/
  past_compact : ∀ p, IsCompact {q | J q p ∧ ∃ z ∈ Sig, J z q}

variable {M : Type*} [TopologicalSpace M]

namespace CausalSpace

variable (S : CausalSpace M)

/-- `J⁺(A)`. -/
def JP (A : Set M) : Set M := {q | ∃ p ∈ A, S.J p q}

/-- `J⁻(A)`. -/
def JM (A : Set M) : Set M := {p | ∃ q ∈ A, S.J p q}

/-- `D = J⁺(Σ)`. -/
def D : Set M := S.JP S.Sig

/-- A future inextendible causal curve: continuous, monotone for `J`, and without future endpoint. -/
structure Inext (γ : ℝ≥0 → M) : Prop where
  cont : Continuous γ
  causal : ∀ s t, s ≤ t → S.J (γ s) (γ t)
  no_endpoint : ∀ p, ¬ Tendsto γ atTop (𝓝 p)

variable {S}

lemma Sig_subset_D : S.Sig ⊆ S.D := fun z hz => ⟨z, hz, S.J_refl z⟩

lemma D_future {p q : M} (hp : p ∈ S.D) (h : S.J p q) : q ∈ S.D := by
  obtain ⟨z, hz, hzp⟩ := hp
  exact ⟨z, hz, S.J_trans hzp h⟩

lemma isClosed_JP {K : Set M} (hK : IsCompact K) : IsClosed (S.JP K) := by
  rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
  intro q hq
  have h2 := hK.eventually_forall_of_forall_eventually (x₀ := q) (P := fun x y => ¬ S.J y x)
    fun p hp => (S.J_closed.preimage continuous_swap).isOpen_compl.mem_nhds (x := (q, p))
      fun h => hq ⟨p, hp, h⟩
  filter_upwards [h2] with x hx
  rintro ⟨p, hp, h⟩
  exact hx p hp h

lemma isClosed_JM {K : Set M} (hK : IsCompact K) : IsClosed (S.JM K) := by
  rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
  intro q hq
  have h2 := hK.eventually_forall_of_forall_eventually (x₀ := q) (P := fun x y => ¬ S.J x y)
    fun p hp => S.J_closed.isOpen_compl.mem_nhds (x := (q, p)) fun h => hq ⟨p, hp, h⟩
  filter_upwards [h2] with x hx
  rintro ⟨p, hp, h⟩
  exact hx p hp h

lemma trace_compact (p : M) : IsCompact {z | S.J z p ∧ z ∈ S.Sig} :=
  ((S.past_compact p).inter_right S.Sig_closed).of_isClosed_subset
    ((isClosed_singleton_past p).inter S.Sig_closed) fun z hz => ⟨⟨hz.1, z, hz.2, S.J_refl z⟩, hz.2⟩
where
  isClosed_singleton_past (p : M) : IsClosed {z | S.J z p} :=
    S.J_closed.preimage (continuous_id.prodMk continuous_const)

/-- `J⁺(Σ)` is closed. -/
lemma isClosed_D : IsClosed S.D := by
  refine isClosed_of_closure_subset fun p hp => ?_
  obtain ⟨q, hq⟩ := S.future_nonempty p
  have hsub : {x | S.I x q} ∩ S.D ⊆ S.JP {z | S.J z q ∧ z ∈ S.Sig} := by
    rintro x ⟨hx, z, hz, hzx⟩
    exact ⟨z, ⟨S.J_trans hzx (S.I_J hx), hz⟩, hzx⟩
  have h1 : p ∈ closure ({x | S.I x q} ∩ S.D) :=
    (S.I_past_open q).inter_closure ⟨hq, hp⟩
  obtain ⟨z, hz, h⟩ := closure_minimal hsub (isClosed_JP (trace_compact q)) h1
  exact ⟨z, hz.2, h⟩

/-- `J⁻(K) ∩ J⁺(Σ)` is compact for compact `K`. -/
lemma isCompact_JM_inter {K : Set M} (hK : IsCompact K) : IsCompact (S.JM K ∩ S.D) := by
  choose f hf using S.future_nonempty
  obtain ⟨t, -, ht⟩ := hK.elim_nhds_subcover (fun p => {x | S.I x (f p)})
    fun p _ => (S.I_past_open (f p)).mem_nhds (hf p)
  refine (t.isCompact_biUnion fun p _ => S.past_compact (f p)).of_isClosed_subset
    ((isClosed_JM hK).inter isClosed_D) ?_
  rintro x ⟨⟨q, hq, hxq⟩, hx⟩
  obtain ⟨p, hp, hqp⟩ := mem_iUnion₂.1 (ht hq)
  exact mem_iUnion₂.2 ⟨p, hp, S.J_trans hxq (S.I_J hqp), hx⟩

/-- The interior of a future set is a future set. -/
lemma interior_future {F : Set M} (hF : ∀ {p q}, p ∈ F → S.J p q → q ∈ F) {p q : M}
    (hp : p ∈ interior F) (h : S.J p q) : q ∈ interior F := by
  obtain ⟨x, hx, hxp⟩ := mem_closure_iff.1 (S.mem_closure_past p) _ isOpen_interior hp
  exact mem_interior.2 ⟨{y | S.I x y}, fun y hy => hF (interior_subset hx) (S.I_J hy),
    S.I_future_open x, S.I_of_I_J hxp h⟩

lemma chron_subset_interior {F : Set M} (hF : ∀ {p q}, p ∈ F → S.J p q → q ∈ F) {p q : M}
    (hp : p ∈ F) (h : S.I p q) : q ∈ interior F :=
  mem_interior.2 ⟨{y | S.I p y}, fun _ hy => hF hp (S.I_J hy), S.I_future_open p, h⟩

lemma J_of_cluster {γ : ℝ≥0 → M} (hγ : S.Inext γ) {p q : M} (hp : MapClusterPt p atTop γ)
    (hq : MapClusterPt q atTop γ) : S.J p q := by
  by_contra h
  have h1 := S.J_closed.isOpen_compl.mem_nhds (x := (p, q)) h
  rw [nhds_prod_eq, mem_prod_iff] at h1
  obtain ⟨A, hA, B, hB, hAB⟩ := h1
  obtain ⟨s, hs⟩ := (hp.frequently hA).exists
  obtain ⟨t, hst, ht⟩ := frequently_atTop.1 (hq.frequently hB) s
  exact hAB (mk_mem_prod hs ht) (hγ.causal s t hst)

/-- A future inextendible causal curve finally leaves every compact set. -/
theorem Inext.leaves [T2Space M] [LocallyCompactSpace M] {γ : ℝ≥0 → M} (hγ : S.Inext γ)
    {K : Set M} (hK : IsCompact K) : ∀ᶠ t in atTop, γ t ∉ K := by
  by_contra hcon
  obtain ⟨p, -, hp⟩ := hK.exists_mapClusterPt_of_frequently ((not_eventually.1 hcon).mono fun _ h => not_not.1 h)
  refine hγ.no_endpoint p fun U hU => ?_
  obtain ⟨C, hC, hCU, hCc⟩ := local_compact_nhds hU
  by_contra hU'
  have h1 : ∃ᶠ t in atTop, γ t ∉ C := fun h => hU' (h.mono fun t ht => hCU (not_not.1 ht))
  have h2 : ∃ᶠ t in atTop, γ t ∈ frontier C := by
    refine frequently_atTop.2 fun a => ?_
    obtain ⟨b, hab, hb⟩ := frequently_atTop.1 h1 a
    obtain ⟨c, hbc, hc⟩ := frequently_atTop.1 (hp.frequently (interior_mem_nhds.2 hC)) b
    by_contra hno
    have hfr : ∀ t ∈ Icc b c, γ t ∉ frontier C := fun t ht h => hno ⟨t, hab.trans ht.1, h⟩
    obtain ⟨_, -, h3, h4⟩ := (isPreconnected_Icc (a := b) (b := c)).image γ hγ.cont.continuousOn
      (interior C) Cᶜ isOpen_interior hCc.isClosed.isOpen_compl
      (by
        rintro _ ⟨t, ht, rfl⟩
        by_cases h : γ t ∈ C
        · exact Or.inl (not_not.1 fun h' => hfr t ht (hCc.isClosed.frontier_eq ▸ ⟨h, h'⟩))
        · exact Or.inr h)
      ⟨_, ⟨c, ⟨hbc, le_rfl⟩, rfl⟩, hc⟩ ⟨_, ⟨b, ⟨le_rfl, hbc⟩, rfl⟩, hb⟩
    exact h4 (interior_subset h3)
  obtain ⟨q, hqC, hq⟩ :=
    (hCc.of_isClosed_subset isClosed_frontier hCc.isClosed.frontier_subset
      ).exists_mapClusterPt_of_frequently h2
  obtain rfl := S.J_antisymm (J_of_cluster hγ hp hq) (J_of_cluster hγ hq hp)
  exact hqC.2 (mem_interior_iff_mem_nhds.2 hC)

end CausalSpace

end Horizon
