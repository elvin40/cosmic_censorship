import Certificates.TwoField
import Certificates.FourthOrder

/-! # Theorem C: two independent fields, sum over all cones (W4_PROOF.md 5.4, RAYMEAN.md 3.7)

`E₁ g g'` is the part of bidegree (2,2) of the fourth-order functional for the data `(αf, βh)`. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates.TwoField

/-- The bracket of `source`: `source = P/d² · brk`. -/
noncomputable def brk (γ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  S₀ γ d + 2 * a * S₁ γ d - N γ d - 2 * a * J γ d * B γ d / d
    + (d ^ 3 + 3 * a * d ^ 2 + 2 * a ^ 2 * d) * (γ d - J γ d / d) ^ 2

/-- Bidegree (2,2) part of `source`. -/
noncomputable def source₂ (γ δ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  P γ d / d ^ 2 * brk δ a d + P δ d / d ^ 2 * brk γ a d

/-- Check of the definition. -/
theorem source₂_self (γ : ℝ → ℝ) (a d : ℝ) : source₂ γ γ a d = 2 * source γ a d := by
  unfold source₂ source brk; ring

/-- `E₁(f,h)`: the mixed fourth-order functional. -/
noncomputable def E₁ (g g' : ℝ → ℝ) : ℝ :=
  (∫ a in Ioi (1 : ℝ), ∫ d in Ioi (0 : ℝ), source₂ (cone g a) (cone g' a) a d) - K₂ g * K₂ g'

/-- For equal data `E₁ = 2 W₄`. -/
theorem E₁_self (g : ℝ → ℝ) : E₁ g g = 2 * W₄ g := by
  unfold E₁ W₄
  simp only [source₂_self, MeasureTheory.integral_const_mul]; ring

/-- `∫₁^∞ E_f E_h da`. -/
noncomputable def EE₂ (g g' : ℝ → ℝ) : ℝ := ∫ a in Ioi (1 : ℝ), E (cone g a) * E (cone g' a)

variable {γ δ : ℝ → ℝ} {C C' : ℝ}

theorem brk_continuousOn (h : Profile γ C) (a : ℝ) : ContinuousOn (brk γ a) (Ioi 0) := by
  intro d hd
  have hd' : d ≠ 0 := ne_of_gt hd
  have i : ContinuousAt (fun t : ℝ => t) d := continuousAt_id
  have c : ∀ x : ℝ, ContinuousAt (fun _ : ℝ => x) d := fun _ => continuousAt_const
  have g := h.cont.continuousAt (x := d)
  have j := (J_deriv h.cont d).continuousAt
  have b := (B_deriv h.cont d).continuousAt
  have n := (N_deriv h.cont d).continuousAt
  have s0 := (S₀_deriv h.cont d).continuousAt
  have s1 := (S₁_deriv h.cont d).continuousAt
  exact ((((s0.fun_add ((c (2 * a)).fun_mul s1)).fun_sub n).fun_sub
      ((((c (2 * a)).fun_mul j).fun_mul b).div₀ i hd')).fun_add
      ((((i.fun_pow 3).fun_add ((c (3 * a)).fun_mul (i.fun_pow 2))).fun_add
        ((c (2 * a ^ 2)).fun_mul i)).fun_mul ((g.fun_sub (j.div₀ i hd')).fun_pow 2))).continuousWithinAt

noncomputable def brkNear (a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 0 ^ 2 * x 6 + 2 * a * x 0 * x 7 - x 0 ^ 2 * x 5 - 2 * a * x 0 * x 1 * x 2
    + (x 0 ^ 2 + 3 * a * x 0 + 2 * a ^ 2) * (x 4 - x 1) ^ 2

noncomputable def brkFar (a : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  x 0 * (x 6 + 2 * a * x 7) + x 5 - 2 * a * x 0 * x 1 * x 2
    + x 4 ^ 2 * x 0 ^ 3 - 2 * x 4 * x 1 * x 0
    + (3 * a * x 0 + 2 * a ^ 2 * x 0 ^ 3) * (x 4 * x 0 ^ 2 - x 1) ^ 2

/-- `|brk| ≤ k d` near `0` and `|brk| ≤ k' d^{1/2}` for large `d`. -/
theorem brk_bounds (h : Profile γ C) (a : ℝ) : ∃ k k', 0 ≤ k ∧ 0 ≤ k' ∧
    (∀ d, 0 < d → d ≤ 1 → |brk γ a d / d| ≤ k) ∧
    ∀ d, 1 ≤ d → |brk γ a d / d ^ 2| ≤ k' * d ^ (-(3 / 2) : ℝ) := by
  have hC := h.C_nonneg
  have hC2 := sq_nonneg C
  obtain ⟨k, k0, hk⟩ := box_bound (Ψ := brkNear a) (by unfold brkNear; fun_prop) (1 + C + C ^ 2)
  obtain ⟨k', k0', hk'⟩ := box_bound (Ψ := brkFar a) (by unfold brkFar; fun_prop) (1 + C + 8 * C ^ 2)
  refine ⟨k, k', k0, k0', ?_, ?_⟩
  · intro d hd hd1
    have hn := hd.ne'
    obtain ⟨h1, h2, h3, h4, h5, h6⟩ := h.near hd
    have h7 := h.sup_le hd.le
    have h8 : |d| ≤ 1 := by rwa [abs_of_pos hd]
    have := hk ![d, J γ d / d, B γ d / d ^ 2, 0, γ d, N γ d / d ^ 3, S₀ γ d / d ^ 3,
      S₁ γ d / d ^ 2] (fun i => by
        fin_cases i
        · exact h8.trans (by linarith)
        · exact h1.trans (by linarith)
        · exact h2.trans (by linarith)
        · exact (abs_zero (α := ℝ)).trans_le (by linarith)
        · exact h7.trans (by linarith)
        · exact h4.trans (by linarith)
        · exact h5.trans (by linarith)
        · exact h6.trans (by linarith))
    refine le_of_eq_of_le ?_ this
    congr 1
    simp only [brkNear, brk, Matrix.cons_val]
    field_simp
  · intro d hd1
    have hd : 0 < d := by linarith
    obtain ⟨h1, h2, h3⟩ := h.far hd
    have h5 := h.J_le hd.le
    have h6 := h.S₀_le hd.le
    have h7 := h.S₁_le hd.le
    set s := √d with hs
    have s0 : 0 < s := Real.sqrt_pos.2 hd
    have ssq : s ^ 2 = d := Real.sq_sqrt hd.le
    have s1 : 1 ≤ s := Real.one_le_sqrt.2 hd1
    have h4 : |d ^ 2 * γ d| ≤ C := by
      rw [abs_mul, abs_of_nonneg (sq_nonneg d)]
      have := h.bound d hd.le
      calc d ^ 2 * |γ d| ≤ d ^ 2 * (C / (1 + d) ^ 2) := by gcongr
        _ ≤ (1 + d) ^ 2 * (C / (1 + d) ^ 2) := by gcongr; linarith
        _ = C := by field_simp
    have h8 : |s⁻¹| ≤ 1 := by rw [abs_of_pos (by positivity)]; exact inv_le_one_of_one_le₀ s1
    have h9 : |(d * J γ d ^ 2 - N γ d) / s| ≤ 8 * C ^ 2 := by
      rw [abs_div, abs_of_pos s0, div_le_iff₀ s0]
      refine (h.cross hd.le).trans ?_
      have : √(1 + d) ≤ 2 * s := by
        rw [hs, show 2 * √d = √(4 * d) by
          rw [Real.sqrt_mul (by norm_num)]; norm_num [show (4:ℝ) = 2 ^ 2 by norm_num]]
        exact Real.sqrt_le_sqrt (by linarith)
      calc _ ≤ 4 * C ^ 2 * (2 * s) := by gcongr
        _ = _ := by ring
    have := hk' ![s⁻¹, J γ d, B γ d / d, 0, d ^ 2 * γ d, (d * J γ d ^ 2 - N γ d) / s, S₀ γ d,
      S₁ γ d] (fun i => by
        fin_cases i
        · exact h8.trans (by linarith)
        · exact h5.trans (by linarith)
        · exact h1.trans (by linarith)
        · exact (abs_zero (α := ℝ)).trans_le (by linarith)
        · exact h4.trans (by linarith)
        · exact h9.trans (by linarith)
        · exact h6.trans (by linarith)
        · exact h7.trans (by linarith))
    have r32 : d ^ (-(3 / 2) : ℝ) = (s ^ 3)⁻¹ := by
      rw [Real.rpow_neg hd.le, hs, Real.sqrt_eq_rpow, ← Real.rpow_natCast, ← Real.rpow_mul hd.le]; norm_num
    rw [r32, ← div_eq_mul_inv, le_div_iff₀ (by positivity)]
    refine le_of_eq_of_le ?_ this
    have ea : |brk γ a d / d ^ 2| * s ^ 3 = |brk γ a d / d ^ 2 * s ^ 3| := by
      rw [abs_mul, abs_of_pos (show 0 < s ^ 3 by positivity)]
    rw [ea]
    congr 1
    simp only [brkFar, brk, Matrix.cons_val]
    rw [← ssq]
    field_simp
    ring

theorem half_integrable (h : Profile γ C) (h' : Profile δ C') (a : ℝ) :
    ContinuousOn (fun d => P γ d / d ^ 2 * brk δ a d) (Ioi 0) ∧
    IntegrableOn (fun d => P γ d / d ^ 2 * brk δ a d) (Ioi 0) := by
  obtain ⟨k, k', k0, k0', b1, b2⟩ := brk_bounds h' a
  have cP : ContinuousOn (P γ) (Ioi 0) := fun d hd => (h.P_deriv hd).continuousAt.continuousWithinAt
  have hc : ContinuousOn (fun d => P γ d / d ^ 2 * brk δ a d) (Ioi 0) :=
    (cP.div (continuousOn_id.pow 2) fun d hd => pow_ne_zero 2 (ne_of_gt hd)).mul (brk_continuousOn h' a)
  refine ⟨hc, integrable_of_bounds (r := -(3 / 2)) (k := C ^ 2 * k) (k' := C ^ 2 * k') (by norm_num) hc ?_ ?_⟩
  · intro d hd h1
    have e : P γ d / d ^ 2 * brk δ a d = P γ d / d * (brk δ a d / d) := by field_simp
    rw [e, abs_mul]
    exact mul_le_mul (h.near hd).2.2.1 (b1 d hd h1) (abs_nonneg _) (sq_nonneg _)
  · intro d h1
    have hd : 0 < d := by linarith
    have e : P γ d / d ^ 2 * brk δ a d = P γ d * (brk δ a d / d ^ 2) := by field_simp
    rw [e, abs_mul, mul_assoc]
    exact mul_le_mul (h.far hd).2.1 (b2 d h1) (abs_nonneg _) (sq_nonneg _)

/-- Boundary function for two fields. -/
noncomputable def bdry₂ (γ δ : ℝ → ℝ) (a d : ℝ) : ℝ :=
  d * (P γ d * P δ d) + 3 * a * (P γ d * P δ d) + 2 * a ^ 2 * (P γ d / d * P δ d)
    + E γ * (N δ d / d) + E δ * (N γ d / d) - E γ * E δ * d

theorem P_zero (h : Profile γ C) : Tendsto (P γ) (𝓝[>] 0) (𝓝 0) ∧
    Tendsto (fun d => N γ d / d) (𝓝[>] 0) (𝓝 0) := by
  have t : ∀ {f : ℝ → ℝ}, Continuous f → f 0 = 0 → Tendsto f (𝓝[>] 0) (𝓝 0) := fun hf h0 => by
    have := (hf.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0)); rwa [h0] at this
  constructor
  · refine squeeze_zero_norm' (a := fun d => C ^ 2 * d) ?_ (t (by fun_prop) (by simp))
    filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
    have := (h.near hd).2.2.1
    rwa [abs_div, abs_of_pos hd, div_le_iff₀ hd] at this
  · refine squeeze_zero_norm' (a := fun d => C ^ 2 * d ^ 2) ?_ (t (by fun_prop) (by simp))
    filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
    have e : N γ d / d = N γ d / d ^ 3 * d ^ 2 := by field_simp
    rw [e, Real.norm_eq_abs, abs_mul, abs_of_pos (by positivity : 0 < d ^ 2)]
    have := (h.near hd).2.2.2.1; gcongr

/-- The rate is continuous and integrable, for the weights `3/2` and `μ`. -/
theorem rate₂_reg (h : Profile γ C) (h' : Profile δ C') (m : ℚ)
    (hN : ∀ i j, D₀ m i j = 0 ∨ wN i + wN j + 0 ≤ 2) (hF : ∀ i j, D₀ m i j = 0 ∨ 2 + 2 ≤ wF i + wF j) (a : ℝ) :
    ContinuousOn (rate₂ γ δ m a) (Ioi 0) ∧ IntegrableOn (rate₂ γ δ m a) (Ioi 0) := by
  obtain ⟨x0, y0⟩ := term_integrable h h' (F := D₀ m) (k := 2) hN hF
  obtain ⟨x1, y1⟩ := term_integrable h h' (F := D₁) (k := 1) (by decide +kernel) (by decide +kernel)
  obtain ⟨x2, y2⟩ := term_integrable h h' (F := D₂) (k := 0) (by decide +kernel) (by decide +kernel)
  have eq : EqOn (fun t => t ^ 2 * bil (D₀ m) (st γ 0 t) (st δ 0 t)
      + a * (t ^ 1 * bil D₁ (st γ 0 t) (st δ 0 t)) + a ^ 2 * (t ^ 0 * bil D₂ (st γ 0 t) (st δ 0 t)))
      (rate₂ γ δ m a) (Ioi 0) := fun t ht => by
    rw [rate₂_eq_gen γ δ m 0 0 a ht]; ring
  exact ⟨((x0.add (continuousOn_const.mul x1)).add (continuousOn_const.mul x2)).congr eq.symm,
    ((y0.add (y1.const_mul a)).add (y2.const_mul (a ^ 2))).congr_fun eq measurableSet_Ioi⟩

theorem rate₂_reg32 (h : Profile γ C) (h' : Profile δ C') (a : ℝ) :
    ContinuousOn (rate₂ γ δ (3 / 2) a) (Ioi 0) ∧ IntegrableOn (rate₂ γ δ (3 / 2) a) (Ioi 0) := by
  have := rate₂_reg h h' (3 / 2) (by decide +kernel) (by decide +kernel) a
  push_cast at this; exact this

/-- Integration by parts on one cone for two fields. -/
theorem by_parts₂ (h : Profile γ C) (h' : Profile δ C') (a : ℝ) :
    ∫ d in Ioi (0 : ℝ), source₂ γ δ a d = E γ * K δ + E δ * K γ + 3 * a * (E γ * E δ)
      + ∫ d in Ioi (0 : ℝ), rate₂ γ δ (3 / 2) a d := by
  obtain ⟨c1, i1⟩ := half_integrable h h' a
  obtain ⟨c2, i2⟩ := half_integrable h' h a
  have cs : ContinuousOn (source₂ γ δ a) (Ioi 0) := c1.add c2
  have is : IntegrableOn (source₂ γ δ a) (Ioi 0) := i1.add i2
  -- rate with weight 3/2
  have ir := rate₂_reg32 h h' a
  have it := (h'.tail_integrable.const_mul (E γ)).add (h.tail_integrable.const_mul (E δ))
  have ct : ContinuousOn (fun d => E γ * tail δ d + E δ * tail γ d) (Ioi 0) :=
    ((continuous_const.mul h'.tail_continuousOn).add
      (continuous_const.mul h.tail_continuousOn)).continuousOn
  have dB : ∀ d, 0 < d → HasDerivAt (bdry₂ γ δ a)
      (source₂ γ δ a d - rate₂ γ δ (3 / 2) a d - (E γ * tail δ d + E δ * tail γ d)) d := fun d hd => by
    have hn := hd.ne'
    have i := hasDerivAt_id' d
    have p := h.P_deriv hd
    have p' := h'.P_deriv hd
    refine (((((i.fun_mul (p.fun_mul p')).fun_add ((p.fun_mul p').const_mul (3 * a))).fun_add
      (((p.fun_div i hn).fun_mul p').const_mul (2 * a ^ 2))).fun_add
      (((N_deriv h'.cont d).fun_div i hn).const_mul (E γ))).fun_add
      (((N_deriv h.cont d).fun_div i hn).const_mul (E δ))).fun_sub (i.const_mul (E γ * E δ))
      |>.congr_deriv ?_
    have e : tail γ d = E γ - P γ d - J γ d ^ 2 / d := by unfold tail P; ring
    have e' : tail δ d = E δ - P δ d - J δ d ^ 2 / d := by unfold tail P; ring
    simp only [source₂, brk, rate₂, e, e']
    field_simp
    ring
  have B0 : Tendsto (bdry₂ γ δ a) (𝓝[>] 0) (𝓝 0) := by
    obtain ⟨p, n⟩ := P_zero h
    obtain ⟨p', n'⟩ := P_zero h'
    have i : Tendsto (fun d : ℝ => d) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
    have m : Tendsto (fun d => P γ d / d * P δ d) (𝓝[>] 0) (𝓝 0) := by
      refine squeeze_zero_norm' (a := fun d => C ^ 2 * |P δ d|) ?_ (by simpa using p'.abs.const_mul (C ^ 2))
      filter_upwards [self_mem_nhdsWithin] with d (hd : 0 < d)
      rw [norm_mul]; exact mul_le_mul_of_nonneg_right (h.near hd).2.2.1 (abs_nonneg _)
    have := ((((i.mul (p.mul p')).add ((p.mul p').const_mul (3 * a))).add (m.const_mul (2 * a ^ 2))).add
      (n'.const_mul (E γ))).add (n.const_mul (E δ)) |>.sub (i.const_mul (E γ * E δ))
    simp only [mul_zero, add_zero, sub_zero] at this
    exact this
  have B1 : Tendsto (bdry₂ γ δ a) atTop (𝓝 (3 * a * (E γ * E δ))) := by
    have p := h.P_tendsto
    have p' := h'.P_tendsto
    have inv := tendsto_inv_atTop_zero (𝕜 := ℝ)
    have q4 : Tendsto (fun d => (E γ - P γ d) * J δ d ^ 2) atTop (𝓝 0) := by
      have z : Tendsto (fun d => |E γ - P γ d| * C' ^ 2) atTop (𝓝 0) := by
        have : Tendsto (fun d => E γ - P γ d) atTop (𝓝 0) := by
          simpa using (tendsto_const_nhds (x := E γ)).sub p
        simpa using this.abs.mul_const (C' ^ 2)
      refine squeeze_zero_norm' ?_ z
      filter_upwards [eventually_ge_atTop 0] with d hd
      have := h'.J_le hd
      rw [norm_mul, norm_pow, Real.norm_eq_abs, Real.norm_eq_abs]
      gcongr
    have := ((((((p.mul p').const_mul (3 * a)).add (((p.mul p').mul inv).const_mul (2 * a ^ 2))).sub
      (h.dtail_tendsto.const_mul (E δ))).sub (p.mul h'.dtail_tendsto)).add q4).sub
      ((h'.cross_tendsto.const_mul (E γ)).add (h.cross_tendsto.const_mul (E δ)))
    simp only [mul_zero, sub_zero, add_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with d hd
    have hn := hd.ne'
    have e : tail γ d = E γ - P γ d - J γ d ^ 2 / d := by unfold tail P; ring
    have e' : tail δ d = E δ - P δ d - J δ d ^ 2 / d := by unfold tail P; ring
    simp only [bdry₂, e, e']
    field_simp
    ring
  have z := integral_eq ((cs.sub ir.1).sub ct) ((is.sub ir.2).sub it) dB B0 B1
  have s1 := MeasureTheory.integral_sub (is.sub ir.2) it
  have s2 := MeasureTheory.integral_sub is ir.2
  have s3 := MeasureTheory.integral_add (h'.tail_integrable.const_mul (E γ)) (h.tail_integrable.const_mul (E δ))
  simp only [Pi.sub_apply, Pi.add_apply] at s1 s3
  rw [MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, h.integral_tail, h'.integral_tail] at s3
  have z' : ∫ d in Ioi (0 : ℝ), (source₂ γ δ a d - rate₂ γ δ (3 / 2) a d - (E γ * tail δ d + E δ * tail γ d))
      = 3 * a * (E γ * E δ) - 0 := z
  rw [s1, s2, s3] at z'
  linarith

/-! ## Integrability over the cones -/

variable {g g' : ℝ → ℝ}

/-- Uniform bound of the rate at vertex `1`. -/
theorem rate₂_bound (C C' : ℝ) : ∃ k, 0 ≤ k ∧ ∀ γ δ, Profile γ C → Profile δ C' → ∀ d, 0 < d →
    |rate₂ γ δ μ 1 d| ≤ k * (1 / (1 + d) ^ 2) := by
  set A := (nrm (D₀ μ) + nrm D₁ + nrm D₂) * (C ^ 2 * C' ^ 2) with hA
  have nn : ∀ F, 0 ≤ nrm F := fun F => Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _
  have A0 : 0 ≤ A := by have := nn (D₀ μ); have := nn D₁; have := nn D₂; positivity
  refine ⟨4 * A, by positivity, fun γ δ h h' d hd => ?_⟩
  have e : rate₂ γ δ μ 1 d = d ^ 2 * bil (D₀ μ) (st γ 0 d) (st δ 0 d) + d ^ 1 * bil D₁ (st γ 0 d) (st δ 0 d)
      + d ^ 0 * bil D₂ (st γ 0 d) (st δ 0 d) := by rw [rate₂_eq γ δ 0 0 1 hd]; ring
  rw [mul_one_div, le_div_iff₀ (by positivity), e]
  rcases le_total d 1 with h1 | h1
  · have b0 := near_bound h h' (F := D₀ μ) (k := 2) (s := 0) (by decide +kernel) hd h1
    have b1 := near_bound h h' (F := D₁) (k := 1) (s := 0) (by decide +kernel) hd h1
    have b2 := near_bound h h' (F := D₂) (k := 0) (s := 0) (by decide +kernel) hd h1
    have := (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add b0 b1)) b2)
    calc _ ≤ A * (1 + 1) ^ 2 := by
          gcongr; refine this.trans_eq ?_; rw [hA]; ring
      _ = _ := by ring
  · have b0 := far_bound h h' (F := D₀ μ) (k := 2) (s := 2) (by decide +kernel) h1
    have b1 := far_bound h h' (F := D₁) (k := 1) (s := 2) (by decide +kernel) h1
    have b2 := far_bound h h' (F := D₂) (k := 0) (s := 2) (by decide +kernel) h1
    have := (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans (add_le_add b0 b1)) b2)
    calc _ ≤ (A * (d ^ 2)⁻¹) * (d + d) ^ 2 := by
          gcongr; refine this.trans_eq ?_; rw [hA]; ring
      _ = _ := by field_simp; ring

theorem rate₂_scale {γ δ η ζ : ℝ → ℝ} {a c m : ℝ} (ha : 0 < a) (e : ∀ s, γ (a * s) = c * η s)
    (e' : ∀ s, δ (a * s) = c * ζ s) {s : ℝ} (hs : 0 < s) :
    rate₂ γ δ m a (a * s) = c ^ 4 * a ^ 2 * rate₂ η ζ m 1 s := by
  have all : ∀ {γ η : ℝ → ℝ}, (∀ s, γ (a * s) = c * η s) → J γ (a * s) = c * a * J η s ∧
      B γ (a * s) = c * a * a * B η s ∧ N γ (a * s) = (c * a) ^ 2 * a * N η s ∧
      S₀ γ (a * s) = a ^ 2 * c ^ 2 * a * S₀ η s ∧ S₁ γ (a * s) = a * c ^ 2 * a * S₁ η s ∧
      G γ (a * s) = c ^ 2 * a * G η s ∧ E γ = c ^ 2 * a * E η := fun {γ η} e => by
    have hJ : ∀ s, J γ (a * s) = c * a * J η s := scale_int e
    exact ⟨hJ s, scale_int hJ s, scale_int (fun s => by rw [hJ, mul_pow]) s,
      scale_int (fun s => by rw [e]; ring) s, scale_int (fun s => by rw [e]; ring) s,
      scale_int (fun s => by rw [e]; ring) s, scale_Ioi ha (fun s _ => by rw [e]; ring)⟩
  obtain ⟨hJ, hB, hN, h0, h1, hG, hE⟩ := all e
  obtain ⟨hJ', hB', hN', h0', h1', hG', hE'⟩ := all e'
  have hn := ha.ne'
  have hn' := hs.ne'
  unfold rate₂ tail P
  rw [hJ, hB, hN, h0, h1, hG, hE, hJ', hB', hN', h0', h1', hG', hE']
  field_simp

/-- Continuity in the cone of all quantities of the rescaled profile. -/
theorem scaled_cont_all (h : Admissible g C) {d : ℝ} :
    ContinuousOn (fun a => J (scaled g a) d) (Ioi 1) ∧ ContinuousOn (fun a => B (scaled g a) d) (Ioi 1) ∧
    ContinuousOn (fun a => N (scaled g a) d) (Ioi 1) ∧ ContinuousOn (fun a => S₀ (scaled g a) d) (Ioi 1) ∧
    ContinuousOn (fun a => S₁ (scaled g a) d) (Ioi 1) ∧ ContinuousOn (fun a => G (scaled g a) d) (Ioi 1) ∧
    ContinuousOn (fun a => E (scaled g a)) (Ioi 1) := by
  have prim : ∀ {f : ℝ → ℝ → ℝ}, Continuous (fun p : ℝ × ℝ => f p.1 p.2) →
      Continuous fun p : ℝ × ℝ => ∫ t in (0 : ℝ)..p.2, f p.1 t := fun hf =>
    continuous_parametric_primitive_of_continuous hf
  have at' : ∀ {f : ℝ × ℝ → ℝ}, Continuous f → ContinuousOn (fun a => f (a, d)) (Ioi 1) := fun hf =>
    (hf.comp (by fun_prop : Continuous fun a : ℝ => (a, d))).continuousOn
  have s := scaled_cont h
  have cJ : Continuous fun p : ℝ × ℝ => J (scaled g p.1) p.2 := prim s
  refine ⟨at' cJ, at' (prim (f := fun a d => J (scaled g a) d) cJ),
    at' (prim (f := fun a d => J (scaled g a) d ^ 2) (cJ.pow 2)),
    at' (prim (f := fun a d => d ^ 2 * scaled g a d ^ 2) ((continuous_snd.pow 2).mul (s.pow 2))),
    at' (prim (f := fun a d => d * scaled g a d ^ 2) (continuous_snd.mul (s.pow 2))),
    at' (prim (f := fun a d => scaled g a d ^ 2) (s.pow 2)), ?_⟩
  refine continuousOn_of_dominated (bound := fun t => C ^ 2 * (1 / (1 + t) ^ 2)) ?_ ?_
    (weight_integrable.const_mul _) ?_
  · intro a ha
    exact ((h.scaled (le_of_lt ha)).cont.pow 2).aestronglyMeasurable
  · intro a ha
    exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht =>
      (h.scaled (le_of_lt ha)).dom0 (le_of_lt ht))
  · exact Eventually.of_forall fun t =>
      ((s.pow 2).comp (by fun_prop : Continuous fun a : ℝ => (a, t))).continuousOn

theorem rate₂_cont (h : Admissible g C) (h' : Admissible g' C') (m : ℝ) (d : ℝ) :
    ContinuousOn (fun a => rate₂ (scaled g a) (scaled g' a) m 1 d) (Ioi 1) := by
  obtain ⟨j, b, n, s0, s1, G0, cE⟩ := scaled_cont_all h (d := d)
  obtain ⟨j', b', n', s0', s1', G0', cE'⟩ := scaled_cont_all h' (d := d)
  have c : ∀ x : ℝ, ContinuousOn (fun _ : ℝ => x) (Ioi 1) := fun _ => continuousOn_const
  have q := (j.fun_pow 2).div_const d
  have p := G0.fun_sub q
  have t := cE.fun_sub G0
  have l := t.fun_add q
  have q' := (j'.fun_pow 2).div_const d
  have p' := G0'.fun_sub q'
  have t' := cE'.fun_sub G0'
  have l' := t'.fun_add q'
  exact ((((((((p.fun_mul (s0'.fun_add ((c (2 * 1)).fun_mul s1'))).fun_add
    (p'.fun_mul (s0.fun_add ((c (2 * 1)).fun_mul s1)))).div_const (d ^ 2)).fun_add
    (l.fun_mul (n'.div_const (d ^ 2)))).fun_add (l'.fun_mul (n.div_const (d ^ 2)))).fun_sub (l.fun_mul l')).fun_add
    ((c (2 * (3 / 2 - m))).fun_mul (t.fun_mul t'))).fun_sub
    (((c (2 * 1)).fun_mul (((p.fun_mul j').fun_mul b').fun_add ((p'.fun_mul j).fun_mul b))).div_const
      (d ^ 3))).fun_add (((c (2 * 1 ^ 2)).fun_mul (p.fun_mul p')).div_const (d ^ 2))

theorem Phi₂_integrable (h : Admissible g C) (h' : Admissible g' C') :
    IntegrableOn (fun a => Phi₂ (cone g a) (cone g' a) μ a) (Ioi 1) := by
  obtain ⟨k, hk0, hk⟩ := rate₂_bound C C'
  have ri : ∀ {γ δ : ℝ → ℝ}, Profile γ C → Profile δ C' → IntegrableOn (rate₂ γ δ μ 1) (Ioi 0) ∧
      ContinuousOn (rate₂ γ δ μ 1) (Ioi 0) := fun {γ δ} h h' => by
    have c := (rate₂_reg h h' μ (by decide +kernel) (by decide +kernel) 1).1
    exact ⟨(weight_integrable.const_mul k).mono' (c.aestronglyMeasurable measurableSet_Ioi)
      ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht => hk γ δ h h' t ht)), c⟩
  set R := fun a => ∫ d in Ioi (0 : ℝ), rate₂ (scaled g a) (scaled g' a) μ 1 d with hR
  have cr : ContinuousOn R (Ioi 1) := by
    refine continuousOn_of_dominated (bound := fun t => k * (1 / (1 + t) ^ 2)) ?_ ?_
      (weight_integrable.const_mul _) ?_
    · intro a ha
      exact (ri (h.scaled (le_of_lt ha)) (h'.scaled (le_of_lt ha))).2.aestronglyMeasurable measurableSet_Ioi
    · intro a ha
      exact (ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun t ht =>
        hk _ _ (h.scaled (le_of_lt ha)) (h'.scaled (le_of_lt ha)) t ht)
    · exact Eventually.of_forall fun t => rate₂_cont h h' μ t
  have br : ∀ a, 1 < a → |R a| ≤ k := fun a ha => by
    have hp := h.scaled ha.le
    have hp' := h'.scaled ha.le
    refine (MeasureTheory.abs_integral_le_integral_abs).trans ((setIntegral_mono_on (ri hp hp').1.abs
      (weight_integrable.const_mul k) measurableSet_Ioi fun t ht => hk _ _ hp hp' t ht).trans_eq ?_)
    rw [MeasureTheory.integral_const_mul, weight_integral, mul_one]
  have sc : ∀ g : ℝ → ℝ, ∀ a, 1 < a → ∀ s, cone g a (a * s) = (a ^ 2)⁻¹ * scaled g a s := fun g a ha s => by
    have : a ≠ 0 := by linarith
    unfold cone scaled; field_simp
  have eE : ∀ g : ℝ → ℝ, ∀ a, 1 < a → E (cone g a) = a⁻¹ ^ 3 * E (scaled g a) := fun g a ha => by
    have hp : 0 < a := by linarith
    have := scale_Ioi hp (f := fun t => cone g a t ^ 2) (φ := fun t => scaled g a t ^ 2) (k := (a ^ 4)⁻¹)
      fun s _ => by rw [sc g a ha]; field_simp
    calc E (cone g a) = (a ^ 4)⁻¹ * a * E (scaled g a) := this
      _ = _ := by field_simp
  have key : ∀ a, 1 < a → Phi₂ (cone g a) (cone g' a) μ a
      = a⁻¹ ^ 5 * (2 * μ * (E (scaled g a) * E (scaled g' a)) + R a) := fun a ha => by
    have hp : 0 < a := by linarith
    unfold Phi₂
    rw [scale_Ioi hp (f := rate₂ (cone g a) (cone g' a) μ a) (φ := rate₂ (scaled g a) (scaled g' a) μ 1)
      fun s hs => rate₂_scale hp (sc g a ha) (sc g' a ha) hs, eE g a ha, eE g' a ha]
    simp only [hR]; field_simp
  have cE := (scaled_cont_all h (d := 0)).2.2.2.2.2.2
  have cE' := (scaled_cont_all h' (d := 0)).2.2.2.2.2.2
  have hc : ContinuousOn (fun a => a⁻¹ ^ 5 * (2 * μ * (E (scaled g a) * E (scaled g' a)) + R a)) (Ioi 1) :=
    ((continuousOn_id.inv₀ fun a (ha : (1 : ℝ) < a) => (ne_of_gt (lt_trans one_pos ha) : a ≠ (0 : ℝ))).pow 5).mul
      ((continuousOn_const.mul (cE.mul cE')).add cr)
  have hw : IntegrableOn (fun d : ℝ => (|2 * (μ : ℝ)| * (C ^ 2 * C' ^ 2) + k) * d ^ (-2 : ℝ)) (Ioi 1) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num) zero_lt_one).const_mul _
  refine IntegrableOn.congr_fun ?_ (fun a ha => (key a ha).symm) measurableSet_Ioi
  refine hw.mono' (hc.aestronglyMeasurable measurableSet_Ioi)
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun a (ha : 1 < a) => ?_))
  have hp : 0 < a := by linarith
  have hi : a⁻¹ ≤ 1 := inv_le_one_of_one_le₀ ha.le
  have hi0 : 0 < a⁻¹ := by positivity
  have x1 := (h.scaled ha.le).E_le
  have x2 := (h'.scaled ha.le).E_le
  have y1 := E_nonneg (γ := scaled g a)
  have y2 := E_nonneg (γ := scaled g' a)
  rw [Real.rpow_neg hp.le, show a ^ (2 : ℝ) = a ^ 2 by norm_cast, Real.norm_eq_abs, abs_mul,
    abs_of_pos (by positivity : 0 < a⁻¹ ^ 5)]
  have b : |2 * (μ : ℝ) * (E (scaled g a) * E (scaled g' a)) + R a| ≤ |2 * (μ : ℝ)| * (C ^ 2 * C' ^ 2) + k := by
    refine (abs_add_le _ _).trans (add_le_add ?_ (br a ha))
    rw [abs_mul, abs_of_nonneg (mul_nonneg y1 y2)]; gcongr
  calc _ ≤ a⁻¹ ^ 5 * (|2 * (μ : ℝ)| * (C ^ 2 * C' ^ 2) + k) := by gcongr
    _ = a⁻¹ ^ 3 * ((|2 * (μ : ℝ)| * (C ^ 2 * C' ^ 2) + k) * (a ^ 2)⁻¹) := by field_simp
    _ ≤ 1 * ((|2 * (μ : ℝ)| * (C ^ 2 * C' ^ 2) + k) * (a ^ 2)⁻¹) := by
        gcongr; exact pow_le_one₀ hi0.le hi
    _ = _ := one_mul _

/-! ## Sums over the cones -/

theorem profile_add {f f' : ℝ → ℝ} {c c' : ℝ} (h : Profile f c) (h' : Profile f' c') :
    Profile (fun t => f t + f' t) (c + c') ∧ Profile (fun t => f t - f' t) (c + c') :=
  ⟨⟨h.cont.add h'.cont, fun t ht => by
    rw [add_div]; exact (abs_add_le _ _).trans (add_le_add (h.bound t ht) (h'.bound t ht))⟩,
   ⟨h.cont.sub h'.cont, fun t ht => by
    rw [add_div]; exact (abs_sub _ _).trans (add_le_add (h.bound t ht) (h'.bound t ht))⟩⟩

/-- Products of two profiles: integrability, tails, and first moment. -/
theorem product_tail {f f' : ℝ → ℝ} {c c' : ℝ} (h : Profile f c) (h' : Profile f' c') :
    IntegrableOn (fun t => f t * f' t) (Ioi 0) ∧ IntegrableOn (fun t => t * (f t * f' t)) (Ioi 0) ∧
    IntegrableOn (fun d => ∫ t in Ioi d, f t * f' t) (Ioi 0) ∧
    ∫ d in Ioi (0 : ℝ), (∫ t in Ioi d, f t * f' t) = ∫ t in Ioi (0 : ℝ), t * (f t * f' t) := by
  obtain ⟨u, w⟩ := profile_add h h'
  have e : ∀ t, f t * f' t = 1 / 4 * (f t + f' t) ^ 2 - 1 / 4 * (f t - f' t) ^ 2 := fun t => by ring
  have i0 : IntegrableOn (fun t => f t * f' t) (Ioi 0) := by
    simp only [e]; exact (u.int0.const_mul _).sub (w.int0.const_mul _)
  have e1 : ∀ t, t * (f t * f' t) = 1 / 4 * (t * (f t + f' t) ^ 2) - 1 / 4 * (t * (f t - f' t) ^ 2) :=
    fun t => by ring
  have i1 : IntegrableOn (fun t => t * (f t * f' t)) (Ioi 0) := by
    simp only [e1]; exact (u.int1.const_mul _).sub (w.int1.const_mul _)
  have tl : ∀ d ∈ Ioi (0 : ℝ), 1 / 4 * tail (fun t => f t + f' t) d - 1 / 4 * tail (fun t => f t - f' t) d
      = ∫ t in Ioi d, f t * f' t := fun d (hd : 0 < d) => by
    have r : ∀ {F : ℝ → ℝ}, IntegrableOn F (Ioi 0) → IntegrableOn F (Ioi d) := fun h =>
      h.mono_set (Ioi_subset_Ioi hd.le)
    rw [u.tail_eq hd.le, w.tail_eq hd.le]
    simp only [e]
    rw [MeasureTheory.integral_sub ((r u.int0).const_mul _) ((r w.int0).const_mul _),
      MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul]
  have i2 : IntegrableOn (fun d => 1 / 4 * tail (fun t => f t + f' t) d - 1 / 4 * tail (fun t => f t - f' t) d)
      (Ioi 0) := (u.tail_integrable.const_mul _).sub (w.tail_integrable.const_mul _)
  refine ⟨i0, i1, i2.congr_fun tl measurableSet_Ioi, ?_⟩
  rw [← setIntegral_congr_fun measurableSet_Ioi tl,
    MeasureTheory.integral_sub (u.tail_integrable.const_mul _) (w.tail_integrable.const_mul _),
    MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, u.integral_tail, w.integral_tail]
  simp only [e1]
  rw [MeasureTheory.integral_sub (u.int1.const_mul _) (w.int1.const_mul _),
    MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul]
  rfl

theorem square_polar {f f' : ℝ → ℝ} {c c' : ℝ} (h : Profile f c) (h' : Profile f' c') :
    IntegrableOn (fun d => f d * (∫ t in Ioi d, f' t) + f' d * ∫ t in Ioi d, f t) (Ioi 0) ∧
    ∫ d in Ioi (0 : ℝ), (f d * (∫ t in Ioi d, f' t) + f' d * ∫ t in Ioi d, f t)
      = (∫ t in Ioi (0 : ℝ), f t) * ∫ t in Ioi (0 : ℝ), f' t := by
  obtain ⟨u, -⟩ := profile_add h h'
  have ii : ∀ {f : ℝ → ℝ} {c : ℝ}, Profile f c → IntegrableOn f (Ioi 0) := fun hf =>
    dom_integrable hf.cont fun t ht => by simpa [div_eq_mul_inv] using hf.bound t ht
  obtain ⟨a1, a2⟩ := square_of_tail h
  obtain ⟨b1, b2⟩ := square_of_tail h'
  obtain ⟨c1, c2⟩ := square_of_tail u
  have e : EqOn (fun d => (f d + f' d) * (∫ t in Ioi d, (f t + f' t)) - f d * (∫ t in Ioi d, f t)
      - f' d * ∫ t in Ioi d, f' t) (fun d => f d * (∫ t in Ioi d, f' t) + f' d * ∫ t in Ioi d, f t)
      (Ioi 0) := fun d (hd : 0 < d) => by
    have r : ∀ {F : ℝ → ℝ}, IntegrableOn F (Ioi 0) → IntegrableOn F (Ioi d) := fun h =>
      h.mono_set (Ioi_subset_Ioi hd.le)
    dsimp only
    rw [MeasureTheory.integral_add (r (ii h)) (r (ii h'))]; ring
  refine ⟨((c1.sub a1).sub b1).congr_fun e measurableSet_Ioi, ?_⟩
  have s1 := MeasureTheory.integral_sub (c1.sub a1) b1
  have s2 := MeasureTheory.integral_sub c1 a1
  simp only [Pi.sub_apply] at s1
  rw [← setIntegral_congr_fun measurableSet_Ioi e, s1, s2, a2, b2, c2,
    MeasureTheory.integral_add (ii h) (ii h')]
  ring

/-- **Exchange of cones for two fields**: `E₁ = (3 − 2μ) ∫ E_f E_h + ∫ Φ₂`. -/
theorem E₁_eq (h : Admissible g C) (h' : Admissible g' C') :
    E₁ g g' = (3 - 2 * μ) * EE₂ g g' + ∫ a in Ioi (1 : ℝ), Phi₂ (cone g a) (cone g' a) μ a := by
  have p := T_profile h
  have p' := T_profile h'
  obtain ⟨i0, i1, i2, m⟩ := product_tail p p'
  obtain ⟨iK, sK⟩ := square_polar p p'
  have iPhi : IntegrableOn (fun d => Phi₂ (cone g (1 + d)) (cone g' (1 + d)) μ (1 + d)) (Ioi 0) :=
    shift_integrable (f := fun a => Phi₂ (cone g a) (cone g' a) μ a) (Phi₂_integrable h h')
  have inner : ∀ d ∈ Ioi (0 : ℝ), ∫ t in Ioi (0 : ℝ), source₂ (cone g (1 + d)) (cone g' (1 + d)) (1 + d) t
      = (T g d * (∫ t in Ioi d, T g' t) + T g' d * ∫ t in Ioi d, T g t)
        + Phi₂ (cone g (1 + d)) (cone g' (1 + d)) μ (1 + d)
        + (3 - 2 * μ) * (T g d * T g' d + d * (T g d * T g' d) - ∫ t in Ioi d, T g t * T g' t) :=
    fun d (hd : 0 < d) => by
      have a1 : (1 : ℝ) ≤ 1 + d := by linarith
      have hp := h.profile a1
      have hp' := h'.profile a1
      have it : IntegrableOn (fun t => tail (cone g (1 + d)) t * tail (cone g' (1 + d)) t) (Ioi 0) := by
        refine (product_tail (tail_profile hp) (tail_profile hp')).1.congr_fun (fun t ht => ?_)
          measurableSet_Ioi
        have ht : 0 < t := ht
        simp only [max_eq_left ht.le]
      have tt : ∫ t in Ioi (0 : ℝ), tail (cone g (1 + d)) t * tail (cone g' (1 + d)) t
          = ∫ t in Ioi d, T g t * T g' t := by
        rw [setIntegral_congr_fun measurableSet_Ioi (fun t (ht : 0 < t) => by
          show _ = T g (d + t) * T g' (d + t); rw [T_tail h hd ht, T_tail h' hd ht]),
          shift_Ioi (fun t => T g t * T g' t) d 0, add_zero]
      have r32 : IntegrableOn (rate₂ (cone g (1 + d)) (cone g' (1 + d)) (3 / 2) (1 + d)) (Ioi 0) :=
        (rate₂_reg32 hp hp' (1 + d)).2
      have sp : ∫ t in Ioi (0 : ℝ), rate₂ (cone g (1 + d)) (cone g' (1 + d)) μ (1 + d) t
          = (∫ t in Ioi (0 : ℝ), rate₂ (cone g (1 + d)) (cone g' (1 + d)) (3 / 2) (1 + d) t)
            + (3 - 2 * μ) * ∫ t in Ioi d, T g t * T g' t := by
        rw [← tt, ← MeasureTheory.integral_const_mul, ← MeasureTheory.integral_add r32 (it.const_mul _)]
        congr 1; ext t; unfold rate₂; ring
      rw [by_parts₂ hp hp', T_K h hd, T_K h' hd, T_eq h hd, T_eq h' hd]
      unfold Phi₂
      rw [sp, T_eq h hd, T_eq h' hd]; ring
  have hEE : EE₂ g g' = ∫ t in Ioi (0 : ℝ), T g t * T g' t := by
    unfold EE₂
    rw [sum_cones (fun a => E (cone g a) * E (cone g' a))]
    exact setIntegral_congr_fun measurableSet_Ioi (fun d (hd : 0 < d) => by simp only [T_eq h hd, T_eq h' hd])
  unfold E₁
  rw [sum_cones (fun a => ∫ d in Ioi (0 : ℝ), source₂ (cone g a) (cone g' a) a d),
    setIntegral_congr_fun measurableSet_Ioi inner, sum_cones (fun a => Phi₂ (cone g a) (cone g' a) μ a),
    K₂_eq h, K₂_eq h', hEE]
  have a1 := MeasureTheory.integral_add (iK.add iPhi) (((i0.add i1).sub i2).const_mul (3 - 2 * (μ : ℝ)))
  have a2 := MeasureTheory.integral_add iK iPhi
  have a3 := MeasureTheory.integral_sub (i0.add i1) i2
  have a4 := MeasureTheory.integral_add i0 i1
  simp only [Pi.add_apply, Pi.sub_apply] at a1 a2 a3 a4
  rw [a1, a2, MeasureTheory.integral_const_mul, a3, a4, sK, m]
  ring

theorem EE₂_nonneg : 0 ≤ EE₂ g g' :=
  setIntegral_nonneg measurableSet_Ioi fun _ _ => mul_nonneg E_nonneg E_nonneg

/-- Theorem C with its remainder. -/
theorem E₁_lower (h : Admissible g C) (h' : Admissible g' C') :
    1 / 30 * (K₂ g * K₂ g') + (3 - 2 * μ) * EE₂ g g' ≤ E₁ g g' := by
  obtain ⟨iK, sK⟩ := square_polar (T_profile h) (T_profile h')
  have iK' : IntegrableOn (fun a => E (cone g a) * K (cone g' a) + E (cone g' a) * K (cone g a)) (Ioi 1) := by
    refine unshift_integrable (f := fun a => E (cone g a) * K (cone g' a) + E (cone g' a) * K (cone g a)) ?_
    exact iK.congr_fun (fun d (hd : 0 < d) => by
      simp only [T_eq h hd, T_eq h' hd, T_K h hd, T_K h' hd]) measurableSet_Ioi
  have s : ∫ a in Ioi (1 : ℝ), (E (cone g a) * K (cone g' a) + E (cone g' a) * K (cone g a)) = K₂ g * K₂ g' := by
    rw [sum_cones (fun a => E (cone g a) * K (cone g' a) + E (cone g' a) * K (cone g a)), K₂_eq h, K₂_eq h', ← sK]
    exact setIntegral_congr_fun measurableSet_Ioi (fun d (hd : 0 < d) => by
      simp only [T_eq h hd, T_eq h' hd, T_K h hd, T_K h' hd])
  have := setIntegral_mono_on (iK'.const_mul (1 / 30)) (Phi₂_integrable h h') measurableSet_Ioi
    fun a (ha : 1 < a) => one_cone_two_fields (h.profile ha.le) (h'.profile ha.le) (by linarith)
  rw [MeasureTheory.integral_const_mul, s] at this
  rw [E₁_eq h h']; linarith

/-- **Theorem C** (W4_PROOF.md 5.4): `E₁(f,h) ≥ (1/30) K₂(f) K₂(h)`. -/
theorem theorem_C (h : Admissible g C) (h' : Admissible g' C') : 1 / 30 * (K₂ g * K₂ g') ≤ E₁ g g' := by
  have := E₁_lower h h'
  have e := EE₂_nonneg (g := g) (g' := g')
  have hμ : (μ : ℝ) = 4231 / 4658 := by norm_num [μ]
  rw [hμ] at this
  nlinarith

/-- **RAYMEAN.md 3.7**: `E₁ + K₂(f)K₂(h) − ∫E_f E_h ≥ (31/30) K₂(f)K₂(h)`. -/
theorem raymean_two_fields (h : Admissible g C) (h' : Admissible g' C') :
    31 / 30 * (K₂ g * K₂ g') ≤ E₁ g g' + K₂ g * K₂ g' - EE₂ g g' := by
  have := E₁_lower h h'
  have e := EE₂_nonneg (g := g) (g' := g')
  have hμ : (μ : ℝ) = 4231 / 4658 := by norm_num [μ]
  rw [hμ] at this
  nlinarith

#print axioms theorem_C
#print axioms raymean_two_fields

end Certificates.TwoField
