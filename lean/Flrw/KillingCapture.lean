import Flrw.KillingSlice

/-! # A translation symmetry moves points near a boundary point by a bounded chart distance

Let `p` be a point on the vertical line above the boundary point `0` of the chart, at height `v < a`. The shift `T_s` by a small `s` is
close to the identity at the two fixed points `P₁ = a e₀` and `P₂ = 2a e₀`. Let `Q` be the chart position of `T_s p`.
* The shifted line from `p` to `P₁` is a timelike curve in the chart, so `Q` is in the past of a point near `P₁`.
* The segment from `Q` to `P₂`, shifted by `-s`, is a timelike curve in the chart from `p` to a point near `P₂`. Its length is at most
  the length `≈ 2a` allowed by its end points.
Both facts give `|Q| < 3a`, for each `v ∈ (0,a)` and each small `s`, with one bound for `s` (`capture_shift'`). With the slice estimate this
excludes the boundary point (`no_corner_of_killing`). Only the symmetry is used: no bound for the variation of the light cones. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ} {𝔥 : Met n} {T c : ℝ}

/-! ## Lengths and numbers -/

/-- Lower bound for the length of a segment. -/
theorem seg_len {g : Met n} {U : Set (V n)} {x y : V n} {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) (hg : ContinuousOn g U)
    (hU : ∀ t ∈ Icc (0 : ℝ) 1, x + t • (y - x) ∈ U ∧ Near g ε (x + t • (y - x))) (hf : Fut (scale (-ε) (y - x))) :
    len (scale (-ε) (y - x)) ≤ length g (fun _ => 1) fun t : ℝ => x + t • (y - x) := by
  rw [length, deriv_seg]
  have e : len (scale (-ε) (y - x)) = ∫ _ in (0 : ℝ)..1, len (scale (-ε) (y - x)) := by simp
  rw [e]
  refine intervalIntegral.integral_mono_on zero_le_one (by simp) (ContinuousOn.intervalIntegrable ?_) fun t ht => ?_
  · rw [uIcc_of_le zero_le_one]
    have hc : ContinuousOn (fun t : ℝ => g (x + t • (y - x))) (Icc 0 1) := hg.comp (by fun_prop) fun t ht => (hU t ht).1
    exact continuousOn_const.mul ((hc.clm_apply continuousOn_const).clm_apply continuousOn_const).neg.sqrt
  · rw [one_mul]; exact ((hU t ht).2.of_fut h0 h1 hf).2

theorem sdot_sub_le (x y : V n) : sdot (x - y) (x - y) ≤ 1001 / 1000 * sdot x x + 1001 * sdot y y := by
  simp only [sdot, Finset.mul_sum, ← Finset.sum_add_distrib, Pi.sub_apply]
  exact Finset.sum_le_sum fun j _ => by nlinarith [sq_nonneg (x j.succ + 1000 * y j.succ)]

/-- `E` is within `a/1000` of `P`, for the time and for the space part. -/
def Close (a : ℝ) (P E : V n) : Prop := |(E - P) 0| ≤ a / 1000 ∧ sdot (E - P) (E - P) ≤ (a / 1000) ^ 2

theorem Close.norm_le {a s : ℝ} (ha : 0 < a) (hs0 : 0 ≤ s) (hs : s ≤ 2 * a) {E : V n} (h : Close a (s • (e0 : V n)) E) : ‖E‖ ≤ 6 * a := by
  have h1 := norm_sq_le (E - s • (e0 : V n))
  have h2 := sq_le_sq' (abs_le.1 h.1).1 (abs_le.1 h.1).2
  have h3 : ‖E - s • (e0 : V n)‖ ≤ a := abs_le_of_sq_le_sq' (by nlinarith [h.2]) ha.le |>.2
  have h4 : ‖E‖ ≤ ‖E - s • (e0 : V n)‖ + ‖s • (e0 : V n)‖ := by simpa using norm_add_le (E - s • (e0 : V n)) (s • e0)
  linarith [Corner.norm_e0 (n := n) hs0]

theorem num₁ {a h E S₁ S₂ S : ℝ} (ha : 0 < a) (hh : 0 < h) (h12 : h ≤ 12 * a) (hE : |E| ≤ a / 1000) (hS₂ : S₂ ≤ (a / 1000) ^ 2)
    (h1 : (1 - 1 / 1000) * S₁ ≤ (1 + 1 / 1000) * h ^ 2) (hS : S ≤ 1001 / 1000 * S₁ + 1001 * S₂) :
    (99 / 100 * a ^ 2 + 19 / 10 * (a * h)) < (1 - 1 / 1000) * (a - E + h) ^ 2 - (1 + 1 / 1000) * S := by
  have h2 := (abs_le.1 hE).2
  have h3 : (999 / 1000 * a + h) ^ 2 ≤ (a - E + h) ^ 2 := by
    refine pow_le_pow_left₀ (by positivity) (by linarith) 2
  have h4 : h ^ 2 ≤ 12 * (a * h) := by nlinarith
  have h5 := mul_pos ha hh
  nlinarith

theorem num₂ {a h : ℝ} (ha : 0 < a) (h1 : 99 / 100 * a ^ 2 + 19 / 10 * (a * h) < (1 + 1 / 1000) * (2001 / 1000 * a) ^ 2) :
    h < 2 * a := by
  by_contra h2
  have := mul_le_mul_of_nonneg_left (not_lt.1 h2) ha.le
  nlinarith

/-! ## The shift -/

/-- The translation by `s` in the direction `xᵢ`. -/
def shift (i : Fin n) (s : ℝ) (z : V n) : V n := z + Pi.single i.succ s

theorem shift_time (i : Fin n) (s : ℝ) (z : V n) : shift i s z 0 = z 0 := by simp [shift]
theorem shift_zero (i : Fin n) (z : V n) : shift i 0 z = z := by simp [shift]
theorem shift_shift (i : Fin n) (s s' : ℝ) (z : V n) : shift i s (shift i s' z) = shift i (s' + s) z := by
  rw [shift, shift, shift, add_assoc, ← Pi.single_add]
theorem continuous_shift (i : Fin n) : Continuous fun q : ℝ × V n => shift i q.1 q.2 :=
  continuous_snd.add ((continuous_single (A := fun _ : Fin (n + 1) => ℝ) i.succ).comp continuous_fst)

/-- The shift maps timelike curves to timelike curves with the same length. -/
theorem shift_tl {i : Fin n} (hs : ∀ (s : ℝ) (z : V n), 𝔥 (z + Pi.single i.succ s) = 𝔥 z) (s : ℝ) {I : Set ℝ} {γ : ℝ → V n} {x y : V n}
    (h : TL 𝔥 (tslab n I) γ x y) : TL 𝔥 (tslab n I) (shift i s ∘ γ) (shift i s x) (shift i s y) ∧
      length 𝔥 (fun _ => 1) (shift i s ∘ γ) = length 𝔥 (fun _ => 1) γ := by
  have hd : ∀ z, fderiv ℝ (shift i s : V n → V n) z = ContinuousLinearMap.id ℝ (V n) := fun z => by
    change fderiv ℝ (fun z : V n => z + Pi.single i.succ s) z = _
    rw [fderiv_add_const, fderiv_fun_id]
  have hc : ∀ z, ContDiffAt ℝ 1 (shift i s : V n → V n) z := fun z => by unfold shift; fun_prop
  refine ⟨h.map (fun t _ => hc _) (fun t ht => ?_) fun t ht v hv => ?_, ?_⟩
  · change shift i s (γ t) 0 ∈ I; rw [shift_time]; exact h.mem t ht
  · rw [hd]; exact ⟨hv.1, by rw [shift, hs]; exact hv.2⟩
  · rw [h.length_map (Ω := fun _ => 1) (ρ := 1) (fun t _ => hc _) (fun t ht v hv => by simp only [hd, shift, hs, one_mul]; rfl), one_mul]

namespace SCorner

variable {F : OChart (tslab n (Ioo 0 c)) 𝔥} {R : ℝ} (H : SCorner F R) {i : Fin n}
include H

/-- At a point of `W` the small shifts are close to the identity, in the chart. -/
theorem shift_close {a : ℝ} (ha : 0 < a) {P : V n} (hP : P ∈ F.W) :
    ∃ s₁ > 0, ∀ s, |s| ≤ s₁ → shift i s (F.ψ P) ∈ F.ψ '' F.W ∧ Close a P (F.χ (shift i s (F.ψ P))) := by
  have _ := H.R_pos
  have h1 : Tendsto (fun s => shift i s (F.ψ P)) (𝓝 0) (𝓝 (F.ψ P)) := by
    have := ((continuous_shift i).comp (Continuous.prodMk continuous_id (continuous_const (y := F.ψ P)))).tendsto (0 : ℝ)
    simpa [shift_zero, Function.comp_def] using this
  obtain ⟨g1, g2, _⟩ := ExtChart.χ_good hP
  have h2 : Tendsto (fun s => F.χ (shift i s (F.ψ P)) - P) (𝓝 0) (𝓝 0) := by
    have := (g2.continuousAt.tendsto.comp h1).sub_const P
    rwa [ExtChart.χ_ψ hP, sub_self] at this
  have h3 := (tendsto_pi_nhds.1 h2 0).abs
  have h4 := (continuous_sdot.tendsto _).comp h2
  rw [Pi.zero_apply, abs_zero] at h3
  rw [sdot_zero] at h4
  obtain ⟨r, hr, h5⟩ := Metric.eventually_nhds_iff.1 ((h1.eventually g1).and
    ((h3.eventually (ge_mem_nhds (show 0 < a / 1000 by positivity))).and (h4.eventually (ge_mem_nhds (show 0 < (a / 1000) ^ 2 by positivity)))))
  refine ⟨r / 2, half_pos hr, fun s hs => ?_⟩
  obtain ⟨b1, b2, b3⟩ := h5 (y := s) (by rw [Real.dist_eq, sub_zero]; linarith)
  exact ⟨b1, b2, b3⟩

set_option maxHeartbeats 1600000 in
/-- **Improvement step.** If the shifted points `T_s p`, `0 ≤ s ≤ s₀`, are in the closed box of size `3a`, then the last one is in the
open box. -/
theorem shift_improve (hsym : ∀ (s : ℝ) (z : V n), 𝔥 (z + Pi.single i.succ s) = 𝔥 z) {a r : ℝ} (ha : 0 < a) (har : 30 * a < r) (hrR : r ≤ R)
    (hn : ∀ z : V n, ‖z‖ < r → Near F.g (1 / 1000) z) {s₀ : ℝ} (hs₀ : 0 ≤ s₀)
    (hP₁ : ∀ s, |s| ≤ s₀ → shift i s (F.ψ (a • e0)) ∈ F.ψ '' F.W ∧ Close a (a • (e0 : V n)) (F.χ (shift i s (F.ψ (a • e0)))))
    (hP₂ : ∀ s, |s| ≤ s₀ → shift i s (F.ψ ((2 * a) • e0)) ∈ F.ψ '' F.W ∧
      Close a ((2 * a) • (e0 : V n)) (F.χ (shift i s (F.ψ ((2 * a) • e0)))))
    {v : ℝ} (hv : v ∈ Ioo 0 a) (hall : ∀ s ∈ Icc 0 s₀, ∃ Q ∈ F.W, Q ∈ cbox n (3 * a) ∧ F.ψ Q = shift i s (F.ψ (v • e0)))
    {Q : V n} (hQ : Q ∈ F.W) (hψQ : F.ψ Q = shift i s₀ (F.ψ (v • e0))) : Q ∈ box n (3 * a) := by
  have hR := H.R_pos
  have hvW : v • (e0 : V n) ∈ F.W := H.vert_mem hv.1 (by linarith [hv.2])
  have haW : a • (e0 : V n) ∈ F.W := H.vert_mem ha (by linarith)
  have hbW : (2 * a) • (e0 : V n) ∈ F.W := H.vert_mem (by linarith) (by linarith)
  have hball : Metric.closedBall (0 : V n) (10 * (3 * a)) ⊆ F.U := by
    rw [H.U_eq]; exact Metric.closedBall_subset_ball (by linarith)
  have hsmall : ∀ {γ : ℝ → V n} {x y : V n}, TL F.g F.W γ x y → ‖x‖ ≤ 6 * a → ‖y‖ ≤ 6 * a → ∀ t ∈ Icc (0 : ℝ) 1, ‖γ t‖ ≤ 30 * a :=
    fun h hx hy t ht => by
      have := OChart.curve_small (E := F) (c := 0) (r := 3 * a) (by rw [sub_zero]; linarith) (by rw [sub_zero]; linarith)
        (h.mono (R := F.U) fun t ht => F.W_sub (h.mem t ht)) ht
      rw [sub_zero] at this; linarith
  have hus : ∀ u ∈ Icc (0 : ℝ) 1, u * s₀ ∈ Icc 0 s₀ := fun u hu => ⟨mul_nonneg hu.1 hs₀, mul_le_of_le_one_left hs₀ hu.2⟩
  have habs : ∀ u ∈ Icc (0 : ℝ) 1, |u * s₀| ≤ s₀ := fun u hu => by rw [abs_of_nonneg (hus u hu).1]; exact (hus u hu).2
  have hvn : ‖v • (e0 : V n)‖ ≤ 6 * a := (Corner.norm_e0 hv.1.le).trans (by linarith [hv.2])
  set p := F.ψ (v • e0) with hp
  -- the path of the shifted points in the chart
  let q : ℝ → V n := fun u => F.χ (shift i (u * s₀) p)
  have hq : ∀ u ∈ Icc (0 : ℝ) 1, q u ∈ F.W ∧ F.ψ (q u) = shift i (u * s₀) p ∧ q u ∈ cbox n (3 * a) := fun u hu => by
    obtain ⟨Q', h1, h2, h3⟩ := hall _ (hus u hu)
    have h4 := F.χ_mem (h3 ▸ mem_image_of_mem F.ψ h1)
    have h5 : q u = Q' := by change F.χ _ = _; rw [← h3, ExtChart.χ_ψ h1]
    exact ⟨h4.1, h4.2, h5 ▸ h2⟩
  have hqn : ∀ u ∈ Icc (0 : ℝ) 1, ‖q u‖ ≤ 6 * a := fun u hu => (cbox_norm (by positivity) (hq u hu).2.2).trans (by linarith)
  have hqc : ContinuousOn q (Icc 0 1) := fun u hu => by
    obtain ⟨h1, h2, _⟩ := hq u hu
    have h3 := (ExtChart.χ_good h1).2.1.continuousAt
    rw [h2] at h3
    have h4 : Continuous fun u : ℝ => shift i (u * s₀) p :=
      (continuous_shift i).comp ((continuous_id.mul continuous_const).prodMk continuous_const)
    exact (ContinuousAt.comp (f := fun u : ℝ => shift i (u * s₀) p) h3 h4.continuousAt).continuousWithinAt
  have hq0 : q 0 = v • (e0 : V n) := by change F.χ _ = _; rw [zero_mul, shift_zero, hp, ExtChart.χ_ψ hvW]
  have hq1 : q 1 = Q := by change F.χ _ = _; rw [one_mul, ← hψQ, ExtChart.χ_ψ hQ]
  -- first family: the shifted line from `p` to `P₁`
  have hline : TL F.g F.W (fun t : ℝ => v • (e0 : V n) + t • (a • (e0 : V n) - v • e0)) (v • e0) (a • e0) :=
    (H.vert hv.1.le hv.2 (by linarith)).mono (H.stay (H.vert hv.1.le hv.2 (by linarith)) hvW)
  have hA := OChart.confine (F := F) hball (H := fun u t => shift i (u * s₀) (F.ψ (v • (e0 : V n) + t • (a • (e0 : V n) - v • e0)))) (by
      refine (continuous_shift i).comp_continuousOn (ContinuousOn.prodMk (by fun_prop) ?_)
      exact F.contOn_ψ.comp (by fun_prop) fun (z : ℝ × ℝ) (hz : z ∈ Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1) => hline.mem _ hz.2)
    (fun u _ t ht => by change shift i _ _ 0 ∈ Ioo 0 c; rw [shift_time]; exact F.maps _ (hline.mem t ht))
    (fun t ht => by rw [zero_mul, shift_zero]; exact mem_image_of_mem _ (hline.mem t ht))
    fun u hu h t ht => by
      have h1 := (OChart.pull (shift_tl hsym (u * s₀) (OChart.push hline)).1 h).1
      rw [sub_zero]
      exact (hsmall h1 (hqn u hu) ((hP₁ _ (habs u hu)).2.norm_le ha ha.le (by linarith)) t ht).trans (by linarith)
  -- so the shifted point is in the past of a point near `P₁`
  have hcone : ∀ u ∈ Icc (0 : ℝ) 1, 0 < (F.χ (shift i (u * s₀) (F.ψ (a • e0))) - q u) 0 ∧
      (1 - 1 / 1000) * sdot (F.χ (shift i (u * s₀) (F.ψ (a • e0))) - q u) (F.χ (shift i (u * s₀) (F.ψ (a • e0))) - q u) ≤
        (1 + 1 / 1000) * (F.χ (shift i (u * s₀) (F.ψ (a • e0))) - q u) 0 ^ 2 := fun u hu => by
    have h1 := (OChart.pull (shift_tl hsym (u * s₀) (OChart.push hline)).1 (hA u hu)).1
    have h2 := (h1.scale (ε := 1 / 1000) (by norm_num) (by norm_num) fun t ht => hn _
      ((hsmall h1 (hqn u hu) ((hP₁ _ (habs u hu)).2.norm_le ha ha.le (by linarith)) t ht).trans_lt har)).fut
    rw [← map_sub] at h2
    have h3 := h2.1
    have h4 := h2.2
    rw [scale_zero] at h3
    rw [η_scale (by norm_num [abs_le])] at h4
    exact ⟨pos_of_mul_pos_right h3 (Real.sqrt_nonneg _), by linarith⟩
  -- the vector from `q u` to `P₂`
  have hD : ∀ u ∈ Icc (0 : ℝ) 1, ∃ h E, (99 / 100 * a ^ 2 + 19 / 10 * (a * h)) <
        (1 - 1 / 1000) * ((2 * a) • (e0 : V n) - q u) 0 ^ 2 - (1 + 1 / 1000) * sdot ((2 * a) • (e0 : V n) - q u) ((2 * a) • (e0 : V n) - q u) ∧
      0 < h ∧ |E| ≤ a / 1000 ∧ (q u) 0 = a + E - h ∧ 0 < ((2 * a) • (e0 : V n) - q u) 0 ∧
      sdot (q u) (q u) ≤ 21 / 10 * h ^ 2 + 3 * (a / 1000) ^ 2 := fun u hu => by
    obtain ⟨c1, c2⟩ := hcone u hu
    obtain ⟨d1, d2⟩ := (hP₁ _ (habs u hu)).2
    set X := F.χ (shift i (u * s₀) (F.ψ (a • e0)))
    have e1 : (X - q u) 0 = a + (X - a • (e0 : V n)) 0 - (q u) 0 := by simp only [Pi.sub_apply, smul_e0_zero]; ring
    have e2 : ((2 * a) • (e0 : V n) - q u) 0 = a - (X - a • (e0 : V n)) 0 + (X - q u) 0 := by
      simp only [Pi.sub_apply, smul_e0_zero]; ring
    have es : ∀ (w : ℝ) (j : Fin n), (w • (e0 : V n)) j.succ = 0 := fun w j => by simp [e0]
    have e3 : sdot ((2 * a) • (e0 : V n) - q u) ((2 * a) • (e0 : V n) - q u) =
        sdot ((X - q u) - (X - a • (e0 : V n))) ((X - q u) - (X - a • (e0 : V n))) := by
      simp only [sdot, Pi.sub_apply, es]; exact Finset.sum_congr rfl fun j _ => by ring
    have e4 : sdot (q u) (q u) = sdot ((X - a • (e0 : V n)) - (X - q u)) ((X - a • (e0 : V n)) - (X - q u)) := by
      simp only [sdot, Pi.sub_apply, es]; exact Finset.sum_congr rfl fun j _ => by ring
    have h0 := abs_le.1 (hq u hu).2.2.2
    have h1 := abs_le.1 d1
    have h12 : (X - q u) 0 ≤ 12 * a := by rw [e1]; linarith [h0.1, h1.2]
    refine ⟨(X - q u) 0, (X - a • (e0 : V n)) 0, ?_, c1, d1, by linarith, by rw [e2]; linarith [h1.2], ?_⟩
    · rw [e2, e3]
      exact num₁ ha c1 h12 d1 d2 c2 (sdot_sub_le _ _)
    · have h2 : sdot ((X - a • (e0 : V n)) - (X - q u)) ((X - a • (e0 : V n)) - (X - q u)) ≤
          2 * sdot (X - q u) (X - q u) + 2 * sdot (X - a • (e0 : V n)) (X - a • (e0 : V n)) := by
        simp only [sdot, Finset.mul_sum, ← Finset.sum_add_distrib, Pi.sub_apply]
        exact Finset.sum_le_sum fun j _ => by nlinarith [sq_nonneg ((X j.succ - (a • (e0 : V n)) j.succ) + (X j.succ - q u j.succ))]
      rw [e4]; nlinarith [sq_nonneg ((X - q u) 0), sq_nonneg (a / 1000)]
  have hfut : ∀ u ∈ Icc (0 : ℝ) 1, Fut (scale (-(1 / 1000)) ((2 * a) • (e0 : V n) - q u)) := fun u hu => by
    obtain ⟨h, E, h1, h2, h3, h4, h5, _⟩ := hD u hu
    refine ⟨by rw [scale_zero]; exact mul_pos (Real.sqrt_pos.2 (by norm_num)) h5, ?_⟩
    rw [η_scale (by norm_num [abs_le])]
    nlinarith [mul_pos ha h2, sq_nonneg a]
  have hbn : ‖(2 * a) • (e0 : V n)‖ ≤ 6 * a := (Corner.norm_e0 (by linarith)).trans (by linarith)
  have hsegn : ∀ u ∈ Icc (0 : ℝ) 1, ∀ t ∈ Icc (0 : ℝ) 1, ‖q u + t • ((2 * a) • (e0 : V n) - q u)‖ < r := fun u hu t ht => by
    have := (convex_closedBall (0 : V n) (6 * a)).add_smul_sub_mem (mem_closedBall_zero_iff.2 (hqn u hu)) (mem_closedBall_zero_iff.2 hbn) ht
    exact (mem_closedBall_zero_iff.1 this).trans_lt (by linarith)
  have hseg : ∀ u ∈ Icc (0 : ℝ) 1, TL F.g F.W (fun t : ℝ => q u + t • ((2 * a) • (e0 : V n) - q u)) (q u) ((2 * a) • e0) := fun u hu => by
    have h1 : TL F.g F.U (fun t : ℝ => q u + t • ((2 * a) • (e0 : V n) - q u)) (q u) ((2 * a) • e0) :=
      TL.seg (fun t ht => H.mem_U ((hsegn u hu t ht).trans_le hrR)) fun t ht =>
        ((hn _ (hsegn u hu t ht)).of_fut (by norm_num) (by norm_num) (hfut u hu)).1
    exact h1.mono (H.stay h1 (hq u hu).1)
  -- second family: the segments from `q u` to `P₂`, shifted back
  have hneg : ∀ u ∈ Icc (0 : ℝ) 1, |-(u * s₀)| ≤ s₀ := fun u hu => by rw [abs_neg]; exact habs u hu
  have hback : ∀ u ∈ Icc (0 : ℝ) 1, F.χ (shift i (-(u * s₀)) (F.ψ (q u))) = v • (e0 : V n) := fun u hu => by
    rw [(hq u hu).2.1, shift_shift, add_neg_cancel, shift_zero, hp, ExtChart.χ_ψ hvW]
  have hB := OChart.confine (F := F) hball
    (H := fun u t => shift i (-(u * s₀)) (F.ψ (q u + t • ((2 * a) • (e0 : V n) - q u)))) (by
      refine (continuous_shift i).comp_continuousOn (ContinuousOn.prodMk (by fun_prop) ?_)
      have h1 : ContinuousOn (fun z : ℝ × ℝ => q z.1) (Icc 0 1 ×ˢ Icc 0 1) := hqc.comp continuousOn_fst fun z hz => hz.1
      exact F.contOn_ψ.comp (h1.add (continuousOn_snd.smul (continuousOn_const.sub h1))) fun z hz => (hseg _ hz.1).mem _ hz.2)
    (fun u hu t ht => by change shift i _ _ 0 ∈ Ioo 0 c; rw [shift_time]; exact F.maps _ ((hseg u hu).mem t ht))
    (fun t ht => by rw [zero_mul, neg_zero, shift_zero]; exact mem_image_of_mem _ ((hseg 0 (by simp)).mem t ht))
    fun u hu h t ht => by
      have h1 := (OChart.pull (shift_tl hsym (-(u * s₀)) (OChart.push (hseg u hu))).1 h).1
      rw [hback u hu] at h1
      rw [sub_zero]
      exact (hsmall h1 hvn ((hP₂ _ (hneg u hu)).2.norm_le ha (by linarith) le_rfl) t ht).trans (by linarith)
  -- comparison of the lengths for `u = 1`
  have i1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := by simp
  obtain ⟨g1, g2⟩ := OChart.pull (shift_tl hsym (-(1 * s₀)) (OChart.push (hseg 1 i1))).1 (hB 1 i1)
  have g3 := (OChart.pull (OChart.push (hseg 1 i1)) fun t ht => mem_image_of_mem _ ((hseg 1 i1).mem t ht)).2
  have g4 : length F.g (fun _ => 1) (F.χ ∘ (F.ψ ∘ fun t : ℝ => q 1 + t • ((2 * a) • (e0 : V n) - q 1))) =
      length F.g (fun _ => 1) fun t : ℝ => q 1 + t • ((2 * a) • (e0 : V n) - q 1) := by
    have h1 := hseg 1 i1
    have h2 := h1.length_map (g' := F.g) (Ω := fun _ => 1) (Ω' := fun _ => 1) (φ := F.χ ∘ F.ψ) (ρ := 1)
      (fun t ht => (contDiffAt_id (n := 1)).congr_of_eventuallyEq
        (by filter_upwards [F.isOpen_W.mem_nhds (h1.mem t ht)] with z hz using ExtChart.χ_ψ hz)) (fun t ht w _ => by
          have e1 : F.χ ∘ F.ψ =ᶠ[𝓝 (q 1 + t • ((2 * a) • (e0 : V n) - q 1))] id := by
            filter_upwards [F.isOpen_W.mem_nhds (h1.mem t ht)] with z hz using ExtChart.χ_ψ hz
          simp only [e1.fderiv_eq, fderiv_id, e1.eq_of_nhds, one_mul]; rfl)
    rw [one_mul] at h2; exact h2
  rw [(shift_tl hsym _ (OChart.push (hseg 1 i1))).2, ← g3, g4] at g2
  rw [hback 1 i1] at g1
  have hX := (hP₂ _ (hneg 1 i1)).2
  set X := F.χ (shift i (-(1 * s₀)) (F.ψ ((2 * a) • e0))) with hXdef
  have hXn : ‖X‖ ≤ 6 * a := hX.norm_le ha (by linarith) le_rfl
  have hnear := fun t ht => hn _ ((hsmall g1 hvn hXn t ht).trans_lt har)
  have g5 := g1.length_le_scale (ε := 1 / 1000) (by norm_num) (by norm_num) hnear
  have g6 := (g1.scale (ε := 1 / 1000) (by norm_num) (by norm_num) hnear).fut
  have g7 := seg_len (ε := 1 / 1000) (by norm_num) (by norm_num) F.cont (fun t ht =>
    ⟨H.mem_U ((hsegn 1 i1 t ht).trans_le hrR), hn _ (hsegn 1 i1 t ht)⟩) (hfut 1 i1)
  rw [d0_of_fut g6, g2] at g5
  have g8 := g7.trans g5
  rw [← map_sub] at g8 g6
  obtain ⟨h, E, k1, k2, k3, k4, _, k6⟩ := hD 1 i1
  have g9 : (99 / 100 * a ^ 2 + 19 / 10 * (a * h)) < (1 + 1 / 1000) * (2001 / 1000 * a) ^ 2 := by
    have m1 := pow_le_pow_left₀ (Real.sqrt_nonneg _) g8 2
    simp only [len] at m1
    rw [Real.sq_sqrt (by linarith [(hfut 1 i1).2]), Real.sq_sqrt (by linarith [g6.2]), η_scale (by norm_num [abs_le]),
      η_scale (by norm_num [abs_le])] at m1
    have m2 := sdot_self_nonneg (X - v • (e0 : V n))
    have m3 : 0 < (X - v • (e0 : V n)) 0 := pos_of_mul_pos_right (by have := g6.1; rwa [scale_zero] at this) (Real.sqrt_nonneg _)
    have m4 : (X - v • (e0 : V n)) 0 ≤ 2001 / 1000 * a := by
      have := (abs_le.1 hX.1).2
      simp only [Pi.sub_apply, smul_e0_zero] at this ⊢; linarith [hv.1]
    have m5 := pow_le_pow_left₀ m3.le m4 2
    linarith
  have hh := num₂ ha g9
  rw [hq1] at k4 k6
  have k3 := abs_le.1 k3
  refine ⟨by nlinarith, abs_lt.2 ⟨by linarith [k3.1], by linarith [k3.2]⟩⟩

/-- **The shifted points stay in the chart.** One bound `s₁` is sufficient for all `v ∈ (0,a)`. -/
theorem capture_shift' (hsym : ∀ (s : ℝ) (z : V n), 𝔥 (z + Pi.single i.succ s) = 𝔥 z) {a r : ℝ} (ha : 0 < a) (har : 30 * a < r) (hrR : r ≤ R)
    (hn : ∀ z : V n, ‖z‖ < r → Near F.g (1 / 1000) z) : ∃ s₁ > 0, ∀ v ∈ Ioo 0 a, ∃ Q ∈ F.W, Q ∈ cbox n (3 * a) ∧
      F.ψ Q = shift i s₁ (F.ψ (v • e0)) := by
  have hR := H.R_pos
  obtain ⟨σ₁, hσ₁, h1⟩ := H.shift_close (i := i) ha (H.vert_mem ha (by linarith))
  obtain ⟨σ₂, hσ₂, h2⟩ := H.shift_close (i := i) ha (H.vert_mem (s := 2 * a) (by linarith) (by linarith))
  refine ⟨min σ₁ σ₂, lt_min hσ₁ hσ₂, fun v hv => ?_⟩
  set s₁ := min σ₁ σ₂
  have hs₁ : 0 < s₁ := lt_min hσ₁ hσ₂
  have hvW : v • (e0 : V n) ∈ F.W := H.vert_mem hv.1 (by linarith [hv.2])
  set p := F.ψ (v • e0) with hp
  have hO : IsOpen (F.ψ '' (F.W ∩ box n (3 * a))) := by
    refine isOpen_iff_mem_nhds.2 ?_
    rintro _ ⟨z, ⟨hz, hzO⟩, rfl⟩
    obtain ⟨h1, h2, _⟩ := ExtChart.χ_good hz
    have h3 : F.χ ⁻¹' box n (3 * a) ∈ 𝓝 (F.ψ z) := h2.continuousAt.preimage_mem_nhds (by
      rw [ExtChart.χ_ψ hz]; exact (isOpen_box _).mem_nhds hzO)
    filter_upwards [h1, h3] with P a1 a2
    exact ⟨F.χ P, ⟨(ExtChart.χ_mem a1).1, a2⟩, (ExtChart.χ_mem a1).2⟩
  have hcs : Continuous fun s : ℝ => shift i s p := (continuous_shift i).comp (continuous_id.prodMk continuous_const)
  suffices hmain : ∀ s ∈ Icc 0 s₁, shift i s p ∈ F.ψ '' (F.W ∩ box n (3 * a)) by
    obtain ⟨Q, ⟨h3, h4⟩, h5⟩ := hmain s₁ (right_mem_Icc.2 hs₁.le)
    exact ⟨Q, h3, ⟨h4.1.le, h4.2.le⟩, h5⟩
  by_contra hcon
  push Not at hcon
  obtain ⟨s, hs, hsn⟩ := hcon
  obtain ⟨⟨hm, hmn⟩, hmin⟩ := (isCompact_Icc.inter_right (hO.isClosed_compl.preimage hcs)).isLeast_sInf ⟨s, hs, hsn⟩
  set s₀ := sInf (Icc 0 s₁ ∩ (fun s : ℝ => shift i s p) ⁻¹' (F.ψ '' (F.W ∩ box n (3 * a)))ᶜ)
  have hbefore : ∀ s ∈ Ico 0 s₀, shift i s p ∈ F.ψ '' (F.W ∩ box n (3 * a)) := fun s hs => by
    by_contra h
    exact absurd (hmin ⟨⟨hs.1, hs.2.le.trans hm.2⟩, h⟩) (not_le.2 hs.2)
  have h00 : p ∈ F.ψ '' (F.W ∩ box n (3 * a)) := ⟨_, ⟨hvW, by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos hv.1]; linarith [hv.2]⟩, rfl⟩
  have hs0 : 0 < s₀ := lt_of_le_of_ne hm.1 fun h => hmn (by change shift i s₀ p ∈ _; rw [← h, shift_zero]; exact h00)
  -- the limit point at `s₀`
  have hlast : ∃ Q ∈ F.W, Q ∈ cbox n (3 * a) ∧ F.ψ Q = shift i s₀ p := by
    obtain ⟨u, _, hu, hul⟩ := exists_seq_strictMono_tendsto' hs0
    choose Q hQ hQψ using fun k => hbefore (u k) (Ioo_subset_Ico_self (hu k))
    obtain ⟨Y, hY, φ, hφ, hYl⟩ := (isCompact_cbox (n := n) (δ := 3 * a) (by positivity)).tendsto_subseq
      fun k => (⟨(hQ k).2.1.le, (hQ k).2.2.le⟩ : Q k ∈ cbox n (3 * a))
    have hl : Tendsto (fun k => F.ψ (Q (φ k))) atTop (𝓝 (shift i s₀ p)) :=
      ((hcs.tendsto s₀).comp (hul.comp hφ.tendsto_atTop)).congr fun k => (hQψ (φ k)).symm
    have hYW : Y ∈ F.W := F.closed _ Y _ (fun k => (hQ (φ k)).1) hYl
      (H.mem_U ((cbox_norm (by positivity) hY).trans_lt (by linarith)))
      (show shift i s₀ p 0 ∈ Ioo 0 c by rw [shift_time]; exact F.maps _ hvW) hl
    exact ⟨Y, hYW, hY, tendsto_nhds_unique ((F.smooth Y hYW).continuousAt.tendsto.comp hYl) hl⟩
  obtain ⟨Q, hQW, hQb, hQψ⟩ := hlast
  have hle : ∀ s, |s| ≤ s₀ → |s| ≤ σ₁ ∧ |s| ≤ σ₂ := fun s hs => ⟨(hs.trans hm.2).trans (min_le_left _ _), (hs.trans hm.2).trans (min_le_right _ _)⟩
  refine hmn ⟨Q, ⟨hQW, ?_⟩, hQψ⟩
  refine H.shift_improve hsym ha har hrR hn hs0.le (fun s hs => h1 s (hle s hs).1) (fun s hs => h2 s (hle s hs).2) hv (fun s hs => ?_) hQW hQψ
  rcases hs.2.eq_or_lt with h | h
  · rw [h]; exact ⟨Q, hQW, hQb, hQψ⟩
  · obtain ⟨Q', ⟨b1, b2⟩, b3⟩ := hbefore s ⟨hs.1, h⟩
    exact ⟨Q', b1, ⟨b2.1.le, b2.2.le⟩, b3⟩

/-- **There is no boundary point.** -/
theorem no_corner_of_killing {m Λ : ℝ → ℝ} (K : KillingGrowth 𝔥 T i m Λ) (hc : c ≤ T) : False := by
  have hR := H.R_pos
  obtain ⟨r', hr', hn'⟩ := H.nearMinkowski.near_small (ε := 1 / 1000) (by norm_num)
  set r := min r' R with hr
  have hr0 : 0 < r := lt_min hr' hR
  have hrR : r ≤ R := min_le_right _ _
  have ha : 0 < r / 40 := by positivity
  obtain ⟨s₁, hs₁, hcap⟩ := H.capture_shift' (i := i) K.symm ha (by linarith) hrR fun z hz => (hn' z (hz.trans_le (min_le_left _ _))).2
  obtain ⟨t₀, ht₀, hsl⟩ := H.slice' K hc (δ := 3 * (r / 40)) (by positivity) (by linarith)
  have l0 := H.vert_time K.speed hc H.zero_mem H.not_mem (ρ := R / 4) (by linarith) fun v h1 h2 => by
    rw [zero_add]; exact H.vert_mem h1 (by linarith)
  have hW : ∀ v ∈ Ioo 0 (r / 40), v • (e0 : V n) ∈ F.W := fun v hv => H.vert_mem hv.1 (by linarith [hv.2])
  have l1 : Tendsto (fun v : ℝ => F.ψ (0 + v • e0) 0) (𝓝[>] 0) (𝓝[>] 0) := tendsto_nhdsWithin_iff.2 ⟨l0, by
    filter_upwards [Ioo_mem_nhdsGT ha] with v hv
    rw [zero_add]; exact (F.maps _ (hW v hv)).1⟩
  have l2 := (tendsto_inv_atTop_zero.comp (K.m_lim.comp l1)).const_mul (3 * (3 * (r / 40)))
  rw [mul_zero] at l2
  obtain ⟨v, h1, h2, hv⟩ := ((l2.eventually (gt_mem_nhds hs₁)).and ((l0.eventually (gt_mem_nhds ht₀)).and (Ioo_mem_nhdsGT ha))).exists
  simp only [Function.comp, zero_add] at h1 h2
  obtain ⟨Q, hQW, hQb, hQψ⟩ := hcap v hv
  have h3 := hsl _ ⟨(F.maps _ (hW v hv)).1, h2⟩ _ ⟨hW v hv, by rw [sdot_e0]; positivity, by
    rw [smul_e0_zero, abs_of_pos hv.1]; linarith [hv.2]⟩ Q ⟨hQW, hQb⟩ rfl (by rw [hQψ, shift_time])
  rw [hQψ, shift, Pi.add_apply, Pi.single_eq_same, add_sub_cancel_left] at h3
  linarith

end SCorner

end Flrw.Gen
