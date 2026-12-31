import Flrw.Criterion

/-! # The anisotropic metrics `-dt² + Σ t^{2pᵢ} dxᵢ²` on `t > 0`

Calibrations by the functions `∫ √(1 + Σ kᵢ² s^{-2pᵢ}) ds - k·x` (one for each momentum `k`), and curves
that are graphs over `t`. No relation between the exponents is assumed. The metric is a vacuum solution
only for `Σ pᵢ = Σ pᵢ² = 1`, which is not possible with all `pᵢ` in `(0,1)`; so the results below concern
metrics with matter, for example a scalar field. -/

open Set Filter Topology Rigidity MeasureTheory

namespace Flrw.Gen

variable {n : ℕ}

/-- The point `(t,x)`. -/
def vc (t : ℝ) (x : Fin n → ℝ) : V n := Fin.cons t x

@[simp] theorem vc_zero (t : ℝ) (x : Fin n → ℝ) : (vc t x : V n) 0 = t := rfl
@[simp] theorem vc_succ (t : ℝ) (x : Fin n → ℝ) (i : Fin n) : (vc t x : V n) i.succ = x i := rfl

theorem vc_eta (z : V n) : vc (z 0) (fun i => z i.succ) = z := by
  funext i; refine Fin.cases rfl (fun _ => rfl) i

/-- The spatial part of the metric at time `s`. -/
noncomputable def nsq (p : Fin n → ℝ) (s : ℝ) (u : Fin n → ℝ) : ℝ := ∑ i, s ^ (2 * p i) * u i ^ 2

/-- `Σ kᵢ² s^{-2pᵢ}`. -/
noncomputable def ksq (p : Fin n → ℝ) (k : Fin n → ℝ) (s : ℝ) : ℝ := ∑ i, k i ^ 2 * s ^ (-(2 * p i))

/-- Energy of the momentum `k` at time `s`. -/
noncomputable def En (p : Fin n → ℝ) (k : Fin n → ℝ) (s : ℝ) : ℝ := √(1 + ksq p k s)

/-- **The metric** `-dt² + Σ t^{2pᵢ} dxᵢ²`. -/
noncomputable def kas (p : Fin n → ℝ) : Met n := fun z => -dt2 + ∑ i, z 0 ^ (2 * p i) •
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i.succ).smulRight
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i.succ)

theorem kas_apply (p : Fin n → ℝ) (z u v : V n) :
    kas p z u v = -(u 0 * v 0) + ∑ i, z 0 ^ (2 * p i) * (u i.succ * v i.succ) := by
  have : kas p z u v = -(u 0 * v 0) + (∑ i, z 0 ^ (2 * p i) •
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i.succ).smulRight
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) i.succ)) u v := rfl
  rw [this, _root_.sum_apply, _root_.sum_apply]
  rfl

theorem kas_self (p : Fin n → ℝ) (z v : V n) :
    kas p z v v = -(v 0 ^ 2) + nsq p (z 0) fun i => v i.succ := by
  rw [kas_apply, nsq]; simp only [sq]

theorem nsq_nonneg {p : Fin n → ℝ} {s : ℝ} (hs : 0 < s) (u : Fin n → ℝ) : 0 ≤ nsq p s u :=
  Finset.sum_nonneg fun _ _ => mul_nonneg (Real.rpow_nonneg hs.le _) (sq_nonneg _)

theorem ksq_nonneg {p : Fin n → ℝ} {s : ℝ} (hs : 0 ≤ s) (k : Fin n → ℝ) : 0 ≤ ksq p k s :=
  Finset.sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (Real.rpow_nonneg hs _)

theorem futAt_kas {p : Fin n → ℝ} {z v : V n} :
    FutAt (kas p) z v ↔ 0 < v 0 ∧ nsq p (z 0) (fun i => v i.succ) < v 0 ^ 2 := by
  rw [FutAt, kas_self]; exact and_congr_right fun _ => by constructor <;> intro h <;> linarith

theorem one_le_En {p : Fin n → ℝ} {s : ℝ} (hs : 0 ≤ s) (k : Fin n → ℝ) : 1 ≤ En p k s :=
  Real.one_le_sqrt.2 (by linarith [ksq_nonneg (p := p) hs k])

theorem En_sq {p : Fin n → ℝ} {s : ℝ} (hs : 0 ≤ s) (k : Fin n → ℝ) : En p k s ^ 2 = 1 + ksq p k s :=
  Real.sq_sqrt (by linarith [ksq_nonneg (p := p) hs k])

/-- Cauchy–Schwarz inequality between momentum and velocity. -/
theorem dot_sq_le {p : Fin n → ℝ} {s : ℝ} (hs : 0 < s) (k u : Fin n → ℝ) :
    (∑ i, k i * u i) ^ 2 ≤ ksq p k s * nsq p s u := by
  have := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => k i * s ^ (-p i)) fun i => s ^ p i * u i
  have e1 : ∀ i, k i * s ^ (-p i) * (s ^ p i * u i) = k i * u i := fun i => by
    have : s ^ (-p i) * s ^ p i = 1 := by rw [← Real.rpow_add hs]; simp
    calc _ = k i * u i * (s ^ (-p i) * s ^ p i) := by ring
      _ = _ := by rw [this, mul_one]
  have e2 : ∀ i, (k i * s ^ (-p i)) ^ 2 = k i ^ 2 * s ^ (-(2 * p i)) := fun i => by
    rw [mul_pow, ← Real.rpow_natCast (s ^ (-p i)), ← Real.rpow_mul hs.le]; congr 2; push_cast; ring
  have e3 : ∀ i, (s ^ p i * u i) ^ 2 = s ^ (2 * p i) * u i ^ 2 := fun i => by
    rw [mul_pow, ← Real.rpow_natCast (s ^ p i), ← Real.rpow_mul hs.le]; congr 2; push_cast; ring
  simp only [e1, e2, e3] at this
  exact this

/-- **Calibration inequality.** -/
theorem sqrt_le_energy {p : Fin n → ℝ} {s : ℝ} (hs : 0 < s) (k u : Fin n → ℝ) {a : ℝ} (ha : 0 < a)
    (hu : nsq p s u < a ^ 2) : √(a ^ 2 - nsq p s u) ≤ En p k s * a - ∑ i, k i * u i := by
  have h1 := dot_sq_le (p := p) hs k u
  have h2 := nsq_nonneg (p := p) hs u
  have h3 := ksq_nonneg (p := p) hs.le k
  have h4 := En_sq (p := p) hs.le k
  have h5 := one_le_En (p := p) hs.le k
  set x := √(a ^ 2 - nsq p s u) with hx
  have hx2 : x ^ 2 = a ^ 2 - nsq p s u := Real.sq_sqrt (by linarith)
  have hx0 : 0 ≤ x := Real.sqrt_nonneg _
  set c := ∑ i, k i * u i
  have key : (x + c) ^ 2 ≤ (En p k s * a) ^ 2 := by
    -- `(x·1 + c)² ≤ (x² + |u|²)(1 + |k|²)`
    have h6 : 2 * (x * c) ≤ nsq p s u + x ^ 2 * ksq p k s := by
      refine (abs_le_of_sq_le_sq' (a := 2 * (x * c)) ?_ (by positivity)).2
      nlinarith [sq_nonneg (nsq p s u - x ^ 2 * ksq p k s), mul_le_mul_of_nonneg_left h1 (sq_nonneg x)]
    rw [mul_pow, h4]; nlinarith
  linarith [(abs_le_of_sq_le_sq' key (by positivity)).2]

/-! ## Primitives -/

theorem c1_of_deriv {F f : ℝ → ℝ} (h : ∀ t, 0 < t → HasDerivAt F (f t) t)
    (hf : ContinuousOn f (Ioi 0)) {t : ℝ} (ht : 0 < t) : ContDiffAt ℝ 1 F t := by
  have h1 : ContDiffOn ℝ 1 F (Ioi 0) := by
    rw [show (1 : WithTop ℕ∞) = 0 + 1 by rfl, contDiffOn_succ_iff_deriv_of_isOpen isOpen_Ioi]
    refine ⟨fun x hx => (h x hx).differentiableAt.differentiableWithinAt, by simp, ?_⟩
    rw [contDiffOn_zero]
    exact hf.congr fun x hx => (h x hx).deriv
  exact h1.contDiffAt (Ioi_mem_nhds ht)

theorem prim_hasDerivAt {f : ℝ → ℝ} (hf : ContinuousOn f (Ioi 0)) {a : ℝ} (ha : 0 ≤ a)
    (hi : ∀ t, 0 < t → IntervalIntegrable f volume 0 t) (t : ℝ) (ht : 0 < t) :
    HasDerivAt (fun t => ∫ s in a..t, f s) (f t) t := by
  have h1 : IntervalIntegrable f volume a t := by
    rcases ha.eq_or_lt with rfl | ha
    · exact hi t ht
    · exact (hi a ha).symm.trans (hi t ht)
  exact intervalIntegral.integral_hasDerivAt_right h1
    (hf.stronglyMeasurableAtFilter isOpen_Ioi t ht) (hf.continuousAt (Ioi_mem_nhds ht))

theorem prim_hasDerivAt' {f : ℝ → ℝ} (hf : ContinuousOn f (Ioi 0)) {a : ℝ} (ha : 0 < a) (t : ℝ)
    (ht : 0 < t) : HasDerivAt (fun t => ∫ s in a..t, f s) (f t) t := by
  have h1 : IntervalIntegrable f volume a t :=
    (hf.mono fun s (hs : s ∈ uIcc a t) => (lt_min ha ht).trans_le hs.1).intervalIntegrable
  exact intervalIntegral.integral_hasDerivAt_right h1
    (hf.stronglyMeasurableAtFilter isOpen_Ioi t ht) (hf.continuousAt (Ioi_mem_nhds ht))

theorem ksq_continuousOn (p k : Fin n → ℝ) : ContinuousOn (ksq p k) (Ioi 0) :=
  continuousOn_finsetSum _ fun _ _ => continuousOn_const.mul
    (continuousOn_id.rpow_const fun _ hs => Or.inl (ne_of_gt hs))

theorem En_continuousOn (p k : Fin n → ℝ) : ContinuousOn (En p k) (Ioi 0) :=
  (continuousOn_const.add (ksq_continuousOn p k)).sqrt

section
variable {p : Fin n → ℝ} (hp : ∀ i, p i < 1)
include hp

theorem rpow_neg_integrable (i : Fin n) (t : ℝ) :
    IntervalIntegrable (fun s : ℝ => s ^ (-p i)) volume 0 t :=
  intervalIntegral.intervalIntegrable_rpow' (by linarith [hp i])

omit hp in
theorem En_le {s : ℝ} (hs : 0 < s) (k : Fin n → ℝ) : En p k s ≤ 1 + ∑ i, |k i| * s ^ (-p i) := by
  have h0 : 0 ≤ ∑ i, |k i| * s ^ (-p i) :=
    Finset.sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (Real.rpow_nonneg hs.le _)
  refine Real.sqrt_le_iff.2 ⟨by linarith, ?_⟩
  have h1 : ksq p k s ≤ (∑ i, |k i| * s ^ (-p i)) ^ 2 := by
    have := Finset.sum_sq_le_sq_sum_of_nonneg (s := Finset.univ) (f := fun i => |k i| * s ^ (-p i))
      fun i _ => mul_nonneg (abs_nonneg _) (Real.rpow_nonneg hs.le _)
    refine le_trans (le_of_eq (Finset.sum_congr rfl fun i _ => ?_)) this
    rw [mul_pow, sq_abs, ← Real.rpow_natCast (s ^ (-p i)), ← Real.rpow_mul hs.le]
    congr 2; push_cast; ring
  nlinarith

theorem En_integrable (k : Fin n → ℝ) (t : ℝ) (ht : 0 < t) :
    IntervalIntegrable (En p k) volume 0 t := by
  have h1 : IntervalIntegrable (fun s => 1 + ∑ i, |k i| * s ^ (-p i)) volume 0 t :=
    intervalIntegrable_const.add (by
      simpa only [Finset.sum_fn] using IntervalIntegrable.sum Finset.univ
        fun i _ => (rpow_neg_integrable hp i t).const_mul |k i|)
  refine h1.mono_fun ?_ ?_
  · rw [uIoc_of_le ht.le]
    exact ((En_continuousOn p k).mono fun s (hs : s ∈ Ioc 0 t) => hs.1).aestronglyMeasurable measurableSet_Ioc
  · rw [uIoc_of_le ht.le]
    filter_upwards [ae_restrict_mem measurableSet_Ioc] with s hs
    rw [En, Real.norm_of_nonneg (Real.sqrt_nonneg _), ← En]
    exact (En_le hs.1 k).trans (le_abs_self _)

end

/-- The function that calibrates the geodesics with momentum `k`. -/
noncomputable def Sk (p k : Fin n → ℝ) (z : V n) : ℝ := (∫ s in (0 : ℝ)..z 0, En p k s) - ∑ i, k i * z i.succ

/-- **Upper bound for lengths.** -/
theorem kas_length_le {p : Fin n → ℝ} (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {γ : ℝ → V n} {x y : V n}
    (h : TL (kas p) (pos n) γ x y) :
    length (kas p) (fun _ => 1) γ ≤ Sk p k y - Sk p k x := by
  let π : Fin (n + 1) → V n →L[ℝ] ℝ := fun i => ContinuousLinearMap.proj (R := ℝ) (φ := fun _ => ℝ) i
  let L : V n →L[ℝ] ℝ := ∑ i : Fin n, k i • π i.succ
  have hL : ∀ z, L z = ∑ i, k i * z i.succ := fun z => by
    simp only [L, _root_.sum_apply]; rfl
  have hSk : Sk p k = fun z => (∫ s in (0 : ℝ)..π 0 z, En p k s) - L z := by
    funext z; rw [hL]; rfl
  have hd := prim_hasDerivAt (En_continuousOn p k) le_rfl (En_integrable hp k)
  refine h.length_le (F := Sk p k) (fun t ht => ?_) (fun _ _ => zero_le_one) fun t ht v hv => ?_
  · rw [hSk]
    exact (ContDiffAt.comp (g := fun t => ∫ s in (0 : ℝ)..t, En p k s) (f := π 0) _
      (c1_of_deriv hd (En_continuousOn p k) (h.mem t ht)) (π 0).contDiff.contDiffAt).sub
      L.contDiff.contDiffAt
  · have h0 : 0 < γ t 0 := h.mem t ht
    have h1 : HasFDerivAt (fun z : V n => (∫ s in (0 : ℝ)..π 0 z, En p k s) - L z)
        (En p k (γ t 0) • π 0 - L) (γ t) :=
      (HasDerivAt.comp_hasFDerivAt (f := π 0) (γ t) (hd _ h0) (π 0).hasFDerivAt).sub L.hasFDerivAt
    have e : fderiv ℝ (Sk p k) (γ t) v = En p k (γ t 0) * v 0 - ∑ i, k i * v i.succ := by
      rw [hSk, h1.fderiv, ← hL]; rfl
    obtain ⟨h2, h3⟩ := futAt_kas.1 hv
    rw [e, one_mul, kas_self, neg_add, neg_neg, ← sub_eq_add_neg]
    exact sqrt_le_energy h0 k _ h2 h3

theorem kas_tsep_le {p : Fin n → ℝ} (hp : ∀ i, p i < 1) (k : Fin n → ℝ) {x y : V n}
    (h : ∃ γ, TL (kas p) (pos n) γ x y) : tsep (kas p) (pos n) x y ≤ Sk p k y - Sk p k x := by
  obtain ⟨γ, hγ⟩ := h
  exact sep_le ((intervalIntegral.integral_nonneg zero_le_one fun _ _ =>
    mul_nonneg zero_le_one (Real.sqrt_nonneg _)).trans (kas_length_le hp k hγ))
    fun γ hγ => kas_length_le hp k hγ

theorem kas_le_tsep {p : Fin n → ℝ} (hp : ∀ i, p i < 1) {x y : V n} {γ : ℝ → V n}
    (h : TL (kas p) (pos n) γ x y) : length (kas p) (fun _ => 1) γ ≤ tsep (kas p) (pos n) x y :=
  le_sep (fun _ hγ => kas_length_le hp 0 hγ) h

/-- Time increases along timelike curves. -/
theorem _root_.Flrw.TL.time_lt {𝔥 : Met n} {M : Set (V n)} {γ : ℝ → V n} {x y : V n} (h : TL 𝔥 M γ x y) :
    x 0 < y 0 := by
  have := h.linear_lt (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0)
    (fun _ _ v hv => hv.1) le_rfl zero_lt_one le_rfl
  rwa [h.src, h.tgt] at this

theorem tsep_eq_zero {𝔥 : Met n} {M : Set (V n)} {x y : V n} (h : y 0 ≤ x 0) : tsep 𝔥 M x y = 0 :=
  sep_eq_zero fun _ hγ => absurd hγ.time_lt (not_lt.2 h)

/-! ## Graphs over `t` -/

/-- **Curves that are graphs.** `u` is the velocity `dx/dt`. -/
theorem graph {p : Fin n → ℝ} {s₀ s₁ : ℝ} (h0 : 0 < s₀) (h1 : s₀ < s₁) (x : Fin n → ℝ)
    {u : ℝ → Fin n → ℝ} (hu : ∀ i, ContinuousOn (fun s => u s i) (Ioi 0))
    (hlt : ∀ s ∈ Icc s₀ s₁, nsq p s (u s) < 1) :
    ∃ γ, TL (kas p) (pos n) γ (vc s₀ x) (vc s₁ fun i => x i + ∫ s in s₀..s₁, u s i) ∧
      length (kas p) (fun _ => 1) γ = ∫ s in s₀..s₁, √(1 - nsq p s (u s)) := by
  have hd : 0 < s₁ - s₀ := sub_pos.2 h1
  let c : ℝ → V n := fun s => vc s fun i => x i + ∫ τ in s₀..s, u τ i
  have hc : ∀ s, 0 < s → HasDerivAt c (vc 1 (u s)) s := fun s hs => by
    refine hasDerivAt_pi.2 fun i => ?_
    refine Fin.cases (hasDerivAt_id s) (fun j => ?_) i
    exact (prim_hasDerivAt' (hu j) h0 s hs).const_add (x j)
  have hcs : ∀ s, 0 < s → ContDiffAt ℝ 1 c s := fun s hs => by
    refine contDiffAt_pi.2 fun i => ?_
    refine Fin.cases contDiffAt_id (fun j => ?_) i
    exact contDiffAt_const.add (c1_of_deriv (prim_hasDerivAt' (hu j) h0) (hu j) hs)
  let γ : ℝ → V n := fun τ => c (s₀ + (s₁ - s₀) * τ)
  have hm : ∀ τ ∈ Icc (0 : ℝ) 1, s₀ + (s₁ - s₀) * τ ∈ Icc s₀ s₁ := fun τ hτ =>
    ⟨by nlinarith [hτ.1], by nlinarith [hτ.2]⟩
  have hγd : ∀ τ ∈ Icc (0 : ℝ) 1, deriv γ τ = (s₁ - s₀) • vc 1 (u (s₀ + (s₁ - s₀) * τ)) := fun τ hτ => by
    simp only [γ]; rw [deriv_aff]; dsimp only; rw [(hc _ (h0.trans_le (hm τ hτ).1)).deriv]
  have hns : ∀ τ ∈ Icc (0 : ℝ) 1, nsq p (γ τ 0) (fun i => deriv γ τ i.succ) =
      (s₁ - s₀) ^ 2 * nsq p (s₀ + (s₁ - s₀) * τ) (u (s₀ + (s₁ - s₀) * τ)) := fun τ hτ => by
    rw [hγd τ hτ, nsq, nsq, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [γ, c, vc_zero, Pi.smul_apply, vc_succ, smul_eq_mul]; ring
  have hd0 : ∀ τ ∈ Icc (0 : ℝ) 1, deriv γ τ 0 = s₁ - s₀ := fun τ hτ => by rw [hγd τ hτ]; simp
  refine ⟨γ, ?_, ?_⟩
  · have := TL.of_smooth (g := kas p) (U := pos n) (γ := γ)
      (fun τ hτ => ContDiffAt.comp (g := c) τ (hcs _ (h0.trans_le (hm τ hτ).1)) (by fun_prop))
      (fun τ hτ => h0.trans_le (hm τ hτ).1) (fun τ hτ => futAt_kas.2 ⟨by rw [hd0 τ hτ]; exact hd, by
        rw [hns τ hτ, hd0 τ hτ]
        exact mul_lt_of_lt_one_right (by positivity) (hlt _ (hm τ hτ))⟩)
    convert this using 1
    · simp [γ, c]
    · simp [γ, c]
  · have e : ∀ τ ∈ Icc (0 : ℝ) 1, 1 * √(-kas p (γ τ) (deriv γ τ) (deriv γ τ)) =
        (s₁ - s₀) * √(1 - nsq p (s₀ + (s₁ - s₀) * τ) (u (s₀ + (s₁ - s₀) * τ))) := fun τ hτ => by
      rw [one_mul, kas_self, hns τ hτ, hd0 τ hτ, neg_add, neg_neg, ← sub_eq_add_neg, ← mul_one_sub,
        Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hd.le]
    rw [length, intervalIntegral.integral_congr (g := fun τ => (s₁ - s₀) *
      √(1 - nsq p (s₀ + (s₁ - s₀) * τ) (u (s₀ + (s₁ - s₀) * τ)))) (fun τ hτ => by
        rw [uIcc_of_le zero_le_one] at hτ; exact e τ hτ), intervalIntegral.integral_const_mul,
      intervalIntegral.mul_integral_comp_add_mul (f := fun s => √(1 - nsq p s (u s)))]
    simp

end Flrw.Gen
