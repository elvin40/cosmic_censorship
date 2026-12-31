import Mathlib

/-! # Selection of the unstable component in discrete time (INTERIOR_PROOF.md, Section 5.4)

The text uses the Brouwer degree. Here only Brouwer's fixed point theorem on closed balls is used
(together with the Tietze extension theorem, which is in Mathlib). -/

namespace Interior
open Metric Set

/-- Brouwer's fixed point theorem for the closed balls of `E`. It is not in Mathlib (Dec 2026).
It is proved in `Interior/Brouwer.lean`. -/
def BrouwerProperty (E : Type*) [NormedAddCommGroup E] : Prop :=
  ∀ (R : ℝ), 0 < R → ∀ φ : E → E, ContinuousOn φ (closedBall 0 R) →
    MapsTo φ (closedBall 0 R) (closedBall 0 R) → ∃ x ∈ closedBall (0 : E) R, φ x = x

/-- The set `𝒦_n` of 5.4: parameters whose orbit satisfies the bound up to step `n`. -/
def KSet {Θ E : Type*} [NormedAddCommGroup E] (p : ℕ → Θ → E) (R : ℕ → ℝ) (n : ℕ) : Set Θ :=
  {b | ∀ j ≤ n, ‖p j b‖ ≤ R j}

lemma KSet_succ {Θ E : Type*} [NormedAddCommGroup E] (p : ℕ → Θ → E) (R : ℕ → ℝ) (n : ℕ) :
    KSet p R (n + 1) = KSet p R n ∩ p (n + 1) ⁻¹' closedBall 0 (R (n + 1)) := by
  ext b
  simp only [KSet, Set.mem_ofPred_eq, mem_inter_iff, mem_preimage, mem_closedBall, dist_zero_right]
  constructor
  · exact fun h => ⟨fun j hj => h j (by omega), h _ le_rfl⟩
  · rintro ⟨h, h'⟩ j hj
    rcases Nat.lt_or_ge n j with h1 | h1
    · obtain rfl : j = n + 1 := by omega
      exact h'
    · exact h j h1

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
variable {Θ : Type*} [NormedAddCommGroup Θ] [NormedSpace ℝ Θ] [FiniteDimensional ℝ Θ]

omit [NormedSpace ℝ Θ] [FiniteDimensional ℝ Θ] in
/-- Tietze extension with the same bound, for maps between finite-dimensional spaces. -/
lemma tietze_bound {S : Set Θ} (hS : IsClosed S) {φ : Θ → E} (hφ : ContinuousOn φ S) {R : ℝ}
    (hR : 0 ≤ R) (hb : ∀ b ∈ S, ‖φ b‖ ≤ R) :
    ∃ g : Θ → E, Continuous g ∧ (∀ b, ‖g b‖ ≤ R) ∧ ∀ b ∈ S, g b = φ b := by
  let f : BoundedContinuousFunction S E :=
    BoundedContinuousFunction.ofNormedAddCommGroup (fun b => φ b)
      (continuousOn_iff_continuous_domRestrict.1 hφ) R fun b => hb b b.2
  obtain ⟨g, hgn, hgf⟩ := BoundedContinuousFunction.exists_norm_eq_domRestrict_eq hS ℝ f
  exact ⟨g, g.continuous, fun b => (g.norm_coe_le_norm b).trans (hgn.trans_le
      (BoundedContinuousFunction.norm_ofNormedAddCommGroup_le _ hR _)), fun b hb =>
    congrArg (fun F : BoundedContinuousFunction S E => F ⟨b, hb⟩) hgf⟩

/-- **Selection lemma with parameters** (5.4, and 7.2 step 4). `p n θ` is the unstable component after
`n` steps, `A` is the linear expansion on `E`. The start map `p 0` is close to a linear isomorphism
`Λ` on the ball `|θ| ≤ ρ₀`, and the ball is large enough. -/
theorem selection_param (hB : BrouwerProperty Θ) (A : E →ₗ[ℝ] E) {r δ ρ₀ m : ℝ} (hr : 0 < r)
    (hδ : 0 < δ) (hρ₀ : 0 < ρ₀) (hA : ∀ x, 4 * r * ‖x‖ ≤ ‖A x‖) (p : ℕ → Θ → E) (Λ : Θ ≃L[ℝ] E)
    (h0 : ∀ θ, ‖θ‖ ≤ ρ₀ → ‖p 0 θ - Λ θ‖ ≤ m)
    (hball : ‖(Λ.symm : E →L[ℝ] Θ)‖ * (δ + m) ≤ ρ₀)
    (hc0 : ContinuousOn (p 0) (closedBall 0 ρ₀))
    (hc : ∀ n, ContinuousOn (p (n + 1)) (closedBall 0 ρ₀ ∩ KSet p (fun j => δ * r ^ j) n))
    (hg : ∀ n, ∀ θ ∈ closedBall (0 : Θ) ρ₀ ∩ KSet p (fun j => δ * r ^ j) n,
      ‖p (n + 1) θ - A (p n θ)‖ ≤ 3 * (δ * r ^ (n + 1))) :
    ∃ θ, ‖θ‖ ≤ ρ₀ ∧ ∀ n, ‖p n θ‖ ≤ δ * r ^ n := by
  set R : ℕ → ℝ := fun j => δ * r ^ j with hR
  have hRpos : ∀ n, 0 < R n := fun n => by positivity
  -- `A` is invertible
  have hinj : Function.Injective A := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro x hx
    have := hA x
    rw [hx, norm_zero] at this
    exact norm_le_zero_iff.1 (by nlinarith [norm_nonneg x])
  let B : E ≃ₗ[ℝ] E := LinearEquiv.ofInjectiveEndo A hinj
  have hAB : ∀ y, A (B.symm y) = y := fun y => B.apply_symm_apply y
  have hBc : Continuous B.symm := B.symm.toLinearMap.continuous_of_finiteDimensional
  set K : ℕ → Set Θ := fun n => closedBall 0 ρ₀ ∩ KSet p R n with hK
  have hKs : ∀ n, K (n + 1) = K n ∩ p (n + 1) ⁻¹' closedBall 0 (R (n + 1)) := fun n => by
    simp only [hK, KSet_succ, inter_assoc]
  have hK0 : K 0 = closedBall 0 ρ₀ ∩ p 0 ⁻¹' closedBall 0 (R 0) := by
    ext b; simp [hK, KSet]
  -- the sets are closed
  have hcl : ∀ n, IsClosed (K n) := by
    intro n
    induction n with
    | zero => rw [hK0]; exact hc0.preimage_isClosed_of_isClosed isClosed_closedBall isClosed_closedBall
    | succ n ih => rw [hKs]; exact (hc n).preimage_isClosed_of_isClosed ih isClosed_closedBall
  -- continuity of `p n` on `K n`
  have hc' : ∀ n, ContinuousOn (p n) (K n) := by
    intro n
    cases n with
    | zero => exact hc0.mono inter_subset_left
    | succ n => exact (hc n).mono (by rw [hKs]; exact inter_subset_left)
  -- the key induction: `p n` meets every continuous map into the ball
  have key : ∀ n, ∀ φ : Θ → E, ContinuousOn φ (K n) → (∀ b ∈ K n, ‖φ b‖ ≤ R n) →
      ∃ b ∈ K n, p n b = φ b := by
    intro n
    induction n with
    | zero =>
      intro φ hφ hφb
      obtain ⟨g, hgc, hgb, hgφ⟩ := tietze_bound (hcl 0) hφ (hRpos 0).le hφb
      obtain ⟨b, hb, hb'⟩ := hB ρ₀ hρ₀ (fun θ => Λ.symm (g θ - (p 0 θ - Λ θ)))
        (Λ.symm.continuous.comp_continuousOn (hgc.continuousOn.sub
          (hc0.sub Λ.continuous.continuousOn))) fun θ hθ => by
          rw [mem_closedBall, dist_zero_right] at hθ ⊢
          refine ((Λ.symm : E →L[ℝ] Θ).le_opNorm _).trans (le_trans ?_ hball)
          gcongr
          have := hgb θ
          simp only [hR, pow_zero, mul_one] at this
          exact (norm_sub_le _ _).trans (add_le_add this (h0 θ hθ))
      have hpb : p 0 b = g b := by
        have := congrArg Λ hb'
        rw [Λ.apply_symm_apply, eq_comm, eq_sub_iff_add_eq] at this
        simpa using this
      have hbK : b ∈ K 0 := by rw [hK0]; exact ⟨hb, by simpa [hpb] using hgb b⟩
      exact ⟨b, hbK, hpb.trans (hgφ b hbK)⟩
    | succ n ih =>
      intro φ hφ hφb
      obtain ⟨g, hgc, hgb, hgφ⟩ := tietze_bound (hcl (n + 1)) hφ (hRpos _).le hφb
      obtain ⟨b, hb, hpb⟩ := ih (fun b => B.symm (g b - (p (n + 1) b - A (p n b))))
        (hBc.comp_continuousOn (hgc.continuousOn.sub ((hc n).sub
          (A.continuous_of_finiteDimensional.comp_continuousOn (hc' n)))))
        (fun b hb => by
          have h1 := hA (B.symm (g b - (p (n + 1) b - A (p n b))))
          rw [hAB] at h1
          have h2 := (norm_sub_le (g b) (p (n + 1) b - A (p n b))).trans
            (add_le_add (hgb b) (hg n b hb))
          have h3 : 4 * r * ‖B.symm (g b - (p (n + 1) b - A (p n b)))‖ ≤ 4 * r * R n := by
            refine h1.trans (h2.trans (le_of_eq ?_))
            simp only [hR]; ring
          exact le_of_mul_le_mul_left h3 (by positivity))
      have hpb' : p (n + 1) b = g b := by
        have := congrArg A hpb
        rw [hAB, eq_sub_iff_add_eq] at this
        simpa using this
      have hbK : b ∈ K (n + 1) := by
        rw [hKs]; exact ⟨hb, by simpa [hpb'] using hgb b⟩
      exact ⟨b, hbK, hpb'.trans (hgφ b hbK)⟩
  -- nested compact sets
  have hne : (⋂ n, K n).Nonempty := by
    refine IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed _
      (fun n => by rw [hKs]; exact inter_subset_left) (fun n => ?_)
      ((isCompact_closedBall _ _).of_isClosed_subset (hcl 0) inter_subset_left) hcl
    obtain ⟨b, hb, _⟩ := key n (fun _ => 0) continuousOn_const (fun _ _ => by
      simpa using (hRpos n).le)
    exact ⟨b, hb⟩
  obtain ⟨b, hb⟩ := hne
  exact ⟨b, by simpa using (mem_iInter.1 hb 0).1, fun n => (mem_iInter.1 hb n).2 n le_rfl⟩

/-- **Selection lemma**, the case `p 0 b = b` of 5.4. The text has the error bound 1/2 in place of 3. -/
theorem selection (hB : BrouwerProperty E) (A : E →ₗ[ℝ] E) {r δ : ℝ} (hr : 0 < r) (hδ : 0 < δ)
    (hA : ∀ x, 4 * r * ‖x‖ ≤ ‖A x‖) (p : ℕ → E → E) (h0 : ∀ b, p 0 b = b)
    (hc : ∀ n, ContinuousOn (p (n + 1)) (KSet p (fun j => δ * r ^ j) n))
    (hg : ∀ n, ∀ b ∈ KSet p (fun j => δ * r ^ j) n,
      ‖p (n + 1) b - A (p n b)‖ ≤ 3 * (δ * r ^ (n + 1))) :
    ∃ b, ∀ n, ‖p n b‖ ≤ δ * r ^ n := by
  obtain ⟨b, -, hb⟩ := selection_param hB A (ρ₀ := δ) (m := 0) hr hδ hδ hA p
    (ContinuousLinearEquiv.refl ℝ E) (fun θ _ => by rw [h0]; simp)
    (by
      rw [add_zero]
      refine mul_le_of_le_one_left hδ.le ?_
      exact ContinuousLinearMap.norm_id_le)
    (continuousOn_id.congr fun b _ => h0 b)
    (fun n => (hc n).mono inter_subset_right) (fun n θ hθ => hg n θ hθ.2)
  exact ⟨b, hb⟩

end Interior
