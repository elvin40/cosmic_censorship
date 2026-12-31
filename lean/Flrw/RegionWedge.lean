import Flrw.RegionCapture

/-! # The chart contains `θ`-segments of length `5t/2` near a boundary point, with cone bounds in a wedge only -/

open Set Filter Topology Rigidity

namespace Flrw.Gen.Reg

variable {c T R : ℝ} {S : Set (V 3)} {𝔥 𝔥₁ : Met 3} {x₀ : Fin 3 → ℝ} {F : OChart (tslab 3 (Ioo 0 c)) 𝔥} {K : KasnerOn S 𝔥₁}

/-- **Capture.** `S` contains the wedge `|θ - θ₀| < 4t`, `θ₀ = x₀ 0`, and has cone bounds. `hθ`: `|dθ/dt| ≤ 1`. The vertical
segment above `0` tends to `(0,x₀)`. Then for small `v` the chart contains `ψ(v e₀) + l ∂_θ`, `|l| ≤ 5t/2`, near `0`. -/
theorem capture_wedge (H : SCorner F R) (H₀ : Room K x₀ T (tslab 3 (Ioo 0 c)) 𝔥)
    (hrad : ∀ t, K.rad 0 t = t) (hS : ∀ z : V 3, 0 < z 0 → z 0 ≤ T → |z 1 - x₀ 0| < 4 * z 0 → z ∈ S)
    (hθ : ∀ {γ : ℝ → V 3} {x y : V 3}, TL 𝔥 (tslab 3 (Ioo 0 c)) γ x y → |y 1 - x 1| ≤ y 0 - x 0)
    (hB : ∀ z ∈ F.W, F.ψ z 0 ≤ T) {r₁ : ℝ} (L₀ : Line F K x₀ T 0 r₁) {δ : ℝ} (hδ : 0 < δ) (hδR : 2 * δ < R / 2) :
    ∀ᶠ v in 𝓝[>] (0 : ℝ), ∀ l : ℝ, |l| ≤ 5 / 2 * F.ψ (v • e0) 0 → F.ψ (v • e0) + Pi.single 1 l ∈ F.ψ '' (F.W ∩ box 3 δ) := by
  have hR := H.R_pos
  have hr₁ := L₀.r_pos
  have hM : ∀ {z : V 3}, z ∈ F.W → 0 < F.ψ z 0 := fun hz => (F.maps _ hz).1
  have hU : cbox 3 δ ⊆ F.U := fun z hz => H.mem_U ((cbox_norm hδ.le hz).trans_lt (by linarith))
  have h0W : ∀ v, 0 < v → v ≤ r₁ → v • (e0 : V 3) ∈ F.W := fun v a b => by simpa using L₀.mem v a b
  by_contra hcon
  have hstep : ∀ k : ℕ, ∃ v ∈ Ioo (0 : ℝ) (min (min δ r₁) (1 / ((k : ℝ) + 1))), ∃ l : ℝ, |l| ≤ 5 / 2 * F.ψ (v • e0) 0 ∧
      ∃ z ∈ F.W, z ∈ cbox 3 δ ∧ z ∉ box 3 δ ∧ F.ψ z = F.ψ (v • e0) + Pi.single 1 l := fun k => by
    have hk : 0 < 1 / ((k : ℝ) + 1) := by positivity
    obtain ⟨v, hv1, hv⟩ := ((not_eventually.1 hcon).and_eventually (Ioo_mem_nhdsGT (lt_min (lt_min hδ hr₁) hk))).exists
    push Not at hv1
    obtain ⟨l, hl, hnot⟩ := hv1
    have hvδ := hv.2.trans_le ((min_le_left _ _).trans (min_le_left _ _))
    have hvW := h0W v hv.1 (hv.2.le.trans ((min_le_left _ _).trans (min_le_right _ _)))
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
  have hvr : ∀ k, v k ≤ r₁ := fun k => (hv k).2.le.trans ((min_le_left _ _).trans (min_le_right _ _))
  have lσ : Tendsto (fun k => F.ψ (v k • e0)) atTop (𝓝 (vc 0 x₀)) := by
    have := L₀.lim.comp lv; simpa [Function.comp_def] using this
  have lt0 : Tendsto (fun k => F.ψ (v k • e0) 0) atTop (𝓝 0) := tendsto_pi_nhds.1 lσ 0
  have ll : Tendsto l atTop (𝓝 0) := by
    refine tendsto_zero_iff_abs_tendsto_zero _ |>.2 (squeeze_zero (fun k => abs_nonneg _) hl ?_)
    simpa using lt0.const_mul (5 / 2)
  have lψ : Tendsto (fun k => F.ψ (z k)) atTop (𝓝 (vc 0 x₀)) := by
    have h1 := lσ.add (((continuous_single (A := fun _ : Fin 4 => ℝ) 1).tendsto 0).comp ll)
    rw [Pi.single_zero, add_zero] at h1
    exact h1.congr fun k => (hzv k).symm
  have hz3 : ∀ k, |F.ψ (z k) 1 - x₀ 0| ≤ 7 / 2 * F.ψ (z k) 0 := fun k => by
    have h1 := L₀.fill _ (hv k).1 (hvr k) 0
    rw [hrad, zero_add] at h1
    have h1 : |F.ψ (v k • e0) 1 - x₀ 0| ≤ F.ψ (v k • e0) 0 := h1
    have b0 : F.ψ (z k) 0 = F.ψ (v k • (e0 : V 3)) 0 := by rw [hzv]; simp
    have b1 : F.ψ (z k) 1 = F.ψ (v k • (e0 : V 3)) 1 + l k := by rw [hzv, Pi.add_apply, Pi.single_eq_same]
    rw [b0, b1]
    have a1 := abs_le.1 h1; have a2 := abs_le.1 (hl k)
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  obtain ⟨Z, hZ, φ, hφ, hlim⟩ := (isCompact_cbox (n := 3) hδ.le).tendsto_subseq hzc
  have hZb : Z ∉ box 3 δ := (isOpen_box δ).isClosed_compl.mem_of_tendsto hlim (.of_forall fun k => hzb _)
  have lψ' := lψ.comp hφ.tendsto_atTop
  have hZW : Z ∉ F.W := fun h => by
    have h1 := tendsto_nhds_unique lψ' ((F.smooth Z h).continuousAt.tendsto.comp hlim)
    have h2 := hM h
    rw [← h1] at h2; exact lt_irrefl _ h2
  -- the vertical segment above `Z`
  have hr : 0 < R / 2 := by linarith
  have hUv : ∀ v, 0 < v → v ≤ R / 2 → Z + v • (e0 : V 3) ∈ F.U := fun v h1 h2 => H.mem_U (by
    have := norm_add_le Z (v • (e0 : V 3))
    linarith [cbox_norm hδ.le hZ, H.e0_norm_le h1.le])
  have near := fun v (h1 : 0 < v) (h2 : v ≤ R / 2) => H.near_step (fun k => hz (φ k)) hlim h1 (hUv v h1 h2)
  have hW : ∀ v, 0 < v → v ≤ R / 2 → Z + v • (e0 : V 3) ∈ F.W := fun v h1 h2 => (near v h1 h2).exists.elim fun _ h => h.1
  have hT := fun v h1 h2 => hB _ (hW v h1 h2)
  have ho : ∀ v, 0 < v → v ≤ R / 2 → Over K x₀ (F.ψ (Z + v • e0)) := fun v h1 h2 j => by
    refine le_of_tendsto (((tendsto_pi_nhds.1 lψ' j.succ).const_sub _).abs) ((near v h1 h2).mono fun k hk => ?_)
    obtain ⟨γ, hγ⟩ := hk.2
    have hp := OChart.push hγ
    have hmem : ∀ u ∈ Icc (0 : ℝ) 1, (F.ψ ∘ γ) u ∈ S := fun u hu => by
      have hu0 : 0 < (F.ψ ∘ γ) u 0 := hM (hγ.mem u hu)
      refine hS _ hu0 (hB _ (hγ.mem u hu)) ?_
      have h3 := hz3 (φ k)
      have hz0 := hM (hz (φ k))
      rcases hu.1.eq_or_lt with h4 | h4
      · rw [← h4, hp.src]; linarith
      · have h5 := hp.sub le_rfl h4 hu.2
        rw [hp.src] at h5
        have h6 := hθ h5
        have h7 := h5.time_lt
        linarith [abs_sub_le ((F.ψ ∘ γ) u 1) (F.ψ (z (φ k)) 1) (x₀ 0)]
    have h3 := K.dx_le H₀.pos (H₀.cong.2 (hp.mono hmem)) j
    have h4 := K.rad_nonneg j (hM (hz (φ k))).le
    change |F.ψ (Z + v • e0) j.succ - F.ψ (z (φ k)) j.succ| ≤ _
    linarith
  have hlp : ∀ {s t : ℝ}, 0 < s → s < t → t ≤ R / 2 → Rel 𝔥₁ S (F.ψ (Z + s • e0)) (F.ψ (Z + t • e0)) := fun a b d => by
    obtain ⟨β, hβ, _⟩ := line_param H H₀.cong hW (fun v h1 h2 => H₀.fill _ (hM (hW v h1 h2)) (hT v h1 h2) (ho v h1 h2)) a b d; exact ⟨β, hβ⟩
  obtain ⟨L, hL⟩ := K.limit_past H₀.pos hr (f := fun v => F.ψ (Z + v • e0)) fun s t h1 h2 h3 => hlp h1 h2 h3.le
  have hev : ∀ᶠ v in 𝓝[>] (0 : ℝ), v ∈ Ioo 0 (R / 2) := Ioo_mem_nhdsGT hr
  have hL0 : L 0 = 0 := by
    refine le_antisymm (not_lt.1 fun h => hZW ?_)
      (ge_of_tendsto (tendsto_pi_nhds.1 hL 0) (hev.mono fun v hv => (hM (hW v hv.1 hv.2.le)).le))
    have hLc : L 0 < c := by
      have h1 : L 0 ≤ F.ψ (Z + (R / 2) • e0) 0 := le_of_tendsto (tendsto_pi_nhds.1 hL 0)
        (hev.mono fun v hv => (hlp hv.1 hv.2 le_rfl).time_lt.le)
      exact h1.trans_lt (F.maps _ (hW _ hr le_rfl)).2
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictAnti_tendsto' hr
    have hu1 : Tendsto u atTop (𝓝[>] 0) := tendsto_nhdsWithin_iff.2 ⟨hul, .of_forall fun k => (hu k).1⟩
    exact F.closed (fun k => Z + u k • e0) Z L (fun k => hW _ (hu k).1 (hu k).2.le) ((tendsto_up Z).comp hu1) (hU hZ)
      ⟨h, hLc⟩ (hL.comp hu1)
  have hl0 : Tendsto (fun v : ℝ => F.ψ (Z + v • e0) 0) (𝓝[>] 0) (𝓝 0) := by
    have := tendsto_pi_nhds.1 hL 0; rwa [hL0] at this
  have hLx : L = vc 0 x₀ := by
    funext i
    refine Fin.cases hL0 (fun j => ?_) i
    have h2 : ∀ᶠ v in 𝓝[>] (0 : ℝ), |F.ψ (Z + v • e0) j.succ - x₀ j| ≤ K.rad j (F.ψ (Z + v • e0) 0) :=
      hev.mono fun v hv => ho v hv.1 hv.2.le j
    have h3 := le_of_tendsto_of_tendsto ((tendsto_pi_nhds.1 hL j.succ).sub_const (x₀ j)).abs
      (K.rad_tendsto j hl0) h2
    exact sub_eq_zero.1 (abs_eq_zero.1 (le_antisymm h3 (abs_nonneg _)))
  have hZ0 := end_unique H H₀ L₀ ⟨hr, hW, ho, hT, hLx ▸ hL⟩
  refine hZb ?_
  rw [hZ0]
  exact ⟨by rw [sdot_zero]; positivity, by simpa using hδ⟩

end Flrw.Gen.Reg
