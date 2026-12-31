import Flrw.PerturbedShift

/-! # Points moved by a change of `θ` of the order of the time stay in the chart

For metrics with `ConeBd`. No condition on the asymptotic velocity is made.
* `stay_of_cone`: future directed timelike curves of the chart do not leave the spacetime.
* `cone_limit`: let `aₖ → p`, `aₖ' → p'` in the chart, with the same times `tₖ → 0` and coordinates that differ by at
  most `2tₖ`. Then `p'` is in a (closed) cone above `p`. By symmetry `p' = p`.
* `capture_theta`: for small `v` all points `ψ(v e₀) + l ∂_θ`, `|l| ≤ 2t`, are in a given box around the boundary point. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {𝔥 : Met 3} {T C L c : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ}

theorem ConeBd.dtheta (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {γ : ℝ → V 3} {x y : V 3}
    (h : TL 𝔥 (tslab 3 (Ioo 0 c)) γ x y) : |y 1 - x 1| ≤ y 0 - x 0 :=
  dx_gen (S := tslab 3 (Ioo 0 c)) (φ := fun t => t) (φ' := fun _ => 1) (0 : Fin 3) (fun _ _ => hasDerivAt_id _) (fun _ _ => contDiffAt_id)
    (fun z hz v hv => by rw [one_mul]; exact K.speed_zero hz.1 (hz.2.le.trans hc) hv) h

theorem ConeBd.dx (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {γ : ℝ → V 3} {x y : V 3}
    (h : TL 𝔥 (tslab 3 (Ioo 0 c)) γ x y) (j : Fin 3) :
    |y j.succ - x j.succ| ≤ C * Real.log (y 0) - C * Real.log (x 0) :=
  dx_gen (S := tslab 3 (Ioo 0 c)) (φ := fun t => C * Real.log t) (φ' := fun t => C / t) j
    (fun _ hz => ((Real.hasDerivAt_log (ne_of_gt hz.1)).const_mul C).congr_deriv (div_eq_mul_inv _ _).symm)
    (fun _ hz => contDiffAt_const.mul (Real.contDiffAt_log.2 (ne_of_gt hz.1)))
    (fun _ hz _ hv => K.speed_le hz.1 (hz.2.le.trans hc) hv j) h

/-- A chronological family has a limit, if its time has a positive limit. -/
theorem ConeBd.lim_of_time (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {l : Filter ℝ} [l.NeBot] {f : ℝ → V 3} {a b : ℝ}
    (hl : Ioo a b ∈ l) (hf : ∀ s t : ℝ, a < s → s < t → t < b → Rel 𝔥 (tslab 3 (Ioo 0 c)) (f s) (f t)) {τ : ℝ} (hτ : 0 < τ)
    (hT : Tendsto (fun s => f s 0) l (𝓝 τ)) : ∃ Q : V 3, Tendsto f l (𝓝 Q) ∧ Q 0 = τ := by
  have hlog : Tendsto (fun s => C * Real.log (f s 0)) l (𝓝 (C * Real.log τ)) :=
    ((Real.continuousAt_log hτ.ne').tendsto.comp hT).const_mul C
  have key : ∀ j : Fin 3, ∃ H, Tendsto (fun s => f s j.succ) l (𝓝 H) := fun j => by
    refine KasnerOn.exists_lim_of_dom hlog hl fun s hs t ht => ?_
    have aux : ∀ s t : ℝ, a < s → s < t → t < b →
        |f s j.succ - f t j.succ| ≤ |C * Real.log (f s 0) - C * Real.log (f t 0)| := fun s t h1 h2 h3 => by
      obtain ⟨γ, hγ⟩ := hf s t h1 h2 h3
      rw [abs_sub_comm (f s j.succ), abs_sub_comm (C * _)]
      exact (K.dx hc hγ j).trans (le_abs_self _)
    rcases lt_trichotomy s t with h | h | h
    · exact aux s t hs.1 h ht.2
    · rw [h]; simp
    · have := aux t s ht.1 h hs.2
      rw [abs_sub_comm, abs_sub_comm (C * _)] at this; exact this
  choose Q hQ using key
  exact ⟨vc τ Q, tendsto_pi_nhds.2 fun i => Fin.cases hT (fun j => hQ j) i, rfl⟩

/-- `Stay` for these metrics, if the time in the chart is at most `B < c`. -/
theorem stay_of_cone (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {B : ℝ} (hBc : B < c)
    (hB : ∀ z ∈ F.W, F.ψ z 0 ≤ B) : F.Stay := by
  have exit : ∀ {γ : ℝ → V 3} {x y : V 3}, TL F.g F.U γ x y → (∀ t ∈ Ico (0 : ℝ) 1, γ t ∈ F.W) → y ∈ F.W := by
    intro γ x y hγ hW
    have hrel : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 → Rel 𝔥 (tslab 3 (Ioo 0 c)) (F.ψ (γ s)) (F.ψ (γ t)) :=
      fun s t hs hst ht => ⟨_, OChart.push ((hγ.sub hs hst ht.le).mono fun τ hτ =>
        hW _ ⟨by nlinarith [hτ.1, hτ.2], by nlinarith [hτ.1, hτ.2]⟩)⟩
    have hev : ∀ᶠ t in 𝓝[<] (1 : ℝ), t ∈ Ioo (0 : ℝ) 1 := Ioo_mem_nhdsLT one_pos
    obtain ⟨τ, hτ⟩ : ∃ τ, Tendsto (fun s => F.ψ (γ s) 0) (𝓝[<] 1) (𝓝 τ) :=
      ⟨_, MonotoneOn.tendsto_nhdsWithin_Ioo_left (f := fun s => F.ψ (γ s) 0) (y := 0) (x := 1) ⟨1 / 2, by norm_num, by norm_num⟩
        (fun s hs t ht h => by
          rcases h.eq_or_lt with h | h
          · rw [h]
          · exact (hrel s t hs.1.le h ht.2).time_lt.le)
        ⟨B, by rintro _ ⟨t, ht, rfl⟩; exact hB _ (hW t (Ioo_subset_Ico_self ht))⟩⟩
    have h00 : 0 < F.ψ (γ 0) 0 := (F.maps _ (hW 0 (by simp))).1
    have hτ0 : F.ψ (γ 0) 0 ≤ τ := ge_of_tendsto hτ (hev.mono fun t ht => (hrel 0 t le_rfl ht.1 ht.2).time_lt.le)
    have hτB : τ ≤ B := le_of_tendsto hτ (hev.mono fun t ht => hB _ (hW t (Ioo_subset_Ico_self ht)))
    obtain ⟨Q, hQ, hQ0⟩ := K.lim_of_time hc (Ioo_mem_nhdsLT one_pos) (fun s t h1 h2 h3 => hrel s t h1.le h2 h3)
      (h00.trans_le hτ0) hτ
    have hγ1 : Tendsto γ (𝓝[<] 1) (𝓝 y) := by
      have := (hγ.cont 1 (by simp)).tendsto
      rw [hγ.tgt] at this
      rw [← nhdsWithin_Ioo_eq_nhdsLT zero_lt_one]
      exact this.mono_left (nhdsWithin_mono _ Ioo_subset_Icc_self)
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictMono_tendsto' (zero_lt_one (α := ℝ))
    have hul1 : Tendsto u atTop (𝓝[<] 1) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).2⟩
    exact F.closed (fun k => γ (u k)) y Q (fun k => hW _ (Ioo_subset_Ico_self (hu k)))
      (hγ1.comp hul1) (hγ.tgt ▸ hγ.mem 1 (by simp))
      (show Q 0 ∈ Ioo 0 c by rw [hQ0]; exact ⟨h00.trans_le hτ0, hτB.trans_lt hBc⟩) (hQ.comp hul1)
  intro γ x y hγ hx
  by_contra h
  push Not at h
  obtain ⟨t, ht, htW⟩ := h
  let Z : Set ℝ := Icc 0 1 ∩ γ ⁻¹' F.Wᶜ
  have hZ : IsClosed Z := hγ.cont.preimage_isClosed_of_isClosed isClosed_Icc F.isOpen_W.isClosed_compl
  obtain ⟨⟨hs, hsW⟩, hmin⟩ := (isCompact_Icc.of_isClosed_subset hZ inter_subset_left).isLeast_sInf ⟨t, ht, htW⟩
  set s := sInf Z
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsW (by rw [← h, hγ.src]; exact hx)
  refine hsW (exit (hγ.sub le_rfl hs0 hs.2) fun τ hτ => ?_)
  by_contra h2
  have := hmin ⟨⟨by nlinarith [hτ.1], by nlinarith [hτ.1, hτ.2, hs.2]⟩, h2⟩
  nlinarith [hτ.2]

/-! ## Two curves with a common end -/

/-- Two chart curves `a → m → P` and `a' → m → P` with the same part from `m` to `P`, parametrized by the time. -/
theorem two_curves (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {a a' m P Y : V 3}
    (h₁ : Rel F.g F.W a m) (h₂ : Rel F.g F.W a' Y) (h₃ : Rel F.g F.W Y m) (h₄ : Rel F.g F.W m P)
    (ht : F.ψ a' 0 = F.ψ a 0) (hd : |F.ψ a' 1 - F.ψ a 1| ≤ 2 * F.ψ a 0) :
    ∃ ℓ > 0, ∃ b₁ b₂ : ℝ → V 3, TL 𝔥 (tslab 3 (Ioo 0 c)) b₁ (F.ψ a) (F.ψ P) ∧
      TL 𝔥 (tslab 3 (Ioo 0 c)) b₂ (F.ψ a') (F.ψ P) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, b₁ s 0 = F.ψ a 0 + ℓ * s) ∧ (∀ s ∈ Icc (0 : ℝ) 1, b₂ s 0 = F.ψ a 0 + ℓ * s) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, |b₂ s 1 - b₁ s 1| ≤ 2 * min (F.ψ a 0 + ℓ * s) (F.ψ m 0)) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, b₁ s ∈ F.ψ '' F.W) ∧ ∃ s ∈ Ioc (0 : ℝ) 1, b₂ s = F.ψ Y := by
  obtain ⟨σ₁, hσ₁⟩ := h₁
  obtain ⟨σ₂, hσ₂⟩ := h₂
  obtain ⟨σ₃, hσ₃⟩ := h₃
  obtain ⟨σ₄, hσ₄⟩ := h₄
  have ha0 : 0 < F.ψ a 0 := (F.maps a (hσ₁.src ▸ hσ₁.mem 0 (by simp))).1
  obtain ⟨σ₅, hσ₅, _, hY⟩ := hσ₂.trans hσ₃
  have hg := OChart.push hσ₄
  have hmP := hg.time_lt
  -- one curve
  have one : ∀ {x : V 3} {σ : ℝ → V 3}, TL F.g F.W σ x m → F.ψ x 0 = F.ψ a 0 → ∃ b : ℝ → V 3,
      TL 𝔥 (tslab 3 (Ioo 0 c)) b (F.ψ x) (F.ψ P) ∧ (∀ s ∈ Icc (0 : ℝ) 1, b s 0 = F.ψ a 0 + (F.ψ P 0 - F.ψ a 0) * s) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, b s ∈ F.ψ '' F.W) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, F.ψ m 0 < b s 0 → ∃ w ∈ Icc (0 : ℝ) 1, b s = F.ψ (σ₄ w)) ∧
      (∀ w ∈ Icc (0 : ℝ) 1, ∃ s ∈ Icc (0 : ℝ) 1, b s = F.ψ (σ w)) ∧
      ∀ s ∈ Icc (0 : ℝ) 1, |b s 1 - F.ψ x 1| ≤ b s 0 - F.ψ a 0 := by
    intro x σ hσ hx
    obtain ⟨β, hβ, f1, f2⟩ := hσ.trans_eq hσ₄
    obtain ⟨b, hb, hb0, hbi, hbi'⟩ := (OChart.push hβ).reparam
    refine ⟨b, hb, fun s hs => by rw [hb0 s hs, hx], fun s hs => ?_, fun s hs hms => ?_, fun w hw => ?_, fun s hs => ?_⟩
    · obtain ⟨w, hw, e⟩ := hbi s hs
      rw [← e]; exact mem_image_of_mem _ (hβ.mem w hw)
    · obtain ⟨w, hw, e⟩ := hbi s hs
      rcases le_total w (1 / 2) with h1 | h1
      · exfalso
        have hw2 : 0 + 2 * w ∈ Icc (0 : ℝ) 1 := ⟨by linarith [hw.1], by linarith⟩
        rw [← e] at hms
        change F.ψ m 0 < F.ψ (β w) 0 at hms
        rw [f1 w h1] at hms
        rcases hw2.2.eq_or_lt with h2 | h2
        · rw [h2, hσ.tgt] at hms; exact lt_irrefl _ hms
        · have := ((OChart.push hσ).sub hw2.1 h2 le_rfl).time_lt
          simp only [Function.comp, hσ.tgt] at this
          exact lt_asymm this hms
      · refine ⟨-1 + 2 * w, ⟨by linarith, by linarith [hw.2]⟩, ?_⟩
        rw [← e]; change F.ψ (β w) = _; rw [f2 w h1]
    · have hw2 : w / 2 ∈ Icc (0 : ℝ) 1 := ⟨by linarith [hw.1], by linarith [hw.2]⟩
      obtain ⟨s, hs, e⟩ := hbi' _ hw2
      refine ⟨s, hs, e.trans ?_⟩
      change F.ψ (β (w / 2)) = _
      rw [f1 _ (by linarith [hw.2])]; congr 2; ring
    · rcases hs.1.eq_or_lt with h1 | h1
      · rw [← h1, hb.src, hx]; simp
      · have := K.dtheta hc (hb.sub le_rfl h1 hs.2)
        rwa [hb.src, hx] at this
  obtain ⟨b₁, B1, B2, B3, B4, _, B6⟩ := one hσ₁ rfl
  obtain ⟨b₂, D1, D2, _, D4, D5, D6⟩ := one hσ₅ ht
  have haP : F.ψ a 0 < F.ψ P 0 := B1.time_lt
  refine ⟨F.ψ P 0 - F.ψ a 0, sub_pos.2 haP, b₁, b₂, B1, D1, B2, D2, fun s hs => ?_, B3, ?_⟩
  · have e1 := B2 s hs
    have e2 := D2 s hs
    rcases le_or_gt (F.ψ a 0 + (F.ψ P 0 - F.ψ a 0) * s) (F.ψ m 0) with h | h
    · rw [min_eq_left h]
      have h1 := abs_le.1 (B6 s hs)
      have h2 := abs_le.1 (D6 s hs)
      have h3 := abs_le.1 hd
      rw [e1] at h1; rw [e2] at h2
      rw [abs_le]; constructor <;> linarith [h1.1, h1.2, h2.1, h2.2, h3.1, h3.2]
    · obtain ⟨w, hw, g1⟩ := B4 s hs (by rw [e1]; exact h)
      obtain ⟨w', hw', g2⟩ := D4 s hs (by rw [e2]; exact h)
      have hww : w = w' := by
        have g3 : F.ψ (σ₄ w) 0 = F.ψ (σ₄ w') 0 := by rw [← g1, ← g2, e1, e2]
        rcases lt_trichotomy w w' with h1 | h1 | h1
        · exact absurd g3 (hg.sub hw.1 h1 hw'.2).time_lt.ne
        · exact h1
        · exact absurd g3 (hg.sub hw'.1 h1 hw.2).time_lt.ne'
      rw [g1, g2, hww, sub_self, abs_zero]
      have := (F.maps m (hσ₄.src ▸ hσ₄.mem 0 (by simp))).1
      exact mul_nonneg zero_le_two (le_min (ha0.le.trans (by nlinarith [hs.1])) (le_of_lt this))
  · obtain ⟨w, hw, e⟩ := hY 0 (by simp)
    obtain ⟨s, hs, e'⟩ := D5 w hw
    rw [e, hσ₃.src] at e'
    refine ⟨s, ⟨lt_of_le_of_ne hs.1 fun h => ?_, hs.2⟩, e'⟩
    rw [← h, D1.src] at e'
    exact absurd (congrFun e' 0) (OChart.push hσ₂).time_lt.ne

/-! ## The limit -/

namespace SCorner

variable {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R)
include H

theorem mem_U' {X : V 3} (h : ‖X‖ < R) : X ∈ F.U := H.mem_U h

theorem e0_norm_le {v : ℝ} (hv : 0 ≤ v) : ‖v • (e0 : V 3)‖ ≤ v := by
  have _ := H.R_pos
  refine (pi_norm_le_iff_of_nonneg hv).2 fun i => ?_
  refine Fin.cases ?_ (fun i => ?_) i
  · rw [smul_e0_zero, Real.norm_of_nonneg hv]
  · simp [e0, hv]

/-- A point of `W` with norm at most `h/8` is before `h e₀`. -/
theorem before {h : ℝ} (hh : 0 < h) (hhR : h < R) {x : V 3} (hx : x ∈ F.W) (hxn : ‖x‖ ≤ h / 8) :
    Rel F.g F.W x (h • (e0 : V 3)) := by
  have h0 := abs_le.1 ((norm_le_pi_norm x 0).trans hxn)
  have e1 : (h • (e0 : V 3) - x) 0 = h - x 0 := by rw [Pi.sub_apply, smul_e0_zero]
  have hj : ∀ j : Fin 3, (h • (e0 : V 3) - x) j.succ * (h • (e0 : V 3) - x) j.succ ≤ (h / 8) ^ 2 := fun j => by
    have e2 : (h • (e0 : V 3) - x) j.succ = -x j.succ := by simp [e0]
    have h2 := abs_le.1 ((norm_le_pi_norm x j.succ).trans hxn)
    rw [e2]; nlinarith [h2.1, h2.2]
  have h3 : sdot (h • (e0 : V 3) - x) (h • (e0 : V 3) - x) ≤ 3 * (h / 8) ^ 2 := by
    rw [sdot, Fin.sum_univ_three]; linarith [hj 0, hj 1, hj 2]
  refine (H.step hx (H.mem_U ((H.e0_norm_le hh.le).trans_lt hhR)) (by rw [e1]; linarith [h0.2]) ?_).2
  rw [e1]
  have : (7 / 8 * h) ^ 2 ≤ (h - x 0) ^ 2 := pow_le_pow_left₀ (by positivity) (by linarith [h0.2]) 2
  nlinarith [sq_pos_of_pos hh]

set_option maxHeartbeats 1000000 in
/-- **Cone of the limits.** See the text at the top. -/
theorem cone_limit (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0)) :
    ∃ δ₀ > 0, ∀ {a a' : ℕ → V 3} {p p' : V 3}, ‖p‖ < δ₀ → ‖p'‖ < δ₀ → (∀ k, a k ∈ F.W) → (∀ k, a' k ∈ F.W) →
      Tendsto a atTop (𝓝 p) → Tendsto a' atTop (𝓝 p') → Tendsto (fun k => F.ψ (a k) 0) atTop (𝓝 0) →
      (∀ k, F.ψ (a' k) 0 = F.ψ (a k) 0) → (∀ k, ∀ j : Fin 3, |F.ψ (a' k) j.succ - F.ψ (a k) j.succ| ≤ 2 * F.ψ (a k) 0) →
      CFut (scale (1 / 2) (p' - p)) := by
  have hR := H.R_pos
  have hL := K.L_pos
  have hC := K.C_nonneg
  set ρ := R / 20 with hρ
  have hρ0 : 0 < ρ := by positivity
  have hU : Metric.closedBall (0 : V 3) (10 * ρ) ⊆ F.U := by
    rw [H.U_eq]; exact Metric.closedBall_subset_ball (by rw [hρ]; linarith)
  set P : V 3 := ρ • (e0 : V 3) with hPd
  have hPW : P ∈ F.W := H.vert_mem hρ0 (by rw [hρ]; linarith)
  obtain ⟨η, hη, hP⟩ := exists_box_of_nhds (O := {E | ‖F.χ E‖ < 2 * ρ}) (P := F.ψ P)
    ((ExtChart.χ_good hPW).2.1.continuousAt.norm.eventually (gt_mem_nhds (by
      beta_reduce; rw [ExtChart.χ_ψ hPW]; exact (H.e0_norm_le hρ0.le).trans_lt (by linarith))))
  -- the point `m = h e₀`
  have hσ : Tendsto (fun v : ℝ => F.ψ (v • e0) 0) (𝓝[>] 0) (𝓝 0) := by
    refine ht.comp (tendsto_nhdsWithin_iff.2 ⟨by simpa using tendsto_up (0 : V 3), ?_⟩)
    filter_upwards [Ioo_mem_nhdsGT (half_pos hR)] with v hv using H.vert_mem hv.1 hv.2
  have q0 : Tendsto (fun v : ℝ => F.ψ (v • e0) 0 ^ (1 / 4 : ℝ)) (𝓝[>] 0) (𝓝 0) := by
    have := hσ.rpow_const (p := 1 / 4) (Or.inr (by norm_num))
    rwa [Real.zero_rpow (by norm_num)] at this
  have q1 : Tendsto (fun v : ℝ => F.ψ (v • e0) 0 ^ (1 / 4 : ℝ) * (8 * L)) (𝓝[>] 0) (𝓝 0) := by simpa using q0.mul_const (8 * L)
  have q2 : Tendsto (fun v : ℝ => F.ψ (v • e0) 0 ^ (1 / 4 : ℝ) * (32 * L * C)) (𝓝[>] 0) (𝓝 0) := by
    simpa using q0.mul_const (32 * L * C)
  obtain ⟨h, h1, h2, hh⟩ := ((q1.eventually (gt_mem_nhds one_pos)).and ((q2.eventually (gt_mem_nhds (half_pos hη))).and
    (Ioo_mem_nhdsGT hρ0))).exists
  have hhR : h < R := by rw [hρ] at hh; linarith [hh.2]
  have hmW : h • (e0 : V 3) ∈ F.W := H.vert_mem hh.1 (by rw [hρ] at hh; linarith [hh.2])
  have hmP : Rel F.g F.W (h • (e0 : V 3)) P := by
    have := H.step_up (z := 0) (s := h) (t := ρ) (by rwa [zero_add]) (by rw [zero_add]; exact F.W_sub hPW) hh.2
    rwa [zero_add, zero_add] at this
  refine ⟨h / 16, by linarith [hh.1], fun {a a' p p'} hp hp' ha ha' hap hap' hat he hd => ?_⟩
  -- the point `Y = p' + v e₀`, `v → 0`
  have key : ∀ v ∈ Ioo 0 (h / 16), CFut (scale (1 / 2) (p' + v • (e0 : V 3) - p)) := by
    intro v hv
    set Y := p' + v • (e0 : V 3) with hY
    have hYn : ‖Y‖ ≤ h / 8 := (norm_add_le _ _).trans (by linarith [H.e0_norm_le hv.1.le, hv.2])
    have hYU : Y ∈ F.U := H.mem_U (hYn.trans_lt (by linarith [hh.1]))
    have ev1 := H.near_step ha' hap' hv.1 hYU
    obtain ⟨_, hYW, _⟩ := ev1.exists
    have hYm := H.before hh.1 hhR hYW hYn
    have hY0 := (F.maps _ hYW).1
    have ev2 : ∀ᶠ k in atTop, ‖a k‖ < h / 16 := hap.norm.eventually (gt_mem_nhds hp)
    have ev3 : ∀ᶠ k in atTop, 2 * F.ψ (a k) 0 < η / 2 := by
      have := hat.const_mul 2
      rw [mul_zero] at this
      exact this.eventually (gt_mem_nhds (half_pos hη))
    have ev4 : ∀ᶠ k in atTop, ∃ E ∈ F.ψ '' F.W, E 0 = F.ψ Y 0 ∧ (∀ j : Fin 3, |E j.succ - F.ψ Y j.succ| ≤
        2 * F.ψ (a k) 0 + F.ψ (a k) 0 ^ (1 / 4 : ℝ) * (32 * L * C)) ∧ CFut (scale (1 / 2) (F.χ E - a k)) := by
      filter_upwards [ev1, ev2, ev3] with k g1 g2 g3
      have ham := H.before hh.1 hhR (ha k) (by linarith)
      have h0 : 0 < F.ψ (a k) 0 := (F.maps _ (ha k)).1
      obtain ⟨ℓ, hℓ, b₁, b₂, B1, B2, B3, B4, B5, B6, s, hs, B7⟩ := two_curves K hc ham g1.2 hYm hmP (he k) (hd k 0)
      have hA : ∀ j : Fin 3, |b₂ 0 j.succ - b₁ 0 j.succ| ≤ 2 * F.ψ (a k) 0 := fun j => by
        rw [B1.src, B2.src]; exact hd k j
      have tm : F.ψ (a k) 0 ≤ F.ψ (h • e0) 0 := (push_rel ham).time_lt.le
      obtain ⟨g4, g5⟩ := shift_cone K hc hU h0 hℓ B1 B2 B3 B4 hA tm B5 h1.le B6 (by
        rw [ExtChart.χ_ψ (ha k)]; linarith [hh.2]) (fun E hE0 hE => le_of_lt (hP E fun i => by
          refine Fin.cases ?_ (fun j => ?_) i
          · rw [hE0, sub_self, abs_zero]; exact hη
          · exact (hE j).trans_lt (by linarith))) s hs
      rw [ExtChart.χ_ψ (ha k)] at g5
      refine ⟨_, g4, ?_, fun j => ?_, g5⟩
      · rw [← B7, B4 s (Ioc_subset_Icc_self hs)]; rfl
      · rw [← B7]
        exact fam_dist K hc h0 hℓ B2 B4 hA (Real.rpow_nonneg h0.le _) (Ioc_subset_Icc_self hs) j
    choose! E hE1 hE2 hE3 hE4 using fun k (hk : ∃ E ∈ F.ψ '' F.W, E 0 = F.ψ Y 0 ∧ (∀ j : Fin 3, |E j.succ - F.ψ Y j.succ| ≤
        2 * F.ψ (a k) 0 + F.ψ (a k) 0 ^ (1 / 4 : ℝ) * (32 * L * C)) ∧ CFut (scale (1 / 2) (F.χ E - a k))) => hk
    have hEl : Tendsto E atTop (𝓝 (F.ψ Y)) := by
      refine tendsto_pi_nhds.2 fun i => Fin.cases ?_ (fun j => ?_) i
      · exact tendsto_const_nhds.congr' (ev4.mono fun k hk => (hE2 k hk).symm)
      · refine tendsto_iff_norm_sub_tendsto_zero.2 (squeeze_zero' (.of_forall fun _ => norm_nonneg _)
          (ev4.mono fun k hk => hE3 k hk j) ?_)
        have := hat.rpow_const (p := 1 / 4) (Or.inr (by norm_num))
        rw [Real.zero_rpow (by norm_num)] at this
        simpa using (hat.const_mul 2).add (this.mul_const (32 * L * C))
    have hχ : Tendsto (fun k => F.χ (E k)) atTop (𝓝 Y) := by
      have := (ExtChart.χ_good hYW).2.1.continuousAt.tendsto.comp hEl
      rwa [ExtChart.χ_ψ hYW] at this
    exact isClosed_cfut.mem_of_tendsto (((scale (1 / 2)).continuous.tendsto _).comp (hχ.sub hap))
      (ev4.mono fun k hk => hE4 k hk)
  have hlim : Tendsto (fun v : ℝ => scale (1 / 2) (p' + v • (e0 : V 3) - p)) (𝓝[>] 0) (𝓝 (scale (1 / 2) (p' - p))) :=
    ((scale (1 / 2)).continuous.tendsto _).comp ((tendsto_up p').sub_const p)
  refine isClosed_cfut.mem_of_tendsto hlim ?_
  filter_upwards [Ioo_mem_nhdsGT (show 0 < h / 16 by linarith [hh.1])] with v hv using key v hv

/-- The limits are equal. -/
theorem limit_unique (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0)) :
    ∃ δ₀ > 0, ∀ {a a' : ℕ → V 3} {p p' : V 3}, ‖p‖ < δ₀ → ‖p'‖ < δ₀ → (∀ k, a k ∈ F.W) → (∀ k, a' k ∈ F.W) →
      Tendsto a atTop (𝓝 p) → Tendsto a' atTop (𝓝 p') → Tendsto (fun k => F.ψ (a k) 0) atTop (𝓝 0) →
      (∀ k, F.ψ (a' k) 0 = F.ψ (a k) 0) → (∀ k, ∀ j : Fin 3, |F.ψ (a' k) j.succ - F.ψ (a k) j.succ| ≤ 2 * F.ψ (a k) 0) →
      p' = p := by
  obtain ⟨δ₀, hδ₀, h⟩ := H.cone_limit K hc ht
  refine ⟨δ₀, hδ₀, fun {a a' p p'} hp hp' ha ha' hap hap' hat he hd => ?_⟩
  have h1 := h hp hp' ha ha' hap hap' hat he hd
  have h2 := h hp' hp ha' ha hap' hap (hat.congr fun k => (he k).symm) (fun k => (he k).symm) fun k j => by
    rw [abs_sub_comm, he k]; exact hd k j
  have e : p - p' = -(p' - p) := (neg_sub _ _).symm
  rw [e, map_neg] at h2
  have h3 := h1.antisymm h2
  refine sub_eq_zero.1 (funext fun i => ?_)
  have h4 := congrFun h3 i
  revert h4
  refine Fin.cases (fun h4 => ?_) (fun j h4 => ?_) i
  · rw [scale_zero] at h4
    exact (mul_eq_zero.1 h4).resolve_left (Real.sqrt_ne_zero'.2 (by norm_num))
  · rw [scale_succ] at h4
    exact (mul_eq_zero.1 h4).resolve_left (Real.sqrt_ne_zero'.2 (by norm_num))

end SCorner

end Flrw.Gen
