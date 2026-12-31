import Flrw.Conformal

/-! # Flat FLRW with `a(t) = t^p`, `0 < p < 1`: conformal time, horizon, and formula (1)

Coordinates `z = (t, x)`, `t = z 0`. `flrw p` is `-dt² + t^{2p}|dx|²` on `t > 0`. The main result is
`flrw_sep`: the past of a point `P` inside the future of `(0,x₀)` is, up to the constant factor `ρ`
of the separation, the unit diamond with the metric `ω^{2m} m₀`, `m = p/(1-p)` (formula (1) in 2.5 of
`feedback/VOLUME_BLIND.md`, item 6.1 of the review). -/

open Set Filter Topology Rigidity

namespace Flrw

variable {n : ℕ}

/-! ## Transport of the separation by a pair of inverse maps -/

theorem sep_transport {g g' : Met n} {U U' R R' : Set (V n)} {Ω Ω' : V n → ℝ} {φ ψ : V n → V n}
    {x y : V n} {ρ B : ℝ} (hρ : 0 < ρ)
    (hbd : ∀ γ, TL g U γ x y → length g Ω γ ≤ B)
    (hR : ∀ γ, TL g U γ x y → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ R)
    (hR' : ∀ γ, TL g' U' γ (φ x) (φ y) → ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ R')
    (hφ : ∀ z ∈ R, ContDiffAt ℝ 1 φ z ∧ φ z ∈ U' ∧ ∀ v, FutAt g z v →
      FutAt g' (φ z) (fderiv ℝ φ z v) ∧ Ω' (φ z) * √(-g' (φ z) (fderiv ℝ φ z v) (fderiv ℝ φ z v)) =
        ρ * (Ω z * √(-g z v v)))
    (hψ : ∀ z ∈ R', ContDiffAt ℝ 1 ψ z ∧ ψ z ∈ U ∧ ∀ v, FutAt g' z v →
      FutAt g (ψ z) (fderiv ℝ ψ z v) ∧ Ω (ψ z) * √(-g (ψ z) (fderiv ℝ ψ z v) (fderiv ℝ ψ z v)) =
        ρ⁻¹ * (Ω' z * √(-g' z v v)))
    (hx : ψ (φ x) = x) (hy : ψ (φ y) = y) (h0 : ∀ z ∈ U, 0 ≤ Ω z) :
    (∀ γ, TL g' U' γ (φ x) (φ y) → length g' Ω' γ ≤ ρ * B) ∧
      sep g' U' Ω' (φ x) (φ y) = ρ * sep g U Ω x y := by
  have back : ∀ γ, TL g' U' γ (φ x) (φ y) → TL g U (ψ ∘ γ) x y ∧
      length g' Ω' γ = ρ * length g Ω (ψ ∘ γ) := by
    intro γ hγ
    have hr := hR' γ hγ
    have h1 := hγ.map (g' := g) (U' := U) (φ := ψ) (fun t ht => (hψ _ (hr t ht)).1)
      (fun t ht => (hψ _ (hr t ht)).2.1) (fun t ht v hv => ((hψ _ (hr t ht)).2.2 v hv).1)
    rw [hx, hy] at h1
    refine ⟨h1, ?_⟩
    rw [hγ.length_map (g' := g) (Ω := Ω') (Ω' := Ω) (ρ := ρ⁻¹) (fun t ht => (hψ _ (hr t ht)).1)
      (fun t ht v hv => ((hψ _ (hr t ht)).2.2 v hv).2), mul_inv_cancel_left₀ hρ.ne']
  have hbd' : ∀ γ, TL g' U' γ (φ x) (φ y) → length g' Ω' γ ≤ ρ * B := fun γ hγ => by
    rw [(back γ hγ).2]; exact mul_le_mul_of_nonneg_left (hbd _ (back γ hγ).1) hρ.le
  refine ⟨hbd', le_antisymm ?_ ?_⟩
  · refine sep_le (mul_nonneg hρ.le (Real.sSup_nonneg ?_)) fun γ hγ => ?_
    · rintro _ ⟨γ, hγ, rfl⟩
      exact intervalIntegral.integral_nonneg zero_le_one fun t ht =>
        mul_nonneg (h0 _ (hγ.mem t ht)) (Real.sqrt_nonneg _)
    · rw [(back γ hγ).2]
      exact mul_le_mul_of_nonneg_left (le_sep hbd (back γ hγ).1) hρ.le
  · rw [← le_div_iff₀' hρ]
    refine sep_le ?_ fun γ hγ => ?_
    · by_cases h : ∃ γ, TL g U γ x y
      · obtain ⟨γ, hγ⟩ := h
        have hr := hR γ hγ
        have h1 := hγ.map (g' := g') (U' := U') (φ := φ) (fun t ht => (hφ _ (hr t ht)).1)
          (fun t ht => (hφ _ (hr t ht)).2.1) (fun t ht v hv => ((hφ _ (hr t ht)).2.2 v hv).1)
        have h2 := hγ.length_map (g' := g') (Ω' := Ω') (φ := φ) (ρ := ρ)
          (fun t ht => (hφ _ (hr t ht)).1) (fun t ht v hv => ((hφ _ (hr t ht)).2.2 v hv).2)
        have h3 : 0 ≤ length g Ω γ := intervalIntegral.integral_nonneg zero_le_one fun t ht =>
          mul_nonneg (h0 _ (hγ.mem t ht)) (Real.sqrt_nonneg _)
        exact div_nonneg ((mul_nonneg hρ.le h3).trans (h2 ▸ le_sep hbd' h1)) hρ.le
      · push Not at h
        rw [sep_eq_zero fun γ hγ => h _ (back γ hγ).1, zero_div]
    · have hr := hR γ hγ
      have h1 := hγ.map (g' := g') (U' := U') (φ := φ) (fun t ht => (hφ _ (hr t ht)).1)
        (fun t ht => (hφ _ (hr t ht)).2.1) (fun t ht v hv => ((hφ _ (hr t ht)).2.2 v hv).1)
      have h2 := hγ.length_map (g' := g') (Ω' := Ω') (φ := φ) (ρ := ρ)
        (fun t ht => (hφ _ (hr t ht)).1) (fun t ht v hv => ((hφ _ (hr t ht)).2.2 v hv).2)
      rw [le_div_iff₀' hρ, ← h2]
      exact le_sep hbd' h1

/-! ## The metric and conformal time -/

/-- The form `dt ⊗ dt`. -/
noncomputable def dt2 : V n →L[ℝ] V n →L[ℝ] ℝ :=
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0).smulRight
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0)

/-- **The flat FLRW metric** `-dt² + t^{2p}|dx|²`. -/
noncomputable def flrw (p : ℝ) : Met n := fun z => -dt2 + z 0 ^ (2 * p) • (ηL + dt2)

theorem flrw_apply (p : ℝ) (z u v : V n) :
    flrw p z u v = -(u 0 * v 0) + z 0 ^ (2 * p) * sdot u v := by
  change -(u 0 * v 0) + z 0 ^ (2 * p) * (-(u 0 * v 0) + sdot u v + u 0 * v 0) = _
  ring

/-- The spacetime `t > 0`. -/
def pos (n : ℕ) : Set (V n) := {z | 0 < z 0}

/-- Conformal time `η = t^{1-p}/(1-p)`. It is also the comoving radius of the particle horizon. -/
noncomputable def ctime (p t : ℝ) : ℝ := t ^ (1 - p) / (1 - p)

/-- Inverse of conformal time. -/
noncomputable def ptime (p s : ℝ) : ℝ := ((1 - p) * s) ^ (1 / (1 - p))

/-- The conformal exponent `m = p/(1-p)`. -/
noncomputable def cexp (p : ℝ) : ℝ := p / (1 - p)

section time
variable {p : ℝ} (h1 : p < 1)
include h1

theorem ctime_pos {t : ℝ} (ht : 0 < t) : 0 < ctime p t :=
  div_pos (Real.rpow_pos_of_pos ht _) (by linarith)

theorem ptime_pos {s : ℝ} (hs : 0 < s) : 0 < ptime p s :=
  Real.rpow_pos_of_pos (mul_pos (by linarith) hs) _

theorem ptime_ctime {t : ℝ} (ht : 0 < t) : ptime p (ctime p t) = t := by
  have : 1 - p ≠ 0 := by linarith
  rw [ptime, ctime, mul_div_cancel₀ _ this, ← Real.rpow_mul ht.le, mul_one_div_cancel this,
    Real.rpow_one]

theorem ctime_ptime {s : ℝ} (hs : 0 < s) : ctime p (ptime p s) = s := by
  have h2 : 0 < 1 - p := by linarith
  rw [ptime, ctime, ← Real.rpow_mul (mul_pos h2 hs).le, one_div_mul_cancel h2.ne', Real.rpow_one,
    mul_div_cancel_left₀ _ h2.ne']

/-- `a(t(s)) = (1-p)^m s^m`: the scale factor in conformal time. -/
theorem ptime_rpow {s : ℝ} (hs : 0 < s) :
    ptime p s ^ p = (1 - p) ^ cexp p * s ^ cexp p := by
  have h2 : 0 < 1 - p := by linarith
  rw [ptime, ← Real.rpow_mul (mul_pos h2 hs).le, ← Real.mul_rpow h2.le hs.le, cexp]
  congr 1; ring

theorem hasDerivAt_ctime {t : ℝ} (ht : 0 < t) : HasDerivAt (ctime p) (t ^ (-p)) t := by
  have h2 : 1 - p ≠ 0 := by linarith
  refine ((Real.hasDerivAt_rpow_const (Or.inl ht.ne') (p := 1 - p)).div_const (1 - p)).congr_deriv ?_
  rw [mul_div_cancel_left₀ _ h2]; congr 1; ring

theorem hasDerivAt_ptime {s : ℝ} (hs : 0 < s) : HasDerivAt (ptime p) (ptime p s ^ p) s := by
  have h2 : 0 < 1 - p := by linarith
  have h3 := ((hasDerivAt_id s).const_mul (1 - p)).rpow_const (p := 1 / (1 - p))
    (Or.inl (mul_pos h2 hs).ne')
  refine h3.congr_deriv ?_
  simp only [id]
  rw [ptime, ← Real.rpow_mul (mul_pos h2 hs).le, mul_one, mul_one_div_cancel h2.ne', one_mul]
  congr 1; field_simp; ring

/-- **Particle horizon.** The comoving distance that light travels from `t = 0` to `t`. -/
theorem integral_horizon (t : ℝ) : ∫ s in (0 : ℝ)..t, s ^ (-p) = ctime p t := by
  rw [integral_rpow (Or.inl (by linarith)), ctime, Real.zero_rpow (by linarith), sub_zero]
  congr 1
  · congr 1; ring
  · ring

end time

/-- Change of the time coordinate only. -/
noncomputable def tmap (f : ℝ → ℝ) (z : V n) : V n := z + (f (z 0) - z 0) • e0

theorem tmap_zero (f : ℝ → ℝ) (z : V n) : tmap f z 0 = f (z 0) := by simp [tmap, e0]

theorem tmap_succ (f : ℝ → ℝ) (z : V n) (i : Fin n) : tmap f z i.succ = z i.succ := by
  simp [tmap, e0]

theorem tmap_tmap {f g : ℝ → ℝ} {z : V n} (h : g (f (z 0)) = z 0) : tmap g (tmap f z) = z := by
  funext i
  refine Fin.cases ?_ (fun j => ?_) i
  · rw [tmap_zero, tmap_zero, h]
  · rw [tmap_succ, tmap_succ]

theorem tmap_fderiv {f : ℝ → ℝ} {f' : ℝ} {z : V n} (h : HasDerivAt f f' (z 0)) (v : V n) :
    fderiv ℝ (tmap f) z v = v + ((f' - 1) * v 0) • e0 := by
  let π : V n →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0
  have h1 : HasFDerivAt (fun z : V n => f (z 0) - z 0) (f' • π - π) z :=
    (HasDerivAt.comp_hasFDerivAt (f := π) z h π.hasFDerivAt).sub π.hasFDerivAt
  have h2 := (hasFDerivAt_id z).add (h1.smul_const (e0 : V n))
  rw [show fderiv ℝ (tmap f) z = _ from h2.fderiv]
  simp [π, sub_mul]

theorem tmap_contDiffAt {f : ℝ → ℝ} {z : V n} (h : ContDiffAt ℝ 1 f (z 0)) :
    ContDiffAt ℝ 1 (tmap f) z := by
  let π : V n →L[ℝ] ℝ := ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) 0
  have h0 : ContDiffAt ℝ 1 (fun z : V n => z 0) z := π.contDiff.contDiffAt
  have h1 : ContDiffAt ℝ 1 (fun z : V n => f (z 0)) z := ContDiffAt.comp (f := π) z h h0
  exact contDiffAt_id.add ((h1.sub h0).smul contDiffAt_const)

theorem sdot_congr {x y : V n} (h : ∀ i : Fin n, x i.succ = y i.succ) : sdot x x = sdot y y := by
  simp [sdot, h]

theorem tangent_zero (a : ℝ) (v : V n) : (v + ((a - 1) * v 0) • (e0 : V n)) 0 = a * v 0 := by
  simp [e0]; ring

theorem tangent_sdot (a : ℝ) (v : V n) :
    sdot (v + ((a - 1) * v 0) • (e0 : V n)) (v + ((a - 1) * v 0) • (e0 : V n)) = sdot v v :=
  sdot_congr fun i => by simp [e0]

theorem contDiffAt_ctime {p t : ℝ} (ht : 0 < t) : ContDiffAt ℝ 1 (ctime p) t :=
  (Real.contDiffAt_rpow_const_of_ne ht.ne').div_const _

theorem contDiffAt_ptime {p s : ℝ} (h1 : p < 1) (hs : 0 < s) : ContDiffAt ℝ 1 (ptime p) s :=
  (contDiffAt_const.mul contDiffAt_id).rpow_const_of_ne (mul_pos (by linarith) hs).ne'

/-- Coordinates `(t,x) ↦ (η,x)` and back. -/
noncomputable def toConf (p : ℝ) : V n → V n := tmap (ctime p)
/-- The inverse of `toConf`. -/
noncomputable def ofConf (p : ℝ) : V n → V n := tmap (ptime p)

section metric
variable {p : ℝ} (h1 : p < 1)
include h1

theorem ofConf_toConf {z : V n} (hz : z ∈ pos n) : ofConf p (toConf p z) = z :=
  tmap_tmap (ptime_ctime h1 hz)

theorem toConf_ofConf {z : V n} (hz : z ∈ pos n) : toConf p (ofConf p z) = z :=
  tmap_tmap (ctime_ptime h1 hz)

theorem toConf_mem {z : V n} (hz : z ∈ pos n) : toConf p z ∈ pos n := by
  rw [toConf, pos, mem_ofPred_eq, tmap_zero]; exact ctime_pos h1 hz

theorem ofConf_mem {z : V n} (hz : z ∈ pos n) : ofConf p z ∈ pos n := by
  rw [ofConf, pos, mem_ofPred_eq, tmap_zero]; exact ptime_pos h1 hz

/-- The conformal factor of FLRW in conformal time: `C η^m`, `C = (1-p)^m`. -/
noncomputable def cfac (p : ℝ) (z : V n) : ℝ := (1 - p) ^ cexp p * z 0 ^ cexp p

/-- **FLRW is conformally flat.** From conformal coordinates to `(t,x)`. -/
theorem ofConf_good {z : V n} (hz : z ∈ pos n) : ContDiffAt ℝ 1 (ofConf p) z ∧ ofConf p z ∈ pos n ∧
    ∀ v, FutAt flat z v → FutAt (flrw p) (ofConf p z) (fderiv ℝ (ofConf p) z v) ∧
      1 * √(-flrw p (ofConf p z) (fderiv ℝ (ofConf p) z v) (fderiv ℝ (ofConf p) z v)) =
        1 * (cfac p z * √(-flat z v v)) := by
  have hz' : 0 < z 0 := hz
  refine ⟨tmap_contDiffAt (contDiffAt_ptime h1 hz'), ofConf_mem h1 hz, fun v hv => ?_⟩
  have hq := ptime_pos h1 hz'
  have hqp := Real.rpow_pos_of_pos hq p
  have e2 : ptime p (z 0) ^ (2 * p) = (ptime p (z 0) ^ p) ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hq.le]; congr 1; push_cast; ring
  have e : flrw p (ofConf p z) (fderiv ℝ (ofConf p) z v) (fderiv ℝ (ofConf p) z v) =
      (ptime p (z 0) ^ p) ^ 2 * η v v := by
    rw [flrw_apply, ofConf, tmap_fderiv (hasDerivAt_ptime h1 hz'), tangent_zero, tangent_sdot,
      tmap_zero, e2, η_eq]; ring
  have hv2 : η v v < 0 := hv.2
  refine ⟨⟨?_, by rw [e]; nlinarith [pow_pos hqp 2]⟩, ?_⟩
  · rw [ofConf, tmap_fderiv (hasDerivAt_ptime h1 hz'), tangent_zero]; exact mul_pos hqp hv.1
  · rw [e, cfac, ← ptime_rpow h1 hz', one_mul, one_mul, flat_apply, ← mul_neg,
      Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hqp.le]

theorem toConf_good {z : V n} (hz : z ∈ pos n) : ContDiffAt ℝ 1 (toConf p) z ∧ toConf p z ∈ pos n ∧
    ∀ v, FutAt (flrw p) z v → FutAt flat (toConf p z) (fderiv ℝ (toConf p) z v) ∧
      cfac p (toConf p z) * √(-flat (toConf p z) (fderiv ℝ (toConf p) z v)
        (fderiv ℝ (toConf p) z v)) = (1 : ℝ)⁻¹ * (1 * √(-flrw p z v v)) := by
  have hz' : 0 < z 0 := hz
  refine ⟨tmap_contDiffAt (contDiffAt_ctime hz'), toConf_mem h1 hz, fun v hv => ?_⟩
  have hqp := Real.rpow_pos_of_pos hz' p
  have hqm := Real.rpow_pos_of_pos hz' (-p)
  have e2 : z 0 ^ (2 * p) = (z 0 ^ p) ^ 2 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hz'.le]; congr 1; push_cast; ring
  have e3 : z 0 ^ (-p) = (z 0 ^ p)⁻¹ := Real.rpow_neg hz'.le _
  have hv2 : flrw p z v v < 0 := hv.2
  have e : η (fderiv ℝ (toConf p) z v) (fderiv ℝ (toConf p) z v) =
      ((z 0 ^ p)⁻¹) ^ 2 * flrw p z v v := by
    rw [flrw_apply, toConf, tmap_fderiv (hasDerivAt_ctime h1 hz'), η_eq, tangent_zero, tangent_sdot,
      e2, e3]; field_simp
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rw [toConf, tmap_fderiv (hasDerivAt_ctime h1 hz'), tangent_zero]; exact mul_pos hqm hv.1
  · rw [flat_apply, e]; exact mul_neg_of_pos_of_neg (by positivity) hv2
  · have e4 : cfac p (toConf p z) = z 0 ^ p := by
      rw [cfac, toConf, tmap_zero, ← ptime_rpow h1 (ctime_pos h1 hz'), ptime_ctime h1 hz']
    rw [e4, flat_apply, e, ← mul_neg, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by positivity),
      inv_one, one_mul, one_mul]
    field_simp

/-- `z ≪ P` in FLRW if and only if `P - z` is timelike in conformal coordinates. -/
theorem flrw_chron {z P : V n} (hz : z ∈ pos n) (hP : P ∈ pos n) :
    (∃ γ, TL (flrw p) (pos n) γ z P) ↔ Fut (toConf p P - toConf p z) := by
  constructor
  · rintro ⟨γ, hγ⟩
    exact (hγ.map (g' := flat) (U' := pos n) (φ := toConf p)
      (fun t ht => (toConf_good h1 (hγ.mem t ht)).1) (fun t ht => (toConf_good h1 (hγ.mem t ht)).2.1)
      (fun t ht v hv => ((toConf_good h1 (hγ.mem t ht)).2.2 v hv).1)).fut
  · intro h
    have hs : TL flat (pos n) (fun t : ℝ => toConf p z + t • (toConf p P - toConf p z))
        (toConf p z) (toConf p P) := by
      refine TL.seg (fun t ht => ?_) fun _ _ => h
      have h2 : 0 < toConf p z 0 := toConf_mem h1 hz
      have h3 := mul_nonneg ht.1 h.1.le
      change 0 < toConf p z 0 + t * (toConf p P - toConf p z) 0
      linarith
    have := hs.map (g' := flrw p) (U' := pos n) (φ := ofConf p)
      (fun t ht => (ofConf_good h1 (hs.mem t ht)).1) (fun t ht => (ofConf_good h1 (hs.mem t ht)).2.1)
      (fun t ht v hv => ((ofConf_good h1 (hs.mem t ht)).2.2 v hv).1)
    rw [ofConf_toConf h1 hz, ofConf_toConf h1 hP] at this
    exact ⟨_, this⟩

/-! ## Formula (1) -/

/-- The point `(0,x₀)` of the singular boundary. -/
def apex (x₀ : Fin n → ℝ) : V n := Fin.cons 0 x₀

/-- **The future of `(0,x₀)`**: `t > 0` and `|x - x₀| < t^{1-p}/(1-p)`. -/
def horizon (p : ℝ) (x₀ : Fin n → ℝ) : Set (V n) :=
  {z | 0 < z 0 ∧ √(∑ i, (z i.succ - x₀ i) ^ 2) < ctime p (z 0)}

theorem mem_horizon {x₀ : Fin n → ℝ} {z : V n} (hz : z ∈ pos n) :
    z ∈ horizon p x₀ ↔ Fut (toConf p z - apex x₀) := by
  have hz' : 0 < z 0 := hz
  have hc := ctime_pos h1 hz'
  have e0' : (toConf p z - apex x₀) 0 = ctime p (z 0) := by
    simp [toConf, tmap_zero, apex]
  have e1 : sdot (toConf p z - apex x₀) (toConf p z - apex x₀) = ∑ i, (z i.succ - x₀ i) ^ 2 := by
    simp [sdot, toConf, tmap_succ, apex, sq]
  rw [horizon, mem_ofPred_eq, Fut, η_eq, e0', e1, Real.sqrt_lt' hc]
  constructor
  · rintro ⟨_, h⟩; exact ⟨hc, by linarith⟩
  · rintro ⟨_, h⟩; exact ⟨hz', by linarith⟩

omit h1 in
theorem conf_time {v : V n} (hv : Fut v) : ∃ ξ ∈ Xi n, Fut ξ ∧
    ∀ X, conf e0 v X 0 = v 0 * lin ξ X := by
  have hl : len (e0 : V n) = 1 := by rw [len, η_e0]; simp
  have hw : Fut (conf v e0 e0) := conf_fut hv fut_e0 fut_e0
  have hw0 := hw.1
  have key : ∀ X, conf e0 v X 0 = len v ^ 2 * lin (conf v e0 e0) X := by
    intro X
    have e1 : conf e0 v X 0 = -η (conf e0 v X) e0 := by simp [η_apply, e0]
    have e2 := conf_η fut_e0 hv X (conf v e0 e0)
    rw [conf_conf hv fut_e0, hl, div_one] at e2
    rw [e1, e2, lin_apply]; ring
  have hξ : (conf v e0 e0 0)⁻¹ • conf v e0 e0 ∈ Xi n :=
    ⟨by simp [hw0.ne'], (hw.smul (inv_pos.2 hw0)).cfut⟩
  refine ⟨_, hξ, hw.smul (inv_pos.2 hw0), fun X => ?_⟩
  have h2 := key e0
  rw [conf_self fut_e0 hv] at h2
  have h3 := lin_e0 hξ
  have e3 : ∀ X, lin ((conf v e0 e0 0)⁻¹ • conf v e0 e0) X =
      (conf v e0 e0 0)⁻¹ * lin (conf v e0 e0) X := fun X => by
    rw [lin_apply, lin_apply, map_smul, smul_eq_mul]; ring
  rw [e3] at h3
  have h4 : lin (conf v e0 e0) e0 = conf v e0 e0 0 := by field_simp at h3; exact h3
  rw [key, h2, e3, h4]; field_simp

/-- **Formula (1).** Let `P` be in the future of `(0,x₀)`. There are `ξ ∈ Ξ`, `ρ > 0`, and a
bijection `Θ` from the unit diamond onto the past of `P` in the future of `(0,x₀)`, with
`d_M(Θ X, Θ Y) = ρ δ_ξ(X,Y)`. -/
theorem flrw_sep (h0 : 0 < p) {x₀ : Fin n → ℝ} {P : V n} (hP : P ∈ horizon p x₀) :
    ∃ ξ ∈ Xi n, ∃ ρ : ℝ, 0 < ρ ∧ ∃ Θ : V n → V n,
      BijOn Θ (diamond n) (horizon p x₀ ∩ {z | ∃ γ, TL (flrw p) (pos n) γ z P}) ∧
      ∀ X ∈ diamond n, ∀ Y ∈ diamond n,
        sep (flrw p) (pos n) (fun _ => 1) (Θ X) (Θ Y) = ρ * delta (cexp p) ξ X Y := by
  have hm : 0 < cexp p := div_pos h0 (by linarith)
  have hPp : P ∈ pos n := hP.1
  have hv := (mem_horizon h1 hPp).1 hP
  set v := toConf p P - apex x₀ with hvdef
  have hv0 := hv.1
  have hl := hv.len_pos
  have hle : len (e0 : V n) = 1 := by rw [len, η_e0]; simp
  obtain ⟨ξ, hξ, hξf, htime⟩ := conf_time hv
  let C : ℝ := (1 - p) ^ cexp p
  have hC : 0 < C := Real.rpow_pos_of_pos (by linarith) _
  let ρ : ℝ := C * v 0 ^ cexp p * len v
  have hρ : 0 < ρ := mul_pos (mul_pos hC (Real.rpow_pos_of_pos hv0 _)) hl
  -- the conformal affine map and its inverse
  let L : V n →L[ℝ] V n := (conf e0 v).toContinuousLinearMap
  let L' : V n →L[ℝ] V n := (conf v e0).toContinuousLinearMap
  let A : V n → V n := fun X => apex x₀ + L X
  let B : V n → V n := fun z => L' (z - apex x₀)
  have hL : ∀ X, L X = conf e0 v X := fun _ => rfl
  have hL' : ∀ X, L' X = conf v e0 X := fun _ => rfl
  have hBA : ∀ X, B (A X) = X := fun X => by
    simp only [A, B, add_sub_cancel_left, hL, hL', conf_conf fut_e0 hv]
  have hAB : ∀ z, A (B z) = z := fun z => by
    simp only [A, B, hL, hL', conf_conf hv fut_e0, add_sub_cancel]
  have hA0 : ∀ X, A X 0 = v 0 * lin ξ X := fun X => by
    simp only [A, Pi.add_apply, hL, htime]; simp [apex]
  have hAd : ∀ X w, fderiv ℝ A X w = conf e0 v w := fun X w => by
    have : HasFDerivAt A L X := L.hasFDerivAt.const_add _
    rw [this.fderiv, hL]
  have hBd : ∀ X w, fderiv ℝ B X w = conf v e0 w := fun X w => by
    have : HasFDerivAt B (L'.comp (ContinuousLinearMap.id ℝ (V n))) X :=
      L'.hasFDerivAt.comp X ((hasFDerivAt_id X).sub_const (apex x₀))
    rw [this.fderiv]; rfl
  have hAs : ContDiff ℝ 1 A := contDiff_const.add L.contDiff
  have hBs : ContDiff ℝ 1 B := L'.contDiff.comp (contDiff_id.sub contDiff_const)
  have hweight : ∀ X, 0 < lin ξ X → cfac p (A X) * len v = ρ * wt (cexp p) ξ X := by
    intro X hX
    rw [cfac, hA0, Real.mul_rpow hv0.le hX.le, wt_of_pos hX.le]; simp only [ρ, C]; ring
  have hsq : ∀ (z w : V n), √(-flat z w w) = len w := fun _ _ => rfl
  let Θ : V n → V n := fun X => ofConf p (A X)
  have hApos : ∀ X ∈ diamond n, A X ∈ pos n := fun X hX => by
    change 0 < A X 0; rw [hA0]; exact mul_pos hv0 (lin_pos hξ hX.1)
  refine ⟨ξ, hξ, ρ, hρ, Θ, ⟨?_, ?_, ?_⟩, ?_⟩
  · intro X hX
    have hz := ofConf_mem h1 (hApos X hX)
    refine ⟨(mem_horizon h1 hz).2 ?_, (flrw_chron h1 hz hPp).2 ?_⟩
    · rw [toConf_ofConf h1 (hApos X hX)]
      simp only [A, add_sub_cancel_left, hL]; exact conf_fut fut_e0 hv hX.1
    · rw [toConf_ofConf h1 (hApos X hX)]
      have : toConf p P - A X = conf e0 v (e0 - X) := by
        rw [map_sub, conf_self fut_e0 hv]; simp only [A, hL, hvdef]; abel
      rw [this]; exact conf_fut fut_e0 hv hX.2
  · intro X hX Y hY hXY
    have := congrArg (fun z => B (toConf p z)) hXY
    simpa only [Θ, toConf_ofConf h1 (hApos X hX), toConf_ofConf h1 (hApos Y hY), hBA] using this
  · rintro z ⟨hz, hzP⟩
    have hzp : z ∈ pos n := hz.1
    refine ⟨B (toConf p z), ⟨?_, ?_⟩, ?_⟩
    · exact conf_fut hv fut_e0 ((mem_horizon h1 hzp).1 hz)
    · have : e0 - B (toConf p z) = conf v e0 (toConf p P - toConf p z) := by
        have e : toConf p P - toConf p z = v - (toConf p z - apex x₀) := by rw [hvdef]; abel
        rw [e, map_sub, conf_self hv fut_e0]; rfl
      rw [this]; exact conf_fut hv fut_e0 ((flrw_chron h1 hzp hPp).1 hzP)
    · simp only [Θ, hAB, ofConf_toConf h1 hzp]
  · intro X hX Y hY
    have s1 := sep_transport (g := flat) (g' := flat) (U := univ) (U' := pos n)
      (R := {z | 0 < lin ξ z}) (R' := pos n) (Ω := wt (cexp p) ξ) (Ω' := cfac p) (φ := A) (ψ := B)
      (x := X) (y := Y) hρ
      (length_le_d0 hm.le hξ (diamond_sub hX) (diamond_sub hY))
      (fun γ hγ t ht => by
        have h2 := lin_nonneg hξ.2 (hγ.after ht)
        have h3 := lin_pos hξ hX.1
        rw [map_sub] at h2; change 0 < lin ξ (γ t); linarith)
      (fun γ hγ => hγ.mem)
      (fun z hz => ⟨hAs.contDiffAt, by change 0 < A z 0; rw [hA0]; exact mul_pos hv0 hz, fun w hw => by
        rw [hAd]
        refine ⟨conf_fut fut_e0 hv hw, ?_⟩
        rw [hsq, hsq, conf_len fut_e0 hv, hle, div_one, ← mul_assoc, hweight z hz, mul_assoc]⟩)
      (fun z hz => ⟨hBs.contDiffAt, mem_univ _, fun w hw => by
        rw [hBd]
        refine ⟨conf_fut hv fut_e0 hw, ?_⟩
        have hz' : 0 < z 0 := hz
        have h2 : 0 < lin ξ (B z) := by
          have := hA0 (B z)
          rw [hAB] at this
          exact (mul_pos_iff_of_pos_left hv0).1 (this ▸ hz')
        have h3 := hweight _ h2
        rw [hAB] at h3
        have h4 : wt (cexp p) ξ (B z) = ρ⁻¹ * (cfac p z * len v) := by rw [h3]; field_simp
        rw [hsq, hsq, conf_len hv fut_e0, hle, h4]; field_simp⟩)
      (hBA X) (hBA Y) (fun _ _ => wt_nonneg _ _ _)
    have s2 := sep_transport (g := flat) (g' := flrw p) (U := pos n) (U' := pos n)
      (R := pos n) (R' := pos n) (Ω := cfac p) (Ω' := fun _ => 1) (φ := ofConf p) (ψ := toConf p)
      (x := A X) (y := A Y) one_pos s1.1
      (fun γ hγ => hγ.mem) (fun γ hγ => hγ.mem)
      (fun z hz => ofConf_good h1 hz) (fun z hz => toConf_good h1 hz)
      (toConf_ofConf h1 (hApos X hX)) (toConf_ofConf h1 (hApos Y hY))
      (fun z hz => mul_nonneg hC.le (Real.rpow_nonneg (le_of_lt hz) _))
    rw [s2.2, s1.2, one_mul]; rfl

end metric

end Flrw
