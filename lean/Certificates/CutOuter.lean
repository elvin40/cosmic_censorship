import Certificates.ConeSwap
import Certificates.Cut

/-! # Interior labels: lower bounds of the outer integrals (SQRTS.md 3.5), for the cut at `D = 1`

Letters: `U, b, p, e, m, s₀, s₁` are `J, B, P, tail, N, S₀, S₁` at `1`. The constant `1/π²` of the report is
replaced by `27/200`, which has a short proof by completing a square. -/

open MeasureTheory Set Filter Topology intervalIntegral

namespace Certificates

/-- `∫₁^∞ s^{−(n+2)} ds = 1/(n+1)`. -/
theorem pow_int (n : ℕ) : IntegrableOn (fun s : ℝ => 1 / s ^ (n + 2)) (Ioi 1) ∧
    ∫ s in Ioi (1 : ℝ), 1 / s ^ (n + 2) = 1 / (n + 1) := by
  have d : ∀ s ∈ Ici (1 : ℝ), HasDerivAt (fun s : ℝ => -(1 / (n + 1)) * (s ^ (n + 1))⁻¹) (1 / s ^ (n + 2)) s :=
    fun s hs => by
      have hs0 : s ≠ 0 := by have : (1 : ℝ) ≤ s := hs; linarith
      refine (((hasDerivAt_pow (n + 1) s).fun_inv (pow_ne_zero _ hs0)).const_mul (-(1 / ((n : ℝ) + 1)))).congr_deriv ?_
      have : (n : ℝ) + 1 ≠ 0 := by positivity
      push_cast; field_simp; ring
  have t : Tendsto (fun s : ℝ => -(1 / ((n : ℝ) + 1)) * (s ^ (n + 1))⁻¹) atTop (𝓝 0) := by
    simpa using (tendsto_inv_atTop_zero.comp (tendsto_pow_atTop (α := ℝ) (n := n + 1) (by omega))).const_mul
      (-(1 / ((n : ℝ) + 1)))
  have nn : ∀ s ∈ Ioi (1 : ℝ), 0 ≤ 1 / s ^ (n + 2) := fun s hs => by
    have : (0 : ℝ) < s := lt_trans one_pos hs
    positivity
  refine ⟨integrableOn_Ioi_deriv_of_nonneg' d nn t, ?_⟩
  rw [integral_Ioi_of_hasDerivAt_of_nonneg' d nn t]; simp

variable {γ : ℝ → ℝ} {C : ℝ}

theorem P_mono (h : Profile γ C) : MonotoneOn (P γ) (Ioi 0) := by
  refine monotoneOn_of_deriv_nonneg (convex_Ioi 0) (fun d hd => (h.P_deriv hd).continuousAt.continuousWithinAt)
    ?_ ?_
  · intro d hd; rw [interior_Ioi] at hd; exact (h.P_deriv hd).differentiableAt.differentiableWithinAt
  · intro d hd; rw [interior_Ioi] at hd; rw [(h.P_deriv hd).deriv]; exact sq_nonneg _

/-- Cauchy–Schwarz on an interval. -/
theorem cs_int {f : ℝ → ℝ} (hf : Continuous f) {a b : ℝ} (hab : a < b) :
    (∫ t in a..b, f t) ^ 2 ≤ (b - a) * ∫ t in a..b, f t ^ 2 := by
  have d : 0 < b - a := by linarith
  set X := ∫ t in a..b, f t
  have i1 : IntervalIntegrable (fun t => f t ^ 2) volume a b := (hf.pow 2).intervalIntegrable _ _
  have i2 : IntervalIntegrable (fun t => 2 * (X / (b - a)) * f t) volume a b :=
    (continuous_const.mul hf).intervalIntegrable _ _
  have p : 0 ≤ ∫ t in a..b, (f t - X / (b - a)) ^ 2 := integral_nonneg hab.le fun _ _ => sq_nonneg _
  have e : ∫ t in a..b, (f t - X / (b - a)) ^ 2 = (∫ t in a..b, f t ^ 2) - X ^ 2 / (b - a) := by
    have : ∀ t, (f t - X / (b - a)) ^ 2 = f t ^ 2 - 2 * (X / (b - a)) * f t + (X / (b - a)) ^ 2 := fun t => by ring
    simp only [this]
    rw [integral_add (i1.sub i2) (by simp), integral_sub i1 i2, intervalIntegral.integral_const_mul]
    simp only [intervalIntegral.integral_const, smul_eq_mul]
    change _ - 2 * (X / (b - a)) * X + _ = _
    field_simp; ring
  rw [e, sub_nonneg, div_le_iff₀ d] at p
  linarith

theorem G_split (hγ : Continuous γ) (a b : ℝ) : ∫ t in a..b, γ t ^ 2 = G γ b - G γ a := by
  unfold G
  rw [eq_sub_iff_add_eq']
  exact integral_add_adjacent_intervals ((hγ.pow 2).intervalIntegrable _ _) ((hγ.pow 2).intervalIntegrable _ _)

theorem J_split (hγ : Continuous γ) (a b : ℝ) : ∫ t in a..b, γ t = J γ b - J γ a := by
  unfold J
  rw [eq_sub_iff_add_eq']
  exact integral_add_adjacent_intervals (hγ.intervalIntegrable _ _) (hγ.intervalIntegrable _ _)

/-- `(J(s) − J(1))² ≤ (s−1) e`. -/
theorem J_sq (h : Profile γ C) {s : ℝ} (hs : 1 < s) : (J γ s - J γ 1) ^ 2 ≤ (s - 1) * tail γ 1 := by
  have a := cs_int h.cont hs
  rw [J_split h.cont, G_split h.cont] at a
  refine a.trans ?_
  have : G γ s - G γ 1 ≤ tail γ 1 := by
    have := tail_nonneg h.int0 (by linarith : 0 < s); unfold tail at *; linarith
  have : 0 ≤ s - 1 := by linarith
  gcongr

/-- `E ≥ P(s) + J(s)²/s`. -/
theorem E_ge (h : Profile γ C) {s : ℝ} (hs : 0 < s) : P γ s + J γ s ^ 2 / s ≤ E γ := by
  have := tail_nonneg h.int0 hs; unfold tail at this; unfold P; linarith

/-- `P(s) ≤ p + U²(1−1/s)² + (5/3) e + (5/2)(s−1)U²/s²`. -/
theorem P_up (h : Profile γ C) {s : ℝ} (hs : 1 < s) : P γ s ≤ P γ 1 + J γ 1 ^ 2 * (1 - 1 / s) ^ 2
    + 5 / 3 * tail γ 1 + 5 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2 := by
  have s0 : 0 < s := by linarith
  set j := J γ s - J γ 1 with hj
  have a := J_sq h hs
  have b : G γ s - G γ 1 ≤ tail γ 1 := by
    have := tail_nonneg h.int0 s0; unfold tail at *; linarith
  have e : J γ s = J γ 1 + j := by rw [hj]; ring
  -- `P(s) ≤ G(s) − 2(U/s) J(s) + U²/s`
  have q : P γ s ≤ G γ s - 2 * (J γ 1 / s) * J γ s + J γ 1 ^ 2 / s := by
    have : 0 ≤ (J γ s - J γ 1) ^ 2 / s := by positivity
    have e2 : G γ s - 2 * (J γ 1 / s) * J γ s + J γ 1 ^ 2 / s - P γ s = (J γ s - J γ 1) ^ 2 / s := by
      unfold P; field_simp; ring
    linarith
  have r : -2 * (J γ 1 / s) * j ≤ 2 / 3 * tail γ 1 + 3 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2 := by
    have k : 0 < s - 1 := by linarith
    have x : -2 * (J γ 1 / s) * j ≤ 2 / 3 * (j ^ 2 / (s - 1)) + 3 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2 := by
      have : 0 ≤ (2 * j + 3 * (s - 1) * (J γ 1 / s)) ^ 2 / (6 * (s - 1)) := by positivity
      have e2 : 2 / 3 * (j ^ 2 / (s - 1)) + 3 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2 - -2 * (J γ 1 / s) * j
          = (2 * j + 3 * (s - 1) * (J γ 1 / s)) ^ 2 / (6 * (s - 1)) := by field_simp; ring
      linarith
    have y : j ^ 2 / (s - 1) ≤ tail γ 1 := by rw [div_le_iff₀ k]; linarith
    linarith
  have p1 : P γ 1 = G γ 1 - J γ 1 ^ 2 := by unfold P; simp
  have f : G γ s - 2 * (J γ 1 / s) * J γ s + J γ 1 ^ 2 / s = G γ s - 2 * J γ 1 ^ 2 / s - 2 * (J γ 1 / s) * j
      + J γ 1 ^ 2 / s := by rw [e]; field_simp; ring
  have g : J γ 1 ^ 2 * (1 - 1 / s) ^ 2 + (s - 1) * J γ 1 ^ 2 / s ^ 2 = J γ 1 ^ 2 - J γ 1 ^ 2 / s := by
    field_simp; ring
  have g2 : 5 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2
      = 3 / 2 * (s - 1) * J γ 1 ^ 2 / s ^ 2 + (s - 1) * J γ 1 ^ 2 / s ^ 2 := by ring
  have g3 : 2 * J γ 1 ^ 2 / s = 2 * (J γ 1 ^ 2 / s) := by ring
  rw [f, g3] at q
  rw [g2]
  linarith

/-! ## The bound of `N − S₀` -/

/-- `(5/3)(m − s₀) ≤ p + (3/4) U²`. -/
theorem delta_bd (hγ : Continuous γ) : 5 / 3 * (N γ 1 - S₀ γ 1) ≤ P γ 1 + 3 / 4 * J γ 1 ^ 2 := by
  set U := J γ 1 with hU
  have cJ := J_cont hγ
  let k : ℝ → ℝ := fun t => J γ t - U * t
  have ck : Continuous k := cJ.sub (continuous_const.mul continuous_id)
  have dk : ∀ t, HasDerivAt k (γ t - U) t := fun t =>
    ((J_deriv hγ t).fun_sub ((hasDerivAt_id' t).const_mul U)).congr_deriv (by ring)
  have k0 : k 0 = 0 := by simp [k, J]
  have k1 : k 1 = 0 := by simp [k, hU]
  have pv : P γ 1 = ∫ t in (0 : ℝ)..1, (γ t - U) ^ 2 := by
    have := P_var hγ one_pos; simpa [hU] using this
  have ii : ∀ {f : ℝ → ℝ}, Continuous f → IntervalIntegrable f volume 0 1 := fun hf => hf.intervalIntegrable _ _
  have cη : Continuous fun t => γ t - U := hγ.sub continuous_const
  -- claim 1: `∫ k² ≤ (27/200) p`
  have c1 : ∫ t in (0 : ℝ)..1, k t ^ 2 ≤ 27 / 200 * P γ 1 := by
    let q : ℝ → ℝ := fun t => t * (1 - t) + 1 / 50
    have q0 : ∀ t ∈ Icc (0 : ℝ) 1, 0 < q t := fun t ht => by
      have := mul_nonneg ht.1 (sub_nonneg.2 ht.2); simp only [q]; linarith
    have cq : Continuous q := by simp only [q]; fun_prop
    have u01 : uIcc (0 : ℝ) 1 = Icc 0 1 := uIcc_of_le zero_le_one
    have d : ∀ t ∈ uIcc (0 : ℝ) 1, HasDerivAt (fun t => k t ^ 2 * ((2 * t - 1) / q t))
        ((γ t - U + k t * ((2 * t - 1) / q t)) ^ 2 - (γ t - U) ^ 2 + 2 * k t ^ 2 / q t) t := fun t ht => by
      rw [u01] at ht
      have hq := (q0 t ht).ne'
      have dq : HasDerivAt q (1 - 2 * t) t :=
        (((hasDerivAt_id' t).fun_mul ((hasDerivAt_id' t).const_sub 1)).add_const (1 / 50)).congr_deriv (by ring)
      have dn : HasDerivAt (fun t : ℝ => 2 * t - 1) 2 t :=
        (((hasDerivAt_id' t).const_mul 2).sub_const 1).congr_deriv (by ring)
      refine (((dk t).fun_pow 2).fun_mul (dn.fun_div dq hq)).congr_deriv ?_
      push_cast; field_simp; simp only [q]; ring
    have cφ : ContinuousOn (fun t => (2 * t - 1) / q t) (uIcc 0 1) :=
      (by fun_prop : Continuous fun t : ℝ => 2 * t - 1).continuousOn.div cq.continuousOn
        fun t ht => (q0 t (u01 ▸ ht)).ne'
    have i1 : IntervalIntegrable (fun t => (γ t - U + k t * ((2 * t - 1) / q t)) ^ 2) volume 0 1 :=
      ((cη.continuousOn.add (ck.continuousOn.mul cφ)).pow 2).intervalIntegrable
    have i2 : IntervalIntegrable (fun t => (γ t - U) ^ 2) volume 0 1 := ii (cη.pow 2)
    have i3 : IntervalIntegrable (fun t => 2 * k t ^ 2 / q t) volume 0 1 :=
      ((continuous_const.mul (ck.pow 2)).continuousOn.div cq.continuousOn
        fun t ht => (q0 t (u01 ▸ ht)).ne').intervalIntegrable
    have f := integral_eq_sub_of_hasDerivAt d ((i1.sub i2).add i3)
    rw [integral_add (i1.sub i2) i3, integral_sub i1 i2, k0, k1, ← pv] at f
    have p1 : 0 ≤ ∫ t in (0 : ℝ)..1, (γ t - U + k t * ((2 * t - 1) / q t)) ^ 2 :=
      integral_nonneg zero_le_one fun _ _ => sq_nonneg _
    have p2 : ∫ t in (0 : ℝ)..1, 200 / 27 * k t ^ 2 ≤ ∫ t in (0 : ℝ)..1, 2 * k t ^ 2 / q t := by
      refine integral_mono_on zero_le_one (ii (continuous_const.mul (ck.pow 2))) i3 fun t ht => ?_
      have hq := q0 t ht
      have qm : q t ≤ 27 / 100 := by simp only [q]; nlinarith [sq_nonneg (t - 1 / 2)]
      rw [le_div_iff₀ hq]
      have := sq_nonneg (k t); nlinarith
    rw [intervalIntegral.integral_const_mul] at p2
    norm_num at f
    linarith
  -- claim 2: `p + 4λy + (4/45)λ² ≥ 0`, `y = ∫ t k`
  set y := ∫ t in (0 : ℝ)..1, t * k t with hy
  have cE : Continuous fun t => (t ^ 2 - 1 / 3) * (γ t - U) := by fun_prop
  have iE : IntervalIntegrable (fun t => (t ^ 2 - 1 / 3) * (γ t - U)) volume 0 1 := ii cE
  have iη2 : IntervalIntegrable (fun t => (γ t - U) ^ 2) volume 0 1 := ii (cη.pow 2)
  have ik2 : IntervalIntegrable (fun t => k t ^ 2) volume 0 1 := ii (ck.pow 2)
  have iη : IntervalIntegrable (fun t => γ t - U) volume 0 1 := ii cη
  have t2 : ∫ t in (0 : ℝ)..1, (t ^ 2 - 1 / 3) * (γ t - U) = -2 * y := by
    have d : ∀ t ∈ uIcc (0 : ℝ) 1, HasDerivAt (fun t => (t ^ 2 - 1 / 3) * k t)
        ((t ^ 2 - 1 / 3) * (γ t - U) + 2 * (t * k t)) t := fun t _ =>
      ((((hasDerivAt_id' t).fun_pow 2).sub_const (1 / 3)).fun_mul (dk t)).congr_deriv (by push_cast; ring)
    have i1 := iE
    have i2 : IntervalIntegrable (fun t => 2 * (t * k t)) volume 0 1 := ii (continuous_const.mul (continuous_id.mul ck))
    have f := integral_eq_sub_of_hasDerivAt d (i1.add i2)
    rw [integral_add i1 i2, intervalIntegral.integral_const_mul, k0, k1] at f
    simp only [mul_zero, sub_zero] at f
    change _ = _
    linarith
  have c2 : ∀ l : ℝ, 0 ≤ P γ 1 + 4 * l * y + 4 / 45 * l ^ 2 := fun l => by
    have n : 0 ≤ ∫ t in (0 : ℝ)..1, ((γ t - U) - l * (t ^ 2 - 1 / 3)) ^ 2 :=
      integral_nonneg zero_le_one fun _ _ => sq_nonneg _
    have x : ∀ t, ((γ t - U) - l * (t ^ 2 - 1 / 3)) ^ 2 = (γ t - U) ^ 2 - 2 * l * ((t ^ 2 - 1 / 3) * (γ t - U))
        + l ^ 2 * (t ^ 2 - 1 / 3) ^ 2 := fun t => by ring
    have i1 := iη2
    have i2 := iE
    have i3 : IntervalIntegrable (fun t : ℝ => (t ^ 2 - 1 / 3) ^ 2) volume 0 1 := ii (by fun_prop)
    simp only [x] at n
    rw [integral_add (i1.sub (i2.const_mul _)) (i3.const_mul _), integral_sub i1 (i2.const_mul _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul] at n
    have e3 : ∫ t in (0 : ℝ)..1, (t ^ 2 - 1 / 3) ^ 2 = 4 / 45 := by
      have : ∀ t : ℝ, (t ^ 2 - 1 / 3) ^ 2 = t ^ 4 - 2 / 3 * t ^ 2 + 1 / 9 := fun t => by ring
      simp only [this]
      rw [integral_add (ii (by fun_prop)) (by simp), integral_sub (ii (by fun_prop)) (ii (by fun_prop)),
        intervalIntegral.integral_const_mul, integral_pow, integral_pow]
      norm_num
    have e1 : ∫ t in (0 : ℝ)..1, (γ t - U) ^ 2 = P γ 1 := pv.symm
    change 0 ≤ (∫ t in (0 : ℝ)..1, (γ t - U) ^ 2) - 2 * l * (∫ t in (0 : ℝ)..1, (t ^ 2 - 1 / 3) * (γ t - U))
      + l ^ 2 * _ at n
    rw [e1, t2, e3] at n
    linarith
  -- claim 3
  have e1 : ∫ t in (0 : ℝ)..1, t ^ 2 = 1 / 3 := by rw [integral_pow]; norm_num
  have cN : N γ 1 = U ^ 2 / 3 + 2 * U * y + ∫ t in (0 : ℝ)..1, k t ^ 2 := by
    have x : ∀ t, J γ t ^ 2 = U ^ 2 * t ^ 2 + 2 * U * (t * k t) + k t ^ 2 := fun t => by simp only [k]; ring
    unfold N
    simp only [x]
    have i1 : IntervalIntegrable (fun t : ℝ => U ^ 2 * t ^ 2) volume 0 1 := ii (by fun_prop)
    have i2 : IntervalIntegrable (fun t => 2 * U * (t * k t)) volume 0 1 := ii (continuous_const.mul (continuous_id.mul ck))
    rw [integral_add (i1.add i2) ik2, integral_add i1 i2, intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul, e1]
    ring
  have cS : U ^ 2 / 3 - 4 * U * y ≤ S₀ γ 1 := by
    have m0 : ∫ t in (0 : ℝ)..1, (γ t - U) = 0 := by
      have := integral_eq_sub_of_hasDerivAt (a := 0) (b := 1) (fun t _ => dk t) (ii cη)
      rw [this, k0, k1, sub_zero]
    have i1 := iE
    have t3 : ∫ t in (0 : ℝ)..1, (U ^ 2 * t ^ 2 + 2 * U * ((t ^ 2 - 1 / 3) * (γ t - U)) + 2 / 3 * U * (γ t - U))
        = U ^ 2 / 3 - 4 * U * y := by
      have j1 : IntervalIntegrable (fun t : ℝ => U ^ 2 * t ^ 2) volume 0 1 := ii (by fun_prop)
      have j2 : IntervalIntegrable (fun t => 2 * U * ((t ^ 2 - 1 / 3) * (γ t - U))) volume 0 1 := i1.const_mul _
      have j3 : IntervalIntegrable (fun t => 2 / 3 * U * (γ t - U)) volume 0 1 := iη.const_mul _
      rw [integral_add (j1.add j2) j3, integral_add j1 j2, intervalIntegral.integral_const_mul,
        intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, e1, t2, m0]
      ring
    rw [← t3]
    unfold S₀
    refine integral_mono_on zero_le_one (ii (by fun_prop)) (ii (by fun_prop)) fun t _ => ?_
    have : 0 ≤ (t * (γ t - U)) ^ 2 := sq_nonneg _
    nlinarith
  have l : 0 ≤ P γ 1 - 27 / 2 * (U * y) + 81 / 80 * U ^ 2 := by
    have := c2 (-(27 / 8) * U); linarith
  have p0 := P_nonneg hγ one_pos
  rw [cN]
  linarith

/-! ## The two forms in `U, b` -/

theorem mom1 (hγ : Continuous γ) (d : ℝ) : ∫ t in (0 : ℝ)..d, t * γ t = d * J γ d - B γ d := by
  have c1 : Continuous fun t => t * γ t := by fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => t * J γ t - B γ t)
    (fun t _ => (((hasDerivAt_id' t).fun_mul (J_deriv hγ t)).fun_sub (B_deriv hγ t)).congr_deriv
      (by ring)) (c1.intervalIntegrable _ _)]
  simp [B]

/-- `2p + 2s₁ − b²/8 − Ub ≥ 0` and `2p + 2s₁ − b²/8 ≥ 0`. -/
theorem forms_bd (hγ : Continuous γ) : 0 ≤ 2 * P γ 1 + 2 * S₁ γ 1 - B γ 1 ^ 2 / 8 - J γ 1 * B γ 1 ∧
    0 ≤ 2 * P γ 1 + 2 * S₁ γ 1 - B γ 1 ^ 2 / 8 := by
  set U := J γ 1; set b := B γ 1
  have ii : ∀ {f : ℝ → ℝ}, Continuous f → IntervalIntegrable f volume 0 1 := fun hf => hf.intervalIntegrable _ _
  have p1 : P γ 1 = G γ 1 - U ^ 2 := by unfold P; simp [U]
  have key : ∀ α β : ℝ, 0 ≤ 2 * G γ 1 + 2 * S₁ γ 1 - 2 * α * U - 2 * β * (U - b)
      + (3 / 8 * α ^ 2 + 1 / 3 * α * β + 5 / 48 * β ^ 2) := fun α β => by
    have n : 0 ≤ ∫ t in (0 : ℝ)..1, ((2 + 2 * t) * γ t ^ 2 - 2 * (α + β * t) * γ t
        + (α + β * t) ^ 2 * (1 / 2 - t / 4)) := by
      refine integral_nonneg zero_le_one fun t ht => ?_
      have w : 1 ≤ (2 + 2 * t) * (1 / 2 - t / 4) := by nlinarith [mul_nonneg ht.1 (sub_nonneg.2 ht.2)]
      have v : 0 < 2 + 2 * t := by linarith [ht.1]
      have s : 0 ≤ ((2 + 2 * t) * γ t - (α + β * t)) ^ 2 := sq_nonneg _
      have z : 0 ≤ (2 + 2 * t) * ((2 + 2 * t) * γ t ^ 2 - 2 * (α + β * t) * γ t
          + (α + β * t) ^ 2 * (1 / 2 - t / 4)) := by
        have := mul_nonneg (sq_nonneg (α + β * t)) (sub_nonneg.2 w)
        nlinarith
      exact nonneg_of_mul_nonneg_right z v
    have x : ∀ t, (2 + 2 * t) * γ t ^ 2 - 2 * (α + β * t) * γ t + (α + β * t) ^ 2 * (1 / 2 - t / 4)
        = 2 * γ t ^ 2 + 2 * (t * γ t ^ 2) - 2 * α * γ t - 2 * β * (t * γ t)
          + (α + β * t) ^ 2 * (1 / 2 - t / 4) := fun t => by ring
    simp only [x] at n
    have i1 : IntervalIntegrable (fun t => 2 * γ t ^ 2) volume 0 1 := ii (by fun_prop)
    have i2 : IntervalIntegrable (fun t => 2 * (t * γ t ^ 2)) volume 0 1 := ii (by fun_prop)
    have i3 : IntervalIntegrable (fun t => 2 * α * γ t) volume 0 1 := ii (by fun_prop)
    have i4 : IntervalIntegrable (fun t => 2 * β * (t * γ t)) volume 0 1 := ii (by fun_prop)
    have i5 : IntervalIntegrable (fun t : ℝ => (α + β * t) ^ 2 * (1 / 2 - t / 4)) volume 0 1 := ii (by fun_prop)
    have e5 : ∫ t in (0 : ℝ)..1, (α + β * t) ^ 2 * (1 / 2 - t / 4) = 3 / 8 * α ^ 2 + 1 / 3 * α * β + 5 / 48 * β ^ 2 := by
      have d : ∀ t ∈ uIcc (0 : ℝ) 1, HasDerivAt (fun t : ℝ => α ^ 2 * (t / 2 - t ^ 2 / 8)
          + 2 * α * β * (t ^ 2 / 4 - t ^ 3 / 12) + β ^ 2 * (t ^ 3 / 6 - t ^ 4 / 16))
          ((α + β * t) ^ 2 * (1 / 2 - t / 4)) t := fun t _ => by
        have i := hasDerivAt_id' t
        refine ((((i.div_const 2).fun_sub ((i.fun_pow 2).div_const 8)).const_mul (α ^ 2)).fun_add
          ((((i.fun_pow 2).div_const 4).fun_sub ((i.fun_pow 3).div_const 12)).const_mul (2 * α * β))).fun_add
          ((((i.fun_pow 3).div_const 6).fun_sub ((i.fun_pow 4).div_const 16)).const_mul (β ^ 2)) |>.congr_deriv ?_
        push_cast; ring
      rw [integral_eq_sub_of_hasDerivAt d i5]; ring
    rw [integral_add (((i1.add i2).sub i3).sub i4) i5, integral_sub ((i1.add i2).sub i3) i4,
      integral_sub (i1.add i2) i3, integral_add i1 i2] at n
    simp only [intervalIntegral.integral_const_mul] at n
    rw [mom1 hγ 1, e5, one_mul] at n
    exact n
  have k := key ((192 * b - 72 * U) / 13) ((240 * U - 432 * b) / 13)
  rw [p1]
  constructor
  · nlinarith [sq_nonneg (284 * U - 493 * b), sq_nonneg b]
  · nlinarith [sq_nonneg (284 * U - 480 * b), sq_nonneg b, sq_nonneg (U - b), sq_nonneg U]

/-! ## The outer integral -/

/-- The outer integral of SQRTS.md 3.4, `F₀ + aF₁ + a²F₂` on `(D,∞)`. -/
noncomputable def OO (γ : ℝ → ℝ) (a D : ℝ) : ℝ := ∫ s in Ioi D, P γ s / s ^ 2 *
  ((S₀ γ D + D ^ 2 * tail γ D - N γ D)
    + a * (2 * S₁ γ D + 2 * D * tail γ D - 2 * J γ s * B γ D / s + D * P γ s)
    + a ^ 2 * (E γ - P γ s / 2 - D * J γ s ^ 2 / s ^ 2 + D * P γ s / s))

/-- Weighted integrals over `(1,∞)`. -/
theorem wi (h : Profile γ C) {X : ℝ → ℝ} {x : ℝ} (hX : ContinuousOn X (Ioi 0)) (hx : ∀ s, 1 < s → |X s| ≤ x) :
    IntegrableOn (fun s => P γ s / s ^ 2 * X s) (Ioi 1) := by
  have sub : Ioi (1 : ℝ) ⊆ Ioi 0 := Ioi_subset_Ioi zero_le_one
  have hc : ContinuousOn (fun s => P γ s / s ^ 2 * X s) (Ioi 1) :=
    ((((P_cont h.cont).mono sub).div (continuousOn_id.pow 2) fun s hs => pow_ne_zero 2
      (ne_of_gt (lt_trans one_pos hs))).mul (hX.mono sub))
  refine ((pow_int 0).1.const_mul (C ^ 2 * x)).mono' (hc.aestronglyMeasurable measurableSet_Ioi)
    ((ae_restrict_iff' measurableSet_Ioi).2 (Eventually.of_forall fun s (hs : 1 < s) => ?_))
  have s0 : 0 < s := by linarith
  have a := (h.P_abs s0).trans (h.G_le s0.le)
  have b := hx s hs
  rw [Real.norm_eq_abs, abs_mul, abs_div, abs_of_pos (by positivity : 0 < s ^ 2)]
  calc _ ≤ C ^ 2 / s ^ 2 * x := by gcongr
    _ = _ := by ring

theorem outer_zero (h : Profile γ C) (hN : 0 ≤ P γ 1) :
    (N γ 1 ≤ S₀ γ 1 → (S₀ γ 1 - N γ 1) * P γ 1 ≤ (S₀ γ 1 + tail γ 1 - N γ 1) * ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2) ∧
    (S₀ γ 1 ≤ N γ 1 → (S₀ γ 1 - N γ 1) * (P γ 1 + 3 / 4 * J γ 1 ^ 2)
      ≤ (S₀ γ 1 + tail γ 1 - N γ 1) * ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2) := by
  have iW : IntegrableOn (fun s => P γ s / s ^ 2) (Ioi 1) := by
    have := wi h (X := fun _ => 1) (x := 1) continuousOn_const (by simp)
    simpa using this
  have e0 := tail_nonneg h.int0 one_pos
  set W := ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2 with hW
  obtain ⟨j0, v0⟩ := pow_int 0
  obtain ⟨j1, v1⟩ := pow_int 1
  obtain ⟨j2, v2⟩ := pow_int 2
  norm_num at v0 v1 v2 j0 j1 j2
  have lo : P γ 1 ≤ W := by
    have := setIntegral_mono_on (j0.const_mul (P γ 1)) iW measurableSet_Ioi fun s (hs : 1 < s) => by
      have s0 : 0 < s := by linarith
      have := P_mono h (mem_Ioi.2 one_pos) (mem_Ioi.2 s0) hs.le
      rw [← div_eq_mul_inv]; gcongr
    rwa [MeasureTheory.integral_const_mul, v0, mul_one] at this
  have W0 : 0 ≤ W := hN.trans lo
  have hi : W ≤ P γ 1 + 5 / 3 * tail γ 1 + 3 / 4 * J γ 1 ^ 2 := by
    have q := ((j0.const_mul (P γ 1 + 5 / 3 * tail γ 1 + J γ 1 ^ 2)).add (j1.const_mul (1 / 2 * J γ 1 ^ 2))).sub
      (j2.const_mul (3 / 2 * J γ 1 ^ 2))
    have := setIntegral_mono_on iW q measurableSet_Ioi fun s (hs : 1 < s) => by
      have s0 : 0 < s := by linarith
      simp only [Pi.add_apply, Pi.sub_apply]
      have u := P_up h hs
      rw [div_le_iff₀ (by positivity)]
      refine u.trans_eq ?_
      field_simp; ring
    have q1 := MeasureTheory.integral_sub ((j0.const_mul (P γ 1 + 5 / 3 * tail γ 1 + J γ 1 ^ 2)).add
      (j1.const_mul (1 / 2 * J γ 1 ^ 2))) (j2.const_mul (3 / 2 * J γ 1 ^ 2))
    have q2 := MeasureTheory.integral_add (j0.const_mul (P γ 1 + 5 / 3 * tail γ 1 + J γ 1 ^ 2))
      (j1.const_mul (1 / 2 * J γ 1 ^ 2))
    simp only [Pi.add_apply, Pi.sub_apply] at this q1
    rw [q1, q2, MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul,
      MeasureTheory.integral_const_mul, v0, v1, v2] at this
    linarith
  constructor
  · intro hc
    have a : 0 ≤ S₀ γ 1 - N γ 1 := by linarith
    calc _ ≤ (S₀ γ 1 - N γ 1) * W := by gcongr
      _ ≤ _ := by gcongr; linarith
  · intro hc
    have dl := delta_bd h.cont
    set Y := P γ 1 + 3 / 4 * J γ 1 ^ 2 with hY
    have Y0 : 0 ≤ Y := by positivity
    rcases le_total (N γ 1 - S₀ γ 1) (tail γ 1) with c | c
    · have : 0 ≤ (S₀ γ 1 + tail γ 1 - N γ 1) * W := mul_nonneg (by linarith) W0
      nlinarith
    · have x : (N γ 1 - S₀ γ 1 - tail γ 1) * W ≤ (N γ 1 - S₀ γ 1 - tail γ 1) * (Y + 5 / 3 * tail γ 1) := by
        have : 0 ≤ N γ 1 - S₀ γ 1 - tail γ 1 := by linarith
        exact mul_le_mul_of_nonneg_left (by rw [hY]; linarith) this
      have y : (N γ 1 - S₀ γ 1 - tail γ 1) * (Y + 5 / 3 * tail γ 1) ≤ (N γ 1 - S₀ γ 1) * Y := by
        have : tail γ 1 * (5 / 3 * (N γ 1 - S₀ γ 1)) ≤ tail γ 1 * Y := by gcongr
        nlinarith [mul_nonneg e0 e0]
      nlinarith

theorem outer_first (h : Profile γ C) :
    P γ 1 * (P γ 1 + 2 * S₁ γ 1 - B γ 1 ^ 2 / 8 - J γ 1 * B γ 1)
      ≤ ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2 * (2 * S₁ γ 1 + 2 * tail γ 1 - 2 * J γ s * B γ 1 / s + P γ s) := by
  have hC := h.C_nonneg
  have p0 := P_nonneg h.cont one_pos
  have e0 := tail_nonneg h.int0 one_pos
  have cP := P_cont h.cont
  have cJ := (J_cont h.cont).continuousOn (s := Ioi 0)
  have iF : IntegrableOn (fun s => P γ s / s ^ 2 * (2 * S₁ γ 1 + 2 * tail γ 1 - 2 * J γ s * B γ 1 / s + P γ s)) (Ioi 1) := by
    refine wi h (x := |2 * S₁ γ 1 + 2 * tail γ 1| + 2 * C * |B γ 1| + C ^ 2)
      ((continuousOn_const.sub (((continuousOn_const.mul cJ).mul continuousOn_const).div continuousOn_id
        fun s hs => ne_of_gt hs)).add cP) fun s hs => ?_
    have s0 : 0 < s := by linarith
    refine (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add le_rfl ?_))
      ((h.P_abs s0).trans (h.G_le s0.le)))
    rw [abs_div, abs_mul, abs_mul, abs_two, abs_of_pos s0]
    refine (div_le_self (by positivity) hs.le).trans ?_
    have := h.J_le s0.le; gcongr
  obtain ⟨f1, f2⟩ := forms_bd h.cont
  set U := J γ 1; set b := B γ 1; set p := P γ 1; set s₁ := S₁ γ 1; set e := tail γ 1
  set G0 := 2 * p + 2 * s₁ - b ^ 2 / 8 with hG0
  -- pointwise bound of the bracket
  have br : ∀ s, 1 < s → P γ s * (P γ s + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s))
      ≤ P γ s * (2 * s₁ + 2 * e - 2 * J γ s * b / s + P γ s) := fun s hs => by
    have s0 : 0 < s := by linarith
    have k : 0 < s - 1 := by linarith
    have a := J_sq h hs
    have q : 0 ≤ (2 * (J γ s - U) - (s - 1) * (b / s)) ^ 2 / (2 * (s - 1)) := by positivity
    have x : 2 * (J γ s - U) * b / s ≤ 2 * ((J γ s - U) ^ 2 / (s - 1)) + (s - 1) * b ^ 2 / (2 * s ^ 2) := by
      have : 2 * ((J γ s - U) ^ 2 / (s - 1)) + (s - 1) * b ^ 2 / (2 * s ^ 2) - 2 * (J γ s - U) * b / s
          = (2 * (J γ s - U) - (s - 1) * (b / s)) ^ 2 / (2 * (s - 1)) := by field_simp; ring
      linarith
    have y : (J γ s - U) ^ 2 / (s - 1) ≤ e := by rw [div_le_iff₀ k]; linarith
    have z : (s - 1) * b ^ 2 / (2 * s ^ 2) ≤ b ^ 2 / 8 := by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith [mul_nonneg (sq_nonneg b) (sq_nonneg (s - 2))]
    have w : 2 * J γ s * b / s = 2 * U * b / s + 2 * (J γ s - U) * b / s := by ring
    have : 0 ≤ P γ s := P_nonneg h.cont s0
    exact mul_le_mul_of_nonneg_left (by rw [w]; linarith) this
  -- the comparison value `f*`
  have ch : ∃ f, 0 ≤ f ∧ ∀ s, 1 < s → f * (G0 - 2 * U * b / s) ≤ (P γ s - p) * (G0 - 2 * U * b / s) := by
    have mono : ∀ s t, 0 < s → s ≤ t → P γ s ≤ P γ t := fun s t hs hst =>
      P_mono h (mem_Ioi.2 hs) (mem_Ioi.2 (hs.trans_le hst)) hst
    by_cases c : U * b ≤ 0 ∨ 0 ≤ G0 - 2 * U * b
    · refine ⟨0, le_rfl, fun s hs => ?_⟩
      have s0 : 0 < s := by linarith
      rw [zero_mul]
      refine mul_nonneg (sub_nonneg.2 (mono 1 s one_pos hs.le)) ?_
      rcases c with c | c
      · have : 2 * U * b / s ≤ 0 := div_nonpos_of_nonpos_of_nonneg (by linarith) s0.le
        linarith
      · have : 2 * U * b / s ≤ G0 := by
          rw [div_le_iff₀ s0]
          nlinarith
        linarith
    · push Not at c
      obtain ⟨c1, c2⟩ := c
      have G1' : 0 < G0 := by linarith
      set t := 2 * U * b / G0 with ht
      have t1 : 1 < t := by rw [ht, lt_div_iff₀ G1']; linarith
      have t0 : 0 < t := by linarith
      refine ⟨P γ t - p, sub_nonneg.2 (mono 1 t one_pos t1.le), fun s hs => ?_⟩
      have s0 : 0 < s := by linarith
      have eq : G0 - 2 * U * b / s = G0 * (s - t) / s := by rw [ht]; field_simp
      rw [eq, ← sub_nonneg]
      have : (P γ s - p) * (G0 * (s - t) / s) - (P γ t - p) * (G0 * (s - t) / s)
          = G0 / s * ((P γ s - P γ t) * (s - t)) := by ring
      rw [this]
      refine mul_nonneg (by positivity) ?_
      rcases le_total s t with hst | hst
      · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.2 (mono s t s0 hst)) (by linarith)
      · exact mul_nonneg (sub_nonneg.2 (mono t s t0 hst)) (by linarith)
  obtain ⟨f, f0, hf⟩ := ch
  obtain ⟨j0, v0⟩ := pow_int 0
  obtain ⟨j1, v1⟩ := pow_int 1
  norm_num at v0 v1 j0 j1
  have q := (j0.const_mul (p * (p + 2 * s₁ - b ^ 2 / 8) + f * G0)).sub (j1.const_mul (2 * (U * b) * (p + f)))
  have m := setIntegral_mono_on q iF measurableSet_Ioi fun s (hs : 1 < s) => by
    have s0 : 0 < s := by linarith
    have a := br s hs
    have c := hf s hs
    have d : p * (p + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s)) + f * (G0 - 2 * U * b / s)
        ≤ P γ s * (P γ s + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s)) := by
      have : 0 ≤ (P γ s - p) ^ 2 := sq_nonneg _
      have e : P γ s * (P γ s + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s)) = p * (p + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s))
          + (P γ s - p) * (G0 - 2 * U * b / s) + (P γ s - p) ^ 2 := by rw [hG0]; ring
      rw [e]; linarith
    have g := d.trans a
    have l : (p * (p + 2 * s₁ - b ^ 2 / 8) + f * G0) * (s ^ 2)⁻¹ - 2 * (U * b) * (p + f) * (s ^ 3)⁻¹
        = (p * (p + (2 * s₁ - b ^ 2 / 8 - 2 * U * b / s)) + f * (G0 - 2 * U * b / s)) / s ^ 2 := by
      field_simp; ring
    simp only [Pi.sub_apply]
    rw [l, div_mul_eq_mul_div]
    gcongr
  have q1 := MeasureTheory.integral_sub (j0.const_mul (p * (p + 2 * s₁ - b ^ 2 / 8) + f * G0))
    (j1.const_mul (2 * (U * b) * (p + f)))
  simp only [Pi.sub_apply] at m
  rw [q1, MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, v0, v1] at m
  refine le_trans ?_ m
  have : 0 ≤ f * (G0 - U * b) := mul_nonneg f0 (by rw [hG0]; linarith)
  nlinarith

theorem outer_second (h : Profile γ C) : P γ 1 ^ 2
    ≤ ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2 * (E γ - P γ s / 2 - J γ s ^ 2 / s ^ 2 + P γ s / s) := by
  have hC := h.C_nonneg
  have p0 := P_nonneg h.cont one_pos
  have cP := P_cont h.cont
  have cJ := (J_cont h.cont).continuousOn (s := Ioi 0)
  have ne : ∀ s ∈ Ioi (0 : ℝ), s ≠ 0 := fun s hs => ne_of_gt hs
  have iF : IntegrableOn (fun s => P γ s / s ^ 2 * (E γ - P γ s / 2 - J γ s ^ 2 / s ^ 2 + P γ s / s)) (Ioi 1) := by
    refine wi h (x := |E γ| + C ^ 2 + C ^ 2 + C ^ 2) (((continuousOn_const.sub (cP.div_const 2)).sub
      ((cJ.pow 2).div (continuousOn_id.pow 2) fun s hs => pow_ne_zero 2 (ne s hs))).add
      (cP.div continuousOn_id ne)) fun s hs => ?_
    have s0 : 0 < s := by linarith
    have a := (h.P_abs s0).trans (h.G_le s0.le)
    have b := h.J_le s0.le
    have a0 := abs_nonneg (P γ s)
    refine (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add ((abs_sub _ _).trans
      (add_le_add le_rfl ?_)) ?_)) ?_)
    · rw [abs_div, abs_two]; linarith
    · rw [abs_div, abs_pow, abs_of_pos (by positivity : 0 < s ^ 2)]
      refine (div_le_self (by positivity) (one_le_pow₀ hs.le)).trans (by gcongr)
    · rw [abs_div, abs_of_pos s0]; exact (div_le_self a0 hs.le).trans a
  obtain ⟨j0, v0⟩ := pow_int 0
  obtain ⟨j1, v1⟩ := pow_int 1
  norm_num at v0 v1 j0 j1
  have q := (j0.const_mul (P γ 1 ^ 2 / 2)).add (j1.const_mul (P γ 1 ^ 2))
  have m := setIntegral_mono_on q iF measurableSet_Ioi fun s (hs : 1 < s) => by
    have s0 : 0 < s := by linarith
    have a := E_ge h s0
    have b := P_mono h (mem_Ioi.2 one_pos) (mem_Ioi.2 s0) hs.le
    have c : J γ s ^ 2 / s ^ 2 ≤ J γ s ^ 2 / s := by
      gcongr; nlinarith
    have d : P γ s / 2 + P γ s / s ≤ E γ - P γ s / 2 - J γ s ^ 2 / s ^ 2 + P γ s / s := by linarith
    have p : 0 ≤ P γ s := p0.trans b
    calc P γ 1 ^ 2 / 2 * (s ^ 2)⁻¹ + P γ 1 ^ 2 * (s ^ 3)⁻¹ = P γ 1 / s ^ 2 * (P γ 1 / 2 + P γ 1 / s) := by
          field_simp
      _ ≤ P γ s / s ^ 2 * (P γ s / 2 + P γ s / s) := by gcongr
      _ ≤ _ := by gcongr
  have q1 := MeasureTheory.integral_add (j0.const_mul (P γ 1 ^ 2 / 2)) (j1.const_mul (P γ 1 ^ 2))
  simp only [Pi.add_apply] at m
  rw [q1, MeasureTheory.integral_const_mul, MeasureTheory.integral_const_mul, v0, v1] at m
  linarith

/-- The three lower bounds together, `D = 1`. -/
theorem outer_one (h : Profile γ C) {a : ℝ} (ha : 0 ≤ a) {L0 : ℝ}
    (h0 : L0 ≤ (S₀ γ 1 + tail γ 1 - N γ 1) * ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2) :
    L0 + a * (P γ 1 * (P γ 1 + 2 * S₁ γ 1 - B γ 1 ^ 2 / 8 - J γ 1 * B γ 1)) + a ^ 2 * P γ 1 ^ 2 ≤ OO γ a 1 := by
  have hC := h.C_nonneg
  have cP := P_cont h.cont
  have cJ := (J_cont h.cont).continuousOn (s := Ioi 0)
  have ne : ∀ s ∈ Ioi (0 : ℝ), s ≠ 0 := fun s hs => ne_of_gt hs
  have i0 : IntegrableOn (fun s => P γ s / s ^ 2) (Ioi 1) := by
    simpa using wi h (X := fun _ => 1) (x := 1) continuousOn_const (by simp)
  have i1 : IntegrableOn (fun s => P γ s / s ^ 2 * (2 * S₁ γ 1 + 2 * tail γ 1 - 2 * J γ s * B γ 1 / s + P γ s)) (Ioi 1) := by
    refine wi h (x := |2 * S₁ γ 1 + 2 * tail γ 1| + 2 * C * |B γ 1| + C ^ 2)
      ((continuousOn_const.sub (((continuousOn_const.mul cJ).mul continuousOn_const).div continuousOn_id ne)).add cP)
      fun s hs => ?_
    have s0 : 0 < s := by linarith
    refine (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add le_rfl ?_))
      ((h.P_abs s0).trans (h.G_le s0.le)))
    rw [abs_div, abs_mul, abs_mul, abs_two, abs_of_pos s0]
    refine (div_le_self (by positivity) hs.le).trans ?_
    have := h.J_le s0.le; gcongr
  have i2 : IntegrableOn (fun s => P γ s / s ^ 2 * (E γ - P γ s / 2 - J γ s ^ 2 / s ^ 2 + P γ s / s)) (Ioi 1) := by
    refine wi h (x := |E γ| + C ^ 2 + C ^ 2 + C ^ 2) (((continuousOn_const.sub (cP.div_const 2)).sub
      ((cJ.pow 2).div (continuousOn_id.pow 2) fun s hs => pow_ne_zero 2 (ne s hs))).add
      (cP.div continuousOn_id ne)) fun s hs => ?_
    have s0 : 0 < s := by linarith
    have a := (h.P_abs s0).trans (h.G_le s0.le)
    have b := h.J_le s0.le
    have a0 := abs_nonneg (P γ s)
    refine (abs_add_le _ _).trans (add_le_add ((abs_sub _ _).trans (add_le_add ((abs_sub _ _).trans
      (add_le_add le_rfl ?_)) ?_)) ?_)
    · rw [abs_div, abs_two]; linarith
    · rw [abs_div, abs_pow, abs_of_pos (by positivity : 0 < s ^ 2)]
      refine (div_le_self (by positivity) (one_le_pow₀ hs.le)).trans (by gcongr)
    · rw [abs_div, abs_of_pos s0]; exact (div_le_self a0 hs.le).trans a
  have e : OO γ a 1 = (S₀ γ 1 + tail γ 1 - N γ 1) * (∫ s in Ioi (1 : ℝ), P γ s / s ^ 2)
      + a * (∫ s in Ioi (1 : ℝ), P γ s / s ^ 2 * (2 * S₁ γ 1 + 2 * tail γ 1 - 2 * J γ s * B γ 1 / s + P γ s))
      + a ^ 2 * ∫ s in Ioi (1 : ℝ), P γ s / s ^ 2 * (E γ - P γ s / 2 - J γ s ^ 2 / s ^ 2 + P γ s / s) := by
    have q1 := MeasureTheory.integral_add ((i0.const_mul (S₀ γ 1 + tail γ 1 - N γ 1)).add (i1.const_mul a))
      (i2.const_mul (a ^ 2))
    have q2 := MeasureTheory.integral_add (i0.const_mul (S₀ γ 1 + tail γ 1 - N γ 1)) (i1.const_mul a)
    simp only [Pi.add_apply] at q1
    rw [← MeasureTheory.integral_const_mul, ← MeasureTheory.integral_const_mul,
      ← MeasureTheory.integral_const_mul, ← q2, ← q1]
    unfold OO
    congr 1; ext s; ring
  rw [e]
  have b1 := mul_le_mul_of_nonneg_left (outer_first h) ha
  have b2 := mul_le_mul_of_nonneg_left (outer_second h) (sq_nonneg a)
  linarith

/-- Scaling of the outer integral to `D = 1`. -/
theorem OO_scale (γ : ℝ → ℝ) (a : ℝ) {D : ℝ} (hD : 0 < D) :
    OO γ a D = D ^ 3 * OO (fun t => γ (D * t)) (a / D) 1 := by
  set η := fun t => γ (D * t) with hη
  have e : ∀ s, γ (D * s) = 1 * η s := fun s => by rw [one_mul]
  have hJ : ∀ s, J γ (D * s) = D * J η s := fun s => by have := scale_int e s; simpa [J] using this
  have hB : ∀ s, B γ (D * s) = D * D * B η s := fun s => scale_int hJ s
  have hN : ∀ s, N γ (D * s) = D ^ 2 * D * N η s := fun s => scale_int (fun s => by rw [hJ]; ring) s
  have h0 : ∀ s, S₀ γ (D * s) = D ^ 2 * D * S₀ η s := fun s => scale_int (fun s => by rw [e]; ring) s
  have h1 : ∀ s, S₁ γ (D * s) = D * D * S₁ η s := fun s => scale_int (fun s => by rw [e]; ring) s
  have hG : ∀ s, G γ (D * s) = D * G η s := fun s => by
    have := scale_int (k := 1) (f := fun t => γ t ^ 2) (φ := fun t => η t ^ 2) (a := D) (fun s => by rw [e]; ring) s
    simpa [G] using this
  have hE : E γ = D * E η := by
    have := scale_Ioi hD (k := 1) (f := fun t => γ t ^ 2) (φ := fun t => η t ^ 2) (fun s _ => by rw [e]; ring)
    simpa [E] using this
  have hn := hD.ne'
  have hP : ∀ s, 0 < s → P γ (D * s) = D * P η s := fun s hs => by
    unfold P; rw [hG, hJ]; field_simp
  have ht : tail γ D = D * tail η 1 := by
    have := hG 1; rw [mul_one] at this; unfold tail; rw [this, hE]; ring
  have b1 := hB 1; have n1 := hN 1; have z0 := h0 1; have z1 := h1 1
  rw [mul_one] at b1 n1 z0 z1
  unfold OO
  have cv := integral_comp_mul_left_Ioi (fun s => P γ s / s ^ 2 *
    ((S₀ γ D + D ^ 2 * tail γ D - N γ D)
      + a * (2 * S₁ γ D + 2 * D * tail γ D - 2 * J γ s * B γ D / s + D * P γ s)
      + a ^ 2 * (E γ - P γ s / 2 - D * J γ s ^ 2 / s ^ 2 + D * P γ s / s))) 1 hD
  rw [mul_one, smul_eq_mul, eq_comm, inv_mul_eq_iff_eq_mul₀ hn] at cv
  rw [cv, ← MeasureTheory.integral_const_mul, ← MeasureTheory.integral_const_mul]
  refine setIntegral_congr_fun measurableSet_Ioi fun s (hs : 1 < s) => ?_
  have s0 : 0 < s := by linarith
  rw [hP s s0, hJ, b1, n1, z0, z1, ht, hE]
  field_simp

/-- The rescaled profile is a profile. -/
theorem dil_profile (h : Profile γ C) {D : ℝ} (hD : 0 < D) :
    Profile (fun t => γ (D * t)) (C * (max 1 D⁻¹) ^ 2) where
  cont := h.cont.comp (by fun_prop)
  bound t ht := by
    have hC := h.C_nonneg
    refine (h.bound (D * t) (by positivity)).trans ?_
    have m0 : 0 < max 1 D⁻¹ := lt_max_of_lt_left one_pos
    have k : 1 + t ≤ max 1 D⁻¹ * (1 + D * t) := by
      have a := le_max_left 1 D⁻¹
      have b := le_max_right 1 D⁻¹
      have c : t ≤ max 1 D⁻¹ * (D * t) := by
        calc t = D⁻¹ * (D * t) := by field_simp
          _ ≤ _ := by gcongr
      nlinarith
    have k0 : 0 < 1 + t := by linarith
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    calc C * (1 + t) ^ 2 ≤ C * (max 1 D⁻¹ * (1 + D * t)) ^ 2 := by gcongr
      _ = _ := by ring

end Certificates
