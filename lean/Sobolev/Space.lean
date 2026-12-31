import Sobolev.Weight

/-! # The Sobolev spaces `H^s` on the flat torus `(ℝ/ℤ)^d`

`H d E s` is `H^s((ℝ/ℤ)^d; E)`. An element is stored as the `ℓ²` sequence `w(n)^s û(n)`, where `û(n)`
are the Fourier coefficients. So the norm is `(∑ (1+|n|²)^s ‖û(n)‖²)^{1/2}`, and `H d E s` is a Hilbert
space if `E` is one. `coef u n` is `û(n)`. `Realize.lean` proves that `u ↦ ∑ û(n) e^{2πi n·x}` turns
the operations below into the usual ones on continuous functions.

* `mult μ`: the Fourier multiplier with symbol `μ`.
* `bil M κ`: the bilinear operator `∑_m κ(m, n-m) M(û(m), v̂(n-m))`. -/

namespace Sobolev
open scoped ENNReal

variable {d : Type*} [Fintype d] {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F] [NormedAddCommGroup G] [NormedSpace ℂ G]

/-- `H^s` of the torus `(ℝ/ℤ)^d`, with values in `E`. -/
def H (d : Type*) (E : Type*) [NormedAddCommGroup E] (_s : ℝ) : Type _ := lp (fun _ : d → ℤ => E) 2

namespace H
variable {s s₀ s₁ s₂ t ρ : ℝ}

noncomputable instance : NormedAddCommGroup (H d E s) := inferInstanceAs (NormedAddCommGroup (lp _ 2))
noncomputable instance : NormedSpace ℂ (H d E s) := inferInstanceAs (NormedSpace ℂ (lp _ 2))
instance [CompleteSpace E] : CompleteSpace (H d E s) := inferInstanceAs (CompleteSpace (lp _ 2))

/-- The stored sequence `w(n)^s û(n)`. -/
def raw (u : H d E s) : (d → ℤ) → E := lp.toFun (E := fun _ : d → ℤ => E) (p := 2) u

/-- The Fourier coefficient `û(n)`. -/
noncomputable def coef (u : H d E s) (n : d → ℤ) : E := ((w n ^ (-s) : ℝ) : ℂ) • raw u n

omit [Fintype d] [NormedSpace ℂ E] in
lemma raw_ext {u v : H d E s} (h : ∀ n, raw u n = raw v n) : u = v :=
  lp.ext (E := fun _ : d → ℤ => E) (p := 2) (funext h)

lemma raw_eq (u : H d E s) (n : d → ℤ) : raw u n = ((w n ^ s : ℝ) : ℂ) • coef u n := by
  rw [coef, smul_smul, ← Complex.ofReal_mul, ← Real.rpow_add (w_pos n)]
  simp

@[ext] lemma ext {u v : H d E s} (h : ∀ n, coef u n = coef v n) : u = v :=
  raw_ext fun n => by rw [raw_eq, raw_eq, h]

@[simp] lemma coef_add (u v : H d E s) (n : d → ℤ) : coef (u + v) n = coef u n + coef v n :=
  smul_add _ _ _
@[simp] lemma coef_smul (c : ℂ) (u : H d E s) (n : d → ℤ) : coef (c • u) n = c • coef u n :=
  smul_comm _ _ _
@[simp] lemma coef_zero (n : d → ℤ) : coef (0 : H d E s) n = 0 := smul_zero _
@[simp] lemma coef_neg (u : H d E s) (n : d → ℤ) : coef (-u) n = -coef u n := smul_neg _ _
@[simp] lemma coef_sub (u v : H d E s) (n : d → ℤ) : coef (u - v) n = coef u n - coef v n :=
  smul_sub _ _ _
@[simp] lemma coef_sum {ι : Type*} (S : Finset ι) (u : ι → H d E s) (n : d → ℤ) :
    coef (∑ i ∈ S, u i) n = ∑ i ∈ S, coef (u i) n :=
  map_sum (⟨⟨fun u => coef u n, coef_zero n⟩, fun u v => coef_add u v n⟩ : H d E s →+ E) _ _

omit [Fintype d] [NormedSpace ℂ E] in
lemma norm_raw_le (u : H d E s) (n : d → ℤ) : ‖raw u n‖ ≤ ‖u‖ :=
  lp.norm_apply_le_norm (E := fun _ : d → ℤ => E) (p := 2) (by norm_num) u n

/-- `‖û(n)‖` with the weight `w(n)^s`, as an element of `[0, ∞]`. -/
noncomputable def wt (s : ℝ) (c : (d → ℤ) → E) (n : d → ℤ) : ℝ≥0∞ := ENNReal.ofReal (w n ^ s) * ‖c n‖ₑ

lemma wt_coef (u : H d E s) (n : d → ℤ) : wt s (coef u) n = ‖raw u n‖ₑ := by
  have h : 0 ≤ w n ^ s := Real.rpow_nonneg (w_pos n).le _
  rw [raw_eq, eNorm_smul, wt]
  congr 1
  rw [← ofReal_norm, Complex.norm_of_nonneg h]

omit [Fintype d] [NormedSpace ℂ E] in
lemma enorm_sq_raw (u : H d E s) : ‖u‖ₑ ^ 2 = ∑' n, ‖raw u n‖ₑ ^ 2 := by
  have h := lp.hasSum_norm (E := fun _ : d → ℤ => E) (p := 2) (by norm_num) u
  simp only [ENNReal.toReal_ofNat, Real.rpow_ofNat] at h
  have h1 := ENNReal.ofReal_tsum_of_nonneg (fun n => by positivity) h.summable
  rw [h.tsum_eq] at h1
  rw [← ofReal_norm, ← ENNReal.ofReal_pow (norm_nonneg _)]
  refine h1.trans (tsum_congr fun n => ?_)
  rw [ENNReal.ofReal_pow (norm_nonneg _), ofReal_norm]; rfl

/-- The norm of `H^s` in terms of Fourier coefficients. -/
theorem enorm_sq (u : H d E s) : ‖u‖ₑ ^ 2 = ∑' n, wt s (coef u) n ^ 2 := by
  simp only [wt_coef, enorm_sq_raw]

lemma tsum_wt_ne_top (u : H d E s) : ∑' n, wt s (coef u) n ^ 2 ≠ ⊤ := by
  rw [← enorm_sq]; exact ENNReal.pow_ne_top eNorm_ne_top

lemma norm_le_of {u : H d E s} {C : ℝ} (hC : 0 ≤ C)
    (h : ∑' n, wt s (coef u) n ^ 2 ≤ ENNReal.ofReal C ^ 2) : ‖u‖ ≤ C := by
  rw [← enorm_sq, ENNReal.pow_le_pow_left_iff two_ne_zero, ← ofReal_norm] at h
  exact (ENNReal.ofReal_le_ofReal_iff hC).1 h

/-- The element with given Fourier coefficients. -/
noncomputable def ofCoef (s : ℝ) (c : (d → ℤ) → E) (h : ∑' n, wt s c n ^ 2 ≠ ⊤) : H d E s :=
  (⟨fun n => ((w n ^ s : ℝ) : ℂ) • c n, memℓp_gen (by
    simp only [ENNReal.toReal_ofNat, Real.rpow_ofNat]
    have := ENNReal.summable_toReal h
    refine this.congr fun n => ?_
    have hw : 0 ≤ w n ^ s := Real.rpow_nonneg (w_pos n).le _
    rw [wt, ENNReal.toReal_pow, ENNReal.toReal_mul, ENNReal.toReal_ofReal hw, toReal_eNorm,
      norm_smul, Complex.norm_of_nonneg hw])⟩ : lp (fun _ : d → ℤ => E) 2)

@[simp] lemma coef_ofCoef {c : (d → ℤ) → E} (h : ∑' n, wt s c n ^ 2 ≠ ⊤) :
    coef (ofCoef s c h) = c := by
  funext n
  show ((w n ^ (-s) : ℝ) : ℂ) • ((w n ^ s : ℝ) : ℂ) • c n = c n
  rw [smul_smul, ← Complex.ofReal_mul, ← Real.rpow_add (w_pos n)]
  simp

/-! ## Fourier multipliers -/

lemma mult_bound (μ : (d → ℤ) → ℂ) {C : ℝ} (hμ : ∀ n, ‖μ n‖ * w n ^ t ≤ C * w n ^ s)
    (u : H d E s) :
    ∑' n, wt t (fun n => μ n • coef u n) n ^ 2 ≤ (ENNReal.ofReal C * ‖u‖ₑ) ^ 2 := by
  have h0 : 0 ≤ C := by
    have h1 : 0 < w (0 : d → ℤ) ^ s := Real.rpow_pos_of_pos (w_pos _) _
    have := (mul_nonneg (norm_nonneg (μ 0)) (Real.rpow_nonneg (w_pos 0).le t)).trans (hμ 0)
    exact nonneg_of_mul_nonneg_left this h1
  rw [mul_pow, enorm_sq, ← ENNReal.tsum_mul_left]
  refine tsum_le_tsum fun n => ?_
  simp only
  rw [← mul_pow]
  gcongr
  rw [wt, wt, eNorm_smul, ← mul_assoc, ← mul_assoc, ← ENNReal.ofReal_mul h0]
  gcongr
  rw [← ofReal_norm, ← ENNReal.ofReal_mul (Real.rpow_nonneg (w_pos n).le _), mul_comm]
  exact ENNReal.ofReal_le_ofReal (hμ n)

/-- The Fourier multiplier with symbol `μ`, `|μ(n)| w(n)^t ≤ C w(n)^s`, from `H^s` to `H^t`. -/
noncomputable def mult (μ : (d → ℤ) → ℂ) (C : ℝ) (hμ : ∀ n, ‖μ n‖ * w n ^ t ≤ C * w n ^ s) :
    H d E s →L[ℂ] H d E t :=
  LinearMap.mkContinuous
    { toFun := fun u => ofCoef t (fun n => μ n • coef u n)
        ((mult_bound μ hμ u).trans_lt (by finiteness)).ne
      map_add' := fun u v => by ext n; simp
      map_smul' := fun c u => by ext n; simp [smul_comm c] } C fun u => by
    have h0 : 0 ≤ C := by
      have h1 : 0 < w (0 : d → ℤ) ^ s := Real.rpow_pos_of_pos (w_pos _) _
      have := (mul_nonneg (norm_nonneg (μ 0)) (Real.rpow_nonneg (w_pos 0).le t)).trans (hμ 0)
      exact nonneg_of_mul_nonneg_left this h1
    refine norm_le_of (by positivity) ?_
    rw [ENNReal.ofReal_mul h0, ofReal_norm]
    simpa using mult_bound μ hμ u

@[simp] lemma coef_mult (μ : (d → ℤ) → ℂ) (C : ℝ) (hμ : ∀ n, ‖μ n‖ * w n ^ t ≤ C * w n ^ s)
    (u : H d E s) (n : d → ℤ) : coef (mult μ C hμ u) n = μ n • coef u n :=
  congrFun (coef_ofCoef ((mult_bound μ hμ u).trans_lt (by finiteness)).ne) n

/-! ## Bilinear operators -/

/-- `(∑ w(n)^{-2ρ})^{1/2}`. -/
noncomputable def SS (d : Type*) [Fintype d] (ρ : ℝ) : ℝ := √(∑' n : d → ℤ, (w n ^ (-ρ)) ^ 2)

lemma SS_nonneg : 0 ≤ SS d ρ := Real.sqrt_nonneg _

/-- The condition on the kernel `κ` for boundedness `H^{s₁} × H^{s₂} → H^{s₀}`. -/
def Ker (κ : (d → ℤ) → (d → ℤ) → ℂ) (s₁ s₂ s₀ ρ C : ℝ) : Prop :=
  0 ≤ C ∧ (Fintype.card d : ℝ) < 2 * ρ ∧ ∀ m l, w (m + l) ^ s₀ * ‖κ m l‖
    ≤ C * (w m ^ (-ρ) + w l ^ (-ρ)) * (w m ^ s₁ * w l ^ s₂)

variable {κ : (d → ℤ) → (d → ℤ) → ℂ} {C : ℝ}

lemma bil_bound (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C) (u : H d E s₁) (v : H d F s₂) :
    ∑' n, (ENNReal.ofReal (w n ^ s₀) *
        ∑' m, ‖κ m (n - m) • M (coef u m) (coef v (n - m))‖ₑ) ^ 2
      ≤ ENNReal.ofReal (2 * C * ‖M‖ * SS d ρ * ‖u‖ * ‖v‖) ^ 2 := by
  obtain ⟨hC, hρ, hκ⟩ := hκ
  set φ : (d → ℤ) → ℝ≥0∞ := fun n => ENNReal.ofReal (w n ^ (-ρ)) with hφ
  have hw : ∀ (n : d → ℤ) (r : ℝ), 0 ≤ w n ^ r := fun n r => Real.rpow_nonneg (w_pos n).le r
  have h1 : ∀ n m, ENNReal.ofReal (w n ^ s₀) * ‖κ m (n - m) • M (coef u m) (coef v (n - m))‖ₑ
      ≤ ENNReal.ofReal (C * ‖M‖) *
        ((φ m + φ (n - m)) * (wt s₁ (coef u) m * wt s₂ (coef v) (n - m))) := fun n m => by
    have h2 := hκ m (n - m)
    rw [add_sub_cancel] at h2
    have h3 := M.le_opNorm₂ (coef u m) (coef v (n - m))
    have h4 : w n ^ s₀ * ‖κ m (n - m) • M (coef u m) (coef v (n - m))‖ ≤ (C * ‖M‖) *
        ((w m ^ (-ρ) + w (n - m) ^ (-ρ)) * ((w m ^ s₁ * ‖coef u m‖) *
          (w (n - m) ^ s₂ * ‖coef v (n - m)‖))) := by
      rw [norm_smul, ← mul_assoc]
      refine (mul_le_mul h2 h3 (norm_nonneg _) ((mul_nonneg (hw _ _) (norm_nonneg _)).trans h2)).trans
        (le_of_eq (by ring))
    have h5 := ENNReal.ofReal_le_ofReal h4
    rw [ENNReal.ofReal_mul (hw _ _), ofReal_norm, ENNReal.ofReal_mul (by positivity),
      ENNReal.ofReal_mul (add_nonneg (hw _ _) (hw _ _)), ENNReal.ofReal_add (hw _ _) (hw _ _),
      ENNReal.ofReal_mul (mul_nonneg (hw _ _) (norm_nonneg _)), ENNReal.ofReal_mul (hw _ _),
      ENNReal.ofReal_mul (hw _ _), ofReal_norm, ofReal_norm] at h5
    exact h5
  have hS : ∑' m : d → ℤ, φ m ^ 2 = ENNReal.ofReal (SS d ρ) ^ 2 := by
    rw [← ENNReal.ofReal_pow SS_nonneg, SS, Real.sq_sqrt (tsum_nonneg fun n => by positivity),
      ENNReal.ofReal_tsum_of_nonneg (fun n => by positivity) (summable_w hρ)]
    exact tsum_congr fun n => (ENNReal.ofReal_pow (hw _ _) 2).symm
  calc _ ≤ ∑' n, (ENNReal.ofReal (C * ‖M‖) * ∑' m, (φ m + φ (n - m)) *
          (wt s₁ (coef u) m * wt s₂ (coef v) (n - m))) ^ 2 := by
        refine tsum_le_tsum fun n => ?_
        simp only
        refine pow_le_pow_left ?_ 2
        rw [← ENNReal.tsum_mul_left, ← ENNReal.tsum_mul_left]
        exact tsum_le_tsum (h1 n)
    _ ≤ ENNReal.ofReal (C * ‖M‖) ^ 2 * (4 * (∑' m : d → ℤ, φ m ^ 2) *
          ((∑' m, wt s₁ (coef u) m ^ 2) * ∑' m, wt s₂ (coef v) m ^ 2)) := by
        simp only [mul_pow (ENNReal.ofReal (C * ‖M‖))]
        rw [ENNReal.tsum_mul_left]
        gcongr
        exact conv_sq_le _ _ _
    _ = _ := by
        have h0 := SS_nonneg (d := d) (ρ := ρ)
        have hK : 0 ≤ C * ‖M‖ := by positivity
        rw [hS, ← enorm_sq, ← enorm_sq, show 2 * C * ‖M‖ * SS d ρ * ‖u‖ * ‖v‖
          = 2 * (C * ‖M‖) * SS d ρ * ‖u‖ * ‖v‖ by ring]
        generalize C * ‖M‖ = K at hK
        rw [ENNReal.ofReal_mul (p := 2 * K * SS d ρ * ‖u‖) (by positivity),
          ENNReal.ofReal_mul (p := 2 * K * SS d ρ) (by positivity),
          ENNReal.ofReal_mul (p := 2 * K) (by positivity), ENNReal.ofReal_mul zero_le_two,
          ofReal_norm, ofReal_norm, ENNReal.ofReal_ofNat]
        ring

/-- The sum that defines the `n`-th coefficient converges absolutely. -/
lemma bil_summable [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C)
    (u : H d E s₁) (v : H d F s₂) (n : d → ℤ) :
    Summable fun m => κ m (n - m) • M (coef u m) (coef v (n - m)) := by
  refine Summable.of_eNorm fun h => ?_
  have h1 := (le_tsum _ n).trans (bil_bound M hκ u v)
  rw [h, ENNReal.mul_top (by simpa using Real.rpow_pos_of_pos (w_pos n) s₀)] at h1
  simp at h1

lemma bil_bound' (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C) (u : H d E s₁) (v : H d F s₂) :
    ∑' n, wt s₀ (fun n => ∑' m, κ m (n - m) • M (coef u m) (coef v (n - m))) n ^ 2
      ≤ ENNReal.ofReal (2 * C * ‖M‖ * SS d ρ * ‖u‖ * ‖v‖) ^ 2 :=
  (tsum_le_tsum fun n => by
    simp only [wt]; gcongr; exact eNorm_tsum_le_tsum_eNorm).trans (bil_bound M hκ u v)

/-- The bilinear operator with kernel `κ`. -/
noncomputable def bil [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C) :
    H d E s₁ →L[ℂ] H d F s₂ →L[ℂ] H d G s₀ :=
  LinearMap.mkContinuous₂
    (LinearMap.mk₂ ℂ (fun u v => ofCoef s₀ (fun n => ∑' m, κ m (n - m) •
        M (coef u m) (coef v (n - m))) ((bil_bound' M hκ u v).trans_lt (by finiteness)).ne)
      (fun u u' v => by
        ext n; simp only [coef_ofCoef, coef_add, map_add, _root_.add_apply, smul_add]
        exact (bil_summable M hκ u v n).tsum_add (bil_summable M hκ u' v n))
      (fun c u v => by
        ext n; simp only [coef_ofCoef, coef_smul, map_smul, _root_.smul_apply,
          smul_comm _ c]
        exact (bil_summable M hκ u v n).tsum_const_smul c)
      (fun u v v' => by
        ext n; simp only [coef_ofCoef, coef_add, map_add, smul_add]
        exact (bil_summable M hκ u v n).tsum_add (bil_summable M hκ u v' n))
      (fun c u v => by
        ext n; simp only [coef_ofCoef, coef_smul, map_smul, smul_comm _ c]
        exact (bil_summable M hκ u v n).tsum_const_smul c))
    (2 * C * ‖M‖ * SS d ρ) fun u v => by
      have := hκ.1
      have := SS_nonneg (d := d) (ρ := ρ)
      refine norm_le_of (by positivity) ?_
      simpa using bil_bound' M hκ u v

lemma coef_bil [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C)
    (u : H d E s₁) (v : H d F s₂) (n : d → ℤ) :
    coef (bil M hκ u v) n = ∑' m, κ m (n - m) • M (coef u m) (coef v (n - m)) :=
  congrFun (coef_ofCoef ((bil_bound' M hκ u v).trans_lt (by finiteness)).ne) n

theorem norm_bil_le [CompleteSpace G] (M : E →L[ℂ] F →L[ℂ] G) (hκ : Ker κ s₁ s₂ s₀ ρ C)
    (u : H d E s₁) (v : H d F s₂) : ‖bil M hκ u v‖ ≤ 2 * C * ‖M‖ * SS d ρ * ‖u‖ * ‖v‖ := by
  have := hκ.1
  have := SS_nonneg (d := d) (ρ := ρ)
  refine norm_le_of (by positivity) ?_
  rw [show coef (bil M hκ u v) = _ from funext (coef_bil M hκ u v)]
  exact bil_bound' M hκ u v

end H
end Sobolev
