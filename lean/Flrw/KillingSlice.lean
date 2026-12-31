import Flrw.RegionSpike

/-! # Metrics with a translation symmetry in a direction that expands toward `t = 0`: hypotheses, slices

`KillingGrowth 𝔥 T i m Λ`: the metric `𝔥` does not depend on `xᵢ`, and on the slices `t = constant` it is at least
`m(t)² dxᵢ²` with `m(t) → ∞` for `t → 0`. The coordinate speeds are bounded on each set `t ≥ τ > 0`. Nothing is assumed about the
rate of the speeds at `t = 0`, and nothing about the variation of the light cones in the other directions.

This file has the facts that need only the bounds: `stay_of_loc`, `vert_time`, and the slice estimate `slice`. The proofs are those of
`RegionSpeed.lean` and `PerturbedSlice.lean`. The symmetry is used in `KillingCapture.lean`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {𝔥 : Met n} {T c : ℝ}

/-- For `0 < τ ≤ t ≤ T` the coordinate speeds are bounded by a constant that can depend on `τ`. -/
def LocSpeed (𝔥 : Met n) (T : ℝ) : Prop := ∀ τ > 0, ∃ C : ℝ, ∀ z : V n, τ ≤ z 0 → z 0 ≤ T → ∀ v, FutAt 𝔥 z v →
  ∀ j : Fin n, |v j.succ| ≤ C * v 0

/-- **A translation symmetry in an expanding direction.** -/
structure KillingGrowth (𝔥 : Met n) (T : ℝ) (i : Fin n) (m Λ : ℝ → ℝ) : Prop where
  /-- The metric does not depend on `xᵢ`. -/
  symm : ∀ (s : ℝ) (z : V n), 𝔥 (z + Pi.single i.succ s) = 𝔥 z
  /-- The coordinate speeds are bounded away from `t = 0`. -/
  speed : LocSpeed 𝔥 T
  /-- `𝔥(w,w) ≥ m(t)² wᵢ²` for vectors tangent to the slices. For other vectors a multiple of `(w⁰)²` is added. -/
  grow : ∀ z : V n, 0 < z 0 → z 0 ≤ T → ∀ w : V n, (m (z 0) * w i.succ) ^ 2 ≤ 𝔥 z w w + Λ (z 0) * w 0 ^ 2
  m_pos : ∀ t, 0 < t → t ≤ T → 0 < m t
  /-- The expansion is unbounded. No rate is assumed. -/
  m_lim : Tendsto m (𝓝[>] 0) atTop

/-- The bounds pass to smaller times. -/
theorem KillingGrowth.mono {i : Fin n} {m Λ : ℝ → ℝ} (K : KillingGrowth 𝔥 T i m Λ) (hc : c ≤ T) : KillingGrowth 𝔥 c i m Λ where
  symm := K.symm
  speed τ hτ := (K.speed τ hτ).imp fun _ h z h1 h2 => h z h1 (h2.trans hc)
  grow z h0 h1 := K.grow z h0 (h1.trans hc)
  m_pos t h0 h1 := K.m_pos t h0 (h1.trans hc)
  m_lim := K.m_lim

theorem tl_time_le {S : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 S γ x y) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) :
    x 0 ≤ γ t 0 := by
  rcases ht.1.eq_or_lt with h0 | h0
  · rw [← h0, h.src]
  · have := (h.sub le_rfl h0 ht.2).time_lt
    rw [h.src] at this; exact this.le

/-- A chronological family has a limit, if its time has a positive limit. -/
theorem LocSpeed.lim_of_time (K : LocSpeed 𝔥 T) (hc : c ≤ T) {l : Filter ℝ} [l.NeBot] {f : ℝ → V n} {a b : ℝ}
    (hl : Ioo a b ∈ l) (hf : ∀ s t : ℝ, a < s → s < t → t < b → Rel 𝔥 (tslab n (Ioo 0 c)) (f s) (f t)) {τ : ℝ} (hτ : 0 < τ)
    (hT : Tendsto (fun s => f s 0) l (𝓝 τ)) : ∃ Q : V n, Tendsto f l (𝓝 Q) ∧ Q 0 = τ := by
  obtain ⟨C, hC⟩ := K (τ / 2) (half_pos hτ)
  have hG : {s | s ∈ Ioo a b ∧ τ / 2 < f s 0} ∈ l := inter_mem hl (hT.eventually (lt_mem_nhds (half_lt_self hτ)))
  have key : ∀ j : Fin n, ∃ H, Tendsto (fun s => f s j.succ) l (𝓝 H) := fun j => by
    refine KasnerOn.exists_lim_of_dom (hT.const_mul C) hG fun s hs t ht => ?_
    have aux : ∀ s t : ℝ, s ∈ Ioo a b ∧ τ / 2 < f s 0 → s < t → t < b →
        |f s j.succ - f t j.succ| ≤ |C * f s 0 - C * f t 0| := fun s t h1 h2 h3 => by
      obtain ⟨γ, hγ⟩ := hf s t h1.1.1 h2 h3
      have h4 := hγ.mono (R := {z : V n | τ / 2 < z 0 ∧ z 0 < c}) fun u hu =>
        ⟨h1.2.trans_le (tl_time_le hγ hu), (hγ.mem u hu).2⟩
      rw [abs_sub_comm (f s j.succ), abs_sub_comm (C * _)]
      exact (dx_gen (S := {z : V n | τ / 2 < z 0 ∧ z 0 < c}) (φ := fun t => C * t) (φ' := fun _ => C) j (fun _ _ => by simpa using (hasDerivAt_id _).const_mul C)
        (fun _ _ => by fun_prop) (fun z hz v hv => hC z hz.1.le (hz.2.le.trans hc) v hv j) h4).trans (le_abs_self _)
    rcases lt_trichotomy s t with h | h | h
    · exact aux s t hs h ht.1.2
    · rw [h]; simp
    · have := aux t s ht h hs.1.2
      rw [abs_sub_comm, abs_sub_comm (C * _)] at this; exact this
  choose Q hQ using key
  exact ⟨vc τ Q, tendsto_pi_nhds.2 fun i => Fin.cases hT (fun j => hQ j) i, rfl⟩

/-- `Stay`, if the time in the chart is at most `B < c`. -/
theorem stay_of_loc (K : LocSpeed 𝔥 T) (hc : c ≤ T) {F : OChart (tslab n (Ioo 0 c)) 𝔥} {B : ℝ} (hBc : B < c)
    (hB : ∀ z ∈ F.W, F.ψ z 0 ≤ B) : F.Stay := by
  have exit : ∀ {γ : ℝ → V n} {x y : V n}, TL F.g F.U γ x y → (∀ t ∈ Ico (0 : ℝ) 1, γ t ∈ F.W) → y ∈ F.W := by
    intro γ x y hγ hW
    have hrel : ∀ s t : ℝ, 0 ≤ s → s < t → t < 1 → Rel 𝔥 (tslab n (Ioo 0 c)) (F.ψ (γ s)) (F.ψ (γ t)) :=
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

variable {F : OChart (tslab n (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R)
include H

/-- On the vertical line above a boundary point of the chart the time tends to `0`. -/
theorem vert_time (K : LocSpeed 𝔥 T) (hc : c ≤ T) {z : V n} (hz : z ∈ F.U) (hzW : z ∉ F.W) {ρ : ℝ} (hρ : 0 < ρ)
    (hW : ∀ v, 0 < v → v ≤ ρ → z + v • (e0 : V n) ∈ F.W) :
    Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 0) := by
  have hrel : ∀ s t : ℝ, 0 < s → s < t → t ≤ ρ → Rel 𝔥 (tslab n (Ioo 0 c)) (F.ψ (z + s • e0)) (F.ψ (z + t • e0)) :=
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
  rwa [hτ0] at hτ

/-- For small `t` each vertical line in the box contains a point with time `t`. -/
theorem slice_point' (K : LocSpeed 𝔥 T) (hc : c ≤ T) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ y : V n, y 0 = 0 → sdot y y ≤ δ ^ 2 →
      ∃ v : ℝ, y + v • (e0 : V n) ∈ F.W ∧ F.ψ (y + v • e0) 0 = t := by
  have htop : cbox n δ ∩ {z : V n | z 0 = 2 * δ} ⊆ F.W := fun z hz => by
    have h1 : (z + (-(2 * δ)) • (e0 : V n)) 0 = 0 := by rw [up_zero, hz.2]; ring
    obtain ⟨f, _, h2, _, h3⟩ := H.vert_exists hδ hδR h1 (by rw [up_sdot]; exact hz.1.1)
    have := h3 (2 * δ) h2 le_rfl
    rwa [show z + (-(2 * δ)) • (e0 : V n) + (2 * δ) • e0 = z by module] at this
  have hK : IsCompact (cbox n δ ∩ {z : V n | z 0 = 2 * δ}) :=
    (isCompact_cbox hδ.le).inter_right (isClosed_eq (continuous_apply 0) continuous_const)
  have hψ0 : ContinuousOn (fun z => F.ψ z 0) F.W := (continuous_apply (0 : Fin (n + 1))).comp_continuousOn F.contOn_ψ
  obtain ⟨q, hq, hmin⟩ := hK.exists_isMinOn ⟨(2 * δ) • (e0 : V n), ⟨by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos (by linarith)]⟩, smul_e0_zero _⟩ (hψ0.mono htop)
  refine ⟨F.ψ q 0, (F.maps q (htop hq)).1, fun t ht y hy0 hy => ?_⟩
  obtain ⟨f, h1, h2, h3, h4⟩ := H.vert_exists hδ hδR hy0 hy
  have hr : 0 < 2 * δ - f := by linarith
  have e : ∀ v : ℝ, y + f • (e0 : V n) + v • e0 = y + (f + v) • e0 := fun v => by module
  have hbox : ∀ v : ℝ, |v| ≤ 2 * δ → y + v • (e0 : V n) ∈ cbox n δ := fun v hv =>
    ⟨by rwa [up_sdot], by rwa [up_zero, hy0, zero_add]⟩
  have hx₁ := H.vert_time K hc
    (H.mem_U ((cbox_norm hδ.le (hbox f (abs_le.2 ⟨h1, h2.le⟩))).trans_lt hδR)) h3 hr fun v a b => by
      rw [e]; exact h4 _ (by linarith) (by linarith)
  obtain ⟨v, h5, h6⟩ := ((hx₁.eventually (gt_mem_nhds ht.1)).and (Ioo_mem_nhdsGT hr)).exists
  rw [e] at h5
  have hc : ContinuousOn (fun v : ℝ => F.ψ (y + v • e0) 0) (Icc (f + v) (2 * δ)) :=
    hψ0.comp (by fun_prop) fun s hs => h4 s (by linarith [hs.1, h6.1]) hs.2
  have h7 : F.ψ q 0 ≤ F.ψ (y + (2 * δ) • e0) 0 := hmin ⟨hbox _ (abs_of_pos (by linarith)).le, by
    change (y + (2 * δ) • (e0 : V n)) 0 = _; rw [up_zero, hy0, zero_add]⟩
  obtain ⟨s, hs, hst⟩ := intermediate_value_Icc (by linarith [h6.2]) hc ⟨h5.le, ht.2.le.trans h7⟩
  exact ⟨s, h4 s (by linarith [hs.1, h6.1]) hs.2, hst⟩

variable {i : Fin n} {m Λ : ℝ → ℝ}

omit H in
/-- The derivative of the coordinate `xᵢ`, for a vector `w` with bounded space part. -/
theorem dx_bound' (K : KillingGrowth 𝔥 T i m Λ) (hc : c ≤ T) {z : V n} (hz : z ∈ F.W) (w : V n) {A : ℝ} (hA : 0 ≤ A)
    (hw : 3 / 2 * sdot w w ≤ A ^ 2) :
    |fderiv ℝ F.ψ z w i.succ| ≤ (m (F.ψ z 0))⁻¹ * (A + √|Λ (F.ψ z 0)| * |fderiv ℝ F.ψ z w 0|) := by
  have hzS : F.ψ z 0 ∈ Ioo 0 c := F.maps z hz
  have h1 := K.grow _ hzS.1 (hzS.2.le.trans hc) (fderiv ℝ F.ψ z w)
  have hq := K.m_pos _ hzS.1 (hzS.2.le.trans hc)
  rw [F.isometry z hz w w] at h1
  have h2 := (abs_le.1 (F.near z (F.W_sub hz) w)).2
  rw [η_eq] at h2
  set τ := fderiv ℝ F.ψ z w 0
  set X := fderiv ℝ F.ψ z w i.succ
  set Λ' := Λ (F.ψ z 0)
  have h4 : |m (F.ψ z 0) * X| ≤ A + √|Λ'| * |τ| := by
    refine abs_le_of_sq_le_sq ?_ (by positivity)
    have h5 : 0 ≤ A * (√|Λ'| * |τ|) := by positivity
    have h6 := sq_nonneg (w 0)
    have h7 : Λ' * τ ^ 2 ≤ |Λ'| * τ ^ 2 := mul_le_mul_of_nonneg_right (le_abs_self _) (sq_nonneg _)
    have h8 : (√|Λ'| * |τ|) ^ 2 = |Λ'| * τ ^ 2 := by rw [mul_pow, Real.sq_sqrt (abs_nonneg _), sq_abs]
    rw [add_sq, h8]
    linarith
  rw [abs_mul, abs_of_pos hq] at h4
  rw [← div_eq_inv_mul, le_div_iff₀ hq]; linarith

set_option maxHeartbeats 400000 in
/-- **The slice estimate.** Two points of the box with the same small time `t` have `|Δxᵢ| ≤ 3 δ / m(t)`. -/
theorem slice' (K : KillingGrowth 𝔥 T i m Λ) (hc : c ≤ T) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R) :
    ∃ t₀ > 0, ∀ t ∈ Ioo 0 t₀, ∀ z ∈ F.W ∩ cbox n δ, ∀ z' ∈ F.W ∩ cbox n δ, F.ψ z 0 = t → F.ψ z' 0 = t →
      F.ψ z' i.succ - F.ψ z i.succ ≤ 3 * δ * (m t)⁻¹ := by
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice_point' K.speed hc hδ hδR
  refine ⟨t₀, ht₀, fun t ht z hz z' hz' hzt hzt' => ?_⟩
  let y : ℝ → V n := fun u => vc 0 fun j => z j.succ + u * (z' j.succ - z j.succ)
  let S := ∑ j : Fin n, (z' j.succ - z j.succ) ^ 2
  have hz1 : ∑ j : Fin n, z j.succ ^ 2 ≤ δ ^ 2 := by simpa only [sdot, ← sq] using hz.2.1
  have hz2 : ∑ j : Fin n, z' j.succ ^ 2 ≤ δ ^ 2 := by simpa only [sdot, ← sq] using hz'.2.1
  have hS : S ≤ 4 * δ ^ 2 := by
    calc S ≤ ∑ j : Fin n, (2 * z' j.succ ^ 2 + 2 * z j.succ ^ 2) := Finset.sum_le_sum fun j _ => by
          nlinarith [sq_nonneg (z' j.succ + z j.succ)]
      _ = 2 * ∑ j : Fin n, z' j.succ ^ 2 + 2 * ∑ j : Fin n, z j.succ ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
      _ ≤ _ := by linarith
  have hy : ∀ u ∈ Icc (0 : ℝ) 1, sdot (y u) (y u) ≤ δ ^ 2 := fun u hu => by
    have h1 : 0 ≤ 1 - u := by linarith [hu.2]
    calc sdot (y u) (y u) ≤ ∑ j : Fin n, ((1 - u) * z j.succ ^ 2 + u * z' j.succ ^ 2) :=
          Finset.sum_le_sum fun j _ => by
            have := mul_nonneg (mul_nonneg hu.1 h1) (sq_nonneg (z' j.succ - z j.succ))
            simp only [y, vc_succ]; nlinarith
      _ = (1 - u) * ∑ j : Fin n, z j.succ ^ 2 + u * ∑ j : Fin n, z' j.succ ^ 2 := by
          rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
      _ ≤ (1 - u) * δ ^ 2 + u * δ ^ 2 := add_le_add (mul_le_mul_of_nonneg_left hz1 h1)
          (mul_le_mul_of_nonneg_left hz2 hu.1)
      _ = δ ^ 2 := by ring
  choose! v hvW hvt using fun u (hu : u ∈ Icc (0 : ℝ) 1) => hsl t ht (y u) (vc_zero _ _) (hy u hu)
  let c' : ℝ → V n := fun u => y u + v u • (e0 : V n)
  have cs : ∀ u (j : Fin n), c' u j.succ = z j.succ + u * (z' j.succ - z j.succ) := fun u j => up_succ _ _ _
  -- the end points
  have hend : ∀ u ∈ Icc (0 : ℝ) 1, ∀ q ∈ F.W, F.ψ q 0 = t → (∀ j : Fin n, c' u j.succ = q j.succ) → c' u = q := by
    intro u hu q hq hqt h
    have h1 := H.achronal (hvW u hu) hq ((hvt u hu).trans hqt.symm)
    have h2 : sdot (q - c' u) (q - c' u) = 0 := Finset.sum_eq_zero fun j _ => by
      rw [Pi.sub_apply, h, sub_self, mul_zero]
    change (q - c' u) 0 ^ 2 ≤ 3 * sdot (q - c' u) (q - c' u) at h1
    rw [h2, mul_zero] at h1
    have h3 : (q - c' u) 0 = 0 := pow_eq_zero_iff two_ne_zero |>.1 (le_antisymm h1 (sq_nonneg _))
    funext j; refine Fin.cases ?_ h j
    rw [Pi.sub_apply] at h3; linarith
  have c0 : c' 0 = z := hend 0 (by simp) z hz.1 hzt fun j => by rw [cs]; ring
  have c1 : c' 1 = z' := hend 1 (by simp) z' hz'.1 hzt' fun j => by rw [cs]; ring
  -- the slice is a Lipschitz graph
  have hw : ∀ u u', sdot (c' u' - c' u) (c' u' - c' u) = (u' - u) ^ 2 * S := fun u u' => by
    simp only [sdot, S, Finset.mul_sum, Pi.sub_apply, cs]
    exact Finset.sum_congr rfl fun j _ => by ring
  have hlip : ∀ u ∈ Icc (0 : ℝ) 1, ∀ u' ∈ Icc (0 : ℝ) 1, ‖c' u' - c' u‖ ≤ 4 * δ * |u' - u| := fun u hu u' hu' => by
    have h1 := H.achronal (hvW u hu) (hvW u' hu') ((hvt u hu).trans (hvt u' hu').symm)
    change (c' u' - c' u) 0 ^ 2 ≤ 3 * sdot (c' u' - c' u) (c' u' - c' u) at h1
    refine abs_le_of_sq_le_sq' ?_ (by positivity) |>.2
    refine (norm_sq_le _).trans ?_
    rw [hw] at h1 ⊢
    have h2 := mul_le_mul_of_nonneg_left hS (sq_nonneg (u' - u))
    rw [mul_pow, sq_abs]; linarith
  have hcont : ContinuousOn c' (Icc 0 1) := by
    intro u hu
    refine tendsto_iff_norm_sub_tendsto_zero.2 ?_
    have h1 : Tendsto (fun u' => 4 * δ * |u' - u|) (𝓝[Icc 0 1] u) (𝓝 0) := by
      have : Continuous fun u' => 4 * δ * |u' - u| := by fun_prop
      simpa using (this.tendsto u).mono_left nhdsWithin_le_nhds
    refine squeeze_zero' (.of_forall fun _ => norm_nonneg _) ?_ h1
    filter_upwards [self_mem_nhdsWithin] with u' hu' using hlip u hu u' hu'
  have htS : t ∈ Ioo 0 c := by have := F.maps z hz.1; rw [← hzt]; exact this
  set P := (m t)⁻¹ with hP
  have hP0 : 0 < P := inv_pos.2 (K.m_pos _ htS.1 (htS.2.le.trans hc))
  set q := √|Λ t| with hq
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hφ : ContinuousOn (fun u => F.ψ (c' u) i.succ - F.ψ z i.succ) (Icc 0 1) :=
    ((continuous_apply i.succ).comp_continuousOn (F.contOn_ψ.comp hcont fun u hu => hvW u hu)).sub
      continuousOn_const
  have hB : ∀ u : ℝ, HasDerivAt (fun u => 3 * δ * P * u) (3 * δ * P) u := fun u => by
    simpa using (hasDerivAt_id u).const_mul (3 * δ * P)
  have main := image_le_of_liminf_slope_right_le_deriv_boundary hφ (B := fun u => 3 * δ * P * u)
    (B' := fun _ => 3 * δ * P) (by simp [c0]) (fun u _ => (hB u).continuousAt.continuousWithinAt)
    (fun u _ => (hB u).hasDerivWithinAt) (fun u hu r hr => Eventually.frequently ?_)
    (right_mem_Icc.2 zero_le_one)
  · rw [c1, mul_one] at main; exact main
  -- the slope at one point
  have hu' := Ico_subset_Icc_self hu
  let ε := (r - 3 * δ * P) / (4 * δ * (P * q + 1) + 1)
  have hε : 0 < ε := div_pos (sub_pos.2 hr) (by positivity)
  have hε1 : ε * (4 * δ * (P * q + 1)) < r - 3 * δ * P := by
    have : ε * (4 * δ * (P * q + 1) + 1) = r - 3 * δ * P := div_mul_cancel₀ _ (by positivity)
    linarith
  have hd := (((F.smooth _ (hvW u hu')).differentiableAt (by norm_num)).hasFDerivAt.isLittleO.def hε)
  have hcr : Tendsto c' (𝓝[>] u) (𝓝 (c' u)) := by
    have := (hcont u hu').tendsto
    refine this.mono_left ?_
    rw [← nhdsWithin_Ioo_eq_nhdsGT hu.2]
    exact nhdsWithin_mono _ fun s hs => ⟨hu.1.trans hs.1.le, hs.2.le⟩
  filter_upwards [hcr.eventually hd, Ioo_mem_nhdsGT hu.2] with s hs hs1
  have hsI : s ∈ Icc (0 : ℝ) 1 := ⟨hu.1.trans hs1.1.le, hs1.2.le⟩
  have hsu : 0 < s - u := sub_pos.2 hs1.1
  have h1 : ‖c' s - c' u‖ ≤ 4 * δ * (s - u) := by simpa only [abs_of_pos hsu] using hlip u hu' s hsI
  have h2 := hs.trans (mul_le_mul_of_nonneg_left h1 hε.le)
  set E := F.ψ (c' s) - F.ψ (c' u) - fderiv ℝ F.ψ (c' u) (c' s - c' u) with hE
  have hE0 := (norm_le_pi_norm E 0).trans h2
  have hEi := (norm_le_pi_norm E i.succ).trans h2
  have h3 : fderiv ℝ F.ψ (c' u) (c' s - c' u) 0 = -E 0 := by
    have a1 : F.ψ (c' s) 0 = t := hvt s hsI
    have a2 : F.ψ (c' u) 0 = t := hvt u hu'
    simp only [hE, Pi.sub_apply, a1, a2]; ring
  have h4 := dx_bound' K hc (hvW u hu') (c' s - c' u) (A := 3 * δ * (s - u)) (by positivity) (by
    rw [hw]
    have := mul_le_mul_of_nonneg_left hS (sq_nonneg (s - u))
    have := mul_nonneg (sq_nonneg δ) (sq_nonneg (s - u))
    nlinarith)
  change |fderiv ℝ F.ψ (c' u) (c' s - c' u) i.succ| ≤ (m (F.ψ (c' u) 0))⁻¹ * (_ + √|Λ (F.ψ (c' u) 0)| * _) at h4
  rw [show F.ψ (c' u) 0 = t from hvt u hu', ← hP, ← hq, h3, abs_neg] at h4
  rw [Real.norm_eq_abs] at hE0 hEi
  have h5 := mul_le_mul_of_nonneg_left hE0 (mul_nonneg hP0.le hq0)
  have h6 : F.ψ (c' s) i.succ - F.ψ (c' u) i.succ = E i.succ + fderiv ℝ F.ψ (c' u) (c' s - c' u) i.succ := by
    simp only [hE, Pi.sub_apply]; ring
  rw [slope_def_field, div_lt_iff₀ hsu, sub_sub_sub_cancel_right, h6]
  have h7 := le_of_abs_le hEi
  have h8 := le_of_abs_le h4
  have h9 := mul_lt_mul_of_pos_right hε1 hsu
  have h10 : ε * (4 * δ * (P * q + 1)) * (s - u) = ε * (4 * δ * (s - u)) + P * q * (ε * (4 * δ * (s - u))) := by ring
  rw [mul_add, ← mul_assoc P q] at h8
  rw [h10] at h9
  linarith

end SCorner

end Flrw.Gen
