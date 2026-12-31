/-
Singh–Zheng, arXiv:2605.16095v1, Section 5: the outgoing solution Ψ̂_out at σ = -1, Lemma 5.36, and
the step "(0, r̊) is a multiple of Ψ̂_out,-1" in the proof of Proposition 5.38.

`Printed` collects facts that the paper states. They are hypotheses here, not theorems.
Where the paper states a stronger fact, a weaker consequence is assumed (see each comment).
-/
import SinghZheng.Exponent
import SinghZheng.Cone

open Set Filter Topology

namespace SinghZheng

/-- The strip 𝕀_{[-1-η,-η]}, printed before Proposition 5.3. -/
def strip (η : ℝ) : Set ℂ := {σ | -1 - η ≤ σ.re ∧ σ.re ≤ -η}

/-- (5.9), (5.10), (5.11). -/
noncomputable def d1 (k lam : ℝ) (σ : ℂ) : ℂ :=
  -(k ^ 2 * (2 + k ^ 2) + k ^ 2 * σ) * lam * ((σ + 1) / (σ - k ^ 2))
noncomputable def d2 (k lam : ℝ) (σ : ℂ) : ℂ := -(2 * k * lam * (1 + k ^ 2) / (σ - k ^ 2)) * (σ + 1)
noncomputable def d3 (k lam : ℝ) : ℂ := k ^ 2 * lam

/-- `(f, g)` solves the system (5.7)–(5.8) on -1 < z < 0; Proposition 5.5 states that this is
`𝓛(f, g) = 0`. `N 0 .. N 3` are N₁ .. N₄ and `h 0 .. h 3` are h₁ .. h₄. -/
def Solves (k lam : ℝ) (N h : Fin 4 → ℂ → ℝ → ℂ) (σ : ℂ) (f g : ℝ → ℂ) : Prop :=
  ∀ z ∈ Ioo (-1 : ℝ) 0,
    (DifferentiableAt ℝ f z ∧ DifferentiableAt ℝ g z ∧
      DifferentiableAt ℝ (deriv f) z ∧ DifferentiableAt ℝ (deriv g) z) ∧
    ((1 - k ^ 2 : ℂ) * z * deriv (deriv f) z + (1 + σ) * deriv f z + d1 k lam σ * f z
        + d2 k lam σ * g z
      = N 0 σ z * deriv f z + N 1 σ z * deriv g z + h 0 σ z * f z + h 1 σ z * g z) ∧
    ((1 - k ^ 2 : ℂ) * z * deriv (deriv g) z + k * deriv f z + ((1 - k ^ 2 : ℂ) + σ) * deriv g z
        + d3 k lam * g z
      = N 2 σ z * deriv f z + N 3 σ z * deriv g z + h 2 σ z * f z + h 3 σ z * g z)

/-- Facts that the paper states, used as hypotheses. `(r1, r2)` is r̂_out and `(p1, p2)` is Ψ̂_out.
`rc` is r̊ and `lam` is λ₀ = r̊'(0).
All bounds are assumed only near the cone, on -1/2 ≤ z ≤ 0. The paper states them up to the center
z = -1. Nothing is assumed here about the behavior of the outgoing solutions at the center. -/
structure Printed (k η lam : ℝ) (N h : Fin 4 → ℂ → ℝ → ℂ) (r1 r2 p1 p2 : ℂ → ℝ → ℂ)
    (rc : ℝ → ℝ) : Prop where
  k_pos : 0 < k
  k_lt : k ^ 2 < 1 / 3
  η_pos : 0 < η
  η_lt : η < 1 / 2
  /-- λ₀ ≠ 0. Proposition 2.1 (3) gives λ_k ≈ (-u)^{k²}, so r̊' ≈ 1. -/
  lam_ne : lam ≠ 0
  /-- (5.12) with ε = 1/2. The constant may depend on σ here; this is weaker than (5.12). -/
  N_bd : ∀ i, ∀ σ ∈ strip η, ∃ C : ℝ, ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖N i σ z‖ ≤ C * (-z) ^ (1 / 2 : ℝ)
  /-- (5.13) with ε = 1/2, same remark. -/
  h_bd : ∀ i, ∀ σ ∈ strip η, ∃ C : ℝ, ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖h i σ z‖ ≤ C * (-z) ^ (1 / 2 : ℝ)
  /-- Proposition 5.26: r̂_out,σ solves 𝓛 = 0 for σ ≠ -q_k. -/
  r_solves : ∀ σ ∈ strip η, σ ≠ -(1 - k ^ 2) → Solves k lam N h σ (r1 σ) (r2 σ)
  /-- Proposition 5.26: Ψ̂_out,σ solves 𝓛 = 0 for σ ≠ -q_k. -/
  p_solves : ∀ σ ∈ strip η, σ ≠ -(1 - k ^ 2) → Solves k lam N h σ (p1 σ) (p2 σ)
  /-- (5.86) with (5.88), ε = 1/4. -/
  r_lead : ∀ σ ∈ strip η, ∃ C : ℝ, ∀ z ∈ Icc (-1 / 2 : ℝ) 0,
    ‖r1 σ z - 1‖ ≤ C * (-z) ^ (1 / 2 : ℝ) ∧
    ‖r2 σ z - k * (1 - k ^ 2) / σ‖ ≤ C * (-z) ^ (1 / 2 : ℝ)
  /-- (5.87) with (5.88), ε = 1/4. -/
  p_lead : ∀ σ ∈ strip η, ∃ C : ℝ, ∀ z ∈ Icc (-1 / 2 : ℝ) 0,
    ‖p1 σ z‖ ≤ C * (-z) ^ (1 / 2 : ℝ) ∧
    ‖p2 σ z - (1 + σ / (1 - k ^ 2))‖ ≤ C * (-z) ^ (1 / 2 : ℝ)
  /-- Proposition 5.26: "Z_{i,σ}(z) are holomorphic functions of σ in the region". Used for Ψ̂_out. -/
  p_holo : ∀ z ∈ Icc (-1 / 2 : ℝ) 0,
    DifferentiableOn ℂ (fun σ => p1 σ z) (strip η) ∧ DifferentiableOn ℂ (fun σ => p2 σ z) (strip η)
  /-- (5.90) for σ near -1 only, with the right side replaced by one constant M. -/
  p_C2 : ∃ ρ > (0 : ℝ), ∃ M : ℝ, ∀ σ ∈ strip η, ‖σ + 1‖ < ρ → ∀ z ∈ Ioo (-1 / 2 : ℝ) 0,
    ‖p1 σ z‖ ≤ M ∧ ‖p2 σ z‖ ≤ M ∧ ‖deriv (p1 σ) z‖ ≤ M ∧ ‖deriv (p2 σ) z‖ ≤ M ∧
    ‖deriv (deriv (p1 σ)) z‖ ≤ M ∧ ‖deriv (deriv (p2 σ)) z‖ ≤ M
  /-- Proposition 2.1: r̊ ∈ C^{2,p_k k²}([-1,0]), used as C². -/
  rc_C2 : ContDiffOn ℝ 2 rc (Icc (-1) 0)
  /-- Proposition 2.1 (3). -/
  rc_center : rc (-1) = 0
  /-- Proposition 2.1, gauge r(u,0) = -u. -/
  rc_cone : rc 0 = 1
  /-- λ₀ := dr̊/dz (0). -/
  rc_slope : HasDerivWithinAt rc lam (Icc (-1) 0) 0
  /-- Proof of Proposition 5.38: (0, r̊) solves 𝓛 = 0 at σ = -1. -/
  shift_solves : Solves k lam N h (-1) (fun _ => 0) (fun z => (rc z : ℂ))

/-! ### Calculus -/

lemma near_sub : Ioo (-1 / 2 : ℝ) 0 ⊆ Ioo (-1) 0 := Ioo_subset_Ioo_left (by norm_num)

lemma cone_neBot : (𝓝[Ioo (-1 / 2) 0] (0 : ℝ)).NeBot := by
  rw [nhdsWithin_Ioo_eq_nhdsLT (by norm_num)]; infer_instance

lemma tendsto_of_half {f : ℝ → ℂ} {a : ℂ} {C : ℝ}
    (h : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖f z - a‖ ≤ C * (-z) ^ (1 / 2 : ℝ)) :
    Tendsto f (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 a) := by
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hc : Tendsto (fun z : ℝ => C * (-z) ^ (1 / 2 : ℝ)) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
    have hc : ContinuousAt (fun z : ℝ => (-z) ^ (1 / 2 : ℝ)) 0 :=
      continuousAt_id.neg.rpow_const (Or.inr (by norm_num))
    have h1 := hc.tendsto
    rw [neg_zero, Real.zero_rpow (by norm_num)] at h1
    simpa using (h1.mono_left nhdsWithin_le_nhds).const_mul C
  exact squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _)
    (eventually_mem_nhdsWithin.mono h) hc

lemma tendsto_mul_bdd {u v : ℝ → ℂ} {M : ℝ} (hu : Tendsto u (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0))
    (hv : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖v z‖ ≤ M) :
    Tendsto (fun z => u z * v z) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
  have h1 : Tendsto (fun z => ‖u z‖ * M) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
    simpa using hu.norm.mul_const M
  refine squeeze_zero_norm' (eventually_mem_nhdsWithin.mono fun z hz => ?_) h1
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_left (hv z hz) (norm_nonneg _)

/-- Second-order Taylor bound at the cone. -/
lemma quad_bound {f : ℝ → ℂ} {L : ℂ} {M : ℝ}
    (hf : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, DifferentiableAt ℝ f z)
    (hf' : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, DifferentiableAt ℝ (deriv f) z)
    (hM : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖deriv (deriv f) z‖ ≤ M)
    (hL : Tendsto (deriv f) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 L))
    (h0 : Tendsto f (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0)) :
    ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖f z - L * z‖ ≤ M * z ^ 2 := by
  have := cone_neBot
  have hid : Tendsto (fun w : ℝ => w) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hM0 : 0 ≤ M := (norm_nonneg _).trans (hM (-1 / 4) (by constructor <;> norm_num))
  have s1 : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0, ‖L - deriv f z‖ ≤ M * (-z) := by
    intro z hz
    have hlim : Tendsto (fun w : ℝ => M * ‖w - z‖) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 (M * ‖(0 : ℝ) - z‖)) :=
      ((hid.sub_const z).norm).const_mul M
    have := le_of_tendsto_of_tendsto (hL.sub_const (deriv f z)).norm hlim
      (eventually_mem_nhdsWithin.mono fun w hw =>
        (convex_Ioo (-1 / 2 : ℝ) 0).norm_image_sub_le_of_norm_deriv_le hf' hM hz hw)
    rwa [zero_sub, norm_neg, Real.norm_of_nonpos hz.2.le] at this
  intro z hz
  have hg : ∀ w ∈ Ico z 0, HasDerivAt (fun x : ℝ => f x - L * x) (deriv f w - L) w := by
    intro w hw
    have hw' : w ∈ Ioo (-1 / 2 : ℝ) 0 := ⟨hz.1.trans_le hw.1, hw.2⟩
    have hx : HasDerivAt (fun x : ℝ => L * (x : ℂ)) L w := by
      simpa using (Complex.ofRealCLM.hasDerivAt (x := w)).const_mul L
    exact (hf w hw').hasDerivAt.sub hx
  have hb : ∀ w ∈ Ico z 0, ‖deriv (fun x : ℝ => f x - L * x) w‖ ≤ M * (-z) := by
    intro w hw
    have hw' : w ∈ Ioo (-1 / 2 : ℝ) 0 := ⟨hz.1.trans_le hw.1, hw.2⟩
    rw [(hg w hw).deriv, norm_sub_rev]
    exact (s1 w hw').trans (mul_le_mul_of_nonneg_left (by linarith [hw.1]) hM0)
  have hlimL : Tendsto (fun w : ℝ => (f w - L * w) - (f z - L * z)) (𝓝[Ioo (-1 / 2) 0] 0)
      (𝓝 ((0 - L * (0 : ℝ)) - (f z - L * z))) :=
    (h0.sub (((Complex.continuous_ofReal.tendsto 0).comp hid).const_mul L)).sub_const _
  have hlim : Tendsto (fun w : ℝ => M * (-z) * ‖w - z‖) (𝓝[Ioo (-1 / 2) 0] 0)
      (𝓝 (M * (-z) * ‖(0 : ℝ) - z‖)) := ((hid.sub_const z).norm).const_mul _
  have hev : ∀ᶠ w in 𝓝[Ioo (-1 / 2) 0] (0 : ℝ), w ∈ Ico z 0 := by
    filter_upwards [eventually_mem_nhdsWithin,
      nhdsWithin_le_nhds (Ioi_mem_nhds hz.2)] with w hw hw2
    exact ⟨le_of_lt hw2, hw.2⟩
  have := le_of_tendsto_of_tendsto hlimL.norm hlim (hev.mono fun w hw =>
    (convex_Ico z 0).norm_image_sub_le_of_norm_deriv_le
      (fun x hx => (hg x hx).differentiableAt) hb ⟨le_rfl, hz.2⟩ hw)
  rw [show ‖(0 : ℝ) - z‖ = -z by rw [zero_sub, norm_neg, Real.norm_of_nonpos hz.2.le]] at this
  simp only [Complex.ofReal_zero, mul_zero, neg_zero, zero_sub, norm_neg] at this
  calc _ ≤ _ := this
    _ = M * z ^ 2 := by ring

/-! ### The slope of the first component of Ψ̂_out,-1 -/

/-- The value of ã_{1,σ} printed after (5.45). The paper prints it for the model solution Ψ_{+,σ} of
𝓛_p = 0; `slope_off_neg_one` proves it for the solution Ψ̂_out,σ of the full system 𝓛 = 0. -/
noncomputable def aTilde (k lam : ℝ) (σ : ℂ) : ℂ :=
  -(2 * k * lam * (1 + k ^ 2) / (σ - k ^ 2)) * (1 + σ / (1 - k ^ 2))

lemma aTilde_neg_one {k lam : ℝ} (hk : k ^ 2 < 1) :
    aTilde k lam (-1) = ((-2 * k ^ 3 * lam / (1 - k ^ 2) : ℝ) : ℂ) := by
  have h1 : (1 - (k : ℂ) ^ 2) ≠ 0 := by
    exact_mod_cast (show (1 - k ^ 2 : ℝ) ≠ 0 by linarith)
  have h2 : (-1 - (k : ℂ) ^ 2) ≠ 0 := by
    exact_mod_cast (show (-1 - k ^ 2 : ℝ) ≠ 0 by nlinarith [sq_nonneg k])
  unfold aTilde; push_cast
  field_simp
  ring

variable {k η lam : ℝ} {N h : Fin 4 → ℂ → ℝ → ℂ} {r1 r2 p1 p2 : ℂ → ℝ → ℂ} {rc : ℝ → ℝ}

/-- For σ ≠ -1 near -1, the equation (5.7) at z → 0 forces the slope: ∂_z Ψ̂_out^{(1)} → -ã_{1,σ}. -/
theorem slope_off_neg_one (P : Printed k η lam N h r1 r2 p1 p2 rc) {σ : ℂ} (hσ : σ ∈ strip η)
    (hq : σ ≠ -(1 - k ^ 2)) (h1 : σ ≠ -1) {M : ℝ}
    (hM : ∀ z ∈ Ioo (-1 / 2 : ℝ) 0,
      ‖p1 σ z‖ ≤ M ∧ ‖p2 σ z‖ ≤ M ∧ ‖deriv (p1 σ) z‖ ≤ M ∧ ‖deriv (p2 σ) z‖ ≤ M ∧
      ‖deriv (deriv (p1 σ)) z‖ ≤ M ∧ ‖deriv (deriv (p2 σ)) z‖ ≤ M) :
    Tendsto (deriv (p1 σ)) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 (-aTilde k lam σ)) := by
  have h1' : 1 + σ ≠ 0 := fun e => h1 (by linear_combination e)
  have hz : Tendsto (fun z : ℝ => (1 - k ^ 2 : ℂ) * z) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
    have : Continuous fun z : ℝ => (1 - k ^ 2 : ℂ) * z := by fun_prop
    simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
  have coef : ∀ {F : Fin 4 → ℂ → ℝ → ℂ} (i), (∃ C : ℝ, ∀ z ∈ Ioo (-1 / 2 : ℝ) 0,
      ‖F i σ z‖ ≤ C * (-z) ^ (1 / 2 : ℝ)) → Tendsto (F i σ) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
    rintro F i ⟨C, hC⟩
    exact tendsto_of_half (C := C) fun z hz => by simpa using hC z hz
  obtain ⟨C, hC⟩ := P.p_lead σ hσ
  have t1 : Tendsto (p1 σ) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) :=
    tendsto_of_half (C := C) fun z hz => by simpa using (hC z (Ioo_subset_Icc_self hz)).1
  have t2 : Tendsto (p2 σ) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 (1 + σ / (1 - k ^ 2))) :=
    tendsto_of_half (C := C) fun z hz => (hC z (Ioo_subset_Icc_self hz)).2
  have a0 := tendsto_mul_bdd hz fun z hz => (hM z hz).2.2.2.2.1
  have a1 := tendsto_mul_bdd (coef 0 (P.N_bd 0 σ hσ)) fun z hz => (hM z hz).2.2.1
  have a2 := tendsto_mul_bdd (coef 1 (P.N_bd 1 σ hσ)) fun z hz => (hM z hz).2.2.2.1
  have a3 := tendsto_mul_bdd (coef 0 (P.h_bd 0 σ hσ)) fun z hz => (hM z hz).1
  have a4 := tendsto_mul_bdd (coef 1 (P.h_bd 1 σ hσ)) fun z hz => (hM z hz).2.1
  have tot := (((((((a1.add a2).add a3).add a4).sub a0).sub (t1.const_mul (d1 k lam σ))).sub
    (t2.const_mul (d2 k lam σ))).const_mul (1 + σ)⁻¹)
  have e : (1 + σ)⁻¹ * (0 + 0 + 0 + 0 - 0 - d1 k lam σ * 0
      - d2 k lam σ * (1 + σ / (1 - k ^ 2))) = -aTilde k lam σ := by
    unfold d2 aTilde
    field_simp
    ring
  rw [e] at tot
  refine tot.congr' (eventually_mem_nhdsWithin.mono fun z hz => ?_)
  have := (P.p_solves σ hσ hq z (near_sub hz)).2.1
  rw [inv_mul_eq_iff_eq_mul₀ h1']
  linear_combination -this

lemma strip_mem_nhds (hη : 0 < η) (hη' : η < 1 / 2) : strip η ∈ 𝓝 (-1 : ℂ) := by
  have h1 : ∀ᶠ σ : ℂ in 𝓝 (-1), -1 - η < σ.re :=
    Complex.continuous_re.continuousAt.eventually (Ioi_mem_nhds (by simp; linarith))
  have h2 : ∀ᶠ σ : ℂ in 𝓝 (-1), σ.re < -η :=
    Complex.continuous_re.continuousAt.eventually (Iio_mem_nhds (by simp; linarith))
  filter_upwards [h1, h2] with σ a b using ⟨a.le, b.le⟩

/-- **Slope of Ψ̂_out at σ = -1.** The first component of Ψ̂_out,-1 is
`(-2k³λ₀/q_k)(-z) + O(z²)`. -/
theorem psi_out_first_component (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ∃ M : ℝ, ∀ z ∈ Ioo (-1 / 2 : ℝ) 0,
      ‖p1 (-1) z - ((-2 * k ^ 3 * lam / (1 - k ^ 2) : ℝ) : ℂ) * (-z)‖ ≤ M * z ^ 2 := by
  have hk1 : k ^ 2 < 1 := by linarith [P.k_lt]
  have hkpos : 0 < k ^ 2 := pow_pos P.k_pos 2
  obtain ⟨ρ, hρ, M, hM⟩ := P.p_C2
  refine ⟨M, fun z hz => ?_⟩
  have hS := strip_mem_nhds P.η_pos P.η_lt
  have hqne : (-1 : ℂ) ≠ -(1 - (k : ℂ) ^ 2) := by
    intro e
    have : ((k ^ 2 : ℝ) : ℂ) = 0 := by push_cast; linear_combination -e
    exact hkpos.ne' (by exact_mod_cast this)
  have hball : ∀ᶠ σ : ℂ in 𝓝 (-1), ‖σ + 1‖ < ρ := by
    have := Metric.ball_mem_nhds (-1 : ℂ) hρ
    filter_upwards [this] with σ hσ
    simpa [dist_eq_norm] using hσ
  have hev : ∀ᶠ σ in 𝓝[≠] (-1 : ℂ), ‖p1 σ z - -aTilde k lam σ * z‖ ≤ M * z ^ 2 := by
    filter_upwards [nhdsWithin_le_nhds hS, nhdsWithin_le_nhds hball,
      nhdsWithin_le_nhds (isOpen_ne.mem_nhds hqne), self_mem_nhdsWithin] with σ h1 h2 h3 h4
    have hb := hM σ h1 h2
    have hs := P.p_solves σ h1 h3
    obtain ⟨C, hC⟩ := P.p_lead σ h1
    exact quad_bound (fun w hw => (hs w (near_sub hw)).1.1) (fun w hw => (hs w (near_sub hw)).1.2.2.1)
      (fun w hw => (hb w hw).2.2.2.2.1) (slope_off_neg_one P h1 h3 h4 hb)
      (tendsto_of_half (C := C) fun w hw => by simpa using (hC w (Ioo_subset_Icc_self hw)).1)
      z hz
  have hcont : ContinuousAt (fun σ => ‖p1 σ z - -aTilde k lam σ * z‖) (-1) := by
    have h1 : ContinuousAt (fun σ => p1 σ z) (-1) :=
      ((P.p_holo z (Ioo_subset_Icc_self hz)).1.differentiableAt hS).continuousAt
    have h2 : (-1 : ℂ) - k ^ 2 ≠ 0 := by
      exact_mod_cast (show (-1 - k ^ 2 : ℝ) ≠ 0 by linarith)
    have h3 : ContinuousAt (aTilde k lam) (-1) := by
      unfold aTilde
      exact ((continuousAt_const.div (continuousAt_id.sub continuousAt_const) h2).neg).mul
        (continuousAt_const.add (continuousAt_id.div_const _))
    exact (h1.sub (h3.neg.mul continuousAt_const)).norm
  have := le_of_tendsto (hcont.tendsto.mono_left nhdsWithin_le_nhds) hev
  rw [aTilde_neg_one hk1] at this
  convert this using 2
  ring

/-- The first component of Ψ̂_out,-1 is not identically zero on (-1/2, 0). -/
theorem psi_out_first_ne_zero (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ∃ z ∈ Ioo (-1 / 2 : ℝ) 0, p1 (-1) z ≠ 0 := by
  by_contra! hc
  obtain ⟨M, hM⟩ := psi_out_first_component P
  set A : ℝ := -2 * k ^ 3 * lam / (1 - k ^ 2) with hA
  have hA0 : A ≠ 0 := by
    have : 1 - k ^ 2 ≠ 0 := by linarith [P.k_lt]
    exact div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_pos P.k_pos 3).ne') P.lam_ne) this
  have := cone_neBot
  have hid : Tendsto (fun w : ℝ => M * (-w)) (𝓝[Ioo (-1 / 2) 0] 0) (𝓝 0) := by
    have : Continuous fun w : ℝ => M * (-w) := by fun_prop
    simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
  have hle : |A| ≤ 0 := by
    refine ge_of_tendsto hid (eventually_mem_nhdsWithin.mono fun z hz => ?_)
    have h1 := hM z hz
    have hz0 : 0 < -z := by linarith [hz.2]
    rw [hc z hz, zero_sub, norm_neg, norm_mul, norm_neg, Complex.norm_real, Complex.norm_real,
      Real.norm_eq_abs, Real.norm_of_nonpos hz.2.le] at h1
    nlinarith
  exact hA0 (abs_nonpos_iff.mp hle)

/-! ### Consequences for Proposition 5.38, Definition 5.39, and Lemma 5.36 -/

/-- Proposition 5.38, proof: "(0, r̊(z)) is a multiple of Ψ̂_out,-1". The printed facts refute it,
already on [-1/2, 0]. -/
theorem shift_not_multiple (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ¬ ∃ c : ℂ, ∀ z ∈ Icc (-1 / 2 : ℝ) 0, (0 : ℂ) = c * p1 (-1) z ∧ (rc z : ℂ) = c * p2 (-1) z := by
  rintro ⟨c, hc⟩
  obtain ⟨z, hz, hne⟩ := psi_out_first_ne_zero P
  have h0 : c = 0 := by
    rcases mul_eq_zero.mp (hc z (Ioo_subset_Icc_self hz)).1.symm with h | h
    · exact h
    · exact absurd h hne
  have := (hc 0 (by constructor <;> norm_num)).2
  rw [P.rc_cone, h0] at this
  simp at this

/-- Definition 5.39: "Ψ̂_out,-1 = (0, a_* r̊)". No constant a_* exists. -/
theorem def_5_39_fails (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ¬ ∃ a : ℂ, ∀ z ∈ Icc (-1 / 2 : ℝ) 0, p1 (-1) z = 0 ∧ p2 (-1) z = a * rc z := by
  rintro ⟨a, ha⟩
  obtain ⟨z, hz, hne⟩ := psi_out_first_ne_zero P
  exact hne (ha z (Ioo_subset_Icc_self hz)).1

/-- `(f, g)` is a linear combination of r̂_out,σ and Ψ̂_out,σ: no ingoing part in (5.113),
checked near the cone only, on [-1/2, 0]. This is weaker than equality on [-1, 0]. -/
def InOutSpan (r1 r2 p1 p2 : ℂ → ℝ → ℂ) (σ : ℂ) (f g : ℝ → ℂ) : Prop :=
  ∃ A B : ℂ, ∀ z ∈ Icc (-1 / 2 : ℝ) 0, f z = A * r1 σ z + B * p1 σ z ∧ g z = A * r2 σ z + B * p2 σ z

lemma strip_neg_one (hη : 0 < η) (hη' : η < 1 / 2) : (-1 : ℂ) ∈ strip η := by
  constructor <;> simp <;> linarith

/-- (0, r̊) is not in the span of the two outgoing solutions at σ = -1. -/
theorem shift_not_in_span (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ¬ InOutSpan r1 r2 p1 p2 (-1) (fun _ => 0) (fun z => (rc z : ℂ)) := by
  rintro ⟨A, B, hAB⟩
  have hs := strip_neg_one P.η_pos P.η_lt
  obtain ⟨C, hC⟩ := P.r_lead _ hs
  obtain ⟨C', hC'⟩ := P.p_lead _ hs
  have e : (-(0 : ℝ)) ^ (1 / 2 : ℝ) = 0 := by rw [neg_zero]; exact Real.zero_rpow (by norm_num)
  have hr := (hC 0 (by constructor <;> norm_num)).1
  have hp := (hC' 0 (by constructor <;> norm_num)).1
  rw [e, mul_zero, norm_le_zero_iff] at hr hp
  have h0 := (hAB 0 (by constructor <;> norm_num)).1
  have hr' : r1 (-1) 0 = 1 := by linear_combination hr
  rw [hr', hp] at h0
  have hA : A = 0 := by linear_combination -h0
  refine shift_not_multiple P ⟨B, fun z hz => ?_⟩
  simpa [hA] using hAB z hz

/-- Lemma 5.36 as printed. "Satisfies the outgoing boundary condition" is read as in its proof:
no ingoing part in (5.113). α is the smallest integer larger than Re(-(σ+k²)/q_k).
"C^α up to z = 0" is read as C^α on [-1/2, 0]. -/
def Lemma536 (k η lam : ℝ) (N h : Fin 4 → ℂ → ℝ → ℂ) (r1 r2 p1 p2 : ℂ → ℝ → ℂ) : Prop :=
  ∀ σ ∈ strip η, σ ≠ -(1 - k ^ 2) → ∀ f g : ℝ → ℂ, Solves k lam N h σ f g →
    (InOutSpan r1 r2 p1 p2 σ f g ↔
      ContDiffOn ℝ (lemmaAlpha (-(σ + k ^ 2) / (1 - k ^ 2)).re) f (Icc (-1 / 2) 0) ∧
      ContDiffOn ℝ (lemmaAlpha (-(σ + k ^ 2) / (1 - k ^ 2)).re) g (Icc (-1 / 2) 0))

lemma alpha_neg_one (hk : k ^ 2 < 1) :
    lemmaAlpha (-((-1 : ℂ) + k ^ 2) / (1 - k ^ 2)).re = 2 := by
  have : (-((-1 : ℂ) + k ^ 2) / (1 - k ^ 2)) = ((ingoingExp k (-1) : ℝ) : ℂ) := by
    unfold ingoingExp; push_cast; ring
  rw [this, Complex.ofReal_re, lemmaAlpha_at_neg_one hk]

lemma neg_one_ne_neg_q (hk : 0 < k) : (-1 : ℂ) ≠ -(1 - (k : ℂ) ^ 2) := by
  intro e
  have : ((k ^ 2 : ℝ) : ℂ) = 0 := by push_cast; linear_combination -e
  exact (pow_pos hk 2).ne' (by exact_mod_cast this)

/-- r̊ is C² as a complex-valued function. -/
lemma rc_C2' (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ContDiffOn ℝ 2 (fun z => (rc z : ℂ)) (Icc (-1 / 2) 0) :=
  Complex.ofRealCLM.contDiff.comp_contDiffOn
    (P.rc_C2.mono (Icc_subset_Icc_left (by norm_num)))

/-- **Lemma 5.36 contradicts the other printed facts.** The counterexample is the paper's own
solution (0, r̊) at σ = -1: it is C², and it is not a combination of r̂_out,-1 and Ψ̂_out,-1. -/
theorem lemma_5_36_fails (P : Printed k η lam N h r1 r2 p1 p2 rc) :
    ¬ Lemma536 k η lam N h r1 r2 p1 p2 := by
  intro L
  have hk1 : k ^ 2 < 1 := by linarith [P.k_lt]
  refine shift_not_in_span P ((L (-1) (strip_neg_one P.η_pos P.η_lt) (neg_one_ne_neg_q P.k_pos)
    _ _ P.shift_solves).mpr ?_)
  rw [alpha_neg_one hk1]
  exact ⟨contDiffOn_const, rc_C2' P⟩

/-- **No reading of "outgoing boundary condition" at σ = -1 repairs the proof.** Let `Out` be any
condition on pairs of functions. If C² solutions satisfy `Out` (the direction of Lemma 5.36 that
Proposition 5.38 uses), then solutions with `Out` are not all combinations of r̂_out,-1, Ψ̂_out,-1. -/
theorem no_reading_of_outgoing (P : Printed k η lam N h r1 r2 p1 p2 rc)
    (Out : (ℝ → ℂ) → (ℝ → ℂ) → Prop)
    (h1 : ∀ f g, Solves k lam N h (-1) f g → ContDiffOn ℝ 2 f (Icc (-1 / 2) 0) →
      ContDiffOn ℝ 2 g (Icc (-1 / 2) 0) → Out f g) :
    ¬ ∀ f g, Solves k lam N h (-1) f g → Out f g → InOutSpan r1 r2 p1 p2 (-1) f g :=
  fun h2 => shift_not_in_span P
    (h2 _ _ P.shift_solves (h1 _ _ P.shift_solves contDiffOn_const (rc_C2' P)))

/-! ### The model system 𝓛_p = 0 of (5.14): an explicit counterexample -/

/-- (5.44) at general σ, as a function of (a₀, A₀). -/
noncomputable def a1Printed (k lam : ℝ) (σ a0 A0 : ℂ) : ℂ :=
  -(k ^ 2 * σ + k ^ 2 * (2 + k ^ 2)) * (lam / (σ - k ^ 2)) * a0
    - 2 * k * lam * (1 + k ^ 2) / (σ - k ^ 2) * A0

/-- At σ = -1 the pair `(-z, 1/(kλ₀))` solves 𝓛_p = 0 exactly (N = h = 0). -/
theorem model_solution (hk : k ≠ 0) (hl : lam ≠ 0) :
    Solves k lam 0 0 (-1) (fun z => -(z : ℂ)) (fun _ => 1 / (k * lam)) := by
  have hk' : (k : ℂ) ≠ 0 := by exact_mod_cast hk
  have hl' : (lam : ℂ) ≠ 0 := by exact_mod_cast hl
  have hd : deriv (fun z : ℝ => -(z : ℂ)) = fun _ => -1 := by
    ext z
    exact ((Complex.ofRealCLM.hasDerivAt (x := z)).neg).deriv.trans (by simp)
  intro z _
  refine ⟨⟨(Complex.ofRealCLM.differentiableAt).neg, by fun_prop, by rw [hd]; fun_prop,
    by simp⟩, ?_, ?_⟩
  · simp [hd, d1, d2]
  · simp only [hd, d3, deriv_const', deriv_const, Pi.zero_apply]
    field_simp
    ring

/-- That solution is smooth and is not a combination of the two outgoing solutions r_{+,-1},
Ψ_{+,-1} of Proposition 5.14. Hypotheses: their values at z = 0 from (5.39), (5.40), and the first
components' slopes from (5.44). (`d/dz` at 0 is minus the coefficient of -z.) -/
theorem model_counterexample (hk : k ≠ 0) (hk1 : k ^ 2 < 1) (hl : lam ≠ 0)
    {R1 R2 S1 S2 : ℝ → ℂ}
    (R10 : R1 0 = 1) (S10 : S1 0 = 0) (S20 : S2 0 = 1 + (-1) / (1 - k ^ 2))
    (S1' : HasDerivWithinAt S1 (-a1Printed k lam (-1) 0 (1 + (-1) / (1 - k ^ 2))) (Icc (-1) 0) 0) :
    ContDiff ℝ ⊤ (fun z : ℝ => -(z : ℂ)) ∧
    ¬ ∃ A B : ℂ, ∀ z ∈ Icc (-1 : ℝ) 0,
      -(z : ℂ) = A * R1 z + B * S1 z ∧ 1 / (k * lam : ℂ) = A * R2 z + B * S2 z := by
  have hk' : (k : ℂ) ≠ 0 := by exact_mod_cast hk
  have hl' : (lam : ℂ) ≠ 0 := by exact_mod_cast hl
  have hq : (1 - (k : ℂ) ^ 2) ≠ 0 := by
    exact_mod_cast (show (1 - k ^ 2 : ℝ) ≠ 0 by linarith)
  have hs : (-1 - (k : ℂ) ^ 2) ≠ 0 := by
    exact_mod_cast (show (-1 - k ^ 2 : ℝ) ≠ 0 by nlinarith [sq_nonneg k])
  refine ⟨Complex.ofRealCLM.contDiff.neg, ?_⟩
  rintro ⟨A, B, hAB⟩
  have h0 := hAB 0 (by simp)
  have hA : A = 0 := by have := h0.1; rw [R10, S10] at this; simpa using this.symm
  subst hA
  have hB := h0.2
  rw [S20] at hB
  have u : UniqueDiffWithinAt ℝ (Icc (-1 : ℝ) 0) 0 := uniqueDiffOn_Icc (by norm_num) 0 (by simp)
  have e1 : HasDerivWithinAt (fun z : ℝ => -(z : ℂ)) (-1) (Icc (-1) 0) 0 := by
    have := (Complex.ofRealCLM.hasDerivAt (x := 0)).neg.hasDerivWithinAt (s := Icc (-1) 0)
    rw [Complex.ofRealCLM_apply, Complex.ofReal_one] at this
    exact this
  have e2 := (S1'.const_mul B).congr (fun z hz => by simpa using (hAB z hz).1)
    (by simpa using (hAB 0 (by simp)).1)
  have e3 := u.eq_deriv _ e1 e2
  have ha : ∀ X : ℂ, a1Printed k lam (-1) 0 X = 2 * k * lam * X := by
    intro X
    unfold a1Printed
    field_simp
    ring
  rw [ha] at e3
  have e4 : (1 : ℂ) = 2 * (k * lam) * (B * (1 + -1 / (1 - k ^ 2))) := by
    linear_combination -e3
  have e5 : B * (1 + -1 / (1 - (k : ℂ) ^ 2)) = 1 / (k * lam) := by
    linear_combination -hB
  rw [e5] at e4
  field_simp at e4
  norm_num at e4

end SinghZheng
