import Flrw.PerturbedDiag

/-! # Polarized Gowdy metrics

`gowdy P lam` = `t^{-1/2} e^{-λ/2} (-dt² + dθ²) + t (e^P dx² + e^{-P} dy²)` on `t > 0`, `(θ,x,y) ∈ ℝ³`. This is the form
of `astra/ROUND5_GOWDY.md` with `Q = 0` and `τ = -ln t`. `GowdyAsym` lists the asymptotic bounds that are used.
The field equations are not used, and the bounds are not proved here. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The polarized Gowdy metric. Coordinates: `z 0 = t`, `z 1 = θ`, `z 2 = x`, `z 3 = y`. -/
noncomputable def gowdy (P lam : ℝ → ℝ → ℝ) : Met 3 :=
  dmet (fun z => z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)))
    ![fun z => z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)),
      fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (P (z 0) (z 1) / 2),
      fun z => z 0 ^ (1 / 2 : ℝ) * Real.exp (-(P (z 0) (z 1) / 2))]

/-- **Asymptotic bounds near the angle `θ₀`**, for `0 < t ≤ T` and `|θ - θ₀| < ρ`. `v` is the asymptotic velocity.
`ω = P + v ln t` and `μ = λ + v² ln t` are bounded and Lipschitz in `θ`, uniformly in `t`. Convergence of `ω` and `μ` is
not assumed. -/
structure GowdyAsym (P lam : ℝ → ℝ → ℝ) (θ₀ T ρ B k : ℝ) (v : ℝ → ℝ) : Prop where
  /-- The velocity is Lipschitz. -/
  v_lip : ∀ θ θ', |θ - θ₀| < ρ → |θ' - θ₀| < ρ → |v θ' - v θ| ≤ k * |θ' - θ|
  /-- The velocity is bounded near `θ₀`. -/
  v_bdd : ∀ θ, |θ - θ₀| < ρ → |v θ| ≤ B
  P_bdd : ∀ t θ, 0 < t → t ≤ T → |θ - θ₀| < ρ → |P t θ + v θ * Real.log t| ≤ B
  P_lip : ∀ t θ θ', 0 < t → t ≤ T → |θ - θ₀| < ρ → |θ' - θ₀| < ρ →
    |(P t θ' + v θ' * Real.log t) - (P t θ + v θ * Real.log t)| ≤ k * |θ' - θ|
  lam_bdd : ∀ t θ, 0 < t → t ≤ T → |θ - θ₀| < ρ → |lam t θ + v θ ^ 2 * Real.log t| ≤ B
  lam_lip : ∀ t θ θ', 0 < t → t ≤ T → |θ - θ₀| < ρ → |θ' - θ₀| < ρ →
    |(lam t θ' + v θ' ^ 2 * Real.log t) - (lam t θ + v θ ^ 2 * Real.log t)| ≤ k * |θ' - θ|

theorem abs_exp_sub_le {a b B : ℝ} (ha : a ≤ B) (hb : b ≤ B) : |Real.exp a - Real.exp b| ≤ Real.exp B * |a - b| := by
  have key : ∀ {a b : ℝ}, a ≤ B → b ≤ a → |Real.exp a - Real.exp b| ≤ Real.exp B * |a - b| := fun {a b} ha hab => by
    rw [abs_of_nonneg (sub_nonneg.2 (Real.exp_le_exp.2 hab)), abs_of_nonneg (sub_nonneg.2 hab)]
    have h1 := Real.add_one_le_exp (b - a)
    have h2 : Real.exp a * Real.exp (b - a) = Real.exp b := by rw [← Real.exp_add]; congr 1; ring
    have h3 := mul_le_mul_of_nonneg_left h1 (Real.exp_pos a).le
    have h4 := mul_le_mul_of_nonneg_right (Real.exp_le_exp.2 ha) (sub_nonneg.2 hab)
    linarith
  rcases le_total b a with h | h
  · exact key ha h
  · rw [abs_sub_comm, abs_sub_comm a]; exact key hb h

/-- A coefficient `t^c exp(h(t,θ))` with `h = -(p(θ) - c) ln t + O(1)`. -/
theorem powerLaw_exp {x₀ : Fin 3 → ℝ} {T ρ B k c : ℝ} (hk : 0 ≤ k) {p : ℝ → ℝ} {h : ℝ → ℝ → ℝ}
    (hb : ∀ t θ, 0 < t → t ≤ T → |θ - x₀ 0| < ρ → |h t θ - (p θ - c) * Real.log t| ≤ B)
    (hl : ∀ t θ θ', 0 < t → t ≤ T → |θ - x₀ 0| < ρ → |θ' - x₀ 0| < ρ →
      |(h t θ' - (p θ' - c) * Real.log t) - (h t θ - (p θ - c) * Real.log t)| ≤ k * |θ' - θ|)
    (hp : ∀ θ θ', |θ - x₀ 0| < ρ → |θ' - x₀ 0| < ρ → |p θ' - p θ| ≤ k * |θ' - θ|) :
    PowerLaw x₀ T ρ (Real.exp (-B)) (Real.exp B) ((Real.exp B + 1) * k) (fun x => p (x 0))
      fun z : V 3 => z 0 ^ c * Real.exp (h (z 0) (z 1)) := by
  have e : ∀ z : V 3, 0 < z 0 → z 0 ^ c * Real.exp (h (z 0) (z 1)) * z 0 ^ (-p (z 1)) =
      Real.exp (h (z 0) (z 1) - (p (z 1) - c) * Real.log (z 0)) := fun z hz => by
    rw [Real.rpow_def_of_pos hz, Real.rpow_def_of_pos hz, ← Real.exp_add, ← Real.exp_add]; congr 1; ring
  have single : ∀ x x' : Fin 3 → ℝ, |x' 0 - x 0| ≤ ∑ j, |x' j - x j| := fun x x' =>
    Finset.single_le_sum (f := fun j => |x' j - x j|) (fun _ _ => abs_nonneg _) (Finset.mem_univ 0)
  have hE := Real.exp_pos B
  refine ⟨fun z hz => ?_, fun z hz => ?_, fun z hz z' hz' e0 => ?_, fun x x' hx hx' => ?_⟩
  · change _ ≤ _ * z 0 ^ (-p (z 1))
    rw [e z hz.1]; exact Real.exp_le_exp.2 (abs_le.1 (hb _ _ hz.1 hz.2.1 (hz.2.2 0))).1
  · change _ * z 0 ^ (-p (z 1)) ≤ _
    rw [e z hz.1]; exact Real.exp_le_exp.2 (abs_le.1 (hb _ _ hz.1 hz.2.1 (hz.2.2 0))).2
  · change |_ * z' 0 ^ (-p (z' 1)) - _ * z 0 ^ (-p (z 1))| ≤ _
    rw [e z hz.1, e z' hz'.1, e0]
    have h1 := (abs_le.1 (hb _ _ hz.1 hz.2.1 (hz.2.2 0))).2
    have h2 := (abs_le.1 (hb _ _ hz.1 hz.2.1 (hz'.2.2 0))).2
    refine (abs_exp_sub_le h2 h1).trans ?_
    have h3 := hl _ _ _ hz.1 hz.2.1 (hz.2.2 0) (hz'.2.2 0)
    have h4 : |z' 1 - z 1| ≤ ∑ j : Fin 3, |z' j.succ - z j.succ| := single (fun j => z j.succ) fun j => z' j.succ
    calc _ ≤ Real.exp B * (k * |z' 1 - z 1|) := mul_le_mul_of_nonneg_left h3 hE.le
      _ ≤ (Real.exp B + 1) * k * |z' 1 - z 1| := by nlinarith [mul_nonneg hk (abs_nonneg (z' 1 - z 1))]
      _ ≤ _ := mul_le_mul_of_nonneg_left h4 (by positivity)
  · calc _ ≤ k * |x' 0 - x 0| := hp _ _ (hx 0) (hx' 0)
      _ ≤ (Real.exp B + 1) * k * |x' 0 - x 0| := by nlinarith [mul_nonneg hk (abs_nonneg (x' 0 - x 0))]
      _ ≤ _ := mul_le_mul_of_nonneg_left (single x x') (by positivity)

/-- **Kasner-like bounds for polarized Gowdy metrics** at each angle with asymptotic velocity different from `±1`. -/
theorem kasnerNear_gowdy {P lam : ℝ → ℝ → ℝ} {x₀ : Fin 3 → ℝ} {T ρ B k : ℝ} {v : ℝ → ℝ} (hT : 0 < T) (hρ : 0 < ρ)
    (hB : 0 ≤ B) (hk : 0 ≤ k) (h : GowdyAsym P lam (x₀ 0) T ρ B k v) (h1 : v (x₀ 0) ≠ 1) (h2 : v (x₀ 0) ≠ -1) :
    KasnerNear (pos 3) (gowdy P lam) x₀ := by
  have sub : ∀ {T' : ℝ}, T' ≤ T → GowdyAsym P lam (x₀ 0) T' ρ B k v := fun hT' =>
    ⟨h.v_lip, h.v_bdd, fun t θ a b => h.P_bdd t θ a (b.trans hT'), fun t θ θ' a b => h.P_lip t θ θ' a (b.trans hT'),
      fun t θ a b => h.lam_bdd t θ a (b.trans hT'), fun t θ θ' a b => h.lam_lip t θ θ' a (b.trans hT')⟩
  have hT' : 0 < min T 1 := lt_min hT one_pos
  replace h := sub (min_le_left T 1)
  set K := (B + 1) * k with hK
  have hkK : k ≤ K := by nlinarith
  have hsq : ∀ θ θ', |θ - x₀ 0| < ρ → |θ' - x₀ 0| < ρ → |v θ' ^ 2 - v θ ^ 2| ≤ 2 * K * |θ' - θ| := fun θ θ' a b => by
    have e : v θ' ^ 2 - v θ ^ 2 = (v θ' + v θ) * (v θ' - v θ) := by ring
    rw [e, abs_mul]
    have c1 : |v θ' + v θ| ≤ 2 * B := (abs_add_le _ _).trans (by linarith [h.v_bdd θ a, h.v_bdd θ' b])
    calc _ ≤ 2 * B * (k * |θ' - θ|) := mul_le_mul c1 (h.v_lip θ θ' a b) (abs_nonneg _) (by linarith)
      _ ≤ _ := by have := mul_nonneg hk (abs_nonneg (θ' - θ)); rw [hK]; nlinarith
  have hKn : 0 ≤ K := hk.trans hkK
  have up : ∀ {a : ℝ}, 0 ≤ a → k * a ≤ K * a := fun ha => mul_le_mul_of_nonneg_right hkK ha
  -- the three coefficients
  have cN : PowerLaw x₀ (min T 1) ρ (Real.exp (-B)) (Real.exp B) ((Real.exp B + 1) * K) (fun x => (v (x 0) ^ 2 - 1) / 4)
      fun z : V 3 => z 0 ^ (-(1 / 4) : ℝ) * Real.exp (-(lam (z 0) (z 1) / 4)) := by
    refine powerLaw_exp (p := fun θ => (v θ ^ 2 - 1) / 4) (h := fun t θ => -(lam t θ / 4)) hKn
      (fun t θ a b c => ?_) (fun t θ θ' a b c d => ?_) fun θ θ' a b => ?_
    · have := abs_le.1 (h.lam_bdd t θ a b c)
      rw [abs_le]; constructor <;> linarith [this.1, this.2]
    · have h3 := (h.lam_lip t θ θ' a b c d).trans (up (abs_nonneg _))
      have h4 := abs_le.1 h3
      have h5 := mul_nonneg hKn (abs_nonneg (θ' - θ))
      rw [abs_le]; constructor <;> linarith [h4.1, h4.2]
    · have h4 := abs_le.1 (hsq θ θ' a b)
      have h5 := mul_nonneg hKn (abs_nonneg (θ' - θ))
      rw [abs_le]; constructor <;> linarith [h4.1, h4.2]
  have cP : ∀ s : ℝ, s = 1 ∨ s = -1 → PowerLaw x₀ (min T 1) ρ (Real.exp (-B)) (Real.exp B) ((Real.exp B + 1) * K)
      (fun x => (1 - s * v (x 0)) / 2) fun z : V 3 => z 0 ^ (1 / 2 : ℝ) * Real.exp (s * P (z 0) (z 1) / 2) := fun s hs => by
    refine powerLaw_exp (p := fun θ => (1 - s * v θ) / 2) (h := fun t θ => s * P t θ / 2) hKn
      (fun t θ a b c => ?_) (fun t θ θ' a b c d => ?_) fun θ θ' a b => ?_
    · have h4 := abs_le.1 (h.P_bdd t θ a b c)
      rcases hs with rfl | rfl <;> rw [abs_le] <;> constructor <;> linarith [h4.1, h4.2]
    · have h4 := abs_le.1 ((h.P_lip t θ θ' a b c d).trans (up (abs_nonneg _)))
      have h5 := mul_nonneg hKn (abs_nonneg (θ' - θ))
      rcases hs with rfl | rfl <;> rw [abs_le] <;> constructor <;> linarith [h4.1, h4.2]
    · have h4 := abs_le.1 ((h.v_lip θ θ' a b).trans (up (abs_nonneg _)))
      have h5 := mul_nonneg hKn (abs_nonneg (θ' - θ))
      rcases hs with rfl | rfl <;> rw [abs_le] <;> constructor <;> linarith [h4.1, h4.2]
  have cx := cP 1 (.inl rfl)
  have cy := cP (-1) (.inr rfl)
  simp only [one_mul] at cx
  simp only [neg_mul, one_mul, neg_div] at cy
  let p : Fin 3 → (Fin 3 → ℝ) → ℝ := ![fun x => (v (x 0) ^ 2 - 1) / 4, fun x => (1 - v (x 0)) / 2, fun x => (1 - -v (x 0)) / 2]
  set V := v (x₀ 0) with hV
  have hneg : ∃ i, p i x₀ < 0 := by
    rcases lt_or_ge V (-1) with a | a
    · exact ⟨2, by change (1 - -V) / 2 < 0; linarith⟩
    rcases lt_or_ge 1 V with b | b
    · exact ⟨1, by change (1 - V) / 2 < 0; linarith⟩
    · refine ⟨0, ?_⟩
      change (V ^ 2 - 1) / 4 < 0
      nlinarith [mul_pos (sub_pos.2 (lt_of_le_of_ne b h1)) (sub_pos.2 (lt_of_le_of_ne a (Ne.symm h2)))]
  obtain ⟨i, hi⟩ := hneg
  have sq1 : 0 < (V + 1) ^ 2 := by have : V + 1 ≠ 0 := fun h => h2 (by linarith); positivity
  have sq2 : 0 < (V - 1) ^ 2 := by have : V - 1 ≠ 0 := fun h => h1 (by linarith); positivity
  refine kasnerNear_dmet (p := p) hT' (min_le_right _ _) hρ (Real.exp_pos _) (cyl_sub_pos _ _ _) cN (fun j => ?_) (fun j => ?_) hi
  · fin_cases j
    exacts [cN, cx, cy]
  · fin_cases j
    · change (V ^ 2 - 1) / 4 - (V ^ 2 - 1) / 4 < 1; linarith
    · change (1 - V) / 2 - (V ^ 2 - 1) / 4 < 1; nlinarith
    · change (1 - -V) / 2 - (V ^ 2 - 1) / 4 < 1; nlinarith

/-- **Polarized Gowdy metrics.** No continuous extension has a past boundary point over an angle `θ₀` with asymptotic
velocity `v(θ₀) ≠ ±1`, if the asymptotic bounds `GowdyAsym` hold near `θ₀`. -/
theorem no_past_point_gowdy {P lam : ℝ → ℝ → ℝ} {x₀ : Fin 3 → ℝ} {T ρ B k : ℝ} {v : ℝ → ℝ} (hT : 0 < T) (hρ : 0 < ρ)
    (hB : 0 ≤ B) (hk : 0 ≤ k) (h : GowdyAsym P lam (x₀ 0) T ρ B k v) (h1 : v (x₀ 0) ≠ 1) (h2 : v (x₀ 0) ≠ -1)
    (E : ExtChart (pos 3) (gowdy P lam)) (q : V 3) : ¬ PastPoint E q x₀ :=
  no_past_point subset_rfl (kasnerNear_gowdy hT hρ hB hk h h1 h2) E q

end Flrw.Gen
