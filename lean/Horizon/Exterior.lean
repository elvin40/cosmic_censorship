import Horizon.Basic

/-!
# The exterior up to a finite advanced time

Source: `feedback/HORIZON_WCC.md`, Lemma 2.1, Propositions 2.2 and 2.3, Corollary 5.4, and
`feedback/TRAPPED_COMPLETENESS.md`, Proposition 3.3.
-/

open Set Filter Topology
open scoped NNReal

namespace Horizon

/-- A causal space with a proper radius `r` on `Σ` and a visible region `V`. -/
structure Exterior (M : Type*) [TopologicalSpace M] extends CausalSpace M where
  /-- The radius on `Σ`. Values off `Σ` are not used. -/
  r : M → ℝ
  /-- `r` is continuous on `Σ`. -/
  r_cont : ContinuousOn r Sig
  /-- `r` is proper on `Σ`. -/
  r_proper : ∀ c, IsCompact {z | z ∈ Sig ∧ r z ≤ c}
  /-- Advanced time `ρ(p) = max {r z : z ∈ J⁻(p) ∩ Σ}` is continuous on `J⁺(Σ)`. Source: openness of `I⁻(p)`
  and compactness of `J⁻(p) ∩ Σ`. -/
  rho_cont : ContinuousOn (fun p => sSup (r '' {z | J z p ∧ z ∈ Sig})) {q | ∃ z ∈ Sig, J z q}
  /-- Limit curve theorem. Let `p n ∈ J⁺(K)`, `K ⊆ Σ` compact, have no accumulation point. Then causal
  curves from `K` to `p n` have a limit curve, which is future inextendible. Each of its points is a
  limit, along a subsequence, of points on these curves. -/
  limit_curve : ∀ (K : Set M) (p : ℕ → M), IsCompact K → K ⊆ Sig → (∀ n, p n ∈ toCausalSpace.JP K) →
    (∀ x, ¬ MapClusterPt x atTop p) → ∃ γ : ℝ≥0 → M, toCausalSpace.Inext γ ∧
      ∀ t, ∀ U ∈ 𝓝 (γ t), ∃ᶠ n in atTop, ∃ q ∈ U, q ∈ toCausalSpace.JP K ∧ J q (p n)
  /-- The visible region, `I⁻(𝓘⁺)` in the application. -/
  V : Set M
  /-- A chronological past is open. -/
  V_open : IsOpen V
  /-- A chronological past is a past set (push-up property). -/
  V_past : ∀ {p q}, J p q → q ∈ V → p ∈ V

namespace Exterior

variable {M : Type*} [TopologicalSpace M] (S : Exterior M)

/-- Advanced time. -/
noncomputable def rho (p : M) : ℝ := sSup (S.r '' {z | S.J z p ∧ z ∈ S.Sig})

/-- `{ρ ≤ c}` in `J⁺(Σ)`. -/
def sub (c : ℝ) : Set M := {p | p ∈ S.D ∧ S.rho p ≤ c}

/-- The black region `F = J⁺(Σ) ∖ V`. -/
def F : Set M := S.D \ S.V

/-- The horizon `H = ∂F`. -/
def H : Set M := frontier S.F

/-- The exterior up to advanced time `c`: `E_c = {ρ ≤ c} ∖ int F`. -/
def E (c : ℝ) : Set M := S.sub c \ interior S.F

/-- Condition (EX). -/
def EX : Prop := ∀ c, IsCompact (S.E c)

/-- Condition (H1): the horizon has no end at finite advanced time. -/
def H1 : Prop := ∀ c, IsCompact (S.H ∩ S.sub c)

/-- Condition (V): exterior events of bounded advanced time send signals to a bounded part of `H`. -/
def VCond : Prop := ∀ c, ∃ c', S.sub c \ S.F ⊆ S.JM (S.H ∩ S.sub c')

/-- A future inextendible causal curve in `J⁺(Σ)` with `ρ ≤ c`. -/
def BddCurve (γ : ℝ≥0 → M) (c : ℝ) : Prop := S.Inext γ ∧ ∀ t, γ t ∈ S.sub c

variable {S}

lemma bddAbove_trace (p : M) : BddAbove (S.r '' {z | S.J z p ∧ z ∈ S.Sig}) :=
  ((CausalSpace.trace_compact p).image_of_continuousOn (S.r_cont.mono fun _ h => h.2)).bddAbove

/-- `ρ` does not decrease along causal curves. -/
lemma rho_mono {p q : M} (hp : p ∈ S.D) (h : S.J p q) : S.rho p ≤ S.rho q := by
  obtain ⟨z, hz, hzp⟩ := hp
  exact csSup_le_csSup (bddAbove_trace q) ⟨_, z, ⟨hzp, hz⟩, rfl⟩
    (image_mono fun x hx => ⟨S.J_trans hx.1 h, hx.2⟩)

lemma isClosed_sub (c : ℝ) : IsClosed (S.sub c) :=
  ContinuousOn.preimage_isClosed_of_isClosed S.rho_cont CausalSpace.isClosed_D isClosed_Iic

lemma sub_subset_JP (c : ℝ) : S.sub c ⊆ S.JP {z | z ∈ S.Sig ∧ S.r z ≤ c} := by
  rintro p ⟨⟨z, hz, hzp⟩, hc⟩
  exact ⟨z, ⟨hz, (le_csSup (bddAbove_trace p) ⟨z, ⟨hzp, hz⟩, rfl⟩).trans hc⟩, hzp⟩

lemma isClosed_F : IsClosed S.F := CausalSpace.isClosed_D.sdiff S.V_open

lemma F_future {p q : M} (hp : p ∈ S.F) (h : S.J p q) : q ∈ S.F :=
  ⟨CausalSpace.D_future hp.1 h, fun hq => hp.2 (S.V_past h hq)⟩

lemma H_eq : S.H = S.F \ interior S.F := isClosed_F.frontier_eq

lemma isClosed_E (c : ℝ) : IsClosed (S.E c) := (isClosed_sub c).sdiff isOpen_interior

lemma H_sub_subset_E (c : ℝ) : S.H ∩ S.sub c ⊆ S.E c := by
  rw [H_eq]; exact fun _ h => ⟨h.2, h.1.2⟩

/-- Core step. A closed noncompact subset `A` of `{ρ ≤ c}` gives a future inextendible causal curve with
`ρ ≤ c` whose points are limits of points in the past of `A`. -/
theorem exists_curve [TopologicalSpace.MetrizableSpace M] {c : ℝ} {A : Set M} (hA : IsClosed A)
    (hAc : A ⊆ S.sub c) (hn : ¬ IsCompact A) :
    ∃ γ, S.BddCurve γ c ∧ ∀ t, γ t ∈ closure (S.JM A) := by
  let _ := TopologicalSpace.metrizableSpaceMetric M
  rw [isCompact_iff_isSeqCompact, IsSeqCompact] at hn
  push Not at hn
  obtain ⟨p, hpA, hp⟩ := hn
  have hno : ∀ x, ¬ MapClusterPt x atTop p := fun x hx => by
    obtain ⟨φ, hφ, hl⟩ := hx.tendsto_subseq
    exact hp x (hA.mem_of_tendsto hl (Eventually.of_forall fun n => hpA _)) φ hφ hl
  obtain ⟨γ, hγ, hlim⟩ := S.limit_curve _ p (S.r_proper c) (fun _ h => h.1)
    (fun n => sub_subset_JP c (hAc (hpA n))) hno
  refine ⟨γ, ⟨hγ, fun t => ?_⟩, fun t => ?_⟩
  · rw [← (isClosed_sub (S := S) c).closure_eq]
    refine mem_closure_iff_nhds.2 fun U hU => ?_
    obtain ⟨n, q, hqU, ⟨z, hz, hzq⟩, hq⟩ := (hlim t U hU).exists
    have hqD : q ∈ S.D := ⟨z, hz.1, hzq⟩
    exact ⟨q, hqU, hqD, (rho_mono hqD hq).trans (hAc (hpA n)).2⟩
  · refine mem_closure_iff_nhds.2 fun U hU => ?_
    obtain ⟨n, q, hqU, -, hq⟩ := (hlim t U hU).exists
    exact ⟨q, hqU, p n, hpA n, hq⟩

/-- A limit of points in the past of `A` is not in `int F` if `A` does not meet `int F`. -/
lemma notMem_interior_of_closure {A : Set M} (hA : ∀ a ∈ A, a ∉ interior S.F) {x : M}
    (hx : x ∈ closure (S.JM A)) : x ∉ interior S.F := fun h => by
  obtain ⟨q, hq, a, ha, hqa⟩ := mem_closure_iff.1 hx _ isOpen_interior h
  exact hA a ha (CausalSpace.interior_future F_future hq hqa)

/-- **Lemma 2.1, second part.** (EX) implies (H1). -/
theorem EX.h1 (h : S.EX) : S.H1 := fun c =>
  (h c).of_isClosed_subset (isClosed_frontier.inter (isClosed_sub c)) (H_sub_subset_E c)

variable [TopologicalSpace.MetrizableSpace M]

/-- **Lemma 2.1, first part.** (EX) holds if and only if each future inextendible causal curve in `J⁺(Σ)` with
bounded advanced time enters `int F`. -/
theorem ex_iff [LocallyCompactSpace M] :
    S.EX ↔ ∀ γ c, S.BddCurve γ c → ∃ t, γ t ∈ interior S.F := by
  constructor
  · intro h γ c hγ
    by_contra hcon
    push Not at hcon
    obtain ⟨t, ht⟩ := (hγ.1.leaves (h c)).exists
    exact ht ⟨hγ.2 t, hcon t⟩
  · intro h c
    by_contra hn
    obtain ⟨γ, hγ, hcl⟩ := exists_curve (isClosed_E c) sdiff_subset hn
    obtain ⟨t, ht⟩ := h γ c hγ
    exact notMem_interior_of_closure (A := S.E c) (fun _ ha => ha.2) (hcl t) ht

/-- **Proposition 2.2.** Let (H1) hold. Then (EX) fails if and only if there is a future inextendible causal
curve with bounded advanced time that does not meet `F`. Each such curve finally lies outside
`J⁻(H ∩ {ρ ≤ c'})`, for every `c'`. -/
theorem not_ex_iff [LocallyCompactSpace M] (h1 : S.H1) :
    ¬ S.EX ↔ ∃ γ c, S.BddCurve γ c ∧ (∀ t, γ t ∉ S.F) ∧
      ∀ c', ∀ᶠ t in atTop, γ t ∉ S.JM (S.H ∩ S.sub c') := by
  rw [ex_iff]
  constructor
  · intro h
    push Not at h
    obtain ⟨γ, c, hγ, hint⟩ := h
    refine ⟨γ, c, hγ, fun t₀ ht₀ => ?_, fun c' => ?_⟩
    · obtain ⟨t, ht, htt⟩ := ((hγ.1.leaves (h1 c)).and (eventually_ge_atTop t₀)).exists
      refine ht ⟨?_, hγ.2 t⟩
      rw [H_eq]
      exact ⟨F_future ht₀ (hγ.1.causal _ _ htt), hint t⟩
    · filter_upwards [hγ.1.leaves (CausalSpace.isCompact_JM_inter (h1 c'))] with t ht h
      exact ht ⟨h, (hγ.2 t).1⟩
  · rintro ⟨γ, c, hγ, hF, -⟩ h
    obtain ⟨t, ht⟩ := h γ c hγ
    exact hF t (interior_subset ht)

omit [TopologicalSpace.MetrizableSpace M] in
/-- **Proposition 2.3 (i).** (H1) and (V) imply (EX). -/
theorem ex_of_h1_v (h1 : S.H1) (hV : S.VCond) : S.EX := fun c => by
  obtain ⟨c', hc'⟩ := hV c
  refine ((CausalSpace.isCompact_JM_inter (S := S.toCausalSpace) (h1 c')).union (h1 c)).of_isClosed_subset (isClosed_E c) ?_
  rintro p ⟨hp, hpF⟩
  by_cases h : p ∈ S.F
  · exact Or.inr ⟨by rw [H_eq]; exact ⟨h, hpF⟩, hp⟩
  · exact Or.inl ⟨hc' ⟨hp, h⟩, hp.1⟩

/-- **Proposition 2.3 (iii).** Let each bounded inextendible curve meet `I⁺(T)` for a set `T ⊆ J⁺(Σ)` of a class
`𝒯` of invisible sets. Then (EX) holds. In the application `𝒯` is the class of closed trapped surfaces. -/
theorem ex_of_invisible [LocallyCompactSpace M] (𝒯 : Set (Set M))
    (hinv : ∀ T ∈ 𝒯, T ⊆ S.D ∧ Disjoint T S.V)
    (h : ∀ γ c, S.BddCurve γ c → ∃ T ∈ 𝒯, ∃ x ∈ T, ∃ t, S.I x (γ t)) : S.EX :=
  ex_iff.2 fun γ c hγ => by
    obtain ⟨T, hT, x, hx, t, hxt⟩ := h γ c hγ
    exact ⟨t, CausalSpace.chron_subset_interior F_future
      ⟨(hinv T hT).1 hx, disjoint_left.1 (hinv T hT).2 hx⟩ hxt⟩

/-- **[TC] Proposition 3.3.** If (H1) fails, there is a future inextendible causal curve with bounded advanced
time whose points are limits of points in the past of `H ∩ {ρ ≤ c}`. It does not enter `int F`, and each
point of `J⁺(Σ)` in its chronological past is visible. -/
theorem exists_curve_of_not_h1 (h : ¬ S.H1) :
    ∃ γ c, S.BddCurve γ c ∧ (∀ t, γ t ∈ closure (S.JM (S.H ∩ S.sub c))) ∧
      (∀ t, γ t ∉ interior S.F) ∧ ∀ t, ∀ x ∈ S.D, S.I x (γ t) → x ∈ S.V := by
  simp only [H1, not_forall] at h
  obtain ⟨c, hc⟩ := h
  have hH : ∀ a ∈ S.H ∩ S.sub c, a ∉ interior S.F := fun a ha => (H_sub_subset_E c ha).2
  obtain ⟨γ, hγ, hcl⟩ := exists_curve (isClosed_frontier.inter (isClosed_sub c)) inter_subset_right hc
  refine ⟨γ, c, hγ, hcl, fun t => notMem_interior_of_closure hH (hcl t), fun t x hx hxt => ?_⟩
  by_contra hxV
  exact notMem_interior_of_closure hH (hcl t)
    (CausalSpace.chron_subset_interior F_future ⟨hx, hxV⟩ hxt)

/-- **Corollary 5.4 (three causes).** `R` is the far-zone condition and `Complete` is completeness of null
infinity. Both are arbitrary propositions here. The implication `main` is Theorem 5.1 of the source. It is a
hypothesis and is not proved. -/
theorem three_causes [LocallyCompactSpace M] {R Complete : Prop} (main : S.EX ∧ R → Complete)
    (hinc : ¬ Complete) :
    (¬ S.H1 ∧ ∃ γ c, S.BddCurve γ c ∧ (∀ t, γ t ∈ closure (S.JM (S.H ∩ S.sub c))) ∧
      (∀ t, γ t ∉ interior S.F) ∧ ∀ t, ∀ x ∈ S.D, S.I x (γ t) → x ∈ S.V) ∨
    (S.H1 ∧ ∃ γ c, S.BddCurve γ c ∧ (∀ t, γ t ∉ S.F) ∧
      ∀ c', ∀ᶠ t in atTop, γ t ∉ S.JM (S.H ∩ S.sub c')) ∨
    ¬ R := by
  by_cases hR : R
  · have hEX : ¬ S.EX := fun h => hinc (main ⟨h, hR⟩)
    by_cases h1 : S.H1
    · exact Or.inr (Or.inl ⟨h1, (not_ex_iff h1).1 hEX⟩)
    · exact Or.inl ⟨h1, exists_curve_of_not_h1 h1⟩
  · exact Or.inr (Or.inr hR)

end Exterior

end Horizon
