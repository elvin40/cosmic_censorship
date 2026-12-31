import Rigidity.Minkowski

/-! # The constants of the diamond volume comparison (Sections 46.3 and 46.4) -/

open Set Filter Topology intervalIntegral

namespace Rigidity

/-- A curvature-type tensor on Minkowski space: multilinear, antisymmetric in each pair. -/
structure IsCurvLike {n : ℕ} (R : V n →ₗ[ℝ] V n →ₗ[ℝ] V n →ₗ[ℝ] V n →ₗ[ℝ] ℝ) : Prop where
  anti₁ : ∀ a b c d, R a b c d = -R b a c d
  anti₂ : ∀ a b c d, R a b c d = -R a b d c

set_option maxSynthPendingDepth 6 in
/-- **Second chord of (46.4).** With `x = t e₀ + r n`, `W = e₀ - x`, and any point `z = x + u W` of
the chord from `x` to `e₀`, one has `R(W,z,W,z) = r² R(e₀,n,e₀,n)`. -/
theorem second_chord {k : ℕ} {R : V k →ₗ[ℝ] V k →ₗ[ℝ] V k →ₗ[ℝ] V k →ₗ[ℝ] ℝ} (h : IsCurvLike R)
    (e n : V k) (t r u : ℝ) :
    let x := t • e + r • n
    let W := e - x
    let z := x + u • W
    R W z W z = r ^ 2 * R e n e n := by
  have z1 : ∀ a c d, R a a c d = 0 := fun a c d => by linarith [h.anti₁ a a c d]
  have z2 : ∀ a b c, R a b c c = 0 := fun a b c => by linarith [h.anti₂ a b c c]
  simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
    LinearMap.smul_apply, smul_eq_mul, z1, z2, h.anti₁ n e, h.anti₂ _ _ n e]
  ring

theorem int_split {f g : ℝ → ℝ} (hf : Continuous f) (hg : Continuous g) :
    ∫ t in (0 : ℝ)..1, f t * g (min t (1 - t)) =
      (∫ t in (0 : ℝ)..(1 / 2), f t * g t) + ∫ t in (1 / 2 : ℝ)..1, f t * g (1 - t) := by
  have hc : Continuous fun t : ℝ => f t * g (min t (1 - t)) := by fun_prop
  rw [← integral_add_adjacent_intervals (hc.intervalIntegrable 0 (1 / 2))
    (hc.intervalIntegrable (1 / 2) 1)]
  congr 1 <;> refine integral_congr fun t ht => ?_
  · rw [uIcc_of_le (by norm_num)] at ht
    simp only [min_eq_left (show t ≤ 1 - t by linarith [ht.2])]
  · rw [uIcc_of_le (by norm_num)] at ht
    simp only [min_eq_right (show 1 - t ≤ t by linarith [ht.1])]

/-- The flat diamond has volume `π/24`: the integral of the volumes of balls of radius
`min(t, 1-t)`. -/
theorem flat_volume : ∫ t in (0 : ℝ)..1, 4 * Real.pi / 3 * (min t (1 - t)) ^ 3 = Real.pi / 24 := by
  rw [int_split (f := fun _ => 4 * Real.pi / 3) (g := fun r => r ^ 3) (by fun_prop) (by fun_prop)]
  rw [integral_const_mul, integral_const_mul, integral_comp_sub_left (fun t : ℝ => t ^ 3) 1]
  norm_num [integral_pow]
  ring

/-- The mean of `t²` over the flat diamond is `4/15`. -/
theorem mean_t_sq : (∫ t in (0 : ℝ)..1, t ^ 2 * (min t (1 - t)) ^ 3) =
    4 / 15 * ∫ t in (0 : ℝ)..1, 1 * (min t (1 - t)) ^ 3 := by
  rw [int_split (f := fun t => t ^ 2) (g := fun r => r ^ 3) (by fun_prop) (by fun_prop),
    int_split (f := fun _ => 1) (g := fun r => r ^ 3) (by fun_prop) (by fun_prop)]
  have e : ∀ t : ℝ, t ^ 2 * (1 - t) ^ 3 = (fun u : ℝ => (1 - u) ^ 2 * u ^ 3) (1 - t) := by
    intro t; ring
  have e' : ∀ u : ℝ, (1 - u) ^ 2 * u ^ 3 = u ^ 3 - 2 * u ^ 4 + u ^ 5 := by intro u; ring
  simp only [e, one_mul]
  rw [integral_comp_sub_left (fun u : ℝ => (1 - u) ^ 2 * u ^ 3) 1,
    integral_comp_sub_left (fun t : ℝ => t ^ 3) 1]
  simp only [e', ← pow_add]
  have hi : ∀ {f : ℝ → ℝ} (_ : Continuous f) (a b : ℝ),
      IntervalIntegrable f MeasureTheory.volume a b := fun hf a b => hf.intervalIntegrable a b
  rw [integral_add (hi (by fun_prop) _ _) (hi (by fun_prop) _ _),
    integral_sub (hi (by fun_prop) _ _) (hi (by fun_prop) _ _),
    integral_const_mul]
  norm_num [integral_pow]

/-- The mean of the square of one spatial coordinate is `1/30`: the mean over a ball of radius `r`
in `ℝ³` is `r²/5`. -/
theorem mean_x_sq : (∫ t in (0 : ℝ)..1, 1 / 5 * (min t (1 - t)) ^ 5) =
    1 / 30 * ∫ t in (0 : ℝ)..1, 1 * (min t (1 - t)) ^ 3 := by
  rw [int_split (f := fun _ => 1 / 5) (g := fun r => r ^ 5) (by fun_prop) (by fun_prop),
    int_split (f := fun _ => 1) (g := fun r => r ^ 3) (by fun_prop) (by fun_prop)]
  simp only [one_mul]
  rw [integral_const_mul, integral_const_mul, integral_comp_sub_left (fun t : ℝ => t ^ 5) 1,
    integral_comp_sub_left (fun t : ℝ => t ^ 3) 1]
  norm_num [integral_pow]

/-- The volume coefficient: boundary change `P₀₀/12` minus one sixth of the mean of `P(x,x)`, where
`S = -P₀₀ + P₁₁ + P₂₂ + P₃₃`. -/
theorem volume_coefficient (P00 P11 P22 P33 S : ℝ) (hS : S = -P00 + P11 + P22 + P33) :
    P00 / 12 - 1 / 6 * (4 / 15 * P00 + 1 / 30 * (P11 + P22 + P33)) = (6 * P00 - S) / 180 := by
  rw [hS]; ring

/-- **The fixed excess.** If the volume ratio is `1 + Q/180 + err` with `Q ≥ c δ²`, `|err| ≤ C δ³`,
and `δ ≤ c/(360 C)`, then it is at least `1 + c δ²/360`. -/
theorem excess {c C δ Q err v : ℝ} (hC : 0 < C) (hv : v = 1 + Q / 180 + err)
    (hQ : c * δ ^ 2 ≤ Q) (he : |err| ≤ C * δ ^ 3) (hδ : δ ≤ c / (360 * C)) :
    1 + c * δ ^ 2 / 360 ≤ v := by
  have h1 : δ * (360 * C) ≤ c := (le_div_iff₀ (by positivity)).1 hδ
  have h2 := mul_le_mul_of_nonneg_right h1 (sq_nonneg δ)
  have h3 := (abs_le.1 he).1
  rw [hv]; linarith

/-- **The volume contradiction (46.4).** Volumes `vol j` of regions between points at physical
separation `L j` cannot be at least `(1+κ) V₀ L⁴` with a fixed `κ > 0` and at the same time at most
`(1+ε j) V₀ (d j)⁴` with `(1 - ε' j) d j ≤ L j` and `ε, ε' → 0`. -/
theorem volume_contradiction {vol L d ε ε' : ℕ → ℝ} {V₀ κ : ℝ} (hV : 0 < V₀) (hκ : 0 < κ)
    (hd : ∀ j, 0 < d j) (hε : Tendsto ε atTop (𝓝 0))
    (hε' : Tendsto ε' atTop (𝓝 0)) (hlow : ∀ᶠ j in atTop, (1 + κ) * (V₀ * L j ^ 4) ≤ vol j)
    (hup : ∀ᶠ j in atTop, vol j ≤ (1 + ε j) * (V₀ * d j ^ 4))
    (hsep : ∀ᶠ j in atTop, (1 - ε' j) * d j ≤ L j) : False := by
  have h1 : Tendsto (fun j => (1 + κ) * (1 - ε' j) ^ 4 - (1 + ε j)) atTop (𝓝 κ) := by
    have := (((tendsto_const_nhds (x := (1 : ℝ))).sub hε').pow 4).const_mul (1 + κ) |>.sub
      ((tendsto_const_nhds (x := (1 : ℝ))).add hε)
    simpa using this
  have h2 : ∀ᶠ j in atTop, ε' j < 1 := hε'.eventually (gt_mem_nhds one_pos)
  obtain ⟨j, a1, a2, a3, a4, a5⟩ :=
    ((h1.eventually (lt_mem_nhds hκ)).and (h2.and (hlow.and (hup.and hsep)))).exists
  have b1 : ((1 - ε' j) * d j) ^ 4 ≤ L j ^ 4 :=
    pow_le_pow_left₀ (mul_nonneg (by linarith) (hd j).le) a5 4
  have b2 := mul_le_mul_of_nonneg_left b1 (by positivity : 0 ≤ (1 + κ) * V₀)
  have b3 : 0 < ((1 + κ) * (1 - ε' j) ^ 4 - (1 + ε j)) * (V₀ * d j ^ 4) :=
    mul_pos a1 (mul_pos hV (pow_pos (hd j) 4))
  nlinarith

end Rigidity
