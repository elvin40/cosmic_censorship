import Flrw.GowdyNPSpike
import Flrw.RegionSpike

/-! # Generic Gowdy metrics on `T³` with two polarizations

`GowdyExpansionNP` is the published description of the solutions in the generic set `𝒢` of H. Ringström, Ann. Math. 170 (2009)
1181, Definitions 2–4 and Propositions 1, 2: a finite set of true spikes; at the other angles the solution or its inversion has the
expansions (9)–(12); at a true spike `Inv ∘ GE` of the solution has these expansions, with `q(θ₀) = 0`.
`no_big_bang_point_generic_gowdy`: then no point of a continuous extension of `(0,∞) × T³` is a limit of points with `t → 0`.
The expansions are hypotheses. The equations (4), (5) for `λ` are used (`GowdySol`). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- Expansions (9)–(12) near `θ₀`, `0 < v < 1`. -/
def RegularAt (A B At Aθ Bt Bθ : ℝ → ℝ → ℝ) (θ₀ : ℝ) : Prop :=
  ∃ (ρ T : ℝ) (E va φ q r va' φ' q' r' : ℝ → ℝ), LowExp A B At Aθ Bt Bθ θ₀ ρ T E va φ q r va' φ' q' r'

/-- `Inv(P,Q)` has the expansions near `θ₀` (Proposition 2, last sentence, and Definition 2). -/
def FalseSpikeAt (P Q : ℝ → ℝ → ℝ) (θ₀ : ℝ) : Prop :=
  ∃ A B At Aθ Bt Bθ : ℝ → ℝ → ℝ, IsInv P Q A B ∧ Derivs A B At Aθ Bt Bθ ∧ RegularAt A B At Aθ Bt Bθ θ₀

/-- `(A,B) = Inv(GE(P,Q))` has the expansions near `θ₀`, and `q(θ₀) = 0` (text before Definition 3). -/
def TrueSpikeAt (P Qt Qθ : ℝ → ℝ → ℝ) (θ₀ : ℝ) : Prop :=
  ∃ P₁ Q₁ A B At Aθ Bt Bθ : ℝ → ℝ → ℝ, IsGE P Qt Qθ P₁ Q₁ ∧ IsInv P₁ Q₁ A B ∧ Derivs A B At Aθ Bt Bθ ∧
    ∃ (ρ T : ℝ) (E va φ q r va' φ' q' r' : ℝ → ℝ), LowExp A B At Aθ Bt Bθ θ₀ ρ T E va φ q r va' φ' q' r' ∧ q θ₀ = 0

/-- **The published description of the generic solutions.** `spikes`: one representative in `ℝ` for each true spike in `ℝ/Λℤ`. -/
structure GowdyExpansionNP (P Q Pt Pθ Qt Qθ : ℝ → ℝ → ℝ) (Λ : ℝ) (spikes : Finset ℝ) : Prop where
  other : ∀ θ, (∀ s ∈ spikes, ∀ k : ℤ, θ ≠ s + k * Λ) → RegularAt P Q Pt Pθ Qt Qθ θ ∨ FalseSpikeAt P Q θ
  spike : ∀ s ∈ spikes, ∀ k : ℤ, TrueSpikeAt P Qt Qθ (s + k * Λ)

namespace GowdySol

variable {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ}

theorem derivs {Λ : ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ) : Derivs P Q Pt Pθ Qt Qθ := ⟨X.P_τ, X.P_θ, X.Q_τ, X.Q_θ⟩

theorem lowAt {Λ θ₀ : ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ) (h : LowBd P Pt Pθ Qt Qθ θ₀) : LowAt (gowdyτ P Q lam) θ₀ := by
  obtain ⟨ρ, δ, L, e, τ₁, h1, h2, h3, h4, h5, h6⟩ := h
  obtain ⟨τ₂, _, ⟨K⟩⟩ := X.kasnerOn_strip h2 h3 h4 h5 h6
  exact ⟨Real.exp (-τ₂), Real.exp_pos _, ρ, h1, ⟨K.mono fun z hz => ⟨hz.1, by
    have := Real.log_le_log hz.1 hz.2.1; rw [Real.log_exp] at this; linarith, hz.2.2⟩⟩⟩

theorem wedgeAt {Λ θ₀ : ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ) (h : WedgeBd P Pt Pθ Qt Qθ θ₀) : WedgeAt (gowdyτ P Q lam) θ₀ := by
  obtain ⟨δ, M, L, e, τ₁, h1, h2, h3, h4, h5, h6⟩ := h
  obtain ⟨τ₂, _, b, hb, K, k1, k2⟩ := X.kasnerOn_wedge h1 h2 h3 h4 h5 h6
  have hsub : wedgeT θ₀ (Real.exp (-τ₂)) ⊆ wedge θ₀ τ₂ := fun z hz => ⟨hz.1, by
    have := Real.log_le_log hz.1 hz.2.1; rw [Real.log_exp] at this; linarith, hz.2.2⟩
  exact ⟨Real.exp (-τ₂), Real.exp_pos _, cmul b (gowdyτ P Q lam),
    fun z _ v => futAt_cmul (M := univ) (fun z _ => hb z) (mem_univ z), K.mono hsub, k1, k2⟩

end GowdySol

variable {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : Fin 3 → ℝ}

/-- **Form with bounds.** Each angle has `√K ≤ 1 - δ` and `pot = O(e^{2(1-e)τ})` in a neighborhood (`LowBd`), or it is isolated and
has the bounds in the wedge `|θ - θ₀| < 4t` with `|√K - 1| ≥ δ` (`WedgeBd`). -/
theorem no_big_bang_point_gowdyNP (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0))
    (h : ∀ θ, LowBd P Pt Pθ Qt Qθ θ ∨ WedgeBd P Pt Pθ Qt Qθ θ ∧ ∀ᶠ θ' in 𝓝[≠] θ, LowBd P Pt Pθ Qt Qθ θ')
    (hΛ : ∀ j, 0 < Λ j) (E : TorusChart Λ (Ioi 0) (gowdyτ P Q lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  obtain ⟨C, K⟩ := X.speedBd
  refine no_big_bang_point_torus_wedge K one_pos
    (fun θ => (h θ).imp X.lowAt fun h => ⟨X.wedgeAt h.1, h.2.mono fun _ => X.lowAt⟩) hΛ (fun k z => ?_) (fun z hz w hw => ?_) E hq hqW
  · have e0 : (z + lat Λ k) 0 = z 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
    have e1 : (z + lat Λ k) 1 = z 1 + k 0 * Λ 0 := rfl
    have p1 : ∀ τ, P τ (z 1 + k 0 * Λ 0) = P τ (z 1) := fun τ => (show Function.Periodic (P τ) (Λ 0) from X.P_per _).int_mul _ _
    have p2 : ∀ τ, Q τ (z 1 + k 0 * Λ 0) = Q τ (z 1) := fun τ => (show Function.Periodic (Q τ) (Λ 0) from X.Q_per _).int_mul _ _
    have p3 : ∀ τ, lam τ (z 1 + k 0 * Λ 0) = lam τ (z 1) := fun τ => (show Function.Periodic (lam τ) (Λ 0) from X.lam_per _).int_mul _ _
    simp only [gowdyτ, gowdyNP, e0, e1, p1, p2, p3]
  · rw [gowdyτ, gowdyNP_eq _ _ _ hz, hw]
    have := gam_nonneg (P (-Real.log (z 0)) (z 1)) (Q (-Real.log (z 0)) (z 1)) (lam (-Real.log (z 0)) (z 1)) (-Real.log (z 0)) (w 2) (w 3)
    exact mul_nonneg (Real.exp_pos _).le (by nlinarith [sq_nonneg (w 1)])

/-- The lifts of finitely many angles are isolated. -/
theorem spikes_isolated {L : ℝ} (hL : 0 < L) (spikes : Finset ℝ) (θ₀ : ℝ) :
    ∀ᶠ θ in 𝓝[≠] θ₀, ∀ s ∈ spikes, ∀ k : ℤ, θ ≠ s + k * L := by
  refine (Finset.eventually_all spikes).2 fun s _ => ?_
  have hfin : {k : ℤ | |s + k * L - θ₀| ≤ 1}.Finite := by
    refine (Set.finite_Icc ⌊(θ₀ - 1 - s) / L⌋ ⌈(θ₀ + 1 - s) / L⌉).subset fun k hk => ?_
    have h1 := abs_le.1 (show |s + k * L - θ₀| ≤ 1 from hk)
    constructor
    · exact Int.cast_le (R := ℝ).1 ((Int.floor_le _).trans ((div_le_iff₀ hL).2 (by linarith [h1.1])))
    · exact Int.cast_le (R := ℝ).1 (((le_div_iff₀ hL).2 (by linarith [h1.2])).trans (Int.le_ceil _))
  have h2 : ((fun k : ℤ => s + k * L) '' {k : ℤ | |s + k * L - θ₀| ≤ 1} \ {θ₀})ᶜ ∈ 𝓝 θ₀ :=
    ((hfin.image _).sdiff).isClosed.compl_mem_nhds (by simp)
  filter_upwards [nhdsWithin_le_nhds h2, nhdsWithin_le_nhds (Metric.closedBall_mem_nhds θ₀ one_pos), self_mem_nhdsWithin]
    with θ a1 a2 a3 k e
  refine a1 ⟨⟨k, ?_, e.symm⟩, a3⟩
  rw [Metric.mem_closedBall, Real.dist_eq, e] at a2; exact a2

/-- **Generic Gowdy metrics on `T³`, two polarizations, true and false spikes included.** `P, Q, λ` are functions of `τ = -ln t` and
`θ` with period `Λ₀` in `θ`; `λ` satisfies (4) and (5) (`GowdySol`); the solution has the published expansions
(`GowdyExpansionNP`). The metric is `t^{-1/2} e^{-λ/2}(-dt² + dθ²) + t(e^P (dx + Q dy)² + e^{-P} dy²)`. Then in a continuous extension
of `(0,∞) × T³` no point outside `(0,∞) × T³` is a limit of points with `t → 0`. -/
theorem no_big_bang_point_generic_gowdy (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0)) {spikes : Finset ℝ}
    (Y : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j) (E : TorusChart Λ (Ioi 0) (gowdyτ P Q lam))
    {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  have low : ∀ θ, (∀ s ∈ spikes, ∀ k : ℤ, θ ≠ s + k * Λ 0) → LowBd P Pt Pθ Qt Qθ θ := fun θ hθ => by
    rcases Y.other θ hθ with ⟨ρ, T, E, va, φ, q, r, va', φ', q', r', h⟩ | ⟨A, B, At, Aθ, Bt, Bθ, hI, hD, ρ, T, E, va, φ, q, r, va', φ', q', r', h⟩
    · exact lowBd_of_lowExp h
    · exact lowBd_of_inv X.derivs hD hI (lowBd_of_lowExp h)
  refine no_big_bang_point_gowdyNP X (fun θ => ?_) hΛ E hq hqW
  by_cases hθ : ∀ s ∈ spikes, ∀ k : ℤ, θ ≠ s + k * Λ 0
  · exact .inl (low θ hθ)
  · push Not at hθ
    obtain ⟨s, hs, k, rfl⟩ := hθ
    obtain ⟨P₁, Q₁, A, B, At, Aθ, Bt, Bθ, hG, hI, hD, ρ, T, E, va, φ, q, r, va', φ', q', r', h, h0⟩ := Y.spike s hs k
    exact .inr ⟨wedgeBd_of_spike X.derivs hD hG hI h h0, (spikes_isolated (hΛ 0) spikes _).mono low⟩

/-- **Polarized case.** For `Q = 0` the metric is that of `no_big_bang_point_generic_polarized_gowdy`; velocities `|v| ≥ 1` on open sets
of angles are covered by that theorem, not by `no_big_bang_point_generic_gowdy`. -/
theorem no_big_bang_point_generic_polarized_gowdyτ {v φ : ℝ → ℝ} {τ₀ C : ℝ} (X : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C)
    (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0) (hΛ : ∀ j, 0 < Λ j)
    (E : TorusChart Λ (Ioi 0) (gowdyτ P (fun _ _ => 0) lam)) {q : V 3} (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε := by
  have e : gowdyτ P (fun _ _ => 0) lam = gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ := gowdyNP_zero _ _
  revert E; rw [e]; intro E hq hqW
  exact no_big_bang_point_generic_polarized_gowdy X hgen hΛ E hq hqW

end Flrw.Gen
