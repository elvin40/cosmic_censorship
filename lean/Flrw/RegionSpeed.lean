import Flrw.RegionWedge

/-! # Facts that need only the speed bound `C/t`

Limits of timelike curves, `Stay`, and the limit of `θ` on the vertical segment above a boundary point. The proofs are those of
`PerturbedCapture.lean` and `PerturbedAngle.lean`, with `SpeedBd` in place of `ConeBd`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {𝔥 : Met 3} {T C c : ℝ}

theorem SpeedBd.dtheta (K : SpeedBd 𝔥 T C) (hc : c ≤ T) {γ : ℝ → V 3} {x y : V 3}
    (h : TL 𝔥 (tslab 3 (Ioo 0 c)) γ x y) : |y 1 - x 1| ≤ y 0 - x 0 :=
  dx_gen (S := tslab 3 (Ioo 0 c)) (φ := fun t => t) (φ' := fun _ => 1) (0 : Fin 3) (fun _ _ => hasDerivAt_id _) (fun _ _ => contDiffAt_id)
    (fun z hz v hv => by rw [one_mul]; exact (K z v hz.1 (hz.2.le.trans hc) hv).1) h

theorem SpeedBd.dx (K : SpeedBd 𝔥 T C) (hc : c ≤ T) {γ : ℝ → V 3} {x y : V 3}
    (h : TL 𝔥 (tslab 3 (Ioo 0 c)) γ x y) (j : Fin 3) :
    |y j.succ - x j.succ| ≤ C * Real.log (y 0) - C * Real.log (x 0) :=
  dx_gen (S := tslab 3 (Ioo 0 c)) (φ := fun t => C * Real.log t) (φ' := fun t => C / t) j
    (fun _ hz => ((Real.hasDerivAt_log (ne_of_gt hz.1)).const_mul C).congr_deriv (div_eq_mul_inv _ _).symm)
    (fun _ hz => contDiffAt_const.mul (Real.contDiffAt_log.2 (ne_of_gt hz.1)))
    (fun z hz v hv => (K z v hz.1 (hz.2.le.trans hc) hv).2 j) h

/-- A chronological family has a limit, if its time has a positive limit. -/
theorem SpeedBd.lim_of_time (K : SpeedBd 𝔥 T C) (hc : c ≤ T) {l : Filter ℝ} [l.NeBot] {f : ℝ → V 3} {a b : ℝ}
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
theorem stay_of_speed (K : SpeedBd 𝔥 T C) (hc : c ≤ T) {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {B : ℝ} (hBc : B < c)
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

namespace SCorner

variable {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R)
include H

/-- On the vertical line above a boundary point the time tends to `0` and `θ` converges, at a rate given by the time. -/
theorem bottom_speed (K : SpeedBd 𝔥 T C) (hc : c ≤ T) {z : V 3} (hz : z ∈ F.U) (hzW : z ∉ F.W) {ρ : ℝ} (hρ : 0 < ρ)
    (hW : ∀ v, 0 < v → v ≤ ρ → z + v • (e0 : V 3) ∈ F.W) :
    ∃ Θ : ℝ, Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 0) ∧
      Tendsto (fun v : ℝ => F.ψ (z + v • e0) 1) (𝓝[>] 0) (𝓝 Θ) ∧
      ∀ v, 0 < v → v ≤ ρ → |F.ψ (z + v • e0) 1 - Θ| ≤ F.ψ (z + v • e0) 0 := by
  have hrel : ∀ s t : ℝ, 0 < s → s < t → t ≤ ρ → Rel 𝔥 (tslab 3 (Ioo 0 c)) (F.ψ (z + s • e0)) (F.ψ (z + t • e0)) :=
    fun s t h1 h2 h3 => push_rel (H.step_up (hW s h1 (h2.le.trans h3)) (F.W_sub (hW t (h1.trans h2) h3)) h2)
  have hpos : ∀ v, 0 < v → v ≤ ρ → F.ψ (z + v • e0) 0 ∈ Ioo 0 c := fun v h1 h2 => F.maps _ (hW v h1 h2)
  have hev : ∀ᶠ v in 𝓝[>] (0 : ℝ), v ∈ Ioo 0 ρ := Ioo_mem_nhdsGT hρ
  obtain ⟨τ, hτ⟩ : ∃ τ, Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 τ) :=
    ⟨_, MonotoneOn.tendsto_nhdsWithin_Ioo_right (f := fun v : ℝ => F.ψ (z + v • e0) 0) (x := 0) (y := ρ)
      ⟨ρ / 2, by linarith, by linarith⟩ (fun s hs t ht h => by
        rcases h.eq_or_lt with h | h
        · rw [h]
        · exact (hrel s t hs.1 h ht.2.le).time_lt.le)
      ⟨0, by rintro _ ⟨t, ht, rfl⟩; exact (hpos t ht.1 ht.2.le).1.le⟩⟩
  have hτ0 : τ = 0 := by
    refine le_antisymm (not_lt.1 fun h => hzW ?_) (ge_of_tendsto hτ (hev.mono fun v hv => (hpos v hv.1 hv.2.le).1.le))
    obtain ⟨Q, hQ, hQ0⟩ := K.lim_of_time hc (Ioo_mem_nhdsGT hρ) (fun s t h1 h2 h3 => hrel s t h1 h2 h3.le) h hτ
    have hτc : τ < c := by
      refine (le_of_tendsto hτ (hev.mono fun v hv => (hrel v ρ hv.1 hv.2 le_rfl).time_lt.le)).trans_lt (hpos ρ hρ le_rfl).2
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hρ
    have hu1 : Tendsto u atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
    exact F.closed (fun k => z + u k • e0) z Q (fun k => hW _ (hu k).1 (hu k).2.le) ((tendsto_up z).comp hu1) hz
      (show Q 0 ∈ Ioo 0 c by rw [hQ0]; exact ⟨h, hτc⟩) (hQ.comp hu1)
  rw [hτ0] at hτ
  have hd : ∀ s t : ℝ, 0 < s → s < t → t ≤ ρ → |F.ψ (z + t • e0) 1 - F.ψ (z + s • e0) 1| ≤
      F.ψ (z + t • e0) 0 - F.ψ (z + s • e0) 0 := fun s t h1 h2 h3 => by
    obtain ⟨γ, hγ⟩ := hrel s t h1 h2 h3; exact K.dtheta hc hγ
  obtain ⟨Θ, hΘ⟩ := KasnerOn.exists_lim_of_dom (h := fun v : ℝ => F.ψ (z + v • e0) 1) hτ (Ioo_mem_nhdsGT hρ)
    fun s hs t ht => by
      rcases lt_trichotomy s t with h | h | h
      · rw [abs_sub_comm, abs_sub_comm (F.ψ (z + s • e0) 0)]
        exact (hd s t hs.1 h ht.2.le).trans (le_abs_self _)
      · rw [h]; simp
      · exact (hd t s ht.1 h hs.2.le).trans (le_abs_self _)
  refine ⟨Θ, hτ, hΘ, fun v h1 h2 => le_of_tendsto (hΘ.const_sub _).abs ?_⟩
  filter_upwards [Ioo_mem_nhdsGT h1] with s hs
  linarith [hd s v hs.1 hs.2 h2, (hpos s hs.1 (hs.2.le.trans h2)).1]

end SCorner

end Flrw.Gen
