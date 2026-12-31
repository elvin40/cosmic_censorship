import Flrw.Perturbed

/-! # Diagonal metrics with exponents that depend on the spatial point

`dmet N f` = `-N² dt² + Σ fⱼ² dxⱼ²` with `N = A₀ t^{p₀(x)}`, `fⱼ = Aⱼ t^{pⱼ(x)}`. The exponents are Lipschitz near `x₀`,
the amplitudes `A(t,x)` are bounded above and below and Lipschitz in `x`, uniformly in `t`. No limit of the
amplitudes for `t → 0` is assumed. `kasnerNear_dmet`: if `pⱼ(x₀) - p₀(x₀) < 1` for all `j` and `pᵢ(x₀) < 0` for some
`i`, then the metric has Kasner-like bounds near `(0,x₀)`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {n : ℕ}

/-- `-N² dt² + Σ fⱼ² dxⱼ²`. -/
noncomputable def dmet (N : V n → ℝ) (f : Fin n → V n → ℝ) : Met n := fun z => -(N z ^ 2 • dt2) + ∑ j, f j z ^ 2 •
  (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ).smulRight
    (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ)

theorem dmet_self (N : V n → ℝ) (f : Fin n → V n → ℝ) (z v : V n) :
    dmet N f z v v = -(N z * v 0) ^ 2 + ∑ j : Fin n, (f j z * v j.succ) ^ 2 := by
  have : dmet N f z v v = -(N z ^ 2 * (v 0 * v 0)) + (∑ j, f j z ^ 2 •
      (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ).smulRight
        (ContinuousLinearMap.proj (R := ℝ) (φ := fun _ : Fin (n + 1) => ℝ) j.succ) : V n →L[ℝ] V n →L[ℝ] ℝ) v v := rfl
  rw [this]
  simp only [sum_apply, smul_apply, ContinuousLinearMap.smulRight_apply, ContinuousLinearMap.proj_apply, smul_eq_mul]
  congr 1
  · ring
  · exact Finset.sum_congr rfl fun j _ => by ring

theorem futAt_dmet {N : V n → ℝ} {f : Fin n → V n → ℝ} {z v : V n} : FutAt (dmet N f) z v ↔
    0 < v 0 ∧ ∑ j : Fin n, (f j z * v j.succ) ^ 2 < (N z * v 0) ^ 2 := by
  rw [FutAt, dmet_self]; exact and_congr_right fun _ => by constructor <;> intro h <;> linarith

/-- **Power-law coefficient near `x₀`**: `f(t,x) = A(t,x) t^{p(x)}` for `0 < t ≤ T`, `|xⱼ - x₀ⱼ| < ρ`. -/
structure PowerLaw (x₀ : Fin n → ℝ) (T ρ m m' ℓ : ℝ) (p : (Fin n → ℝ) → ℝ) (f : V n → ℝ) : Prop where
  /-- Lower bound: `f ≥ m t^{p(x)}`. -/
  lower : ∀ z ∈ cyl x₀ T ρ, m ≤ f z * z 0 ^ (-p fun j => z j.succ)
  /-- Upper bound: `f ≤ m' t^{p(x)}`. -/
  upper : ∀ z ∈ cyl x₀ T ρ, f z * z 0 ^ (-p fun j => z j.succ) ≤ m'
  /-- The amplitude is Lipschitz in `x`, uniformly in `t`. -/
  lip : ∀ z ∈ cyl x₀ T ρ, ∀ z' ∈ cyl x₀ T ρ, z' 0 = z 0 →
    |f z' * z' 0 ^ (-p fun j => z' j.succ) - f z * z 0 ^ (-p fun j => z j.succ)| ≤ ℓ * ∑ j : Fin n, |z' j.succ - z j.succ|
  /-- The exponent is Lipschitz near `x₀`. -/
  lip_exp : ∀ x x' : Fin n → ℝ, (∀ j, |x j - x₀ j| < ρ) → (∀ j, |x' j - x₀ j| < ρ) → |p x' - p x| ≤ ℓ * ∑ j, |x' j - x j|

namespace PowerLaw

variable {x₀ : Fin n → ℝ} {T ρ m m' ℓ : ℝ} {p : (Fin n → ℝ) → ℝ} {f : V n → ℝ}

theorem amp (z : V n) (hz : 0 < z 0) : f z = f z * z 0 ^ (-p fun j => z j.succ) * z 0 ^ (p fun j => z j.succ) := by
  rw [mul_assoc, ← Real.rpow_add hz]; simp

theorem pos' (h : PowerLaw x₀ T ρ m m' ℓ p f) (hm : 0 < m) {z : V n} (hz : z ∈ cyl x₀ T ρ) : 0 < f z := by
  rw [amp (p := p) (f := f) z hz.1]
  exact mul_pos (hm.trans_le (h.lower z hz)) (Real.rpow_pos_of_pos hz.1 _)

/-- **Relative variation in space**: `f(t,x') ≤ exp(ℓ (1/m + |ln t|) |x'-x|) f(t,x)`. -/
theorem ratio (h : PowerLaw x₀ T ρ m m' ℓ p f) (hm : 0 < m) (hT : T ≤ 1) {z z' : V n}
    (hz : z ∈ cyl x₀ T ρ) (hz' : z' ∈ cyl x₀ T ρ) (e : z' 0 = z 0) :
    f z' ≤ Real.exp (ℓ * (1 / m + -Real.log (z 0)) * ∑ j : Fin n, |z' j.succ - z j.succ|) * f z := by
  have hD : 0 ≤ ∑ j : Fin n, |z' j.succ - z j.succ| := Finset.sum_nonneg fun _ _ => abs_nonneg _
  set D := ∑ j : Fin n, |z' j.succ - z j.succ| with hDd
  have h0 := hz.1
  have h1 := h.lower z hz
  have h2 := (abs_le.1 (h.lip z hz z' hz' e)).2
  have h3 := (abs_le.1 (h.lip_exp _ _ hz.2.2 hz'.2.2)).1
  have hℓD : 0 ≤ ℓ * D := (abs_nonneg _).trans (h.lip z hz z' hz' e)
  set a := f z * z 0 ^ (-p fun j => z j.succ) with ha
  set a' := f z' * z' 0 ^ (-p fun j => z' j.succ) with ha'
  have ha0 : 0 < a := hm.trans_le h1
  have hlog : Real.log (z 0) ≤ 0 := Real.log_nonpos h0.le (hz.2.1.trans hT)
  have h4 : a' ≤ Real.exp (ℓ * (1 / m) * D) * a := by
    have h5 := Real.add_one_le_exp (ℓ * (1 / m) * D)
    have h6 : ℓ * D ≤ ℓ * (1 / m) * D * a := by
      have : 1 ≤ 1 / m * a := by rw [one_div, ← div_eq_inv_mul]; exact (one_le_div hm).2 h1
      calc ℓ * D = ℓ * D * 1 := (mul_one _).symm
        _ ≤ ℓ * D * (1 / m * a) := mul_le_mul_of_nonneg_left this hℓD
        _ = _ := by ring
    have h7 := mul_le_mul_of_nonneg_right h5 ha0.le
    linarith
  have h5 : z 0 ^ (p fun j => z' j.succ) ≤ Real.exp (ℓ * -Real.log (z 0) * D) * z 0 ^ (p fun j => z j.succ) := by
    rw [Real.rpow_def_of_pos h0, Real.rpow_def_of_pos h0, ← Real.exp_add]
    refine Real.exp_le_exp.2 ?_
    have := mul_le_mul_of_nonneg_left h3 (neg_nonneg.2 hlog)
    linarith
  rw [amp (p := p) (f := f) z' hz'.1, amp (p := p) (f := f) z h0, ← ha, ← ha', e]
  calc a' * z 0 ^ (p fun j => z' j.succ)
      ≤ (Real.exp (ℓ * (1 / m) * D) * a) * (Real.exp (ℓ * -Real.log (z 0) * D) * z 0 ^ (p fun j => z j.succ)) :=
        mul_le_mul h4 h5 (Real.rpow_nonneg h0.le _) (by positivity)
    _ = _ := by rw [mul_add, add_mul, Real.exp_add]; ring

end PowerLaw

set_option maxHeartbeats 800000 in
/-- **Diagonal metrics with variable exponents.** `p₀`: exponent of the lapse. `pⱼ`: exponent of the length in
direction `j`. -/
theorem kasnerNear_dmet {M : Set (V n)} {x₀ : Fin n → ℝ} {T ρ m m' ℓ : ℝ} (hT : 0 < T) (hT1 : T ≤ 1) (hρ : 0 < ρ)
    (hm : 0 < m) (hM : cyl x₀ T ρ ⊆ M) {p₀ : (Fin n → ℝ) → ℝ} {p : Fin n → (Fin n → ℝ) → ℝ} {N : V n → ℝ}
    {f : Fin n → V n → ℝ} (hN : PowerLaw x₀ T ρ m m' ℓ p₀ N) (hf : ∀ j, PowerLaw x₀ T ρ m m' ℓ (p j) (f j))
    (h1 : ∀ j, p j x₀ - p₀ x₀ < 1) {i : Fin n} (hi : p i x₀ < 0) : KasnerNear M (dmet N f) x₀ := by
  -- a small loss in the exponents
  have hid : Tendsto (fun t : ℝ => 5 * t) (𝓝[>] 0) (𝓝 0) := by
    have : Continuous fun t : ℝ => 5 * t := by fun_prop
    simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
  obtain ⟨ε, hε1, hε2, hε⟩ := ((eventually_all.2 fun j => hid.eventually (gt_mem_nhds (sub_pos.2 (h1 j)))).and
    ((hid.eventually (gt_mem_nhds (neg_pos.2 hi))).and (self_mem_nhdsWithin (s := Ioi (0 : ℝ))))).exists
  have hε : 0 < ε := hε
  have hx₀ : ∀ j, |x₀ j - x₀ j| < ρ := fun j => by simpa using hρ
  -- a small ball
  obtain ⟨r, hr, hrρ, hrε⟩ : ∃ r > 0, r ≤ ρ ∧ |ℓ| * (n * r) ≤ ε := by
    refine ⟨min ρ (ε / (|ℓ| * n + 1)), lt_min hρ (by positivity), min_le_left _ _, ?_⟩
    calc |ℓ| * (n * min ρ (ε / (|ℓ| * n + 1))) ≤ |ℓ| * (n * (ε / (|ℓ| * n + 1))) := by gcongr; exact min_le_right _ _
      _ = ε * ((|ℓ| * n) / (|ℓ| * n + 1)) := by ring
      _ ≤ ε * 1 := by gcongr; exact (div_le_one (by positivity)).2 (by linarith)
      _ = ε := mul_one _
  have hsub : cyl x₀ T r ⊆ cyl x₀ T ρ := cyl_mono le_rfl fun j => by simpa using hrρ
  have hclose : ∀ {q : (Fin n → ℝ) → ℝ} {g : V n → ℝ}, PowerLaw x₀ T ρ m m' ℓ q g → ∀ z ∈ cyl x₀ T r,
      |q (fun j => z j.succ) - q x₀| ≤ ε := fun {q g} h z hz => by
    refine (h.lip_exp x₀ _ hx₀ (hsub hz).2.2).trans ((mul_le_mul_of_nonneg_right (le_abs_self _)
      (Finset.sum_nonneg fun _ _ => abs_nonneg _)).trans ((mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)).trans hrε))
    calc ∑ j : Fin n, |z j.succ - x₀ j| ≤ ∑ _j : Fin n, r := Finset.sum_le_sum fun j _ => (hz.2.2 j).le
      _ = n * r := by simp
  have hm' : 0 < m' := by
    have hz : (vc T x₀ : V n) ∈ cyl x₀ T ρ := ⟨hT, le_rfl, hx₀⟩
    exact hm.trans_le ((hN.lower _ hz).trans (hN.upper _ hz))
  have hNpos : ∀ z ∈ cyl x₀ T r, 0 < N z := fun z hz => hN.pos' hm (hsub hz)
  have hfpos : ∀ j, ∀ z ∈ cyl x₀ T r, 0 < f j z := fun j z hz => (hf j).pos' hm (hsub hz)
  have pw : ∀ z ∈ cyl x₀ T r, ∀ a b : ℝ, b ≤ a → z 0 ^ a ≤ z 0 ^ b := fun z hz a b hab =>
    Real.rpow_le_rpow_of_exponent_ge hz.1 (hz.2.1.trans hT1) hab
  have hNup : ∀ z ∈ cyl x₀ T r, N z ≤ m' * z 0 ^ (p₀ x₀ - ε) := fun z hz => by
    rw [PowerLaw.amp (p := p₀) (f := N) z hz.1]
    exact mul_le_mul (hN.upper z (hsub hz)) (pw z hz _ _ (by linarith [(abs_le.1 (hclose hN z hz)).1]))
      (Real.rpow_nonneg hz.1.le _) hm'.le
  have hflo : ∀ j, ∀ z ∈ cyl x₀ T r, m * z 0 ^ (p j x₀ + ε) ≤ f j z := fun j z hz => by
    rw [PowerLaw.amp (p := p j) (f := f j) z hz.1]
    exact mul_le_mul ((hf j).lower z (hsub hz)) (pw z hz _ _ (by linarith [(abs_le.1 (hclose (hf j) z hz)).2]))
      (Real.rpow_nonneg hz.1.le _) (hm.le.trans ((hf j).lower z (hsub hz)))
  have single : ∀ (z w : V n) j, (f j z * w j.succ) ^ 2 ≤ ∑ j : Fin n, (f j z * w j.succ) ^ 2 := fun z w j =>
    Finset.single_le_sum (f := fun j : Fin n => (f j z * w j.succ) ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ j)
  refine ⟨T, hT, r, hr, hsub.trans hM, ⟨{
    a := fun j => p j x₀ - p₀ x₀ + 2 * ε, C := m' / m, e := ε, L := 2 * |ℓ| * (1 / m + 1 / ε), i := i
    κ := -p i x₀ - ε, c := m ^ 2, Λ := fun t => (m' * t ^ (p₀ x₀ - ε)) ^ 2
    C_nonneg := (div_pos hm' hm).le, L_nonneg := by positivity, e_pos := hε, κ_pos := by linarith, c_pos := by positivity
    a_le := fun j => by linarith [hε1 j]
    speed := ?_
    cones := ?_
    expand := ?_ }⟩⟩
  · intro z hz v hv j
    obtain ⟨hv0, h3⟩ := futAt_dmet.1 hv
    have h4 : |f j z * v j.succ| ≤ N z * v 0 :=
      abs_le_of_sq_le_sq ((single z v j).trans h3.le) (mul_pos (hNpos z hz) hv0).le
    rw [abs_mul, abs_of_pos (hfpos j z hz)] at h4
    have h5 := mul_le_mul_of_nonneg_right (hflo j z hz) (abs_nonneg (v j.succ))
    have h6 := mul_le_mul_of_nonneg_right (hNup z hz) hv0.le
    have hq : 0 < z 0 ^ (p j x₀ + ε) := Real.rpow_pos_of_pos hz.1 _
    have e1 : z 0 ^ (-(p j x₀ - p₀ x₀ + 2 * ε)) * z 0 ^ (p j x₀ + ε) = z 0 ^ (p₀ x₀ - ε) := by
      rw [← Real.rpow_add hz.1]; congr 1; ring
    have h7 : m * z 0 ^ (p j x₀ + ε) * |v j.succ| ≤ m * z 0 ^ (p j x₀ + ε) * (m' / m * z 0 ^ (-(p j x₀ - p₀ x₀ + 2 * ε)) * v 0) := by
      calc _ ≤ m' * z 0 ^ (p₀ x₀ - ε) * v 0 := by linarith
        _ = _ := by rw [← e1]; field_simp
    exact le_of_mul_le_mul_left h7 (mul_pos hm hq)
  · intro z hz z' hz' e θ hθ0 hθ1 hθ v hv
    obtain ⟨hv0, h3⟩ := futAt_dmet.1 hv
    refine futAt_dmet.2 ⟨hv0, ?_⟩
    have h0 := hz.1
    have hz1 := hz.2.1.trans hT1
    have hD : 0 ≤ ∑ j : Fin n, |z' j.succ - z j.succ| := Finset.sum_nonneg fun _ _ => abs_nonneg _
    set D := ∑ j : Fin n, |z' j.succ - z j.succ| with hDd
    set g := ℓ * (1 / m + -Real.log (z 0)) * D with hg
    -- the logarithm is absorbed by `t^{-ε}`
    have hte : 1 ≤ z 0 ^ (-ε) := Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0 hz1 (by linarith)
    have hlog : -Real.log (z 0) ≤ 1 / ε * z 0 ^ (-ε) := by
      have := Real.log_le_rpow_div (inv_pos.2 h0).le hε
      rw [Real.log_inv, Real.inv_rpow h0.le, ← Real.rpow_neg h0.le] at this
      rw [one_div, ← div_eq_inv_mul]; exact this
    have hlog0 : 0 ≤ -Real.log (z 0) := neg_nonneg.2 (Real.log_nonpos h0.le hz1)
    have hgθ : 2 * g ≤ θ := by
      refine le_trans ?_ hθ
      have b1 : 1 / m + -Real.log (z 0) ≤ (1 / m + 1 / ε) * z 0 ^ (-ε) := by
        have := mul_le_mul_of_nonneg_left hte (one_div_pos.2 hm).le
        rw [mul_one] at this; rw [add_mul]; linarith
      have b2 : z 0 ^ (-ε) * D ≤ ∑ j : Fin n, z 0 ^ (p j x₀ - p₀ x₀ + 2 * ε + ε - 1) * |z' j.succ - z j.succ| := by
        rw [hDd, Finset.mul_sum]
        exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (pw z hz _ _ (by linarith [hε1 j])) (abs_nonneg _)
      have b3 : 0 ≤ 1 / m + -Real.log (z 0) := add_nonneg (one_div_pos.2 hm).le hlog0
      calc 2 * g ≤ 2 * (|ℓ| * (1 / m + -Real.log (z 0)) * D) := by
            rw [hg]; gcongr; exact le_abs_self _
        _ ≤ 2 * (|ℓ| * ((1 / m + 1 / ε) * z 0 ^ (-ε)) * D) := by gcongr
        _ = 2 * |ℓ| * (1 / m + 1 / ε) * (z 0 ^ (-ε) * D) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left b2 (by positivity)
    have hexp : (1 - θ) * (Real.exp g * Real.exp g) ≤ 1 := by
      have b1 := Real.add_one_le_exp (-θ)
      calc (1 - θ) * (Real.exp g * Real.exp g) ≤ Real.exp (-θ) * (Real.exp g * Real.exp g) :=
            mul_le_mul_of_nonneg_right (by linarith) (by positivity)
        _ = Real.exp (2 * g - θ) := by rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
        _ ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
    have hE := Real.exp_pos g
    have r1 : N z ≤ Real.exp g * N z' := by
      have := hN.ratio hm hT1 (hsub hz') (hsub hz) e.symm
      have e2 : ∑ j : Fin n, |z j.succ - z' j.succ| = D := Finset.sum_congr rfl fun j _ => abs_sub_comm _ _
      rwa [e, e2] at this
    have r2 : ∀ j, f j z' ≤ Real.exp g * f j z := fun j => (hf j).ratio hm hT1 (hsub hz) (hsub hz') e
    have r3 : ∀ j, (1 - θ) * f j z' * Real.exp g ≤ f j z := fun j => by
      calc (1 - θ) * f j z' * Real.exp g ≤ (1 - θ) * (Real.exp g * f j z) * Real.exp g := by
            have := r2 j; have := sub_pos.2 hθ1; gcongr
        _ = (1 - θ) * (Real.exp g * Real.exp g) * f j z := by ring
        _ ≤ 1 * f j z := mul_le_mul_of_nonneg_right hexp (hfpos j z hz).le
        _ = f j z := one_mul _
    have s1 : Real.exp g ^ 2 * ∑ j : Fin n, (f j z' * (vc (v 0) fun j => (1 - θ) * v j.succ : V n) j.succ) ^ 2 ≤
        ∑ j : Fin n, (f j z * v j.succ) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_le_sum fun j _ => ?_
      have b1 : 0 ≤ (1 - θ) * f j z' * Real.exp g :=
        mul_nonneg (mul_nonneg (sub_pos.2 hθ1).le (hfpos j z' hz').le) hE.le
      calc _ = ((1 - θ) * f j z' * Real.exp g) ^ 2 * v j.succ ^ 2 := by rw [vc_succ]; ring
        _ ≤ f j z ^ 2 * v j.succ ^ 2 := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ b1 (r3 j) 2) (sq_nonneg _)
        _ = _ := by ring
    have s2 : (N z * v 0) ^ 2 ≤ Real.exp g ^ 2 * (N z' * v 0) ^ 2 := by
      calc _ = N z ^ 2 * v 0 ^ 2 := by ring
        _ ≤ (Real.exp g * N z') ^ 2 * v 0 ^ 2 :=
          mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (hNpos z hz).le r1 2) (sq_nonneg _)
        _ = _ := by ring
    exact lt_of_mul_lt_mul_left ((s1.trans_lt h3).trans_le s2) (by positivity)
  · intro z hz w
    rw [dmet_self]
    have h2 : (m * z 0 ^ (p i x₀ + ε) * |w i.succ|) ^ 2 ≤ (f i z * w i.succ) ^ 2 := by
      rw [← sq_abs (f i z * w i.succ), abs_mul, abs_of_pos (hfpos i z hz)]
      have := Real.rpow_nonneg hz.1.le (p i x₀ + ε)
      exact pow_le_pow_left₀ (by positivity) (mul_le_mul_of_nonneg_right (hflo i z hz) (abs_nonneg _)) 2
    have h3 : (N z * w 0) ^ 2 ≤ (m' * z 0 ^ (p₀ x₀ - ε)) ^ 2 * w 0 ^ 2 := by
      rw [mul_pow]; exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (hNpos z hz).le (hNup z hz) 2) (sq_nonneg _)
    have e2 : -(-p i x₀ - ε) = p i x₀ + ε := by ring
    have h4 : m ^ 2 * (z 0 ^ (-(-p i x₀ - ε)) * w i.succ) ^ 2 = (m * z 0 ^ (p i x₀ + ε) * |w i.succ|) ^ 2 := by
      rw [e2]; simp only [mul_pow, sq_abs]; ring
    rw [h4]
    linarith [single z w i]

/-- **Theorem for diagonal metrics with variable exponents.** If `pⱼ(x₀) - p₀(x₀) < 1` for all `j` and `pᵢ(x₀) < 0`
for some `i`, then no continuous extension has a past boundary point over `x₀`. -/
theorem no_past_point_dmet {M : Set (V n)} (hM0 : M ⊆ pos n) {x₀ : Fin n → ℝ} {T ρ m m' ℓ : ℝ} (hT : 0 < T)
    (hT1 : T ≤ 1) (hρ : 0 < ρ) (hm : 0 < m) (hM : cyl x₀ T ρ ⊆ M) {p₀ : (Fin n → ℝ) → ℝ} {p : Fin n → (Fin n → ℝ) → ℝ}
    {N : V n → ℝ} {f : Fin n → V n → ℝ} (hN : PowerLaw x₀ T ρ m m' ℓ p₀ N)
    (hf : ∀ j, PowerLaw x₀ T ρ m m' ℓ (p j) (f j)) (h1 : ∀ j, p j x₀ - p₀ x₀ < 1) (h2 : ∃ i, p i x₀ < 0)
    (E : ExtChart M (dmet N f)) (q : V n) : ¬ PastPoint E q x₀ :=
  no_past_point hM0 (h2.elim fun _ hi => kasnerNear_dmet hT hT1 hρ hm hM hN hf h1 hi) E q

end Flrw.Gen
