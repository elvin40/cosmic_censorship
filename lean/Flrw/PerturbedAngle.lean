import Flrw.PerturbedCapture

/-! # The angles of the boundary points in a chart fill an interval

`SCorner.exists_angle`: let `0` be a boundary point of the chart at which the time tends to `0`. For each dense set `D` of
angles the chart contains a boundary point over an angle of `D`. So an obstruction at the angles of a dense set excludes
each boundary point (`no_corner_of_dense`). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {𝔥 : Met 3} {T C L c : ℝ} {r : Fin 3 → ℝ → ℝ → ℝ}

/-- `Apex.edge` for this domain. -/
theorem edge_slab {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {δ : ℝ} (hδ : 0 < δ) (hU : cbox 3 δ ⊆ F.U) {u : ℝ → V 3}
    (hu : Continuous u) (hS : ∀ s ∈ Icc (0 : ℝ) 1, u s ∈ tslab 3 (Ioo 0 c)) (h0 : u 0 ∈ F.ψ '' (F.W ∩ box 3 δ))
    {s₁ : ℝ} (hs₁ : s₁ ∈ Icc (0 : ℝ) 1) (h1 : u s₁ ∉ F.ψ '' (F.W ∩ box 3 δ)) :
    ∃ s ∈ Icc (0 : ℝ) 1, ∃ z ∈ F.W, z ∈ cbox 3 δ ∧ z ∉ box 3 δ ∧ F.ψ z = u s := by
  have hO : IsOpen (F.ψ '' (F.W ∩ box 3 δ)) := by
    refine isOpen_iff_mem_nhds.2 ?_
    rintro _ ⟨z, ⟨hz, hzO⟩, rfl⟩
    obtain ⟨h1, h2, _⟩ := ExtChart.χ_good hz
    have h3 : F.χ ⁻¹' box 3 δ ∈ 𝓝 (F.ψ z) := h2.continuousAt.preimage_mem_nhds (by
      rw [ExtChart.χ_ψ hz]; exact (isOpen_box δ).mem_nhds hzO)
    filter_upwards [h1, h3] with P a1 a2
    exact ⟨F.χ P, ⟨(ExtChart.χ_mem a1).1, a2⟩, (ExtChart.χ_mem a1).2⟩
  have hK : IsCompact (Icc (0 : ℝ) 1 ∩ u ⁻¹' (F.ψ '' (F.W ∩ box 3 δ))ᶜ) :=
    isCompact_Icc.inter_right (hO.isClosed_compl.preimage hu)
  obtain ⟨s, ⟨hs, hsO⟩, hmin⟩ := hK.exists_isLeast ⟨s₁, hs₁, h1⟩
  have hs0 : 0 < s := lt_of_le_of_ne hs.1 fun h => hsO (by rw [← h]; exact h0)
  obtain ⟨t, _, ht, htl⟩ := exists_seq_strictMono_tendsto' hs0
  have htO : ∀ k, u (t k) ∈ F.ψ '' (F.W ∩ box 3 δ) := fun k => by
    by_contra h
    exact absurd (hmin ⟨⟨(ht k).1.le, (ht k).2.le.trans hs.2⟩, h⟩) (not_le.2 (ht k).2)
  choose z hz hzt using htO
  obtain ⟨Z, hZ, φ, hφ, hl⟩ := (isCompact_cbox (n := 3) hδ.le).tendsto_subseq (x := z)
    fun k => ⟨(hz k).2.1.le, (hz k).2.2.le⟩
  have hlu : Tendsto (fun k => F.ψ (z (φ k))) atTop (𝓝 (u s)) := by
    simp only [hzt]
    exact ((hu.tendsto s).comp htl).comp hφ.tendsto_atTop
  have hZW := F.closed _ Z _ (fun k => (hz (φ k)).1) hl (hU hZ) (hS s hs) hlu
  have e := tendsto_nhds_unique ((F.smooth Z hZW).continuousAt.tendsto.comp hl) hlu
  exact ⟨s, hs, Z, hZW, hZ, fun h => hsO ⟨Z, ⟨hZW, h⟩, e⟩, e⟩

namespace SCorner

variable {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R)
include H

/-- **The chart contains the segments `ψ(v e₀) + l ∂_θ`, `|l| ≤ 2t`, for small `v`.** -/
theorem capture_theta (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0)) :
    ∃ δ > 0, 2 * δ < R / 2 ∧ ∀ᶠ v in 𝓝[>] (0 : ℝ), ∀ l : ℝ, |l| ≤ 2 * F.ψ (v • e0) 0 →
      F.ψ (v • e0) + Pi.single 1 l ∈ F.ψ '' (F.W ∩ box 3 δ) := by
  have hR := H.R_pos
  obtain ⟨δ₀, hδ₀, huniq⟩ := H.limit_unique K hc ht
  refine ⟨min (δ₀ / 4) (R / 8), by positivity, by linarith [min_le_right (δ₀ / 4) (R / 8)], ?_⟩
  have hδ0 : 2 * min (δ₀ / 4) (R / 8) < δ₀ := by linarith [min_le_left (δ₀ / 4) (R / 8)]
  have hδR : 2 * min (δ₀ / 4) (R / 8) < R / 2 := by linarith [min_le_right (δ₀ / 4) (R / 8)]
  have hδ : 0 < min (δ₀ / 4) (R / 8) := by positivity
  set δ := min (δ₀ / 4) (R / 8)
  have hU : cbox 3 δ ⊆ F.U := fun z hz => H.mem_U ((cbox_norm hδ.le hz).trans_lt (by linarith))
  by_contra hcon
  have hstep : ∀ k : ℕ, ∃ v ∈ Ioo (0 : ℝ) (min δ (1 / ((k : ℝ) + 1))), ∃ l : ℝ, |l| ≤ 2 * F.ψ (v • e0) 0 ∧
      ∃ z ∈ F.W, z ∈ cbox 3 δ ∧ z ∉ box 3 δ ∧ F.ψ z = F.ψ (v • e0) + Pi.single 1 l := fun k => by
    have hk : 0 < 1 / ((k : ℝ) + 1) := by positivity
    obtain ⟨v, hv1, hv⟩ := ((not_eventually.1 hcon).and_eventually (Ioo_mem_nhdsGT (lt_min hδ hk))).exists
    push Not at hv1
    obtain ⟨l, hl, hnot⟩ := hv1
    have hvδ := hv.2.trans_le (min_le_left _ _)
    have hvW : v • (e0 : V 3) ∈ F.W := H.vert_mem hv.1 (by linarith)
    obtain ⟨s, hs, z, hz, h1, h2, h3⟩ := edge_slab hδ hU (u := fun s => F.ψ (v • e0) + Pi.single 1 (s * l))
      (continuous_const.add ((continuous_single (A := fun _ : Fin 4 => ℝ) 1).comp (f := fun s : ℝ => s * l) (by fun_prop)))
      (fun s _ => by
        have m : F.ψ (v • e0) 0 ∈ Ioo 0 c := F.maps _ hvW
        change (F.ψ (v • e0) + Pi.single 1 (s * l) : V 3) 0 ∈ Ioo 0 c
        simpa using m)
      (by
        simp only [zero_mul, Pi.single_zero, add_zero]
        refine mem_image_of_mem _ ⟨hvW, ?_, ?_⟩
        · rw [sdot_e0]; positivity
        · rw [smul_e0_zero, abs_of_pos hv.1]; linarith)
      (s₁ := 1) (by simp) (by rw [one_mul]; exact hnot)
    refine ⟨v, hv, s * l, ?_, z, hz, h1, h2, h3⟩
    rw [abs_mul, abs_of_nonneg hs.1]
    exact (mul_le_of_le_one_left (abs_nonneg _) hs.2).trans hl
  choose v hv l hl z hz hzc hzb hzv using hstep
  have t0 := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)
  have lv : Tendsto v atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2
    ⟨squeeze_zero (fun k => (hv k).1.le) (fun k => (hv k).2.le.trans (min_le_right _ _)) t0, .of_forall fun k => (hv k).1⟩
  have hvW : ∀ k, v k • (e0 : V 3) ∈ F.W := fun k =>
    H.vert_mem (hv k).1 (by linarith [(hv k).2.trans_le (min_le_left _ _)])
  obtain ⟨Z, hZ, φ, hφ, hlim⟩ := (isCompact_cbox (n := 3) hδ.le).tendsto_subseq hzc
  have hZb : Z ∉ box 3 δ := (isOpen_box δ).isClosed_compl.mem_of_tendsto hlim (.of_forall fun k => hzb _)
  have la : Tendsto (fun k => v (φ k) • (e0 : V 3)) atTop (𝓝 0) := by
    have := ((tendsto_up (0 : V 3)).comp lv).comp hφ.tendsto_atTop
    simpa [Function.comp_def] using this
  have hZ0 : Z = 0 := huniq (a := fun k => v (φ k) • (e0 : V 3)) (a' := fun k => z (φ k)) (p := 0) (p' := Z)
    (by simpa using hδ₀) ((cbox_norm hδ.le hZ).trans_lt hδ0) (fun k => hvW _) (fun k => hz _) la hlim
    (ht.comp (tendsto_nhdsWithin_iff.2 ⟨la, .of_forall fun k => hvW _⟩))
    (fun k => by rw [hzv]; simp) (fun k j => by
      rw [hzv]
      have h0 := hl (φ k)
      refine Fin.cases ?_ (fun j => ?_) j
      · change |(F.ψ (v (φ k) • e0) + Pi.single 1 (l (φ k)) : V 3) 1 - F.ψ (v (φ k) • e0) 1| ≤ _
        rw [Pi.add_apply, Pi.single_eq_same, add_sub_cancel_left]; exact h0
      · rw [Pi.add_apply, Pi.single_eq_of_ne (by
          intro h; exact Fin.succ_ne_zero j (Fin.succ_injective _ h)), add_zero, sub_self, abs_zero]
        exact (abs_nonneg _).trans h0)
  refine hZb ?_
  rw [hZ0]
  exact ⟨by rw [sdot_zero]; positivity, by simpa using hδ⟩

/-- On the vertical line above a boundary point the time tends to `0` and `θ` converges, at a rate given by the time. -/
theorem bottom (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) {z : V 3} (hz : z ∈ F.U) (hzW : z ∉ F.W) {ρ : ℝ} (hρ : 0 < ρ)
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

set_option maxHeartbeats 1000000 in
/-- **Boundary points over a dense set of angles.** See the text at the top. -/
theorem exists_angle (K : ConeBd 𝔥 T C L r) (hc : c ≤ T) (ht : Tendsto (fun z => F.ψ z 0) (𝓝[F.W] 0) (𝓝 0))
    {D : Set ℝ} (hD : Dense D) : ∃ θ₁ ∈ D, ∃ z ∈ F.U, z ∉ F.W ∧ ∃ ρ > (0 : ℝ), (∀ v, 0 < v → v ≤ ρ → z + v • (e0 : V 3) ∈ F.W) ∧
      Tendsto (fun v : ℝ => F.ψ (z + v • e0) 0) (𝓝[>] 0) (𝓝 0) ∧
      Tendsto (fun v : ℝ => F.ψ (z + v • e0) 1) (𝓝[>] 0) (𝓝 θ₁) := by
  have hR := H.R_pos
  obtain ⟨δ, hδ, hδR, hcap⟩ := H.capture_theta K hc ht
  obtain ⟨v₀, hcap, hv₀⟩ := (hcap.and (Ioo_mem_nhdsGT (half_pos hR))).exists
  have hv₀W : v₀ • (e0 : V 3) ∈ F.W := H.vert_mem hv₀.1 hv₀.2
  set t := F.ψ (v₀ • e0) 0
  set θ₀ := F.ψ (v₀ • e0) 1 with hθ₀
  have ht0 : 0 < t := (F.maps _ hv₀W).1
  obtain ⟨X, ⟨hXW, hXb⟩, hX⟩ := hcap (-(2 * t)) (by rw [abs_neg, abs_of_pos (by linarith)])
  obtain ⟨X', ⟨hXW', hXb'⟩, hX'⟩ := hcap (2 * t) (by rw [abs_of_pos (by linarith)])
  have X0 : F.ψ X 0 = t := by rw [hX]; simp [t]
  have X0' : F.ψ X' 0 = t := by rw [hX']; simp [t]
  have X1 : F.ψ X 1 = θ₀ - 2 * t := by rw [hX, Pi.add_apply, Pi.single_eq_same]; ring
  have X1' : F.ψ X' 1 = θ₀ + 2 * t := by rw [hX', Pi.add_apply, Pi.single_eq_same]
  -- a segment in the base
  let y : ℝ → V 3 := fun σ => vc 0 fun j => X j.succ + σ * (X' j.succ - X j.succ)
  have hyc : Continuous y := continuous_pi fun i => by
    refine Fin.cases ?_ (fun j => ?_) i
    · exact continuous_const
    · change Continuous fun σ : ℝ => X j.succ + σ * (X' j.succ - X j.succ); fun_prop
  have hys : ∀ σ ∈ Icc (0 : ℝ) 1, sdot (y σ) (y σ) ≤ δ ^ 2 := fun σ hσ => by
    have h1 : 0 ≤ 1 - σ := by linarith [hσ.2]
    calc sdot (y σ) (y σ) ≤ ∑ j : Fin 3, ((1 - σ) * (X j.succ * X j.succ) + σ * (X' j.succ * X' j.succ)) :=
          Finset.sum_le_sum fun j _ => by
            have := mul_nonneg (mul_nonneg hσ.1 h1) (sq_nonneg (X' j.succ - X j.succ))
            simp only [y, vc_succ]; nlinarith
      _ = (1 - σ) * sdot X X + σ * sdot X' X' := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]; rfl
      _ ≤ (1 - σ) * δ ^ 2 + σ * δ ^ 2 := add_le_add (mul_le_mul_of_nonneg_left hXb.1.le h1)
          (mul_le_mul_of_nonneg_left hXb'.1.le hσ.1)
      _ = _ := by ring
  have hbU : ∀ σ ∈ Icc (0 : ℝ) 1, ∀ v : ℝ, |v| ≤ 2 * δ → y σ + v • (e0 : V 3) ∈ F.U := fun σ hσ v hv =>
    H.mem_U ((cbox_norm hδ.le ⟨by rw [up_sdot]; exact hys σ hσ, by rw [up_zero]; simpa [y] using hv⟩).trans_lt (by linarith))
  choose! f f1 f2 f3 f4 using fun σ (hσ : σ ∈ Icc (0 : ℝ) 1) =>
    H.vert_exists hδ (by linarith : 2 * δ < R) (y := y σ) (vc_zero _ _) (hys σ hσ)
  have es : ∀ σ v : ℝ, y σ + f σ • (e0 : V 3) + v • e0 = y σ + (f σ + v) • e0 := fun σ v => by module
  have hbot : ∀ σ ∈ Icc (0 : ℝ) 1, ∃ Θ : ℝ, Tendsto (fun v : ℝ => F.ψ (y σ + f σ • (e0 : V 3) + v • e0) 0) (𝓝[>] 0) (𝓝 0) ∧
      Tendsto (fun v : ℝ => F.ψ (y σ + f σ • (e0 : V 3) + v • e0) 1) (𝓝[>] 0) (𝓝 Θ) ∧
      ∀ v, 0 < v → v ≤ 2 * δ - f σ → |F.ψ (y σ + f σ • (e0 : V 3) + v • e0) 1 - Θ| ≤
        F.ψ (y σ + f σ • (e0 : V 3) + v • e0) 0 := fun σ hσ =>
    H.bottom K hc (hbU σ hσ _ (abs_le.2 ⟨f1 σ hσ, (f2 σ hσ).le⟩)) (f3 σ hσ) (by linarith [f2 σ hσ]) fun v h1 h2 => by
      rw [es]; exact f4 σ hσ _ (by linarith) (by linarith)
  choose! Θ g1 g2 g3 using hbot
  -- the end points of the segment
  have hend : ∀ σ ∈ Icc (0 : ℝ) 1, ∀ Y ∈ F.W, Y ∈ box 3 δ → (∀ j : Fin 3, y σ j.succ = Y j.succ) → |F.ψ Y 1 - Θ σ| ≤ F.ψ Y 0 := by
    intro σ hσ Y hY hYb hj
    have eY : Y = y σ + Y 0 • (e0 : V 3) := by
      funext i
      refine Fin.cases ?_ (fun j => ?_) i
      · rw [up_zero]; simp [y]
      · rw [up_succ, hj]
    have hY0 := abs_lt.1 hYb.2
    have hfY : f σ < Y 0 := by
      by_contra h
      rcases (not_lt.1 h).eq_or_lt with h1 | h1
      · exact f3 σ hσ (by rw [← h1, ← eY]; exact hY)
      · have h2 := H.step_up (z := y σ) (s := Y 0) (t := f σ) (by rw [← eY]; exact hY)
          (hbU σ hσ _ (abs_le.2 ⟨f1 σ hσ, (f2 σ hσ).le⟩)) h1
        obtain ⟨γ, hγ⟩ := h2
        exact f3 σ hσ (hγ.tgt ▸ hγ.mem 1 (by simp))
    have := g3 σ hσ (Y 0 - f σ) (by linarith) (by linarith [hY0.2])
    rwa [es, add_sub_cancel, ← eY] at this
  have E0 : Θ 0 ≤ θ₀ - t := by
    have := abs_le.1 (hend 0 (by simp) X hXW hXb fun j => by simp [y])
    rw [X0, X1] at this; linarith [this.1]
  have E1 : θ₀ + t ≤ Θ 1 := by
    have := abs_le.1 (hend 1 (by simp) X' hXW' hXb' fun j => by simp [y])
    rw [X0', X1'] at this; linarith [this.2]
  -- continuity
  have hcont : ContinuousOn Θ (Icc 0 1) := by
    intro σ hσ
    refine Metric.tendsto_nhds.2 fun ε hε => ?_
    have hρ : 0 < 2 * δ - f σ := by linarith [f2 σ hσ]
    obtain ⟨v, h1, h2⟩ := (((g1 σ hσ).eventually (gt_mem_nhds (half_pos hε))).and (Ioo_mem_nhdsGT hρ)).exists
    have hpW : y σ + (f σ + v) • (e0 : V 3) ∈ F.W := f4 σ hσ _ (by linarith [h2.1]) (by linarith [h2.2])
    have hp3 := g3 σ hσ v h2.1 h2.2.le
    rw [es] at h1 hp3
    set p := y σ + (f σ + v) • (e0 : V 3) with hp
    -- points near `σ`
    have ev1 : ∀ᶠ σ' in 𝓝[Icc 0 1] σ, y σ' + (f σ + v / 2) • (e0 : V 3) ∈ F.W := by
      have hcc : Continuous fun σ' => y σ' + (f σ + v / 2) • (e0 : V 3) := hyc.add continuous_const
      exact nhdsWithin_le_nhds ((hcc.tendsto σ).eventually_mem (F.isOpen_W.mem_nhds
        (f4 σ hσ _ (by linarith [h2.1]) (by linarith [h2.1, h2.2]))))
    have ev2 : ∀ᶠ σ' in 𝓝[Icc 0 1] σ, 3 * sdot (y σ - y σ') (y σ - y σ') < (v / 4) ^ 2 := by
      have hcc : Continuous fun σ' => 3 * sdot (y σ - y σ') (y σ - y σ') :=
        continuous_const.mul (continuous_sdot.comp (continuous_const.sub hyc))
      refine nhdsWithin_le_nhds ((hcc.tendsto σ).eventually (gt_mem_nhds ?_))
      rw [sub_self, sdot_zero, mul_zero]; exact pow_pos (by linarith [h2.1]) 2
    filter_upwards [ev1, ev2, self_mem_nhdsWithin] with σ' k1 k2 hσ'
    have hf' : f σ' < f σ + v / 2 := by
      by_contra h
      rcases (not_lt.1 h).eq_or_lt with h3 | h3
      · exact f3 σ' hσ' (by rw [← h3]; exact k1)
      · obtain ⟨γ, hγ⟩ := H.step_up (z := y σ') k1 (hbU σ' hσ' _ (abs_le.2 ⟨f1 σ' hσ', (f2 σ' hσ').le⟩)) h3
        exact f3 σ' hσ' (hγ.tgt ▸ hγ.mem 1 (by simp))
    have hlim : |F.ψ p 1 - Θ σ'| ≤ F.ψ p 0 := by
      refine le_of_tendsto ((g2 σ' hσ').const_sub _).abs ?_
      filter_upwards [Ioo_mem_nhdsGT (show 0 < min (v / 4) (2 * δ - f σ') from
        lt_min (by linarith [h2.1]) (by linarith [f2 σ' hσ']))] with w hw
      have w1 := hw.2.trans_le (min_le_left _ _)
      have w2 := hw.2.trans_le (min_le_right _ _)
      have hwW : y σ' + (f σ' + w) • (e0 : V 3) ∈ F.W := f4 σ' hσ' _ (by linarith [hw.1]) (by linarith)
      rw [es]
      have d0 : (p - (y σ' + (f σ' + w) • (e0 : V 3))) 0 = f σ + v - (f σ' + w) := by
        rw [Pi.sub_apply, hp, up_zero, up_zero]; simp [y]
      have d1 : sdot (p - (y σ' + (f σ' + w) • (e0 : V 3))) (p - (y σ' + (f σ' + w) • (e0 : V 3))) =
          sdot (y σ - y σ') (y σ - y σ') := by
        simp only [sdot, hp, Pi.sub_apply, up_succ]
      have hst := (H.step hwW (F.W_sub hpW) (by rw [d0]; linarith) (by
        rw [d0, d1]
        refine k2.trans_le (pow_le_pow_left₀ (by linarith [h2.1]) (by linarith) 2))).2
      obtain ⟨γ, hγ⟩ := push_rel hst
      linarith [K.dtheta hc hγ, (F.maps _ hwW).1]
    rw [Real.dist_eq]
    have a1 := abs_le.1 hlim
    have a2 := abs_le.1 hp3
    rw [abs_lt]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  obtain ⟨θ₁, hθ₁, hθ₁D⟩ := hD.exists_mem_open isOpen_Ioo ⟨θ₀, show θ₀ ∈ Ioo (θ₀ - t) (θ₀ + t) from ⟨by linarith, by linarith⟩⟩
  obtain ⟨σ, hσ, hσθ⟩ := intermediate_value_Icc zero_le_one hcont
    ⟨E0.trans hθ₁D.1.le, hθ₁D.2.le.trans E1⟩
  refine ⟨θ₁, hθ₁, y σ + f σ • e0, hbU σ hσ _ (abs_le.2 ⟨f1 σ hσ, (f2 σ hσ).le⟩), f3 σ hσ, 2 * δ - f σ, by
    linarith [f2 σ hσ], fun v h1 h2 => ?_, g1 σ hσ, hσθ ▸ g2 σ hσ⟩
  rw [es]; exact f4 σ hσ _ (by linarith) (by linarith)

end SCorner

end Flrw.Gen
