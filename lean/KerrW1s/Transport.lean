import KerrW1s.Curvature

/-!
# Step 6 of VERIFY.md Section 3.4: frame holonomy and chart transport

`edge_conjugation`: on one edge, let `N` be the frame matrix (`N' = N Ae - Ge N`), `F` the
frame transport (`F' = -Ae F`, `F(0) = 1`) and `L` the chart transport (`L' = -Ge L`). Then
`L(u) C = N(u) F(u) W` for all `u`, if this holds at `u = 0`. This is the identity
"chart transport = frame matrix × frame transport", which gives `H = M(0)⁻¹ P M(0)` for a
closed loop. All equations are in integral form with continuous coefficients.
-/

namespace KerrW1s

open MeasureTheory Set Filter Topology

variable {𝔸 : Type*} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] [CompleteSpace 𝔸]

/-- The projection of `ℝ` onto `[0,1]`. -/
noncomputable def clamp01 (t : ℝ) : ℝ := max 0 (min 1 t)

theorem clamp01_mem (t : ℝ) : clamp01 t ∈ Icc (0:ℝ) 1 :=
  ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩

theorem clamp01_of_mem {t : ℝ} (ht : t ∈ Icc (0:ℝ) 1) : clamp01 t = t := by
  unfold clamp01; rw [min_eq_right ht.2, max_eq_right ht.1]

theorem continuous_clamp01 : Continuous clamp01 := by unfold clamp01; fun_prop

/-- A continuous solution of `X u = X0 + ∫_0^u φ` on `[0,1]` with continuous `φ` has the right
derivative `φ u` at every `u ∈ [0,1)`. -/
theorem hasDerivWithinAt_of_integral_eq {X φ : ℝ → 𝔸} {X0 : 𝔸}
    (hφ : ContinuousOn φ (Icc 0 1))
    (hX : ∀ u ∈ Icc (0:ℝ) 1, X u = X0 + ∫ s in (0:ℝ)..u, φ s) :
    ∀ u ∈ Ico (0:ℝ) 1, HasDerivWithinAt X (φ u) (Ici u) u := by
  intro u hu
  set ψ : ℝ → 𝔸 := fun t => φ (clamp01 t) with hψ
  have hψc : Continuous ψ := hφ.comp_continuous continuous_clamp01 clamp01_mem
  have hψe : ∀ t ∈ Icc (0:ℝ) 1, ψ t = φ t := fun t ht => by
    simp only [hψ]; rw [clamp01_of_mem ht]
  have hY : HasDerivAt (fun t => X0 + ∫ s in (0:ℝ)..t, ψ s) (ψ u) u :=
    (intervalIntegral.integral_hasDerivAt_right (hψc.intervalIntegrable _ _)
      hψc.aestronglyMeasurable.stronglyMeasurableAtFilter hψc.continuousAt).const_add X0
  have hXY : ∀ t ∈ Icc (0:ℝ) 1, X t = X0 + ∫ s in (0:ℝ)..t, ψ s := by
    intro t ht
    rw [hX t ht]
    congr 1
    refine intervalIntegral.integral_congr fun s hs => ?_
    rw [uIcc_of_le ht.1] at hs
    exact (hψe s ⟨hs.1, hs.2.trans ht.2⟩).symm
  have huI : u ∈ Icc (0:ℝ) 1 := ⟨hu.1, hu.2.le⟩
  rw [← hψe u huI]
  refine hY.hasDerivWithinAt.congr_of_eventuallyEq ?_ (hXY u huI)
  filter_upwards [Icc_mem_nhdsGE hu.2] with t ht
  exact hXY t ⟨hu.1.trans ht.1, ht.2⟩

/-- **Conjugation of the transport along one edge.** See the header of this file. -/
theorem edge_conjugation {N F L Ae Ge : ℝ → 𝔸} {C W : 𝔸}
    (hAe : ContinuousOn Ae (Icc 0 1)) (hGe : ContinuousOn Ge (Icc 0 1))
    (hN : ContinuousOn N (Icc 0 1))
    (hNeq : ∀ u ∈ Icc (0:ℝ) 1, N u = N 0 + ∫ s in (0:ℝ)..u, (N s * Ae s - Ge s * N s))
    (hF : ContinuousOn F (Icc 0 1))
    (hFeq : ∀ u ∈ Icc (0:ℝ) 1, F u = 1 - ∫ s in (0:ℝ)..u, Ae s * F s)
    (hL : ContinuousOn L (Icc 0 1))
    (hLeq : ∀ u ∈ Icc (0:ℝ) 1, L u = L 0 - ∫ s in (0:ℝ)..u, Ge s * L s)
    (h0 : L 0 * C = N 0 * W) :
    ∀ u ∈ Icc (0:ℝ) 1, L u * C = N u * F u * W := by
  have I0 : (0:ℝ) ∈ Icc (0:ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have hF0 : F 0 = 1 := by rw [hFeq 0 I0]; simp
  have cN : ContinuousOn (fun s => N s * Ae s - Ge s * N s) (Icc 0 1) :=
    (hN.mul hAe).sub (hGe.mul hN)
  have cF : ContinuousOn (fun s => -(Ae s * F s)) (Icc 0 1) := (hAe.mul hF).neg
  have cL : ContinuousOn (fun s => -(Ge s * L s)) (Icc 0 1) := (hGe.mul hL).neg
  have hN' := hasDerivWithinAt_of_integral_eq (X := N) cN hNeq
  have hF' := hasDerivWithinAt_of_integral_eq (X := F) (X0 := (1:𝔸)) cF (by
    intro u hu
    rw [hFeq u hu, sub_eq_add_neg, intervalIntegral.integral_neg])
  have hL' := hasDerivWithinAt_of_integral_eq (X := L) (X0 := L 0) cL (by
    intro u hu
    rw [hLeq u hu, sub_eq_add_neg, intervalIntegral.integral_neg])
  -- the clamped coefficient and the vector field
  obtain ⟨Cb, hCb⟩ := isCompact_Icc.exists_bound_of_continuousOn hGe
  set v : ℝ → 𝔸 → 𝔸 := fun t X => -(Ge (clamp01 t) * X) with hv
  have hvL : ∀ t, LipschitzWith (Real.toNNReal Cb) (v t) := by
    intro t
    refine LipschitzWith.of_dist_le_mul fun X Y => ?_
    simp only [hv, dist_eq_norm]
    have e : -(Ge (clamp01 t) * X) - -(Ge (clamp01 t) * Y) = -(Ge (clamp01 t) * (X - Y)) := by
      rw [mul_sub]; abel
    rw [e, norm_neg]
    refine (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right ?_ (norm_nonneg _))
    exact (hCb _ (clamp01_mem t)).trans (Real.le_coe_toNNReal Cb)
  have hLd : ∀ t ∈ Ico (0:ℝ) 1,
      HasDerivWithinAt (fun u => L u * C) (v t (L t * C)) (Ici t) t := by
    intro t ht
    have h := (hL' t ht).mul_const C
    refine h.congr_deriv ?_
    simp only [hv]
    rw [clamp01_of_mem ⟨ht.1, ht.2.le⟩, neg_mul, mul_assoc]
  have hRd : ∀ t ∈ Ico (0:ℝ) 1,
      HasDerivWithinAt (fun u => N u * F u * W) (v t (N t * F t * W)) (Ici t) t := by
    intro t ht
    have h := ((hN' t ht).mul (hF' t ht)).mul_const W
    refine h.congr_deriv ?_
    simp only [hv]
    rw [clamp01_of_mem ⟨ht.1, ht.2.le⟩]
    noncomm_ring
  have hLc : ContinuousOn (fun u => L u * C) (Icc 0 1) := hL.mul continuousOn_const
  have hRc : ContinuousOn (fun u => N u * F u * W) (Icc 0 1) :=
    (hN.mul hF).mul continuousOn_const
  have h00 : (fun u => L u * C) 0 = (fun u => N u * F u * W) 0 := by
    show L 0 * C = N 0 * F 0 * W
    rw [h0, hF0, mul_one]
  exact ODE_solution_unique hvL hLc hLd hRc hRd h00

/-- **Holonomy conjugation for a closed loop of four edges (VERIFY.md 3.4, Step 6).**

The loop parameter is `t ∈ [0,4]`; edge `e` is `[e, e+1]`. On edge `e`, `Ae e` is the frame
connection coefficient and `Ge e` the chart Christoffel coefficient (both continuous on
`[0,1]`). `M` is the frame matrix (`M' = M A - G M`), `P` the chart transport (`P' = -G P`,
`P(0) = 1`), `Fr e` the frame transport along edge `e`. If the loop closes (`M(4) = M(0)`),
then `P(4) M(0) = M(0) (Fr₃(1) Fr₂(1) Fr₁(1) Fr₀(1))`: the frame holonomy is
`M(0)⁻¹ P(4) M(0)`. -/
theorem loop_conjugation [NormOneClass 𝔸] {M P : ℝ → 𝔸} {Fr Ae Ge : Fin 4 → ℝ → 𝔸} {M0 : 𝔸}
    (hAe : ∀ e, ContinuousOn (Ae e) (Icc 0 1)) (hGe : ∀ e, ContinuousOn (Ge e) (Icc 0 1))
    (hMc : ContinuousOn M (Icc 0 4)) (hPc : ContinuousOn P (Icc 0 4))
    (hM : ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1, M (((e : ℕ) : ℝ) + u) = M ((e : ℕ) : ℝ)
      + ∫ s in (0:ℝ)..u, (M (((e : ℕ) : ℝ) + s) * Ae e s - Ge e s * M (((e : ℕ) : ℝ) + s)))
    (hP : ∀ e : Fin 4, ∀ u ∈ Icc (0:ℝ) 1, P (((e : ℕ) : ℝ) + u) = P ((e : ℕ) : ℝ)
      - ∫ s in (0:ℝ)..u, Ge e s * P (((e : ℕ) : ℝ) + s))
    (hFr : ∀ e, IsTransport (Ae e) (Fr e))
    (hM0 : M 0 = M0) (hM4 : M 4 = M0) (hP0 : P 0 = 1) :
    P 4 * M0 = M0 * (Fr 3 1 * Fr 2 1 * Fr 1 1 * Fr 0 1) := by
  have I1 : (1:ℝ) ∈ Icc (0:ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  have step : ∀ (e : Fin 4) (t0 t1 : ℝ), t0 = ((e : ℕ) : ℝ) → t1 = ((e : ℕ) : ℝ) + 1 →
      ∀ W : 𝔸, P t0 * M0 = M t0 * W → P t1 * M0 = M t1 * Fr e 1 * W := by
    intro e t0 t1 h0 h1 W h
    subst h0; subst h1
    have he : ((e : ℕ) : ℝ) ≤ 3 := by exact_mod_cast Nat.lt_succ_iff.mp e.2
    have he0 : (0:ℝ) ≤ ((e : ℕ) : ℝ) := by positivity
    have hshift : ContinuousOn (fun u : ℝ => ((e : ℕ) : ℝ) + u) (Icc 0 1) :=
      (by fun_prop : Continuous fun u : ℝ => ((e : ℕ) : ℝ) + u).continuousOn
    have hmaps : MapsTo (fun u : ℝ => ((e : ℕ) : ℝ) + u) (Icc 0 1) (Icc 0 4) :=
      fun u hu => ⟨by linarith [hu.1], by linarith [hu.2]⟩
    refine edge_conjugation (N := fun u => M (((e : ℕ) : ℝ) + u)) (F := Fr e)
      (L := fun u => P (((e : ℕ) : ℝ) + u)) (hAe e) (hGe e) (hMc.comp hshift hmaps) ?_
      (hFr e).1 (hFr e).2 (hPc.comp hshift hmaps) ?_ ?_ 1 I1
    · intro u hu
      simp only [add_zero]
      exact hM e u hu
    · intro u hu
      simp only [add_zero]
      exact hP e u hu
    · simp only [add_zero]
      exact h
  have s0 := step 0 0 1 (by simp) (by simp) 1 (by rw [hP0, hM0]; simp)
  have s1 := step 1 1 2 (by simp) (by norm_num) (Fr 0 1 * 1) (by rw [s0, mul_assoc])
  have s2 := step 2 2 3 (by simp) (by norm_num) (Fr 1 1 * (Fr 0 1 * 1))
    (by rw [s1, mul_assoc])
  have s3 := step 3 3 4 (by simp) (by norm_num) (Fr 2 1 * (Fr 1 1 * (Fr 0 1 * 1)))
    (by rw [s2, mul_assoc])
  rw [s3, hM4]
  simp only [mul_one, mul_assoc]

end KerrW1s
