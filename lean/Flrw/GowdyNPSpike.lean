import Flrw.GowdyNPExpansion

/-! # Regular angles, false spikes, and true spikes: bounds for the light cones

`Inv` is the inversion of the hyperbolic plane, `GE` the Gowdy to Ernst transformation, as in H. Ringström, Ann. Math. 170 (2009)
1181, (7) and (15).
* `lowBd_of_lowExp`, `lowBd_of_inv`: `√K ≤ 1 - δ` and `pot = O(e^{2(1-e)τ})` on a strip, at regular angles and at false spikes.
* `wedgeBd_of_spike`: at a true spike `√K ≥ 1 + δ` and `pot = O(e^{2(1-e)τ})` for `|θ - θ₀| ≤ 4 e^{-τ}`. Outside the wedge this is
  false: at `|θ - θ₀| ~ t^{va}` the potential energy density does not tend to `0`. -/

open Set Filter Topology

namespace Flrw.Gen

/-- `(A,B) = Inv(P,Q)`: `B = Q/(Q² + e^{-2P})`, `A = P + ln(Q² + e^{-2P})`. -/
def IsInv (P Q A B : ℝ → ℝ → ℝ) : Prop := ∀ τ θ, A τ θ = P τ θ + Real.log (Q τ θ ^ 2 + Real.exp (-2 * P τ θ)) ∧
  B τ θ = Q τ θ / (Q τ θ ^ 2 + Real.exp (-2 * P τ θ))

theorem inv_exp {a b a' b' : ℝ} (h1 : a' = a + Real.log (b ^ 2 + Real.exp (-2 * a))) (h2 : b' = b / (b ^ 2 + Real.exp (-2 * a))) :
    Real.exp a' = Real.exp (-a) * (1 + (Real.exp a * b) ^ 2) ∧ b' = Real.exp a * (Real.exp a * b) / (1 + (Real.exp a * b) ^ 2) := by
  have hF : 0 < b ^ 2 + Real.exp (-2 * a) := by positivity
  have e1 : Real.exp a * Real.exp (-a) = 1 := by rw [← Real.exp_add]; simp
  have e2 : Real.exp (-2 * a) = Real.exp (-a) * Real.exp (-a) := by rw [← Real.exp_add]; ring_nf
  have e3 : b ^ 2 + Real.exp (-2 * a) = Real.exp (-a) * Real.exp (-a) * (1 + (Real.exp a * b) ^ 2) := by
    rw [e2]
    calc _ = (Real.exp a * Real.exp (-a)) ^ 2 * b ^ 2 + Real.exp (-a) * Real.exp (-a) := by rw [e1]; ring
      _ = _ := by ring
  have h0 := Real.exp_pos (-a)
  have h4 : 0 < 1 + (Real.exp a * b) ^ 2 := by positivity
  constructor
  · rw [h1, Real.exp_add, Real.exp_log hF, e3]
    calc _ = (Real.exp a * Real.exp (-a)) * (Real.exp (-a) * (1 + (Real.exp a * b) ^ 2)) := by ring
      _ = _ := by rw [e1, one_mul]
  · rw [h2, e3, div_eq_div_iff (by positivity) h4.ne']
    calc _ = b * (1 + (Real.exp a * b) ^ 2) := rfl
      _ = (Real.exp a * Real.exp (-a)) ^ 2 * (b * (1 + (Real.exp a * b) ^ 2)) := by rw [e1]; ring
      _ = _ := by ring

/-- The inversion is an involution. -/
theorem IsInv.symm {P Q A B : ℝ → ℝ → ℝ} (h : IsInv P Q A B) : IsInv A B P Q := fun τ θ => by
  obtain ⟨h1, h2⟩ := h τ θ
  obtain ⟨e1, e2⟩ := inv_exp h1 h2
  set a := P τ θ
  set b := Q τ θ
  have e0 : Real.exp a * Real.exp (-a) = 1 := by rw [← Real.exp_add]; simp
  have h0 := Real.exp_pos (-a)
  have hs : 0 < 1 + (Real.exp a * b) ^ 2 := by positivity
  have e3 : Real.exp (-2 * A τ θ) = (Real.exp (A τ θ) ^ 2)⁻¹ := by
    rw [← Real.exp_natCast_mul, ← Real.exp_neg]; congr 1; push_cast; ring
  have key : B τ θ ^ 2 + Real.exp (-2 * A τ θ) = Real.exp a * Real.exp a / (1 + (Real.exp a * b) ^ 2) := by
    have h5 : (Real.exp (-a))⁻¹ = Real.exp a := by rw [Real.exp_neg, inv_inv]
    rw [e3, e1, e2, mul_pow (Real.exp (-a)), mul_inv, ← inv_pow, h5]
    field_simp
    ring
  constructor
  · rw [key]
    have h6 : Real.log (Real.exp a * Real.exp a / (1 + (Real.exp a * b) ^ 2)) = a - A τ θ := by
      rw [← Real.log_exp (a - A τ θ)]
      congr 1
      rw [Real.exp_sub, e1, div_eq_div_iff hs.ne' (by positivity)]
      calc _ = Real.exp a * (Real.exp a * Real.exp (-a)) * (1 + (Real.exp a * b) ^ 2) := by ring
        _ = _ := by rw [e0, mul_one]
    rw [h6]; ring
  · rw [key, e2]
    have := Real.exp_pos a
    field_simp

/-- **Derivatives of the inversion**, in one variable `s`. `U = e^a b`, `β = e^a b'`. -/
theorem inv_deriv {a b f g : ℝ → ℝ} {a' b' f' g' s : ℝ} (h : ∀ s, f s = a s + Real.log (b s ^ 2 + Real.exp (-2 * a s)) ∧
      g s = b s / (b s ^ 2 + Real.exp (-2 * a s))) (ha : HasDerivAt a a' s) (hb : HasDerivAt b b' s) (hf : HasDerivAt f f' s)
    (hg : HasDerivAt g g' s) :
    f' = -a' + 2 * (Real.exp (a s) * b s) * (Real.exp (a s) * b s * a' + Real.exp (a s) * b') / (1 + (Real.exp (a s) * b s) ^ 2) ∧
    Real.exp (f s) * g' = (2 * (Real.exp (a s) * b s) * a' + (1 - (Real.exp (a s) * b s) ^ 2) * (Real.exp (a s) * b')) /
      (1 + (Real.exp (a s) * b s) ^ 2) := by
  have hE := fun s => inv_exp (h s).1 (h s).2
  have hU : HasDerivAt (fun s => Real.exp (a s) * b s) (Real.exp (a s) * b s * a' + Real.exp (a s) * b') s :=
    (ha.exp.mul hb).congr_deriv (by ring)
  have hs : ∀ s, 0 < 1 + (Real.exp (a s) * b s) ^ 2 := fun s => by positivity
  have hU2 : HasDerivAt (fun s => 1 + (Real.exp (a s) * b s) ^ 2)
      (2 * (Real.exp (a s) * b s) * (Real.exp (a s) * b s * a' + Real.exp (a s) * b')) s :=
    ((hU.pow 2).const_add 1).congr_deriv (by push_cast; ring)
  have hf2 : f = fun s => -a s + Real.log (1 + (Real.exp (a s) * b s) ^ 2) := by
    funext s
    rw [← Real.log_exp (f s), (hE s).1, Real.log_mul (Real.exp_pos _).ne' (hs s).ne', Real.log_exp]
  have hg2 : g = fun s => Real.exp (a s) * (Real.exp (a s) * b s) / (1 + (Real.exp (a s) * b s) ^ 2) := funext fun s => (hE s).2
  constructor
  · have h1 : HasDerivAt f (-a' + 2 * (Real.exp (a s) * b s) * (Real.exp (a s) * b s * a' + Real.exp (a s) * b') /
        (1 + (Real.exp (a s) * b s) ^ 2)) s := by rw [hf2]; exact ha.neg.add (hU2.log (hs s).ne')
    exact hf.unique h1
  · have h1 : HasDerivAt g ((((Real.exp (a s) * a') * (Real.exp (a s) * b s) +
        Real.exp (a s) * (Real.exp (a s) * b s * a' + Real.exp (a s) * b')) * (1 + (Real.exp (a s) * b s) ^ 2) -
        Real.exp (a s) * (Real.exp (a s) * b s) * (2 * (Real.exp (a s) * b s) *
          (Real.exp (a s) * b s * a' + Real.exp (a s) * b'))) / (1 + (Real.exp (a s) * b s) ^ 2) ^ 2) s := by
      rw [hg2]; exact (ha.exp.mul hU).div hU2 (hs s).ne'
    have h2 := hg.unique h1
    have e0 : Real.exp (-a s) * Real.exp (a s) = 1 := by rw [← Real.exp_add]; simp
    rw [h2, (hE s).1]
    have h3 := hs s
    set u := Real.exp (a s) * b s
    set β := Real.exp (a s) * b'
    rw [mul_div_assoc', div_eq_div_iff (by positivity) h3.ne']
    calc _ = (Real.exp (-a s) * Real.exp (a s)) * ((1 + u ^ 2) * ((a' * u + (u * a' + β)) * (1 + u ^ 2) -
            u * (2 * u * (u * a' + β)))) * (1 + u ^ 2) := by ring
      _ = _ := by rw [e0]; ring

/-- The inversion is an isometry of the hyperbolic plane. -/
theorem inv_hyp {a b f g : ℝ → ℝ} {a' b' f' g' s : ℝ} (h : ∀ s, f s = a s + Real.log (b s ^ 2 + Real.exp (-2 * a s)) ∧
      g s = b s / (b s ^ 2 + Real.exp (-2 * a s))) (ha : HasDerivAt a a' s) (hb : HasDerivAt b b' s) (hf : HasDerivAt f f' s)
    (hg : HasDerivAt g g' s) : hyp (f s) f' g' = hyp (a s) a' b' := by
  obtain ⟨h1, h2⟩ := inv_deriv h ha hb hf hg
  unfold hyp
  rw [h2, h1]
  set u := Real.exp (a s) * b s
  set β := Real.exp (a s) * b'
  have : 1 + u ^ 2 ≠ 0 := by positivity
  field_simp
  ring

/-! ## Bounds on strips and wedges -/

/-- `√K ≤ 1 - δ` and `pot = O(e^{2(1-e)τ})` near the angle `θ₀`. -/
def LowBd (P Pt Pθ Qt Qθ : ℝ → ℝ → ℝ) (θ₀ : ℝ) : Prop := ∃ ρ δ L e τ₁ : ℝ, 0 < ρ ∧ 0 < δ ∧ δ ≤ 1 ∧ 0 ≤ L ∧ 0 < e ∧
  ∀ τ ≥ τ₁, ∀ θ, |θ - θ₀| < ρ → hyp (P τ θ) (Pt τ θ) (Qt τ θ) ≤ (1 - δ) ^ 2 ∧
    hyp (P τ θ) (Pθ τ θ) (Qθ τ θ) ≤ (L * Real.exp ((1 - e) * τ)) ^ 2

/-- `|√K - 1| ≥ δ`, `√K ≤ M`, and `pot = O(e^{2(1-e)τ})` in the wedge `|θ - θ₀| < 4 e^{-τ}`. -/
def WedgeBd (P Pt Pθ Qt Qθ : ℝ → ℝ → ℝ) (θ₀ : ℝ) : Prop := ∃ δ M L e τ₁ : ℝ, 0 < δ ∧ δ ≤ 1 ∧ 0 ≤ M ∧ 0 ≤ L ∧ 0 < e ∧
  ∀ τ ≥ τ₁, ∀ θ, |θ - θ₀| < 4 * Real.exp (-τ) → δ ≤ |√(hyp (P τ θ) (Pt τ θ) (Qt τ θ)) - 1| ∧
    hyp (P τ θ) (Pt τ θ) (Qt τ θ) ≤ M ^ 2 ∧ hyp (P τ θ) (Pθ τ θ) (Qθ τ θ) ≤ (L * Real.exp ((1 - e) * τ)) ^ 2

theorem mem_of_abs {θ θ₀ ρ : ℝ} (h : |θ - θ₀| ≤ ρ) : θ ∈ Icc (θ₀ - ρ) (θ₀ + ρ) := by
  have := abs_le.1 h; constructor <;> linarith [this.1, this.2]

theorem hyp_le {P p q x y : ℝ} (h1 : |p| ≤ x) (h2 : |Real.exp P * q| ≤ y) : hyp P p q ≤ (x + y) ^ 2 := by
  unfold hyp
  have a1 := (abs_nonneg _).trans h1
  have a2 := (abs_nonneg _).trans h2
  have h3 := pow_le_pow_left₀ (abs_nonneg _) h1 2
  have h4 := pow_le_pow_left₀ (abs_nonneg _) h2 2
  rw [sq_abs] at h3 h4
  nlinarith

theorem exp_small {c : ℝ} (hc : 0 < c) (C : ℝ) {ε : ℝ} (hε : 0 < ε) : ∃ τ₁ : ℝ, 0 ≤ τ₁ ∧ ∀ τ ≥ τ₁, C * Real.exp (-c * τ) ≤ ε := by
  have h1 : Tendsto (fun τ : ℝ => -c * τ) atTop atBot := tendsto_id.const_mul_atTop_of_neg (by linarith)
  have h2 : Tendsto (fun τ : ℝ => C * Real.exp (-c * τ)) atTop (𝓝 0) := by simpa using (Real.tendsto_exp_atBot.comp h1).const_mul C
  obtain ⟨τ₁, h⟩ := eventually_atTop.1 (h2.eventually (gt_mem_nhds hε))
  exact ⟨max τ₁ 0, le_max_right _ _, fun τ hτ => (h τ ((le_max_left _ _).trans hτ)).le⟩

variable {A B At Aθ Bt Bθ : ℝ → ℝ → ℝ} {θ₀ ρ T : ℝ} {E va φ q r va' φ' q' r' : ℝ → ℝ}

/-- **Regular angle.** -/
theorem lowBd_of_lowExp (X : LowExp A B At Aθ Bt Bθ θ₀ ρ T E va φ q r va' φ' q' r') : LowBd A At Aθ Bt Bθ θ₀ := by
  obtain ⟨a₀, a₁, C, τ₁, h0, h01, h1, hC, _, _, h⟩ := X.bounds
  obtain ⟨τ₂, _, h2⟩ := exp_small h0 C (show 0 < (1 - a₁) / 2 by linarith)
  refine ⟨ρ, (1 - a₁) / 2, C + C, 1 - a₁, max τ₁ τ₂, X.ρ_pos, by linarith, by linarith, by linarith, by linarith, fun τ hτ θ hθ => ?_⟩
  obtain ⟨b1, b2, b3, b4, b5, _, _⟩ := h τ ((le_max_left _ _).trans hτ) θ (mem_of_abs hθ.le)
  have h3 := h2 τ ((le_max_right _ _).trans hτ)
  constructor
  · refine (hyp_le (x := a₁) (by rw [abs_of_nonneg (by linarith)]; exact b2) (b3.trans h3)).trans ?_
    exact pow_le_pow_left₀ (by linarith) (by linarith) 2
  · refine (hyp_le b4 b5).trans (le_of_eq ?_)
    rw [show 1 - (1 - a₁) = a₁ by ring]; ring

/-- **False spike.** The bounds are invariant under the inversion. -/
theorem lowBd_of_inv {P Q Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} (D : Derivs P Q Pt Pθ Qt Qθ) (D' : Derivs A B At Aθ Bt Bθ) (hI : IsInv P Q A B)
    (h : LowBd A At Aθ Bt Bθ θ₀) : LowBd P Pt Pθ Qt Qθ θ₀ := by
  obtain ⟨ρ, δ, L, e, τ₁, h1, h2, h3, h4, h5, h6⟩ := h
  refine ⟨ρ, δ, L, e, τ₁, h1, h2, h3, h4, h5, fun τ hτ θ hθ => ?_⟩
  have := h6 τ hτ θ hθ
  rwa [inv_hyp (s := τ) (fun s => hI s θ) (D.A_τ τ θ) (D.B_τ τ θ) (D'.A_τ τ θ) (D'.B_τ τ θ),
    inv_hyp (s := θ) (fun s => hI τ s) (D.A_θ τ θ) (D.B_θ τ θ) (D'.A_θ τ θ) (D'.B_θ τ θ)] at this

/-! ## True spikes -/

/-- `(P₁,Q₁) = GE(P,Q)`: `P₁ = τ - P`, `Q₁_τ = -e^{2(P-τ)} Q_θ`, `Q₁_θ = -e^{2P} Q_τ`. The constant in `Q₁` is free. -/
structure IsGE (P Qt Qθ P₁ Q₁ : ℝ → ℝ → ℝ) : Prop where
  P_eq : ∀ τ θ, P₁ τ θ = τ - P τ θ
  Q_τ : ∀ τ θ, HasDerivAt (fun τ => Q₁ τ θ) (-(Real.exp (2 * (P τ θ - τ)) * Qθ τ θ)) τ
  Q_θ : ∀ τ θ, HasDerivAt (fun θ => Q₁ τ θ) (-(Real.exp (2 * P τ θ) * Qt τ θ)) θ

theorem frac1 (U x y : ℝ) : |2 * U * (U * x + y) / (1 + U ^ 2)| ≤ 2 * |U| * (|U| * |x| + |y|) := by
  have h : 1 ≤ 1 + U ^ 2 := by linarith [sq_nonneg U]
  rw [abs_div, abs_of_pos (by linarith : 0 < 1 + U ^ 2)]
  refine (div_le_self (abs_nonneg _) h).trans ?_
  rw [abs_mul, abs_mul, abs_of_pos two_pos]
  refine mul_le_mul_of_nonneg_left ((abs_add_le _ _).trans ?_) (by positivity)
  rw [abs_mul]

theorem frac2 (U x y : ℝ) : |(2 * U * x + (1 - U ^ 2) * y) / (1 + U ^ 2)| ≤ 2 * |U| * |x| + |y| := by
  have h : 1 ≤ 1 + U ^ 2 := by linarith [sq_nonneg U]
  rw [abs_div, abs_of_pos (by linarith : 0 < 1 + U ^ 2), div_le_iff₀ (by linarith)]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_mul, abs_of_pos two_pos]
  have h1 : |1 - U ^ 2| ≤ 1 + U ^ 2 := by rw [abs_le]; constructor <;> linarith [sq_nonneg U]
  have h2 := mul_le_mul_of_nonneg_right h1 (abs_nonneg y)
  have h3 : 0 ≤ 2 * |U| * |x| := by positivity
  nlinarith [mul_nonneg h3 (sq_nonneg U)]

set_option maxHeartbeats 800000 in
/-- **True spike.** `(A,B) = Inv(GE(P,Q))` has the expansions, and `q(θ₀) = 0`. The condition `q'(θ₀) ≠ 0` is not used. -/
theorem wedgeBd_of_spike {P Q Pt Pθ Qt Qθ P₁ Q₁ : ℝ → ℝ → ℝ} (D : Derivs P Q Pt Pθ Qt Qθ) (D' : Derivs A B At Aθ Bt Bθ)
    (hG : IsGE P Qt Qθ P₁ Q₁) (hI : IsInv P₁ Q₁ A B) (X : LowExp A B At Aθ Bt Bθ θ₀ ρ T E va φ q r va' φ' q' r')
    (hq : q θ₀ = 0) : WedgeBd P Pt Pθ Qt Qθ θ₀ := by
  have hρ := X.ρ_pos
  obtain ⟨a₀, a₁, C, τ₁, h0, h01, h1, hC, _, hq', h⟩ := X.bounds
  obtain ⟨η, hη⟩ : ∃ η, η = min (1 - a₁) a₀ := ⟨_, rfl⟩
  have η0 : 0 < η := by rw [hη]; exact lt_min (by linarith) h0
  have η1 : η ≤ 1 - a₁ := hη ▸ min_le_left _ _
  have η2 : η ≤ a₀ := hη ▸ min_le_right _ _
  obtain ⟨C₃, hC₃⟩ : ∃ C₃, C₃ = 4 * C ^ 2 + C := ⟨_, rfl⟩
  have hC30 : 0 ≤ C₃ := by rw [hC₃]; positivity
  obtain ⟨τ₂, h20, h2⟩ := exp_small one_pos 4 hρ
  obtain ⟨τ₃, _, h3⟩ := exp_small η0 C₃ (show 0 < a₀ / 8 by linarith)
  obtain ⟨τ₄, _, h4⟩ := exp_small h0 C one_pos
  refine ⟨a₀ / 2, 3 + 3 * C, 5 * C + (2 * C₃ + C), η, max (max τ₁ τ₂) (max τ₃ τ₄), by linarith, by linarith, by positivity,
    by positivity, η0, fun τ hτ θ hθ => ?_⟩
  have g1 : τ₁ ≤ τ := ((le_max_left _ _).trans (le_max_left _ _)).trans hτ
  have g2 : τ₂ ≤ τ := ((le_max_right _ _).trans (le_max_left _ _)).trans hτ
  have g3 : τ₃ ≤ τ := ((le_max_left _ _).trans (le_max_right _ _)).trans hτ
  have g4 : τ₄ ≤ τ := ((le_max_right _ _).trans (le_max_right _ _)).trans hτ
  have hτ0 : 0 ≤ τ := h20.trans g2
  have hθρ : |θ - θ₀| ≤ ρ := by have := h2 τ g2; rw [neg_one_mul] at this; exact hθ.le.trans this
  have hmem := mem_of_abs hθρ
  obtain ⟨b1, b2, b3, b4, b5, b6, b7⟩ := h τ g1 θ hmem
  have s3 := h3 τ g3
  have s4 := h4 τ g4
  -- `q = O(e^{-τ})` in the wedge
  have hqb : |q θ| ≤ C * (4 * Real.exp (-τ)) := by
    have := (convex_Icc (θ₀ - ρ) (θ₀ + ρ)).norm_image_sub_le_of_norm_hasDerivWithin_le (fun x hx => (X.d_q x hx).hasDerivWithinAt)
      (fun x hx => hq' x hx) (mem_of_abs (θ := θ₀) (by simpa using hρ.le)) hmem
    rw [hq, sub_zero, Real.norm_eq_abs, Real.norm_eq_abs] at this
    exact this.trans (mul_le_mul_of_nonneg_left hθ.le hC)
  obtain ⟨U, hU⟩ : ∃ U, U = Real.exp (A τ θ) * B τ θ := ⟨_, rfl⟩
  have en : ∀ {x : ℝ}, η ≤ x → Real.exp (-x * τ) ≤ Real.exp (-η * τ) := fun hx =>
    Real.exp_le_exp.2 (mul_le_mul_of_nonneg_right (neg_le_neg hx) hτ0)
  have hUb : |U| ≤ C₃ * Real.exp (-η * τ) := by
    have e : U = Real.exp (A τ θ) * q θ + Real.exp (A τ θ) * (B τ θ - q θ) := by rw [hU]; ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    have c1 : |Real.exp (A τ θ) * q θ| ≤ C * Real.exp (a₁ * τ) * (C * (4 * Real.exp (-τ))) := by
      rw [abs_mul, abs_of_pos (Real.exp_pos _)]; exact mul_le_mul b6 hqb (abs_nonneg _) (by positivity)
    have c2 : C * Real.exp (a₁ * τ) * (C * (4 * Real.exp (-τ))) = 4 * C ^ 2 * Real.exp (-(1 - a₁) * τ) := by
      rw [show -(1 - a₁) * τ = a₁ * τ + -τ by ring, Real.exp_add]; ring
    have c3 := mul_le_mul_of_nonneg_left (en η1) (by positivity : 0 ≤ 4 * C ^ 2)
    have c4 := mul_le_mul_of_nonneg_left (en η2) hC
    rw [hC₃]; linarith
  have hU1 : |U| ≤ a₀ / 8 := hUb.trans s3
  have hU2 : |U| ≤ 1 := by linarith
  -- the transformation
  have dP₁τ : HasDerivAt (fun τ => P₁ τ θ) (1 - Pt τ θ) τ := by
    rw [show (fun τ => P₁ τ θ) = fun τ => τ - P τ θ from funext fun s => hG.P_eq s θ]
    exact (hasDerivAt_id τ).sub (D.A_τ τ θ)
  have dP₁θ : HasDerivAt (fun θ => P₁ τ θ) (-Pθ τ θ) θ := by
    rw [show (fun θ => P₁ τ θ) = fun θ => τ - P τ θ from funext fun s => hG.P_eq τ s]
    exact (D.A_θ τ θ).const_sub τ
  obtain ⟨i1, i2⟩ := inv_deriv (s := τ) (fun s => hI.symm s θ) (D'.A_τ τ θ) (D'.B_τ τ θ) dP₁τ (hG.Q_τ τ θ)
  obtain ⟨i3, i4⟩ := inv_deriv (s := θ) (fun s => hI.symm τ s) (D'.A_θ τ θ) (D'.B_θ τ θ) dP₁θ (hG.Q_θ τ θ)
  rw [← hU] at i1 i2 i3 i4
  rw [hG.P_eq] at i2 i4
  have j2 : Real.exp (P τ θ) * Qθ τ θ = -(Real.exp τ * ((2 * U * At τ θ + (1 - U ^ 2) * (Real.exp (A τ θ) * Bt τ θ)) / (1 + U ^ 2))) := by
    rw [← i2]
    have : Real.exp (P τ θ) = Real.exp τ * (Real.exp (τ - P τ θ) * Real.exp (2 * (P τ θ - τ))) := by
      rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
    rw [this]; ring
  have j4 : Real.exp (P τ θ) * Qt τ θ = -(Real.exp (-τ) * ((2 * U * Aθ τ θ + (1 - U ^ 2) * (Real.exp (A τ θ) * Bθ τ θ)) / (1 + U ^ 2))) := by
    rw [← i4]
    have : Real.exp (P τ θ) = Real.exp (-τ) * (Real.exp (τ - P τ θ) * Real.exp (2 * P τ θ)) := by
      rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
    rw [this]; ring
  have hAt : |At τ θ| ≤ 1 := by rw [abs_of_nonneg (by linarith)]; linarith
  have hb1 : |Real.exp (A τ θ) * Bt τ θ| ≤ 1 := b3.trans s4
  have f1 := abs_le.1 ((frac1 U (At τ θ) (Real.exp (A τ θ) * Bt τ θ)).trans (show _ ≤ a₀ / 2 by
    have c1 : |U| * |At τ θ| + |Real.exp (A τ θ) * Bt τ θ| ≤ 2 := by
      have := mul_le_mul hU2 hAt (abs_nonneg _) zero_le_one; linarith
    calc 2 * |U| * (|U| * |At τ θ| + |Real.exp (A τ θ) * Bt τ θ|) ≤ 2 * |U| * 2 := mul_le_mul_of_nonneg_left c1 (by positivity)
      _ ≤ _ := by linarith))
  have hPt1 : 1 + a₀ / 2 ≤ Pt τ θ := by linarith [f1.2]
  have hPt2 : Pt τ θ ≤ 3 := by linarith [f1.1]
  have exa := Real.exp_pos (a₁ * τ)
  have hAθ0 : |U| * |Aθ τ θ| ≤ C * Real.exp (a₁ * τ) := (mul_le_of_le_one_left (abs_nonneg _) hU2).trans b4
  have hQt : |Real.exp (P τ θ) * Qt τ θ| ≤ 3 * C := by
    rw [j4, abs_neg, abs_mul, abs_of_pos (Real.exp_pos _)]
    have c1 := frac2 U (Aθ τ θ) (Real.exp (A τ θ) * Bθ τ θ)
    have c2 : Real.exp (-τ) * Real.exp (a₁ * τ) ≤ 1 := by
      rw [← Real.exp_add]; exact Real.exp_le_one_iff.2 (by nlinarith)
    calc _ ≤ Real.exp (-τ) * (3 * C * Real.exp (a₁ * τ)) := mul_le_mul_of_nonneg_left (by linarith) (Real.exp_pos _).le
      _ = 3 * C * (Real.exp (-τ) * Real.exp (a₁ * τ)) := by ring
      _ ≤ 3 * C * 1 := mul_le_mul_of_nonneg_left c2 (by positivity)
      _ = _ := mul_one _
  have ela : Real.exp (a₁ * τ) ≤ Real.exp ((1 - η) * τ) := Real.exp_le_exp.2 (mul_le_mul_of_nonneg_right (by linarith) hτ0)
  have hPθ : |Pθ τ θ| ≤ 5 * C * Real.exp ((1 - η) * τ) := by
    have e : Pθ τ θ = Aθ τ θ - 2 * U * (U * Aθ τ θ + Real.exp (A τ θ) * Bθ τ θ) / (1 + U ^ 2) := by linarith
    rw [e]
    refine (abs_sub _ _).trans ?_
    have c1 := frac1 U (Aθ τ θ) (Real.exp (A τ θ) * Bθ τ θ)
    have c2 : 2 * |U| * (|U| * |Aθ τ θ| + |Real.exp (A τ θ) * Bθ τ θ|) ≤ 2 * 1 * (|U| * |Aθ τ θ| + |Real.exp (A τ θ) * Bθ τ θ|) :=
      mul_le_mul_of_nonneg_right (by linarith) (by positivity)
    have c3 := mul_le_mul_of_nonneg_left ela (by positivity : 0 ≤ 5 * C)
    linarith
  have hQθ : |Real.exp (P τ θ) * Qθ τ θ| ≤ (2 * C₃ + C) * Real.exp ((1 - η) * τ) := by
    rw [j2, abs_neg, abs_mul, abs_of_pos (Real.exp_pos _)]
    have c1 := frac2 U (At τ θ) (Real.exp (A τ θ) * Bt τ θ)
    have c2 : 2 * |U| * |At τ θ| ≤ 2 * |U| * 1 := mul_le_mul_of_nonneg_left hAt (by positivity)
    have c3 := mul_le_mul_of_nonneg_left (en η2) hC
    calc _ ≤ Real.exp τ * ((2 * C₃ + C) * Real.exp (-η * τ)) := mul_le_mul_of_nonneg_left (by linarith) (Real.exp_pos _).le
      _ = _ := by rw [show (1 - η) * τ = τ + -η * τ by ring, Real.exp_add]; ring
  refine ⟨?_, ?_, ?_⟩
  · have c1 : Pt τ θ ≤ √(hyp (P τ θ) (Pt τ θ) (Qt τ θ)) := Real.le_sqrt_of_sq_le (by unfold hyp; linarith [sq_nonneg (Real.exp (P τ θ) * Qt τ θ)])
    exact le_trans (by linarith) (le_abs_self _)
  · exact hyp_le (by rw [abs_of_nonneg (by linarith)]; exact hPt2) hQt
  · exact (hyp_le hPθ hQθ).trans (le_of_eq (by ring))

end Flrw.Gen
