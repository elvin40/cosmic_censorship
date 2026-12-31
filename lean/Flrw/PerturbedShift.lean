import Flrw.PerturbedFamily

/-! # A curve that starts at a point moved in space, in the chart

`shift_cone`: `b₁` and `b₂` are timelike curves of the spacetime with the same end `P`. `b₁` is in the chart. The start
points `A`, `A'` have the same time `t₀` and differ by at most `2t₀`. Then a curve from `A` that is close to `b₂` is in
the chart. The curves of `fam` are used in three steps: contract `b₁`; pass from `b₁` to `b₂`; reduce the contraction. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

theorem quarter {t : ℝ} (ht : 0 ≤ t) : (t ^ (1 / 4 : ℝ)) ^ 4 = t := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul ht]; norm_num

theorem quarter_neg {t : ℝ} (ht : 0 < t) : t ^ (-(1 / 2) : ℝ) = 1 / (t ^ (1 / 4 : ℝ)) ^ 2 := by
  rw [Real.rpow_neg ht.le, one_div, ← Real.rpow_natCast, ← Real.rpow_mul ht.le]; norm_num

theorem quarter_half {t : ℝ} (ht : 0 ≤ t) : t ^ (1 / 2 : ℝ) = (t ^ (1 / 4 : ℝ)) ^ 2 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul ht]; norm_num

theorem abs_scale {ε x y : ℝ} (hε : 0 ≤ ε) (h : |x| ≤ y) : |ε * x| ≤ ε * y := by
  rw [abs_mul, abs_of_nonneg hε]; exact mul_le_mul_of_nonneg_left h hε

/-- Comparison of the change of the cones with the contraction rate. -/
theorem cost {L t T x ε Δ : ℝ} (hL : 0 < L) (ht : 0 < t) (htT : t ≤ T) (hs : L * T ^ (1 / 2 : ℝ) ≤ 1 / 2) (hx : 0 ≤ x)
    (hxt : x ≤ t) (hxε : x ^ (1 / 4 : ℝ) ≤ ε) (h1 : ε * (8 * L * t ^ (1 / 4 : ℝ)) ≤ 1)
    (hΔ : Δ ≤ 4 * x + ε * (8 * L * t ^ (1 / 4 : ℝ)) * t) :
    Δ ≤ 6 * t ∧ L * t ^ (-(1 / 2) : ℝ) * Δ ≤ ε * (8 * L * t ^ (1 / 4 : ℝ)) := by
  have hs' : L * t ^ (1 / 2 : ℝ) ≤ 1 / 2 :=
    (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow ht.le htT (by norm_num)) hL.le).trans hs
  rw [quarter_half ht.le] at hs'
  rw [quarter_neg ht]
  have ea := quarter ht.le
  have eb := quarter hx
  have ha : 0 < t ^ (1 / 4 : ℝ) := Real.rpow_pos_of_pos ht _
  have hb : 0 ≤ x ^ (1 / 4 : ℝ) := Real.rpow_nonneg hx _
  have hba : x ^ (1 / 4 : ℝ) ≤ t ^ (1 / 4 : ℝ) := Real.rpow_le_rpow hx hxt (by norm_num)
  set a := t ^ (1 / 4 : ℝ)
  set b := x ^ (1 / 4 : ℝ)
  set m := ε * (8 * L * a) with hm
  have hε : 0 ≤ ε := hb.trans hxε
  have hm0 : 0 ≤ m := by positivity
  refine ⟨by nlinarith [mul_le_mul_of_nonneg_right h1 ht.le], ?_⟩
  have h2 : L * (1 / a ^ 2) * Δ ≤ L * (1 / a ^ 2) * (4 * x + m * t) := mul_le_mul_of_nonneg_left hΔ (by positivity)
  refine h2.trans ?_
  have e : L * (1 / a ^ 2) * (4 * x + m * t) = 4 * L * (b ^ 4 / a ^ 2) + m * (L * a ^ 2) := by
    rw [← ea, ← eb]; field_simp
  rw [e]
  have h3 : b ^ 4 / a ^ 2 ≤ ε * a := by
    rw [div_le_iff₀ (by positivity)]
    have h4 : b ^ 3 ≤ a ^ 3 := pow_le_pow_left₀ hb hba 3
    calc b ^ 4 = b * b ^ 3 := by ring
      _ ≤ ε * a ^ 3 := mul_le_mul hxε h4 (by positivity) hε
      _ = _ := by ring
  have h5 := mul_le_mul_of_nonneg_left h3 (by positivity : 0 ≤ 4 * L)
  have h6 := mul_le_mul_of_nonneg_left hs' hm0
  have h7 : 4 * L * (ε * a) = m / 2 := by rw [hm]; ring
  linarith

section

variable {𝔥 : Met 3} {T C L c t₀ ℓ : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ} {b b₁ b₂ : ℝ → V 3} {x y A A' P P' : V 3}

theorem vel_time (e : ∀ s ∈ Icc (0 : ℝ) 1, b s 0 = t₀ + ℓ * s) {s : ℝ}
    (hs : s ∈ Ico (0 : ℝ) 1) {v : V 3} (hv : HasDerivWithinAt b v (Ici s) s) : v 0 = ℓ := by
  have h4 : HasDerivWithinAt (fun s => t₀ + ℓ * s) ℓ (Ici s) s := by
    simpa using (((hasDerivAt_id s).const_mul ℓ).const_add t₀).hasDerivWithinAt
  have h5 : (fun s => b s 0) =ᶠ[𝓝[≥] s] fun s => t₀ + ℓ * s := by
    filter_upwards [Ico_mem_nhdsGE hs.2] with σ hσ using e σ ⟨hs.1.trans hσ.1, hσ.2.le⟩
  have h6 := h4.congr_of_eventuallyEq h5 (e s ⟨hs.1, hs.2.le⟩)
  exact (uniqueDiffWithinAt_Ici s).eq_deriv _ (hasDerivWithinAt_pi.1 hv 0) h6

theorem time_mem (hc : c ≤ T) (h : TL 𝔥 (tslab 3 (Ioo 0 c)) b x y) (e : ∀ s ∈ Icc (0 : ℝ) 1, b s 0 = t₀ + ℓ * s) {s : ℝ}
    (hs : s ∈ Icc (0 : ℝ) 1) : 0 < t₀ + ℓ * s ∧ t₀ + ℓ * s < c ∧ t₀ + ℓ * s ≤ T := by
  have h1 : b s 0 ∈ Ioo 0 c := h.mem s hs
  rw [e s hs] at h1
  exact ⟨h1.1, h1.2, h1.2.le.trans hc⟩

/-- Displacement in `θ`. -/
theorem disp_zero_le (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ) (h : TL 𝔥 (tslab 3 (Ioo 0 c)) b x y)
    (e : ∀ s ∈ Icc (0 : ℝ) 1, b s 0 = t₀ + ℓ * s) {s : ℝ} (hs : s ∈ Icc (0 : ℝ) 1) :
    |disp L t₀ ℓ b 0 s| ≤ rate L t₀ ℓ s * (t₀ + ℓ * s) := by
  have hL := K.L_pos
  have := contr_le h (k := rate L t₀ ℓ) (fun s hs => hasDerivAt_rate h0 hℓ hs.1) (contOn_rate' h0 hℓ) (Fin.succ 0)
    (Φ := fun s => 8 * L * (4 / 5) * (t₀ + ℓ * s) ^ (5 / 4 : ℝ)) (Φ' := fun s => rate L t₀ ℓ s * ℓ)
    (fun s hs => by
      refine ((hasDerivAt_time_rpow h0 hℓ hs.1 (5 / 4)).const_mul (8 * L * (4 / 5))).congr_deriv ?_
      rw [rate, show (5 / 4 - 1 : ℝ) = 1 / 4 by norm_num]; ring)
    (fun s hs v hv hd => by
      have hsI := Ico_subset_Icc_self hs
      obtain ⟨t1, _, t2⟩ := time_mem hc h e hsI
      have h1 := K.speed_zero (by rw [e s hsI]; exact t1) (by rw [e s hsI]; exact t2) hv
      rw [vel_time e hs hd] at h1
      have h2 : 0 ≤ rate L t₀ ℓ s := by have := Real.rpow_nonneg t1.le (1 / 4 : ℝ); unfold rate; positivity
      rw [abs_mul, abs_of_nonneg h2]; exact mul_le_mul_of_nonneg_left h1 h2) hs
  refine this.trans ?_
  obtain ⟨t1, _, _⟩ := time_mem hc h e hs
  have h2 : (t₀ + ℓ * s) ^ (5 / 4 : ℝ) = (t₀ + ℓ * s) ^ (1 / 4 : ℝ) * (t₀ + ℓ * s) := by
    rw [← Real.rpow_add_one t1.ne']; norm_num
  have h3 : 0 ≤ 8 * L * (4 / 5) * (t₀ + ℓ * 0) ^ (5 / 4 : ℝ) := by
    have := Real.rpow_nonneg (show 0 ≤ t₀ + ℓ * 0 by linarith) (5 / 4 : ℝ); positivity
  have h4 : 0 ≤ L * ((t₀ + ℓ * s) ^ (1 / 4 : ℝ) * (t₀ + ℓ * s)) := by
    have := Real.rpow_nonneg t1.le (1 / 4 : ℝ); positivity
  simp only [rate, h2] at h3 ⊢
  linarith

/-- Displacement in each direction. -/
theorem disp_le (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ) (h : TL 𝔥 (tslab 3 (Ioo 0 c)) b x y)
    (e : ∀ s ∈ Icc (0 : ℝ) 1, b s 0 = t₀ + ℓ * s) {s : ℝ} (hs : s ∈ Icc (0 : ℝ) 1) (j : Fin 3) :
    |disp L t₀ ℓ b j s| ≤ 32 * L * C := by
  have hL := K.L_pos
  have hC := K.C_nonneg
  have := contr_le h (k := rate L t₀ ℓ) (fun s hs => hasDerivAt_rate h0 hℓ hs.1) (contOn_rate' h0 hℓ) j.succ
    (Φ := fun s => 32 * L * C * (t₀ + ℓ * s) ^ (1 / 4 : ℝ)) (Φ' := fun s => rate L t₀ ℓ s * (C / (t₀ + ℓ * s) * ℓ))
    (fun s hs => by
      have t1 := time_pos h0 hℓ hs.1
      refine ((hasDerivAt_time_rpow h0 hℓ hs.1 (1 / 4)).const_mul (32 * L * C)).congr_deriv ?_
      rw [rate, Real.rpow_sub_one t1.ne']; ring)
    (fun s hs v hv hd => by
      have hsI := Ico_subset_Icc_self hs
      obtain ⟨t1, _, t2⟩ := time_mem hc h e hsI
      have h1 := K.speed_le (by rw [e s hsI]; exact t1) (by rw [e s hsI]; exact t2) hv j
      rw [vel_time e hs hd, e s hsI] at h1
      have h2 : 0 ≤ rate L t₀ ℓ s := by have := Real.rpow_nonneg t1.le (1 / 4 : ℝ); unfold rate; positivity
      rw [abs_mul, abs_of_nonneg h2]; exact mul_le_mul_of_nonneg_left h1 h2) hs
  refine this.trans ?_
  obtain ⟨t1, _, t2⟩ := time_mem hc h e hs
  have h2 : (t₀ + ℓ * s) ^ (1 / 4 : ℝ) ≤ 1 := Real.rpow_le_one t1.le (t2.trans K.T_le) (by norm_num)
  have h3 : 0 ≤ 32 * L * C * (t₀ + ℓ * 0) ^ (1 / 4 : ℝ) := by
    have := Real.rpow_nonneg (show 0 ≤ t₀ + ℓ * 0 by linarith) (1 / 4 : ℝ); positivity
  have h4 := mul_le_mul_of_nonneg_left h2 (by positivity : 0 ≤ 32 * L * C)
  change _ - 32 * L * C * (t₀ + ℓ * 0) ^ (1 / 4 : ℝ) ≤ _
  linarith

/-- The distance of the curves of the family from `b₂`. -/
theorem fam_dist (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ)
    (h₂ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ A' P') (e₂ : ∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = t₀ + ℓ * s)
    {d : ℝ} (hA : ∀ j : Fin 3, |b₂ 0 j.succ - b₁ 0 j.succ| ≤ d) {ε : ℝ} (hε : 0 ≤ ε) {s : ℝ} (hs : s ∈ Icc (0 : ℝ) 1)
    (j : Fin 3) : |fam L t₀ ℓ b₁ b₂ 1 ε s j.succ - b₂ s j.succ| ≤ d + ε * (32 * L * C) := by
  have h1 := mul_le_mul_of_nonneg_left (disp_le K hc h0 hℓ h₂ e₂ hs j) hε
  have e : fam L t₀ ℓ b₁ b₂ 1 ε s j.succ - b₂ s j.succ =
      -((b₂ 0 j.succ - b₁ 0 j.succ) + ε * disp L t₀ ℓ b₂ j s) := by simp only [fam, vc_succ]; ring
  rw [e, abs_neg]
  refine (abs_add_le _ _).trans (add_le_add (hA j) ?_)
  rwa [abs_mul, abs_of_nonneg hε]

/-- The end points of the curves of the family are close to the common end point. -/
theorem fam_end (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ)
    (h₁ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₁ A P) (h₂ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ A' P)
    (e₁ : ∀ s ∈ Icc (0 : ℝ) 1, b₁ s 0 = t₀ + ℓ * s) (e₂ : ∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = t₀ + ℓ * s)
    {d : ℝ} (hA : ∀ j : Fin 3, |b₂ 0 j.succ - b₁ 0 j.succ| ≤ d) {u ε : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (hε : 0 ≤ ε)
    (j : Fin 3) : |fam L t₀ ℓ b₁ b₂ u ε 1 j.succ - P j.succ| ≤ d + ε * (32 * L * C) := by
  have hd : 0 ≤ d := (abs_nonneg _).trans (hA 0)
  have h1 := abs_le.1 (abs_scale hε (disp_le K hc h0 hℓ h₁ e₁ (right_mem_Icc.2 zero_le_one) j))
  have h2 := abs_le.1 (abs_scale hε (disp_le K hc h0 hℓ h₂ e₂ (right_mem_Icc.2 zero_le_one) j))
  have h3 := abs_le.1 (hA j)
  have e : fam L t₀ ℓ b₁ b₂ u ε 1 j.succ - P j.succ = -((1 - u) * (ε * disp L t₀ ℓ b₁ j 1) +
      u * ((b₂ 0 j.succ - b₁ 0 j.succ) + ε * disp L t₀ ℓ b₂ j 1)) := by
    simp only [fam, vc_succ, h₁.tgt, h₂.tgt]; ring
  set X := ε * disp L t₀ ℓ b₁ j 1
  set Y := ε * disp L t₀ ℓ b₂ j 1
  set Z := b₂ 0 j.succ - b₁ 0 j.succ
  set B := ε * (32 * L * C)
  have hu : 0 ≤ 1 - u := sub_nonneg.2 hu1
  rw [e, abs_neg, abs_le]
  constructor <;> nlinarith [mul_nonneg hu (sub_nonneg.2 h1.1), mul_nonneg hu (sub_nonneg.2 h1.2),
    mul_nonneg hu0 (sub_nonneg.2 h2.1), mul_nonneg hu0 (sub_nonneg.2 h2.2), mul_nonneg hu0 (sub_nonneg.2 h3.1),
    mul_nonneg hu0 (sub_nonneg.2 h3.2), mul_nonneg hu hd]

set_option maxHeartbeats 800000 in
/-- Three cases in which the curves of the family are timelike. -/
theorem fam_valid (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (h0 : 0 < t₀) (hℓ : 0 < ℓ)
    (h₁ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₁ A P) (h₂ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ A' P')
    (e₁ : ∀ s ∈ Icc (0 : ℝ) 1, b₁ s 0 = t₀ + ℓ * s) (e₂ : ∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = t₀ + ℓ * s)
    (hA : |b₂ 0 1 - b₁ 0 1| ≤ 2 * t₀) {tM : ℝ} (h0M : t₀ ≤ tM)
    (hθ : ∀ s ∈ Icc (0 : ℝ) 1, |b₂ s 1 - b₁ s 1| ≤ 2 * min (t₀ + ℓ * s) tM) (hM1 : tM ^ (1 / 4 : ℝ) * (8 * L) ≤ 1)
    {u ε : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1) (hε : 0 ≤ ε) (hεM : ε ≤ tM ^ (1 / 4 : ℝ))
    (hcase : u = 0 ∨ ε = tM ^ (1 / 4 : ℝ) ∨ u = 1 ∧ t₀ ^ (1 / 4 : ℝ) ≤ ε) :
    TL 𝔥 (tslab 3 (Ioo 0 c)) (fam L t₀ ℓ b₁ b₂ u ε) A (fam L t₀ ℓ b₁ b₂ u ε 1) := by
  have hL := K.L_pos
  have hr1 : ∀ s ∈ Icc (0 : ℝ) 1, ε * rate L t₀ ℓ s ≤ 1 := fun s hs => by
    obtain ⟨t1, _, t2⟩ := time_mem hc h₁ e₁ hs
    have h2 : (t₀ + ℓ * s) ^ (1 / 4 : ℝ) ≤ 1 := Real.rpow_le_one t1.le (t2.trans K.T_le) (by norm_num)
    have h3 := Real.rpow_nonneg t1.le (1 / 4 : ℝ)
    calc ε * (8 * L * (t₀ + ℓ * s) ^ (1 / 4 : ℝ)) ≤ ε * (8 * L * 1) := by gcongr
      _ = ε * (8 * L) := by ring
      _ ≤ _ := (mul_le_mul_of_nonneg_right hεM (by positivity)).trans hM1
  -- the distance in `θ`
  have hD : ∀ s ∈ Icc (0 : ℝ) 1, |(1 - u) * (ε * disp L t₀ ℓ b₁ 0 s) + u * (ε * disp L t₀ ℓ b₂ 0 s)| ≤
      ε * rate L t₀ ℓ s * (t₀ + ℓ * s) := fun s hs => by
    have h1 := abs_scale hε (disp_zero_le K hc h0 hℓ h₁ e₁ hs)
    have h2 := abs_scale hε (disp_zero_le K hc h0 hℓ h₂ e₂ hs)
    have h1 := abs_le.1 h1
    have h2 := abs_le.1 h2
    have hu : 0 ≤ 1 - u := sub_nonneg.2 hu1
    rw [abs_le]
    constructor <;> nlinarith [mul_nonneg hu (sub_nonneg.2 h1.1), mul_nonneg hu (sub_nonneg.2 h1.2),
      mul_nonneg hu0 (sub_nonneg.2 h2.1), mul_nonneg hu0 (sub_nonneg.2 h2.2)]
  have e : ∀ s, fam L t₀ ℓ b₁ b₂ u ε s 1 = (1 - u) * (b₁ s 1 - ε * disp L t₀ ℓ b₁ 0 s) +
      u * (b₂ s 1 - (b₂ 0 1 - b₁ 0 1) - ε * disp L t₀ ℓ b₂ 0 s) := fun s => rfl
  have hu : 0 ≤ 1 - u := sub_nonneg.2 hu1
  have ht0q := Real.rpow_nonneg h0.le (1 / 4 : ℝ)
  refine fam_tl K hc h0 hℓ h₁ h₂ e₁ e₂ hu0 hu1 hr1 (fun hlt s hs => ?_) fun hlt s hs => ?_
  · obtain ⟨t1, _, t2⟩ := time_mem hc h₁ e₁ hs
    have hsℓ : 0 ≤ ℓ * s := mul_nonneg hℓ.le hs.1
    have hm0 : 0 < min (t₀ + ℓ * s) tM := lt_min t1 (h0.trans_le h0M)
    have hmt : t₀ ≤ min (t₀ + ℓ * s) tM := le_min (by linarith) h0M
    have h3 := abs_le.1 (hθ s hs)
    have h4 := abs_le.1 hA
    have h5 := abs_le.1 (hD s hs)
    set m := min (t₀ + ℓ * s) tM
    rcases hcase with h | h | h
    · refine cost hL t1 t2 K.small le_rfl t1.le (by rw [Real.zero_rpow (by norm_num)]; exact hε) (hr1 s hs) ?_
      rw [e, h, abs_le]
      rw [h] at h5
      change _ ≤ _ ∧ _ ≤ 4 * 0 + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)
      constructor <;> [skip; linarith [h5.1]]
      change -(4 * 0 + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)) ≤ _
      linarith [h5.2]
    · refine cost hL t1 t2 K.small hm0.le (min_le_left _ _) (by
        rw [h]; exact Real.rpow_le_rpow hm0.le (min_le_right _ _) (by norm_num)) (hr1 s hs) ?_
      rw [e, abs_le]
      have k1 := mul_le_mul_of_nonneg_left (show (b₂ s 1 - b₁ s 1) - (b₂ 0 1 - b₁ 0 1) ≤ 4 * m by linarith [h3.2, h4.1]) hu0
      have k2 := mul_le_mul_of_nonneg_left (show -(4 * m) ≤ (b₂ s 1 - b₁ s 1) - (b₂ 0 1 - b₁ 0 1) by linarith [h3.1, h4.2]) hu0
      have k3 : u * (4 * m) ≤ 4 * m := mul_le_of_le_one_left (by linarith) hu1
      change -(4 * m + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)) ≤ _ ∧ _ ≤ 4 * m + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)
      constructor <;> nlinarith [h5.1, h5.2]
    · exact absurd h.1 hlt.ne
  · obtain ⟨t1, _, t2⟩ := time_mem hc h₁ e₁ hs
    have hsℓ : 0 ≤ ℓ * s := mul_nonneg hℓ.le hs.1
    have hm0 : 0 < min (t₀ + ℓ * s) tM := lt_min t1 (h0.trans_le h0M)
    have hmt : t₀ ≤ min (t₀ + ℓ * s) tM := le_min (by linarith) h0M
    have h3 := abs_le.1 (hθ s hs)
    have h4 := abs_le.1 hA
    have h5 := abs_le.1 (hD s hs)
    set m := min (t₀ + ℓ * s) tM
    rcases hcase with h | h | h
    · exact absurd h hlt.ne'
    · refine cost hL t1 t2 K.small hm0.le (min_le_left _ _) (by
        rw [h]; exact Real.rpow_le_rpow hm0.le (min_le_right _ _) (by norm_num)) (hr1 s hs) ?_
      rw [e, abs_le]
      have k1 := mul_le_mul_of_nonneg_left h3.1 hu
      have k2 := mul_le_mul_of_nonneg_left h3.2 hu
      have k3 := mul_le_mul_of_nonneg_left h4.1 hu0
      have k4 := mul_le_mul_of_nonneg_left h4.2 hu0
      have k5 : (1 - u) * (2 * m) ≤ 2 * m := mul_le_of_le_one_left (by linarith) (by linarith)
      have k6 : u * (2 * t₀) ≤ 2 * m := (mul_le_of_le_one_left (by linarith) hu1).trans (by linarith)
      change -(4 * m + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)) ≤ _ ∧ _ ≤ 4 * m + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)
      constructor <;> nlinarith [h5.1, h5.2]
    · refine cost hL t1 t2 K.small h0.le (by linarith) h.2 (hr1 s hs) ?_
      rw [e, h.1, abs_le]
      rw [h.1] at h5
      change -(4 * t₀ + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)) ≤ _ ∧ _ ≤ 4 * t₀ + ε * rate L t₀ ℓ s * (t₀ + ℓ * s)
      constructor <;> linarith [h5.1, h5.2, h4.1, h4.2]

set_option maxHeartbeats 800000 in
/-- **The curve moved to the start point `A` is in the chart.** See the text at the top. -/
theorem shift_cone (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {ρ : ℝ}
    (hU : Metric.closedBall (0 : V 3) (10 * ρ) ⊆ F.U) (h0 : 0 < t₀) (hℓ : 0 < ℓ)
    (h₁ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₁ A P) (h₂ : TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ A' P)
    (e₁ : ∀ s ∈ Icc (0 : ℝ) 1, b₁ s 0 = t₀ + ℓ * s) (e₂ : ∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = t₀ + ℓ * s)
    (hA : ∀ j : Fin 3, |b₂ 0 j.succ - b₁ 0 j.succ| ≤ 2 * t₀) {tM : ℝ} (h0M : t₀ ≤ tM)
    (hθ : ∀ s ∈ Icc (0 : ℝ) 1, |b₂ s 1 - b₁ s 1| ≤ 2 * min (t₀ + ℓ * s) tM) (hM1 : tM ^ (1 / 4 : ℝ) * (8 * L) ≤ 1)
    (h₁W : ∀ s ∈ Icc (0 : ℝ) 1, b₁ s ∈ F.ψ '' F.W) (hAr : ‖F.χ A‖ ≤ 2 * ρ)
    (hP : ∀ E : V 3, E 0 = P 0 → (∀ j : Fin 3, |E j.succ - P j.succ| ≤ 2 * t₀ + tM ^ (1 / 4 : ℝ) * (32 * L * C)) →
      ‖F.χ E‖ ≤ 2 * ρ) :
    ∀ s ∈ Ioc (0 : ℝ) 1, fam L t₀ ℓ b₁ b₂ 1 (t₀ ^ (1 / 4 : ℝ)) s ∈ F.ψ '' F.W ∧
      CFut (scale (1 / 2) (F.χ (fam L t₀ ℓ b₁ b₂ 1 (t₀ ^ (1 / 4 : ℝ)) s) - F.χ A)) := by
  set εM := tM ^ (1 / 4 : ℝ) with hεM
  set ε₀ := t₀ ^ (1 / 4 : ℝ) with hε₀
  have hε0 : 0 ≤ ε₀ := Real.rpow_nonneg h0.le _
  have hεle : ε₀ ≤ εM := Real.rpow_le_rpow h0.le h0M (by norm_num)
  have hεM0 : 0 ≤ εM := hε0.trans hεle
  have hLC : 0 ≤ 32 * L * C := by have := K.L_pos; have := K.C_nonneg; positivity
  have hP0 : P 0 = t₀ + ℓ * 1 := by rw [← h₁.tgt, e₁ 1 (by simp)]
  -- one step of the homotopy
  have go : ∀ u ε : ℝ → ℝ, Continuous u → Continuous ε → (∀ σ ∈ Icc (0 : ℝ) 1, 0 ≤ u σ ∧ u σ ≤ 1 ∧ 0 ≤ ε σ ∧ ε σ ≤ εM ∧
      (u σ = 0 ∨ ε σ = εM ∨ u σ = 1 ∧ ε₀ ≤ ε σ)) → (∀ s ∈ Icc (0 : ℝ) 1, fam L t₀ ℓ b₁ b₂ (u 0) (ε 0) s ∈ F.ψ '' F.W) →
      ∀ s ∈ Icc (0 : ℝ) 1, fam L t₀ ℓ b₁ b₂ (u 1) (ε 1) s ∈ F.ψ '' F.W := by
    intro u ε hu hε hv hst
    have tl : ∀ σ ∈ Icc (0 : ℝ) 1, TL 𝔥 (tslab 3 (Ioo 0 c)) (fam L t₀ ℓ b₁ b₂ (u σ) (ε σ)) A
        (fam L t₀ ℓ b₁ b₂ (u σ) (ε σ) 1) := fun σ hσ => by
      obtain ⟨a1, a2, a3, a4, a5⟩ := hv σ hσ
      exact fam_valid K hc h0 hℓ h₁ h₂ e₁ e₂ (hA 0) h0M hθ hM1 a1 a2 a3 a4 a5
    have hcc : ContinuousOn (fun q : ℝ × ℝ => fam L t₀ ℓ b₁ b₂ (u q.1) (ε q.1) q.2) (Icc 0 1 ×ˢ Icc 0 1) :=
      (fam_contOn (L := L) h0 hℓ h₁ h₂).comp (f := fun q : ℝ × ℝ => (u q.1, ε q.1, q.2)) (by fun_prop)
        fun q hq => ⟨trivial, trivial, hq.2⟩
    refine fun s hs => OChart.confine (F := F) (c := 0) hU hcc (fun σ hσ => (tl σ hσ).mem) hst (fun σ hσ hin s hs => ?_)
      1 (by simp) s hs
    obtain ⟨a1, a2, a3, a4, a5⟩ := hv σ hσ
    have h3 := (OChart.pull (tl σ hσ) hin).1
    refine OChart.curve_small (by rwa [sub_zero]) ?_ (h3.mono fun t ht => F.W_sub (h3.mem t ht)) hs
    rw [sub_zero]
    refine hP _ hP0.symm fun j => (fam_end K hc h0 hℓ h₁ h₂ e₁ e₂ hA a1 a2 a3 j).trans ?_
    linarith [mul_le_mul_of_nonneg_right a4 hLC]
  have s0 : ∀ s ∈ Icc (0 : ℝ) 1, fam L t₀ ℓ b₁ b₂ 0 0 s ∈ F.ψ '' F.W := fun s hs => by
    have : fam L t₀ ℓ b₁ b₂ 0 0 s = b₁ s := by
      funext i
      refine Fin.cases (e₁ s hs).symm (fun j => ?_) i
      simp only [fam, vc_succ]; ring
    rw [this]; exact h₁W s hs
  have s1 := go (fun _ => 0) (fun σ => σ * εM) (by fun_prop) (by fun_prop) (fun σ hσ =>
    ⟨le_rfl, zero_le_one, mul_nonneg hσ.1 hεM0, mul_le_of_le_one_left hεM0 hσ.2, .inl rfl⟩) (by simpa using s0)
  have s2 := go (fun σ => σ) (fun _ => εM) (by fun_prop) (by fun_prop) (fun σ hσ =>
    ⟨hσ.1, hσ.2, hεM0, le_rfl, .inr (.inl rfl)⟩) (by simpa using s1)
  have s3 := go (fun _ => 1) (fun σ => εM + σ * (ε₀ - εM)) (by fun_prop) (by fun_prop) (fun σ hσ => by
    have := mul_nonneg hσ.1 (sub_nonneg.2 hεle)
    have := mul_nonneg (sub_nonneg.2 hσ.2) (sub_nonneg.2 hεle)
    exact ⟨zero_le_one, le_rfl, by linarith, by linarith, .inr (.inr ⟨rfl, by linarith⟩)⟩) (by simpa using s2)
  have s4 : ∀ s ∈ Icc (0 : ℝ) 1, fam L t₀ ℓ b₁ b₂ 1 ε₀ s ∈ F.ψ '' F.W := by simpa using s3
  intro s hs
  refine ⟨s4 s (Ioc_subset_Icc_self hs), ?_⟩
  have tl := fam_valid K hc h0 hℓ h₁ h₂ e₁ e₂ (hA 0) h0M hθ hM1 zero_le_one le_rfl hε0 hεle (.inr (.inr ⟨rfl, le_rfl⟩))
  have h3 := (OChart.pull tl s4).1
  have h4 := (h3.scale (ε := 1 / 2) (by norm_num) le_rfl fun t ht => F.near _ (F.W_sub (h3.mem t ht))).after
    (Ioc_subset_Icc_self hs)
  simpa only [Function.comp, ← map_sub] using h4

end

end Flrw.Gen
