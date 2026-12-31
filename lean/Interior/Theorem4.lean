import Interior.Theorems

/-! # The selection step of Theorem 4 (INTERIOR_PROOF.md 7.2, steps 3 and 4), abstract form

The data depend on `θ = (p, v, σ, c_φ) ∈ Θ`, `dim Θ = dim E`, and on `f`. Steps 1 and 2 of 7.2 (the
change of coordinates and its regularity) are the hypotheses `ParamHyp`. -/

namespace Interior
open Metric Set

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {D : System Y E} {r C ε₁ : ℝ}

/-- State of the bootstrap at step `n`, for the orbit of `u`. -/
structure GoodAt (D : System Y E) (r ε₁ A' ε : ℝ) (u : Y) (n : ℕ) : Prop where
  mem : D.F^[n] u ∈ D.M
  small : ‖D.F^[n] u‖ ≤ ε₁
  bound : ‖D.F^[n] u‖ ≤ A' * ε * r ^ n
  stable : D.low (D.st (D.F^[n] u)) ≤ ε * r ^ n

namespace Hyp
variable (h : Hyp D r C ε₁)
include h

/-- Bootstrap 5.3 for a general start point: `u ∈ M`, `‖u‖ ≤ ε`, `‖(1-P)Πu‖ ≤ ε`. -/
theorem bootstrap_at (hr1 : r < 1) : ∃ A' ≥ 0, ∃ K ≥ 0, ∃ ε₀ > 0, ∀ ε, 0 ≤ ε → ε ≤ ε₀ →
    ∀ u ∈ D.M, ‖u‖ ≤ ε → D.low (D.st u) ≤ ε →
      (∀ n, (∀ j < n, ‖D.un (D.F^[j] u)‖ ≤ ε * r ^ j) → GoodAt D r ε₁ A' ε u n) ∧
      (∀ n, GoodAt D r ε₁ A' ε u n → ‖D.un (D.F^[n] u)‖ ≤ ε * r ^ n →
        ‖D.un (D.F^[n + 1] u) - D.A (D.un (D.F^[n] u))‖ ≤ K * ε * (ε * r ^ n)) := by
  have hr := h.r_pos
  have hC := h.C_nonneg
  set A' := 16 * C / r + 1 with hA'
  have hA'0 : 0 ≤ A' := by positivity
  have hA'1 : 1 ≤ A' := by rw [hA']; have : 0 ≤ 16 * C / r := by positivity
                           linarith
  set K₁ := (1 + C) * (C ^ 3 + C ^ 2) with hK₁
  have hK₁0 : 0 ≤ K₁ := by positivity
  obtain ⟨e1, he1, h1⟩ := exists_small A' h.ε₁_pos
  obtain ⟨e2, he2, h2⟩ := exists_small (C * A') (by norm_num : (0 : ℝ) < 1 / 2)
  obtain ⟨e3, he3, h3⟩ := exists_small (4 * K₁ * A') (by positivity : 0 < 3 * r / 4)
  refine ⟨A', hA'0, 4 * K₁ * A', by positivity, min e1 (min e2 e3), by positivity,
    fun ε hε0 hε u hu huε hst => ?_⟩
  replace h1 := h1 ε hε0 (hε.trans (min_le_left _ _))
  replace h2 := h2 ε hε0 (hε.trans ((min_le_right _ _).trans (min_le_left _ _)))
  replace h3 := h3 ε hε0 (hε.trans ((min_le_right _ _).trans (min_le_right _ _)))
  have hpow : ∀ n, r ^ n ≤ 1 := fun n => pow_le_one₀ hr.le hr1.le
  have hlow : ∀ n, GoodAt D r ε₁ A' ε u n → ‖D.un (D.F^[n] u)‖ ≤ ε * r ^ n →
      D.low (D.F^[n] u) ≤ 4 * (ε * r ^ n) := fun n hg hp => by
    have a1 := h.low_split hg.mem hg.small
    have a2 : C * D.low (D.F^[n] u) ≤ 1 / 2 := by
      have a3 : D.low (D.F^[n] u) ≤ A' * ε :=
        ((h.low_le _).trans hg.bound).trans (mul_le_of_le_one_right (by positivity) (hpow n))
      have a4 := mul_le_mul_of_nonneg_left a3 hC
      linarith
    have a6 := mul_le_mul_of_nonneg_right a2 (apply_nonneg D.low (D.F^[n] u))
    linarith [hg.stable]
  have hprod : ∀ n, GoodAt D r ε₁ A' ε u n → ‖D.un (D.F^[n] u)‖ ≤ ε * r ^ n →
      K₁ * (D.low (D.F^[n] u) * ‖D.F^[n] u‖) ≤ 4 * K₁ * A' * ε * (ε * r ^ n) :=
    fun n hg hp => by
      calc K₁ * (D.low (D.F^[n] u) * ‖D.F^[n] u‖)
          ≤ K₁ * (4 * (ε * r ^ n) * (A' * ε * 1)) := by
            gcongr
            · exact hlow n hg hp
            · exact hg.bound.trans (by gcongr; exact hpow n)
        _ = _ := by ring
  refine ⟨?_, fun n hg hp => ?_⟩
  · intro n
    induction n with
    | zero =>
      intro _
      have b1 : ‖u‖ ≤ A' * ε := huε.trans (le_mul_of_one_le_left hε0 hA'1)
      exact ⟨hu, b1.trans h1, by simpa using b1, by simpa using hst⟩
    | succ n ih =>
      intro hp
      have hg := ih fun j hj => hp j (by omega)
      have hpn := hp n (by omega)
      have b0 : 0 ≤ ε * r ^ n := by positivity
      have hb1 : ‖D.F^[n + 1] u‖ ≤ A' * ε * r ^ (n + 1) := by
        rw [Function.iterate_succ_apply']
        refine (h.top _ hg.small).trans ?_
        have b1 := mul_le_mul_of_nonneg_left hg.bound (by positivity : 0 ≤ r / 4)
        have b2 := mul_le_mul_of_nonneg_left (hlow n hg hpn) hC
        have b3 : 16 * C ≤ r * A' := by
          have : r * A' = 16 * C + r := by rw [hA']; field_simp
          linarith
        have b4 := mul_le_mul_of_nonneg_right b3 b0
        have b5 : 0 ≤ r * A' * (ε * r ^ n) := by positivity
        calc _ ≤ r / 4 * (A' * ε * r ^ n) + C * (4 * (ε * r ^ n)) := add_le_add b1 b2
          _ ≤ r * A' * (ε * r ^ n) := by linarith
          _ = _ := by ring
      refine ⟨by rw [Function.iterate_succ_apply']; exact h.M_inv _ hg.mem hg.small, ?_, hb1, ?_⟩
      · exact hb1.trans ((mul_le_of_le_one_right (by positivity) (hpow _)).trans h1)
      · rw [Function.iterate_succ_apply']
        refine (h.step hg.mem hg.small).2.trans ?_
        have b1 := mul_le_mul_of_nonneg_left hg.stable (by positivity : 0 ≤ r / 4)
        have b2 := hprod n hg hpn
        have b3 := mul_le_mul_of_nonneg_right h3 b0
        calc _ ≤ r / 4 * (ε * r ^ n) + 3 * r / 4 * (ε * r ^ n) := add_le_add b1 (b2.trans b3)
          _ = _ := by ring
  · rw [Function.iterate_succ_apply']
    exact (h.step hg.mem hg.small).1.trans (hprod n hg hp)

/-- Continuity of the unstable component of the iterates in a parameter. -/
lemma cont_un {Θ : Type*} [NormedAddCommGroup Θ] {v : Θ → Y} {T : Set Θ}
    (hv : ∀ b ∈ T, ∀ η > 0, ∃ δ > 0, ∀ b' ∈ T, ‖b' - b‖ < δ → D.low (v b' - v b) < η) (n : ℕ)
    (hs : ∀ j < n, ∀ b ∈ T, ‖D.F^[j] (v b)‖ ≤ ε₁) :
    ContinuousOn (fun b => D.un (D.F^[n] (v b))) T := by
  have hC := h.C_nonneg
  have key : ∀ n, (∀ j < n, ∀ b ∈ T, ‖D.F^[j] (v b)‖ ≤ ε₁) → ∀ b ∈ T, ∀ η > 0, ∃ δ > 0, ∀ b' ∈ T,
      ‖b' - b‖ < δ → D.low (D.F^[n] (v b') - D.F^[n] (v b)) < η := by
    intro n
    induction n with
    | zero => exact fun _ => hv
    | succ n ih =>
      intro hs b hb η hη
      obtain ⟨δ', hδ', h1⟩ := h.cont _ (hs n (by omega) b hb) η hη
      obtain ⟨δ, hδ, h2⟩ := ih (fun j hj => hs j (by omega)) b hb δ' hδ'
      refine ⟨δ, hδ, fun b' hb' hbb => ?_⟩
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      exact h1 _ (hs n (by omega) b' hb') (h2 b' hb' hbb)
  rw [Metric.continuousOn_iff]
  intro b hb η hη
  obtain ⟨δ, hδ, h1⟩ := key n hs b hb (η / (C * C + 1)) (by positivity)
  refine ⟨δ, hδ, fun b' hb' hbb => ?_⟩
  rw [dist_eq_norm] at hbb ⊢
  have h2 := h1 b' hb' hbb
  rw [lt_div_iff₀ (by positivity)] at h2
  have h4 := apply_nonneg D.low (D.F^[n] (v b') - D.F^[n] (v b))
  exact (h.un_sub_le _ _).trans_lt (lt_of_le_of_lt (by linarith) h2)

end Hyp

/-- The hypotheses on the data with parameters: the output of 7.2, steps 1 to 3. -/
structure ParamHyp {Θ V : Type*} [NormedAddCommGroup Θ] [NormedSpace ℝ Θ] [NormedAddCommGroup V]
    (D : System Y E) (u₀ : Θ → V → Y) (Λ : Θ ≃L[ℝ] E) (C' ε' : ℝ) : Prop where
  C_nonneg : 0 ≤ C'
  ε_pos : 0 < ε'
  mem : ∀ θ f, ‖θ‖ ≤ ε' → ‖f‖ ≤ ε' → u₀ θ f ∈ D.M                  -- `𝒞(u₀(θ)) = 0`
  size : ∀ θ f, ‖θ‖ ≤ ε' → ‖f‖ ≤ ε' → ‖u₀ θ f‖ ≤ C' * (‖θ‖ + ‖f‖)
  cont : ∀ f, ‖f‖ ≤ ε' → ∀ θ, ‖θ‖ ≤ ε' → ∀ η > 0, ∃ δ > 0, ∀ θ', ‖θ'‖ ≤ ε' → ‖θ' - θ‖ < δ →
    D.low (u₀ θ' f - u₀ θ f) < η
  lin : ∀ θ f, ‖θ‖ ≤ ε' → ‖f‖ ≤ ε' →
    ‖D.un (u₀ θ f) - Λ θ‖ ≤ C' * (‖f‖ + (‖θ‖ + ‖f‖) ^ 2)           -- `PΠu₀(θ) = 𝖫θ + Pf + O(ε²)`

/-- **Theorem 4, step 4.** For each small `f` there are parameters `θ = O(‖f‖)` such that the orbit of
`u₀(θ; f)` exists for all time and decays like `rⁿ`. -/
theorem theorem4 [FiniteDimensional ℝ E] {Θ V : Type*} [NormedAddCommGroup Θ] [NormedSpace ℝ Θ]
    [FiniteDimensional ℝ Θ] [NormedAddCommGroup V] (h : Hyp D r C ε₁) (hr1 : r < 1)
    {u₀ : Θ → V → Y} {Λ : Θ ≃L[ℝ] E} {C' ε' : ℝ} (hU : ParamHyp D u₀ Λ C' ε') :
    ∃ ε₀ > 0, ∃ K ≥ 0, ∀ f, ‖f‖ ≤ ε₀ → ∃ θ, ‖θ‖ ≤ K * ‖f‖ ∧
      ∀ n, D.F^[n] (u₀ θ f) ∈ D.M ∧ ‖D.F^[n] (u₀ θ f)‖ ≤ ε₁ ∧
        ‖D.F^[n] (u₀ θ f)‖ ≤ K * ‖f‖ * r ^ n := by
  have hr := h.r_pos
  have hC := h.C_nonneg
  have hC' := hU.C_nonneg
  obtain ⟨A', hA', K, hK, e0, he0, H⟩ := h.bootstrap_at hr1
  -- radius `R‖f‖` of the parameter ball, size `N‖f‖` of the data, `δ = ‖f‖` for the unstable part
  set ℓ := ‖(Λ.symm : E →L[ℝ] Θ)‖ with hℓ
  have hℓ0 : 0 ≤ ℓ := norm_nonneg _
  set R := ℓ * (1 + 2 * C') + 1 with hR
  have hR0 : 0 < R := by positivity
  set N := (1 + C + C * C) * (C' * (R + 1)) + 1 with hN
  have hN1 : 1 ≤ N := by rw [hN]; have : 0 ≤ (1 + C + C * C) * (C' * (R + 1)) := by positivity
                         linarith
  have hN0 : 0 < N := by linarith
  obtain ⟨e1, he1, h1⟩ := exists_small N he0
  obtain ⟨e2, he2, h2⟩ := exists_small R hU.ε_pos
  obtain ⟨e3, he3, h3⟩ := exists_small ((R + 1) ^ 2) one_pos
  obtain ⟨e4, he4, h4⟩ := exists_small (K * N ^ 2) (by positivity : 0 < 3 * r)
  refine ⟨min (min e1 e2) (min (min e3 e4) ε'), by have := hU.ε_pos; positivity, A' * N + R,
    by positivity, fun f hf => ?_⟩
  simp only [le_min_iff] at hf
  obtain ⟨⟨f1, f2⟩, ⟨f3, f4⟩, f5⟩ := hf
  set e := ‖f‖ with he
  have hee : 0 ≤ e := norm_nonneg f
  replace h1 := h1 e hee f1
  replace h2 := h2 e hee f2
  replace h3 := h3 e hee f3
  replace h4 := h4 e hee f4
  rcases hee.eq_or_lt with h0 | hepos
  · -- `f = 0`: solution 1 itself
    refine ⟨0, by rw [norm_zero, ← h0]; simp, fun n => ?_⟩
    have a1 := hU.size 0 f (by simpa using hU.ε_pos.le) f5
    rw [norm_zero, ← he, ← h0] at a1
    have a2 : u₀ 0 f = 0 := norm_le_zero_iff.1 (by simpa using a1)
    have a3 : D.F^[n] (u₀ 0 f) = 0 := by
      rw [a2]; exact Function.iterate_fixed h.F_zero n
    rw [a3, ← h0]; simpa using ⟨h.M_zero, h.ε₁_pos.le⟩
  have hθε : ∀ θ : Θ, ‖θ‖ ≤ R * e → ‖θ‖ ≤ ε' := fun θ hθ => hθ.trans h2
  have hsize : ∀ θ : Θ, ‖θ‖ ≤ R * e → ‖u₀ θ f‖ ≤ C' * (R + 1) * e := fun θ hθ => by
    refine (hU.size θ f (hθε θ hθ) f5).trans ?_
    rw [mul_assoc]; gcongr; linarith
  have hNe : (1 + C + C * C) * (C' * (R + 1) * e) ≤ N * e := by
    rw [hN]; linarith
  have hx0 : 0 ≤ C' * (R + 1) * e := by positivity
  have hCx : 0 ≤ (C + C * C) * (C' * (R + 1) * e) := by positivity
  have hsz : ∀ θ : Θ, ‖θ‖ ≤ R * e → ‖u₀ θ f‖ ≤ N * e := fun θ hθ =>
    (hsize θ hθ).trans (by linarith)
  have hun0 : ∀ v, ‖D.un v‖ ≤ C * (C * D.low v) := fun v => by
    have a1 := h.un_sub_le v 0
    have a2 : D.un (0 : Y) = 0 := by simp only [System.un, map_zero]
    rwa [a2, sub_zero, sub_zero] at a1
  have hstb : ∀ θ : Θ, ‖θ‖ ≤ R * e → D.low (D.st (u₀ θ f)) ≤ N * e := fun θ hθ => by
    have a1 : D.low (u₀ θ f) ≤ C' * (R + 1) * e := (h.low_le _).trans (hsize θ hθ)
    calc D.low (D.st (u₀ θ f)) ≤ D.low (D.Pr (u₀ θ f)) + ‖D.un (u₀ θ f)‖ := by
          refine (map_sub_le_add D.low _ _).trans ?_
          rw [h.e_norm]
      _ ≤ C * (C' * (R + 1) * e) + C * (C * (C' * (R + 1) * e)) := by
          refine add_le_add ((h.Pr_low _).trans ?_) ((hun0 _).trans ?_) <;> gcongr
      _ ≤ _ := by linarith
  have H' := fun θ hθ => H (N * e) (by positivity) h1 (u₀ θ f) (hU.mem θ f (hθε θ hθ) f5)
    (hsz θ hθ) (hstb θ hθ)
  set p : ℕ → Θ → E := fun n θ => D.un (D.F^[n] (u₀ θ f)) with hp
  have hpe : ∀ n θ, ‖p n θ‖ ≤ e * r ^ n → ‖D.un (D.F^[n] (u₀ θ f))‖ ≤ N * e * r ^ n :=
    fun n θ hn => hn.trans (by gcongr; exact le_mul_of_one_le_left hee hN1)
  have hgood : ∀ n, ∀ θ ∈ closedBall (0 : Θ) (R * e) ∩ KSet p (fun j => e * r ^ j) n, ∀ j ≤ n + 1,
      GoodAt D r ε₁ A' (N * e) (u₀ θ f) j := fun n θ hθ j hj =>
    (H' θ (by simpa using hθ.1)).1 j fun i hi => hpe i θ (hθ.2 i (by omega))
  have hcont0 : ∀ T : Set Θ, T ⊆ closedBall 0 (R * e) → ∀ b ∈ T, ∀ η > 0, ∃ δ > 0, ∀ b' ∈ T,
      ‖b' - b‖ < δ → D.low (u₀ b' f - u₀ b f) < η := fun T hT b hb η hη => by
    obtain ⟨δ, hδ, h5⟩ := hU.cont f f5 b (hθε b (by simpa using hT hb)) η hη
    exact ⟨δ, hδ, fun b' hb' => h5 b' (hθε b' (by simpa using hT hb'))⟩
  obtain ⟨θ, hθ, hθn⟩ := selection_param (brouwer Θ) D.A (ρ₀ := R * e) (m := 2 * C' * e) hr hepos
    (by positivity) h.A_expand p Λ (fun θ hθ => by
      refine (hU.lin θ f (hθε θ hθ) f5).trans ?_
      have a1 : (‖θ‖ + ‖f‖) ^ 2 ≤ e := by
        calc (‖θ‖ + ‖f‖) ^ 2 ≤ (R * e + e) ^ 2 := by gcongr
          _ = (R + 1) ^ 2 * e * e := by ring
          _ ≤ 1 * e := by gcongr
          _ = e := one_mul e
      calc C' * (‖f‖ + (‖θ‖ + ‖f‖) ^ 2) ≤ C' * (e + e) := by gcongr
        _ = _ := by ring)
    (by rw [hR]; nlinarith)
    (h.cont_un (hcont0 _ Subset.rfl) 0 fun j hj => absurd hj (Nat.not_lt_zero j))
    (fun n => h.cont_un (hcont0 _ inter_subset_left) (n + 1) fun j hj θ hθ =>
      (hgood n θ hθ j hj.le).small)
    (fun n θ hθ => by
      refine ((H' θ (by simpa using hθ.1)).2 n (hgood n θ hθ n (by omega))
        (hpe n θ (hθ.2 n le_rfl))).trans ?_
      calc K * (N * e) * (N * e * r ^ n) = K * N ^ 2 * e * (e * r ^ n) := by ring
        _ ≤ 3 * r * (e * r ^ n) := by gcongr
        _ = _ := by ring)
  have hG : ∀ n, GoodAt D r ε₁ A' (N * e) (u₀ θ f) n := fun n =>
    (H' θ hθ).1 n fun j _ => hpe j θ (hθn j)
  refine ⟨θ, hθ.trans (by gcongr; have : 0 ≤ A' * N := by positivity
                          linarith), fun n => ⟨(hG n).mem, (hG n).small, (hG n).bound.trans ?_⟩⟩
  rw [← mul_assoc]
  gcongr
  linarith

end Interior
