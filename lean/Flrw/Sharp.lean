import Flrw.Conformal

/-! # Explicit values of the separation `δ_ξ`

* `ξ` timelike: `δ_ξ` along the lines of direction `ξ` (the comoving observers).
* `ξ` null: `δ_ξ(x,y)² = (S(ω y) - S(ω x))/(ω y - ω x) · (-m₀(y-x,y-x))`, `S(w) = w^{2m+1}/(2m+1)`,
  for all `x ≪ y` in the diamond. This is the plane wave case `b = 1`.

Both follow from a calibration (an upper bound for the length of every curve) and one explicit
curve. No geodesic equation is used. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw

variable {n : ℕ}

/-- If the weighted norm of the velocity equals `dF`, the length is the difference of `F`. -/
theorem TL.length_eq {g : Met n} {U : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL g U γ x y)
    {Ω F : V n → ℝ} (hF : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 F (γ t))
    (he : ∀ t ∈ Icc (0 : ℝ) 1, Ω (γ t) * √(-g (γ t) (deriv γ t) (deriv γ t)) =
      fderiv ℝ F (γ t) (deriv γ t)) : length g Ω γ = F y - F x := by
  obtain ⟨_, h1⟩ := h.ftc hF le_rfl zero_le_one le_rfl
  rw [h.src, h.tgt] at h1
  rw [← h1, length]
  refine intervalIntegral.integral_congr fun t ht => he t ?_
  rwa [uIcc_of_le zero_le_one] at ht

theorem hasFDerivAt_pow (u : V n) {q : ℝ} {z : V n} (hz : 0 < lin u z) :
    HasFDerivAt (fun z => lin u z ^ q) ((q * lin u z ^ (q - 1)) • lin u) z :=
  (lin u).hasFDerivAt.rpow_const (Or.inl hz.ne')

theorem contDiffAt_pow (u : V n) {q : ℝ} {z : V n} (hz : 0 < lin u z) :
    ContDiffAt ℝ 1 (fun z => lin u z ^ q) z :=
  (lin u).contDiff.contDiffAt.rpow_const_of_ne hz.ne'

section
variable {m : ℝ} (hm : 0 ≤ m) {ξ : V n} (hξ : ξ ∈ Xi n)
include hm hξ

omit hm in
theorem TL.lin_pos {U : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL flat U γ x y)
    (hx : 0 < lin ξ x) {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : 0 < lin ξ (γ t) := by
  have := lin_nonneg hξ.2 (h.after ht)
  rw [map_sub] at this; linarith

/-- **Timelike `ξ`, upper bound** (all pairs). -/
theorem delta_le_time (hf : Fut ξ) {x y : V n} (hx : 0 < lin ξ x) (hxy : lin ξ x ≤ lin ξ y) :
    delta m ξ x y ≤ (lin ξ y ^ (m + 1) - lin ξ x ^ (m + 1)) / ((m + 1) * len ξ) := by
  have hl := hf.len_pos
  have hq : 0 < m + 1 := by linarith
  refine sep_le (div_nonneg (sub_nonneg.2 (Real.rpow_le_rpow hx.le hxy hq.le)) (by positivity)) ?_
  intro γ hγ
  have := hγ.length_le (Ω := wt m ξ) (F := fun z => ((m + 1) * len ξ)⁻¹ * lin ξ z ^ (m + 1))
    (fun t ht => contDiffAt_const.mul (contDiffAt_pow ξ (hγ.lin_pos hξ hx ht)))
    (fun _ _ => wt_nonneg _ _ _) (fun t ht v hv => by
      have hp := hγ.lin_pos hξ hx ht
      rw [((hasFDerivAt_pow ξ (q := m + 1) hp).const_mul _).fderiv, wt_of_pos hp.le]
      have h1 := len_mul_le (futAt_flat.1 hv).cfut hξ.2
      rw [← lin_apply] at h1
      have h2 : √(-flat (γ t) v v) = len v := rfl
      have h3 := Real.rpow_nonneg hp.le m
      rw [h2]
      simp only [_root_.smul_apply, smul_eq_mul, add_sub_cancel_right]
      have h4 : len v ≤ lin ξ v / len ξ := (le_div_iff₀ hl).2 h1
      calc lin ξ (γ t) ^ m * len v ≤ lin ξ (γ t) ^ m * (lin ξ v / len ξ) :=
            mul_le_mul_of_nonneg_left h4 h3
        _ = _ := by field_simp)
  refine this.trans (le_of_eq ?_)
  rw [div_eq_inv_mul]; ring

/-- **Timelike `ξ`, value along a comoving line.** -/
theorem delta_time (hf : Fut ξ) {x : V n} (hx : x ∈ cdia n) (h0 : 0 < lin ξ x) {s : ℝ} (hs : 0 < s)
    (hy : x + s • ξ ∈ cdia n) : delta m ξ x (x + s • ξ) =
      (lin ξ (x + s • ξ) ^ (m + 1) - lin ξ x ^ (m + 1)) / ((m + 1) * len ξ) := by
  have hl := hf.len_pos
  have hq : 0 < m + 1 := by linarith
  have hll : lin ξ ξ = len ξ ^ 2 := by rw [lin_apply, len_sq hf.2.le]
  have hle : lin ξ x ≤ lin ξ (x + s • ξ) := by
    rw [map_add, map_smul, hll, smul_eq_mul]; nlinarith [mul_pos hs (pow_pos hl 2)]
  refine le_antisymm (delta_le_time hm hξ hf h0 hle) ?_
  have hv : x + s • ξ - x = s • ξ := by abel
  have hseg := TL.seg_flat (x := x) (y := x + s • ξ) (by rw [hv]; exact hf.smul hs)
  refine le_trans (le_of_eq ?_) (length_le_delta hm hξ hx hy hseg)
  rw [hseg.length_eq (F := fun z => ((m + 1) * len ξ)⁻¹ * lin ξ z ^ (m + 1))
    (fun t ht => contDiffAt_const.mul (contDiffAt_pow ξ (hseg.lin_pos hξ h0 ht)))
    (fun t ht => by
      have hp := hseg.lin_pos hξ h0 ht
      rw [((hasFDerivAt_pow ξ (q := m + 1) hp).const_mul _).fderiv, wt_of_pos hp.le, deriv_seg]
      have h2 : ∀ z v : V n, √(-flat z v v) = len v := fun _ _ => rfl
      rw [h2]
      simp only [hv, _root_.smul_apply, smul_eq_mul, add_sub_cancel_right, map_smul,
        hll, len_smul _ hs.le]
      field_simp)]
  rw [div_eq_inv_mul]; ring

/-- **Null `ξ`: the plane wave.** -/
theorem delta_null (hn : η ξ ξ = 0) {x y : V n} (hx : x ∈ cdia n) (hy : y ∈ cdia n)
    (h0 : 0 < lin ξ x) (hxy : Fut (y - x)) :
    delta m ξ x y = √((lin ξ y ^ (2 * m + 1) - lin ξ x ^ (2 * m + 1)) / (2 * m + 1) /
      (lin ξ y - lin ξ x) * -η (y - x) (y - x)) := by
  have hq : 0 < 2 * m + 1 := by linarith
  obtain ⟨D, hD⟩ : ∃ D, y - x = D := ⟨_, rfl⟩
  have hyD : y = x + D := by rw [← hD]; abel
  rw [hD] at hxy ⊢
  obtain ⟨L, hL⟩ : ∃ L, lin ξ D = L := ⟨_, rfl⟩
  have hL0 : 0 < L := hL ▸ Flrw.lin_pos hξ hxy
  have hyL : lin ξ y = lin ξ x + L := by rw [hyD, map_add, hL]
  obtain ⟨S, hS⟩ : ∃ S, (lin ξ y ^ (2 * m + 1) - lin ξ x ^ (2 * m + 1)) / (2 * m + 1) = S := ⟨_, rfl⟩
  have hS0 : 0 < S := by
    rw [← hS]
    exact div_pos (sub_pos.2 (Real.rpow_lt_rpow h0.le (by rw [hyL]; linarith) hq)) hq
  have hyx : lin ξ y - lin ξ x = L := by rw [hyL]; ring
  rw [hS, hyx]
  obtain ⟨E, hE⟩ : ∃ E, -η D D / L = E := ⟨_, rfl⟩
  have hE0 : 0 < E := by rw [← hE]; exact div_pos (by linarith [hxy.2]) hL0
  have hηD : η D D = -(E * L) := by rw [← hE]; field_simp
  have hval : S / L * -η D D = S * E := by rw [hηD]; field_simp
  rw [hval]
  obtain ⟨k, hk⟩ : ∃ k, √(S / E) = k := ⟨_, rfl⟩
  have hk0 : 0 < k := hk ▸ Real.sqrt_pos.2 (div_pos hS0 hE0)
  have hk2 : k ^ 2 * E = S := by rw [← hk, Real.sq_sqrt (div_pos hS0 hE0).le]; field_simp
  have hroot : √(S * E) = k * E := by
    rw [← hk2, show k ^ 2 * E * E = (k * E) ^ 2 by ring, Real.sqrt_sq (by positivity)]
  rw [hroot]
  -- the calibration
  let β : V n →L[ℝ] ℝ := (2 / L) • lin D - (E / L) • lin ξ
  have hβ : ∀ v, β v = -(2 * η v D / L) - E * lin ξ v / L := fun v => by
    simp only [β, _root_.sub_apply, _root_.smul_apply, smul_eq_mul,
      lin_apply D]; ring
  have hβD : β D = E := by rw [hβ, hηD, hL]; field_simp; ring
  have hβξ : β ξ = 2 := by
    have : η ξ D = -L := by rw [← hL, lin_apply, η_symm]; ring
    rw [hβ, this, lin_apply, hn]; field_simp; ring
  have hβle : ∀ v, 0 < lin ξ v → -η v v ≤ lin ξ v * β v := by
    intro v _
    have h1 := nonneg_of_orth (y := v - (lin ξ v / L) • D) hξ.2 (Xi_ne hξ) (by
      have e1 : η v ξ = -lin ξ v := by rw [lin_apply]; ring
      have e2 : η D ξ = -L := by rw [← hL, lin_apply]; ring
      simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, e1, e2]
      field_simp; ring)
    simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, hηD,
      η_symm D v] at h1
    rw [hβ]
    have e : lin ξ v * (-(2 * η v D / L) - E * lin ξ v / L) + η v v =
        η v v - lin ξ v / L * η v D - (lin ξ v / L * (η v D - lin ξ v / L * -(E * L))) := by
      field_simp; ring
    linarith
  let F : V n → ℝ := fun z => (2 * k * (2 * m + 1))⁻¹ * lin ξ z ^ (2 * m + 1) + k / 2 * β z
  have hFs : ∀ z, 0 < lin ξ z → ContDiffAt ℝ 1 F z := fun z hz =>
    (contDiffAt_const.mul (contDiffAt_pow ξ hz)).add (contDiffAt_const.mul β.contDiff.contDiffAt)
  have hFd : ∀ z, 0 < lin ξ z → ∀ v, fderiv ℝ F z v =
      (k⁻¹ * (lin ξ z ^ (2 * m) * lin ξ v) + k * β v) / 2 := by
    intro z hz v
    have := ((hasFDerivAt_pow ξ (q := 2 * m + 1) hz).const_mul (2 * k * (2 * m + 1))⁻¹).add
      (β.hasFDerivAt.const_mul (k / 2) (x := z))
    rw [show fderiv ℝ F z = _ from this.fderiv]
    simp only [_root_.add_apply, _root_.smul_apply, smul_eq_mul,
      add_sub_cancel_right]
    field_simp
  have hFval : F y - F x = k * E := by
    have e : F y - F x = k⁻¹ / 2 * S + k / 2 * E := by
      rw [← hS, ← hβD]
      have : β y = β x + β D := by rw [hyD, map_add]
      simp only [F, this]; field_simp; ring
    rw [e, ← hk2]; field_simp; ring
  have hsq : ∀ {w : ℝ}, 0 < w → (w ^ m) ^ 2 = w ^ (2 * m) := fun {w} hw => by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hw.le]; congr 1; push_cast; ring
  apply le_antisymm
  · refine sep_le (by positivity) fun γ hγ => ?_
    rw [← hFval]
    refine hγ.length_le (fun t ht => hFs _ (hγ.lin_pos hξ h0 ht)) (fun _ _ => wt_nonneg _ _ _)
      fun t ht v hv => ?_
    have hp := hγ.lin_pos hξ h0 ht
    have hv : Fut v := hv
    have hlv := Flrw.lin_pos hξ hv
    rw [hFd _ hp, wt_of_pos hp.le]
    have h1 := hβle v hlv
    have h2 : 0 < β v := (mul_pos_iff_of_pos_left hlv).1 (by linarith [hv.2])
    have h3 : √(-flat (γ t) v v) ^ 2 = -η v v := Real.sq_sqrt (by
      have := hv.2; rw [flat_apply]; linarith)
    have h4 := Real.rpow_pos_of_pos hp (2 * m)
    refine (abs_le_of_sq_le_sq' ?_ (by positivity)).2
    rw [mul_pow, hsq hp, h3]
    have h5 : lin ξ (γ t) ^ (2 * m) * -η v v ≤ lin ξ (γ t) ^ (2 * m) * (lin ξ v * β v) :=
      mul_le_mul_of_nonneg_left h1 h4.le
    refine h5.trans ?_
    have h6 : lin ξ (γ t) ^ (2 * m) * (lin ξ v * β v) =
        (k⁻¹ * (lin ξ (γ t) ^ (2 * m) * lin ξ v)) * (k * β v) := by field_simp
    rw [h6]
    nlinarith [sq_nonneg (k⁻¹ * (lin ξ (γ t) ^ (2 * m) * lin ξ v) - k * β v)]
  · -- the curve that attains the bound
    let w : ℝ → ℝ := fun t => lin ξ x + t * L
    let h : ℝ → ℝ := fun t => ((w t ^ (2 * m + 1) - lin ξ x ^ (2 * m + 1)) / ((2 * m + 1) * k ^ 2) -
      t * E) / 2
    let γ : ℝ → V n := fun t => x + t • D + h t • ξ
    have hw0 : ∀ t ∈ Icc (0 : ℝ) 1, 0 < w t := fun t ht => by
      have := mul_nonneg ht.1 hL0.le; simp only [w]; linarith
    have hw : ∀ t, HasDerivAt w L t := fun t => by
      have := ((hasDerivAt_id t).mul_const L).const_add (lin ξ x)
      exact this.congr_deriv (one_mul L)
    have hh : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivAt h ((w t ^ (2 * m) * L / k ^ 2 - E) / 2) t := by
      intro t ht
      have h1 := (((((hw t).rpow_const (p := 2 * m + 1) (Or.inl (hw0 t ht).ne')).sub_const
        (lin ξ x ^ (2 * m + 1))).div_const ((2 * m + 1) * k ^ 2)).sub
        ((hasDerivAt_id t).mul_const E)).div_const 2
      refine h1.congr_deriv ?_
      rw [add_sub_cancel_right]; field_simp
    have hγd : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivAt γ (D + ((w t ^ (2 * m) * L / k ^ 2 - E) / 2) • ξ) t := by
      intro t ht
      have := (((hasDerivAt_id t).smul_const D).const_add x).add ((hh t ht).smul_const ξ)
      exact this.congr_deriv (by rw [one_smul])
    have hγs : ∀ t ∈ Icc (0 : ℝ) 1, ContDiffAt ℝ 1 γ t := by
      intro t ht
      have e1 : ContDiffAt ℝ 1 w t := by fun_prop
      have e2 : ContDiffAt ℝ 1 h t :=
        ((((e1.rpow_const_of_ne (hw0 t ht).ne').sub contDiffAt_const).div_const _).sub
          (contDiffAt_id.mul contDiffAt_const)).div_const _
      exact (contDiffAt_const.add (contDiffAt_id.smul contDiffAt_const)).add
        (e2.smul contDiffAt_const)
    have hlinγ : ∀ t, lin ξ (γ t) = w t := fun t => by
      have : lin ξ ξ = 0 := by rw [lin_apply, hn, neg_zero]
      simp [γ, w, map_add, hL, this]
    have hvel : ∀ t ∈ Icc (0 : ℝ) 1, lin ξ (deriv γ t) = L ∧
        β (deriv γ t) = w t ^ (2 * m) * L / k ^ 2 ∧
        η (deriv γ t) (deriv γ t) = -(L * (w t ^ (2 * m) * L / k ^ 2)) := by
      intro t ht
      rw [(hγd t ht).deriv]
      have e0 : lin ξ ξ = 0 := by rw [lin_apply, hn, neg_zero]
      have e1 : η D ξ = -L := by rw [← hL, lin_apply]; ring
      refine ⟨by simp [map_add, hL, e0], by rw [map_add, map_smul, hβD, hβξ, smul_eq_mul]; ring, ?_⟩
      simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, hn, e1,
        η_symm ξ D, hηD]
      ring
    have hTL : TL flat univ γ (γ 0) (γ 1) := by
      refine TL.of_smooth hγs (fun _ _ => mem_univ _) fun t ht => ?_
      obtain ⟨a1, _, a3⟩ := hvel t ht
      have a4 := Real.rpow_pos_of_pos (hw0 t ht) (2 * m)
      refine fut_of_neg (u := ξ) (by rw [a3]; exact neg_neg_of_pos (by positivity)) hξ.2 ?_
      have := lin_apply ξ (deriv γ t)
      rw [a1] at this; linarith
    have hg0 : γ 0 = x := by simp [γ, h, w]
    have hg1 : γ 1 = y := by
      have e : h 1 = 0 := by
        have e1 : w 1 = lin ξ y := by rw [hyL]; simp [w]
        have e2 : (lin ξ y ^ (2 * m + 1) - lin ξ x ^ (2 * m + 1)) = S * (2 * m + 1) := by
          rw [← hS]; field_simp
        simp only [h, e1, e2, ← hk2]; field_simp; ring
      simp [γ, e, hyD]
    rw [hg0, hg1] at hTL
    refine le_trans (le_of_eq ?_) (length_le_delta hm hξ hx hy hTL)
    rw [← hFval]
    refine (hTL.length_eq (fun t ht => hFs _ (hTL.lin_pos hξ h0 ht)) fun t ht => ?_).symm
    obtain ⟨a1, a2, a3⟩ := hvel t ht
    have hp := hw0 t ht
    have a4 := Real.rpow_pos_of_pos hp (2 * m)
    have a5 := Real.rpow_pos_of_pos hp m
    rw [hFd _ (hlinγ t ▸ hp), hlinγ, a1, a2, wt_of_pos (by rw [hlinγ]; exact hp.le), hlinγ,
      flat_apply, a3, neg_neg, ← hsq hp]
    have : L * ((w t ^ m) ^ 2 * L / k ^ 2) = (w t ^ m * L / k) ^ 2 := by ring
    rw [this, Real.sqrt_sq (by positivity)]
    field_simp; ring

end

end Flrw
