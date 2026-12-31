import Flrw.U1Coord
import Flrw.U1Decay

/-! # `KasnerUpToCoord` from the decaying combination of the columns

`coord_of_columns`: steps 3 to 5 of Lemma U (`feedback/LEAN_U1.md`, 1.4), without the source. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

variable {a b : Fin 3}

/-- The point with coordinates `x^a = y`, `x^b = r`, `x³ = 0`. -/
def pt (a b : Fin 3) (r y : ℝ) : Fin 3 → ℝ := fun j => if j = a then y else if j = b then r else 0

theorem pt_eta (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) (hj : ∀ j : Fin 3, j = a ∨ j = b ∨ j = 2) (x : Fin 3 → ℝ) :
    pt a b (x b) (x a) + Pi.single 2 (x 2) = x := by
  ext j
  rcases hj j with rfl | rfl | rfl
  · simp [pt, ha]
  · simp [pt, hab.symm, hb]
  · simp [pt, ha.symm, hb.symm]

theorem pt_sum (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) (r r' y y' : ℝ) : ∑ j, |pt a b r' y' j - pt a b r y j| = |r' - r| + |y' - y| := by
  rw [sum3 hab ha hb]; simp [pt, hab.symm, ha.symm, hb.symm, add_comm]

theorem pt_shift (hab : a ≠ b) (r y h : ℝ) : pt a b r (y + h) = pt a b r y + Pi.single a h := by
  ext j
  by_cases h1 : j = a
  · subst h1; simp [pt]
  · simp [pt, h1]

/-- `m` as a function of `(x^b,x^a)`: Lipschitz, with a Lipschitz derivative in `x^a`. -/
theorem plane_deriv (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) {m : (Fin 3 → ℝ) → ℝ} (hm : Bd1 a {1} 0 fun z => m fun j => z j.succ) :
    ∃ (μ : ℝ → ℝ → ℝ) (C : ℝ), 0 ≤ C ∧ (∀ r y, |m (pt a b r y)| ≤ C) ∧
      (∀ r r' y y', |m (pt a b r' y') - m (pt a b r y)| ≤ C * (|r' - r| + |y' - y|)) ∧
      (∀ r y, HasDerivAt (fun y => m (pt a b r y)) (μ r y) y) ∧ ∀ r r' y y', |μ r' y' - μ r y| ≤ C * (|r' - r| + |y' - y|) := by
  obtain ⟨⟨C₁, n1, H1⟩, ⟨C₂, n2, H2⟩⟩ := hm
  have k1 : ∀ x x' : Fin 3 → ℝ, |m x| ≤ C₁ ∧ |m x' - m x| ≤ C₁ * ∑ j, |x' j - x j| := fun x x' => by
    have := H1 0 (vc 1 x) rfl (vc 1 x') rfl rfl
    simpa [dd] using this
  have k2 : ∀ h r r' y y', |(m (pt a b r' (y' + h)) - m (pt a b r' y')) / h - (m (pt a b r (y + h)) - m (pt a b r y)) / h| ≤ C₂ * (|r' - r| + |y' - y|) :=
    fun h r r' y y' => by
      have := (H2 h (vc 1 (pt a b r y)) rfl (vc 1 (pt a b r' y')) rfl rfl).2
      simp only [Dq, shf_vc, vc_succ, vc_zero, Real.one_rpow, mul_one, dd_vc, pt_sum hab ha hb, ← pt_shift hab] at this
      exact this
  have k3 : ∀ r r' y y', |m (pt a b r' y') - m (pt a b r y)| ≤ (C₁ + C₂) * (|r' - r| + |y' - y|) := fun r r' y y' => by
    have := (k1 (pt a b r y) (pt a b r' y')).2
    rw [pt_sum hab ha hb] at this
    exact this.trans (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
  have k4 : ∀ h r r' y y', |(m (pt a b r' (y' + h)) - m (pt a b r' y')) / h - (m (pt a b r (y + h)) - m (pt a b r y)) / h| ≤
      (C₁ + C₂) * (|r' - r| + |y' - y|) := fun h r r' y y' => (k2 h r r' y y').trans (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
  choose μ hμ using fun r => exists_deriv (f := fun y => m (pt a b r y)) (add_nonneg n1 n2)
    (fun y y' => by have := k3 r r y y'; rwa [sub_self, abs_zero, zero_add] at this)
    (fun h y y' => by have := k4 h r r y y'; rwa [sub_self, abs_zero, zero_add] at this)
  refine ⟨μ, C₁ + C₂, by positivity, fun r y => (k1 _ 0).1.trans (by linarith), k3, hμ, fun r r' y y' => ?_⟩
  have l1 := hasDerivAt_iff_tendsto_slope_zero.1 (hμ r' y')
  have l2 := hasDerivAt_iff_tendsto_slope_zero.1 (hμ r y)
  refine le_of_tendsto (l1.sub l2).abs (.of_forall fun h => ?_)
  have := k4 h r r' y y'
  simpa only [smul_eq_mul, div_eq_inv_mul] using this

set_option maxHeartbeats 1600000 in
/-- **Steps 3 to 5 of Lemma U.** `m` does not depend on `x³`, and `ω^I_b - m ω^I_a` is `O(t^{p_b-ε})`. -/
theorem coord_of_columns (hab : a ≠ b) (ha : a ≠ 2) (hb : b ≠ 2) (hj : ∀ j : Fin 3, j = a ∨ j = b ∨ j = 2)
    {p : Fin 3 → ℝ} {ε c : ℝ} (hε : 0 < ε) {N : V 3 → ℝ} {ω : Fin 3 → Fin 3 → V 3 → ℝ} {m : (Fin 3 → ℝ) → ℝ}
    (hm : Bd1 a {1} 0 fun z => m fun j => z j.succ) (hm2 : ∀ x s, m (x + Pi.single 2 s) = m x)
    (hN : ∀ z ∈ tslab 3 (Ioc 0 1), 1 / 2 ≤ N z ∧ N z ≤ 2) (hNL : Bd (tslab 3 (Ioc 0 1)) 0 fun _ => N)
    (hpol : ∀ z ∈ tslab 3 (Ioc 0 1), ω 2 a z = 0 ∧ ω 2 b z = 0 ∧ ω a 2 z = 0 ∧ ω b 2 z = 0)
    (h₁ : Bd (tslab 3 (Ioc 0 1)) (p a - ε) fun _ => ω a a) (h₂ : Bd (tslab 3 (Ioc 0 1)) (p a - ε) fun _ => ω b a)
    (h₃ : Bd (tslab 3 (Ioc 0 1)) (p b - ε) fun _ z => ω a b z - (m fun j => z j.succ) * ω a a z)
    (h₄ : Bd (tslab 3 (Ioc 0 1)) (p b - ε) fun _ z => ω b b z - (m fun j => z j.succ) * ω b a z)
    (h₅ : Bd (tslab 3 (Ioc 0 1)) (p 2 - ε) fun _ => ω 2 2)
    (hc : 0 < c) (hd : ∀ z ∈ tslab 3 (Ioc 0 1), c * z 0 ^ (p a + p b + ε) ≤ |ω a a z * ω b b z - ω b a z * ω a b z|)
    (hγ : ∀ z ∈ tslab 3 (Ioc 0 1), c * z 0 ^ (p 2 + ε) ≤ |ω 2 2 z|)
    (hp : ∀ j, p j + 6 * ε ≤ 1) (hneg : p a + 2 * ε < 0) (x₀ : Fin 3 → ℝ) : KasnerUpToCoord (frsMet N ω) x₀ := by
  obtain ⟨μ, C, hC, k1, k2, k3, k4⟩ := plane_deriv hab ha hb hm
  obtain ⟨X, g, C', hC', hX0, hX, hXL⟩ := exists_flow hC k1 k2 k3 k4 (x₀ b)
  set J := Ioo (x₀ b - 1) (x₀ b + 1) with hJ
  have hba : b.succ ≠ a.succ := fun h => hab (Fin.succ_injective _ h).symm
  have h2a : (2 : Fin 3).succ ≠ a.succ := fun h => ha (Fin.succ_injective _ h).symm
  have hg0 : ∀ r ∈ J, ∀ y, 0 < g r y := fun r hr y => (inv_pos.2 hC').trans_le (hX r hr y).2.2.1
  -- continuity from the Lipschitz bounds
  have lip : ∀ {G : ℝ → ℝ → ℝ} {B : ℝ}, (∀ r ∈ J, ∀ r' ∈ J, ∀ y y', |G r' y' - G r y| ≤ B * (|r' - r| + |y' - y|)) →
      ContinuousOn (fun q : ℝ × ℝ => G q.1 q.2) (J ×ˢ univ) := fun {G B} h q hq => by
    have l1 : Tendsto (fun q' : ℝ × ℝ => B * (|q'.1 - q.1| + |q'.2 - q.2|)) (𝓝[J ×ˢ univ] q) (𝓝 0) := by
      have : Continuous fun q' : ℝ × ℝ => B * (|q'.1 - q.1| + |q'.2 - q.2|) := by fun_prop
      simpa using (this.tendsto q).mono_left nhdsWithin_le_nhds
    refine tendsto_iff_dist_tendsto_zero.2 (squeeze_zero' (.of_forall fun _ => dist_nonneg) ?_ l1)
    filter_upwards [self_mem_nhdsWithin] with q' hq'
    rw [Real.dist_eq]; exact h q.1 hq.1 q'.1 hq'.1 _ _
  have hMc : ContinuousOn (fun q : ℝ × ℝ => m (pt a b q.1 (X q.1 q.2))) (J ×ˢ univ) :=
    lip (G := fun r y => m (pt a b r (X r y))) (B := C * (1 + C')) fun r hr r' hr' y y' => by
      refine (k2 r r' (X r y) (X r' y')).trans ?_
      rw [mul_assoc]
      refine mul_le_mul_of_nonneg_left ?_ hC
      linarith [(hXL r hr r' hr' y y').1, abs_nonneg (y' - y)]
  have hgc : ContinuousOn (fun q : ℝ × ℝ => g q.1 q.2) (J ×ˢ univ) := lip fun r hr r' hr' y y' => (hXL r hr r' hr' y y').2
  let Ψ := shear a b X
  have hΨ : ∀ w : V 3, w b.succ ∈ J → HasFDerivAt Ψ (shearD a b (g (w b.succ) (w a.succ)) (m (pt a b (w b.succ) (Ψ w a.succ)))) w ∧ ContDiffAt ℝ 1 Ψ w :=
    fun w hw => shear_diff (M := fun r y => m (pt a b r y)) isOpen_Ioo (fun r hr y => ⟨(hX r hr y).1, (hX r hr y).2.1⟩) hMc hgc hw
  have hΨ0 : ∀ w, Ψ w 0 = w 0 := fun w => shear_other w (Fin.succ_ne_zero a).symm
  have hΨb : ∀ w, Ψ w b.succ = w b.succ := fun w => shear_other w hba
  have hΨ2 : ∀ w, Ψ w (2 : Fin 3).succ = w (2 : Fin 3).succ := fun w => shear_other w h2a
  have hme : ∀ w : V 3, m (pt a b (w b.succ) (Ψ w a.succ)) = m fun j => Ψ w j.succ := fun w => by
    rw [← hΨb w, ← hm2 (pt a b (Ψ w b.succ) (Ψ w a.succ)) (Ψ w (2 : Fin 3).succ)]
    exact congrArg m (pt_eta hab ha hb hj fun j => Ψ w j.succ)
  -- the set on which the bounds are proved
  set S := cyl x₀ 1 1 with hS
  have hSu : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1 := fun z hz => ⟨hz.1, hz.2.1⟩
  have hSJ : ∀ z ∈ S, z b.succ ∈ J := fun z hz => by have := abs_lt.1 (hz.2.2 b); constructor <;> linarith
  have hSt : ∀ z ∈ S, Ψ z ∈ tslab 3 (Ioc 0 1) ∧ Ψ z 0 = z 0 := fun z hz => ⟨by change Ψ z 0 ∈ Ioc (0 : ℝ) 1; rw [hΨ0]; exact hSu z hz, hΨ0 z⟩
  have hSL : ∀ z ∈ S, ∀ z' ∈ S, dd (Ψ z) (Ψ z') ≤ (C' + 1) * dd z z' := fun z hz z' hz' => by
    rw [dd, dd, sum3 hab ha hb, sum3 hab ha hb, hΨb, hΨb, hΨ2, hΨ2, show ∀ w, Ψ w a.succ = X (w b.succ) (w a.succ) from shear_self, show ∀ w, Ψ w a.succ = X (w b.succ) (w a.succ) from shear_self]
    have := (hXL _ (hSJ z hz) _ (hSJ z' hz') (z a.succ) (z' a.succ)).1
    have h3 := mul_nonneg hC'.le (abs_nonneg (z' (2 : Fin 3).succ - z (2 : Fin 3).succ))
    linarith [abs_nonneg (z' a.succ - z a.succ)]
  have pb : ∀ {s : ℝ} {f : V 3 → ℝ}, Bd (tslab 3 (Ioc 0 1)) s (fun _ => f) → Bd S s fun _ z => f (Ψ z) := fun h => h.comp (by linarith) hSt hSL hSu
  have gB : Bd S 0 fun _ z => g (z b.succ) (z a.succ) := by
    refine ⟨C', hC'.le, fun _ z hz z' hz' _ => ?_⟩
    rw [Real.rpow_zero, mul_one]
    refine ⟨?_, ((hXL _ (hSJ z hz) _ (hSJ z' hz') (z a.succ) (z' a.succ)).2).trans (mul_le_mul_of_nonneg_left ?_ hC'.le)⟩
    · rw [abs_of_pos (hg0 _ (hSJ z hz) _)]; exact (hX _ (hSJ z hz) _).2.2.2
    · rw [dd, sum3 hab ha hb]; linarith [abs_nonneg (z' (2 : Fin 3).succ - z (2 : Fin 3).succ)]
  have gmul : ∀ {s : ℝ} {f : V 3 → ℝ}, Bd S s (fun _ => f) → Bd S s fun _ z => f z * g (z b.succ) (z a.succ) := fun h => by
    have := h.mul hSu gB; rwa [add_zero] at this
  -- the metric in the new coordinates
  have hmet : ∀ z ∈ S, ∀ u : V 3, pull Ψ (frsMet N ω) z u u = -(N (Ψ z) * u 0) ^ 2 +
      ((ω a a (Ψ z) * g (z b.succ) (z a.succ) * u a.succ + (ω a b (Ψ z) - (m fun j => Ψ z j.succ) * ω a a (Ψ z)) * u b.succ) ^ 2 +
       (ω b a (Ψ z) * g (z b.succ) (z a.succ) * u a.succ + (ω b b (Ψ z) - (m fun j => Ψ z j.succ) * ω b a (Ψ z)) * u b.succ) ^ 2 +
       (ω 2 2 (Ψ z) * u (2 : Fin 3).succ) ^ 2) := fun z hz u => by
    obtain ⟨q1, q2, q3, q4⟩ := hpol _ (hSt z hz).1
    have e0 : shearD a b (g (z b.succ) (z a.succ)) (m fun j => Ψ z j.succ) u 0 = u 0 := by
      rw [shearD_apply]; simp [(Fin.succ_ne_zero a).symm]
    have ea : shearD a b (g (z b.succ) (z a.succ)) (m fun j => Ψ z j.succ) u a.succ = g (z b.succ) (z a.succ) * u a.succ - (m fun j => Ψ z j.succ) * u b.succ := by
      rw [shearD_apply]; simp
    have eb : shearD a b (g (z b.succ) (z a.succ)) (m fun j => Ψ z j.succ) u b.succ = u b.succ := by
      rw [shearD_apply]; simp [hba]
    have e2 : shearD a b (g (z b.succ) (z a.succ)) (m fun j => Ψ z j.succ) u (2 : Fin 3).succ = u (2 : Fin 3).succ := by
      rw [shearD_apply]; simp only [Pi.add_apply, Pi.smul_apply, Pi.single_eq_of_ne h2a, smul_zero, add_zero]
    rw [pull, ContinuousLinearMap.bilinearComp_apply, (hΨ z (hSJ z hz)).1.fderiv, hme, frsMet_self, sum3 hab ha hb, frsForm_apply, frsForm_apply, frsForm_apply,
      sum3 hab ha hb, sum3 hab ha hb, sum3 hab ha hb, e0, ea, eb, e2, q1, q2, q3, q4]
    ring
  refine KasnerUpToCoord.of_localDiffeo (Ψ := Ψ) (O := {w : V 3 | w b.succ ∈ J}) (isOpen_Ioo.preimage (continuous_apply _)) ?_ (fun w hw => ?_) ?_ one_pos one_pos
    (kasnerOn_of_columns hSu hj hε hmet (fun z hz => hN _ (hSt z hz).1) (pb hNL) (gmul (pb h₁)) (gmul (pb h₂)) (pb h₃) (pb h₄) (pb h₅)
      (c := min (c * C'⁻¹) c) (lt_min (by positivity) hc) (fun z hz => ?_) (fun z hz => ?_) hp hneg)
  · change x₀ b ∈ J; constructor <;> linarith
  · exact ⟨(hΨ w hw).2, ⟨shearE hab (hg0 _ hw _).ne' _, (hΨ w hw).1⟩, hΨ0 w⟩
  · ext i
    by_cases hi : i = a.succ
    · subst hi; exact (shear_self _).trans (by simp only [vc_succ]; exact hX0 _)
    · exact shear_other _ hi
  · have q := Real.rpow_nonneg (hSu z hz).1.le (p a + p b + ε)
    have k := hd _ (hSt z hz).1
    rw [hΨ0] at k
    have hgl := (hX _ (hSJ z hz) (z a.succ)).2.2.1
    rw [show ω a a (Ψ z) * g (z b.succ) (z a.succ) * (ω b b (Ψ z) - (m fun j => Ψ z j.succ) * ω b a (Ψ z)) -
      ω b a (Ψ z) * g (z b.succ) (z a.succ) * (ω a b (Ψ z) - (m fun j => Ψ z j.succ) * ω a a (Ψ z)) =
      g (z b.succ) (z a.succ) * (ω a a (Ψ z) * ω b b (Ψ z) - ω b a (Ψ z) * ω a b (Ψ z)) by ring, abs_mul, abs_of_pos (hg0 _ (hSJ z hz) _)]
    calc _ ≤ c * C'⁻¹ * z 0 ^ (p a + p b + ε) := mul_le_mul_of_nonneg_right (min_le_left _ _) q
      _ = C'⁻¹ * (c * z 0 ^ (p a + p b + ε)) := by ring
      _ ≤ _ := mul_le_mul hgl k (by positivity) (hg0 _ (hSJ z hz) _).le
  · have k := hγ _ (hSt z hz).1
    rw [hΨ0] at k
    exact (mul_le_mul_of_nonneg_right (min_le_right _ _) (Real.rpow_nonneg (hSu z hz).1.le _)).trans k

end Flrw.Gen
