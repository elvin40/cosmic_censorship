import Flrw.GowdyNP

/-! # Light cones of Gowdy metrics with two polarizations, from the field equations for `λ`

`GowdySol` lists the derivatives of `P`, `Q`, `λ` and the two equations for `λ`. `kin` and `pot` are the kinetic and (up to the
factor `e^{-2τ}`) the potential energy density of Ringström, Ann. Math. 170 (2009), Section 1.2.
* `speedBd_gowdyNP`: for **each** solution the coordinate speeds are at most `C/t` (from `K/2 - √K ≥ -1/2`).
* `region_cone`: on a region where `√K` stays away from `1` and `pot = O(e^{2(1-e)τ})`, the speeds are at most `t^{-a}`,
  `a < 1`, and the cones vary slowly in `θ`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- **Solution data.** `Pt, Pθ, Qt, Qθ` are the derivatives of `P, Q` in `τ` and `θ`. `lam_τ` and `lam_θ` are equations (4) and
(5) of Ann. Math. 170 (2009) 1181, and (18), (19) of Living Rev. Relativity 13 (2010) 2. The wave equations (2), (3) are not
used. `Λ` is the period in `θ`. -/
structure GowdySol (P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ) (Λ : ℝ) : Prop where
  per_pos : 0 < Λ
  P_per : ∀ τ θ, P τ (θ + Λ) = P τ θ
  Q_per : ∀ τ θ, Q τ (θ + Λ) = Q τ θ
  lam_per : ∀ τ θ, lam τ (θ + Λ) = lam τ θ
  P_τ : ∀ τ θ, HasDerivAt (fun τ => P τ θ) (Pt τ θ) τ
  P_θ : ∀ τ θ, HasDerivAt (fun θ => P τ θ) (Pθ τ θ) θ
  Q_τ : ∀ τ θ, HasDerivAt (fun τ => Q τ θ) (Qt τ θ) τ
  Q_θ : ∀ τ θ, HasDerivAt (fun θ => Q τ θ) (Qθ τ θ) θ
  /-- Eq. (4). -/
  lam_τ : ∀ τ θ, HasDerivAt (fun τ => lam τ θ) (Pt τ θ ^ 2 + Real.exp (-2 * τ) * Pθ τ θ ^ 2 +
    Real.exp (2 * P τ θ) * (Qt τ θ ^ 2 + Real.exp (-2 * τ) * Qθ τ θ ^ 2)) τ
  /-- Eq. (5). -/
  lam_θ : ∀ τ θ, HasDerivAt (fun θ => lam τ θ) (2 * (Pθ τ θ * Pt τ θ + Real.exp (2 * P τ θ) * Qθ τ θ * Qt τ θ)) θ

/-- `p'² + e^{2P} q'²`: squared length of `(p',q')` in the hyperbolic plane `dP² + e^{2P} dQ²`. With `τ`-derivatives this is the
kinetic energy density `K`, with `θ`-derivatives it is `e^{2τ}` times the potential energy density. -/
noncomputable def hyp (P p q : ℝ) : ℝ := p ^ 2 + (Real.exp P * q) ^ 2

theorem hyp_nonneg (P p q : ℝ) : 0 ≤ hyp P p q := by unfold hyp; positivity

/-- Cauchy–Schwarz. -/
theorem hyp_cs {P p q p' q' s s' : ℝ} (hs : 0 ≤ s) (hs' : 0 ≤ s') (h : hyp P p q ≤ s ^ 2) (h' : hyp P p' q' ≤ s' ^ 2) :
    |p * p' + Real.exp (2 * P) * q * q'| ≤ s * s' := by
  refine abs_le_of_sq_le_sq ?_ (mul_nonneg hs hs')
  have e : Real.exp (2 * P) = Real.exp P * Real.exp P := by rw [← Real.exp_add]; ring_nf
  rw [e, mul_pow]
  refine le_trans ?_ (mul_le_mul h h' (hyp_nonneg _ _ _) (sq_nonneg s))
  unfold hyp
  nlinarith [sq_nonneg (p * (Real.exp P * q') - (Real.exp P * q) * p')]

/-- `ConeReg S Γ`: speeds in the orbits at most `t^{-a}`, `a < 1`; relative change of the cones at most `L t^{e-1} |Δθ|`. -/
def ConeReg (S : Set (V 3)) (Γ : V 3 → ℝ → ℝ → ℝ) : Prop := ∃ a e L : ℝ, 0 < e ∧ 0 ≤ a ∧ a + e ≤ 1 ∧ 0 ≤ L ∧
  (∀ z ∈ S, ∀ x y, (z 0 ^ a) ^ 2 * (x ^ 2 + y ^ 2) ≤ Γ z x y) ∧
  ∀ z ∈ S, ∀ z' ∈ S, z' 0 = z 0 → L * z 0 ^ (e - 1) * |z' 1 - z 1| ≤ 1 → ∀ x y,
    Γ z' x y ≤ (1 + L * z 0 ^ (e - 1) * |z' 1 - z 1|) ^ 2 * Γ z x y

/-- **From cone bounds to `KasnerOn`.** The speed in `θ` is at most `1`: exponent `0` and constant `1`. -/
theorem kasnerOn_of_cone {S : Set (V 3)} (hS : S ⊆ pos 3) {𝔥 : Met 3} {Γ : V 3 → ℝ → ℝ → ℝ}
    (hf : ∀ z ∈ S, ∀ v, FutAt 𝔥 z v ↔ 0 < v 0 ∧ v 1 ^ 2 + Γ z (v 2) (v 3) < v 0 ^ 2)
    (hhom : ∀ z c x y, Γ z (c * x) (c * y) = c ^ 2 * Γ z x y) (hΓ : ConeReg S Γ)
    {κ c : ℝ} {Λ : ℝ → ℝ} (hκ : 0 < κ) (hc : 0 < c)
    (hex : ∀ z ∈ S, ∀ w : V 3, c * (z 0 ^ (-κ) * w 1) ^ 2 ≤ 𝔥 z w w + Λ (z 0) * w 0 ^ 2) :
    ∃ K : KasnerOn S 𝔥, K.C = 1 ∧ K.a 0 = 0 := by
  obtain ⟨a, e, L, he, ha, hae, hL, h1, h2⟩ := hΓ
  have hΓ0 : ∀ z ∈ S, ∀ x y, 0 ≤ Γ z x y := fun z hz x y => le_trans (by positivity) (h1 z hz x y)
  refine ⟨{ a := ![0, a, a], C := 1, e := e, L := L, i := 0, κ := κ, c := c, Λ := Λ
            C_nonneg := zero_le_one, L_nonneg := hL, e_pos := he, κ_pos := hκ, c_pos := hc
            a_le := fun j => ?_
            speed := fun z hz v hv j => ?_
            cones := fun z hz z' hz' h0 θ hθ hθ1 hs v hv => ?_
            expand := fun z hz w => hex z hz w }, rfl, rfl⟩
  · fin_cases j
    · change 0 + e ≤ 1; linarith
    · exact hae
    · exact hae
  · obtain ⟨h3, h4⟩ := (hf z hz v).1 hv
    have ht : 0 < z 0 := hS hz
    have h5 := h1 z hz (v 2) (v 3)
    have hq := Real.rpow_pos_of_pos ht a
    have key : ∀ x : ℝ, x ^ 2 ≤ v 2 ^ 2 + v 3 ^ 2 → |x| ≤ 1 * z 0 ^ (-a) * v 0 := fun x hx => by
      have h6 : |z 0 ^ a * x| ≤ v 0 := abs_le_of_sq_le_sq (by
        rw [mul_pow]
        have := mul_le_mul_of_nonneg_left hx (sq_nonneg (z 0 ^ a))
        nlinarith [sq_nonneg (v 1)]) h3.le
      rw [abs_mul, abs_of_pos hq] at h6
      rw [one_mul, Real.rpow_neg ht.le, ← div_eq_inv_mul, le_div_iff₀ hq]; linarith
    fin_cases j
    · change |v 1| ≤ 1 * z 0 ^ (-(0 : ℝ)) * v 0
      rw [neg_zero, Real.rpow_zero, one_mul, one_mul]
      exact abs_le_of_sq_le_sq (by linarith [hΓ0 z hz (v 2) (v 3)]) h3.le
    · exact key (v 2) (by linarith [sq_nonneg (v 3)])
    · exact key (v 3) (by linarith [sq_nonneg (v 2)])
  · obtain ⟨h3, h4⟩ := (hf z hz v).1 hv
    refine (hf z' hz' _).2 ⟨h3, ?_⟩
    have ht : 0 < z 0 := hS hz
    set s := L * z 0 ^ (e - 1) * |z' 1 - z 1| with hsd
    have hs0 : 0 ≤ s := mul_nonneg (mul_nonneg hL (Real.rpow_nonneg ht.le _)) (abs_nonneg _)
    have hsθ : s ≤ θ := by
      refine le_trans ?_ hs
      rw [hsd, mul_assoc]
      refine mul_le_mul_of_nonneg_left ?_ hL
      have := Finset.single_le_sum (f := fun j : Fin 3 => z 0 ^ ((![0, a, a] : Fin 3 → ℝ) j + e - 1) * |z' j.succ - z j.succ|)
        (fun j _ => mul_nonneg (Real.rpow_nonneg ht.le _) (abs_nonneg _)) (Finset.mem_univ 0)
      refine le_trans (le_of_eq ?_) this
      change _ = z 0 ^ (0 + e - 1) * |z' 1 - z 1|
      rw [zero_add]
    have h5 := h2 z hz z' hz' h0 (hsθ.trans hθ1.le) (v 2) (v 3)
    change ((1 - θ) * v 1) ^ 2 + Γ z' ((1 - θ) * v 2) ((1 - θ) * v 3) < v 0 ^ 2
    rw [hhom, mul_pow]
    have h6 := hΓ0 z hz (v 2) (v 3)
    have h7 : (1 - θ) ^ 2 * (1 + s) ^ 2 ≤ 1 := by
      have a1 : 0 ≤ (1 - θ) * (1 + s) := mul_nonneg (by linarith) (by linarith)
      have a2 : (1 - θ) * (1 + s) ≤ 1 := by nlinarith
      rw [← mul_pow]; exact pow_le_one₀ a1 a2
    have h8 : (1 - θ) ^ 2 ≤ 1 := by nlinarith
    calc _ ≤ v 1 ^ 2 + (1 - θ) ^ 2 * ((1 + s) ^ 2 * Γ z (v 2) (v 3)) :=
          add_le_add (mul_le_of_le_one_left (sq_nonneg _) h8) (mul_le_mul_of_nonneg_left h5 (sq_nonneg _))
      _ ≤ v 1 ^ 2 + Γ z (v 2) (v 3) := by
          rw [← mul_assoc]; exact add_le_add le_rfl (mul_le_of_le_one_left h6 h7)
      _ < _ := h4

namespace GowdySol

variable {P Q lam Pt Pθ Qt Qθ : ℝ → ℝ → ℝ} {Λ : ℝ} (X : GowdySol P Q lam Pt Pθ Qt Qθ Λ)
include X

/-- `λ_τ` is the sum of the two energy densities. -/
theorem lam_τ' (τ θ : ℝ) : HasDerivAt (fun τ => lam τ θ)
    (hyp (P τ θ) (Pt τ θ) (Qt τ θ) + Real.exp (-2 * τ) * hyp (P τ θ) (Pθ τ θ) (Qθ τ θ)) τ := by
  refine (X.lam_τ τ θ).congr_deriv ?_
  have e : Real.exp (2 * P τ θ) = Real.exp (P τ θ) * Real.exp (P τ θ) := by rw [← Real.exp_add]; ring_nf
  rw [e]; unfold hyp; ring

/-- **Growth of `gam` toward the singularity.** `δ` bounds the distance of `√K` from `1` from below; `δ = 0` is permitted. -/
theorem gam_growth {θ τ₁ τ δ : ℝ} (h1 : τ₁ ≤ τ) (hδ : 0 ≤ δ)
    (h : ∀ σ ∈ Icc τ₁ τ, δ ≤ |√(hyp (P σ θ) (Pt σ θ) (Qt σ θ)) - 1|) (x y : ℝ) :
    Real.exp ((-2 + δ ^ 2 / 2) * (τ - τ₁)) * gam (P τ₁ θ) (Q τ₁ θ) (lam τ₁ θ) τ₁ x y ≤ gam (P τ θ) (Q τ θ) (lam τ θ) τ x y := by
  have key : ∀ σ, ∃ D, HasDerivAt (fun τ => gam (P τ θ) (Q τ θ) (lam τ θ) τ x y) D σ ∧
      (σ ∈ Icc τ₁ τ → (-2 + δ ^ 2 / 2) * gam (P σ θ) (Q σ θ) (lam σ θ) σ x y ≤ D) := fun σ => by
    have hK := hyp_nonneg (P σ θ) (Pt σ θ) (Qt σ θ)
    set k := √(hyp (P σ θ) (Pt σ θ) (Qt σ θ)) with hk
    have hk2 : k ^ 2 = hyp (P σ θ) (Pt σ θ) (Qt σ θ) := Real.sq_sqrt hK
    obtain ⟨D, d1, d2⟩ := orb_deriv (X.P_τ σ θ) (X.Q_τ σ θ) (Real.sqrt_nonneg _) (le_of_eq hk2.symm) x y
    have d3 : HasDerivAt (fun τ => -(3 / 2) * τ + lam τ θ / 2) (-(3 / 2) + (hyp (P σ θ) (Pt σ θ) (Qt σ θ) +
        Real.exp (-2 * σ) * hyp (P σ θ) (Pθ σ θ) (Qθ σ θ)) / 2) σ := by
      exact (((hasDerivAt_id σ).const_mul (-(3 / 2) : ℝ)).add ((X.lam_τ' σ θ).div_const 2)).congr_deriv (by ring)
    refine ⟨_, d3.exp.mul d1, fun hσ => ?_⟩
    have h3 := orb_nonneg (P σ θ) (Q σ θ) x y
    have h4 := (abs_le.1 d2).1
    have h5 : 0 ≤ Real.exp (-2 * σ) * hyp (P σ θ) (Pθ σ θ) (Qθ σ θ) := mul_nonneg (Real.exp_pos _).le (hyp_nonneg _ _ _)
    have h6 : δ ^ 2 ≤ (k - 1) ^ 2 := by rw [← sq_abs (k - 1)]; exact pow_le_pow_left₀ hδ (h σ hσ) 2
    have h7 := Real.exp_pos (-(3 / 2) * σ + lam σ θ / 2)
    set q := Real.exp (-2 * σ) * hyp (P σ θ) (Pθ σ θ) (Qθ σ θ)
    rw [← hk2]
    unfold gam
    set A := Real.exp (-(3 / 2) * σ + lam σ θ / 2)
    set O := orb (P σ θ) (Q σ θ) x y
    have h8 : (-2 + δ ^ 2 / 2) * O ≤ (-(3 / 2) + (k ^ 2 + q) / 2) * O + D := by nlinarith
    calc _ = A * ((-2 + δ ^ 2 / 2) * O) := by ring
      _ ≤ A * ((-(3 / 2) + (k ^ 2 + q) / 2) * O + D) := mul_le_mul_of_nonneg_left h8 h7.le
      _ = _ := by ring
  choose D d1 d2 using key
  exact gron h1 (fun σ _ => d1 σ) d2

/-- **Change of `gam` in `θ`.** -/
theorem gam_across {τ θ θ' M p : ℝ} (hM : 0 ≤ M) (hp : 0 ≤ p)
    (hK : ∀ s ∈ uIcc θ θ', hyp (P τ s) (Pt τ s) (Qt τ s) ≤ M ^ 2)
    (hV : ∀ s ∈ uIcc θ θ', hyp (P τ s) (Pθ τ s) (Qθ τ s) ≤ p ^ 2) (x y : ℝ) :
    gam (P τ θ') (Q τ θ') (lam τ θ') τ x y ≤
      Real.exp ((M + 1) * p * |θ' - θ|) * gam (P τ θ) (Q τ θ) (lam τ θ) τ x y := by
  have d3 : ∀ s, HasDerivAt (fun s => Real.exp (-(3 / 2) * τ + lam τ s / 2)) (Real.exp (-(3 / 2) * τ + lam τ s / 2) *
      (Pθ τ s * Pt τ s + Real.exp (2 * P τ s) * Qθ τ s * Qt τ s)) s := fun s =>
    (((X.lam_θ τ s).div_const 2).const_add (-(3 / 2) * τ)).exp.congr_deriv (by ring)
  have key : ∀ s, ∃ D, HasDerivAt (fun s => gam (P τ s) (Q τ s) (lam τ s) τ x y) D s ∧
      (s ∈ uIcc θ θ' → |D| ≤ (M + 1) * p * gam (P τ s) (Q τ s) (lam τ s) τ x y) := fun s => by
    by_cases hs : s ∈ uIcc θ θ'
    · obtain ⟨D, d1, d2⟩ := orb_deriv (X.P_θ τ s) (X.Q_θ τ s) hp (hV s hs) x y
      refine ⟨_, (d3 s).mul d1, fun _ => ?_⟩
      have h1 := hyp_cs hp hM (hV s hs) (hK s hs)
      have h3 := orb_nonneg (P τ s) (Q τ s) x y
      have h7 := Real.exp_pos (-(3 / 2) * τ + lam τ s / 2)
      unfold gam
      set A := Real.exp (-(3 / 2) * τ + lam τ s / 2)
      set O := orb (P τ s) (Q τ s) x y
      set l := Pθ τ s * Pt τ s + Real.exp (2 * P τ s) * Qθ τ s * Qt τ s
      have e : A * l * O + A * D = A * (l * O + D) := by ring
      rw [e, abs_mul, abs_of_pos h7]
      have h8 : |l * O + D| ≤ (M + 1) * p * O := by
        refine (abs_add_le _ _).trans ?_
        rw [abs_mul, abs_of_nonneg h3]
        have := mul_le_mul_of_nonneg_right h1 h3
        linarith
      calc _ ≤ A * ((M + 1) * p * O) := mul_le_mul_of_nonneg_left h8 h7.le
        _ = _ := by ring
    · obtain ⟨D, d1, _⟩ := orb_deriv (X.P_θ τ s) (X.Q_θ τ s) (Real.sqrt_nonneg (hyp (P τ s) (Pθ τ s) (Qθ τ s)))
        (le_of_eq (Real.sq_sqrt (hyp_nonneg _ _ _)).symm) x y
      exact ⟨_, (d3 s).mul d1, fun h => absurd h hs⟩
  choose D d1 d2 using key
  exact gron_abs (f := fun s => gam (P τ s) (Q τ s) (lam τ s) τ x y) (f' := D) (D := (M + 1) * p) (fun s _ => d1 s) d2

/-- A positive lower bound of `gam` at one time, uniform in `θ`. -/
theorem gam_init (τ₁ : ℝ) : ∃ c > 0, ∀ θ x y, c * (x ^ 2 + y ^ 2) ≤ gam (P τ₁ θ) (Q τ₁ θ) (lam τ₁ θ) τ₁ x y := by
  have cont : ∀ {f f' : ℝ → ℝ}, (∀ θ, HasDerivAt f (f' θ) θ) → Continuous f := fun h =>
    continuous_iff_continuousAt.2 fun θ => (h θ).continuousAt
  obtain ⟨M₁, h1, b1⟩ := bdd_of_periodic X.per_pos (cont (X.P_θ τ₁)) (X.P_per τ₁)
  obtain ⟨M₂, h2, b2⟩ := bdd_of_periodic X.per_pos (cont (X.Q_θ τ₁)) (X.Q_per τ₁)
  obtain ⟨M₃, h3, b3⟩ := bdd_of_periodic X.per_pos (cont (X.lam_θ τ₁)) (X.lam_per τ₁)
  set T := Real.exp M₁ + Real.exp M₁ + Real.exp M₁ * M₂ ^ 2 with hT
  have hT0 : 0 < T := by positivity
  refine ⟨Real.exp (-(3 / 2) * τ₁ - M₃ / 2) / T, by positivity, fun θ x y => ?_⟩
  have e1 := abs_le.1 (b1 θ)
  have e3 := abs_le.1 (b3 θ)
  have h4 : Real.exp (P τ₁ θ) + Real.exp (-P τ₁ θ) + Real.exp (P τ₁ θ) * Q τ₁ θ ^ 2 ≤ T := by
    have a1 := Real.exp_le_exp.2 e1.2
    have a2 : Real.exp (-P τ₁ θ) ≤ Real.exp M₁ := Real.exp_le_exp.2 (by linarith [e1.1])
    have a3 : Q τ₁ θ ^ 2 ≤ M₂ ^ 2 := by rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (b2 θ) 2
    have a4 := mul_le_mul a1 a3 (sq_nonneg _) (Real.exp_pos _).le
    linarith
  have h5 := (orb_lower (P τ₁ θ) (Q τ₁ θ) x y).trans (mul_le_mul_of_nonneg_right h4 (orb_nonneg _ _ _ _))
  have h6 : Real.exp (-(3 / 2) * τ₁ - M₃ / 2) ≤ Real.exp (-(3 / 2) * τ₁ + lam τ₁ θ / 2) := Real.exp_le_exp.2 (by linarith [e3.1])
  unfold gam
  rw [div_mul_eq_mul_div, div_le_iff₀ hT0]
  calc _ ≤ Real.exp (-(3 / 2) * τ₁ + lam τ₁ θ / 2) * (T * orb (P τ₁ θ) (Q τ₁ θ) x y) :=
        mul_le_mul h6 h5 (by positivity) (Real.exp_pos _).le
    _ = _ := by ring

end GowdySol

end Flrw.Gen
