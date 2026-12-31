import Flrw.GowdyExpansion
import Flrw.ConformalClass

/-! # Gowdy metrics with two polarizations: algebra

`gowdyNP P Q lam` = `t^{-1/2} e^{-λ/2} (-dt² + dθ²) + t (e^P (dx + Q dy)² + e^{-P} dy²)` on `t > 0`. This is the metric (1) of
H. Ringström, Ann. Math. 170 (2009) 1181, and (15) of Living Rev. Relativity 13 (2010) 2, with `τ = -ln t`.
For `Q = 0` it is `gowdy P lam` (`gowdyNP_zero`).

The `(t,θ)` block is conformally flat, so `|dθ/dt| ≤ 1` on each timelike curve, for all `P, Q, λ`. The speeds in the
directions `x, y` depend on the quadratic form `gam = t^{3/2} e^{λ/2} (e^P (x + Q y)² + e^{-P} y²)` (`futAt_gowdyNP`). -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The quadratic form of the orbits: `e^P (x + Q y)² + e^{-P} y²`. -/
noncomputable def orb (P Q x y : ℝ) : ℝ := Real.exp P * (x + Q * y) ^ 2 + Real.exp (-P) * y ^ 2

/-- The orbit metric in units of the `(t,θ)` block, with `τ = -ln t`: `e^{-3τ/2 + λ/2} (e^P (x + Q y)² + e^{-P} y²)`. -/
noncomputable def gam (P Q l τ x y : ℝ) : ℝ := Real.exp (-(3 / 2) * τ + l / 2) * orb P Q x y

/-- The coordinate `zᵢ` as a linear form. -/
def npr (i : Fin 4) : V 3 →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin 4 => ℝ) i

/-- The Gowdy metric. Coordinates: `z 0 = t`, `z 1 = θ`, `z 2 = x`, `z 3 = y`. -/
noncomputable def gowdyNP (P Q lam : ℝ → ℝ → ℝ) : Met 3 := fun z =>
  -((z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))) ^ 2 • dt2) +
    ((z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))) ^ 2 • (npr 1).smulRight (npr 1) +
      (z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2)) ^ 2 •
        (npr 2 + Q (z 0) (z 1) • npr 3).smulRight (npr 2 + Q (z 0) (z 1) • npr 3) +
      (z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))) ^ 2 • (npr 3).smulRight (npr 3))

/-- **Polarized case**: for `Q = 0` this is the metric `gowdy`. -/
theorem gowdyNP_zero (P lam : ℝ → ℝ → ℝ) : gowdyNP P (fun _ _ => 0) lam = gowdy P lam := by
  funext z
  simp only [gowdyNP, gowdy, dmet, Fin.sum_univ_three, zero_smul, add_zero]
  rfl

theorem gowdyNP_self (P Q lam : ℝ → ℝ → ℝ) (z w : V 3) : gowdyNP P Q lam z w w =
    (z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))) ^ 2 * (-w 0 ^ 2 + w 1 ^ 2) +
      ((z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2)) ^ 2 * (w 2 + Q (z 0) (z 1) * w 3) ^ 2 +
        (z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))) ^ 2 * w 3 ^ 2) := by
  have : gowdyNP P Q lam z w w =
      -((z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))) ^ 2 * (w 0 * w 0)) +
      ((z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4))) ^ 2 * (w 1 * w 1) +
      (z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2)) ^ 2 *
        ((w 2 + Q (z 0) (z 1) * w 3) * (w 2 + Q (z 0) (z 1) * w 3)) +
      (z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))) ^ 2 * (w 3 * w 3)) := rfl
  rw [this]; ring

/-- `N²`, with `N` the lapse: `N² = e^{(τ-λ)/2}`. -/
theorem lapse_sq {t l : ℝ} (ht : 0 < t) :
    (t ^ (-(1 / 4) : ℝ) * Real.exp (-(l / 4))) ^ 2 = Real.exp ((-Real.log t - l) / 2) := by
  rw [Real.rpow_def_of_pos ht, ← Real.exp_add, ← Real.exp_natCast_mul]; congr 1; push_cast; ring

/-- The metric is `N² (-dt² + dθ² + gam)`. -/
theorem gowdyNP_eq (P Q lam : ℝ → ℝ → ℝ) {z : V 3} (h0 : 0 < z 0) (w : V 3) : gowdyNP P Q lam z w w =
    Real.exp ((-Real.log (z 0) - lam (z 0) (z 1)) / 2) * (-w 0 ^ 2 + w 1 ^ 2 +
      gam (P (z 0) (z 1)) (Q (z 0) (z 1)) (lam (z 0) (z 1)) (-Real.log (z 0)) (w 2) (w 3)) := by
  have e : ∀ s : ℝ, (z 0 ^ (1 / 2 : ℝ) * Real.exp s) ^ 2 = Real.exp ((-Real.log (z 0) - lam (z 0) (z 1)) / 2) *
      (Real.exp (-(3 / 2) * -Real.log (z 0) + lam (z 0) (z 1) / 2) * Real.exp (2 * s)) := fun s => by
    rw [Real.rpow_def_of_pos h0, ← Real.exp_add, ← Real.exp_natCast_mul, ← Real.exp_add, ← Real.exp_add]
    congr 1; push_cast; ring
  rw [gowdyNP_self, lapse_sq h0, e, e, gam, orb, show 2 * (P (z 0) (z 1) / 2) = P (z 0) (z 1) by ring,
    show 2 * -(P (z 0) (z 1) / 2) = -P (z 0) (z 1) by ring]
  ring

/-- **The light cones**: `θ'² + gam(x',y') < 1`, `' = d/dt`. -/
theorem futAt_gowdyNP {P Q lam : ℝ → ℝ → ℝ} {z v : V 3} (h0 : 0 < z 0) : FutAt (gowdyNP P Q lam) z v ↔
    0 < v 0 ∧ v 1 ^ 2 + gam (P (z 0) (z 1)) (Q (z 0) (z 1)) (lam (z 0) (z 1)) (-Real.log (z 0)) (v 2) (v 3) < v 0 ^ 2 := by
  rw [FutAt, gowdyNP_eq P Q lam h0]
  refine and_congr_right fun _ => ⟨fun h => ?_, fun h => mul_neg_of_pos_of_neg (Real.exp_pos _) (by linarith)⟩
  have := neg_of_mul_neg_right h (Real.exp_pos _).le
  linarith

/-! ## The quadratic form -/

theorem orb_nonneg (P Q x y : ℝ) : 0 ≤ orb P Q x y := by unfold orb; positivity

theorem gam_nonneg (P Q l τ x y : ℝ) : 0 ≤ gam P Q l τ x y := mul_nonneg (Real.exp_pos _).le (orb_nonneg _ _ _ _)

theorem gam_hom (P Q l τ c x y : ℝ) : gam P Q l τ (c * x) (c * y) = c ^ 2 * gam P Q l τ x y := by
  unfold gam orb; ring

/-- The orbit form has determinant `1`: a lower bound by its trace. -/
theorem orb_lower (P Q x y : ℝ) : x ^ 2 + y ^ 2 ≤ (Real.exp P + Real.exp (-P) + Real.exp P * Q ^ 2) * orb P Q x y := by
  have h1 : Real.exp P * Real.exp (-P) = 1 := by rw [← Real.exp_add]; simp
  have hE := Real.exp_pos P
  have hF := Real.exp_pos (-P)
  unfold orb
  set E := Real.exp P
  set F := Real.exp (-P)
  have e : (E + F + E * Q ^ 2) * (E * (x + Q * y) ^ 2 + F * y ^ 2) - (x ^ 2 + y ^ 2) =
      (E * (x + Q * y)) ^ 2 + (E * Q * (x + Q * y) + F * y) ^ 2 + (E * F - 1) * ((x + Q * y) ^ 2 + (1 + Q ^ 2) * y ^ 2 -
        2 * Q * y * (x + Q * y)) := by ring
  rw [h1, sub_self, zero_mul, add_zero] at e
  nlinarith [sq_nonneg (E * (x + Q * y)), sq_nonneg (E * Q * (x + Q * y) + F * y)]

/-- **Change of the orbit form**, in each variable: the rate is at most the length of the derivative in the hyperbolic plane. -/
theorem orb_deriv {P Q : ℝ → ℝ} {P' Q' s σ : ℝ} (hP : HasDerivAt P P' σ) (hQ : HasDerivAt Q Q' σ) (hs : 0 ≤ s)
    (h : P' ^ 2 + (Real.exp (P σ) * Q') ^ 2 ≤ s ^ 2) (x y : ℝ) :
    ∃ D, HasDerivAt (fun σ => orb (P σ) (Q σ) x y) D σ ∧ |D| ≤ s * orb (P σ) (Q σ) x y := by
  have d1 := (hP.exp.mul (((hQ.mul_const y).const_add x).pow 2)).add ((hP.neg.exp).mul_const (y ^ 2))
  refine ⟨_, d1, ?_⟩
  have h1 : Real.exp (P σ) * Real.exp (-P σ) = 1 := by rw [← Real.exp_add]; simp
  refine abs_le_of_sq_le_sq ?_ (mul_nonneg hs (orb_nonneg _ _ _ _))
  have hE := Real.exp_pos (P σ)
  have hF := Real.exp_pos (-P σ)
  simp only [orb, Pi.neg_apply, Pi.pow_apply]
  set E := Real.exp (P σ)
  set F := Real.exp (-P σ)
  set u := x + Q σ * y
  have e1 : (E * P' * u ^ 2 + E * (((2 : ℕ) : ℝ) * u ^ (2 - 1) * (Q' * y)) + F * -P' * y ^ 2) =
      P' * (E * u ^ 2 - F * y ^ 2) + 2 * (E * Q') * (u * y) := by push_cast; ring
  rw [e1]
  have e2 : (P' * (E * u ^ 2 - F * y ^ 2) + 2 * (E * Q') * (u * y)) ^ 2 +
      (P' * (2 * (u * y)) - (E * Q') * (E * u ^ 2 - F * y ^ 2)) ^ 2 =
      (P' ^ 2 + (E * Q') ^ 2) * (E * u ^ 2 + F * y ^ 2) ^ 2 + (P' ^ 2 + (E * Q') ^ 2) * 4 * (u * y) ^ 2 * (1 - E * F) := by ring
  rw [h1, sub_self, mul_zero, add_zero] at e2
  have h2 := mul_le_mul_of_nonneg_right h (sq_nonneg (E * u ^ 2 + F * y ^ 2))
  rw [mul_pow]
  linarith [sq_nonneg (P' * (2 * (u * y)) - (E * Q') * (E * u ^ 2 - F * y ^ 2))]

/-! ## Linear differential inequalities -/

theorem gron {f f' : ℝ → ℝ} {c a b : ℝ} (hab : a ≤ b) (hf : ∀ s ∈ Icc a b, HasDerivAt f (f' s) s)
    (h : ∀ s ∈ Icc a b, c * f s ≤ f' s) : Real.exp (c * (b - a)) * f a ≤ f b := by
  have hd : ∀ s ∈ Icc a b, HasDerivAt (fun s => Real.exp (-c * s) * f s) (Real.exp (-c * s) * (f' s - c * f s)) s := fun s hs => by
    have h1 : HasDerivAt (fun s => Real.exp (-c * s)) (Real.exp (-c * s) * -c) s := by
      simpa using ((hasDerivAt_id s).const_mul (-c)).exp
    exact (h1.mul (hf s hs)).congr_deriv (by ring)
  have hm : MonotoneOn (fun s => Real.exp (-c * s) * f s) (Icc a b) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b) (fun s hs => (hd s hs).continuousAt.continuousWithinAt)
      (fun s hs => (hd s (interior_subset hs)).differentiableAt.differentiableWithinAt) fun s hs => ?_
    have hs := interior_subset hs
    rw [(hd s hs).deriv]
    exact mul_nonneg (Real.exp_pos _).le (sub_nonneg.2 (h s hs))
  have h1 := mul_le_mul_of_nonneg_left (hm (left_mem_Icc.2 hab) (right_mem_Icc.2 hab) hab) (Real.exp_pos (c * b)).le
  simp only [← mul_assoc, ← Real.exp_add] at h1
  rw [show c * b + -c * a = c * (b - a) by ring, show c * b + -c * b = 0 by ring, Real.exp_zero, one_mul] at h1
  exact h1

/-- `|f'| ≤ D f` on the segment between `θ` and `θ'`. -/
theorem gron_abs {f f' : ℝ → ℝ} {D θ θ' : ℝ} (hf : ∀ s ∈ uIcc θ θ', HasDerivAt f (f' s) s)
    (h : ∀ s ∈ uIcc θ θ', |f' s| ≤ D * f s) : f θ' ≤ Real.exp (D * |θ' - θ|) * f θ := by
  rcases le_total θ θ' with h1 | h1
  · rw [uIcc_of_le h1] at hf h
    have := gron (f := fun s => -f s) (f' := fun s => -f' s) (c := D) h1 (fun s hs => (hf s hs).neg) fun s hs => by
      have := (abs_le.1 (h s hs)).2; linarith
    rw [abs_of_nonneg (sub_nonneg.2 h1)]; linarith
  · rw [uIcc_of_ge h1] at hf h
    have := gron (c := -D) h1 hf fun s hs => by have := (abs_le.1 (h s hs)).1; linarith
    rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.2 h1)]
    have h2 := mul_le_mul_of_nonneg_left this (Real.exp_pos (D * (θ - θ'))).le
    rw [← mul_assoc, ← Real.exp_add, show D * (θ - θ') + -D * (θ - θ') = 0 by ring, Real.exp_zero, one_mul] at h2
    exact h2

end Flrw.Gen
