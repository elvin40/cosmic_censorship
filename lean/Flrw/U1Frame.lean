import Flrw.KillingTorus
import Flrw.GowdyNP

/-! # Polarized `U(1)`-symmetric vacuum solutions on `T³` near Kasner solutions

Source: G. Fournodavlos, I. Rodnianski, J. Speck, *Stable Big Bang formation for Einstein's equations: the complete sub-critical regime*,
J. Amer. Math. Soc. 36 (2023), arXiv:2012.05888v2, cited as [FRS]. The equation numbers are those of the arXiv version.

* `frsMet N ω`: the metric `-N² dt² + Σ_I ω^I ⊗ ω^I`, `ω^I = Σᵢ ω^I_i dxⁱ`, zero shift ((2.1), (2.5), Proposition 2.2 of [FRS]).
* `FRSBounds`: the part of Theorem 6.6 of [FRS] that is used. **These are hypotheses.** The field equations are not used in Lean.
* `no_big_bang_point_U1`: no point of a continuous extension is a limit of points with `t → 0`, if the exponent of the symmetry direction
  is negative. If it is positive, `KasnerUpToCoord` is a further hypothesis.

Indices: `I, i = 0, 1, 2` stand for `1, 2, 3` of the source. The symmetry direction is `x³`, the coordinate `z 3`. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- The one-form `ω^I = Σᵢ ω^I_i dxⁱ`. -/
noncomputable def frsForm (ω : Fin 3 → Fin 3 → V 3 → ℝ) (J : Fin 3) (z : V 3) : V 3 →L[ℝ] ℝ := ∑ j : Fin 3, ω J j z • npr j.succ

/-- `-N² dt² + Σ_I ω^I ⊗ ω^I`. -/
noncomputable def frsMet (N : V 3 → ℝ) (ω : Fin 3 → Fin 3 → V 3 → ℝ) : Met 3 := fun z =>
  -(N z ^ 2 • dt2) + ∑ J : Fin 3, (frsForm ω J z).smulRight (frsForm ω J z)

theorem frsForm_apply (ω : Fin 3 → Fin 3 → V 3 → ℝ) (J : Fin 3) (z w : V 3) : frsForm ω J z w = ∑ j : Fin 3, ω J j z * w j.succ := by
  simp only [frsForm, sum_apply, smul_apply, smul_eq_mul]; rfl

theorem frsMet_self (N : V 3 → ℝ) (ω : Fin 3 → Fin 3 → V 3 → ℝ) (z w : V 3) :
    frsMet N ω z w w = -(N z * w 0) ^ 2 + ∑ J : Fin 3, (frsForm ω J z w) ^ 2 := by
  have : frsMet N ω z w w = -(N z ^ 2 * (w 0 * w 0)) +
      (∑ J : Fin 3, (frsForm ω J z).smulRight (frsForm ω J z) : V 3 →L[ℝ] V 3 →L[ℝ] ℝ) w w := rfl
  rw [this]
  simp only [sum_apply, ContinuousLinearMap.smulRight_apply, smul_apply, smul_eq_mul]
  congr 1
  · ring
  · exact Finset.sum_congr rfl fun J _ => by ring

/-- **The estimates of [FRS], Theorem 6.6, that are used.** `Λ`: periods of the torus. `p`: the exponents `q̃_I` of the background. `q`, `σ`: the
parameters of (6.10). `A = C α̊`: the right-hand side of (6.3a). `N`: the lapse. `e I i`, `ω I i`: components of the orthonormal frame and
coframe in the transported coordinates. `k I J`: frame components of the second fundamental form. The values of the functions at times
outside `(0,1]` have no meaning; the fields that are stated for all `z` only fix them in a periodic way. -/
structure FRSBounds (Λ p : Fin 3 → ℝ) (q σ A : ℝ) (N : V 3 → ℝ) (e ω k : Fin 3 → Fin 3 → V 3 → ℝ) : Prop where
  /-- (6.9): `Σ q̃_I = 1`. -/
  sum_one : ∑ I, p I = 1
  /-- (6.9): `Σ q̃_I² = 1`. -/
  sum_sq : ∑ I, p I ^ 2 = 1
  /-- (6.9): `max q̃_I < 1`. This excludes only the flat solution `(1,0,0)`. -/
  lt_one : ∀ I, p I < 1
  /-- (6.10): `0 < 2σ`. -/
  σ_pos : 0 < σ
  /-- (6.10): `2σ + max |q̃_I| < q`. -/
  lt_q : ∀ I, 2 * σ + |p I| < q
  /-- (6.10): `q < 1 - 2σ`. -/
  q_lt : q < 1 - 2 * σ
  /-- (2.5): `ω_j^A e_A^i = δ_j^i`. -/
  dual : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → ∀ i j, ∑ I, ω I j z * e I i z = if i = j then 1 else 0
  /-- (6.3a), first term, order `0`: `t^q |e_I^i - t^{-q̃_I} δ_I^i| ≤ C α̊`. -/
  e_bd : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → ∀ I i, z 0 ^ q * |e I i z - if I = i then z 0 ^ (-p I) else 0| ≤ A
  /-- (6.3a), second term, order `0`: `t^q |ω_i^I - t^{q̃_I} δ_i^I| ≤ C α̊`. Used at `t = 1` only. -/
  ω_bd : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → ∀ I i, z 0 ^ q * |ω I i z - if I = i then z 0 ^ p I else 0| ≤ A
  /-- (6.3a), fourth term, order `0`: `t |k_IJ + (q̃_I/t) δ_IJ| ≤ C α̊`. -/
  k_bd : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → ∀ I J, z 0 * |k I J z - if I = J then -p I / z 0 else 0| ≤ A
  /-- (6.3a), term of the lapse, order `0`: `t^{-σ} |n - 1| ≤ C α̊`. -/
  N_bd : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → z 0 ^ (-σ) * |N z - 1| ≤ A
  /-- (2.23b): `n⁻¹ ∂_t ω_i^I = - k_IC ω_i^C`. -/
  ev : ∀ x : Fin 3 → ℝ, ∀ t ∈ Ioc (0 : ℝ) 1, ∀ I i, HasDerivWithinAt (fun s => ω I i (vc s x))
    (-(N (vc t x) * ∑ J, k I J (vc t x) * ω J i (vc t x))) (Ioc 0 1) t
  /-- (2.37), Lemma 2.4: `ω³` is a multiple of `dx³`, and `ω¹`, `ω²` have no component along `dx³`. -/
  pol_ω : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → ω 2 0 z = 0 ∧ ω 2 1 z = 0 ∧ ω 0 2 z = 0 ∧ ω 1 2 z = 0
  /-- Lemma 2.3 with Lemma 2.4: `k₃₁ = k₃₂ = 0`. -/
  pol_k : ∀ z : V 3, 0 < z 0 → z 0 ≤ 1 → k 2 0 z = 0 ∧ k 2 1 z = 0
  /-- Lemma 2.3: the lapse does not depend on `x³`. -/
  symm_N : ∀ (s : ℝ) (z : V 3), N (z + Pi.single (2 : Fin 3).succ s) = N z
  /-- Lemma 2.4: `L_{∂₃} e_I = 0`, so the components of the coframe do not depend on `x³`. -/
  symm_ω : ∀ (s : ℝ) (z : V 3) I i, ω I i (z + Pi.single (2 : Fin 3).succ s) = ω I i z
  /-- The solution is a solution on `(0,1] × T³`. -/
  per_N : ∀ m z, N (z + lat Λ m) = N z
  /-- The solution is a solution on `(0,1] × T³`. -/
  per_ω : ∀ m z I i, ω I i (z + lat Λ m) = ω I i z

namespace FRSBounds

variable {Λ p : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ} (X : FRSBounds Λ p q σ A N e ω k)
include X

theorem A_nonneg : 0 ≤ A :=
  (mul_nonneg (Real.rpow_nonneg zero_le_one _) (abs_nonneg _)).trans (X.e_bd (vc 1 0) (by simp) (by simp) 0 0)

theorem lapse {z : V 3} (h0 : 0 < z 0) (h1 : z 0 ≤ 1) : |N z - 1| ≤ A := by
  refine le_trans ?_ (X.N_bd z h0 h1)
  exact le_mul_of_one_le_left (abs_nonneg _) (Real.one_le_rpow_of_pos_of_le_one_of_nonpos h0 h1 (by linarith [X.σ_pos]))

theorem time_fun {z : V 3} {w : V 3} (hw : w 0 = 0) : 0 ≤ frsMet N ω z w w := by
  have _ := X.σ_pos
  rw [frsMet_self, hw, mul_zero]
  have := Finset.sum_nonneg fun J (_ : J ∈ Finset.univ) => sq_nonneg (frsForm ω J z w)
  linarith

/-- **Integrable light speeds**: at most `3 (1+A)² t^{-q}`, `q < 1`. -/
theorem intSpeed : IntSpeed (frsMet N ω) 1 := by
  have hA := X.A_nonneg
  refine ⟨q, by linarith [X.q_lt, X.σ_pos], 3 * (1 + A) ^ 2, fun z h0 h1 v hv i => ?_⟩
  obtain ⟨hv0, hv1⟩ := hv
  rw [frsMet_self] at hv1
  have hN := (abs_le.1 (X.lapse h0 h1))
  have hNv : 0 ≤ (1 + A) * v 0 := by positivity
  have hform : ∀ J, |frsForm ω J z v| ≤ (1 + A) * v 0 := fun J => by
    refine abs_le_of_sq_le_sq ?_ hNv
    have h2 := Finset.single_le_sum (f := fun J => frsForm ω J z v ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ J)
    have h3 : (N z * v 0) ^ 2 ≤ ((1 + A) * v 0) ^ 2 := by
      refine sq_le_sq' ?_ (mul_le_mul_of_nonneg_right (by linarith) hv0.le)
      nlinarith [mul_nonneg hA hv0.le]
    linarith
  have hq := Real.rpow_pos_of_pos h0 q
  have hqi := Real.rpow_nonneg h0.le (-q)
  have he : ∀ J, |e J i z| ≤ (1 + A) * z 0 ^ (-q) := fun J => by
    have h2 := X.e_bd z h0 h1 J i
    rw [← le_div_iff₀' hq, div_eq_mul_inv, ← Real.rpow_neg h0.le] at h2
    have h3 : |if J = i then z 0 ^ (-p J) else 0| ≤ z 0 ^ (-q) := by
      split_ifs
      · rw [abs_of_nonneg (Real.rpow_nonneg h0.le _)]
        exact Real.rpow_le_rpow_of_exponent_ge h0 h1 (by linarith [X.lt_q J, le_abs_self (p J), X.σ_pos])
      · rw [abs_zero]; exact hqi
    have h4 := abs_sub_abs_le_abs_sub (e J i z) (if J = i then z 0 ^ (-p J) else 0)
    linarith
  have hvi : v i.succ = ∑ J, e J i z * frsForm ω J z v := by
    have h2 : ∑ J, e J i z * frsForm ω J z v = ∑ j, (∑ J, ω J j z * e J i z) * v j.succ := by
      simp only [frsForm_apply, Finset.mul_sum, Finset.sum_mul]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
    rw [h2]
    simp only [X.dual z h0 h1, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
  calc |v i.succ| ≤ ∑ J, |e J i z * frsForm ω J z v| := by rw [hvi]; exact Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _J : Fin 3, (1 + A) * z 0 ^ (-q) * ((1 + A) * v 0) := Finset.sum_le_sum fun J _ => by
        rw [abs_mul]; exact mul_le_mul (he J) (hform J) (abs_nonneg _) (by positivity)
    _ = 3 * (1 + A) ^ 2 * z 0 ^ (-q) * v 0 := by rw [Finset.sum_const]; simp; ring

/-- **The symmetry direction expands**, if its exponent is negative: `ω³₃ ≥ (1-A) t^{-κ}`, `κ = (1-A)(|q̃₃|-A)`. This follows from the evolution
equation of the coframe and the bounds for `k` and for the lapse. -/
theorem coframe_growth (hA1 : A < 1) (hA : A < -p 2) (x : Fin 3 → ℝ) {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) :
    (1 - A) * t ^ (-((1 - A) * (-p 2 - A))) ≤ ω 2 2 (vc t x) := by
  set κ := (1 - A) * (-p 2 - A) with hκ
  let f : ℝ → ℝ := fun s => ω 2 2 (vc s x)
  have hz : ∀ {s : ℝ}, s ∈ Ioc (0 : ℝ) 1 → 0 < (vc s x : V 3) 0 ∧ (vc s x : V 3) 0 ≤ 1 := fun hs => hs
  have hf : ∀ s ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt f (-(N (vc s x) * k 2 2 (vc s x)) * f s) (Ioc 0 1) s := fun s hs => by
    have h1 := X.ev x s hs 2 2
    obtain ⟨k1, k2⟩ := X.pol_k _ (hz hs).1 (hz hs).2
    rw [Fin.sum_univ_three, k1, k2, zero_mul, zero_mul, zero_add, zero_add] at h1
    exact h1.congr_deriv (by ring)
  have hfc : ContinuousOn f (Ioc 0 1) := fun s hs => (hf s hs).continuousWithinAt
  -- `f` has no zero
  have hne : ∀ s ∈ Ioc (0 : ℝ) 1, f s ≠ 0 := fun s hs h => by
    have h1 := X.dual _ (hz hs).1 (hz hs).2 2 2
    obtain ⟨_, _, h2, h3⟩ := X.pol_ω _ (hz hs).1 (hz hs).2
    rw [Fin.sum_univ_three, h2, h3, show ω 2 2 (vc s x) = 0 from h] at h1
    simp at h1
  have hf1 : 1 - A ≤ f 1 := by
    have h1 := X.ω_bd (vc 1 x) (by simp) (by simp) 2 2
    simp only [vc_zero, Real.one_rpow, one_mul, ite_true] at h1
    linarith [(abs_le.1 h1).1]
  have hpos : ∀ s ∈ Ioc (0 : ℝ) 1, 0 < f s := fun s hs => by
    by_contra h
    obtain ⟨y, hy, hy0⟩ := intermediate_value_Icc hs.2 (hfc.mono fun y hy => ⟨hs.1.trans_le hy.1, hy.2⟩)
      (show (0 : ℝ) ∈ Icc (f s) (f 1) from ⟨not_lt.1 h, by linarith⟩)
    exact hne y ⟨hs.1.trans_le hy.1, hy.2⟩ hy0
  -- `t^κ f` decreases in `t`
  have hanti : AntitoneOn (fun s => s ^ κ * f s) (Ioc 0 1) := by
    refine antitoneOn_of_hasDerivWithinAt_nonpos (convex_Ioc 0 1)
      (f' := fun s => κ * s ^ (κ - 1) * f s + s ^ κ * (-(N (vc s x) * k 2 2 (vc s x)) * f s))
      ((continuousOn_id.rpow_const fun (s : ℝ) (hs : s ∈ Ioc (0 : ℝ) 1) => Or.inl (ne_of_gt hs.1)).mul hfc) (fun s hs => ?_) fun s hs => ?_
    · rw [interior_Ioc] at hs ⊢
      exact ((Real.hasDerivAt_rpow_const (Or.inl hs.1.ne')).hasDerivWithinAt).mul
        ((hf s (Ioo_subset_Ioc_self hs)).mono Ioo_subset_Ioc_self)
    · rw [interior_Ioc] at hs
      have hs' := Ioo_subset_Ioc_self hs
      have h1 := X.k_bd _ (hz hs').1 (hz hs').2 2 2
      have h2 := (abs_le.1 (X.lapse (hz hs').1 (hz hs').2)).1
      simp only [vc_zero, ite_true] at h1
      have h3 : s * |k 2 2 (vc s x) - -p 2 / s| = |s * k 2 2 (vc s x) - -p 2| := by
        rw [← abs_of_pos hs.1, ← abs_mul, abs_of_pos hs.1, mul_sub, mul_div_cancel₀ _ hs.1.ne']
      rw [h3] at h1
      have h4 : -p 2 - A ≤ s * k 2 2 (vc s x) := by linarith [(abs_le.1 h1).1]
      have h5 : κ ≤ N (vc s x) * (s * k 2 2 (vc s x)) := mul_le_mul (by linarith) h4 (by linarith) (by linarith)
      have e1 : s ^ κ = s ^ (κ - 1) * s := by rw [← Real.rpow_add_one hs.1.ne']; congr 1; ring
      have e2 : κ * s ^ (κ - 1) * f s + s ^ κ * (-(N (vc s x) * k 2 2 (vc s x)) * f s) =
          (κ - N (vc s x) * (s * k 2 2 (vc s x))) * (s ^ (κ - 1) * f s) := by rw [e1]; ring
      rw [e2]
      exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (mul_nonneg (Real.rpow_nonneg hs.1.le _) (hpos s hs').le)
  have h1 := hanti ht (right_mem_Ioc.2 one_pos) ht.2
  simp only [Real.one_rpow, one_mul] at h1
  have h2 := Real.rpow_pos_of_pos ht.1 κ
  rw [Real.rpow_neg ht.1.le, ← div_eq_mul_inv, div_le_iff₀ h2]
  change _ ≤ f t * _
  linarith

/-- The hypotheses of `no_big_bang_point_torus_killing`, for the direction `x³`. -/
theorem killing (hA1 : A < 1) (hA : A < -p 2) :
    KillingGrowth (frsMet N ω) 1 2 (fun t => (1 - A) * t ^ (-((1 - A) * (-p 2 - A)))) fun _ => (1 + A) ^ 2 where
  symm s z := by simp only [frsMet, frsForm, X.symm_N, X.symm_ω]
  speed := X.intSpeed.loc
  grow z h0 h1 w := by
    have h2 := X.coframe_growth hA1 hA (fun i => z i.succ) ⟨h0, h1⟩
    rw [vc_eta] at h2
    have h3 : 0 ≤ (1 - A) * z 0 ^ (-((1 - A) * (-p 2 - A))) := mul_nonneg (by linarith) (Real.rpow_nonneg h0.le _)
    obtain ⟨p1, p2, _, _⟩ := X.pol_ω z h0 h1
    have h4 : frsForm ω 2 z w = ω 2 2 z * w 3 := by
      rw [frsForm_apply, Fin.sum_univ_three, p1, p2]; simp
    have h5 := Finset.single_le_sum (f := fun J => frsForm ω J z w ^ 2) (fun _ _ => sq_nonneg _) (Finset.mem_univ 2)
    have h6 : N z ^ 2 ≤ (1 + A) ^ 2 := by
      have := abs_le.1 (X.lapse h0 h1)
      exact pow_le_pow_left₀ (by linarith) (by linarith) 2
    have h7 := pow_le_pow_left₀ h3 h2 2
    have h8 := mul_le_mul_of_nonneg_right h7 (sq_nonneg (w 3))
    have h9 := mul_le_mul_of_nonneg_right h6 (sq_nonneg (w 0))
    beta_reduce at h5
    rw [h4] at h5
    rw [frsMet_self]
    change ((1 - A) * z 0 ^ (-((1 - A) * (-p 2 - A))) * w 3) ^ 2 ≤ _
    rw [mul_pow] at h5 ⊢
    rw [mul_pow (N z)]
    linarith
  m_pos t h0 _ := mul_pos (by linarith) (Real.rpow_pos_of_pos h0 _)
  m_lim := by
    have hκ : 0 < (1 - A) * (-p 2 - A) := mul_pos (by linarith) (by linarith)
    have h1 : Tendsto (fun t : ℝ => (t ^ ((1 - A) * (-p 2 - A)))⁻¹) (𝓝[>] 0) atTop := by
      refine tendsto_inv_nhdsGT_zero.comp (tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩)
      · have := (Real.continuousAt_rpow_const (0 : ℝ) ((1 - A) * (-p 2 - A)) (Or.inr hκ.le)).tendsto
        rw [Real.zero_rpow hκ.ne'] at this
        exact this.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with t ht using Real.rpow_pos_of_pos ht _
    refine (h1.const_mul_atTop (show 0 < 1 - A by linarith)).congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    rw [Real.rpow_neg (le_of_lt ht)]

end FRSBounds

variable {Λ p : Fin 3 → ℝ} {q σ A : ℝ} {N : V 3 → ℝ} {e ω k : Fin 3 → Fin 3 → V 3 → ℝ}

theorem FRSBounds.periodic (X : FRSBounds Λ p q σ A N e ω k) (m : Fin 3 → ℤ) (z : V 3) :
    frsMet N ω (z + lat Λ m) = frsMet N ω z := by
  simp only [frsMet, frsForm, X.per_N, X.per_ω]

/-- **Polarized `U(1)`-symmetric vacuum solutions near a Kasner solution whose negative exponent belongs to the symmetry direction.** `X` is the
published theorem, [FRS] Theorem 6.6. The perturbation is small: `A < 1` and `A < |q̃₃|`, `A = C α̊`. `E` is a chart of a continuous extension of
`I × T³`, where `I` contains an interval `(0,c]`. Then no point `q` of the chart outside `I × T³` is a limit of points with `t → 0`. No symmetry
of the extension is assumed. -/
theorem no_big_bang_point_U1_neg (X : FRSBounds Λ p q σ A N e ω k) (hA1 : A < 1) (hA : A < -p 2) (hΛ : ∀ j, 0 < Λ j) {I : Set ℝ}
    (hI1 : I ⊆ Ioc 0 1) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3} (hq : q₀ ∈ E.U)
    (hqW : q₀ ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε := by
  have hc1 : c ≤ 1 := (hI1 (hI (right_mem_Ioc.2 hc))).2
  have K := X.killing hA1 hA
  exact no_big_bang_point_torus_killing hΛ X.periodic (fun z _ w hw => X.time_fun hw) (fun t ht => (hI1 ht).1) hc hI
    (K.mono hc1) E hq hqW

/-- **All backgrounds of [FRS], Theorem 6.6.** If the exponent of the symmetry direction is negative, the published estimates are sufficient.
If it is not, the hypothesis `hB` is needed: near each `x₀` there are space coordinates in which the bounds `KasnerOn` hold. This is not stated in
[FRS]. A proof from the estimates of [FRS] with `N₀ = 2` is in `Flrw/U1All.lean` (`FRSBounds₂.kasnerUpToCoord`, Lemma U of
`feedback/LEAN_U1.md`). -/
theorem no_big_bang_point_U1 (X : FRSBounds Λ p q σ A N e ω k) (hA1 : A < 1) (hA : p 2 < 0 → A < -p 2)
    (hB : 0 ≤ p 2 → ∀ x₀, KasnerUpToCoord (frsMet N ω) x₀) (hΛ : ∀ j, 0 < Λ j) {I : Set ℝ}
    (hI1 : I ⊆ Ioc 0 1) {c : ℝ} (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) {q₀ : V 3} (hq : q₀ ∈ E.U)
    (hqW : q₀ ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε := by
  rcases lt_or_ge (p 2) 0 with h | h
  · exact no_big_bang_point_U1_neg X hA1 (hA h) hΛ hI1 hc hI E hq hqW
  · have hc1 : c ≤ 1 := (hI1 (hI (right_mem_Ioc.2 hc))).2
    obtain ⟨a, ha, C, hC⟩ := X.intSpeed
    exact no_big_bang_point_torus_coord hΛ X.periodic (fun z _ w hw => X.time_fun hw) (fun t ht => (hI1 ht).1) hc hI
      ⟨a, ha, C, fun z h0 h1 => hC z h0 (h1.trans hc1)⟩ (hB h) E hq hqW

/-- **The hypotheses can be satisfied**: the exact Kasner solutions, with `A = 0`. -/
theorem frsBounds_kasner {p : Fin 3 → ℝ} (h1 : ∑ I, p I = 1) (h2 : ∑ I, p I ^ 2 = 1) (h3 : ∀ I, p I < 1) (Λ : Fin 3 → ℝ) {q σ : ℝ}
    (hσ : 0 < σ) (hq : ∀ I, 2 * σ + |p I| < q) (hq1 : q < 1 - 2 * σ) :
    FRSBounds Λ p q σ 0 (fun _ => 1) (fun I i z => if I = i then z 0 ^ (-p I) else 0) (fun I i z => if I = i then z 0 ^ p I else 0)
      fun I J z => if I = J then -p I / z 0 else 0 where
  sum_one := h1
  sum_sq := h2
  lt_one := h3
  σ_pos := hσ
  lt_q := hq
  q_lt := hq1
  dual z h0 _ i j := by
    have h : ∀ I, ((if I = j then z 0 ^ p I else 0) * if I = i then z 0 ^ (-p I) else 0) = if I = j then (if i = j then 1 else 0) else 0 :=
      fun I => by
        by_cases hj : I = j
        · subst hj
          by_cases hi : I = i
          · subst hi; simp only [ite_true]; rw [← Real.rpow_add h0, add_neg_cancel, Real.rpow_zero]
          · simp [hi, Ne.symm hi]
        · simp [hj]
    simp only [h, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  e_bd z _ _ I i := by simp
  ω_bd z _ _ I i := by simp
  k_bd z _ _ I J := by simp
  N_bd z _ _ := by simp
  ev x t ht I i := by
    simp only [vc_zero, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, one_mul]
    by_cases h : I = i
    · simp only [h, ite_true]
      refine ((Real.hasDerivAt_rpow_const (Or.inl ht.1.ne')).hasDerivWithinAt).congr_deriv ?_
      rw [Real.rpow_sub_one ht.1.ne']; ring
    · simp only [h, ite_false, mul_zero, neg_zero]; exact hasDerivWithinAt_const _ _ _
  pol_ω z _ _ := by simp
  pol_k z _ _ := by simp
  symm_N _ _ := rfl
  symm_ω s z I i := by
    have : (z + Pi.single (2 : Fin 3).succ s : V 3) 0 = z 0 := by simp
    simp only [this]
  per_N _ _ := rfl
  per_ω m z I i := by
    have : (z + lat Λ m : V 3) 0 = z 0 := by rw [Pi.add_apply, lat, vc_zero, add_zero]
    simp only [this]

end Flrw.Gen
