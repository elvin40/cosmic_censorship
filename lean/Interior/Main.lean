import Interior.Steps
import Interior.Selection

/-! # Proofs of the abstract theorems, with Brouwer's theorem as an explicit argument `hB` -/

namespace Interior
open Metric Set

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {D : System Y E} {r C ε₁ : ℝ}

lemma orbit_succ (f : Y) (b : E) (n : ℕ) : D.orbit f b (n + 1) = D.F (D.orbit f b n) :=
  Function.iterate_succ_apply' _ _ _

/-- State of the bootstrap at step `n`. -/
structure Good (D : System Y E) (r ε₁ A' ε : ℝ) (f : Y) (b : E) (n : ℕ) : Prop where
  mem : D.orbit f b n ∈ D.M
  small : ‖D.orbit f b n‖ ≤ ε₁
  bound : ‖D.orbit f b n‖ ≤ A' * ε * r ^ n
  stable : D.low (D.st (D.orbit f b n)) ≤ ε * r ^ n

namespace Hyp

lemma e_bound [FiniteDimensional ℝ E] (D : System Y E) : ∃ c ≥ 0, ∀ p, ‖D.e p‖ ≤ c * ‖p‖ :=
  ⟨_, norm_nonneg (LinearMap.toContinuousLinearMap D.e),
    fun p => (LinearMap.toContinuousLinearMap D.e).le_opNorm p⟩

variable (h : Hyp D r C ε₁)
include h

lemma adm_add {f : Y} (hf : D.Adm f) (b : E) :
    D.Pr (f + D.e b) = f + D.e b ∧ D.P (f + D.e b) = b := by
  rw [map_add, map_add, hf.1, hf.2, h.e_Z, h.P_e, zero_add]; exact ⟨rfl, rfl⟩

lemma orbit_zero_split {f : Y} (hf : D.Adm f) {b : E} (hs : ‖f + D.e b‖ ≤ ε₁) :
    D.Pr (D.orbit f b 0) = f + D.e b ∧ D.un (D.orbit f b 0) = b ∧ D.st (D.orbit f b 0) = f := by
  have h1 : D.Pr (D.orbit f b 0) = f + D.e b := h.Pr_Psi _ (h.adm_add hf b).1 hs
  have h2 : D.un (D.orbit f b 0) = b := by rw [System.un, h1, (h.adm_add hf b).2]
  exact ⟨h1, h2, by rw [System.st, h1, h2, add_sub_cancel_right]⟩

/-- **Bootstrap, 5.3.** All constants are chosen before `ε`, `f`, `b`. -/
theorem bootstrap [FiniteDimensional ℝ E] (hr1 : r < 1) : ∃ A' ≥ 0, ∃ K ≥ 0, ∃ ε₀ > 0, ∀ ε, 0 ≤ ε → ε ≤ ε₀ →
    ∀ f, D.Adm f → ‖f‖ ≤ ε → ∀ b : E, ‖b‖ ≤ ε →
      ‖f + D.e b‖ ≤ ε₁ ∧ C * (2 * (A' * ε)) ≤ 1 / 2 ∧ K * ε ≤ 3 * r ∧
      (∀ n, (∀ j < n, ‖D.un (D.orbit f b j)‖ ≤ ε * r ^ j) → Good D r ε₁ A' ε f b n) ∧
      (∀ n, Good D r ε₁ A' ε f b n → ‖D.un (D.orbit f b n)‖ ≤ ε * r ^ n →
        ‖D.un (D.orbit f b (n + 1)) - D.A (D.un (D.orbit f b n))‖ ≤ K * ε * (ε * r ^ n)) := by
  have hr := h.r_pos
  have hC := h.C_nonneg
  obtain ⟨Ce, hCe, hCeb⟩ := e_bound D
  set A' := 16 * C / r + 2 * (1 + Ce) with hA'
  have hA'0 : 0 ≤ A' := by positivity
  set K₁ := (1 + C) * (C ^ 3 + C ^ 2) with hK₁
  have hK₁0 : 0 ≤ K₁ := by positivity
  obtain ⟨e1, he1, h1⟩ := exists_small A' h.ε₁_pos
  obtain ⟨e2, he2, h2⟩ := exists_small (C * (2 * A')) (by norm_num : (0 : ℝ) < 1 / 2)
  obtain ⟨e3, he3, h3⟩ := exists_small (4 * K₁ * A') (by positivity : 0 < 3 * r / 4)
  obtain ⟨e4, he4, h4⟩ := exists_small (C * (1 + Ce)) one_pos
  refine ⟨A', hA'0, 4 * K₁ * A', by positivity, min (min e1 e2) (min e3 e4),
    by positivity, fun ε hε0 hε f hf hfε b hb => ?_⟩
  replace h1 := h1 ε hε0 (hε.trans ((min_le_left _ _).trans (min_le_left _ _)))
  replace h2 := h2 ε hε0 (hε.trans ((min_le_left _ _).trans (min_le_right _ _)))
  replace h3 := h3 ε hε0 (hε.trans ((min_le_right _ _).trans (min_le_left _ _)))
  replace h4 := h4 ε hε0 (hε.trans ((min_le_right _ _).trans (min_le_right _ _)))
  have hpow : ∀ n, r ^ n ≤ 1 := fun n => pow_le_one₀ hr.le hr1.le
  have hz : ‖f + D.e b‖ ≤ (1 + Ce) * ε := by
    refine (norm_add_le _ _).trans ?_
    have := (hCeb b).trans (mul_le_mul_of_nonneg_left hb hCe)
    linarith
  have hCA : (1 + Ce) * ε ≤ A' * ε := by
    refine mul_le_mul_of_nonneg_right ?_ hε0
    have : 0 ≤ 16 * C / r := by positivity
    linarith
  have hzε : ‖f + D.e b‖ ≤ ε₁ := hz.trans (hCA.trans h1)
  -- `‖u‖_{k-1} ≤ 4 ε rⁿ`
  have hlow : ∀ n, Good D r ε₁ A' ε f b n → ‖D.un (D.orbit f b n)‖ ≤ ε * r ^ n →
      D.low (D.orbit f b n) ≤ 4 * (ε * r ^ n) := fun n hg hp => by
    have a1 := h.low_split hg.mem hg.small
    have a2 : C * D.low (D.orbit f b n) ≤ 1 / 2 := by
      have a3 : D.low (D.orbit f b n) ≤ A' * ε :=
        ((h.low_le _).trans hg.bound).trans (mul_le_of_le_one_right (by positivity) (hpow n))
      have a4 := mul_le_mul_of_nonneg_left a3 hC
      have a5 : 0 ≤ C * (A' * ε) := by positivity
      linarith
    have a6 := mul_le_mul_of_nonneg_right a2 (apply_nonneg D.low (D.orbit f b n))
    linarith [hg.stable]
  have hprod : ∀ n, Good D r ε₁ A' ε f b n → ‖D.un (D.orbit f b n)‖ ≤ ε * r ^ n →
      K₁ * (D.low (D.orbit f b n) * ‖D.orbit f b n‖) ≤ 4 * K₁ * A' * ε * (ε * r ^ n) :=
    fun n hg hp => by
      calc K₁ * (D.low (D.orbit f b n) * ‖D.orbit f b n‖)
          ≤ K₁ * (4 * (ε * r ^ n) * (A' * ε * 1)) := by
            gcongr
            · exact hlow n hg hp
            · exact hg.bound.trans (by gcongr; exact hpow n)
        _ = _ := by ring
  refine ⟨hzε, by linarith, by linarith, ?_, fun n hg hp => ?_⟩
  · intro n
    induction n with
    | zero =>
      intro _
      obtain ⟨a1, a2, a3⟩ := h.orbit_zero_split hf hzε
      have hZ := (h.adm_add hf b).1
      have hb0 : ‖D.orbit f b 0‖ ≤ A' * ε := by
        have b1 := h.Psi_quad _ hZ hzε
        have b2 : ‖D.orbit f b 0‖ ≤ ‖f + D.e b‖ + ‖D.Psi (f + D.e b) - (f + D.e b)‖ := by
          have := norm_add_le (f + D.e b) (D.Psi (f + D.e b) - (f + D.e b))
          rwa [add_sub_cancel] at this
        have b3 : C * ‖f + D.e b‖ ^ 2 ≤ (1 + Ce) * ε := by
          calc C * ‖f + D.e b‖ ^ 2 ≤ C * ((1 + Ce) * ε) ^ 2 := by gcongr
            _ = C * (1 + Ce) * ε * ((1 + Ce) * ε) := by ring
            _ ≤ 1 * ((1 + Ce) * ε) := by gcongr
            _ = _ := one_mul _
        have b4 : 0 ≤ 16 * C / r * ε := by positivity
        have b5 : A' * ε = 16 * C / r * ε + 2 * ((1 + Ce) * ε) := by rw [hA']; ring
        linarith
      exact ⟨h.Psi_M _ hZ hzε, hb0.trans h1, by simpa using hb0,
        by rw [a3]; simpa using (h.low_le f).trans hfε⟩
    | succ n ih =>
      intro hp
      have hg := ih fun j hj => hp j (by omega)
      have hpn := hp n (by omega)
      have b0 : 0 ≤ ε * r ^ n := by positivity
      have hb1 : ‖D.orbit f b (n + 1)‖ ≤ A' * ε * r ^ (n + 1) := by
        rw [orbit_succ]
        refine (h.top _ hg.small).trans ?_
        have b1 := mul_le_mul_of_nonneg_left hg.bound (by positivity : 0 ≤ r / 4)
        have b2 := mul_le_mul_of_nonneg_left (hlow n hg hpn) hC
        have b3 : 16 * C ≤ r * A' := by
          have : r * A' = 16 * C + r * (2 * (1 + Ce)) := by rw [hA']; field_simp
          rw [this]; have : 0 ≤ r * (2 * (1 + Ce)) := by positivity
          linarith
        have b4 := mul_le_mul_of_nonneg_right b3 b0
        have b5 : 0 ≤ r * A' * (ε * r ^ n) := by positivity
        calc _ ≤ r / 4 * (A' * ε * r ^ n) + C * (4 * (ε * r ^ n)) := add_le_add b1 b2
          _ ≤ r * A' * (ε * r ^ n) := by linarith
          _ = _ := by ring
      refine ⟨by rw [orbit_succ]; exact h.M_inv _ hg.mem hg.small, ?_, hb1, ?_⟩
      · exact hb1.trans ((mul_le_of_le_one_right (by positivity) (hpow _)).trans h1)
      · rw [orbit_succ]
        refine (h.step hg.mem hg.small).2.trans ?_
        have b1 := mul_le_mul_of_nonneg_left hg.stable (by positivity : 0 ≤ r / 4)
        have b2 := hprod n hg hpn
        have b3 := mul_le_mul_of_nonneg_right h3 b0
        calc _ ≤ r / 4 * (ε * r ^ n) + 3 * r / 4 * (ε * r ^ n) := by
              refine add_le_add b1 (b2.trans b3)
          _ = _ := by ring
  · rw [orbit_succ]
    exact (h.step hg.mem hg.small).1.trans (hprod n hg hp)

/-- Continuity of `b ↦ u_n(b)` in the norm of `X^{k-1}`, on a set where the iterates stay small. -/
lemma cont_orbit [FiniteDimensional ℝ E] {f : Y} (hf : D.Adm f) {T : Set E}
    (hz : ∀ b ∈ T, ‖f + D.e b‖ ≤ ε₁) {a : ℝ} (ha : C * (2 * a) ≤ 1 / 2)
    (h0 : ∀ b ∈ T, ‖D.orbit f b 0‖ ≤ a) :
    ∀ n, (∀ j ≤ n, ∀ b ∈ T, ‖D.orbit f b j‖ ≤ ε₁) → ∀ b ∈ T, ∀ η > 0, ∃ δ > 0, ∀ b' ∈ T,
      ‖b' - b‖ < δ → D.low (D.orbit f b' n - D.orbit f b n) < η := by
  intro n
  induction n with
  | zero =>
    intro hs b hb η hη
    refine ⟨η / 2, by positivity, fun b' hb' hbb => ?_⟩
    have h1 := h.Psi_lip (h.adm_add hf b').1 (h.adm_add hf b).1 (hz b' hb') (hz b hb)
      (hs 0 le_rfl b' hb') (hs 0 le_rfl b hb) ((mul_le_mul_of_nonneg_left
        (add_le_add (h0 b' hb') (h0 b hb)) h.C_nonneg).trans (by linarith))
    have h2 : f + D.e b' - (f + D.e b) = D.e (b' - b) := by rw [map_sub]; abel
    rw [h2, h.e_norm] at h1
    exact h1.trans_lt (by linarith)
  | succ n ih =>
    intro hs b hb η hη
    obtain ⟨δ', hδ', h1⟩ := h.cont _ (hs n (by omega) b hb) η hη
    obtain ⟨δ, hδ, h2⟩ := ih (fun j hj => hs j (by omega)) b hb δ' hδ'
    refine ⟨δ, hδ, fun b' hb' hbb => ?_⟩
    rw [orbit_succ, orbit_succ]
    exact h1 _ (hs n (by omega) b' hb') (h2 b' hb' hbb)

lemma un_sub_le (u u' : Y) : ‖D.un u - D.un u'‖ ≤ C * (C * D.low (u - u')) := by
  have h1 : D.un u - D.un u' = D.P (D.Pr (u - u')) := by simp only [System.un, map_sub]
  rw [h1]
  exact (h.P_low _ (h.Pr_idem _)).trans (mul_le_mul_of_nonneg_left (h.Pr_low _) h.C_nonneg)

/-- **Theorem 3 (i).** -/
theorem existence_of_brouwer [FiniteDimensional ℝ E] (hr1 : r < 1) (hB : BrouwerProperty E) :
    Existence D r ε₁ := by
  have hr := h.r_pos
  have hC := h.C_nonneg
  obtain ⟨A', hA', K, hK, ε₀, hε₀, H⟩ := h.bootstrap hr1
  refine ⟨ε₀, hε₀, A' + K / r, by positivity, fun f hf hfε => ?_⟩
  rcases eq_or_ne f 0 with rfl | hf0
  · -- the text divides by `δ_*`, which is 0 for `f = 0`; this case is separate
    have h0 : ∀ n, D.orbit 0 0 n = 0 := fun n => by
      induction n with
      | zero => show D.Psi (0 + D.e 0) = 0; rw [map_zero, add_zero, h.Psi_zero]
      | succ n ih => rw [orbit_succ, ih, h.F_zero]
    exact ⟨0, by simp, fun n => by
      rw [h0 n]; simpa using ⟨h.M_zero, h.ε₁_pos.le⟩⟩
  set ε := ‖f‖ with hεdef
  have hε : 0 < ε := norm_pos_iff.2 hf0
  replace H := fun b hb => H ε hε.le hfε f hf le_rfl b hb
  set p : ℕ → E → E := fun n b => D.un (D.orbit f b n) with hp
  have hp0 : ∀ b, ‖b‖ ≤ ε → p 0 b = b := fun b hb => (h.orbit_zero_split hf (H b hb).1).2.1
  -- outside the ball the selection lemma needs `p 0 b = b`; redefine `p 0`
  set p' : ℕ → E → E := fun n => if n = 0 then id else p n with hp'
  have hpp : ∀ n b, ‖b‖ ≤ ε → p' n b = p n b := fun n b hb => by
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [hp', hp0 b hb]
    · simp [hp', hn.ne']
  set KK := KSet p' (fun j => ε * r ^ j) with hKK
  have hKb : ∀ n, ∀ b ∈ KK n, ‖b‖ ≤ ε := fun n b hb => by simpa [hp'] using hb 0 (Nat.zero_le n)
  have hKp : ∀ n, ∀ b ∈ KK n, ∀ j ≤ n, ‖p j b‖ ≤ ε * r ^ j := fun n b hb j hj => by
    rw [← hpp j b (hKb n b hb)]; exact hb j hj
  have hgood : ∀ n, ∀ b ∈ KK n, ∀ j ≤ n + 1, Good D r ε₁ A' ε f b j := fun n b hb j hj =>
    (H b (hKb n b hb)).2.2.2.1 j fun i hi => hKp n b hb i (by omega)
  obtain ⟨b, hb⟩ := selection hB D.A hr hε h.A_expand p' (fun b => by simp [hp'])
    (fun n => by
      refine ContinuousOn.congr (f := p (n + 1)) ?_ fun b hb => hpp _ b (hKb n b hb)
      rw [Metric.continuousOn_iff]
      intro b hb η hη
      have ha := (H b (hKb n b hb)).2.1
      obtain ⟨δ, hδ, h1⟩ := h.cont_orbit hf (T := KK n) (fun b hb => (H b (hKb n b hb)).1) ha
        (fun b hb => by simpa using (hgood n b hb 0 (by omega)).bound) (n + 1)
        (fun j hj b hb => (hgood n b hb j hj).small) b hb (η / (C * C + 1)) (by positivity)
      refine ⟨δ, hδ, fun b' hb' hbb => ?_⟩
      rw [dist_eq_norm] at hbb ⊢
      have h2 := h1 b' hb' hbb
      rw [lt_div_iff₀ (by positivity)] at h2
      have h3 := h.un_sub_le (D.orbit f b' (n + 1)) (D.orbit f b (n + 1))
      have h4 := apply_nonneg D.low (D.orbit f b' (n + 1) - D.orbit f b (n + 1))
      refine h3.trans_lt (lt_of_le_of_lt ?_ h2)
      linarith)
    (fun n b hb => by
      rw [hpp _ b (hKb n b hb), hpp _ b (hKb n b hb)]
      have h1 := (H b (hKb n b hb)).2.2.2.2 n (hgood n b hb n (by omega)) (hKp n b hb n le_rfl)
      have h2 := (H b (hKb n b hb)).2.2.1
      refine h1.trans ?_
      calc K * ε * (ε * r ^ n) ≤ 3 * r * (ε * r ^ n) := by gcongr
        _ = _ := by ring)
  have hbK : ∀ n, b ∈ KK n := fun n j _ => hb j
  have hbε := hKb 0 b (hbK 0)
  have hG : ∀ n, Good D r ε₁ A' ε f b n := fun n => hgood n b (hbK n) n (by omega)
  refine ⟨b, ?_, fun n => ⟨(hG n).mem, (hG n).small, (hG n).bound.trans ?_⟩⟩
  · -- `|b| ≤ C ε²`
    have h1 := tail_bound (a := fun n => ‖p n b‖) (B := ε) (κ := K / r * ε ^ 2) hr (by positivity)
      (fun n => by
        have h2 := (H b hbε).2.2.2.2 n (hG n) (hKp n b (hbK n) n le_rfl)
        have h3 := h.A_expand (p n b)
        have h4 := norm_sub_norm_le (D.A (p n b)) (p (n + 1) b)
        rw [norm_sub_rev] at h4
        have h5 : r * (K / r * ε ^ 2 * r ^ n) = K * ε * (ε * r ^ n) := by field_simp
        rw [h5]
        have h6 : ‖p (n + 1) b - D.A (p n b)‖ ≤ K * ε * (ε * r ^ n) := h2
        linarith) (fun n => hKp n b (hbK n) n le_rfl)
    simp only [hp0 b hbε] at h1
    refine h1.trans ?_
    gcongr
    linarith
  · gcongr
    have : 0 ≤ K / r := by positivity
    linarith

/-- **Theorem 3 (ii), uniqueness and Lipschitz dependence.** No topology is used. -/
theorem lipschitz [FiniteDimensional ℝ E] (hr1 : r < 1) {low2 : Seminorm ℝ Y}
    (h' : DiffHyp D low2 r C ε₁) : Lipschitz D r := by
  intro K hK
  have hr := h.r_pos
  have hC := h.C_nonneg
  obtain ⟨Ce, hCe, hCeb⟩ := e_bound D
  set K₂ := (1 + C) * (2 * C ^ 3 + 2 * C ^ 2) + 2 * C ^ 2 with hK₂
  have hK₂0 : 0 ≤ K₂ := by positivity
  -- `η` depends on `C, r` only
  obtain ⟨η, hη, hηC⟩ := exists_small C (by positivity : 0 < r / 8)
  replace hηC := hηC η hη.le le_rfl
  set κ := K₂ * K / (η * r) with hκ
  have hκ0 : 0 ≤ κ := by positivity
  obtain ⟨e1, he1, h1⟩ := exists_small K h.ε₁_pos
  obtain ⟨e2, he2, h2⟩ := exists_small (1 + Ce * K) h.ε₁_pos
  obtain ⟨e3, he3, h3⟩ := exists_small (C * (2 * K)) (by norm_num : (0 : ℝ) < 1 / 2)
  obtain ⟨e4, he4, h4⟩ := exists_small (K₂ * K * (1 + η)) (by positivity : 0 < η * r / 8)
  obtain ⟨e5, he5, h5⟩ := exists_small (C * κ * (2 * η)) (by norm_num : (0 : ℝ) < 1 / 2)
  refine ⟨min (min e1 e2) (min e3 (min e4 e5)), by positivity, 2 * (C * κ * (1 + 2 * η)),
    by positivity, fun ε hεle f f' b b' hf hf' hfε hfε' hb hb' ho ho' => ?_⟩
  have hε0 : 0 ≤ ε := (norm_nonneg f).trans hfε
  replace h1 := h1 ε hε0 (hεle.trans ((min_le_left _ _).trans (min_le_left _ _)))
  replace h2 := h2 ε hε0 (hεle.trans ((min_le_left _ _).trans (min_le_right _ _)))
  have hr2 := (min_le_right _ _).trans' hεle
  replace h3 := h3 ε hε0 (hr2.trans (min_le_left _ _))
  replace h4 := h4 ε hε0 (hr2.trans ((min_le_right _ _).trans (min_le_left _ _)))
  replace h5 := h5 ε hε0 (hr2.trans ((min_le_right _ _).trans (min_le_right _ _)))
  have hpow : ∀ n, r ^ n ≤ 1 := fun n => pow_le_one₀ hr.le hr1.le
  have hsm : ∀ n, K * ε * r ^ n ≤ ε₁ := fun n =>
    (mul_le_of_le_one_right (by positivity) (hpow n)).trans h1
  have hzz : ∀ g : Y, ∀ c : E, ‖g‖ ≤ ε → ‖c‖ ≤ K * ε → ‖g + D.e c‖ ≤ ε₁ := fun g c hg hc => by
    refine (norm_add_le _ _).trans ?_
    have := (hCeb c).trans (mul_le_mul_of_nonneg_left hc hCe)
    linarith
  have hz := hzz f b hfε hb
  have hz' := hzz f' b' hfε' hb'
  have hMem : ∀ g c, D.Adm g → ‖g + D.e c‖ ≤ ε₁ → (∀ n, ‖D.orbit g c n‖ ≤ K * ε * r ^ n) →
      ∀ n, D.orbit g c n ∈ D.M := fun g c hg hgc hgo n => by
    induction n with
    | zero => exact h.Psi_M _ (h.adm_add hg c).1 hgc
    | succ n ih => rw [orbit_succ]; exact h.M_inv _ ih ((hgo n).trans (hsm n))
  have hM := hMem f b hf hz ho
  have hM' := hMem f' b' hf' hz' ho'
  set d : ℕ → Y := fun n => D.orbit f b n - D.orbit f' b' n with hd
  have hdsucc : ∀ n, d (n + 1) = D.F (D.orbit f b n) - D.F (D.orbit f' b' n) := fun n => by
    simp only [hd, orbit_succ]
  have hstep := fun n => h.diff_step h' (hM n) (hM' n) (ho n) (ho' n) (hsm n)
  have hcone := cone (a := fun n => low2 (D.e (D.un (d n)))) (c := fun n => low2 (D.st (d n)))
    (d := fun n => D.low (d n)) (r := r) (C := C) (σ := K₂ * K * ε) (η := η)
    (B := C * (C * (2 * (K * ε)))) hr hr1 hη (by positivity) (by linarith) (by linarith)
    (fun n => apply_nonneg _ _) (fun n => apply_nonneg _ _) (fun n => apply_nonneg _ _)
    (fun n => by
      have := (hstep n).1
      simp only [hdsucc]
      refine le_trans (le_of_eq ?_) this
      simp only [hd]; ring)
    (fun n => by
      have := (hstep n).2.1
      simp only [hdsucc]
      refine this.trans (le_of_eq ?_)
      simp only [hd]; ring)
    (fun n => by
      have := (hstep n).2.2
      simp only [hdsucc]
      refine this.trans (le_of_eq ?_)
      simp only [hd]; ring)
    (fun n => by
      refine (h'.low2_le _).trans ?_
      rw [h.e_norm]
      have a1 := h.un_sub_le (d n) 0
      have a2 : D.un (0 : Y) = 0 := by simp only [System.un, map_zero]
      rw [a2, sub_zero, sub_zero] at a1
      refine a1.trans ?_
      have a3 : D.low (d n) ≤ 2 * (K * ε) * r ^ n :=
        (h.low_le _).trans ((norm_sub_le _ _).trans (by linarith [ho n, ho' n]))
      calc C * (C * D.low (d n)) ≤ C * (C * (2 * (K * ε) * r ^ n)) := by gcongr
        _ = _ := by ring)
  -- the data at time 0
  obtain ⟨-, a2, a3⟩ := h.orbit_zero_split hf hz
  obtain ⟨-, a2', a3'⟩ := h.orbit_zero_split hf' hz'
  have b1 : D.un (d 0) = b - b' := by
    rw [← a2, ← a2']; simp only [hd, System.un, map_sub]
  have b2 : D.st (d 0) = f - f' := by
    rw [System.st, b1]
    have c1 : D.Pr (d 0) = (D.st (D.orbit f b 0) + D.e (D.un (D.orbit f b 0)))
        - (D.st (D.orbit f' b' 0) + D.e (D.un (D.orbit f' b' 0))) := by
      simp only [System.st, sub_add_cancel, hd, map_sub]
    rw [c1, a2, a2', a3, a3', map_sub]; abel
  have b3 : D.low (d 0) ≤ 2 * (D.low (f - f') + ‖b - b'‖) := by
    have o1 := ho 0
    have o2 := ho' 0
    have s0 := hsm 0
    rw [pow_zero, mul_one] at o1 o2 s0
    have c1 := h.Psi_lip (h.adm_add hf b).1 (h.adm_add hf' b').1 hz hz' (o1.trans s0)
      (o2.trans s0) ((mul_le_mul_of_nonneg_left (add_le_add o1 o2) hC).trans (by linarith))
    have c2 : f + D.e b - (f' + D.e b') = (f - f') + D.e (b - b') := by rw [map_sub]; abel
    rw [c2] at c1
    have c3 := map_add_le_add D.low (f - f') (D.e (b - b'))
    rw [h.e_norm] at c3
    exact c1.trans (by linarith)
  simp only [b1, b2] at hcone
  have b4 : ‖b - b'‖ ≤ C * low2 (D.e (b - b')) := by
    have := h'.P_low2 (D.e (b - b')) (h.e_Z _)
    rwa [h.P_e] at this
  have b5 : low2 (f - f') ≤ D.low (f - f') := h'.low2_le _
  set x := ‖b - b'‖ with hx
  set y := D.low (f - f') with hy
  have hκε : K₂ * K * ε / (η * r) = κ * ε := by rw [hκ]; ring
  rw [hκε] at hcone
  have b6 : x ≤ C * (κ * ε * (y + η * (2 * (y + x)))) := by
    refine b4.trans (mul_le_mul_of_nonneg_left (hcone.trans ?_) hC)
    gcongr
  have b7 := mul_le_mul_of_nonneg_right h5 (norm_nonneg (b - b'))
  rw [← hx] at b7
  linarith

/-- **Theorem 3 (ii), graph.** -/
theorem graph_of_brouwer [FiniteDimensional ℝ E] (hr1 : r < 1) (hB : BrouwerProperty E) {low2 : Seminorm ℝ Y}
    (h' : DiffHyp D low2 r C ε₁) (hc : ChartHyp D C ε₁) : Graph D r := by
  classical
  have hC := h.C_nonneg
  obtain ⟨ε₀, hε₀, K₁, hK₁, hex⟩ := h.existence_of_brouwer hr1 hB
  choose! β hβ1 hβ2 using hex
  obtain ⟨e1, he1, L, hL, hlip⟩ := h.lipschitz hr1 h' K₁ hK₁
  have hsq : ∀ ε, 0 ≤ ε → ε ≤ 1 → ∀ f : Y, ‖f‖ ≤ ε → K₁ * ‖f‖ ^ 2 ≤ K₁ * ε := fun ε h0 h1 f hf => by
    have := norm_nonneg f
    gcongr
    nlinarith
  refine ⟨β, K₁ + L, by positivity, min ε₀ (min e1 1), by positivity, fun f hf hfε => ?_,
    fun ε hε f f' hf hf' hfε hfε' => ?_, fun K hK => ?_⟩
  · exact (hβ1 f hf (hfε.trans (min_le_left _ _))).trans (by gcongr; linarith)
  · have hε0 := (norm_nonneg f).trans hfε
    have e0 := hε.trans (min_le_left _ _)
    have e1' := hε.trans ((min_le_right _ _).trans (min_le_left _ _))
    have e2 := hε.trans ((min_le_right _ _).trans (min_le_right _ _))
    have hrp : ∀ n, 0 ≤ r ^ n := fun n => pow_nonneg h.r_pos.le n
    refine (hlip ε e1' f f' (β f) (β f') hf hf' hfε hfε'
      ((hβ1 f hf (hfε.trans e0)).trans (hsq ε hε0 e2 f hfε))
      ((hβ1 f' hf' (hfε'.trans e0)).trans (hsq ε hε0 e2 f' hfε'))
      (fun n => ((hβ2 f hf (hfε.trans e0)) n).2.2.trans ?_)
      (fun n => ((hβ2 f' hf' (hfε'.trans e0)) n).2.2.trans ?_)).trans ?_
    · have := hrp n; gcongr
    · have := hrp n; gcongr
    · have := apply_nonneg D.low (f - f'); gcongr; linarith
  · have hK0 : 0 ≤ K := le_trans (by positivity) hK
    have hK₁K : K₁ ≤ K := by linarith
    set K' := K + C * (C * K) with hK'
    have hK'0 : 0 ≤ K' := by positivity
    obtain ⟨e2, he2, L', hL', hlip'⟩ := h.lipschitz hr1 h' K' hK'0
    -- `f = (1-P)Πu` is small when `u` is small
    obtain ⟨Ce, hCe, hCeb⟩ := e_bound D
    set c := C + Ce * (C * C) with hcdef
    obtain ⟨e3, he3, h3⟩ := exists_small c (by positivity : 0 < min (min ε₀ 1) e2)
    refine ⟨min ε₁ e3, lt_min h.ε₁_pos he3, fun u hu hus f b hf hfb => ?_⟩
    have hus1 := hus.trans (min_le_left _ _)
    have hb : b = D.un u := by rw [System.un, hfb, (h.adm_add hf b).2]
    have hbu : ‖b‖ ≤ C * (C * ‖u‖) := by
      have := h.un_sub_le u 0
      have a2 : D.un (0 : Y) = 0 := by simp only [System.un, map_zero]
      rw [a2, sub_zero, sub_zero, ← hb] at this
      exact this.trans (by gcongr; exact h.low_le u)
    have hfu : ‖f‖ ≤ c * ‖u‖ := by
      have a1 : f = D.Pr u - D.e b := by rw [hfb, add_sub_cancel_right]
      rw [a1]
      refine (norm_sub_le _ _).trans ?_
      have a2 := hc.Pr_top u
      have a3 := (hCeb b).trans (mul_le_mul_of_nonneg_left hbu hCe)
      calc _ ≤ C * ‖u‖ + Ce * (C * (C * ‖u‖)) := add_le_add a2 a3
        _ = _ := by rw [hcdef]; ring
    have hfs := hfu.trans (h3 _ (norm_nonneg u) (hus.trans (min_le_right _ _)))
    have hf0 : ‖f‖ ≤ ε₀ := hfs.trans ((min_le_left _ _).trans (min_le_left _ _))
    have hf1 : ‖f‖ ≤ 1 := hfs.trans ((min_le_left _ _).trans (min_le_right _ _))
    have hf2 : ‖f‖ ≤ e2 := hfs.trans (min_le_right _ _)
    have horb : ∀ n, D.F^[n] u = D.orbit f b n := fun n => by
      rw [System.orbit, ← hfb, hc.Psi_Pr u hu hus1]
    have hrp : ∀ n, 0 ≤ r ^ n := fun n => pow_nonneg h.r_pos.le n
    have hKK' : K ≤ K' := by rw [hK']; have : 0 ≤ C * (C * K) := by positivity
                             linarith
    constructor
    · intro ho
      have hu0 : ‖u‖ ≤ K * ‖f‖ := by simpa using ho 0
      have := hlip' ‖f‖ hf2 f f b (β f) hf hf le_rfl le_rfl
        (hbu.trans (by
          calc C * (C * ‖u‖) ≤ C * (C * (K * ‖f‖)) := by gcongr
            _ = C * (C * K) * ‖f‖ := by ring
            _ ≤ _ := by gcongr; rw [hK']; linarith))
        ((hβ1 f hf hf0).trans ((hsq _ (norm_nonneg f) hf1 f le_rfl).trans
          (by gcongr; exact hK₁K.trans hKK')))
        (fun n => by
          rw [← horb]; refine (ho n).trans ?_
          have := hrp n; gcongr)
        (fun n => ((hβ2 f hf hf0) n).2.2.trans (by
          have := hrp n; gcongr; exact hK₁K.trans hKK'))
      rw [sub_self, map_zero, mul_zero] at this
      exact sub_eq_zero.1 (norm_le_zero_iff.1 this)
    · rintro rfl n
      rw [horb]
      refine ((hβ2 f hf hf0) n).2.2.trans ?_
      have := hrp n; gcongr

end Hyp
end Interior
