import Flrw.GowdyNPCone

/-! # Regions of a Gowdy spacetime: speed bounds and `KasnerOn`

* `SpeedBd`, `GowdySol.speedBd`: coordinate speeds at most `C/t`, and `|dθ/dt| ≤ 1`, for each solution.
* `GowdySol.region_cone`: `ConeReg` on a region.
* `GowdySol.kasnerOn_strip`: a strip of angles with `√K ≤ 1 - δ`. The direction `θ` expands toward `t = 0`.
* `GowdySol.kasnerOn_wedge`: a wedge `|θ - θ₀| < 4t` with `|√K - 1| ≥ δ`. The metric is multiplied by a function; the light
  cones do not change. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- Timelike vectors have `|dθ/dt| ≤ 1` and coordinate speeds at most `C/t`. -/
def SpeedBd (𝔥 : Met 3) (T C : ℝ) : Prop := ∀ z v : V 3, 0 < z 0 → z 0 ≤ T → FutAt 𝔥 z v →
  |v 1| ≤ v 0 ∧ ∀ j : Fin 3, |v j.succ| ≤ C / z 0 * v 0

theorem rpow_exp {t : ℝ} (ht : 0 < t) (a : ℝ) : t ^ a = Real.exp (-a * -Real.log t) := by
  rw [Real.rpow_def_of_pos ht]; congr 1; ring

theorem exp_le_sq {x s : ℝ} (hx : x ≤ s) (h0 : 0 ≤ s) (h1 : s ≤ 1) : Real.exp x ≤ (1 + s) ^ 2 := by
  have h2 := (abs_le.1 (Real.abs_exp_sub_one_sub_id_le (x := s) (by rwa [abs_of_nonneg h0]))).2
  have h3 := Real.exp_le_exp.2 hx
  nlinarith

/-- The strip `0 < t < e^{-τ₂}`, `|θ - θ₀| < ρ`. -/
def stripτ (θ₀ τ₂ ρ : ℝ) : Set (V 3) := {z | 0 < z 0 ∧ τ₂ ≤ -Real.log (z 0) ∧ |z 1 - θ₀| < ρ}

/-- The wedge `0 < t ≤ e^{-τ₂}`, `|θ - θ₀| < 4t`. -/
def wedge (θ₀ τ₂ : ℝ) : Set (V 3) := {z | 0 < z 0 ∧ τ₂ ≤ -Real.log (z 0) ∧ |z 1 - θ₀| < 4 * z 0}

theorem uIcc_abs {θ₀ a b s r : ℝ} (ha : |a - θ₀| < r) (hb : |b - θ₀| < r) (hs : s ∈ uIcc a b) : |s - θ₀| < r := by
  rw [abs_lt] at *
  rcases mem_uIcc.1 hs with h | h <;> constructor <;> linarith [h.1, h.2, ha.1, ha.2, hb.1, hb.2]

/-- `gam` along the points of the spacetime. -/
noncomputable def gamz (P Q lam : ℝ → ℝ → ℝ) (z : V 3) (x y : ℝ) : ℝ :=
  gam (P (-Real.log (z 0)) (z 1)) (Q (-Real.log (z 0)) (z 1)) (lam (-Real.log (z 0)) (z 1)) (-Real.log (z 0)) x y

/-- The metric for functions of `τ = -ln t` and `θ`. -/
noncomputable def gowdyτ (P Q lam : ℝ → ℝ → ℝ) : Met 3 :=
  gowdyNP (fun t θ => P (-Real.log t) θ) (fun t θ => Q (-Real.log t) θ) fun t θ => lam (-Real.log t) θ

theorem futAt_gowdyτ {P Q lam : ℝ → ℝ → ℝ} {z v : V 3} (h0 : 0 < z 0) : FutAt (gowdyτ P Q lam) z v ↔
    0 < v 0 ∧ v 1 ^ 2 + gamz P Q lam z (v 2) (v 3) < v 0 ^ 2 := futAt_gowdyNP h0

namespace GowdySol

variable {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ)
include X

/-- **Speed bound for each solution.** Only equations (4), (5) for `λ` and the period in `θ` are used. -/
theorem speedBd : ∃ C, SpeedBd (gowdyτ P Q lam) 1 C := by
  obtain ⟨c, hc, h⟩ := X.gam_init 0
  refine ⟨1 + 1 / √c, fun z v h0 h1 hv => ?_⟩
  obtain ⟨h2, h3⟩ := (futAt_gowdyτ h0).1 hv
  have hτ : 0 ≤ -Real.log (z 0) := neg_nonneg.2 (Real.log_nonpos h0.le h1)
  have h4 := X.gam_growth (θ := z 1) hτ le_rfl (fun _ _ => abs_nonneg _) (v 2) (v 3)
  have e : Real.exp ((-2 + 0 ^ 2 / 2) * (-Real.log (z 0) - 0)) = z 0 ^ 2 := by
    rw [show (-2 + 0 ^ 2 / 2) * (-Real.log (z 0) - 0) = ((2 : ℕ) : ℝ) * Real.log (z 0) by push_cast; ring, Real.exp_natCast_mul,
      Real.exp_log h0]
  rw [e] at h4
  have h5 := (mul_le_mul_of_nonneg_left (h (z 1) (v 2) (v 3)) (sq_nonneg (z 0))).trans h4
  have h6 := gam_nonneg (P (-Real.log (z 0)) (z 1)) (Q (-Real.log (z 0)) (z 1)) (lam (-Real.log (z 0)) (z 1)) (-Real.log (z 0)) (v 2) (v 3)
  unfold gamz at h3
  have hs := Real.sqrt_pos.2 hc
  have h7 : |v 1| ≤ v 0 := abs_le_of_sq_le_sq (by linarith) h2.le
  have key : ∀ x : ℝ, x ^ 2 ≤ v 2 ^ 2 + v 3 ^ 2 → |x| ≤ (1 + 1 / √c) / z 0 * v 0 := fun x hx => by
    have h8 : |√c * z 0 * x| ≤ v 0 := abs_le_of_sq_le_sq (by
      rw [mul_pow, mul_pow, Real.sq_sqrt hc.le]
      have := mul_le_mul_of_nonneg_left hx (by positivity : 0 ≤ c * z 0 ^ 2)
      nlinarith [sq_nonneg (v 1)]) h2.le
    rw [abs_mul, abs_of_pos (mul_pos hs h0)] at h8
    have h9 : |x| ≤ 1 / √c / z 0 * v 0 := by
      rw [div_div, div_mul_eq_mul_div, one_mul, le_div_iff₀ (mul_pos hs h0)]; linarith
    have : 0 ≤ 1 / z 0 * v 0 := by positivity
    rw [add_div, add_mul]; linarith
  refine ⟨h7, fun j => ?_⟩
  fin_cases j
  · change |v 1| ≤ _
    refine h7.trans (le_mul_of_one_le_left h2.le ((one_le_div h0).2 ?_))
    have : 0 < 1 / √c := by positivity
    linarith
  · exact key (v 2) (by linarith [sq_nonneg (v 3)])
  · exact key (v 3) (by linarith [sq_nonneg (v 2)])

/-- **Cone bounds on a region.** `hback`: `√K` stays away from `1` at the angles of the region, for all earlier `τ ≥ τ₁`.
`hacr`: bounds of the two energy densities between two points of the region with the same time. -/
theorem region_cone {τ₁ δ M L e : ℝ} (hδ : 0 < δ) (hδ1 : δ ≤ 1) (hM : 0 ≤ M) (hL : 0 ≤ L) (he : 0 < e) :
    ∃ τ₂, 0 ≤ τ₂ ∧ τ₁ ≤ τ₂ ∧ ∀ S : Set (V 3), (∀ z ∈ S, 0 < z 0 ∧ τ₂ ≤ -Real.log (z 0)) →
      (∀ z ∈ S, ∀ σ ∈ Icc τ₁ (-Real.log (z 0)), δ ≤ |√(hyp (P σ (z 1)) (Pt σ (z 1)) (Qt σ (z 1))) - 1|) →
      (∀ z ∈ S, ∀ z' ∈ S, z' 0 = z 0 → ∀ s ∈ uIcc (z 1) (z' 1),
        hyp (P (-Real.log (z 0)) s) (Pt (-Real.log (z 0)) s) (Qt (-Real.log (z 0)) s) ≤ M ^ 2 ∧
        hyp (P (-Real.log (z 0)) s) (Pθ (-Real.log (z 0)) s) (Qθ (-Real.log (z 0)) s) ≤
          (L * Real.exp ((1 - e) * -Real.log (z 0))) ^ 2) →
      ConeReg S (gamz P Q lam) := by
  obtain ⟨c, hc, h⟩ := X.gam_init τ₁
  have hδ2 : 0 < δ ^ 2 := by positivity
  have hδ3 : δ ^ 2 ≤ 1 := pow_le_one₀ hδ.le hδ1
  refine ⟨max (max 0 τ₁) (4 / δ ^ 2 * (|Real.log c| + 2 * |τ₁|)), (le_max_left _ _).trans (le_max_left _ _),
    (le_max_right _ _).trans (le_max_left _ _), fun S hS hback hacr =>
    ⟨1 - δ ^ 2 / 8, min e (δ ^ 2 / 8), (M + 1) * L, lt_min he (by positivity), by linarith, by linarith [min_le_right e (δ ^ 2 / 8)],
      by positivity, fun z hz x y => ?_, fun z hz z' hz' e0 hs x y => ?_⟩⟩
  · obtain ⟨h0, hτ⟩ := hS z hz
    have hτ1 : τ₁ ≤ -Real.log (z 0) := ((le_max_right _ _).trans (le_max_left _ _)).trans hτ
    have hτ2 := (le_max_right _ _).trans hτ
    refine le_trans ?_ (X.gam_growth hτ1 hδ.le (hback z hz) x y)
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (h (z 1) x y) (Real.exp_pos _).le)
    rw [← mul_assoc]
    refine mul_le_mul_of_nonneg_right ?_ (by positivity)
    rw [rpow_exp h0, ← Real.exp_natCast_mul]
    conv_rhs => rw [← Real.exp_log hc]
    rw [← Real.exp_add]
    refine Real.exp_le_exp.2 ?_
    set τ := -Real.log (z 0)
    have h3 : |Real.log c| + 2 * |τ₁| ≤ δ ^ 2 / 4 * τ := by
      have := mul_le_mul_of_nonneg_left hτ2 (by positivity : 0 ≤ δ ^ 2 / 4)
      rwa [← mul_assoc, show δ ^ 2 / 4 * (4 / δ ^ 2) = 1 by field_simp, one_mul] at this
    have h4 := neg_abs_le (Real.log c)
    have h5 : -(2 * |τ₁|) ≤ (2 - δ ^ 2 / 2) * τ₁ := by
      have := neg_abs_le ((2 - δ ^ 2 / 2) * τ₁)
      rw [abs_mul, abs_of_nonneg (by linarith : 0 ≤ 2 - δ ^ 2 / 2)] at this
      nlinarith [mul_nonneg hδ2.le (abs_nonneg τ₁)]
    push_cast
    linarith
  · obtain ⟨h0, hτ⟩ := hS z hz
    have hτ0 : 0 ≤ -Real.log (z 0) := ((le_max_left _ _).trans (le_max_left _ _)).trans hτ
    have hb := hacr z hz z' hz' e0
    have h1 := X.gam_across hM (by positivity : 0 ≤ L * Real.exp ((1 - e) * -Real.log (z 0))) (fun s hs => (hb s hs).1)
      (fun s hs => (hb s hs).2) x y
    unfold gamz
    rw [e0]
    refine h1.trans (mul_le_mul_of_nonneg_right (exp_le_sq ?_ ?_ hs) (gam_nonneg _ _ _ _ _ _))
    · refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
      rw [← mul_assoc, rpow_exp h0]
      refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) (by positivity)
      refine mul_le_mul_of_nonneg_right ?_ hτ0
      linarith [min_le_left e (δ ^ 2 / 8)]
    · exact mul_nonneg (mul_nonneg (by positivity) (Real.rpow_nonneg h0.le _)) (abs_nonneg _)

omit X in
theorem stripτ_pos {θ₀ τ₂ ρ : ℝ} : stripτ θ₀ τ₂ ρ ⊆ pos 3 := fun _ h => h.1

omit X in
theorem wedge_pos {θ₀ τ₂ : ℝ} : wedge θ₀ τ₂ ⊆ pos 3 := fun _ h => h.1

/-- Bounds of `λ` for `√K ≤ 1 - δ`: `λ ≤ (1 - δ/2) τ + const`. -/
theorem lam_bounds {τ₃ δ θ : ℝ} (hδ1 : δ ≤ 1) (hτ₃ : 0 ≤ τ₃)
    (h : ∀ σ ≥ τ₃, hyp (P σ θ) (Pt σ θ) (Qt σ θ) + Real.exp (-2 * σ) * hyp (P σ θ) (Pθ σ θ) (Qθ σ θ) ≤ 1 - δ / 2) {τ : ℝ}
    (hτ : τ₃ ≤ τ) : lam τ₃ θ ≤ lam τ θ ∧ lam τ θ ≤ lam τ₃ θ + (1 - δ / 2) * τ := by
  have hd := X.lam_τ'
  have cont : ContinuousOn (fun τ => lam τ θ) (Icc τ₃ τ) := fun σ _ => (hd σ θ).continuousAt.continuousWithinAt
  have dif : DifferentiableOn ℝ (fun τ => lam τ θ) (interior (Icc τ₃ τ)) := fun σ _ =>
    (hd σ θ).differentiableAt.differentiableWithinAt
  have h1 := (convex_Icc τ₃ τ).mul_sub_le_image_sub_of_le_deriv cont dif (C := 0) (fun σ _ => by
    rw [(hd σ θ).deriv]
    exact add_nonneg (hyp_nonneg _ _ _) (mul_nonneg (Real.exp_pos _).le (hyp_nonneg _ _ _))) τ₃ (left_mem_Icc.2 hτ) τ
    (right_mem_Icc.2 hτ) hτ
  have h2 := (convex_Icc τ₃ τ).image_sub_le_mul_sub_of_deriv_le cont dif (C := 1 - δ / 2) (fun σ hσ => by
    rw [(hd σ θ).deriv]; exact h σ (interior_subset hσ).1) τ₃ (left_mem_Icc.2 hτ) τ (right_mem_Icc.2 hτ) hτ
  constructor
  · linarith
  · nlinarith

/-- **Angles with velocity smaller than `1`.** On a strip with `√K ≤ 1 - δ` and `pot = O(e^{2(1-e)τ})` the metric has the
Kasner-like bounds; the direction `θ` expands toward `t = 0`. -/
theorem kasnerOn_strip {θ₀ ρ τ₁ δ L e : ℝ} (hδ : 0 < δ) (hδ1 : δ ≤ 1) (hL : 0 ≤ L) (he : 0 < e)
    (h : ∀ τ ≥ τ₁, ∀ θ, |θ - θ₀| < ρ → hyp (P τ θ) (Pt τ θ) (Qt τ θ) ≤ (1 - δ) ^ 2 ∧
      hyp (P τ θ) (Pθ τ θ) (Qθ τ θ) ≤ (L * Real.exp ((1 - e) * τ)) ^ 2) :
    ∃ τ₂, 0 ≤ τ₂ ∧ Nonempty (KasnerOn (stripτ θ₀ τ₂ ρ) (gowdyτ P Q lam)) := by
  obtain ⟨τ₂, h20, h21, hreg⟩ := X.region_cone (τ₁ := τ₁) hδ hδ1 zero_le_one hL he
  have hlim : Tendsto (fun τ : ℝ => L ^ 2 * Real.exp (-(2 * e) * τ)) atTop (𝓝 0) := by
    have h1 : Tendsto (fun τ : ℝ => -(2 * e) * τ) atTop atBot := tendsto_id.const_mul_atTop_of_neg (by linarith)
    simpa using (Real.tendsto_exp_atBot.comp h1).const_mul (L ^ 2)
  obtain ⟨τ₄, h4⟩ := eventually_atTop.1 (hlim.eventually (gt_mem_nhds (half_pos hδ)))
  set τ₃ := max τ₂ τ₄ with hτ₃
  have h30 : 0 ≤ τ₃ := h20.trans (le_max_left _ _)
  have h31 : τ₁ ≤ τ₃ := h21.trans (le_max_left _ _)
  obtain ⟨M₃, hM₃, b₃⟩ := bdd_of_periodic (f := lam τ₃) X.per_pos
    (continuous_iff_continuousAt.2 fun θ => (X.lam_θ τ₃ θ).continuousAt) (X.lam_per τ₃)
  have hcone : ConeReg (stripτ θ₀ τ₃ ρ) (gamz P Q lam) := by
    refine hreg _ (fun z hz => ⟨hz.1, (le_max_left _ _).trans hz.2.1⟩) (fun z hz σ hσ => ?_) fun z hz z' hz' _ s hs => ?_
    · have h5 := Real.sqrt_le_sqrt (h σ hσ.1 _ hz.2.2).1
      rw [Real.sqrt_sq (by linarith)] at h5
      rw [abs_of_nonpos (by linarith)]; linarith
    · obtain ⟨h5, h6⟩ := h _ (h31.trans hz.2.1) s (uIcc_abs hz.2.2 hz'.2.2 hs)
      exact ⟨h5.trans (pow_le_pow_left₀ (by linarith) (by linarith) 2), h6⟩
  have hlam : ∀ z ∈ stripτ θ₀ τ₃ ρ, -M₃ ≤ lam (-Real.log (z 0)) (z 1) ∧
      lam (-Real.log (z 0)) (z 1) ≤ M₃ + (1 - δ / 2) * -Real.log (z 0) := fun z hz => by
    have h5 := X.lam_bounds (θ := z 1) hδ1 h30 (fun σ hσ => by
      obtain ⟨h5, h6⟩ := h σ (h31.trans hσ) _ hz.2.2
      have h7 := h4 σ ((le_max_right _ _).trans hσ)
      have h8 := mul_le_mul_of_nonneg_left h6 (Real.exp_pos (-2 * σ)).le
      have e1 : Real.exp (-2 * σ) * (L * Real.exp ((1 - e) * σ)) ^ 2 = L ^ 2 * Real.exp (-(2 * e) * σ) := by
        rw [mul_pow, mul_left_comm, ← Real.exp_natCast_mul, ← Real.exp_add]; congr 2; push_cast; ring
      rw [e1] at h8
      have h9 := mul_nonneg hδ.le (sub_nonneg.2 hδ1)
      linarith) hz.2.1
    have h6 := abs_le.1 (b₃ (z 1))
    exact ⟨h6.1.trans h5.1, h5.2.trans (by linarith [h6.2])⟩
  obtain ⟨K, _⟩ := kasnerOn_of_cone (κ := δ / 8) (c := Real.exp (-M₃ / 2)) (Λ := fun t => Real.exp ((-Real.log t + M₃) / 2))
    stripτ_pos (fun z hz v => futAt_gowdyτ hz.1) (fun z c x y => gam_hom _ _ _ _ _ _ _) hcone (by linarith) (Real.exp_pos _)
    fun z hz w => by
      obtain ⟨h5, h6⟩ := hlam z hz
      have hτ0 := h30.trans hz.2.1
      rw [gowdyτ, gowdyNP_eq _ _ _ hz.1, mul_pow, rpow_exp hz.1, ← Real.exp_natCast_mul, ← mul_assoc, ← Real.exp_add]
      have h7 := gam_nonneg (P (-Real.log (z 0)) (z 1)) (Q (-Real.log (z 0)) (z 1)) (lam (-Real.log (z 0)) (z 1))
        (-Real.log (z 0)) (w 2) (w 3)
      set τ := -Real.log (z 0)
      have h8 : Real.exp (-M₃ / 2 + ((2 : ℕ) : ℝ) * (- -(δ / 8) * τ)) ≤ Real.exp ((τ - lam τ (z 1)) / 2) :=
        Real.exp_le_exp.2 (by push_cast; linarith)
      have h9 : Real.exp ((τ - lam τ (z 1)) / 2) ≤ Real.exp ((τ + M₃) / 2) := Real.exp_le_exp.2 (by linarith)
      have a1 := mul_le_mul_of_nonneg_right h8 (sq_nonneg (w 1))
      have a2 := mul_le_mul_of_nonneg_right h9 (sq_nonneg (w 0))
      have a3 := mul_nonneg (Real.exp_pos ((τ - lam τ (z 1)) / 2)).le h7
      linarith
  exact ⟨τ₃, h30, ⟨K⟩⟩

/-- **Wedge at an exceptional angle.** Bounds only for `|θ - θ₀| < 4 e^{-τ}`: `√K` stays away from `1` and is bounded, and
`pot = O(e^{2(1-e)τ})`. Then a metric with the same light cones has the Kasner-like bounds on the wedge. -/
theorem kasnerOn_wedge {θ₀ τ₁ δ M L e : ℝ} (hδ : 0 < δ) (hδ1 : δ ≤ 1) (hM : 0 ≤ M) (hL : 0 ≤ L) (he : 0 < e)
    (h : ∀ τ ≥ τ₁, ∀ θ, |θ - θ₀| < 4 * Real.exp (-τ) → δ ≤ |√(hyp (P τ θ) (Pt τ θ) (Qt τ θ)) - 1| ∧
      hyp (P τ θ) (Pt τ θ) (Qt τ θ) ≤ M ^ 2 ∧ hyp (P τ θ) (Pθ τ θ) (Qθ τ θ) ≤ (L * Real.exp ((1 - e) * τ)) ^ 2) :
    ∃ τ₂, 0 ≤ τ₂ ∧ ∃ b : V 3 → ℝ, (∀ z, 0 < b z) ∧
      ∃ K : KasnerOn (wedge θ₀ τ₂) (cmul b (gowdyτ P Q lam)), K.C = 1 ∧ K.a 0 = 0 := by
  obtain ⟨τ₂, h20, h21, hreg⟩ := X.region_cone (τ₁ := τ₁) hδ hδ1 hM hL he
  have ht : ∀ z : V 3, 0 < z 0 → z 0 = Real.exp (- -Real.log (z 0)) := fun z hz => by rw [neg_neg, Real.exp_log hz]
  have hcone : ConeReg (wedge θ₀ τ₂) (gamz P Q lam) := by
    refine hreg _ (fun z hz => ⟨hz.1, hz.2.1⟩) (fun z hz σ hσ => ?_) fun z hz z' hz' e0 s hs => ?_
    · refine (h σ hσ.1 _ (hz.2.2.trans_le ?_)).1
      rw [ht z hz.1]
      exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 (neg_le_neg hσ.2)) (by norm_num)
    · refine (h _ (h21.trans hz.2.1) s ?_).2
      rw [← ht z hz.1]
      exact uIcc_abs hz.2.2 (e0 ▸ hz'.2.2) hs
  let b : V 3 → ℝ := fun z => Real.exp (-Real.log (z 0) - (-Real.log (z 0) - lam (-Real.log (z 0)) (z 1)) / 4)
  have hb : ∀ z, 0 < b z := fun z => Real.exp_pos _
  refine ⟨τ₂, h20, b, hb, ?_⟩
  refine kasnerOn_of_cone (κ := 1) (c := 1) (Λ := fun t => Real.exp (2 * -Real.log t)) wedge_pos
    (fun z hz v => (futAt_cmul (M := univ) (fun z _ => hb z) (mem_univ z)).trans (futAt_gowdyτ hz.1))
    (fun z c x y => gam_hom _ _ _ _ _ _ _) hcone one_pos one_pos fun z hz w => ?_
  rw [cmul_apply, gowdyτ, gowdyNP_eq _ _ _ hz.1, rpow_exp hz.1]
  have h7 := gam_nonneg (P (-Real.log (z 0)) (z 1)) (Q (-Real.log (z 0)) (z 1)) (lam (-Real.log (z 0)) (z 1))
    (-Real.log (z 0)) (w 2) (w 3)
  set τ := -Real.log (z 0) with hτ
  have e1 : b z ^ 2 * Real.exp ((τ - lam τ (z 1)) / 2) = Real.exp (2 * τ) := by
    rw [← Real.exp_natCast_mul, ← Real.exp_add]; congr 1; push_cast; ring
  rw [← mul_assoc, e1, one_mul, mul_pow, ← Real.exp_natCast_mul, show ((2 : ℕ) : ℝ) * (- -1 * τ) = 2 * τ by push_cast; ring]
  have := mul_nonneg (Real.exp_pos (2 * τ)).le h7
  linarith

end GowdySol

end Flrw.Gen
