import Flrw.Segments

/-! # The limit space is not a Minkowski diamond (`n ≥ 2`, `m > 0`)

`no_isometry` replaces Lemma 7 and Section 2.9 of `feedback/VOLUME_BLIND.md` and repair R3 of
`feedback/REVIEW_VOLUME_BLIND.md`. No convex neighborhood, no geodesic equation, no smoothness of
the map, and no curvature is used. The steps:

1. A line on which `δ_ξ` is additive goes to a straight timelike segment (`line_affine`; equality in
   the reverse triangle inequality, `Rigidity.equality_flat`).
2. So Minkowski lengths between two such segments are quadratic polynomials in the arc lengths.
3. `ξ` timelike: the light cone between two parallel comoving lines is `w' = w + ρ`, and no
   quadratic polynomial in `w^q`, `(w+ρ)^q` with the required form vanishes there, `q = m+1 > 1`.
4. `ξ` null: `(w^q - w₀^q)/(w - w₀)` is not a quadratic polynomial in `w^q`, `q = 2m+1 > 1`. This
   step needs a vector orthogonal to `ξ` that is not a multiple of `ξ`, so `n ≥ 2`. -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

section
variable {m : ℝ} (hm : 0 < m) {ξ : V n} (hξ : ξ ∈ Xi n)
include hm hξ

/-- **`ξ` timelike.** -/
theorem no_embedding_time (hn : 2 ≤ n) (hf : Fut ξ) {μ : ℝ} (hμ : 0 < μ) (g : V n → V n)
    (h : ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 (g x) (g y) = μ * delta m ξ x y) : False := by
  have hq : 0 < m + 1 := by linarith
  have hk := hf.len_pos
  set k := len ξ with hkdef
  have hηξ : η ξ ξ = -k ^ 2 := by rw [len_sq hf.2.le, neg_neg]
  obtain ⟨e₁, h10, h1ξ, h1p⟩ := exists_orth hn ξ
  -- the two lines
  let ℓ : ℝ → ℝ → V n := fun ε w => ε • e₁ + (w / k ^ 2) • ξ
  have hlin : ∀ ε w, lin ξ (ℓ ε w) = w := fun ε w => by
    simp only [ℓ, map_add, map_smul, smul_eq_mul, lin_apply, h1ξ, hηξ]; field_simp; ring
  -- a common interval
  obtain ⟨b, hb, hbJ⟩ : ∃ b : ℝ, 0 < b ∧ ∀ w ∈ Icc (b / 2) b, ℓ 0 w ∈ diamond n := by
    have h1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), Fut (e0 - t • ξ) :=
      (tendsto_const_nhds.sub (tendsto_smul_zero ξ)).eventually
        ((isOpen_fut continuous_id).mem_nhds (by simpa using fut_e0))
    obtain ⟨u, hu, hu'⟩ := mem_nhdsGT_iff_exists_Ioo_subset.1 h1
    have hu0 : 0 < u := hu
    refine ⟨k ^ 2 * (u / 2), by positivity, fun w hw => ?_⟩
    have hw0 : 0 < w := lt_of_lt_of_le (by positivity) hw.1
    have e : ℓ 0 w = (w / k ^ 2) • ξ := by simp [ℓ]
    rw [e]
    refine ⟨hf.smul (by positivity), hu' ⟨by positivity, ?_⟩⟩
    rw [div_lt_iff₀ (by positivity)]; nlinarith [hw.2, mul_pos (pow_pos hk 2) hu0]
  obtain ⟨ε, hε, hεJ, hερ⟩ : ∃ ε : ℝ, 0 < ε ∧ (∀ w ∈ Icc (b / 2) b, ℓ ε w ∈ diamond n) ∧
      k * (ε * √(η e₁ e₁)) < b / 2 := by
    have h1 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ w ∈ Icc (b / 2) b, ℓ ε w ∈ diamond n := by
      refine eventually_forall isCompact_Icc fun w hw => ?_
      have hc : Tendsto (fun q : ℝ × ℝ => ℓ q.1 q.2) (𝓝[>] 0 ×ˢ 𝓝 w) (𝓝 (ℓ 0 w)) := by
        have : Continuous fun q : ℝ × ℝ => ℓ q.1 q.2 := by fun_prop
        refine (this.tendsto (0, w)).mono_left ?_
        rw [nhds_prod_eq]; exact prod_mono nhdsWithin_le_nhds le_rfl
      exact hc.eventually (isOpen_diamond.mem_nhds (hbJ w hw))
    have h2 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), k * (ε * √(η e₁ e₁)) < b / 2 := by
      have : Continuous fun ε : ℝ => k * (ε * √(η e₁ e₁)) := by fun_prop
      refine ((this.tendsto 0).mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds ?_)
      simpa using hb
    obtain ⟨ε, h1, h2, h3⟩ := (h1.and (h2.and self_mem_nhdsWithin)).exists
    exact ⟨ε, h3, h1, h2⟩
  set r := ε * √(η e₁ e₁) with hr
  have hr0 : 0 < r := mul_pos hε (Real.sqrt_pos.2 h1p)
  have hr2 : r ^ 2 = ε ^ 2 * η e₁ e₁ := by rw [hr, mul_pow, Real.sq_sqrt h1p.le]
  set ρ := k * r with hρ
  have hρ0 : 0 < ρ := mul_pos hk hr0
  let c : ℝ := μ / ((m + 1) * k)
  have hc : 0 < c := by positivity
  let τ : ℝ → ℝ := fun w => c * w ^ (m + 1)
  have hτ : ∀ {w w' : ℝ}, 0 < w → w < w' → τ w < τ w' := fun hw hlt =>
    mul_lt_mul_of_pos_left (Real.rpow_lt_rpow hw.le hlt hq) hc
  have ha : 0 < b / 2 := by positivity
  have hab : b / 2 < b := by linarith
  -- both lines go to straight segments
  have seg : ∀ ε', (∀ w ∈ Icc (b / 2) b, ℓ ε' w ∈ diamond n) →
      ∃ P U : V n, η U U = -1 ∧ ∀ w ∈ Icc (b / 2) b, g (ℓ ε' w) = P + τ w • U := by
    intro ε' hJ
    refine line_affine (ℓ := fun w => g (ℓ ε' w)) hab
      (fun w hw w' _ hlt => hτ (ha.trans_le hw.1) hlt) fun w hw w' hw' hlt => ?_
    have hw0 := ha.trans_le hw.1
    have e : ℓ ε' w' = ℓ ε' w + ((w' - w) / k ^ 2) • ξ := by
      simp only [ℓ]; rw [sub_div]; module
    have h1 := delta_time hm.le hξ hf (diamond_sub (hJ w hw)) (by rw [hlin]; exact hw0)
      (s := (w' - w) / k ^ 2) (div_pos (by linarith) (by positivity))
      (by rw [← e]; exact diamond_sub (hJ w' hw'))
    rw [← e, hlin, hlin] at h1
    rw [h _ (hJ w hw) _ (hJ w' hw'), h1]
    simp only [τ, c]; ring
  obtain ⟨P, U, hU, hP⟩ := seg 0 hbJ
  obtain ⟨P', U', hU', hP'⟩ := seg ε hεJ
  -- the light cone between the two lines
  let Δ : ℝ → V n := fun w => P' - P + τ (w + ρ) • U' - τ w • U
  have hcausal : ∀ w w' : ℝ, Fut (ℓ ε w' - ℓ 0 w) ↔ ρ < w' - w := by
    intro w w'
    have e : ℓ ε w' - ℓ 0 w = ε • e₁ + ((w' - w) / k ^ 2) • ξ := by simp only [ℓ]; rw [sub_div]; module
    have e0' : (ε • e₁ + ((w' - w) / k ^ 2) • ξ) 0 = (w' - w) / k ^ 2 := by simp [h10, hξ.1]
    have eη : η (ε • e₁ + ((w' - w) / k ^ 2) • ξ) (ε • e₁ + ((w' - w) / k ^ 2) • ξ) =
        (ρ ^ 2 - (w' - w) ^ 2) / k ^ 2 := by
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul,
        η_symm ξ e₁, h1ξ, hηξ]
      rw [hρ, mul_pow, hr2]; field_simp; ring
    rw [e, Fut, e0', eη, div_pos_iff_of_pos_right (by positivity), div_lt_iff₀ (by positivity : 0 < k ^ 2),
      zero_mul]
    constructor
    · rintro ⟨h1, h2⟩
      exact (abs_lt_of_sq_lt_sq' (by linarith) h1.le).2
    · intro h1
      exact ⟨by linarith, by nlinarith⟩
  have hzero : ∀ w ∈ Ioo (b / 2) (b - ρ), η (Δ w) (Δ w) = 0 := by
    intro w hw
    have mw : w ∈ Icc (b / 2) b := ⟨hw.1.le, by linarith [hw.2]⟩
    have hw0 : 0 < w := ha.trans hw.1
    have form : ∀ w' ∈ Icc (b / 2) b, g (ℓ ε w') - g (ℓ 0 w) = P' - P + τ w' • U' - τ w • U := by
      intro w' hw'; rw [hP w mw, hP' w' hw']; abel
    -- closed cone from the points after `w + ρ`
    have h1 : CFut (Δ w) := by
      have hc' : ContinuousAt (fun w' : ℝ => P' - P + τ w' • U' - τ w • U) (w + ρ) := by
        have : ContinuousAt τ (w + ρ) :=
          continuousAt_const.mul (Real.continuousAt_rpow_const _ _ (Or.inl (by positivity)))
        fun_prop
      refine isClosed_cfut.mem_of_tendsto (hc'.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi (w + ρ)))) ?_
      filter_upwards [Ioo_mem_nhdsGT (show w + ρ < b by linarith [hw.2])] with w' hw'
      have mw' : w' ∈ Icc (b / 2) b := ⟨by linarith [hw.1, hw'.1], hw'.2.le⟩
      have h2 : 0 < d0 (g (ℓ 0 w)) (g (ℓ ε w')) := by
        rw [h _ (hbJ w mw) _ (hεJ w' mw')]
        exact mul_pos hμ ((delta_pos hm.le hξ (diamond_sub (hbJ w mw)) (diamond_sub (hεJ w' mw'))).2
          ((hcausal _ _).2 (by linarith [hw'.1])))
      have h3 := (d0_pos.1 h2).cfut
      rwa [form w' mw'] at h3
    have mw' : w + ρ ∈ Icc (b / 2) b := ⟨by linarith [hw.1], by linarith [hw.2]⟩
    have h2 : ¬ Fut (Δ w) := by
      intro h3
      have h4 : 0 < d0 (g (ℓ 0 w)) (g (ℓ ε (w + ρ))) := d0_pos.2 (by rw [form _ mw']; exact h3)
      rw [h _ (hbJ w mw) _ (hεJ _ mw')] at h4
      have h5 := (delta_pos hm.le hξ (diamond_sub (hbJ w mw)) (diamond_sub (hεJ _ mw'))).1
        ((mul_pos_iff_of_pos_left hμ).1 h4)
      have := (hcausal _ _).1 h5
      linarith
    refine le_antisymm h1.2 (not_lt.1 fun h3 => h2 ⟨h1.pos fun h0 => ?_, h3⟩)
    rw [h0] at h3; simp at h3
  -- analytic continuation
  have hexp : ∀ w, η (Δ w) (Δ w) = η (P' - P) (P' - P) + 2 * τ (w + ρ) * η (P' - P) U' -
      2 * τ w * η (P' - P) U - τ (w + ρ) ^ 2 - τ w ^ 2 - 2 * τ (w + ρ) * τ w * η U' U := by
    intro w
    simp only [Δ]
    generalize P' - P = E
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, smul_eq_mul, hU, hU', η_symm U' E, η_symm U E, η_symm U U']
    ring
  have hall : ∀ w, 0 < w → η (Δ w) (Δ w) = 0 := by
    refine zero_of_interval ?_ ha (show b / 2 < b - ρ by linarith) hzero
    intro w hw
    have hw : 0 < w := hw
    have a0 := analyticAt_pow (m + 1) 0 (w := w) (by linarith)
    simp only [add_zero] at a0
    have a1 : AnalyticAt ℝ τ w := analyticAt_const.mul a0
    have a2 : AnalyticAt ℝ (fun w => τ (w + ρ)) w :=
      analyticAt_const.mul (analyticAt_pow (m + 1) ρ (by linarith))
    have quad : ∀ {u v : ℝ → ℝ}, AnalyticAt ℝ u w → AnalyticAt ℝ v w → ∀ k₀ k₁ k₂ k₃ : ℝ,
        AnalyticAt ℝ (fun w => k₀ + 2 * v w * k₁ - 2 * u w * k₂ - v w ^ 2 - u w ^ 2 -
          2 * v w * u w * k₃) w := by
      intro u v hu hv k₀ k₁ k₂ k₃; fun_prop
    simp only [hexp]
    exact quad a1 a2 _ _ _ _
  -- the two directions are equal
  have t0 : Tendsto (fun w : ℝ => (τ w)⁻¹) atTop (𝓝 0) :=
    ((tendsto_rpow_atTop hq).const_mul_atTop hc).inv_tendsto_atTop
  have t1 : Tendsto (fun w : ℝ => τ (w + ρ) * (τ w)⁻¹) atTop (𝓝 1) := by
    have h1 : Tendsto (fun w : ℝ => (1 + ρ * w⁻¹) ^ (m + 1)) atTop (𝓝 1) := by
      have : Tendsto (fun w : ℝ => 1 + ρ * w⁻¹) atTop (𝓝 1) := by
        simpa using tendsto_const_nhds.add (tendsto_inv_atTop_zero.const_mul ρ)
      simpa using this.rpow_const (p := m + 1) (Or.inl one_ne_zero)
    refine h1.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with w hw
    have e : w + ρ = w * (1 + ρ * w⁻¹) := by field_simp
    have hp := Real.rpow_pos_of_pos hw (m + 1)
    simp only [τ]
    rw [e, Real.mul_rpow hw.le (by positivity)]
    field_simp
  have hUU : U' = U := by
    have l1 : Tendsto (fun w => (τ w)⁻¹ • Δ w) atTop (𝓝 (U' - U)) := by
      have l2 := ((t0.smul_const (P' - P)).add (t1.smul_const U')).sub_const U
      rw [zero_smul, zero_add, one_smul] at l2
      refine l2.congr' ?_
      filter_upwards [eventually_gt_atTop 0] with w hw
      have : τ w ≠ 0 := (mul_pos hc (Real.rpow_pos_of_pos hw _)).ne'
      simp only [Δ, smul_sub, smul_add, smul_smul, inv_mul_cancel₀ this, one_smul]
      rw [mul_comm (τ (w + ρ))]
    have l4 : η (U' - U) (U' - U) = 0 := by
      refine tendsto_nhds_unique (tendsto_eta l1 l1) (tendsto_const_nhds.congr' ?_)
      filter_upwards [eventually_gt_atTop 0] with w hw
      simp only [map_smul, LinearMap.smul_apply, smul_eq_mul, hall w hw, mul_zero]
    have l5 : η U U' = -1 := by
      simp only [map_sub, LinearMap.sub_apply, hU, hU', η_symm U' U] at l4; linarith
    refine sub_eq_zero.1 (eq_zero_of_orth (u := U) (by rw [hU]; norm_num) l4.le ?_)
    rw [map_sub, l5, hU]; norm_num
  -- the difference of arc lengths is unbounded
  have t2 : Tendsto (fun w : ℝ => τ (w + ρ) - τ w) atTop atTop := by
    have h1 : Tendsto (fun w : ℝ => c * ρ * w ^ m) atTop atTop :=
      (tendsto_rpow_atTop hm).const_mul_atTop (by positivity)
    refine tendsto_atTop_mono' _ ?_ h1
    filter_upwards [eventually_gt_atTop 0] with w hw
    have h2 : w ^ m ≤ (w + ρ) ^ m := Real.rpow_le_rpow hw.le (by linarith) hm.le
    have h3 := mul_le_mul_of_nonneg_left h2 (show 0 ≤ w + ρ by positivity)
    simp only [τ]
    rw [Real.rpow_add_one hw.ne', Real.rpow_add_one (by positivity : w + ρ ≠ 0)]
    nlinarith
  have t3 := t2.inv_tendsto_atTop
  have l1 : Tendsto (fun w => (τ (w + ρ) - τ w)⁻¹ • Δ w) atTop (𝓝 U) := by
    have l2 := (t3.smul_const (P' - P)).add_const U
    rw [zero_smul, zero_add] at l2
    refine l2.congr' ?_
    filter_upwards [t2.eventually_gt_atTop 0] with w hw
    have e : Δ w = P' - P + (τ (w + ρ) - τ w) • U := by simp only [Δ, hUU]; module
    rw [e, smul_add, smul_smul, inv_mul_cancel₀ hw.ne', one_smul]; rfl
  have l4 : η U U = 0 := by
    refine tendsto_nhds_unique (tendsto_eta l1 l1) (tendsto_const_nhds.congr' ?_)
    filter_upwards [eventually_gt_atTop 0] with w hw
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul, hall w hw, mul_zero]
  rw [hU] at l4; norm_num at l4

/-- **`ξ` null** (`b = 1`). -/
theorem no_embedding_null (hn : 2 ≤ n) (h0 : η ξ ξ = 0) {μ : ℝ} (hμ : 0 < μ) (g : V n → V n)
    (h : ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 (g x) (g y) = μ * delta m ξ x y) : False := by
  have hq : 1 < 2 * m + 1 := by linarith
  have hq0 : 0 < 2 * m + 1 := by linarith
  obtain ⟨e₁, h10, h1ξ, h1p⟩ := exists_orth hn ξ
  let S : ℝ → ℝ := fun w => w ^ (2 * m + 1) / (2 * m + 1)
  have hS : ∀ {w w' : ℝ}, 0 < w → w < w' → S w < S w' := fun hw hlt =>
    div_lt_div_of_pos_right (Real.rpow_lt_rpow hw.le hlt hq0) hq0
  let N : V n := e0 - (1 / 2 : ℝ) • ξ
  have he0ξ : η (e0 : V n) ξ = -1 := by have := lin_e0 hξ; rw [lin_apply] at this; linarith
  have he0e : η e₁ (e0 : V n) = 0 := by simp [η_apply, e0, h10]
  have hNξ : η N ξ = -1 := by
    simp only [N, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, he0ξ, h0]
    ring
  have hNN : η N N = 0 := by
    have : η N N = η N e0 - 1 / 2 * η N ξ := by simp only [N, map_sub, map_smul, smul_eq_mul]
    rw [this, hNξ]
    simp only [N, map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, η_e0,
      η_symm ξ e0, he0ξ]
    norm_num
  have h1N : η e₁ N = 0 := by simp only [N, map_sub, map_smul, smul_eq_mul, he0e, h1ξ]; ring
  let ℓ : ℝ → V n := fun w => (1 / 2 : ℝ) • e0 + (w - 1 / 2) • N + (S w - S (1 / 2)) • ξ
  have hlξ : lin ξ ξ = 0 := by rw [lin_apply, h0, neg_zero]
  have hlN : lin ξ N = 1 := by rw [lin_apply, hNξ, neg_neg]
  have hlin : ∀ w, lin ξ (ℓ w) = w := fun w => by
    simp only [ℓ, map_add, map_smul, smul_eq_mul, lin_e0 hξ, hlξ, hlN]; ring
  have hℓ0 : ℓ (1 / 2) = (1 / 2 : ℝ) • e0 := by simp [ℓ]
  have hmid : (1 / 2 : ℝ) • (e0 : V n) ∈ diamond n := smul_e0_mem (by norm_num) (by norm_num)
  -- an interval after `1/2`
  obtain ⟨b, hb, hbJ⟩ : ∃ b : ℝ, 1 / 2 < b ∧ ∀ w ∈ Ico (1 / 2) b, ℓ w ∈ diamond n := by
    have hc : ContinuousAt ℓ (1 / 2) := by
      have : ContinuousAt S (1 / 2) :=
        (Real.continuousAt_rpow_const _ _ (Or.inl (by norm_num))).div_const _
      simp only [ℓ]; fun_prop
    have h1 := (hc.tendsto.mono_left (nhdsWithin_le_nhds (s := Ici (1 / 2)))).eventually
      (isOpen_diamond.mem_nhds (hℓ0 ▸ hmid))
    obtain ⟨u, hu, hu'⟩ := mem_nhdsGE_iff_exists_Ico_subset.1 h1
    exact ⟨u, hu, fun w hw => hu' hw⟩
  set a₁ := 1 / 2 + (b - 1 / 2) / 3 with ha₁
  set b₁ := 1 / 2 + 2 * (b - 1 / 2) / 3 with hb₁
  have ha : 1 / 2 < a₁ := by rw [ha₁]; linarith
  have hab : a₁ < b₁ := by rw [ha₁, hb₁]; linarith
  have hbb : b₁ < b := by rw [hb₁]; linarith
  have mJ : ∀ w ∈ Icc a₁ b₁, ℓ w ∈ diamond n := fun w hw =>
    hbJ w ⟨ha.le.trans hw.1, hw.2.trans_lt hbb⟩
  -- the point off the line
  obtain ⟨ε, hε, hεJ, hε2⟩ : ∃ ε : ℝ, 0 < ε ∧ (1 / 2 : ℝ) • e0 - ε • e₁ ∈ diamond n ∧
      ε ^ 2 * η e₁ e₁ < 2 * (a₁ - 1 / 2) * (S a₁ - S (1 / 2)) := by
    have h1 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), (1 / 2 : ℝ) • e0 - ε • e₁ ∈ diamond n :=
      (tendsto_const_nhds.sub (tendsto_smul_zero e₁)).eventually
        (isOpen_diamond.mem_nhds (by simpa using hmid))
    have h2 : ∀ᶠ ε in 𝓝[>] (0 : ℝ), ε ^ 2 * η e₁ e₁ < 2 * (a₁ - 1 / 2) * (S a₁ - S (1 / 2)) := by
      have : Continuous fun ε : ℝ => ε ^ 2 * η e₁ e₁ := by fun_prop
      refine ((this.tendsto 0).mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds ?_)
      have h3 := hS (w := 1 / 2) (w' := a₁) (by norm_num) ha
      have : 0 < 2 * (a₁ - 1 / 2) * (S a₁ - S (1 / 2)) :=
        mul_pos (by linarith) (by linarith)
      simpa using this
    obtain ⟨ε, h1, h2, h3⟩ := (h1.and (h2.and self_mem_nhdsWithin)).exists
    exact ⟨ε, h3, h1, h2⟩
  set r := ε ^ 2 * η e₁ e₁ with hr
  have hr0 : 0 < r := mul_pos (pow_pos hε 2) h1p
  set z : V n := (1 / 2 : ℝ) • e0 - ε • e₁ with hz
  have hlz : lin ξ z = 1 / 2 := by
    rw [hz, map_sub, map_smul, map_smul, lin_e0 hξ, lin_apply, h1ξ]; simp
  -- values of the separation
  have hdiv : ∀ w w', (w' ^ (2 * m + 1) - w ^ (2 * m + 1)) / (2 * m + 1) = S w' - S w :=
    fun w w' => by simp only [S]; ring
  have val : ∀ w w' : ℝ, 0 < w → w < w' →
      Fut (ℓ w' - ℓ w) ∧ -η (ℓ w' - ℓ w) (ℓ w' - ℓ w) = 2 * (w' - w) * (S w' - S w) := by
    intro w w' hw hlt
    have e : ℓ w' - ℓ w = (w' - w) • N + (S w' - S w) • ξ := by simp only [ℓ]; module
    have e1 : -η (ℓ w' - ℓ w) (ℓ w' - ℓ w) = 2 * (w' - w) * (S w' - S w) := by
      rw [e]
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hNN, h0,
        hNξ, η_symm ξ N]
      ring
    have h1 := hS hw hlt
    refine ⟨fut_of_neg (u := ξ) ?_ hξ.2 ?_, e1⟩
    · have : 0 < 2 * (w' - w) * (S w' - S w) := mul_pos (by linarith) (by linarith)
      linarith
    · have := lin_apply ξ (ℓ w' - ℓ w)
      rw [map_sub, hlin, hlin] at this; linarith
  have valz : ∀ w ∈ Icc a₁ b₁, Fut (ℓ w - z) ∧
      -η (ℓ w - z) (ℓ w - z) = 2 * (w - 1 / 2) * (S w - S (1 / 2)) - r := by
    intro w hw
    have e : ℓ w - z = (w - 1 / 2) • N + (S w - S (1 / 2)) • ξ + ε • e₁ := by
      simp only [ℓ, hz]; module
    have e1 : -η (ℓ w - z) (ℓ w - z) = 2 * (w - 1 / 2) * (S w - S (1 / 2)) - r := by
      rw [e, hr]
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hNN, h0,
        hNξ, η_symm ξ N, h1N, h1ξ, η_symm N e₁, η_symm ξ e₁]
      ring
    have h1 : S a₁ ≤ S w := by
      rcases hw.1.eq_or_lt with h2 | h2
      · rw [h2]
      · exact (hS (by linarith) h2).le
    have h3 := hS (w := 1 / 2) (w' := a₁) (by norm_num) ha
    refine ⟨fut_of_neg (u := ξ) ?_ hξ.2 ?_, e1⟩
    · have : 2 * (a₁ - 1 / 2) * (S a₁ - S (1 / 2)) ≤ 2 * (w - 1 / 2) * (S w - S (1 / 2)) :=
        mul_le_mul (by linarith [hw.1]) (by linarith) (by linarith) (by linarith [hw.1])
      linarith
    · have := lin_apply ξ (ℓ w - z)
      rw [map_sub, hlin, hlz] at this; linarith [hw.1]
  -- the image of the line
  let c : ℝ := μ * √2
  have hc : 0 < c := by positivity
  have hc2 : c ^ 2 = μ ^ 2 * 2 := by simp only [c]; rw [mul_pow, Real.sq_sqrt zero_le_two]
  obtain ⟨P, U, hU, hP⟩ := line_affine (ℓ := fun w => g (ℓ w))
    (σ := fun w => c * S w) hab
    (fun w hw w' _ hlt => mul_lt_mul_of_pos_left (hS (by linarith [hw.1]) hlt) hc)
    (fun w hw w' hw' hlt => by
      have hw0 : 0 < w := by linarith [hw.1]
      obtain ⟨f1, f2⟩ := val w w' hw0 hlt
      have h1 := hS hw0 hlt
      rw [h _ (mJ w hw) _ (mJ w' hw'), delta_null hm.le hξ h0 (diamond_sub (mJ w hw))
        (diamond_sub (mJ w' hw')) (by rw [hlin]; exact hw0) f1, f2, hlin, hlin, hdiv]
      have : (S w' - S w) / (w' - w) * (2 * (w' - w) * (S w' - S w)) = 2 * (S w' - S w) ^ 2 := by
        have : w' - w ≠ 0 := by linarith
        field_simp
      rw [this, Real.sqrt_mul zero_le_two, Real.sqrt_sq (by linarith)]
      simp only [c]; ring)
  -- the quadratic identity
  have hid : ∀ w ∈ Icc a₁ b₁, -η (P - g z + (c * S w) • U) (P - g z + (c * S w) • U) * (w - 1 / 2) =
      μ ^ 2 * (S w - S (1 / 2)) * (2 * (w - 1 / 2) * (S w - S (1 / 2)) - r) := by
    intro w hw
    obtain ⟨f1, f2⟩ := valz w hw
    have h1 := h _ hεJ _ (mJ w hw)
    have hpos : 0 < d0 (g z) (g (ℓ w)) := by
      rw [h1]; exact mul_pos hμ ((delta_pos hm.le hξ (diamond_sub hεJ) (diamond_sub (mJ w hw))).2 f1)
    have h2 := d0_pos.1 hpos
    rw [d0_of_fut h2, delta_null hm.le hξ h0 (diamond_sub hεJ) (diamond_sub (mJ w hw))
      (by rw [hlz]; norm_num) f1, f2, hlin, hlz, hdiv] at h1
    have h3 := congrArg (· ^ 2) h1
    have h4 : 0 < w - 1 / 2 := by linarith [hw.1]
    have h5 := hS (w := 1 / 2) (w' := w) (by norm_num) (by linarith)
    have h6 : 0 ≤ 2 * (w - 1 / 2) * (S w - S (1 / 2)) - r := by rw [← f2]; linarith [f1.2]
    simp only [mul_pow] at h3
    rw [len_sq h2.2.le, Real.sq_sqrt (mul_nonneg (div_nonneg (by linarith) h4.le) h6)] at h3
    have e : P - g z + (c * S w) • U = g (ℓ w) - g z := by rw [hP w hw]; abel
    rw [e, h3]
    calc _ = μ ^ 2 * ((S w - S (1 / 2)) / (w - 1 / 2) * (w - 1 / 2)) *
        (2 * (w - 1 / 2) * (S w - S (1 / 2)) - r) := by ring
      _ = _ := by rw [div_mul_cancel₀ _ h4.ne']
  have hC := no_quadratic (q := 2 * m + 1) (w₀ := 1 / 2) (p₀ := (1 / 2) ^ (2 * m + 1))
    (C := μ ^ 2 * r / (2 * m + 1))
    (A := 2 * μ ^ 2 * S (1 / 2) ^ 2 + η (P - g z) (P - g z))
    (B := (-4 * μ ^ 2 * S (1 / 2) + 2 * c * η (P - g z) U) / (2 * m + 1))
    (D := 0) (a := a₁) (b := b₁) hq (by linarith) hab (fun w hw => by
      have h1 := hid w (Ioo_subset_Icc_self hw)
      have h2 : w ^ (2 * m + 1) = S w * (2 * m + 1) := by simp only [S]; field_simp
      have h3 : ((1 : ℝ) / 2) ^ (2 * m + 1) = S (1 / 2) * (2 * m + 1) := by simp only [S]; field_simp
      rw [h2, h3]
      generalize P - g z = E at *
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hU,
        η_symm U E] at h1
      have e1 : ∀ s t X : ℝ, (s * (2 * m + 1) - t * (2 * m + 1)) * (X / (2 * m + 1)) = (s - t) * X :=
        fun s t X => by field_simp
      have e2 : ∀ s Y : ℝ, Y / (2 * m + 1) * (s * (2 * m + 1)) = Y * s := fun s Y => by field_simp
      rw [e1, e2]
      linear_combination h1 - (w - 1 / 2) * S w ^ 2 * hc2)
  have : 0 < μ ^ 2 * r / (2 * m + 1) := by positivity
  linarith

/-- **The limit of the rescaled FLRW diamonds is not a Minkowski diamond.** For `n ≥ 2` and `m > 0`
no map `g` of the diamond satisfies `d₀(g x, g y) = μ δ_ξ(x,y)` for all `x, y`, for any `ξ`, null or
timelike. No continuity, injectivity, or surjectivity of `g` is assumed. -/
theorem no_embedding (hn : 2 ≤ n) {μ : ℝ} (hμ : 0 < μ) :
    ¬ ∃ g : V n → V n, ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 (g x) (g y) = μ * delta m ξ x y := by
  rintro ⟨g, h⟩
  rcases hξ.2.2.lt_or_eq with h1 | h1
  · exact no_embedding_time hm hξ hn ⟨by rw [hξ.1]; exact one_pos, h1⟩ hμ g h
  · exact no_embedding_null hm hξ hn h1 hμ g h

/-- The form that contradicts Proposition 6. -/
theorem no_isometry (hn : 2 ≤ n) {μ : ℝ} (hμ : 0 < μ) :
    ¬ ∃ f : V n → V n, BijOn f (diamond n) (diamond n) ∧
      ∀ x ∈ diamond n, ∀ y ∈ diamond n, d0 x y = μ * delta m ξ (f x) (f y) := by
  classical
  rintro ⟨f, hf, h⟩
  have h1 : ∀ z, ∃ x, z ∈ diamond n → x ∈ diamond n ∧ f x = z := fun z => by
    by_cases hz : z ∈ diamond n
    · obtain ⟨x, hx, hxz⟩ := hf.surjOn hz; exact ⟨x, fun _ => ⟨hx, hxz⟩⟩
    · exact ⟨0, fun h => absurd h hz⟩
  choose g hg using h1
  refine no_embedding hm hξ hn hμ ⟨g, fun x hx y hy => ?_⟩
  rw [h _ (hg x hx).1 _ (hg y hy).1, (hg x hx).2, (hg y hy).2]

end

end Flrw
